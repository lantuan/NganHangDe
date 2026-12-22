# -*- coding: utf-8 -*-
"""3 dang tu luan them 20/12/2026 (bo de on tap CKI). Dap so duoc tinh lai DOC LAP tu chinh van ban de bai (khong dung ham sinh)."""
import importlib.util, math, random, re, sys
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(GOC / "data" / "python_bank"))


def _nap(ten, tep):
    s = importlib.util.spec_from_file_location(ten, GOC / "data" / "python_bank" / "toan10" / tep)
    m = importlib.util.module_from_spec(s); sys.modules[ten] = m; s.loader.exec_module(m); return m


C4 = _nap("L10_C4_tl2012", "L10_C4.py")
C5 = _nap("L10_C5_tl2012", "L10_C5.py")
N = 300


def _so(x):
    return float(x.replace("{,}", ".").replace(",", ".").replace("\\,", ""))


def test_th051_th052():
    for i in range(N):
        random.seed(i)
        t = C4.L10_C4_TH051_TH052_TL_A_01(1)
        pts = re.findall(r"\\left\((-?\d+);\\ (-?\d+)\\right\)", t.split("\\loigiai")[0])
        (xa, ya), (xb, yb) = [(int(a), int(b)) for a, b in pts[:2]]
        m = re.search(r"Vậy \$M\\left\((-?\d+);\\ 0\\right\)", t)
        xm = int(m.group(1))
        assert (xm - xa) * (yb - ya) - (0 - ya) * (xb - xa) == 0
        d2 = (xb - xa) ** 2 + (yb - ya) ** 2
        assert "\\sqrt{%d}" % d2 in t


def test_th058_vd061_tam_giac_deu():
    for i in range(N):
        random.seed(i)
        t = C4.L10_C4_TH058_VD061_TL_A_01(1)
        a = int(re.search(r"cạnh bằng \$(\d+)\$", t).group(1))
        s = -a * a / 2
        # tich vo huong tinh bang toa do: A(0,0) B(a,0) C(a/2, a*sqrt3/2)
        A, B, C = (0, 0), (a, 0), (a / 2, a * math.sqrt(3) / 2)
        G = ((A[0] + B[0] + C[0]) / 3, (A[1] + B[1] + C[1]) / 3)
        dot = lambda P, Q, R: (Q[0]-P[0])*(R[0]-P[0]) + (Q[1]-P[1])*(R[1]-P[1])
        S = dot(G, A, B) + dot(G, B, C) + dot(G, C, A)
        assert abs(S - s) < 1e-9
        for _ in range(20):
            M = (random.uniform(-9, 9), random.uniform(-9, 9))
            T = dot(M, A, B) + dot(M, B, C) + dot(M, C, A)
            assert T >= s - 1e-9
        m = re.search(r"T_\{\\min\} = (-?[\d,]+)\$", t)
        assert abs(_so(m.group(1)) - s) < 1e-9


def test_th058_vd061_hinh_chu_nhat():
    for i in range(N):
        random.seed(i)
        t = C4.L10_C4_TH058_VD061_TL_A_02(1)
        p, q = [int(x) for x in re.search(r"\$AB = (\d+)\$, \$AD = (\d+)\$", t).groups()]
        A, B, C, D = (0, 0), (p, 0), (p, q), (0, q)
        dot = lambda P, Q, R: (Q[0]-P[0])*(R[0]-P[0]) + (Q[1]-P[1])*(R[1]-P[1])
        mn = -(p*p + q*q) / 2
        for _ in range(30):
            M = (random.uniform(-15, 15), random.uniform(-15, 15))
            assert dot(M, A, C) + dot(M, B, D) >= mn - 1e-9
        O = (p / 2, q / 2)
        assert abs(dot(M, A, C) + dot(M, B, D) - mn) > 0
        assert abs(dot(O, A, C) + dot(O, B, D) - mn) < 1e-9


def test_c5_th080_th081():
    for i in range(N):
        random.seed(i)
        t = C5.L10_C5_TH080_TH081_TL_A_01(1)
        X = sorted(int(x) for x in re.findall(r"\$(\d+)\$", t.split("\\begin{listEX}")[0].split("\\begin{center}")[1]))
        n = len(X); tb = sum(X) / n; ps = sum((x - tb) ** 2 for x in X) / n
        med = lambda Y: (Y[len(Y)//2] if len(Y) % 2 else (Y[len(Y)//2-1] + Y[len(Y)//2]) / 2)
        lo, hi = (X[:n//2], X[n//2+1:]) if n % 2 else (X[:n//2], X[n//2:])
        dq = med(hi) - med(lo)
        assert "R = %d" % (X[-1] - X[0]) in t
        assert abs(_so(re.search(r"\\Delta_Q = (\d+(?:,\d+)?)\$", t).group(1)) - dq) < 1e-9
        assert abs(_so(re.search(r"s\^2 = (\d+(?:,\d+)?),", t).group(1)) - ps) < 1e-9
