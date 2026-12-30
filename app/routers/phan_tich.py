"""
Phân tích sau chấm bài + "Hỏi thêm AI" + "Luyện tập tiếp" (docs/31, bước 4-5) - CLAUDE THEM 02/12/2026, cô Lan duyệt lại.

Lần đầu luôn là QUY TẮC CỐ ĐỊNH (phan_tich_service, không AI). Chỉ khi bấm "Hỏi thêm" mới gọi AI diễn đạt lại, và mỗi lần
bấm bị KHOÁ theo hạn mức ngày (han_muc_service). Văn bản gốc để AI diễn đạt do SERVER dựng lại, không nhận từ trình duyệt.
Hàm khai báo `def` (không `async def`) để FastAPI chạy trong thread pool (xem docs v2.56).
"""
import httpx
from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import RedirectResponse, HTMLResponse, Response
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel

from app.core import config
from app.core.lop_config import DANH_SACH_LOP
from app.core.deps import get_current_user, yeu_cau_giao_vien
from app.services import bang_ma_loi_service, nang_luc_chuong_service, ma_hoc_sinh_service, xuat_excel_service, danh_gia_service, phan_tich_hs_service, han_muc_service, history_service, luyen_tap_service, ma_loi_en, phan_tich_service, profile_service
from app.services.i18n_service import lay_ngon_ngu
from app.services.exam_assembler_service import AssembleError, generate_exam_tu_danh_sach

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")


def _chuong_hop_le(chuong: str | None) -> str | None:
    import re
    if chuong is None or chuong == "":
        return None
    if not re.fullmatch(r"L\d+_C\d+", chuong):
        raise HTTPException(400, "Chương phải có dạng L10_C4.")
    return chuong


def _loc_chuong(pt: dict, chuong: str | None) -> dict:
    if not chuong:
        return pt
    return {**pt, "don_vi": [d for d in pt["don_vi"] if d["don_vi"].startswith(chuong + "_")]}


def _phan_tich_cua_hoc_sinh(student_id: str, chuong: str | None) -> dict:
    ls = history_service.lay_lich_su_hoc_sinh(student_id)
    return _loc_chuong(phan_tich_service.phan_tich_hoc_sinh(phan_tich_service.su_kien_tu_lich_su(ls)), chuong)


def _van_ban_hoc_sinh(pt: dict) -> str:
    """Văn bản quy tắc cố định cho học sinh: chỉ nói đơn vị nào yếu (KHÔNG có mã lỗi; mã lỗi chỉ dành cho giáo viên)."""
    dong = []
    for d in [x for x in pt["don_vi"] if x["nhom"] in ("yeu", "can_cung_co")][:5]:
        ten = "yếu" if d["nhom"] == "yeu" else "cần củng cố"
        dong.append(f"Đơn vị {d['don_vi']} ({ten}, đúng {round(d['ti_le'] * 100)}%).")
    return "\n".join(dong) or "Chưa có đơn vị kiến thức nào ở mức yếu hoặc cần củng cố."


def _thong_ke_lop(khoi, lop, chuong, loai=None, bai_giao_id=None) -> tuple[dict, list[str]]:
    loai = loai if loai in ("chan_doan", "heso1", "heso23", "khac") else None
    rows = history_service.lay_thong_ke_nang_luc(khoi=khoi, lop=lop, loai=loai, bai_giao_id=bai_giao_id or None)      # mới nhất trước
    theo_hs: dict[str, list[dict]] = {}
    ten: dict[str, str] = {}
    for r in rows:
        theo_hs.setdefault(r["student_id"], []).append(r)
        ten[r["student_id"]] = r["ho_ten"]
    pt_hs = {sid: _loc_chuong(phan_tich_service.phan_tich_hoc_sinh(phan_tich_service.su_kien_tu_lich_su(ls)), chuong)
             for sid, ls in theo_hs.items()}
    tk = phan_tich_service.thong_ke_lop(pt_hs, ten)
    return tk, phan_tich_service.goi_y_giao_vien(tk)


@router.get("/api/phan-tich/hoc-sinh")
def phan_tich_hoc_sinh_endpoint(request: Request, chuong: str | None = None):
    user = get_current_user(request)
    if user is None:
        raise HTTPException(401, "Em cần đăng nhập.")
    chuong = _chuong_hop_le(chuong)
    pt = _phan_tich_cua_hoc_sinh(user.id, chuong)
    # Học sinh KHÔNG nhận mã lỗi / tên lỗi (chỉ giáo viên xem ở /gv/...): bỏ khỏi phản hồi ngay tại máy chủ.
    pt = {**pt, "don_vi": [{k: v for k, v in d.items() if k not in ("ma_loi_hay_gap", "chi_ngoai_yccd")} for d in pt["don_vi"]]}
    la_gv = profile_service.la_giao_vien(user.id)
    return ma_loi_en.dich_phan_hoi({"success": True, "phan_tich": pt, "nhan_xet": _van_ban_hoc_sinh(pt),
            "luot_hoi_ai": han_muc_service.lay_luot(user.id, "hoi_ai", la_gv),
            "luot_luyen_tap": han_muc_service.lay_luot(user.id, "luyen_tap", la_gv)}, lay_ngon_ngu(request))


