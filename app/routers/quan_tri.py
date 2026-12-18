"""
DANH SACH LOP + CHUC NANG QUAN TRI (them 2026-12-18, co Lan yeu cau).

  GET  /gv/lop/{khoi}/{lop}                       - danh sach hoc sinh cua lop
                                                    (quan_tri: moi lop; giao_vien: lop minh phu trach)
  GET  /gv/quan-tri/tim?q=...&chua_lop=1          - [quan_tri] tim tai khoan theo ten/email, hoac em chua co lop
  POST /gv/quan-tri/gan-lop                       - [quan_tri] gan / bo giao vien phu trach lop
  POST /gv/quan-tri/tai-khoan/{uid}/reset-mat-khau - [quan_tri] dat MAT KHAU TAM (hien 1 lan)
  POST /gv/quan-tri/tai-khoan/{uid}/sua           - [quan_tri] doi ho ten / khoi / lop
  POST /gv/quan-tri/tai-khoan/{uid}/khoa          - [quan_tri] khoa / mo khoa dang nhap

Tai khoan dung email KHONG THAT thi khong "Quen mat khau" bang email duoc:
hoc sinh lien he quan tri vien, quan tri vien dat mat khau tam o day roi
gui lai cho em, em vao /cai-dat de tu doi.

MOI route goi yeu_cau_giao_vien / yeu_cau_quan_tri o dong dau tien
(chan o TANG SERVER). Khong AI. Mat khau tam KHONG bao gio ghi vao log.
"""

import io
import secrets
from urllib.parse import quote
from datetime import datetime, timezone

from fastapi import APIRouter, Request, Form
from fastapi.responses import HTMLResponse, JSONResponse, RedirectResponse, Response
from fastapi.templating import Jinja2Templates

from app.core.deps import get_current_user, yeu_cau_giao_vien, yeu_cau_quan_tri, lay_vai_tro
from app.core.lop_config import DANH_SACH_LOP
from app.core.supabase import supabase_admin as supabase
from app.services import classroom_service, profile_service

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")

# Bo cac ky tu de nham (0/O, 1/l/I) cho de doc qua dien thoai/Zalo.
_KY_TU_MK = "abcdefghjkmnpqrstuvwxyzABCDEFGHJKLMNPQRSTUVWXYZ23456789"
_COT = "id, email, ho_ten, khoi, lop, vai_tro, dong_y_chia_se"


def _ngu_canh_chung(user) -> dict:
    return {"email_dang_nhap": getattr(user, "email", None)}


def _lop_hop_le(khoi: str, lop: str) -> bool:
    return lop in DANH_SACH_LOP.get(str(khoi), [])


def _sach(q: str) -> str:
    """Bo ky tu lam hong cu phap loc PostgREST (, ( ) * % ...)."""
    return "".join(c for c in (q or "") if c not in ",()*%\\\"'").strip()[:60]


def _tai_khoan_bi_khoa() -> set:
    """Tap id tai khoan dang bi khoa (banned_until o tuong lai). Loi -> tap rong."""
    ket = set()
    try:
        bay_gio = datetime.now(timezone.utc)
        for u in supabase.auth.admin.list_users(page=1, per_page=1000):
            b = getattr(u, "banned_until", None)
            if b and (b if b.tzinfo else b.replace(tzinfo=timezone.utc)) > bay_gio:
                ket.add(u.id)
    except Exception as e:
        print("LOI DOC TRANG THAI KHOA:", e)
    return ket


def _ds_giao_vien() -> list:
    try:
        r = (supabase.table("profiles").select("id, email, ho_ten, vai_tro")
             .in_("vai_tro", ["giao_vien", "quan_tri"]).order("email").execute())
        return r.data or []
    except Exception as e:
        print("LOI DOC DS GIAO VIEN:", e)
        return []


def _lay_ho_so(uid: str) -> dict | None:
    try:
        r = supabase.table("profiles").select(_COT).eq("id", uid).single().execute()
        return r.data
    except Exception as e:
        print("LOI DOC HO SO:", e)
        return None


