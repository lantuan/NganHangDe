"""
GIAO BÀI CHUNG CHO CẢ LỚP (12/2026). Giáo viên chọn một đề đã tạo, giao cho một lớp; học sinh của lớp làm trên
trang làm bài sẵn có (/lam-bai/{de_id}); chấm bằng /api/exam/grade (đã có chốt kiểm tra lớp/hạn/lượt);
giáo viên xem kết quả cả lớp và xuất CSV (kèm mã năng lực, mã lỗi) để đưa cho AI phân tích (Mô hình 2).

  POST /api/bai-giao/tao             - giáo viên giao một đề cho một lớp
  GET  /gv/bai-giao                  - danh sách bài đã giao
  GET  /gv/bai-giao/{id}             - kết quả cả lớp
  GET  /gv/bai-giao/{id}/xuat.csv    - xuất CSV từng học sinh x từng câu
  GET  /bai-giao                     - học sinh: bài được giao cho lớp mình
  POST /api/bai-giao/{id}/khoa       - giáo viên khoá bài: học sinh không vào làm / xem đề được nữa
  POST /api/bai-giao/{id}/mo-khoa    - mở khoá

Không dùng AI. Không động tới n8n.
"""
from datetime import datetime, timezone

from fastapi import APIRouter, File, Form, HTTPException, Request, UploadFile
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
                d.get("han_nop") or None, int(d.get("so_lan_toi_da") or 2), d.get("cach_tinh_diem") or "cao_nhat",
                int(d["thoi_gian_phut"]) if str(d.get("thoi_gian_phut") or "").isdigit() else None)
            da_giao.append(lop)
        except svc.BaiGiaoError as e:
            loi.append(f"{d['khoi']}{lop}: {e}")
        except Exception as e:
            print("LOI GIAO BAI:", e)
            loi.append(f"{d['khoi']}{lop}: lỗi hệ thống (đã chạy file SQL tạo bảng bai_giao chưa?)")
    return {"success": bool(da_giao) and not loi, "da_giao": da_giao, "loi": loi,
            "message": ("Đã giao cho lớp " + ", ".join(f"{d['khoi']}{x}" for x in da_giao) + ". " if da_giao else "")
                       + " ".join(loi)}


async def _doi_khoa(request: Request, bai_id: str, khoa: bool):
    user, bai, chan = await run_in_threadpool(_bai_cua_toi, request, bai_id)
    if chan is not None:
        return chan
    try:
        moi = await run_in_threadpool(svc.dat_khoa, bai["id"], khoa)
    except Exception as e:
        print("LOI KHOA BAI GIAO:", e)
        return JSONResponse({"success": False, "message": "Chưa khoá được (đã chạy file SQL 2026_12_13_khoa_bai_giao.sql chưa?)."},
                            status_code=500)
    return {"success": True, "da_khoa": bool(moi.get("da_khoa")),
            "message": "Đã khoá bài. Học sinh không vào làm bài được nữa." if khoa else "Đã mở khoá bài."}


@router.post("/api/bai-giao/{bai_id}/khoa")
async def khoa_bai_giao(request: Request, bai_id: str):
    return await _doi_khoa(request, bai_id, True)


@router.post("/api/bai-giao/{bai_id}/mo-khoa")
async def mo_khoa_bai_giao(request: Request, bai_id: str):
    return await _doi_khoa(request, bai_id, False)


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


# ---------------------------------------------------------------- đề chẩn đoán chương IV (Mô hình 2)
@router.get("/gv/de-chan-doan", response_class=HTMLResponse)
def trang_de_chan_doan(request: Request, ok: str | None = None, loi: str | None = None):
    user = get_current_user(request)
    chan = yeu_cau_giao_vien(request, user)
    if chan is not None:
        return chan
    from app.services import chan_doan_service
    return templates.TemplateResponse(request=request, name="teacher/de_chan_doan.html", context={
        "email_dang_nhap": getattr(user, "email", None), "danh_sach": chan_doan_service.trang_thai(user.id),
        "ok": ok, "loi": loi})


@router.post("/gv/de-chan-doan/nap")
async def nap_de_chan_doan(request: Request):
    user = get_current_user(request)
    chan = yeu_cau_giao_vien(request, user)
    if chan is not None:
        return chan
    from app.services import chan_doan_service
    try:
        await run_in_threadpool(chan_doan_service.nap_de, user.id)
    except Exception as e:
        print("LOI NAP DE CHAN DOAN:", e)
        return RedirectResponse("/gv/de-chan-doan?loi=" + str(e)[:200], status_code=303)
    return RedirectResponse("/gv/de-chan-doan?ok=1", status_code=303)


# ---- Giáo viên tự đưa đề lên bằng Excel (CLAUDE THEM 12/12/2026 - cô Lan duyệt lại) ----
@router.get("/gv/nap-de-excel", response_class=HTMLResponse)
def trang_nap_de_excel(request: Request, ok: str | None = None, loi: str | None = None):
    user = get_current_user(request)
    chan = yeu_cau_giao_vien(request, user)
    if chan is not None:
        return chan
    return templates.TemplateResponse(request=request, name="teacher/nap_de_excel.html", context={
        "email_dang_nhap": getattr(user, "email", None), "ok": ok, "loi": loi})


