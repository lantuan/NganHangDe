# -*- coding: utf-8 -*-
"""Mã lỗi các chương lớp 10 gắn qua gan_ma.py (30/12/2026): mã có trong bảng, đáp án đúng không mang mã, mã không in ra đề,
bật hay tắt mã thì đề vẫn y hệt; ý nghĩa vài mã tiêu biểu (kể cả lỗi chung: mẫu bằng 0, dưới căn âm) được tính lại từ đề."""
import importlib.util
import json
import os
import random
import re
import sys
from pathlib import Path

import numpy as np
import pytest

GOC = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(GOC / "data" / "python_bank"))
sys.path.insert(0, str(GOC))
import gan_ma  # noqa: E402
from app.services import answer_parser_service as P  # noqa: E402

LAN = int(os.environ.get("CHV_LAN", 15))
CHUONG = [c for c in ("L10_C1", "L10_C2", "L10_C3", "L10_C4", "L10_C5", "L10_C6", "L10_C7")
          if "gan_ma.ap_dung" in (GOC / "data/python_bank/toan10" / (c + ".py")).read_text(encoding="utf-8")]
CHUNG = json.loads((GOC / "data/ma_loi/CHUNG_TOAN.json").read_text(encoding="utf-8"))
BANG, M = {}, {}
for c in CHUONG:
    BANG[c] = json.loads((GOC / "data/ma_loi" / (c + ".json")).read_text(encoding="utf-8"))
    sp = importlib.util.spec_from_file_location("gm_" + c, GOC / "data/python_bank/toan10" / (c + ".py"))
    M[c] = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(M[c])
HAM = [t for c in M for t in sorted(dir(M[c])) if re.fullmatch(c + r"_\w+_\d\d", t) and "_TL_" not in t]


def goi(ten, hat):
    random.seed(hat)
    np.random.seed(hat)
    ham = getattr(M[ten[:6]], ten)
    try:
        return ham(1)
    except TypeError:
        return ham(1, 1)


def bo_ma(t):
    t = re.sub(r"\\khoaloiSA\{[^{}]*\}(?:\{[^{}]*\})?|\\khoaloi\{[^{}]*\} ?", "", t)
    return re.sub(r"\s+", " ", t)


def tach(ma):
    d, k = ma.rsplit(".", 1)
    return re.sub(r"_(?:NB|TH|VDC|VD)(?=\d)", "_", d), k


@pytest.mark.parametrize("ten", HAM)
def test_ma_hop_le(ten):
    bang = BANG[ten[:6]]
    dv0 = re.sub(r"_(?:NB|TH|VDC|VD)(?=\d)", "_", re.match(r"L10_C\d_B\d+_[A-Z]+\d+", ten)[0]) if "_TF_" not in ten else None
    for hat in range(LAN):
        t = goi(ten, hat)
        r = P.trich_dap_an(t)
        if "_TF_" in ten:
            assert set(r["don_vi_y"]) == set("abcd")
            cap = [tach(x) for x in r["ma_loi"].values()]
            for y, dung in r["dap_an_dung"].items():
                assert (y in r["ma_loi"]) == (not dung)
        else:
            ma = r.get("ma_loi") if "_MC_" in ten else r["ma_loi_sa"]
            ma = ma or {}
            assert (r["dap_an_dung"] if "_MC_" in ten else P._chuan_hoa_so_sanh_sa(r["dap_an_dung"])) not in ma
            cap = [(dv0, k) for k in ma.values()]
        for dv, k in cap:
            assert dv in bang and (k in bang[dv]["ma"] or k in CHUNG or k in ("00", "98", "97")), (ten, hat, dv, k)
        assert "khoaloi" not in str(r.get("de_bai")) + str(r.get("phuong_an")) + str(r.get("phat_bieu"))