def _them_khoa(ds: list) -> list:
    bi_khoa = _tai_khoan_bi_khoa()
    for h in ds:
        h["bi_khoa"] = h["id"] in bi_khoa
    return ds


def _trang(request, user, tieu_de, ds, khoi="", lop="", q="", chua_lop=False, la_quan_tri=False):
    return templates.TemplateResponse(
        request=request,
        name="teacher/lop_hoc_sinh.html",
        context={
            **_ngu_canh_chung(user),
            "tieu_de": tieu_de, "hoc_sinh": ds, "khoi": khoi, "lop": lop,
            "q": q, "chua_lop": chua_lop, "la_quan_tri": la_quan_tri,
            "danh_sach_lop": DANH_SACH_LOP,
        },
    )


@router.get("/gv/lop/{khoi}/{lop}", response_class=HTMLResponse)
def hoc_sinh_cua_lop(request: Request, khoi: str, lop: str):
    user = get_current_user(request)
    chan = yeu_cau_giao_vien(request, user)
    if chan is not None:
        return chan
    la_quan_tri = lay_vai_tro(request, user) == "quan_tri"
    if not _lop_hop_le(khoi, lop):
        return RedirectResponse("/gv/lop", status_code=303)
    # Giao vien thuong chi xem lop minh phu trach.
    if not la_quan_tri and classroom_service.lay_giao_vien_cua_lop(khoi, lop) != user.id:
        from fastapi import HTTPException
        raise HTTPException(status_code=403, detail="Ban khong phu trach lop nay.")
    try:
        r = (supabase.table("profiles").select(_COT).eq("khoi", khoi).eq("lop", lop)
             .eq("vai_tro", "hoc_sinh").order("ho_ten").execute())
        ds = r.data or []
    except Exception as e:
        print("LOI DOC DS LOP:", e)
        ds = []
    if la_quan_tri:
        ds = _them_khoa(ds)
    return _trang(request, user, f"Lớp {khoi}{lop}", ds, khoi, lop, la_quan_tri=la_quan_tri)


@router.get("/gv/quan-tri/tim", response_class=HTMLResponse)
def tim_tai_khoan(request: Request, q: str = "", chua_lop: int = 0):
    user = get_current_user(request)
    chan = yeu_cau_quan_tri(request, user)
    if chan is not None:
        return chan
    q = _sach(q)
    try:
        tr = supabase.table("profiles").select(_COT)
        if chua_lop:
            tr = tr.eq("vai_tro", "hoc_sinh").or_("khoi.is.null,lop.is.null,khoi.eq.,lop.eq.")
        elif q:
            tr = tr.or_(f"email.ilike.%{q}%,ho_ten.ilike.%{q}%")
        else:
            return _trang(request, user, "Tìm tài khoản", [], q=q, la_quan_tri=True)
        ds = tr.order("ho_ten").limit(200).execute().data or []
    except Exception as e:
        print("LOI TIM TAI KHOAN:", e)
        ds = []
    titel = "Học sinh chưa có lớp" if chua_lop else f"Kết quả tìm “{q}”"
    return _trang(request, user, titel, _them_khoa(ds), q=q, chua_lop=bool(chua_lop), la_quan_tri=True)


@router.post("/gv/quan-tri/gan-lop")
def gan_lop(request: Request, khoi: str = Form(...), lop: str = Form(...), user_id: str = Form("")):
    user = get_current_user(request)
    chan = yeu_cau_quan_tri(request, user)
    if chan is not None:
        return chan
    if not _lop_hop_le(khoi, lop):
        return RedirectResponse("/gv/lop", status_code=303)
    try:
        if not user_id:
            supabase.table("lop_giao_vien").delete().eq("khoi", khoi).eq("lop", lop).execute()
            print(f"QUAN TRI {user.email}: BO GIAO VIEN LOP {khoi}{lop}")
        else:
            ho_so = _lay_ho_so(user_id)
            if not ho_so or ho_so.get("vai_tro") not in profile_service.VAI_TRO_GIAO_VIEN:
                return RedirectResponse("/gv/lop?loi=gv", status_code=303)
            supabase.table("lop_giao_vien").upsert(
                {"khoi": khoi, "lop": lop, "user_id": user_id}, on_conflict="khoi,lop").execute()
            print(f"QUAN TRI {user.email}: GAN LOP {khoi}{lop} CHO {ho_so.get('email')}")
    except Exception as e:
        print("LOI GAN LOP:", e)
        return RedirectResponse("/gv/lop?loi=luu", status_code=303)
    return RedirectResponse("/gv/lop?ok=1", status_code=303)