@router.get("/gv/phan-tich", response_class=HTMLResponse)
def phan_tich_lop_page(request: Request):
    user = get_current_user(request)
    chan = yeu_cau_giao_vien(request, user)
    if chan is not None:
        return chan
    return templates.TemplateResponse(request=request, name="teacher/phan_tich.html",
                                      context={"danh_sach_lop": DANH_SACH_LOP})


@router.get("/gv/phan-tich/data")
def phan_tich_lop_endpoint(request: Request, khoi: str | None = None, lop: str | None = None, chuong: str | None = None,
                           loai: str | None = None, bai_giao_id: str | None = None):
    user = get_current_user(request)
    chan = yeu_cau_giao_vien(request, user)
    if chan is not None:
        return chan
    chuong = _chuong_hop_le(chuong)
    tk, goi_y = _thong_ke_lop(khoi, lop, chuong, loai, bai_giao_id)
    return ma_loi_en.dich_phan_hoi({"success": True, "thong_ke": tk, "goi_y": goi_y,
            "luot_hoi_ai": han_muc_service.lay_luot(user.id, "hoi_ai", True)}, lay_ngon_ngu(request))


@router.get("/gv/danh-gia", response_class=HTMLResponse)
def danh_gia_page(request: Request):
    user = get_current_user(request)
    chan = yeu_cau_giao_vien(request, user)
    if chan is not None:
        return chan
    return templates.TemplateResponse(request=request, name="teacher/danh_gia.html",
                                      context={"danh_sach_lop": DANH_SACH_LOP})


@router.get("/gv/lop/phan-tich", response_class=HTMLResponse)
def phan_tich_lop_page(request: Request):
    """Lớp -> Phân tích lớp: một trang, 4 bước (Ai đã làm / Năng lực / Mã lỗi / Định hướng ra đề). Dữ liệu lấy từ /gv/danh-gia/data."""
    user = get_current_user(request)
    chan = yeu_cau_giao_vien(request, user)
    if chan is not None:
        return chan
    return templates.TemplateResponse(request=request, name="teacher/phan_tich_lop.html",
                                      context={"danh_sach_lop": DANH_SACH_LOP})


# ---- Lớp -> Năng lực từng chương (19/12/2026, cô Lan duyệt): gộp MỌI lần làm của lớp, kể cả tự "Luyện tập tiếp" ----
def _nang_luc_chuong(khoi, lop, chuong, nguon):
    rows = history_service.lay_thong_ke_nang_luc(khoi=khoi or None, lop=lop or None)
    nguon_de = nang_luc_chuong_service.phan_loai_nguon([r.get("de_thi_id") for r in rows])
    ds = history_service.lay_hoc_sinh_theo_lop(khoi or None, lop or None) if lop else []
    stt = {}
    for p in ds + [{"id": r["student_id"], "khoi": r.get("khoi"), "lop": r.get("lop")} for r in rows]:
        ma = ma_hoc_sinh_service.ma_cua(p["id"], p.get("khoi") or "", p.get("lop") or "")
        if ma:
            stt[p["id"]] = int(ma.rsplit("_", 1)[1])          # STT theo danh sách lớp (từ tên đăng nhập 03_...@)
    return nang_luc_chuong_service.tinh(rows, nguon_de, chuong=chuong, nguon=nguon, danh_sach=ds, stt=stt)


@router.get("/gv/lop/nang-luc-chuong", response_class=HTMLResponse)
def nang_luc_chuong_page(request: Request):
    user = get_current_user(request)
    chan = yeu_cau_giao_vien(request, user)
    if chan is not None:
        return chan
    return templates.TemplateResponse(request=request, name="teacher/nang_luc_chuong.html",
                                      context={"danh_sach_lop": DANH_SACH_LOP})


@router.get("/gv/lop/nang-luc-chuong/data")
def nang_luc_chuong_data(request: Request, khoi: str | None = None, lop: str | None = None, chuong: str | None = None,
                         nguon: str = "tat_ca"):
    user = get_current_user(request)
    chan = yeu_cau_giao_vien(request, user)
    if chan is not None:
        return chan
    try:
        kq = _nang_luc_chuong(khoi, lop, _chuong_hop_le(chuong), nguon)
    except HTTPException:
        raise
    except Exception as e:
        import traceback
        traceback.print_exc()
        return {"success": False, "co_du_lieu": False, "loi": f"{type(e).__name__}: {e}"}
    return ma_loi_en.dich_phan_hoi({"success": True, **kq}, lay_ngon_ngu(request))


@router.get("/gv/lop/nang-luc-chuong/xlsx")
def nang_luc_chuong_xlsx(request: Request, khoi: str | None = None, lop: str | None = None, chuong: str | None = None,
                         nguon: str = "tat_ca"):
    """Excel họ tên ĐẦY ĐỦ (trang cá nhân của cô; khi đưa đi nơi khác cô tự đổi tên)."""
    user = get_current_user(request)
    chan = yeu_cau_giao_vien(request, user)
    if chan is not None:
        return chan
    kq = _nang_luc_chuong(khoi, lop, _chuong_hop_le(chuong), nguon)
    if not kq.get("co_du_lieu"):
        raise HTTPException(404, "Lớp này chưa có bài làm.")
    return _tra_xlsx(xuat_excel_service.nang_luc_chuong_xlsx(kq, khoi or "", lop or ""), f"Nang_luc_chuong_{khoi or ''}{lop or ''}.xlsx")


