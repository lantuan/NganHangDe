# -*- coding: utf-8 -*-
"""L10_C9, các dạng bổ sung theo SGK, SBT (02/01/2027). Đọc ĐỀ rồi tự dựng không gian mẫu và đếm lại bằng LIỆT KÊ,
không dùng công thức của hàm sinh câu: đáp số đúng, bốn phương án khác nhau, trả lời ngắn tối đa 4 kí tự, tự luận đúng hai ý.
Chạy nhiều hơn: CHV_LAN=1000 pytest ..."""
import importlib.util
import math
import os
import random
import re
import sys
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, permutations, product
from pathlib import Path

import pytest

GOC = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(GOC / "data" / "python_bank"))
LAN = int(os.environ.get("CHV_LAN", 250))
sp = importlib.util.spec_from_file_location("c9bs", GOC / "data/python_bank/toan10/L10_C9.py")
M = importlib.util.module_from_spec(sp)
sp.loader.exec_module(M)
M.loi, M.y_dung, M.y_sai = (lambda k, x: x), (lambda d, x: x), (lambda d, k, x: x)
NT = {2, 3, 5, 7, 11, 13}
XX = range(1, 7)


def dk_so(t):
    """Điều kiện về một số, đọc từ lời văn -> hàm kiểm tra."""
    so = [int(x) for x in re.findall(r"\$(\d+)\$", t)]
    for mau, f in (("không lớn hơn", lambda x: x <= so[0]), ("lẻ lớn hơn", lambda x: x % 2 == 1 and x > so[0]), ("chẵn lớn hơn", lambda x: x % 2 == 0 and x > so[0]),
                   ("lớn hơn", lambda x: x > so[0]), ("nhỏ hơn", lambda x: x < so[0]), ("chia hết cho", lambda x: x % so[0] == 0), ("ước của", lambda x: so[0] % x == 0),
                   ("nguyên tố", lambda x: x in NT), ("số chẵn", lambda x: x % 2 == 0), ("số lẻ", lambda x: x % 2 == 1), ("bằng", lambda x: x == so[0]), ("chấm", lambda x: x == so[0])):
        if mau in t:
            return f
    raise AssertionError(t)


def ti(om, f):
    om = list(om)
    return F(sum(1 for x in om if f(x)), len(om))


@lru_cache(None)
def chon(loai, r):
    """{(số phần tử loại a, b, c): số cách} khi chọn r phần tử, liệt kê từng cách chọn."""
    kq = {}
    for t in combinations(loai, r):
        k = (t.count("a"), t.count("b"), t.count("c"))
        kq[k] = kq.get(k, 0) + 1
    return kq


def xs_chon(loai, r, f):
    d = chon(loai, r)
    return F(sum(v for k, v in d.items() if f(*k)), sum(d.values()))


@lru_cache(None)
def xs_hang(n, kieu):
    """Người 0 và người 1 trong một hàng hoặc bàn tròn n chỗ: chỉ cần xét vị trí của hai người (các cặp vị trí đồng khả năng)."""
    f = {"giua": lambda a, b: a == n // 2, "haidau": lambda a, b: {a, b} == {0, n - 1}, "ngaytruoc": lambda a, b: b == a + 1, "truoc": lambda a, b: a < b,
         "khongdau": lambda a, b: a not in (0, n - 1), "canh": lambda a, b: (a - b) % n in (1, n - 1), "khongcanh": lambda a, b: (a - b) % n not in (1, n - 1),
         "doidien": lambda a, b: (a - b) % n == n / 2}[kieu]
    return ti(permutations(range(n), 2), lambda t: f(*t))


def hai_xx(t):
    """Điều kiện về hai con xúc xắc."""
    so = [int(x) for x in re.findall(r"\$(\d+)\$", t)]
    for mau, f in (("tích số chấm xuất hiện là số chẵn", lambda a, b: a * b % 2 == 0), ("là số lẻ", lambda a, b: a * b % 2 == 1), ("tích", lambda a, b: a * b == so[0]),
                   ("đều nhỏ hơn", lambda a, b: max(a, b) < so[0]), ("là số nguyên tố", lambda a, b: a + b in NT), ("chia hết cho", lambda a, b: (a + b) % so[0] == 0),
                   ("gấp đôi", lambda a, b: a == 2 * b or b == 2 * a), ("bằng nhau hoặc có tổng", lambda a, b: a == b or a + b == so[0]), ("ít nhất một con", lambda a, b: so[0] in (a, b)),
                   ("không nhỏ hơn", lambda a, b: a + b >= so[0]), ("hơn kém nhau", lambda a, b: abs(a - b) == so[0]), ("hoặc bằng", lambda a, b: a + b in so[:2]),
                   ("tổng", lambda a, b: a + b == so[0]), ("Tổng", lambda a, b: a + b == so[0])):
        if mau in t:
            return lambda c: f(*c)
    raise AssertionError(t)


