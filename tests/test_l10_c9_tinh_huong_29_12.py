# -*- coding: utf-8 -*-
"""L10_C9 thêm tình huống (29/12/2026). Đọc ĐỀ rồi tự liệt kê không gian mẫu để tính lại, không dùng công thức của hàm
sinh câu; câu nhận biết thì xét đúng, sai của cả bốn phương án. Chạy nhiều hơn: CHV_LAN=1000 pytest ..."""
import importlib.util
import os
import random
import re
import sys
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, permutations, product
from math import comb, perm
from pathlib import Path

import pytest

GOC = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(GOC / "data" / "python_bank"))
LAN = int(os.environ.get("CHV_LAN", 250))
sp = importlib.util.spec_from_file_location("c9th", GOC / "data/python_bank/toan10/L10_C9.py")
M = importlib.util.module_from_spec(sp)
sp.loader.exec_module(M)
# Test này chỉ xét nội dung toán: tắt macro ẩn mã lỗi (mã lỗi kiểm ở test_ma_loi_l10_c8_c9.py)
M.loi, M.y_dung, M.y_sai = (lambda k, x: x), (lambda d, x: x), (lambda d, k, x: x)
XX2 = list(product(range(1, 7), repeat=2))


def ts(om, f):
    om = list(om)
    return F(sum(1 for o in om if f(o)), len(om))


@lru_cache(None)
def chon(nhom, r, kieu, m=0):
    """Chọn cùng lúc r phần tử từ các nhóm có số phần tử trong `nhom`; liệt kê từng cách chọn."""
    d = [i for i, k in enumerate(nhom) for _ in range(k)]
    f = {"cung": lambda t: len(set(t)) == 1, "khac": lambda t: len(set(t)) == len(nhom), "it1": lambda t: 1 in t,
         "0": lambda t: set(t) == {0}, "it_m": lambda t: t.count(0) >= m, "du": lambda t: len(set(t)) == len(nhom)}[kieu]
    return ts(combinations(d, r), f)


@lru_cache(None)
def lap(k, n, kieu, *a):
    """n lần lặp, mỗi lần k kết quả 1..k như nhau."""
    if kieu == "it1":
        f = lambda t: a[0] in t
    elif kieu == "dung":
        f = lambda t: sum(x <= a[0] for x in t) == a[1]
    elif kieu == "hai":
        f = lambda t: t.count(1) == 1 and t.count(2) == 1
    else:
        f = lambda t: len(set(t)) < len(t)
    if k ** n <= 300000:
        return ts(product(range(1, k + 1), repeat=n), f)
    # quy hoạch động theo số lần mặt 1, mặt 2 đã xuất hiện (tối đa 2)
    tt = {(0, 0): 1}
    for _ in range(n):
        moi = {}
        for (u, v), c in tt.items():
            for x, y, w in ((1, 0, 1), (0, 1, 1), (0, 0, k - 2)):
                key = (min(u + x, 2), min(v + y, 2))
                moi[key] = moi.get(key, 0) + c * w
        tt = moi
    if kieu == "hai":
        return F(tt[(1, 1)], k ** n)
    return F(sum(c for (u, _), c in tt.items() if u), k ** n)


@lru_cache(None)
def lap_so(ds, k, kieu, *a):
    if kieu == "khac_nhau":
        so = list(product(ds, repeat=k))
        tot = sum(len(set(t)) == k for t in so)
    else:
        so = list(permutations(ds, k))
        f = {"le": lambda t: t[-1] % 2, "co": lambda t: a[0] in t, "co2": lambda t: a[0] in t and a[1] in t,
             "dau_cuoi": lambda t: t[0] % 2 == 0 and t[-1] % 2 == 0, "co_chan": lambda t: any(x % 2 == 0 for x in t)}[kieu]
        tot = sum(bool(f(t)) for t in so)
    return len(so), tot


def nhieu_so(ds, k, r, kieu):
    n, t = lap_so(ds, k, kieu)
    p = F(1)
    for i in range(r):                                             # chọn lần lượt r số không trả lại
        p *= F(t - i, n - i)
    return p