# ---- Lớp -> Bảng mã lỗi (30/12/2026, cô Lan): tra mã lỗi là gì ngay trên web ----
@router.get("/gv/lop/ma-loi", response_class=HTMLResponse)
def bang_ma_loi_page(request: Request, chuong: str | None = None, ma: str | None = None):
    chan = yeu_cau_giao_vien(request, get_current_user(request))
    if chan is not None:
        return chan
    import re
    ds = bang_ma_loi_service.cac_chuong(lay_ngon_ngu(request))
    if ma and not re.fullmatch(r"L\d+_C\d+_[A-Z0-9_]+\.\d{2}", ma):
        ma = None
    chuong = "_".join(ma.split("_")[:2]) if ma else _chuong_hop_le(chuong)
    if chuong not in [c["chuong"] for c in ds]:
        chuong = "L10_C4" if any(c["chuong"] == "L10_C4" for c in ds) else (ds[0]["chuong"] if ds else "")
    return templates.TemplateResponse(request=request, name="teacher/ma_loi.html",
                                      context={"cac_chuong": ds, "chuong": chuong, "ma": ma or ""})


@router.get("/gv/lop/ma-loi/data")
def bang_ma_loi_data(request: Request, chuong: str):
    chan = yeu_cau_giao_vien(request, get_current_user(request))
    if chan is not None:
        return chan
    return {"success": True, **bang_ma_loi_service.bang_chuong(_chuong_hop_le(chuong) or "L10_C4", lay_ngon_ngu(request))}


@router.get("/gv/lop/ma-loi/mot")
def mot_ma_loi(request: Request, ma: str):
    chan = yeu_cau_giao_vien(request, get_current_user(request))
    if chan is not None:
        return chan
    en = lay_ngon_ngu(request) == "en"
    kq = bang_ma_loi_service.tra_mot_ma(ma, "en" if en else "vi")
    if not kq:
        raise HTTPException(404, "Không có mã lỗi này.")
    chu = ({"mo_ta": "What the student did", "cach_sua": "How to fix it", "dong": "Close", "ca_bang": "See the whole table"} if en else
           {"mo_ta": "Học sinh đã làm gì", "cach_sua": "Cách sửa", "dong": "Đóng", "ca_bang": "Xem cả bảng"})
    return {"success": True, **kq, "chu": chu}


@router.get("/gv/lop/hoc-sinh", response_class=HTMLResponse)
def phan_tich_hs_page(request: Request):
    """Lớp -> Phân tích học sinh (gói 2). Tạm thời trang giữ chỗ để menu không bị gãy."""
    user = get_current_user(request)
    chan = yeu_cau_giao_vien(request, user)
    if chan is not None:
        return chan
    return templates.TemplateResponse(request=request, name="teacher/phan_tich_hs.html",
                                      context={"danh_sach_lop": DANH_SACH_LOP})


def _gv_hoac_chan(request: Request):
    user = get_current_user(request)
    return user, yeu_cau_giao_vien(request, user)


@router.get("/gv/lop/hoc-sinh/ds")
def hs_danh_sach(request: Request, khoi: str, lop: str):
    """Học sinh của một lớp (kể cả em chưa làm bài), xếp theo tên."""
    _, chan = _gv_hoac_chan(request)
    if chan is not None:
        return chan
    ds = history_service.lay_hoc_sinh_theo_lop(khoi, lop)
    ds.sort(key=lambda p: (((p.get("ho_ten") or "").split() or [""])[-1], p.get("ho_ten") or ""))
    return {"success": True, "hoc_sinh": [{"id": p["id"], "ho_ten": p.get("ho_ten") or "(chưa có tên)"} for p in ds]}


@router.get("/gv/lop/hoc-sinh/data")
def hs_du_lieu(request: Request, student_id: str, chuong: str | None = None):
    """Một học sinh: danh sách các lần làm + bảng năng lực (theo chương, tất cả) + ma trận mã lỗi + định hướng ôn."""
    _, chan = _gv_hoac_chan(request)
    if chan is not None:
        return chan
    try:
        chuong = _chuong_hop_le(chuong)
        rows = history_service.lay_lich_su_day_du(student_id)
        if not rows:
            return {"success": True, "co_du_lieu": False, "cac_lan": []}
        tieu_de = history_service.lay_tieu_de_cac_de([r.get("de_thi_id") for r in rows])
        so_lan_cua_de = {}
        cac_lan = []
        for r in reversed(rows):                          # cũ -> mới để đánh số lần làm của từng đề
            so_lan_cua_de[r.get("de_thi_id")] = so_lan_cua_de.get(r.get("de_thi_id"), 0) + 1
            ct = r.get("chi_tiet_bai_lam") or []
            dung = sum(1 for c in ct if c.get("dung_sai_hoac_diem") is True)
            cac_lan.append({"id": r["id"], "de_id": r.get("de_thi_id"), "tieu_de": tieu_de.get(r.get("de_thi_id")) or "(đề đã được dọn)",
                            "diem": r.get("diem"), "ngay": (r.get("created_at") or "")[:16].replace("T", " "),
                            "lan_cua_de": so_lan_cua_de[r.get("de_thi_id")], "so_cau": len(ct), "so_cau_dung": dung})
        cac_lan.reverse()                                 # mới nhất trước
        kq = phan_tich_hs_service.tong_hop(rows, chuong)
        kq["cac_lan"] = cac_lan
    except HTTPException:
        raise
    except Exception as e:
        import traceback
        traceback.print_exc()
        return {"success": False, "co_du_lieu": False, "loi": f"{type(e).__name__}: {e}"}
    return ma_loi_en.dich_phan_hoi({"success": True, **kq}, lay_ngon_ngu(request))