def xs(de):
    """Xác suất (hoặc số phần tử, số cần tìm) tính lại từ lời đề."""
    s = [int(x) for x in re.findall(r"\$(\d+)\$", de)]
    hoi = re.search(r"(?:xác suất để|Xác suất để|probability that) (.*)", de)
    hoi = hoi[1] if hoi else ""
    co = lambda *m: all(x in de for x in m)  # noqa: E731
    # ----- số phần tử của biến cố
    if "số phần tử $n(A)$" in de:
        bc = re.search(r"``(.*?)''", de)[1]
        if co("đồng xu", "xúc xắc"):
            m, n, d = re.match(r"Đồng xu xuất hiện mặt (\S+) (hoặc|và) số chấm trên con xúc xắc (.*)", bc).groups()
            f = dk_so(d)
            return sum(1 for a, b in product((0, 1), XX) if ((a or f(b)) if n == "hoặc" else (a and f(b))))
        if co("tấm thẻ gồm các màu"):
            mau = re.search(r"các màu: (.*?);", de)[1].split(", ")
            n = s[1]
            assert s[0] == n * len(mau)
            m, d = re.match(r"Rút được thẻ màu (.*?) hoặc thẻ (.*)", bc).groups()
            return sum(1 for a, b in product(mau, range(1, n + 1)) if a == m or dk_so(d)(b))
        if co("hai con xúc xắc"):
            return sum(map(hai_xx(bc), product(XX, XX)))
        return sum(1 for a, b in product(range(1, s[0] + 1), range(1, s[3] + 1)) if (a > b if "lớn hơn" in bc else a + b == int(re.search(r"\$(\d+)\$", bc)[1])))
    if r"$\overline{A}$ có bao nhiêu" in de:
        n = 6 if "xúc xắc" in de else s[0] if "tấm thẻ" in de else s[0]
        f = dk_so(re.search(r"``(.*?)''", de)[1])
        return sum(1 for x in range(1, n + 1) if not f(x))
    # ----- ước tính
    if "ước tính" in de:
        if co("hai con xúc xắc"):
            p = ti(product(XX, XX), lambda c: sum(c) == s[1])
            return p * s[0]
        if co("viên bi"):
            return F(s[0], s[0] + s[1]) * s[2]
        if co("gian hàng"):
            return F(s[1], s[0]) * s[2]
        return ti(XX, dk_so(de.split("xuất hiện mặt")[1])) * s[0]
    # ----- biết xác suất, tìm số phần tử
    if re.search(r"bằng \$\\dfrac|là \$\\dfrac", de):
        p = F(*[int(x) for x in re.search(r"\\dfrac\{(\d+)\}\{(\d+)\}", de).groups()])
        if co("bỏ thêm"):
            return next(x for x in range(1, 200) if F(s[0] + x, s[0] + s[1] + x) == p)
        if re.search("hai bạn|hai viên", de):
            r = [n for n in range(s[0] + 1, 60) if ti(combinations(range(n), 2), lambda t: t[1] < s[0]) == p]
            assert len(r) == 1
            return r[0]
        return next(x for x in range(1, 200) if F(s[0], s[0] + x) == p)
    # ----- lấy từ các hộp
    if co("Có ba hộp, mỗi hộp"):
        om = product(range(1, s[0] + 1), repeat=3)
        k = int(re.search(r"bằng \$(\d+)\$", hoi)[1]) if "tổng" in hoi else 0
        return ti(om, (lambda t: sum(t) == k) if k else (lambda t: len(set(t)) == 1) if "giống nhau" in hoi else (lambda t: len(set(t)) == 3))
    if co("Có ba hộp: "):
        hop = [x.split(", ") for x in re.findall(r"viên bi có màu ([^;(]*?)(?:;| \()", de)]
        assert len(hop) == 3 and [len(h) for h in hop] == [int(x) for x in re.findall(r"đựng \$(\d)\$", de)]
        m = re.search(r"viên bi (xanh dương|đỏ)", hoi)
        return ti(product(*hop), (lambda t: len(set(t)) == 1) if "cùng màu" in hoi else (lambda t: t.count(m[1]) == 1) if "đúng một" in hoi else (lambda t: m[1] not in t))
    if co("hộp $II$"):
        k = re.search(r"bằng \$(\d+)\$", hoi)
        f = (lambda t: sum(t) == int(k[1])) if "tổng" in hoi else (lambda t: t[0] * t[1] % 2) if "tích" in hoi else (lambda t: t[0] == t[1]) if "bằng nhau" in hoi else (lambda t: t[0] > t[1])
        return ti(product(range(1, s[0] + 1), range(1, s[3] + 1)), f)
    if re.search("^(Hộp thứ nhất|Tổ 1|Giỏ thứ nhất)", de):
        a, b, c, d = s
        return ti(product("x" * a + "y" * b, "x" * c + "y" * d), lambda t: (t[0] == t[1]) == (" cùng " in hoi))
    if co("sơn các màu"):
        A, B = [x.split(", ") for x in re.findall(r"sơn các màu ([^.;]*)", de)]
        assert [len(A), len(B)] == s
        return ti(product(A, B), lambda t: (t[0] == t[1]) == ("cùng màu" in hoi))
    if co("Bạn Mai lần lượt tung"):
        chu = re.findall(r"\$([A-D])\$", de.split(" rồi rút")[0])
        n, c, le = s[1], re.search(r"chữ \$([A-D])\$", hoi)[1], "số lẻ" in hoi
        assert len(chu) == s[0]
        return ti(product((0, 1), chu, range(1, n + 1)), lambda t: (t[0] or "đồng xu" not in hoi) and ((t[1] == c) != ("không dừng" in hoi)) and t[2] % 2 == le)
    # ----- đồng xu, xúc xắc
    if co("một đồng xu cân đối và gieo một con xúc xắc"):
        m, n, d = re.search(r"đồng xu xuất hiện mặt (\S+) (hoặc|và) số chấm trên con xúc xắc (.*?)(?:\.|\?| là bao|$)", hoi).groups()
        f = dk_so(d)
        return ti(product((0, 1), XX), lambda t: (t[0] or f(t[1])) if n == "hoặc" else (t[0] and f(t[1])))
    if co("ba con xúc xắc"):
        k = [int(x) for x in re.findall(r"\$(\d+)\$", hoi)]
        return ti(product(XX, repeat=3), (lambda t: sum(t) == k[0]) if "tổng" in hoi else (lambda t: len(set(t)) == 3) if "đôi một khác" in hoi else
                  (lambda t: len(set(t)) < 3) if "ít nhất hai" in hoi else (lambda t: t.count(k[0]) == 1))
    if co("hai con xúc xắc"):
        return ti(product(XX, XX), hai_xx(hoi))
    if co("mũi tên", "ba lần"):
        return ti(product(range(s[0]), repeat=3), lambda t: (len(set(t)) == 3) == ("ba phần khác nhau" in hoi))
    # ----- đời sống
    if co("người con"):
        n, x = s[0], "trai" if re.search("con trai", hoi) else "gái"
        k = int((re.search(r"đúng \$(\d)\$", hoi) or [0, 1])[1])
        f = (lambda t: t[0] == x) if "đầu lòng" in hoi else (lambda t: x in t) if "ít nhất" in hoi else (lambda t: t.count(x) == k)
        return ti(product(("trai", "gái"), repeat=n), f)
    if co("đi du lịch"):
        k = int((re.search(r"đúng \$(\d)\$", hoi) or [0, 1])[1])
        f = (lambda t: 0 in t) if "không mưa" in hoi else (lambda t: sum(t) <= 1) if "nhiều nhất" in hoi else (lambda t: sum(t) == k)
        return ti(product((0, 1), repeat=s[0]), f)
    if co("Ba bạn Hà, Nam, Vy"):
        return ti(product(range(s[0]), repeat=3), (lambda t: len(set(t)) == 1) if "cả ba" in hoi else (lambda t: len(set(t)) == 3) if "khác nhau" in hoi else (lambda t: t[0] not in t[1:]))
    # ----- tổ hợp
    if co("bốc thăm"):
        n, r = s[1] if False else int(re.search(r"ldots; (\d+)\$", de)[1]), s[0]
        return ti(combinations(range(n), r), lambda t: sum(x < r for x in t) == s[-1])
    if re.search("viên bi vàng|khối 12|quả lê", de):
        a, b, c, r = s[:4]
        k = [int(x) for x in re.findall(r"\$(\d+)\$", hoi)]
        k = k or s[4:]
        if "ít nhất" in de:
            return xs_chon("a" * a + "b" * b + "c" * c, r, lambda x, y, z: x >= 2)
        return xs_chon("a" * a + "b" * b + "c" * c, r, lambda x, y, z: [x, y, z] == s[4:7])
    if co("bàn tròn"):
        return xs_hang(s[0], "khongcanh" if "không ngồi cạnh" in hoi else "canh" if "ngồi cạnh" in hoi else "doidien")
    if co("hàng dọc"):
        return xs_hang(s[0], "giua" if "chính giữa" in hoi else "haidau" if "hai đầu" in hoi else "ngaytruoc" if "ngay trước" in hoi else "khongdau" if "không đứng ở đầu" in hoi else "truoc")
    raise AssertionError(de)


