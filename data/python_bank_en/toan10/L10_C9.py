# ==========================================
# CHƯƠNG 9 (lớp 10): TÍNH XÁC SUẤT THEO ĐỊNH NGHĨA CỔ ĐIỂN
#   Bài 26. Biến cố và định nghĩa cổ điển của xác suất
#   Bài 27. Thực hành tính xác suất theo định nghĩa cổ điển
#
# Nguồn: tệp LopXChuong9.py của cô Lan, chuyển sang chuẩn ngân hàng
# (đổi tên hàm theo ID, bỏ lệnh gọi ở mức mô-đun, vá ký tự thoát).
# Nội dung toán và lời giải giữ NGUYÊN như cô viết.
# ==========================================
import math
import re
import random
import numpy.random as np
from sympy import *

from num2words import num2words   # viet so bang chu tieng Viet

from math_type import *
from DefChung import calculate_coefficient, calculate_permutations
import DefChung as dc



# ---- Gieo dong xu n lan, tat ca cung mot mat (thi nghiem lap) ----
# (tên cũ của cô: K10_9_TN_1_H)
# ---------------------------------------------------------------------
# KHUNG CHUNG NHIỀU TÌNH HUỐNG (CLAUDE 29/12/2026, cô Lan cho tự nghĩ thêm; cô duyệt lại).
# Mỗi kiểu bài là một hàm không tham số trả về (đề, số kết quả thuận lợi, số kết quả có thể, các xác suất nhiễu, lời giải).
# Trắc nghiệm viết đáp số bằng phân số; trả lời ngắn (và khi mẫu số quá lớn) viết số thập phân, đề ghi rõ cách làm tròn.
# ---------------------------------------------------------------------
from fractions import Fraction as _Ps9

XD9 = "\\\\\n"


def _xoay9(n):
    """Dãy chỉ mục 0..n-1 xáo ngẫu nhiên, hết một vòng mới lặp lại."""
    while True:
        yield from random.sample(range(n), n)


def _tex9(x):
    x = _Ps9(x)
    return "%d" % x.numerator if x.denominator == 1 else r"\dfrac{%d}{%d}" % (x.numerator, x.denominator)