@router.get("/gv/lop/hoc-sinh/lan")
def hs_mot_lan(request: Request, id: str):
    """Từng câu của một lần làm: đề bài, phương án em chọn, đáp án đúng, mã lỗi. Đề đã bị dọn thì vẫn có phương án chọn và mã lỗi."""
    import json
    from pathlib import Path
    _, chan = _gv_hoac_chan(request)
    if chan is not None:
        return chan
    row = history_service.lay_mot_lan_lam(id)
    if not row:
        raise HTTPException(404, "Không tìm thấy lần làm này.")
    dapan = None
    try:
        de = history_service.lay_de_theo_id(row.get("de_thi_id")) if row.get("de_thi_id") else None
        duong = ((de or {}).get("files") or {}).get("dapan_json")
        if duong and Path(duong).exists():
            dapan = json.loads(Path(duong).read_text(encoding="utf-8"))
    except Exception as e:
        print("LOI DOC NOI DUNG DE:", e)
    try:
        kq = phan_tich_hs_service.chi_tiet_lan(row, dapan)
    except Exception as e:
        import traceback
        traceback.print_exc()
        return {"success": False, "loi": f"{type(e).__name__}: {e}"}
    return ma_loi_en.dich_phan_hoi({"success": True, **kq}, lay_ngon_ngu(request))


def _tra_xlsx(noi_dung: bytes, ten_file: str):
    from urllib.parse import quote
    return Response(noi_dung, media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                    headers={"Content-Disposition": "attachment; filename*=UTF-8''" + quote(ten_file)})


@router.get("/gv/lop/phan-tich/xlsx")
def xuat_excel_lop(request: Request, khoi: str | None = None, lop: str | None = None, chuong: str | None = None,
                   bai_giao_id: str | None = None, de_id: str | None = None, lan: str = "1"):
    """Excel đầy đủ của trang Phân tích lớp (cùng số liệu với màn hình)."""
    kq = danh_gia_data(request, khoi, lop, chuong, bai_giao_id, de_id, lan)
    if not isinstance(kq, dict):
        return kq
    if not kq.get("co_du_lieu"):
        raise HTTPException(404, kq.get("loi") or "Chưa có dữ liệu để xuất.")
    data = xuat_excel_service.lop_xlsx(kq, khoi or "", lop or "", ma=ma_hoc_sinh_service.bang_ma(kq.get("theo_hoc_sinh") or [], khoi or "", lop or ""))
    return _tra_xlsx(data, f"Phan_tich_lop_{khoi or ''}{lop or ''}.xlsx")


@router.get("/gv/lop/hoc-sinh/xlsx")
def xuat_excel_hoc_sinh(request: Request, student_id: str, chuong: str | None = None, ten: str = "", lop: str = ""):
    """Excel đầy đủ của trang Phân tích học sinh (kèm từng câu của mọi lần làm)."""
    kq = hs_du_lieu(request, student_id, chuong)
    if not isinstance(kq, dict):
        return kq
    if not kq.get("co_du_lieu"):
        raise HTTPException(404, kq.get("loi") or "Học sinh này chưa có bài làm.")
    rows = history_service.lay_lich_su_day_du(student_id)
    tieu_de = history_service.lay_tieu_de_cac_de([r.get("de_thi_id") for r in rows])
    khoi_l, _, lop_l = lop.partition(" ")
    ma = ma_hoc_sinh_service.ma_cua(student_id, khoi_l, lop_l)
    data = xuat_excel_service.hs_xlsx(kq, rows, tieu_de, ten, lop, ma)
    return _tra_xlsx(data, "Phan_tich_" + (ma or (ten or "hoc_sinh").replace(" ", "_")) + ".xlsx")


@router.get("/gv/danh-gia/data")
def danh_gia_data(request: Request, khoi: str | None = None, lop: str | None = None, chuong: str | None = None,
                  bai_giao_id: str | None = None, de_id: str | None = None, lan: str = "1"):
    """4 bảng đánh giá (học sinh / câu / đơn vị / ma trận) cho một lớp, một đề, lần 1 hoặc lần mới nhất. Quy tắc cố định."""
    user = get_current_user(request)
    chan = yeu_cau_giao_vien(request, user)
    if chan is not None:
        return chan
    try:
        chuong = _chuong_hop_le(chuong)
        rows = history_service.lay_thong_ke_nang_luc(khoi=khoi or None, lop=lop or None, bai_giao_id=bai_giao_id or None,
                                                      loai=None if (bai_giao_id or de_id) else "chan_doan")
        if not rows and not (bai_giao_id or de_id):      # đề chưa được phân loại "chẩn đoán" -> xem mọi đề của lớp
            rows = history_service.lay_thong_ke_nang_luc(khoi=khoi or None, lop=lop or None)
        kq = danh_gia_service.tinh(rows, de_id=de_id or None, lan=lan, chuong=chuong)
        kq["so_dong_goc"] = len(rows)
        if lop and kq.get("co_du_lieu"):                 # học sinh trong lớp CHƯA làm đề này (cho bước 1 "Ai đã làm")
            da = {h["student_id"] for h in kq["theo_hoc_sinh"]}
            kq["chua_lam"] = sorted(p["ho_ten"] or "" for p in history_service.lay_hoc_sinh_theo_lop(khoi or None, lop)
                                    if p["id"] not in da)
    except HTTPException:
        raise
    except Exception as e:                                # không để trang trắng: báo lỗi cho cô thấy
        import traceback
        traceback.print_exc()
        return {"success": False, "co_du_lieu": False, "loi": f"{type(e).__name__}: {e}"}
    return ma_loi_en.dich_phan_hoi({"success": True, **kq}, lay_ngon_ngu(request))