@pytest.mark.parametrize("ten", [t for t in HAM if "_TF_" not in t][::7])
def test_tat_ma_thi_de_khong_doi(ten):
    if ten.startswith("L10_C4"):
        pytest.skip("chương 4 xoay vòng kho câu theo lần gọi")
    for hat in range(5):
        a = goi(ten, hat)
        gan_ma.BAT = False
        try:
            b = goi(ten, hat)
        finally:
            gan_ma.BAT = True
        assert bo_ma(a) == bo_ma(b)


def test_bang_du_thong_tin():
    for c in CHUONG:
        for dv, x in BANG[c].items():
            if dv != "_meta":
                for k, v in x["ma"].items():
                    assert 1 <= int(k) <= 79 and v["loai"] in BANG[c]["_meta"]["loai"] and v["ten"] and v["mo_ta"] and v["cach_sua"]
    for k in range(80, 97):
        assert CHUNG[str(k)]["loai_chung"] is True and CHUNG[str(k)]["cach_sua"]


def cac_nhieu(ten, n=200):
    """(đề, giá trị phương án, mã) của n hạt."""
    for hat in range(n):
        r = P.trich_dap_an(goi(ten, hat))
        for chu, k in (r.get("ma_loi") or {}).items():
            yield r["de_bai"], r["phuong_an"][chu], k


def test_mau_bang_0_o_tap_xac_dinh():
    """L10_C6 NB087: mã 91 đúng là phương án còn chứa giá trị làm mẫu bằng 0; mã 92 đúng là còn chứa số làm căn âm."""
    dem = {"91": 0, "92": 0}
    for de, pa, k in cac_nhieu("L10_C6_B15_NB087_MC_A_01"):
        m = re.search(r"\\sqrt\{x(?: ([+-]) (\d+))?\}\}\{x(?: ([+-]) (\d+))?\}", de)
        if not m:
            continue
        a = 0 if not m[1] else int(m[2]) * (-1 if m[1] == "+" else 1)
        b = 0 if not m[3] else int(m[4]) * (-1 if m[3] == "+" else 1)
        thuoc = lambda x: ("mathbb" in pa or x >= a) and not (r"\setminus" in pa and x == b)
        if k == "91":
            assert b > a and thuoc(b) and not thuoc(a - 1)
        if k == "92":
            assert thuoc(a - 5) and not thuoc(b)
        if k in dem:
            dem[k] += 1
    assert min(dem.values()) > 50


def test_dung_sai_mau_bang_0():
    thay = 0
    for hat in range(200):
        r = P.trich_dap_an(goi("L10_C6_TF_C_01", hat))
        x = r["ma_loi"].get("a", "")
        if not x.endswith(".91"):
            continue
        t = r["phat_bieu"]["a"]
        m = re.search(r"\\dfrac\{[^{}]*\}\{x([+-])(\d+)\}", t)
        r0 = int(m[2]) * (-1 if m[1] == "+" else 1)
        so = re.search(r"tại \$x=(-?\d+)\$", t)
        assert so is None or int(so[1]) == r0       # nói xác định tại đúng giá trị làm mẫu bằng 0
        thay += 1
    assert thay > 20


def _so(s):
    return float(re.sub(r"[^\d,.\-]", "", s).replace(",", ".") or "nan")


def test_khoang_cach_quen_chia():
    """L10_C7 TH110: mã 01 = tử số chưa chia; mã 02 = chia cho a^2 + b^2."""
    n = 0
    for hat in range(200):
        r = P.trich_dap_an(goi("L10_C7_B20_TH110_MC_A_01", hat))
        dung = _so(r["phuong_an"][r["dap_an_dung"]])
        he = [1 if x in ("", "-") else abs(int(x)) for x in re.search(r"(-?\d*)x [+-] (\d*)y", r["de_bai"]).groups()]
        d = (he[0] ** 2 + he[1] ** 2) ** 0.5
        for chu, k in r["ma_loi"].items():
            v = _so(r["phuong_an"][chu])
            if k == "01":
                assert abs(v - dung * d) < 0.05 * d
                n += 1
            if k == "02":
                assert abs(v - dung / d) < 0.02
    assert n > 50


