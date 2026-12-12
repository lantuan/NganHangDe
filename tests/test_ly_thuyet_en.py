"""Ly thuyet tieng Anh (13/12/2026): khop cau truc voi ban Viet; chi doi sang Anh khi duoc yeu cau; thieu ban Anh -> Viet."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from app.services import ly_thuyet_service as L  # noqa: E402

_DAU_VIET = re.compile(r"[àáạảãâầấậẩẫăằắặẳẵèéẹẻẽêềếệểễìíịỉĩòóọỏõôồốộổỗơờớợởỡùúụủũưừứựửữỳýỵỷỹđ]", re.I)


def _tep_dung():
    import json
    a = json.loads(L.TEP_ANH_XA.read_text(encoding="utf-8"))["anh_xa"]
    return sorted({t for b in a.values() for t in b.get("tep", [])})


def test_moi_tep_co_ban_anh_khop_cau_truc_va_khong_con_chu_viet():
    for t in _tep_dung():
        en = L.khoi_en_cua_tep(t)
        vi = L.cac_khoi_cua_tep(t)
        assert en, f"{t}: thieu/lech ban Anh"
        assert len(en) == len(vi)
        for (me, de), (_mv, dv) in zip(en, vi):
            assert len(de) == len(dv)
            assert not _DAU_VIET.search(me + "".join(de)), f"{t}: con chu Viet"


def test_tim_doan_mac_dinh_la_tieng_viet_va_en_la_tieng_anh():
    vi = L.tim_doan("L10_C1_B2", "tập rỗng là gì")
    assert vi and _DAU_VIET.search(vi[0]["noi_dung"])
    en = L.tim_doan("L10_C1_B2", "tập rỗng là gì", en=True)
    assert en and not _DAU_VIET.search(en[0]["noi_dung"] + en[0]["muc"])
    assert [d["tep"] for d in en] == [d["tep"] for d in vi]


def test_tim_doan_tu_do_va_don_vi_theo_ngon_ngu():
    vi = L.tim_doan_tu_do(10, "tập rỗng là gì")
    en = L.tim_doan_tu_do(10, "tập rỗng là gì", en=True)
    assert vi and en and not _DAU_VIET.search(en[0]["noi_dung"])
    for don_vi in L.don_vi_co_ly_thuyet():
        kv, ke = L.khoi_cho_don_vi(don_vi), L.khoi_cho_don_vi(don_vi, en=True)
        assert len(kv) == len(ke)
        assert all(not _DAU_VIET.search(k["noi_dung"]) for k in ke)


def test_thieu_ban_anh_thi_giu_tieng_viet(monkeypatch):
    monkeypatch.setattr(L, "khoi_en_cua_tep", lambda t: ())
    vi = L.tim_doan("L10_C1_B2", "tập rỗng là gì")
    assert L.sang_tieng_anh(vi) == vi


def test_nhan_lenh_theo_ngon_ngu():
    d = [{"ten_bai": "A", "muc": "B", "noi_dung": "C"}]
    assert L.thanh_van_ban_lenh(d).startswith("[Bài:")
    assert L.thanh_van_ban_lenh(d, en=True).startswith("[Lesson:")