class HoiThemRequest(BaseModel):
    pham_vi: str                       # "hoc_sinh" | "lop"
    chuong: str | None = None
    khoi: str | None = None
    lop: str | None = None


_LENH_DIEN_DAT = {
    "hoc_sinh": ("Bạn là thầy/cô dạy Toán THPT ở Việt Nam. Dưới đây là nhận xét TỰ ĐỘNG về phần kiến thức học sinh còn yếu. "
                 "Hãy diễn đạt lại bằng tiếng Việt thật dễ hiểu, thân thiện, ngắn gọn (tối đa 8 câu), gợi ý cách ôn lại phần đó (xem lại lý thuyết, làm lại bài tập cùng đơn vị). "
                 "KHÔNG thêm số liệu, tên đơn vị kiến thức hay kết luận mới ngoài văn bản được đưa."),
    "giao_vien": ("Bạn là tổ trưởng chuyên môn Toán THPT ở Việt Nam. Dưới đây là thống kê TỰ ĐỘNG về kiến thức yếu của một lớp. "
                  "Hãy diễn đạt lại thành đề xuất ngắn gọn, thực tế cho giáo viên bộ môn (tối đa 10 câu): trọng tâm cần bổ trợ và cách dạy bù. "
                  "KHÔNG thêm số liệu hay kết luận mới ngoài văn bản được đưa."),
}


def _goi_dien_dat(doi_tuong: str, van_ban_goc: str) -> str:
    """Nhờ AI diễn đạt lại nhận xét. Dùng lại webhook n8n sẵn có (N8N_WEBHOOK_DIEN_DAT, thiếu thì dùng N8N_WEBHOOK_GIA_SU:
    nhánh CHV_GiaSu nhận cau_hoi + lenh_he_thong). Lỗi -> HTTPException 502 (không trừ lượt)."""
    url = config.N8N_WEBHOOK_DIEN_DAT or config.N8N_WEBHOOK_GIA_SU
    if not url:
        raise HTTPException(503, "Chưa cấu hình webhook n8n (N8N_WEBHOOK_GIA_SU) nên chưa dùng được 'Hỏi thêm'.")
    try:
        r = httpx.post(url, json={"cau_hoi": van_ban_goc, "lenh_he_thong": _LENH_DIEN_DAT[doi_tuong],
                                  "lich_su": [], "loai": "dien_dat"}, timeout=60.0)
        r.raise_for_status()
        try:
            d = r.json()
        except Exception:
            return r.text.strip()
        if isinstance(d, list) and d:
            d = d[0]
        if isinstance(d, dict):
            for khoa in ("tra_loi", "output", "text", "message", "answer"):
                if d.get(khoa):
                    return str(d[khoa]).strip()
        return str(d).strip()
    except Exception as e:
        print("LOI GOI N8N DIEN DAT:", e)
        raise HTTPException(502, "AI đang bận, chưa diễn đạt lại được. Lượt hỏi của bạn không bị trừ.")


@router.post("/api/phan-tich/hoi-them")
def hoi_them_endpoint(request: Request, payload: HoiThemRequest):
    user = get_current_user(request)
    if user is None:
        raise HTTPException(401, "Cần đăng nhập.")
    la_gv = profile_service.la_giao_vien(user.id)
    chuong = _chuong_hop_le(payload.chuong)
    if payload.pham_vi == "lop":
        if not la_gv:
            raise HTTPException(403, "Chỉ giáo viên xem được thống kê lớp.")
        _, goi_y = _thong_ke_lop(payload.khoi, payload.lop, chuong)
        van_ban, doi_tuong = "\n".join(goi_y), "giao_vien"
    elif payload.pham_vi == "hoc_sinh":
        if profile_service.gia_su_bi_khoa(user.id):      # chua dong y chia se ket qua -> khong gui cho AI (16/12/2026)
            return {"success": False, "message": profile_service.thong_bao_khoa(lay_ngon_ngu(request))}
        van_ban, doi_tuong = _van_ban_hoc_sinh(_phan_tich_cua_hoc_sinh(user.id, chuong)), "hoc_sinh"
    else:
        raise HTTPException(400, "pham_vi phải là 'hoc_sinh' hoặc 'lop'.")
    if not van_ban.strip():
        return {"success": False, "message": "Chưa có nội dung để diễn đạt lại."}
    ok, t = han_muc_service.duoc_phep(user.id, "hoi_ai", la_gv)
    if not ok:
        return {"success": False, "message": f"Hôm nay đã dùng hết {t['gioi_han']} lượt 'Hỏi thêm'. Mai thử lại nhé.", "luot": t}
    tra_loi = _goi_dien_dat(doi_tuong, van_ban)
    han_muc_service.tru_luot(user.id, "hoi_ai", la_gv)
    return {"success": True, "tra_loi": tra_loi, "luot": han_muc_service.lay_luot(user.id, "hoi_ai", la_gv)}


