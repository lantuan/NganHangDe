# -*- coding: utf-8 -*-
"""L10_C8, các dạng bổ sung theo SGK, SBT (01/01/2027). Đọc ĐỀ rồi tự đếm lại bằng LIỆT KÊ (không dùng công thức của
hàm sinh câu): đáp số đúng, bốn phương án khác nhau, trả lời ngắn tối đa 4 kí tự, tự luận đúng hai ý, Đúng/Sai xét MỌI phát biểu.
Chạy nhiều hơn: CHV_LAN=1000 pytest ..."""
import importlib.util
import os
import random
import re
import sys
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, permutations, product
from math import gcd
from pathlib import Path

import pytest

GOC = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(GOC / "data" / "python_bank"))
LAN = int(os.environ.get("CHV_LAN", 250))
sp = importlib.util.spec_from_file_location("c8bs", GOC / "data/python_bank/toan10/L10_C8.py")
M = importlib.util.module_from_spec(sp)
sp.loader.exec_module(M)
M.loi, M.y_dung, M.y_sai = (lambda k, x: x), (lambda d, x: x), (lambda d, k, x: x)
dem = lambda it: sum(1 for _ in it)  # noqa: E731


@lru_cache(None)
def C(n, k):
    """Số tập con k phần tử: tam giác Pascal (không dùng math.comb)."""
    return 1 if k == 0 else 0 if k > n else C(n - 1, k - 1) + C(n - 1, k)


@lru_cache(None)
def A(n, k):
    """Số dãy k phần tử khác nhau: đệ quy chọn từng vị trí."""
    return 1 if k == 0 else n * A(n - 1, k - 1)


@lru_cache(None)
def xep(loai, kieu):
    """Đếm hoán vị của các phần tử có nhãn loai[i] thoả mãn kieu, bằng quy hoạch động trên tập đã xếp."""
    n = len(loai)
    dk = {"ke": lambda x, y: loai[x] != loai[y], "": lambda x, y: True, "khongb": lambda x, y: not (loai[x] == loai[y] == "b")}
    if kieu in dk:
        f = dk[kieu]

        @lru_cache(None)
        def g(da, cuoi):
            if da == (1 << n) - 1:
                return 1
            return sum(g(da | 1 << i, i) for i in range(n) if not da >> i & 1 and (cuoi < 0 or f(cuoi, i)))
        return g(0, -1)
    r = 0
    for t in permutations(range(n)):
        s = [loai[i] for i in t]
        if kieu == "lienb":
            v = [i for i, c in enumerate(s) if c == "b"]
            r += v[-1] - v[0] == len(v) - 1
        elif kieu == "lien":
            r += sum(x != y for x, y in zip(s, s[1:])) == len(set(s)) - 1
        elif kieu == "cap":
            r += all(s[i] == s[i + 1] for i in range(0, n, 2))
        elif kieu == "haidau":
            r += s[0] == s[-1] == "a"
        elif kieu == "ngaytruoc":
            r += t.index(1) == t.index(0) + 1
        elif kieu == "dau1":
            r += t[0] != 0
        elif kieu == "dau2":
            r += t[0] not in (0, 1)
    return r


def chu_so(ds, k, dk):
    return dem(t for t in product(ds, repeat=k) if t[0] != 0 and dk(t, int("".join(map(str, t)))))


khac = lambda t: len(set(t)) == len(t)  # noqa: E731


@lru_cache(None)
def lap(ds, k, kieu):
    dk = {"khac": lambda t, x: khac(t), "chan": lambda t, x: khac(t) and x % 2 == 0, "le": lambda t, x: khac(t) and x % 2, "5": lambda t, x: khac(t) and x % 5 == 0,
          "3": lambda t, x: khac(t) and x % 3 == 0, "ko3": lambda t, x: khac(t) and x % 3, "9": lambda t, x: khac(t) and x % 9 == 0,
          "tang": lambda t, x: all(a < b for a, b in zip(t, t[1:])), "": lambda t, x: True, "giong": lambda t, x: not khac(t)}[kieu]
    return chu_so(ds, k, dk)


def nhan(p, q):
    r = {}
    for (a, b), x in p.items():
        for (c, d), y in q.items():
            r[a + c, b + d] = r.get((a + c, b + d), 0) + x * y
    return r


def mu(p, n):
    r = {(0, 0): 1}
    for _ in range(n):
        r = nhan(r, p)
    return r


