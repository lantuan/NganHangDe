"""Lớp 10 chương 7: đọc đề (LaTeX) rồi TÍNH LẠI ĐỘC LẬP với hàm sinh câu; câu trắc nghiệm xét cả bốn phương án.
Chạy nhiều lần hơn:  CHV_LAN=1000 pytest tests/test_l10_c7_29_12.py"""
import importlib.util
import math
import os
import random
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

import pytest

GOC = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(GOC / "data" / "python_bank"))
_sp = importlib.util.spec_from_file_location("L10_C7_kt", GOC / "data/python_bank/toan10/L10_C7.py")
C7 = importlib.util.module_from_spec(_sp)
sys.modules[_sp.name] = C7
_sp.loader.exec_module(C7)
import cach_hoi  # noqa: E402

LAN = int(os.environ.get("CHV_LAN", "120"))


@pytest.fixture(autouse=True)
def _loi_van_goc(monkeypatch):
    monkeypatch.setattr(cach_hoi, "BAT", False)


def ngoac(s, i):
    d = 0
    for j in range(i, len(s)):
        if s[j] == "{" and s[j - 1] != "\\":
            d += 1
        elif s[j] == "}" and s[j - 1] != "\\":
            d -= 1
            if d == 0:
                return s[i + 1:j], j + 1
    raise ValueError(s[i:])


def tach(t):
    """-> (đề, [(đúng?, phương án)] hoặc None, đáp số, lời giải)"""
    de, giai = t.split(r"\loigiai", 1)
    if r"\shortans" in de:
        return de.split(r"\shortans")[0], None, re.search(r"\\shortans\{\s*\$?(.*?)\$?\}", de).group(1).strip(), giai
    de, pa = re.split(r"\\choice(?:TFt)?", de, maxsplit=1)
    ds, i = [], 0
    while "{" in pa[i:]:
        x, i = ngoac(pa, pa.index("{", i))
        ds.append((r"\True" in x, re.sub(r"\\True|\\khoaloi\{\d\d\}", "", x).strip()))
    return de, ds, next((x for d, x in ds if d), None), giai


def f_(s):
    return Fr(s.replace("{,}", ".").replace(",", "."))


def bt(s):
    """Biểu thức LaTeX -> hàm (Fraction)."""
    s = s.replace(r"\left", "").replace(r"\right", "").replace(r"\cdot", "*").replace(r"\ ", " ").replace("{,}", ".")
    s = re.sub(r"(?<=\d),(?=\d)", ".", s)
    s = re.sub(r"\\d?frac\{([^{}]*)\}\{([^{}]*)\}", r"((\1)/(\2))", s)
    s = s.replace("^2", "@")
    s = re.sub(r"(\d(?:\.\d+)?|[)xymt@])\s*(?=[xymt(])", r"\1*", s)
    s = re.sub(r"\d+\.\d+|\d+", lambda m: "Fr('%s')" % m.group(), s).replace("@", "**2")
    return lambda **k: eval(s, {"Fr": Fr}, {a: Fr(b) for a, b in k.items()})


def pt(s):
    """Phương trình f(x, y) = g(x, y) -> hàm hiệu hai vế."""
    a, b = s.replace("$", "").split("=")
    a, b = bt(a), bt(b)
    return lambda x, y, **k: a(x=x, y=y, **k) - b(x=x, y=y, **k)


def dt(s, **k):
    """Hệ số (a, b, c) của đường thẳng; báo lỗi nếu không phải bậc nhất."""
    f = pt(s)
    c = f(0, 0, **k)
    a, b = f(1, 0, **k) - c, f(0, 1, **k) - c
    for x, y in ((2, 3), (-5, 7), (4, -1)):
        assert f(x, y, **k) == a * x + b * y + c
    assert (a, b) != (0, 0)
    return a, b, c


def cung(l1, l2):
    return l1[0] * l2[1] == l1[1] * l2[0] and l1[0] * l2[2] == l1[2] * l2[0] and l1[1] * l2[2] == l1[2] * l2[1]


def ts(s):
    """Phương trình tham số -> (x0, y0, u1, u2)."""
    m = re.search(r"\\begin\{cases\}\s*x = (.*?)\\\\\s*y = (.*?)\\end\{cases\}", s, re.S)
    X, Y = bt(m.group(1).strip()), bt(m.group(2).strip())
    x0, y0 = X(t=0), Y(t=0)
    return x0, y0, X(t=1) - x0, Y(t=1) - y0