def diem(s, de):
    a, d, c = -int(re.search(r"A\(-(\d)", de)[1]), int(re.search(r"B\(-\d;(\d)", de)[1]), int(re.search(r"C\((\d)", de)[1])
    f = {"đều chia hết": lambda p: p[0] % 2 == 0 and p[1] % 2 == 0, "là số chẵn": lambda p: (p[0] + p[1]) % 2 == 0,
         "trên một cạnh": lambda p: p[0] in (a, c) or p[1] in (0, d), "trái dấu": lambda p: p[0] * p[1] < 0}
    k = next(g for m, g in f.items() if m in de)
    return ts(product(range(a, c + 1), range(d + 1)), k)


LUAT = [
    (r"xúc xắc cân đối và đồng chất.*Tổng số chấm xuất hiện trên hai con xúc xắc bằng", lambda s, d: ts(XX2, lambda o: sum(o) == s[-1])),
    (r"hai con xúc xắc bằng nhau''", lambda s, d: ts(XX2, lambda o: o[0] == o[1])),
    (r"hơn kém nhau", lambda s, d: ts(XX2, lambda o: abs(o[0] - o[1]) == s[-1])),
    (r"tấm thẻ cùng loại", lambda s, d: ts(range(1, s[0] + 1), lambda x: x % s[-1] == 0)),
    (r"^Chọn ngẫu nhiên một số tự nhiên có hai chữ số.*giống nhau", lambda s, d: ts(range(10, 100), lambda x: x % 11 == 0)),
    (r"^Chọn ngẫu nhiên một số tự nhiên có hai chữ số.*chia hết", lambda s, d: ts(range(10, 100), lambda x: x % s[-1] == 0)),
    (r"viên bi chỉ có toàn", lambda s, d: chon((s[1], s[2]), s[0], "khac")),
    (r"viên bi có cả", lambda s, d: chon((s[1], s[2]), s[0], "cung")),
    (r"^Đề cương", lambda s, d: chon((s[1], s[0] - s[1]), 2, "0")),
    (r"^Chọn ngẫu nhiên \$2\$ học sinh từ|^Một hộp bút|^Trong tủ",
     lambda s, d: chon((s[1], s[2]) if d.startswith("Chọn") else (s[0], s[1]), 2, "cung" if "cùng giới" in d or "cùng màu" in d or "cùng môn" in d else "khac")),
    (r"^Gieo một con xúc xắc cân đối liên tiếp.*ít nhất một lần", lambda s, d: lap(6, s[0], "it1", 1)),
    (r"đồng xu cân đối.*ít nhất một", lambda s, d: lap(2, s[0], "it1", 1)),
    (r"^Một tổ có|^Một hộp có.*sản phẩm|^Một túi có", lambda s, d: chon((s[0], s[1]), s[2], "it1")),
    (r"^Chọn ngẫu nhiên một số nguyên dương không", lambda s, d: ts(range(1, s[0] + 1), lambda x: x % s[1] != 0)),
    (r"hai con xúc xắc khác nhau", lambda s, d: ts(XX2, lambda o: o[0] != o[1])),
    (r"không nhỏ hơn", lambda s, d: ts(XX2, lambda o: sum(o) >= s[-1])),
    (r"Tất cả các mặt xuất hiện", lambda s, d: lap(2, s[0], "dung", 1, s[0])),
    (r"mặt ngửa xuất hiện đúng", lambda s, d: lap(2, s[0], "dung", 1, s[1])),
    (r"tổng số chấm trong hai lần", lambda s, d: ts(XX2, lambda o: sum(o) == s[-1])),
    (r"trả lại hộp", lambda s, d: lap(s[0] + s[1], 2, "dung", s[0], 2 if "đều lấy được bi đỏ" in d else 1)),
    (r"^Một đĩa tròn", lambda s, d: lap(s[0], 2, "dung", s[1], 1)),
    (r"^Một bạn chọn ngẫu nhiên phương án", lambda s, d: lap(4, s[0], "dung", 1, 0 if "sai tất cả" in d else s[-1])),
    (r"xuất hiện đúng một lần và mặt", lambda s, d: lap(6, s[0], "hai")),
    (r"tích của", lambda s, d: nhieu_so(tuple(s[:-3]), s[-3], s[-2], "le")),
    (r"số nào trong", lambda s, d: nhieu_so(tuple(s[:-3]), s[-3], s[-2], "khac_nhau")),
    (r"ngồi cạnh nhau", lambda s, d: ts(permutations(range(s[0]), 2), lambda o: abs(o[0] - o[1]) == 1)),
    (r"đúng một người ngồi giữa", lambda s, d: ts(permutations(range(s[0]), 2), lambda o: abs(o[0] - o[1]) == 2)),
    (r"^Bộ đề vấn đáp", lambda s, d: chon((s[1], s[0] - s[1]), s[2], "it_m", s[3])),
    (r"tập bơi", lambda s, d: lap(7, s[0], "trung")), (r"thang máy", lambda s, d: lap(5, s[1], "trung")), (r"quầy thanh toán", lambda s, d: lap(6, s[0], "trung")),
    (r"đủ cả ba khối", lambda s, d: chon((s[0], s[1], s[2]), 3, "du")),
    (r"^Chia ngẫu nhiên", lambda s, d: ts(combinations(range(s[0]), s[1]), lambda o: (0 in o) == (1 in o))),
    (r"có mặt chữ số", lambda s, d: F(*lap_so(tuple(s[:-2]), s[-2], "co", s[-1])[::-1])),
    (r"có mặt cả hai chữ số", lambda s, d: F(*lap_so(tuple(s[:-3]), s[-3], "co2", s[-2], s[-1])[::-1])),
    (r"chữ số cuối cùng đều", lambda s, d: F(*lap_so(tuple(s[:-1]), s[-1], "dau_cuoi")[::-1])),
    (r"ít nhất một chữ số chẵn", lambda s, d: F(*lap_so(tuple(s[:-1]), s[-1], "co_chan")[::-1])),
    (r"^Trong mặt phẳng toạ độ", diem),
]


