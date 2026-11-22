# -*- coding: utf-8 -*-
"""Chuong 4 lop 10 - cac dang MC/SA bo sung 22/11/2026 theo ngan hang de co dinh (NganHangDe_CoDinh).

Moi dap so duoc TINH LAI DOC LAP tu van ban de bai (tests/_tinh_tex.py, toa do cua test, do tim cuc tri bang so),
khong dung lai ham sinh de.
"""
import importlib.util
import math
import random
import re
import sys
from pathlib import Path

import pytest

GOC = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(GOC / "data" / "python_bank"))
sys.path.insert(0, str(GOC / "tests"))
from _tinh_tex import V, bang, so, tinh  # noqa: E402

_spec = importlib.util.spec_from_file_location("L10_C4_bs2211", GOC / "data" / "python_bank" / "toan10" / "L10_C4.py")
M = importlib.util.module_from_spec(_spec)
sys.modules["L10_C4_bs2211"] = M
_spec.loader.exec_module(M)

SO_LAN = 150
P = "L10_C4_"


def _bat(ten, seed, dang=None):
    """[(loai, debai, dap, nhieu, giai, hinh)] - bat ca MC_SA_answer_const va MC_SA_answer_text."""
    cap = []
    goc = M.MC_SA_answer_const, M.MC_SA_answer_text
    M.MC_SA_answer_const = lambda d, a, n, g, h=0, *x, **k: cap.append(("const", d, str(a), list(n), g, h)) or ""
    M.MC_SA_answer_text = lambda d, a, n, g, h=0, *x, **k: cap.append(("text", d, str(a), list(n), g, h)) or ""
    try:
        random.seed(seed)
        f = getattr(M, P + ten)
        f(1) if dang is None else f(1, dang=dang)
    finally:
        M.MC_SA_answer_const, M.MC_SA_answer_text = goc
    assert len(cap) == 1, ten
    loai, d, a, n, g, h = cap[0]
    n = [x for x in dict.fromkeys(n) if x != a]          # math_type cung loc trung / loc dap so nhu vay
    assert len(n) >= 3, (ten, a, n)
    return d, a, n, g, h


def _so(t):
    t = t.replace(r"\text{ J}", "").replace(r"\text{ D}", "").replace("^{\\circ}", "").strip("$ ")
    return tinh(t) if ("dfrac" in t or "sqrt" in t) else so(t)


def _muc(debai):
    return [m.group(1).strip() for m in re.finditer(r"\\\\ \d\. (.+?)(?=\\\\ \d\. |$)", debai)]


def _dem_kiem(debai, dap, chan_tri, chu_sai):
    ds = _muc(debai)
    assert len(ds) == 4 and len(set(ds)) == 4, debai
    tri = [chan_tri(x) for x in ds]
    assert 1 <= sum(tri) <= 3, (debai, tri)
    hoi_dung = chu_sai not in debai
    assert dap == str(sum(tri) if hoi_dung else 4 - sum(tri)), (debai, tri)


def _dang_thuc(muc, E):
    l, r = muc.strip("$").split(" = ", 1)
    return bang(tinh(l, P=E), tinh(r.split("$")[0], P=E))


def _toa_do(chuoi):
    """'\\left(a;\\ b\\right)' -> (a, b) (bieu thuc, co the chua m, n)."""
    m = re.match(r"\\left\((.+?);\\ (.+?)\\right\)", chuoi.strip())
    return m.group(1), m.group(2)


def _tam_toi_thieu(f, lo=-60.0, hi=60.0):
    for _ in range(200):
        a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        if f(a) < f(b):
            hi = b
        else:
            lo = a
    return (lo + hi) / 2


def _diem(debai, ten):
    m = re.search(r"\$%s\\left\((-?\d+);\\ (-?\d+)\\right\)\$" % ten, debai)
    return V(int(m.group(1)), int(m.group(2)))