def don(s):
    """Đơn thức LaTeX (x^{3}y, -2y, 3, \\dfrac{2}{x^{3}}) -> {(mũ x, mũ y): hệ số}."""
    s = s.replace(" ", "").replace("+", "")
    m = re.fullmatch(r"(-?)\\dfrac\{(\d+|t)\}\{x(?:\^\{(\d+)\})?\}", s)
    if m:
        return (-int(m[3] or 1), 0), (-1 if m[1] else 1) * (1 if m[2] == "t" else int(m[2]))
    m = re.fullmatch(r"(-?)(\d*)(x(?:\^\{(\d+)\})?)?(y(?:\^\{(\d+)\})?)?", s)
    return (int(m[4] or 1) if m[3] else 0, int(m[6] or 1) if m[5] else 0), (-1 if m[1] else 1) * int(m[2] or 1)


def da(s):
    """Đa thức LaTeX -> từ điển."""
    r = {}
    for x in re.findall(r"[+-]? ?(?:\\dfrac\{[^}]*\}\{x(?:\^\{\d+\})?\}|[^ +-]+)", s.strip()):
        k, v = don(x)
        r[k] = r.get(k, 0) + v
    return r


def nhi_thuc(s):
    m = re.search(r"\\left\((.*?)\\right\)\^\{(\d)\}", s)
    return mu(da(m[1]), int(m[2]))


def can(p, q, n):
    u, v = 1, 0
    for _ in range(n):
        u, v = u * p + v * q, u + v * p
    return u, v


tp = lambda s: F(s.replace("{,}", "."))  # noqa: E731


