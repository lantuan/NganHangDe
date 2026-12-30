# -*- coding: utf-8 -*-
r"""Câu Đúng/Sai chương 6 lớp 10 (TF_A đến TF_F): xét lại tính đúng, sai của TỪNG phát biểu, độc lập với hàm sinh đề."""
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_l10_c6_b16_b18_29_12 as T  # noqa: E402
from test_l10_c6_b16_b18_29_12 import _loi_van_goc  # noqa: E402,F401

LUOI = [Fr(i, 4) for i in range(-200, 201)]
NG = range(-60, 61)


def phan(ten, lan=None):
    for t in T.sinh(ten, lan):
        de, r = re.split(r"\\choiceTF\w*(?:\[\d\])?", t.split(r"\loigiai")[0], maxsplit=1)
        ds, i = [], 0
        while "{" in r[i:]:
            x, i = T.ngoac(r, r.index("{", i))
            x = re.sub(r"\\khoaloi\w*\{.*?\}(\{.*?\})?", "", x)
            ds.append((r"\True" in x, x.replace(r"\True", "").strip()))
        assert len(ds) == 4, r
        yield de, ds


def so(s):
    return T.so(s.replace("{,}", ","))


def tap(s):
    s = s.replace("{,}", ".").replace(r"\left", "").replace(r"\right", "").replace(r"\ ", "").replace(" ", "").replace(r"\cup", "u")
    bo = []
    if r"\setminus" in s:
        s, b = s.split(r"\setminus")
        bo = [Fr(v) for v in re.findall(r"-?\d+(?:\.\d+)?", b)]
    if s in (r"\mathbb{R}", ""):
        return lambda x: x not in bo
    ph = re.findall(r"([\[(])([^;]*);([^\])]*)([\])])", s)
    assert ph, s

    def f(x):
        if x in bo:
            return False
        for m, u, v, d in ph:
            lo = None if "infty" in u else Fr(u)
            hi = None if "infty" in v else Fr(v)
            if (lo is None or x > lo or (m == "[" and x == lo)) and (hi is None or x < hi or (d == "]" and x == hi)):
                return True
        return False
    return f


def don_dieu(f, mien, dong):
    ds = [x for x in LUOI if mien(x)]
    return all((f(v) > f(u)) if dong else (f(v) < f(u)) for u, v in zip(ds, ds[1:]))


