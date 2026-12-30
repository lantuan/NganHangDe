# -*- coding: utf-8 -*-
"""L10_C8 thêm tình huống (29/12/2026). Đọc ĐỀ rồi tự đếm lại (phần lớn bằng liệt kê), không dùng công thức của hàm sinh
câu: đáp số phải đúng, bốn phương án khác nhau, trả lời ngắn tối đa 4 kí tự, câu Đúng/Sai xét MỌI phát biểu.
Chạy nhiều hơn: CHV_LAN=1000 pytest ..."""
import importlib.util
import os
import random
import re
import sys
from functools import lru_cache
from itertools import combinations, permutations, product
from math import comb, factorial, perm
from pathlib import Path

import pytest

GOC = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(GOC / "data" / "python_bank"))
LAN = int(os.environ.get("CHV_LAN", 250))
sp = importlib.util.spec_from_file_location("c8th", GOC / "data/python_bank/toan10/L10_C8.py")
M = importlib.util.module_from_spec(sp)
sp.loader.exec_module(M)
# Test này chỉ xét nội dung toán: tắt macro ẩn mã lỗi (mã lỗi kiểm ở test_ma_loi_l10_c8_c9.py)
M.loi, M.y_dung, M.y_sai = (lambda k, x: x), (lambda d, x: x), (lambda d, k, x: x)


@lru_cache(None)
def day(k, d, kieu=""):
    """Số dãy d phần tử lấy từ k phần tử; kieu 'ke': hai phần tử kề nhau khác nhau. Đếm bằng liệt kê."""
    return sum(1 for t in product(range(k), repeat=d) if kieu != "ke" or all(x != y for x, y in zip(t, t[1:])))


@lru_cache(None)
def nhom(a, b, s, i=None, it=False, hai=False):
    """Chọn s phần tử từ a loại một, b loại hai, liệt kê từng nhóm."""
    n = 0
    for t in combinations(range(a + b), s):
        m = sum(x < a for x in t)
        n += (i is None or m == i) and (not it or m < s) and (not hai or 0 < m < s)
    return n


@lru_cache(None)
def so_tn(d, kieu):
    dk = {"": lambda s: True, "chan": lambda s: int(s) % 2 == 0, "le": lambda s: int(s) % 2 == 1, "chia5": lambda s: int(s) % 5 == 0,
          "toan_le": lambda s: all(int(c) % 2 for c in s), "toan_chan": lambda s: not any(int(c) % 2 for c in s),
          "khong0": lambda s: "0" not in s, "doi_xung": lambda s: s == s[::-1], "giong": lambda s: len(set(s)) < len(s),
          "ke_khac": lambda s: all(x != y for x, y in zip(s, s[1:]))}[kieu]
    return sum(1 for x in range(10 ** (d - 1), 10 ** d) if dk(str(x)))


def tap_so(ds, k, dk):
    n = 0
    for t in product(ds, repeat=k):
        n += t[0] != 0 and dk(t)
    return n


def lat(k, f):
    return sum(1 for t in product("SN", repeat=k) if f(t))


def dung_som(n):
    kq = set()
    for t in product("SN", repeat=n):
        i = t.index("N") + 1 if "N" in t else n
        kq.add(t[:i])
    return len(kq)


def tam_giac(nhom_thang, them=0):
    """Số bộ ba điểm không cùng thuộc một nhóm thẳng hàng."""
    d = [i for i, m in enumerate(nhom_thang) for _ in range(m)] + ["r%d" % i for i in range(them)]
    return sum(1 for t in combinations(d, 3) if len(set(t)) > 1)


def da_giac(n):
    return sum(1 for i, j in combinations(range(n), 2) if j - i not in (1, n - 1))