tp = lambda t: F(t.replace(",", "."))  # noqa: E731


def gt(t):
    m = re.fullmatch(r"\\dfrac\{(\d+)\}\{(\d+)\}", t)
    return F(int(m[1]), int(m[2])) if m else tp(t)


SO = {"B26_TH150_MC_A_02": 5, "B26_TH150_SA_A_02": 5, "B26_TH150_SA_B_01": 3, "B27_TH151_MC_B_01": 10, "B27_TH151_SA_B_01": 10, "B27_TH151_MC_A_02": 6, "B27_TH151_SA_A_02": 6,
      "B27_TH154_MC_A_02": 8, "B27_TH154_SA_A_02": 8, "B27_TH154_MC_B_01": 8, "B27_TH154_SA_B_01": 8, "B27_VD155_MC_C_01": 6, "B27_VD155_SA_C_01": 6, "B27_VD155_MC_D_01": 5,
      "B27_VD155_SA_D_01": 5, "B27_VD155_MC_E_01": 5, "B27_VD155_SA_E_01": 5, "B27_VD155_MC_F_01": 6, "B27_VD155_SA_F_01": 5, "B27_VD155_MC_A_02": 5, "B27_VD155_MC_H_01": 3,
      "B27_VD155_SA_H_01": 3, "B27_VD155_MC_G_01": 1, "B27_VD155_SA_G_01": 1}


