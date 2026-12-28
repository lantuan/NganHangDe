"""Lời nhắn soạn dạng cho Gemini (cô Lan 28/12/2026): một nút chép + mở Gemini, thay Gem đã bị Google ngừng."""
import re

import pytest

from app.services import soan_dang_service as S
from tests.test_gui_dang_28_10 import _client


def test_loi_nhan_moi_bai_moi_loai():
    ds = S.danh_sach_bai()
    assert {c["lop"] for c in ds} == {10, 11, 12}
    for c in ds:
        for ma, so, ten in c["bai"]:
            for loai, ten_loai in S.LOAI_CAU.items():
                v = S.loi_nhan(ma, loai)
                assert v.endswith("Đề bài:\n") and "Bài %d. %s. Loại câu cần viết: %s." % (so, ten, ten_loai) in v
                assert "L%d_C%d_" % (c["lop"], c["chuong"]) in v.split("DANH MỤC ID - ")[1]
                assert "TÀI LIỆU KÈM THEO" not in v and not re.search(r"\bGem\b", v)
                assert len(v) < 60_000, (ma, loai, len(v))


def test_ham_mau_dung_loai():
    assert "_MC_X_01" in S.ham_mau("MC_SA") and "_SA_X_01" in S.ham_mau("MC_SA") and "_TF_" not in S.ham_mau("MC_SA")
    assert "_TF_X_01" in S.ham_mau("TF") and "_TL_X_01" in S.ham_mau("TL")


def test_sai_ma():
    for ma, loai in (("", "TF"), ("10-3-99", "TF"), ("10-3-6", "XX"), ("9-1-1", "TF"), ("../x", "TF")):
        with pytest.raises(ValueError):
            S.loi_nhan(ma, loai)


def test_trang_va_duong_dan(monkeypatch):
    c = _client(monkeypatch, "gv@x")
    for ngon_ngu in ("vi", "en"):
        c.cookies.set("lang", ngon_ngu)
        t = c.get("/gv/gui-dang").text
        assert 'value="10-3-6"' in t and 'href="https://gemini.google.com/app"' in t
        assert r"/PHI\u1EBEU G\u1EECI DUY\u1EC6T/i" in t                # bản tiếng Anh không làm hỏng phần tự tách
        j = c.get("/gv/gui-dang/loi-nhan", params={"bai": "10-3-6", "loai": "MC_SA"}).json()
        assert j["van_ban"] == S.loi_nhan("10-3-6", "MC_SA")            # lời nhắn luôn là tiếng Việt, không bị dịch
    assert c.get("/gv/gui-dang/loi-nhan", params={"bai": "x"}).status_code == 400
