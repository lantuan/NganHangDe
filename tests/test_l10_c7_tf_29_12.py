"""Đúng/Sai chương 7 lớp 10: đọc từng phát biểu, tự tính lại đúng hay sai; mỗi ý phải có >= 5 phát biểu đúng, >= 5 sai."""
import collections
import re
import random
import sys
from fractions import Fraction as Fr
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_l10_c7_29_12 as T  # noqa: E402
from test_l10_c7_29_12 import _loi_van_goc, _SO, can, conic, diem, ds_conic, dt, f_, giao, kc, kc2, so1, sos, ten_diem, toan, tr, tron, cung, qua, song, vuong  # noqa: E402,F401

O = (Fr(0), Fr(0))


def can_so(s):
    """bình phương của giá trị dạng k hoặc sqrt{n} (có thể kèm hệ số)"""
    m = re.fullmatch(r"\\sqrt\{(\d+)\}", s)
    return Fr(int(m.group(1))) if m else f_(s) ** 2


def cuoi(p):
    return re.findall(r"bằng \$(.*?)\$", p)[-1]


def pt_trong(p):
    ds = [x for x in toan(p) if "=" in x and re.search("[xy]", x) and "overrightarrow" not in x]
    return ds


def duong(p):
    return dt(pt_trong(p)[-1])


def tf_a(de, p):
    l, A = T.cac_dt(de)[0], ten_diem(de)["A"]
    if "vectơ pháp tuyến" in p:
        v = diem(p)[0]
        return l[0] * v[1] == l[1] * v[0]
    if "vectơ chỉ phương" in p:
        v = diem(p)[0]
        return l[0] * v[0] + l[1] * v[1] == 0
    if p.startswith("Điểm $A$ không"):
        return kc(l, A) != 0
    if p.startswith("Điểm $A$ thuộc"):
        return kc(l, A) == 0
    if p.startswith("Điểm $P"):
        return kc(l, diem(p)[0]) == 0
    if "đi qua $A$ và song song" in p:
        return cung(duong(p), song(l, A))
    if "đi qua $A$ và vuông góc" in p:
        return cung(duong(p), vuong(l, A))
    if "song song với $\\Delta$" in p:
        m = duong(p)
        return l[0] * m[1] == l[1] * m[0] and not cung(l, m)
    if "vuông góc với $\\Delta$" in p:
        m = duong(p)
        return l[0] * m[0] + l[1] * m[1] == 0
    if p.startswith("Khoảng cách giữa"):
        m = duong(p)
        assert l[0] * m[1] == l[1] * m[0]
        Q = (-m[2] / m[0], Fr(0))
        return can_so(cuoi(p)) == kc(l, Q)
    if p.startswith(("Khoảng cách từ $A$", "Đường tròn tâm $A$")):
        return can_so(cuoi(p)) == kc(l, A)
    H = giao(l, vuong(l, A))
    if p.startswith("Hình chiếu"):
        return diem(p)[0] == H
    if p.startswith("Điểm đối xứng"):
        return diem(p)[0] == (2 * H[0] - A[0], 2 * H[1] - A[1])
    if "thuộc trục $Ox$ cách" in p:
        return ("đúng hai" in p) and l[0] != 0 and f_(cuoi(p)) > 0
    raise AssertionError(p)


def tf_b(de, p):
    C = T._tron_de(de)
    _, A, B = ds_conic(de)[0]
    a, b, c = can(A), can(B), can(A - B)
    if "có tâm" in p:
        return diem(p)[0] == C[:2] and so1(p.split("R =")[1]) ** 2 == C[2]
    if p.startswith("Điểm $M"):
        return kc2(diem(p)[0], C) == C[2]
    if "đường kính" in p:
        return f_(cuoi(p)) ** 2 == 4 * C[2]
    if "tiêu cự" in p:
        return f_(cuoi(p)) == 2 * c
    if "trục lớn" in p or "tổng khoảng cách" in p:
        return f_(cuoi(p)) == 2 * a
    if "một tiêu điểm là" in p:
        return diem(p)[0] in ((c, 0), (-c, 0))
    if p.startswith("Tiếp tuyến"):
        M, l = diem(p)[0], duong(p)
        return kc(l, M) == 0 and kc(l, C) == C[2]
    if "tiếp xúc" in p:
        return kc(duong(p), C) == C[2]
    if "Gốc toạ độ" in p:
        return (kc2(O, C) < C[2]) == ("bên trong" in p) and kc2(O, C) != C[2]
    if "dây cung" in p:
        return can_so(cuoi(p)) == 4 * (C[2] - C[1] ** 2)
    if "giá trị nguyên" in p:
        return so1(p) == sum(1 for m in range(-60, 61) if (m - C[1]) ** 2 < C[2])
    if "cắt trục hoành tại hai điểm" in p:
        return C[1] ** 2 < C[2]
    if "không có điểm chung với trục hoành" in p:
        return C[1] ** 2 > C[2]
    raise AssertionError(p)


