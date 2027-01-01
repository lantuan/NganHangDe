# -*- coding: utf-8 -*-
r"""Chương 6 lớp 10, các dạng bổ sung khi đối chiếu SGK, SBT (31/12/2026): tính lại đáp án ĐỘC LẬP từ đề đã in.

Không gọi hàm tính nào của ngân hàng: đọc số liệu trong câu hỏi, thử trực tiếp (duyệt giá trị, thay số) rồi so với đáp án.
Câu trắc nghiệm: xét cả bốn phương án, đúng một phương án đúng. Mỗi hàm 200 hạt giống.
"""
import json
import math
import random
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_l10_c6_b16_b18_29_12 import (C6, GOC, SS, _loi_van_goc, bang, bpt, bt, cau, cong_thuc,  # noqa: F401
                                       dinh, gia_tri, he_so, parabol_hinh, so, tap)

N = 200
LUOI = [Fr(i, 4) for i in range(-160, 161)]


def mot(ten, tinh):
    """MC và SA cùng dạng: giá trị đúng = tinh(đề)."""
    for l in ("MC", "SA"):
        for de, pa, kq in cau(ten % l, N):
            d = tinh(de)
            if pa is None:
                assert so(kq) == [d], (ten, de, kq, d)
            else:
                assert [so(p)[0] == d for _, p in pa] == [x for x, _ in pa], (ten, de, pa, d)


def tap_mc(ten, dk, sua=lambda p: p, luoi=LUOI):
    """MC có phương án là tập hợp: phương án đúng khi và chỉ khi trùng dk(đề) trên mọi điểm thử."""
    for de, pa, _ in cau(ten, N):
        f = dk(de)
        for dung, p in pa:
            g = tap(sua(p))
            assert all(g(x) == f(x) for x in luoi) == dung, (ten, de, p)


def dem(ten, dk, luoi=range(-300, 301)):
    for de, _, kq in cau(ten, N):
        f = dk(de)
        assert sum(1 for m in luoi if f(m)) == int(kq), (ten, de, kq)


def bo(s):
    """Tập hợp có dạng khoảng, đoạn, {..}, R, R trừ {..}."""
    return s.replace("D =", "").strip()


def tap(s, _goc=tap):  # noqa: F811 - thêm R trừ nhiều số
    if "setminus" in s:
        ds = so(s)
        return lambda x: x not in ds
    return _goc(s.strip("$ "))


# ------------------------------------------------------------------ Bài 15
def _bang(de):
    h = re.findall(r"\$[xy]\$ & (.*?) \\\\\\hline", de)
    return [so(t) for t in h]


def test_bang():
    for de, pa, _ in cau("B15_NB087_MC_C_01", N):
        x, y = _bang(de)
        assert len(set(x)) == 6
        can = set(y if "Tập giá trị của" in de else x)
        for dung, p in pa:
            assert (r"\{" in p and set(so(p)) == can) == dung
    for de, _, kq in cau("B15_NB087_SA_C_01", N):
        assert len(set(_bang(de)[1])) == int(kq)


def _xac_dinh(de):
    ct = re.search(r"\$y = (.*?)\$", de).group(1)
    if ct.startswith(r"\dfrac"):
        tu, mau = re.match(r"\\dfrac\{(.*?)\}\{(.*)\}$", ct).groups()
        if "sqrt" in mau:
            g = bt(re.search(r"\\sqrt\{(.*)\}", mau).group(1))
            return lambda x: g(x=x) > 0
        g = bt(mau)
        return lambda x: g(x=x) != 0
    ds = [bt(t) for t in re.findall(r"\\sqrt\{(.*?)\}", ct)]
    assert ds
    return lambda x: all(g(x=x) >= 0 for g in ds)


def test_tap_xac_dinh():
    tap_mc("B15_NB087_MC_A_03", _xac_dinh, bo)
    tap_mc("B17_TH101_MC_B_01", _xac_dinh, bo)
    dem("B17_TH101_SA_B_01", _xac_dinh)
    for de, _, kq in cau("B15_NB087_SA_A_03", N):
        f = _xac_dinh(de)
        if "n - m" in de:
            r = [x for x in range(-50, 51) if not f(x)]
            assert len(r) == 2 and r[1] - r[0] == int(kq)
        else:
            r = [x for x in range(-50, 51) if f(x)]
            assert (min(r) if "nhỏ nhất" in de else max(r)) == int(kq)


