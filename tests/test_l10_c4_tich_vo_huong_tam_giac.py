# -*- coding: utf-8 -*-
"""TH058_SA_A_03 va VD061_SA_E_01 (22/12/2026): tinh lai DAP SO bang toa do tu chinh de bai, doc lap voi cong thuc trong generator."""
import importlib.util
import math
import random
import re
import sys
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(GOC / "data" / "python_bank"))
_spec = importlib.util.spec_from_file_location("L10_C4_tvh", GOC / "data" / "python_bank" / "toan10" / "L10_C4.py")
M = importlib.util.module_from_spec(_spec)
sys.modules["L10_C4_tvh"] = M
_spec.loader.exec_module(M)


def _tam_giac(t):
    ab, ac, goc = (int(x) for x in re.search(r"AB=(\d+)\$, \$AC=(\d+)\$, \$\\widehat\{BAC\}=(\d+)\^", t).groups())
    A = (0.0, 0.0)
    C = (float(ac), 0.0)
    B = (ab * math.cos(math.radians(goc)), ab * math.sin(math.radians(goc)))
    return {"A": A, "B": B, "C": C}


def _dap(t):
    return int(re.search(r"\\shortans\{\s*\$?(-?\d+)\$?\}", t).group(1))


def _vec(P, X, Y):
    return (P[Y][0] - P[X][0], P[Y][1] - P[X][1])


def test_th058_sa_a_03():
    for sd in range(400):
        random.seed(sd)
        t = M.L10_C4_B11_TH058_SA_A_03(1)
        P = _tam_giac(t)
        canh = re.search(r"đoạn \$(AB|AC)\$", t).group(1)
        X, Y = canh[0], canh[1]
        E = Y                                        # dau mut con lai cua canh chua M
        if "trung điểm" in t:
            k = 0.5
        else:
            m = re.search(r"sao cho \$M(\w)=(\d)M(\w)\$|sao cho \$MA=(\d)M(\w)\$", t)
            tx = re.search(r"sao cho \$(.*?)\$", t).group(1)
            a, b = re.fullmatch(r"M(\w)=(\d)M(\w)", tx).group(1, 2), None
            m2 = re.fullmatch(r"M(\w)=(\d)M(\w)", tx)
            p1, n, p2 = m2.group(1), int(m2.group(2)), m2.group(3)      # M p1 = n * M p2
            # AM/AE: neu p1 = A (MA = n.ME) thi AM = n/(n+1) AE ; neu p1 = E (ME = n.MA) thi AM = 1/(n+1) AE
            k = n / (n + 1) if p1 == "A" else 1 / (n + 1)
        Mx = (P["A"][0] + k * (P[E][0] - P["A"][0]), P["A"][1] + k * (P[E][1] - P["A"][1]))
        P["M"] = Mx
        ve = re.search(r"Tính \$\\overrightarrow\{(\w)(\w)\}\\cdot\\overrightarrow\{(\w)(\w)\}\$", t).groups()
        u, w = _vec(P, ve[0], ve[1]), _vec(P, ve[2], ve[3])
        assert abs(u[0] * w[0] + u[1] * w[1] - _dap(t)) < 1e-6, t


def test_vd061_sa_e_01():
    for sd in range(400):
        random.seed(sd)
        t = M.L10_C4_B11_VD061_SA_E_01(1)
        P = _tam_giac(t)
        l, k = (int(x) for x in re.search(r"sao cho \$(\d+)MB=(\d+)MC\$", t).groups())     # l.MB = k.MC => BM = k/(k+l) BC
        t_ = k / (k + l)
        P["M"] = (P["B"][0] + t_ * (P["C"][0] - P["B"][0]), P["B"][1] + t_ * (P["C"][1] - P["B"][1]))
        u, w = _vec(P, "A", "M"), _vec(P, "B", "C")
        assert abs(u[0] * w[0] + u[1] * w[1] - _dap(t)) < 1e-6, t