def xet_ham_cu(p, a, b, c):
    """Phát biểu về y = f(x) = ax^2 + bx + c (dùng cho TF_A, TF_B, TF_D, phần f(x) của TF_E)."""
    f = lambda x: a * x * x + b * x + c
    xi, D = -b / (2 * a), b * b - 4 * a * c
    yi = f(xi)
    ng = [x for x in LUOI if f(x) == 0]
    n = 0 if D < 0 else 1 if D == 0 else 2
    assert len(ng) == n or n == 2
    m = lambda r: re.search(r, p)
    if "Tập xác định" in p:
        return r"\setminus" not in p
    if "hàm số bậc hai" in p or "một đường parabol" in p:
        return True
    if "hàm số bậc nhất" in p or "một đường thẳng" in p and "đối xứng" not in p:
        return False
    if "bề lõm" in p:
        return ("lên" in p) == (a > 0)
    if "trục hoành làm trục" in p or "là trục hoành" in p:
        return False
    if "đối xứng" in p:
        if "dfrac" in p:
            return r"-\dfrac" in p
        return so(m(r"x ?= ?(-?[\d{},]+)")[1])[0] == xi
    if "Giá trị của hàm số tại" in p:
        x, y = so(p)
        return f(x) == y
    if m(r"^Điểm"):
        x, y = so(p)
        return f(x) == y
    if "Đỉnh của" in p:
        return so(p) == [xi, yi]
    if "cắt trục tung" in p:
        return so(p) == [0, c]
    if "đồng biến trên $\\mathbb" in p:
        return False
    if "biến trên khoảng" in p:
        return don_dieu(f, tap(m(r"\$(.*)\$")[1]), "đồng biến" in p)
    if m(r"đạt giá trị (lớn|nhỏ) nhất bằng"):
        s = so(p)
        return ("nhỏ" in p) == (a > 0) and s[0] == yi and (len(s) == 1 or s[1] == xi)
    if "Tập giá trị" in p:
        t = m(r"là \$(.*)\$")[1]
        t = tap(t.replace(r"\mathscr{D}=", ""))
        return all(t(v) == ((v >= yi) if a > 0 else (v <= yi)) for v in LUOI + [yi, yi + Fr(1, 9), yi - Fr(1, 9)])
    if m(r"Với mọi \$x\$ ta có"):
        k = so(p)[0]
        return a > 0 and yi >= k if r"\ge" in p else a < 0 and yi <= k
    if m(r"f\\left\(.*?\\right\) [=<>] f"):
        u, v = so(p)
        return {"=": f(u) == f(v), ">": f(u) > f(v), "<": f(u) < f(v)}[m(r"([=<>]) f")[1]]
    if "tam giác $IAB$" in p:
        return n == 2 and (ng[1] - ng[0]) * abs(yi) / 2 == so(p)[0]
    if "$AB = " in p:
        return n == 2 and ng[1] - ng[0] == so(p)[0]
    if "Tổng các hoành độ" in p or "Tổng hai nghiệm" in p:
        return n == 2 and -b / a == so(p)[0]
    if "Tích hai nghiệm" in p:
        return n == 2 and c / a == so(p)[0]
    if m(r"Phương trình \$f\(x\) = "):
        k = so(p)[0]
        d = b * b - 4 * a * (c - k)
        return d > 0 if "phân biệt" in p else d == 0 and so(p)[1] == xi
    if "cắt trục hoành tại hai điểm" in p or "hai nghiệm phân biệt" in p and "Delta" not in p:
        return n == 2 and sorted(so(p)) == ng
    if "không cắt trục hoành" in p or m(r"Tam thức (\$f\(x\)\$ )?vô nghiệm"):
        return n == 0
    if "điểm chung với trục hoành" in p:
        return so(p)[0] == n
    if "Biệt thức" in p:
        return so(p)[0] == D
    if "Hệ số $a$" in p:
        return so(p)[0] == a
    if "Nếu $" in p:
        return ("cùng dấu" in p)
    if r"Vì $\Delta" in p:
        return so(p)[0] == D and ("phân biệt" in p) == (D > 0)
    if "là một nghiệm của tam thức" in p:
        return f(so(p)[0]) == 0
    if m(r"(Tại \$x = |^\$f\\left\().*dấu với \$a\$"):
        v = f(so(p)[0]) * a
        return v > 0 if "cùng dấu" in p else v < 0
    if "dấu với" in p and "khoảng hai nghiệm" in p:
        s = 1 if "cùng dấu" in p else -1
        return all(f(x) * a * s > 0 for x in LUOI if ng[0] < x < ng[1])
    if "dấu với hệ số" in p:
        t, s = tap(m(r"\\in(.*?)\$")[1]), 1 if "cùng dấu" in p else -1
        return all(f(x) * a * s > 0 for x in LUOI if t(x))
    if m(r"^\$f\(-?\d+\)[<>]0\$"):
        x = so(p)[0]
        return f(x) > 0 if ">" in p else f(x) < 0
    d = m(r"f\(x\) ?(<|>|\\le|\\ge) ?0")
    if d:
        g = lambda x: T.SS[d[1]](f(x), 0)
        if "cùng tập nghiệm" in p or "tập nghiệm khác" in p:
            return (n == 0) == ("cùng tập" in p)
        if "Tập nghiệm" in p:
            t = tap(p.split(" là $")[1].rstrip("$"))
            return all(t(x) == g(x) for x in LUOI)
        vo_han = g(Fr(1000))
        if "đúng $" in p:
            return not vo_han and sum(map(g, NG)) == so(p.split("đúng")[1])[0]
        if "Tổng các nghiệm nguyên" in p:
            return not vo_han and sum(x for x in NG if g(x)) == so(p.split("bằng")[1])[0]
        if "là một nghiệm của bất phương trình" in p:
            return g(so(p)[0])
        if "vô nghiệm" in p:
            return not any(map(g, LUOI))
        if "đúng với mọi" in p:
            return all(map(g, LUOI)) != ("không nghiệm" in p)
    raise AssertionError("chưa có cách xét: " + p)