def test_tap_gia_tri():
    for de, pa, _ in cau("B15_NB087_MC_D_01", N):
        f = bt(cong_thuc(de))
        for dung, p in pa:
            g = tap(p)
            if r"x \in" in de:
                u, v = so(re.search(r"\\in \\left\[(.*?)\\right\]", de).group(1))
                lo, hi = sorted((f(x=u), f(x=v)))
                ok = lambda y: lo <= y <= hi
            else:
                k, a = f(x=0), f(x=1) - f(x=0)
                ok = lambda y: (y - k) * a >= 0
            assert all(g(y) == ok(y) for y in LUOI) == dung, (de, p)
    for de, _, kq in cau("B15_NB087_SA_D_01", N):
        f = bt(cong_thuc(de))
        u, v = so(re.search(r"\\in \\left\[(.*?)\\right\]", de).group(1))
        lo, hi = sorted((f(x=u), f(x=v)))
        assert len([y for y in range(-99, 99) if lo <= y <= hi]) == int(kq)
    for de, pa, _ in cau("B16_TH094_MC_B_01", N):
        a = he_so(cong_thuc(de))[0]
        y0 = dinh(cong_thuc(de))[1]
        for dung, p in pa:
            assert all(tap(p)(y) == ((y - y0) * a >= 0) for y in LUOI) == dung
    for de, _, kq in cau("B16_TH094_SA_B_01", N):
        assert dinh(cong_thuc(de))[1] == int(kq)
        assert (he_so(cong_thuc(de))[0] > 0) == (r"\left[m" in de)


def test_bieu_do():
    def tinh(de):
        cot = {}
        for a, y, x in re.findall(r"rectangle \(([\d.]+),(\d+)\);\\node\[below\] at \(\d+,0\) \{\\scriptsize \$(\d+)\$\}", de):
            cot[int(x)] = int(y)
        assert len(cot) == 5
        m = re.search(r"f\\left\((\d+)\\right\) ([+-]) f\\left\((\d+)\\right\)", de)
        return cot[int(m[1])] + (1 if m[2] == "+" else -1) * cot[int(m[3])]
    mot("B15_TH088_%s_A_04", tinh)


def test_tim_x():
    for l in ("MC", "SA"):
        for de, pa, kq in cau("B15_TH088_%s_B_01" % l, N):
            f = bt(re.search(r"f\(x\) = (.*?)\$", de).group(1))
            k = so(re.findall(r"f\(x\) = (-?\d+)\$", de)[-1])[0]
            ng = {x for x in range(-60, 61) if f(x=x) == k}
            if pa is None:
                assert int(kq) in ng and (len(ng) == 1 or int(kq) > 0)
            else:
                assert [set(so(p)) == ng for _, p in pa] == [d for d, _ in pa]


def test_don_dieu():
    for de, pa, _ in cau("B15_TH090_MC_B_01", N):
        dau = 1 if "đồng biến" in de else -1
        for dung, p in pa:
            if "Hàm số $y" in de:
                f, D = bt(cong_thuc(de)), tap(p)
            else:
                f, D = bt(p.strip("$").split("= ", 1)[1]), lambda x: True
            xs = [x for x in LUOI if D(x)]
            assert all((f(x=b) - f(x=a)) * dau > 0 for a, b in zip(xs, xs[1:])) == dung, (de, p)
    for de, _, kq in cau("B15_TH090_SA_B_01", N):
        f = bt(cong_thuc(de))
        d = so(re.search(r"tăng thêm \$(\d+)\$", de).group(1))[0]
        h = f(x=7 + d) - f(x=7)
        assert abs(h) == int(kq) and ("tăng bao" in de) == (h > 0)


def _thue(de):
    p1, n0, p2 = so(de)[:3]
    return lambda x: sum(p1 if i <= n0 else p2 for i in range(1, x + 1))


def _tien_bac(de):
    s = [Fr(t.replace(r"\,", "").replace(",", ".")) for t in re.findall(r"\$(\d+(?:\\,\d{3})?)\$", de)]
    w, g1, _, w2, g2, _, g3, x = s
    return sum(g1 if i <= w else g2 if i <= w2 else g3 for i in range(1, int(x) + 1)) / 1000


def _gio(a, b):
    return Fr(a) + (Fr(b) / 60 if b else 0)


def _gap(de):
    m = re.search(r"Lúc \$(\d+)\$ giờ(?: \$(\d+)\$ phút)?, một .*?\$(\d+)\$ km/h\. Lúc \$(\d+)\$ giờ(?: \$(\d+)\$ phút)?, .*?\$(\d+)\$ km/h", de)
    t1, v1, t2, v2 = _gio(m[1], m[2]), int(m[3]), _gio(m[4], m[5]), int(m[6])
    k = re.search(r"sau trường \$(\d+)\$", de)
    d = int(k[1]) if k else 0
    # vị trí s: thời điểm hai xe tới s bằng nhau  t1 + s/v1 = t2 + (s + d)/v2
    s = (t2 - t1 + Fr(d, v2)) / (Fr(1, v1) - Fr(1, v2))
    assert s > 0
    return s