def tach(t):
    return re.sub(r"\s+", " ", re.split(r"\\choice|\\shortans", t)[0].split("\n", 1)[1]).strip()


def so_ps(x):
    x = x.strip("$ ").replace(",", ".")
    m = re.fullmatch(r"\\dfrac\{(\d+)\}\{(\d+)\}", x)
    return F(int(m[1]), int(m[2])) if m else F(x)


def lam_tron(p):
    return F(int(p * 100 + F(1, 2)), 100)


def phuong_an(t):
    ds = [re.sub(r"^\\choice", "", x)[1:-1] for x in t.split("\\loigiai")[0].split("\n") if re.match(r"^(?:\\choice)?\{.*\}$", x)]
    return [(x.replace(r"\True ", ""), x.startswith(r"\True ")) for x in ds]


SO_KIEU = {"B27_TH151": 9, "B27_TH152": 7, "B27_TH154": 7, "B27_VD155_MC_A": 6, "B27_VD155_MC_B": 5, "B27_VD155_SA_A": 4}


@pytest.mark.parametrize("ten", ["B27_TH151_MC_A", "B27_TH151_SA_A", "B27_TH152_MC_A", "B27_TH152_SA_A", "B27_TH154_MC_A", "B27_TH154_SA_A",
                                 "B27_VD155_MC_A", "B27_VD155_MC_B", "B27_VD155_SA_A"])
def test_xac_suat(ten):
    f, dung_luat = getattr(M, "L10_C9_%s_01" % ten), set()
    for hat in range(LAN):
        random.seed(hat)
        t = f(1)
        de = tach(t)
        s = [int(x) for x in re.findall(r"\$(\d+)\$", de)]
        luat = [(i, g) for i, (m, g) in enumerate(LUAT) if re.search(m, de)]
        assert luat, de
        dung_luat.add((luat[0][0], de.rsplit("Tính xác suất", 1)[-1][:22] if "Oxy" in de else de[:9]))
        p = luat[0][1](s, de)
        assert 0 < p < 1
        tron = "làm tròn" in de
        if "_MC_" in ten:
            pa = [(so_ps(x), d) for x, d in phuong_an(t)]
            assert len(pa) == 4 and len({x for x, _ in pa}) == 4 and all(0 < x < 1 for x, _ in pa), t
            assert [x for x, d in pa if d] == [lam_tron(p) if tron else p], (hat, p, t)
        else:
            kq = re.search(r"\\shortans\{ ?\$([\d,]+)\$\}", t)[1]
            assert len(kq) <= 4 and "thập phân" in de
            assert so_ps(kq) == (lam_tron(p) if tron else p), (hat, p, t)
            assert tron == ((p * 100).denominator != 1)
    assert len(dung_luat) >= next(v for k, v in SO_KIEU.items() if ten.startswith(k)), dung_luat