def xet_moi(p, a, b, c):
    """Phát biểu thêm 29/12/2026 về f(x) = ax^2 + bx + c (TF_A, TF_B, TF_D, TF_E); None nếu không phải phát biểu mới."""
    f = lambda x: a * x * x + b * x + c
    xi, D = -b / (2 * a), b * b - 4 * a * c
    yi = f(xi)
    ng = [x for x in LUOI if f(x) == 0]
    q = so(re.sub(r"x\^2", "", p))
    cuoi = lambda: so(re.findall(r"\$(.*?)\$", p)[-1])[-1]
    if p.startswith("Hoành độ đỉnh của đồ thị được tính"):
        return r"\dfrac{b}{2a}" in p
    if "Hệ số tự do" in p:
        return cuoi() == c
    if p.startswith("Hệ số $b$"):
        return cuoi() == b
    if p.startswith("Hệ số $a$"):
        return cuoi() == a
    if p.startswith("Khi $x = 2$"):
        return cuoi() == f(2)
    if "cách trục hoành một khoảng" in p:
        return cuoi() == abs(yi)
    if p.startswith("So sánh hai giá trị"):
        u, v = q
        return f(u) > f(v) if ">" in p else f(u) < f(v)
    if p.startswith("Đường thẳng $y") and "cắt đồ thị tại hai" in p:
        return b * b - 4 * a * (c - q[0]) > 0
    if p.startswith(("Tích các hoành độ", "Tích hai nghiệm của $f")):
        return len(ng) == 2 and cuoi() == c / a
    if p.startswith(("Giá trị của tam thức tại", "Giá trị của $f(x)$ tại")):
        return f(q[0]) == q[1]
    if p.startswith("Nghiệm lớn hơn nghiệm nhỏ"):
        return ng[1] - ng[0] == q[0]
    if p.startswith("Với mọi $x >"):
        return all(f(x) * a > 0 for x in LUOI if x > q[0])
    if "phương trình $f(x) = m$" in p:
        m = re.search(r"m ([<>]) (-?\d+)", p)
        return (m[1] == ">") == (a > 0) and Fr(m[2]) == yi
    if "của $f(x)$ trên đoạn" in p:
        u, v, k = q
        return ("nhỏ" in p) == (a > 0) and u <= xi <= v and k == yi
    if p.startswith("Đỉnh của $(P)$ có hoành độ"):
        return q[0] == xi
    if "không có giá trị" in p:
        return ("lớn nhất" in p) == (a > 0)
    if p.startswith("Hai điểm của $(P)$"):
        return f(q[0]) == f(q[1])
    if p.startswith("Mọi điểm $(x;y)$"):
        return ((r"\ge" in p) == (a > 0)) and q[-1] == yi
    if p.endswith("vô nghiệm") and re.match(r"Phương trình \$.*x\^2", p):
        k = so(re.search(r"=(-?[\d{},]+)\$", p)[1])[0]
        return b * b - 4 * a * (c - k) < 0
    if p.startswith("Trên đoạn $[") and "hàm số có giá trị" in p:
        u, v, k = q
        return (min if "nhỏ" in p else max)(f(u + (v - u) * Fr(j, 48)) for j in range(49)) == k
    if p.startswith("Hai nghiệm của $f(x)$"):
        return ("trái dấu" in p) == (c / a < 0)
    if p.startswith("Nghiệm nguyên lớn nhất"):
        g = r"\le" in p
        return max(x for x in NG if (f(x) <= 0 if g else f(x) >= 0)) == cuoi()
    if "nghiệm đúng khi" in p:
        lon = "f(x)>0" in p
        k = so(p.split("đúng khi")[1])
        trong = "hoặc" not in p
        return all((f(x) > 0 if lon else f(x) < 0) == ((k[0] < x < k[1]) if trong else (x < k[0] or x > k[1])) for x in LUOI)
    return None