def dap_an(de):
    """Tính lại đáp số từ lời đề."""
    s = [int(x) for x in re.findall(r"\$(\d+)\$", de)]
    co = lambda *m: all(x in de for x in m)  # noqa: E731
    # --- phần chung, quy tắc đếm
    if co("nguyên tố cùng nhau"):
        n, m = s[-2:]
        return dem(x for x in range(1, n + 1) if gcd(x, m) > 1)
    if co("hoặc chia hết cho"):
        a, n, p, q = s
        return dem(x for x in range(a, n + 1) if x % p == 0 or x % q == 0)
    if co("Một bộ thẻ gồm"):
        return dem(1 for m in range(s[0]) for x in range(1, s[1] + 1) if m == 0 or x % 2 == 0)
    if re.search("ít nhất một môn|ít nhất một trong hai loại", de):
        return len(set(range(s[0])) | set(range(s[0] - s[2], s[0] - s[2] + s[1])))
    if co("quy định cũ"):
        d, m = s[0], s[4]
        return m * 10 ** (d - 1) - dem(product(range(10), repeat=d))
    if co("phòng họp"):
        return s[0] * (10 + 100)
    if co("vé xem phim"):
        return dem(permutations(range(s[0]), 2)) * 10
    if co("nhà mạng"):
        return s[1] * 10 ** 7 // 10 ** 6 - s[2]
    if co("nhà hát"):
        return s[0] * s[2] - s[3]
    # --- lập số
    if co("nhạt dần"):
        return dem(t for t in product(range(s[1]), repeat=s[0]) if all(a < b for a, b in zip(t, t[1:]))) if s[1] ** s[0] < 9000 else C(s[1], s[0])
    if co("có mặt đúng") and "số tự nhiên" in de:
        k = s[0]
        tu = [s[1]] * s[2] + s[3:]
        assert len(tu) == k
        return len(set(permutations(tu)))
    if re.search(r"tăng dần\}|giảm dần\} từ trái", de) and "chữ số mà" in de:
        k = s[0]
        cs = range(1, 10) if "tăng dần" in de else range(9, -1, -1)
        return dem(1 for t in combinations(cs, k) if t[0] != 0)
    if co("lớn hơn", "nhỏ hơn", "khác nhau") and "chữ số" in de:
        n = int(re.search(r"ldots\$; \$(\d)\$", de)[1])
        lo, hi = [int(x) for x in re.findall(r"(?:lớn hơn|nhỏ hơn) \$(\d+)\$", de)]
        m = 5 if "chia hết cho $5$" in de else 2
        return dem(x for x in range(lo + 1, hi) if x % m == 0 and len(set(str(x))) == len(str(x)) and all(0 < int(c) <= n for c in str(x)))
    if s and co("có $%d$ chữ số đôi một khác nhau" % s[0]) and not co("Từ các"):
        return lap(tuple(range(10)), s[0], "5" if "chia hết" in de else "chan")
    if co("ba chữ số đôi một khác nhau") and de.find("Từ các") >= 0:
        return lap(tuple(s[:-1]), 3, ("ko" if "không" in de else "") + str(s[-1]))
    # --- tổ hợp có điều kiện
    if re.search("khối nào cũng|đủ cả ba màu|lớp nào cũng", de):
        a, b, c = s[:3]
        loai = "a" * a + "b" * b + "c" * c
        return dem(t for t in combinations(loai, 4) if len(set(t)) == 3)
    if re.search(r"(ít nhất|nhiều nhất) \$2\$", de) and "ghế" not in de:
        a, b, k = s[:3]
        f = (lambda m: m >= 2) if "ít nhất" in de else (lambda m: m <= 2)
        return dem(t for t in combinations("a" * a + "b" * b, k) if f(t.count("b")))
    if co("Huấn luyện viên"):
        return C(s[0], s[3]) * C(s[1], s[4]) * C(s[2], s[5])
    if co("trưởng ban") or co("lớp trưởng"):
        n, _, _, k = s
        return sum(dem(combinations([x for x in range(n) if x not in t], k)) for t in permutations(range(n), 2))
    if co("diễn viên hài"):
        p, h, w = s
        return dem(permutations(range(h), p)) * dem(permutations(range(w), p))
    if s and co("phân công $%d$ bạn đó" % s[-1]):
        a, b, i, j, k = s[:5]
        return dem(combinations(range(a), i)) * dem(combinations(range(b), j)) * dem(permutations(range(k)))
    # --- xếp hàng
    if co("xen kẽ"):
        return xep("a" * s[0] + "b" * s[1], "ke")
    if co("liền nhau và các bạn nữ cũng") or co("cùng môn nằm liền nhau"):
        return xep("a" * s[0] + "b" * s[1], "lien")
    if co("các bạn nữ ngồi liền nhau") or co("Ngữ văn nằm liền nhau"):
        return xep("a" * s[0] + "b" * s[1], "lienb")
    if co("cặp anh em") or co("đôi song ca"):
        return xep("".join(chr(97 + i) * 2 for i in range(s[0])), "cap")
    if co("ngay trước") or co("ngay sau"):
        return xep("a" * s[0], "ngaytruoc")
    if co("hai đầu hàng"):
        return xep("a" * s[0] + "b" * s[1], "haidau")
    if co("say xe"):
        n, w, t, k = s
        return dem(p for p in permutations(range(n), t) if all(x < w for x in p[:k]))
    if co("ô hẹp"):
        n, h, _, _, l = s
        return dem(p for p in permutations(range(n)) if all(x >= h for x in p[:l]))
    if co("biết tiếng Anh"):
        n, f, _, _, v = s
        return dem(p for p in permutations(range(n)) if all(x < f for x in p[:v]))
    if co("không đứng đầu hàng"):
        return xep("a" * s[0], "dau2" if "Bình" in de else "dau1")
    if co("từ thấp đến cao"):
        return dem(combinations(range(s[0]), s[1]))
    if co("giảm dần}", "thẻ"):
        return dem(combinations(range(s[0]), s[3]))
    # --- tìm số phần tử
    if co("bắt tay") or co("kì thủ"):
        return next(n for n in range(2, 99) if dem(combinations(range(n), 2)) == s[0])
    if co("bưu thiếp") or co("vòng tròn hai lượt"):
        return next(n for n in range(2, 99) if dem(permutations(range(n), 2)) == s[0])
    if co("song ca"):
        return next(n for n in range(2, 99) if dem(combinations(range(n), 2)) * s[0] == s[1])
    if co("Trên một đường tròn"):
        t = int((re.search(r"gấp \$(\d)\$ lần", de) or [0, 1])[1])
        a, b = (4, 3) if "tứ giác" in de else (3, 2)
        r = [n for n in range(4, 40) if C(n, a) == t * C(n, b)]
        assert len(r) == 1
        return r[0]
    if co("dòng chữ"):
        tu = re.search(r"dòng chữ ([A-Z]+)", de)[1]
        cnt, n, r = {c: tu.count(c) for c in tu}, len(tu), 1
        for v in cnt.values():
            r, n = r * C(n, v), n - v
        assert s[0] == len(tu)
        return r if len(tu) > 7 else len(set(permutations(tu)))
    if co("giống hệt nhau"):
        return dem(combinations(range(s[0] + s[1]), s[0]))
    # --- nhị thức
    if re.search(r"\$[^$]*[AC]_n\^", de):
        bt = re.search(r"\$([^$]*[AC]_n\^[^$]*)\$", de)[1]
        trai, phai = bt.replace("{", "").replace("}", "").split("=")
        trai = re.sub(r"(\d*)([AC])_n\^(\d)", lambda m: "%s*%s(n,%s)" % (m[1] or 1, m[2], m[3]), trai)
        r = [n for n in range(2, 60) if eval(trai, {"A": A, "C": C, "n": n}) == int(phai)]
        assert len(r) == 1
        return r[0]
    if co("thành đa thức"):
        a, n = re.search(r"x \+ (\d)\\right\)\^\{(\d)\}", de).groups()
        dau = 1 if re.search(r"\\right\)\^\{\d\} \+ \\left", de) else -1
        p, q = mu({(1, 0): 1, (0, 0): int(a)}, int(n)), mu({(1, 0): 1, (0, 0): -int(a)}, int(n))
        k = 0 if "không chứa $x$" in de else don(re.search(r"hệ số của \$(x[^$]*)\$", de)[1])[0][0]
        return p.get((k, 0), 0) + dau * q.get((k, 0), 0)
    if co(r"\sqrt"):
        p, q, n = [int(x) for x in re.search(r"\((\d) \+ \\sqrt\{(\d)\}\\right\)\^\{(\d)\}", de).groups()]
        u, v = can(p, q, n)
        if "= a + b" in de:
            return eval(re.findall(r"\$([ab+ -]+)\$", de)[-1], {"a": u, "b": v})
        return 2 * v if "m" in re.sub(r"[^$]*\$([^$]*)\$", r"\1|", de) and "nguyên" in de else 2 * u
    if co("sai số tuyệt đối"):
        x, n = re.search(r"1 \+ (0\{,\}\d+)\\right\)\^\{(\d)\}", de).groups()
        x, n = tp(x), int(n)
        return F(round(float(abs((1 + x) ** n - 1 - n * x)), 2)).limit_denominator(1000)
    if co("đầu tiên trong khai triển", "gần đúng"):
        d, x, n = re.search(r"1 ([+-]) (0\{,\}\d+)\\right\)\^\{(\d)\}", de).groups()
        x, n = tp(x) * (1 if d == "+" else -1), int(n)
        sh = [C(n, k) * x ** k for k in range(n + 1)]
        return sum(sh[:3 if "ba số hạng" in de else 2])
    if co("ước tính"):
        P, r, n = int(re.search(r"\$(\d+)\$ (?:nghìn|triệu)", de)[1]), tp(re.search(r"\$([\d{},]+)\\%\$", de)[1]), int(re.search(r"\$(\d)\$ năm", de)[1])
        assert tp(re.search(r"1 \+ ([\d{},]+)\\right", de)[1]) == r / 100
        return P + P * n * r / 100
    if co("$t$ là số thực dương"):
        k = nhi_thuc(de.replace("{t}", "{1}"))[0, 0]
        m = re.search(r"\(x(?:\^\{(\d)\})? \+ \\dfrac\{t\}\{x(?:\^\{(\d)\})?\}\\right\)\^\{(\d)\}", de)
        p, q, n = int(m[1] or 1), int(m[2] or 1), int(m[3])
        so_mu = next(j for j in range(n + 1) if p * (n - j) == q * j)
        N = int(re.search(r"bằng \$(\d+)\$", de)[1])
        return next(t for t in range(1, 99) if k * t ** so_mu == N)
    h = nhi_thuc(de)
    if co("không chứa $x$"):
        return h[0, 0]
    if co("theo luỹ thừa"):
        thu = {"thứ hai": 1, "thứ ba": 2, "thứ tư": 3}[re.search("thứ (?:hai|ba|tư)", de)[0]]
        return [h[k] for k in sorted(h, reverse="giảm dần" in de)][thu]
    if co("hệ số lớn nhất"):
        return max(h.values())
    hs = [h[don(x)[0]] for x in re.findall(r"hệ số của \$([xy][^$]*)\$", de, re.I)]
    if co("lớn hơn hệ số"):
        return hs[0] - hs[1]
    assert len(hs) == 1, de
    return hs[0]


