"""
GIAO BÀI CHUNG CHO CẢ LỚP (12/2026). Giáo viên chọn một đề đã tạo, giao cho một lớp; học sinh của lớp làm trên
trang làm bài sẵn có (/lam-bai/{de_id}); chấm bằng /api/exam/grade (đã có chốt kiểm tra lớp/hạn/lượt);
giáo viên xem kết quả cả lớp và xuất CSV (kèm mã năng lực, mã lỗi) để đưa cho AI phân tích (Mô hình 2).

  POST /api/bai-giao/tao             - giáo viên giao một đề cho một lớp
  GET  /gv/bai-giao                  - danh sách bài đã giao
  GET  /gv/bai-giao/{id}             - kết quả cả lớp
  GET  /gv/bai-giao/{id}/xuat.csv    - xuất CSV từng học sinh x từng câu
  GET  /bai-giao                     - học sinh: bài được giao cho lớp mình

Không dùng AI. Không động tới n8n.
"""
from datetime import datetime, timezone

from fastapi import APIRouter, HTTPException, Request
from fastapi.concurrency import run_in_threadpool
from fastapi.responses import HTMLResponse, JSONResponse, RedirectResponse, Response
from fastapi.templating import Jinja2Templates

from app.core.deps import get_current_user, yeu_cau_giao_vien
from app.services import bai_giao_logic as logic
from app.services import bai_giao_service as svc

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")


def _gio_vn(gia_tri) -> str:
    t = logic.doc_thoi_gian(gia_tri)
    return t.astimezone(logic.MUI_GIO_VN).strftime("%H:%M %d/%m/%Y") if t else "Không đặt hạn"


templates.env.filters["gio_vn"] = _gio_vn


@router.post("/api/bai-giao/tao")
async def tao_bai_giao(request: Request):
    user = get_current_user(request)
    chan = yeu_cau_giao_vien(request, user)
    if chan is not None:
        return chan
    try:
        d = await request.json()
    except Exception:
        d = {}
    if not isinstance(d, dict):
        d = {}
    lop_ds = d.get("lop")
    lop_ds = lop_ds if isinstance(lop_ds, list) else [lop_ds]
    lop_ds = [str(x) for x in lop_ds if x]
    if not d.get("de_id") or not d.get("khoi") or not lop_ds:
        return JSONResponse({"success": False, "message": "Cần chọn đề, khối và ít nhất một lớp."}, status_code=400)
    da_giao, loi = [], []
    for lop in lop_ds:
        try:
            bai = await run_in_threadpool(
                svc.tao_bai_giao, user.id, str(d["de_id"]), str(d["khoi"]), lop, d.get("tieu_de"),
                d.get("han_nop") or None, int(d.get("so_lan_toi_da") or 2), d.get("cach_tinh_diem") or "cao_nhat")
            da_giao.append(lop)
        except svc.BaiGiaoError as e:
            loi.append(f"{d['khoi']}{lop}: {e}")
        except Exception as e:
            print("LOI GIAO BAI:", e)
            loi.append(f"{d['khoi']}{lop}: lỗi hệ thống (đã chạy file SQL tạo bảng bai_giao chưa?)")
    return {"success": bool(da_giao) and not loi, "da_giao": da_giao, "loi": loi,
            "message": ("Đã giao cho lớp " + ", ".join(f"{d['khoi']}{x}" for x in da_giao) + ". " if da_giao else "")
                       + " ".join(loi)}


@router.get("/gv/bai-giao", response_class=HTMLResponse)
def danh_sach_bai_giao(request: Request):
    user = get_current_user(request)
    chan = yeu_cau_giao_vien(request, user)
    if chan is not None:
        return chan
    return templates.TemplateResponse(request=request, name="teacher/bai_giao.html", context={
        "email_dang_nhap": getattr(user, "email", None), "danh_sach": svc.lay_cua_giao_vien(user.id)})


def _bai_cua_toi(request: Request, bai_id: str):
    user = get_current_user(request)
    chan = yeu_cau_giao_vien(request, user)
    if chan is not None:
        return None, None, chan
    bai = svc.lay_theo_id(bai_id)
    if not bai or bai["giao_vien_id"] != user.id:
        raise HTTPException(404, "Không tìm thấy bài giao này.")
    return user, bai, None


@router.get("/gv/bai-giao/{bai_id}", response_class=HTMLResponse)
def ket_qua_bai_giao(request: Request, bai_id: str):
    user, bai, chan = _bai_cua_toi(request, bai_id)
    if chan is not None:
        return chan
    kq = svc.ket_qua_lop(bai)
    return templates.TemplateResponse(request=request, name="teacher/bai_giao_ket_qua.html", context={
        "email_dang_nhap": getattr(user, "email", None), "bai": bai, "dong": kq["dong"], "da_nop": kq["da_nop"],
        "si_so": len(kq["hoc_sinh"]), "diem_tb": kq["diem_tb"], "chua_nop": kq["chua_nop"],
        "ma_loi": kq["ma_loi"].most_common(15)})


@router.get("/gv/bai-giao/{bai_id}/xuat.csv")
def xuat_bai_giao(request: Request, bai_id: str):
    user, bai, chan = _bai_cua_toi(request, bai_id)
    if chan is not None:
        return chan
    kq = svc.ket_qua_lop(bai)
    noi_dung = "﻿" + logic.xuat_csv(bai, kq["hoc_sinh"], kq["lan_theo_hs"])      # BOM để Excel đọc đúng tiếng Việt
    ten = f"bai_giao_{bai['khoi']}{bai['lop']}_{bai['id'][:8]}.csv"
    return Response(noi_dung, media_type="text/csv; charset=utf-8",
                    headers={"Content-Disposition": f'attachment; filename="{ten}"'})


@router.get("/bai-giao", response_class=HTMLResponse)
def bai_duoc_giao(request: Request):
    user = get_current_user(request)
    if user is None:
        return RedirectResponse("/login", status_code=303)
    khoi, lop = svc.lop_cua_hoc_sinh(user.id)
    ds = []
    if khoi and lop:
        bay_gio = datetime.now(timezone.utc)
        for b in svc.lay_cho_lop(khoi, lop):
            lan = svc.cac_lan_nop(b["id"], user.id)
            ok, ly_do = logic.kiem_tra_duoc_nop(b, len(lan), bay_gio)
            tot = logic.chon_lan_tinh_diem(lan, b["cach_tinh_diem"])
            ds.append({**b, "so_lan_da_nop": len(lan), "duoc_lam": ok, "ly_do": ly_do,
                       "diem": None if tot is None else float(tot.get("diem") or 0)})
    return templates.TemplateResponse(request=request, name="student/bai_duoc_giao.html", context={
        "danh_sach": ds, "khoi": khoi, "lop": lop})