def test_thong_ke():
    """L10_C5 TH079: 01 = lớn nhất + nhỏ nhất, 02 = một đầu của mẫu; TH081: 01 = chia cho n - 1."""
    for hat in range(200):
        r = P.trich_dap_an(goi("L10_C5_B14_TH079_MC_A_01", hat))
        X = [int(x) for x in re.findall(r"\$(-?\d+)\$", r["de_bai"])]
        for chu, k in r["ma_loi"].items():
            v = _so(r["phuong_an"][chu])
            assert v == max(X) + min(X) if k == "01" else v in (max(X), min(X)) if k == "02" else True
        r = P.trich_dap_an(goi("L10_C5_B14_TH081_MC_A_01", hat))
        X = [int(x) for x in re.findall(r"\$(-?\d+)\$", r["de_bai"])]
        tb = sum(X) / len(X)
        T = sum((x - tb) ** 2 for x in X)
        for chu, k in r["ma_loi"].items():
            v = _so(r["phuong_an"][chu])
            muc = {"01": T / (len(X) - 1), "02": T, "03": (T / len(X)) ** 0.5, "04": tb}.get(k)
            assert muc is None or abs(v - muc) < 0.006


def test_c2_tinh_f_tai_mot_diem():
    """L10_C2 NB023: 01 sai dấu, 02 đổi chỗ hoành độ và tung độ, 03 cộng thêm vế phải."""
    hs = lambda s: 0 if s is None else int(s.replace(" ", "") + ("1" if s.replace(" ", "") in ("", "+", "-") else ""))
    n = 0
    for de, pa, k in cac_nhieu("L10_C2_B3_NB023_MC_B_01"):
        m = re.search(r"\$(-?\d*)x ([+-] \d*)y (?:\\[lg]e|[<>]) (-?\d+)\$.*?M\\left\((-?\d+); (-?\d+)\\right", de)
        a, b, c, x, y = hs(m[1]), hs(m[2]), int(m[3]), int(m[4]), int(m[5])
        v, F = _so(pa), a * x + b * y
        assert {"01": v in (-F, a * x - b * y), "02": v == a * y + b * x, "03": v == F + c}[k]
        n += 1
    assert n > 300


def test_c2_diem_tren_hinh_va_dien_tich():
    """L10_C2 VD028_MC_J_01: mã 10 đúng bằng hai lần diện tích; TF_A_03: mã 94 là đổi dấu hai vế mà giữ chiều."""
    n = 0
    for hat in range(200):
        r = P.trich_dap_an(goi("L10_C2_B4_VD028_MC_J_01", hat))
        for chu, k in r["ma_loi"].items():
            assert k == "10" and _so(r["phuong_an"][chu]) == 2 * _so(r["phuong_an"][r["dap_an_dung"]])
            n += 1
    assert n > 100
    n = 0
    for hat in range(400):
        r = P.trich_dap_an(goi("L10_C2_TF_A_03", hat))
        if r["ma_loi"].get("c", "").endswith(".94"):
            hat_ = re.search(r"A\\left\((-?\d+); 0\\right\).*?B\\left\(0; (-?\d+)\\right\)", r["de_bai"])
            m = re.search(r"\$(-?\d*)x ([+-] \d*)y (\\[lg]e|[<>]) (-?\d+)\$", r["phat_bieu"]["c"])
            hs = lambda s: int(s.replace(" ", "") + ("1" if s.replace(" ", "") in ("", "+", "-") else ""))
            a, b, d, c = hs(m[1]), hs(m[2]), m[3], int(m[4])
            assert a * int(hat_[1]) == c and b * int(hat_[2]) == c            # đúng đường bờ
            O = {"<": 0 < c, ">": 0 > c, r"\le": 0 <= c, r"\ge": 0 >= c}[d]
            assert O != ("không chứa" not in r["de_bai"])                      # nhưng sai phía
            n += 1
    assert n > 5