SO = {"B23_VD130_MC_C_01": 6, "B23_VD130_SA_C_01": 6, "B23_VD130_MC_A_02": 5, "B23_VD130_SA_A_02": 5, "B23_VD130_MC_B_02": 2, "B23_VD130_MC_B_03": 3,
      "B24_VD138_MC_C_01": 9, "B24_VD138_SA_C_01": 9, "B24_VD138_MC_D_01": 5, "B24_VD138_SA_D_01": 5, "B24_VD138_MC_E_01": 9, "B24_VD138_SA_E_01": 9,
      "B24_VD138_MC_F_01": 5, "B24_VD138_SA_F_01": 5, "B24_VD138_MC_G_01": 5, "B24_VD138_SA_G_01": 5, "B24_VD138_MC_H_01": 7, "B24_VD138_SA_H_01": 7,
      "B24_VD138_MC_I_01": 3, "B24_VD138_SA_I_01": 3, "B24_TH134_MC_C_01": 2, "B24_TH134_SA_C_01": 2, "B25_TH139_SA_A_02": 1, "B25_TH140_SA_A_02": 1,
      "B25_VD141_MC_B_01": 4, "B25_VD141_SA_B_01": 4, "B25_VD141_MC_C_01": 6, "B25_VD141_SA_C_01": 5, "B25_VD141_MC_A_02": 3, "B25_VD141_SA_A_02": 3,
      "B25_VD141_MC_A_03": 4, "B25_VD141_SA_A_03": 4}