# ------------------------------------------------------------------ NB
@pytest.mark.parametrize("dang", [1, 2])
def test_nb038e(dang):
    for s in range(SO_LAN):
        d, a, _, _, _ = _bat("B7_NB038_MC_E_01", s, dang)
        m = re.search(r"Cho \$(\d+)\$ điểm", d)
        n = int(m.group(1)) if m else len(re.search(r"giác \$([A-Z]+)\$", d).group(1))
        assert int(a) == (n if "vectơ-không có" in d else n * n), d


def test_nb038f_dem():
    for s in range(SO_LAN):
        d, a, _, _, _ = _bat("B7_NB038_SA_F_01", s)
        tg = re.search(r"tứ giác \$([A-Z]{4})\$", d).group(1)
        A, B, C, D = tg
        cac = []
        for _ in range(3):
            E = {A: V(0, 0), B: V(random.uniform(2, 6), random.uniform(-1, 1)), D: V(random.uniform(-1, 2), random.uniform(2, 5))}
            E[C] = E[B] + E[D] - E[A]
            cac.append(E)
        gt = re.search(r"thoả mãn \$(.+?)\$\.", d).group(1)
        assert all(_dang_thuc(gt, E) for E in cac)        # gia thiet dung voi hinh binh hanh ABCD

        def tri(x):
            if "hình bình hành" in x or "trung điểm" in x:
                return True
            if "chữ nhật" in x or "hình thoi" in x:
                return False
            if r"\overrightarrow" not in x:              # do dai: dung voi moi hinh binh hanh?
                l, r = x.strip("$").split(" = ")
                return all(abs(abs(E[l[1]] - E[l[0]]) - abs(E[r[1]] - E[r[0]])) < 1e-9 for E in cac)
            return all(_dang_thuc(x, E) for E in cac)
        _dem_kiem(d, a, tri, r"\textbf{không phải luôn đúng}")


def _hinh_toa_do(hinh):
    return {m.group(1): V(float(m.group(2)), float(m.group(3)))
            for m in re.finditer(r"\\coordinate \((\w)\) at \((-?[\d.]+),(-?[\d.]+)\);", hinh)}


def test_nb041c():
    for s in range(SO_LAN):
        d, a, n, _, h = _bat("B8_NB041_SA_C_01", s)
        Pt = _hinh_toa_do(h)
        X, Y = re.search(r"vectơ đối của vectơ \$\\overrightarrow\{(\w)(\w)\}\$", d).groups()
        v = Pt[Y] - Pt[X]
        dem = sum(1 for U in Pt for W in Pt if U != W and (U, W) != (X, Y) and abs((Pt[W] - Pt[U]) + v) < 1e-7)
        assert int(a) == dem, d
        d, a, n, _, h = _bat("B8_NB041_MC_C_01", s)
        Pt = _hinh_toa_do(h)
        X, Y = re.search(r"vectơ đối của vectơ \$\\overrightarrow\{(\w)(\w)\}\$", d).groups()
        doi = lambda t: abs(tinh(t, P=Pt) + (Pt[Y] - Pt[X])) < 1e-7
        assert doi(a) and not any(doi(x) for x in n)


# ------------------------------------------------------------------ TH
@pytest.mark.parametrize("dang", [1, 2])
def test_th043d(dang):
    for s in range(SO_LAN):
        d, a, n, _, _ = _bat("B9_TH043_MC_D_01", s, dang)
        bt = re.search(r"vectơ \$(.+?)\$", d).group(1)
        if "hình vuông" in d:
            A, B, C, D = re.search(r"vuông \$(\w)(\w)(\w)(\w)\$", d).groups()
            E = {A: V(0, 0), B: V(1, 0), C: V(1, 1), D: V(0, 1)}
            gt = abs(tinh(bt, P=E))
            assert abs(tinh(a.replace("a", " 1 ")) - gt) < 1e-9, d
            assert not any(abs(tinh(x.replace("a", " 1 ")) - gt) < 1e-9 for x in n if x != "0")
            continue
        so_ = [int(x) for x in re.findall(r"= (\d+)\$", d)]
        if "chữ nhật" in d:
            A, B, C, D = re.search(r"nhật \$(\w)(\w)(\w)(\w)\$", d).groups()
            E = {A: V(0, 0), B: V(so_[0], 0), D: V(0, so_[1])}
        else:
            A, B, C = re.search(r"tam giác \$(\w)(\w)(\w)\$", d).groups()
            E = {A: V(0, 0), B: V(so_[0], 0), C: V(0, so_[1])}
        assert abs(_so(a) - abs(tinh(bt, P=E))) < 1e-9, d