def test_ham_tung_khoang():
    mot("B15_VD092_%s_A_03", lambda de: _thue(de)(int(so(de)[3])))
    mot("B15_VD092_%s_B_05", lambda de: max(x for x in range(1, 60) if _thue(de)(x) <= so(de)[3]))
    mot("B15_VD092_%s_B_06", _tien_bac)
    mot("B15_VD092_%s_C_01", _gap)


# ------------------------------------------------------------------ Bài 16
def test_dau_b_delta():
    for de, pa, _ in cau("B16_TH097_MC_A_04", N):
        if "hình vẽ" in de:
            a, u, k = parabol_hinh(de)
        else:
            a = 1 if re.search("hoàn toàn phía trên|đỉnh nằm phía dưới|lại nằm phía trên", de) else -1
            u, k = 1, (0 if "tiếp xúc" in de else -a if "hai điểm" in de else a)
        gt = {"a": a, "b": -2 * a * u, r"\Delta": -4 * a * k}
        for dung, p in pa:
            ds = re.findall(r"\$(a|b|\\Delta) (<|>|=) 0\$", p)
            assert len(ds) == 2
            assert all((gt[t] < 0, gt[t] == 0, gt[t] > 0)["<=>".index(s)] for t, s in ds) == dung


@pytest.mark.parametrize("v", [1, 2, 3])
def test_xac_dinh_parabol(v):
    def dk(de):
        diem = re.findall(r"\$(I|A|B)\\left\((-?\d+);\\ (-?\d+)\\right\)", de)
        truc = re.search(r"đường thẳng \$x = (-?\d+)\$", de)
        c = re.search(r"bx ([+-]) (\d+)\$", de)

        def ok(a, b, c1):
            f = lambda x: a * x * x + b * x + c1
            r = a != 0 and all(f(int(x)) == int(y) for _, x, y in diem)
            for t, x, _ in diem:
                r = r and (t != "I" or -b == 2 * a * int(x))
            if truc:
                r = r and -b == 2 * a * int(truc[1])
            if c:
                r = r and c1 == int(c[1] + c[2])
            return r
        assert len(diem) + bool(truc) == 2
        return ok
    for de, pa, _ in cau("B16_TH097_MC_C_0%d" % v, N):
        for dung, p in pa:
            assert dk(de)(*he_so(p.strip("$").split("= ", 1)[1])) == dung
    for de, _, kq in cau("B16_TH097_SA_C_0%d" % v, 60):
        ok = dk(de)
        c = re.search(r"bx ([+-]) (\d+)\$", de)
        cs = [int(c[1] + c[2])] if c else range(-60, 61)
        ng = {(a, b) for a in range(-9, 10) for b in range(-40, 41) for z in cs if ok(a, b, z)}
        assert len(ng) == 1 and next(iter(ng))[0] - next(iter(ng))[1] == int(kq)


def _rao(de):
    L = so(de)[0]
    n = 3 if "ở giữa" in de else 2                      # số hàng lưới theo một hướng
    return max(Fr(x, 4) * (L - n * Fr(x, 4)) / 2 for x in range(1, int(4 * L / n)))


def _duong(de, bien):
    s = re.search(r"\$[hy] = (.*?)\$ \(mét\)", de).group(1)
    f = bt(s)
    return lambda x: f(**{bien: x})


def _nghiem_duong(f, buoc):
    r = [Fr(i) * buoc for i in range(1, 4000) if f(Fr(i) * buoc) == 0]
    assert len(r) == 1
    return r[0]


def _mo_hinh(de):
    nam, y = [int(t) for t in re.findall(r"\$(20\d\d)\$", de)], None
    ys = [so(t)[0] for t in re.findall(r"\$y = (\d+(?:,\d+)?)\$", de)]
    k = nam[-1] - nam[0]
    c = ys[0]
    if "đỉnh" in de:
        a, b = ys[1] - c, 0
    else:
        a = (ys[2] - 2 * ys[1] + c) / 2
        b = ys[1] - c - a
    return a * k * k + b * k + c


def _gia(de):
    a, b = so(re.search(r"\$(\d+ - \d+)x\$", de).group(1).replace(" - ", " "))
    tot = max(range(1, 200), key=lambda x: x * (a - b * x))
    return tot


