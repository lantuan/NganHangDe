"""Bo loc trang thong ke GV: loai de, bai giao, chuong (khong can Supabase that)."""
import sys, types
from unittest.mock import MagicMock

sys.modules.setdefault("app.core.supabase", types.SimpleNamespace(supabase_admin=MagicMock(), supabase=MagicMock()))
from app.services import history_service as h  # noqa: E402


class _Q:
    def __init__(self, data):
        self.data = data
    def select(self, *a, **k): return self
    def order(self, *a, **k): return self
    def range(self, *a, **k): return self
    def in_(self, *a, **k): return self
    def eq(self, *a, **k): return self
    def execute(self): return types.SimpleNamespace(data=self.data)


def _gia(monkeypatch):
    ct = lambda ch: [{"chuong": ch, "bai": 1, "dung_sai_hoac_diem": True}]
    hist = [
        {"student_id": "s1", "diem": 5, "chi_tiet_bai_lam": ct(4), "created_at": "3", "de_thi_id": "cd", "bai_giao_id": "bg1"},
        {"student_id": "s1", "diem": 6, "chi_tiet_bai_lam": ct(3), "created_at": "2", "de_thi_id": "hs1", "bai_giao_id": None},
        {"student_id": "s2", "diem": 7, "chi_tiet_bai_lam": ct(4), "created_at": "1", "de_thi_id": "hs23", "bai_giao_id": "bg2"},
    ]
    de = [{"id": "cd", "loai_he_so": "HeSo2_HeSo3", "blueprint": {"chan_doan": "L10_C4"}},
          {"id": "hs1", "loai_he_so": "HeSo1", "blueprint": None},
          {"id": "hs23", "loai_he_so": "HeSo2_HeSo3", "blueprint": None}]
    pf = [{"id": "s1", "ho_ten": "A", "khoi": "10", "lop": "C9"}, {"id": "s2", "ho_ten": "B", "khoi": "10", "lop": "C9"}]
    bang = {"exam_history": hist, "de_da_sinh": de, "profiles": pf}
    monkeypatch.setattr(h, "supabase", types.SimpleNamespace(table=lambda n: _Q(bang[n])))


def test_loai(monkeypatch):
    _gia(monkeypatch)
    assert len(h.lay_thong_ke_nang_luc(loai="chan_doan")) == 1
    assert len(h.lay_thong_ke_nang_luc(loai="heso1")) == 1
    assert len(h.lay_thong_ke_nang_luc(loai="heso23")) == 1
    assert len(h.lay_thong_ke_nang_luc()) == 3


def test_bai_giao_va_chuong(monkeypatch):
    _gia(monkeypatch)
    assert [r["student_id"] for r in h.lay_thong_ke_nang_luc(bai_giao_id="bg2")] == ["s2"]
    assert len(h.lay_thong_ke_nang_luc(chuong_so=4)) == 2
    assert len(h.lay_thong_ke_nang_luc(loai="chan_doan", chuong_so=3)) == 0