def _giai_diem(pt, E, X, mau_mk=None):
    """Tim toa do diem X thoa dang thuc vecto tuyen tinh pt = 0 (giai tuyen tinh theo hai toa do)."""
    def f(p):
        F = dict(E)
        F[X] = p
        return tinh(pt, P=F)
    f0, f1, f2 = f(V(0, 0)), f(V(1, 0)), f(V(0, 1))
    a1, a2 = f1 - f0, f2 - f0
    det = a1.x * a2.y - a1.y * a2.x
    return V((-f0.x * a2.y + f0.y * a2.x) / det, (-a1.x * f0.y + a1.y * f0.x) / det)


def test_th043c():
    for s in range(SO_LAN):
        d, a, n, _, _ = _bat("B9_TH043_MC_C_01", s)
        pt = re.search(r"thoả mãn \$(.+?) = \\overrightarrow\{0\}\$", d).group(1)
        diem = set(re.findall(r"\\overrightarrow\{(\w)(\w)\}", pt))
        Mx = re.search(r"điểm \$(\w)\$ thoả mãn", d).group(1)
        E = {"A": V(0, 0), "B": V(5, 1), "C": V(1, 4), "P": V(0, 0), "Q": V(5, 1), "N": V(5, 1)}
        if "tam giác" in d:
            E["I"] = (E["A"] + E["B"]) * 0.5
        else:
            X, Y = re.search(r"đoạn thẳng \$(\w)(\w)\$", d).groups()
            E[X], E[Y] = V(0, 0), V(5, 1)
        E[Mx] = _giai_diem(pt, E, Mx)
        dung = lambda t: _dang_thuc(t, E)
        assert dung(a) and not any(dung(x) for x in n), (d, a, n)
        d, a, n, _, _ = _bat("B9_TH043_SA_C_01", s)
        pt = re.search(r"thoả mãn \$(.+?) = \\overrightarrow\{0\}\$", d).group(1)
        Mx = re.search(r"điểm \$(\w)\$ thoả mãn", d).group(1)
        if "tam giác" in d:
            L = int(re.search(r"IC = (\d+)", d).group(1))
            E = {"A": V(-3, 0), "B": V(3, 0), "I": V(0, 0), "C": V(0, L)}
            E["M"] = _giai_diem(pt, E, "M")
            assert abs(so(a) - abs(E["M"] - E["I"])) < 1e-9, d
        else:
            X, Y, L = re.search(r"đoạn thẳng \$(\w)(\w) = (\d+)\$", d).groups()
            E = {X: V(0, 0), Y: V(int(L), 0)}
            E[Mx] = _giai_diem(pt, E, Mx)
            U, W = re.search(r"Tính độ dài đoạn thẳng \$(\w)(\w)\$", d).groups()
            assert abs(so(a) - abs(E[U] - E[W])) < 1e-9, d


@pytest.mark.parametrize("dang", [1, 2])
def test_th046b_02(dang):
    W = {"a": V(1, 0), "b": V(0.3, 1.7)}
    for s in range(SO_LAN):
        d, a, n, _, _ = _bat("B9_TH046_MC_B_02", s, dang)
        ab, ac = re.findall(r"\$\\overrightarrow\{\w\w\} = (.+?)\$", d)[:2]
        cp = lambda m: abs((lambda u, v: u.x * v.y - u.y * v.x)(tinh(ab, W=W, m=m), tinh(ac, W=W, m=m))) < 1e-9
        m = _so(a)
        assert cp(m), d
        if "giá trị dương" in d:
            assert m > 0
        assert not any(cp(_so(x)) and (_so(x) > 0 or "giá trị dương" not in d) for x in n), (d, n)
        u, v = tinh(ab, W=W, m=m), tinh(ac, W=W, m=m)
        assert not bang(u, v)                                     # B, C phan biet


