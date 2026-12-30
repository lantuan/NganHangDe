# -*- coding: utf-8 -*-
r"""Chương 6 lớp 10, Bài 16, 17, 18 (các hàm thêm 29/12/2026 và các hàm _01 cũ): tính lại đáp án ĐỘC LẬP.

Không gọi hàm tính nào của ngân hàng: chỉ đọc đề, phương án, hình vẽ rồi thử lại bằng cách thay số. Với câu trắc nghiệm,
MỌI phương án đều được xét (đúng một phương án đúng, ba phương án kia sai). Muốn chạy nhiều hơn: CHV_LAN=2000 pytest ...
"""
import importlib.util
import os
import random
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

import pytest

GOC = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(GOC / "data" / "python_bank"))
_sp = importlib.util.spec_from_file_location("L10_C6_b1618", GOC / "data/python_bank/toan10/L10_C6.py")
C6 = importlib.util.module_from_spec(_sp)
sys.modules[_sp.name] = C6
_sp.loader.exec_module(C6)
import cach_hoi  # noqa: E402


@pytest.fixture(autouse=True)
def _loi_van_goc(monkeypatch):
    """Test toán đọc đề bằng mẫu câu gốc nên tắt phần đổi lời văn (đã có test_cach_hoi.py)."""
    monkeypatch.setattr(cach_hoi, "BAT", False)
LAN = int(os.environ.get("CHV_LAN", "120"))
LUOI = [Fr(i, 4) for i in range(-160, 161)]          # các điểm thử của tập nghiệm


def sinh(ten, lan=None):
    for s in range(lan or LAN):
        random.seed(s)
        yield getattr(C6, "L10_C6_" + ten)(1)


def ngoac(s, i):
    """Nội dung cặp ngoặc nhọn mở tại s[i]."""
    d = 0
    for j in range(i, len(s)):
        if s[j] == "{" and s[j - 1] != "\\":
            d += 1
        elif s[j] == "}" and s[j - 1] != "\\":
            d -= 1
            if d == 0:
                return s[i + 1:j], j + 1
    raise ValueError(s[i:])


def cau(ten, lan=None):
    """(đề, [(đúng?, phương án)], đáp số)."""
    for t in sinh(ten, lan):
        de = t.split(r"\loigiai")[0]
        if "_SA_" in ten:
            kq = re.search(r"\\shortans\{\s*\$?(.*?)\$?\}", de).group(1).strip()
            assert 1 <= len(kq) <= 4, kq
            yield de.split(r"\shortans")[0], None, kq
        else:
            de, pa = de.split(r"\choice")
            ds, i = [], 0
            while "{" in pa[i:]:
                x, i = ngoac(pa, pa.index("{", i))
                ds.append((r"\True" in x, re.sub(r"\\True|\\khoaloi\{\d\d\}", "", x).strip()))
            assert len(ds) == 4 and len({x for _, x in ds}) == 4 and sum(d for d, _ in ds) == 1, ds
            assert not any(x.endswith(".") for _, x in ds)
            yield de, ds, next(x for d, x in ds if d)


def so(s):
    return [Fr(x.replace(",", ".")) for x in re.findall(r"-?\d+(?:,\d+)?", s)]


def bt(s):
    """Biểu thức LaTeX (đa thức của x, m, t) -> hàm."""
    s = s.replace(r"\left", "").replace(r"\right", "").replace(r"\cdot", "*").replace("^", "**").replace(",", ".")
    s = re.sub(r"(\d(?:\.\d+)?)\s*(?=[xmt(])", r"\1*", s)
    s = re.sub(r"([)xmt])\s*(?=[xmt(])", r"\1*", s)
    s = re.sub(r"(?<![\w.*])(\d+\.\d+|\d+)(?![\w.])", r"Fr('\1')", re.sub(r"\*\*2", "@", s)).replace("@", "**2")
    return lambda **k: eval(s, {"Fr": Fr}, {a: Fr(b) for a, b in k.items()})


def he_so(s):
    f = bt(s)
    c, p, q = f(x=0), f(x=1), f(x=-1)
    return (p + q) / 2 - c, (p - q) / 2, c


def dinh(s):
    a, b, c = he_so(s)
    x = -b / (2 * a)
    return x, a * x * x + b * x + c


