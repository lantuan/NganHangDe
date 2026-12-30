# -*- coding: utf-8 -*-
"""Rà soát lớp 10 (29/12/2026): mỗi lỗi toán đã sửa ở C1, C3, C4, C5 có một phép tính lại độc lập từ đề và phương án;
phần cuối quét mọi hàm lớp 10 tìm chuỗi hỏng (None, biến chưa thay, dấu xuống dòng in ra chữ)."""
import importlib.util
import inspect
import math
import os
import random
import re
import sys
from pathlib import Path

import numpy as np
import pytest

GOC = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(GOC / "data" / "python_bank"))
LAN = int(os.environ.get("CHV_LAN", 250))
_kho = {}


def bank(c):
    if c not in _kho:
        sp = importlib.util.spec_from_file_location("rs_" + c, GOC / "data/python_bank/toan10" / (c + ".py"))
        _kho[c] = importlib.util.module_from_spec(sp)
        sp.loader.exec_module(_kho[c])
    return _kho[c]


def goi(ten, seed):
    random.seed(seed)
    np.random.seed(seed)
    m = bank(ten[:6])
    f = getattr(m, ten)
    t = f(1) if "_SA_" in ten and len(inspect.signature(f).parameters) == 1 else f(1, 3 if "_SA_" in ten else 1)
    return t if isinstance(t, str) else "".join(t)


def nhom(s, i):
    """Nội dung trong cặp ngoặc nhọn mở tại s[i]; trả (nội dung, vị trí sau ngoặc đóng)."""
    sau = 0
    for j in range(i, len(s)):
        if s[j] == "{" and s[j - 1] != "\\":
            sau += 1
        elif s[j] == "}" and s[j - 1] != "\\":
            sau -= 1
            if sau == 0:
                return s[i + 1:j], j + 1
    raise ValueError("thiếu ngoặc")


def phuong_an(t):
    i = t.index("\\choice") + 7
    pa, dung = [], None
    while len(pa) < 4:
        i = t.index("{", i)
        x, i = nhom(t, i)
        if "\\True" in x:
            dung = len(pa)
        x = re.sub(r"\\khoaloi\S*?\{\d*\}", "", x)
        pa.append(x.replace("\\True", "").strip())
    assert dung is not None
    return pa, dung


def tach(t):
    de, _, giai = t.partition("\\loigiai")
    return re.split(r"\\choice|\\begin\{listEX\}", de)[0], giai


def gt(x):
    """Giá trị số của biểu thức LaTeX đơn giản."""
    x = x.strip().strip("$").replace("\\left", "").replace("\\right", "").replace("{,}", ".").replace(",", ".")
    x = x.replace("\\,", "").replace(" ", "").replace("\\cdot", "*").replace("\\dfrac", "\\frac")
    while "\\frac" in x:
        i = x.index("\\frac")
        a, j = nhom(x, i + 5)
        b, j = nhom(x, j)
        x = x[:i] + "((%s)/(%s))" % (a, b) + x[j:]
    x = re.sub(r"(\d|\))\\sqrt", r"\1*\\sqrt", x)
    x = re.sub(r"\\sqrt\{(\d+)\}", r"math.sqrt(\1)", x)
    x = re.sub(r"(?<![a-z])(\d)\(", r"\1*(", x)
    return eval(x, {"math": math})


@pytest.mark.parametrize("ten", ["L10_C1_B1_NB005_MC_A_01"])
def test_phu_dinh_khong_co_hai_dap_an_tuong_duong(ten):
    nt = lambda n: n > 1 and all(n % d for d in range(2, math.isqrt(n) + 1))
    XET = {"số nguyên tố": nt, "hợp số": lambda n: not nt(n), "số chẵn": lambda n: n % 2 == 0, "số lẻ": lambda n: n % 2 == 1}
    lop = lambda s: frozenset(n for n in range(2, 60)
                              if XET[re.search("số nguyên tố|hợp số|số chẵn|số lẻ", s)[0]](n) != ("không phải" in s))
    for i in range(LAN):
        t = goi(ten, i)
        goc = lop(re.search(r"mệnh đề: ``(.*?)''", t)[1])
        pa, d = phuong_an(t)
        dung = [k for k in range(4) if lop(pa[k]) == frozenset(range(2, 60)) - goc]
        assert dung == [d], t