class LuyenTapRequest(BaseModel):
    chuong: str                        # vd "L10_C4": luyện tập trong CHÍNH chương vừa kiểm tra
    so_cau: int | None = None


@router.post("/api/luyen-tap-tiep")
def luyen_tap_tiep_endpoint(request: Request, payload: LuyenTapRequest):
    """Học sinh bấm "Luyện tập tiếp": đề từ phổ kiến thức sai trong chương. Quy tắc cố định, KHÔNG gọi AI; chỉ bị
    khoá số lần/ngày. Trả {de_id, url_lam_bai}; trang làm bài/chấm dùng lại luồng sẵn có."""
    import re as _re
    import uuid
    user = get_current_user(request)
    if user is None:
        raise HTTPException(401, "Em cần đăng nhập.")
    tat_ca = (payload.chuong or "") in ("", "tat_ca")          # 13/12/2026: "luyện tập tất cả các chương" hoặc một chương cụ thể
    chuong = None if tat_ca else _chuong_hop_le(payload.chuong)
    if not tat_ca:
        if not chuong:
            raise HTTPException(400, "Cần nêu chương, vd L10_C4, hoặc tat_ca.")
        lop, chuong_so = (int(x) for x in _re.fullmatch(r"L(\d+)_C(\d+)", chuong).groups())
        if lop not in (10, 11, 12):
            raise HTTPException(400, "Lớp phải là 10, 11 hoặc 12.")
    # (16/12/2026) Truoc day dong nay doc payload.phan_bo - truong KHONG co trong LuyenTapRequest (chi DeOnLopRequest co)
    # -> AttributeError -> 500 moi lan hoc sinh bam "Luyen tap". Hoc sinh khong tu chia so cau tung don vi.
    so_cau = payload.so_cau or config.LUYEN_TAP_SO_CAU_MAC_DINH
    if not 3 <= so_cau <= 30:
        raise HTTPException(400, "Số câu luyện tập từ 3 đến 30.")

    la_gv = profile_service.la_giao_vien(user.id)
    ok, t = han_muc_service.duoc_phep(user.id, "luyen_tap", la_gv)
    if not ok:
        return {"success": False, "message": f"Hôm nay đã luyện tập hết {t['gioi_han']} lần. Mai em luyện tiếp nhé.", "luot": t}

    ls = history_service.lay_lich_su_hoc_sinh(user.id)
    pt = _loc_chuong(phan_tich_service.phan_tich_hoc_sinh(phan_tich_service.su_kien_tu_lich_su(ls)), chuong)
    ke_hoach = phan_tich_service.ke_hoach_luyen_tap(pt, so_cau, chuong)
    if not ke_hoach:
        return {"success": False, "message": "Em chưa có bài kiểm tra nào trong " + ("phạm vi này" if tat_ca else "chương này") +
                                             " nên chưa xác định được phần cần luyện. Hãy làm một đề kiểm tra trước nhé."}
    if tat_ca:      # đề luyện tập gắn với MỘT lớp: lấy lớp của đơn vị yếu nhất, gom mọi chương của lớp đó có trong kế hoạch
        lop = int(_re.match(r"L(\d+)_", ke_hoach[0]["don_vi"]).group(1))
        ke_hoach = [k for k in ke_hoach if k["don_vi"].startswith(f"L{lop}_")]
        chuong_so = None
        cac_chuong = sorted({int(_re.match(r"L\d+_C(\d+)_", k["don_vi"]).group(1)) for k in ke_hoach})
    # Các dạng đã làm ở 3 lần gần nhất -> tránh lặp: question_id có đuôi _NN (số hàm), bỏ đi còn mapping id.
    da_lam = set()
    for r in ls[:3]:
        for c in r.get("chi_tiet_bai_lam") or []:
            q = c.get("generator_id") or c.get("question_id") or ""
            da_lam.add(_re.sub(r"_\d{2}$", "", q))
    if tat_ca:
        ds = []
        for c in cac_chuong:
            ds += luyen_tap_service.chon_cau_luyen_tap(lop, c, [k for k in ke_hoach if k["don_vi"].startswith(f"L{lop}_C{c}_")], da_lam)
        ds.sort(key=lambda x: {"trac_nghiem": 0, "dung_sai": 1, "tra_loi_ngan": 2}.get(x["loai_cau"], 3))
        nhan = "tất cả các chương"
        pham_vi = ",".join(str(c) for c in cac_chuong)
    else:
        ds = luyen_tap_service.chon_cau_luyen_tap(lop, chuong_so, ke_hoach, da_lam)
        nhan, pham_vi = f"chương {chuong_so}", str(chuong_so)
    if len(ds) < 3:
        return {"success": False, "message": "Ngân hàng chưa đủ câu cho phần em cần luyện trong " + ("phạm vi này." if tat_ca else "chương này.")}
    try:
        result = generate_exam_tu_danh_sach(lop, f"Luyện tập tiếp - {nhan}", "student", ds)
    except AssembleError as e:
        raise HTTPException(400, detail=str(e))
    de_id = history_service.luu_de_da_sinh(
        user_id=user.id, conversation_id=str(uuid.uuid4()), lop=lop, role="student",
        loai_he_so="LuyenTap", ki_thi=None, pham_vi_chuong=pham_vi,
        blueprint={"tieu_de": f"Luyện tập tiếp - {nhan}", "luyen_tap_tiep": True, "ke_hoach": ke_hoach,
                   "cho_phep_thieu": True, "canh_bao_ngoai_yccd": result.get("canh_bao_ngoai_yccd") or []},
    )
    if not de_id:
        raise HTTPException(500, "Đã sinh được đề nhưng chưa lưu được. Em thử lại nhé.")
    history_service.luu_file_de(de_id, "de", result["pdf_path"])
    history_service.luu_file_de(de_id, "tex", result["tex_path"])
    if result.get("pdf_loigiai_path"):
        history_service.luu_file_de(de_id, "loigiai", result["pdf_loigiai_path"])
    if result.get("dap_an_json_path"):
        history_service.luu_file_de(de_id, "dapan_json", result["dap_an_json_path"])
    if result.get("cho_bien_dich"):
        from app.routers.exam import _bien_dich_nen_de_hoc_sinh
        _bien_dich_nen_de_hoc_sinh(result["tex_path"])
    han_muc_service.tru_luot(user.id, "luyen_tap", la_gv)
    return {"success": True, "de_id": de_id, "url_lam_bai": f"/lam-bai/{de_id}", "ke_hoach": ke_hoach,
            "so_cau_da_sinh": result.get("so_cau_da_sinh"), "luot": han_muc_service.lay_luot(user.id, "luyen_tap", la_gv)}