def tap(s):
    """Tập nghiệm viết bằng LaTeX -> hàm kiểm tra x thuộc tập."""
    s = s.replace("$", "").replace("S =", "").strip()
    if s == r"\mathbb{R}":
        return lambda x: True
    if s == r"\varnothing":
        return lambda x: False
    if "setminus" in s:
        b = so(s)[0]
        return lambda x: x != b
    if s.startswith(r"\left\{"):
        ds = so(s)
        return lambda x: x in ds
    ph = []
    for m, u, v, d in re.findall(r"\\left([\[(])(.*?);\\ (.*?)\\right([\])])", s):
        lo = None if "infty" in u else Fr(u)
        hi = None if "infty" in v else Fr(v)
        assert lo is None or hi is None or lo < hi
        ph.append((lo, hi, m == "[", d == "]"))
    assert ph, s
    return lambda x: any((lo is None or x > lo or (dl and x == lo)) and (hi is None or x < hi or (dh and x == hi))
                         for lo, hi, dl, dh in ph)


SS = {"<": lambda u, v: u < v, ">": lambda u, v: u > v, r"\le": lambda u, v: u <= v, r"\ge": lambda u, v: u >= v}


def bpt(s):
    """'P < Q' -> hàm x -> đúng/sai."""
    m = re.match(r"(.*?)\s*(<|>|\\le(?!f)|\\ge)\s*(.*)$", s.strip().strip("$"))
    f, g = bt(m[1]), bt(m[3])
    return lambda x: SS[m[2]](f(x=x), g(x=x))


def bang(f, g):
    return all(f(x) == g(x) for x in LUOI)


def parabol_hinh(h):
    """(a, xi, yi) hoặc hàm số từ lệnh plot trong hình."""
    m = re.search(r"plot\(\\x,\{\((-?[\d.]+)\)\*\(\\x-\((-?[\d.]+)\)\)\*\(\\x-\((-?[\d.]+)\)\)\+\((-?[\d.]+)\)\}\)", h)
    if m:
        a, u, v, k = (Fr(t) for t in m.groups())
        assert u == v
        return a, u, k
    a, b, c = (Fr(t) for t in re.search(r"plot\(\\x,\{\((-?[\d.]+)\)\*\(\\x\)\*\(\\x\) \+ \((-?[\d.]+)\)\*\(\\x\) \+ "
                                        r"\((-?[\d.]+)\)\}\)", h).groups())
    return a, -b / (2 * a), c - b * b / (4 * a)


def gia_tri(p):
    a, u, k = p
    return lambda x: a * (x - u) ** 2 + k


def cong_thuc(de, dau=r"\$y = (.*?)\$"):
    return re.search(dau, de).group(1)


# ------------------------------------------------------------------ BÀI 16
@pytest.mark.parametrize("ten", ["B16_NB096_MC_A_02"])
def test_truc_doi_xung(ten):
    for de, pa, _ in cau(ten):
        k = so(re.search(r"\$x = (.*?)\$", de).group(1))[0]
        for dung, p in pa:
            assert (dinh(p.strip("$").split("= ", 1)[1])[0] == k) == dung


def test_dinh():
    for de, pa, _ in cau("B16_NB096_MC_A_01"):
        x, y = dinh(cong_thuc(de))
        for dung, p in pa:
            u, v, t = so(p)
            assert ((u, v, t) == (x, y, x) and "đối xứng $x" in p) == dung
    for de, _, kq in cau("B16_NB096_SA_A_01"):
        assert so(kq)[0] == dinh(cong_thuc(de))[0]
    for de, _, kq in cau("B16_NB096_SA_A_02"):
        assert so(kq)[0] == dinh(cong_thuc(de))[1]


def test_giao_oy():
    for de, pa, _ in cau("B16_NB096_MC_B_01"):
        c = he_so(cong_thuc(de))[2]
        for dung, p in pa:
            assert (so(p) == [0, c]) == dung
    for de, _, kq in cau("B16_NB096_SA_B_01"):
        assert so(kq)[0] == he_so(cong_thuc(de))[2]


def _dung_parabol(p):
    """Phát biểu về y = ax^2 + bx + c đúng hay sai: thử trên nhiều bộ (a, b, c)."""
    for a, b, c in [(1, 2, 5), (-1, 4, 3), (2, -8, 1), (-3, 6, 7), (1, -6, 2)]:
        a, b, c = Fr(a), Fr(b), Fr(c)
        D, x, y = b * b - 4 * a * c, -b / (2 * a), c - b * b / (4 * a)
        gt = {r"-\dfrac{b}{2a}": -b / (2 * a), r"\dfrac{b}{2a}": b / (2 * a), r"-\dfrac{\Delta}{4a}": -D / (4 * a),
              r"\dfrac{\Delta}{4a}": D / (4 * a), "a": a, "b": b, "c": c}
        m = re.search(r"I\\left\((.*?);\\ (.*?)\\right\)", p)
        if m:
            ok = (gt[m[1]], gt[m[2]]) == (x, y)
        elif "Trục đối xứng" in p:
            m = re.search(r"\$([xy]) = (.*?)\$", p)
            ok = m[1] == "x" and gt[m[2]] == x
        elif "cắt trục tung" in p:
            ok = gt[re.search(r"bằng \$(\w)\$", p)[1]] == c
        elif "bề lõm" in p:
            ok = ("a > 0" in p) == ("lên trên" in p)
        elif "trục đối xứng của" in p:
            ok = True
        elif "trên trục tung" in p:
            ok = x == 0
        elif "trên trục hoành" in p:
            ok = y == 0
        else:
            raise AssertionError(p)
        if not ok:
            return False
    return True