@pytest.mark.parametrize("ten", ["B10_TH052_MC_C_01", "B10_TH052_SA_C_01"])
def test_th052c(ten):
    WW = {"i": V(1, 0), "j": V(0, 1)}
    for s in range(SO_LAN):
        d, a, n, _, _ = _bat(ten, s)
        vec = {}
        for ten_v, bt in re.findall(r"\\overrightarrow\{([uv])\} = (.+?)\$", d):
            if ten_v in vec:
                continue
            if bt.startswith(r"\left(") and ";" in bt:
                vec[ten_v] = _toa_do(bt)
            else:
                vec[ten_v] = bt
        def gt(t, **b):
            if isinstance(vec[t], tuple):
                return V(tinh(vec[t][0], **b), tinh(vec[t][1], **b))
            return tinh(vec[t], W=WW, **b)
        if "cùng phương" in d:
            m = _so(a)
            u, v = gt("u", m=m), gt("v", m=m)
            assert abs(u.x * v.y - u.y * v.x) < 1e-9, d
        else:
            u = gt("u", m=0, n=0)
            mu, nu = gt("u", m=1, n=0) - u, gt("u", m=0, n=1) - u
            v = gt("v", m=0, n=0)
            m0, n0 = (v.x - u.x) / mu.x, (v.y - u.y) / nu.y
            if "Tìm $m$, $n$" in d:
                mm = re.match(r"\$m = (.+?)\$, \$n = (.+?)\$", a).groups()
                assert abs(tinh(mm[0]) - m0) < 1e-9 and abs(tinh(mm[1]) - n0) < 1e-9
            else:
                hoi = re.search(r"tính \$(.+?)\$", d).group(1)
                assert abs(so(a) - {"m + n": m0 + n0, "m - n": m0 - n0, "mn": m0 * n0}[hoi]) < 1e-9


def test_th052d():
    for s in range(SO_LAN):
        for ten in ("B10_TH052_MC_D_01", "B10_TH052_SA_D_01"):
            d, a, n, _, _ = _bat(ten, s)
            tv = {t: V(*[int(x) for x in re.search(r"\\overrightarrow\{%s\} = \\left\((-?\d+);\\ (-?\d+)\\right\)" % t,
                                                   d).groups()]) for t in "abc"}
            det = tv["a"].x * tv["b"].y - tv["a"].y * tv["b"].x
            x = (tv["c"].x * tv["b"].y - tv["c"].y * tv["b"].x) / det
            y = (tv["a"].x * tv["c"].y - tv["a"].y * tv["c"].x) / det
            if "MC" in ten:
                ok = lambda t: bang(tinh(t.strip("$").split(" = ")[1], W=tv), tv["c"])
                assert ok(a) and not any(ok(t) for t in n)
            else:
                hoi = re.search(r"Tính \$(.+?)\$", d).group(1)
                assert abs(so(a) - {"x + y": x + y, "x - y": x - y, "xy": x * y}[hoi]) < 1e-9


@pytest.mark.parametrize("dang", [1, 2])
def test_th053b(dang):
    WW = {"i": V(1, 0), "j": V(0, 1)}
    for s in range(SO_LAN):
        d, a, n, _, _ = _bat("B10_TH053_MC_B_01", s, dang)
        def gt(t, m=0):
            bt = re.search(r"\\overrightarrow\{%s\} = (.+?)\$" % t, d).group(1)
            if bt.startswith(r"\left("):
                x, y = _toa_do(bt)
                return V(tinh(x, m=m), tinh(y, m=m))
            return tinh(bt, W=WW, m=m)
        if "vuông" in d or r"\perp" in d:
            m = _so(a)
            assert abs(gt("u", m) * gt("v", m)) < 1e-9, d
        else:
            u, v = gt("u"), gt("v")
            goc = math.degrees(math.acos(max(-1.0, min(1.0, (u * v) / (abs(u) * abs(v))))))
            assert abs(_so(a) - goc) < 1e-4, d