def _dich_hop_le(user, uid: str):
    """(ho_so, None) neu quan tri duoc phep tac dong len tai khoan uid, nguoc lai (None, JSONResponse loi)."""
    ho_so = _lay_ho_so(uid)
    if not ho_so:
        return None, JSONResponse({"ok": False, "thong_bao": "Không tìm thấy tài khoản."}, status_code=404)
    if ho_so.get("id") == user.id or ho_so.get("vai_tro") == "quan_tri":
        return None, JSONResponse({"ok": False, "thong_bao": "Không thao tác lên tài khoản quản trị."}, status_code=403)
    return ho_so, None


@router.post("/gv/quan-tri/tai-khoan/{uid}/reset-mat-khau")
def reset_mat_khau(request: Request, uid: str):
    user = get_current_user(request)
    chan = yeu_cau_quan_tri(request, user)
    if chan is not None:
        return chan
    ho_so, loi = _dich_hop_le(user, uid)
    if loi:
        return loi
    mat_khau_tam = "".join(secrets.choice(_KY_TU_MK) for _ in range(8))
    try:
        supabase.auth.admin.update_user_by_id(uid, {"password": mat_khau_tam})
    except Exception as e:
        print("LOI DAT MAT KHAU TAM:", type(e), e)
        return JSONResponse({"ok": False, "thong_bao": "Không đặt được mật khẩu, thử lại sau."}, status_code=500)
    # Chi ghi email, TUYET DOI khong ghi mat khau.
    print(f"QUAN TRI {user.email}: DAT MAT KHAU TAM CHO {ho_so.get('email')}")
    return {"ok": True, "email": ho_so.get("email"), "ho_ten": ho_so.get("ho_ten"), "mat_khau_tam": mat_khau_tam}


@router.post("/gv/quan-tri/tai-khoan/{uid}/sua")
def sua_tai_khoan(request: Request, uid: str, ho_ten: str = Form(...), khoi: str = Form(""), lop: str = Form("")):
    user = get_current_user(request)
    chan = yeu_cau_quan_tri(request, user)
    if chan is not None:
        return chan
    ho_so, loi = _dich_hop_le(user, uid)
    if loi:
        return loi
    ho_ten = " ".join(ho_ten.split())[:100]
    if not ho_ten:
        return JSONResponse({"ok": False, "thong_bao": "Họ tên không được để trống."}, status_code=400)
    if (khoi or lop) and not _lop_hop_le(khoi, lop):
        return JSONResponse({"ok": False, "thong_bao": "Khối/lớp không hợp lệ."}, status_code=400)
    try:
        supabase.table("profiles").update(
            {"ho_ten": ho_ten, "khoi": khoi or None, "lop": lop or None}).eq("id", uid).execute()
    except Exception as e:
        print("LOI SUA TAI KHOAN:", e)
        return JSONResponse({"ok": False, "thong_bao": "Không lưu được."}, status_code=500)
    print(f"QUAN TRI {user.email}: SUA {ho_so.get('email')} -> {ho_ten} / {khoi}{lop}")
    return {"ok": True}


@router.post("/gv/quan-tri/tai-khoan/{uid}/khoa")
def khoa_tai_khoan(request: Request, uid: str, khoa: int = Form(...)):
    user = get_current_user(request)
    chan = yeu_cau_quan_tri(request, user)
    if chan is not None:
        return chan
    ho_so, loi = _dich_hop_le(user, uid)
    if loi:
        return loi
    try:
        supabase.auth.admin.update_user_by_id(uid, {"ban_duration": "876000h" if khoa else "none"})
    except Exception as e:
        print("LOI KHOA TAI KHOAN:", type(e), e)
        return JSONResponse({"ok": False, "thong_bao": "Không thực hiện được."}, status_code=500)
    print(f"QUAN TRI {user.email}: {'KHOA' if khoa else 'MO KHOA'} {ho_so.get('email')}")
    return {"ok": True, "bi_khoa": bool(khoa)}