@router.get("/gv/nap-de-excel/mau/{chuong}")
def tai_mau_excel(chuong: str, request: Request):
    user = get_current_user(request)
    chan = yeu_cau_giao_vien(request, user)
    if chan is not None:
        return chan
    from app.services import de_excel_service
    try:
        noi_dung = de_excel_service.tao_mau(chuong)
    except ValueError:
        raise HTTPException(status_code=404, detail="Chương chưa hỗ trợ")
    return Response(noi_dung, media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                    headers={"Content-Disposition": f'attachment; filename="mau_de_{chuong}.xlsx"'})


@router.post("/gv/nap-de-excel")
async def nap_de_excel(request: Request, file: UploadFile = File(...)):
    user = get_current_user(request)
    chan = yeu_cau_giao_vien(request, user)
    if chan is not None:
        return chan
    from urllib.parse import quote
    from app.services import de_excel_service
    noi_dung = await file.read()
    if len(noi_dung) > 5_000_000:
        return RedirectResponse("/gv/nap-de-excel?loi=" + quote("File quá lớn (tối đa 5 MB)."), status_code=303)
    try:
        kq = await run_in_threadpool(de_excel_service.nap, user.id, noi_dung)
    except ValueError as e:
        return RedirectResponse("/gv/nap-de-excel?loi=" + quote(str(e)), status_code=303)
    except Exception as e:
        print("LOI NAP DE EXCEL:", e)
        return RedirectResponse("/gv/nap-de-excel?loi=" + quote("Lỗi hệ thống khi lưu đề."), status_code=303)
    return RedirectResponse("/gv/nap-de-excel?ok=" + quote(f"{kq['tieu_de']} ({kq['so_cau']} câu)"), status_code=303)


@router.post("/gv/nap-de-excel/tu-word")
async def word_sang_excel(request: Request, file: UploadFile = File(...), chuong: str = Form(...)):
    """Bước 1: Word -> file Excel điền sẵn đề (công thức -> LaTeX bằng pandoc); cô điền đơn vị + mã lỗi rồi tải lên."""
    user = get_current_user(request)
    chan = yeu_cau_giao_vien(request, user)
    if chan is not None:
        return chan
    from urllib.parse import quote
    from app.services import de_excel_service
    if chuong not in de_excel_service.CHUONG_HO_TRO:
        return RedirectResponse("/gv/nap-de-excel?loi=" + quote("Chương chưa hỗ trợ."), status_code=303)
    noi_dung = await file.read()
    if len(noi_dung) > 15_000_000:
        return RedirectResponse("/gv/nap-de-excel?loi=" + quote("File Word quá lớn (tối đa 15 MB)."), status_code=303)
    try:
        xlsx = await run_in_threadpool(de_excel_service.word_sang_excel, noi_dung, chuong, file.filename or "")
    except ValueError as e:
        return RedirectResponse("/gv/nap-de-excel?loi=" + quote(str(e)), status_code=303)
    except Exception as e:
        print("LOI WORD SANG EXCEL:", e)
        return RedirectResponse("/gv/nap-de-excel?loi=" + quote("Không chuyển được file Word."), status_code=303)
    ten = (file.filename or "de").rsplit(".", 1)[0].replace('"', "").replace(" ", "_")
    return Response(xlsx, media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                    headers={"Content-Disposition": f'attachment; filename="{ten}_dien_san.xlsx"'})


@router.post("/gv/nap-de-excel/tu-latex")
async def latex_sang_excel_route(request: Request, file: UploadFile = File(...), chuong: str = Form(...)):
    """Bước 1 (LaTeX): file .tex theo ex_test -> phiếu Excel gắn mã lỗi; cô điền đơn vị + mã lỗi rồi tải lên."""
    user = get_current_user(request)
    chan = yeu_cau_giao_vien(request, user)
    if chan is not None:
        return chan
    from urllib.parse import quote
    from app.services import de_excel_service, de_nguon_service
    if chuong not in de_excel_service.CHUONG_HO_TRO:
        return RedirectResponse("/gv/nap-de-excel?loi=" + quote("Chương chưa hỗ trợ."), status_code=303)
    noi_dung = await file.read()
    if len(noi_dung) > 3_000_000:
        return RedirectResponse("/gv/nap-de-excel?loi=" + quote("File LaTeX quá lớn (tối đa 3 MB)."), status_code=303)
    try:
        xlsx = await run_in_threadpool(de_nguon_service.latex_sang_phieu, noi_dung, chuong, file.filename or "")
    except ValueError as e:
        return RedirectResponse("/gv/nap-de-excel?loi=" + quote(str(e)), status_code=303)
    except Exception as e:
        print("LOI LATEX SANG EXCEL:", e)
        return RedirectResponse("/gv/nap-de-excel?loi=" + quote("Không chuyển được file LaTeX."), status_code=303)
    ten = (file.filename or "de").rsplit(".", 1)[0].replace('"', "").replace(" ", "_")
    return Response(xlsx, media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                    headers={"Content-Disposition": f'attachment; filename="{ten}_dien_san.xlsx"'})
