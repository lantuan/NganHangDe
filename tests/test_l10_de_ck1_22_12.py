# -*- coding: utf-8 -*-
"""Các dạng thêm 22/12/2026 từ đề CK1 Toán 10 (ma trận 1.1): tính lại đáp án ĐỘC LẬP bằng toạ độ từ chính đề bài.

L10_C4_TF_F, L10_C4_B11_VD061_TL_B (_01, _02), L10_C3_B6_VD036_SA_B_02, L10_C5_B13_TH076_MC_B / SA_B.
(L10_C5_TF_D kiểm chung ở test_l10_c5_tf_bang_tan_so.py.)
"""
import importlib.util
import math
import random
import re
import statistics
import sys
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(GOC / "data" / "python_bank"))


def _nap(c):
    sp = importlib.util.spec_from_file_location("L10_C%d_ck1" % c, GOC / "data/python_bank/toan10" / ("L10_C%d.py" % c))
    m = importlib.util.module_from_spec(sp)
    sys.modules[sp.name] = m
    sp.loader.exec_module(m)
    return m


C3, C4, C5 = _nap(3), _nap(4), _nap(5)


def _so(s):
    s = s.strip()
    if s in ("", "-"):
        return -1.0 if s else 1.0
    s = re.sub(r"\\dfrac\{(\d+)\}\{(\d+)\}", r"(\1/\2)", s)
    s = re.sub(r"(\d*)\\sqrt\{(\d+)\}", lambda m: "%s*%r" % (m.group(1) or 1, math.sqrt(int(m.group(2)))), s)
    return float(eval(s.replace("{,}", ".").replace(",", ".")))


VT = r"\\overrightarrow\{(\w)(\w)\}"