def _tp9(x, n=2):
    """Số thập phân làm tròn đến n chữ số (nửa làm tròn lên), dấu phẩy, bỏ số 0 thừa."""
    k = math.floor(_Ps9(x) * 10 ** n + _Ps9(1, 2))
    s = ("%d.%0*d" % (k // 10 ** n, n, k % 10 ** n)).rstrip("0").rstrip(".")
    return s.replace(".", ".")


def _ma9(dapso, nhieu, uu_tien=False):
    """MÃ LỖI (29/12/2026, bảng data/ma_loi/L10_C9.json, cô Lan duyệt lại). nhieu: giá trị hoặc cặp (giá trị, mã NN).
    Trả (danh sách giá trị, {giá trị: mã}). Một giá trị ứng với hai lỗi khác nhau thì KHÔNG gắn mã (chỉ gắn khi chắc chắn).
    uu_tien: đưa giá trị có mã lên trước (câu trả lời ngắn chỉ giữ ba giá trị)."""
    gt, ma = [], {}
    for x in nhieu:
        v, k = x if isinstance(x, tuple) else (x, None)
        if v == dapso:
            continue
        if v not in gt:
            gt.append(v)
            ma[v] = k
        elif k is not None and ma[v] is None:
            ma[v] = k
        elif k is not None and ma[v] != k:
            ma[v] = 0
    if uu_tien:
        gt.sort(key=lambda v: not ma[v])
    return gt, {v: k for v, k in ma.items() if k}


def _gan9(v, ma, khuon="$%s$"):
    """Chuỗi phương án nhiễu, kèm mã lỗi nếu có."""
    return loi(ma[v], khuon % v) if v in ma else khuon % v


def _xs9(socau, cac_kieu, dang):
    """Sinh socau câu tính xác suất, đề đôi một khác nhau. dang 1: trắc nghiệm; dang 2: trả lời ngắn."""
    xoay, da_co, cau, thu = _xoay9(len(cac_kieu)), set(), "", 0
    while len(da_co) < socau:
        thu += 1
        if thu > 400 * socau:
            raise CauHongError("Chuong 9: khong sinh du %d cau khac nhau" % socau)
        de, tu, mau, nhieu, giai = cac_kieu[next(xoay)]()
        p = _Ps9(tu, mau)
        if de in da_co or not 0 < p < 1 or ((dang == 2 or p.denominator > 2000) and not _Ps9(1, 20) <= p <= _Ps9(19, 20)):
            continue
        da_co.add(de)
        nhieu, ma = _ma9(p, [(_Ps9(x[0]), x[1]) if isinstance(x, tuple) else _Ps9(x) for x in nhieu])
        nhieu = [x for x in nhieu if 0 < x < 1]
        giai += XD9 + r"Hence the required probability is $\dfrac{%d}{%d}" % (tu, mau)
        if dang != 2 and p.denominator <= 2000:
            if p.denominator != mau:
                giai += " = " + _tex9(p)
            ds = nhieu + [_Ps9(tu + j, mau) for j in (1, -1, 2, -2, 3, -3) if 0 < tu + j < mau] + [_Ps9(j, 2 * mau) for j in range(1, min(2 * mau, 16))]
            ds = [x for i, x in enumerate(ds) if x != p and x not in ds[:i]][:3]
            cau += MC_SA_answer_text(de, "$%s$" % _tex9(p), [loi(ma[x], "$%s$" % _tex9(x)) if x in ma else "$%s$" % _tex9(x) for x in ds], giai + "$.", 0, 0, dang)
            continue
        dap = _tp9(p)
        if _Ps9(p) * 100 == int(p * 100):
            giai += " = %s$." % dap
            de += " " + r"Give the answer as a decimal."
        else:
            giai += r" \approx %s$." % dap
            de += " " + r"Give the answer as a decimal, rounded to the nearest hundredth."
        ds, ma = _ma9(dap, [(_tp9(x), ma.get(x)) for x in nhieu + [p + _Ps9(j, 25) for j in (1, -1, 2, -2, 3, -3, 4, -4)] if _Ps9(1, 100) <= x < 1],
                      uu_tien=dang == 2)
        ds = ds[:3]
        cau += MC_SA_answer_text(de, "$%s$" % dap, [_gan9(x, ma) for x in ds], giai, 0, 0, dang)
    return cau


def _hai_xuc_xac():
    return [(a, b) for a in range(1, 7) for b in range(1, 7)]


def _liet_ke9(cap):
    return "; ".join("$(%d;%d)$" % c for c in cap)


LY_36 = r"Each die has $6$ outcomes, so $n(\Omega) = 6\cdot 6 = 36$."


# ----- TH151: định nghĩa cổ điển, phép thử đơn giản -----
def _k_tong():
    s = random.randint(3, 11)
    cap = [c for c in _hai_xuc_xac() if sum(c) == s]
    de = (r"Two fair dice are rolled at the same time. Find the probability of the event $A$: ``The sum of the numbers on the two dice is $%d$''." % s)
    giai = LY_36 + XD9 + r"The outcomes favorable to $A$ are: %s. Therefore $n(A) = %d$." % (_liet_ke9(cap), len(cap))
    return de, len(cap), 36, [_Ps9(len(cap) + 1, 36), (_Ps9(len(cap), 6), 2), (_Ps9(1, 11), 3), (_Ps9(len(cap), 12), 2)], giai


def _k_hieu():
    d = random.randint(0, 4)
    cap = [c for c in _hai_xuc_xac() if abs(c[0] - c[1]) == d]
    de = (r"Two fair dice are rolled at the same time. Find the probability of the event $A$: ``The two dice show equal numbers''." if d == 0 else
          r"Two fair dice are rolled at the same time. Find the probability of the event $A$: ``The numbers on the two dice differ by $%d$''." % d)
    giai = LY_36 + XD9 + r"The outcomes favorable to $A$ are: %s. Therefore $n(A) = %d$." % (_liet_ke9(cap), len(cap))
    return de, len(cap), 36, [(_Ps9(6 - d, 36), 4), (_Ps9(1, 6), 3), (_Ps9(len(cap), 12), 2), _Ps9(len(cap) + 2, 36)], giai


def _k_the():
    n, k = random.choice([15, 20, 24, 25, 30, 40, 50]), random.randint(3, 9)
    m = n // k
    de = (r"A box has $%d$ identical cards numbered from $1$ to $%d$. One card is drawn at random. Find the probability that the number on the card is divisible by $%d$." % (n, n, k))
    giai = (r"One of $%d$ cards is drawn, so $n(\Omega) = %d$." % (n, n)
            + XD9 + r"The numbers from $1$ to $%d$ divisible by $%d$ are the multiples of $%d$: from $%d$ to $%d$, there are $%d$ of them." % (n, k, k, k, m * k, m))
    return de, m, n, [_Ps9(m + 1, n), (_Ps9(1, k), 5), (_Ps9(k, n), 5), (1 - _Ps9(m, n), 6)], giai


TH151_HAI_LOAI = [
    (r"Choose $2$ students at random from a group of $%d$ boys and $%d$ girls. Find the probability of choosing $1$ boy and $1$ girl.",
     r"Choose $2$ students at random from a group of $%d$ boys and $%d$ girls. Find the probability that the two chosen students have the same gender."),
    (r"A pen case has $%d$ blue pens and $%d$ black pens. Take $2$ pens at random at the same time. Find the probability of getting $1$ blue pen and $1$ black pen.",
     r"A pen case has $%d$ blue pens and $%d$ black pens. Take $2$ pens at random at the same time. Find the probability that the two pens have the same color."),
    (r"A bookcase has $%d$ Math books and $%d$ Physics books, all different. Take $2$ books at random. Find the probability of getting $1$ Math book and $1$ Physics book.",
     r"A bookcase has $%d$ Math books and $%d$ Physics books, all different. Take $2$ books at random. Find the probability that the two books are of the same subject."),
]


def _k_hai_loai(mau):
    a, b = random.randint(3, 9), random.randint(3, 9)
    n, C = a + b, math.comb
    om = C(n, 2)
    ly = r"Choosing $2$ out of $%d$ elements, regardless of order: $n(\Omega) = C_{%d}^{2} = %d$." % (n, n, om)
    if random.random() < 0.5:
        return (mau[0] % (a, b), a * b, om, [(_Ps9(a + b, om), 7), (_Ps9(a * b, n * n), 2), (1 - _Ps9(a * b, om), 6)],
                ly + XD9 + r"By the multiplication rule, the number of favorable outcomes is $%d\cdot %d = %d$." % (a, b, a * b))
    t = C(a, 2) + C(b, 2)
    return (mau[1] % (a, b), t, om, [(_Ps9(C(a, 2), om), 8), (_Ps9(C(b, 2), om), 8), (_Ps9(a * b, om), 6)],
            ly + XD9 + r"The number of favorable outcomes is $C_{%d}^{2} + C_{%d}^{2} = %d + %d = %d$." % (a, b, C(a, 2), C(b, 2), t))


def _k_so_hai_chu_so():
    k = random.choice([4, 5, 6, 7, 8, 9, 0])
    if k == 0:
        de = r"A two-digit natural number is chosen at random. Find the probability that its two digits are equal."
        t, ly = 9, r"The two-digit numbers with equal digits are $11; 22; \ldots; 99$, which are $9$ numbers."
    else:
        de = r"A two-digit natural number is chosen at random. Find the probability that it is divisible by $%d$." % k
        ds = [x for x in range(10, 100) if x % k == 0]
        t = len(ds)
        ly = r"The two-digit numbers divisible by $%d$ are $%d; %d; \ldots; %d$, which are $(%d - %d) : %d + 1 = %d$ numbers." % (k, ds[0], ds[1], ds[-1], ds[-1], ds[0], k, t)
    return de, t, 90, [(_Ps9(t, 100), 2), _Ps9(t + 1, 90), _Ps9(t - 1, 90), (_Ps9(t, 99), 2)], r"There are $90$ two-digit natural numbers, so $n(\Omega) = 90$." + XD9 + ly


def _k_bi_doi():
    """Bài gốc của cô Lan (K10_9_Ngan_3_VD): chọn bi, biến cố đối của "toàn một màu" / "có cả hai màu"."""
    r = random.randint(3, 4)
    a, b = random.randint(r, 9), random.randint(r, 9)
    n, C = a + b, math.comb
    om, cung = C(n, r), C(a, r) + C(b, r)
    MOT, HAI = r"are all red or all blue", r"include both red and blue ones"
    toan = random.random() < 0.5
    dk, doi, t = (MOT, HAI, om - cung) if toan else (HAI, MOT, cung)
    de = (r"Choose $%d$ marbles at random from a bag of $%d$ red marbles and $%d$ blue marbles, all different. Let $A$ be the event: ``The $%d$ marbles %s''. Find $P\left(\overline{A}\right)$."
          % (r, a, b, r, dk))
    giai = (r"The sample space has $n(\Omega) = C_{%d}^{%d} = %d$ elements. The event $\overline{A}$ is: ``The $%d$ marbles %s''." % (n, r, om, r, doi)
            + XD9 + r"The number of ways to choose all red or all blue marbles is $C_{%d}^{%d} + C_{%d}^{%d} = %d$." % (a, r, b, r, cung))
    if toan:
        giai += XD9 + r"Therefore $n\left(\overline{A}\right) = %d - %d = %d$." % (om, cung, t)
    return de, t, om, [(_Ps9(om - t, om), 6), (_Ps9(C(a, r), om), 8 if not toan else None), (_Ps9(C(b, r), om), 8 if not toan else None)], giai


def _k_cau_da_hoc():
    n, r = random.randint(10, 20), 2
    m = random.randint(n // 2, n - 3)
    om, t = math.comb(n, r), math.comb(m, r)
    de = (r"A review list has $%d$ questions, and Dung has learned $%d$ of them. In the test, the teacher chooses $2$ questions of the list at random. Find the probability that Dung has learned both chosen questions." % (n, m))
    giai = (r"Choosing $2$ out of $%d$ questions: $n(\Omega) = C_{%d}^{2} = %d$." % (n, n, om)
            + XD9 + r"Choosing $2$ out of the $%d$ learned questions: $C_{%d}^{2} = %d$ favorable outcomes." % (m, m, t))
    return de, t, om, [(_Ps9(m, n), 9), (_Ps9(m * m, n * n), 10), _Ps9(2, m)], giai


def _kieu_th151():
    return ([_k_tong, _k_hieu, _k_the, _k_so_hai_chu_so, _k_bi_doi, _k_cau_da_hoc] + [lambda m=m: _k_hai_loai(m) for m in TH151_HAI_LOAI])


# ----- TH152: biến cố đối -----
def _k_it_nhat_mot_mat():
    n, m = random.randint(2, 9), random.randint(1, 6)
    de = r"A fair die is rolled $%d$ times in a row. Find the probability that the number $%d$ appears at least once." % (n, m)
    a, b = 6 ** n, 5 ** n
    giai = (r"The sample space has $n(\Omega) = 6^{%d} = %d$ elements." % (n, a)
            + XD9 + r"The complementary event is: ``The number $%d$ never appears'', with $5^{%d} = %d$ favorable outcomes." % (m, n, b)
            + XD9 + r"Therefore the number of outcomes favorable to the given event is $%d - %d = %d$." % (a, b, a - b))
    return de, a - b, a, [(_Ps9(b, a), 1), (_Ps9(1, 6), 2), _Ps9(5, 6), _Ps9(n, 6 * n + 6)], giai


def _k_it_nhat_mot_ngua():
    n, mat, kia = random.randint(3, 6), *random.choice([(r"heads", r"tails"), (r"tails", r"heads")])
    de = random.choice([r"A fair coin is tossed $%d$ times in a row. Find the probability of getting at least one %s.",
                        r"Toss $%d$ fair coins at the same time. Find the probability that at least one coin shows %s."]) % (n, mat)
    giai = (r"The sample space has $n(\Omega) = 2^{%d} = %d$ elements." % (n, 2 ** n)
            + XD9 + r"The complementary event is: ``All show %s'', with $1$ favorable outcome." % kia
            + XD9 + r"Therefore the number of outcomes favorable to the given event is $%d - 1 = %d$." % (2 ** n, 2 ** n - 1))
    return de, 2 ** n - 1, 2 ** n, [(_Ps9(1, 2 ** n), 1), (_Ps9(1, 2), 2), (_Ps9(n, 2 ** n), 3), _Ps9(2 * n - 1, 2 * n)], giai


TH152_IT_NHAT = [
    (r"A group has $%d$ boys and $%d$ girls. Choose $%d$ students at random for classroom duty. Find the probability that at least one girl is chosen.", r"All the chosen students are boys"),
    (r"A box has $%d$ good items and $%d$ defective items. Take $%d$ items at random at the same time for inspection. Find the probability of getting at least one defective item.", r"All the items taken are good"),
    (r"A bag has $%d$ coconut candies and $%d$ orange candies. Take $%d$ candies at random at the same time. Find the probability of getting at least one orange candy.", r"All the candies taken are coconut candies"),
]


def _k_it_nhat_loai_hai(mau):
    de, doi = mau
    a, b, r = random.randint(5, 10), random.randint(2, 6), random.choice([2, 3])
    n, C = a + b, math.comb
    om, bu = C(n, r), C(a, r)
    giai = (r"The sample space has $n(\Omega) = C_{%d}^{%d} = %d$ elements." % (n, r, om)
            + XD9 + r"The complementary event is: ``%s'', with $C_{%d}^{%d} = %d$ favorable outcomes." % (doi, a, r, bu)
            + XD9 + r"Therefore the number of outcomes favorable to the given event is $%d - %d = %d$." % (om, bu, om - bu))
    return de % (a, b, r), om - bu, om, [(_Ps9(bu, om), 1), (_Ps9(b, n), 2), (_Ps9(C(b, r), om), 4), (_Ps9(b * C(a, r - 1), om), 3)], giai


def _k_khong_chia_het():
    N, k = random.choice([20, 25, 40, 50, 30, 60]), random.randint(3, 9)
    m = N // k
    de = (r"A positive integer not exceeding $%d$ is chosen at random. Let $A$ be the event ``The chosen number is divisible by $%d$''. Find the probability of the complementary event $\overline{A}$." % (N, k))
    giai = (r"The sample space consists of the numbers $1; 2; \ldots; %d$, so $n(\Omega) = %d$." % (N, N)
            + XD9 + r"The numbers divisible by $%d$ are $%d; \ldots; %d$, which are $%d$ numbers, so $n(A) = %d$." % (k, k, m * k, m, m)
            + XD9 + r"Therefore $n\left(\overline{A}\right) = %d - %d = %d$." % (N, m, N - m))
    return de, N - m, N, [(_Ps9(m, N), 1), _Ps9(N - m - 1, N), (_Ps9(k - 1, k), 5), _Ps9(N - k, N)], giai


def _k_hai_mat_doi():
    if random.random() < 0.4:
        de, doi, cap = (r"Two fair dice are rolled at the same time. Find the probability that the two dice show different numbers.",
                        r"The two dice show equal numbers", [c for c in _hai_xuc_xac() if c[0] == c[1]])
    else:
        t = random.randint(4, 6)
        de = r"Two fair dice are rolled at the same time. Find the probability that the sum of the numbers on the two dice is not less than $%d$." % t
        doi, cap = r"The sum of the numbers is less than $%d$" % t, [c for c in _hai_xuc_xac() if sum(c) < t]
    m = len(cap)
    giai = (LY_36 + XD9 + r"The complementary event is: ``%s'', with favorable outcomes: %s, which are $%d$ outcomes." % (doi, _liet_ke9(cap), m)
            + XD9 + r"Therefore the number of outcomes favorable to the given event is $36 - %d = %d$." % (m, 36 - m))
    return de, 36 - m, 36, [(_Ps9(m, 36), 1), _Ps9(35 - m, 36), (_Ps9(1, 2), 6)], giai


def _kieu_th152():
    return ([_k_it_nhat_mot_mat, _k_it_nhat_mot_ngua, _k_khong_chia_het, _k_hai_mat_doi] + [lambda m=m: _k_it_nhat_loai_hai(m) for m in TH152_IT_NHAT])


# ----- TH154: thí nghiệm lặp, sơ đồ hình cây -----
def _k_cung_mat():
    """Bài gốc của cô Lan (K10_9_TN_1_H): tất cả các mặt giống nhau."""
    n, mat = random.randint(3, 5), random.choice([r"tails", r"heads"])
    de = random.choice([r"A fair coin is tossed $%d$ times in a row. Let $E$ be the event: ``All the tosses show %s''. Find the probability of the event $E$.",
                        r"Toss $%d$ fair coins at the same time. Let $E$ be the event: ``All the coins show %s''. Find the probability of the event $E$."]) % (n, mat)
    giai = (r"Draw a tree diagram with $%d$ levels, each branch splitting into $2$ branches (tails, heads), so $n(\Omega) = 2^{%d} = %d$." % (n, n, 2 ** n)
            + XD9 + r"Only $1$ branch gives all %s." % mat)
    return de, 1, 2 ** n, [(_Ps9(1, n), 1), (_Ps9(1, 2 * n), 1), (_Ps9(1, n * n), 1), (_Ps9(1, 2), 2)], giai


def _k_dung_j_ngua():
    n = random.choice([3, 4])
    j = random.randint(1, n - 1)
    t = math.comb(n, j)
    de = r"A fair coin is tossed $%d$ times in a row. Using a tree diagram, find the probability that heads appears exactly $%d$ times." % (n, j)
    ds = [x for x in ("".join(y) for y in _day_SN(n)) if x.count("N") == j]
    giai = (r"The tree diagram has $%d$ levels, each branch splitting into $2$ branches $S$ (tails), $N$ (heads), so $n(\Omega) = 2^{%d} = %d$." % (n, n, 2 ** n)
            + XD9 + r"The branches with exactly $%d$ letters $N$ are: $%s$, which are $%d$ outcomes." % (j, "$; $".join(ds), t))
    return de, t, 2 ** n, [(_Ps9(j, n), 3), (_Ps9(1, 2 ** n), 4), _Ps9(j, 2 ** n), (_Ps9(1, 2), 2)], giai


def _day_SN(n):
    return [[("S", "N")[(x >> (n - 1 - i)) & 1] for i in range(n)] for x in range(2 ** n)]


def _k_xuc_xac_hai_lan():
    s = random.randint(3, 11)
    cap = [c for c in _hai_xuc_xac() if sum(c) == s]
    de = r"A fair die is rolled twice in a row. Find the probability that the sum of the two numbers is $%d$." % s
    giai = (r"The tree diagram has two levels, each branch splitting into $6$ branches, so $n(\Omega) = 6\cdot 6 = 36$."
            + XD9 + r"The branches with sum $%d$ are: %s, which are $%d$ outcomes." % (s, _liet_ke9(cap), len(cap)))
    return de, len(cap), 36, [(_Ps9(len(cap), 12), 1), (_Ps9(1, 11), 5), _Ps9(1, 6), _Ps9(len(cap) + 1, 36)], giai


def _k_bi_hoan_lai():
    a, b = random.sample(range(2, 8), 2)
    n = a + b
    kieu = random.randint(0, 1)
    de = (r"A box has $%d$ red marbles and $%d$ yellow marbles of the same size. A marble is taken at random, its color is recorded and it is put back in the box; then a marble is taken at random again. " % (a, b)
          + (r"Find the probability of getting a red marble both times." if kieu == 0 else r"Find the probability that the two marbles taken have different colors."))
    ly = r"Since the marble is put back, each time there are $%d$ outcomes, and $n(\Omega) = %d\cdot %d = %d$." % (n, n, n, n * n)
    if kieu == 0:
        return de, a * a, n * n, [(_Ps9(a, n), 2), (_Ps9(a * (a - 1), n * (n - 1)), 6), (_Ps9(2 * a, n * n), 7)], ly + XD9 + r"Each time there are $%d$ outcomes giving a red marble, so there are $%d\cdot %d = %d$ favorable outcomes." % (a, a, a, a * a)
    return (de, 2 * a * b, n * n, [(_Ps9(a * b, n * n), 4), (_Ps9(2 * a * b, n * (n - 1)), 6), (_Ps9(a * a + b * b, n * n), 8)],
            ly + XD9 + r"Red then yellow gives $%d\cdot %d = %d$ outcomes, and yellow then red also gives $%d$ outcomes, a total of $%d$ favorable outcomes." % (a, b, a * b, a * b, 2 * a * b))


def _k_kim_quay():
    n = random.choice([5, 6, 8, 10])
    m = random.randint(1, n - 2)
    de = (r"A disc is divided into $%d$ equal parts, $%d$ of which are painted red. The arrow at the center is spun twice, and each time it is equally likely to stop at any part. Find the probability that the arrow stops at a red part exactly once." % (n, m))
    giai = (r"Each spin has $%d$ outcomes, so $n(\Omega) = %d\cdot %d = %d$." % (n, n, n, n * n)
            + XD9 + r"Only the first spin stops at red: $%d\cdot %d = %d$ outcomes; only the second spin: also $%d$ outcomes. In total there are $%d$ favorable outcomes."
            % (m, n - m, m * (n - m), m * (n - m), 2 * m * (n - m)))
    return de, 2 * m * (n - m), n * n, [(_Ps9(m * (n - m), n * n), 4), (_Ps9(m, n), 2), _Ps9(m * m, n * n)], giai


def _k_doan_trac_nghiem():
    n = random.choice([2, 3])
    j = random.randint(0, n - 1)
    t = math.comb(n, j) * 3 ** (n - j)
    de = (r"A student randomly chooses answers for $%d$ multiple-choice questions, each with $4$ options and only one correct option. " % n
          + (r"Find the probability that the student answers all the questions incorrectly." if j == 0 else r"Find the probability that exactly $%d$ of the questions are answered correctly." % j))
    giai = r"The tree diagram has $%d$ levels, each branch splitting into $4$ branches, so $n(\Omega) = 4^{%d} = %d$." % (n, n, 4 ** n) + XD9
    giai += (r"Each question has $3$ wrong options, so there are $3^{%d} = %d$ favorable outcomes." % (n, t) if j == 0 else
             r"There are $C_{%d}^{%d} = %d$ ways to choose the $%d$ questions answered correctly, and each remaining question has $3$ wrong options, so there are $%d\cdot 3^{%d} = %d$ favorable outcomes." % (n, j, math.comb(n, j), j, math.comb(n, j), n - j, t))
    return de, t, 4 ** n, [(_Ps9(3 ** (n - j), 4 ** n), 4 if j else None), (_Ps9(j, n), 3 if j else None), _Ps9(j, 4), _Ps9(1, 4 ** n), (1 - _Ps9(t, 4 ** n), 8)], giai


def _k_hai_mat_cho_truoc():
    """Bài gốc của cô Lan (K10_9_Ngan_4_VD): đúng một lần mặt m1 và đúng một lần mặt m2."""
    n = random.randint(3, 8)
    m1, m2 = random.sample(range(1, 7), 2)
    t = n * (n - 1) * 4 ** (n - 2)
    de = (r"A fair die is rolled $%d$ times in a row. Find the probability that the number $%d$ appears exactly once and the number $%d$ appears exactly once." % (n, m1, m2))
    giai = (r"The sample space has $n(\Omega) = 6^{%d} = %d$ elements." % (n, 6 ** n)
            + XD9 + r"Choosing the roll that shows $%d$ and the roll that shows $%d$: $A_{%d}^{2} = %d$ ways; each remaining roll has $4$ outcomes." % (m1, m2, n, n * (n - 1))
            + XD9 + r"The number of favorable outcomes is $%d\cdot 4^{%d} = %d$." % (n * (n - 1), n - 2, t))
    return de, t, 6 ** n, [(_Ps9(t, 2 * 6 ** n), 4), _Ps9(2, 6), (_Ps9(4 ** (n - 2), 6 ** n), 4), _Ps9(1, 36)], giai


def _kieu_th154():
    return [_k_cung_mat, _k_dung_j_ngua, _k_xuc_xac_hai_lan, _k_bi_hoan_lai, _k_kim_quay, _k_doan_trac_nghiem, _k_hai_mat_cho_truoc]


# ----- VD155 (vận dụng cao): bài toán thực tiễn dùng tổ hợp -----
def _k_tich_le():
    """Bài gốc của cô Lan (K10_9_TN_2_VD): lập số, chọn số, tích là số lẻ."""
    while True:
        ds = sorted(random.sample(range(1, 10), random.randint(5, 7)))
        le = len([x for x in ds if x % 2])
        if abs(2 * le - len(ds)) <= 1:
            break
    n, k, r = len(ds), random.choice([3, 4]), random.choice([2, 3])
    tat, sl = math.perm(n, k), le * math.perm(n - 1, k - 1)
    om, t = math.comb(tat, r), math.comb(sl, r)
    de = (r"From the digits $%s$, form all natural numbers with $%d$ different digits. Choose $%d$ of these numbers at random. Find the probability that the product of the $%d$ chosen numbers is odd."
          % ("$, $".join(str(x) for x in ds), k, r, r))
    giai = (r"The number of numbers formed is $A_{%d}^{%d} = %d$, so $n(\Omega) = C_{%d}^{%d} = %d$." % (n, k, tat, tat, r, om)
            + XD9 + r"Among them there are $%d\cdot A_{%d}^{%d} = %d$ odd numbers (the last digit is one of the $%d$ odd digits)." % (le, n - 1, k - 1, sl, le)
            + XD9 + r"The product is odd when all $%d$ numbers are odd, which gives $C_{%d}^{%d} = %d$ favorable outcomes." % (r, sl, r, t))
    return de, t, om, [(1 - _Ps9(t, om), 1), (_Ps9(le, n), 2), _Ps9(r * sl, r * tat + tat), _Ps9(1, 2 ** (r + 1))], giai


def _k_ngoi_canh():
    n = random.randint(6, 10)
    x, y = random.choice([(r"Ha", r"Minh"), (r"Lan", r"Tuan"), (r"An", r"Binh")])
    kieu = random.randint(0, 1)
    de = (r"Seat $%d$ students, including %s and %s, at random in a row of $%d$ seats, one student per seat. " % (n, x, y, n)
          + (r"Find the probability that %s and %s sit next to each other." if kieu == 0 else r"Find the probability that exactly one person sits between %s and %s.") % (x, y))
    f = math.factorial
    cap = n - 1 if kieu == 0 else n - 2
    t = 2 * cap * f(n - 2)
    giai = (r"Each arrangement is a permutation, so $n(\Omega) = %d! = %d$." % (n, f(n))
            + XD9 + r"There are $%d$ ways to choose two suitable seats for the two students, $2$ ways to swap them, and for the $%d$ remaining students $%d!$ ways." % (cap, n - 2, n - 2)
            + XD9 + r"The number of favorable outcomes is $%d\cdot 2\cdot %d! = %d$." % (cap, n - 2, t))
    return de, t, f(n), [_Ps9(1, n), (_Ps9(cap, n * (n - 1)), 3), (1 - _Ps9(t, f(n)), 1), _Ps9(2, n - 1), _Ps9(2, n + 1)], giai


def _k_dat_yeu_cau():
    n, r = random.randint(10, 16), random.choice([3, 4])
    m = random.randint(n // 2, n - 3)
    can = r - 1
    C = math.comb
    t = C(m, can) * (n - m) + C(m, r)
    de = (r"An oral exam has a set of $%d$ questions, and a candidate can answer $%d$ of them. The candidate draws $%d$ questions at random and passes if at least $%d$ of them are answered. Find the probability that the candidate passes." % (n, m, r, can))
    giai = (r"The sample space has $n(\Omega) = C_{%d}^{%d} = %d$ elements." % (n, r, C(n, r))
            + XD9 + r"Answering exactly $%d$ questions: $C_{%d}^{%d}\cdot %d = %d$ outcomes. Answering all $%d$ questions: $C_{%d}^{%d} = %d$ outcomes."
            % (can, m, can, n - m, C(m, can) * (n - m), r, m, r, C(m, r))
            + XD9 + r"The number of favorable outcomes is $%d + %d = %d$." % (C(m, can) * (n - m), C(m, r), t))
    return de, t, C(n, r), [(_Ps9(C(m, can) * (n - m), C(n, r)), 4), (_Ps9(C(m, r), C(n, r)), 4), (1 - _Ps9(t, C(n, r)), 1), (_Ps9(m, n), 2)], giai


def _k_trung_ngay():
    k = random.choice([3, 4])
    n, mau = random.choice([
        (7, r"There are $%d$ friends, each choosing at random one day of a week to go swimming. Find the probability that at least two of them choose the same day."),
        (5, r"A building has $5$ floors above the ground floor. On the ground floor $%d$ people enter the lift, and each gets off at random at one of those $5$ floors. Find the probability that at least two people get off at the same floor."),
        (6, r"There are $%d$ customers, each choosing at random one of the $6$ checkout counters of a supermarket. Find the probability that at least two of them choose the same counter.")])
    om, bu = n ** k, math.perm(n, k)
    giai = (r"Each person has $%d$ choices, so $n(\Omega) = %d^{%d} = %d$." % (n, n, k, om)
            + XD9 + r"The complementary event is that all the choices are different, with $A_{%d}^{%d} = %d$ outcomes." % (n, k, bu)
            + XD9 + r"The number of favorable outcomes is $%d - %d = %d$." % (om, bu, om - bu))
    return mau % k, om - bu, om, [(_Ps9(bu, om), 1), _Ps9(1, n), _Ps9(math.comb(n, k), om), _Ps9(k, n)], giai


def _k_du_ba_khoi():
    a, b, c = [random.randint(3, 7) for _ in range(3)]
    n = a + b + c
    om, t = math.comb(n, 3), a * b * c
    de = (r"The school team has $%d$ students in grade 10, $%d$ students in grade 11 and $%d$ students in grade 12. Choose $3$ students at random for a summer camp. Find the probability that the $3$ chosen students come from all three grades." % (a, b, c))
    giai = (r"The sample space has $n(\Omega) = C_{%d}^{3} = %d$ elements." % (n, om)
            + XD9 + r"One student is chosen from each grade; by the multiplication rule there are $%d\cdot %d\cdot %d = %d$ favorable outcomes." % (a, b, c, t))
    return de, t, om, [(1 - _Ps9(t, om), 1), (_Ps9(n, om), 5), _Ps9(3, n), (_Ps9(1, 3), 6)], giai


def _k_cung_bang():
    n = random.randint(4, 8)
    de = (r"Divide $%d$ football teams, exactly two of which are from the home district, at random into two groups $A$ and $B$ of $%d$ teams each. Find the probability that the two teams from the home district are in the same group." % (2 * n, n))
    om, t = math.comb(2 * n, n), 2 * math.comb(2 * n - 2, n - 2)
    giai = (r"Choose $%d$ teams for group $A$, the rest going to group $B$: $n(\Omega) = C_{%d}^{%d} = %d$." % (n, 2 * n, n, om)
            + XD9 + r"Both home teams in group $A$: choose $%d$ more out of the $%d$ other teams, which gives $C_{%d}^{%d} = %d$ ways; group $B$ also gives $%d$ ways." % (n - 2, 2 * n - 2, 2 * n - 2, n - 2, t // 2, t // 2)
            + XD9 + r"The number of favorable outcomes is $2\cdot %d = %d$." % (t // 2, t))
    return de, t, om, [(_Ps9(1, 2), 6), (_Ps9(t // 2, om), 4), (1 - _Ps9(t, om), 1), _Ps9(1, n)], giai


# ----- VD155_MC_B: lập số tự nhiên rồi tính xác suất -----
def _k_moi_so_khac_nhau():
    """Bài gốc của cô Lan (K10_9_TN_3_VD): các số được chọn đều có chữ số đôi một khác nhau."""
    ds = sorted(random.sample(range(1, 10), random.randint(5, 7)))
    n, k, r = len(ds), random.choice([3, 4]), random.choice([2, 3])
    tat, kh = n ** k, math.perm(n, k)
    om, t = math.comb(tat, r), math.comb(kh, r)
    de = (r"From the digits $%s$, form all natural numbers with $%d$ digits (digits may be repeated). Choose $%d$ of these numbers at random. Find the probability that each of the $%d$ chosen numbers has all different digits."
          % ("$, $".join(str(x) for x in ds), k, r, r))
    giai = (r"The number of numbers formed is $%d^{%d} = %d$, so $n(\Omega) = C_{%d}^{%d} = %d$." % (n, k, tat, tat, r, om)
            + XD9 + r"Among them there are $A_{%d}^{%d} = %d$ numbers with all different digits." % (n, k, kh)
            + XD9 + r"The number of favorable outcomes is $C_{%d}^{%d} = %d$." % (kh, r, t))
    return de, t, om, [(_Ps9(kh, tat), 2), (1 - _Ps9(t, om), 1), _Ps9(1, n), _Ps9(r, n)], giai


def _k_lap_so_mot(dk):
    ds = sorted(random.sample(range(1, 10), random.randint(5, 7)))
    n, k = len(ds), random.choice([3, 4])
    om = math.perm(n, k)
    dau = r"From the digits $%s$, form all natural numbers with $%d$ different digits. Choose one of these numbers at random. " % ("$, $".join(str(x) for x in ds), k)
    ly = r"The sample space has $n(\Omega) = A_{%d}^{%d} = %d$ elements." % (n, k, om) + XD9
    if dk == "co_chu_so":
        d = random.choice(ds)
        t = k * math.perm(n - 1, k - 1)
        return (dau + r"Find the probability that the chosen number contains the digit $%d$." % d, t, om, [_Ps9(1, n), (1 - _Ps9(t, om), 1), _Ps9(1, k)],
                ly + r"The digit $%d$ has $%d$ possible positions, and the other positions can be filled in $A_{%d}^{%d} = %d$ ways, so there are $%d$ favorable outcomes." % (d, k, n - 1, k - 1, t // k, t))
    if dk == "co_hai_chu_so":
        d, e = sorted(random.sample(ds, 2))
        t = k * (k - 1) * math.perm(n - 2, k - 2)
        return (dau + r"Find the probability that the chosen number contains both digits $%d$ and $%d$." % (d, e), t, om, [(_Ps9(k * k, n * n), 7), _Ps9(2, n), (1 - _Ps9(t, om), 1)],
                ly + r"Placing the digits $%d$ and $%d$ in the $%d$ positions gives $A_{%d}^{2} = %d$ ways, and the other positions can be filled in $A_{%d}^{%d} = %d$ ways, so there are $%d$ favorable outcomes."
                % (d, e, k, k, k * (k - 1), n - 2, k - 2, math.perm(n - 2, k - 2), t))
    c = len([x for x in ds if x % 2 == 0])
    if c in (0, n):
        return dau, 1, 1, [], ""                                   # bộ chữ số không dùng được, khung tự chọn bộ khác
    if dk == "dau_cuoi":
        l = n - c
        t = c * (c - 1) * math.perm(n - 2, k - 2)
        return (dau + r"Find the probability that both the first digit and the last digit of the chosen number are even.", t, om, [(_Ps9(c * c, n * n), 7), (_Ps9(c, n), 2), _Ps9(l * (l - 1), n * (n - 1))],
                ly + r"Choosing two even digits for the first and last positions gives $A_{%d}^{2} = %d$ ways, and the middle positions can be filled in $A_{%d}^{%d} = %d$ ways, so there are $%d$ favorable outcomes."
                % (c, c * (c - 1), n - 2, k - 2, math.perm(n - 2, k - 2), t))
    t = om - math.perm(n - c, k)                                   # "có chữ số chẵn": dùng biến cố đối
    return (dau + r"Find the probability that the chosen number has at least one even digit.", t, om, [(1 - _Ps9(t, om), 1), (_Ps9(c, n), 2), _Ps9(k * c, k * n + 1)],
            ly + r"The complementary event is that all the digits are odd, with $%d$ outcomes, so there are $%d - %d = %d$ favorable outcomes." % (om - t, om, om - t, t))


# ----- VD155_SA_A: chọn ngẫu nhiên điểm có toạ độ nguyên -----
def _k_diem_nguyen(dk):
    """Bài gốc của cô Lan (K10_9_Ngan_1_VD) là điều kiện "chan": x và y đều chia hết cho 2."""
    a, c, d = random.randint(-5, -1), random.randint(2, 5), random.randint(2, 5)
    X, Y = list(range(a, c + 1)), list(range(0, d + 1))
    om = len(X) * len(Y)
    xc, yc = len([x for x in X if x % 2 == 0]), len([y for y in Y if y % 2 == 0])
    xl, yl = len(X) - xc, len(Y) - yc
    de = (r"In the coordinate plane $Oxy$, given the rectangle $ABCD$ with $A(%d;0)$, $B(%d;%d)$, $C(%d;%d)$, $D(%d;0)$. A point with coordinates $(x;y)$, where $x$, $y$ are integers, is chosen at random in the rectangle $ABCD$ (including the points on its sides). "
          % (a, a, d, c, d, c))
    ly = (r"There are $%d$ integer values of $x$ from $%d$ to $%d$ and $%d$ integer values of $y$ from $0$ to $%d$, so $n(\Omega) = %d\cdot %d = %d$." % (len(X), a, c, len(Y), d, len(X), len(Y), om) + XD9)
    if dk == "chan":
        t = xc * yc
        return (de + r"Find the probability that $x$ and $y$ are both divisible by $2$.", t, om, [(_Ps9(1, 4), 6), (_Ps9(t, (len(X) - 1) * (len(Y) - 1)), 8), (_Ps9(xc, len(X)), 2)],
                ly + r"There are $%d$ even values of $x$ and $%d$ even values of $y$, so there are $%d\cdot %d = %d$ favorable outcomes." % (xc, yc, xc, yc, t))
    if dk == "tong_chan":
        t = xc * yc + xl * yl
        return (de + r"Find the probability that $x + y$ is even.", t, om, [(_Ps9(xc * yc, om), 4), (1 - _Ps9(t, om), 1), (_Ps9(1, 2), 6)],
                ly + r"The sum $x + y$ is even when $x$, $y$ are both even ($%d\cdot %d = %d$ outcomes) or both odd ($%d\cdot %d = %d$ outcomes), so there are $%d$ favorable outcomes."
                % (xc, yc, xc * yc, xl, yl, xl * yl, t))
    if dk == "tren_canh":
        t = om - (len(X) - 2) * (len(Y) - 2)
        return (de + r"Find the probability that the chosen point lies on a side of the rectangle.", t, om, [(1 - _Ps9(t, om), 1), (_Ps9(4, om), 9), _Ps9(2 * (len(X) + len(Y)), om + 1)],
                ly + r"The number of points strictly inside the rectangle is $%d\cdot %d = %d$, so the number of points on the sides is $%d - %d = %d$."
                % (len(X) - 2, len(Y) - 2, om - t, om, om - t, t))
    t = len([1 for x in X for y in Y if x * y < 0])
    return (de + r"Find the probability that the coordinates of the chosen point have opposite signs.", t, om, [(_Ps9(-a, len(X)), 10), _Ps9(-a * len(Y), om), (_Ps9(c * d, om), 11)],
            ly + r"Since $y \ge 0$, the coordinates have opposite signs when $x < 0$ ($%d$ values) and $y > 0$ ($%d$ values), so there are $%d\cdot %d = %d$ favorable outcomes." % (-a, d, -a, d, t))


def L10_C9_B27_TH154_MC_A_01(socau, dang=1):
    """Xác suất trong thí nghiệm lặp (sơ đồ hình cây): bảy kiểu bài _kieu_th154, trong đó có bài gốc K10_9_TN_1_H của cô Lan.

    CLAUDE 29/12/2026 thêm kiểu bài - co Lan duyet lai.
    """
    return _xs9(socau, _kieu_th154(), dang)
# ###==== Cách dùng: socau=4, dang = 0 tự luận, dạng = 1 trắc nghiệm
# print(K10_9_TN_1_H(socau,dang))
# ##############################################


# ---- Lap so tu cac chu so, chon so, xac suat tich le ----
# (tên cũ của cô: K10_9_TN_2_VD)
def L10_C9_B27_VD155_MC_A_01(socau, dang=1):
    """Bài toán xác suất thực tiễn dùng tổ hợp (vận dụng cao): sáu kiểu bài, có bài gốc K10_9_TN_2_VD của cô Lan.

    CLAUDE 29/12/2026: sửa kí hiệu C_{60}^2 bị in thành C_6 0^2, thêm kiểu bài - co Lan duyet lai.
    """
    return _xs9(socau, [_k_tich_le, _k_ngoi_canh, _k_dat_yeu_cau, _k_trung_ngay, _k_du_ba_khoi, _k_cung_bang], dang)
# ###==== Cách dùng: socau=4
# print(K10_9_TN_1_H(socau,dang))
# ##############################################


# ---- Lap so tu nhien, chon so, xac suat ----
# (tên cũ của cô: K10_9_TN_3_VD)
def L10_C9_B27_VD155_MC_B_01(socau, dang=1):
    """Lập số tự nhiên từ các chữ số cho trước rồi tính xác suất: năm kiểu, có bài gốc K10_9_TN_3_VD của cô Lan.

    CLAUDE 29/12/2026 thêm kiểu bài - co Lan duyet lai.
    """
    return _xs9(socau, [_k_moi_so_khac_nhau] + [lambda d=d: _k_lap_so_mot(d) for d in ("co_chu_so", "co_hai_chu_so", "dau_cuoi", "co_chan")], dang)
# ###==== Cách dùng: socau=4
# print(K10_9_TN_1_H(socau,dang))
# ##############################################


# ---- Nhan biet quan he giua hai bien co (chon hai ban truc co do) ----
# (tên cũ của cô: K10_9_TN_4_B)
def L10_C9_B26_NB144_MC_A_01(socau, dang=1):
    """Nhận biết biến cố: quan hệ giữa hai biến cố (bài gốc K10_9_TN_4_B của cô Lan là mẫu đầu) và biến cố cho bằng tập hợp.

    CLAUDE 29/12/2026: thêm bốn bối cảnh và kiểu câu "tập hợp mô tả biến cố nào" - co Lan duyet lai.
    """
    HAI_BIEN_CO = [
        (r"Group 1 of class 10C1A of Hung Vuong High School for the Gifted has $%d$ boys and $%d$ girls, and two of them are chosen at random for flag duty in the other half of the day.",
         r"Both chosen students are boys", r"Both chosen students are girls"),
        (r"A box has $%d$ blue marbles and $%d$ red marbles. Take two marbles at random at the same time.", r"Both marbles taken are blue", r"Both marbles taken are red"),
        (r"A shelf has $%d$ Math books and $%d$ Literature books. Take two books at random.", r"Both books taken are Math books", r"Both books taken are Literature books"),
        (r"A volunteer team has $%d$ members in grade 10 and $%d$ members in grade 11. Choose two members at random for a survey.",
         r"Both chosen members are in grade 10", r"Both chosen members are in grade 11"),
        (r"A bag has $%d$ strawberry candies and $%d$ mint candies. Take two candies at random at the same time.", r"Both candies taken are strawberry candies", r"Both candies taken are mint candies"),
    ]
    # biến cố khi gieo một con xúc xắc: (phát biểu, tập hợp)
    XUC_XAC = [(r"The number shown is even", {2, 4, 6}), (r"The number shown is odd", {1, 3, 5}), (r"The number shown is greater than $4$", {5, 6}),
               (r"The number shown is less than $3$", {1, 2}), (r"The number shown is divisible by $3$", {3, 6}), (r"The number shown is prime", {2, 3, 5}),
               (r"The number shown is a divisor of $4$", {1, 2, 4}), (r"The number shown is not less than $4$", {4, 5, 6})]
    xoay, da_co, cauTN = _xoay9(8), set(), ""
    while len(da_co) < socau:
        i = next(xoay)
        if i < 5:
            mo, A, B = HAI_BIEN_CO[i]
            a, b = random.randint(3, 9), random.randint(3, 9)
            debai = (mo % (a, b) + r" Let $A$ be the event: ``%s'' and $B$ the event: ``%s''. Which of the following statements is true?" % (A, B))
            dung, nhieu = r"$A \cap B = \varnothing$", [loi(1, r"$A = \Omega$"), loi(2, r"$A \cup B = \Omega$"), loi(3, r"$\overline{A} = B$")]
            giai = (r"$\bullet$ The events $A$ and $B$ cannot occur together, so $A \cap B = \varnothing$."
                    + XD9 + r"$\bullet$ Two elements of different kinds may be chosen, and this outcome belongs neither to $A$ nor to $B$. Therefore $A \cup B \ne \Omega$, $A \ne \Omega$ and $B$ is not the complement of $A$.")
        else:
            (dung, tap), *khac = random.sample(XUC_XAC, 4)
            debai = random.choice([
                r"A fair die is rolled. The set $E = \{%s\}$ consists of the outcomes favorable to which of the following events?",
                r"A fair die is rolled and the number shown is observed. Which of the following events is described by the set $E = \{%s\}$?"]) % "; ".join(str(x) for x in sorted(tap))
            nhieu = [loi(4, r"``%s''" % x) for x, _ in khac]
            giai = (r"Among the numbers $1; 2; 3; 4; 5; 6$, the outcomes favorable to the event ``%s'' are exactly the elements of the set $E = \{%s\}$."
                    % (dung, "; ".join(str(x) for x in sorted(tap))))
            dung = r"``%s''" % dung
        if debai in da_co:
            continue
        da_co.add(debai)
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN
# ###==== Cách dùng: socau=4
# print(K10_9_TN_1_H(socau,dang))
# ##############################################


# ---- It nhat mot lan xuat hien mat m (bien co doi) ----
# (tên cũ của cô: K10_C9_B26_XacSuatBienCo_MC_VD)
# SUA 28/09/2026: ban goc goi np.random.randint(...) nhung o tep nay
# np CHINH LA numpy.random, nen np.random la ham random() - khong co
# .randint -> ham nem AttributeError, khong ra duoc cau nao. Doi thanh
# np.randint(...) cho dung.
def L10_C9_B27_TH152_MC_A_01(socau, dang=1):
    """Xác suất của biến cố đối: bảy kiểu bài _kieu_th152, có bài gốc K10_C9_B26_XacSuatBienCo_MC_VD của cô Lan.

    CLAUDE 29/12/2026: ghi rõ cách làm tròn, thêm kiểu bài - co Lan duyet lai.
    """
    return _xs9(socau, _kieu_th152(), dang)
# ###==== Cách dùng: socau=4 và socot=0

# ##############################################


# ---- Chon diem nguyen trong hinh, tinh xac suat ----
# (tên cũ của cô: K10_9_Ngan_1_VD)
def L10_C9_B27_VD155_SA_A_01(socau):
    """Chọn ngẫu nhiên điểm có toạ độ nguyên trong hình chữ nhật: bốn điều kiện, có bài gốc K10_9_Ngan_1_VD của cô Lan.

    CLAUDE 29/12/2026: ghi rõ cách làm tròn, thêm điều kiện - co Lan duyet lai.
    """
    return _xs9(socau, [lambda d=d: _k_diem_nguyen(d) for d in ("chan", "tong_chan", "tren_canh", "trai_dau")], 2)
# ###==== Cách dùng: socau=4 và socot=0
# print(K10_9_Ngan_1_VD(24))
# ##############################################


# ---- Chon bi tu tui bi do va bi xanh ----
# (tên cũ của cô: K10_9_Ngan_3_VD)
def L10_C9_B27_TH151_SA_A_01(socau):
    """Trả lời ngắn, cùng các kiểu bài với TH151_MC_A, trong đó có bài gốc K10_9_Ngan_3_VD của cô Lan.

    CLAUDE 29/12/2026: ghi rõ cách làm tròn, bỏ bộ số cho xác suất quá nhỏ, thêm kiểu bài - co Lan duyet lai.
    """
    return _xs9(socau, _kieu_th151(), 2)
# ###==== Cách dùng: socau=4 và socot=0
# print(K10_9_Ngan_3_VD(24))
# ##############################################


# ---- Gieo xuc xac, dung mot lan mat m1 va mot lan mat m2 ----
# (tên cũ của cô: K10_9_Ngan_4_VD)
def L10_C9_B27_TH154_SA_A_01(socau):
    """Trả lời ngắn, cùng các kiểu bài với TH154_MC_A, trong đó có bài gốc K10_9_Ngan_4_VD của cô Lan.

    CLAUDE 29/12/2026: sửa lời giải cũ (dùng nhầm A_6^2 thay cho A_n^2), ghi rõ cách làm tròn, thêm kiểu bài - co Lan duyet lai.
    """
    return _xs9(socau, _kieu_th154(), 2)
# ###==== Cách dùng: socau=4 và socot=0
# print(K10_9_Ngan_4_VD(24))
# ##############################################


# =====================================================================
# CÂU ĐÚNG/SAI CHƯƠNG 9 - VIẾT LẠI 28/10/2026 (cô Lan: "cần, bổ sung luôn cho tôi")
# ---------------------------------------------------------------------
# Bản cũ (cô nhập 28/09/2026 từ LopXChuong9.py) giữ nguyên bối cảnh nhưng: bốn ý chưa xếp bậc NB -> TH -> VD -> VDC,
# mỗi ý chỉ 1 phát biểu đúng + 1 sai (có ý chỉ có phát biểu đúng), vài lời giải chỉ ghi "Đúng." / "Sai.", và một
# lỗi mẫu số trong lời giải (bài lọ dung dịch). Bản cũ lưu ở data/luu_tru/L10_C9_luu_tru.py.
# Bản mới: cùng ID, cùng bối cảnh; mỗi ý >= 3 phát biểu đúng, >= 3 phát biểu sai (sai theo các lỗi khác nhau), lời
# giải đủ; xác suất tính bằng phân số chính xác (Fraction) theo định nghĩa cổ điển (Bài 26, 27 SGK KNTT 10).
# =====================================================================
from fractions import Fraction as _Fr9


def _tf9_ps(x):
    """Phân số tối giản dạng LaTeX (không có $)."""
    x = _Fr9(x)
    if x.denominator == 1:
        return "%d" % x.numerator
    return r"\dfrac{%d}{%d}" % (x.numerator, x.denominator)


def _tf9_C(n, k):
    return math.comb(n, k) if 0 <= k <= n else 0


class _Tf9Lai(Exception):
    """This set of numbers cannot produce enough distinct false statements - choose another set."""


def _tf9_y(dung, sai):
    """Một ý: dung/sai là danh sách (phát biểu, lời giải, mã năng lực) và (phát biểu, lời giải, (mã năng lực, mã lỗi)). Cần >= 4 mỗi loại, phát biểu không trùng nhau."""
    da, d2, s2 = set(), [], []
    for ds, ra in ((dung, d2), (sai, s2)):
        for p, g, m in ds:
            if p not in da:
                da.add(p)
                ra.append((p, g, m))
    if len(d2) < 4 or len(s2) < 4:                 # 29/12/2026: nâng từ 3 lên 4 (cô Lan muốn nhiều phát biểu hơn)
        raise _Tf9Lai()
    return ([(y_dung(m, r"{\True %s}" % p), "True. " + g) for p, g, m in d2] +
            [(y_sai(*m, r"{%s}" % p), "False. " + g) for p, g, m in s2])


def _tf9_nhan(ds, muc, nhan):
    """Gắn đơn vị (phát biểu đúng) hoặc đơn vị + mã lỗi (phát biểu sai) cho từng phát biểu, theo thứ tự trong nhan.
    nhan: "145 147" hoặc "145.01 147.02 151.00"; muc: NB, TH, VD, VDC của ý."""
    nhan = nhan.split()
    if len(nhan) != len(ds):
        raise ValueError("_tf9_nhan: %d phat bieu, %d nhan" % (len(ds), len(nhan)))
    def dv(x):
        return "L10_C9_B%s_%s%s" % ("26" if int(x) <= 150 else "27", muc, x)
    return [(p, g, (dv(m[:3]), int(m[4:])) if "." in m else dv(m)) for (p, g), m in zip(ds, nhan)]


def _tf9_xs(mo_ta, dung, sai_ds, ly, mnl):
    """Phát biểu "Xác suất để <mo_ta> bằng X": một phát biểu đúng + các phát biểu sai có giá trị KHÁC giá trị đúng."""
    mau = "The probability that %s equals $%s$"
    d = [(mau % (mo_ta, _tf9_ps(dung)), ly, mnl)]
    gia_tri, ma = _ma9(_Fr9(dung), [(_Fr9(v[0]), v[1]) if isinstance(v, tuple) else _Fr9(v) for v in sai_ds])
    s = [(mau % (mo_ta, _tf9_ps(x)), ly, (mnl, ma.get(x, 0))) for x in gia_tri if 0 <= x <= 1]
    return d, s


def _tf9_gop(*cap):
    d, s = [], []
    for a, b in cap:
        d += a
        s += b
    return d, s


# ---- Gieo dong thoi hai con xuc xac ----
# (tên cũ của cô: K10_9_DS_1_VD)
def L10_C9_TF_A_01(socau, socot=1):
    """Đúng/Sai - gieo đồng thời hai con xúc xắc cân đối."""
    cau, da_co, lan = "", set(), 0
    while len(da_co) < socau:
        lan += 1
        if lan > 500:
            raise RuntimeError("L10_C9_TF_A_01: cannot generate %d distinct questions" % socau)
        k = random.choice([5, 6, 8, 9, 10])          # tổng cần xét
        m = random.randint(1, 6)                     # mặt chấm cần xét
        t = random.choice([4, 5, 6, 8, 9])           # tổng "nhỏ hơn t"
        if (k, m, t) in da_co:
            continue
        dem = {s: 6 - abs(s - 7) for s in range(2, 13)}
        try:
            debai = "Two fair, homogeneous dice are rolled simultaneously. Determine whether each of the following statements is true or false:"
            # a) NB - nhận biết khái niệm: biến cố không thể, chắc chắn, biến cố đối, tính chất của xác suất
            y_a = _tf9_y(
                _tf9_nhan([("The event ``The sum of the dots is $13$'' is an impossible event",
                  "The maximum sum of dots is $6 + 6 = 12$, so the event never occurs."),
                 ("The event ``The sum of the dots does not exceed $12$'' is a certain event",
                  r"The sum of the dots always belongs to $\{2; 3; \ldots; 12\}$, so the event always occurs."),
                 ("The event ``The sum of the dots is even'' and the event ``The sum of the dots is odd'' are complementary events",
                  "Each outcome has a sum that is either even or odd, but not both."),
                 (r"For every event $A$ of the experiment, $0 \le P(A) \le 1$",
                  "This is a basic property of probability.")], "NB", "145 146 147 153"),
                _tf9_nhan([("The event ``The sum of the dots is $13$'' is a certain event",
                  "The maximum sum of dots is $12$, so this is an impossible event."),
                 ("The event ``The sum of the dots is greater than $1$'' is an impossible event",
                  "The minimum sum of dots is $2 > 1$, so this is a certain event."),
                 ("The event ``The sum of the dots is $7$'' and the event ``The sum of the dots is $8$'' are complementary events",
                  "These two events cannot occur together, but there are outcomes (for example, a sum of $2$) that belong to neither event, so they are not complementary events."),
                 (r"If $\overline{A}$ is the complement of $A$, then $P(\overline{A}) = P(A) - 1$",
                  r"The correct formula is $P(\overline{A}) = 1 - P(A)$.")], "NB", "145.01 146.01 147.01 153.03"))
            # b) TH - một bước: đếm không gian mẫu, đếm kết quả thuận lợi đơn giản
            ly_om = r"Each die has $6$ outcomes, so $n(\Omega) = 6\cdot 6 = 36$."
            y_b = _tf9_y(
                _tf9_nhan([("The sample space has $36$ elements", ly_om),
                 ("The event ``The two faces show the same number of dots'' has $6$ favorable outcomes",
                  r"The outcomes are $(1;1), (2;2), \ldots, (6;6)$."),
                 (r"The probability that the first die shows the face with $%d$ dots equals $\dfrac{1}{6}$" % m,
                  r"There are $6$ outcomes $(%d; j)$ with $j = 1, \ldots, 6$, so the probability is $\dfrac{6}{36} = \dfrac{1}{6}$." % m),
                 (r"The event ``Both dice show the number $%d$'' has exactly $1$ favorable outcome" % m,
                  r"The only outcome is $(%d; %d)$." % (m, m))], "TH", "150 150 151 150"),
                _tf9_nhan([("The sample space has $12$ elements", ly_om),
                 ("The sample space has $21$ elements", ly_om + " The two dice are distinguishable, so $(1;2)$ and $(2;1)$ are two different outcomes."),
                 ("The event ``The two faces show the same number of dots'' has $12$ favorable outcomes",
                  r"There are only $6$ outcomes $(1;1), (2;2), \ldots, (6;6)$."),
                 (r"The probability that the first die shows the face with $%d$ dots equals $\dfrac{1}{36}$" % m,
                  r"There are $6$ outcomes $(%d; j)$, so the probability is $\dfrac{6}{36} = \dfrac{1}{6}$." % m)], "TH", "150.01 150.02 150.03 151.00"))
            # c) VD - đếm kết quả thuận lợi của biến cố về tổng, tích rồi tính xác suất
            ly_k = (r"A sum of $%d$ has $%d$ favorable outcomes, so the probability is $\dfrac{%d}{36} = %s$."
                    % (k, dem[k], dem[k], _tf9_ps(_Fr9(dem[k], 36))))
            ly_le = (r"The product is odd when both faces are odd: $3\cdot 3 = 9$ outcomes, probability $\dfrac{9}{36} = \dfrac{1}{4}$; the product is even with probability $1 - \dfrac{1}{4} = \dfrac{3}{4}$.")
            y_c = _tf9_y(*_tf9_gop(
                _tf9_xs("the sum of the dots is $%d$" % k, _Fr9(dem[k], 36),
                        [_Fr9(dem.get(k + 1, 0), 36), (_Fr9(dem[k], 21), 4), (_Fr9(1, 11), 3)], ly_k, "L10_C9_B27_VD151"),
                _tf9_xs("the product of the dots is odd", _Fr9(1, 4), [_Fr9(1, 2), (_Fr9(3, 4), 6)], ly_le, "L10_C9_B27_VD151"),
                _tf9_xs("the product of the dots is even", _Fr9(3, 4), [_Fr9(1, 2), (_Fr9(1, 4), 6)], ly_le, "L10_C9_B27_VD151"),
                _tf9_xs(r"the numbers on the two dice differ by $1$", _Fr9(5, 18), [(_Fr9(5, 36), 4), _Fr9(1, 6)],
                        r"There are $5$ outcomes $(1;2), (2;3), \ldots, (5;6)$ and $5$ outcomes in reverse order, so the probability is $\dfrac{10}{36} = \dfrac{5}{18}$.", "L10_C9_B27_VD151")))
            # d) VDC - nhiều bước: cộng nhiều trường hợp, dùng biến cố đối
            nho = sum(dem[s] for s in range(2, t))
            ly_t = (r"A sum less than $%d$ consists of the sums $2, \ldots, %d$ with $%s = %d$ outcomes, probability $%s$."
                    % (t, t - 1, " + ".join(str(dem[s]) for s in range(2, t)), nho, _tf9_ps(_Fr9(nho, 36))))
            ly_m = (r"The complement event ``neither die shows the face with $%d$ dots'' has $5\cdot 5 = 25$ outcomes, so the required probability is $1 - \dfrac{25}{36} = \dfrac{11}{36}$." % m)
            ly_3 = (r"A sum divisible by $3$ is $3, 6, 9, 12$ with $2 + 5 + 4 + 1 = 12$ outcomes, probability $\dfrac{12}{36} = \dfrac{1}{3}$.")
            y_d = _tf9_y(*_tf9_gop(
                _tf9_xs("the sum of the dots is less than $%d$" % t, _Fr9(nho, 36),
                        [(_Fr9(nho + dem[t], 36), 7), _Fr9(t - 2, 36)], ly_t, "L10_C9_B27_VDC152"),
                _tf9_xs("at least one die shows the face with $%d$ dots" % m, _Fr9(11, 36),
                        [(_Fr9(1, 3), 8), (_Fr9(1, 6), 2), (_Fr9(25, 36), 1)], ly_m, "L10_C9_B27_VDC152"),
                _tf9_xs("the sum of the dots is divisible by $3$", _Fr9(1, 3), [_Fr9(1, 4), _Fr9(11, 36)], ly_3, "L10_C9_B27_VDC151"),
                _tf9_xs(r"the product of the numbers is divisible by $5$", _Fr9(11, 36), [_Fr9(1, 5), (_Fr9(1, 3), 8), (_Fr9(1, 6), 2)],
                        r"The product is divisible by $5$ when at least one die shows $5$. The complementary event has $5\cdot 5 = 25$ outcomes, so the probability is $1 - \dfrac{25}{36} = \dfrac{11}{36}$.", "L10_C9_B27_VDC152")))
        except _Tf9Lai:
            continue
        da_co.add((k, m, t))
        cau += TF_baitoan_du(debai, [y_a, y_b, y_c, y_d], 0, 0, socot)
    return cau


# ---- Day nhi phan n bit ----
# (tên cũ của cô: K10_9_DS_2_VD)
def L10_C9_TF_B_01(socau, socot=1):
    """Đúng/Sai - chọn ngẫu nhiên một dãy nhị phân n bit."""
    cau, da_co, lan = "", set(), 0
    while len(da_co) < socau:
        lan += 1
        if lan > 500:
            raise RuntimeError("L10_C9_TF_B_01: cannot generate %d distinct questions" % socau)
        n = random.choice([6, 8, 10])
        k = random.randint(2, n - 2)                 # "đúng k chữ số 1"
        j = random.randint(2, n - 2)                 # "j chữ số 1 đứng liền nhau"
        if (n, k, j) in da_co:
            continue
        N = 2 ** n
        try:
            debai = (r"A sequence $\left(x_1, x_2, \ldots, x_{%d}\right)$, where each $x_i$ $(i = 1, 2, \ldots, %d)$ takes only the value $0$ or $1$, is called a $%d$-bit binary sequence. A $%d$-bit binary sequence is chosen at random. Determine whether each of the following statements is true or false:" % (n, n, n, n))
            # a) NB - nhận biết biến cố không thể, chắc chắn, biến cố đối
            y_a = _tf9_y(
                _tf9_nhan([("The event ``The sequence has exactly $%d$ digits equal to $1$'' is an impossible event" % (n + 1),
                  "The sequence has only $%d$ digits, so it cannot have $%d$ digits equal to $1$." % (n, n + 1)),
                 ("The event ``The sequence has at most $%d$ digits equal to $1$'' is a certain event" % n,
                  "The sequence has $%d$ digits, so the number of $1$s is always at most $%d$." % (n, n)),
                 ("The event ``The sequence has at least one digit $0$'' is the complement of the event ``The sequence consists entirely of $1$s''",
                  "A sequence either consists entirely of $1$s or has at least one $0$, but not both."),
                 (r"Choosing a $%d$-bit binary sequence at random is a random experiment" % n, r"It is not known in advance which sequence will be chosen.")], "NB", "145 146 147 142"),
                _tf9_nhan([("The event ``The sequence has exactly $%d$ digits equal to $1$'' is a certain event" % (n + 1),
                  "The sequence has only $%d$ digits, so this is an impossible event." % n),
                 ("The event ``The sequence has at most $%d$ digits equal to $1$'' is an impossible event" % n,
                  "This event always occurs, so it is a certain event."),
                 ("The event ``The sequence has at least one digit $0$'' is the complement of the event ``The sequence has at least one digit $1$''",
                  r"These two events both occur for the sequence $1\,0\,0\ldots 0$; the complement of ``at least one digit $0$'' is ``consists entirely of $1$s''."),
                 (r"The event ``The sequence consists only of digits $0$'' is the complement of the event ``The sequence consists only of digits $1$''",
                  r"The sequence $1\,0\,0\ldots 0$ belongs to neither of the two events, so they are not complementary.")], "NB", "145.01 146.01 147.02 147.01"))
            # b) TH - một bước: quy tắc nhân đếm số dãy
            ly_N = "Each position has $2$ choices, so there are $2^{%d} = %d$ sequences." % (n, N)
            y_b = _tf9_y(
                _tf9_nhan([("There are $%d$ binary sequences of $%d$ bits" % (N, n), ly_N),
                 ("There is exactly $1$ sequence consisting entirely of $0$s", r"That is the sequence $0\,0\ldots 0$."),
                 ("There are $%d$ sequences with $x_1 = 1$" % (N // 2), "$x_1 = 1$, and each of the remaining positions has $2$ choices, so there are $2^{%d} = %d$ sequences."
                  % (n - 1, N // 2)),
                 (r"There are $%d$ sequences with $x_1 = 1$ and $x_2 = 0$" % (N // 4),
                  r"The first two positions are fixed and each other position has $2$ choices, so there are $2^{%d} = %d$ sequences." % (n - 2, N // 4))], "TH", "150 150 150 150"),
                _tf9_nhan([("There are $%d$ binary sequences of $%d$ bits" % (2 * n, n), ly_N),
                 ("There are $%d$ binary sequences of $%d$ bits" % (n * n, n), ly_N),
                 ("There are $%d$ sequences with $x_1 = 1$" % (n - 1),
                  "$x_1 = 1$, and each of the remaining positions has $2$ choices, so there are $2^{%d} = %d$ sequences." % (n - 1, N // 2)),
                 (r"There are $%d$ sequences with $x_1 = 1$ and $x_2 = 0$" % (N // 2),
                  r"The first two positions are fixed and each other position has $2$ choices, so there are $2^{%d} = %d$ sequences." % (n - 2, N // 4))], "TH", "150.01 150.04 150.01 150.00"))
            # c) VD - xác suất theo định nghĩa cổ điển, đếm bằng tổ hợp
            ck = _tf9_C(n, k)
            ly_k = (r"Choose $%d$ positions out of $%d$ positions to place the digit $1$: $C_{%d}^{%d} = %d$ sequences, probability $\dfrac{%d}{%d} = %s$." % (k, n, n, k, ck, ck, N, _tf9_ps(_Fr9(ck, N))))
            ly_dx = (r"Choose $x_1, \ldots, x_{%d}$ freely; the remaining digits are determined by symmetry: $2^{%d}$ sequences, probability $%s$." % (n // 2, n // 2, _tf9_ps(_Fr9(2 ** (n // 2), N))))
            ly_dc = r"Choose $x_1, \ldots, x_{%d}$ freely, then set $x_{%d} = x_1$: $2^{%d}$ sequences, probability $\dfrac{1}{2}$." % (n - 1, n, n - 1)
            y_c = _tf9_y(*_tf9_gop(
                _tf9_xs("the sequence has exactly $%d$ digits equal to $1$" % k, _Fr9(ck, N),
                        [(_Fr9(math.perm(n, k), N), 12), _Fr9(_tf9_C(n, k - 1), N), (_Fr9(k, n), 11)], ly_k, "L10_C9_B27_VD151"),
                _tf9_xs("the sequence reads the same from left to right and from right to left", _Fr9(2 ** (n // 2), N),
                        [_Fr9(1, N), _Fr9(1, 2), _Fr9(n // 2, N)], ly_dx, "L10_C9_B27_VD151"),
                _tf9_xs(r"$x_1 = x_{%d}$" % n, _Fr9(1, 2), [_Fr9(1, 4), _Fr9(2, N)], ly_dc, "L10_C9_B27_VD151"),
                _tf9_xs(r"the first three digits of the sequence are equal", _Fr9(1, 4), [(_Fr9(1, 8), 8), (_Fr9(3, n), 11)],
                        r"The first three digits are $000$ or $111$ and the other digits are arbitrary: $2\cdot 2^{%d} = %d$ sequences, so the probability is $\dfrac{1}{4}$." % (n - 3, N // 4), "L10_C9_B27_VD151")))
            # d) VDC - đếm có điều kiện (liền nhau, không kề nhau), biến cố đối
            ly_j = ("The $%d$ digits $1$ form a single block, which starts at one of $%d - %d + 1 = %d$ positions, probability $%s$." % (j, n, j, n - j + 1, _tf9_ps(_Fr9(n - j + 1, N))))
            kk = _tf9_C(n - 1, 2)
            ly_kk = ("There are $C_{%d}^{2} = %d$ ways to choose two positions for the two $1$s, of which $%d$ ways have the two positions adjacent, leaving $%d$ ways, probability $%s$." % (n, _tf9_C(n, 2), n - 1, kk, _tf9_ps(_Fr9(kk, N))))
            ly_1 = r"The complement event is ``the sequence consists entirely of $0$s'' (one sequence), so the probability is $1 - \dfrac{1}{%d} = %s$." % (
                N, _tf9_ps(_Fr9(N - 1, N)))
            y_d = _tf9_y(*_tf9_gop(
                _tf9_xs("the sequence has exactly $%d$ digits equal to $1$ and the $1$s are adjacent" % j, _Fr9(n - j + 1, N),
                        [_Fr9(n - j, N), (_Fr9(_tf9_C(n, j), N), 1), _Fr9(n, N)], ly_j, "L10_C9_B27_VDC151"),
                _tf9_xs("the sequence has exactly two digits equal to $1$ and these two $1$s are not adjacent", _Fr9(kk, N),
                        [(_Fr9(_tf9_C(n, 2), N), 1), (_Fr9(n - 1, N), 6)], ly_kk, "L10_C9_B27_VDC151"),
                _tf9_xs("the sequence has at least one digit $1$", _Fr9(N - 1, N), [(_Fr9(1, N), 1), (_Fr9(1, 2), 6)], ly_1, "L10_C9_B27_VDC152"),
                _tf9_xs(r"the sequence has at least two digits $1$", _Fr9(N - 1 - n, N), [(_Fr9(N - 1, N), 9), (_Fr9(N - n, N), 9), (_Fr9(_tf9_C(n, 2), N), 3)],
                        r"The complementary event is ``the sequence has at most one digit $1$'', with $1 + %d = %d$ sequences, so the probability is $1 - \dfrac{%d}{%d} = %s$."
                        % (n, n + 1, n + 1, N, _tf9_ps(_Fr9(N - 1 - n, N))), "L10_C9_B27_VDC152")))
        except _Tf9Lai:
            continue
        da_co.add((n, k, j))
        cau += TF_baitoan_du(debai, [y_a, y_b, y_c, y_d], 0, 0, socot)
    return cau


def _tf9_banh_xe(socau, socot, k_lan):
    """Quay bánh xe k_lan lần (mỗi lần mũi tên dừng ngẫu nhiên ở một trong n vị trí như nhau, các lần độc lập)."""
    cau, da_co, lan = "", set(), 0
    CHU = {2: "two", 3: "three"}
    while len(da_co) < socau:
        lan += 1
        if lan > 500:
            raise RuntimeError("spinning wheel: cannot generate %d distinct questions" % socau)
        n = random.choice([6, 8, 10, 12])
        m = random.randint(2, n - 2)
        if (n, m) in da_co:
            continue
        k, t = k_lan, n - m
        Om = n ** k
        try:
            debai = ("The arrow of a spinning wheel in a game can stop at any of $%d$ equally likely positions; $%d$ positions award points and $%d$ positions deduct points. A player spins the wheel %s times. Determine whether each of the following statements is true or false:" % (n, m, t, CHU[k]))
            # a) NB - nhận biết phép thử ngẫu nhiên, biến cố đối, tính chất xác suất
            y_a = _tf9_y(
                _tf9_nhan([("Spinning the wheel %s times is a random experiment" % CHU[k],
                  "It is not known in advance where the arrow will stop."),
                 ("The event ``All %s spins award points'' and the event ``At least one spin deducts points'' are complementary events" % CHU[k], "Each outcome belongs to exactly one of these two events."),
                 (r"If $A$ is an event, then $P(\overline{A}) = 1 - P(A)$", "This is the probability formula for a complement event."),
                 (r"The event ``The arrow always stops at a position that gains or loses points'' is a certain event",
                  r"Each position of the wheel either gains or loses points, so this event always occurs.")], "NB", "142 147 153 146"),
                _tf9_nhan([("Spinning the wheel %s times is not a random experiment because it is known that the wheel has $%d$ positions"
                  % (CHU[k], n), "The possible outcomes are known, but it is not known in advance which one will occur."),
                 ("The event ``All %s spins award points'' and the event ``All %s spins deduct points'' are complementary events" % (CHU[k], CHU[k]), "Outcomes with both awarded and deducted spins belong to neither event."),
                 (r"If $A$ is an event, then $P(\overline{A}) = P(A) - 1$", r"The correct formula is $P(\overline{A}) = 1 - P(A)$."),
                 (r"The event ``Points are gained at least once'' is a certain event", r"It is possible that every spin loses points, so this event does not always occur.")], "NB", "142.02 147.01 153.03 146.02"))
            # b) TH - một bước: quy tắc nhân đếm không gian mẫu và kết quả thuận lợi
            ly_om = r"Each spin has $%d$ outcomes, so $n(\Omega) = %d^{%d} = %d$." % (n, n, k, Om)
            ly_c = "Each spin has $%d$ point-awarding positions, so there are $%d^{%d} = %d$ outcomes." % (m, m, k, m ** k)
            y_b = _tf9_y(
                _tf9_nhan([("The sample space has $%d$ elements" % Om, ly_om),
                 ("The event ``All %s spins award points'' has $%d$ favorable outcomes" % (CHU[k], m ** k), ly_c),
                 ("The probability that the first spin awards points equals $%s$" % _tf9_ps(_Fr9(m, n)),
                  "On the first spin there are $%d$ point-awarding positions out of $%d$ positions." % (m, n)),
                 (r"The event ``All %s spins lose points'' has $%d$ favorable outcomes" % (CHU[k], t ** k),
                  r"Each spin has $%d$ losing positions, so there are $%d^{%d} = %d$ outcomes." % (t, t, k, t ** k))], "TH", "150 150 151 150"),
                [x for x in _tf9_nhan([("The sample space has $%d$ elements" % (k * n), ly_om),
                             ("The sample space has $%d$ elements" % math.perm(n, k), ly_om + " The spins may stop at the same position."),
                             ("The event ``All %s spins award points'' has $%d$ favorable outcomes" % (CHU[k], k * m), ly_c),
                             ("The probability that the first spin awards points equals $%s$" % _tf9_ps(_Fr9(m, Om)),
                              "On the first spin there are $%d$ point-awarding positions out of $%d$ positions, probability $%s$." % (m, n, _tf9_ps(_Fr9(m, n))))], "TH", "150.01 150.05 150.01 151.02")
                 if not ("$%d$ elements" % Om in x[0]) and not ("$%d$ favorable outcomes" % m ** k in x[0])])
            # c) VD - xác suất các biến cố "đều cộng", "đều trừ", "các vị trí đôi một khác nhau"
            ly_cc = r"$P = \dfrac{%d^{%d}}{%d^{%d}} = %s$." % (m, k, n, k, _tf9_ps(_Fr9(m ** k, Om)))
            ly_tt = r"$P = \dfrac{%d^{%d}}{%d^{%d}} = %s$." % (t, k, n, k, _tf9_ps(_Fr9(t ** k, Om)))
            kn = math.perm(n, k)
            ly_kn = (r"The number of outcomes in which the spins stop at pairwise distinct positions is $A_{%d}^{%d} = %d$, so $P = \dfrac{%d}{%d} = %s$." % (n, k, kn, kn, Om, _tf9_ps(_Fr9(kn, Om))))
            y_c = _tf9_y(*_tf9_gop(
                _tf9_xs("all %s spins award points" % CHU[k], _Fr9(m ** k, Om), [(_Fr9(m, n), 2), (_Fr9(k * m, Om), 7)], ly_cc, "L10_C9_B27_VD154"),
                _tf9_xs("all %s spins deduct points" % CHU[k], _Fr9(t ** k, Om), [(_Fr9(t, n), 2), (_Fr9(k * t, Om), 7)], ly_tt, "L10_C9_B27_VD154"),
                _tf9_xs("the %s spins stop at %s pairwise distinct positions" % (CHU[k], CHU[k]), _Fr9(kn, Om),
                        [_Fr9(_tf9_C(n, k), Om), _Fr9(1, n)], ly_kn, "L10_C9_B27_VD154"),
                _tf9_xs(r"the first spin gains points and the second spin loses points", _Fr9(m * t, n * n), [(_Fr9(m + t, n * n), 7), (_Fr9(2 * m * t, n * n), 9), (_Fr9(m, n), 2)],
                        r"The first spin has $%d$ gaining positions and the second spin has $%d$ losing positions, so $P = \dfrac{%d\cdot %d}{%d\cdot %d} = %s$."
                        % (m, t, m, t, n, n, _tf9_ps(_Fr9(m * t, n * n))), "L10_C9_B27_VD154")))
            # d) VDC - nhiều bước: biến cố đối, đếm theo vị trí của lần trừ điểm
            ly_it = ("The complement event is ``all %s spins award points'', so $P = 1 - %s = %s$."
                     % (CHU[k], _tf9_ps(_Fr9(m ** k, Om)), _tf9_ps(1 - _Fr9(m ** k, Om))))
            mot = k * m ** (k - 1) * t
            ly_mot = (r"Choose the spin that deducts points: $%d$ ways; that spin has $%d$ positions, %s has $%d$ point-awarding positions: $%d\cdot %d\cdot %d^{%d} = %d$ outcomes, $P = %s$."
                      % (k, t, "the remaining spin" if k == 2 else "each of the other two spins", m, k, t, m, k - 1, mot,
                         _tf9_ps(_Fr9(mot, Om))))
            cung = m ** k + t ** k
            ly_cung = ("Same type means ``all award'' or ``all deduct'': $%d^{%d} + %d^{%d} = %d$ outcomes, $P = %s$."
                       % (m, k, t, k, cung, _tf9_ps(_Fr9(cung, Om))))
            y_d = _tf9_y(*_tf9_gop(
                _tf9_xs("at least one spin deducts points", 1 - _Fr9(m ** k, Om),
                        [(_Fr9(t ** k, Om), 4), (_Fr9(t, n), 2), (1 - _Fr9(m, n), 2)], ly_it, "L10_C9_B27_VDC152"),
                _tf9_xs("exactly one spin deducts points", _Fr9(mot, Om),
                        [(_Fr9(m ** (k - 1) * t, Om), 4), (_Fr9(t, n), 2), _Fr9(k * t, Om)], ly_mot, "L10_C9_B27_VDC154"),
                _tf9_xs("all spins are of the same type (all award points or all deduct points)", _Fr9(cung, Om),
                        [(_Fr9(m ** k, Om), 10), _Fr9(cung, 2 * Om), _Fr9(2, n)], ly_cung, "L10_C9_B27_VDC154"),
                _tf9_xs(r"points are gained at least once", 1 - _Fr9(t ** k, Om), [(_Fr9(m ** k, Om), 4), (_Fr9(m, n), 2), (1 - _Fr9(m ** k, Om), 9)],
                        r"The complementary event is ``all %s spins lose points'', so $P = 1 - %s = %s$."
                        % (CHU[k], _tf9_ps(_Fr9(t ** k, Om)), _tf9_ps(1 - _Fr9(t ** k, Om))), "L10_C9_B27_VDC152")))
        except _Tf9Lai:
            continue
        da_co.add((n, m))
        cau += TF_baitoan_du(debai, [y_a, y_b, y_c, y_d], 0, 0, socot)
    return cau


# ---- Quay banh xe ba lan (van dung cao) ----
# (tên cũ của cô: K10_9_DS_3_VDC)
def L10_C9_TF_C_01(socau, socot=1):
    """Đúng/Sai - quay bánh xe ba lần (vận dụng cao). Các ý viết trong _tf9_banh_xe (dùng chung với TF_D)."""
    # a) NB - phép thử ngẫu nhiên, biến cố đối, P(A đối) = 1 - P(A)
    # b) TH - đếm không gian mẫu n^3 và số kết quả thuận lợi bằng quy tắc nhân
    # c) VD - xác suất "đều cộng", "đều trừ", "ba vị trí đôi một khác nhau"
    # d) VDC - "ít nhất một lần trừ" (biến cố đối), "đúng một lần trừ", "cùng một loại"
    return _tf9_banh_xe(socau, socot, 3)


# ---- Quay banh xe hai lan ----
# (tên cũ của cô: K10_9_DS_4_VD)
def L10_C9_TF_D_01(socau, socot=1):
    """Đúng/Sai - quay bánh xe hai lần."""
    # a) NB - phép thử ngẫu nhiên, biến cố đối, P(A đối) = 1 - P(A)
    # b) TH - đếm không gian mẫu n^2 và số kết quả thuận lợi bằng quy tắc nhân
    # c) VD - xác suất "đều cộng", "đều trừ", "hai vị trí khác nhau"
    # d) VDC - "ít nhất một lần trừ" (biến cố đối), "đúng một lần trừ", "cùng một loại"
    return _tf9_banh_xe(socau, socot, 2)


# ---- Cac lo dung dich axit / bazo ----
def L10_C9_TF_E_01(socau, socot=1):
    """Đúng/Sai - chọn hai lọ dung dịch, nhúng giấy quỳ tím."""
    cau, da_co, lan = "", set(), 0
    while len(da_co) < socau:
        lan += 1
        if lan > 500:
            raise RuntimeError("L10_C9_TF_E_01: cannot generate %d distinct questions" % socau)
        a, b, c = random.sample(range(3, 10), 3)
        if (a, b, c) in da_co:
            continue
        N = a + b + c
        Om = _tf9_C(N, 2)
        try:
            debai = ("There are $%d$ acidic solution vials, $%d$ basic solution vials and $%d$ neutral solution vials. Two vials are chosen at random simultaneously, and a piece of litmus paper is dipped into each (litmus paper turns red in acidic solutions, blue in basic solutions, and does not change color in neutral solutions). Determine whether each of the following statements is true or false:" % (a, b, c))
            # a) NB - nhận biết phép thử, không gian mẫu, biến cố chắc chắn / không thể
            y_a = _tf9_y(
                _tf9_nhan([("The sample space of an experiment is the set of all possible outcomes of the experiment",
                  "That is the definition of a sample space."),
                 ("A random experiment is an experiment whose outcome is not known in advance",
                  "That is the definition of a random experiment."),
                 ("The probability of a certain event equals $1$", "This is a basic property of probability."),
                 (r"The event ``The two pieces of litmus paper have different colors'' is the complement of the event ``The two pieces of litmus paper have the same color''",
                  r"The two pieces either have the same color or different colors, never both.")], "NB", "143 142 153 147"),
                _tf9_nhan([("A random experiment is an experiment whose outcome is known in advance",
                  "A random experiment is an experiment whose outcome is NOT known in advance."),
                 ("The probability of an impossible event equals $1$", "The probability of an impossible event equals $0$."),
                 ("The event ``Both litmus papers turn red'' is a certain event",
                  "A vial that is not acidic can be chosen, so the event does not always occur."),
                 (r"The event ``Both pieces of litmus paper turn red'' is the complement of the event ``Both pieces of litmus paper turn blue''",
                  r"One acid bottle and one base bottle may be chosen, and then neither event occurs.")], "NB", "142.01 153.02 146.02 147.01"))
            # b) TH - một bước: đếm bằng tổ hợp chập 2
            ly_om = r"Choose $2$ vials out of $%d$ vials: $n(\Omega) = C_{%d}^{2} = %d$." % (N, N, Om)
            y_b = _tf9_y(
                _tf9_nhan([("The sample space has $%d$ elements" % Om, ly_om),
                 ("The event ``Both litmus papers turn red'' has $%d$ favorable outcomes" % _tf9_C(a, 2),
                  "Choose $2$ vials out of $%d$ acidic vials: $C_{%d}^{2} = %d$." % (a, a, _tf9_C(a, 2))),
                 ("The event ``Neither litmus paper changes color'' has $%d$ favorable outcomes" % _tf9_C(c, 2),
                  "Choose $2$ vials out of $%d$ neutral vials: $C_{%d}^{2} = %d$." % (c, c, _tf9_C(c, 2))),
                 (r"There are $%d$ favorable outcomes for choosing one base bottle and one neutral bottle" % (b * c),
                  r"By the multiplication rule there are $%d\cdot %d = %d$ outcomes." % (b, c, b * c))], "TH", "150 150 150 150"),
                _tf9_nhan([("The sample space has $%d$ elements" % (N * N), ly_om),
                 ("The sample space has $%d$ elements" % (2 * N), ly_om),
                 ("The event ``Both litmus papers turn red'' has $%d$ favorable outcomes" % (a * a),
                  "Choose $2$ different vials out of $%d$ acidic vials: $C_{%d}^{2} = %d$." % (a, a, _tf9_C(a, 2))),
                 ("The event ``Neither litmus paper changes color'' has $%d$ favorable outcomes" % (2 * c),
                  "Choose $2$ vials out of $%d$ neutral vials: $C_{%d}^{2} = %d$." % (c, c, _tf9_C(c, 2)))], "TH", "150.06 150.01 150.06 150.01"))
            # c) VD - xác suất theo định nghĩa cổ điển
            dd, xx, kk = _tf9_C(a, 2), _tf9_C(b, 2), _tf9_C(c, 2)
            ly = lambda so, ten: r"%s: $P = \dfrac{%d}{%d} = %s$." % (ten, so, Om, _tf9_ps(_Fr9(so, Om)))
            y_c = _tf9_y(*_tf9_gop(
                _tf9_xs("both litmus papers turn red", _Fr9(dd, Om), [_Fr9(xx, Om), (_Fr9(a, N), 9), (_Fr9(dd, N * N), 2)],
                        ly(dd, "There are $C_{%d}^{2} = %d$ ways to choose two acidic vials" % (a, dd)), "L10_C9_B27_VD151"),
                _tf9_xs("both litmus papers turn blue", _Fr9(xx, Om), [_Fr9(dd, Om), (_Fr9(b, N), 9), (_Fr9(xx, N * N), 2)],
                        ly(xx, "There are $C_{%d}^{2} = %d$ ways to choose two basic vials" % (b, xx)), "L10_C9_B27_VD151"),
                _tf9_xs("the two litmus papers have the same color", _Fr9(dd + xx + kk, Om), [(_Fr9(dd + xx, Om), 8), _Fr9(3, N)],
                        ly(dd + xx + kk, "The colors are the same when both vials are of the same type: $%d + %d + %d = %d$ ways" % (dd, xx, kk, dd + xx + kk)), "L10_C9_B27_VD151"),
                _tf9_xs(r"one piece of litmus paper turns red and the other does not change color", _Fr9(a * c, Om), [(_Fr9(a + c, Om), 7), (_Fr9(a * c, N * N), 2), (_Fr9(2 * a * c, Om), 13)],
                        ly(a * c, r"There are $%d\cdot %d = %d$ ways to choose one acid bottle and one neutral bottle" % (a, c, a * c)), "L10_C9_B27_VD151")))
            # d) VDC - nhiều bước: biến cố đối, đếm hai loại khác nhau
            kd = _tf9_C(N - a, 2)
            ly_it = (r"The complement event ``no paper turns red'' (neither vial is acidic) has $C_{%d}^{2} = %d$ outcomes, so $P = 1 - \dfrac{%d}{%d} = %s$." % (N - a, kd, kd, Om, _tf9_ps(1 - _Fr9(kd, Om))))
            ly_kh = (r"The complement event is ``the two papers have the same color'' with $%d$ outcomes, so $P = 1 - \dfrac{%d}{%d} = %s$."
                     % (dd + xx + kk, dd + xx + kk, Om, _tf9_ps(1 - _Fr9(dd + xx + kk, Om))))
            ly_dx = r"Choose one acidic vial and one basic vial: $%d\cdot %d = %d$ ways, $P = %s$." % (a, b, a * b, _tf9_ps(_Fr9(a * b, Om)))
            y_d = _tf9_y(*_tf9_gop(
                _tf9_xs("at least one litmus paper turns red", 1 - _Fr9(kd, Om), [(_Fr9(dd, Om), 4), (_Fr9(kd, Om), 1), (_Fr9(a, N), 2)], ly_it, "L10_C9_B27_VDC152"),
                _tf9_xs("the two litmus papers have different colors", 1 - _Fr9(dd + xx + kk, Om),
                        [(_Fr9(a * b, Om), 3), (_Fr9(dd + xx + kk, Om), 1)], ly_kh, "L10_C9_B27_VDC152"),
                _tf9_xs("one paper turns red and one turns blue", _Fr9(a * b, Om), [(_Fr9(2 * a * b, Om), 13), (_Fr9(a * b, N * N), 2),
                                                                                 (_Fr9(a + b, Om), 7)], ly_dx, "L10_C9_B27_VDC151"),
                _tf9_xs(r"exactly one piece of litmus paper turns red", _Fr9(a * (N - a), Om), [(1 - _Fr9(kd, Om), 14), (_Fr9(a, N), 9), (_Fr9(a * b, Om), 8)],
                        r"Choosing one acid bottle and one non-acid bottle: $%d\cdot %d = %d$ ways, $P = %s$." % (a, N - a, a * (N - a), _tf9_ps(_Fr9(a * (N - a), Om))), "L10_C9_B27_VDC151")))
        except _Tf9Lai:
            continue
        da_co.add((a, b, c))
        cau += TF_baitoan_du(debai, [y_a, y_b, y_c, y_d], 0, 0, socot)
    return cau


# =====================================================================
# BỔ SUNG CÁC DẠNG NHẬN BIẾT CHO CHƯƠNG 9 (29/09/2026)
# ---------------------------------------------------------------------
# Ma trận đề hệ số 1 đòi các câu nhận biết khái niệm xác suất, nhưng
# ngân hàng mới chỉ có các câu tính toán mức TH/VD. Khối này viết đủ
# các câu nhận biết còn thiếu, nhờ đó chương 9 ra được đề hệ số 1.
# =====================================================================
import random as _rd


def _ba_nhieu9(dapso, ung_vien, buoc=None):
    """Ba phương án nhiễu đôi một khác nhau và khác đáp số."""
    ds = []
    for v in ung_vien:
        if v != dapso and v not in ds:
            ds.append(v)
        if len(ds) == 3:
            return ds
    k = 1
    while len(ds) < 3:
        v = buoc(k) if buoc else str(k)
        if v != dapso and v not in ds:
            ds.append(v)
        k += 1
    return ds


def L10_C9_B26_NB142_MC_A_01(socau, dang=1):
    """Nhận biết phép thử ngẫu nhiên (hoặc hoạt động KHÔNG phải phép thử ngẫu nhiên).

    CLAUDE 29/12/2026: thêm hoạt động và cách hỏi ngược - co Lan duyet lai.
    """
    NGAU_NHIEN = [r"Rolling a fair die and observing the number shown",
                  r"Tossing a coin and observing the side shown",
                  r"Drawing a card at random from a box of $10$ cards with different numbers and reading its number",
                  r"Choosing a student at random in a class with both boys and girls and seeing whether the student is a boy or a girl",
                  r"Spinning an arrow on a disc divided into parts of different colors and seeing at which color it stops",
                  r"Taking a marble at random from a box with blue and red marbles and seeing its color",
                  r"Two friends playing one round of rock paper scissors and seeing who wins",
                  r"Drawing one of $5$ different exam questions and seeing which question it is",
                  r"Opening a book at a random page and reading the page number"]
    KHONG = [r"Heating water under normal conditions to $100^{\circ}\mathrm{C}$ and observing whether it boils",
             r"Finding the sum of the two natural numbers $3$ and $5$",
             r"Counting the days of January",
             r"Dropping a stone from a height and observing whether it falls or flies up",
             r"Adding two even numbers and checking whether the result is even",
             r"Taking a marble from a box with only red marbles and seeing its color",
             r"Counting the sides of a hexagon",
             r"Drawing a triangle and finding the sum of its three angles",
             r"Solving the equation $2x - 6 = 0$"]
    da_co, cauTN = [], ""
    while len(da_co) < socau:
        nguoc = random.random() < 0.4
        mot, ba = (KHONG, NGAU_NHIEN) if nguoc else (NGAU_NHIEN, KHONG)
        dung, bo = random.choice(mot), [loi(98 if nguoc else 1, x) for x in random.sample(ba, 3)]
        if (dung, set(bo)) in da_co:
            continue
        da_co.append((dung, set(bo)))
        giai = r"A random experiment is an experiment whose result \textbf{cannot be predicted}, although the set of all possible results is known." + XD9
        if nguoc:
            debai = r"Which of the following activities is \textbf{not} a random experiment?"
            giai += (r"$\bullet$ ``%s'': the result is known in advance, so it is not a random experiment." % dung
                     + XD9 + r"$\bullet$ The results of the other activities are not known in advance, so they are random experiments.")
        else:
            debai = r"Which of the following activities is a \textbf{random experiment}?"
            giai += (r"$\bullet$ ``%s'': it is not known in advance which result will occur, so this is a random experiment." % dung
                     + XD9 + r"$\bullet$ The results of the other activities are known in advance, so they are not random experiments.")
        cauTN += MC_SA_answer_text(debai, dung, bo, giai, 0, 0, dang)
    return cauTN


def L10_C9_B26_NB143_MC_A_01(socau, dang=1):
    """Nhận biết không gian mẫu của một phép thử đơn giản: tám phép thử.

    CLAUDE 29/12/2026: thêm phép thử (trước chỉ có xúc xắc, đồng xu, thẻ) - co Lan duyet lai.
    """
    def tap(ds):
        return r"$\Omega = \{%s\}$" % "; ".join(str(x) for x in ds)

    def xuc_xac():
        return (r"A fair die is rolled and the number shown is observed. The sample space of the experiment is", tap(range(1, 7)),
                [loi(1, tap(range(1, 6))), loi(2, tap(range(7))), loi(3, tap([2, 4, 6])), loi(3, tap([6]))], r"The die has six faces with numbers from $1$ to $6$.")

    def dong_xu():
        return (r"A fair coin is tossed and the side shown is observed ($S$: tails, $N$: heads). The sample space of the experiment is", tap("SN"),
                [loi(1, tap("S")), loi(1, tap("N")), loi(2, tap(["S", "N", "SN"]))], r"Tossing a coin has only two outcomes, tails or heads.")

    def hai_dong_xu():
        return (r"A fair coin is tossed twice in a row ($S$: tails, $N$: heads). The sample space of the experiment is", tap(["SS", "SN", "NS", "NN"]),
                [loi(1, tap(["SS", "NN"])), loi(4, tap(["SS", "SN", "NN"])), loi(5, tap("SN")), loi(1, tap(["SN", "NS"]))], r"Each toss has two outcomes, and the outcomes $SN$ and $NS$ are different.")

    def the():
        n = random.randint(5, 20)
        return (r"A box has $%d$ cards numbered from $1$ to $%d$. One card is drawn at random. The number of elements of the sample space is" % (n, n), "$%d$" % n,
                [loi(1, "$%d$" % (n - 1)), loi(2, "$%d$" % (n + 1)), "$%d$" % (2 * n)], r"Each outcome of the experiment is drawing one of $%d$ different cards." % n)

    def ba_ban():
        x, y, z = sorted(random.sample(["M", "N", "P", "Q", "R"], 3))
        cap = [x + y, y + z, x + z]
        return (r"Choose $2$ of three students denoted by $%s$, $%s$, $%s$ at random for classroom duty. The sample space of the experiment is" % (x, y, z), tap(cap),
                [loi(5, tap([x, y, z])), loi(1, tap(cap[:2])), loi(5, tap([x + y + z]))], r"Each outcome is a choice of $2$ students, regardless of order.")

    def ngay_trong_tuan():
        return (r"A student is asked at random on which day of the week the student's birthday falls this year. The number of elements of the sample space is", "$7$",
                [loi(1, "$6$"), "$12$", "$30$"], r"Each outcome is one of the seven days of the week, from Monday to Sunday.")

    def so_chan():
        n = random.randint(4, 9)
        dung = [2 * i for i in range(1, n) if 2 * i < 2 * n]
        return (r"An even positive integer less than $%d$ is chosen at random. The sample space of the experiment is" % (2 * n), tap(dung),
                [loi(2, tap(dung + [2 * n])), loi(2, tap([0] + dung)), loi(2, tap([x - 1 for x in dung])), loi(2, tap(range(1, 2 * n)))], r"The even positive integers less than $%d$ are the numbers from $2$ to $%d$." % (2 * n, 2 * n - 2))

    def tran_dau():
        return (r"Two football teams play a group-stage match, and the result of the home team is observed ($T$: win, $H$: draw, $B$: loss). The sample space of the experiment is", tap("THB"),
                [loi(1, tap("TB")), loi(1, tap("T")), loi(1, tap("TH"))], r"The home team may win, draw or lose.")

    kieu = [xuc_xac, dong_xu, hai_dong_xu, the, ba_ban, ngay_trong_tuan, so_chan, tran_dau]
    xoay, da_co, cauTN = _xoay9(len(kieu)), [], ""
    while len(da_co) < socau:
        debai, dung, nhieu, ly_do = kieu[next(xoay)]()
        if debai in da_co:
            continue
        da_co.append(debai)
        giai = r"The sample space is the set of \textbf{all} possible outcomes of the experiment." + XD9 + ly_do + XD9 + r"Hence the correct answer is %s." % dung
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def _phep_thu9():
    """Phép thử kèm các biến cố không thể, chắc chắn và có thể xảy ra (dùng chung cho NB145, NB146)."""
    m, n = random.randint(7, 12), random.randint(8, 20)
    a, b = random.randint(3, 9), random.randint(3, 9)
    return random.choice([
        (r"A fair die is rolled.",
         [r"The number shown is $%d$" % m, r"The number shown is greater than $6$", r"The number shown is less than $1$"],
         [r"The number shown is less than $%d$" % m, r"The number shown is a positive integer", r"The number shown does not exceed $6$"],
         [r"The number shown is even", r"The number shown is greater than $4$", r"The number shown is $6$", r"The number shown is prime"]),
        (r"Two fair dice are rolled at the same time.",
         [r"The sum of the numbers shown is $1$", r"The sum of the numbers shown is greater than $12$", r"The product of the numbers shown is $7$"],
         [r"The sum of the numbers shown is not less than $2$", r"The sum of the numbers shown is less than $13$", r"The product of the numbers shown does not exceed $36$"],
         [r"The sum of the numbers shown is $12$", r"The two dice show equal numbers", r"The product of the numbers shown is odd", r"The sum of the numbers shown is greater than $2$"]),
        (r"A box has $%d$ cards numbered from $1$ to $%d$. One card is drawn at random." % (n, n),
         [r"The number on the card is $0$", r"The number on the card is greater than $%d$" % n, r"The number on the card is divisible by $%d$" % (n + 1)],
         [r"The number on the card is a natural number other than $0$", r"The number on the card does not exceed $%d$" % n, r"The number on the card is less than $%d$" % (n + 1)],
         [r"The number on the card is odd", r"The number on the card is $%d$" % n, r"The number on the card is greater than $1$", r"The number on the card is divisible by $5$"]),
        (r"A box has only $%d$ blue marbles and $%d$ red marbles. Take two marbles at random at the same time." % (a, b),
         [r"A yellow marble is taken", r"Both marbles taken are white", r"Three blue marbles are taken"],
         [r"At least one marble that is blue or red is taken", r"No yellow marble is taken", r"At most two red marbles are taken"],
         [r"The two marbles taken have the same color", r"The two marbles taken have different colors", r"At least one red marble is taken", r"Both marbles taken are blue"]),
        (r"A fair coin is tossed three times in a row.",
         [r"Heads appears exactly four times", r"Neither tails nor heads appears"],
         [r"Heads appears at most three times", r"At least two tosses give the same result"],
         [r"All three tosses show tails", r"Heads appears exactly once", r"The first toss shows heads", r"Tails appears at least once"]),
        (r"A two-digit natural number is chosen at random.",
         [r"The chosen number is less than $10$", r"The chosen number is divisible by $100$", r"The chosen number is greater than $99$"],
         [r"The chosen number is greater than $9$", r"The chosen number does not exceed $99$", r"The tens digit of the chosen number is not $0$"],
         [r"The chosen number is divisible by $10$", r"The chosen number is greater than $10$", r"The chosen number has two equal digits", r"The chosen number is odd"]),
    ])


def _nhan_bien_co(socau, dang, chac_chan):
    da_co, cauTN = [], ""
    while len(da_co) < socau:
        phep_thu, khong, chac, thuong = _phep_thu9()
        dung, nguoc = (random.choice(chac), random.choice(khong)) if chac_chan else (random.choice(khong), random.choice(chac))
        hai = random.sample(thuong, 2)
        if (phep_thu, dung) in da_co and len(da_co) < 60:
            continue
        da_co.append((phep_thu, dung))
        if chac_chan:
            debai = phep_thu + r" Which of the following events is a \textbf{certain event}?"
            giai = (r"A certain event is an event that \textbf{always occurs} when the experiment is performed."
                    + XD9 + r"$\bullet$ ``%s'': always occurs, so it is a certain event." % dung
                    + XD9 + r"$\bullet$ ``%s'': never occurs, so it is an impossible event." % nguoc)
        else:
            debai = phep_thu + r" Which of the following events is an \textbf{impossible event}?"
            giai = (r"An impossible event is an event that \textbf{never occurs} when the experiment is performed."
                    + XD9 + r"$\bullet$ ``%s'': never occurs, so it is an impossible event." % dung
                    + XD9 + r"$\bullet$ ``%s'': always occurs, so it is a certain event." % nguoc)
        giai += XD9 + r"$\bullet$ The two remaining events may or may not occur."
        cauTN += MC_SA_answer_text(debai, r"``%s''" % dung, [loi(1, r"``%s''" % nguoc)] + [loi(2, r"``%s''" % x) for x in hai], giai, 0, 0, dang)
    return cauTN


def L10_C9_B26_NB145_MC_A_01(socau, dang=1):
    """Nhận biết biến cố không thể, sáu phép thử _phep_thu9.

    CLAUDE 29/12/2026: thêm phép thử (trước chỉ có xúc xắc) - co Lan duyet lai.
    """
    return _nhan_bien_co(socau, dang, False)


def L10_C9_B26_NB146_MC_A_01(socau, dang=1):
    """Nhận biết biến cố chắc chắn, sáu phép thử _phep_thu9.

    CLAUDE 29/12/2026: thêm phép thử (trước chỉ có xúc xắc) - co Lan duyet lai.
    """
    return _nhan_bien_co(socau, dang, True)


def L10_C9_B26_NB147_MC_A_01(socau, dang=1):
    """Nhận biết biến cố đối: năm phép thử, mười hai cặp biến cố đối.

    CLAUDE 29/12/2026: thêm phép thử (trước chỉ có xúc xắc) - co Lan duyet lai.
    """
    # (phép thử, A, biến cố đối của A, ba phương án sai kèm mã lỗi: 01 không cùng xảy ra với A nhưng chưa phải đối, 02 có thể cùng xảy ra với A)
    CAP = [
        (r"A fair die is rolled.", r"The number shown is even", r"The number shown is odd",
         [(r"The number shown is prime", 2), (r"The number shown is $1$", 1), (r"The number shown is greater than $3$", 2)]),
        (r"A fair die is rolled.", r"The number shown is greater than $4$", r"The number shown is less than or equal to $4$",
         [(r"The number shown is less than $4$", 1), (r"The number shown is $4$", 1), (r"The number shown is greater than or equal to $4$", 2)]),
        (r"A fair die is rolled.", r"The number shown is $6$", r"The number shown is not $6$",
         [(r"The number shown is $1$", 1), (r"The number shown is less than $5$", 1), (r"The number shown is odd", 1)]),
        (r"A fair die is rolled.", r"The number shown is divisible by $3$", r"The number shown is not divisible by $3$",
         [(r"The number shown is divisible by $2$", 2), (r"The number shown is less than $3$", 1), (r"The number shown is even", 2)]),
        (r"A fair coin is tossed three times in a row.", r"Tails appears at least once", r"All three tosses show heads",
         [(r"Heads appears at least once", 2), (r"All three tosses show tails", 2), (r"Exactly one toss shows heads", 2)]),
        (r"A fair coin is tossed three times in a row.", r"All three tosses show tails", r"Heads appears at least once",
         [(r"All three tosses show heads", 1), (r"Tails appears at least once", 2), (r"Exactly one toss shows heads", 1)]),
        (r"A box has $5$ blue marbles and $4$ red marbles. Take two marbles at random at the same time.", r"The two marbles taken have the same color", r"The two marbles taken have different colors",
         [(r"Both marbles taken are blue", 2), (r"Both marbles taken are red", 2), (r"At least one of the marbles taken is red", 2)]),
        (r"A box has $5$ blue marbles and $4$ red marbles. Take two marbles at random at the same time.", r"At least one of the marbles taken is red", r"Both marbles taken are blue",
         [(r"Both marbles taken are red", 2), (r"At least one of the marbles taken is blue", 2), (r"Exactly one of the marbles taken is red", 2)]),
        (r"Choose three students at random from a class with both boys and girls.", r"All three chosen students are boys", r"At least one girl is chosen",
         [(r"All three chosen students are girls", 1), (r"Exactly one girl is chosen", 1), (r"At least one boy is chosen", 2)]),
        (r"Choose three students at random from a class with both boys and girls.", r"At most one girl is chosen", r"At least two girls are chosen",
         [(r"At least one girl is chosen", 2), (r"Exactly two girls are chosen", 1), (r"Exactly one girl is chosen", 2)]),
        (r"Two fair dice are rolled at the same time.", r"The product of the numbers shown is odd", r"At least one die shows an even number",
         [(r"Both dice show even numbers", 1), (r"Both dice show odd numbers", 2), (r"At least one die shows an odd number", 2)]),
        (r"Two fair dice are rolled at the same time.", r"The sum of the numbers shown is greater than $9$", r"The sum of the numbers shown does not exceed $9$",
         [(r"The sum of the numbers shown is less than $9$", 1), (r"The sum of the numbers shown is $9$", 1), (r"The sum of the numbers shown is not less than $9$", 2)]),
    ]

    xoay, cauTN = _xoay9(len(CAP)), ""
    for _ in range(socau):
        phep_thu, A, doi, sai = CAP[next(xoay)]
        debai = phep_thu + r" Let $A$ be the event ``%s''. The complementary event $\overline{A}$ of $A$ is" % A
        giai = (r"The complementary event $\overline{A}$ occurs if and only if $A$ does not occur."
                + XD9 + r"``%s'' not occurring means ``%s''." % (A, doi)
                + XD9 + r"For each remaining event, some outcome of the experiment makes both it and $A$ occur or both not occur, so it is not the complement of $A$.")
        cauTN += MC_SA_answer_text(debai, r"``%s''" % doi, [loi(k, r"``%s''" % x) for x, k in sai], giai, 0, 0, dang)
    return cauTN


def L10_C9_B26_NB148_MC_A_01(socau, dang=1):
    """Nhận biết nguyên lí xác suất bé: phát biểu nguyên lí hoặc áp dụng vào một tình huống (số liệu giả định).

    CLAUDE 29/12/2026: thêm sáu tình huống (trước chỉ hỏi phát biểu) - co Lan duyet lai.
    """
    # (tình huống có xác suất rất bé, điều "gần như không xảy ra", "không bao giờ", "chắc chắn")
    TINH_HUONG = [
        (r"Suppose that the probability that a lottery ticket wins the jackpot is $%s$. Mr. Tu buys one ticket.", r"Mr. Tu wins the jackpot"),
        (r"Suppose that the probability that a new light bulb fails on its first day is $%s$. Hoa buys one such bulb.", r"the bulb bought by Hoa fails on its first day"),
        (r"Suppose that the probability that a trip of a building's lift has a problem is $%s$. Ms. Mai takes one trip.", r"the lift has a problem on Ms. Mai's trip"),
        (r"Suppose that the probability of guessing the password of an account at random in one try is $%s$. A person makes one random guess.", r"that person guesses the password correctly"),
        (r"Suppose that the probability that a parcel of a company gets lost is $%s$. Ms. Hanh sends one parcel with that company.", r"Ms. Hanh's parcel gets lost"),
        (r"Suppose that the probability that a milk carton of a factory has defective packaging is $%s$. Mr. Nam buys one carton from that factory.", r"the carton bought by Mr. Nam has defective packaging"),
    ]
    PHAT_BIEU = [r"According to the \textbf{principle of small probability}, which of the following statements is true?",
                 r"Which of the following states the \textbf{principle of small probability}?"]
    xoay, da_co, cauTN = _xoay9(len(TINH_HUONG) + 1), [], ""
    while len(da_co) < socau:
        i = next(xoay)
        if i == len(TINH_HUONG):
            debai = random.choice(PHAT_BIEU)
            dung = r"If an event has a very small probability, then in one trial the event \textbf{almost never occurs}"
            nhieu = [loi(1, r"If an event has a very small probability, then that event \textbf{never} occurs"),
                     loi(2, r"If an event has a very small probability, then that event \textbf{certainly} occurs"),
                     loi(3, "If an event has a very small probability, then the probability of its complement is also very small")]
        else:
            tinh_huong, viec = TINH_HUONG[i]
            p = random.choice(["0.00001", "0.00002", "0.000001", "0.00005", "0.000003"])
            debai = tinh_huong % p.replace(".", ".") + r" According to the principle of small probability, which of the following conclusions is reasonable?"
            dung = r"It almost never happens that %s" % viec
            nhieu = [loi(1, r"It can never happen that %s" % viec), loi(2, r"It certainly happens that %s" % viec),
                     loi(4, r"It is equally likely to happen or not to happen that %s" % viec)]
        if debai in da_co and len(da_co) < 30:
            continue
        da_co.append(debai)
        giai = (r"Principle of small probability: if an event has a \textbf{very small} probability, then in one trial the event \textbf{almost never occurs}."
                + XD9 + r"$\bullet$ We do not say ``it can never happen'' because a small probability is still different from $0$."
                + XD9 + r"$\bullet$ If $P\left(A\right)$ is very small, then $P\left(\overline{A}\right) = 1 - P\left(A\right)$ is very close to $1$.")
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C9_B26_NB149_MC_A_01(socau, dang=1):
    """Nhận biết định nghĩa cổ điển của xác suất: công thức, biểu thức với số cụ thể (chưa rút gọn), điều kiện áp dụng.

    CLAUDE 29/12/2026: thêm ba kiểu (trước chỉ hỏi công thức) - co Lan duyet lai.
    """
    xoay, da_co, cauTN = _xoay9(4), [], ""
    while len(da_co) < socau:
        kieu, E = next(xoay), random.choice(["E", "A", "B"])
        P = r"P\left(%s\right) = " % E
        giai = (r"When the outcomes of the experiment are equally likely, the probability of the event $%s$ is $%s\dfrac{n\left(%s\right)}{n\left(\Omega\right)}$, where $n\left(%s\right)$ is the number of outcomes favorable to $%s$ and $n\left(\Omega\right)$ is the number of possible outcomes." % (E, P, E, E, E))
        if kieu == 0:
            debai = (r"Consider an experiment whose sample space $\Omega$ has finitely many \textbf{equally likely} outcomes, and let $%s$ be an event. By the classical definition, the probability of the event $%s$ is" % (E, E))
            dung = r"$%s\dfrac{n\left(%s\right)}{n\left(\Omega\right)}$" % (P, E)
            nhieu = [loi(1, r"$%s\dfrac{n\left(\Omega\right)}{n\left(%s\right)}$" % (P, E)), loi(2, r"$%sn\left(%s\right)\cdot n\left(\Omega\right)$" % (P, E)),
                     loi(2, r"$%sn\left(\Omega\right) - n\left(%s\right)$" % (P, E))]
        elif kieu == 3:
            debai = r"The classical definition of probability applies to an experiment with finitely many outcomes that also satisfies which of the following conditions?"
            dung = r"The possible outcomes of the experiment are equally likely"
            nhieu = [loi(3, x) for x in (r"The possible outcomes of the experiment are natural numbers", r"The experiment has only two possible outcomes", r"The experiment must be performed many times")]
        else:
            om = random.choice([12, 15, 20, 24, 28, 36, 45, 50])
            t = random.randint(3, om // 2 - 1)
            if kieu == 1:
                debai = (r"An experiment has $%d$ equally likely outcomes, $%d$ of which are favorable to the event $%s$. The probability of the event $%s$ is" % (om, t, E, E))
            else:
                debai = r"An experiment has equally likely outcomes with $n\left(\Omega\right) = %d$, and the event $%s$ has $n\left(%s\right) = %d$. Then" % (om, E, E, t)
            dung = r"$%s\dfrac{%d}{%d}$" % (P, t, om)
            nhieu = [loi(1, r"$%s\dfrac{%d}{%d}$" % (P, om, t)), loi(4, r"$%s\dfrac{%d}{%d}$" % (P, om - t, om)), loi(5, r"$%s\dfrac{1}{%d}$" % (P, om))]
            giai += XD9 + r"Here the number of favorable outcomes is $%d$ and the number of possible outcomes is $%d$." % (t, om)
        if debai in da_co and kieu != 3 and len(da_co) < 40:
            continue
        da_co.append(debai)
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C9_B27_NB153_MC_A_01(socau, dang=1):
    """Mô tả các tính chất cơ bản của xác suất: chọn khẳng định đúng hoặc khẳng định sai.

    CLAUDE 29/12/2026: thêm khẳng định và cách hỏi ngược - co Lan duyet lai.
    """
    DUNG = [r"$0 \le P\left(E\right) \le 1$ for every event $E$",
            r"$P\left(\Omega\right) = 1$",
            r"$P\left(\varnothing\right) = 0$",
            r"$P\left(\overline{E}\right) = 1 - P\left(E\right)$ for every event $E$",
            r"$P\left(E\right) + P\left(\overline{E}\right) = 1$ for every event $E$",
            "The probability of a certain event equals $1$",
            r"The probability of an impossible event is $0$"]
    SAI = [r"$P\left(E\right)$ can be greater than $1$",
           r"$P\left(\Omega\right) = 0$",
           r"$P\left(\varnothing\right) = 1$",
           r"$P\left(\overline{E}\right) = P\left(E\right) - 1$ for every event $E$",
           r"$P\left(E\right)$ can be a negative number",
           r"$P\left(\overline{E}\right) = -P\left(E\right)$ for every event $E$",
           r"The probability of every event is less than $1$",
           r"The probability of every event is greater than $0$"]
    MA_SAI = dict(zip(SAI, (1, 2, 2, 3, 1, 3, 4, 4)))                 # mã lỗi của từng khẳng định sai
    da_co, cauTN = [], ""
    while len(da_co) < socau:
        nguoc = random.random() < 0.4
        dung, bo = (random.choice(SAI), random.sample(DUNG, 3)) if nguoc else (random.choice(DUNG), random.sample(SAI, 3))
        bo = [loi(98 if nguoc else MA_SAI[x], x) for x in bo]
        if (dung, set(bo)) in da_co:
            continue
        da_co.append((dung, set(bo)))
        giai = (r"Basic properties of probability:"
                + XD9 + r"$\bullet$ $0 \le P\left(E\right) \le 1$ for every event $E$;"
                + XD9 + r"$\bullet$ $P\left(\Omega\right) = 1$ (certain event) and $P\left(\varnothing\right) = 0$ (impossible event);"
                + XD9 + r"$\bullet$ $P\left(\overline{E}\right) = 1 - P\left(E\right)$." + XD9)
        if nguoc:
            debai = r"Which of the following statements about probability is \textbf{false}?"
            giai += r"By comparison, the false statement is: %s." % dung
        else:
            debai = r"Which of the following statements about probability is \textbf{true}?"
            giai += r"By comparison, the true statement is: %s." % dung
        cauTN += MC_SA_answer_text(debai, dung, bo, giai, 0, 0, dang)
    return cauTN


def L10_C9_B27_VD155_TL_A_01(socau, dong=1):
    """Tự luận: mô tả không gian mẫu và tính xác suất, năm bối cảnh, mỗi câu hai ý.

    CLAUDE 29/12/2026: thêm bốn bối cảnh (trước chỉ có hai con xúc xắc) - co Lan duyet lai.
    """
    C = math.comb
    HOI_OM = "Find the number of elements of the sample space."

    def ps(t, om):
        p = _Ps9(t, om)
        return r"\dfrac{%d}{%d}" % (t, om) + ("" if p.denominator == om else " = " + _tex9(p))

    def hai_xuc_xac():
        s, m = random.randint(4, 10), random.randint(1, 6)
        cap = [c for c in _hai_xuc_xac() if sum(c) == s]
        k = len(cap)
        return (r"Two fair dice are rolled at the same time.", 36, LY_36,
                r"Find the probability of the event $E$: ``The sum of the numbers on the two dice is $%d$''." % s, k,
                r"The outcomes favorable to $E$ are: %s, so $n\left(E\right) = %d$." % (_liet_ke9(cap), k),
                r"Find the probability of the event $F$: ``At least one die shows the number $%d$''." % m, 11,
                r"The complement of $F$ is ``No die shows the number $%d$'', with $5\cdot 5 = 25$ outcomes. Therefore $n\left(F\right) = 36 - 25 = 11$." % m)

    def hai_loai(mau, hoi1, hoi2, doi):
        a, b = random.randint(5, 10), random.randint(3, 8)
        om, t1, t2 = C(a + b, 3), C(a, 2) * b, C(a + b, 3) - C(a, 3)
        return (mau % (a, b), om, r"Choosing $3$ out of $%d$ elements, regardless of order, gives $n\left(\Omega\right) = C_{%d}^{3} = %d$." % (a + b, a + b, om),
                hoi1, t1, r"By the multiplication rule, $n\left(E\right) = C_{%d}^{2}\cdot %d = %d$." % (a, b, t1),
                hoi2, t2, r"The complement of $F$ is ``%s'', with $C_{%d}^{3} = %d$ outcomes. Therefore $n\left(F\right) = %d - %d = %d$." % (doi, a, C(a, 3), om, C(a, 3), t2))

    def the():
        n = random.choice([10, 12, 14, 16, 18, 20])
        om, l = C(n, 2), n // 2
        return (r"A box has $%d$ cards numbered from $1$ to $%d$. Two cards are drawn at random at the same time." % (n, n), om,
                r"Choosing $2$ out of $%d$ cards, regardless of order, gives $n\left(\Omega\right) = C_{%d}^{2} = %d$." % (n, n, om),
                r"Find the probability of the event $E$: ``The numbers on both cards are even''.", C(l, 2),
                r"There are $%d$ cards with even numbers, so $n\left(E\right) = C_{%d}^{2} = %d$." % (l, l, C(l, 2)),
                r"Find the probability of the event $F$: ``The sum of the two numbers on the cards is odd''.", l * l,
                r"The sum is odd when one number is even and the other is odd, so $n\left(F\right) = %d\cdot %d = %d$." % (l, l, l * l))

    def xep_hang():
        n = random.randint(5, 8)
        f = math.factorial
        return (r"Arrange $%d$ students, including An and Binh, at random in a row." % n, f(n),
                r"Each arrangement is a permutation of $%d$ elements, so $n\left(\Omega\right) = %d! = %d$." % (n, n, f(n)),
                r"Find the probability of the event $E$: ``An stands at the left end of the row''.", f(n - 1),
                r"An stands at the left end and the $%d$ remaining students are arranged freely, so $n\left(E\right) = %d! = %d$." % (n - 1, n - 1, f(n - 1)),
                r"Find the probability of the event $F$: ``An and Binh stand next to each other''.", 2 * f(n - 1),
                r"Treat An and Binh as one block. There are $%d!$ ways to arrange the block and the remaining students, and $2$ ways to swap An and Binh, so $n\left(F\right) = 2\cdot %d! = %d$." % (n - 1, n - 1, 2 * f(n - 1)))

    kieu = [hai_xuc_xac, the, xep_hang,
            lambda: hai_loai(r"A research group has $%d$ engineers and $%d$ doctors. Choose $3$ people at random for a business trip.",
                             r"Find the probability of the event $E$: ``$2$ engineers and $1$ doctor are chosen''.", r"Find the probability of the event $F$: ``At least one doctor is chosen''.", r"All three chosen people are engineers"),
            lambda: hai_loai(r"A batch has $%d$ first-class items and $%d$ second-class items. Take $3$ items at random at the same time for inspection.",
                             r"Find the probability of the event $E$: ``$2$ first-class items and $1$ second-class item are taken''.", r"Find the probability of the event $F$: ``At least one second-class item is taken''.",
                             r"All three items taken are first-class")]
    xoay, da_co, cauTN, thu = _xoay9(len(kieu)), [], "", 0
    while len(da_co) < socau:
        debai, om, ly_om, hoi_e, e, ly_e, hoi_f, f, ly_f = kieu[next(xoay)]()
        thu += 1
        if (debai, hoi_e) in da_co and thu < 50 * socau:
            continue
        da_co.append((debai, hoi_e))
        # Đúng hai ý: ý đầu hỏi không gian mẫu hoặc biến cố E (kèm bước đếm không gian mẫu), ý sau hỏi biến cố F
        cauTN += TL_answer_text(debai, [random.choice([
            (HOI_OM, "%d" % om, ly_om),
            (hoi_e, _tex9(_Ps9(e, om)), ly_om + XD9 + ly_e + XD9 + r"Hence $P\left(E\right) = \dfrac{n\left(E\right)}{n\left(\Omega\right)} = %s$." % ps(e, om))]),
            (hoi_f, _tex9(_Ps9(f, om)), ly_f + XD9 + r"Hence $P\left(F\right) = \dfrac{n\left(F\right)}{n\left(\Omega\right)} = %s$." % ps(f, om))], 0, 0, dong)
    return cauTN


def L10_C9_B27_TH151_MC_A_01(socau, dang=1):
    """Tính xác suất bằng định nghĩa cổ điển trong phép thử đơn giản: chín kiểu bài _kieu_th151.

    CLAUDE 29/12/2026: thêm kiểu bài (trước chỉ có tổng hai con xúc xắc) - co Lan duyet lai.
    """
    return _xs9(socau, _kieu_th151(), dang)


# ==========================================================
# Bốn dạng còn thiếu hàm của chương 9 (Mapping đã khai từ trước).
# CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
# ==========================================================

def _so_tp(x, n=2):
    """Số thập phân theo cách viết Việt Nam (dấu phẩy), bỏ đuôi 0 thừa."""
    s = ("%%.%df" % n) % float(x)
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return s.replace(".", ".")


def L10_C9_B26_NB143_SA_A_01(socau):
    """Số phần tử của không gian mẫu: tám phép thử.

    CLAUDE 29/12/2026: thêm phép thử (trước chỉ có đồng xu, xúc xắc) - co Lan duyet lai.
    """
    HOI = r" What is the number of elements $n(\Omega)$ of the sample space?"

    def kieu(i):
        n = random.randint(2, 7)
        a, b = random.randint(3, 9), random.randint(3, 9)
        return [
            lambda: (r"A coin is tossed $%d$ times in a row and the results are observed." % n, 2 ** n, r"Each toss has $2$ outcomes, so $n(\Omega) = 2^{%d} = %d$." % (n, 2 ** n), [(2 * n, 6), (n * n, 7)]),
            lambda: (r"A die is rolled $%d$ times in a row and the numbers shown are observed." % (n % 3 + 1), 6 ** (n % 3 + 1),
                     r"Each roll has $6$ outcomes, so $n(\Omega) = 6^{%d} = %d$." % (n % 3 + 1, 6 ** (n % 3 + 1)), [(6 * (n % 3 + 1), 6)]),
            lambda: (r"A coin is tossed and a die is rolled, and the side of the coin and the number on the die are observed.", 12, r"The coin has $2$ outcomes and the die has $6$ outcomes, so $n(\Omega) = 2\cdot 6 = 12$.", [(8, 6)]),
            lambda: (r"A box has $%d$ cards numbered from $1$ to $%d$. One card is drawn at random and its number is read." % (5 * a + b, 5 * a + b), 5 * a + b,
                     r"One of $%d$ different cards may be drawn, so $n(\Omega) = %d$." % (5 * a + b, 5 * a + b), [(5 * a + b - 1, 1), (5 * a + b + 1, 2)]),
            lambda: (r"A disc is divided into $%d$ equal parts numbered from $1$ to $%d$. The arrow is spun twice, and each time the number of the part where it stops is recorded." % (a, a), a * a,
                     r"Each spin has $%d$ outcomes, so $n(\Omega) = %d\cdot %d = %d$." % (a, a, a, a * a), [(2 * a, 6), (a * (a - 1), 8)]),
            lambda: (r"Choose at random one of $%d$ boys and one of $%d$ girls to form a dancing couple." % (a, b), a * b,
                     r"There are $%d$ ways to choose the boy and $%d$ ways to choose the girl, so $n(\Omega) = %d\cdot %d = %d$." % (a, b, a, b, a * b), [(a + b, 6)]),
            lambda: (r"A natural number with $%d$ digits is chosen at random." % (n % 3 + 1 if n % 3 else 2), 9 * 10 ** (n % 3 if n % 3 else 1),
                     r"The number of natural numbers with $%d$ digits is $9\cdot 10^{%d} = %d$, so $n(\Omega) = %d$." % ((n % 3 + 1 if n % 3 else 2), (n % 3 if n % 3 else 1), *[9 * 10 ** (n % 3 if n % 3 else 1)] * 2), [(10 ** (n % 3 + 1 if n % 3 else 2), 9)]),
            lambda: (r"Choose two students at random at the same time from a group of $%d$ students." % (a + 2), math.comb(a + 2, 2),
                     r"Each outcome is a choice of $2$ out of $%d$ students, so $n(\Omega) = C_{%d}^{2} = %d$." % (a + 2, a + 2, math.comb(a + 2, 2)), [((a + 2) * (a + 1), 10), (2 * (a + 2), 6)]),
        ][i]()

    xoay, da_co, cau = _xoay9(8), set(), ""
    while len(da_co) < socau:
        de, kq, giai, sai = kieu(next(xoay))
        if de in da_co:
            continue
        da_co.add(de)
        gia_tri, ma = _ma9(kq, sai + [kq * 2, kq // 2, kq + 1, kq - 1])
        nhieu = [_gan9(x, ma, "%s") for x in _ba_nhieu9(kq, gia_tri, buoc=lambda t: kq + 10 * t)]
        cau += MC_SA_answer_const(de + HOI, kq, nhieu, giai, 0, 0, 2)
    return cau


def _phep_thu_liet_ke():
    """Các phép thử liệt kê được không gian mẫu: (đề, danh sách kết quả, {phát biểu: điều kiện}). Dùng cho TH150."""
    n, k = random.randint(8, 12), random.randint(2, 4)
    ten = random.sample(["M", "N", "P", "Q", "R"], 4)
    ten.sort()
    x = ten[0]
    return [
        (r"A coin is tossed twice in a row; $S$ denotes tails and $N$ denotes heads.", ["".join(y) for y in _day_SN(2)], {
            r"The two tosses give the same result": lambda w: w[0] == w[1], r"The two tosses give different results": lambda w: w[0] != w[1],
            r"Heads appears at least once": lambda w: "N" in w, r"The first toss shows tails": lambda w: w[0] == "S",
            r"The second toss shows tails": lambda w: w[1] == "S"}),
        (r"A coin is tossed three times in a row; $S$ denotes tails and $N$ denotes heads.", ["".join(y) for y in _day_SN(3)], {
            r"Heads appears exactly once": lambda w: w.count("N") == 1, r"Heads appears exactly twice": lambda w: w.count("N") == 2,
            r"All three tosses show the same side": lambda w: len(set(w)) == 1, r"The first two tosses both show tails": lambda w: w[:2] == "SS",
            r"The first toss and the last toss show different sides": lambda w: w[0] != w[2]}),
        (r"A fair die is rolled and the number shown is observed.", list(range(1, 7)), {
            r"The number shown is prime": lambda v: v in (2, 3, 5), r"The number shown is even": lambda v: v % 2 == 0,
            r"The number shown is greater than $4$": lambda v: v > 4, r"The number shown is a divisor of $6$": lambda v: 6 % v == 0,
            r"The number shown is not divisible by $3$": lambda v: v % 3 != 0}),
        (r"A box has $%d$ cards numbered from $1$ to $%d$. One card is drawn at random and its number is read." % (n, n), list(range(1, n + 1)), {
            r"The number on the card is divisible by $%d$" % k: lambda v: v % k == 0, r"The number on the card is odd": lambda v: v % 2 == 1,
            r"The number on the card is prime": lambda v: v in (2, 3, 5, 7, 11), r"The number on the card is less than $5$": lambda v: v < 5,
            r"The number on the card is a perfect square": lambda v: v in (1, 4, 9)}),
        (r"Choose two of four students denoted by $%s$ at random for classroom duty." % "$, $".join(ten), [ten[i] + ten[j] for i in range(4) for j in range(i + 1, 4)], {
            r"Student $%s$ is chosen" % x: lambda w: x in w, r"Student $%s$ is not chosen" % x: lambda w: x not in w,
            r"Exactly one of the two students $%s$, $%s$ is chosen" % (ten[0], ten[1]): lambda w: (ten[0] in w) != (ten[1] in w),
            r"At least one of the two students $%s$, $%s$ is chosen" % (ten[0], ten[1]): lambda w: ten[0] in w or ten[1] in w}),
    ]


def L10_C9_B26_TH150_MC_A_01(socau, dang=1):
    r"""Mô tả biến cố bằng tập hợp trong các thí nghiệm đơn giản: năm phép thử _phep_thu_liet_ke.

    Phương án nhiễu là các tập hợp khác của cùng phép thử. CLAUDE 29/12/2026: thêm phép thử - co Lan duyet lai.
    """
    def tap(ds):
        return r"\{%s\}" % "; ".join(str(x) for x in ds)

    xoay, da_co, cauTN = _xoay9(5), set(), ""
    while len(da_co) < socau:
        mo, om, bc = _phep_thu_liet_ke()[next(xoay)]
        mo_ta = random.choice(list(bc))
        if (mo, mo_ta) in da_co:
            continue
        da_co.add((mo, mo_ta))
        dung = "$A = %s$" % tap([x for x in om if bc[mo_ta](x)])
        gia_tri, ma = _ma9(dung, [("$A = %s$" % tap([x for x in om if f(x)]), 7) for k, f in bc.items() if k != mo_ta])
        doi = "$A = %s$" % tap([x for x in om if not bc[mo_ta](x)])
        nhieu = [_gan9(x, ma, "%s") for x in gia_tri if x != doi] + [loi(8, doi)]        # tập các kết quả KHÔNG thuận lợi: mã 08
        debai = mo + r" The sample space is $\Omega = %s$. Let $A$ be the event ``%s''. Which of the following statements is \textbf{true}?" % (tap(om), mo_ta)
        giai = r"Checking each element of $\Omega = %s$ and keeping the outcomes for which the event ``%s'' occurs, we get" % (tap(om), mo_ta) + XD9 + dung + "."
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C9_B26_TH150_SA_A_01(socau):
    r"""Số phần tử của biến cố: hai con xúc xắc (sáu điều kiện) và các phép thử _phep_thu_liet_ke.

    CLAUDE 29/12/2026: thêm điều kiện và phép thử (trước chỉ có hai con xúc xắc) - co Lan duyet lai.
    """
    def xuc_xac():
        s, k, d = random.randint(4, 10), random.randint(3, 5), random.randint(1, 3)
        mo_ta, f = random.choice([
            (r"The sum of the numbers on the two dice is $%d$" % s, lambda a, b: a + b == s),
            (r"The sum of the numbers on the two dice is divisible by $%d$" % k, lambda a, b: (a + b) % k == 0),
            (r"The numbers on the two dice differ by $%d$" % d, lambda a, b: abs(a - b) == d),
            (r"The product of the numbers on the two dice is $%d$" % (2 * s), lambda a, b: a * b == 2 * s),
            (r"The number on the first die is twice the number on the second die", lambda a, b: a == 2 * b),
            (r"The sum of the numbers on the two dice does not exceed $%d$" % k, lambda a, b: a + b <= k)])
        cap = [c for c in _hai_xuc_xac() if f(*c)]
        if not cap:
            return xuc_xac()
        # mã lỗi: 02 đếm (a; b) và (b; a) là một; 08 đếm các kết quả không thuận lợi
        khong_thu_tu = len({tuple(sorted(c)) for c in cap}) if set(cap) == {(b, a) for a, b in cap} else len(cap)
        return (r"Two fair dice are rolled at the same time.", mo_ta, len(cap),
                r"Each outcome is a pair $(a; b)$ where $a$, $b$ are respectively the numbers on the first die and the second die." + XD9
                + r"The outcomes favorable to $A$ are: %s." % _liet_ke9(cap), [(khong_thu_tu, 2), (36 - len(cap), 8)])

    def liet_ke(i):
        mo, om, bc = _phep_thu_liet_ke()[i]
        mo_ta = random.choice(list(bc))
        ds = [str(x) for x in om if bc[mo_ta](x)]
        return mo, mo_ta, len(ds), r"The outcomes favorable to $A$ are: $%s$." % "$; $".join(ds), [(len(om) - len(ds), 8)]

    kieu = [xuc_xac, xuc_xac, xuc_xac, lambda: liet_ke(1), lambda: liet_ke(3), lambda: liet_ke(4)]
    xoay, da_co, cau = _xoay9(len(kieu)), set(), ""
    while len(da_co) < socau:
        mo, mo_ta, kq, giai, sai = kieu[next(xoay)]()
        if (mo, mo_ta) in da_co:
            continue
        da_co.add((mo, mo_ta))
        debai = mo + r" Let $A$ be the event ``%s''. Find the number of elements $n(A)$ of the event $A$." % mo_ta
        giai += XD9 + r"Hence $n(A) = %d$." % kq
        gia_tri, ma = _ma9(kq, sai + [2 * kq, kq + 1, kq - 1])
        nhieu = [_gan9(x, ma, "%s") for x in _ba_nhieu9(kq, gia_tri, buoc=lambda t: kq + 2 * t)]
        cau += MC_SA_answer_const(debai, kq, nhieu, giai, 0, 0, 2)
    return cau


def L10_C9_B27_TH152_SA_A_01(socau):
    """Trả lời ngắn, cùng các kiểu bài với TH152_MC_A.

    CLAUDE 29/12/2026: thêm kiểu bài (trước chỉ có số không chia hết cho k) - co Lan duyet lai.
    """
    return _xs9(socau, _kieu_th152(), 2)


# =====================================================================
# BỔ SUNG 02/01/2027 - các dạng còn thiếu khi đối chiếu SGK, SBT (Kết nối tri thức), cô Lan duyệt bảng dạng 01/01/2027.
# Chỉ lấy ý tưởng dạng bài; lời, số liệu, bối cảnh viết mới. Mã lỗi dùng lại mã sẵn có của đơn vị.
# =====================================================================
import itertools

from cach_hoi import mot_cach as mot_cach9      # chọn ngẫu nhiên một cách viết câu dẫn


def _so9(socau, cac_kieu, dang):
    """Sinh socau câu có đáp số là số nguyên. Mỗi kiểu trả (đề, đáp số, các giá trị nhiễu, lời giải). dang 1: trắc nghiệm; 2: trả lời ngắn."""
    xoay, da_co, cau, thu = _xoay9(len(cac_kieu)), set(), "", 0
    while len(da_co) < socau:
        thu += 1
        if thu > 400 * socau:
            raise CauHongError("Chuong 9: khong sinh du %d cau khac nhau" % socau)
        de, kq, nhieu, giai = cac_kieu[next(xoay)]()
        gt, ma = _ma9(kq, nhieu + [kq + 1, kq - 1, kq + 2, kq + 3], uu_tien=dang == 2)
        gt = [x for x in gt if x > 0]
        if de in da_co or kq <= 0 or (dang == 2 and len(str(kq)) > 4):
            continue
        da_co.add(de)
        cau += MC_SA_answer_text(de, "$%d$" % kq, [_gan9(x, ma) for x in gt[:3]], giai, 0, 0, dang)
    return cau


def _tap9(ds):
    """Tập hợp các kết quả viết kiểu {1; 2; 3}."""
    return r"\{%s\}" % "; ".join(str(x) for x in ds)


def _nguyen_to9(x):
    return x > 1 and all(x % k for k in range(2, x))


# ---------- TH150_A_02: biến cố của phép thử ghép, biến cố có chữ "hoặc" ----------
def _n_xu_xuc_xac():
    mat = random.choice([r"tails", r"heads"])
    ten, f = random.choice([(r"is divisible by $3$", lambda x: x % 3 == 0), (r"is even", lambda x: x % 2 == 0), (r"is greater than $4$", lambda x: x > 4),
                            (r"is odd", lambda x: x % 2), (r"is less than $3$", lambda x: x < 3), (r"is $6$", lambda x: x == 6)])
    hoac = random.random() < 0.7
    k = len([x for x in range(1, 7) if f(x)])
    de = (r"Toss a coin and roll a die. Let $A$ be the event: ``The coin shows %s %s the number on the die %s''. Find the number of elements $n(A)$ of the event $A$."
          % (mat, r"or" if hoac else r"and", ten))
    if hoac:
        giai = (r"The coin shows %s: there are $6$ outcomes (one for each of the $6$ faces of the die)." % mat
                + XD9 + r"The coin shows the other side and the number on the die %s: there are $%d$ outcomes." % (ten, k)
                + XD9 + r"So $n(A) = 6 + %d = %d$." % (k, 6 + k))
        return de, 6 + k, [(6 + 2 * k, 3), (k, 3), (6, 3), (12 - 6 - k, 3)], giai
    return (de, k, [(2 * k, 3), (6 + k, 3), (k + 1, 3)],
            r"There is $1$ way for the coin to show %s; the number on the die %s in $%d$ ways." % (mat, ten, k) + XD9 + r"So $n(A) = 1\cdot %d = %d$." % (k, k))


def _n_the_mau():
    mau = random.sample([r"blue", r"red", r"yellow", r"white", r"purple"], random.randint(2, 4))
    n = random.randint(5, 10)
    m, ten, f = mau[0], *random.choice([(r"with an even number", lambda x: x % 2 == 0), (r"with an odd number", lambda x: x % 2), (r"with a number divisible by $3$", lambda x: x % 3 == 0)])
    k = len([x for x in range(1, n + 1) if f(x)])
    de = (r"A box has $%d$ cards in the following colors: %s; for each color there are $%d$ cards numbered from $1$ to $%d$. One card is drawn at random. Let $A$ be the event: ``The card is %s or it is a card %s''. Find the number of elements $n(A)$ of the event $A$."
          % (n * len(mau), r", ".join(mau), n, n, m, ten))
    t = n + (len(mau) - 1) * k
    giai = (r"There are $%d$ cards that are %s." % (n, m) + XD9 + r"In each of the other $%d$ colors, there are $%d$ cards %s, so there are $%d\cdot %d = %d$ such cards." % (len(mau) - 1, k, ten, len(mau) - 1, k, (len(mau) - 1) * k)
            + XD9 + r"So $n(A) = %d + %d = %d$." % (n, (len(mau) - 1) * k, t))
    return de, t, [(n + len(mau) * k, 3), (k, 3), (len(mau) * k, 3), (n + k, 3)], giai


def _n_hai_xuc_xac_hoac():
    m = random.randint(1, 6)
    kieu = random.randint(0, 2)
    if kieu == 0:
        ten, f = r"At least one die shows the number $%d$" % m, lambda a, b: m in (a, b)
        sai = [(12, 3), (10, 3), (6, 2)]
    elif kieu == 1:
        s = random.randint(3, 5)
        ten, f = r"The sum of the numbers on the two dice is $%d$ or $%d$" % (s, s + 5), lambda a, b: a + b in (s, s + 5)
        sai = [(s - 1, 3), (7 - s + 1, 3), (2, 3)]
    else:
        ten, f = r"The two dice show equal numbers or numbers whose sum is $%d$" % (2 * m if 2 <= m <= 5 else 6), lambda a, b: a == b or a + b == (2 * m if 2 <= m <= 5 else 6)
        sai = [(6, 3), (6 + len([1 for c in _hai_xuc_xac() if sum(c) == (2 * m if 2 <= m <= 5 else 6)]), 3)]
    cap = [c for c in _hai_xuc_xac() if f(*c)]
    de = r"Two dice are rolled at the same time. Let $A$ be the event: ``%s''. Find the number of elements $n(A)$ of the event $A$." % ten
    return de, len(cap), sai, r"The outcomes favorable to $A$ are: %s." % _liet_ke9(cap) + XD9 + r"Hence $n(A) = %d$." % len(cap)


def _n_hai_dia():
    a, b = random.randint(3, 6), random.randint(3, 6)
    s = random.randint(4, a + b - 1)
    kieu = random.random() < 0.5
    cap = [(x, y) for x in range(1, a + 1) for y in range(1, b + 1) if (x + y == s if kieu else x > y)]
    de = (r"The first disc is divided into $%d$ parts numbered from $1$ to $%d$, and the second disc is divided into $%d$ parts numbered from $1$ to $%d$. The arrow on each disc is spun once. Let $A$ be the event: ``%s''. Find the number of elements $n(A)$ of the event $A$."
          % (a, a, b, b, r"The sum of the two numbers obtained is $%d$" % s if kieu else r"The number on the first disc is greater than the number on the second disc"))
    return (de, len(cap), [(a * b - len(cap), 3), (a * b, 1), ((len(cap) + 1) // 2, 2) if kieu else (a * b // 2, 3)],
            r"Write each outcome as $(x;y)$, where $x$ is the number on the first disc and $y$ is the number on the second disc." + XD9 + r"The outcomes favorable to $A$ are: %s." % _liet_ke9(cap)
            + XD9 + r"Hence $n(A) = %d$." % len(cap))


GHEP9 = [_n_xu_xuc_xac, _n_the_mau, _n_hai_xuc_xac_hoac, _n_hai_dia]


def L10_C9_B26_TH150_MC_A_02(socau, dang=1):
    """Số phần tử của biến cố trong phép thử ghép hai dụng cụ, biến cố có chữ "hoặc"; bốn kiểu bài GHEP9.

    CLAUDE THEM 02/01/2027 - đối chiếu SGK 9.3, 9.17; SBT 9.2, 9.3, co Lan duyet bang dang.
    """
    return _so9(socau, GHEP9, dang)


def L10_C9_B26_TH150_SA_A_02(socau):
    """Trả lời ngắn, cùng bốn kiểu bài GHEP9 với TH150_MC_A_02.

    CLAUDE THEM 02/01/2027 - co Lan duyet bang dang.
    """
    return _so9(socau, GHEP9, 2)


# ---------- TH150_B: tập hợp mô tả biến cố đối ----------
def _phep_thu_so9():
    """(lời dẫn, không gian mẫu, [(phát biểu, tập hợp)])"""
    if random.random() < 0.4:
        n, mo = 6, r"Roll a die and observe the number shown."
        ten = r"The number shown"
    else:
        n = random.randint(8, 12)
        mo, ten = random.choice([(r"A box has $%d$ cards numbered from $1$ to $%d$. Draw one card at random and observe the number on the card." % (n, n), r"The number on the card"),
                                 (r"A disc is divided into $%d$ equal parts numbered from $1$ to $%d$. Spin the arrow once and observe the number of the part where it stops." % (n, n), r"The number obtained")])
    om = list(range(1, n + 1))
    k, c = random.randint(3, n - 1), random.randint(3, 4)
    dk = [(r"is a prime number", _nguyen_to9), (r"is even", lambda x: x % 2 == 0), (r"is divisible by $%d$" % c, lambda x: x % c == 0), (r"is greater than $%d$" % k, lambda x: x > k),
          (r"is not greater than $%d$" % k, lambda x: x <= k), (r"is a divisor of $%d$" % n, lambda x: n % x == 0), (r"is an odd number greater than $1$", lambda x: x % 2 and x > 1)]
    t, f = random.choice(dk)
    return mo, om, r"%s %s" % (ten, t), [x for x in om if f(x)]


def L10_C9_B26_TH150_MC_B_01(socau, dang=1):
    """Tìm tập hợp mô tả biến cố đối của một biến cố.

    CLAUDE THEM 02/01/2027 - đối chiếu SGK Luyện tập 2, 9.1, 9.2, co Lan duyet bang dang.
    """
    da_co, cau = set(), ""
    while len(da_co) < socau:
        mo, om, ten, A = _phep_thu_so9()
        doi = [x for x in om if x not in A]
        de = mo + r" Let $A$ be the event: ``%s''. " % ten + mot_cach9(
            r"Which of the following sets describes the complementary event $\overline{A}$? || The complementary event $\overline{A}$ of $A$ is described by which of the following sets? || The set of outcomes favorable to the event $\overline{A}$ is")
        bot = [x for x in doi if x != doi[-1]] if len(doi) > 1 else om
        them = sorted(doi + [A[0]])
        if de in da_co or len(A) < 2 or len(doi) < 2 or len({tuple(A), tuple(bot), tuple(them), tuple(doi)}) < 4:
            continue
        da_co.add(de)
        nhieu = [loi(3, r"$\overline{A} = %s$" % _tap9(A)), loi(3, r"$\overline{A} = %s$" % _tap9(bot)), loi(3, r"$\overline{A} = %s$" % _tap9(them))]
        giai = (r"The sample space is $\Omega = %s$." % _tap9(om) + XD9 + r"The event $A$ is described by the set $%s$." % _tap9(A)
                + XD9 + r"The complementary event $\overline{A}$ consists of the elements of $\Omega$ that are not in $A$, so $\overline{A} = %s$." % _tap9(doi))
        cau += MC_SA_answer_text(de, r"$\overline{A} = %s$" % _tap9(doi), nhieu, giai, 0, 0, dang)
    return cau


def L10_C9_B26_TH150_SA_B_01(socau):
    """Trả lời ngắn: số phần tử của biến cố đối.

    CLAUDE THEM 02/01/2027 - co Lan duyet bang dang.
    """
    def kieu():
        while True:
            mo, om, ten, A = _phep_thu_so9()
            d = len(om) - len(A)
            if len(A) >= 1 and d >= 1 and d != len(A):
                break
        de = mo + r" Let $A$ be the event: ``%s''. How many favorable outcomes does the complementary event $\overline{A}$ have?" % ten
        giai = (r"The sample space has $%d$ elements. The event $A$ is described by the set $%s$, which has $%d$ elements." % (len(om), _tap9(A), len(A))
                + XD9 + r"So the number of outcomes favorable to $\overline{A}$ is $%d - %d = %d$." % (len(om), len(A), d))
        return de, d, [(len(A), 3), (len(om), 1)], giai
    return _so9(socau, [kieu], 2)


# ---------- NB147_A_02: cặp biến cố đối khi phép thử có từ ba khả năng ----------
DOI9 = [
    (r"Two football teams $X$ and $Y$ play a match; the match can end in a draw.",
     [(r"Team $X$ wins", r"Team $X$ does not win"), (r"The match ends in a draw", r"One of the teams wins"), (r"Team $Y$ loses", r"Team $Y$ does not lose")],
     [(r"Team $X$ wins", r"Team $Y$ wins"), (r"Team $X$ wins", r"The match ends in a draw"), (r"Team $Y$ wins", r"Team $Y$ loses"), (r"Team $X$ loses", r"The match ends in a draw")]),
    (r"A box has blue, red and yellow marbles, with at least one marble of each color. One marble is taken at random.",
     [(r"A blue marble is taken", r"A red or yellow marble is taken"), (r"A red marble is taken", r"The marble taken is not red"), (r"A yellow marble is taken", r"A blue or red marble is taken")],
     [(r"A blue marble is taken", r"A red marble is taken"), (r"A red marble is taken", r"A yellow marble is taken"), (r"A blue marble is taken", r"A yellow marble is taken"), (r"A blue or red marble is taken", r"A red or yellow marble is taken")]),
    (r"Roll a die and observe the number shown.",
     [(r"The number is greater than $4$", r"The number is not greater than $4$"), (r"The number is even", r"The number is odd"), (r"The number is less than $3$", r"The number is greater than $2$")],
     [(r"The number is greater than $4$", r"The number is less than $4$"), (r"The number is prime", r"The number is an even number greater than $2$"), (r"The number is prime", r"The number is odd"),
      (r"The number is $1$", r"The number is $6$")]),
    (r"Choose two students at random from a group of $5$ boys and $4$ girls.",
     [(r"Both chosen students are boys", r"At least one girl is chosen"), (r"The two chosen students have the same gender", r"The two chosen students have different genders"), (r"Both chosen students are girls", r"At least one boy is chosen")],
     [(r"Both chosen students are boys", r"Both chosen students are girls"), (r"Both chosen students are boys", r"Exactly one girl is chosen"),
      (r"Both chosen students are girls", r"Exactly one girl is chosen"), (r"At least one boy is chosen", r"At least one girl is chosen")]),
    (r"Toss a coin twice in a row and observe the sides shown.",
     [(r"Both tosses show heads", r"Tails appears at least once"), (r"Both tosses show the same side", r"The two tosses show different sides"), (r"Both tosses show tails", r"Heads appears at least once")],
     [(r"Both tosses show heads", r"Both tosses show tails"), (r"Both tosses show heads", r"Exactly one toss shows heads"),
      (r"Heads appears at least once", r"Tails appears at least once"), (r"The first toss shows heads", r"The second toss shows tails")]),
]


def L10_C9_B26_NB147_MC_A_02(socau, dang=1):
    """Nhận ra cặp biến cố đối của nhau; các cặp sai là cặp không cùng xảy ra nhưng chưa phải biến cố đối, hoặc có thể cùng xảy ra.

    CLAUDE THEM 02/01/2027 - đối chiếu SGK 9.4, 9.13, co Lan duyet bang dang.
    """
    xoay, da_co, cau = _xoay9(len(DOI9)), set(), ""
    while len(da_co) < socau:
        mo, dung, sai = DOI9[next(xoay)]
        d, ss = random.choice(dung), random.sample(sai, 3)
        if (mo, d, tuple(ss)) in da_co:
            continue
        da_co.add((mo, d, tuple(ss)))
        viet = lambda c: r"``%s'' and ``%s''" % c
        de = mo + " " + mot_cach9(r"Which of the following pairs of events are complementary to each other? || Among the following pairs of events, which pair consists of two complementary events? || Which two of the following events are complementary events?")
        giai = (r"Two events are complementary when they cannot both occur and exactly one of them always occurs."
                + XD9 + r"For the two events ``%s'' and ``%s'', each outcome of the experiment is favorable to exactly one of them, so they are complementary." % d
                + XD9 + r"In each of the other pairs, some outcome is favorable to neither event, or some outcome is favorable to both events.")
        cau += MC_SA_answer_text(de, viet(d), [loi(1, viet(x)) for x in ss], giai, 0, 0, dang)
    return cau


# ---------- TH151_B: lấy từ hai, ba hộp khác nhau ----------
def _b_hai_hop_the():
    a, b = random.randint(4, 8), random.randint(4, 8)
    kieu = random.randint(0, 3)
    s = random.randint(5, a + b - 2)
    ten, f = [(r"the sum of the numbers on the two cards is $%d$" % s, lambda x, y: x + y == s), (r"the product of the numbers on the two cards is odd", lambda x, y: x * y % 2),
              (r"the two cards drawn have equal numbers", lambda x, y: x == y), (r"the number on the card from box $I$ is greater than the number on the card from box $II$", lambda x, y: x > y)][kieu]
    cap = [(x, y) for x in range(1, a + 1) for y in range(1, b + 1) if f(x, y)]
    t, om = len(cap), a * b
    de = (r"Box $I$ has $%d$ cards numbered from $1$ to $%d$, and box $II$ has $%d$ cards numbered from $1$ to $%d$. One card is drawn at random from each box. Find the probability that %s." % (a, a, b, b, ten))
    giai = (r"There are $%d$ ways to draw from box $I$ and $%d$ ways to draw from box $II$, so $n(\Omega) = %d\cdot %d = %d$." % (a, b, a, b, om)
            + XD9 + r"Write each outcome as $(x;y)$, where $x$ is the number from box $I$ and $y$ is the number from box $II$. The favorable outcomes are: %s; there are $%d$ of them." % (_liet_ke9(cap), t))
    return de, t, om, [(_Ps9(t, a + b) if t < a + b else _Ps9(1, 2), 2), (1 - _Ps9(t, om), 6), (_Ps9(t, math.comb(a + b, 2)), 2), (_Ps9(1, a + b - 1), 3) if kieu == 0 else _Ps9(1, 2)], giai


def _b_hai_hop_bi():
    a, b, c, d = [random.randint(2, 7) for _ in range(4)]
    cung = random.random() < 0.5
    om = (a + b) * (c + d)
    t = a * c + b * d if cung else a * d + b * c
    x, y = (a * c, b * d) if cung else (a * d, b * c)
    mau = random.choice([(r"The first box has $%d$ blue marbles and $%d$ red marbles, and the second box has $%d$ blue marbles and $%d$ red marbles. One marble is taken at random from each box.", r"the two marbles taken", r"color", r"blue marbles", r"red marbles"),
                         (r"Group 1 has $%d$ boys and $%d$ girls, and group 2 has $%d$ boys and $%d$ girls. One student is chosen at random from each group for classroom duty.", r"the two chosen students", r"gender", r"boys", r"girls"),
                         (r"The first basket has $%d$ apples and $%d$ oranges, and the second basket has $%d$ apples and $%d$ oranges. One fruit is taken at random from each basket.", r"the two fruits taken", r"kind", r"apples", r"oranges")])
    de = mau[0] % (a, b, c, d) + r" Find the probability that %s %s %s." % (mau[1], r"have the same" if cung else r"differ in", mau[2])
    giai = (r"$n(\Omega) = (%d + %d)\cdot (%d + %d) = %d$." % (a, b, c, d, om)
            + XD9 + (r"Both are %s: $%d\cdot %d = %d$ outcomes; both are %s: $%d\cdot %d = %d$ outcomes." % (mau[3], a, c, x, mau[4], b, d, y) if cung else
                     r"One of the %s and then one of the %s: $%d\cdot %d = %d$ outcomes; one of the %s and then one of the %s: $%d\cdot %d = %d$ outcomes." % (mau[3], mau[4], a, d, x, mau[4], mau[3], b, c, y))
            + XD9 + r"The number of favorable outcomes is $%d + %d = %d$." % (x, y, t))
    return de, t, om, [(1 - _Ps9(t, om), 6), (_Ps9(x, om), 1), (_Ps9(y, om), 1), (_Ps9(t, math.comb(a + b + c + d, 2)), 2)], giai


def _b_ba_hop():
    n = random.randint(3, 5)
    kieu = random.randint(0, 2)
    bo = list(itertools.product(range(1, n + 1), repeat=3))
    if kieu == 0:
        s = random.randint(4, 7)
        ten, ds = r"the sum of the numbers on the three cards is $%d$" % s, [x for x in bo if sum(x) == s]
        ly = r"The favorable outcomes are: %s." % "; ".join("$(%d;%d;%d)$" % x for x in ds)
    elif kieu == 1:
        ten, ds = r"the three cards drawn have the same number", [x for x in bo if len(set(x)) == 1]
        ly = r"The favorable outcomes are: %s." % "; ".join("$(%d;%d;%d)$" % x for x in ds)
    else:
        ten, ds = r"the three cards drawn have three different numbers", [x for x in bo if len(set(x)) == 3]
        ly = r"There are $%d$ ways for the first box, then $%d$ ways for the second box and $%d$ ways for the third box, which gives $%d\cdot %d\cdot %d = %d$ favorable outcomes." % (n, n - 1, n - 2, n, n - 1, n - 2, len(ds))
    om, t = n ** 3, len(ds)
    de = r"There are three boxes, each with $%d$ cards numbered from $1$ to $%d$. One card is drawn at random from each box. Find the probability that %s." % (n, n, ten)
    return de, t, om, [(_Ps9(t, 3 * n) if t < 3 * n else _Ps9(1, 2), 2), (1 - _Ps9(t, om), 6), (_Ps9(1, n), 2) if kieu else (_Ps9(1, 3 * n - 2), 3), _Ps9(1, om)], \
        r"There are $%d$ ways to draw from each box, so $n(\Omega) = %d^{3} = %d$." % (n, n, om) + XD9 + ly + (r" There are $%d$ outcomes." % t if kieu < 2 else "")


HOP9 = [_b_hai_hop_the, _b_hai_hop_bi, _b_ba_hop]


def L10_C9_B27_TH151_MC_B_01(socau, dang=1):
    """Xác suất khi lấy ngẫu nhiên từ mỗi hộp (tổ, giỏ) một phần tử; ba kiểu bài HOP9.

    CLAUDE THEM 02/01/2027 - đối chiếu SGK Ví dụ 5 Bài 27, 9.18; SBT 9.5, 9.6, 9.10, co Lan duyet bang dang.
    """
    return _xs9(socau, HOP9, dang)


def L10_C9_B27_TH151_SA_B_01(socau):
    """Trả lời ngắn, cùng ba kiểu bài HOP9 với TH151_MC_B.

    CLAUDE THEM 02/01/2027 - co Lan duyet bang dang.
    """
    return _xs9(socau, HOP9, 2)


# ---------- TH151_A_02: đồng xu và xúc xắc, hai xúc xắc ----------
def _a_xu_xuc_xac():
    mat = random.choice([r"tails", r"heads"])
    ten, f = random.choice([(r"is even", lambda x: x % 2 == 0), (r"is divisible by $3$", lambda x: x % 3 == 0), (r"is greater than $2$", lambda x: x > 2), (r"is a prime number", _nguyen_to9), (r"is less than $5$", lambda x: x < 5)])
    k = len([x for x in range(1, 7) if f(x)])
    hoac = random.random() < 0.5
    t = 6 + k if hoac else k
    de = (r"Toss a fair coin and roll a fair die. Find the probability that the coin shows %s %s the number on the die %s." % (mat, r"or" if hoac else r"and", ten))
    giai = (r"The coin has $2$ outcomes and the die has $6$ outcomes, so $n(\Omega) = 2\cdot 6 = 12$." + XD9
            + (r"The coin shows %s: there are $6$ outcomes. The coin shows the other side and the number on the die %s: there are $%d$ outcomes. In all, there are $6 + %d = %d$ favorable outcomes." % (mat, ten, k, k, t) if hoac else
               r"The coin shows %s and the number on the die %s: there are $1\cdot %d = %d$ favorable outcomes." % (mat, ten, k, k)))
    return de, t, 12, [(_Ps9(t, 8) if t < 8 else _Ps9(6 + 2 * k, 12) if 6 + 2 * k < 12 else _Ps9(k, 12), 2 if t < 8 else 1), (1 - _Ps9(t, 12), 6), (_Ps9(k, 6), 1)], giai


def _a_hai_xuc_xac():
    k = random.randint(3, 6)
    m = random.choice([4, 6, 12])
    ten, f = random.choice([
        (r"the product of the numbers on the two dice is $%d$" % m, lambda a, b: a * b == m),
        (r"the product of the numbers on the two dice is odd", lambda a, b: a * b % 2),
        (r"the numbers on both dice are less than $%d$" % k, lambda a, b: a < k and b < k),
        (r"the sum of the numbers on the two dice is a prime number", lambda a, b: _nguyen_to9(a + b)),
        (r"the sum of the numbers on the two dice is divisible by $%d$" % min(k, 5), lambda a, b: (a + b) % min(k, 5) == 0),
        (r"the number on one die is twice the number on the other die", lambda a, b: a == 2 * b or b == 2 * a)])
    cap = [c for c in _hai_xuc_xac() if f(*c)]
    t = len(cap)
    nua = len([c for c in cap if c[0] <= c[1]])
    return (r"Two fair dice are rolled at the same time. Find the probability that %s." % ten, t, 36,
            [(_Ps9(nua, 36), 4), (_Ps9(nua, 21), 4), (1 - _Ps9(t, 36), 6), (_Ps9(t, 12), 2) if t < 12 else _Ps9(t - 1, 36)],
            LY_36 + XD9 + r"The favorable outcomes are: %s; there are $%d$ of them." % (_liet_ke9(cap), t))


XUC_XAC9 = [_a_xu_xuc_xac, _a_hai_xuc_xac, _a_hai_xuc_xac]


def L10_C9_B27_TH151_MC_A_02(socau, dang=1):
    """Xác suất khi tung đồng xu và gieo xúc xắc; gieo hai xúc xắc với điều kiện về tích, tổng, từng con.

    CLAUDE THEM 02/01/2027 - đối chiếu SGK 9.5, 9.9, 9.15; SBT 9.4, co Lan duyet bang dang.
    """
    return _xs9(socau, XUC_XAC9, dang)


def L10_C9_B27_TH151_SA_A_02(socau):
    """Trả lời ngắn, cùng các kiểu bài với TH151_MC_A_02.

    CLAUDE THEM 02/01/2027 - co Lan duyet bang dang.
    """
    return _xs9(socau, XUC_XAC9, 2)


# ---------- TH154_A_02: sơ đồ hình cây, tình huống đời sống ----------
CON9 = [  # (đúng một, đúng j, ít nhất một, nhánh gồm toàn giới còn lại, con đầu lòng)
    (r"the family has exactly one boy", r"the family has exactly $%d$ boys", r"the family has at least one boy",
     r"There is only $1$ branch with all girls (no boys), so there are $%d - 1 = %d$ favorable outcomes.", r"the first child of the family is a boy"),
    (r"the family has exactly one girl", r"the family has exactly $%d$ girls", r"the family has at least one girl",
     r"There is only $1$ branch with all boys (no girls), so there are $%d - 1 = %d$ favorable outcomes.", r"the first child of the family is a girl"),
]


def _c_con_trai_gai():
    n = random.choice([3, 4])
    mot, dung, it, toan, dau = random.choice(CON9)
    kieu = random.randint(0, 2)
    j = random.randint(1, n - 1)
    if kieu == 0:
        t, hoi, ly = math.comb(n, j), mot if j == 1 else dung % j, r"The number of suitable branches is $C_{%d}^{%d} = %d$." % (n, j, math.comb(n, j))
    elif kieu == 1:
        t, hoi, ly = 2 ** n - 1, it, toan % (2 ** n, 2 ** n - 1)
    else:
        t, hoi, ly = 2 ** (n - 1), dau, r"At the first level only $1$ branch is chosen, and each later level has $2$ branches, so there are $2^{%d} = %d$ favorable outcomes." % (n - 1, 2 ** (n - 1))
    de = (r"A family has $%d$ children. Suppose that for each birth, a boy and a girl are equally likely. Find the probability that %s." % (n, hoi))
    return de, t, 2 ** n, [(_Ps9(j, n), 1) if kieu == 0 else _Ps9(1, n), (_Ps9(1, 2 ** n), 4), (_Ps9(t, 2 * n), 1) if t < 2 * n else _Ps9(1, 2), (1 - _Ps9(t, 2 ** n), 8)], \
        r"The tree diagram has $%d$ levels, and each branch splits into $2$ branches (boy, girl), so $n(\Omega) = 2^{%d} = %d$." % (n, n, 2 ** n) + XD9 + ly


def _c_troi_mua():
    n = random.choice([3, 4])
    j = random.randint(1, n - 1)
    kieu = random.randint(0, 2)
    if kieu == 0:
        t, hoi, ly = math.comb(n, j), r"there is exactly one rainy day" if j == 1 else r"there are exactly $%d$ rainy days" % j, r"The number of branches with exactly $%d$ rainy days is $C_{%d}^{%d} = %d$." % (j, n, j, math.comb(n, j))
    elif kieu == 1:
        t, hoi, ly = 2 ** n - 1, r"there is at least one day without rain", r"There is only $1$ branch in which every day is rainy, so there are $%d - 1 = %d$ favorable outcomes." % (2 ** n, 2 ** n - 1)
    else:
        t, hoi, ly = n + 1, r"there is at most one rainy day", r"There is $1$ branch with no rainy day and $%d$ branches with exactly one rainy day, so there are $1 + %d = %d$ favorable outcomes." % (n, n, n + 1)
    de = (r"A group of tourists goes on a trip for $%d$ days. Suppose that on each day, rain and no rain are equally likely. Find the probability that during these $%d$ days %s." % (n, n, hoi))
    return de, t, 2 ** n, [(_Ps9(j, n), 1) if kieu == 0 else _Ps9(1, n), (_Ps9(1, 2 ** n), 4), (_Ps9(n, 2 ** n), 4) if kieu == 2 else _Ps9(1, 2), (1 - _Ps9(t, 2 ** n), 8)], \
        r"The tree diagram has $%d$ levels, and each branch splits into $2$ branches (rain, no rain), so $n(\Omega) = 2^{%d} = %d$." % (n, n, 2 ** n) + XD9 + ly


CHON9 = [(r"There are $%d$ restaurants near the school. Each of the three students Ha, Nam and Vy chooses a restaurant at random for lunch.", r"restaurant", r"go to"),
         (r"A cinema has $%d$ screening rooms showing $%d$ different movies at the same time. Each of the three students Ha, Nam and Vy chooses a screening room at random.", r"screening room", r"choose"),
         (r"The school has $%d$ clubs. Each of the three students Ha, Nam and Vy chooses a club at random to join.", r"club", r"choose")]


def _c_chon_quan():
    mau, dv, dt = random.choice(CHON9)
    n = random.randint(2, 5)
    kieu = random.randint(0, 2) if n > 2 else random.choice([0, 2])
    om = n ** 3
    if kieu == 0:
        t, hoi, ly = n, r"all three students %s the same %s" % (dt, dv), r"There are $%d$ choices for the common %s, so there are $%d$ favorable outcomes." % (n, dv, n)
    elif kieu == 1:
        t, hoi = n * (n - 1) * (n - 2), r"the three students each %s a different %s" % (dt, dv)
        ly = r"Ha has $%d$ choices, then Nam has $%d$ choices and Vy has $%d$ choices, so there are $%d\cdot %d\cdot %d = %d$ favorable outcomes." % (n, n - 1, n - 2, n, n - 1, n - 2, t)
    else:
        t, hoi = n * (n - 1) ** 2, r"neither Nam nor Vy will %s the same %s as Ha" % (dt, dv)
        ly = r"Ha has $%d$ choices, and each of Nam and Vy has $%d$ choices different from that of Ha, so there are $%d\cdot %d\cdot %d = %d$ favorable outcomes." % (n, n - 1, n, n - 1, n - 1, t)
    de = mau % ((n,) * mau.count("%d")) + r" Find the probability that %s." % hoi
    return de, t, om, [(_Ps9(1, n), 1) if kieu != 0 else (_Ps9(1, om), 4), (_Ps9(t, 3 * n), 1) if t < 3 * n else _Ps9(1, 2), (1 - _Ps9(t, om), 8), _Ps9(1, 3)], \
        r"The tree diagram has $3$ levels for the three students, and each branch splits into $%d$ branches, so $n(\Omega) = %d^{3} = %d$." % (n, n, om) + XD9 + ly


DOI_SONG9 = [_c_con_trai_gai, _c_troi_mua, _c_chon_quan]


def L10_C9_B27_TH154_MC_A_02(socau, dang=1):
    """Sơ đồ hình cây trong tình huống đời sống: các con trong gia đình, thời tiết, chọn quán; ba kiểu bài DOI_SONG9.

    CLAUDE THEM 02/01/2027 - đối chiếu SGK Luyện tập 3, 9.6, 9.10, 9.20; SBT 9.11, 9.12, co Lan duyet bang dang.
    """
    return _xs9(socau, DOI_SONG9, dang)


def L10_C9_B27_TH154_SA_A_02(socau):
    """Trả lời ngắn, cùng ba kiểu bài DOI_SONG9 với TH154_MC_A_02.

    CLAUDE THEM 02/01/2027 - co Lan duyet bang dang.
    """
    return _xs9(socau, DOI_SONG9, 2)


# ---------- TH154_B: sơ đồ hình cây, mỗi bước một dụng cụ khác nhau ----------
def _d_xu_dia_the():
    """Tung đồng xu, quay đĩa chữ cái, rút thẻ số."""
    m, n = random.randint(3, 4), random.randint(3, 6)
    chu = ["A", "B", "C", "D"][:m]
    mat, c = random.choice([r"tails", r"heads"]), random.choice(chu)
    le = random.random() < 0.5
    k = (n + 1) // 2 if le else n // 2
    so = r"an odd number" if le else r"an even number"
    om = 2 * m * n
    kieu = random.randint(0, 2)
    if kieu == 0:
        t, hoi, ly = k, r"the coin shows %s, the arrow stops at the letter $%s$ and the card drawn has %s" % (mat, c, so), r"There are $1\cdot 1\cdot %d = %d$ suitable branches." % (k, k)
    elif kieu == 1:
        t, hoi, ly = (m - 1) * k, r"the coin shows %s, the arrow does not stop at the letter $%s$ and the card drawn has %s" % (mat, c, so), r"There are $1\cdot %d\cdot %d = %d$ suitable branches." % (m - 1, k, (m - 1) * k)
    else:
        t, hoi, ly = 2 * k, r"the arrow stops at the letter $%s$ and the card drawn has %s" % (c, so), r"There are $2\cdot 1\cdot %d = %d$ suitable branches." % (k, 2 * k)
    de = (r"Mai tosses a fair coin, then spins the arrow on a disc divided into $%d$ equal parts with the letters %s, and then draws one card at random from $%d$ cards numbered from $1$ to $%d$. Find the probability that %s."
          % (m, ", ".join("$%s$" % x for x in chu), n, n, hoi))
    giai = r"The tree diagram has three levels, in which each branch splits into $2$; $%d$; $%d$ branches, respectively, so $n(\Omega) = 2\cdot %d\cdot %d = %d$." % (m, n, m, n, om) + XD9 + ly
    return de, t, om, [(_Ps9(t, 2 + m + n), 1), (_Ps9(1, om), 4), (1 - _Ps9(t, om), 8), (_Ps9(k, n), 1)], giai


def _d_hai_dia_mau():
    """Hai đĩa màu có số phần khác nhau, hỏi cùng màu."""
    mau = [r"red", r"blue", r"yellow", r"white"]
    a, b = random.sample([2, 3, 4], 2)
    A, B = random.sample(mau, a), random.sample(mau, b)
    chung = [x for x in A if x in B]
    om, t = a * b, len(chung)
    khac = random.random() < 0.4
    if not 0 < t < om:
        return "", 1, 1, [], ""
    if khac:
        t = om - t
    de = (r"The first disc is divided into $%d$ equal parts painted %s; the second disc is divided into $%d$ equal parts painted %s. The arrow on each disc is spun once. Find the probability that the two arrows stop at parts that %s color."
          % (a, ", ".join(A), b, ", ".join(B), r"differ in" if khac else r"have the same"))
    giai = (r"The tree diagram has two levels with $%d$ branches and $%d$ branches, respectively, so $n(\Omega) = %d\cdot %d = %d$." % (a, b, a, b, om)
            + XD9 + r"The colors on both discs are: %s, which correspond to $%d$ branches with the same color." % (", ".join(chung), len(chung))
            + (XD9 + r"The number of branches with different colors is $%d - %d = %d$." % (om, len(chung), t) if khac else ""))
    return de, t, om, [(_Ps9(t, a + b) if t < a + b else _Ps9(1, 2), 1), (1 - _Ps9(t, om), 8), (_Ps9(1, max(a, b)), 1), _Ps9(1, om)], giai


def _d_ba_hop_bi():
    """Ba hộp, mỗi hộp vài viên bi khác màu, mỗi hộp lấy một viên."""
    hop = [[r"blue", r"red"], [r"blue", r"red", r"yellow"], [r"blue", r"red", r"yellow", r"white"]]
    random.shuffle(hop)
    bo = list(itertools.product(*hop))
    kieu = random.randint(0, 2)
    m = random.choice([r"blue", r"red"])
    if kieu == 0:
        ten, f = r"the three marbles taken have the same color", lambda x: len(set(x)) == 1
    elif kieu == 1:
        ten, f = r"exactly one %s marble is taken" % m, lambda x: x.count(m) == 1
    else:
        ten, f = r"no %s marble is taken" % m, lambda x: m not in x
    t = len([x for x in bo if f(x)])
    de = (r"There are three boxes: " + "; ".join(r"box %s has $%d$ marbles colored %s" % (i, len(h), ", ".join(h)) for i, h in zip(("$I$", "$II$", "$III$"), hop))
          + r" (one marble of each color). One marble is taken at random from each box. Find the probability that %s." % ten)
    p = [len(h) for h in hop]
    if kieu == 0:
        ly = r"Only blue and red appear in all three boxes, so there are $2$ branches with three marbles of the same color."
    elif kieu == 1:
        x = [(p[1] - 1) * (p[2] - 1), (p[0] - 1) * (p[2] - 1), (p[0] - 1) * (p[1] - 1)]
        ly = r"If the %s marble comes from box $I$, box $II$, box $III$, there are $%d$; $%d$; $%d$ branches, respectively, so there are $%d + %d + %d = %d$ suitable branches." % (m, *x, *x, t)
    else:
        ly = r"The numbers of ways to take a marble that is not %s from the three boxes are $%d$; $%d$; $%d$, respectively, so there are $%d\cdot %d\cdot %d = %d$ suitable branches." % (m, *[q - 1 for q in p], *[q - 1 for q in p], t)
    return de, t, 24, [(_Ps9(t, 9) if t < 9 else _Ps9(1, 3), 1), (1 - _Ps9(t, 24), 8), (_Ps9(1, 24), 4), _Ps9(1, 3)], \
        r"The tree diagram has three levels, so $n(\Omega) = %d\cdot %d\cdot %d = 24$." % tuple(p) + XD9 + ly


NHIEU_BUOC9 = [_d_xu_dia_the, _d_hai_dia_mau, _d_ba_hop_bi]


def L10_C9_B27_TH154_MC_B_01(socau, dang=1):
    """Sơ đồ hình cây, mỗi bước dùng một dụng cụ (hộp, đĩa, đồng xu) khác nhau; ba kiểu bài NHIEU_BUOC9.

    CLAUDE THEM 02/01/2027 - đối chiếu SGK Ví dụ 2, Luyện tập 4 Bài 27; SBT 9.9, co Lan duyet bang dang.
    """
    return _xs9(socau, NHIEU_BUOC9, dang)


def L10_C9_B27_TH154_SA_B_01(socau):
    """Trả lời ngắn, cùng ba kiểu bài NHIEU_BUOC9 với TH154_MC_B.

    CLAUDE THEM 02/01/2027 - co Lan duyet bang dang.
    """
    return _xs9(socau, NHIEU_BUOC9, 2)


# ---------- VD155_C: chọn từ ba loại với số lượng cho trước, ít nhất k ----------
BA_LOAI9 = [
    (r"A box has $%d$ red marbles, $%d$ blue marbles and $%d$ yellow marbles, all different from each other. Take $%d$ marbles at random at the same time.", r"red marbles",
     r" Find the probability of taking $%d$ red, $%d$ blue and $%d$ yellow marbles.", r" Find the probability that at least $2$ red marbles are taken."),
    (r"A volunteer team has $%d$ students of grade 10, $%d$ students of grade 11 and $%d$ students of grade 12. Choose $%d$ students at random.", r"students of grade 10",
     r" Find the probability of choosing $%d$ of the grade 10 students, $%d$ of the grade 11 students and $%d$ of the grade 12 students.", r" Find the probability that at least $2$ students of grade 10 are chosen."),
    (r"A fruit basket has $%d$ apples, $%d$ oranges and $%d$ pears. Take $%d$ fruits at random at the same time.", r"apples",
     r" Find the probability of taking $%d$ of the apples, $%d$ of the oranges and $%d$ of the pears.", r" Find the probability that at least $2$ apples are taken."),
]


def _v_ba_loai(mau):
    C = math.comb
    a, b, c = [random.randint(3, 7) for _ in range(3)]
    i, j, k = random.choice([(2, 1, 1), (1, 2, 1), (1, 1, 2), (1, 2, 2), (2, 2, 1), (2, 1, 2)])
    r, n = i + j + k, a + b + c
    om, x, y, z = C(n, r), C(a, i), C(b, j), C(c, k)
    t = x * y * z
    de = mau[0] % (a, b, c, r) + mau[2] % (i, j, k)
    giai = (r"The sample space has $n(\Omega) = C_{%d}^{%d} = %d$ elements." % (n, r, om)
            + XD9 + r"The number of favorable outcomes is $C_{%d}^{%d}\cdot C_{%d}^{%d}\cdot C_{%d}^{%d} = %d\cdot %d\cdot %d = %d$." % (a, i, b, j, c, k, x, y, z, t))
    return de, t, om, [(_Ps9(x + y + z, om), 4), (1 - _Ps9(t, om), 1), (_Ps9(a * b * c, om), 4) if a * b * c < om else _Ps9(1, 3), (_Ps9(r, n), 2)], giai


def _v_it_nhat_k(mau):
    C = math.comb
    a, b, c = [random.randint(3, 6) for _ in range(3)]
    r, n = 4, a + b + c
    con = n - a
    om = C(n, r)
    so = [(j, C(a, j) * C(con, r - j)) for j in range(2, r + 1) if j <= a]
    t = sum(v for _, v in so)
    de = mau[0] % (a, b, c, r) + mau[3]
    giai = (r"The sample space has $n(\Omega) = C_{%d}^{%d} = %d$ elements. There are $%d$ %s and $%d$ elements of the other two kinds." % (n, r, om, a, mau[1], con)
            + "".join(XD9 + r"$\bullet$ Exactly $%d$ %s: $C_{%d}^{%d}\cdot C_{%d}^{%d} = %d$ outcomes." % (j, mau[1], a, j, con, r - j, v) for j, v in so)
            + XD9 + r"The number of favorable outcomes is $%s = %d$." % (" + ".join("%d" % v for _, v in so), t))
    return de, t, om, [(_Ps9(so[0][1], om), 4), (1 - _Ps9(t, om), 1), (_Ps9(2, r), 2), (_Ps9(a, n), 2)], giai


def _kieu_ba_loai9():
    return [lambda m=m: _v_ba_loai(m) for m in BA_LOAI9] + [lambda m=m: _v_it_nhat_k(m) for m in BA_LOAI9]


def L10_C9_B27_VD155_MC_C_01(socau, dang=1):
    """Chọn ngẫu nhiên từ ba loại: có số lượng mỗi loại cho trước, hoặc có ít nhất hai phần tử của một loại.

    CLAUDE THEM 02/01/2027 - đối chiếu SGK Luyện tập 1 Bài 27, 9.8; SBT 9.23, 9.28, co Lan duyet bang dang.
    """
    return _xs9(socau, _kieu_ba_loai9(), dang)


def L10_C9_B27_VD155_SA_C_01(socau):
    """Trả lời ngắn, cùng các kiểu bài với VD155_MC_C.

    CLAUDE THEM 02/01/2027 - co Lan duyet bang dang.
    """
    return _xs9(socau, _kieu_ba_loai9(), 2)


# ---------- VD155_D: ước tính số lần xuất hiện n.P(A) ----------
def _u_xuc_xac():
    ten, k = random.choice([(r"a number divisible by $3$", 2), (r"the number $6$", 1), (r"an even number", 3), (r"a number greater than $2$", 4), (r"a number less than $3$", 2)])
    n = random.randint(10, 100) * 6
    kq = n * k // 6
    de = r"A fair die is rolled $%d$ times. Estimate the number of times that the die shows %s." % (n, ten)
    giai = (r"In each roll, the probability that the die shows %s is $%s$." % (ten, _tex9(_Ps9(k, 6))) + XD9 + r"In $%d$ rolls, this happens about $%d\cdot %s = %d$ times." % (n, n, _tex9(_Ps9(k, 6)), kq))
    return de, kq, [(n - kq, 1), (n // 6, 2) if k != 1 else (n // 2, 2), n // k if k > 1 else n // 3], giai


def _u_hai_xuc_xac():
    s = random.randint(4, 10)
    k = 6 - abs(s - 7)
    n = random.randint(3, 30) * 36
    kq = n * k // 36
    de = r"Two fair dice are rolled at the same time, and this is repeated $%d$ times. Estimate the number of times that the sum of the numbers on the two dice is $%d$." % (n, s)
    giai = (r"The probability that the sum is $%d$ in each roll is $%s$." % (s, r"\dfrac{%d}{36}" % k) + XD9 + r"In $%d$ rolls, this happens about $%d\cdot \dfrac{%d}{36} = %d$ times." % (n, n, k, kq))
    return de, kq, [(n - kq, 1), (n // 6, 2), (n // 36, 4), (n // 12, 2)], giai


def _u_hop_bi():
    a, b = random.randint(2, 8), random.randint(2, 8)
    n = random.randint(5, 40) * (a + b)
    kq = n * a // (a + b)
    de = (r"A box has $%d$ red marbles and $%d$ blue marbles. In each turn, Nam takes one marble at random, records its color and returns it to the box. Nam takes $%d$ turns. Estimate the number of turns in which a red marble is taken." % (a, b, n))
    giai = (r"In each turn, the probability of taking a red marble is $\dfrac{%d}{%d}$." % (a, a + b) + XD9 + r"In $%d$ turns, a red marble is taken about $%d\cdot \dfrac{%d}{%d} = %d$ times." % (n, n, a, a + b, kq))
    return de, kq, [(n - kq, 1), (n // 2, 2), n // (a + b)], giai


def _u_gian_hang():
    m, k = random.choice([(8, 1), (10, 1), (10, 2), (12, 3), (20, 3), (5, 1)])
    n = random.randint(4, 30) * m
    kq = n * k // m
    de = (r"At a fair stall, each player spins the arrow once on a disc divided into $%d$ equal parts, $%d$ of which are winning parts. There are $%d$ turns during the day. Estimate the number of winning turns." % (m, k, n))
    giai = (r"The probability of winning in each turn is $\dfrac{%d}{%d}$." % (k, m) + XD9 + r"In $%d$ turns, the number of winning turns is about $%d\cdot \dfrac{%d}{%d} = %d$." % (n, n, k, m, kq))
    return de, kq, [(n - kq, 1), (n // 2, 2), (n // m, 4)], giai


UOC9 = [_u_xuc_xac, _u_hai_xuc_xac, _u_hop_bi, _u_gian_hang]


def L10_C9_B27_VD155_MC_D_01(socau, dang=1):
    """Ước tính số lần xuất hiện của một biến cố khi lặp lại phép thử nhiều lần; bốn kiểu bài UOC9.

    CLAUDE THEM 02/01/2027 - đối chiếu SGK Vận dụng Bài 27, co Lan duyet bang dang.
    """
    return _so9(socau, UOC9, dang)


def L10_C9_B27_VD155_SA_D_01(socau):
    """Trả lời ngắn, cùng bốn kiểu bài UOC9 với VD155_MC_D.

    CLAUDE THEM 02/01/2027 - co Lan duyet bang dang.
    """
    return _so9(socau, UOC9, 2)


# ---------- VD155_E: biết xác suất, tìm số phần tử ----------
def _e_mot_vien():
    while True:
        a, x = random.randint(3, 12), random.randint(3, 15)
        p = _Ps9(a, a + x)
        if p.denominator <= 9 and a != x:
            break
    mau = random.choice([r"A box has $%d$ red marbles and some blue marbles. When one marble is taken at random, the probability that it is red is $%s$. How many blue marbles are in the box?",
                         r"A shelf has $%d$ storybooks and some science books. When one book is taken at random, the probability that it is a storybook is $%s$. How many science books are on the shelf?"])
    giai = (r"Let $x$ be the required number. We have $\dfrac{%d}{%d + x} = %s$." % (a, a, _tex9(p)) + XD9 + r"Hence $%d + x = %d : %s = %d$, so $x = %d$." % (a, a, _tex9(p), a + x, x))
    return mau % (a, _tex9(p)), x, [(a + x, 4), x + 1, x - 1], giai


def _e_hai_phan_tu():
    while True:
        a, b = random.randint(3, 7), random.randint(3, 7)
        p = _Ps9(a * (a - 1), (a + b) * (a + b - 1))
        n = a + b
        if p.denominator <= 60:
            break
    mau = random.choice([r"A group has $%d$ boys and some girls. When two students are chosen at random, the probability that both are boys is $%s$. How many students are in the group?",
                         r"A bag has $%d$ strawberry candies and some mint candies. When two candies are taken at random at the same time, the probability that both are strawberry candies is $%s$. How many candies are in the bag?"])
    tich = n * (n - 1)
    giai = (r"Let $n$ be the required number ($n > %d$). We have $\dfrac{C_{%d}^{2}}{C_{n}^{2}} = %s$, that is, $\dfrac{%d\cdot %d}{n(n - 1)} = %s$." % (a, a, _tex9(p), a, a - 1, _tex9(p))
            + XD9 + r"Hence $n(n - 1) = %d = %d\cdot %d$, so $n = %d$." % (tich, n, n - 1, n))
    return mau % (a, _tex9(p)), n, [(b, 4), n + 1, n - 1, n + 2], giai


def _e_them_bi():
    while True:
        a, b, x = random.randint(2, 8), random.randint(3, 10), random.randint(1, 9)
        p = _Ps9(a + x, a + b + x)
        if p.denominator <= 6:
            break
    de = (r"A box has $%d$ white marbles and $%d$ black marbles. How many white marbles must be added to the box so that when one marble is taken at random, the probability that it is white is $%s$?" % (a, b, _tex9(p)))
    giai = (r"Let $x$ be the number of white marbles added. We have $\dfrac{%d + x}{%d + x} = %s$." % (a, a + b, _tex9(p))
            + XD9 + r"The number of black marbles does not change and makes up $%s$ of the marbles afterwards, so afterwards there are $%d : %s = %d$ marbles." % (_tex9(1 - p), b, _tex9(1 - p), a + b + x)
            + XD9 + r"So the number of white marbles added is $%d - %d = %d$." % (a + b + x, a + b, x))
    return de, x, [(a + x, 4), x + 1, x - 1, x + 2], giai


NGUOC9 = [_e_mot_vien, _e_hai_phan_tu, _e_them_bi]


def L10_C9_B27_VD155_MC_E_01(socau, dang=1):
    """Biết xác suất của một biến cố, tìm số phần tử; ba kiểu bài NGUOC9.

    CLAUDE THEM 02/01/2027 - đối chiếu SBT 9.7, co Lan duyet bang dang.
    """
    return _so9(socau, NGUOC9, dang)


def L10_C9_B27_VD155_SA_E_01(socau):
    """Trả lời ngắn, cùng ba kiểu bài NGUOC9 với VD155_MC_E.

    CLAUDE THEM 02/01/2027 - co Lan duyet bang dang.
    """
    return _so9(socau, NGUOC9, 2)


# ---------- VD155_F: ba con xúc xắc, quay ba lần ----------
def _f_ba_xuc_xac():
    bo = list(itertools.product(range(1, 7), repeat=3))
    kieu = random.randint(0, 3)
    if kieu == 0:
        s = random.choice([4, 5, 6, 15, 16, 17])
        ds = [x for x in bo if sum(x) == s]
        bon = sorted({tuple(sorted(x)) for x in ds})
        ten, t = r"the sum of the numbers shown is $%d$" % s, len(ds)
        ly = (r"The sets of three numbers with sum $%d$ (order not considered) are: %s. Taking the order into account, the number of favorable outcomes is $%s = %d$."
              % (s, "; ".join(r"$\{%d; %d; %d\}$" % x for x in bon), " + ".join("%d" % len(set(itertools.permutations(x))) for x in bon), t))
        ly = ly.replace("$%d = %d$" % (t, t), "$%d$" % t)
        sai = [(_Ps9(len(bon), 216), 4), (_Ps9(1, 16), 2), (_Ps9(t, 18), 2)]
    elif kieu == 1:
        ten, t = r"the three dice show three different numbers", 120
        ly = r"The number of favorable outcomes is $A_{6}^{3} = 6\cdot 5\cdot 4 = 120$."
        sai = [(_Ps9(20, 216), 4), (_Ps9(96, 216), 1), (_Ps9(1, 2), 2)]
    elif kieu == 2:
        ten, t = r"at least two dice show the same number", 96
        ly = r"The complementary event is that the three dice show three different numbers, which has $A_{6}^{3} = 120$ outcomes. The number of favorable outcomes is $216 - 120 = 96$."
        sai = [(_Ps9(120, 216), 1), (_Ps9(90, 216), 4), (_Ps9(6, 216), 4)]
    else:
        m = random.randint(1, 6)
        ten, t = r"exactly one die shows the number $%d$" % m, 75
        ly = r"The die that shows the number $%d$ can be chosen in $3$ ways, and each of the other dice has $5$ outcomes, so there are $3\cdot 5\cdot 5 = 75$ favorable outcomes." % m
        sai = [(_Ps9(25, 216), 4), (_Ps9(1, 6), 2), (_Ps9(91, 216), 4)]
    return r"Three fair dice are rolled at the same time. Find the probability that %s." % ten, t, 216, sai, \
        r"Each die has $6$ outcomes, so $n(\Omega) = 6^{3} = 216$." + XD9 + ly


def _f_quay_dia():
    n = random.choice([5, 6, 7, 8, 10])
    khac = random.random() < 0.6
    om = n ** 3
    a = n * (n - 1) * (n - 2)
    t = a if khac else om - a
    de = (r"A disc is divided into $%d$ equal parts. The arrow at the center is spun three times, and each time it is equally likely to stop at any part. Find the probability that %s."
          % (n, r"the arrow stops at three different parts in the three spins" if khac else r"the arrow stops at the same part in at least two spins"))
    giai = (r"Each spin has $%d$ outcomes, so $n(\Omega) = %d^{3} = %d$." % (n, n, om) + XD9 + r"There are $%d\cdot %d\cdot %d = %d$ outcomes in which the three spins stop at three different parts." % (n, n - 1, n - 2, a)
            + ("" if khac else XD9 + r"The number of favorable outcomes is $%d - %d = %d$." % (om, a, t)))
    return de, t, om, [(1 - _Ps9(t, om), 1), (_Ps9(math.comb(n, 3), om), 4), (_Ps9(3, n), 2), (_Ps9(1, n), 2)], giai


BA_LAN9 = [_f_ba_xuc_xac, _f_quay_dia]


def L10_C9_B27_VD155_MC_F_01(socau, dang=1):
    """Gieo ba con xúc xắc; quay mũi tên ba lần.

    CLAUDE THEM 02/01/2027 - đối chiếu SBT 9.19, 9.22, 9.24, co Lan duyet bang dang.
    """
    return _xs9(socau, BA_LAN9, dang)


def L10_C9_B27_VD155_SA_F_01(socau):
    """Trả lời ngắn, cùng các kiểu bài với VD155_MC_F.

    CLAUDE THEM 02/01/2027 - co Lan duyet bang dang.
    """
    return _xs9(socau, BA_LAN9, 2)


# ---------- VD155_A_02: xếp hàng ngẫu nhiên ----------
def _h_xep_hang():
    f = math.factorial
    kieu = random.randint(0, 4)
    n = random.choice([5, 7]) if kieu == 0 else 5 if kieu == 4 else random.randint(4, 7)
    x, y = random.choice([(r"Ha", r"Minh"), (r"Lan", r"Tuan"), (r"An", r"Binh")])
    if kieu == 0:
        ten, t, ly = r"%s stands in the middle of the line" % x, f(n - 1), r"%s stands in the middle; the other $%d$ people can be arranged in $%d! = %d$ ways." % (x, n - 1, n - 1, f(n - 1))
        sai = [(1 - _Ps9(1, n), 1), (_Ps9(2, n), 4), (_Ps9(1, 2), 2)]
    elif kieu == 1:
        ten, t = r"%s and %s stand at the two ends of the line" % (x, y), 2 * f(n - 2)
        ly = r"There are $2$ ways to place %s and %s at the two ends and $%d$ other people can be arranged in $%d! = %d$ ways, so there are $2\cdot %d = %d$ favorable outcomes." % (x, y, n - 2, n - 2, f(n - 2), f(n - 2), t)
        sai = [(_Ps9(f(n - 2), f(n)), 4), (1 - _Ps9(t, f(n)), 1), (_Ps9(2, n), 2)]
    elif kieu == 2:
        ten, t = r"%s stands immediately before %s" % (x, y), f(n - 1)
        ly = r"Consider %s and %s (in this order) as one block; this block and the other $%d$ people can be arranged in $%d! = %d$ ways." % (x, y, n - 2, n - 1, f(n - 1))
        sai = [(_Ps9(2, n), 4), (_Ps9(1, 2), 2), (1 - _Ps9(1, n), 1)]
    elif kieu == 3:
        ten, t = r"%s stands somewhere before %s (not necessarily next to each other)" % (x, y), f(n) // 2
        ly = r"By swapping %s and %s, each arrangement with %s before %s corresponds to exactly one arrangement with %s before %s. So there are $%d! : 2 = %d$ favorable outcomes." % (x, y, x, y, y, x, n, t)
        sai = [(_Ps9(1, n), 4), (_Ps9(2, n), 4), (_Ps9(1, n * (n - 1)), 4)]
    else:
        ten, t = r"%s stands neither at the front nor at the end of the line" % x, 3 * f(4)
        ly = r"There are $3$ ways to choose one of the $3$ middle positions for %s and $4! = 24$ ways to arrange the other $4$ people, so there are $3\cdot 24 = 72$ favorable outcomes." % x
        sai = [(_Ps9(2, 5), 1), (_Ps9(4, 5), 4), (_Ps9(1, 5), 2)]
    mau = random.choice([r"Arrange $%d$ people, including %s and %s, in a line at random.", r"There are $%d$ people, including %s and %s, standing in a line at random to buy tickets."])
    return mau % (n, x, y) + r" Find the probability that %s." % ten, t, f(n), sai, r"Each arrangement is a permutation of $%d$ people, so $n(\Omega) = %d! = %d$." % (n, n, f(n)) + XD9 + ly


def L10_C9_B27_VD155_MC_A_02(socau, dang=1):
    """Xếp ngẫu nhiên thành một hàng dọc: đứng chính giữa, hai đầu, ngay trước, phía trước, không ở hai đầu.

    CLAUDE THEM 02/01/2027 - đối chiếu SBT 9.13, co Lan duyet bang dang.
    """
    return _xs9(socau, [_h_xep_hang], dang)


# ---------- VD155_H: xếp quanh bàn tròn (LUYỆN TẬP THÊM, ngoài YCCĐ) ----------
def _t_ban_tron():
    f = math.factorial
    n = random.randint(5, 8)
    x, y = random.choice([(r"Ha", r"Minh"), (r"Lan", r"Tuan"), (r"An", r"Binh")])
    kieu = random.randint(0, 2) if n % 2 == 0 else random.randint(0, 1)
    om = f(n)
    if kieu == 0:
        ten, t = r"%s and %s sit next to each other" % (x, y), n * 2 * f(n - 2)
        ly = r"%s has $%d$ ways to choose a seat, %s has $2$ ways to choose a seat next to %s, and the other $%d$ people can be seated in $%d! = %d$ ways." % (x, n, y, x, n - 2, n - 2, f(n - 2))
        sai = [(_Ps9(1, n - 1), 4), (_Ps9(2, n), 2), (1 - _Ps9(2, n - 1), 1), (_Ps9(1, n), 2)]
        tc = r"%d\cdot 2\cdot %d" % (n, f(n - 2))
    elif kieu == 1:
        ten, t = r"%s and %s do not sit next to each other" % (x, y), n * (n - 3) * f(n - 2)
        ly = r"%s has $%d$ ways to choose a seat, %s has $%d$ ways to choose a seat not next to %s, and the other $%d$ people can be seated in $%d! = %d$ ways." % (x, n, y, n - 3, x, n - 2, n - 2, f(n - 2))
        sai = [(_Ps9(2, n - 1), 1), (_Ps9(n - 2, n), 2), (_Ps9(n - 2, n - 1), 4), _Ps9(n - 3, n)]
        tc = r"%d\cdot %d\cdot %d" % (n, n - 3, f(n - 2))
    else:
        ten, t = r"%s and %s sit opposite each other" % (x, y), n * f(n - 2)
        ly = r"%s has $%d$ ways to choose a seat, %s has $1$ way to choose the opposite seat, and the other $%d$ people can be seated in $%d! = %d$ ways." % (x, n, y, n - 2, n - 2, f(n - 2))
        sai = [(_Ps9(1, n), 2), (_Ps9(2, n - 1), 4), (1 - _Ps9(1, n - 1), 1)]
        tc = r"%d\cdot %d" % (n, f(n - 2))
    de = (r"Seat $%d$ people, including %s and %s, at random on $%d$ chairs numbered from $1$ to $%d$ and evenly spaced around a round table, one person per chair. Find the probability that %s." % (n, x, y, n, n, ten))
    return de, t, om, sai, r"The chairs are numbered, so each arrangement is a permutation and $n(\Omega) = %d! = %d$." % (n, om) + XD9 + ly + XD9 + r"The number of favorable outcomes is $%s = %d$." % (tc, t)


def L10_C9_B27_VD155_MC_H_01(socau, dang=1):
    """LUYỆN TẬP THÊM (vượt YCCĐ): xếp ngẫu nhiên quanh bàn tròn có ghế đánh số.

    CLAUDE THEM 02/01/2027 - đối chiếu SBT 9.27, co Lan duyet bang dang.
    """
    return _xs9(socau, [_t_ban_tron], dang)


def L10_C9_B27_VD155_SA_H_01(socau):
    """LUYỆN TẬP THÊM (vượt YCCĐ): trả lời ngắn, cùng kiểu bài với VD155_MC_H.

    CLAUDE THEM 02/01/2027 - co Lan duyet bang dang.
    """
    return _xs9(socau, [_t_ban_tron], 2)


# ---------- VD155_G: bốc thăm trúng thưởng, trùng k số ----------
def _so_xo9():
    """(n số, chọn r số, trùng k số)"""
    r = random.choice([3, 4, 5])
    return random.randint(r + 5, 14), r, random.randint(1, r)


def _g_trung_k():
    C = math.comb
    n, r, k = _so_xo9()
    om, t = C(n, r), C(r, k) * C(n - r, r - k)
    de = (r"In a game, each ticket has $%d$ different numbers chosen from the numbers $1; 2; \ldots; %d$ (the order does not matter). The organizers draw $%d$ of these $%d$ numbers at random. Nam buys one ticket. Find the probability that exactly $%d$ of the numbers on his ticket match the numbers drawn."
          % (r, n, r, n, k))
    giai = (r"The number of possible draws is $n(\Omega) = C_{%d}^{%d} = %d$." % (n, r, om) + XD9
            + r"The draw contains $%d$ numbers on the ticket of Nam and $%d$ numbers not on it, so there are $C_{%d}^{%d}\cdot C_{%d}^{%d} = %d\cdot %d = %d$ favorable outcomes."
            % (k, r - k, r, k, n - r, r - k, C(r, k), C(n - r, r - k), t))
    return de, t, om, [(_Ps9(k, r), 2), (_Ps9(C(r, k), om), 4), (1 - _Ps9(t, om), 1), (_Ps9(k, n), 2)], giai


def L10_C9_B27_VD155_MC_G_01(socau, dang=1):
    """Bốc thăm trúng thưởng: xác suất để vé trùng đúng k số.

    CLAUDE THEM 02/01/2027 - đối chiếu SGK tình huống mở đầu Bài 26, co Lan duyet bang dang.
    """
    return _xs9(socau, [_g_trung_k], dang)


def L10_C9_B27_VD155_SA_G_01(socau):
    """Trả lời ngắn, cùng kiểu bài với VD155_MC_G.

    CLAUDE THEM 02/01/2027 - co Lan duyet bang dang.
    """
    return _xs9(socau, [_g_trung_k], 2)


def _ps_dap9(t, om):
    """Phân số chưa rút gọn = phân số tối giản (khi khác nhau)."""
    p = _Ps9(t, om)
    return r"\dfrac{%d}{%d}" % (t, om) + ("" if p.denominator == om else " = " + _tex9(p))


def L10_C9_B27_VD155_TL_G_01(socau, dong=1):
    """Tự luận: bốc thăm trúng thưởng; a) trùng cả r số, b) trùng đúng r - 1 số (hoặc không trùng số nào).

    CLAUDE THEM 02/01/2027 - co Lan duyet bang dang.
    """
    C, da_co, cau = math.comb, set(), ""
    while len(da_co) < socau:
        n, r, _ = _so_xo9()
        k = random.choice([r - 1, 0])
        Ten, ten = random.choice([(r"Nam", r"Nam"), (r"Ms. Hoa", r"Ms. Hoa"), (r"Tu", r"Tu")])
        if (n, r, k) in da_co:
            continue
        da_co.add((n, r, k))
        debai = (r"A number-drawing program has the numbers $1; 2; \ldots; %d$. Each player chooses $%d$ different numbers (the order does not matter), and then the organizers draw $%d$ of these $%d$ numbers at random. %s plays once."
                 % (n, r, r, n, Ten))
        om, t = C(n, r), C(r, k) * C(n - r, r - k)
        y1 = (r"Find the probability that the numbers chosen by %s match all $%d$ numbers drawn." % (ten, r), _tex9(_Ps9(1, om)),
              r"The number of possible draws is $n(\Omega) = C_{%d}^{%d} = %d$." % (n, r, om) + XD9 + r"There is only $1$ outcome that matches all $%d$ numbers, so the probability is $\dfrac{1}{%d}$." % (r, om))
        y2 = (r"Find the probability that the numbers chosen by %s match exactly $%d$ of the numbers drawn." % (ten, k) if k else r"Find the probability that the numbers chosen by %s match none of the numbers drawn." % ten,
              _tex9(_Ps9(t, om)),
              (r"The draw contains $%d$ chosen numbers and $%d$ numbers that were not chosen, so there are $C_{%d}^{%d}\cdot C_{%d}^{%d} = %d$ favorable outcomes." % (k, r - k, r, k, n - r, r - k, t) if k else
               r"All $%d$ numbers drawn are among the $%d$ numbers that were not chosen, so there are $C_{%d}^{%d} = %d$ favorable outcomes." % (r, n - r, n - r, r, t))
              + XD9 + r"The required probability is $%s$." % _ps_dap9(t, om))
        cau += TL_answer_text(debai, [y1, y2], 0, 0, dong)
    return cau


# ---------- Tự luận hai đơn vị kiến thức ----------
def L10_C9_TH150_TH154_TL_A_01(socau, dong=1):
    """Tự luận hai đơn vị: a) mô tả biến cố bằng tập hợp các kết quả; b) xác suất bằng sơ đồ hình cây (tung đồng xu ba lần).

    CLAUDE THEM 02/01/2027 - đối chiếu SGK 9.10, 9.20, co Lan duyet bang dang.
    """
    DK = [(r"Heads appears exactly twice", lambda s: s.count("N") == 2), (r"Tails appears exactly twice", lambda s: s.count("S") == 2),
          (r"All three tosses show the same side", lambda s: len(set(s)) == 1), (r"The first toss shows heads", lambda s: s[0] == "N"),
          (r"The second toss and the third toss show the same side", lambda s: s[1] == s[2]), (r"Heads appears exactly once", lambda s: s.count("N") == 1),
          (r"The first toss and the third toss show different sides", lambda s: s[0] != s[2])]
    DK2 = [(r"heads appears at least twice", lambda s: s.count("N") >= 2), (r"tails appears at least once", lambda s: "S" in s), (r"heads appears at most once", lambda s: s.count("N") <= 1),
           (r"heads appears in two consecutive tosses", lambda s: "NN" in s), (r"the three tosses do not all show the same side", lambda s: len(set(s)) == 2)]
    om = ["".join(x) for x in _day_SN(3)]
    da_co, cau = set(), ""
    while len(da_co) < min(socau, 30) or cau.count(r"\begin{ex}") < socau:
        (a, f), (b, g) = random.choice(DK), random.choice(DK2)
        if (a, b) in da_co and len(da_co) < 30:
            continue
        da_co.add((a, b))
        A, B = [x for x in om if f(x)], [x for x in om if g(x)]
        debai = mot_cach9(r"A fair coin is tossed three times in a row. Let $S$ denote tails and $N$ denote heads. || Toss a fair coin three times in a row, where $S$ and $N$ denote tails and heads, respectively. || Ha tosses a fair coin three times in a row and writes $S$ for tails and $N$ for heads.")
        y1 = (r"Let $A$ be the event: ``%s''. Write the set that describes the event $A$." % a, r"A = \{%s\}" % "; ".join(A),
              r"Write each outcome as a sequence of three letters $S$, $N$ in the order of the tosses." + XD9 + r"The outcomes favorable to $A$ give $A = \{%s\}$." % "; ".join(A))
        y2 = (r"Using a tree diagram, find the probability that %s." % b, _tex9(_Ps9(len(B), 8)),
              r"The tree diagram has three levels, and each branch splits into two branches $S$, $N$, so $n(\Omega) = 2^{3} = 8$." + XD9 + r"The suitable branches are $%s$; there are $%d$ of them." % ("$; $".join(B), len(B))
              + XD9 + r"The required probability is $%s$." % _ps_dap9(len(B), 8))
        cau += TL_answer_text(debai, [y1, y2], 0, 0, dong)
    return cau


def L10_C9_TH150_TH154_TL_A_02(socau, dong=1):
    """Tự luận hai đơn vị: a) mô tả không gian mẫu, biến cố; b) xác suất bằng sơ đồ hình cây (hai đĩa, hai hộp thẻ khác nhau).

    CLAUDE THEM 02/01/2027 - đối chiếu SGK 9.9, 9.22, co Lan duyet bang dang.
    """
    da_co, cau = set(), ""
    while len(da_co) < socau:
        m, n = random.sample([2, 3, 4, 5], 2)
        if m * n > 15:
            continue
        chu = ["a", "b", "c", "d", "e"][:m]
        c = random.choice(chu)
        le = random.random() < 0.5
        so = [x for x in range(1, n + 1) if x % 2 == le]
        debai = random.choice([r"The first box has $%d$ cards with the letters %s; the second box has $%d$ cards with the numbers %s. One card is drawn at random from each box.",
                               r"The first disc is divided into $%d$ equal parts with the letters %s; the second disc is divided into $%d$ equal parts with the numbers %s. The arrow on each disc is spun once."]) \
            % (m, ", ".join("$%s$" % x for x in chu), n, ", ".join("$%d$" % x for x in range(1, n + 1)))
        if (debai, c, le) in da_co:
            continue
        da_co.add((debai, c, le))
        A = ["%s%d" % (c, x) for x in range(1, n + 1)]
        t = len(chu[1:]) * len(so)
        y1 = (r"Let $A$ be the event: ``The letter $%s$ is obtained''. Write the set that describes the event $A$ (in each outcome, write the letter first, then the number)." % c, r"A = \{%s\}" % "; ".join(A),
              r"The letter obtained is $%s$ and the number obtained is one of $%d$ numbers. So $A = \{%s\}$." % (c, n, "; ".join(A)))
        y2 = (r"Using a tree diagram, find the probability of getting a letter different from $%s$ and a number that is %s." % (c, r"odd" if le else r"even"), _tex9(_Ps9(t, m * n)),
              r"The tree diagram has two levels; the first level has $%d$ branches, and each of them splits into $%d$ branches, so $n(\Omega) = %d\cdot %d = %d$." % (m, n, m, n, m * n)
              + XD9 + r"There are $%d$ letters different from $%s$ and $%d$ numbers that are %s, so there are $%d\cdot %d = %d$ suitable branches." % (m - 1, c, len(so), r"odd" if le else r"even", m - 1, len(so), t)
              + XD9 + r"The required probability is $%s$." % _ps_dap9(t, m * n))
        cau += TL_answer_text(debai, [y1, y2], 0, 0, dong)
    return cau


def L10_C9_TH151_TH152_TL_A_01(socau, dong=1):
    """Tự luận hai đơn vị: a) xác suất theo định nghĩa cổ điển; b) xác suất của biến cố đối (gieo hai con xúc xắc).

    CLAUDE THEM 02/01/2027 - đối chiếu SGK 9.9, 9.15, co Lan duyet bang dang.
    """
    da_co, cau = set(), ""
    while len(da_co) < socau:
        s, m, k = random.randint(4, 10), random.randint(1, 6), random.randint(3, 5)
        a, f = random.choice([(r"the sum of the numbers shown is $%d$" % s, lambda x, y: x + y == s), (r"the numbers shown differ by $%d$" % (k - 1), lambda x, y: abs(x - y) == k - 1),
                              (r"the product of the numbers shown is $12$", lambda x, y: x * y == 12)])
        b, g, doi = random.choice([
            ("at least one die shows the face with $%d$ dots" % m, lambda x, y: m in (x, y), r"Neither die shows the number $%d$" % m),
            (r"the sum of the numbers shown is not less than $%d$" % k, lambda x, y: x + y >= k, r"The sum of the numbers shown is less than $%d$" % k),
            (r"the product of the numbers shown is even", lambda x, y: x * y % 2 == 0, r"The product of the numbers shown is odd")])
        if (a, b) in da_co:
            continue
        da_co.add((a, b))
        A, B = [c for c in _hai_xuc_xac() if f(*c)], [c for c in _hai_xuc_xac() if not g(*c)]
        t = 36 - len(B)
        debai = mot_cach9(r"Two fair dice are rolled at the same time. || Minh rolls two fair dice at the same time. || Roll two fair dice at the same time.")
        y1 = (r"Find the probability that %s." % a, _tex9(_Ps9(len(A), 36)),
              LY_36 + XD9 + r"The favorable outcomes are: %s; there are $%d$ of them." % (_liet_ke9(A), len(A)) + XD9 + r"The required probability is $%s$." % _ps_dap9(len(A), 36))
        ly = (r"which has $5\cdot 5 = 25$ outcomes" if "at least" in b else r"which has $3\cdot 3 = 9$ outcomes" if "product" in b else r"which consists of the outcomes: %s, that is, $%d$ outcomes" % (_liet_ke9(B), len(B)))
        y2 = (r"Use the complementary event to find the probability that %s." % b, _tex9(_Ps9(t, 36)),
              r"The complementary event is: ``%s'', %s." % (doi, ly) + XD9 + r"The probability of the complementary event is $%s$." % _ps_dap9(len(B), 36)
              + XD9 + r"The required probability is $1 - %s = %s$." % (_tex9(_Ps9(len(B), 36)), _tex9(_Ps9(t, 36))))
        cau += TL_answer_text(debai, [y1, y2], 0, 0, dong)
    return cau


TL9_CHON = [
    (r"A group has $%d$ boys and $%d$ girls. Choose $%d$ students at random for classroom duty.", r"boys", r"girls", r"chosen"),
    (r"A box has $%d$ blue marbles and $%d$ red marbles, all different from each other. Take $%d$ marbles at random at the same time.", r"blue marbles", r"red marbles", r"taken"),
    (r"A shipment has $%d$ first-class items and $%d$ second-class items. Take $%d$ items at random at the same time for inspection.", r"first-class items", r"second-class items", r"taken"),
]


def L10_C9_TH151_TH152_TL_A_02(socau, dong=1):
    """Tự luận hai đơn vị: a) xác suất theo định nghĩa cổ điển; b) xác suất của biến cố đối "có ít nhất một" (chọn từ hai loại).

    CLAUDE THEM 02/01/2027 - co Lan duyet bang dang.
    """
    C, xoay, da_co, cau = math.comb, _xoay9(len(TL9_CHON)), set(), ""
    while len(da_co) < socau:
        mau, x, y, v = TL9_CHON[next(xoay)]
        a, b, r = random.randint(4, 9), random.randint(3, 7), random.choice([2, 3])
        debai = mau % (a, b, r)
        if debai in da_co:
            continue
        da_co.add(debai)
        n = a + b
        i = random.randint(1, r - 1)
        om, t1, bu = C(n, r), C(a, i) * C(b, r - i), C(a, r)
        y1 = (r"Find the probability that $%d$ of the %s and $%d$ of the %s are %s." % (i, x, r - i, y, v), _tex9(_Ps9(t1, om)),
              r"The sample space has $n(\Omega) = C_{%d}^{%d} = %d$ elements." % (n, r, om) + XD9 + r"The number of favorable outcomes is $C_{%d}^{%d}\cdot C_{%d}^{%d} = %d$." % (a, i, b, r - i, t1)
              + XD9 + r"The required probability is $%s$." % _ps_dap9(t1, om))
        y2 = (r"Use the complementary event to find the probability that at least one of the %s is %s." % (y, v), _tex9(_Ps9(om - bu, om)),
              r"The complementary event is: ``None of the %s is %s'', which has $C_{%d}^{%d} = %d$ favorable outcomes." % (y, v, a, r, bu) + XD9 + r"The probability of the complementary event is $%s$." % _ps_dap9(bu, om)
              + XD9 + r"The required probability is $1 - %s = %s$." % (_tex9(_Ps9(bu, om)), _tex9(_Ps9(om - bu, om))))
        cau += TL_answer_text(debai, [y1, y2], 0, 0, dong)
    return cau


# ----- CLAUDE 29/12/2026 (co Lan): doi cau dan ngau nhien ngay trong ID, xem cach_hoi_chung.py -----
from cach_hoi_chung import ap_dung_chung

ap_dung_chung(globals(), r"^L10_C9_.*_\d\d$")