def test_phan_vi_du_chia_het():
    for i in range(LAN):
        t = goi("L10_C1_B1_VD014_TL_A_01", i)
        de, giai = tach(t)
        p, q = map(int, re.findall(r"chia hết cho \$(\d+)\$", de)[:2])
        vd = [int(x) for x in re.findall(r"Lấy \$n = (\d+)\$", giai)]
        dau = max(p, q)
        assert vd and all(v % min(p, q) == 0 and v % dau for v in vd), t


def test_c1_khong_con_chuoi_hong():
    for ten in ("L10_C1_B1_NB005_MC_B_01", "L10_C1_B2_TH019_TL_A_01"):
        for i in range(LAN):
            t = goi(ten, i)
            assert "{dapso}" not in t and "TikZ như sau" not in t and "\\n " not in t


def test_hai_so_can_cong_tru():
    for i in range(LAN):
        t = goi("L10_C1_B1_TH003_MC_C_01", i)
        m, k = map(int, re.search(r"a = \\sqrt\{(\d+)\} \+ (\d+)", t).groups())
        a, b = math.sqrt(m) + k, math.sqrt(m) - k
        giai = tach(t)[1]
        for v in re.findall(r"a\^\{2\} \+ b\^\{2\} = 2\\left\(\d+ \+ \d+\\right\) = (\d+)", giai):
            assert int(v) == round(a * a + b * b)
        assert "sqrt{m}" not in t


DB = {"sin": lambda d: math.sin(math.radians(d)), "cos": lambda d: math.cos(math.radians(d)),
      "tan": lambda d: math.tan(math.radians(d)), "cot": lambda d: math.cos(math.radians(d)) / math.sin(math.radians(d))}


def test_hieu_tong_goc_dac_biet():
    r"""Giá trị $f(u) \pm g(v)$: phương án đúng khớp, bốn phương án có bốn giá trị khác nhau (từng thiếu ngoặc khi âm)."""
    for i in range(LAN):
        t = goi("L10_C3_B5_NB029_MC_A_03", i)
        de, _ = tach(t)
        bt = re.search(r"\$(.*?)\$", de)[1]
        so = 0.0
        for dau, he, ham, goc in re.findall(r"([+-]?)\s*(\d*)\s*\\(sin|cos|tan|cot)\s*(\d+)\^", bt):
            so += (-1 if dau == "-" else 1) * int(he or 1) * DB[ham](int(goc))
        pa, d = phuong_an(t)
        v = [gt(x) for x in pa]
        assert abs(v[d] - so) < 1e-9, t
        assert len({round(x, 7) for x in v}) == 4, t


def test_toa_do_nua_duong_tron():
    for ten in ("L10_C3_B5_NB029_MC_B_01", "L10_C3_B5_NB029_MC_C_01"):
        for i in range(LAN):
            t = goi(ten, i)
            for n in re.findall(r"\\sqrt\{(\d+)\}", t):
                n = int(n)
                assert n > 1 and all(n % (d * d) for d in range(2, math.isqrt(n) + 1)), t
            pa, d = phuong_an(t)
            if "_B_01" in ten:
                x, y = re.search(r"điểm \$M\s*\\left\((.*?);(.*?)\\right\)", t).groups()
                assert abs(gt(x) ** 2 + gt(y) ** 2 - 1) < 1e-9
                dung = gt(y) if "Tính $\\sin" in t else gt(x)
                v = [gt(p) for p in pa]
                assert abs(v[d] - dung) < 1e-9 and len({round(z, 7) for z in v}) == 4, t