def tf_c(de, p):
    P = ten_diem(de)
    A, B, C = P["A"], P["B"], P["C"]
    bc, M = qua(B, C), tr(B, C)
    cao = song((C[0] - B[0], C[1] - B[1], 0), A)
    if "chỉ phương" in p:
        v = diem(p)[0]
        return bc[0] * v[0] + bc[1] * v[1] == 0
    if "pháp tuyến" in p:
        v = diem(p)[0]
        return bc[0] * v[1] == bc[1] * v[0]
    if p.startswith("Trung điểm"):
        return diem(p)[0] == M
    if p.startswith("Đường thẳng $BC$ có phương trình"):
        return cung(duong(p), bc)
    if "song song với $BC$" in p:
        return cung(duong(p), song(bc, A))
    if p.startswith("Độ dài"):
        return can_so(cuoi(p)) == kc2(B, C)
    if p.startswith("Đường cao"):
        return cung(duong(p), cao)
    if p.startswith("Đường trung tuyến"):
        return cung(duong(p), qua(A, M))
    if p.startswith("Đường trung trực"):
        return cung(duong(p), song((C[0] - B[0], C[1] - B[1], 0), M))
    if p.startswith("Diện tích"):
        return 4 * f_(cuoi(p)) ** 2 == kc(bc, A) * kc2(B, C)
    if p.startswith("Góc $A$"):
        d = kc2(A, B) + kc2(A, C) - kc2(B, C)
        return p.split()[-1] == ("vuông" if d == 0 else "nhọn" if d > 0 else "tù")
    if "hình bình hành" in p:
        D = diem(p)[0]
        return (D[0] - A[0], D[1] - A[1]) == (C[0] - B[0], C[1] - B[1])
    raise AssertionError(p)


def tf_d(de, p):
    C = T._tron_de(de)
    R = can(C[2])
    if "có tâm" in p:
        return diem(p)[0] == C[:2]
    if "có bán kính" in p:
        return f_(cuoi(p)) == R
    if "viết được dưới dạng" in p:
        return tron(pt_trong(p)[-1]) == C
    if "Gốc toạ độ" in p:
        return (kc2(O, C) < C[2]) == ("bên trong" in p) and kc2(O, C) != C[2]
    if "đến trục $Ox$ bằng" in p:
        return f_(cuoi(p)) == abs(C[1])
    if p.startswith("Điểm $M"):
        return kc2(diem(p)[0], C) == C[2]
    if p.startswith("Đường thẳng $x"):
        return kc(duong(p), C) == C[2]
    if "cắt trục $Ox$" in p:
        return C[1] ** 2 < C[2]
    if "không có điểm chung với trục $Ox$" in p:
        return C[1] ** 2 > C[2]
    if p.startswith("Tiếp tuyến"):
        l = duong(p)
        assert kc2(diem(p)[0], C) == C[2]
        return kc(l, C) == C[2] and kc(l, diem(p)[0]) == 0
    if "số nguyên dương $m$" in p:
        return so1(p) == T._dem_m(p)
    if "Khoảng cách lớn nhất" in p or "Khoảng cách nhỏ nhất" in p:
        d = can(kc2(diem(p)[0], C))
        return f_(cuoi(p)) == (d + R if "lớn nhất" in p else abs(d - R))
    raise AssertionError(p)