# (mẫu đề, cách tính lại từ các số trong đề)
LUAT = [
    (r"^Một lớp có \$\d+\$ học sinh nam và một số|^Một quán ăn chỉ bán", lambda s: s[1] - s[0]),
    (r"^Một lớp có .*chọn \$1\$ học sinh", lambda s: s[0] + s[1]),
    (r"^Một kệ sách|^Một quán có .*trà sữa|^Một cửa hàng có .*xe đạp|^Danh sách đề tài|^Một vườn hoa", lambda s: sum(s)),
    (r"cùng màu\}|cùng môn\}|cùng giới tính\}|cùng loại\}|là số chẵn\}\?|cùng khối\}", lambda s: nhom(s[0], s[1], 2) - s[0] * s[1]),
    (r"^Một cửa hàng có \$\d+\$ loại áo và một số|^Đi từ xã", lambda s: s[1] // s[0]),
    (r"^Một cửa hàng có .*loại quần\. Một khách|^Một phòng chiếu|^Đội bóng bàn|^Một quầy kem|^Khi đặt mua|^Trong chuyến tham quan",
     lambda s: len(list(product(*[range(x) for x in s])))),
    (r"^Một bài kiểm tra trắc nghiệm", lambda s: day(s[0], s[1])),
    (r"^Một bảng tín hiệu|^Mật mã của", lambda s: day(s[1], s[0])),
    (r"^Có \$\d+\$ khách hàng|^Có \$\d+\$ ô vuông", lambda s: day(s[1], s[0])),
    (r"nhánh ở tầng cuối cùng", lambda s: s[0] * s[1] * s[2]),
    (r"nhánh ở tầng thứ hai", lambda s: s[0] * s[1]),
    (r"^Bạn An tung một đồng xu|^Một trò chơi cho người", lambda s: dung_som(s[0])),
    (r"^Hai bạn .* thi đấu", lambda s: len({t[:2] if t[0] == t[1] else t for t in product("ab", repeat=3)})),
    (r"^Từ thành phố|^Thực đơn|^Bạn Lan có|^Mỗi phần quà|^Đội tuyển có", lambda s: s[0] * s[2] + s[1] * s[2]),
    (r"^Một khách mua trang phục|^Bạn Vy đi từ", lambda s: s[0] * s[1] + s[2] * s[3]),
    (r"^Trên giá có .*khác môn|^Câu lạc bộ tranh biện",
     lambda s: sum(1 for x, y in combinations([i for i, m in enumerate(s) for _ in range(m)], 2) if x != y)),
    (r"^Tung đồng thời .*ít nhất một mặt ngửa", lambda s: lat(s[0], lambda t: "N" in t)),
    (r"^Tung đồng thời .*cả mặt sấp", lambda s: lat(s[0], lambda t: len(set(t)) == 2)),
    (r"^Giữa đất liền", lambda s: sum(1 for x, y in product(range(sum(s)), repeat=2) if x != y)),
    (r"^Tên của một loại", lambda s: day(s[0], 2) + day(s[0], 3)),
    (r"^Một dải cờ|^Dọc lối vào", lambda s: day(s[1], s[0], "ke")),
    (r"chữ số\?$", None), (r"^Từ các chữ số", None), (r"^Có bao nhiêu số tự nhiên", None), (r"^Một số tự nhiên được gọi", None),
    (r"giữ \$\d+\$ chức vụ|coi thi ở|quà \\textbf\{khác nhau\}", lambda s: perm(s[0], s[1])),
    (r"^Có \$\d+\$ vận động viên dự", lambda s: perm(s[0], 3)),
    (r"^Huấn luyện viên", lambda s: perm(s[1], s[0])),
    (r"đội tình nguyện|quà \\textbf\{giống nhau\}|loại trái cây", lambda s: comb(s[0], s[1])),
    (r"^Trong giờ kiểm tra vấn đáp", lambda s: comb(s[1], s[0])),
    (r"^Xếp \$\d+\$ vận động viên|^Công ty lần lượt", lambda s: factorial(s[0])),
    (r"^Một đa giác lồi có \$\d+\$ đường chéo|^Biết một đa giác", lambda s: next(n for n in range(4, 60) if da_giac(n) == s[0])),
    (r"^Một đa giác lồi có|quanh một bàn tròn|^Trên một đường tròn", lambda s: da_giac(s[0])),
    (r"đường thẳng song song \$a\$", lambda s: tam_giac(s)),
    (r"^Trong mặt phẳng cho", lambda s: tam_giac([s[1]], s[0] - s[1])),
    (r"^Trên ba cạnh", lambda s: tam_giac(s)),
    (r"hình bình hành\?", lambda s: len(list(combinations(range(s[0]), 2))) * len(list(combinations(range(s[1]), 2)))),
    (r"^Một tờ giấy kẻ", lambda s: sum((s[0] - h + 1) * (s[1] - w + 1) for h in range(1, s[0] + 1) for w in range(1, s[1] + 1))),
    (r"ít nhất một", lambda s: nhom(s[0], s[1], s[2], it=True)),
    (r"cả nam và nữ|cả hai màu|cả bác sĩ|cả câu lí|cả hai loại", lambda s: nhom(s[0], s[1], s[2], hai=True)),
    (r"^(?:Một tổ|Một hộp|Một khoa|Ngân hàng|Cửa hàng hoa)", lambda s: nhom(s[0], s[1], s[2], i=s[3])),
]


def tinh_so(de, s):
    """Các câu về số tự nhiên: liệt kê trực tiếp."""
    if de.startswith("Cho tập"):
        return day(s[0] if len(s) > 1 else int(re.search(r"(\d+)\\\}", de)[1]), s[-1])
    if de.startswith("Một số tự nhiên được gọi"):
        return so_tn(s[-1], "doi_xung")
    if de.startswith("Từ các chữ số"):
        if "ba chữ số" in de:
            dk = (lambda x: x % 5 == 0) if "chia hết" in de else (lambda x: x % 2 == 0) if "chẵn" in de else (lambda x: x % 2 == 1)
            ds = [x for x in s if x != 5 or "chia hết" not in de] if de.count("$5$") == 1 and "chia hết" in de else s
            if "chia hết" in de:
                ds = s[:-1]
            return tap_so(ds, 3, lambda t: len(set(t)) == 3 and dk(t[-1]))
        return tap_so(s[:-1], s[-1], lambda t: "đôi một khác nhau" not in de or len(set(t)) == len(t))
    if "hai chữ số mà" in de:
        f = {"lớn hơn": lambda a, b: a > b, "nhỏ hơn": lambda a, b: a < b}
        for k, g in f.items():
            if k in de:
                return sum(g(*divmod(x, 10)) for x in range(10, 100))
        return sum(sum(divmod(x, 10)) == s[0] for x in range(10, 100))
    if "xuất hiện đúng một lần" in de:
        return sum(str(x).count(str(s[0])) == 1 for x in range(100, 1000))
    for chu, kieu in ((" chẵn có", "chan"), (" lẻ có", "le"), ("chia hết", "chia5"), ("đều lẻ", "toan_le"), ("đều chẵn", "toan_chan"),
                      ("không có chữ số", "khong0"), ("giống nhau", "giong"), ("cạnh nhau luôn khác", "ke_khac")):
        if chu in de:
            return so_tn(s[0], kieu)
    return so_tn(s[0], "")


def da_thuc_nhan(p, q):
    r = [0] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            r[i + j] += x * y
    return r


def khai(bt):
    """Khai triển biểu thức LaTeX dạng (..)^n, tích, tổng, hiệu bằng nhân đa thức trực tiếp (không dùng tổ hợp)."""
    s = bt.replace(r"\left", "").replace(r"\right", "").replace(" ", "").replace("{", "").replace("}", "")

    class P(list):
        def __mul__(self, o): return P(da_thuc_nhan(self, o if isinstance(o, list) else [o]))
        __rmul__ = __mul__

        def __add__(self, o):
            o = o if isinstance(o, list) else [o]
            n = max(len(self), len(o))
            return P([(self[i] if i < len(self) else 0) + (o[i] if i < len(o) else 0) for i in range(n)])
        __radd__ = __add__

        def __sub__(self, o): return self + (o * -1 if isinstance(o, P) else -o)
        def __rsub__(self, o): return self * -1 + o
        def __neg__(self): return self * -1

        def __pow__(self, n):
            r = P([1])
            for _ in range(n):
                r = r * self
            return r
    s = re.sub(r"(\d)x", r"\1*x", s).replace(")(", ")*(").replace("^", "**")
    return eval(s, {"x": P([0, 1])})


def he_so(de):
    ct = re.findall(r"\$([^$]*)\$", de)
    if "Tìm $a$" in de:
        k, n, N = int(ct[0][3:-1]), int(ct[1][-2:-1]), int(ct[2])
        return next(a for a in range(1, 50) if khai("(1+%dx)^%d" % (a, n))[k] == N)
    if "tổng tất cả" in de:
        return sum(khai(ct[0]))
    return khai(ct[1].split("=")[-1])[int(ct[0][3:-1])]


MC_SA = ["B23_TH127_MC_A", "B23_TH127_SA_A", "B23_TH128_MC_A", "B23_TH128_SA_A", "B23_TH129_MC_A", "B23_VD130_MC_A", "B23_VD130_SA_A",
         "B23_TH128_MC_B", "B23_TH128_SA_B", "B23_VD130_MC_B", "B23_VD130_SA_B", "B24_VD138_MC_A", "B24_VD138_MC_B", "B24_VD138_SA_A",
         "B24_VD138_SA_B", "B25_VD141_MC_A", "B25_VD141_SA_A"]
SO_KIEU = {"B23_TH127_MC_A": 8, "B23_TH127_SA_A": 6, "B23_TH128_MC_A": 8, "B23_TH128_SA_A": 6, "B23_TH129_MC_A": 9, "B23_VD130_MC_A": 13,
           "B23_VD130_SA_A": 13, "B24_VD138_MC_A": 11, "B24_VD138_SA_A": 15, "B24_VD138_SA_B": 5, "B24_VD138_MC_B": 5, "B25_VD141_MC_A": 4,
           "B25_VD141_SA_A": 4, "B23_TH128_MC_B": 7, "B23_TH128_SA_B": 4, "B23_VD130_MC_B": 3, "B23_VD130_SA_B": 7}


def tach(t):
    de = re.split(r"\\choice|\\shortans", t)[0].split("\n", 1)[1]
    return re.sub(r"\s+", " ", re.sub(r"\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}|\\immini", "", de, flags=re.S)).strip(" {}")


@pytest.mark.parametrize("ten", MC_SA)
def test_dap_so(ten):
    f, kieu = getattr(M, "L10_C8_%s_01" % ten), set()
    for hat in range(LAN):
        random.seed(hat)
        t = f(1)
        de = tach(t)
        s = [int(x) for x in re.findall(r"(?<!khối )\$(\d+)\$", de)]
        kieu.add(re.sub(r"\$[^$]*\$|bạn (?:%s)|Bạn (?:%s)" % (("Hùng|Hà|Tuấn|Lan|Minh",) * 2), "#", de)[:400])
        if "VD141" in ten:
            dap = he_so(de)
        elif "Sơ đồ hình cây ở hình bên" in de:
            dap = t.count("{$T$}")
            assert t.count(r"\draw (1.6,") == dap and t.count(r"\draw (0,") == s[0]
        elif re.search(r"số tự nhiên|Từ các chữ số", de) or de.startswith("Cho tập"):
            dap = tinh_so(de, s)
        else:
            dap = next(g for m, g in LUAT if re.search(m, de) and g)(s)
        if "_MC_" in ten:
            pa = re.findall(r"^(?:\\choice)?\{(\\True )?\$ ?(-?\d+)\$\}$", t, re.M)
            assert len(pa) == 4 and len({x for _, x in pa}) == 4, t
            assert [int(x) for d, x in pa if d] == [dap], (hat, dap, t)
        else:
            kq = re.search(r"\\shortans\{ ?\$(-?\d+)\$\}", t)[1]
            assert int(kq) == dap and len(kq) <= 4, (hat, dap, t)
    assert len(kieu) >= SO_KIEU[ten], sorted(kieu)


def y_tl(t):
    return [(a.strip(), b.strip().strip("$")) for a, b in re.findall(r"\\item (.*?) \\SA\[4\]\{(.*)\}$", t, re.M)]


def test_tu_luan():
    """Mỗi câu đúng hai ý; từng ý tính lại từ lời hỏi. Lời giải của ý nào kết thúc bằng đáp số của ý đó."""
    khac = {k: set() for k in ("130", "138A", "138B", "141")}
    for hat in range(LAN):
        random.seed(hat)
        t = M.L10_C8_B23_VD130_TL_A_01(1)
        a, b = [int(x) for x in re.findall(r"\$(\d+)\$", t.split("\\begin{listEX}")[0])]
        y = y_tl(t)
        mot = re.search(r"\$1\$", y[0][0]) and not re.search(r"\$2\$|\$1\$.*\$1\$", y[0][0])
        assert len(y) == 2 and int(y[0][1]) == (a + b if mot else a * b), t
        assert int(y[1][1]) == nhom(a, b, 2) - a * b, t
        khac["130"].add(re.sub(r"\d+", "", t)[:60])

        t = M.L10_C8_B24_VD138_TL_A_01(1)
        n = int(re.search(r"\$(\d+)\$", t)[1])
        y = y_tl(t)
        ds = [(p.index(0), p.index(1)) for p in permutations(range(n))] if n <= 7 else None
        dem = (lambda g: sum(g(i, j) for i, j in ds)) if ds else (lambda g: sum(g(i, j) for i, j in permutations(range(n), 2)) * factorial(n - 2))
        assert len(y) == 2
        for h, v in y:
            if "\\textbf" not in h:
                f, ten = (lambda i, j: True), "tat ca"
            elif re.search(r"không (?:đứng|nằm|diễn|đỗ)", h):
                f, ten = (lambda i, j: abs(i - j) != 1), "roi"
            elif re.search(r"hai đầu hàng|mở đầu và kết thúc|ngoài cùng", h):
                f, ten = (lambda i, j: {i, j} == {0, n - 1}), "hai dau"
            else:
                f, ten = (lambda i, j: abs(i - j) == 1), "ke"
            assert int(v) == dem(f), (ten, t)
        assert not ("Coi " in t and ten == "hai dau"), t     # không còn lời giải của ý đã bỏ
        khac["138A"].add(re.sub(r"\d+", "", t)[:60] + ten)

        t = M.L10_C8_B24_VD138_TL_B_01(1)
        n = int(re.search(r"\$(\d+)\$", t)[1])
        y, v = y_tl(t), lambda m: len(list(combinations(range(m), 2)))
        assert len(y) == 2 and int(y[0][1]) == (2 * v(n) if "cả giải" in y[0][0] else v(n)), t
        s = [int(x) for x in re.findall(r"\$(\d+)\$", y[1][0])]
        if "thêm" in y[1][0]:
            assert int(y[1][1]) == 2 * v(n + s[0]) - 2 * v(n)
        elif "bảng" in y[1][0]:
            assert int(y[1][1]) == 2 * v(s[0] // 2)
        khac["138B"].add(re.sub(r"\d+", "", t)[:60] + y[1][0][:9])

        t = M.L10_C8_B25_VD141_TL_A_01(1)
        P = khai(re.search(r"P\(x\) = ([^$]*)\$", t)[1])
        y = y_tl(t)
        assert len(y) == 2 and khai(y[0][1].split("=")[1]) == P, t
        c = y[1][0]
        khac["141"].add(c[:14])
        if "tổng tất cả" in c:
            assert int(y[1][1]) == sum(P)
        elif "bậc chẵn" in c:
            assert int(y[1][1]) == sum(P[0::2])
        elif "Q(x)" in c:
            m = int(re.search(r"x \+ (\d)", c)[1])
            assert int(y[1][1]) == da_thuc_nhan([m, 1], P)[int(re.search(r"x\^\{(\d)\}", c)[1])]
        elif "Tìm hệ số" in c:
            assert int(y[1][1]) == P[int(re.search(r"x\^\{(\d)\}", c)[1])]
        else:
            assert abs(float(y[1][1].replace("{,}", ".")) - (P[0] + P[1] * 0.01)) < 1e-9
    assert len(khac["130"]) == 5 and len(khac["138A"]) == 15 and len(khac["138B"]) >= 9 and len(khac["141"]) >= 4


def bat(ten, hat):
    ra, goc = [], M.TF_baitoan_du
    M.TF_baitoan_du = lambda de, ds, *a: ra.append((de, ds)) or goc(de, ds, *a)
    try:
        random.seed(hat)
        getattr(M, ten)(1)
    finally:
        M.TF_baitoan_du = goc
    return ra[0]


def gt_dem(x):
    x = re.sub(r"([AC])_\{(\d+)\}\^\{(\d+)\}", r"\1(\2,\3)", x.replace(r"\cdot", "*"))
    x = re.sub(r"(\d+)!", r"F(\1)", x).replace("^{2}", "**2")
    return eval(x, {"A": perm, "C": comb, "F": factorial})


def du_dung_sai(ds):
    for y in ds:
        d = sum(r"\True" in p for p, _ in y)
        assert d >= 4 and len(y) - d >= 4
        assert len({p.replace(r"\True ", "") for p, _ in y}) == len(y)
        assert all(g.startswith("Đúng. " if r"\True" in p else "Sai. ") for p, g in y)


def test_dung_sai_A():
    """Mỗi việc cần đếm được liệt kê trực tiếp theo khoá trong TF8_BOI_CANH."""
    de_khac = set()
    for hat in range(LAN):
        de, ds = bat("L10_C8_TF_A_01", hat)
        du_dung_sai(ds)
        a, b = [int(x) for x in re.findall(r"\$(\d+)\$", de)]
        n = a + b
        bc = next(x for x in M.TF8_BOI_CANH if x["de"] % (a, b) == de)
        de_khac.add(bc["de"])
        d = {"xep": factorial(n), "mot": n, "chon2": nhom(a, b, 2), "thutu": 2 * nhom(a, b, 2), "chon3": nhom(a, b, 3), "hai1": nhom(a, b, 2, 2),
             "hai2": nhom(a, b, 2, 0), "moi": nhom(a, b, 2, 1), "d21": nhom(a, b, 3, 2), "d12": nhom(a, b, 3, 1), "khac": 2 * nhom(a, b, 2, 1),
             "cung": nhom(a, b, 2, 2) + nhom(a, b, 2, 0), "it1": nhom(a, b, 3, it=True), "ca2": nhom(a, b, 3, hai=True),
             "lien": sum(factorial(a) * factorial(b) for _ in range(a + 1))}
        for y in ds:
            for p, _ in y:
                viec, x = re.match(r"\{(?:\\True )?Số cách (.*) là \$(.*)\$\}$", p).groups()
                khoa = next(k for k, v in bc.items() if v == viec)
                assert (gt_dem(x) == d[khoa]) == (r"\True" in p), (hat, de, p, d[khoa])
    assert len(de_khac) == 4


def test_dung_sai_B():
    for hat in range(LAN):
        de, ds = bat("L10_C8_TF_B_01", hat)
        du_dung_sai(ds)
        ct = re.search(r"\$(.*)\$", de)[1]
        P, n = khai(ct), int(ct[-2])
        c, dx = re.match(r"\\left\((\d) ([+-] \d?)x", ct).groups()
        for y in ds:
            for p, _ in y:
                q = re.sub(r"^\{(\\True )?|\}$", "", p)
                x = re.findall(r"\$([^$]*)\$", q)
                mu = [int(m[1]) for m in (re.fullmatch(r"x\^\{(\d)\}", z) for z in x) if m]
                if "số hạng" in q and "có $" in q:
                    kq = int(x[0]) == len(P)
                elif "Số mũ lớn nhất" in q:
                    kq = int(x[-1]) == len(P) - 1
                elif q.startswith("Số hạng chứa"):
                    m = re.fullmatch(r"([AC])_\{(\d)\}\^\{(\d)\}\\cdot (\d)\^\{(\d)\}\\cdot \\left\((-?\d?)x\\right\)\^\{(\d)\}", x[-1])
                    h = {"": 1, "-": -1}.get(m[6]) or int(m[6])
                    v = (comb if m[1] == "C" else perm)(int(m[2]), int(m[3])) * int(m[4]) ** int(m[5]) * h ** int(m[7])
                    kq = int(m[7]) == mu[0] and v == P[mu[0]]
                elif q.startswith("Số hạng không chứa"):
                    kq = eval(x[-1].replace(r"\cdot", "*").replace("^{", "**(").replace("}", ")")) == P[0]
                elif q.startswith("Trong khai triển, hệ số"):
                    kq = (P[mu[0]] > P[mu[1]]) if "lớn hơn" in q else P[mu[0]] == P[mu[1]]
                elif "số âm" in q:
                    kq = int(x[0]) == sum(v < 0 for v in P)
                else:
                    v = int(x[-1])
                    if q.startswith("Hệ số của") and "trong khai triển của" in q:
                        th = khai(x[1])
                        kq = v == th[mu[0]]
                    elif q.startswith("Hệ số của"):
                        kq = v == P[mu[0] if mu else 1]
                    elif q.startswith("Hệ số tự do"):
                        kq = v == P[0]
                    elif q.startswith("Tổng của hệ số tự do"):
                        kq = v == P[0] + P[mu[0] if mu else 1]
                    elif q.startswith("Hiệu"):
                        kq = v == P[mu[0]] - P[1]
                    elif "bậc chẵn" in q:
                        kq = v == sum(P[0::2])
                    elif "bậc lẻ" in q:
                        kq = v == sum(P[1::2])
                    else:
                        assert q.startswith("Tổng tất cả")
                        kq = v == sum(P)
                assert kq == (r"\True" in p), (hat, de, p)


@pytest.mark.parametrize("ten", sorted(t for t in dir(M) if re.fullmatch(r"L10_C8_\w+_01", t)))
def test_nhieu_ma_de(ten):
    """Ra 12 mã đề một lần không treo, đủ câu."""
    random.seed(3)
    assert getattr(M, ten)(12).count(r"\begin{ex}") == 12