@pytest.mark.parametrize("ten", SO)
def test_dap_so(ten):
    f, kieu = getattr(M, "L10_C9_" + ten), set()
    for hat in range(LAN):
        random.seed(hat)
        t = f(1)
        de = re.sub(r"\s+", " ", re.split(r"\\choice|\\shortans", t)[0].split("\n", 1)[1]).strip()
        kieu.add(re.sub(r"\$[^$]*\$", "#", de)[-170:])
        d = F(xs(re.sub(r" (?:Viết|Hãy viết|Kết quả|Ghi)[^.]*số thập phân.*$", "", de)))
        if "_MC_" in ten:
            pa = re.findall(r"^(?:\\choice)?\{(\\True )?\$ ?([^$]*)\$\}$", t, re.M)
            assert len(pa) == 4 and len({x for _, x in pa}) == 4, t
            v = [gt(x) for c, x in pa if c]
            assert len(v) == 1 and (v[0] == d or ("phần trăm" in de and abs(v[0] - d) <= F(5, 1000))), (hat, d, t)
        else:
            kq = re.search(r"\\shortans\{ ?\$([\d,]+)\$\}", t)[1]
            assert len(kq) <= 4 and (tp(kq) == d or ("phần trăm" in de and abs(tp(kq) - d) <= F(5, 1000))), (hat, d, t)
    assert len(kieu) >= SO[ten], sorted(kieu)


def test_bien_co_doi_tap_hop():
    for hat in range(LAN):
        random.seed(hat)
        t = M.L10_C9_B26_TH150_MC_B_01(1)
        de = t.split("\\choice")[0]
        n = 6 if "xúc xắc" in de else int(re.search(r"đến \$(\d+)\$", de)[1])
        f = dk_so(re.search(r"``(.*?)''", de)[1])
        d = [x for x in range(1, n + 1) if not f(x)]
        pa = re.findall(r"^(?:\\choice)?\{(\\True )?.*\\\{([\d; ]+)\\\}\$\}$", t, re.M)
        assert len(pa) == 4 and [[int(x) for x in p.split(";")] == d for _, p in pa] == [bool(c) for c, _ in pa], t