def sach(de):
    return re.sub(r"\s+", " ", de).strip()


@pytest.mark.parametrize("ten", SO)
def test_dap_so(ten):
    f, kieu = getattr(M, "L10_C8_" + ten), set()
    for hat in range(LAN):
        random.seed(hat)
        t = f(1)
        de = sach(re.split(r"\\choice|\\shortans", t)[0].split("\n", 1)[1])
        kieu.add(re.sub(r"\$[^$]*\$", "#", de)[:150])
        d = dap_an(de)
        if "_MC_" in ten:
            pa = re.findall(r"^(?:\\choice)?\{(\\True )?\$ ?(-?[\d{},]+?)\$\}$", t, re.M)
            assert len(pa) == 4 and len({x for _, x in pa}) == 4, t
            assert [tp(x) for c, x in pa if c] == [d], (hat, d, t)
        else:
            kq = re.search(r"\\shortans\{ ?\$(-?[\d{},]+)\$\}", t)[1]
            assert tp(kq) == d and len(kq.replace("{,}", ",")) <= 4, (hat, d, t)
    assert len(kieu) >= SO[ten], sorted(kieu)


@pytest.mark.parametrize("ten", ["B25_TH139_MC_A_02", "B25_TH140_MC_A_02"])
def test_khai_trien_hai_bien(ten):
    for hat in range(LAN):
        random.seed(hat)
        t = getattr(M, "L10_C8_" + ten)(1)
        h = nhi_thuc(t.split(r"\choice")[0])
        pa = re.findall(r"^(?:\\choice)?\{(\\True )?\$(.*)\$\}$", t, re.M)
        assert len(pa) == 4 and [da(x) == h for _, x in pa] == [bool(c) for c, _ in pa] and sum(bool(c) for c, _ in pa) == 1, t


def y_tl(t):
    y = [(a.strip(), b.strip().strip("$")) for a, b in re.findall(r"\\item (.*?) \\SA\[4\]\{(.*)\}$", t, re.M)]
    assert len(y) == 2, t
    return sach(t.split("\\begin{listEX}")[0].split("\n", 1)[1]), y


def test_tu_luan_xep_hang():
    hoi = set()
    for hat in range(LAN):
        random.seed(hat)
        t = M.L10_C8_B24_VD138_TL_A_02(1)
        de, y = y_tl(t)
        a, b = [int(x) for x in re.findall(r"\$(\d+)\$", de)]
        for q, d in y:
            k = "lienb" if "liền nhau" in q else "haidau" if "vị trí cuối cùng" in q else "khongb" if "không có hai" in q else ""
            hoi.add(k)
            assert int(d) == xep("a" * a + "b" * b, k), t
    assert len(hoi) == 4


