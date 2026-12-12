# -*- coding: utf-8 -*-
"""Kiem thu scripts/cleanup_du_lieu_cu.py bang Supabase gia. Chay: python3 tests/test_cleanup_du_lieu_cu.py"""
import importlib.util
import sys
from datetime import datetime, timezone
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("cleanup_du_lieu_cu", GOC / "scripts" / "cleanup_du_lieu_cu.py")
cl = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cl)

BAY_GIO = datetime(2026, 12, 13, 3, 0, 0, tzinfo=timezone.utc)


class _KQ:
    def __init__(self, data=None, count=0):
        self.data, self.count = data, count


class GiaTruyVan:
    def __init__(self, nhat, bang):
        self.nhat, self.bang, self.che_do, self.moc = nhat, bang, None, None

    def delete(self): self.che_do = "delete"; return self
    def select(self, *a, **k): self.che_do = "select"; return self
    def lt(self, cot, moc): self.moc = (cot, moc); return self
    def limit(self, n): return self

    def execute(self):
        self.nhat.append((self.bang, self.che_do, self.moc))
        return _KQ(data=[{"x": 1}, {"x": 2}] if self.che_do == "delete" else [], count=7)


class GiaSupabase:
    def __init__(self): self.nhat = []
    def table(self, bang): return GiaTruyVan(self.nhat, bang)


def test_moc_cat():
    assert cl.moc_cat(183, "ngay", BAY_GIO) == "2026-06-13"
    assert cl.moc_cat(3, "ngay", BAY_GIO) == "2026-12-10"
    assert cl.moc_cat(30, "tg", BAY_GIO).startswith("2026-11-13T03:00:00")


def test_che_do_thu_khong_xoa():
    sb = GiaSupabase()
    kq = cl.don_dep(sb, xoa_that=False, bay_gio=BAY_GIO)
    assert all(che_do != "delete" for _, che_do, _ in sb.nhat)
    assert set(kq) == {b for b, *_ in cl.QUY_TAC} and all(v == 7 for v in kq.values())


def test_che_do_that_xoa_dung_bang():
    sb = GiaSupabase()
    kq = cl.don_dep(sb, xoa_that=True, bay_gio=BAY_GIO)
    xoa = {b for b, che_do, _ in sb.nhat if che_do == "delete"}
    assert xoa == {"exam_history", "bai_giao", "luot_lam_bai", "gia_su_hoi_dap", "gia_su_luot", "phan_tich_luot"}
    # khong bao gio dung toi bang danh sach lop / token giao vien
    for cam in ("profiles", "classroom_roster", "classroom_oauth_gv", "lop_giao_vien"):
        assert cam not in {b for b, *_ in sb.nhat}
    assert all(v == 2 for v in kq.values())


if __name__ == "__main__":
    for ten, ham in list(globals().items()):
        if ten.startswith("test_") and callable(ham):
            ham()
            print("OK", ten)