# ----- các câu nhận biết: diễn giải lại từng phát biểu -----
def nghia(pb):
    """Phát biểu -> hàm đúng/sai trên một kết quả của phép thử (None nếu không diễn giải được)."""
    s = [int(x) for x in re.findall(r"\$(\d+)\$", pb)]
    k = s[0] if s else None
    gia = None
    if pb.startswith("Tổng số chấm"):
        gia = sum
    elif pb.startswith("Tích số chấm"):
        gia = lambda o: o[0] * o[1]
    elif re.match(r"Số (?:chấm xuất hiện|ghi trên thẻ|được chọn) ", pb):
        gia = lambda o: o
    if gia:
        nt = lambda v: v > 1 and all(v % i for i in range(2, v))
        for m, g in [("không vượt quá", lambda v: v <= k), ("không nhỏ hơn", lambda v: v >= k), ("nhỏ hơn hoặc bằng", lambda v: v <= k),
                     ("lớn hơn hoặc bằng", lambda v: v >= k), ("nhỏ hơn", lambda v: v < k), ("lớn hơn", lambda v: v > k),
                     ("không chia hết cho", lambda v: v % k != 0), ("chia hết cho", lambda v: v % k == 0), ("ước của", lambda v: k % v == 0), ("khác", lambda v: v != k),
                     ("nguyên dương", lambda v: v > 0), ("nguyên tố", nt), ("chẵn", lambda v: v % 2 == 0), ("số lẻ", lambda v: v % 2 == 1),
                     ("hai chữ số giống nhau", lambda v: v % 11 == 0), ("số chính phương", lambda v: round(v ** 0.5) ** 2 == v), ("bằng", lambda v: v == k)]:
            if m in pb:
                if "số tự nhiên khác $0$" in pb:
                    return lambda o: gia(o) > 0
                return lambda o: g(gia(o))
    bang = {
        "Hai con xúc xắc có số chấm bằng nhau": lambda o: o[0] == o[1], "Chữ số hàng chục của số được chọn khác $0$": lambda o: o >= 10,
        "Lấy được một viên bi vàng": lambda o: "v" in o, "Hai viên bi lấy ra đều màu trắng": lambda o: set(o) == {"t"},
        "Lấy được ba viên bi xanh": lambda o: o.count("x") == 3, "Lấy được ít nhất một viên bi xanh hoặc bi đỏ": lambda o: "x" in o or "d" in o,
        "Không lấy được viên bi vàng nào": lambda o: "v" not in o, "Lấy được không quá hai viên bi đỏ": lambda o: o.count("d") <= 2,
        "Hai viên bi lấy ra cùng màu": lambda o: o[0] == o[1], "Hai viên bi lấy ra khác màu": lambda o: o[0] != o[1],
        "Lấy được ít nhất một viên bi đỏ": lambda o: "d" in o, "Hai viên bi lấy ra đều màu xanh": lambda o: o == ("x", "x"),
        "Hai viên bi lấy ra đều màu đỏ": lambda o: o == ("d", "d"), "Có ít nhất một viên bi đỏ được lấy ra": lambda o: "d" in o,
        "Có ít nhất một viên bi xanh được lấy ra": lambda o: "x" in o, "Có đúng một viên bi đỏ được lấy ra": lambda o: o.count("d") == 1,
        "Mặt ngửa xuất hiện đúng bốn lần": lambda o: o.count("N") == 4, "Không xuất hiện cả mặt sấp và mặt ngửa": lambda o: "N" not in o and "S" not in o,
        "Mặt ngửa xuất hiện không quá ba lần": lambda o: o.count("N") <= 3, "Có ít nhất hai lần tung cho kết quả giống nhau": lambda o: len(set(o)) < 3,
        "Cả ba lần đều xuất hiện mặt sấp": lambda o: "N" not in o, "Cả ba lần đều xuất hiện mặt ngửa": lambda o: "S" not in o,
        "Mặt ngửa xuất hiện đúng một lần": lambda o: o.count("N") == 1, "Có đúng một lần xuất hiện mặt ngửa": lambda o: o.count("N") == 1,
        "Mặt ngửa xuất hiện đúng hai lần": lambda o: o.count("N") == 2, "Lần tung đầu tiên xuất hiện mặt ngửa": lambda o: o[0] == "N",
        "Có ít nhất một lần xuất hiện mặt sấp": lambda o: "S" in o, "Có ít nhất một lần xuất hiện mặt ngửa": lambda o: "N" in o,
        "Kết quả hai lần tung giống nhau": lambda o: o[0] == o[1], "Kết quả hai lần tung khác nhau": lambda o: o[0] != o[1],
        "Lần tung thứ nhất xuất hiện mặt sấp": lambda o: o[0] == "S", "Lần tung thứ hai xuất hiện mặt sấp": lambda o: o[1] == "S",
        "Cả ba lần xuất hiện cùng một mặt": lambda o: len(set(o)) == 1, "Hai lần tung đầu tiên đều xuất hiện mặt sấp": lambda o: o[0] == o[1] == "S",
        "Lần tung đầu tiên và lần tung cuối cùng xuất hiện hai mặt khác nhau": lambda o: o[0] != o[-1],
        "Cả ba học sinh được chọn đều là nam": lambda o: "g" not in o, "Cả ba học sinh được chọn đều là nữ": lambda o: "b" not in o,
        "Có ít nhất một học sinh nữ được chọn": lambda o: "g" in o, "Có đúng một học sinh nữ được chọn": lambda o: o.count("g") == 1,
        "Có ít nhất một học sinh nam được chọn": lambda o: "b" in o, "Có nhiều nhất một học sinh nữ được chọn": lambda o: o.count("g") <= 1,
        "Có ít nhất hai học sinh nữ được chọn": lambda o: o.count("g") >= 2, "Có đúng hai học sinh nữ được chọn": lambda o: o.count("g") == 2,
        "Có ít nhất một con xúc xắc xuất hiện mặt có số chấm chẵn": lambda o: any(v % 2 == 0 for v in o),
        "Cả hai con xúc xắc đều xuất hiện mặt có số chấm chẵn": lambda o: all(v % 2 == 0 for v in o),
        "Cả hai con xúc xắc đều xuất hiện mặt có số chấm lẻ": lambda o: all(v % 2 for v in o),
        "Có ít nhất một con xúc xắc xuất hiện mặt có số chấm lẻ": lambda o: any(v % 2 for v in o),
    }
    if pb in bang:
        return bang[pb]
    ten = re.findall(r"\$([A-Z])\$", pb)
    if "không được chọn" in pb:
        return lambda o: ten[0] not in o
    if pb.startswith("Bạn"):
        return lambda o: ten[0] in o
    if "đúng một trong hai bạn" in pb:
        return lambda o: (ten[0] in o) + (ten[1] in o) == 1
    if "ít nhất một trong hai bạn" in pb:
        return lambda o: ten[0] in o or ten[1] in o
    raise AssertionError("chưa diễn giải: " + pb)