def test_cap_bien_co_doi():
    """Dựng không gian mẫu cho từng tình huống rồi kiểm tra MỌI cặp trong DOI9."""
    XUC = {"lớn hơn $4$": lambda x: x > 4, "không lớn hơn $4$": lambda x: x <= 4, "là số chẵn": lambda x: x % 2 == 0, "là số lẻ": lambda x: x % 2, "nhỏ hơn $3$": lambda x: x < 3, "lớn hơn $2$": lambda x: x > 2,
           "nhỏ hơn $4$": lambda x: x < 4, "là số nguyên tố": lambda x: x in NT, "là số chẵn lớn hơn $2$": lambda x: x in (4, 6), "bằng $1$": lambda x: x == 1, "bằng $6$": lambda x: x == 6}
    BI = {"Lấy được bi xanh": "x", "Lấy được bi đỏ hoặc bi vàng": "dv", "Lấy được bi đỏ": "d", "Không lấy được bi đỏ": "xv", "Lấy được bi vàng": "v", "Lấy được bi xanh hoặc bi đỏ": "xd"}
    TRAN = {"Đội $X$ thắng": "X", "Đội $X$ không thắng": "HY", "Trận đấu có tỉ số hoà": "H", "Có một đội thắng": "XY", "Đội $Y$ thua": "X", "Đội $Y$ không thua": "HY", "Đội $Y$ thắng": "Y", "Đội $X$ thua": "Y"}
    CHON = {"Hai bạn được chọn cùng là nam": (0,), "Có ít nhất một bạn nữ được chọn": (1, 2), "Hai bạn được chọn cùng giới tính": (0, 2), "Hai bạn được chọn khác giới tính": (1,),
            "Hai bạn được chọn cùng là nữ": (2,), "Có ít nhất một bạn nam được chọn": (0, 1), "Có đúng một bạn nữ được chọn": (1,)}
    XU = {"Cả hai lần xuất hiện mặt ngửa": {"NN"}, "Có ít nhất một lần xuất hiện mặt sấp": {"NS", "SN", "SS"}, "Hai lần xuất hiện cùng một mặt": {"NN", "SS"}, "Hai lần xuất hiện hai mặt khác nhau": {"NS", "SN"},
          "Cả hai lần xuất hiện mặt sấp": {"SS"}, "Có ít nhất một lần xuất hiện mặt ngửa": {"NN", "NS", "SN"}, "Có đúng một lần xuất hiện mặt ngửa": {"NS", "SN"},
          "Lần thứ nhất xuất hiện mặt ngửa": {"NN", "NS"}, "Lần thứ hai xuất hiện mặt sấp": {"NS", "SS"}}
    bang = [("XYH", TRAN), ("xdv", BI), (XX, None), ((0, 1, 2), CHON), (("NN", "NS", "SN", "SS"), XU)]
    for (mo, dung, sai), (om, b) in zip(M.DOI9, bang):
        tap = lambda e: {x for x in om if (XUC[e.replace("Số chấm ", "")](x) if b is None else x in b[e])}  # noqa: E731
        doi = lambda c: tap(c[0]) | tap(c[1]) == set(om) and not tap(c[0]) & tap(c[1])  # noqa: E731
        assert all(map(doi, dung)) and not any(map(doi, sai)), mo
    for hat in range(60):
        random.seed(hat)
        t = M.L10_C9_B26_NB147_MC_A_02(1)
        assert t.count("\\True") == 1 and len(set(re.findall(r"^(?:\\choice)?\{(.*)\}$", t, re.M))) == 4


def y_tl(t):
    y = [(a.strip(), b.strip().strip("$")) for a, b in re.findall(r"\\item (.*?) \\SA\[4\]\{(.*)\}$", t, re.M)]
    assert len(y) == 2, t
    return t.split("\\begin{listEX}")[0], y