def xet_ham(p, a, b, c):
    kq = xet_moi(p, a, b, c)
    return xet_ham_cu(p, a, b, c) if kq is None else kq

def _abc(s):
    return T.he_so(s)


@pytest.mark.parametrize("ten,mau", [("TF_A_01", r"f\(x\) = (.*?)\$"), ("TF_B_01", r"f\(x\) = (.*?)\$")])
def test_tf_a_b(ten, mau):
    for de, ds in phan(ten):
        h = _abc(re.search(mau, de).group(1))
        for dung, p in ds:
            assert xet_ham(p, *h) == dung, (de, p)


def test_tf_c():
    def txd(s):
        m = re.match(r"\\dfrac\{(.*)\}\{([^{}]*)\}$", s)
        tu, mau = (m[1], T.bt(m[2])) if m else (s, None)
        c = re.match(r"\\sqrt\{(.*)\}$", tu)
        can = T.bt(c[1]) if c else None
        return lambda x: (mau is None or mau(x=x) != 0) and (can is None or can(x=x) >= 0)
    for de, ds in phan("TF_C_01"):
        for dung, p in ds:
            if "số nguyên $m$" in p:
                b = -so(re.search(r"x\^2(-\d+)x", p)[1])[0]
                ok = so(p)[0] == sum(4 * m > b * b for m in range(-10, 11))
            elif "Với mọi $m<" in p:
                b = -so(re.search(r"x\^2(-\d+)x", p)[1])[0]
                ok = so(p)[0] == b * b / 4 and "đúng hai" in p
            elif "x^2" in p:
                b = -so(re.search(r"x\^2(-\d+)x", p)[1])[0]          # x^2 - bx + m
                m0 = b * b / 4
                if "khi và chỉ khi" in p:
                    ok = re.search(r"\$m(.*?)\$", p)[1].startswith(">") and so(p.split("chỉ khi")[1])[0] == m0
                else:
                    m = so(re.search(r"m=(-?\d+)", p)[1])[0]
                    bo = sorted(so(p.split("setminus")[1])) if "setminus" in p else []
                    ok = bo == [x for x in LUOI if x * x - b * x + m == 0] and (bool(bo) or m > m0)
            else:
                f = txd(re.search(r"y=(.*?)\$", p)[1])
                if p.startswith("Điều kiện xác định"):
                    dk = p.split(" là ")[1]
                    if r"\ne" in dk and "và" not in dk:
                        g = lambda x: x != so(dk)[0]
                    elif "và" in dk:
                        u, v = so(dk)
                        g = lambda x: (x >= u if r"\ge" in dk else x > u) and x != v
                    else:
                        h = T.bt(re.split(r"\\ge|>", dk.strip("$"))[0])
                        g = lambda x: h(x=x) >= 0 if r"\ge" in dk else h(x=x) > 0
                    ok = all(g(x) == f(x) for x in LUOI)
                elif "Có đúng một số thực không" in p or "Mọi số thực đều" in p:
                    ok = sum(not f(x) for x in LUOI) == ("đúng một" in p)
                elif "xác định trên khoảng" in p or p.startswith("Mọi số thuộc khoảng"):
                    t = tap(re.search(r"khoảng \$(.*?)\$", p)[1])
                    ok = all(f(x) for x in LUOI if t(x))
                elif p.startswith("Số nguyên"):
                    ok = (min if "nhỏ" in p else max)(x for x in range(-30, 31) if f(x)) == so(p.split(" là ")[1])[0]
                elif p.startswith("Trong đoạn"):
                    u, v, n = so(p)[:3]
                    ok = n == sum(f(x) for x in range(int(u), int(v) + 1))
                elif "tại" in p:
                    x = so(re.search(r"tại \$x=(.*?)\$", p)[1])[0]
                    ok = f(x) != ("không xác định" in p)
                else:
                    t = tap(p.split(r"\mathscr{D}=")[1].rstrip("$"))
                    ok = all(t(x) == f(x) for x in LUOI)
            assert ok == dung, p