def om_cua(de):
    s = [int(x) for x in re.findall(r"\$(\d+)\$", de)]
    if "hai con xúc xắc" in de:
        return XX2
    if "con xúc xắc" in de:
        return range(1, 7)
    if "tấm thẻ" in de:
        return range(1, s[0] + 1)
    if "viên bi" in de:
        return list(combinations("x" * s[0] + "d" * s[1], 2))
    if "ba lần" in de:
        return ["".join(t) for t in product("SN", repeat=3)]
    if "hai lần" in de:
        return ["".join(t) for t in product("SN", repeat=2)]
    if "hai chữ số" in de:
        return range(10, 100)
    if "ba học sinh" in de:
        return list(combinations("bbbbgggg", 3))
    if "bốn bạn" in de:
        return ["".join(t) for t in combinations(re.findall(r"\$([A-Z])\$", de.split("để đi")[0]), 2)]
    raise AssertionError(de)


@pytest.mark.parametrize("ma,luon", [("145", False), ("146", True)])
def test_bien_co_khong_the_chac_chan(ma, luon):
    f, khac = getattr(M, "L10_C9_B26_NB%s_MC_A_01" % ma), set()
    for hat in range(LAN * 2):
        random.seed(hat)
        t = f(1)
        de = tach(t)
        om = list(om_cua(de))
        khac.add(re.sub(r"\d+", "#", de))
        pa = phuong_an(t)
        assert len({x for x, _ in pa}) == 4
        for x, d in pa:
            g = nghia(x.strip("`'"))
            tat = [bool(g(o)) for o in om]
            assert d == (all(tat) if luon else not any(tat)), (de, x)
    assert len(khac) == 6