@router.get("/hoc-luc", response_class=HTMLResponse)
def trang_hoc_luc(request: Request):
    """Học sinh xem đánh giá học lực của mình theo đơn vị kiến thức (quy tắc cố định, không AI). CLAUDE THEM 12/12/2026."""
    import json
    from pathlib import Path
    user = get_current_user(request)
    if user is None:
        return RedirectResponse("/login", status_code=303)
    ten = {}
    for f in (Path(__file__).resolve().parent.parent.parent / "data" / "ma_loi").glob("L*_C*.json"):
        try:
            for k, v in json.loads(f.read_text(encoding="utf-8")).items():
                if not k.startswith("_") and isinstance(v, dict) and v.get("ten_don_vi"):
                    ten[k] = v["ten_don_vi"]
        except Exception:
            pass
    from app.services import ly_thuyet_service
    if lay_ngon_ngu(request) == "en":
        ten = {k: ma_loi_en.ten_don_vi_en(k) or v for k, v in ten.items()}
    return templates.TemplateResponse(request=request, name="student/hoc_luc.html",
                                      context={"ten_don_vi": ten, "co_ly_thuyet": ly_thuyet_service.don_vi_co_ly_thuyet()})


@router.get("/ly-thuyet/{don_vi}", response_class=HTMLResponse)
def trang_ly_thuyet(request: Request, don_vi: str, ma: str | None = None):
    """Mở đúng khối lý thuyết của cô ứng với đơn vị (hoặc mã lỗi) em sai. Không AI, không tốn token. CLAUDE THEM 12/12/2026."""
    import re
    from app.services import ly_thuyet_service
    user = get_current_user(request)
    if user is None:
        return RedirectResponse("/login", status_code=303)
    if not re.fullmatch(r"L\d+_C\d+_B\d+_\d{3}", don_vi) or (ma and not re.fullmatch(r"\d{2}", ma)):
        raise HTTPException(400, "Mã không hợp lệ.")
    # Trang nay khong gan voi mot de nao -> theo ngon ngu trang (English -> li thuyet tieng Anh, 13/12/2026).
    from app.services.i18n_service import lay_ngon_ngu
    khoi = ly_thuyet_service.khoi_cho_don_vi(don_vi, ma, en=(lay_ngon_ngu(request) == "en"))
    ten, loi = don_vi, None
    try:
        import json
        from pathlib import Path
        f = Path(__file__).resolve().parent.parent.parent / "data" / "ma_loi" / (don_vi.rsplit("_", 2)[0] + ".json")
        d = json.loads(f.read_text(encoding="utf-8")).get(don_vi) or {}
        ten = d.get("ten_don_vi") or don_vi
        if ma and ma in (d.get("ma") or {}):
            loi = d["ma"][ma]
        if lay_ngon_ngu(request) == "en":
            ten = ma_loi_en.ten_don_vi_en(don_vi) or ten
            en = ma_loi_en.dich_noi_dung_ma(ma_loi_en.khoa_ma_loi(f"{don_vi}.{ma}")) if ma else None
            if loi and en:
                loi = {**loi, **{k: en[k] for k in ("ten", "mo_ta", "cach_sua") if en.get(k)}}
    except Exception:
        pass
    return templates.TemplateResponse(request=request, name="student/ly_thuyet.html", context={"ten": ten, "khoi": khoi, "loi": None})   # học sinh không xem tên/mô tả lỗi


class DeOnLopRequest(BaseModel):
    chuong: str                        # vd "L10_C4"
    khoi: str | None = None
    lop: str | None = None
    so_cau: int | None = None
    phan_bo: dict[str, int] | None = None   # {"L10_C4_B7": 4, ...}: số câu cho từng đơn vị (từ bảng Định hướng ra đề)