def test_tf_d():
    for de, ds in phan("TF_D_01"):
        a, b, c = _abc(re.search(r"y=(.*?)\$", de).group(1))
        f = lambda x: a * x * x + b * x + c
        yi = c - b * b / (4 * a)
        for i, (dung, p) in enumerate(ds):
            if i < 3 or xet_moi(p, a, b, c) is not None:
                ok = xet_ham(p, a, b, c)
            elif "trên đoạn" in p:
                u, v, k = so(p)
                ok = (max if "lớn" in p else min)(f(u + (v - u) * Fr(j, 48)) for j in range(49)) == k
            elif "giá trị nguyên" in p:
                n, u, v = so(p)
                ok = n == sum((m > yi) if a > 0 else (m < yi) for m in range(int(u), int(v) + 1))
            elif "khi và chỉ khi" in p:
                ok = re.search(r"\$m(>|<|\\ge|\\le)", p)[1] == (">" if a > 0 else "<") and so(p)[0] == yi
            elif "đúng một điểm chung" in p:
                ok = so(p)[0] == yi
            else:
                assert "không có điểm chung" in p, p
                k = so(p)[0]
                ok = k < yi if a > 0 else k > yi
            assert ok == dung, (de, p)


def test_tf_e():
    for de, ds in phan("TF_E_01"):
        a, b, c = _abc(re.search(r"f\(x\)=(.*?)\$", de).group(1))
        q = _abc(re.search(r"g\(x\)=(.*?)\+m\$", de).group(1))
        assert q[0] == 1
        m0 = q[1] ** 2 / 4
        for i, (dung, p) in enumerate(ds):
            if i < 3:
                ok = xet_ham(p, a, b, c)
            elif "phương trình $g(x)=0$" in p:
                ok = "$m<" in p and so(p.split(" là ")[1])[0] == m0
            elif p.startswith("Giá trị nhỏ nhất của $g(x)$"):
                ok = so(p.split("$m")[1])[0] == -m0
            elif "khi và chỉ khi" in p:
                ok = re.search(r"\$m(>|<|\\ge|\\le)", p)[1] == ">" and so(p.split("chỉ khi")[1])[0] == m0
            elif "giá trị nguyên" in p:
                n, u, v = so(re.sub(r"g\(x\).*", "", p))[:3]
                ok = n == sum(m >= m0 for m in range(int(u), int(v) + 1))
            else:
                m = so(p)[0]
                ok = m > m0 if "g(x)>0" in p else m >= m0
                e = re.search(r"g\((-?\d+)\)=0", p)
                if e:
                    x = int(e[1])
                    ok = ok and x * x + q[1] * x + m == 0
            assert ok == dung, (de, p)