def test_dinh_li_cosin_lam_tron():
    for i in range(LAN):
        t = goi("L10_C3_B6_TH032_MC_A_02", i)
        de, giai = tach(t)
        C = int(re.search(r"= (\d+)\s*\^", de)[1])
        b, a = int(re.search(r"AC = (\d+)", de)[1]), int(re.search(r"BC = (\d+)", de)[1])
        c = math.sqrt(a * a + b * b - 2 * a * b * math.cos(math.radians(C)))
        pa, d = phuong_an(t)
        lay = lambda s: float(re.search(r"approx (\d+)\{,\}(\d\d)", s)[0][7:].replace("{,}", "."))
        assert abs(lay(pa[d]) - c) <= 0.005001 and len({lay(x) for x in pa}) == 4
        assert abs(lay(giai[giai.index("AB^2 \\approx"):]) - c * c) <= 0.005001, t
        assert "hàng phần trăm" in de


def test_th030_khong_in_none():
    for ten in ("L10_C3_B6_TH032_SA_N_02", "L10_C3_B6_TH032_MC_N_02"):
        for i in range(LAN):
            assert "None" not in goi(ten, i)


def test_dang_thuc_so_c3_khong_sai():
    """Câu "Ta có u = v" ở Đúng/Sai: dấu bằng chỉ khi đúng bằng; câu tàu chạy: 60·t/60 dùng dấu bằng khi đúng."""
    for ten in ("L10_C3_TF_B_01", "L10_C3_TF_L_01", "L10_C3_TF_T_01", "L10_C3_TF_E_02"):
        for i in range(LAN // 4):
            for u, dau, v in re.findall(r"Ta có \$(.*?) (=|\\approx) ([-\d,]+)\$", goi(ten, i)):
                lech = abs(gt(u) - float(v.replace(",", ".")))
                assert lech < 1e-9 if dau == "=" else 1e-9 < lech <= 0.000501, (ten, i, u, v)
    for i in range(LAN):
        t = goi("L10_C3_B6_VD036_MC_C_01", i)
        for v, p, dau, kq in re.findall(r"= (\d+) \\cdot \\dfrac\{(\d+)\}\{60\} (=|\\approx) ([\d,]+)", t):
            lech = abs(int(v) * int(p) / 60 - float(kq.replace(",", ".")))
            assert lech < 1e-9 if dau == "=" else 1e-9 < lech <= 0.00501, t


def test_c4_phan_so_gon():
    for i in range(LAN):
        t = goi("L10_C4_B9_TH046_MC_B_01", i)
        assert not re.search(r"\d{6,}", re.sub(r"\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}", "", t, flags=re.S)), t


def test_c5_giu_ba_chu_so_thap_phan():
    for i in range(LAN):
        t = goi("L10_C5_B12_TH071_MC_A_01", i)
        de, giai = tach(t)
        m = re.search(r"tính \$(?:\\sqrt\[3\]\{(\d+)\}|\\sqrt\{(\d+)\}|\\dfrac\{(\d+)\}\{7\})\$", de)
        x = int(m[1]) ** (1 / 3) if m[1] else math.sqrt(int(m[2])) if m[2] else int(m[3]) / 7
        pa, d = phuong_an(t)
        viet = ("%.3f" % x).replace(".", ",")
        assert pa[d].strip("$ ") == viet and len(set(pa)) == 4, t
        cat = re.search(r"approx (\d+),(\d{6})\\ldots", giai)
        assert "%s.%s" % cat.groups() == ("%.10f" % x)[:-4], t


@pytest.mark.parametrize("c", ["L10_C%d" % k for k in range(1, 10)])
def test_quet_chuoi_hong(c):
    """Mọi hàm của chương: không in None/nan, không còn tên biến trong ngoặc nhọn, không in chữ \\n."""
    m = bank(c)
    for ten in [x for x in dir(m) if re.fullmatch(c + r"_\w*(?:MC|SA|TL|TF)_[A-Z]+_\d\d", x)]:
        for i in range(max(2, LAN // 125)):
            t = goi(ten, 700 + i)
            t = re.sub(r"\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}", "", t, flags=re.S)
            assert not re.search(r"\bNone\b|\bnan\b|\{(?:dapso|giai|debai|gtlg|md_goc)\}|\\n[ \d]", t), (ten, i)