def _dung_tff(t, p, q, canh):
    P = {"A": (0, 0), "B": (p, 0), "C": (p, q), "D": (0, q), "O": (p / 2, q / 2)}
    P["M"] = tuple((x + y) / 2 for x, y in zip(P[canh[0]], P[canh[1]]))
    v = lambda x, y: (P[y][0] - P[x][0], P[y][1] - P[x][1])
    gan = lambda x, y: abs(x - y) < 1e-9
    m = re.fullmatch(r"\$" + VT + r"\\cdot" + VT + r"=(.*)\$", t)
    if m:
        a, b = v(*m.group(1, 2)), v(*m.group(3, 4))
        return gan(a[0] * b[0] + a[1] * b[1], _so(m.group(5)))
    m = re.fullmatch(r"\$" + VT + r"\+" + VT + r"=(.*)\$", t)
    if m:
        a, b, ve = v(*m.group(1, 2)), v(*m.group(3, 4)), m.group(5)
        r = (0, 0)
        if ve != r"\vec 0":
            k, x, y = re.fullmatch(r"(\d*)" + VT, ve).groups()
            r = tuple(int(k or 1) * c for c in v(x, y))
        return gan(a[0] + b[0], r[0]) and gan(a[1] + b[1], r[1])
    m = re.fullmatch(r"\$" + VT + r"=(.*?)" + VT + r"\$", t)
    if m:
        a, k, b = v(*m.group(1, 2)), _so(m.group(3)), v(*m.group(4, 5))
        return gan(a[0], k * b[0]) and gan(a[1], k * b[1])
    m = re.fullmatch(r"\$\\cos\\widehat\{(\w)M(\w)\}=(.*)\$", t) or re.fullmatch(r"Tam giác \$(\w)M(\w)\$ có góc \$M\$ là góc (nhọn|tù)", t)
    if m:
        a, b = v("M", m.group(1)), v("M", m.group(2))
        c = (a[0] * b[0] + a[1] * b[1]) / math.hypot(*a) / math.hypot(*b)
        return (c > 0) == (m.group(3) == "nhọn") if m.group(3) in ("nhọn", "tù") else gan(c, _so(m.group(3)))
    m = re.fullmatch(r"Khi điểm \$P\$ thay đổi trên cạnh \$(\w)(\w)\$, giá trị nhỏ nhất của \$\\overrightarrow\{P(\w)\}\\cdot\\overrightarrow\{P(\w)\}\$ bằng \$(.*)\$", t)
    if m:
        X, Y, U, V = (P[c] for c in m.group(1, 2, 3, 4))
        def f(k):
            z = (X[0] + k * (Y[0] - X[0]), X[1] + k * (Y[1] - X[1]))
            return (U[0] - z[0]) * (V[0] - z[0]) + (U[1] - z[1]) * (V[1] - z[1])
        f0, f1, f5 = f(0), f(1), f(0.5)                 # tam thức bậc hai theo k trên [0; 1]
        a = 2 * (f0 + f1 - 2 * f5)
        k0 = min(1, max(0, -(f1 - f0 - a) / (2 * a)))
        return gan(f(k0), _so(m.group(5)))
    m = re.fullmatch(r"Bán kính đường tròn ngoại tiếp tam giác \$(\w)M(\w)\$ bằng \$(.*)\$", t)
    if m:
        X, Y, Z = P[m.group(1)], P["M"], P[m.group(2)]
        dt = abs((Y[0] - X[0]) * (Z[1] - X[1]) - (Y[1] - X[1]) * (Z[0] - X[0])) / 2
        return gan(math.dist(X, Y) * math.dist(Y, Z) * math.dist(X, Z) / (4 * dt), _so(m.group(3)))
    m = re.fullmatch(r"Gọi \$H\$ là hình chiếu vuông góc của \$A\$ trên đường thẳng \$(\w)M\$ thì \$\\overrightarrow\{\wH\}=(.*?)\\overrightarrow\{\wM\}\$", t)
    if m:
        e, k = v(m.group(1), "M"), _so(m.group(2))
        H = (P[m.group(1)][0] + k * e[0], P[m.group(1)][1] + k * e[1])
        return gan(H[0] * e[0] + H[1] * e[1], 0)
    m = re.fullmatch(r"Điểm \$N\$ thuộc cạnh \$(\w)(\w)\$ sao cho \$AN\\perp (\w)M\$ thì \$(\w)N=(.*)\$|"
                     r"Điểm \$N\$ thuộc cạnh \$(\w)(\w)\$ sao cho \$AN\\perp (\w)M\$ thì \$CN=(.*)\$", t)
    assert m, t
    X, Y, E, Z, gt = m.group(1, 2, 3, 4, 5) if m.group(1) else (m.group(6), m.group(7), m.group(8), "C", m.group(9))
    e, d, x0 = v(E, "M"), v(X, Y), P[X]
    k = -(x0[0] * e[0] + x0[1] * e[1]) / (d[0] * e[0] + d[1] * e[1])       # N = X + k.XY, AN.EM = 0 (A là gốc)
    assert 0 < k < 1, t
    N = (x0[0] + k * d[0], x0[1] + k * d[1])
    return gan(math.dist(P[Z], N), _so(gt))


def test_tf_f(monkeypatch):
    kho = {}
    monkeypatch.setattr(C4, "TF_baitoan_du", lambda debai, ds, *a: kho.update(de=debai, ds=ds) or "")
    monkeypatch.setattr(C4, "y_dung", lambda ma, t: t)
    monkeypatch.setattr(C4, "y_sai", lambda ma, nn, t: t)
    for seed in range(400):
        random.seed(seed)
        C4.L10_C4_TF_F_01(1)
        p, q = (int(x) for x in re.search(r"AB=(\d+)\$, \$AD=(\d+)", kho["de"]).groups())
        assert p != q
        canh = re.search(r"cạnh \$(\w\w)\$", kho["de"]).group(1)
        for y in kho["ds"]:
            nhan = [r"\True" in t for t, _ in y]
            assert nhan.count(True) >= 3 and nhan.count(False) >= 3
            for (t, giai), dung in zip(y, nhan):
                assert _dung_tff(t.strip("{}") if False else t[1:-1].replace(r"\True ", ""), p, q, canh) == dung, (kho["de"], t)
                assert giai.startswith("Đúng." if dung else "Sai.")