def tf_e(de, p):
    (l1, A, B), (l2, h, _) = ds_conic(de)
    assert (l1, l2) == ("hypebol", "parabol")
    a, b, c, q = can(A), can(B), can(A + B), Fr(h, 4)
    pb = "\\left(P\\right)" in p.split("có")[0].split("cắt")[0] and p.startswith("Đường $\\left(P")
    if "là một" in p and p.startswith("Đường $\\left("):
        return p.split("là một ")[1] == (l2 if pb else l1)
    if "đi qua gốc toạ độ" in p:
        return pb
    if "có tiêu cự" in p:
        return f_(cuoi(p)) == 2 * c
    if "có tiêu điểm là" in p:
        return diem(p)[0] == (q, 0)
    if "đường chuẩn là" in p:
        return f_(re.search(r"x = " + _SO, p).group(1)) == -q
    if "cắt trục $Ox$ tại hai điểm" in p:
        return sorted(diem(p)) == [(-a, 0), (a, 0)]
    if "cắt trục $Oy$ tại hai điểm" in p:
        return False
    if "giá trị tuyệt đối của hiệu" in p:
        return f_(cuoi(p)) == 2 * a
    if p.startswith("Điểm $N"):
        N = diem(p)[0]
        assert N[1] ** 2 == h * N[0]
        return f_(cuoi(p)) ** 2 == kc2(N, (q, 0))
    if "Khoảng cách từ tiêu điểm đến đường chuẩn" in p:
        return f_(cuoi(p)) == 2 * q
    if p.startswith("Parabol có phương trình"):
        return Fr(ds_conic(p)[0][1], 4) == c
    if p.startswith("Đường tròn tâm $O$"):
        return tron(pt_trong(p)[-1]) == (0, 0, c * c)
    if "vuông góc với $Ox$ cắt" in p:
        return f_(cuoi(p)) ** 2 == 4 * h * q
    if p.startswith("Elip"):
        _, X, Y = ds_conic(p)[0]
        return X - Y == c * c
    raise AssertionError(p)


def tf_f(de, p):
    I = ten_diem(de)["I"]
    R = so1(re.search(r"phủ sóng \$(\d+)\$ km", de).group(1))
    l = T.cac_dt(de)[0]
    d = can(kc(l, I))
    day = 2 * can(R * R - d * d)
    assert 0 < d < R
    if p.startswith("Ranh giới"):
        return tron(pt_trong(p)[-1]) == I + (R * R,)
    if p.startswith("Vị trí"):
        k = kc2(diem(p)[0], I)
        return k == R * R if "ranh giới" in p else (k < R * R if "nằm trong" in p else k > R * R)
    if "vectơ pháp tuyến" in p:
        v = diem(p)[0]
        return l[0] * v[1] == l[1] * v[0]
    if p.startswith("Khoảng cách từ trạm"):
        return f_(cuoi(p)) == d
    if "song song với con đường" in p:
        return cung(duong(p), song(l, I))
    if p.startswith("Đoạn đường nằm trong"):
        return so1(p) == day
    if "có một đoạn nằm trong" in p or "tại hai điểm phân biệt" in p:
        return True
    if "Toàn bộ con đường nằm ngoài" in p or "Con đường tiếp xúc" in p:
        return False
    if p.startswith("Nếu giảm"):
        r = so1(p)
        n = 2 if r > d else 1 if r == d else 0
        return n == (1 if "đúng một" in p else 0)
    if p.startswith("Muốn đoạn đường"):
        can_r2 = (so1(p) / 2) ** 2 + d * d
        x = re.search(r"từ \$(.*?)\$ km trở lên", p).group(1)
        return can_so(x) == can_r2
    if p.startswith("Một ô tô"):
        v, t = sos(p)
        return v * t == day
    raise AssertionError(p)


# ------------------------------------------------ phát biểu thêm 29/12/2026 (mỗi ý nhiều hơn 3 đúng, 3 sai)
def ps(x):
    """-\\dfrac{p}{q}, số thập phân hoặc số nguyên -> Fraction"""
    m = re.fullmatch(r"(-?)\\dfrac\{(\d+)\}\{(\d+)\}", x)
    return Fr(int(m[1] + m[2]), int(m[3])) if m else f_(x)


