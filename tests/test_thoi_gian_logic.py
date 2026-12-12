# -*- coding: utf-8 -*-
"""Kiem thu logic thoi gian lam bai (app/services/thoi_gian_logic.py).

Chay: python3 tests/test_thoi_gian_logic.py
"""
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.services import thoi_gian_logic as tg

UTC = timezone.utc


def test_thoi_gian_goc():
    assert tg.thoi_gian_goc_phut("HeSo1") == 45
    assert tg.thoi_gian_goc_phut("HeSo2_HeSo3") == 90
    assert tg.thoi_gian_goc_phut(None, la_chan_doan=True) == 90
    assert tg.thoi_gian_goc_phut("HeSo1", la_chan_doan=True) == 90          # chan doan luon 90
    assert tg.thoi_gian_goc_phut(None) == 45                                # khong co he so -> mac dinh
    assert tg.thoi_gian_goc_phut("HeSo1", ghi_de_phut=60) == 60             # giao vien ghi de
    assert tg.thoi_gian_goc_phut("HeSo1", ghi_de_phut="abc") == 45          # ghi de sai -> bo qua
    assert tg.thoi_gian_goc_phut("HeSo1", ghi_de_phut=0) == 45
    assert tg.thoi_gian_goc_phut("HeSo1", ghi_de_phut=100000) == 45


def test_luot_dau_khong_cong_them():
    r = tg.thoi_gian_luot_moi(90)
    assert r["giay"] == 90 * 60 and not r["cong_them"] and r["thong_bao"] == ""


def test_lam_lai_cong_5_phut():
    r = tg.thoi_gian_luot_moi(90, con_lai_giay_luot_truoc=40 * 60)         # con 40 -> 45 phut
    assert r["giay"] == 45 * 60 and r["cong_them"] and not r["bi_chan_boi_goc"]
    assert "5 phút" in r["thong_bao"] and "45 phút" in r["thong_bao"]


def test_lam_lai_khong_vuot_goc():
    r = tg.thoi_gian_luot_moi(90, con_lai_giay_luot_truoc=88 * 60)         # 88 + 5 = 93 > 90 -> 90
    assert r["giay"] == 90 * 60 and r["bi_chan_boi_goc"]
    assert "thời gian gốc" in r["thong_bao"]
    r2 = tg.thoi_gian_luot_moi(45, con_lai_giay_luot_truoc=40 * 60)         # 40 + 5 = 45 = goc: khong bi chan
    assert r2["giay"] == 45 * 60 and not r2["bi_chan_boi_goc"]


def test_lam_lai_het_gio_van_duoc_5_phut():
    r = tg.thoi_gian_luot_moi(45, con_lai_giay_luot_truoc=0)
    assert r["giay"] == 5 * 60
    r2 = tg.thoi_gian_luot_moi(45, con_lai_giay_luot_truoc=-30)             # am -> coi la 0
    assert r2["giay"] == 5 * 60


def test_con_lai_va_han_nop():
    bd = datetime(2026, 12, 13, 8, 0, 0, tzinfo=UTC)
    han = tg.han_nop_luot(bd, 45 * 60)
    assert han == bd + timedelta(minutes=45)
    assert tg.giay_con_lai(han, bd + timedelta(minutes=30)) == 15 * 60
    assert tg.giay_con_lai(han, bd + timedelta(minutes=50)) == 0            # qua han -> 0
    assert tg.giay_con_lai(None, bd) == 0


def test_quyet_dinh_luot():
    bd = datetime(2026, 12, 13, 8, 0, 0, tzinfo=UTC)
    # chua co luot / luot truoc da nop -> day du
    assert tg.quyet_dinh_luot(None, 90, bd)["thoi_gian"]["giay"] == 90 * 60
    r = tg.quyet_dinh_luot({"han_nop": bd, "trang_thai": "da_nop", "cong_them": False}, 45, bd)
    assert r["hanh_dong"] == "tao" and r["thoi_gian"]["giay"] == 45 * 60
    # luot dang do, quay lai lan dau: con 30 phut -> 35 phut
    cu = {"han_nop": bd + timedelta(minutes=30), "trang_thai": "dang_lam", "cong_them": False}
    r = tg.quyet_dinh_luot(cu, 90, bd)
    assert r["hanh_dong"] == "tao_lai" and r["thoi_gian"]["giay"] == 35 * 60 and r["con_lai_giay"] == 30 * 60
    # da qua han, chua cong them: 0 + 5 phut
    cu_het = {"han_nop": bd - timedelta(minutes=10), "trang_thai": "dang_lam", "cong_them": False}
    assert tg.quyet_dinh_luot(cu_het, 90, bd)["thoi_gian"]["giay"] == 5 * 60
    # da duoc cong 5 phut roi: tai lai trang khong cong them nua, giu han cu
    da_cong = {"han_nop": bd + timedelta(minutes=20), "trang_thai": "dang_lam", "cong_them": True}
    r = tg.quyet_dinh_luot(da_cong, 90, bd)
    assert r["hanh_dong"] == "tiep_tuc" and r["con_lai_giay"] == 20 * 60
    het = {"han_nop": bd - timedelta(minutes=1), "trang_thai": "dang_lam", "cong_them": True}
    assert tg.quyet_dinh_luot(het, 90, bd)["con_lai_giay"] == 0


if __name__ == "__main__":
    for ten, ham in list(globals().items()):
        if ten.startswith("test_") and callable(ham):
            ham()
            print("OK", ten)