# ======================================================
# XUAT EXCEL (18/12/2026): chi gom ho ten, email, khoi, lop, dong y chia se.
# KHONG co mat khau (he thong khong luu mat khau doc duoc).
# ======================================================
def _xlsx(cac_sheet: dict) -> bytes:
    """cac_sheet: {ten_sheet: [dong profiles]} -> noi dung .xlsx"""
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment
    wb = Workbook()
    wb.remove(wb.active)
    tieu_de = ["STT", "Họ tên", "Email", "Khối", "Lớp", "Chia sẻ dữ liệu"]
    dong_y = {True: "Đã đồng ý", False: "Không đồng ý"}
    for ten, ds in cac_sheet.items():
        ws = wb.create_sheet(("".join(c for c in ten if c not in "[]:*?/\\") or "Sheet")[:31])
        ws.append(tieu_de)
        for c in ws[1]:
            c.font = Font(bold=True)
            c.fill = PatternFill("solid", fgColor="D9E1F2")
            c.alignment = Alignment(horizontal="center")
        for i, h in enumerate(ds, 1):
            ws.append([i, h.get("ho_ten") or "", h.get("email") or "", h.get("khoi") or "",
                       h.get("lop") or "", dong_y.get(h.get("dong_y_chia_se"), "Chưa trả lời")])
        for cot, rong in zip("ABCDEF", (6, 30, 36, 8, 10, 18)):
            ws.column_dimensions[cot].width = rong
        ws.freeze_panes = "A2"
    buf = io.BytesIO()
    wb.save(buf)
    return buf.getvalue()


def _tra_xlsx(noi_dung: bytes, ten_tep: str):
    return Response(
        content=noi_dung,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": "attachment; filename*=UTF-8''" + quote(ten_tep)},
    )


def _hoc_sinh_lop(khoi: str, lop: str) -> list:
    r = (supabase.table("profiles").select(_COT).eq("khoi", khoi).eq("lop", lop)
         .eq("vai_tro", "hoc_sinh").order("ho_ten").execute())
    return r.data or []


@router.get("/gv/lop/{khoi}/{lop}/tai-excel")
def tai_excel_lop(request: Request, khoi: str, lop: str):
    user = get_current_user(request)
    chan = yeu_cau_giao_vien(request, user)
    if chan is not None:
        return chan
    la_quan_tri = lay_vai_tro(request, user) == "quan_tri"
    if not _lop_hop_le(khoi, lop):
        return RedirectResponse("/gv/lop", status_code=303)
    if not la_quan_tri and classroom_service.lay_giao_vien_cua_lop(khoi, lop) != user.id:
        from fastapi import HTTPException
        raise HTTPException(status_code=403, detail="Ban khong phu trach lop nay.")
    try:
        ds = _hoc_sinh_lop(khoi, lop)
    except Exception as e:
        print("LOI XUAT EXCEL LOP:", e)
        ds = []
    return _tra_xlsx(_xlsx({f"{khoi}{lop}": ds}), f"DanhSach_{khoi}{lop}.xlsx")