def test_tu_luan_gan_dung():
    for hat in range(LAN):
        random.seed(hat)
        t = M.L10_C8_B25_VD141_TL_A_02(1)
        de, y = y_tl(t)
        if "nghìn" in de or "triệu" in de:
            P, r, n = int(re.search(r"\$(\d+)\$ (?:nghìn|triệu)", de)[1]), tp(re.search(r"\$([\d{},]+)\\%\$", de)[1]), int(re.search(r"\$(\d)\$ năm", y[0][0])[1])
            m = re.fullmatch(r"(\d+)\\cdot \\left\(1 \+ ([\d{},]+)\\right\)\^\{(\d)\}", y[0][1])
            assert (int(m[1]), tp(m[2]), int(m[3])) == (P, r / 100, n) and int(y[1][1]) == P + P * n * r / 100, t
        else:
            x, n = re.search(r"1 \+ (0\{,\}\d+)\\right\)\^\{(\d)\}", de).groups()
            x, n = tp(x), int(n)
            assert tp(y[0][1]) == 1 + n * x and abs(tp(y[1][1]) - ((1 + x) ** n - 1 - n * x)) <= F(5, 10000), t


def test_tu_luan_hai_don_vi():
    for hat in range(LAN):
        random.seed(hat)
        t = M.L10_C8_VD130_VD138_TL_A_01(1)
        de, y = y_tl(t)
        a, b = [int(x) for x in re.findall(r"\$(\d+)\$", de)]
        L = "a" * a + "b" * b
        d1 = a * b if "lần lượt" not in y[0][0] else dem(1 for x, z in permutations(L, 2) if x == z)
        d2 = dem(1 for s in combinations(L, 3) if s.count("b") >= 2) if "ít nhất" in y[1][0] else dem(1 for s in combinations(L, 4) if len(set(s)) == 2)
        assert [int(v) for _, v in y] == [d1, d2], t
        t = M.L10_C8_VD130_VD138_TL_A_02(1)
        de, y = y_tl(t)
        X = tuple(int(x) for x in re.search(r"\\\{(.*)\\\}", de)[1].split(";"))
        d1 = lap(X, 3, "chan" if "chẵn" in y[0][0] else "le")
        d2 = lap(X, 3, "tang") if "tăng dần" in y[1][0] else lap(X, 4, "khac")
        assert [int(v) for _, v in y] == [d1, d2], t


def gia_tri(s):
    s = s.replace(r"\cdot", "*").replace("{", "").replace("}", "")
    s = re.sub(r"([AC])_(\d+)\^(\d+)", r"\1(\2,\3)", s)
    s = re.sub(r"(\d+)!", r"A(\1,\1)", s).replace("^", "**")
    return eval(s, {"A": A, "C": C})


def test_dung_sai_xet_moi_phat_bieu():
    """Bắt toàn bộ danh sách phát biểu của câu Đúng/Sai (không chỉ bốn ý được chọn) và tự đếm lại."""
    bat = []
    goc = M.TF_baitoan_du
    M.TF_baitoan_du = lambda debai, ds, *a: bat.append((debai, ds)) or ""
    try:
        for hat in range(min(LAN, 150)):
            random.seed(hat)
            M.L10_C8_TF_C_01(1)
    finally:
        M.TF_baitoan_du = goc
    for debai, ds in bat:
        n = max(int(x) for x in re.findall(r"\d+", debai))
        X = tuple(range(1, n + 1))
        assert len(ds) == 4
        for y in ds:
            dung = sai = 0
            for pb, *_ in y:
                kq = r"\True" in pb
                lon = re.findall(r"\$([^$]*)\$", pb)
                so = lon[-1] if "là $" in pb else lon[0]
                if "cạnh nhau" in pb:
                    d = 2 * xep("a" * n, "ngaytruoc")
                elif "có mặt chữ số" in pb:
                    d = chu_so(X, 3, lambda t, x: khac(t) and int(lon[-1]) in t)
                elif "tập con" in pb or "không kể thứ tự" in pb:
                    d = dem(combinations(X, 3))
                elif "hai chữ số khác nhau" in pb:
                    d = lap(X, 2, "khac")
                elif "có $%d$ chữ số" % n in pb:
                    d = xep("a" * n, "")
                else:
                    k = ("giong" if "giống nhau" in pb and "ít nhất" in pb else "" if "có thể giống" in pb else "chan" if "chẵn" in pb else "le" if " lẻ " in pb
                         else "5" if "chia hết cho $5$" in pb else "3" if "chia hết cho $3$" in pb else "tang" if "tăng dần" in pb else "khac")
                    d = lap(X, 3, k)
                dung_that = gia_tri(so) == d
                assert bool(kq) == dung_that, (debai, pb, kq, d)
                dung, sai = dung + dung_that, sai + (not dung_that)
            assert dung >= 4 and sai >= 4, (debai, dung, sai)