def test_bien_co_doi():
    random.seed(1)
    ds = re.split(r"(?=\\begin\{ex\})", M.L10_C9_B26_NB147_MC_A_01(12))[1:]
    assert len({tach(t) for t in ds}) == 12
    for t in ds:
        de = tach(t)
        A = nghia(re.search(r"``(.*?)''", de)[1])
        for x, d in phuong_an(t):
            g = nghia(x.strip("`'"))
            assert d == all(bool(g(o)) != bool(A(o)) for o in om_cua(de)), (de, x)


def tap(x):
    return [v.strip() for v in re.search(r"\\\{(.*?)\\\}", x)[1].split(";")]


def test_mo_ta_bien_co():
    khac = set()
    for hat in range(LAN):
        random.seed(hat)
        t = M.L10_C9_B26_TH150_MC_A_01(1)
        de = tach(t)
        om = [str(o) for o in om_cua(de)]
        assert tap(de) == om
        g = nghia(re.search(r"``(.*?)''", de)[1])
        dung = [str(o) for o in om_cua(de) if g(o)]
        pa = phuong_an(t)
        assert len(pa) == 4 and [tap(x) == dung for x, _ in pa] == [d for _, d in pa], t
        khac.add(re.sub(r"\d+", "#", de)[:34])
        t = M.L10_C9_B26_TH150_SA_A_01(1)
        de = tach(t)
        pb = re.search(r"``(.*?)''", de)[1]
        s = [int(x) for x in re.findall(r"\$(\d+)\$", pb)]
        if "trên hai con xúc xắc" in pb or "con xúc xắc thứ nhất" in pb:
            f = (lambda o: o[0] == 2 * o[1]) if "gấp đôi" in pb else (lambda o: abs(o[0] - o[1]) == s[0]) if "hơn kém" in pb else \
                (lambda o: o[0] * o[1] == s[0]) if "Tích" in pb else (lambda o: sum(o) % s[0] == 0) if "chia hết" in pb else \
                (lambda o: sum(o) <= s[0]) if "không vượt" in pb else (lambda o: sum(o) == s[0])
        else:
            f = nghia(pb)
        assert int(re.search(r"\\shortans\{ ?\$(\d+)\$", t)[1]) == sum(1 for o in om_cua(de) if f(o)), t
        t = M.L10_C9_B26_NB144_MC_A_01(1)
        de = tach(t)
        if "Tập hợp" in de or "tập hợp" in de:
            E = [int(x) for x in tap(de)]
            for x, d in phuong_an(t):
                g = nghia(x.strip("`'"))
                assert d == ([v for v in range(1, 7) if g(v)] == E), t
        else:
            assert [x for x, d in phuong_an(t) if d] == [r"$A \cap B = \varnothing$"]
    assert len(khac) == 5


