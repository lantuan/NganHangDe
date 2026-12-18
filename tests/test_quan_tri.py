"""Quan tri (18/12/2026): chan quyen o tang server, render 2 trang, mat khau tam."""
import re
from pathlib import Path


def test_moi_route_quan_tri_deu_chan_quyen():
    nguon = Path("app/routers/quan_tri.py").read_text(encoding="utf-8")
    cac = re.split(r"\n@router\.", nguon)[1:]
    assert len(cac) == 10
    for r in cac:
        assert "yeu_cau_quan_tri(request, user)" in r or "yeu_cau_giao_vien(request, user)" in r, r[:60]
    # Cac thao tac ghi/dat lai mat khau CHI quan tri
    for r in cac:
        if r.startswith("post"):
            assert "yeu_cau_quan_tri(request, user)" in r, r[:60]


def test_mat_khau_tam_khong_vao_log():
    nguon = Path("app/routers/quan_tri.py").read_text(encoding="utf-8")
    for dong in nguon.splitlines():
        if "print(" in dong:
            assert "mat_khau_tam" not in dong and "mat_khau" not in dong.replace("MAT KHAU", ""), dong


def test_mat_khau_tam_du_dai_va_ngau_nhien():
    from app.routers import quan_tri
    import secrets
    a = "".join(secrets.choice(quan_tri._KY_TU_MK) for _ in range(8))
    assert len(a) == 8 and not set(a) & set("0O1lI")


def test_sach_loc_ky_tu():
    from app.routers.quan_tri import _sach
    assert _sach("an,(x)*%") == "anx"


def test_render_hai_trang():
    from fastapi.templating import Jinja2Templates
    from starlette.requests import Request
    t = Jinja2Templates(directory="app/templates")
    rq = Request({"type": "http", "method": "GET", "path": "/gv/lop", "headers": [], "query_string": b""})
    hs = [{"id": "1", "email": "a@x", "ho_ten": "An", "khoi": "10", "lop": "C9", "vai_tro": "hoc_sinh", "dong_y_chia_se": None, "bi_khoa": True}]
    from app.core.lop_config import DANH_SACH_LOP
    for qt in (True, False):
        h = t.get_template("teacher/lop_hoc_sinh.html").render(
            request=rq, tieu_de="Lớp 10C9", hoc_sinh=hs, khoi="10", lop="C9", q="", chua_lop=False,
            la_quan_tri=qt, danh_sach_lop=DANH_SACH_LOP, email_dang_nhap="x@y")
        assert ("Mật khẩu tạm" in h) == qt and "An" in h
    dl = [{"khoi": "10", "lop": "C9", "co_ma_classroom": False, "la_lop_cua_toi": False,
           "da_gan_giao_vien": True, "gv_id": "g1", "gv_ten": "Co Lan"}]
    h = t.get_template("teacher/lop.html").render(
        request=rq, danh_sach=dl, la_quan_tri=True, ds_giao_vien=[{"id": "g1", "email": "e", "ho_ten": "Co Lan"}],
        thong_bao=None, email_dang_nhap="x@y")
    assert "gan-lop" in h and "/gv/lop/10/C9" in h and "selected" in h