def bp(x):
    """bình phương của số, phân số hoặc k/sqrt(n)"""
    m = re.fullmatch(r"\\dfrac\{(\d+)\}\{\\sqrt\{(\d+)\}\}", x)
    return Fr(int(m[1]) ** 2, int(m[2])) if m else (can_so(x) if "sqrt" in x else ps(x) ** 2)


def cuoi_m(p):
    return toan(p)[-1]


def moi_a(de, p):
    l, A = T.cac_dt(de)[0], ten_diem(de)["A"]
    H = giao(l, vuong(l, A))
    if p.startswith("Vectơ $"):
        v = diem(p)[0]
        return l[0] * v[1] == l[1] * v[0]
    if "đi qua gốc toạ độ $O$" in p:
        return (l[2] == 0) != ("không" in p)
    if p.startswith("Phương trình đã cho"):
        return "tổng quát" in p
    if "có hệ số góc bằng" in p:
        return ps(cuoi_m(p)) == -Fr(l[0], l[1])
    if p.endswith("cắt $\\Delta$"):
        m = duong(p)
        return l[0] * m[1] != l[1] * m[0]
    if p.startswith("Khoảng cách từ gốc"):
        return can_so(cuoi_m(p)) == kc(l, O)
    if p.startswith("Tam giác tạo bởi"):
        return ps(cuoi_m(p)) == abs(Fr(l[2] ** 2, 2 * l[0] * l[1]))
    if p.startswith("Côsin"):
        return ps(cuoi_m(p)) ** 2 == Fr(l[1] ** 2, l[0] ** 2 + l[1] ** 2)
    if p.startswith("Đường thẳng đối xứng với"):
        X = [Q for Q in ((Fr(0), -l[2] / l[1]), (Fr(1), -(l[2] + l[0]) / l[1]))]
        return cung(duong(p), qua(*[(2 * A[0] - x, 2 * A[1] - y) for x, y in X]))
    if "đường thẳng song song với $\\Delta$ và cách $A$" in p:
        return ("đúng hai" in p) == (ps(cuoi_m(p)) ** 2 != kc(l, A))
    if p.startswith("Điểm $M$ thuộc $\\Delta$ sao cho"):
        return ps(cuoi_m(p)) == H[0]


def moi_b(de, p):
    C = T._tron_de(de)
    _, A, B = ds_conic(de)[0]
    a, b, c, R = can(A), can(B), can(A - B), can(C[2])
    if p.startswith("Khoảng cách từ điểm $M"):
        assert kc2(diem(p)[0], C) == C[2]
        return ps(cuoi_m(p)) == R
    if p.startswith("Dạng khai triển"):
        return tron(cuoi_m(p)) == C
    if p.startswith("Tâm của đường tròn"):
        return ps(cuoi_m(p)) == C[1]
    if "trục nhỏ" in p:
        return ps(cuoi_m(p)) == 2 * b
    if "đi qua điểm" in p:
        x, y = diem(p)[0]
        return x * x / A + y * y / B == 1
    if p.startswith("Nếu $MN$"):
        M, N = diem(p)
        assert kc2(M, C) == C[2]
        return tr(M, N) == C[:2]
    if "là một tiếp tuyến" in p:
        return kc(duong(p), C) == C[2]
    if p.startswith("Điểm $K"):
        return (kc2(diem(p)[0], C) < C[2]) == ("bên trong" in p)
    if "trục tung" in p:
        return (C[0] ** 2 < C[2]) == ("cắt" in p) and C[0] ** 2 != C[2]
    if "chu vi" in p:
        return ps(cuoi_m(p)) == 2 * a + 2 * c
    if "khoảng cách lớn nhất từ $O$" in p:
        g = eval(re.sub(r"\\sqrt\{(\d+)\}", r"(\1 ** 0.5)", cuoi_m(p)))
        return abs(g - (float(kc2(O, C)) ** 0.5 + R)) < 1e-9