# ------------------------------------------------------------------ VD
def test_vd054c():
    for s in range(SO_LAN):
        for ten in ("B10_VD054_MC_C_01", "B10_VD054_SA_C_01"):
            d, a, n, _, _ = _bat(ten, s)
            A, B = _diem(d, "A"), _diem(d, "B")
            if "MA + MB$" in d and r"\left|" not in d:
                f = lambda x: abs(A - V(x, 0)) + abs(B - V(x, 0))
            else:
                f = lambda x: abs((A - V(x, 0)) + (B - V(x, 0)))
            xm = _tam_toi_thieu(f)
            if "giá trị nhỏ nhất" in d:
                assert abs(so(a) - f(xm)) < 1e-6, d
            else:
                gt = _so(_toa_do(a)[0]) if "left" in a else so(a)
                assert abs(gt - xm) < 1e-5, (d, a, xm)


def test_vd054_sa_a():
    for s in range(SO_LAN):
        d, a, n, _, _ = _bat("B10_VD054_SA_A_01", s)
        A, B, C = _diem(d, "A"), _diem(d, "B"), _diem(d, "C")
        u, v = B - A, C - A
        assert abs(u * v) < 1e-9
        assert abs(so(a) - abs(u.x * v.y - u.y * v.x) / 2) < 1e-9


@pytest.mark.parametrize("dang", [1, 2])
def test_vd060e(dang):
    for s in range(SO_LAN):
        d, a, n, _, _ = _bat("B11_VD060_MC_E_01", s, dang)
        if "Hai người" in d:
            F1, F2, dd = [int(x) for x in re.findall(r"\$(\d+)\$ (?:N|m)", d)]
            gt = F1 * dd + F2 * dd * 0.5
        elif "sinh công" in d:
            F, A_ = int(re.search(r"\$(\d+)\$ N", d).group(1)), int(re.search(r"\$(\d+)\$ J", d).group(1))
            gt = A_ / (F * 0.5)
        else:
            F = int(re.search(r"\$(\d+)\$ N", d).group(1))
            dd = int(re.search(r"\$(\d+)\$ m", d).group(1))
            g = 0 if "cùng hướng với hướng" in d else int(re.search(r"góc \$(\d+)\^\{\\circ\}\$", d).group(1))
            gt = F * dd * math.cos(math.radians(g))
        if dang == 1:
            assert abs(_so(a) - gt) < 1e-6, (d, a)
            assert not any(abs(_so(x) - gt) < 1e-6 for x in n)
        else:
            assert abs(so(a) - gt) <= 0.5 + 1e-9 and len(a) <= 4, (d, a)


@pytest.mark.parametrize("dang", [1, 2])
def test_vd060f(dang):
    for s in range(SO_LAN):
        d, a, n, _, _ = _bat("B11_VD060_MC_F_01", s, dang)
        mu = so(re.search(r"cùng độ lớn \$([\d,]+)\$ D", d).group(1))
        if "AB$_3$" in d:
            gt = 0.0
        else:
            th = math.radians(int(re.search(r"bằng \$(\d+)\^\{\\circ\}\$", d).group(1)))
            gt = math.sqrt(2 * mu * mu * (1 + math.cos(th)))
        if dang == 1:
            assert abs(_so(a) - gt) < 1e-9, d
        else:
            assert abs(so(a) - gt) <= 0.005 + 1e-9, d


