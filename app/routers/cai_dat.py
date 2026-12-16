"""
CAI DAT TAI KHOAN (16/12/2026, co Lan yeu cau) - docs/16_CHANGELOG.md, docs/21_TAI_KHOAN_GIAO_VIEN.md.

  GET  /cai-dat                   - trang cai dat (ai dang dang nhap cung vao duoc)
  POST /cai-dat/chia-se           - bat/tat "dong y chia se ho ten + ket qua bai lam" (hoc sinh)
  POST /cai-dat/doi-mat-khau      - doi mat khau, CHI cho tai khoan co dang nhap bang mat khau (email)

Tai khoan dang ky bang Google (khong co mat khau) khong hien muc doi mat khau va may chu cung tu choi (khong chi an
trong giao dien). Doi mat khau phai nhap dung mat khau hien tai; mat khau moi duoc ghi bang khoa service_role
(supabase_admin.auth.admin) - KHONG dung phien dang nhap cua trinh duyet.
"""
from fastapi import APIRouter, Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from starlette.concurrency import run_in_threadpool

from app.core.deps import get_current_user
from app.core.supabase import supabase_admin
from app.services import profile_service, supabase_service

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")

MAT_KHAU_TOI_THIEU = 6          # bang quy dinh mac dinh cua Supabase va trang /reset-password

_THONG_BAO = {
    "mk_ok": ("ok", "Đã đổi mật khẩu. Lần đăng nhập sau dùng mật khẩu mới."),
    "chiase_bat": ("ok", "Đã bật chia sẻ họ tên và kết quả bài làm. Chức năng hỏi thầy/cô AI đã mở."),
    "chiase_tat": ("ok", "Đã tắt chia sẻ. Bạn vẫn dùng web bình thường, nhưng chức năng hỏi thầy/cô AI bị khóa."),
    "mk_cu_sai": ("loi", "Mật khẩu hiện tại không đúng."),
    "mk_khop": ("loi", "Hai ô mật khẩu mới không khớp nhau."),
    "mk_ngan": ("loi", "Mật khẩu mới cần ít nhất %d ký tự." % MAT_KHAU_TOI_THIEU),
    "mk_trung": ("loi", "Mật khẩu mới phải khác mật khẩu hiện tại."),
    "mk_khong_co": ("loi", "Tài khoản này đăng nhập bằng Google nên không có mật khẩu để đổi."),
    "mk_loi": ("loi", "Chưa đổi được mật khẩu, thử lại sau ít phút."),
    "luu_loi": ("loi", "Chưa lưu được lựa chọn, thử lại sau ít phút."),
}


def co_dang_nhap_mat_khau(user) -> bool:
    """True nếu tai khoan co danh tinh dang nhap 'email' (mat khau). Tai khoan chi dang nhap Google thi False."""
    md = getattr(user, "app_metadata", None) or {}
    ds = list(md.get("providers") or [])
    if md.get("provider"):
        ds.append(md["provider"])
    ds += [getattr(i, "provider", None) for i in (getattr(user, "identities", None) or [])]
    return "email" in ds


def _ten_hien_thi(user) -> str:
    md = getattr(user, "user_metadata", None) or {}
    return md.get("fullname") or md.get("full_name") or md.get("name") or user.email


@router.get("/cai-dat", response_class=HTMLResponse)
def cai_dat_page(request: Request, kq: str | None = None):
    user = get_current_user(request)
    if user is None:
        return RedirectResponse("/login", status_code=303)
    la_gv = profile_service.la_giao_vien(user.id)
    loai, noi_dung = _THONG_BAO.get(kq or "", (None, None))
    return templates.TemplateResponse(
        request=request,
        name="auth/cai_dat.html",
        context={
            "email": user.email,
            "ten": _ten_hien_thi(user),
            "la_giao_vien": la_gv,
            "co_mat_khau": co_dang_nhap_mat_khau(user),
            "dong_y": profile_service.lay_dong_y(user.id) is True,
            "loai_tb": loai,
            "tb": noi_dung,
            "mat_khau_toi_thieu": MAT_KHAU_TOI_THIEU,
        },
    )


@router.post("/cai-dat/chia-se")
def cai_dat_chia_se(request: Request, dong_y_chia_se: str | None = Form(default=None)):
    user = get_current_user(request)
    if user is None:
        return RedirectResponse("/login", status_code=303)
    dong_y = dong_y_chia_se == "1"
    if not profile_service.dat_dong_y(user.id, dong_y):
        return RedirectResponse("/cai-dat?kq=luu_loi", status_code=303)
    return RedirectResponse("/cai-dat?kq=" + ("chiase_bat" if dong_y else "chiase_tat"), status_code=303)


@router.post("/cai-dat/doi-mat-khau")
def cai_dat_doi_mat_khau(
    request: Request,
    mat_khau_cu: str = Form(...),
    mat_khau_moi: str = Form(...),
    nhap_lai: str = Form(...),
):
    user = get_current_user(request)
    if user is None:
        return RedirectResponse("/login", status_code=303)

    def ve(kq: str):
        return RedirectResponse("/cai-dat?kq=" + kq, status_code=303)

    if not co_dang_nhap_mat_khau(user):
        return ve("mk_khong_co")
    if mat_khau_moi != nhap_lai:
        return ve("mk_khop")
    if len(mat_khau_moi) < MAT_KHAU_TOI_THIEU:
        return ve("mk_ngan")
    if mat_khau_moi == mat_khau_cu:
        return ve("mk_trung")

    # Xac minh mat khau hien tai (cung cach trang /login dang lam)
    try:
        r = supabase_service.sign_in(email=user.email, password=mat_khau_cu)
        if r.user is None or r.user.id != user.id:
            return ve("mk_cu_sai")
    except Exception:
        return ve("mk_cu_sai")

    try:
        supabase_admin.auth.admin.update_user_by_id(user.id, {"password": mat_khau_moi})
    except Exception as e:
        print("LOI DOI MAT KHAU:", type(e), e)
        return ve("mk_loi")
    print("DA DOI MAT KHAU:", user.email)          # chi ghi email, tuyet doi khong ghi mat khau
    return ve("mk_ok")