@router.post("/api/gv/de-on-lop")
def tao_de_on_lop(request: Request, payload: DeOnLopRequest):
    """Giáo viên bấm "Tạo đề ôn cho lớp" ở trang Phân tích lớp: lấy các đơn vị có học sinh yếu nhiều nhất của lớp, chọn câu trong
    ngân hàng (cùng bộ chọn với "Luyện tập tiếp", ưu tiên dạng sinh đúng phương án nhiễu của lỗi phổ biến), sinh đề và lưu vào
    "Đề đã tạo" của giáo viên để bấm "Giao cho lớp". Quy tắc cố định, KHÔNG gọi AI. CLAUDE THEM 12/12/2026 - cô Lan duyệt lại."""
    import re as _re
    import uuid
    user = get_current_user(request)
    chan = yeu_cau_giao_vien(request, user)
    if chan is not None:
        return chan
    chuong = _chuong_hop_le(payload.chuong)
    if not chuong:
        raise HTTPException(400, "Cần nêu chương, vd L10_C4.")
    lop_so, chuong_so = (int(x) for x in _re.fullmatch(r"L(\d+)_C(\d+)", chuong).groups())
    if lop_so not in (10, 11, 12):
        raise HTTPException(400, "Lớp phải là 10, 11 hoặc 12.")
    phan_bo = {k: int(v) for k, v in (payload.phan_bo or {}).items() if int(v) > 0 and k.startswith(chuong + "_")}
    so_cau = sum(phan_bo.values()) if phan_bo else (payload.so_cau or config.LUYEN_TAP_SO_CAU_MAC_DINH)
    if not 3 <= so_cau <= 30:
        raise HTTPException(400, "Số câu từ 3 đến 30.")
    tk, _ = _thong_ke_lop(payload.khoi, payload.lop, chuong)
    if phan_bo:                                           # giáo viên đã chốt số câu từng đơn vị ở bảng Định hướng
        theo_dv = {d["don_vi"]: d for d in tk["don_vi"]}
        ke_hoach = [{"don_vi": k, "nhom": "yeu", "so_cau": n, "muc": "NB",
                     "ma_loi_uu_tien": [m["ma"] for m in (theo_dv.get(k) or {}).get("ma_loi_pho_bien", [])]} for k, n in phan_bo.items()]
        dv = ke_hoach
    else:
        dv = [d for d in tk["don_vi"] if d["so_hs_yeu"] > 0][:5]
    if not dv:
        return {"success": False, "message": "Lớp chưa có đơn vị kiến thức nào ở mức yếu trong chương này (cần ít nhất 3 câu mỗi đơn vị)."}
    if not phan_bo:
        co, du = divmod(so_cau, len(dv))
        ke_hoach = [{"don_vi": d["don_vi"], "nhom": "yeu", "so_cau": co + (1 if i < du else 0), "muc": "NB",
                     "ma_loi_uu_tien": [m["ma"] for m in d["ma_loi_pho_bien"]]} for i, d in enumerate(dv) if co + (1 if i < du else 0) > 0]
    ds = luyen_tap_service.chon_cau_luyen_tap(lop_so, chuong_so, ke_hoach, set())
    if len(ds) < 3:
        return {"success": False, "message": "Ngân hàng chưa đủ câu cho các đơn vị yếu của lớp trong chương này "
                                             "(ngân hàng cần được mã hoá câu theo đơn vị kiến thức)."}
    tieu_de = f"Ôn tập theo lỗi của lớp - chương {chuong_so}"
    try:
        result = generate_exam_tu_danh_sach(lop_so, tieu_de, "teacher", ds)
    except AssembleError as e:
        raise HTTPException(400, detail=str(e))
    de_id = history_service.luu_de_da_sinh(
        user_id=user.id, conversation_id=str(uuid.uuid4()), lop=lop_so, role="teacher",
        loai_he_so="LuyenTap", ki_thi=None, pham_vi_chuong=str(chuong_so),
        blueprint={"tieu_de": tieu_de, "on_theo_loi_lop": True, "khoi": payload.khoi, "lop_hoc": payload.lop, "ke_hoach": ke_hoach,
                   "cho_phep_thieu": True, "canh_bao_ngoai_yccd": result.get("canh_bao_ngoai_yccd") or []},
    )
    if not de_id:
        raise HTTPException(500, "Đã sinh được đề nhưng chưa lưu được. Thầy/cô thử lại nhé.")
    history_service.luu_file_de(de_id, "de", result["pdf_path"])
    history_service.luu_file_de(de_id, "tex", result["tex_path"])
    if result.get("pdf_loigiai_path"):
        history_service.luu_file_de(de_id, "loigiai", result["pdf_loigiai_path"])
    if result.get("dap_an_json_path"):
        history_service.luu_file_de(de_id, "dapan_json", result["dap_an_json_path"])
    if result.get("cho_bien_dich"):
        from app.routers.exam import _bien_dich_nen_de_hoc_sinh
        _bien_dich_nen_de_hoc_sinh(result["tex_path"])
    return {"success": True, "de_id": de_id, "tieu_de": tieu_de, "ke_hoach": ke_hoach, "so_cau_da_sinh": result.get("so_cau_da_sinh"),
            "url_giao": "/gv/de-da-tao"}