def moi_c(de, p):
    P = ten_diem(de)
    A, B, C = P["A"], P["B"], P["C"]
    bc, M, S = qua(B, C), tr(B, C), abs((B[0] - A[0]) * (C[1] - A[1]) - (C[0] - A[0]) * (B[1] - A[1])) / 2
    if p.startswith("Vectơ $\\overrightarrow{AB}"):
        return diem(p)[0] == (B[0] - A[0], B[1] - A[1])
    if "đi qua điểm $K" in p:
        return kc(bc, diem(p)[0]) == 0
    if p.startswith("Trọng tâm"):
        x, y = re.search(r"G\\left\((.*?);\\ (.*?)\\right", p).groups()
        return (ps(x), ps(y)) == ((A[0] + B[0] + C[0]) / 3, (A[1] + B[1] + C[1]) / 3)
    if p.startswith("Khoảng cách từ $A$ đến đường thẳng $BC$"):
        return bp(cuoi_m(p)) == kc(bc, A)
    if p.startswith("Phương trình tham số"):
        x, y, u, v = T.ts(p)
        return kc(bc, (x, y)) == 0 and bc[0] * u + bc[1] * v == 0
    if p.startswith("Cạnh $AB$"):
        return bp(cuoi_m(p)) == kc2(A, B)
    if "trung điểm của $AB$ và trung điểm của $AC$" in p:
        return cung(duong(p), qua(tr(A, B), tr(A, C)))
    if p.startswith("Đường cao kẻ từ $B$"):
        return cung(duong(p), song((C[0] - A[0], C[1] - A[1], 0), B))
    if p.startswith("Đường tròn đường kính"):
        return tron(cuoi_m(p)) == M + (kc2(B, C) / 4,)
    if p.startswith("Điểm $A$ "):
        k = kc2(A, M) - kc2(B, C) / 4
        return ("bên ngoài" in p, "thuộc" in p, "bên trong" in p) == (k > 0, k == 0, k < 0)
    if p.startswith("Điểm thuộc trục $Ox$ và cách đều"):
        X = (ps(cuoi_m(p)), Fr(0))
        return kc2(X, B) == kc2(X, C)
    if p.startswith("Gọi $G$"):
        return ps(cuoi_m(p)) == S / 3


def moi_d(de, p):
    C = T._tron_de(de)
    R = can(C[2])
    if p.startswith("Viết phương trình của"):
        return ps(re.findall(r"c = (-?\d+)", p)[-1]) == C[0] ** 2 + C[1] ** 2 - C[2]
    if p.startswith("Đường kính"):
        return ps(cuoi_m(p)) == 2 * R
    if p.startswith("Hoành độ của tâm"):
        return ps(cuoi_m(p)) == C[0]
    if "đến trục $Oy$ bằng" in p:
        return ps(cuoi_m(p)) == abs(C[0])
    if p.startswith("Khoảng cách từ gốc"):
        return can_so(cuoi_m(p)) == kc2(O, C)
    if p.startswith("Điểm $K"):
        return (kc2(diem(p)[0], C) < C[2]) == ("bên trong" in p)
    if "theo một dây cung" in p:
        return ps(cuoi_m(p)) ** 2 == 4 * (C[2] - kc(dt(toan(p)[0]), C))
    if p.startswith("Đường tròn cùng tâm"):
        return tron(cuoi_m(p)) == C[:2] + (kc2(O, C),)
    if "trục $Oy$" in p:
        return (C[0] ** 2 < C[2]) == ("cắt" in p) and C[0] ** 2 != C[2]
    if "số nguyên $m$ để đường thẳng" in p:
        return so1(p) == sum((m - C[1]) ** 2 < C[2] for m in range(-60, 61))
    if p.startswith("Hình vuông"):
        return ps(cuoi_m(p)) == 2 * C[2]
    if "có tung độ lớn nhất" in p:
        return diem(p)[0] == (C[0], C[1] + R)