def _dung_dau(p):
    """Phát biểu về dấu của tam thức đúng hay sai: thử trên nhiều tam thức."""
    ds = {"<": [(1, 2, 5), (-1, 2, -5), (2, 1, 1), (-2, 3, -4)], "=": [(1, -4, 4), (-1, 2, -1), (-2, 8, -8), (1, 2, 1)],
          ">": [(1, -5, 6), (-1, 5, -6), (2, 0, -8), (-1, 0, 9)]}[re.search(r"\\Delta ([<=>]) 0", p)[1]]
    for a, b, c in ds:
        f = lambda x: a * x * x + b * x + c
        dt = b * b - 4 * a * c
        x1, x2 = sorted(((-b - dt ** .5) / (2 * a), (-b + dt ** .5) / (2 * a))) if dt >= 0 else (0, 0)
        for x in LUOI:
            if r"\in \left(x_1" in p and not x1 < x < x2:
                continue
            if "infty" in p and x1 <= x <= x2:
                continue
            if r"\ne" in p and x == Fr(-b, 2 * a):
                continue
            v = f(x)
            ok = v < 0 if "f(x) < 0$" in p else (v * a > 0 if "cùng dấu" in p else v * a < 0)
            if not ok:
                return False
    return True


@pytest.mark.parametrize("ten,xet", [("B16_NB096_%s_C_01", _dung_parabol), ("B17_NB099_%s_C_01", _dung_dau)])
def test_phat_bieu(ten, xet):
    for de, pa, _ in cau(ten % "MC"):
        for dung, p in pa:
            assert (xet(p) != (r"\textbf{sai}" in de)) == dung, p
    for de, _, kq in cau(ten % "SA"):
        ds = re.findall(r"(?m)^\d\. (.*?)\.(?:\\\\)?$", de)
        assert len(ds) == 4 and sum(xet(p) for p in ds) == int(kq)


def test_bang_gia_tri():
    for ten in ("B16_TH093_MC_A_02", "B16_TH093_SA_A_02"):
        for de, _, kq in cau(ten):
            f = bt(cong_thuc(de))
            X = so(re.search(r"\$x\$ &(.*?)\\\\", de).group(1))
            Y = re.findall(r"\$(-?\d+|m)\$", re.search(r"\$y\$ &(.*?)\\\\", de).group(1))
            assert len(X) == len(Y) == 5 and Y.count("m") == 1
            for x, y in zip(X, Y):
                assert f(x=x) == (so(kq)[0] if y == "m" else int(y))
    for de, pa, _ in cau("B16_TH093_MC_A_01"):
        f = bt(cong_thuc(de))
        for dung, p in pa:
            X, Y = (so(re.search(r"\$%s\$ &(.*?)\\\\" % t, p).group(1)) for t in "xy")
            assert all(f(x=x) == y for x, y in zip(X, Y)) == dung
    for de, _, kq in cau("B16_TH093_SA_A_01"):
        f = bt(cong_thuc(de))
        assert sum(f(x=x) for x in so(re.search(r"giá trị \$(.*?)\$", de).group(1))) == int(kq)


def _bang_bien_thien(de):
    """(dấu a, xi, yi) đọc từ hình bảng biến thiên."""
    xi = so(re.search(r"at \(3\.75,2\.25\) \{\\footnotesize \$(.*?)\$", de).group(1))[0]
    yi = so(re.search(r"at \(3\.75,(?:0\.5|1\.45)\) \{\\footnotesize \$(.*?)\$", de).group(1))[0]
    return (1 if r"{\footnotesize $+\infty$};" in de.split("(0.7,2.25)")[1].split("\n", 3)[3] else -1), xi, yi