def test_thuc_te_b16():
    mot("B16_VD098_%s_B_03", _rao)
    mot("B16_VD098_%s_C_02", _gia)
    mot("B16_VD098_%s_D_01", lambda de: _nghiem_duong(_duong(de, "t"), Fr(1, 10)))
    mot("B16_VD098_%s_D_02", lambda de: _nghiem_duong(_duong(de, "x"), Fr(1)))
    for v in ("D_01", "D_02"):
        for de, _, _ in cau("B16_VD098_SA_" + v, N):     # độ cao ban đầu trong lời dẫn khớp công thức
            assert _duong(de, "t" if v == "D_01" else "x")(0) == so(de)[0]
    mot("B16_VD098_%s_E_01", _mo_hinh)
    mot("B16_VD098_%s_E_02", _mo_hinh)


# ------------------------------------------------------------------ Bài 17
def _tham_m(de):
    s = re.search(r"\$(?:f\(x\) = )?(x\^2 .*?)(?: = 0)?\$", de).group(1)
    f = bt(s)

    def delta(m):
        c = f(x=0, m=m)
        b = f(x=1, m=m) - 1 - c
        return b * b - 4 * c, c
    if "trái dấu" in de:
        return lambda m: delta(m)[1] < 0
    if "hai nghiệm phân biệt" in de:
        return lambda m: delta(m)[0] > 0
    if "có nghiệm" in de:
        return lambda m: delta(m)[0] >= 0
    if "vô nghiệm" in de:
        return lambda m: delta(m)[0] <= 0
    assert "f(x) > 0$ với mọi" in de
    return lambda m: delta(m)[0] < 0


def _dk_m(p):
    kq = []
    for t in p.split("hoặc"):
        t = t.strip(" $")
        q = re.match(r"(-?\d+) (<|\\le) ([mx]) (<|\\le) (-?\d+)$", t)
        if q:
            kq.append(lambda m, q=q: SS[q[2]](int(q[1]), m) and SS[q[4]](m, int(q[5])))
        else:
            q = re.match(r"[mx] (<|>|\\le|\\ge) (-?\d+)$", t)
            kq.append(lambda m, q=q: SS[q[1]](m, int(q[2])))
    return lambda m: any(f(m) for f in kq)


@pytest.mark.parametrize("v", ["B_02", "C_01", "C_02"])
def test_tham_so_m(v):
    for de, pa, _ in cau("B17_TH100_MC_" + v, N):
        f = _tham_m(de)
        for dung, p in pa:
            assert all(_dk_m(p)(m) == f(m) for m in LUOI) == dung, (de, p)
    dem("B17_TH100_SA_" + v, _tham_m, range(-10, 11) if v == "C_01" else range(-100, 101))


def _so_can(s):
    m = re.match(r"(-?\d+) ([+-]) \\sqrt\{(\d+)\}$", s.strip())
    return int(m[1]) + (1 if m[2] == "+" else -1) * math.sqrt(int(m[3]))


def test_nghiem_chua_can():
    for de, pa, _ in cau("B17_TH101_MC_A_04", N):
        f = bpt(re.search(r"bất phương trình \$(.*?)\$", de).group(1))
        kin = r"\le" in de or r"\ge" in de
        for dung, p in pa:
            kh = re.findall(r"\\left([\[(])(.*?);\\ (.*?)\\right([\])])", p)
            v = lambda s: -1e9 if s.startswith("-\\infty") else 1e9 if "infty" in s else _so_can(s)
            ok = all(any(v(a) < x < v(b) for _, a, b, _ in kh) == f(x) for x in LUOI)
            ok = ok and all((d == "[") == kin for d, a, _, _ in kh if "infty" not in a)
            assert ok == dung, (de, p)
    for de, pa, _ in cau("B18_TH105_MC_A_04", N):
        P, Q = re.search(r"\$\\sqrt\{(.*?)\} = (.*?)\$", de).groups()
        a, b, c = he_so(P)
        q0 = bt(Q)(x=0)
        A, B, C = a - 1, b - 2 * q0, c - q0 * q0
        D = B * B - 4 * A * C
        ng = [float(-B + s * math.sqrt(D)) / float(2 * A) for s in (-1, 1)]
        ng = sorted(x for x in ng if x + q0 >= 0)
        assert len(ng) == 1
        for dung, p in pa:
            t = [] if "varnothing" in p else sorted(_so_can(z) for z in re.search(r"\\\{(.*)\\right", p).group(1).split(r";\ "))
            assert (len(t) == 1 and abs(t[0] - ng[0]) < 1e-9) == dung


