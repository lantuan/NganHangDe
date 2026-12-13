# -*- coding: utf-8 -*-
"""Kiem thu logic giao bai chung cho lop (app/services/bai_giao_logic.py).

Chay: python3 tests/test_bai_giao_logic.py
"""
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.services import bai_giao_logic as bl

UTC = timezone.utc
BAI = {"mo_luc": "2026-12-12T00:00:00+00:00", "han_nop": "2026-12-14T00:00:00+00:00", "so_lan_toi_da": 2}


def test_cua_so_thoi_gian_va_luot():
    t = lambda s: datetime.fromisoformat(s).replace(tzinfo=UTC)
    assert bl.kiem_tra_duoc_nop(BAI, 0, t("2026-12-11T23:00:00"))[0] is False      # chua mo
    assert bl.kiem_tra_duoc_nop(BAI, 0, t("2026-12-13T00:00:00")) == (True, "")
    assert bl.kiem_tra_duoc_nop(BAI, 1, t("2026-12-13T00:00:00")) == (True, "")
    ok, msg = bl.kiem_tra_duoc_nop(BAI, 2, t("2026-12-13T00:00:00"))
    assert not ok and "2 lần" in msg                                                 # het luot
    assert bl.kiem_tra_duoc_nop(BAI, 0, t("2026-12-14T00:00:01"))[0] is False       # qua han
    khong_han = dict(BAI, han_nop=None)
    assert bl.kiem_tra_duoc_nop(khong_han, 0, t("2027-01-01T00:00:00"))[0] is True   # khong dat han


def test_khoa_bai_chan_moi_thu():
    t = datetime.fromisoformat("2026-12-13T00:00:00").replace(tzinfo=UTC)
    khoa = dict(BAI, da_khoa=True)
    assert bl.kiem_tra_duoc_nop(khoa, 0, t) == (False, "Bài này đã hết thời gian làm bài.")   # còn hạn, còn lượt vẫn bị chặn
    assert bl.kiem_tra_duoc_nop(dict(BAI, han_nop=None, da_khoa=True), 0, t)[0] is False
    assert bl.kiem_tra_duoc_nop(dict(BAI, da_khoa=False), 0, t) == (True, "")                 # mở khoá -> làm lại được
    assert bl.kiem_tra_duoc_nop(BAI, 0, t) == (True, "")                                      # bài cũ chưa có cột da_khoa


def test_gio_viet_nam_khi_khong_co_mui_gio():
    t = bl.doc_thoi_gian("2026-12-15T21:00")            # giao vien nhap gio Viet Nam
    assert t.utcoffset() == timedelta(hours=7)
    assert bl.doc_thoi_gian("rac") is None and bl.doc_thoi_gian("") is None


def test_chon_lan_tinh_diem():
    lan = [{"lan_lam": 1, "diem": 3.0}, {"lan_lam": 2, "diem": 2.0}]
    assert bl.chon_lan_tinh_diem(lan, "cao_nhat")["lan_lam"] == 1
    assert bl.chon_lan_tinh_diem(lan, "lan_cuoi")["lan_lam"] == 2
    assert bl.chon_lan_tinh_diem([], "cao_nhat") is None


def test_tong_hop_va_ma_loi():
    hs = [{"id": "a", "ho_ten": "An"}, {"id": "b", "ho_ten": "Binh"}]
    ct = [{"so_thu_tu": 1, "loai_cau": "MC", "dung_sai_hoac_diem": False, "ma_loi": "L10_C4_B7_TH037.01",
           "dap_an_hoc_sinh": "A", "ma_nang_luc": "L10_C4_B7_TH037"},
          {"so_thu_tu": 2, "loai_cau": "TF", "dung_sai_hoac_diem": False,
           "chi_tiet_tung_y": {"a": True, "b": False}, "ma_loi": {"b": "L10_C4_B8_TH040.02"},
           "dap_an_hoc_sinh": {"a": True, "b": True}, "don_vi_y": {"a": "X", "b": "Y"}}]
    lan = {"a": [{"lan_lam": 1, "diem": 4.0, "chi_tiet_bai_lam": ct}]}
    r = bl.tong_hop_lop(hs, lan, "cao_nhat")
    assert r["da_nop"] == 1 and r["chua_nop"] == ["Binh"] and r["diem_tb"] == 4.0
    assert r["ma_loi"]["L10_C4_B7_TH037.01"] == 1 and r["ma_loi"]["L10_C4_B8_TH040.02"] == 1


def test_xuat_csv():
    ct = [{"so_thu_tu": 1, "loai_cau": "MC", "dung_sai_hoac_diem": False, "ma_loi": "L10_C4_B7_TH037.01",
           "dap_an_hoc_sinh": "A", "ma_nang_luc": "L10_C4_B7_TH037"},
          {"so_thu_tu": 2, "loai_cau": "TF", "dung_sai_hoac_diem": False,
           "chi_tiet_tung_y": {"a": True, "b": False}, "ma_loi": {"b": "L10_C4_B8_TH040.02"},
           "dap_an_hoc_sinh": {"a": True, "b": True}, "don_vi_y": {"a": "U_A", "b": "U_B"}}]
    out = bl.xuat_csv({"khoi": "10", "lop": "C9"}, [{"id": "a", "ho_ten": "An"}],
                      {"a": [{"lan_lam": 1, "diem": 4.0, "chi_tiet_bai_lam": ct}]})
    dong = out.strip().splitlines()
    assert len(dong) == 1 + 1 + 2                       # tieu de + 1 cau MC + 2 y TF
    assert "L10_C4_B7_TH037.01" in dong[1] and "10C9" in dong[1]
    assert dong[3].endswith("U_B,L10_C4_B8_TH040.02")   # y b sai -> ma loi cua y do


if __name__ == "__main__":
    for ten, ham in list(globals().items()):
        if ten.startswith("test_"):
            ham()
            print("OK", ten)