def test_bang_bien_thien():
    for de, pa, _ in cau("B16_TH094_MC_A_02"):
        s, xi, yi = _bang_bien_thien(de)
        for dung, p in pa:
            f = p.strip("$").split("= ", 1)[1]
            assert (dinh(f) == (xi, yi) and he_so(f)[0] * s > 0) == dung
    for de, _, kq in cau("B16_TH094_SA_A_02"):
        s, xi, yi = _bang_bien_thien(de)
        a = he_so(cong_thuc(de).split(" + bx")[0])[0]
        assert a * s > 0 and -so(kq)[0] / (2 * a) == xi
    for de, _, kq in cau("B16_TH094_SA_A_01"):
        assert so(kq)[0] == dinh(cong_thuc(de))[0]


def test_chon_do_thi():
    for de, pa, _ in cau("B16_TH095_MC_A_02"):
        f = bt(cong_thuc(de))
        for dung, h in pa:
            a, u, k = parabol_hinh(h)
            assert all(gia_tri((a, u, k))(x) == f(x=x) for x in range(-3, 4)) == dung
            nhan = so(" ".join(re.findall(r"\{\\footnotesize \$(-?\d+)\$\}", h)))
            assert sorted(nhan) == sorted([u, k])
    for de, pa, _ in cau("B16_TH095_MC_A_01"):
        g = gia_tri(parabol_hinh(de))
        for dung, p in pa:
            f = bt(p.strip("$").split("= ", 1)[1])
            assert all(g(x) == f(x=x) for x in range(-3, 4)) == dung


def test_hinh_parabol_ghi_dung_so():
    """Hình của các hàm _01: số ghi trên trục đúng bằng toạ độ đỉnh và nghiệm."""
    for ten in ("B16_TH097_MC_A_01", "B16_TH095_MC_A_01", "B17_TH102_MC_A_01"):
        for de, _, _ in cau(ten):
            a, u, k = parabol_hinh(de)
            g = gia_tri((a, u, k))
            for v, ben in re.findall(r"inner sep=2pt\] at \((-?[\d.]+),0\) \{\\scriptsize \$(.*?)\$", de):
                assert Fr(v) == so(ben)[0] and g(Fr(v)) == 0
            if u and k:
                m = re.search(r"dashed,thin\] \(.*?\$(.*?)\$.*?\$(.*?)\$", de)
                assert (so(m[1])[0], so(m[2])[0]) == (u, k)


def test_don_dieu_do_thi():
    for de, pa, _ in cau("B16_TH097_MC_A_02"):
        g, dong = gia_tri(parabol_hinh(de)), "đồng biến" in de
        for dung, p in pa:
            t = tap(p)
            ds = [x for x in LUOI if t(x)]
            assert all((g(v) > g(u)) == dong and g(u) != g(v) for u, v in zip(ds, ds[1:])) == dung
    for de, _, kq in cau("B16_TH097_SA_A_02"):
        a, u, k = parabol_hinh(de)
        assert int(kq) == u and (("đồng biến" in de) == (a > 0)) == (r"\infty\right)" in de)


def test_dau_he_so_va_xac_dinh():
    for de, pa, _ in cau("B16_TH097_MC_A_03"):
        p = parabol_hinh(de)
        for dung, x in pa:
            d = re.findall(r"([ac]) ([<>]) 0", x)
            assert all(SS[s]({"a": p[0], "c": gia_tri(p)(0)}[t], 0) for t, s in d) == dung
    for ten in ("B16_TH097_MC_B_01", "B16_TH097_SA_B_01"):
        for de, pa, kq in cau(ten):
            a, u, k = parabol_hinh(de)
            b, c = -2 * a * u, a * u * u + k
            assert he_so(cong_thuc(de).split(" + bx")[0])[0] == a
            if pa:
                for dung, x in pa:
                    assert (so(x) == [b, c]) == dung
            else:
                assert int(kq) == b + c


def test_gia_tri_lon_nhat_tu_do_thi():
    for de, _, kq in cau("B16_TH097_SA_A_01"):
        assert so(kq)[0] == dinh(cong_thuc(de))[0 if "tại $x$" in de else 1]


def _mot_dap_so(ten, tinh):
    """MC: đáp số đúng, ba nhiễu khác đáp số; SA: đáp số đúng."""
    for de, pa, kq in cau(ten):
        v = tinh(de)
        if pa is None:
            assert so(kq)[0] == v, (ten, de, kq, v)
        else:
            for dung, x in pa:
                assert (so(x)[0] == v) == dung, (ten, de, x, v)
                assert so(x)[0] > 0


def _qua(P, x):
    """Giá trị tại x của parabol đi qua ba điểm P (nội suy Lagrange)."""
    kq = Fr(0)
    for i, (xi, yi) in enumerate(P):
        t = Fr(yi)
        for j, (xj, _) in enumerate(P):
            if i != j:
                t *= Fr(x - xj) / Fr(xi - xj)
        kq += t
    return kq


