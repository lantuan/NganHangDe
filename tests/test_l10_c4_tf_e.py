# -*- coding: utf-8 -*-
"""L10_C4_TF_E (22/12/2026): kiem chung DOC LAP chan tri MOI phat bieu trong kho bon y.

Toa do cac diem doc tu chinh hinh TikZ (AB = 4 cm = 2a nen a = 2 cm), phat bieu doc bang bieu thuc chinh quy, tinh lai bang
so thuc roi so voi dau \\True. Moi y >= 3 dung, >= 3 sai; d) F, truc tam khong nam tren truc; hinh binh hanh khong co goc vuong.
"""
import importlib.util
import math
import re
import sys
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(GOC / "data" / "python_bank"))
_spec = importlib.util.spec_from_file_location("L10_C4_tf_d", GOC / "data" / "python_bank" / "toan10" / "L10_C4.py")
M = importlib.util.module_from_spec(_spec)
sys.modules["L10_C4_tf_d"] = M
_spec.loader.exec_module(M)

A_ = 2.0   # a (cm) trong hinh
P = {t: (float(x) / A_, float(y) / A_) for t, x, y in re.findall(r"\\coordinate \((\w)\) at \((\d+),(\d+)\);", M._tfd_tikz())}
VT = r"\\overrightarrow\{(\w)(\w)\}"
HS = r"(-?\\dfrac\{\d+\}\{\d+\}|-?\d*)"


def vec(x, y):
    return (P[y][0] - P[x][0], P[y][1] - P[x][1])


def hs(s):
    m = re.fullmatch(r"(-?)\\dfrac\{(\d+)\}\{(\d+)\}", s)
    if m:
        return (-1 if m.group(1) else 1) * int(m.group(2)) / int(m.group(3))
    return {"": 1.0, "-": -1.0}.get(s, None) if s in ("", "-") else float(s)


def toa(s):
    m = re.fullmatch(r"\(([^;]+);([^)]+)\)", s)
    return tuple(hs(g) for g in m.groups())


def gan(x, y):
    return abs(x - y) < 1e-9


def _phat(t):
    return t.replace(r"\True ", "").strip("{}")


def test_dung_sai_du_ba_ba():
    for y in M._tfd_kho():
        d = sum(1 for t, _ in y if r"\True" in t)
        assert d >= 3 and len(y) - d >= 3


def test_y_a():
    for t, _ in M._tfd_kho()[0]:
        m = re.fullmatch(r"\$" + VT + "=" + HS + VT + r"\$", _phat(t))
        assert m, t
        u, w, k = vec(*m.group(1, 2)), vec(*m.group(4, 5)), hs(m.group(3))
        ok = gan(u[0], k * w[0]) and gan(u[1], k * w[1])
        assert ok == (r"\True" in t), t


def test_y_b():
    for t, _ in M._tfd_kho()[1]:
        m = re.fullmatch(r"\$" + VT + "=" + HS + VT + r" ([+-]) " + HS + VT + r"\$", _phat(t))
        assert m, t
        W, U, V = vec(*m.group(1, 2)), vec(*m.group(4, 5)), vec(*m.group(8, 9))
        x, y = hs(m.group(3)), hs(m.group(7))
        y = y if m.group(6) == "+" else -y
        ok = gan(W[0], x * U[0] + y * V[0]) and gan(W[1], x * U[1] + y * V[1])
        assert ok == (r"\True" in t), t
        assert abs(U[0] * V[1] - U[1] * V[0]) > 1e-9, t        # U, V khong cung phuong


def test_y_c():
    for t, _ in M._tfd_kho()[2]:
        m = re.fullmatch(r"\$" + VT + r"\\cdot" + VT + "=" + HS + r"a\^2\$", _phat(t))
        assert m, t
        X1, Y1, X2, Y2 = m.group(1, 2, 3, 4)
        assert X1 != X2, t                                      # khong chung goc
        u, w, k = vec(X1, Y1), vec(X2, Y2), hs(m.group(5))
        dot = u[0] * w[0] + u[1] * w[1]
        cos = dot / (math.hypot(*u) * math.hypot(*w))
        assert gan(abs(cos), math.sqrt(2) / 2), t               # goc 45 hoac 135 do
        assert (gan(dot, k)) == (r"\True" in t), t


def _dinh(nhan):
    return [c for c in nhan]


def test_y_d():
    n_hbh = n_th = 0
    for t, _ in M._tfd_kho()[3]:
        p = _phat(t)
        m = re.fullmatch(r"Điểm \$F\$ sao cho \$(\w{4})\$ là hình bình hành có toạ độ \$(.+)\$", p)
        if m:
            n_hbh += 1
            ten, F = list(m.group(1)), toa(m.group(2))
            Q = [F if c == "F" else P[c] for c in ten]
            s = [(Q[(i + 1) % 4][0] - Q[i][0], Q[(i + 1) % 4][1] - Q[i][1]) for i in range(4)]
            hbh = gan(s[0][0], -s[2][0]) and gan(s[0][1], -s[2][1])
            assert hbh == (r"\True" in t), t
            if r"\True" in t:
                assert F[0] != 0 and F[1] != 0, t
                assert abs(s[0][0] * s[1][0] + s[0][1] * s[1][1]) > 1e-9, t            # khong co goc vuong
                assert abs(math.hypot(*s[0]) - math.hypot(*s[1])) > 1e-9, t            # khong phai hinh thoi
                assert abs(s[0][0] * s[1][1] - s[0][1] * s[1][0]) > 1e-9, t            # khong suy bien
            continue
        m = re.fullmatch(r"Trực tâm của tam giác \$(\w{3})\$ có toạ độ \$(.+)\$", p)
        assert m, t
        n_th += 1
        X, Y, Z = (P[c] for c in m.group(1))
        H = toa(m.group(2))
        d1 = (H[0] - X[0]) * (Y[0] - Z[0]) + (H[1] - X[1]) * (Y[1] - Z[1])
        d2 = (H[0] - Y[0]) * (X[0] - Z[0]) + (H[1] - Y[1]) * (X[1] - Z[1])
        assert (gan(d1, 0) and gan(d2, 0)) == (r"\True" in t), t
        # tam giac khong vuong, khong suy bien
        for (U1, U2, U3) in ((X, Y, Z), (Y, Z, X), (Z, X, Y)):
            assert abs((U2[0] - U1[0]) * (U3[0] - U1[0]) + (U2[1] - U1[1]) * (U3[1] - U1[1])) > 1e-9, t
        if r"\True" in t:
            assert H[0] != 0 and H[1] != 0, t
    assert n_hbh >= 6 and n_th >= 6


def test_sinh_cau():
    import random
    random.seed(7)
    for _ in range(20):
        s = M.L10_C4_TF_E_01(1)
        assert r"\begin{ex}" in s and r"\choiceTFt" in s and "tikzpicture" in s