def _hinh_hoc(de):
    d = so(de)[0]
    if "hình vuông" in de:
        Q = so(re.search(r"không vượt quá \$(\d+)\$", de).group(1))[0]
        return lambda x: 0 <= x <= d and x * x + (d - x) ** 2 <= Q
    s = re.search(r"không nhỏ hơn \$(.*?)\$", de).group(1)
    n = so(s)
    S = Fr(n[0], 2) if "frac" in s else n[0]             # hệ số của pi
    return lambda x: 0 <= x <= d and Fr(1, 4) * (d * d - x * x - (d - x) ** 2) >= S


def _bay(de):
    f = _duong(de, "x")
    H = so(re.search(r"lớn hơn \$(.*?)\$", de).group(1))[0]
    return lambda x: x >= 0 and f(x) > H


def test_thuc_te_b17():
    for ten, dk in (("B17_VD103_MC_D_01", _hinh_hoc), ("B17_VD103_MC_E_01", _bay)):
        for de, pa, _ in cau(ten, N):
            f = dk(de)
            for dung, p in pa:
                assert all(_dk_m(p)(x) == f(x) for x in LUOI) == dung, (de, p)
    for de, _, kq in cau("B17_VD103_SA_D_01", N):
        assert max(x for x in LUOI if _hinh_hoc(de)(x)) == int(kq)
    for de, _, kq in cau("B17_VD103_SA_E_01", N):
        r = [x for x in range(0, 200) if _bay(de)(x)]
        assert max(r) - min(r) + 2 == int(kq)            # khoảng mở, hai đầu mút nguyên


# ------------------------------------------------------------------ Bài 18
def test_dan_den_phuong_trinh_can():
    def hen(de):
        d, L, v1, v2 = so(de)[:4]
        r = [x for x in range(0, int(L) + 1) if v2 * v2 * (x * x + d * d) == v1 * v1 * (L - x) ** 2]
        assert len(r) == 1
        return r[0]

    def canh(de):
        a, L, k = (int(so(t)[0]) for t in re.search(r"AB = (\d+)\$.*?AD = (\d+)\$.*?BM = (\d+) MD", de).groups())
        r = [x for x in range(0, L + 1) if x * x + a * a == (k * (L - x)) ** 2]
        assert len(r) == 1
        return r[0]
    mot("B18_TH105_%s_C_01", hen)
    mot("B18_TH105_%s_C_02", canh)


# ------------------------------------------------------------------ mã lỗi, bản Anh
MOI = [t for t in dir(C6) if re.match(r"L10_C6_B", t) and re.search(
    r"NB087_.._[CD]_|NB087_.._A_03|TH088_.._A_04|TH088_.._B_|TH090_.._B_|VD092_.._A_03|VD092_.._B_0[56]|VD092_.._C_|TH094_.._B_|"
    r"TH097_MC_A_04|TH097_.._C_|VD098_.._B_03|VD098_.._C_02|VD098_.._[DE]_|TH100_.._B_02|TH100_.._C_|TH101_MC_A_04|TH101_.._B_|"
    r"VD103_.._[DE]_|TH105_MC_A_04|TH105_.._C_", t)]


def test_moi_ham_moi_deu_co_ma_loi_dung_bang():
    bang_ml = json.loads((GOC / "data/ma_loi/L10_C6.json").read_text(encoding="utf-8"))
    anh = json.loads((GOC / "data/i18n/ma_loi_en.json").read_text(encoding="utf-8"))
    assert len(MOI) == 59
    for t in MOI:
        m = re.match(r"L10_C6_(B\d+)_[A-Z]+(\d+)", t)
        k = "L10_C6_%s_%s" % m.groups()
        for s in range(N):
            random.seed(s)
            c = getattr(C6, t)(1)
            ma = re.findall(r"\\khoaloi\{(\d\d)\}", c) + re.findall(r"\\khoaloiSA\{[^{}]*\}\{(\d\d)\}", c)
            assert ma, (t, s)
            for x in ma:
                if int(x) < 80:
                    assert x in bang_ml[k]["ma"] and k + "." + x in anh, (t, x)


def test_ban_anh_cung_so_lieu():
    import importlib.util
    sp = importlib.util.spec_from_file_location("L10_C6_en_31", GOC / "data/python_bank_en/toan10/L10_C6.py")
    E = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(E)
    lay = lambda s: sorted(re.findall(r"\d+", s))
    for t in MOI:
        for s in range(60):
            random.seed(s)
            a = getattr(C6, t)(1)
            random.seed(s)
            b = getattr(E, t)(1)
            assert lay(a) == lay(b), (t, s)
            assert not re.search("[ăâđêôơưáàảãạéèẻẽẹíìỉĩịóòỏõọúùủũụýỳ]", b), (t, s)