def _cau_treo(de):
    r, H, h, d = so(de)[:4]
    return _qua([(-r / 2, H), (0, h), (r / 2, H)], d)


def _cong_nguoc(de):
    L, x0, y0 = so(de)[:3]
    return _qua([(0, 0), (L, 0), (x0, y0)], L / 2)


def _cong_xuoi(de):
    L, h, x0 = so(de)[:3]
    return _qua([(0, 0), (L, 0), (L / 2, h)], x0)


def _rao(de):
    L = so(de)[0]
    return max(x * (L - 2 * x) for x in (Fr(i, 4) for i in range(1, int(2 * L))))


def _bong(de):
    f = bt(re.search(r"h = (.*?)\$", de).group(1))
    return max(f(t=Fr(i, 100)) for i in range(0, 500))


def _ve(de):
    p0, n0, d, m = so(de)[:4]
    x = max((Fr(i, 20) for i in range(0, 400)), key=lambda x: (p0 - d * x) * (n0 + m * x))
    return p0 - d * x


@pytest.mark.parametrize("ten,tinh", [
    ("B16_VD098_%s_A_01", _cong_xuoi), ("B16_VD098_%s_A_02", _cau_treo), ("B16_VD098_%s_A_03", _cong_nguoc),
    ("B16_VD098_%s_B_01", _rao), ("B16_VD098_%s_B_02", _bong), ("B16_VD098_%s_C_01", _ve)])
def test_thuc_te_ham_bac_hai(ten, tinh):
    _mot_dap_so(ten % "MC", tinh)
    _mot_dap_so(ten % "SA", tinh)


def _dap_tl(t):
    ds, i = [], 0
    while r"\SA[4]{" in t[i:]:
        x, i = ngoac(t, t.index(r"\SA[4]{", i) + 6)
        ds.append(x.strip("$"))
    return ds


def test_tu_luan_thuc_te():
    for t in sinh("B16_VD098_TL_B_01"):
        a, b = _dap_tl(t)
        p0, n0, d, m = so(t)[:4]
        f = bt(a.split("= ", 1)[1])
        assert all(f(x=x) == (p0 - d * x) * (n0 + m * x) for x in range(5))
        gia, dt = so(b.replace(r"\,", ""))
        assert gia == _ve(t) and dt == max(f(x=Fr(i, 20)) for i in range(400))
    for t in sinh("B16_VD098_TL_B_02", 18):
        a, b = _dap_tl(t)
        L = so(t)[0]
        f = bt(a.split("= ", 1)[1])
        assert all(f(x=x) == x * (L - 2 * x) for x in range(5))
        x, y, S = so(b.replace("^2", ""))
        assert 2 * x + y == L and x * y == S == _rao(t)
    for t in sinh("B17_VD103_TL_B_01"):
        a, b = _dap_tl(t)
        v, A, B = _banh(t)
        f = bt(a.split("= ", 1)[1])
        assert all(f(x=x) == (x - v) * (A - B * x) for x in range(5))
        L = so(re.search(r"không thấp hơn \$(\d+)\$", t).group(1))[0]
        lo, hi = so(b)
        assert all((f(x=x) >= L) == (lo <= x <= hi) for x in LUOI)


# ------------------------------------------------------------------ BÀI 17
def test_he_so_va_dieu_kien():
    for de, pa, _ in cau("B17_NB099_MC_A_02"):
        h = list(he_so(cong_thuc(de, r"f\(x\) = (.*?)\$")))
        for dung, p in pa:
            assert (so(p) == h) == dung
    for de, pa, _ in cau("B17_NB099_MC_A_03"):
        f = bt(cong_thuc(de, r"f\(x\) = (.*?)\$"))
        he_a = lambda m: (f(x=1, m=m) + f(x=-1, m=m)) / 2 - f(x=0, m=m)
        for dung, p in pa:
            k = so(p)[0]
            dk = {"=": lambda m: m == k, r"\ne": lambda m: m != k, ">": lambda m: m > k}[p.strip("$").split()[1]]
            assert all(dk(m) == (he_a(m) != 0) for m in LUOI) == dung
    for de, _, kq in cau("B17_NB099_SA_A_01"):
        f = bt(cong_thuc(de, r"f\(x\) = (.*?)\$"))
        assert [m for m in range(-60, 61) if f(x=1, m=m) + f(x=-1, m=m) == 2 * f(x=0, m=m)] == [int(kq)]