def _tam_giac_euler():
    while True:
        A, B, C = V(random.uniform(-6, 6), random.uniform(-6, 6)), V(random.uniform(-6, 6), random.uniform(-6, 6)), \
            V(random.uniform(-6, 6), random.uniform(-6, 6))
        if abs((B - A).x * (C - A).y - (B - A).y * (C - A).x) > 4:
            break
    # tam ngoai tiep: giai |O-A| = |O-B| = |O-C|
    a1, b1, c1 = 2 * (B.x - A.x), 2 * (B.y - A.y), B * B - A * A
    a2, b2, c2 = 2 * (C.x - A.x), 2 * (C.y - A.y), C * C - A * A
    det = a1 * b2 - a2 * b1
    O = V((c1 * b2 - c2 * b1) / det, (a1 * c2 - a2 * c1) / det)
    G = (A + B + C) / 3
    H = A + B + C - 2 * O
    assert abs((H - A) * (C - B)) < 1e-6 and abs((H - B) * (C - A)) < 1e-6      # truc tam that
    return {"A": A, "B": B, "C": C, "O": O, "G": G, "H": H, "I": (B + C) * 0.5}


def test_vd061b():
    for s in range(SO_LAN):
        d, a, n, g, _ = _bat("B11_VD061_SA_B_01", s)
        cac = [_tam_giac_euler() for _ in range(3)]
        if "trung điểm của cạnh" not in d:
            assert not any("I}" in x for x in _muc(d))
        _dem_kiem(d, a, lambda x: all(_dang_thuc(x, E) for E in cac), r"\textbf{sai}")
        d, a, n, g, _ = _bat("B11_VD061_MC_B_01", s)
        if "tam giác đều" in d:
            k = tinh(re.search(r"= (.*?)\\overrightarrow\{MO\}", a).group(1) or "1")
            assert abs(k - 1.5) < 1e-9
            continue
        cac = [_tam_giac_euler() for _ in range(3)]
        dung = lambda x: all(_dang_thuc(x, E) for E in cac)
        assert dung(a) and not any(dung(x) for x in n), (a, n)


def test_vd061c():
    for s in range(SO_LAN):
        for ten in ("B11_VD061_MC_C_01", "B11_VD061_SA_C_01"):
            d, a, n, _, _ = _bat(ten, s)
            L = int(re.search(r"AB = (\d+)", d).group(1))
            dk = re.search(r"thoả mãn \$(.+?)\$", d).group(1)
            R = so(a) if "SA" in ten else int(re.search(r"bán kính \$(\d+)\$", a).group(1))
            assert "tâm $I$" in a or "SA" in ten
            A, B = V(-L / 2, 0), V(L / 2, 0)
            l, r = dk.split(" = ")
            def thoa(Mp):
                E = {"A": A, "B": B, "M": Mp}
                if "overrightarrow" in l:
                    return abs(tinh(l, P=E) - int(r)) < 1e-9
                return abs(abs(Mp - A) ** 2 + abs(Mp - B) ** 2 - int(r)) < 1e-9
            for goc in (0.3, 1.7, 4):
                assert thoa(V(R * math.cos(goc), R * math.sin(goc))), d
            assert not thoa(V(R + 0.5, 0))


@pytest.mark.parametrize("dang", [1, 2])
def test_vd061d(dang):
    for s in range(SO_LAN):
        d, a, n, _, _ = _bat("B11_VD061_MC_D_01", s, dang)
        A, B = _diem(d, "A"), _diem(d, "B")
        if "MA^2 + MB^2" in d:
            f = lambda x: abs(A - V(x, 0)) ** 2 + abs(B - V(x, 0)) ** 2
        else:
            bt = re.search(r"của \$\\left\|(.+?)\\right\|\$", d).group(1)
            f = lambda x: abs(tinh(bt, P={"A": A, "B": B, "M": V(x, 0)}))
        gt = f(_tam_toi_thieu(f))
        assert abs(_so(a) - gt) < 1e-6, (d, a, gt)
        assert not any(abs(_so(x) - gt) < 1e-9 for x in n)