@router.get("/gv/quan-tri/tai-excel-tat-ca")
def tai_excel_tat_ca(request: Request):
    """Moi lop mot sheet (chi lop co hoc sinh) + sheet 'Chua co lop'."""
    user = get_current_user(request)
    chan = yeu_cau_quan_tri(request, user)
    if chan is not None:
        return chan
    cac = {}
    try:
        tat_ca = (supabase.table("profiles").select(_COT).eq("vai_tro", "hoc_sinh")
                  .order("ho_ten").limit(5000).execute().data or [])
    except Exception as e:
        print("LOI XUAT EXCEL TAT CA:", e)
        tat_ca = []
    for khoi, ds_lop in DANH_SACH_LOP.items():
        for lop in ds_lop:
            ds = [h for h in tat_ca if h.get("khoi") == khoi and h.get("lop") == lop]
            if ds:
                cac[f"{khoi}{lop}"] = ds
    chua = [h for h in tat_ca if not (h.get("khoi") and h.get("lop"))]
    if chua:
        cac["Chưa có lớp"] = chua
    if not cac:
        cac["Trống"] = []
    return _tra_xlsx(_xlsx(cac), "DanhSach_TatCaLop.xlsx")


@router.get("/gv/quan-tri/tai-excel-tim")
def tai_excel_tim(request: Request, q: str = "", chua_lop: int = 0):
    user = get_current_user(request)
    chan = yeu_cau_quan_tri(request, user)
    if chan is not None:
        return chan
    q = _sach(q)
    try:
        tr = supabase.table("profiles").select(_COT)
        if chua_lop:
            tr = tr.eq("vai_tro", "hoc_sinh").or_("khoi.is.null,lop.is.null,khoi.eq.,lop.eq.")
        elif q:
            tr = tr.or_(f"email.ilike.%{q}%,ho_ten.ilike.%{q}%")
        else:
            return RedirectResponse("/gv/lop", status_code=303)
        ds = tr.order("ho_ten").limit(1000).execute().data or []
    except Exception as e:
        print("LOI XUAT EXCEL TIM:", e)
        ds = []
    return _tra_xlsx(_xlsx({"Danh sách": ds}), "DanhSach_TimKiem.xlsx")


@router.post("/gv/quan-tri/lop/{khoi}/{lop}/reset-ca-lop")
def reset_ca_lop(request: Request, khoi: str, lop: str):
    """Dat mat khau tam MOI cho tung hoc sinh trong lop; tra ve file Excel
    (STT, Ho ten, Email, Mat khau tam, Ket qua). Mat khau chi co trong file
    nay, KHONG ghi log. Chi hoc_sinh cua lop; khong dong toi giao vien/quan tri."""
    user = get_current_user(request)
    chan = yeu_cau_quan_tri(request, user)
    if chan is not None:
        return chan
    if not _lop_hop_le(khoi, lop):
        return JSONResponse({"ok": False}, status_code=400)
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment
    try:
        ds = _hoc_sinh_lop(khoi, lop)
    except Exception as e:
        print("LOI DOC DS LOP:", e)
        return JSONResponse({"ok": False}, status_code=500)
    wb = Workbook()
    ws = wb.active
    ws.title = f"{khoi}{lop}"[:31]
    ws.append(["STT", "Họ tên", "Email", "Mật khẩu tạm", "Kết quả"])
    for c in ws[1]:
        c.font = Font(bold=True)
        c.fill = PatternFill("solid", fgColor="D9E1F2")
        c.alignment = Alignment(horizontal="center")
    so_ok = 0
    for i, h in enumerate(ds, 1):
        mk = "".join(secrets.choice(_KY_TU_MK) for _ in range(8))
        try:
            supabase.auth.admin.update_user_by_id(h["id"], {"password": mk})
            ws.append([i, h.get("ho_ten") or "", h.get("email") or "", mk, "Đã đặt"])
            so_ok += 1
        except Exception as e:
            print("LOI DAT MAT KHAU TAM CA LOP:", h.get("email"), type(e).__name__)
            ws.append([i, h.get("ho_ten") or "", h.get("email") or "", "", "LỖI - đặt lại riêng"])
    for cot, rong in zip("ABCDE", (6, 30, 38, 16, 22)):
        ws.column_dimensions[cot].width = rong
    ws.freeze_panes = "A2"
    buf = io.BytesIO()
    wb.save(buf)
    print(f"QUAN TRI {user.email}: DAT MAT KHAU TAM CA LOP {khoi}{lop} ({so_ok}/{len(ds)})")
    return _tra_xlsx(buf.getvalue(), f"MatKhauTam_{khoi}{lop}.xlsx")