def test_biet_thuc():
    for ten in ("B17_NB099_MC_B_01", "B17_NB099_SA_B_01"):
        for de, pa, kq in cau(ten):
            a, b, c = he_so(cong_thuc(de, r"f\(x\) = (.*?)\$"))
            for dung, p in pa or [(True, kq)]:
                assert (so(p)[0] == b * b - 4 * a * c) == dung


def test_xet_dau():
    for de, pa, _ in cau("B17_TH100_MC_A_02"):
        s = 1 if "giá trị dương" in de else -1
        for dung, p in pa:
            f = bt(cong_thuc(p, r"f\(x\) = (.*?)\$"))
            assert all(f(x=x) * s > 0 for x in LUOI) == dung
    for de, pa, _ in cau("B17_TH100_MC_A_03"):
        x1, x2 = so(" ".join(re.findall(r"at \(3\.3,1\.28\) \{\\footnotesize \$(.*?)\$|at \(5\.9,1\.28\) \{\\footnotesize "
                                        r"\$(.*?)\$", de)[0]) + " " + re.findall(r"at \(5\.9,1\.28\) \{\\footnotesize \$(.*?)\$", de)[0])
        ngoai = re.search(r"at \(2,0\.42\) \{\\footnotesize \$([+-])\$", de).group(1)
        for dung, p in pa:
            f = bt(cong_thuc(p, r"f\(x\) = (.*?)\$"))
            assert (f(x=x1) == f(x=x2) == 0 and (f(x=x2 + 1) > 0) == (ngoai == "+")) == dung
    for de, _, kq in cau("B17_TH100_SA_A_02"):
        f = bt(cong_thuc(de, r"f\(x\) = (.*?)\$"))
        s = 1 if "giá trị dương" in de else -1
        ng = [x for x in LUOI if f(x=x) == 0]
        assert len(ng) == 2 and all((f(x=x) * s > 0) == (ng[0] < x < ng[1]) for x in LUOI) and int(kq) == ng[1] - ng[0]
    for de, pa, _ in cau("B17_TH100_MC_A_01"):
        f = bt(cong_thuc(de, r"f\(x\) = (.*?)\$"))

        def xet(p):
            for d, dk in re.findall(r"f\(x\) ([<>]) 0\$ (.*?)(?= và \$f|$)", p):
                if "mathbb" in dk:
                    mien = lambda x: True
                elif "ngoài đoạn" in dk:
                    u, v = so(dk)
                    mien = lambda x, u=u, v=v: x < u or x > v
                elif r"\in" in dk:
                    u, v = so(dk)
                    assert u < v
                    mien = lambda x, u=u, v=v: u < x < v
                else:
                    mien = bpt(re.search(r"\$(.*?)\$", dk).group(1))
                if not all(SS[d](f(x=x), 0) for x in LUOI if mien(x)):
                    return False
            return True
        for dung, p in pa:
            assert xet(p) == dung, (de, p)


def test_tham_so_m():
    for ten in ("B17_TH100_MC_B_01", "B17_TH100_SA_B_01"):
        for de, pa, kq in cau(ten):
            f = bt(cong_thuc(de, r"f\(x\) = (.*?)\$"))

            def duong(m):          # luôn dương <=> Delta < 0 (a = 1)
                c, p, q = f(x=0, m=m), f(x=1, m=m), f(x=-1, m=m)
                a, b = (p + q) / 2 - c, (p - q) / 2
                return a > 0 and b * b - 4 * a * c < 0
            if pa is None:
                assert sum(duong(m) for m in range(-40, 41)) == int(kq)
                continue
            for dung, p in pa:
                q = p.strip("$")
                if "hoặc" in p:
                    u, v = so(p)
                    dk = lambda m: m < u or m > v
                elif q.startswith("m <"):
                    dk = lambda m, v=so(p)[0]: m < v
                else:
                    u, v = so(p)
                    dk = (lambda m: u <= m <= v) if r"\le" in p else (lambda m: u < m < v)
                assert all(dk(m) == duong(m) for m in LUOI) == dung


def _de_bpt(de):
    return bpt(re.search(r"phương trình \$(.*?)\$", de).group(1))


def test_giai_bat_phuong_trinh():
    for ten in ("B17_TH101_MC_A_01", "B17_TH101_MC_A_03"):
        for de, pa, _ in cau(ten):
            f = _de_bpt(de)
            for dung, p in pa:
                assert bang(f, tap(p)) == dung
    for de, pa, _ in cau("B17_TH101_MC_A_02"):
        vo = "vô nghiệm" in de
        for dung, p in pa:
            f = bpt(p)
            assert all(f(x) != vo for x in LUOI) == dung
    for ten in ("B17_TH101_SA_A_01", "B17_TH101_SA_A_03"):
        for de, _, kq in cau(ten):
            assert sum(map(_de_bpt(de), map(Fr, range(-80, 81)))) == int(kq)
    for de, _, kq in cau("B17_TH101_SA_A_02"):
        ds = [x for x in range(-80, 81) if _de_bpt(de)(Fr(x))]
        assert int(kq) == (max if "lớn nhất" in de else min)(ds)