def test_khong_gian_mau():
    khac = set()
    for hat in range(LAN):
        random.seed(hat)
        t = M.L10_C9_B26_NB143_SA_A_01(1)
        de, s = tach(t), [int(x) for x in re.findall(r"\$(\d+)\$", tach(t))]
        khac.add(re.sub(r"\d+", "#", de))
        kq = int(re.search(r"\\shortans\{ ?\$(\d+)\$", t)[1])
        if "đồng xu và gieo" in de:
            d = 12
        elif "đồng xu" in de:
            d = len(list(product("SN", repeat=s[0])))
        elif "xúc xắc" in de:
            d = len(list(product(range(6), repeat=s[0])))
        elif "đĩa" in de:
            d = s[0] ** 2
        elif "đôi nhảy" in de:
            d = s[0] * s[1]
        elif "chữ số" in de:
            d = len(range(10 ** (s[0] - 1), 10 ** s[0]))
        elif "hai học sinh" in de:
            d = len(list(combinations(range(s[0]), 2)))
        else:
            d = s[0]
        assert kq == d, t
        t = M.L10_C9_B26_NB143_MC_A_01(1)
        de, pa = tach(t), phuong_an(t)
        assert len({x for x, _ in pa}) == 4
        dung = next(x for x, k in pa if k)
        if "tấm thẻ" in de:
            assert dung == "$%s$" % re.search(r"\$(\d+)\$", de)[1]
        elif "tuần" in de:
            assert dung == "$7$"
        else:
            d = tap(dung)
            if "nhỏ hơn" in de:
                assert [int(x) for x in d] == list(range(2, int(re.search(r"\$(\d+)\$", de)[1]), 2))
            elif "ba bạn" in de:
                assert sorted("".join(sorted(x)) for x in d) == sorted("".join(sorted(x)) for x in combinations(re.findall(r"\$([A-Z])\$", de), 2))
            elif "xúc xắc" in de:
                assert d == [str(i) for i in range(1, 7)]
            elif "trận" in de:
                assert d == ["T", "H", "B"]
            else:
                assert d == (["SS", "SN", "NS", "NN"] if "hai lần" in de else ["S", "N"])
    assert len(khac) == 8


def test_dinh_nghia_tinh_chat():
    for hat in range(LAN):
        random.seed(hat)
        t = M.L10_C9_B26_NB149_MC_A_01(1)
        de, pa = tach(t), phuong_an(t)
        s = [int(x) for x in re.findall(r"\$(\d+)\$|= (\d+)\$", de) for x in x if x]
        if len(s) == 2:
            gt = [(F(*map(int, re.search(r"\\dfrac\{(\d+)\}\{(\d+)\}", x).groups())), d) for x, d in pa]
            assert len({g for g, _ in gt}) == 4 and [g == F(s[1], s[0]) for g, _ in gt] == [d for _, d in gt], t
        t = M.L10_C9_B27_NB153_MC_A_01(1)
        sai = r"\textbf{sai}" in tach(t)
        XAU = ("có thể", "= P\\left(E\\right) - 1", "= -P", "mọi biến cố đều")
        for x, d in phuong_an(t):
            hong = any(z in x for z in XAU) or x in (r"$P\left(\Omega\right) = 0$", r"$P\left(\varnothing\right) = 1$")
            assert d == (hong == sai), t
        t = M.L10_C9_B26_NB142_MC_A_01(1)
        nguoc = "không phải" in tach(t)
        for x, d in phuong_an(t):
            chac = x.startswith(("Đun", "Tính", "Đếm", "Thả", "Cộng", "Lấy một viên bi từ hộp chỉ", "Vẽ", "Tìm"))
            assert d == (chac == nguoc), t


def test_tu_luan():
    khac = set()
    for hat in range(LAN):
        random.seed(hat)
        t = M.L10_C9_B27_VD155_TL_A_01(1)
        dau = t.split("\\begin{listEX}")[0]
        s = [int(x) for x in re.findall(r"\$(\d+)\$", dau)]
        y = [(a, so_ps(b)) for a, b in re.findall(r"\\item (.*?) \\SA\[4\]\{\$(.*)\$\}$", t, re.M)]
        assert len(y) == 2
        khac.add(re.sub(r"\d+", "", dau))
        m = [int(x) for x in re.findall(r"\$(\d+)\$", y[0][0])]
        if "xúc xắc" in dau:
            om, e, f = XX2, (lambda o: sum(o) == m[0]), (lambda o: int(re.search(r"\$(\d+)\$ chấm", y[1][0])[1]) in o)
        elif "tấm thẻ" in dau:
            om, e, f = list(combinations(range(1, s[0] + 1), 2)), (lambda o: o[0] % 2 == o[1] % 2 == 0), (lambda o: sum(o) % 2 == 1)
        elif "hàng ngang" in dau:
            om, e, f = list(permutations(range(s[0]))), (lambda o: o[0] == 0), (lambda o: abs(o.index(0) - o.index(1)) == 1)
            if s[0] == 8 and hat > 40:
                continue
        else:
            om, e, f = list(combinations("a" * s[0] + "b" * s[1], 3)), (lambda o: o.count("a") == 2), (lambda o: "b" in o)
        assert y[0][1] == (len(om) if "không gian mẫu" in y[0][0] else ts(om, e)) and y[1][1] == ts(om, f), t
        assert ("n\\left(E\\right)" in t) == ("$E$" in y[0][0]), t
    assert len(khac) == 5