def dk_xu(t):
    """Điều kiện về ba lần tung đồng xu."""
    for mau, f in (("hai lần liên tiếp xuất hiện mặt ngửa", lambda s: "NN" in s), ("Mặt ngửa xuất hiện đúng hai lần", lambda s: s.count("N") == 2), ("Mặt sấp xuất hiện đúng hai lần", lambda s: s.count("S") == 2),
                   ("Ba lần xuất hiện cùng một mặt", lambda s: s in ("SSS", "NNN")), ("Lần thứ nhất xuất hiện mặt ngửa", lambda s: s[0] == "N"),
                   ("Lần thứ hai và lần thứ ba xuất hiện cùng", lambda s: s[1] == s[2]), ("Mặt ngửa xuất hiện đúng một lần", lambda s: s.count("N") == 1),
                   ("Lần thứ nhất và lần thứ ba xuất hiện hai mặt khác nhau", lambda s: s[0] != s[2]), ("mặt ngửa xuất hiện ít nhất hai lần", lambda s: s.count("N") > 1),
                   ("ít nhất một lần xuất hiện mặt sấp", lambda s: "S" in s), ("nhiều nhất một lần", lambda s: s.count("N") < 2), ("ba lần không xuất hiện cùng một mặt", lambda s: s not in ("SSS", "NNN"))):
        if mau in t:
            return f
    raise AssertionError(t)


def test_tu_luan():
    for hat in range(LAN):
        random.seed(hat)
        xu = ["".join(x) for x in product("SN", repeat=3)]
        _, y = y_tl(M.L10_C9_TH150_TH154_TL_A_01(1))
        assert set(re.search(r"\\\{(.*)\\\}", y[0][1])[1].split("; ")) == {x for x in xu if dk_xu(y[0][0])(x)}, y
        assert gt(y[1][1]) == ti(xu, dk_xu(y[1][0])), y

        de, y = y_tl(M.L10_C9_TH150_TH154_TL_A_02(1))
        chu, so = re.findall(r"\$([a-e])\$", de), [int(x) for x in re.findall(r"\$(\d)\$", de.split("ghi các số")[1])]
        c = re.search(r"chữ \$([a-e])\$", y[0][0])[1]
        assert set(re.search(r"\\\{(.*)\\\}", y[0][1])[1].split("; ")) == {"%s%d" % (c, x) for x in so}, y
        assert gt(y[1][1]) == ti(product(chu, so), lambda t: t[0] != c and t[1] % 2 == ("số lẻ" in y[1][0])), y

        _, y = y_tl(M.L10_C9_TH151_TH152_TL_A_01(1))
        for q, d in y:
            assert gt(d) == ti(product(XX, XX), hai_xx(q)), y

        de, y = y_tl(M.L10_C9_TH151_TH152_TL_A_02(1))
        a, b, r = [int(x) for x in re.findall(r"\$(\d+)\$", de)]
        i, j = [int(x) for x in re.findall(r"\$(\d)\$", y[0][0])]
        assert i + j == r and gt(y[0][1]) == xs_chon("a" * a + "b" * b, r, lambda x, z, _: x == i), y
        assert gt(y[1][1]) == xs_chon("a" * a + "b" * b, r, lambda x, z, _: z >= 1), y

        de, y = y_tl(M.L10_C9_B27_VD155_TL_G_01(1))
        n, r = int(re.search(r"ldots; (\d+)\$", de)[1]), int(re.search(r"chọn \$(\d)\$ số", de)[1])
        k = int((re.search(r"đúng \$(\d)\$", y[1][0]) or [0, 0])[1])
        om = list(combinations(range(n), r))
        assert gt(y[0][1]) == F(1, len(om)) and gt(y[1][1]) == ti(om, lambda t: sum(x < r for x in t) == k), y


def test_moi_tinh_huong_nhieu_cau_dan():
    """Cô Lan 01/01/2027: mỗi tình huống có nhiều câu dẫn; câu đặc biệt thì 1, 2 cách cũng được - ở đây yêu cầu từ 2 cách."""
    import cach_hoi_chung as C
    che, kieu = (lambda x: re.sub(r"\$[^$]*\$", "#", x)), {}
    tach = lambda t: re.split(r"\\choice|\\shortans", t)[0]  # noqa: E731
    for h in SO:
        for s in range(40):
            random.seed(s)
            a = getattr(M, "L10_C9_" + h).__wrapped__(1)
            k = che(tach(a))
            if k not in kieu:
                kieu[k] = {che(tach(C.doi_ca_chuoi(a, random.Random(i)))) for i in range(25)}
    it = [k for k, v in kieu.items() if len(v) < 2]
    assert not it, it