def test_bat_phuong_trinh_tu_do_thi():
    for ten in ("B17_TH102_MC_A_01", "B17_TH102_MC_A_02", "B17_TH102_MC_A_03"):
        for de, pa, _ in cau(ten):
            g = gia_tri(parabol_hinh(de))
            d = re.search(r"f\(x\) (<|>|\\le|\\ge) 0", de).group(1)
            for dung, p in pa:
                assert bang(lambda x: SS[d](g(x), 0), tap(p)) == dung
    for ten in ("B17_TH102_SA_A_01", "B17_TH102_SA_A_02", "B17_TH100_SA_A_01"):
        for de, _, kq in cau(ten):
            if "TH100" in ten:
                f = bt(cong_thuc(de, r"f\(x\) = (.*?)\$"))
                g = lambda x: f(x=x)
            else:
                g = gia_tri(parabol_hinh(de))
            d = re.search(r"f\(x\) (<|>|\\le|\\ge) 0", de).group(1)
            assert sum(SS[d](g(Fr(x)), 0) for x in range(-60, 61)) == int(kq)


def _banh(de):
    v = so(de)[0]
    A, B = so(re.search(r"bán được \$(\d+ - \d+)x\$", de).group(1).replace("- ", ""))
    return v, A, B


def test_thuc_te_bat_phuong_trinh():
    def dk(p):
        s = p.strip("$")
        if "hoặc" in p:
            t = [bpt(x) if len(so(x)) == 1 else None for x in re.findall(r"\$(.*?)\$", p)]
            u = so(p)
            return (lambda x: t[0](x) or t[1](x)) if all(t) else (lambda x: 0 < x <= u[1] or u[2] <= x < u[3])
        m = re.match(r"(-?\d+) (<|\\le) x (<|\\le) (-?\d+)$", s)
        if m:
            return lambda x: SS[m[2]](int(m[1]), x) and SS[m[3]](x, int(m[4]))
        return bpt(s)
    for de, pa, _ in cau("B17_VD103_MC_B_01"):
        P, S = so(de)[:2]
        for dung, p in pa:
            assert all(dk(p)(x) == (0 < x < P / 2 and x * (P / 2 - x) >= S) for x in LUOI) == dung
    for de, _, kq in cau("B17_VD103_SA_B_01"):
        P, S = so(de)[:2]
        assert min(x for x in LUOI if 0 < x < P / 2 and x * (P / 2 - x) >= S) == int(kq)
    for ten in ("B17_VD103_MC_C_01", "B17_VD103_SA_C_01"):
        for de, pa, kq in cau(ten):
            v, A, B = _banh(de)
            L = so(re.search(r"không thấp hơn \$(\d+)\$", de).group(1))[0]
            ok = lambda x: (x - v) * (A - B * x) >= L
            if pa is None:
                x = int(kq)
                assert ok(x) and not ok(x + Fr(1, 10)) and A - B * x > 0
            else:
                for dung, p in pa:
                    assert all(dk(p)(x) == ok(x) for x in LUOI) == dung
    for ten in ("B17_VD103_MC_A_01", "B17_VD103_SA_A_01"):
        for de, _, kq in cau(ten):
            f = bt(re.search(r"h\(t\) = (.*?)\$", de).group(1))
            h = so(re.search(r"lớn hơn \$(\d+)\$", de).group(1))[0]
            n = sum(f(t=Fr(2 * i + 1, 40)) > h for i in range(0, 400))      # điểm giữa các đoạn dài 1/20
            assert Fr(n, 20) == so(kq)[0]
            assert "vận tốc" not in de