@pytest.mark.parametrize("ten", sorted(t for t in dir(M) if re.fullmatch(r"L10_C9_\w+_01", t)))
def test_nhieu_ma_de(ten):
    """Ra 12 mã đề một lần không treo, đủ câu."""
    random.seed(3)
    assert getattr(M, ten)(12).count(r"\begin{ex}") == 12


def test_dung_sai_phat_bieu_moi():
    """Phát biểu "Xác suất để ... bằng" thêm ngày 29/12/2026 trong năm câu Đúng/Sai, và số phát biểu mỗi ý."""
    dem = {}
    for ten in "ABCDE":
        for hat in range(max(40, LAN // 4)):
            ra, goc = [], M.TF_baitoan_du
            M.TF_baitoan_du = lambda de, ds, *a: ra.append((de, ds)) or goc(de, ds, *a)
            try:
                random.seed(hat)
                getattr(M, "L10_C9_TF_%s_01" % ten)(1)
            finally:
                M.TF_baitoan_du = goc
            de, ds = ra[0]
            s = [int(x) for x in re.findall(r"\$(\d+)\$", de)]
            if ten == "A":
                om = XX2
                bc = {"tích số chấm chia hết cho $5$": lambda o: o[0] * o[1] % 5 == 0, "hơn kém nhau $1$ đơn vị": lambda o: abs(o[0] - o[1]) == 1,
                      "tổng số chấm chia hết cho $3$": lambda o: sum(o) % 3 == 0, "tích số chấm là một số lẻ": lambda o: o[0] * o[1] % 2 == 1}
            elif ten == "B":
                om = list(product("01", repeat=int(re.search(r"nhị phân \$(\d+)\$ bit", de)[1])))
                bc = {"ba chữ số đầu tiên": lambda o: len(set(o[:3])) == 1, "dãy có ít nhất hai chữ số $1$": lambda o: o.count("1") >= 2,
                      "hai chữ số $1$ này không đứng": lambda o: o.count("1") == 2 and "11" not in "".join(o), "$x_1 = x_": lambda o: o[0] == o[-1],
                      "dãy có ít nhất một chữ số $1$": lambda o: "1" in o, "đọc dãy": lambda o: o == o[::-1]}
            elif ten in "CD":
                om = list(product([True] * s[1] + [False] * s[2], repeat=3 if ten == "C" else 2))
                bc = {"có ít nhất một lần được cộng điểm": any, "lần quay đầu tiên được cộng điểm và": lambda o: o[0] and not o[1], "đều được cộng điểm": all,
                      "đều cùng một loại": lambda o: len(set(o)) == 1, "đều bị trừ điểm": lambda o: not any(o), "đúng một lần bị trừ": lambda o: o.count(False) == 1}
            else:
                om = list(combinations("a" * s[0] + "b" * s[1] + "c" * s[2], 2))
                bc = {"có đúng một mảnh giấy quỳ hoá đỏ": lambda o: o.count("a") == 1, "hoá đỏ và một mảnh không đổi màu": lambda o: set(o) == {"a", "c"},
                      "màu khác nhau": lambda o: o[0] != o[1], "đều hoá xanh": lambda o: o == ("b", "b")}
            for y in ds:
                d = sum(r"\True" in p for p, _ in y)
                assert d >= 4 and len(y) - d >= 4
                for p, _ in y:
                    if "Xác suất để" not in p:
                        continue
                    for m, f in bc.items():
                        if m in p.rsplit("bằng", 1)[0]:
                            gt = so_ps(p.rsplit("$", 2)[1])
                            assert (gt == ts(om, f)) == (r"\True" in p), (ten, de, p, ts(om, f))
                            dem[ten, m] = 1
                            break
    assert len(dem) >= 23, dem