def ts_dt(s):
    x0, y0, u, v = ts(s)
    return v, -u, -(v * x0 - u * y0)


def tron(s, **k):
    """Phương trình đường tròn -> (a, b, R^2) hoặc None nếu không phải đường tròn."""
    f = pt(s)
    c = f(0, 0, **k)
    A, D = (f(1, 0, **k) + f(-1, 0, **k)) / 2 - c, (f(1, 0, **k) - f(-1, 0, **k)) / 2
    B, E = (f(0, 1, **k) + f(0, -1, **k)) / 2 - c, (f(0, 1, **k) - f(0, -1, **k)) / 2
    if A != B or not A or f(1, 1, **k) != A + B + D + E + c:
        return None
    a, b = -D / A / 2, -E / A / 2
    r2 = a * a + b * b - c / A
    return (a, b, r2) if r2 > 0 else None


_SO = r"(-?\d+(?:,\d+)?)"
_DIEM = re.compile(r"([A-Z]'?(?:_\d)?)?\\left\(" + _SO + r";\\ " + _SO + r"\\right\)")


def diem(s):
    return [(f_(m.group(2)), f_(m.group(3))) for m in _DIEM.finditer(s)]


def ten_diem(s):
    return {m.group(1): (f_(m.group(2)), f_(m.group(3))) for m in _DIEM.finditer(s) if m.group(1)}


def toan(s):
    return re.findall(r"\$(.*?)\$", s, re.S)


def cac_dt(s):
    """Các đường thẳng dạng tổng quát (đã đủ số) trong đề."""
    ra = []
    for x in toan(s):
        x = re.sub(r"^\s*\\?[A-Za-z_\d{}]+\s*:\s*", "", x)
        if "=" in x and "cases" not in x and "^2" not in x and re.search("[xy]", x) and not re.search(r"[mbkc]", x.replace("cdot", "")) \
                and not re.match(r"y = .*x", x):
            ra.append(dt(x))
    return ra


def kc(l, p):
    """bình phương khoảng cách"""
    return (l[0] * p[0] + l[1] * p[1] + l[2]) ** 2 / (l[0] ** 2 + l[1] ** 2)


def qua(p, q):
    a, b = q[1] - p[1], p[0] - q[0]
    return a, b, -(a * p[0] + b * p[1])


def song(l, p):
    return l[0], l[1], -(l[0] * p[0] + l[1] * p[1])


def vuong(l, p):
    return -l[1], l[0], l[1] * p[0] - l[0] * p[1]


def tr(p, q):
    return (p[0] + q[0]) / 2, (p[1] + q[1]) / 2


def giao(l, m):
    d = l[0] * m[1] - l[1] * m[0]
    return (l[1] * m[2] - l[2] * m[1]) / d, (l[2] * m[0] - l[0] * m[2]) / d