# ------------------------------------------------------------------ BÀI 18
def nghiem(pt):
    """Các nghiệm nguyên của phương trình chứa căn (thử trực tiếp vào phương trình GỐC, số học chính xác)."""
    ve = []
    for v in pt.split(" = "):
        cans = []
        while r"\sqrt{" in v:
            i = v.index(r"\sqrt{")
            x, j = ngoac(v, i + 5)
            cans.append(bt(x))
            v = v[:i] + "0" + v[j:]
        ve.append((cans, bt(v)))
    ra = []
    for x in range(-60, 61):
        ts, ok = [], True
        for cans, con in ve:
            t = con(x=x)
            for c in cans:
                g = c(x=x)
                if g < 0:
                    ok = False
                    break
                t = (t, g)
            ts.append(t)
        if not ok:
            continue
        can = [t[1] for t in ts if isinstance(t, tuple)]
        so_ = [t[0] if isinstance(t, tuple) else t for t in ts]
        if len(can) == 2:
            dung = can[0] == can[1]
        else:
            i = 0 if isinstance(ts[0], tuple) else 1
            r = so_[1 - i] - so_[i]                # căn = r
            dung = r >= 0 and r * r == can[0]
        if dung:
            ra.append(x)
    return ra


@pytest.mark.parametrize("dv", ["B18_TH104", "B18_TH105"])
def test_phuong_trinh_chua_can(dv):
    pt = lambda de: re.search(r"[Pp]hương trình \$(.*?)\$", de).group(1)
    for k in ("01", "02"):
        for de, pa, _ in cau("%s_MC_A_%s" % (dv, k)):
            ng = nghiem(pt(de))
            for dung, p in pa:
                assert (sorted(so(p)) == ng) == dung
    dem = set()
    for loai in ("MC", "SA") if dv.endswith("104") else ("MC",):
        for de, pa, kq in cau("%s_%s_A_03" % (dv, loai)):
            ng = nghiem(pt(de))
            dem.add(len(ng))
            for dung, p in pa or [(True, kq)]:
                assert (so(p)[0] == len(ng)) == dung
    assert dem == {0, 1, 2}
    for de, _, kq in cau(dv + "_SA_A_01"):
        ng = nghiem(pt(de))
        assert int(kq) == (sum(ng) if "tổng" in de else len(ng))
    for de, _, kq in cau(dv + "_SA_A_02"):
        ng = nghiem(pt(de))
        assert int(kq) == max(ng) and ("lớn nhất" in de or len(ng) == 1)


def test_he_tuong_duong():
    for de, pa, _ in cau("B18_TH105_MC_B_01"):
        ng = nghiem(re.search(r"Phương trình \$(.*?)\$", de).group(1))
        for dung, p in pa:
            dk, pt = re.search(r"\\begin\{cases\} (.*?) \\\\ (.*?) \\end", p).groups()
            u, v = (bt(t) for t in pt.split(" = "))
            ds = [x for x in range(-60, 61) if bpt(dk)(Fr(x)) and u(x=x) == v(x=x)]
            assert (ds == ng) == dung


def test_tu_luan_hai_y():
    for t in sinh("TH094_TH105_TL_A_01"):
        a, b = _dap_tl(t)
        x, y = dinh(re.search(r"hàm số \$y = (.*?)\$", t).group(1))
        assert so(a) == [y, x] and ("nhỏ nhất" in a) == (he_so(re.search(r"hàm số \$y = (.*?)\$", t).group(1))[0] > 0)
        assert nghiem(re.search(r"Giải phương trình \$(.*?)\$", t).group(1)) == so(b)
    for t in sinh("TH095_TH101_TL_A_01"):
        a, b = _dap_tl(t)
        f = re.search(r"hàm số \$y = (.*?)\$", t).group(1)
        assert so(a) == list(dinh(f)) and bang(_de_bpt(t), tap(b))
        g = gia_tri(parabol_hinh(t))
        assert all(g(x) == bt(f)(x=x) for x in range(-3, 4))
    for t in sinh("TH101_TH104_TL_A_01"):
        a, b = _dap_tl(t)
        assert bang(_de_bpt(t), tap(a)) and nghiem(re.search(r"Giải phương trình \$(.*?)\$", t).group(1)) == so(b)


def test_chuoi_in_ra_sach():
    """Không còn 1x, + -3, \\cdot -2, dấu \\le nằm ngoài công thức, và lời giải không trống."""
    for ten in sorted(dir(C6)):
        if not re.match(r"L10_C6_(B1[5-8]_|TH).*_\d\d$", ten):
            continue
        for s in range(40):
            random.seed(s)
            t = re.sub(r"\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}", "", getattr(C6, ten)(1), flags=re.S)
            toan = " ".join(re.findall(r"\$(.*?)\$", t))
            assert not re.search(r"(?<![\d.,^{])1x|[+-] -\d|\\cdot -|(?<!\d)0x|None|%[ds]", toan), (ten, s)
            chu = re.sub(r"\$.*?\$", "", re.sub(r"\\SA\[4\]\{.*", "", t), flags=re.S)
            assert not re.search(r"\\(le|ge|ne|Delta|infty)\b", chu), (ten, s, chu)
            assert t.count("$") % 2 == 0