def moi_e(de, p):
    (_, A, B), (_, h, _) = ds_conic(de)
    a, b, c, q = can(A), can(B), can(A + B), Fr(h, 4)
    if "phương trình chính tắc của một" in p:
        return p.endswith("hypebol")
    if p.startswith("Toạ độ điểm"):
        x, y = diem(p)[0]
        return x * x / A - y * y / B == 1
    if p.startswith("Mọi điểm thuộc"):
        return "left(P" in p
    if "là một tiêu điểm của" in p:
        return diem(p)[0] in ((c, 0), (-c, 0))
    if p.startswith("Điểm $\\left(") and "thuộc" in p:
        x, y = diem(p)[0]
        return y * y == h * x
    if p.startswith("Điểm thuộc $"):
        r, x = [ps(v) for v in toan(p) if re.fullmatch(r"\d+", v)]
        return x + q == r
    if "tại hai điểm cách nhau" in p and p.startswith("Đường thẳng $x"):
        x = so1(p)
        return ps(cuoi_m(p)) ** 2 == 4 * h * x
    if p.startswith("Đường thẳng $x"):
        return so1(p) ** 2 < A
    if p.startswith("Đường thẳng đi qua một tiêu điểm"):
        return ps(cuoi_m(p)) == Fr(2 * B, a)
    if p.startswith("Tiêu điểm của parabol"):
        return Fr(ds_conic(p)[0][1], 4) == a
    if "nối hai đỉnh" in p:
        return tron(cuoi_m(p)) == (0, 0, A)


def moi_f(de, p):
    I = ten_diem(de)["I"]
    R = so1(re.search(r"phủ sóng \$(\d+)\$ km", de).group(1))
    l = T.cac_dt(de)[0]
    d = can(kc(l, I))
    n = can(R * R - d * d)
    if "có đường kính" in p:
        return so1(p) == 2 * R
    if "nằm trên con đường" in p:
        return ("không" in p) == (d > 0)
    if "vectơ chỉ phương" in p:
        v = diem(p)[0]
        return l[0] * v[0] + l[1] * v[1] == 0
    if "vuông góc với con đường có phương trình" in p:
        return cung(duong(p), vuong(l, I))
    if "cách gốc toạ độ" in p:
        return can_so(toan(p)[-1]) == kc2(I, O)
    if p.startswith("Vị trí $W"):
        return (kc2(diem(p)[0], I) < R * R) == ("nằm trong" in p)
    if p.startswith("Trên con đường"):
        return so1(p) == d
    if "ba đỉnh của một tam giác" in p:
        return so1(p) == d * n
    if p.startswith("Một con đường thẳng khác"):
        return so1(p) >= R
    if p.startswith("Nếu bán kính phủ sóng tăng gấp đôi"):
        ti_le = (4 * R * R - d * d) / Fr(n * n)
        return ti_le > 4 if "hơn gấp đôi" in p else ti_le == 4
    if p.startswith("Để đoạn đường"):
        return can_so(toan(p)[0]) == d * d + 4 * n * n
    if p.startswith("Nếu dời trạm"):
        return d + so1(p) == R

@pytest.mark.parametrize("ten,kiem", [("A", tf_a), ("B", tf_b), ("C", tf_c), ("D", tf_d), ("E", tf_e), ("F", tf_f)])
def test_dung_sai(ten, kiem):
    dem = collections.defaultdict(set)
    for s in range(max(T.LAN * 5, 500)):
        random.seed(s)
        t = getattr(T.C7, "L10_C7_TF_%s_01" % ten)(1)
        de, ds, _, giai = T.tach(t)
        assert len(ds) == 4 and any(d for d, _ in ds)
        ket = re.findall(r"\\itemch (Đúng|Sai)\.", giai)
        assert ket == ["Đúng" if d else "Sai" for d, _ in ds]
        for i, (d, p) in enumerate(ds):
            moi = globals()["moi_" + ten.lower()](de, p)
            assert (kiem(de, p) if moi is None else moi) == d, (de, p, d)
            dem[i, d].add(re.sub(r"\$[^$]*\$", "#", p))
    for i in range(4):
        for d in (True, False):
            assert len(dem[i, d]) >= 5, (ten, i, d, len(dem[i, d]), dem[i, d])


# 30/12/2026: đề có thêm macro ẩn mã lỗi (gan_ma.py); test này đọc nguyên văn đề nên tắt mã, mã kiểm ở test_ma_loi_l10_gan_ma.py
import gan_ma as _gan_ma  # noqa: E402
import pytest as _pytest  # noqa: E402


@_pytest.fixture(autouse=True)
def _tat_ma():
    _gan_ma.BAT = False
    yield
    _gan_ma.BAT = True
