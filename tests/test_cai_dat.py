"""Cai dat tai khoan (16/12/2026): nhan biet tai khoan co mat khau + khoa gia su khi chua dong y chia se."""
from types import SimpleNamespace as NS

from app.routers.cai_dat import co_dang_nhap_mat_khau
from app.services import profile_service


def test_tai_khoan_mat_khau_hien_muc_doi():
    assert co_dang_nhap_mat_khau(NS(app_metadata={"provider": "email", "providers": ["email"]}, identities=[]))


def test_tai_khoan_chi_google_khong_co_mat_khau():
    assert not co_dang_nhap_mat_khau(NS(app_metadata={"provider": "google", "providers": ["google"]}, identities=[]))


def test_tai_khoan_lien_ket_ca_hai_van_doi_duoc():
    assert co_dang_nhap_mat_khau(NS(app_metadata={"providers": ["google", "email"]}, identities=[]))


def test_khoa_gia_su(monkeypatch):
    monkeypatch.setattr(profile_service, "la_giao_vien", lambda uid: uid == "gv")
    monkeypatch.setattr(profile_service, "lay_dong_y", lambda uid: {"a": True, "b": False}.get(uid))
    assert profile_service.gia_su_bi_khoa("b") is True        # khong dong y
    assert profile_service.gia_su_bi_khoa("c") is True        # chua tra loi
    assert profile_service.gia_su_bi_khoa("a") is False       # dong y
    assert profile_service.gia_su_bi_khoa("gv") is False      # giao vien khong bi khoa