def _tam_giac(t):
    c, b, g = (int(x) for x in re.search(r"AB=(\d+)\$ m, \$AC=(\d+)\$ m và \$\\widehat\{BAC\}=(\d+)", t).groups())
    return (c * math.cos(math.radians(g)), c * math.sin(math.radians(g))), (b, 0.0), b


def test_vd061_tl_b():
    for seed in range(200):
        for bt in (1, 2):
            random.seed(seed)
            t = getattr(C4, "L10_C4_B11_VD061_TL_B_0%d" % bt)(1)
            B, C, b = _tam_giac(t)
            M = ((B[0] + C[0]) / 2, B[1] / 2)
            dap = re.findall(r"\\SA\[4\]\{\$(.*?)\$\}", t)
            if bt == 1:
                am, an = map(int, dap)
                assert round(math.hypot(*M)) == am
            else:
                an = int(re.search(r"AN=(\d+)\$ m", t).group(1))
                assert round(math.dist(B, (an, 0))) == int(dap[1])
            assert 0 < an < b and abs((an - B[0]) * M[0] - B[1] * M[1]) < 1e-6


def test_vd036_sa_b_02():
    for seed in range(300):
        random.seed(seed)
        t = C3.L10_C3_B6_VD036_SA_B_02(1)
        d = int(re.search(r"AB = (\d+)", t).group(1))
        A, B = (int(re.search(r"\\widehat\{%s\} = (\d+)" % g, t).group(1)) for g in ("CAB", "CBA"))
        P = re.search(r"Khoảng cách từ \$(\w)\$ đến \$C\$", t).group(1)
        # C là giao của hai tia: AC từ toạ độ
        ta, tb = math.tan(math.radians(A)), math.tan(math.radians(B))
        x = d * tb / (ta + tb)
        kq = math.dist((x, x * ta), (0, 0) if P == "A" else (d, 0))
        dap = re.search(r"\\shortans\{\s*\$?([\d,]+)", t).group(1)
        assert dap == ("%.1f" % kq).replace(".", ",") and len(dap) <= 4


def test_th076_b():
    for seed in range(300):
        random.seed(seed)
        s = C5.L10_C5_B13_TH076_SA_B_01(1)
        random.seed(seed)
        m = C5.L10_C5_B13_TH076_MC_B_01(1)
        for t in (s, m):
            X = [int(x) for x in re.search(r"\\begin\{center\}\$(.*?)\.\$\\end", t).group(1).split(r";\quad ")]
            assert len(X) == 9
            me, tb = statistics.median(X), statistics.mean(X)
            la = min(X, key=lambda x: -abs(x - me))
            khac = [x for x in X if x != la]
            assert len(khac) == 8 and (tb > max(khac) or tb < min(khac)) and tb == int(tb)
            assert X[4] != me and me != 9                    # quên sắp xếp, nhầm cỡ mẫu: ra kết quả sai
            assert ("lớn hơn hẳn" in t) == (la > me)
            if t is s:
                assert int(re.search(r"\\shortans\{\s*\$?(\d+)", t).group(1)) == me
            else:
                pa = re.findall(r"\{((?:\\True )?(?:Trung vị|Số trung bình), bằng \$\d+\$)\}", t)
                assert len(set(pa)) == 4 and [p for p in pa if r"\True" in p] == [r"\True Trung vị, bằng $%d$" % me], pa


# 30/12/2026: test này đọc nguyên văn đề nên tắt macro ẩn mã lỗi (gan_ma.py); mã kiểm ở test_ma_loi_l10_gan_ma.py
import gan_ma as _gan_ma  # noqa: E402
import pytest as _pytest  # noqa: E402


@_pytest.fixture(autouse=True)
def _tat_ma():
    _gan_ma.BAT = False
    yield
    _gan_ma.BAT = True