def test_tf_f():
    for de, ds in phan("TF_F_01"):
        pt = re.search(r"\$(\\sqrt\{.*?)\$ \(1\)", de).group(1)
        rad, vp = re.match(r"\\sqrt\{(.*?)\}=(.*)$", pt).groups()
        r, v = T.bt(rad), T.bt(vp)
        s = -v(x=0)                                            # vế phải x - s
        a, b = r(x=1) - r(x=0), r(x=0)
        ng = [x for x in NG if r(x=x) >= 0 and v(x=x) >= 0 and r(x=x) == v(x=x) ** 2]
        hq = [x for x in NG if r(x=x) == v(x=x) ** 2]
        co = lambda m: a * a + 4 * a * m + 4 * b >= 0          # (2) có nghiệm: sqrt(ax+b) = x - m
        for dung, p in ds:
            if "biểu thức dưới dấu căn" in p:
                x, k = so(re.sub(r"\(1\)", "", p))
                ok = r(x=x) == k
            elif "vế phải của phương trình (1) bằng" in p:
                x, k = so(re.sub(r"\(1\)", "", p))
                ok = v(x=x) == k
            elif "cần thử lại" in p:
                ok = ("không cần" in p) == (ng == hq)
            elif "nhưng không thoả mãn (1)" in p:
                x = so(p)[0]
                assert _abc(re.search(r"hệ quả \$(.*?)=0", p)[1]) == (1, -2 * s - a, s * s - b)
                ok = x in hq and x not in ng
            elif p.startswith("Tích hai nghiệm"):
                ok = so(p.split("bằng")[1])[0] == hq[0] * hq[1]
            elif "thuộc khoảng" in p:
                t = tap(re.search(r"khoảng \$(.*?)\$", p)[1])
                ok = all(map(t, ng))
            elif p.startswith("Số nghiệm của phương trình (1)"):
                ok = (len(ng) < len(hq)) == ("nhỏ hơn" in p)
            elif p.startswith("Khi $m="):
                ok = not co(so(p)[0])
            elif p.startswith("Số nguyên $m$ nhỏ nhất"):
                k = so(p.split(" là ")[1])[0]
                ok = co(k) and not co(k - 1)
            elif "phương trình hệ quả $" in p and "Bình phương" in p:
                h = _abc(re.search(r"hệ quả \$(.*?)=0", p)[1])
                ok = h == (1, -2 * s - a, s * s - b)
            elif p.startswith("Phương trình hệ quả"):
                h = _abc(re.search(r"hệ quả \$(.*?)=0", p)[1])
                ok = h == (1, -2 * s - a, s * s - b) and sorted(so(p.split("nghiệm")[1])) == hq
            elif "|" in p:
                f, g = re.search(r"\\sqrt\{(.*?)\}=\|(.*?)\|", p).groups()
                f, g = T.bt(f), T.bt(g)
                ok = sorted(so(p.split("nghiệm")[1])) == [x for x in NG if f(x=x) >= 0 and f(x=x) == g(x=x) ** 2]
            elif re.match(r"Phương trình \$\\sqrt", p):
                f, g = re.search(r"\\sqrt\{(.*?)\}=(.*?)\$", p).groups()
                x = so(p.split("nghiệm")[1])[0]
                ok = T.bt(g)(x=x) >= 0 and T.bt(f)(x=x) == T.bt(g)(x=x) ** 2
            elif "(2)" in p:
                if "trường hợp riêng" in p:
                    ok = so(p.split("ứng với")[1])[0] == s
                elif "giá trị nguyên" in p:
                    n, u, w = so(p)[:3]
                    ok = n == sum(map(co, range(int(u), int(w) + 1)))
                elif "khi và chỉ khi" in p:
                    q = p.split("chỉ khi")[1]
                    m = re.search(r"(-?)\\dfrac\{(\d+)\}\{(\d+)\}", q)
                    k = Fr(int(m[1] + m[2]), int(m[3])) if m else so(q)[0]
                    ok = r"\ge" in q and k == Fr(-(a * a + 4 * b), 4 * a)
                elif "mọi giá trị" in p:
                    ok = False
                else:
                    ok = co(so(p)[0])
            elif "Tập nghiệm" in p:
                ok = sorted(so(p.split("S=")[1])) == ng
            elif "phải thoả" in p:
                ok = r"\ge" in p and so(p.split("thoả")[1])[0] == s
            elif "nghiệm của phương trình (1)" in p and p.startswith("$x="):
                ok = (so(p)[0] in ng) != ("không là" in p)
            elif "Tổng các nghiệm" in p:
                ok = so(p.split("bằng")[1])[0] == sum(ng)
            elif "vô nghiệm" in p:
                ok = not ng
            elif "có hai nghiệm là" in p:
                ok = sorted(so(p.split("nghiệm")[1])) == ng
            else:
                assert "có đúng" in p, p
                ok = len(ng) == (2 if "hai" in p else 1)
            assert ok == dung, (de, p)


@pytest.mark.parametrize("ten", ["TF_%s_01" % c for c in "ABCDEF"])
def test_moi_y_co_nhieu_phat_bieu(ten):
    """Cô Lan 29/12/2026: mỗi ý có nhiều hơn 3 phát biểu đúng và nhiều hơn 3 phát biểu sai."""
    dem = {}
    for _, ds in phan(ten, max(400, T.LAN if hasattr(T, "LAN") else 0)):
        for i, (d, p) in enumerate(ds):
            dem.setdefault((i, d), set()).add(re.sub(r"\$[^$]*\$|\d+", "#", p))
    assert min(len(dem[i, d]) for i in range(4) for d in (True, False)) >= 4, {k: len(v) for k, v in dem.items()}
