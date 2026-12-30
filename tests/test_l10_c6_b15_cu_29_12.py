# -*- coding: utf-8 -*-
"""Bài 15 lớp 10: xét lại độc lập các hàm viết trước 29/12/2026 (mọi phương án đều được xét)."""
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_l10_c6_b16_b18_29_12 as T  # noqa: E402
from test_l10_c6_b16_b18_29_12 import _loi_van_goc  # noqa: E402,F401

so, cau = T.so, T.cau


def test_bang_la_ham_so():
    for de, pa, _ in cau("B15_NB086_MC_A_03"):
        for dung, p in pa:
            X, Y = (so(re.search(r"\$%s\$ &(.*?)\\\\" % t, p).group(1)) for t in "xy")
            assert all(Y[i] == Y[j] for i in range(5) for j in range(i) if X[i] == X[j]) == dung


def test_tap_xac_dinh():
    for de, pa, _ in cau("B15_NB087_MC_A_01"):
        s = re.search(r"\$y = (.*?)\$", de).group(1)
        m = re.match(r"\\dfrac\{(.*)\}\{(.*?)\}$", s)
        can = T.bt(re.search(r"\\sqrt\{(.*?)\}", s).group(1))
        for dung, p in pa:
            q = p.strip("$").replace("D = ", "")
            bo = so(q.split("setminus")[1])[0] if "setminus" in q else None
            t = T.tap(q.split(r" \setminus")[0]) if "infty" in q or r"\left[" in q else (lambda x: True)
            assert all((t(x) and x != bo) == (can(x=x) >= 0 and T.bt(m[2])(x=x) != 0) for x in T.LUOI) == dung, (de, p)
    for de, _, kq in cau("B15_NB087_SA_A_01"):
        f, g = (T.bt(t) for t in re.findall(r"\\sqrt\{(.*?)\}", de))
        assert sum(f(x=x) >= 0 and g(x=x) >= 0 for x in range(-60, 61)) == int(kq)


def test_tinh_gia_tri():
    for ten in ("B15_TH088_MC_A_01", "B15_TH088_SA_A_01"):
        for de, pa, kq in cau(ten):
            f = T.bt(re.search(r"f\(x\) = (.*?)\$", de).group(1))
            x = so(re.search(r"Tính \$f(.*?)\$", de).group(1))[0]
            for dung, p in pa or [(True, kq)]:
                assert (so(p)[0] == f(x=x)) == dung


def _gap(de):
    d = re.search(r"\\draw\[very thick\] (.*?);", de).group(1)
    P = [(Fr(u), Fr(v)) for u, v in re.findall(r"\(([-\d.]+),([-\d.]+)\)", d)]
    assert "grid[step=1]" in de
    return P


def test_doc_do_thi():
    for de, pa, _ in cau("B15_TH090_MC_A_01"):
        P = _gap(de)
        for dung, p in pa:
            u, v = so(p)
            tang = {b[1] > a[1] for a, b in zip(P, P[1:]) if a[0] < v and b[0] > u}
            assert (tang == {"đồng biến" in p}) == dung
    for de, _, kq in cau("B15_TH090_SA_A_01"):
        P = _gap(de)
        assert sum(b[0] - a[0] for a, b in zip(P, P[1:]) if (b[1] > a[1]) == ("đồng biến" in de)) == int(kq)
    for ten in ("B15_TH091_MC_A_01", "B15_TH091_SA_A_01"):
        for de, pa, kq in cau(ten):
            v = (max if "lớn nhất" in de else min)(p[1] for p in _gap(de))
            for dung, p in pa or [(True, kq)]:
                assert (so(p)[0] == v) == dung


def test_gtln_tren_doan():
    for ten in ("B15_TH091_MC_B_01", "B15_TH091_SA_B_01"):
        for de, pa, kq in cau(ten):
            a, b, c = T.he_so(re.search(r"\$y = (.*?)\$", de).group(1))
            u, v = so(re.search(r"đoạn \$(.*?)\$", de).group(1))
            ds = [u, v] + ([-b / (2 * a)] if u < -b / (2 * a) < v else [])
            gt = [a * x * x + b * x + c for x in ds]
            dap = max(gt) if "lớn nhất" in de else min(gt)
            for dung, p in pa or [(True, kq)]:
                assert (abs(so(p)[0] - dap) <= Fr(1, 200)) == dung, (de, p, dap)


def _tien(s):
    return so(s.replace(r"\,", ""))


def _goi(de):
    T0, B, B2, c = _tien(de)[:4]
    assert B == B2
    return lambda x: T0 * 1000 + max(0, x - B) * c


def test_cuoc_dien_thoai():
    for ten in ("B15_VD092_MC_A_01", "B15_VD092_SA_A_01"):
        for de, pa, kq in cau(ten):
            x = _tien(re.search(r"gọi (?:hết )?\$(\d+)\$ phút\. (?:Hỏi|Tính)", de).group(1))[0]
            v = _goi(de)(x)
            for dung, p in pa or [(True, kq)]:
                assert ((_tien(p)[0] if pa else _tien(p)[0] * 1000) == v) == dung
    for ten in ("B15_VD092_MC_B_01", "B15_VD092_SA_B_01"):
        for de, pa, kq in cau(ten):
            M = _tien(re.search(r"tất cả \$(.*?)\$ đồng", de).group(1))[0]
            for dung, p in pa or [(True, kq)]:
                assert (_goi(de)(_tien(p)[0]) == M) == dung
    for ten in ("B15_VD092_MC_B_02", "B15_VD092_SA_B_02"):
        for de, pa, kq in cau(ten):
            T0, B, B2, c, d = _tien(de)[:5]
            for dung, p in pa or [(True, kq)]:
                x = _tien(p)[0]
                assert (T0 * 1000 + max(0, x - B) * c == d * x) == dung
    for ten in ("B15_VD092_MC_B_03", "B15_VD092_SA_B_03"):
        for de, pa, kq in cau(ten):
            a, p1, a1, b, p2, b1, p3, x = _tien(de)[:8]
            assert (a1, b1) == (a + 1, b + 1)
            v = sum(p1 if i <= a else p2 if i <= b else p3 for i in range(1, int(x) + 1))
            for dung, p in pa or [(True, kq)]:
                assert (_tien(p)[0] * 1000 == v) == dung