def kc2(p, q):
    return (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2


def tam3(p, q, r):
    m, n = tr(p, q), tr(p, r)
    I = giao((q[0] - p[0], q[1] - p[1], -((q[0] - p[0]) * m[0] + (q[1] - p[1]) * m[1])),
             (r[0] - p[0], r[1] - p[1], -((r[0] - p[0]) * n[0] + (r[1] - p[1]) * n[1])))
    return I + (kc2(I, p),)


def so1(s):
    return f_(re.search(_SO, s).group(1))


def sos(s):
    return [f_(x) for x in re.findall(_SO, s)]


def conic(s):
    """-> ('elip'|'hypebol'|'parabol'|None, a^2 hoặc 2p, b^2); chỉ nhận dạng chính tắc."""
    s = s.replace("$", "").strip()
    m = re.fullmatch(r"\\dfrac\{x\^2\}\{(\d+)\} ([+-]) \\dfrac\{y\^2\}\{(\d+)\} = (-?\d+)", s)
    if m:
        A, B = int(m.group(1)), int(m.group(3))
        if m.group(4) != "1" or (m.group(2) == "+" and A <= B):
            return None, A, B
        return ("elip" if m.group(2) == "+" else "hypebol"), A, B
    m = re.fullmatch(r"y\^2 = (\d*)x", s)
    return ("parabol", int(m.group(1) or 1), 0) if m else (None, 0, 0)


def ds_conic(s):
    return [conic(x) for x in re.findall(r"\\dfrac\{x\^2\}\{\d+\} [+-] \\dfrac\{y\^2\}\{\d+\} = 1|y\^2 = \d*x", s)]


def can(n):
    r = math.isqrt(int(n))
    assert r * r == n, n
    return r


# ---------------------------------------------------------------- mỗi hàm: đề -> (kiểm phương án) hoặc đáp số
def _tq(de):
    return cac_dt(de)[0]


def _pa_vec(l, chi_phuong):
    def k(x):
        (u, v), = diem(x)
        return (l[0] * u + l[1] * v == 0) if chi_phuong else (l[0] * v == l[1] * u)
    return k


def _c1(de, x):                                       # điểm thuộc đường thẳng tham số
    l = ts_dt(de)
    return kc(l, diem(x)[0]) == 0


def _dt_dung(l):
    return lambda x: cung(dt(x), l)


def _tron_dung(t):
    return lambda x: tron(x) == t


def _dau(l, x, y):
    return l[0] * x + l[1] * y + l[2]


def _cao(de):
    P = ten_diem(de)
    A, B, C = P["A"], P["B"], P["C"]
    if "đường cao" in de:
        return song((C[0] - B[0], C[1] - B[1], 0), A)
    return qua(A, tr(B, C))


def _dang(de, l):
    """'dạng $px + qy + c = 0$. Tìm $c$' -> c"""
    g = re.search(r"dạng \$(.*?) \+ ([cm]) = 0\$", de)
    p, q, _ = dt(g.group(1) + " = 0")
    k = p / l[0] if l[0] else q / l[1]
    assert (k * l[0], k * l[1]) == (p, q)
    return k * l[2]


def _cos2(l, m):
    return (l[0] * m[0] + l[1] * m[1]) ** 2 / ((l[0] ** 2 + l[1] ** 2) * (m[0] ** 2 + m[1] ** 2))


COS2 = {0: Fr(1), 30: Fr(3, 4), 45: Fr(1, 2), 60: Fr(1, 4), 90: Fr(0)}


def _vtri(de):
    l, m = cac_dt(de)
    if cung(l, m):
        return "Trùng nhau"
    if l[0] * m[1] == l[1] * m[0]:
        return "Song song"
    return "Cắt nhau"


def _m_thoa(de, m):
    e1 = re.search(r"d_2: (.*?)\$", de).group(1)
    l, k = cac_dt(de)[-1], dt(e1, m=m)
    if "vuông" in de:
        return l[0] * k[0] + l[1] * k[1] == 0
    return l[0] * k[1] == l[1] * k[0] and not cung(l, k)


def _dong_quy(de, m):
    l1, l2 = cac_dt(de)
    p = giao(l1, l2)
    return pt(re.search(r"d_3: (.*?)\$", de).group(1))(p[0], p[1], m=m) == 0


def _tron_de(de):
    for x in toan(de):
        x = re.sub(r"^.*?:\s*", "", x)
        if "^2" in x and "=" in x and "dfrac" not in x and not re.search(r"[abcmpR](?![a-z])", x):
            t = tron(x)
            if t:
                return t
    raise AssertionError(de)


def _tt(de):
    I = _tron_de(de)
    M = ten_diem(de)["M"]
    assert kc2(I, M) == I[2]
    return M[0] - I[0], M[1] - I[1], -((M[0] - I[0]) * M[0] + (M[1] - I[1]) * M[1])


def _dang_tron(de, t):
    g = re.search(r"dạng \$(.*?) = m\$", de)
    x = tron(g.group(1) + " = 10000")
    assert x[:2] == t[:2]
    return t[2]


def _R(de):
    return so1(re.search(r"R = (\d+)", de).group(1))


def _conic_de(de):
    """elip/hypebol từ mô tả bằng chữ -> (loại, a^2, b^2)"""
    loai = "elip" if "elip" in de.lower() else "hypebol"
    P = ten_diem(de)
    v = {}
    for ten, k in (("trục lớn", "a"), ("trục nhỏ", "b"), ("tiêu cự", "c"), ("trục thực", "a"), ("trục ảo", "b")):
        m = re.search(ten + r"\s+bằng \$(\d+)\$", de)
        if m:
            v[k] = Fr(int(m.group(1)), 2)
    if "A" in P:
        v["a"], v["c"] = abs(P["A"][0]), abs(P["F"][0])
    a2, b2, c2 = (v.get(k, Fr(-1)) ** 2 if k in v else None for k in "abc")
    if loai == "elip":
        a2 = a2 if a2 is not None else b2 + c2
        b2 = b2 if b2 is not None else a2 - c2
        c2 = a2 - b2
    else:
        a2 = a2 if a2 is not None else c2 - b2
        b2 = b2 if b2 is not None else c2 - a2
        c2 = a2 + b2
    return loai, a2, b2, c2


def _yeu_to(de):
    loai, a2, b2, c2 = _conic_de(de)
    hoi = de.split("Tính")[1]
    v = a2 if ("trục lớn" in hoi or "trục thực" in hoi) else b2 if ("trục nhỏ" in hoi or "trục ảo" in hoi) else c2
    return 2 * can(v)


def _yt_pt(de):
    loai, A, B = ds_conic(de)[0]
    hoi = de.split("Tính")[-1]
    if "trục lớn" in hoi:
        return 2 * can(A)
    if "trục nhỏ" in hoi:
        return 2 * can(B)
    return 2 * can(A - B if loai == "elip" else A + B)


def _duong_kinh_thap(de):
    _, A, B = ds_conic(de)[0]
    y = so1(re.search(r"nhất \$(\d+)\$ m", de).group(1))
    return 2 * can(A * (1 + y * y / B))


def _tau(de):
    x0, y0, u, v = ts(de)
    M = diem(de)[-1]
    k = lambda t: (x0 + u * t - M[0]) ** 2 + (y0 + v * t - M[1]) ** 2
    best = min((Fr(i, 10) for i in range(0, 200)), key=k)
    return best


def _day_cung(de):
    I = diem(de)[0]
    R = so1(re.search(r"sóng \$(\d+)\$ km", de).group(1))
    return 2 * can(R * R - kc(cac_dt(de)[-1], I))


def _la_m(x):
    return f_(re.search(r"m = " + _SO, x).group(1))


def _so_pa(x):
    return f_(re.search(_SO, x.replace("^{\\circ}", "")).group(1))


def _goc(de):
    l, m = _hai(de)
    return {v: k for k, v in COS2.items()}[_cos2(l, m)]


def _hai(de):
    return cac_dt(de)[:2]


def _tam_bk(x):
    return diem(x)[0] + (so1(re.search(r"R = (\d+)", x).group(1)) ** 2,)


def _dem_m(de):
    g = next(x for x in toan(de) if "+ m = 0" in x)
    return sum(1 for m in range(1, 400) if tron(g, m=m))


def _ab_i(de):
    P = ten_diem(de)
    A, B = P["A"], P["B"]
    m = tr(A, B)
    I = giao((B[0] - A[0], B[1] - A[1], -((B[0] - A[0]) * m[0] + (B[1] - A[1]) * m[1])), cac_dt(de)[0])
    return I + (kc2(I, A),)


def _elip_goc(de):
    w, h, x = sos(de)[:3]
    a = w / 2
    y2 = h * h * (1 - x * x / (a * a))
    return Fr(math.isqrt(int(y2 * 10 ** 8)), 10 ** 4)


def _hoi_pb(de, x):
    h = "tiêu điểm là" in de
    p2 = Fr(ds_conic(de)[0][1], 4)                     # p/2 với 2p = hệ số
    return (diem(x)[0] == (p2, 0)) if h else (f_(re.search(_SO, x.split("=")[1]).group(1)) == -p2)


# MC: tên -> hàm(đề) trả về hàm kiểm một phương án
MC = {
    "B19_NB106_MC_A_01": lambda de: lambda x: "xy" not in x and "^2" not in x and "dfrac" not in x and bool(dt(x)),
    "B19_NB106_MC_B_01": lambda de: lambda x: cung(ts_dt(x), (lambda p, u: (u[1], -u[0], -(u[1] * p[0] - u[0] * p[1])))(*diem(de))),
    "B19_NB106_MC_C_01": lambda de: _pa_vec(_tq(de), False),
    "B19_NB106_MC_C_02": lambda de: _pa_vec(ts_dt(de), True),
    "B19_NB106_MC_D_01": lambda de: lambda x: _c1(de, x),
    "B19_TH107_MC_A_01": lambda de: _dt_dung(song(diem(de)[1] + (0,), diem(de)[0])),
    "B19_TH107_MC_A_02": lambda de: _dt_dung(vuong(diem(de)[1] + (0,), diem(de)[0])),
    "B19_TH107_MC_B_01": lambda de: _dt_dung(qua(*diem(de))),
    "B19_TH107_MC_B_02": lambda de: lambda x: cung(ts_dt(x), qua(*diem(de))),
    "B19_TH107_MC_B_03": lambda de: _dt_dung(qua(*diem(de))),
    "B19_TH108_MC_A_01": lambda de: _dt_dung(dt(next(t for t in toan(de) if "y =" in t))),
    "B19_TH108_MC_A_02": lambda de: _dt_dung(_tq(de)),
    "B19_VD107_MC_A_01": lambda de: _dt_dung((lambda A, B: song((B[0] - A[0], B[1] - A[1], 0), tr(A, B)))(*diem(de))),
    "B19_VD107_MC_B_01": lambda de: _dt_dung(_cao(de)),
    "B19_VD107_MC_B_02": lambda de: _dt_dung(_cao(de)),
    "B20_TH109_MC_A_01": lambda de: lambda x: x == _vtri(de) or (x.startswith("Vuông") and _cos2(*_hai(de)) == 0),
    "B20_TH109_MC_A_02": lambda de: lambda x: (lambda l, m: (_cos2(l, m) == 0) if "vuông góc" in de else (_cos2(l, m) == 1 and not cung(l, m)))(_tq(de), dt(x)),
    "B20_TH109_MC_B_01": lambda de: lambda x: diem(x)[0] == giao(*_hai(de)),
    "B20_TH110_MC_A_01": lambda de: lambda x: _so_pa(x) >= 0 and _so_pa(x) ** 2 == kc(_tq(de), diem(de)[0]),
    "B20_TH110_MC_A_02": lambda de: lambda x: _so_pa(x) ** 2 == kc(ts_dt(de), diem(de)[0]),
    "B20_TH111_MC_A_01": lambda de: lambda x: _so_pa(x) == _goc(de),
    "B20_TH111_MC_A_02": lambda de: lambda x: _so_pa(x) == _goc(de),
    "B20_TH111_MC_A_03": lambda de: lambda x: _so_pa(x) ** 2 == _cos2(*_hai(de)) and _so_pa(x) >= 0,
    "B20_VD109_MC_A_01": lambda de: lambda x: _m_thoa(de, _la_m(x)),
    "B20_VD109_MC_B_01": lambda de: lambda x: _dong_quy(de, _so_pa(x)),
    "B21_TH112_MC_A_01": lambda de: _tron_dung(diem(de)[0] + (_R(de) ** 2,)),
    "B21_TH112_MC_A_02": lambda de: _tron_dung(diem(de)[0] + (kc2(*diem(de)),)),
    "B21_TH112_MC_A_03": lambda de: _tron_dung(tr(*diem(de)) + (kc2(*diem(de)) / 4,)),
    "B21_TH115_MC_A_01": lambda de: lambda x: _tam_bk(x) == _tron_de(de),
    "B21_TH115_MC_A_02": lambda de: lambda x: _tam_bk(x) == _tron_de(de),
    "B21_TH115_MC_B_01": lambda de: lambda x: tron(x) is not None,
    "B21_TH116_MC_A_01": lambda de: _dt_dung(_tt(de)),
    "B21_TH116_MC_A_02": lambda de: _dt_dung(_tt(de)),
    "B21_VD113_MC_A_01": lambda de: _tron_dung(tam3(*diem(de))),
    "B21_VD113_MC_A_02": lambda de: _tron_dung(tam3((Fr(0), Fr(0)), *diem(de))),
    "B21_VD114_MC_A_01": lambda de: _tron_dung(diem(de)[0] + (kc(_tq(de), diem(de)[0]),)),
    "B21_VD114_MC_B_01": lambda de: _tron_dung(_ab_i(de)),
    "B21_VD117_MC_A_01": lambda de: _tron_dung(diem(de)[0] + (kc2(*diem(de)),)),
    "B21_VD117_MC_A_02": lambda de: _tron_dung((lambda R, h: (0, R + h, R * R))(*sos(de)[:2])),
    "B22_NB119_MC_A_01": lambda de: lambda x: conic(x)[0] == re.search(r"textbf\{(\w+)\}", de).group(1),
    "B22_NB119_MC_A_02": lambda de: lambda x: conic(x)[0] == "elip",
    "B22_NB119_MC_B_01": lambda de: lambda x: _hoi_pb(de, x),
    "B22_TH120_MC_A_01": lambda de: lambda x: conic(x) == _conic_de(de)[:3],
    "B22_TH120_MC_A_02": lambda de: lambda x: conic(x) == _conic_de(de)[:3],
    "B22_TH120_MC_A_03": lambda de: lambda x: conic(x) == _conic_de(de)[:3],
    "B22_TH121_MC_A_01": lambda de: lambda x: conic(x) == _conic_de(de)[:3],
    "B22_TH121_MC_A_02": lambda de: lambda x: conic(x) == _conic_de(de)[:3],
    "B22_TH122_MC_A_01": lambda de: lambda x: conic(x) == ("parabol", 4 * diem(de)[0][0], 0),
    "B22_TH122_MC_A_02": lambda de: lambda x: conic(x) == ("parabol", -4 * so1(de.split("x =")[1]), 0),
    "B22_TH122_MC_A_03": lambda de: lambda x: conic(x)[0] == "parabol" and diem(de)[0][1] ** 2 == conic(x)[1] * diem(de)[0][0],
    "B22_NB118_MC_A_02": lambda de: lambda x: x == ("Elip" if "+" in de else "Hypebol") and
        ((sos(de.split("F_1F_2")[1])[0] < sos(de.split("= ")[-1])[0]) == ("+" in de)),
}


def _tieu_diem_pa(de):
    loai, A, B = ds_conic(de)[0]
    c = can(A - B if loai == "elip" else A + B)
    return lambda x: "sqrt" not in x and [p[0] for p in diem(x)] == [-c, c]


MC["B22_NB119_MC_B_02"] = _tieu_diem_pa

# đáp số bằng số (dùng chung cho SA và MC có phương án là số)
SO = {
    "B19_NB106_SA_C_01": lambda de: (lambda l, k: k * l[1] / l[0])(_tq(de), so1(de.split(r"overrightarrow{n} = \left(")[1])),
    "B19_NB106_SA_C_02": lambda de: (lambda t, k: k * t[3] / t[2])(ts(de), so1(de.split(r"overrightarrow{u} = \left(")[1])),
    "B19_NB106_SA_D_01": lambda de: (lambda t, y: t[0] + (y - t[1]) / t[3] * t[2])(ts(de), so1(de.split(r"m;\ ")[1])),
    "B19_TH107_SA_A_01": lambda de: (lambda l, a: a * l[1] / l[0])(qua(*diem(de)), dt(re.search(r"\$([^$]*?)\+ by", de).group(1) + " = 0")[0]),
    "B19_TH107_SA_B_01": lambda de: (lambda l: -l[2] / l[1])(qua(*diem(de))),
    "B19_TH108_SA_A_01": lambda de: (lambda l: -l[0] / l[1])(_tq(de)),
    "B19_VD107_SA_A_01": lambda de: _dang(de, song(_tq(de), diem(de)[0])),
    "B19_VD107_SA_B_01": lambda de: _dang(de, _cao(de)),
    "B19_VD107_SA_B_02": lambda de: _dang(de, _cao(de)),
    "B19_VD107_SA_C_01": lambda de: (lambda l: abs(l[2] ** 2 / l[0] / l[1]) / 2)(_tq(de)),
    "B20_TH109_SA_B_01": lambda de: giao(*_hai(de))[0 if "hoành độ" in de else 1],
    "B20_VD109_SA_A_01": lambda de: next(m for m in range(-60, 60) if _m_thoa(de, m)),
    "B20_VD109_SA_B_01": lambda de: next(m for m in range(-60, 60) if _dong_quy(de, m)),
    "B20_TH111_SA_A_03": lambda de: Fr(can(_cos2(*_hai(de)) * 10000), 100),
    "B20_TH111_SA_A_01": _goc, "B20_TH111_SA_A_02": _goc,
    "B21_TH112_SA_A_01": lambda de: _dang_tron(de, diem(de)[0] + (_R(de) ** 2,)),
    "B21_TH112_SA_A_02": lambda de: _dang_tron(de, diem(de)[0] + (kc2(*diem(de)),)),
    "B21_TH112_SA_A_03": lambda de: _dang_tron(de, tr(*diem(de)) + (kc2(*diem(de)) / 4,)),
    "B21_TH115_SA_A_01": lambda de: can(_tron_de(de)[2]),
    "B21_TH115_SA_A_02": lambda de: (lambda t: t[0] + t[1] + can(t[2]))(_tron_de(de)),
    "B21_TH115_SA_B_01": _dem_m,
    "B21_TH116_SA_A_01": lambda de: _dang(de, _tt(de)),
    "B21_VD113_SA_A_01": lambda de: (lambda t: t[0] + t[1] + can(t[2]))(tam3(*diem(de))),
    "B21_VD113_SA_A_02": lambda de: can(tam3((Fr(0), Fr(0)), *diem(de))[2]),
    "B21_VD114_SA_B_01": lambda de: sum(_ab_i(de)),
    "B21_VD117_SA_A_01": lambda de: (lambda p, R: p[0] ** 2 + p[1] ** 2 - R * R)(diem(de)[0], so1(re.search(r"bán kính \$(\d+)\$", de).group(1))),
    "B21_VD117_SA_B_01": _day_cung,
    "B22_NB118_SA_B_01": lambda de: 2 * can(ds_conic(de)[0][1]),
    "B22_NB119_SA_B_01": lambda de: Fr(ds_conic(de)[0][1], 2),
    "B22_NB119_SA_B_02": _yt_pt, "B22_TH120_SA_A_01": _yt_pt, "B22_TH120_SA_A_02": _yeu_to, "B22_TH121_SA_A_01": _yeu_to,
    "B22_TH122_SA_A_01": lambda de: diem(de)[0][1] ** 2 / diem(de)[0][0] / 2,
    "B22_VD123_SA_A_01": _elip_goc,
    "B22_VD123_MC_A_01": lambda de: Fr(ds_conic(de)[0][1], 4),
    "B22_VD123_SA_B_01": lambda de: (lambda w, s: (w / 2) ** 2 / s / 4)(*sos(de)[:2]),
    "B22_VD123_SA_C_01": _duong_kinh_thap,
    "B22_VD124_SA_B_01": _tau,
}
# khoảng cách: so bình phương
KC2 = {
    "B20_TH110_SA_A_01": lambda de: kc(_tq(de), diem(de)[0]),
    "B20_TH110_SA_A_02": lambda de: kc(ts_dt(de), diem(de)[0]),
    "B20_TH110_SA_A_03": lambda de: (lambda l, m: kc(m, (Fr(0), -l[2] / l[1])) if l[0] * m[1] == l[1] * m[0] else None)(*_hai(de)),
    "B21_VD114_SA_A_01": lambda de: kc(_tq(de), diem(de)[0]),
    "B22_VD124_MC_A_01": lambda de: kc(_tq(de), diem(de)[0]),
    "B22_VD124_SA_A_01": lambda de: kc(_tq(de), diem(de)[0]),
}
for _t in ("B19_VD107_{}_C_01", "B21_VD117_{}_B_01", "B22_NB118_{}_B_01", "B22_VD123_{}_B_01", "B22_VD123_{}_C_01", "B22_VD124_{}_B_01"):
    SO[_t.format("MC")] = SO[_t.format("SA")]
KC2["B20_TH110_MC_A_03"] = KC2["B20_TH110_SA_A_03"]

CAC_HAM = sorted(x[7:] for x in dir(C7) if re.match(r"L10_C7_.*_\d\d$", x))


def test_du_moi_ham_mc_sa_deu_duoc_kiem():
    thieu = [h for h in CAC_HAM if re.search("_(MC|SA)_", h) and h not in MC and h not in SO and h not in KC2]
    assert thieu == ["B22_NB118_MC_A_01"]            # ba câu định nghĩa bằng lời, kiểm ở test riêng


@pytest.mark.parametrize("ten", [h for h in CAC_HAM if h in MC or h in SO or h in KC2])
def test_tinh_lai(ten):
    for s in range(LAN):
        random.seed(s)
        t = getattr(C7, "L10_C7_" + ten)(1)
        de, ds, kq, giai = tach(t)
        if ds is None:
            assert 1 <= len(kq) <= 4, kq
            assert (f_(kq) ** 2 == KC2[ten](de) and f_(kq) > 0) if ten in KC2 else f_(kq) == SO[ten](de), (t, SO.get(ten, KC2.get(ten))(de))
            continue
        assert len(ds) == 4 and len({x for _, x in ds}) == 4 and sum(d for d, _ in ds) == 1, ds
        if ten in MC:
            k = MC[ten](de)
        elif ten in KC2:
            k = lambda x, v=KC2[ten](de): _so_pa(x) ** 2 == v and _so_pa(x) > 0
        else:
            k = lambda x, v=SO[ten](de): _so_pa(x) == v
        assert [bool(k(x)) for _, x in ds] == [d for d, _ in ds], t


def test_dinh_nghia_conic():
    for s in range(LAN):
        random.seed(s)
        de, ds, kq, _ = tach(C7.L10_C7_B22_NB118_MC_A_01(1))
        assert kq == ("Elip" if "tổng" in de else "Hypebol" if "hiệu" in de else "Parabol")


@pytest.mark.parametrize("ten", [h for h in CAC_HAM if "_TL_" in h])
def test_tu_luan(ten):
    """Lời giải kết luận đúng: các phương trình đáp số thoả mãn điều kiện của đề."""
    for s in range(LAN):
        random.seed(s)
        t = getattr(C7, "L10_C7_" + ten)(1)
        de = t.split(r"\loigiai")[0]
        P = ten_diem(de.split(r"\begin{listEX}")[0])
        ys = []
        i = 0
        while r"\SA[4]" in de[i:]:
            j = de.index(r"\SA[4]", i)
            x, k = ngoac(de, j + 6)
            ys.append((de[i:j], x.strip().strip("$")))
            i = k
        assert len(ys) >= 2
        y = [v for _, v in ys]
        if ten == "B19_VD107_TL_A_01":
            assert cung(dt(y[0]), qua(P["A"], P["B"])) and diem(y[1])[0] == tr(P["A"], P["B"])
            l = dt(y[2])
            assert kc(l, tr(P["A"], P["B"])) == 0 and _cos2(l, qua(P["A"], P["B"])) == 0
        elif ten == "B19_VD107_TL_B_01":
            assert cung(dt(y[0]), song((P["C"][0] - P["B"][0], P["C"][1] - P["B"][1], 0), P["A"]))
            assert cung(dt(y[1]), qua(P["A"], tr(P["B"], P["C"])))
        elif ten == "TH107_TH110_TL_A_01":
            l = dt(y[0])
            assert cung(l, qua(P["B"], P["C"]))
            h, S = [f_(v.strip()) for v in re.findall(r"= " + _SO, y[1])]
            assert h * h == kc(l, P["A"]) and 4 * S * S == h * h * kc2(P["B"], P["C"])
        elif ten in ("TH112_TH116_TL_A_01",):
            assert tron(y[0]) == P["I"] + (kc2(P["I"], P["M"]),)
            assert kc(dt(y[1]), P["M"]) == 0 and kc(dt(y[1]), P["I"]) == kc2(P["I"], P["M"])
        elif ten == "TH120_TH122_TL_A_01":
            assert conic(y[0]) == _conic_de(ys[0][0])[:3]
            assert conic(y[1])[1] == 4 * can(conic(y[0])[1] - conic(y[0])[2])
        elif ten == "B20_VD109_TL_A_01":
            d1, d2 = cac_dt(de.split(r"\item")[0])
            assert _cos2(d1, d2) == 0
            l = dt(y[1].split(":")[1])
            assert cung(l, song(d1, P["M"]))
            p, q = re.search(r"\\dfrac\{(\d+)\}\{(\d+)\}", y[2]).groups()
            assert Fr(int(p), int(q)) ** 2 == kc(d1, P["M"])
        elif ten == "B21_VD113_TL_A_01":
            assert tron(y[2]) == tam3(P["A"], P["B"], P["C"]) and diem(y[0])[0] == tron(y[2])[:2] and _R(y[1]) ** 2 == tron(y[2])[2]
        elif ten == "B21_VD114_TL_A_01":
            l = cac_dt(de.split(r"\item")[0])[0]
            c = tron(y[1])
            assert c[:2] == P["I"] and c[2] == kc(l, P["I"]) == so1(y[0].split("=")[1]) ** 2
            o = c[0] ** 2 + c[1] ** 2
            assert ("trong" if o < c[2] else "trên" if o == c[2] else "ngoài") in y[2]
        elif ten == "B21_VD117_TL_A_01":
            assert tron(y[1]) == P["I"] + (kc2(P["I"], P["M"]),) and _R(y[0]) ** 2 == tron(y[1])[2]
            assert kc2(P["I"], ten_diem(ys[2][0])["N"]) < tron(y[1])[2] and "Có" in y[2]
        elif ten == "B22_VD123_TL_A_01":
            _, A, B = conic(y[0])
            a, b = [v / 2 for v in sos(de)[:2]]
            assert (A, B) == (a * a, b * b) and so1(y[1].split("=")[1]) == 2 * can(A - B) and so1(y[2]) == 2 * a + 2 * can(A - B)
        elif ten == "B22_VD123_TL_B_01":
            w, h = sos(de)[:2]
            _, A, B = conic(y[0])
            assert (A, B) == (w * w / 4, h * h)
            c, x = sos(ys[1][0])[-2:]
            assert (c * c / B + x * x / A < 1) == ("Có" in y[1])
        elif ten == "B22_VD124_TL_A_01":
            l = cac_dt(de.split(r"\item")[0])[0]
            assert so1(y[0]) ** 2 == kc(l, P["A"]) and cung(dt(y[1]), vuong(l, P["A"]))
            assert tron(y[2]) == P["A"] + (kc(l, P["A"]),)
        else:
            raise AssertionError("chưa có cách kiểm " + ten)
