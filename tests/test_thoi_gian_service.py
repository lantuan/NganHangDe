# -*- coding: utf-8 -*-
"""Kiem thu app/services/thoi_gian_service.py bang Supabase gia (bo nho). Chay: python3 tests/test_thoi_gian_service.py"""
import sys
import types
import uuid
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))


class _KQ:
    def __init__(self, data): self.data = data


class Bang:
    def __init__(self, kho, ten): self.kho, self.ten = kho, ten; self.loc = []; self.sx = None; self.gh = None; self.hd = None; self.gt = None

    def select(self, *a, **k): self.hd = "select"; return self
    def eq(self, c, v): self.loc.append((c, v)); return self
    def order(self, c, desc=False): self.sx = (c, desc); return self
    def limit(self, n): self.gh = n; return self
    def insert(self, d): self.hd, self.gt = "insert", dict(d); return self
    def update(self, d): self.hd, self.gt = "update", dict(d); return self

    def execute(self):
        rows = self.kho.setdefault(self.ten, [])
        if self.hd == "insert":
            d = dict(self.gt); d.setdefault("id", str(uuid.uuid4())); d.setdefault("trang_thai", "dang_lam"); d.setdefault("cong_them", False)
            rows.append(d); return _KQ([dict(d)])
        kq = [r for r in rows if all(r.get(c) == v for c, v in self.loc)]
        if self.hd == "update":
            for r in kq: r.update(self.gt)
            return _KQ(kq)
        if self.sx:
            kq.sort(key=lambda r: str(r.get(self.sx[0])), reverse=self.sx[1])
        return _KQ([dict(r) for r in (kq[:self.gh] if self.gh else kq)])


class GiaSupabase:
    def __init__(self): self.kho = {}
    def table(self, ten): return Bang(self.kho, ten)


FAKE = GiaSupabase()
mod = types.ModuleType("app.core.supabase")
mod.supabase = FAKE
mod.supabase_admin = FAKE
sys.modules["app.core.supabase"] = mod

from app.services import thoi_gian_service as svc  # noqa: E402

HS, DE = "hs-1", "de-1"


def dat_lai(loai_he_so="HeSo1", chan_doan=False):
    FAKE.kho.clear()
    FAKE.kho["de_da_sinh"] = [{"id": DE, "loai_he_so": loai_he_so, "blueprint": {"chan_doan": "L10_C4"} if chan_doan else {}}]
    FAKE.kho["file_de"] = []


def test_luot_dau_theo_he_so():
    dat_lai("HeSo1")
    r = svc.bat_dau_luot(HS, DE)
    assert r["goc_phut"] == 45 and 44 * 60 < r["giay_con_lai"] <= 45 * 60 and r["thong_bao"] == ""
    dat_lai("HeSo2_HeSo3")
    assert svc.bat_dau_luot(HS, DE)["goc_phut"] == 90


def test_chan_doan_90_phut():
    dat_lai(None, chan_doan=True)
    assert svc.bat_dau_luot(HS, DE)["goc_phut"] == 90


def test_ghi_de_cua_giao_vien():
    dat_lai("HeSo1")
    FAKE.kho["bai_giao"] = [{"id": "bg1", "de_id": DE, "khoi": "10", "lop": "C1", "giao_vien_id": "gv", "thoi_gian_phut": 60, "tao_luc": "2026-12-13"}]
    FAKE.kho["profiles"] = [{"id": HS, "khoi": "10", "lop": "C1"}]
    r = svc.bat_dau_luot(HS, DE)
    assert r["goc_phut"] == 60
    assert FAKE.kho["luot_lam_bai"][0]["bai_giao_id"] == "bg1"


def test_lam_lai_cong_5_phut_va_khong_cong_lan_hai():
    dat_lai("HeSo2_HeSo3")
    r1 = svc.bat_dau_luot(HS, DE)
    # gia lap: luot dau chi con 40 phut roi mat mang
    FAKE.kho["luot_lam_bai"][0]["han_nop"] = (datetime.now(timezone.utc) + timedelta(minutes=40)).isoformat()
    r2 = svc.bat_dau_luot(HS, DE)
    assert r2["luot_id"] != r1["luot_id"] and 44 * 60 < r2["giay_con_lai"] <= 45 * 60 and "5 phút" in r2["thong_bao"]
    assert FAKE.kho["luot_lam_bai"][0]["trang_thai"] == "bi_gian_doan"
    # tai lai trang lan nua: giu nguyen luot, khong cong them
    r3 = svc.bat_dau_luot(HS, DE)
    assert r3["luot_id"] == r2["luot_id"] and r3["giay_con_lai"] <= r2["giay_con_lai"] and r3["thong_bao"] == ""
    assert len(FAKE.kho["luot_lam_bai"]) == 2


def test_nop_xong_thi_luot_moi_day_du():
    dat_lai("HeSo1")
    r1 = svc.bat_dau_luot(HS, DE)
    assert svc.danh_dau_da_nop(HS, DE) is True
    assert svc.danh_dau_da_nop(HS, DE) is False        # da nop roi
    r2 = svc.bat_dau_luot(HS, DE)
    assert r2["luot_id"] != r1["luot_id"] and 44 * 60 < r2["giay_con_lai"] <= 45 * 60


def test_con_lai_dung_nguoi():
    dat_lai("HeSo1")
    r = svc.bat_dau_luot(HS, DE)
    assert svc.con_lai(HS, r["luot_id"])["giay_con_lai"] > 0
    assert svc.con_lai("nguoi-khac", r["luot_id"]) is None


if __name__ == "__main__":
    for ten, ham in list(globals().items()):
        if ten.startswith("test_") and callable(ham):
            ham()
            print("OK", ten)
