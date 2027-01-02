# ==========================================================
# CHƯƠNG 8 (lớp 10): ĐẠI SỐ TỔ HỢP
#   Bài 23. Quy tắc đếm
#   Bài 24. Hoán vị, chỉnh hợp, tổ hợp
#   Bài 25. Nhị thức Newton
#
# Nguồn: tệp LopXChuong8.py của cô Lan, chuyển sang chuẩn ngân hàng
# (đổi tên hàm theo ID, bỏ lệnh gọi ở mức mô-đun, sửa lỗi LaTeX).
# Những dạng tệp của cô chưa có thì viết mới, đều ghi rõ CLAUDE THEM.
#
# RÀNG BUỘC: nhị thức Newton lớp 10 CHỈ tới n = 4 và n = 5 (SGK KNTT).
# ==========================================================
import itertools
import math
import random
from fractions import Fraction

from num2words import num2words
from sympy import Symbol, expand, latex

from math_type import *
from sa_bon_ki_tu import sa_bon_ki_tu  # trả lời ngắn: đáp số tối đa 4 kí tự (cô Lan 28/10/2026)
from DefChung import calculate_coefficient, calculate_permutations
from cach_hoi import mot_cach as mot_cach8      # chọn ngẫu nhiên một cách viết câu dẫn


def _hv(n):
    """Số hoán vị của n phần tử."""
    return math.factorial(n)


def _ba_nhieu8(dapso, ung_vien, buoc=None):
    """Ba phương án nhiễu đôi một khác nhau và khác đáp số."""
    ds = []
    for v in ung_vien:
        if v != dapso and v not in ds:
            ds.append(v)
        if len(ds) == 3:
            return ds
    k = 1
    while len(ds) < 3:
        v = buoc(k) if buoc else k
        if v != dapso and v not in ds:
            ds.append(v)
        k += 1
    return ds


def _ma8(dapso, nhieu, uu_tien=False):
    """MÃ LỖI (29/12/2026, bảng data/ma_loi/L10_C8.json, cô Lan duyệt lại). nhieu: giá trị hoặc cặp (giá trị, mã NN).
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


def _gan8(v, ma, khuon="%s"):
    """Chuỗi phương án nhiễu, kèm mã lỗi nếu có."""
    return loi(ma[v], khuon % v) if v in ma else (khuon % v if khuon != "%s" else v)


def _cach(n):
    """Viết số cách kèm đơn vị, dùng chung cho phần đếm."""
    return "$%d$ ways" % n


# =====================================================================
# BÀI 23. QUY TẮC ĐẾM
# =====================================================================

# Hiểu quy tắc CỘNG (các phương án loại trừ nhau, "hoặc") và quy tắc NHÂN (làm lần lượt đủ các công đoạn, "và").
# Cô Lan 29/12/2026: không hỏi "tình huống nào dùng quy tắc cộng"; cho số cụ thể, phương án để nguyên 5 + 7, 5 . 7.
TINH_HUONG_CONG2 = [
    r"On a shelf there are $%d$ math books and $%d$ literature books, all different. Lan chooses one book to read.",
    r"To go from home to school, Nam can take one of $%d$ bus routes or one of $%d$ bicycle roads. Nam chooses one way to go.",
    r"Group 1 has $%d$ students and group 2 has $%d$ students. The teacher chooses one student from one of the two groups to attend a conference.",
    r"A cafe has $%d$ kinds of tea and $%d$ kinds of juice. A customer orders exactly one kind of drink.",
]
TINH_HUONG_CONG3 = [
    r"A library has $%d$ storybooks, $%d$ reference books and $%d$ magazines, all different. Ha borrows exactly one of them.",
    r"A club has $%d$ grade 10 students, $%d$ grade 11 students and $%d$ grade 12 students. One student is to be chosen as the club president.",
    r"There are $%d$ flights, $%d$ trains and $%d$ coaches from one province to another during the day. Mr. An chooses one of them to travel.",
]
TINH_HUONG_NHAN2 = [
    r"Lan has $%d$ shirts and $%d$ pairs of pants, all different. She chooses an outfit consisting of one shirt and one pair of pants.",
    r"There are $%d$ roads from Nam's home to the library and $%d$ roads from the library to school. Nam goes from home to school and must pass through the library.",
    r"The badminton team of class 10A has $%d$ students and that of class 10B has $%d$ students. A badminton pair consisting of one student of class 10A and one student of class 10B is to be chosen.",
    r"A code consists of one letter chosen from $%d$ letters, followed by one digit chosen from $%d$ digits. Ha makes such a code.",
]
TINH_HUONG_NHAN3 = [
    r"A menu has $%d$ appetizers, $%d$ main dishes and $%d$ desserts. A customer chooses a meal of all three courses, one of each kind.",
    r"A shop has $%d$ styles of watch faces, $%d$ styles of straps and $%d$ colors of hands. A customer chooses a watch with one face style, one strap style and one hand color.",
    r"A test consists of one easy question, one medium question and one hard question, chosen in turn from $%d$ easy questions, $%d$ medium questions and $%d$ hard questions.",
]
HOI_DEM = [r"Which of the following expressions gives the number of possible choices?", r"The number of ways to do this is", r"How many ways are there to do this?"]


def _quy_tac_dem(socau, dang, cong, ly_do):
    """Chọn biểu thức đếm đúng (chưa tính) theo quy tắc cộng hoặc quy tắc nhân, hai hoặc ba nhóm."""
    da_co, cauTN = [], ""
    while len(da_co) < socau:
        ba = random.randint(0, 1)
        a, b, c = random.sample(range(3, 10), 3)
        if ba:
            tinh_huong = random.choice(TINH_HUONG_CONG3 if cong else TINH_HUONG_NHAN3) % (a, b, c)
            tong, tich = r"$%d + %d + %d$" % (a, b, c), r"$%d\cdot %d\cdot %d$" % (a, b, c)
            khac = [(r"$%d\cdot %d + %d$" % (a, b, c), a * b + c), (r"$%d + %d\cdot %d$" % (a, b, c), a + b * c),
                    (r"$(%d + %d)\cdot %d$" % (a, b, c), (a + b) * c)]
            gia_tri = {"tong": a + b + c, "tich": a * b * c}
        else:
            tinh_huong = random.choice(TINH_HUONG_CONG2 if cong else TINH_HUONG_NHAN2) % (a, b)
            tong, tich = r"$%d + %d$" % (a, b), r"$%d\cdot %d$" % (a, b)
            khac = [(r"$%d^{%d}$" % (a, b), a ** b), (r"$%d^{%d}$" % (b, a), b ** a),
                    (r"$%d! + %d!$" % (a, b), math.factorial(a) + math.factorial(b)),
                    (r"$%d!\cdot %d!$" % (a, b), math.factorial(a) * math.factorial(b))]
            gia_tri = {"tong": a + b, "tich": a * b}
        dung, sai = (tong, tich) if cong else (tich, tong)
        nhieu, da_dung = [loi(1, sai)], list(gia_tri.values())
        for x, v in random.sample(khac, len(khac)):
            if v not in da_dung and len(nhieu) < 3:
                nhieu.append(loi(2 if ba else 3, x))
                da_dung.append(v)
        debai = tinh_huong + " " + random.choice(HOI_DEM)
        if len(nhieu) < 3 or tinh_huong in da_co:
            continue
        da_co.append(tinh_huong)
        cauTN += MC_SA_answer_text(debai, dung, nhieu, ly_do % dung, 0, 0, dang)
    return cauTN


def L10_C8_B23_TH125_MC_A_01(socau, dang=1):
    """Hiểu quy tắc cộng: chọn biểu thức đếm đúng, không tính ra."""
    return _quy_tac_dem(
        socau, dang, True,
        r"Only \textbf{one} item from one of the groups is chosen, the task is then complete, and the groups have nothing in common, so the addition rule applies. The number of ways is %s.")


def L10_C8_B23_TH126_MC_A_01(socau, dang=1):
    """Hiểu quy tắc nhân: chọn biểu thức đếm đúng, không tính ra."""
    return _quy_tac_dem(
        socau, dang, False,
        r"\textbf{All} the stages must be carried out in turn to complete the task, so the multiplication rule applies. The number of ways is %s.")


# ---------------------------------------------------------------------
# KHUNG CHUNG NHIỀU TÌNH HUỐNG (CLAUDE 29/12/2026, cô Lan cho tự nghĩ thêm; cô duyệt lại). Mỗi ID có một danh sách
# KIỂU CÂU; một lần ra nhiều mã đề thì xoay vòng hết các kiểu rồi mới lặp, số liệu trong mỗi kiểu ngẫu nhiên.
# Mỗi kiểu là một hàm không tham số, trả về (đề, đáp số, các giá trị nhiễu, lời giải) hoặc thêm hình ở cuối.
# ---------------------------------------------------------------------
XD8 = "\\\\\n"                      # xuống dòng trong lời giải
DAU8 = "."                        # dấu thập phân


def _xoay8(n):
    """Dãy chỉ mục 0..n-1 xáo ngẫu nhiên, hết một vòng mới lặp lại."""
    while True:
        yield from random.sample(range(n), n)


def _cau8(socau, cac_kieu, dang):
    """Sinh socau câu trắc nghiệm (dang=1) hoặc trả lời ngắn (dang=2), đề đôi một khác nhau."""
    xoay, da_co, cau, thu = _xoay8(len(cac_kieu)), set(), "", 0
    while len(da_co) < socau:
        thu += 1
        if thu > 300 * socau:
            raise CauHongError("Chuong 8: khong sinh du %d cau khac nhau" % socau)
        de, kq, nhieu, giai, hinh = (tuple(cac_kieu[next(xoay)]()) + (0,))[:5]
        if de in da_co or (dang == 2 and len(str(kq)) > 4):       # trả lời ngắn: tối đa 4 kí tự
            continue
        da_co.add(de)
        gia_tri, ma = _ma8(kq, nhieu, uu_tien=dang == 2)
        nhieu = _ba_nhieu8(kq, [x for x in gia_tri if x != 0], buoc=lambda t: kq + 3 * t)
        if dang == 2:
            cau += MC_SA_answer_const(de, kq, [_gan8(x, ma) for x in nhieu], giai, hinh, 0, 2)
        else:
            cau += MC_SA_answer_text(de, "$%d$" % kq, [_gan8(x, ma, "$%d$") for x in nhieu], giai, hinh, 0, dang)
    return cau


def _cong_chuoi(ds):
    return " + ".join(str(x) for x in ds)


def _nhan_chuoi(ds):
    return r"\cdot ".join(str(x) for x in ds)


# (đề, tên từng phương án, khoảng số liệu)
TH127_CHON_MOT = [
    (r"A class has $%d$ boys and $%d$ girls. The teacher needs to choose $1$ student of the class to attend the school youth congress. How many ways are there to choose?",
     [r"choosing a boy", r"choosing a girl"], (12, 25)),
    (r"A bookshelf has $%d$ novels and $%d$ comic books, all different. Mai borrows exactly one book. How many ways are there to choose?",
     [r"borrowing a novel", r"borrowing a comic book"], (11, 30)),
    (r"A coffee shop offers $%d$ kinds of milk tea, $%d$ kinds of smoothie and $%d$ kinds of juice. Huy orders exactly one drink. How many ways are there to choose?",
     [r"ordering a milk tea", r"ordering a smoothie", r"ordering a juice"], (4, 12)),
    (r"A shop has $%d$ models of mountain bike, $%d$ models of city bike and $%d$ models of folding bike. Mr. Tam buys one bike. How many ways are there to choose?",
     [r"buying a mountain bike", r"buying a city bike", r"buying a folding bike"], (3, 12)),
    (r"The topic list of a science contest consists of $%d$ Mathematics topics, $%d$ Computer Science topics and $%d$ Biology topics. Each contestant registers for exactly one topic. In how many ways can a contestant register?",
     [r"registering for a Mathematics topic", r"registering for a Computer Science topic", r"registering for a Biology topic"], (5, 15)),
    (r"A garden has $%d$ varieties of rose and $%d$ varieties of orchid. Ms. Hoa chooses one variety in the garden to propagate. How many ways are there to choose?",
     [r"choosing a variety of rose", r"choosing a variety of orchid"], (8, 25)),
]
TH127_NGUOC = [
    r"A class has $%d$ boys and some girls. There are $%d$ ways to choose one student of the class to be the class president. How many girls are there in the class?",
    r"A restaurant serves only rice dishes and noodle soups, including $%d$ rice dishes. A customer has $%d$ ways to order exactly one dish. How many noodle soups does the restaurant serve?",
]


def _kieu_cong(mau):
    de, ten, (lo, hi) = mau
    ds = random.sample(range(lo, hi + 1), len(ten))
    kq = sum(ds)
    giai = (r"Each choice belongs to exactly one of the following options, and the options do not overlap, so the addition rule is used."
            + "".join(XD8 + r"$\bullet$ Option of %s: $%d$ ways." % c for c in zip(ten, ds))
            + XD8 + r"Hence the number of ways is $%s = %d$." % (_cong_chuoi(ds), kq))
    return de % tuple(ds), kq, [(math.prod(ds), 1), (kq - ds[0], 2), (abs(ds[0] - ds[1]), 3), kq + 2], giai


def _kieu_cong_nguoc(de):
    a = random.randint(12, 24)
    b = random.choice([x for x in range(11, 25) if x != a])
    giai = (r"Let $x$ be the required number. By the addition rule, the total number of choices is $%d + x$." % a
            + XD8 + r"We have $%d + x = %d$, so $x = %d - %d = %d$." % (a, a + b, a + b, a, b))
    return de % (a, a + b), b, [(2 * a + b, 4), (a, 5), b + 1, b - 1], giai


def L10_C8_B23_TH127_MC_A_01(socau, dang=1):
    """Đếm số cách chọn bằng quy tắc cộng: sáu tình huống hai hoặc ba phương án, hai tình huống hỏi ngược.

    CLAUDE 29/12/2026: thêm tình huống (trước chỉ có một) - co Lan duyet lai.
    """
    return _cau8(socau, [lambda m=m: _kieu_cong(m) for m in TH127_CHON_MOT]
                 + [lambda m=m: _kieu_cong_nguoc(m) for m in TH127_NGUOC], dang)


# Chọn hai phần tử CÙNG LOẠI (đề, loại thứ nhất, loại thứ hai). Mẫu đầu là bài gốc của cô Lan.
TH127_CUNG_LOAI = [
    (r"%s has $%d$ blue marbles and $%d$ red marbles, all different. How many ways are there to choose exactly two marbles of the \textbf{same color}?",
     r"two blue marbles", r"two red marbles"),
    (r"On %s's shelf there are $%d$ Math books and $%d$ Literature books, all different. How many ways are there to take two books of the \textbf{same subject}?",
     r"two Math books", r"two Literature books"),
    (r"The performing arts team led by %s has $%d$ boys and $%d$ girls. How many ways are there to choose two members of the \textbf{same gender} to host the show together?",
     r"two boys", r"two girls"),
    (r"%s arranges flowers from $%d$ roses and $%d$ daisies, all different. How many ways are there to choose two flowers of the \textbf{same kind}?",
     r"two roses", r"two daisies"),
    (r"%s has a box of $%d$ cards with even numbers and $%d$ cards with odd numbers, all the numbers being different. How many ways are there to draw two cards such that \textbf{the sum of the two numbers is even}?",
     r"two cards with even numbers", r"two cards with odd numbers"),
    (r"The chess club of %s has $%d$ members in grade $10$ and $%d$ members in grade $11$. How many ways are there to choose two members of the \textbf{same grade} to play a friendly game?",
     r"two members in grade $10$", r"two members in grade $11$"),
]


def _kieu_cung_loai(mau):
    de, l1, l2 = mau
    ten = random.choice(["Hung", "Ha", "Tuan", "Lan", "Minh"])
    a, b = random.randint(5, 12), random.randint(5, 12)
    ca, cb = math.comb(a, 2), math.comb(b, 2)
    giai = (r"There are two options that do not overlap, so the addition rule is used."
            + XD8 + r"$\bullet$ Choosing %s: $C_{%d}^{2} = %d$ ways." % (l1, a, ca)
            + XD8 + r"$\bullet$ Choosing %s: $C_{%d}^{2} = %d$ ways." % (l2, b, cb)
            + XD8 + r"Hence the number of ways to choose is $%d + %d = %d$." % (ca, cb, ca + cb))
    return de % (ten, a, b), ca + cb, [(ca * cb, 1), (a * b, 6), (math.comb(a + b, 2), 7), 2 * (ca + cb)], giai


def L10_C8_B23_TH127_SA_A_01(socau):
    r"""Số cách chọn theo quy tắc cộng - chọn hai phần tử cùng loại.

    Bài gốc của cô Lan (K10_8_23_2_Ngan_1_NB, hai viên bi cùng màu) là mẫu đầu tiên;
    CLAUDE 29/12/2026 thêm năm tình huống cùng cách giải - co Lan duyet lai.
    """
    return _cau8(socau, [lambda m=m: _kieu_cung_loai(m) for m in TH127_CUNG_LOAI], 2)


# (đề, tên từng công đoạn, khoảng số liệu)
TH128_CONG_DOAN = [
    (r"A shop has $%d$ kinds of shirt and $%d$ kinds of trousers. A customer wants to buy an outfit consisting of \textbf{one shirt and one pair of trousers}. How many choices does the customer have?",
     [r"choosing a shirt", r"choosing trousers"], (4, 12)),
    (r"A cinema room has $%d$ rows of seats, with $%d$ seats in each row. Each seat gets a label with the name of its row and its number in the row. How many different labels are needed?",
     [r"choosing the name of the row", r"choosing the seat number"], (8, 16)),
    (r"An ice cream stand has $%d$ flavors, $%d$ kinds of cone and $%d$ kinds of topping. An ice cream consists of one flavor, one kind of cone and one kind of topping. How many different ice creams can the stand make?",
     [r"choosing a flavor", r"choosing a cone", r"choosing a topping"], (3, 9)),
    (r"When ordering a computer, a customer chooses one of $%d$ processors, one of $%d$ memory sizes and one of $%d$ hard drives. How many ways are there to choose a configuration?",
     [r"choosing a processor", r"choosing a memory size", r"choosing a hard drive"], (2, 6)),
    (r"The school table tennis team has $%d$ boys and $%d$ girls. How many ways are there to choose a mixed pair to compete?",
     [r"choosing a boy", r"choosing a girl"], (5, 14)),
    (r"On a field trip, each group chooses one of $%d$ destinations for the morning, one of $%d$ destinations for the afternoon and one of $%d$ activities for the evening. In how many ways can a group plan its schedule?",
     [r"choosing the morning destination", r"choosing the afternoon destination", r"choosing the evening activity"], (2, 7)),
]
TH128_NGUOC = [
    r"A shop has $%d$ kinds of shirt and some kinds of trousers. There are $%d$ ways to choose an outfit consisting of one shirt and one pair of trousers. How many kinds of trousers does the shop have?",
    r"To go from commune $A$ to commune $B$ there are $%d$ roads, and from commune $B$ to commune $C$ there are some roads. There are $%d$ ways to go from $A$ through $B$ to $C$. How many roads are there from $B$ to $C$?",
]


def _kieu_nhan(mau):
    de, ten, (lo, hi) = mau
    ds = random.sample(range(lo, hi + 1), len(ten))
    kq = math.prod(ds)
    giai = (r"All of the following steps must be done one after another, so the multiplication rule is used."
            + "".join(XD8 + r"$\bullet$ Step of %s: $%d$ ways." % c for c in zip(ten, ds))
            + XD8 + r"Hence the result is $%s = %d$." % (_nhan_chuoi(ds), kq))
    nhieu = [(sum(ds), 1), kq - ds[0], kq + ds[1]] if len(ds) == 2 else [(sum(ds), 1), (ds[0] * ds[1] + ds[2], 2), (ds[0] + ds[1] * ds[2], 2), kq + ds[0]]
    return de % tuple(ds), kq, nhieu, giai


def _kieu_nhan_nguoc(de):
    a, b = random.sample(range(4, 13), 2)
    giai = (r"Let $x$ be the required number. By the multiplication rule, the total number of ways is $%d\cdot x$." % a
            + XD8 + r"We have $%d\cdot x = %d$, so $x = %d : %d = %d$." % (a, a * b, a * b, a, b))
    return de % (a, a * b), b, [(a * b - a, 3), (a, 4), b + 1, b - 1], giai


def L10_C8_B23_TH128_MC_A_01(socau, dang=1):
    """Đếm số cách chọn bằng quy tắc nhân: sáu tình huống hai hoặc ba công đoạn, hai tình huống hỏi ngược.

    CLAUDE 29/12/2026: thêm tình huống (trước chỉ có một) - co Lan duyet lai.
    """
    return _cau8(socau, [lambda m=m: _kieu_nhan(m) for m in TH128_CONG_DOAN]
                 + [lambda m=m: _kieu_nhan_nguoc(m) for m in TH128_NGUOC], dang)


# d công đoạn, công đoạn nào cũng có k cách: (đề nhận %(k)d, %(d)d; các giá trị k; các giá trị d; công đoạn)
TH128_LAP = [
    (r"Let $A = \{1;\ 2;\ \ldots;\ %(k)d\}$. How many $%(d)d$-digit natural numbers are there whose digits all belong to $A$ and \textbf{may be repeated}?",
     range(5, 9), (3, 4), r"Each digit"),
    (r"In a multiple-choice test, each question has $%(k)d$ options. The test has $%(d)d$ questions, and a student chooses exactly one option for each question. How many ways are there to answer the whole test?",
     (4,), (3, 4, 5, 6), r"Each question"),
    (r"A signal board has $%(d)d$ different light bulbs, each of which has $%(k)d$ states, on or off. How many different signals can the board show (including the one with all bulbs off)?",
     (2,), (5, 6, 7, 8, 9, 10), r"Each bulb"),
    (r"There are $%(d)d$ customers, each choosing one of $%(k)d$ checkout counters; several customers may choose the same counter. How many ways are there for the $%(d)d$ customers to choose their counters?",
     range(3, 9), (3, 4), r"Each customer"),
    (r"There are $%(d)d$ squares in a row. Each square is painted with one of $%(k)d$ given colors, and squares may have the same color. How many ways are there to paint them?",
     range(3, 6), (4, 5), r"Each square"),
    (r"The code of a box is a sequence of $%(d)d$ symbols, each taken from $%(k)d$ given symbols, with repetition allowed. How many different codes can be set?",
     range(4, 10), (3, 4), r"Each symbol"),
]


def _kieu_lap(mau):
    de, ds_k, ds_d, ten = mau
    k, d = random.choice(list(ds_k)), random.choice(ds_d)
    kq = k ** d
    giai = (r"%s is one step, and there are $%d$ steps to be done one after another, so the multiplication rule is used." % (ten, d)
            + XD8 + r"Every step has $%d$ ways." % k
            + XD8 + r"Hence the result is $%d^{%d} = %d$." % (k, d, kq))
    return de % {"k": k, "d": d}, kq, [(d ** k, 5), (k * d, 6), (calculate_permutations(k, d), 7), kq + k], giai


def L10_C8_B23_TH128_SA_A_01(socau):
    """Số cách chọn theo quy tắc nhân - các công đoạn có số cách như nhau (được lặp lại), sáu tình huống.

    CLAUDE 29/12/2026: thêm tình huống (trước chỉ có một) - co Lan duyet lai.
    """
    return _cau8(socau, [lambda m=m: _kieu_lap(m) for m in TH128_LAP], 2)


# (đề, tên ba tầng)
TH129_BA_TANG = [
    (r"A restaurant has $%d$ appetizers, $%d$ main courses and $%d$ desserts. A customer draws a tree diagram to choose a meal of three dishes, one of each kind, in the order appetizer, main course, dessert.",
     [r"appetizers", r"main courses", r"desserts"]),
    (r"Vy has $%d$ hats, $%d$ shirts and $%d$ pairs of shoes. She draws a tree diagram to find all outfits, choosing a hat, then a shirt, then shoes.",
     [r"hats", r"shirts", r"shoes"]),
    (r"There are $%d$ roads from $A$ to $B$, $%d$ roads from $B$ to $C$ and $%d$ roads from $C$ to $D$. Nam draws a tree diagram to find all the ways to go from $A$ through $B$, then $C$, to $D$.",
     [r"roads from $A$ to $B$", r"roads from $B$ to $C$", r"roads from $C$ to $D$"]),
    (r"A phone model comes in $%d$ colors, $%d$ storage sizes and $%d$ kinds of free case. A salesperson draws a tree diagram to list the options, by color, then storage, then case.",
     [r"colors", r"storage sizes", r"cases"]),
    (r"Class 10A holds a summer camp and chooses one of $%d$ morning games, then one of $%d$ afternoon games, then one of $%d$ campfire acts. The class president draws a tree diagram to list the choices.",
     [r"morning games", r"afternoon games", r"campfire acts"]),
]


def _kieu_cay_ba_tang(mau):
    de, ten = mau
    a, b, c = random.randint(2, 4), random.randint(2, 4), random.randint(2, 3)
    giai = (r"The tree diagram has three levels for the three choices: the first level has $%d$ branches (%s); each of them splits into $%d$ branches (%s); each new branch splits into $%d$ branches (%s)."
            % (a, ten[0], b, ten[1], c, ten[2]) + XD8)
    if random.random() < 0.7:
        kq, hoi = a * b * c, r" How many branches are there at the last level of the tree diagram?"
        giai += r"Hence the number of branches at the last level is $%d\cdot %d\cdot %d = %d$." % (a, b, c, kq)
        nhieu = [(a + b + c, 1), (a * b + c, 2), (a + b * c, 2), kq + a]
    else:
        kq, hoi = a * b, r" How many branches are there at the second level of the tree diagram?"
        giai += r"Hence the number of branches at the second level is $%d\cdot %d = %d$." % (a, b, kq)
        nhieu = [(a + b, 1), (b, 3), (a * b * c, 4), kq + 1]
    return de % (a, b, c) + hoi, kq, nhieu, giai


def _kieu_cay_dung_som():
    """Tung đồng xu tới khi được mặt ngửa hoặc đủ n lần: sơ đồ hình cây không đều."""
    n = random.randint(3, 6)
    de = random.choice([
        r"An tosses a coin repeatedly and stops as soon as heads appears or after $%d$ tosses. Using a tree diagram, find how many possible sequences of results there are.",
        r"In a game, a player tosses a coin at most $%d$ times and stops as soon as heads appears. Using a tree diagram, count the possible sequences of results."]) % n
    giai = (r"On the tree diagram, a branch $N$ (heads) stops, and only a branch $S$ (tails) splits into two more branches."
            + XD8 + r"Stopping at the first, second, \ldots, or toss number $%d$ because heads appears: $%d$ possibilities." % (n, n)
            + XD8 + r"All $%d$ tosses are tails: $1$ possibility." % n
            + XD8 + r"Hence there are $%d + 1 = %d$ possibilities." % (n, n + 1))
    return de, n + 1, [(2 ** n, 5), (n, 6), 2 * n], giai


def _kieu_cay_thang_hai_van():
    """Thắng trước hai ván: sơ đồ hình cây có 6 nhánh kết thúc."""
    x, y = random.sample(["Hung", "Ha", "Tuan", "Minh", "Dung", "Linh"], 2)
    mon = random.choice([r"chess", r"badminton", r"table tennis"])
    de = (r"%s and %s play a match of %s in which every game has a winner; the first to win $2$ games wins the match and the match stops. Using a tree diagram, find how many different courses the match can take (a course is the sequence of winners of the games)."
          % (x, y, mon))
    giai = (r"Let $a$ denote a game won by %s and $b$ a game won by %s. Following the branches of the tree diagram and stopping when a letter appears twice, we get the courses: $aa$; $aba$; $abb$; $baa$; $bab$; $bb$."
            % (x, y) + XD8 + r"Hence there are $6$ courses.")
    return de, 6, [(8, 5), (4, 6), (3, 6), (5, 6)], giai


def _kieu_cay_hinh():
    """Đọc sơ đồ hình cây cho sẵn, các nhánh tầng hai không đều."""
    br = random.choice([[1, 2, 3], [2, 1, 3], [3, 1, 2], [3, 2, 1], [2, 3, 2], [3, 2, 3], [2, 2, 1], [1, 3, 3], [3, 1, 3], [2, 4], [4, 3], [3, 4], [4, 2]])
    kq, y, la, giua = sum(br), 0.0, [], []
    for i, m in enumerate(br):
        ds = [y - 0.5 * j for j in range(m)]
        y = ds[-1] - 0.8
        giua.append((ds[0] + ds[-1]) / 2)
        la += [(i, v) for v in ds]
    y0 = (giua[0] + giua[-1]) / 2
    hinh = [r"\begin{tikzpicture}[>=stealth, scale=1]"]
    for i, v in enumerate(giua):
        hinh.append(r"\draw (0,%.2f) -- (1.6,%.2f);" % (y0, v))
    for i, v in la:
        hinh.append(r"\draw (1.6,%.2f) -- (3.2,%.2f);" % (giua[i], v))
        hinh.append(r"\fill (3.2,%.2f) circle (1.3pt) node[right] {$T$};" % v)
    for i, v in enumerate(giua):
        hinh.append(r"\fill (1.6,%.2f) circle (1.5pt) node[above] {$B_{%d}$};" % (v, i + 1))
    hinh.append(r"\fill (0,%.2f) circle (1.5pt) node[left] {$N$};" % y0)
    hinh.append(r"\end{tikzpicture}")
    so = len(br)
    de = random.choice([
        r"An goes from home $N$ to school $T$ and must pass through exactly one of $%d$ bus stops. The tree diagram in the figure shows all possible routes, each branch being a road. In how many ways can An go from home to school?",
        r"A courier goes from the warehouse $N$ to the shop $T$ and must stop at exactly one of $%d$ transfer points. The tree diagram in the figure shows all possible routes, each branch being a road. In how many ways can he go from $N$ to $T$?"]) % so
    giai = (r"Each route from $N$ to $T$ corresponds to one last branch of the tree diagram."
            + XD8 + r"The numbers of last branches from the points $%s$ are respectively $%s$." % ("$, $".join("B_{%d}" % (i + 1) for i in range(so)), "$, $".join(str(m) for m in br))
            + XD8 + r"Hence the number of routes is $%s = %d$." % (_cong_chuoi(br), kq))
    return de, kq, [(kq + so, 7), (so * max(br), 8), (math.prod(br), 9), (so, 4), kq + 1], giai, "\n".join(hinh)


def L10_C8_B23_TH129_MC_A_01(socau, dang=1):
    """Dùng sơ đồ hình cây đếm số kết quả: năm tình huống ba tầng, hai tình huống dừng sớm, một sơ đồ cho bằng hình.

    CLAUDE 29/12/2026: thêm tình huống (trước chỉ có một) - co Lan duyet lai.
    """
    return _cau8(socau, [lambda m=m: _kieu_cay_ba_tang(m) for m in TH129_BA_TANG]
                 + [_kieu_cay_dung_som, _kieu_cay_thang_hai_van, _kieu_cay_hinh, _kieu_cay_hinh], dang)


# (m + n).p : (đề, công việc của hai phương án đầu, công đoạn sau)
VD130_CONG_NHAN = [
    (r"To go from city $A$ to city $C$, one must pass through city $B$. From $A$ to $B$ there are $%d$ coach routes and $%d$ train routes; from $B$ to $C$ there are $%d$ coach routes. In how many ways can one go from $A$ to $C$?",
     r"going from $A$ to $B$ by coach or by train", r"going from $B$ to $C$"),
    (r"The menu of a restaurant has $%d$ rice dishes, $%d$ noodle dishes and $%d$ kinds of drink. Each meal consists of one main dish (rice or noodles) and one drink. How many ways are there to choose a meal?",
     r"choosing a rice dish or a noodle dish", r"choosing a drink"),
    (r"Lan has $%d$ blouses, $%d$ T-shirts and $%d$ pairs of trousers, all different. Each outfit consists of one top and one pair of trousers. How many ways are there for Lan to choose an outfit?",
     r"choosing a blouse or a T-shirt", r"choosing a pair of trousers"),
    (r"Each gift consists of a book or a toy, together with a card. The shop has $%d$ books, $%d$ toys and $%d$ card designs, all different. How many ways are there to choose a gift?",
     r"choosing a book or a toy", r"choosing a card design"),
    (r"A team has $%d$ students of class 10A, $%d$ students of class 10B and $%d$ students of class 10C. Two students are chosen for a contest, exactly one of whom is from class 10C. How many ways are there to choose?",
     r"choosing a student of class 10A or class 10B", r"choosing a student of class 10C"),
]
# m.n + p.q
VD130_NHAN_CONG = [
    (r"A customer can choose an outfit consisting of a shirt and trousers, or an outfit consisting of a dress and a belt. The shop has $%d$ kinds of shirt, $%d$ kinds of trousers, $%d$ kinds of dress and $%d$ kinds of belt. How many ways are there to choose an outfit?",
     r"of a shirt and trousers", r"of a dress and a belt"),
    (r"Vy goes from home to school either through the bookshop or through the park. There are $%d$ roads from home to the bookshop and $%d$ roads from the bookshop to school; there are $%d$ roads from home to the park and $%d$ roads from the park to school. In how many ways can Vy go from home to school?",
     r"through the bookshop", r"through the park"),
]
# ab + bc + ca
VD130_KHAC_LOAI = [
    r"On a shelf there are $%d$ Math books, $%d$ Literature books and $%d$ English books, all different. How many ways are there to choose two books of different subjects?",
    r"A debate club has $%d$ students in grade 10, $%d$ students in grade 11 and $%d$ students in grade 12. How many ways are there to choose two students of different grades to form a team?",
]


def _kieu_cong_nhan(mau):
    de, viec1, viec2 = mau
    (m, n), p = random.sample(range(2, 8), 2), random.randint(3, 8)
    kq = (m + n) * p
    giai = (r"First step, %s: by the addition rule there are $%d + %d = %d$ ways." % (viec1, m, n, m + n)
            + XD8 + r"Second step, %s: $%d$ ways." % (viec2, p)
            + XD8 + r"By the multiplication rule, the number of ways is $%d\cdot %d = %d$." % (m + n, p, kq))
    return de % (m, n, p), kq, [(m + n + p, 1), (m * n * p, 2), (m * p + n, 3), (m + n * p, 3)], giai


def _kieu_nhan_cong(mau):
    de, t1, t2 = mau
    m, n, p, q = [random.randint(2, 7) for _ in range(4)]
    kq = m * n + p * q
    giai = (r"There are two options that do not overlap."
            + XD8 + r"$\bullet$ Option %s: by the multiplication rule there are $%d\cdot %d = %d$ ways." % (t1, m, n, m * n)
            + XD8 + r"$\bullet$ Option %s: by the multiplication rule there are $%d\cdot %d = %d$ ways." % (t2, p, q, p * q)
            + XD8 + r"By the addition rule, the number of ways is $%d + %d = %d$." % (m * n, p * q, kq))
    return de % (m, n, p, q), kq, [(m + n + p + q, 1), (m * n * p * q, 2), ((m + p) * (n + q), 3), kq + 2], giai


def _kieu_khac_loai(de):
    a, b, c = random.sample(range(3, 11), 3)
    kq = a * b + b * c + c * a
    giai = (r"Two elements of different kinds are of the first and second kinds, or the second and third kinds, or the third and first kinds."
            + XD8 + r"By the multiplication rule, the numbers of ways in these cases are respectively $%d\cdot %d = %d$; $%d\cdot %d = %d$; $%d\cdot %d = %d$."
            % (a, b, a * b, b, c, b * c, c, a, c * a)
            + XD8 + r"By the addition rule, the number of ways to choose is $%d + %d + %d = %d$." % (a * b, b * c, c * a, kq))
    return de % (a, b, c), kq, [(a * b * c, 2), (a + b + c, 1), (math.comb(a + b + c, 2), 4), (2 * kq, 5)], giai


def _kieu_dong_xu():
    """Ví dụ trong yêu cầu cần đạt: đếm khả năng xuất hiện mặt sấp, ngửa khi tung một số đồng xu."""
    n = random.randint(3, 8)
    if random.random() < 0.5:
        de = r"Toss $%d$ different coins at the same time. How many outcomes have at least one head?" % n
        kq, tru = 2 ** n - 1, 1
        noi = r"Exactly $1$ outcome has no heads: all tails."
    else:
        de = r"Toss $%d$ different coins at the same time. How many outcomes have both heads and tails?" % n
        kq, tru = 2 ** n - 2, 2
        noi = r"Exactly $2$ outcomes show only one kind of face: all tails or all heads."
    giai = (r"Each coin has $2$ possibilities (tails or heads), so by the multiplication rule there are $2^{%d} = %d$ outcomes in all." % (n, 2 ** n)
            + XD8 + noi + XD8 + r"Hence the required number is $%d - %d = %d$." % (2 ** n, tru, kq))
    return de, kq, [(2 ** n, 6), (2 * n, 7), (2 * n - tru, 7), 2 ** (n - 1)], giai


def _kieu_di_ve():
    m, n = random.sample(range(2, 8), 2)
    t = m + n
    de = (r"Between the mainland and an island there are $%d$ speedboat trips and $%d$ ferry trips, each running in both directions. Mr. Hai goes to the island and comes back, not using on the way back the trip he took going there. In how many ways can he choose the outward and return trips?"
          % (m, n))
    giai = (r"Going: by the addition rule there are $%d + %d = %d$ ways to choose a trip." % (m, n, t)
            + XD8 + r"Returning: the trip already taken is not used again, so there are $%d - 1 = %d$ ways." % (t, t - 1)
            + XD8 + r"By the multiplication rule, the number of ways is $%d\cdot %d = %d$." % (t, t - 1, t * (t - 1)))
    return de, t * (t - 1), [(t * t, 8), (m * n, 9), (2 * m * n, 9), (2 * t - 1, 1)], giai


def _kieu_ma_hai_do_dai():
    k = random.randint(4, 9)
    de = (r"The name of a type of component is a sequence of two or three characters, each taken from $%d$ given characters, with repetition allowed. How many different names are possible?" % k)
    a, b = k ** 2, k ** 3
    giai = (r"$\bullet$ Names of two characters: by the multiplication rule there are $%d^{2} = %d$ names." % (k, a)
            + XD8 + r"$\bullet$ Names of three characters: by the multiplication rule there are $%d^{3} = %d$ names." % (k, b)
            + XD8 + r"By the addition rule, there are $%d + %d = %d$ names." % (a, b, a + b))
    return de, a + b, [(k ** 5, 2), (5 * k, 7), (b, 9), k * (k - 1) + k * (k - 1) * (k - 2)], giai


def _kieu_to_mau_ke():
    k, d = random.randint(3, 6), random.randint(3, 5)
    kq = k * (k - 1) ** (d - 1)
    de = random.choice([
        r"A decorative strip consists of $%d$ consecutive cells. Each cell is painted with one of $%d$ colors so that adjacent cells have different colors. How many ways are there to paint it?",
        r"Along the school entrance there are $%d$ flower beds in a row. Each bed is planted with one of $%d$ kinds of flower so that adjacent beds have different kinds. How many ways are there to plant them?"]) % (d, k)
    giai = (r"The first position has $%d$ choices." % k
            + XD8 + r"Each next position must differ from the one just before it, so it has $%d - 1 = %d$ choices; there are $%d$ such positions." % (k, k - 1, d - 1)
            + XD8 + r"By the multiplication rule, the number of ways is $%d\cdot %d^{%d} = %d$." % (k, k - 1, d - 1, kq))
    return de, kq, [(k ** d, 4), k * (k - 1), (calculate_permutations(k, d), 11), ((k - 1) ** d, 12)], giai


def _cac_kieu_vd130():
    """Mười hai kiểu bài đếm thực tiễn phải phối hợp quy tắc cộng và quy tắc nhân; dùng chung cho MC_A và SA_A."""
    return ([lambda m=m: _kieu_cong_nhan(m) for m in VD130_CONG_NHAN] + [lambda m=m: _kieu_nhan_cong(m) for m in VD130_NHAN_CONG]
            + [lambda m=m: _kieu_khac_loai(m) for m in VD130_KHAC_LOAI]
            + [_kieu_dong_xu, _kieu_di_ve, _kieu_ma_hai_do_dai, _kieu_to_mau_ke])


def L10_C8_B23_VD130_MC_A_01(socau, dang=1):
    """Bài toán đếm thực tiễn dùng CẢ quy tắc cộng và quy tắc nhân (xem _cac_kieu_vd130).

    CLAUDE 29/12/2026: từ một tình huống thành mười ba kiểu - co Lan duyet lai.
    """
    return _cau8(socau, _cac_kieu_vd130(), dang)


# (đề, hỏi a, hỏi b, hỏi c, loại thứ nhất, loại thứ hai)
VD130_TL = [
    (r"A club has $%d$ boys and $%d$ girls, all distinct.",
     "Choose $1$ student of the club to attend a conference. How many ways are there to choose?",
     "Choose $2$ students, $1$ boy and $1$ girl, to attend a conference. How many ways are there to choose?",
     r"Choose $2$ students of the \textbf{same gender}. How many ways are there to choose?", r"boys", r"girls"),
    (r"A library has just received $%d$ science books and $%d$ literature books, all different.",
     r"Mai borrows $1$ of the new books. How many ways are there to choose?",
     r"Mai borrows $2$ books, $1$ science book and $1$ literature book. How many ways are there to choose?",
     r"Mai borrows $2$ books of the \textbf{same genre}. How many ways are there to choose?", r"science books", r"literature books"),
    (r"A shop displays $%d$ models of wooden chair and $%d$ models of plastic chair, all different.",
     r"Ms. Hanh orders $1$ model. How many ways are there to choose?",
     r"Ms. Hanh orders $2$ models, $1$ wooden and $1$ plastic. How many ways are there to choose?",
     r"Ms. Hanh orders $2$ different models of the \textbf{same material}. How many ways are there to choose?", r"wooden chair models", r"plastic chair models"),
    (r"The question bank of a contest has $%d$ history questions and $%d$ geography questions, all different.",
     r"The organizers take $1$ question from the bank. How many ways are there to choose?",
     r"The organizers take $2$ questions, $1$ on history and $1$ on geography. How many ways are there to choose?",
     r"The organizers take $2$ questions on the \textbf{same field}. How many ways are there to choose?", r"history questions", r"geography questions"),
    (r"A volunteer team has $%d$ members in grade 10 and $%d$ members in grade 11.",
     r"Choose $1$ member to be the captain. How many ways are there to choose?",
     r"Choose $2$ members, $1$ in grade 10 and $1$ in grade 11, to do a survey. How many ways are there to choose?",
     r"Choose $2$ members of the \textbf{same grade} to do a survey. How many ways are there to choose?", r"members in grade 10", r"members in grade 11"),
]


def L10_C8_B23_VD130_TL_A_01(socau, dong=1):
    """Tự luận: bài toán đếm có nội dung thực tiễn, năm bối cảnh.

    CLAUDE 29/12/2026: thêm bối cảnh (trước chỉ có một) - co Lan duyet lai.
    """
    xoay, da_co, cauTN = _xoay8(len(VD130_TL)), set(), ""
    while len(da_co) < socau:
        mau, hoi_a, hoi_b, hoi_c, l1, l2 = VD130_TL[next(xoay)]
        a, b = random.sample(range(8, 19), 2)
        debai = mau % (a, b)
        if debai in da_co:
            continue
        da_co.add(debai)
        t, ca, cb = a + b, math.comb(a, 2), math.comb(b, 2)
        giai_a = (r"There are two options that do not overlap: choosing one of the %s or one of the %s. By the addition rule, the number of ways is $%d + %d = %d$."
                  % (l1, l2, a, b, t))
        giai_b = (r"Two steps are required: choosing one of the %s, then one of the %s. By the multiplication rule, the number of ways is $%d\cdot %d = %d$."
                  % (l1, l2, a, b, a * b))
        giai_c = (r"There are two cases: choosing two of the %s, or choosing two of the %s." % (l1, l2)
                  + XD8 + r"The number of ways is $C_{%d}^{2} + C_{%d}^{2} = %d + %d = %d$." % (a, b, ca, cb, ca + cb)
                  + XD8 + r"Another way: from the number of ways to choose any $2$ elements, subtract the number of ways to choose one of each kind, which gives $C_{%d}^{2} - %d = %d - %d = %d$."
                  % (t, a * b, math.comb(t, 2), a * b, ca + cb))
        # Đúng hai ý: ý đầu là quy tắc cộng hoặc quy tắc nhân, ý sau phối hợp với tổ hợp
        y_dau = random.choice([(hoi_a, "%d" % t, giai_a), (hoi_b, "%d" % (a * b), giai_b)])
        cauTN += TL_answer_text(debai, [y_dau, (hoi_c, "%d" % (ca + cb), giai_c)], 0, 0, dong)
    return cauTN


# =====================================================================
# BÀI 24. HOÁN VỊ, CHỈNH HỢP, TỔ HỢP
# =====================================================================

# Ba dạng NHẬN BIẾT hoán vị / chỉnh hợp / tổ hợp (NB131/132/133).
# Cô Lan 29/12/2026: KHÔNG hỏi "bài toán nào là bài toán hoán vị"; phải hỏi CÔNG THỨC, hoặc cho số cụ thể mà phương án
# để nguyên 5!, A_5^3, C_5^3, KHÔNG tính ra. Mỗi ID có ba kiểu, chọn ngẫu nhiên: công thức với n, k;
# khái niệm với số cụ thể; tình huống đếm với số cụ thể.
CONG_THUC_PAC = {
    "P": [r"For a positive integer $n$, the number of permutations of $n$ elements is",
          r"Which of the following formulas gives the number of permutations of $n$ elements ($n \ge 1$)?",
          r"A set has $n$ elements ($n \ge 1$). Which of the following formulas gives the number of permutations of these $n$ elements?",
          r"The number of ways to arrange $n$ distinct elements ($n \ge 1$) in order is"],
    "A": [r"For $1 \le k \le n$, the number of $k$-permutations of $n$ elements is",
          r"Which of the following formulas gives the number of $k$-permutations of $n$ elements ($1 \le k \le n$)?",
          r"Let $k$, $n$ be positive integers with $k \le n$. Which of the following formulas gives the number $A_n^k$?",
          r"The number of ways to choose $k$ elements from $n$ distinct elements ($1 \le k \le n$) and then arrange them in order is"],
    "C": [r"For $0 \le k \le n$, the number of combinations of $k$ elements from $n$ elements is",
          r"Which of the following formulas gives the number of combinations of $k$ elements from $n$ elements ($0 \le k \le n$)?",
          r"Let $k$, $n$ be natural numbers with $k \le n$. Which of the following formulas gives the number $C_n^k$?",
          r"The number of subsets with $k$ elements of a set with $n$ elements ($0 \le k \le n$) is"],
}
KHAI_NIEM_PAC = {
    "P": [r"The number of permutations of $%(n)d$ elements is",
          r"How many permutations does a set of $%(n)d$ elements have?",
          r"Which of the following expressions is the number of permutations of $%(n)d$ elements?"],
    "A": [r"The number of permutations of $%(k)d$ elements taken from $%(n)d$ elements is",
          r"How many permutations of $%(k)d$ elements taken from $%(n)d$ elements are there?",
          r"Which of the following expressions is the number of permutations of $%(k)d$ elements taken from $%(n)d$ elements?"],
    "C": [r"The number of combinations of $%(k)d$ elements from $%(n)d$ elements is",
          r"A set has $%(n)d$ elements. How many subsets with $%(k)d$ elements does it have?",
          r"Which of the following expressions is the number of combinations of $%(k)d$ elements from $%(n)d$ elements?"],
}
# (tình huống, k cố định hoặc None)
TINH_HUONG_PAC = {
    "P": [(r"arrange $%(n)d$ students in a line", None),
          (r"arrange $%(n)d$ different books in a row on a shelf", None),
          (r"decide the order of presentation of $%(n)d$ groups of students", None),
          (r"seat $%(n)d$ people on $%(n)d$ chairs in a row, one person per chair", None),
          (r"decide the order of $%(n)d$ performances in a show", None)],
    "A": [(r"choose $%(k)d$ students from $%(n)d$ students and then arrange them in a row", None),
          (r"choose $%(k)d$ students from $%(n)d$ students to be the class president, the vice president and the treasurer, one position per student", 3),
          (r"award one gold medal and one silver medal to $%(k)d$ of $%(n)d$ athletes, one medal per athlete", 2),
          (r"form a number with $%(k)d$ distinct digits from $%(n)d$ distinct digits different from $0$", None),
          (r"put $%(k)d$ different flowers into $%(n)d$ different vases, at most one flower per vase", None)],
    "C": [(r"choose $%(k)d$ students from $%(n)d$ students to be on duty together", None),
          (r"choose $%(k)d$ books from $%(n)d$ different books to take home and read", None),
          (r"draw $%(k)d$ marbles at the same time from a box of $%(n)d$ pairwise distinct marbles", None),
          (r"choose $%(k)d$ members from $%(n)d$ members to join a volunteer team together", None),
          (r"choose $%(k)d$ dishes from a menu of $%(n)d$ different dishes", None)],
}
HOI_PAC = [r"The number of ways to %s is", r"How many ways are there to %s?", r"Which of the following expressions gives the number of ways to %s?"]


def _phuong_an_PAC(loai, n, k, kieu):
    """(đáp án, ứng viên nhiễu): các cặp (chuỗi LaTeX, giá trị). kieu 0: dùng kí hiệu; kieu 1: dùng giai thừa."""
    def gt(m):
        return math.factorial(m)
    c, a = calculate_coefficient(n, k), calculate_permutations(n, k)
    if loai == "P":
        return ((r"$%d!$" % n, gt(n)),
                [(loi(1, r"$%d!$" % (n - 1)), gt(n - 1)), (loi(2, r"$%d^{%d}$" % (n, n)), n ** n), (loi(2, r"$%d^{2}$" % n), n ** 2),
                 (loi(3, r"$2^{%d}$" % n), 2 ** n), (loi(4, r"$C_{%d}^{2}$" % n), calculate_coefficient(n, 2)),
                 (loi(4, r"$A_{%d}^{2}$" % n), calculate_permutations(n, 2)), (loi(4, r"$C_{%d}^{1}$" % n), n)])
    if kieu == 0:
        kh = {"A": (r"$A_{%d}^{%d}$" % (n, k), a), "C": (r"$C_{%d}^{%d}$" % (n, k), c)}
        khac = "C" if loai == "A" else "A"
        return kh[loai], [(loi(1, kh[khac][0]), kh[khac][1]), (loi(2, r"$%d!$" % n), gt(n)), (loi(2, r"$%d!$" % k), gt(k)),
                          (loi(3, r"$%d^{%d}$" % (n, k)), n ** k), (loi(3, r"$%d^{%d}$" % (k, n)), k ** n)]
    ps_a = (r"$\dfrac{%d!}{%d!}$" % (n, n - k), a)
    ps_c = (r"$\dfrac{%d!}{%d!\cdot %d!}$" % (n, k, n - k), c)
    dung, sai = (ps_a, ps_c) if loai == "A" else (ps_c, ps_a)
    return dung, [(loi(1, sai[0]), sai[1]), (loi(4, r"$\dfrac{%d!}{%d!}$" % (n, k)), gt(n) // gt(k)), (loi(5, r"$%d!$" % (n - k)), gt(n - k)),
                  (loi(5, r"$%d!\cdot %d!$" % (k, n - k)), gt(k) * gt(n - k)), (loi(2, r"$%d!$" % n), gt(n))]


CHU_PAC = {
    "P": (r"$n!$", [loi(1, r"$(n-1)!$"), loi(2, r"$n^{n}$"), loi(2, r"$n^{2}$"), loi(3, r"$2^{n}$"), loi(4, r"$n(n-1)$")]),
    "A": (r"$\dfrac{n!}{(n-k)!}$",
          [loi(1, r"$\dfrac{n!}{k!(n-k)!}$"), loi(4, r"$\dfrac{n!}{k!}$"), loi(5, r"$(n-k)!$"), loi(5, r"$k!(n-k)!$"), loi(3, r"$n^{k}$")]),
    "C": (r"$\dfrac{n!}{k!(n-k)!}$",
          [loi(1, r"$\dfrac{n!}{(n-k)!}$"), loi(4, r"$\dfrac{n!}{k!}$"), loi(5, r"$k!(n-k)!$"), loi(5, r"$\dfrac{(n-k)!}{k!}$"), loi(3, r"$n^{k}$")]),
}


def _nhan_biet_PAC(socau, dang, loai, ly_do, ket_luan):
    """Khung chung cho ba dạng nhận biết số hoán vị / chỉnh hợp / tổ hợp (không tính ra kết quả)."""
    da_co, cauTN = [], ""
    while len(da_co) < socau:
        kieu = random.choice(["cong_thuc", "khai_niem", "tinh_huong", "tinh_huong"])
        if kieu == "cong_thuc":
            debai = random.choice(CONG_THUC_PAC[loai])
            dung, nhieu = CHU_PAC[loai]
            nhieu = nhieu[:1] + random.sample(nhieu[1:], 2)
            giai = ly_do
        else:
            n = random.randint(4, 9) if loai == "P" else random.randint(5, 9)
            k = random.randint(2, n - 2)
            if kieu == "khai_niem":
                debai = random.choice(KHAI_NIEM_PAC[loai]) % {"n": n, "k": k}
            else:
                th, k_co_dinh = random.choice(TINH_HUONG_PAC[loai])
                k = k_co_dinh or k
                debai = random.choice(HOI_PAC) % (th % {"n": n, "k": k})
            (dung, gia_tri), ung_vien = _phuong_an_PAC(loai, n, k, random.randint(0, 1))
            nhieu, da_dung = [], [gia_tri]
            for x, v in ung_vien[:1] + random.sample(ung_vien[1:], len(ung_vien) - 1):
                if v not in da_dung and len(nhieu) < 3:        # khác giá trị thì mới chắc chắn là phương án sai
                    nhieu.append(x)
                    da_dung.append(v)
            giai = ly_do + "\\\\\n" + ket_luan % {"n": n, "k": k, "dung": dung}
        if debai in da_co:
            continue
        da_co.append(debai)
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C8_B24_NB131_MC_A_01(socau, dang=1):
    """Nhận biết số hoán vị: công thức hoặc biểu thức n! với số cụ thể, không tính ra."""
    return _nhan_biet_PAC(
        socau, dang, "P",
        r"Each arrangement of \textbf{all} $n$ elements in order is a permutation; the number of permutations is $P_n = n!$.",
        r"Here $n = %(n)d$, so the result is %(dung)s.")


def L10_C8_B24_NB132_MC_A_01(socau, dang=1):
    """Nhận biết số chỉnh hợp: công thức hoặc biểu thức với số cụ thể, không tính ra."""
    return _nhan_biet_PAC(
        socau, dang, "A",
        r"Each way of taking $k$ elements from $n$ elements and then \textbf{ordering} them is a $k$-permutation of $n$ elements; their number is $A_n^k = \dfrac{n!}{(n-k)!}$.",
        r"Here the order matters, $n = %(n)d$, $k = %(k)d$, so the result is %(dung)s.")


def L10_C8_B24_NB133_MC_A_01(socau, dang=1):
    """Nhận biết số tổ hợp: công thức hoặc biểu thức với số cụ thể, không tính ra."""
    return _nhan_biet_PAC(
        socau, dang, "C",
        r"Each way of taking $k$ elements from $n$ elements \textbf{without} regard to order is a combination of $k$ elements from $n$ elements; the number of combinations is $C_n^k = \dfrac{n!}{k!(n-k)!}$.",
        r"Here the order does not matter, $n = %(n)d$, $k = %(k)d$, so the result is %(dung)s.")


def _ky_hieu_PAC(loai, n, k):
    if loai == "P":
        return "$P_{%d}$" % n
    if loai == "A":
        return "$A_{%d}^{%d}$" % (n, k)
    return "$C_{%d}^{%d}$" % (n, k)


def _tinh_PAC(loai, n, k):
    if loai == "P":
        return _hv(n)
    if loai == "A":
        return calculate_permutations(n, k)
    return calculate_coefficient(n, k)


def L10_C8_B24_TH134_MC_A_01(socau, dang=1):
    """Tính số hoán vị, chỉnh hợp, tổ hợp bằng công thức.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        loai = random.choice(["P", "A", "C"])
        n = random.randint(5, 8)
        k = random.randint(2, n - 2)
        v = (loai, n, k)
        if v not in gt:
            gt.append(v)

    cauTN = ""
    for loai, n, k in gt:
        kq = _tinh_PAC(loai, n, k)
        # nhiễu: các giá trị LÁNG GIỀNG mà học sinh hay nhầm sang
        ung_vien = [(_tinh_PAC("A", n, k), {"C": 1, "P": 3}.get(loai)), (_tinh_PAC("C", n, k), {"A": 2, "P": 3}.get(loai)),
                    (_tinh_PAC("P", k, k), 5 if loai == "P" else 3), (_tinh_PAC("A", n, n - k), {"A": 4, "P": 3}.get(loai)),
                    _tinh_PAC("C", n, n - k) + 1]
        gia_tri, ma = _ma8(kq, ung_vien)
        nhieu = [_gan8(x, ma, "$%d$") for x in _ba_nhieu8(
            kq, gia_tri, buoc=lambda t: kq + 3 * t)]
        if loai == "P":
            ct = r"$P_{%d} = %d! = %d$" % (n, n, kq)
            nhac = r"$P_n = n!$"
        elif loai == "A":
            ct = (r"$A_{%d}^{%d} = \dfrac{%d!}{\left(%d - %d\right)!} "
                  r"= \dfrac{%d!}{%d!} = %d$" % (n, k, n, n, k, n, n - k, kq))
            nhac = r"$A_n^k = \dfrac{n!}{(n-k)!}$"
        else:
            ct = (r"$C_{%d}^{%d} = \dfrac{%d!}{%d!\left(%d - %d\right)!} = %d$"
                  % (n, k, n, k, n, k, kq))
            nhac = r"$C_n^k = \dfrac{n!}{k!(n-k)!}$"

        debai = "What is the value of %s?" % _ky_hieu_PAC(loai, n, k)
        giai = "Apply the formula for %s:" % nhac + "\\\\\n" + ct + "."
        cauTN += MC_SA_answer_text(debai, "$%d$" % kq, nhieu, giai, 0, 0, dang)
    return cauTN


@sa_bon_ki_tu
def L10_C8_B24_TH134_SA_A_01(socau):
    """Giá trị của biểu thức chứa hoán vị, chỉnh hợp, tổ hợp.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        n = random.randint(5, 9)
        k = random.randint(2, n - 2)
        if (n, k) not in gt:
            gt.append((n, k))

    cau = ""
    for n, k in gt:
        a = calculate_permutations(n, k)
        c = calculate_coefficient(n, k)
        kq = a + c
        debai = ("Compute the value of the expression $M = A_{%d}^{%d} + C_{%d}^{%d}$."
                 % (n, k, n, k))
        giai = (r"$A_{%d}^{%d} = \dfrac{%d!}{%d!} = %d$." % (n, k, n, n - k, a) +
                "\\\\\n"
                r"$C_{%d}^{%d} = \dfrac{%d!}{%d!\cdot %d!} = %d$."
                % (n, k, n, k, n - k, c) +
                "\\\\\nHence $M = %d + %d = %d$." % (a, c, kq))
        gia_tri, ma = _ma8(kq, [(a - c, 80), (a * c, 6), (a, 7), (c, 7)])
        nhieu = [_gan8(x, ma) for x in _ba_nhieu8(kq, gia_tri, buoc=lambda t: kq + 11 * t)]
        cau += MC_SA_answer_const(debai, kq, nhieu, giai, 0, 0, 2)
    return cau


def _mtct(socau, dang, loai, ten, nhac):
    """Khung chung cho ba dạng tính bằng máy tính cầm tay.

    Số liệu cố ý lấy lớn để bấm tay không xuể - đúng tinh thần
    "tính bằng máy tính cầm tay" của Mapping.
    """
    gt = []
    while len(gt) < socau:
        if loai == "P":
            n, k = random.randint(7, 13), 0
        else:
            n = random.randint(11, 16)
            k = random.randint(3, 6)
        if (n, k) not in gt or len(gt) >= 7:          # hoán vị chỉ có 7 bộ số, hết thì cho lặp (tránh treo)
            gt.append((n, k))

    cauTN = ""
    for n, k in gt:
        kq = _tinh_PAC(loai, n, k)
        if loai == "P":
            ung_vien = [(_hv(n - 1), 1), (n * n, 2), kq // 2]
        else:
            ung_vien = [(_tinh_PAC("C" if loai == "A" else "A", n, k), 1), (_hv(n), 2), kq // 2]
        gia_tri, ma = _ma8(kq, ung_vien)
        nhieu = [_gan8(x, ma, "$%d$") for x in _ba_nhieu8(
            kq, gia_tri, buoc=lambda t: kq + 13 * t)]
        debai = ("Using a handheld calculator, compute %s. What is the result?"
                 % _ky_hieu_PAC(loai, n, k))
        giai = ("On a handheld calculator, %s" % nhac + "\\\\\n" +
                "Result: %s $= %d$." % (_ky_hieu_PAC(loai, n, k), kq))
        cauTN += MC_SA_answer_text(debai, "$%d$" % kq, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C8_B24_TH135_MC_A_01(socau, dang=1):
    """Tính số hoán vị bằng máy tính cầm tay.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    return _mtct(socau, dang, "P", "permutation",
                 r"enter the number $n$ and then press the $x!$ key (you may have to press \texttt{SHIFT} first), since $P_n = n!$.")


def L10_C8_B24_TH136_MC_A_01(socau, dang=1):
    """Tính số chỉnh hợp bằng máy tính cầm tay.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    return _mtct(socau, dang, "A", "k-permutation",
                 "enter $n$, press the $nPr$ key, and then enter $k$.")


def L10_C8_B24_TH137_MC_A_01(socau, dang=1):
    """Tính số tổ hợp bằng máy tính cầm tay.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    return _mtct(socau, dang, "C", "combination",
                 "enter $n$, press the $nCr$ key, and then enter $k$.")


# (loại, đề nhận %(n)d, %(k)d; k cố định hoặc None; lí do)
VD138_PAC = [
    ("A", r"A club has $%(n)d$ members. We need to choose $%(k)d$ of them for $%(k)d$ \textbf{different} positions in the club. How many ways are there?", None,
     r"The positions are different, so order matters."),
    ("A", r"There are $%(n)d$ athletes in a race, and no two finish at the same time. In how many ways can the gold, silver and bronze medals be awarded to the first three finishers?", 3,
     r"The three medals are different, so order matters."),
    ("A", r"A school has $%(n)d$ teachers available to supervise an exam. We need to assign $%(k)d$ teachers to $%(k)d$ different rooms, one teacher per room. How many assignments are there?", None,
     r"The rooms are different, so order matters."),
    ("A", r"There are $%(n)d$ students eligible for gifts. The organizers give $%(k)d$ \textbf{different} gifts to $%(k)d$ students, one gift each. How many ways are there to give the gifts?", None,
     r"The gifts are different, so order matters."),
    ("A", r"A coach chooses $%(k)d$ of $%(n)d$ athletes and sets their running order for a relay team. How many ways are there?", 4,
     r"Different running orders give different ways, so order matters."),
    ("C", r"A club has $%(n)d$ members. We need to choose $%(k)d$ of them to join a volunteer team. How many ways are there?", None,
     r"The members of the team have the same role, so order does not matter."),
    ("C", r"There are $%(n)d$ students eligible for gifts. The organizers give $%(k)d$ \textbf{identical} gifts to $%(k)d$ students, one gift each. How many ways are there to give the gifts?", None,
     r"The gifts are identical, so we only choose the students who receive them; order does not matter."),
    ("C", r"In an oral test, each student draws $%(k)d$ questions at the same time from a box of $%(n)d$ different questions. How many outcomes are possible?", None,
     r"The questions are drawn at the same time, so order does not matter."),
    ("C", r"A shop has $%(n)d$ kinds of fruit. Ms. Thu chooses $%(k)d$ different kinds to put in a gift basket. How many ways are there to choose?", None,
     r"The chosen kinds of fruit have the same role, so order does not matter."),
    ("P", r"Assign $%(n)d$ runners to $%(n)d$ different lanes, one runner per lane. How many ways are there?", None,
     r"Each assignment is an ordering of all the runners."),
    ("P", r"A company interviews $%(n)d$ applicants one after another in a morning. How many ways are there to order the interviews?", None,
     r"Each arrangement is an ordering of all the applicants."),
]


def _kieu_PAC(mau):
    loai, de, k, ly_do = mau
    n = random.randint(5, 8) if loai == "P" else random.randint(8, 15)
    k = k or random.choice([3, 4])
    a, c = calculate_permutations(n, k), calculate_coefficient(n, k)
    if loai == "P":
        kq, ket = _hv(n), r"The number of ways is the number of permutations of $%d$ elements: $P_{%d} = %d! = %d$." % (n, n, n, _hv(n))
        nhieu = [(_hv(n - 1), 6), (n * n, 3), (2 ** n, 3), n * (n + 1) // 2]
    elif loai == "A":
        kq, ket = a, r"The number of ways is the number of arrangements of $%d$ out of $%d$ elements: $A_{%d}^{%d} = %d$." % (k, n, n, k, a)
        nhieu = [(c, 1), (n ** k, 3), (n * k, 4), _hv(k)]
    else:
        kq, ket = c, r"The number of ways is the number of combinations of $%d$ out of $%d$ elements: $C_{%d}^{%d} = %d$." % (k, n, n, k, c)
        nhieu = [(a, 2), (n ** k, 3), (n * k, 4), _hv(k)]
    return de % {"n": n, "k": k}, kq, nhieu, ly_do + XD8 + ket


def L10_C8_B24_VD138_MC_A_01(socau, dang=1):
    """Bài toán đếm thực tiễn dùng hoán vị, chỉnh hợp, tổ hợp: mười một tình huống.

    CLAUDE 29/12/2026: thêm tình huống (trước chỉ có hai) - co Lan duyet lai.
    """
    return _cau8(socau, [lambda m=m: _kieu_PAC(m) for m in VD138_PAC], dang)


# (đề; tên hai phần tử đặc biệt; hỏi b; hỏi c kiểu 1; hỏi c kiểu 2)
VD138_XEP = [
    (r"Arrange $%d$ students, including An and Binh, in a row. The students are all distinct.", r"An and Binh",
     r"How many ways are there to arrange them so that An and Binh \textbf{stand next to each other}?",
     r"How many ways are there to arrange them so that An and Binh \textbf{do not stand next to each other}?",
     r"In how many arrangements do An and Binh stand at the \textbf{two ends of the row}?"),
    (r"Lan's family has $%d$ people, including her grandfather and grandmother, who stand in a row to take a photo.", r"the grandfather and grandmother",
     r"In how many arrangements do the grandfather and grandmother \textbf{stand next to each other}?",
     r"In how many arrangements do the grandfather and grandmother \textbf{not stand next to each other}?",
     r"In how many arrangements do the grandfather and grandmother stand at the \textbf{two ends of the row}?"),
    (r"Arrange $%d$ different books, including one Math book and one Computer Science book, in a row on a shelf.", r"the Math book and the Computer Science book",
     r"In how many arrangements are the Math book and the Computer Science book \textbf{next to each other}?",
     r"In how many arrangements are the Math book and the Computer Science book \textbf{not next to each other}?",
     r"In how many arrangements are the Math book and the Computer Science book at the \textbf{two ends of the row}?"),
    (r"A show has $%d$ different acts, exactly two of which are dances. The organizers set the order of the acts.", r"the two dances",
     r"In how many arrangements are the two dances \textbf{performed consecutively}?",
     r"In how many arrangements are the two dances \textbf{not performed consecutively}?",
     r"In how many arrangements do dances both \textbf{open and close} the show?"),
    (r"A car park has $%d$ adjacent spaces in a row. Park $%d$ different cars, exactly two of which are red, in those spaces, one car per space.", r"the two red cars",
     r"In how many arrangements are the two red cars \textbf{next to each other}?",
     r"In how many arrangements are the two red cars \textbf{not next to each other}?",
     r"In how many arrangements are the two red cars in the \textbf{two outermost spaces}?"),
]


def L10_C8_B24_VD138_TL_A_01(socau, dong=1):
    """Tự luận: bài toán xếp thứ tự có điều kiện ràng buộc, năm bối cảnh.

    Hai phần tử phải đứng cạnh nhau - cách làm "buộc thành một khối" là cách chuẩn của SGK lớp 10, chỉ dùng hoán vị.
    CLAUDE 29/12/2026: thêm bối cảnh và câu hỏi "ở hai đầu" - co Lan duyet lai.
    """
    xoay, da_co, cauTN, thu = _xoay8(len(VD138_XEP)), set(), "", 0
    while len(da_co) < socau:
        mau, hai, hoi_b, hoi_c1, hoi_c2 = VD138_XEP[next(xoay)]
        n, thu = random.randint(5, 8), thu + 1
        debai = mau % ((n,) * mau.count("%d"))
        if debai in da_co and thu < 200:                 # hết đề khác nhau thì mới cho lặp
            continue
        da_co.add(debai if debai not in da_co else debai + str(thu))
        tong, ke = _hv(n), 2 * _hv(n - 1)
        giai_a = (r"Each arrangement is a permutation of $%d$ elements." % n
                  + XD8 + r"The number of arrangements is $P_{%d} = %d! = %d$." % (n, n, tong))
        giai_b = (r"Treat %s as one block. Then we order $%d$ objects (the block and the $%d$ remaining objects), which gives $%d! = %d$ ways."
                  % (hai, n - 1, n - 2, n - 1, _hv(n - 1))
                  + XD8 + r"Within the block, the two positions can be swapped, giving $2$ ways."
                  + XD8 + r"Hence the number of arrangements is $%d\cdot 2 = %d$." % (_hv(n - 1), ke))
        giai_c1 = (r"From the total number of arrangements, subtract those of the opposite case (next to each other, $2\cdot %d! = %d$ ways):" % (n - 1, ke)
                   + XD8 + r"$%d - %d = %d$ ways." % (tong, ke, tong - ke))
        kq_c2 = 2 * _hv(n - 2)
        giai_c2 = (r"Place %s in the two outermost positions: $2$ ways." % hai
                   + XD8 + r"Arrange the $%d$ remaining objects in the middle positions: $%d! = %d$ ways." % (n - 2, n - 2, _hv(n - 2))
                   + XD8 + r"By the multiplication rule, the number of arrangements is $2\cdot %d = %d$." % (_hv(n - 2), kq_c2))
        # Đúng hai ý mỗi câu; ý sau không cần lời giải của ý đã bỏ
        y_a, y_b = ("How many ways are there to arrange them?", "%d" % tong, giai_a), (hoi_b, "%d" % ke, giai_b)
        hai_y = random.choice([[y_a, y_b], [y_a, (hoi_c2, "%d" % kq_c2, giai_c2)],
                               [y_b, (hoi_c1, "%d" % (tong - ke), r"The total number of arrangements is $%d! = %d$." % (n, tong) + XD8 + giai_c1)]])
        cauTN += TL_answer_text(debai, hai_y, 0, 0, dong)
    return cauTN


# =====================================================================
# BÀI 25. NHỊ THỨC NEWTON
# Lớp 10 CHỈ học n = 4 và n = 5 (SGK KNTT), không dùng n tổng quát.
# =====================================================================

def _da_thuc(hs):
    r"""Viết đa thức $\sum hs[k]\,x^{n-k}$ thành LaTeX, n = len(hs) - 1."""
    n = len(hs) - 1
    cac_hang = []
    for k, c in enumerate(hs):
        mu = n - k
        if c == 0:
            continue
        if mu == 0:
            bien = ""
        elif mu == 1:
            bien = "x"
        else:
            bien = "x^{%d}" % mu
        if bien and abs(c) == 1:
            he_so = "" if c > 0 else "-"
        else:
            he_so = "%d" % c
        hang = he_so + bien
        if not cac_hang:
            cac_hang.append(hang)
        elif c > 0:
            cac_hang.append("+ " + hang)
        else:
            cac_hang.append("- " + hang.lstrip("-"))
    return "$" + " ".join(cac_hang) + "$"


def _khai_trien(socau, dang, n):
    """Khung chung cho hai dạng khai triển nhị thức, n = 4 hoặc n = 5."""
    gt = []
    while len(gt) < socau:
        a = random.choice([2, 3, 4, 5, -2, -3, -4, -5])
        if a not in gt or len(gt) >= 8:               # có 8 giá trị, hết thì cho lặp
            gt.append(a)

    cauTN = ""
    for a in gt:
        dung_hs = [calculate_coefficient(n, k) * a ** k for k in range(n + 1)]
        sai1 = [calculate_coefficient(n, k) * a for k in range(n + 1)]
        sai2 = [a ** k for k in range(n + 1)]
        sai3 = [(-1) ** k * calculate_coefficient(n, k) * a ** k
                for k in range(n + 1)]
        dung = _da_thuc(dung_hs)
        nhieu = _ba_nhieu8(dung, [loi(1, _da_thuc(sai1)), loi(2, _da_thuc(sai2)),
                                  loi(3, _da_thuc(sai3))],
                           buoc=lambda t: _da_thuc(
                               [calculate_coefficient(n, k) * a ** k + t
                                for k in range(n + 1)]))

        dau = "+" if a > 0 else "-"
        debai = (r"Which of the following is the result of expanding $\left(x %s %d\right)^{%d}$ by the binomial theorem?" % (dau, abs(a), n))

        cac_dong = []
        for k in range(n + 1):
            cac_dong.append(
                r"$C_{%d}^{%d}\,x^{%d}\cdot\left(%d\right)^{%d} = %d x^{%d}$"
                % (n, k, n - k, a, k, dung_hs[k], n - k))
        giai = ("The binomial theorem:\\\\\n$\\left(x + a\\right)^{%d} = C_{%d}^{0}x^{%d} + C_{%d}^{1}x^{%d}a + \\ldots + C_{%d}^{%d}a^{%d}$, with $a = %d$." % (n, n, n, n, n - 1, n, n, n, a) +
                "\\\\\n" + ";\\\\\n".join(cac_dong) + "." +
                "\\\\\nAdding them up gives %s." % dung)
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C8_B25_TH139_MC_A_01(socau, dang=1):
    """Khai triển nhị thức Newton với n = 4.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    return _khai_trien(socau, dang, 4)


def L10_C8_B25_TH140_MC_A_01(socau, dang=1):
    """Khai triển nhị thức Newton với n = 5.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    return _khai_trien(socau, dang, 5)


def _he_so_mot_nhi_thuc(socau, n):
    """Khung chung: hệ số của x^k trong khai triển (a + bx)^n."""
    gt = []
    while len(gt) < socau:
        a = random.randint(1, 3)
        b = random.choice([2, 3, -2, -3])
        k = random.randint(1, n - 1)
        v = (a, b, k)
        if v not in gt:
            gt.append(v)

    cau = ""
    for a, b, k in gt:
        kq = calculate_coefficient(n, k) * a ** (n - k) * b ** k
        dau = "+" if b > 0 else "-"
        debai = (r"Find the coefficient of $x^{%d}$ in the expansion of $\left(%d %s %dx\right)^{%d}$."
                 % (k, a, dau, abs(b), n))
        giai = (r"The general term of the expansion of $\left(a + bx\right)^{%d}$ is $C_{%d}^{k}\,a^{%d-k}\,\left(bx\right)^{k}$, with $a = %d$, $b = %d$."
                % (n, n, n, a, b) +
                "\\\\\nThe term containing $x^{%d}$ corresponds to $k = %d$:" % (k, k) +
                "\\\\\n"
                r"$C_{%d}^{%d}\cdot %d^{%d}\cdot\left(%d\right)^{%d} = %d$."
                % (n, k, a, n - k, b, k, kq) +
                "\\\\\nHence the required coefficient is $%d$." % kq)
        gia_tri, ma = _ma8(kq, [(calculate_coefficient(n, k) * a ** k * b ** (n - k), 4),
                                (calculate_coefficient(n, k) * b ** k, 5),
                                (a ** (n - k) * b ** k, 2),
                                (-kq, 3)])
        nhieu = [_gan8(x, ma) for x in _ba_nhieu8(kq, gia_tri, buoc=lambda t: kq + 7 * t)]
        cau += MC_SA_answer_const(debai, kq, nhieu, giai, 0, 0, 2)
    return cau


def L10_C8_B25_TH139_SA_A_01(socau):
    """Hệ số trong khai triển với n = 4.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    return _he_so_mot_nhi_thuc(socau, 4)


@sa_bon_ki_tu
def L10_C8_B25_TH140_SA_A_01(socau):
    """Hệ số trong khai triển với n = 5.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    return _he_so_mot_nhi_thuc(socau, 5)


def _ng8(x):
    """Số nguyên, có ngoặc khi âm (để viết luỹ thừa, tích)."""
    return "%d" % x if x >= 0 else r"\left(%d\right)" % x


def _nt8(c, d, bien="x"):
    """Nhị thức c + d.x viết gọn: 1 - 2x, 3 + x."""
    return "%d %s %s%s" % (c, "+" if d > 0 else "-", "" if abs(d) == 1 else abs(d), bien)


def _hs8(c, d, n):
    """Hệ số của x^0, x^1, ..., x^n trong khai triển (c + dx)^n."""
    return [math.comb(n, k) * c ** (n - k) * d ** k for k in range(n + 1)]


def _cong_dau(ds):
    """Tổng các số nguyên, số âm có ngoặc: 1 + (-8) + 24."""
    return " + ".join("%d" % x if x >= 0 or i == 0 else r"\left(%d\right)" % x for i, x in enumerate(ds))


def _luy8(k, bien="x"):
    return bien if k == 1 else "%s^{%d}" % (bien, k)


def _kieu_tong_hai_nhi_thuc():
    a, b, k = random.choice([1, 2, 3, -1, -2]), random.choice([1, 2, 3, -1, -2]), random.choice([2, 3])
    dau = random.choice(["+", "-"])
    p, q = math.comb(4, k) * a ** k, math.comb(5, k) * b ** k
    kq = p + q if dau == "+" else p - q
    de = (r"Find the coefficient of $x^{%d}$ in the expansion of $P(x) = \left(%s\right)^{4} %s \left(%s\right)^{5}$."
          % (k, _nt8(1, a), dau, _nt8(1, b)))
    giai = (r"The coefficient of $x^{%d}$ in $\left(%s\right)^{4}$ is $C_{4}^{%d}\cdot %s^{%d} = %d$." % (k, _nt8(1, a), k, _ng8(a), k, p)
            + XD8 + r"The coefficient of $x^{%d}$ in $\left(%s\right)^{5}$ is $C_{5}^{%d}\cdot %s^{%d} = %d$." % (k, _nt8(1, b), k, _ng8(b), k, q)
            + XD8 + r"Hence the required coefficient is $%d %s %s = %d$." % (p, dau, _ng8(q), kq))
    return de, kq, [(p - q if dau == "+" else p + q, 80), (p, 2), (q, 2), p * q], giai


def _kieu_nhan_nhi_thuc():
    c, d = random.choice([1, 2, 3, 4]), random.choice([1, 2, -1, 3, -2])
    a, n = random.choice([1, 2, -1, -2, 3]), random.choice([4, 5])
    k = random.randint(2, 3)
    h = _hs8(1, a, n)
    kq = c * h[k] + d * h[k - 1]
    de = (r"Find the coefficient of $x^{%d}$ in the expansion of $P(x) = \left(%s\right)\left(%s\right)^{%d}$." % (k, _nt8(c, d), _nt8(1, a), n))
    giai = (r"In the expansion of $\left(%s\right)^{%d}$, the coefficient of $x^{%d}$ is $C_{%d}^{%d}\cdot %s^{%d} = %d$ and the coefficient of $%s$ is $C_{%d}^{%d}\cdot %s^{%d} = %d$."
            % (_nt8(1, a), n, k, n, k, _ng8(a), k, h[k], _luy8(k - 1), n, k - 1, _ng8(a), k - 1, h[k - 1])
            + XD8 + r"The term in $x^{%d}$ of $P(x)$ comes from multiplying $%d$ by the term in $x^{%d}$ and multiplying $%s$ by the term in $%s$."
            % (k, c, k, _nt8(0, d)[2:].replace(" ", "").lstrip("+"), _luy8(k - 1))
            + XD8 + r"Hence the required coefficient is $%d\cdot %s + %s\cdot %s = %d$." % (c, _ng8(h[k]), _ng8(d), _ng8(h[k - 1]), kq))
    return de, kq, [(c * h[k], 4), (c * h[k] - d * h[k - 1], 80), (d * h[k] + c * h[k - 1], 5), h[k]], giai


def _kieu_tim_a():
    n, k, a = random.choice([4, 5]), random.choice([2, 3]), random.randint(2, 6)
    c = math.comb(n, k)
    N = c * a ** k
    de = (r"The coefficient of $x^{%d}$ in the expansion of $\left(1 + ax\right)^{%d}$ is $%d$, where $a$ is a positive real number. Find $a$." % (k, n, N))
    giai = (r"The coefficient of $x^{%d}$ in the expansion is $C_{%d}^{%d}\cdot a^{%d} = %da^{%d}$." % (k, n, k, k, c, k)
            + XD8 + r"We have $%da^{%d} = %d$, so $a^{%d} = %d$. Since $a > 0$, $a = %d$." % (c, k, N, k, a ** k, a))
    return de, a, [(a ** k, 6), a + 1, a - 1, c], giai


def _kieu_x_binh():
    n, a, b = random.choice([4, 5]), random.choice([1, 2, 3]), random.choice([2, 3, -1, -2])
    j = random.randint(1, n - 1)
    kq = math.comb(n, j) * a ** j * b ** (n - j)
    trong = "%sx^{2} %s %d" % ("" if a == 1 else a, "+" if b > 0 else "-", abs(b))
    de = r"Find the coefficient of $x^{%d}$ in the expansion of $\left(%s\right)^{%d}$." % (2 * j, trong, n)
    giai = (r"The term in $x^{%d}$ is the term in $\left(x^{2}\right)^{%d}$, which is $C_{%d}^{%d}\left(%sx^{2}\right)^{%d}\cdot %s^{%d}$."
            % (2 * j, j, n, j, "" if a == 1 else a, j, _ng8(b), n - j)
            + XD8 + r"Hence the required coefficient is $%d\cdot %d\cdot %s = %d$." % (math.comb(n, j), a ** j, _ng8(b ** (n - j)), kq))
    return de, kq, [(math.comb(n, j), 7), (math.comb(n, j) * a ** (n - j) * b ** j, 8), (a ** j * b ** (n - j), 1), (-kq, 80)], giai


def _kieu_tong_he_so():
    n, c, d = random.choice([4, 5]), random.choice([1, 2, 3]), random.choice([1, 2, 3, -2, -4, -5])
    if c + d in (0, 1):
        c += 2
    if c == d == 1:
        d = 2
    kq = (c + d) ** n
    de = r"Find the sum of all the coefficients in the expansion of $\left(%s\right)^{%d}$." % (_nt8(c, d), n)
    giai = (r"The expansion has the form $a_0 + a_1x + \cdots + a_{%d}x^{%d}$, so the sum of the coefficients $a_0 + a_1 + \cdots + a_{%d}$ is the value of the expression at $x = 1$." % (n, n, n)
            + XD8 + r"Substituting $x = 1$, the required sum is $\left(%s\right)^{%d} = %s^{%d} = %d$." % (_nt8(c, d, "").rstrip() if abs(d) != 1 else "%d %s 1" % (c, "+" if d > 0 else "-"), n, _ng8(c + d), n, kq))
    return de, kq, [((c - d) ** n, 9), (2 ** n, 10), (c ** n + d ** n, 11), ((c + d) * n, 12)], giai


VD141_KIEU = [_kieu_tong_hai_nhi_thuc, _kieu_nhan_nhi_thuc, _kieu_tim_a, _kieu_x_binh, _kieu_tong_he_so]


def L10_C8_B25_VD141_MC_A_01(socau, dang=1):
    """Tìm hệ số, tổng các hệ số trong khai triển nhị thức Newton (n = 4, n = 5): năm kiểu bài VD141_KIEU.

    CLAUDE 29/12/2026: thêm kiểu bài (trước chỉ có tổng hai nhị thức) - co Lan duyet lai.
    """
    return _cau8(socau, VD141_KIEU, dang)


def L10_C8_B25_VD141_SA_A_01(socau):
    """Trả lời ngắn, cùng năm kiểu bài VD141_KIEU với VD141_MC_A.

    CLAUDE 29/12/2026: thêm kiểu bài (trước chỉ có tổng các hệ số) - co Lan duyet lai.
    """
    return _cau8(socau, VD141_KIEU, 2)


# =====================================================================
# CÂU ĐÚNG/SAI - bốn ý phải TĂNG DẦN mức độ NB, TH, VD, VDC
# =====================================================================

class _Lai8(Exception):                    # bộ số không cho đủ phát biểu khác nhau: chọn bộ số khác
    pass


def _y8(cac_menh_de):
    """Một ý Đúng/Sai. Mỗi phần tử: (khuôn có %s, giá trị đúng, các giá trị sai, giải thích, mã năng lực của phát biểu).
    Giá trị sai viết (giá trị, mã lỗi NN) thì HS cho là đúng sẽ được ghi mã đó; không có mã thì ghi .00.
    Trả về ít nhất 4 phát biểu đúng và 4 phát biểu sai, đôi một khác nhau, giá trị sai khác giá trị đúng."""
    dung, sai, da = [], [], set()
    for khuon, gt, ds_sai, ly_do, mnl in cac_menh_de:
        gia_tri, ma = _ma8(gt, ds_sai)
        for v in [gt] + gia_tri:
            p = khuon % v if "%s" in khuon else khuon.replace("%%", "%")
            if p in da:
                continue
            da.add(p)
            if v == gt:
                dung.append((y_dung(mnl, r"{\True %s}" % p), r"True. " + ly_do))
            else:
                sai.append((y_sai(mnl, ma.get(v, 0), r"{%s}" % p), r"False. " + ly_do))
    if len(dung) < 4 or len(sai) < 4:
        raise _Lai8()
    return dung + sai


# Mỗi bối cảnh: câu dẫn và các việc cần đếm (hai nhóm: a phần tử loại một, b phần tử loại hai)
TF8_BOI_CANH = [
    {"de": r"A group has $%d$ boys and $%d$ girls, all distinct.",
     "xep": r"arrange all the students of the group in a line", "chon2": r"choose any $2$ students of the group",
     "thutu": r"choose $2$ students, one as group leader and one as deputy leader", "chon3": r"choose any $3$ students of the group",
     "mot": r"choose $1$ student of the group", "hai1": r"choose $2$ boys", "hai2": r"choose $2$ girls",
     "moi": r"choose $2$ students, $1$ boy and $1$ girl", "d21": r"choose $3$ students, $2$ boys and $1$ girl",
     "d12": r"choose $3$ students, $1$ boy and $2$ girls", "khac": r"choose $2$ students of different genders, one as group leader and one as deputy leader",
     "cung": r"choose $2$ students of the same gender", "it1": r"choose $3$ students including at least $1$ girl",
     "ca2": r"choose $3$ students including both boys and girls", "lien": r"arrange all the students of the group in a line so that the girls stand together"},
    {"de": r"Mai has $%d$ Math books and $%d$ Literature books, all different.",
     "xep": r"arrange all the books in a row on a shelf", "chon2": r"choose any $2$ books to take away",
     "thutu": r"choose $2$ books, one for An and one for Binh", "chon3": r"choose any $3$ books to take away",
     "mot": r"choose $1$ book to read", "hai1": r"choose $2$ Math books", "hai2": r"choose $2$ Literature books",
     "moi": r"choose $2$ books, $1$ Math and $1$ Literature", "d21": r"choose $3$ books, $2$ Math and $1$ Literature",
     "d12": r"choose $3$ books, $1$ Math and $2$ Literature", "khac": r"choose $2$ books of different subjects, one for An and one for Binh",
     "cung": r"choose $2$ books of the same subject", "it1": r"choose $3$ books including at least $1$ Literature book",
     "ca2": r"choose $3$ books including both Math and Literature", "lien": r"arrange all the books in a row on a shelf so that the Literature books are together"},
    {"de": r"The social work team of an office has $%d$ members of the technical department and $%d$ members of the sales department.",
     "xep": r"arrange all the members of the team in a row", "chon2": r"send any $2$ members of the team on a survey together",
     "thutu": r"send $2$ members, one to commune $A$ and one to commune $B$", "chon3": r"send any $3$ members of the team on a survey together",
     "mot": r"send $1$ member of the team on a survey", "hai1": r"send $2$ members of the technical department on a survey together", "hai2": r"send $2$ members of the sales department on a survey together",
     "moi": r"send $2$ members, $1$ technical and $1$ sales, on a survey together",
     "d21": r"send $3$ members, $2$ technical and $1$ sales, on a survey together",
     "d12": r"send $3$ members, $1$ technical and $2$ sales, on a survey together",
     "khac": r"send $2$ members of different departments, one to commune $A$ and one to commune $B$",
     "cung": r"send $2$ members of the same department on a survey", "it1": r"send $3$ members on a survey including at least $1$ from the sales department",
     "ca2": r"send $3$ members on a survey including people from both departments", "lien": r"arrange all the members of the team in a row so that the sales people stand together"},
    {"de": r"A tank has $%d$ goldfish and $%d$ guppies, all distinct. The seller takes fish out of the tank.",
     "xep": r"take out the fish one by one until the tank is empty", "chon2": r"take out any $2$ fish at the same time",
     "thutu": r"take out $2$ fish, putting one in a china bowl and one in a glass bowl", "chon3": r"take out any $3$ fish at the same time",
     "mot": r"take out $1$ fish", "hai1": r"take out $2$ goldfish at the same time", "hai2": r"take out $2$ guppies at the same time",
     "moi": r"take out $2$ fish at the same time, $1$ goldfish and $1$ guppy", "d21": r"take out $3$ fish at the same time, $2$ goldfish and $1$ guppy",
     "d12": r"take out $3$ fish at the same time, $1$ goldfish and $2$ guppies", "khac": r"take out $2$ fish of different kinds, putting one in a china bowl and one in a glass bowl",
     "cung": r"take out $2$ fish of the same kind at the same time", "it1": r"take out $3$ fish at the same time including at least $1$ guppy",
     "ca2": r"take out $3$ fish at the same time including both kinds", "lien": r"take out the fish one by one until the tank is empty so that the guppies are taken consecutively"},
]


def L10_C8_TF_A_01(socau, socot=1):
    """Đúng/Sai - quy tắc đếm; hoán vị, chỉnh hợp, tổ hợp. Bốn bối cảnh; mỗi ý ít nhất 4 phát biểu đúng, 4 phát biểu sai.

    CLAUDE 29/12/2026: thêm bối cảnh và phát biểu (trước mỗi ý chỉ có 1 đúng, 1 sai) - co Lan duyet lai.
    """
    C, A = calculate_coefficient, calculate_permutations
    xoay, da_co, cauTF = _xoay8(len(TF8_BOI_CANH)), set(), ""
    while len(da_co) < socau:
        bc = TF8_BOI_CANH[next(xoay)]
        a, b = random.sample(range(4, 10), 2)
        n = a + b
        debai = bc["de"] % (a, b)
        if debai in da_co:
            continue

        def cau(viec):                                   # khuôn phát biểu "Số cách ... là $...$"
            return r"The number of ways to " + bc[viec] + r" is $%s$"
        try:
            ds_abcd = [
                # a) NB - nhận ra công thức, biểu thức chưa tính
                _y8([
                    (cau("xep"), "%d!" % n, [("%d^{2}" % n, 2), ("%d! + %d!" % (a, b), 5), (r"%d!\cdot %d!" % (a, b), 5)],
                     r"Each way is an ordering of all $%d$ elements, so the number of ways is $%d!$." % (n, n), "L10_C8_B24_NB131"),
                    (cau("chon2"), "C_{%d}^{2}" % n, [("A_{%d}^{2}" % n, 1), ("2!", 2)],
                     r"Order does not matter, so each way is a combination of $2$ out of $%d$ elements, and the number of ways is $C_{%d}^{2}$." % (n, n), "L10_C8_B24_NB133"),
                    (cau("thutu"), "A_{%d}^{2}" % n, [("C_{%d}^{2}" % n, 1), ("%d!" % n, 2)],
                     r"The two roles are different, so order matters; each way is an arrangement of $2$ out of $%d$ elements, and the number of ways is $A_{%d}^{2}$." % (n, n), "L10_C8_B24_NB132"),
                    (cau("chon3"), "C_{%d}^{3}" % n, [("A_{%d}^{3}" % n, 1), ("3!", 2)],
                     r"Order does not matter, so each way is a combination of $3$ out of $%d$ elements, and the number of ways is $C_{%d}^{3}$." % (n, n), "L10_C8_B24_NB133"),
                    (cau("mot"), "%d + %d" % (a, b), [(r"%d\cdot %d" % (a, b), 1)],
                     r"We choose from the first kind or from the second kind, so the addition rule is used and the number of ways is $%d + %d$." % (a, b), "L10_C8_B23_NB125"),
                ]),
                # b) TH - thay số vào đúng một công thức
                _y8([
                    (cau("chon2"), C(n, 2), [(A(n, 2), 2), (2 * n, 4)], r"The number of ways is $C_{%d}^{2} = %d$ (order does not matter)." % (n, C(n, 2)), "L10_C8_B24_TH138"),
                    (cau("thutu"), A(n, 2), [(C(n, 2), 1), (n * n, 3)], r"The number of ways is $A_{%d}^{2} = %d\cdot %d = %d$ (order matters)." % (n, n, n - 1, A(n, 2)), "L10_C8_B24_TH138"),
                    (cau("chon3"), C(n, 3), [(A(n, 3), 2), (3 * n, 4)], r"The number of ways is $C_{%d}^{3} = %d$ (order does not matter)." % (n, C(n, 3)), "L10_C8_B24_TH138"),
                    (cau("hai1"), C(a, 2), [(A(a, 2), 2), (2 * a, 4)], r"The number of ways is $C_{%d}^{2} = %d$ (order does not matter)." % (a, C(a, 2)), "L10_C8_B24_TH138"),
                    (cau("hai2"), C(b, 2), [(A(b, 2), 2), (2 * b, 4)], r"The number of ways is $C_{%d}^{2} = %d$ (order does not matter)." % (b, C(b, 2)), "L10_C8_B24_TH138"),
                ]),
                # c) VD - phối hợp quy tắc nhân với tổ hợp
                _y8([
                    (cau("moi"), a * b, [(a + b, 7), (C(n, 2), 8)], r"By the multiplication rule, the number of ways is $%d\cdot %d = %d$." % (a, b, a * b), "L10_C8_B24_VD138"),
                    (cau("d21"), C(a, 2) * b, [(C(a, 2) + b, 7), (A(a, 2) * b, 2)],
                     r"By the multiplication rule, the number of ways is $C_{%d}^{2}\cdot %d = %d\cdot %d = %d$." % (a, b, C(a, 2), b, C(a, 2) * b), "L10_C8_B24_VD138"),
                    (cau("d12"), a * C(b, 2), [(a + C(b, 2), 7), (a * A(b, 2), 2)],
                     r"By the multiplication rule, the number of ways is $%d\cdot C_{%d}^{2} = %d\cdot %d = %d$." % (a, b, a, C(b, 2), a * C(b, 2)), "L10_C8_B24_VD138"),
                    (cau("khac"), 2 * a * b, [(a * b, 21), (A(n, 2), 8)],
                     r"Choosing one element of each kind gives $%d\cdot %d = %d$ ways, and assigning the two roles gives $2$ ways, so the number of ways is $%d\cdot 2 = %d$." % (a, b, a * b, a * b, 2 * a * b), "L10_C8_B24_VD138"),
                ]),
                # d) VDC - chia trường hợp, dùng phần bù, ghép khối
                _y8([
                    (cau("cung"), C(a, 2) + C(b, 2), [(C(n, 2), 8), (C(a, 2) * C(b, 2), 22), (a * b, 23)],
                     r"Both of the first kind or both of the second kind: $C_{%d}^{2} + C_{%d}^{2} = %d + %d = %d$ ways." % (a, b, C(a, 2), C(b, 2), C(a, 2) + C(b, 2)), "L10_C8_B24_VDC138"),
                    (cau("it1"), C(n, 3) - C(a, 3), [(C(n, 3), 8), (b * C(n - 1, 2), 9), (C(a, 3), 11)],
                     r"From all the ways, subtract those with no element of the second kind: $C_{%d}^{3} - C_{%d}^{3} = %d - %d = %d$ ways." % (n, a, C(n, 3), C(a, 3), C(n, 3) - C(a, 3)), "L10_C8_B24_VDC138"),
                    (cau("ca2"), C(n, 3) - C(a, 3) - C(b, 3), [(C(n, 3) - C(a, 3), 12), a * b, (a * b * (n - 2), 9)],
                     r"From all the ways, subtract those with only one kind: $C_{%d}^{3} - C_{%d}^{3} - C_{%d}^{3} = %d - %d - %d = %d$ ways."
                     % (n, a, b, C(n, 3), C(a, 3), C(b, 3), C(n, 3) - C(a, 3) - C(b, 3)), "L10_C8_B24_VDC138"),
                    (cau("lien"), r"%d!\cdot %d!" % (a + 1, b), [(r"%d!\cdot %d!" % (a, b), 24), (r"%d!" % (a + 1), 5)],
                     r"Treat the $%d$ elements of the second kind as one block. Ordering the block together with the $%d$ remaining elements gives $%d!$ ways, and ordering within the block gives $%d!$ ways, so the number of ways is $%d!\cdot %d!$."
                     % (b, a, a + 1, b, a + 1, b), "L10_C8_B24_VDC138"),
                ]),
            ]
        except _Lai8:
            continue
        da_co.add(debai)
        cauTF += TF_baitoan_du(debai, ds_abcd, 0, 0, socot)
    return cauTF


def L10_C8_TF_B_01(socau, socot=1):
    """Đúng/Sai - nhị thức Newton (c + dx)^n với n = 4, n = 5. Mỗi ý ít nhất 4 phát biểu đúng, 4 phát biểu sai.

    Dựa trên bài K10_8_DS_1_TH của cô Lan. CLAUDE 28/09/2026 xếp lại bốn ý theo thang NB - TH - VD - VDC;
    29/12/2026 mở rộng nhị thức và thêm phát biểu (trước mỗi ý chỉ có 1 đúng, 1 sai) - co Lan duyet lai.
    """
    da_co, cauTF = set(), ""
    while len(da_co) < socau:
        n, c, d = random.choice([4, 5]), random.choice([1, 2, 3]), random.choice([1, 2, 3, -1, -2, -3])
        k = random.randint(2, n - 1)
        if (n, c, d) in da_co or (c == 1 and abs(d) == 1) or c + d == 0:
            continue
        h, dv = _hs8(c, d, n), {1: "", -1: "-"}.get(d, "%d" % d)
        i, j = sorted(random.sample(range(2, n + 1), 2))
        S, S2 = sum(h), sum((-1) ** t * h[t] for t in range(n + 1))
        chan, le = sum(h[0::2]), sum(h[1::2])
        m = random.choice([1, 2])
        nhan = h[k - 1] + m * h[k]
        khai = r"$a_0 + a_1x + \cdots + a_{%d}x^{%d}$" % (n, n)
        debai = r"Consider the binomial expansion of $\left(%s\right)^{%d}$." % (_nt8(c, d), n)
        lon, be = (i, j) if h[i] > h[j] else (j, i)
        if h[i] == h[j]:
            continue
        try:
            ds_abcd = [
                # a) NB - số số hạng, bậc, dạng của số hạng tổng quát
                _y8([
                    (r"This expansion has $%s$ terms", n + 1, [(n, 6), n - 1, 2 * n], r"An expansion with exponent $%d$ has $%d + 1 = %d$ terms." % (n, n, n + 1), "L10_C8_B25_NB%d" % (135 + n)),
                    (r"The largest exponent of $x$ in the expansion is $%s$", n, [(n + 1, 6), n - 1], r"The powers of $x$ in the expansion run from $x^{0}$ to $x^{%d}$." % n, "L10_C8_B25_NB%d" % (135 + n)),
                    (r"The term in $x^{%d}$ of the expansion is $%%s$" % k, r"C_{%d}^{%d}\cdot %d^{%d}\cdot \left(%sx\right)^{%d}" % (n, k, c, n - k, dv, k),
                     [(r"C_{%d}^{%d}\cdot %d^{%d}\cdot \left(%sx\right)^{%d}" % (n, k, c, k, dv, k), 4)] if n != 2 * k and c > 1 else [(r"A_{%d}^{%d}\cdot %d^{%d}\cdot \left(%sx\right)^{%d}" % (n, k, c, n - k, dv, k), 10)],
                     r"The term in $x^{%d}$ is $C_{%d}^{%d}\cdot %d^{%d}\cdot \left(%sx\right)^{%d}$." % (k, n, k, c, n - k, dv, k), "L10_C8_B25_NB%d" % (135 + n)),
                    (r"The term without $x$ in the expansion is $%s$", "%d^{%d}" % (c, n), [(r"%d\cdot %d" % (n, c), 11), "0"],
                     r"The term without $x$ is $C_{%d}^{0}\cdot %d^{%d} = %d^{%d}$." % (n, c, n, c, n), "L10_C8_B25_NB%d" % (135 + n)),
                ]),
                # b) TH - thay số vào công thức, tính một hệ số
                _y8([
                    (r"The coefficient of $x^{%d}$ in the expansion is $%%s$" % k, h[k], [(math.comb(n, k), 5), (-h[k], 3), (c ** (n - k) * d ** k, 2)],
                     r"The coefficient of $x^{%d}$ is $C_{%d}^{%d}\cdot %d^{%d}\cdot %s^{%d} = %d$." % (k, n, k, c, n - k, _ng8(d), k, h[k]), "L10_C8_B25_TH%d" % (135 + n)),
                    (r"The coefficient of $x$ in the expansion is $%s$", h[1], [(n, 5), (-h[1], 3), c * d], r"The coefficient of $x$ is $C_{%d}^{1}\cdot %d^{%d}\cdot %s = %d$." % (n, c, n - 1, _ng8(d), h[1]), "L10_C8_B25_TH%d" % (135 + n)),
                    (r"The coefficient of $x^{%d}$ in the expansion is $%%s$" % n, h[n], [(d, 1), (-h[n], 3), (n * d, 11)], r"The coefficient of $x^{%d}$ is $C_{%d}^{%d}\cdot %s^{%d} = %d$." % (n, n, n, _ng8(d), n, h[n]), "L10_C8_B25_TH%d" % (135 + n)),
                    (r"The constant term of the expansion is $%s$", h[0], [(n * c, 11), 0, h[0] + 1], r"The constant term is $C_{%d}^{0}\cdot %d^{%d} = %d$." % (n, c, n, h[0]), "L10_C8_B25_TH%d" % (135 + n)),
                ]),
                # c) VD - tính hai hệ số trở lên rồi so sánh, cộng, trừ
                _y8([
                    (r"The sum of the constant term and the coefficient of $x$ is $%s$", h[0] + h[1], [(h[0] - h[1], 80), (c + n * d, 11)], r"The constant term is $%d$, the coefficient of $x$ is $%d$, and their sum is $%d$." % (h[0], h[1], h[0] + h[1]), "L10_C8_B25_VD%d" % (135 + n)),
                    (r"The coefficient of $x^{%d}$ minus the coefficient of $x$ equals $%%s$" % k, h[k] - h[1], [(h[k] + h[1], 80), (h[1] - h[k], 80)],
                     r"The coefficient of $x^{%d}$ is $%d$, the coefficient of $x$ is $%d$, and the difference is $%d$." % (k, h[k], h[1], h[k] - h[1]), "L10_C8_B25_VD%d" % (135 + n)),
                    (r"In the expansion, the coefficient of $x^{%s}$", "%d}$ is greater than the coefficient of $x^{%d" % (lon, be), [("%d}$ is greater than the coefficient of $x^{%d" % (be, lon), 12), ("%d}$ is equal to the coefficient of $x^{%d" % (lon, be), 12)],
                     r"The coefficient of $x^{%d}$ is $%d$ and the coefficient of $x^{%d}$ is $%d$." % (lon, h[lon], be, h[be]), "L10_C8_B25_VD%d" % (135 + n)),
                    (r"The sum of the constant term and the coefficient of $x^{%d}$ is $%%s$" % n, h[0] + h[n], [(S, 13), (h[0] - h[n], 80)], r"The constant term is $%d$, the coefficient of $x^{%d}$ is $%d$, and their sum is $%d$." % (h[0], n, h[n], h[0] + h[n]), "L10_C8_B25_VD%d" % (135 + n)),
                ] + ([
                    (r"The expansion has exactly $%s$ negative coefficients", sum(x < 0 for x in h), [(0, 14), 1, (n, 14)], r"The coefficients are respectively $%s$." % "$; $".join("%d" % x for x in h), "L10_C8_B25_VD%d" % (135 + n)),
                ] if d < 0 else [])),
                # d) VDC - thay giá trị đặc biệt của x, nhân thêm đa thức
                _y8([
                    (r"The sum of all the coefficients of the expansion is $%s$", S, [(c ** n + d ** n, 11), (S2, 9), (2 ** n, 10)], r"Write the expansion as " + khai + r". Substituting $x = 1$ gives the sum of the coefficients, $%s^{%d} = %d$." % (_ng8(c + d), n, S), "L10_C8_B25_VDC141"),
                    (r"The sum of the coefficients of the even powers of $x$ (including the constant term) is $%s$", chan, [(le, 13), (S, 3)],
                     r"Write the expansion as " + khai + r". Substituting $x = 1$ and $x = -1$ and adding, the required sum is $\dfrac{%d + %s}{2} = %d$." % (S, _ng8(S2), chan), "L10_C8_B25_VDC141"),
                    (r"The sum of the coefficients of the odd powers of $x$ is $%s$", le, [(chan, 13), (S, 3)],
                     r"Write the expansion as " + khai + r". Substituting $x = 1$ and $x = -1$ and subtracting, the required sum is $\dfrac{%d - %s}{2} = %d$." % (S, _ng8(S2), le), "L10_C8_B25_VDC141"),
                    (r"The coefficient of $x^{%d}$ in the expansion of $(x + %d)\left(%s\right)^{%d}$ is $%%s$" % (k, m, _nt8(c, d), n), nhan, [(m * h[k], 4), (h[k] + m * h[k - 1], 5)],
                     r"Multiply $x$ by the term in $%s$ and $%d$ by the term in $x^{%d}$; the required coefficient is $%d + %d\cdot %s = %d$." % (_luy8(k - 1), m, k, h[k - 1], m, _ng8(h[k]), nhan), "L10_C8_B25_VDC141"),
                ]),
            ]
        except _Lai8:
            continue
        da_co.add((n, c, d))
        cauTF += TF_baitoan_du(debai, ds_abcd, 0, 0, socot)
    return cauTF


# ---------------------------------------------------------------------
# Ba dạng bổ sung: bộ chọn câu cần TRẢ LỜI NGẮN cho VD130, VD138 và
# TỰ LUẬN cho VD141, nhưng Mapping chưa khai nên đề hệ số 1 bị thiếu câu.
# CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
# ---------------------------------------------------------------------

def L10_C8_B23_VD130_SA_A_01(socau):
    """Trả lời ngắn, cùng các kiểu bài với VD130_MC_A (xem _cac_kieu_vd130).

    CLAUDE 29/12/2026: từ một tình huống thành mười ba kiểu - co Lan duyet lai.
    """
    return _cau8(socau, _cac_kieu_vd130(), 2)


# (hỏi "đúng %(i)d loại một và %(j)d loại hai", hỏi "ít nhất một loại hai", hỏi "có cả hai loại", loại một, loại hai); nhóm có %(s)d phần tử
VD138_NHOM = [
    (r"A group has $%(a)d$ boys and $%(b)d$ girls. A team of $%(s)d$ students consisting of \textbf{$%(i)d$ boys and $%(j)d$ girls} is to be chosen. How many ways are there to choose?",
     r"A group has $%(a)d$ boys and $%(b)d$ girls. A team of $%(s)d$ students including \textbf{at least one girl} is to be chosen. How many ways are there to choose?",
     r"A group has $%(a)d$ boys and $%(b)d$ girls. A team of $%(s)d$ students including \textbf{both boys and girls} is to be chosen. How many ways are there to choose?",
     r"boys", r"girls"),
    (r"A box has $%(a)d$ blue marbles and $%(b)d$ yellow marbles, all different. How many ways are there to take $%(s)d$ marbles at the same time, \textbf{$%(i)d$ blue and $%(j)d$ yellow}?",
     r"A box has $%(a)d$ blue marbles and $%(b)d$ yellow marbles, all different. How many ways are there to take $%(s)d$ marbles at the same time including \textbf{at least one yellow marble}?",
     r"A box has $%(a)d$ blue marbles and $%(b)d$ yellow marbles, all different. How many ways are there to take $%(s)d$ marbles at the same time of \textbf{both colors}?",
     r"blue marbles", r"yellow marbles"),
    (r"A hospital department has $%(a)d$ doctors and $%(b)d$ nurses. How many ways are there to form a team of $%(s)d$ people consisting of \textbf{$%(i)d$ doctors and $%(j)d$ nurses}?",
     r"A hospital department has $%(a)d$ doctors and $%(b)d$ nurses. How many ways are there to form a team of $%(s)d$ people including \textbf{at least one nurse}?",
     r"A hospital department has $%(a)d$ doctors and $%(b)d$ nurses. How many ways are there to form a team of $%(s)d$ people including \textbf{both doctors and nurses}?",
     r"doctors", r"nurses"),
    (r"A question bank has $%(a)d$ theory questions and $%(b)d$ exercises. How many ways are there to choose $%(s)d$ questions for a test consisting of \textbf{$%(i)d$ theory questions and $%(j)d$ exercises}, regardless of their order?",
     r"A question bank has $%(a)d$ theory questions and $%(b)d$ exercises. How many ways are there to choose $%(s)d$ questions for a test including \textbf{at least one exercise}, regardless of their order?",
     r"A question bank has $%(a)d$ theory questions and $%(b)d$ exercises. How many ways are there to choose $%(s)d$ questions for a test including \textbf{both theory questions and exercises}, regardless of their order?",
     r"theory questions", r"exercises"),
    (r"A flower shop has $%(a)d$ roses and $%(b)d$ lilies left, all different. How many ways are there to choose a bunch of $%(s)d$ flowers consisting of \textbf{$%(i)d$ roses and $%(j)d$ lilies}?",
     r"A flower shop has $%(a)d$ roses and $%(b)d$ lilies left, all different. How many ways are there to choose a bunch of $%(s)d$ flowers including \textbf{at least one lily}?",
     r"A flower shop has $%(a)d$ roses and $%(b)d$ lilies left, all different. How many ways are there to choose a bunch of $%(s)d$ flowers including \textbf{both kinds of flower}?",
     r"roses", r"lilies"),
]


def _kieu_nhom(mau, hoi):
    l1, l2 = mau[3], mau[4]
    a, b, s = random.randint(5, 10), random.randint(4, 9), random.choice([3, 4])
    i = random.randint(1, s - 1)
    j = s - i
    C = calculate_coefficient
    tat = C(a + b, s)
    if hoi == 0:
        kq = C(a, i) * C(b, j)
        giai = (r"The chosen elements have the same role, so combinations are used."
                + XD8 + r"Choosing $%d$ of the %s: $C_{%d}^{%d} = %d$ ways. Choosing $%d$ of the %s: $C_{%d}^{%d} = %d$ ways."
                % (i, l1, a, i, C(a, i), j, l2, b, j, C(b, j))
                + XD8 + r"By the multiplication rule, the number of ways to choose is $%d\cdot %d = %d$." % (C(a, i), C(b, j), kq))
        nhieu = [(C(a, i) + C(b, j), 7), (tat, 8), (calculate_permutations(a, i) * calculate_permutations(b, j), 2)]
    elif hoi == 1:
        kq = tat - C(a, s)
        giai = (r"Choosing any $%d$ elements: $C_{%d}^{%d} = %d$ ways." % (s, a + b, s, tat)
                + XD8 + r"Choosing $%d$ elements that are all %s: $C_{%d}^{%d} = %d$ ways." % (s, l1, a, s, C(a, s))
                + XD8 + r"Hence the number of ways with at least one of the %s is $%d - %d = %d$." % (l2, tat, C(a, s), kq))
        nhieu = [(b * C(a + b - 1, s - 1), 9), (b * C(a, s - 1), 10), (tat, 8), (C(a, s), 11)]
    else:
        kq = tat - C(a, s) - C(b, s)
        giai = (r"Choosing any $%d$ elements: $C_{%d}^{%d} = %d$ ways." % (s, a + b, s, tat)
                + XD8 + r"Choosing only %s: $C_{%d}^{%d} = %d$ ways. Choosing only %s: $C_{%d}^{%d} = %d$ ways."
                % (l1, a, s, C(a, s), l2, b, s, C(b, s))
                + XD8 + r"Hence the number of ways including both kinds is $%d - %d - %d = %d$." % (tat, C(a, s), C(b, s), kq))
        nhieu = [a * b, (tat - C(a, s), 12), (tat, 8), a * b * (a + b - 2)]
    return mau[hoi] % {"a": a, "b": b, "s": s, "i": i, "j": j}, kq, nhieu, giai


def L10_C8_B24_VD138_SA_A_01(socau):
    """Trả lời ngắn: chọn nhóm có điều kiện về thành phần; năm bối cảnh, ba kiểu điều kiện
    (đúng số lượng, ít nhất một, có đủ hai loại).

    CLAUDE 29/12/2026: thêm bối cảnh và điều kiện (trước chỉ có một) - co Lan duyet lai.
    """
    return _cau8(socau, [lambda m=m, h=h: _kieu_nhom(m, h) for m in VD138_NHOM for h in (0, 1, 2)], 2)


def L10_C8_B25_VD141_TL_A_01(socau, dong=1):
    """Tự luận: khai triển nhị thức Newton và các hệ số; ý c) chọn ngẫu nhiên một trong bốn câu hỏi.

    CLAUDE THEM 28/09/2026; 29/12/2026 thêm nhị thức có số hạng đầu khác 1 và ba câu hỏi ý c) - co Lan duyet lai.
    """
    da_co, cauTN = set(), ""
    while len(da_co) < socau:
        n, c, d = random.choice([4, 5]), random.choice([1, 1, 2, 3]), random.choice([1, 2, 3, -1, -2])
        k = random.randint(2, n - 1)
        if (n, c, d, k) in da_co or (c, d) in ((1, 1), (1, -1)):
            continue
        da_co.add((n, c, d, k))
        h = _hs8(c, d, n)
        P = _da_thuc(list(reversed(h))).strip("$")
        debai = r"Given the expression $P(x) = \left(%s\right)^{%d}$." % (_nt8(c, d), n)
        giai_a = (r"The term in $x^{j}$ of the expansion is $C_{%d}^{j}\cdot %d^{%d-j}\cdot \left(%sx\right)^{j}$ for $j = 0; 1; \ldots; %d$."
                  % (n, c, n, {1: "", -1: "-"}.get(d, d), n)
                  + XD8 + r"Therefore $P(x) = %s$." % P)
        giai_b = (r"The coefficient of $x^{%d}$ is $C_{%d}^{%d}\cdot %d^{%d}\cdot %s^{%d} = %d$." % (k, n, k, c, n - k, _ng8(d), k, h[k]))
        kieu = random.choice(["tong", "chan", "nhan", "gan_dung"])
        if kieu == "gan_dung" and (c, d) not in ((1, 2), (1, 3), (1, -2)):
            kieu = "tong"
        if kieu == "tong":
            hoi_c, dap_c = "Find the sum of all the coefficients in the expansion of $P(x)$.", "%d" % (c + d) ** n
            giai_c = (r"The sum of the coefficients is the value of $P(x)$ at $x = 1$:"
                      + XD8 + r"$P(1) = %s^{%d} = %d$." % (_ng8(c + d), n, (c + d) ** n))
        elif kieu == "chan":
            t = sum(h[0::2])
            hoi_c, dap_c = r"Find the sum of the coefficients of the even powers of $x$ (including the constant term) in the expansion of $P(x)$.", "%d" % t
            giai_c = (r"From the expansion in part a), the required sum is $%s = %d$." % (_cong_dau(h[0::2]), t)
                      + XD8 + r"Another way: the sum equals $\dfrac{P(1) + P(-1)}{2} = \dfrac{%d + %s}{2} = %d$." % ((c + d) ** n, _ng8((c - d) ** n), t))
        elif kieu == "nhan":
            m = random.choice([1, 2, 3])
            t = h[k - 1] + m * h[k]
            hoi_c, dap_c = r"Find the coefficient of $x^{%d}$ in the expansion of $Q(x) = (x + %d)\cdot P(x)$." % (k, m), "%d" % t
            giai_c = (r"The term in $x^{%d}$ of $Q(x)$ comes from multiplying $x$ by the term in $%s$ and multiplying $%d$ by the term in $x^{%d}$ of $P(x)$."
                      % (k, _luy8(k - 1), m, k)
                      + XD8 + r"The required coefficient is $%d + %d\cdot %s = %d$." % (h[k - 1], m, _ng8(h[k]), t))
        else:
            tp = lambda v: ("%.2f" % v).rstrip("0").rstrip(".").replace(".", DAU8)
            t = 1 + n * d * 0.01
            hoi_c = (r"Using the first two terms of the expansion of $P(x)$ in ascending powers of $x$, find an approximate value of $%s^{%d}$." % (tp(1 + d * 0.01), n))
            dap_c = tp(t)
            giai_c = (r"We have $%s^{%d} = P\left(%s\right)$." % (tp(1 + d * 0.01), n, tp(0.01))
                      + XD8 + r"The first two terms are $%d$ and $%dx$, so the approximate value is $%d + %s\cdot %s = %s$." % (h[0], h[1], h[0], _ng8(h[1]), tp(0.01), tp(t)))
        cauTN += TL_answer_text(debai, [("Write the binomial expansion of $P(x)$.", r"P(x) = %s" % P, giai_a),
                                        random.choice([(hoi_c, dap_c, giai_c)] * 3 + [
                                            (r"Find the coefficient of $x^{%d}$ in the expansion of $P(x)$." % k, "%d" % h[k], giai_b)])], 0, 0, dong)
    return cauTN


# =====================================================================
# BỔ SUNG 29/09/2026 - các dạng rút từ tệp D12.py (SGK cũ) của cô Lan.
# Chỉ lấy những dạng NẰM TRONG yêu cầu cần đạt đã có; dạng nào trùng với
# dạng sẵn có thì bỏ qua. Nhị thức Newton vẫn CHỈ tới n = 4, n = 5.
# CLAUDE THEM 29/09/2026 - co Lan duyet lai noi dung toan.
# =====================================================================

def _to_hop8(n, k):
    if k < 0 or k > n:
        return 0
    return math.factorial(n) // (math.factorial(k) * math.factorial(n - k))


def _chon_chi_muc8(n, socau):
    r"""Chọn socau chỉ mục trong 0..n-1, không trùng chừng nào còn đủ."""
    ds = []
    while len(ds) < socau:
        ds += random.sample(range(n), min(n, socau - len(ds)))
    return ds


def L10_C8_B23_TH128_MC_B_01(socau, dang=1):
    r"""Đếm số tự nhiên có n chữ số bằng quy tắc nhân (các chữ số được lặp lại).

    CLAUDE THEM 29/09/2026 (ý tưởng D12B1_6, D12B1_6_1); 29/12/2026 thêm bốn điều kiện - co Lan duyet lai.
    """
    # (đề, số cách chữ số đầu, mỗi chữ số ở giữa, chữ số cuối, giải thích)
    MAU = [
        (r"How many natural numbers have $%d$ digits?", 9, 10, 10, r"The first digit is not $0$, and the other digits are arbitrary."),
        (r"How many even natural numbers have $%d$ digits?", 9, 10, 5, r"The first digit is not $0$, and the last digit belongs to $\{0; 2; 4; 6; 8\}$."),
        (r"How many odd natural numbers have $%d$ digits?", 9, 10, 5, r"The first digit is not $0$, and the last digit belongs to $\{1; 3; 5; 7; 9\}$."),
        (r"How many natural numbers have $%d$ digits and are divisible by $5$?", 9, 10, 2, r"The first digit is not $0$, and the last digit belongs to $\{0; 5\}$."),
        (r"How many natural numbers have $%d$ digits, all of them odd?", 5, 5, 5, r"Every digit belongs to $\{1; 3; 5; 7; 9\}$."),
        (r"How many natural numbers have $%d$ digits, all of them even?", 4, 5, 5, r"The first digit belongs to $\{2; 4; 6; 8\}$, and the other digits belong to $\{0; 2; 4; 6; 8\}$."),
        (r"How many natural numbers have $%d$ digits, none of which is $0$?", 9, 9, 9, r"Every digit belongs to $\{1; 2; \ldots; 9\}$."),
    ]

    def kieu(mau):
        de, dau, giua, cuoi, ly_do = mau
        n = random.choice([3, 4, 5])
        so = dau * giua ** (n - 2) * cuoi
        giai = (r"Let the number be $\overline{a_1a_2\ldots a_{%d}}$ with $a_1 \neq 0$. " % n + ly_do
                + XD8 + r"The first digit has $%d$ choices, each middle digit has $%d$ choices (there are $%d$ such digits), and the last digit has $%d$ choices."
                % (dau, giua, n - 2, cuoi)
                + XD8 + r"By the multiplication rule, there are $%d\cdot %d^{%d}\cdot %d = %d$ numbers." % (dau, giua, n - 2, cuoi, so))
        nhieu = [((dau + 1) * giua ** (n - 2) * cuoi, 8 if giua == dau + 1 else None), 10 * so,
                 (dau * giua ** (n - 1) * cuoi, 9), (dau * giua ** (n - 3) * cuoi, 10)]
        return de % n, so, nhieu, giai

    return _cau8(socau, [lambda m=m: kieu(m) for m in MAU], dang)


def L10_C8_B23_TH128_SA_B_01(socau):
    r"""Lập số tự nhiên từ một tập chữ số (có hoặc không có chữ số 0) - trả lời ngắn.

    CLAUDE THEM 29/09/2026 (ý tưởng D12Y1_5, D12K1_10); 29/12/2026 thêm tập có chữ số 0, chữ số bất kì - co Lan duyet lai.
    """
    def kieu(co_0, khac):
        m, k = random.choice([4, 5, 6]), random.choice([2, 3, 4])
        ds = sorted(random.sample(range(1, 10), m - co_0) + [0] * co_0)
        dau = m - co_0
        if khac:
            so, mo_ta = dau * calculate_permutations(m - 1, k - 1), r"that are all different"
            sau = r"The next digits have respectively $%s$ choices (different from the digits already chosen)." % "$, $".join(str(m - 1 - i) for i in range(k - 1))
            tich = _nhan_chuoi([dau] + [m - 1 - i for i in range(k - 1)])
        else:
            so, mo_ta = dau * m ** (k - 1), r"that are not necessarily different"
            sau = r"Each next digit has $%d$ choices (repetition is allowed)." % m
            tich = _nhan_chuoi([dau] + [m] * (k - 1))
        dau_so = r"The first digit must not be $0$, so it has $%d$ choices." if co_0 else r"The first digit has $%d$ choices."
        de = (r"From the digits %s, how many natural numbers can be formed with $%d$ digits %s?"
              % (", ".join("$%d$" % x for x in ds), k, mo_ta))
        giai = dau_so % dau + XD8 + sau + XD8 + r"By the multiplication rule, there are $%s = %d$ numbers." % (tich, so)
        return de, so, [(m ** k, (None if co_0 else 11) if khac else 8), (m * k, 6),
                        (calculate_permutations(m, k), 8 if khac else None if co_0 else 7), (math.factorial(m), 12)], giai

    return _cau8(socau, [lambda c=c, h=h: kieu(c, h) for c in (0, 1) for h in (True, False)], 2)


def L10_C8_B23_VD130_MC_B_01(socau, dang=1):
    r"""Đếm số có ba chữ số khác nhau thoả mãn điều kiện về chữ số tận cùng (chia hết cho 5, chẵn, lẻ).

    CLAUDE THEM 29/09/2026 (ý tưởng D12K1_13); 29/12/2026 thêm điều kiện chẵn, lẻ và tập chữ số bất kì - co Lan duyet lai.
    """
    DIEU_KIEN = [
        (r"is divisible by $5$", {0, 5}, r"A number divisible by $5$ has units digit $0$ or $5$."),
        (r"is even", {0, 2, 4, 6, 8}, r"An even number has an even units digit."),
        (r"is odd", {1, 3, 5, 7, 9}, r"An odd number has an odd units digit."),
    ]

    def kieu(dk, co_0):
        mo_ta, cuoi, ly_do = dk
        while True:
            m = random.choice([5, 6, 7])
            ds = sorted(random.sample(range(1, 10), m - co_0) + [0] * co_0)
            t0, t1 = int(0 in cuoi and co_0), len([x for x in ds if x in cuoi and x != 0])
            if t1 > 0 and t0 + t1 < m:
                break
        moi = (m - 2) * (m - 2) if co_0 else (m - 1) * (m - 2)      # số các số có một chữ số tận cùng khác 0 cho trước
        so = t0 * (m - 1) * (m - 2) + t1 * moi
        giai = ly_do
        if t0:
            giai += XD8 + (r"$\bullet$ Ending in $0$: the hundreds digit has $%d$ choices and the tens digit has $%d$ choices, giving $%d\cdot %d = %d$ numbers."
                           % (m - 1, m - 2, m - 1, m - 2, (m - 1) * (m - 2)))
        if co_0:
            giai += XD8 + (r"$\bullet$ Ending in a digit other than $0$: the units digit has $%d$ choices, the hundreds digit has $%d$ choices (not $0$ and different from the units digit), and the tens digit has $%d$ choices, giving $%d\cdot %d\cdot %d = %d$ numbers."
                           % (t1, m - 2, m - 2, t1, m - 2, m - 2, t1 * moi))
        else:
            giai += XD8 + (r"The units digit has $%d$ choices, the hundreds digit has $%d$ choices and the tens digit has $%d$ choices, giving $%d\cdot %d\cdot %d = %d$ numbers."
                           % (t1, m - 1, m - 2, t1, m - 1, m - 2, t1 * moi))
        giai += XD8 + r"Hence $%d$ numbers satisfy the condition." % so
        de = (r"From the digits %s, how many natural numbers can be formed such that the number has three different digits and %s?"
              % ("; ".join("$%d$" % i for i in ds), mo_ta))
        return de, so, [((t0 + t1) * (m - 1) * (m - 2), 13), ((t0 + t1) * (m - 2) * (m - 2), 14 if t0 else None),
                        (calculate_permutations(m, 3), 4), ((t0 + t1) * m * m, 15)], giai

    return _cau8(socau, [lambda d=d, c=c: kieu(d, c) for d in DIEU_KIEN for c in (0, 1)], dang)


def L10_C8_B23_VD130_SA_B_01(socau):
    r"""Đếm số tự nhiên có ràng buộc về quan hệ giữa các chữ số - trả lời ngắn.

    CLAUDE THEM 29/09/2026 (ý tưởng D12B1_8, D12K1_9); 29/12/2026 thêm sáu kiểu ràng buộc - co Lan duyet lai.
    """
    def doi_xung():
        n = random.choice([3, 4, 5, 6])
        nua = (n + 1) // 2
        so = 9 * 10 ** (nua - 1)
        de = (r"A natural number is called a palindrome if it reads the same when its digits are written in reverse order, for example $121$ and $4554$. How many palindromes have $%d$ digits?" % n)
        giai = (r"Once the first $%d$ digits are chosen, the remaining digits are determined by symmetry." % nua
                + XD8 + r"The first digit is not $0$, so it has $9$ choices. There remain $%d$ digits chosen freely, each with $10$ choices." % (nua - 1)
                + XD8 + r"By the multiplication rule, there are $9\cdot 10^{%d} = %d$ numbers." % (nua - 1, so))
        return de, so, [10 * so, (10 ** nua, 13), so // 9, 9 * so], giai

    def lon_hon():
        de = r"How many two-digit natural numbers have a tens digit greater than the units digit?"
        giai = (r"Let the number be $\overline{ab}$ with $a > b$ and $a \neq 0$."
                + XD8 + r"For each $a$ from $1$ to $9$, the digit $b$ belongs to $\{0; 1; \ldots; a-1\}$, so it has $a$ choices."
                + XD8 + r"By the addition rule, there are $1 + 2 + \cdots + 9 = 45$ numbers.")
        return de, 45, [(36, 16), (90, 4), 55], giai

    def nho_hon():
        de = r"How many two-digit natural numbers have a tens digit less than the units digit?"
        giai = (r"Let the number be $\overline{ab}$ with $a < b$ and $a \neq 0$."
                + XD8 + r"For each $a$ from $1$ to $8$, the digit $b$ belongs to $\{a+1; \ldots; 9\}$, so it has $9 - a$ choices."
                + XD8 + r"By the addition rule, there are $8 + 7 + \cdots + 1 = 36$ numbers.")
        return de, 36, [(45, 16), (90, 4), 44], giai

    def tong_bang():
        s = random.randint(5, 15)
        ds = [a for a in range(1, 10) if 0 <= s - a <= 9]
        de = r"How many two-digit natural numbers have a digit sum of $%d$?" % s
        giai = (r"Let the number be $\overline{ab}$ with $a \neq 0$ and $b = %d - a$." % s
                + XD8 + r"Since $0 \le b \le 9$ and $1 \le a \le 9$, we have $%d \le a \le %d$." % (ds[0], ds[-1])
                + XD8 + r"Each value of $a$ gives exactly one value of $b$, so there are $%d$ numbers." % len(ds))
        return de, len(ds), [s, (s + 1, 13 if s <= 9 else None), len(ds) + 1, len(ds) - 1], giai

    def dung_mot_chu_so():
        d = random.randint(0, 9)
        de = r"How many three-digit natural numbers contain the digit $%d$ exactly once?" % d
        if d == 0:
            so = 162
            giai = (r"The digit $0$ cannot be first, so it has $2$ positions (tens or units)."
                    + XD8 + r"Each remaining position is a digit other than $0$, so it has $9$ choices."
                    + XD8 + r"By the multiplication rule, there are $2\cdot 9\cdot 9 = 162$ numbers.")
        else:
            so = 225
            giai = (r"$\bullet$ The digit $%d$ is the hundreds digit: each other digit is not $%d$, so it has $9$ choices, giving $9\cdot 9 = 81$ numbers." % (d, d)
                    + XD8 + r"$\bullet$ The digit $%d$ is the tens or units digit ($2$ ways): the hundreds digit is not $0$ and not $%d$, so it has $8$ choices, and the remaining digit has $9$ choices, giving $2\cdot 8\cdot 9 = 144$ numbers." % (d, d)
                    + XD8 + r"By the addition rule, there are $81 + 144 = 225$ numbers.")
        return de, so, [(243, 13), (81, 9), 252, 300], giai

    def it_nhat_hai_giong():
        n = random.choice([3, 4])
        tat_ca, khac = 9 * 10 ** (n - 1), 9 * calculate_permutations(9, n - 1)
        de = r"How many natural numbers have $%d$ digits, at least two of which are equal?" % n
        giai = (r"The number of natural numbers with $%d$ digits is $9\cdot 10^{%d} = %d$." % (n, n - 1, tat_ca)
                + XD8 + r"The number of those with $%d$ different digits is $9\cdot %s = %d$." % (n, _nhan_chuoi(range(9, 10 - n, -1)), khac)
                + XD8 + r"Hence the required number is $%d - %d = %d$." % (tat_ca, khac, tat_ca - khac))
        return de, tat_ca - khac, [(khac, 10), (tat_ca, 6), (10 ** n - khac, 13)], giai

    def ke_nhau_khac():
        n = random.choice([2, 3, 4])
        de = r"How many natural numbers have $%d$ digits such that any two adjacent digits are different?" % n
        giai = (r"The first digit is not $0$, so it has $9$ choices."
                + XD8 + r"Each next digit only needs to differ from the digit just before it, so it has $9$ choices; there are $%d$ such digits." % (n - 1)
                + XD8 + r"By the multiplication rule, there are $9^{%d} = %d$ numbers." % (n, 9 ** n))
        return de, 9 ** n, [(9 * calculate_permutations(9, n - 1), 11), (9 * 10 ** (n - 1), 4), (10 * 9 ** (n - 1), 13), 90], giai

    return _cau8(socau, [doi_xung, lon_hon, nho_hon, tong_bang, dung_mot_chu_so, it_nhat_hai_giong, ke_nhau_khac], 2)


def L10_C8_B24_TH134_MC_B_01(socau, dang=1):
    r"""Tính chất $C_n^k = C_n^{\,n-k}$ trong tính toán.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    Ý tưởng lấy từ tệp D12.py cũ của cô (D12B2_9).
    """
    gt = []
    while len(gt) < socau:
        n = random.choice([8, 9, 10, 11, 12])
        a = random.randint(2, n // 2 - 1)
        b = n - a
        c = random.randint(2, n - 2)
        if a == b or (n, a, b, c) in gt:
            continue
        gt.append((n, a, b, c))

    cauTN = ""
    for n, a, b, c in gt:
        kq = _to_hop8(n, c)
        dung = "$%d$" % kq
        gia_tri, ma = _ma8(kq, [(_to_hop8(n, a), 8), (_to_hop8(n + 1, c), 9), (n * c, 10)])
        nhieu = [_gan8(x, ma, "$%d$") for x in _ba_nhieu8(kq, gia_tri, buoc=lambda t: kq + t)]
        debai = ("Given $C_{n}^{%d} = C_{n}^{%d}$. Find $C_{n}^{%d}$."
                 % (a, b, c))
        giai = (r"The property $C_{n}^{k} = C_{n}^{\,n-k}$ says: $C_{n}^{%d} = C_{n}^{%d}$ when $%d = %d$ or $%d = n - %d$." % (a, b, a, b, a, b) +
                "\\\\\nSince $%d \\neq %d$, we have $%d = n - %d$, so $n = %d + %d = %d$." % (a, b, a, b, a, b, n) +
                "\\\\\n"
                r"$C_{%d}^{%d} = \dfrac{%d!}{%d!\left(%d - %d\right)!} "
                r"= %d$." % (n, c, n, c, n, c, kq))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C8_B24_VD138_MC_B_01(socau, dang=1):
    r"""Số đường chéo của đa giác lồi và các bài toán cùng cách đếm.

    CLAUDE THEM 29/09/2026 (ý tưởng D12K2_4); 29/12/2026 thêm bốn cách hỏi - co Lan duyet lai.
    """
    def xuoi(de, ly_do):
        n = random.randint(6, 20)
        c, so = _to_hop8(n, 2), _to_hop8(n, 2) - n
        giai = ly_do % {"n": n, "c": c} + XD8 + r"Hence the result is $%d - %d = %d$." % (c, n, so)
        return de % n, so, [(c, 13), (n * (n - 3), 14), n, so + n - 1], giai

    def nguoc():
        n = random.randint(6, 16)
        so = n * (n - 3) // 2
        de = random.choice([r"A convex polygon has $%d$ diagonals. How many sides does the polygon have?",
                            r"A convex polygon has exactly $%d$ diagonals. How many vertices does the polygon have?"]) % so
        giai = (r"A convex polygon with $n$ sides ($n \ge 4$) has $C_n^2 - n = \dfrac{n(n-3)}{2}$ diagonals."
                + XD8 + r"We have $\dfrac{n(n-3)}{2} = %d$, or $n^2 - 3n - %d = 0$, so $n = %d$ (rejecting $n = %d$)." % (so, 2 * so, n, 3 - n))
        return de, n, [(n - 3, 15), n + 1, n - 1, n + 3], giai

    NOI = [
        (r"How many diagonals does a convex polygon with $%d$ sides have?",
         r"The number of segments joining two of the $%(n)d$ vertices is $C_{%(n)d}^{2} = %(c)d$, of which $%(n)d$ are sides and the rest are diagonals."),
        (r"There are $%d$ people sitting around a round table. Each person shakes hands exactly once with every person \textbf{not sitting next to} them. How many handshakes are there in all?",
         r"The number of pairs among $%(n)d$ people is $C_{%(n)d}^{2} = %(c)d$, of which $%(n)d$ pairs sit next to each other and do not shake hands."),
        (r"There are $%d$ equally spaced posts on a circle. A string of lights is hung between every two posts that are \textbf{not adjacent}, one string per pair. How many strings of lights are needed?",
         r"The number of pairs among $%(n)d$ posts is $C_{%(n)d}^{2} = %(c)d$, of which $%(n)d$ pairs are adjacent and have no string."),
    ]
    return _cau8(socau, [lambda m=m: xuoi(*m) for m in NOI] + [nguoc], dang)


def L10_C8_B24_VD138_SA_B_01(socau):
    r"""Đếm tam giác, hình bình hành từ một tập điểm, tập đường thẳng cho trước - trả lời ngắn.

    CLAUDE THEM 29/09/2026 (ý tưởng D12K2_10, D12K2_16); 29/12/2026 thêm bốn cấu hình - co Lan duyet lai.
    """
    C = _to_hop8

    def hai_duong():
        p, q = random.randint(3, 8), random.randint(3, 8)
        n, so = p + q, C(p + q, 3) - C(p, 3) - C(q, 3)
        de = (r"Given two parallel lines $a$ and $b$. On line $a$ there are $%d$ distinct points, and on line $b$ there are $%d$ distinct points. How many triangles have three of those points as vertices?" % (p, q))
        giai = (r"Each triangle has $2$ vertices on $a$ and $1$ vertex on $b$, or $1$ vertex on $a$ and $2$ vertices on $b$."
                + XD8 + r"The number of triangles is $C_{%d}^{2}\cdot %d + %d\cdot C_{%d}^{2} = %d + %d = %d$." % (p, q, p, q, C(p, 2) * q, p * C(q, 2), so))
        return de, so, [(C(n, 3), 16), p * q, (C(p, 3) + C(q, 3), 11)], giai

    def co_thang_hang():
        n, m = random.randint(8, 14), random.randint(4, 6)
        so = C(n, 3) - C(m, 3)
        de = (r"In the plane there are $%d$ distinct points, exactly $%d$ of which lie on one line; apart from these, no three points are collinear. How many triangles have vertices among those points?" % (n, m))
        giai = (r"The number of ways to choose any $3$ points is $C_{%d}^{3} = %d$." % (n, C(n, 3))
                + XD8 + r"The number of ways to choose $3$ collinear points is $C_{%d}^{3} = %d$, and these do not form triangles." % (m, C(m, 3))
                + XD8 + r"Hence the number of triangles is $%d - %d = %d$." % (C(n, 3), C(m, 3), so))
        return de, so, [(C(n, 3), 16), (C(n - m, 3), 17), C(n - m, 3) + C(m, 3)], giai

    def tren_ba_canh():
        p, q, r = [random.randint(2, 6) for _ in range(3)]
        n = p + q + r
        bo = C(p, 3) + C(q, 3) + C(r, 3)
        de = (r"On the sides $AB$, $BC$, $CA$ of triangle $ABC$ we take respectively $%d$, $%d$ and $%d$ distinct points, none of which is a vertex of the triangle. Three of these points lying on three different sides are never collinear. How many triangles have vertices among those points?" % (p, q, r))
        giai = (r"The number of ways to choose $3$ of $%d$ points is $C_{%d}^{3} = %d$." % (n, n, C(n, 3))
                + XD8 + r"Three points are collinear when they lie on the same side, which gives $%d + %d + %d = %d$ choices." % (C(p, 3), C(q, 3), C(r, 3), bo)
                + XD8 + r"Hence the number of triangles is $%d - %d = %d$." % (C(n, 3), bo, C(n, 3) - bo))
        return de, C(n, 3) - bo, [(C(n, 3), 16), (p * q * r, 17), (bo, 11)], giai

    def luoi():
        p, q = random.randint(3, 9), random.randint(3, 9)
        so = C(p, 2) * C(q, 2)
        de = (r"Given $%d$ lines parallel to one another, which intersect $%d$ other lines also parallel to one another. How many parallelograms do these lines form?" % (p, q))
        giai = (r"Each parallelogram corresponds to a choice of $2$ lines of the first family and $2$ lines of the second family."
                + XD8 + r"The number of parallelograms is $C_{%d}^{2}\cdot C_{%d}^{2} = %d\cdot %d = %d$." % (p, q, C(p, 2), C(q, 2), so))
        return de, so, [((p - 1) * (q - 1), 18), (p * q, 19), (C(p + q, 4), 8)], giai

    def chu_nhat():
        p, q = random.randint(2, 7), random.randint(3, 8)
        so = C(p + 1, 2) * C(q + 1, 2)
        de = (r"A sheet of squared paper has $%d$ rows and $%d$ columns of squares. How many rectangles (including squares) have their sides on the grid lines?" % (p, q))
        giai = (r"The sheet has $%d$ horizontal lines and $%d$ vertical lines. Each rectangle corresponds to a choice of $2$ horizontal lines and $2$ vertical lines." % (p + 1, q + 1)
                + XD8 + r"The number of rectangles is $C_{%d}^{2}\cdot C_{%d}^{2} = %d\cdot %d = %d$." % (p + 1, q + 1, C(p + 1, 2), C(q + 1, 2), so))
        return de, so, [(p * q, 18), (C(p, 2) * C(q, 2), 20), ((p + 1) * (q + 1), 19)], giai

    return _cau8(socau, [hai_duong, co_thang_hang, tren_ba_canh, luoi, chu_nhat], 2)


# Thi đấu vòng tròn hai lượt: (đề, tên người/đội thi đấu, tên một trận)
VD138_VONG_TRON = [
    (r"A football tournament has $%d$ clubs. The teams play a double round-robin: a first leg and a second leg, and any two teams meet exactly once in each leg.", r"teams", r"matches"),
    (r"A chess tournament has $%d$ players. The players play a double round-robin: a first leg and a second leg with colors reversed, and any two players meet in exactly one game in each leg.", r"players", r"games"),
    (r"The volleyball tournament of a province has $%d$ teams. The teams play a double round-robin: a first leg and a second leg with venues exchanged, and any two teams meet exactly once in each leg.", r"teams", r"matches"),
    (r"In the school sports festival, $%d$ classes enter tug-of-war teams. The teams play a double round-robin: a first leg and a second leg, and any two teams meet exactly once in each leg.", r"teams", r"matches"),
]


def L10_C8_B24_VD138_TL_B_01(socau, dong=1):
    r"""Tự luận: giải đấu vòng tròn hai lượt, bốn bối cảnh, ba kiểu câu hỏi c.

    CLAUDE THEM 29/09/2026 (ý tưởng D12K2_2, D12B2_14); 29/12/2026 thêm bối cảnh, câu hỏi - co Lan duyet lai.
    """
    xoay, da_co, cauTN = _xoay8(len(VD138_VONG_TRON)), set(), ""
    while len(da_co) < socau:
        mau, doi, tran = VD138_VONG_TRON[next(xoay)]
        n = random.randint(6, 16)
        debai = mau % n
        if debai in da_co:
            continue
        da_co.add(debai)
        di, ca_giai = _to_hop8(n, 2), n * (n - 1)
        giai_a = (r"Each of the %s of the first leg corresponds to a choice of $2$ %s out of $%d$ %s, regardless of order." % (tran, doi, n, doi)
                  + XD8 + r"Hence the first leg has $C_{%d}^{2} = \dfrac{%d\cdot %d}{2} = %d$ %s." % (n, n, n - 1, di, tran))
        giai_b = r"The second leg has as many %s as the first leg, so the whole tournament has $2\cdot %d = %d$ %s." % (tran, di, ca_giai, tran)
        kieu = random.randint(0, 2)
        if kieu == 0:
            hoi_c = r"Explain why combinations rather than arrangements must be used in part a)."
            dap_c = r"\text{Because order does not matter}"
            giai_c = (r"In the first leg, choosing $X$ then $Y$ or $Y$ then $X$ gives the same one of the %s; order does not matter, so combinations are used." % tran
                      + XD8 + r"With arrangements, $A_{%d}^{2} = %d$, each of the %s would be counted twice." % (n, ca_giai, tran))
        elif kieu == 1:
            them = random.randint(2, 4)
            moi = (n + them) * (n + them - 1)
            hoi_c = r"If $%d$ more %s join and the same format is kept, by how many does the total number of %s increase?" % (them, doi, tran)
            dap_c = "%d" % (moi - ca_giai)
            giai_c = (r"Then there are $%d$ %s, and the whole tournament has $2\cdot C_{%d}^{2} = %d$ %s." % (n + them, doi, n + them, moi, tran)
                      + XD8 + r"The increase in the number of %s is $%d - %d = %d$." % (tran, moi, ca_giai, moi - ca_giai))
        else:
            m = random.randint(2, 4)
            nua = n // 2 + m
            hoi_c = r"In another tournament, $%d$ %s are divided equally into $2$ groups, and each group plays a single round-robin. How many %s does that tournament have in all?" % (2 * nua, doi, tran)
            dap_c = "%d" % (2 * _to_hop8(nua, 2))
            giai_c = (r"Each group has $%d$ %s, so it has $C_{%d}^{2} = %d$ %s." % (nua, doi, nua, _to_hop8(nua, 2), tran)
                      + XD8 + r"Both groups together have $2\cdot %d = %d$ %s." % (_to_hop8(nua, 2), 2 * _to_hop8(nua, 2), tran))
        # Đúng hai ý; kiểu 1 cần số trận của cả giải nên ý đầu hỏi cả giải
        y_dau = ((r"Find the total number of %s of the \textbf{whole tournament}." % tran, "%d" % ca_giai, giai_a + XD8 + giai_b) if kieu == 1 else
                 (r"Find the number of %s of the \textbf{first leg}." % tran, "%d" % di, giai_a))
        cauTN += TL_answer_text(debai, [y_dau, (hoi_c, dap_c, giai_c)], 0, 0, dong)
    return cauTN


def L10_C8_B25_TH139_MC_B_01(socau, dang=1):
    r"""Số số hạng và số hạng đứng giữa trong khai triển nhị thức Newton.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    Ý tưởng lấy từ tệp D12.py cũ của cô (D12B3_15, D12B3_18).
    RÀNG BUỘC: lớp 10 chỉ khai triển tới n = 4 và n = 5.
    """
    gt = []
    while len(gt) < socau:
        n = random.choice([4, 5])
        hoi = random.choice(["so_hang", "dung_giua"])
        if (n, hoi) not in gt or len(gt) >= 4:         # có 4 bộ, hết thì cho lặp (tránh treo)
            gt.append((n, hoi))

    cauTN = ""
    for n, hoi in gt:
        if hoi == "so_hang":
            so = n + 1
            dung = "$%d$" % so
            nhieu = _ba_nhieu8(dung, [loi(6, "$%d$" % n), "$%d$" % (n - 1),
                                      "$%d$" % (2 * n)],
                               buoc=lambda t: "$%d$" % (so + t + 1))
            debai = (r"How many terms does the expansion of $\left(a + b\right)^{%d}$ have in total?" % n)
            giai = (r"The binomial expansion of $\left(a + b\right)^{n}$ has terms corresponding to $k = 0, 1, \ldots, n$." +
                    "\\\\\nHence the number of terms is $n + 1 = %d + 1 = %d$."
                    % (n, so) +
                    "\\\\\nThis is a common mistake: the number of terms is exactly ONE more than the exponent.")
        else:
            if n == 4:
                dung = r"$C_{4}^{2}a^{2}b^{2}$"
                nhieu = [loi(7, r"$C_{4}^{2}a^{3}b$"), loi(8, r"$C_{4}^{1}a^{3}b$"),
                         loi(8, r"$C_{4}^{3}ab^{3}$")]
                giai = (r"The expansion of $\left(a + b\right)^{4}$ has $5$ terms, so the MIDDLE term is the $3$rd term." +
                        "\\\\\nThe $3$rd term corresponds to $k = 2$: $C_{4}^{2}a^{4-2}b^{2} = C_{4}^{2}a^{2}b^{2} = 6a^{2}b^{2}$.")
                debai = (r"In the expansion of $\left(a + b\right)^{4}$ in decreasing powers of $a$, the middle term is")
            else:
                dung = ("$C_{5}^{2}a^{3}b^{2}$ and $C_{5}^{3}a^{2}b^{3}$")
                nhieu = [loi(9, "only $C_{5}^{2}a^{3}b^{2}$"),
                         loi(9, "only $C_{5}^{3}a^{2}b^{3}$"),
                         loi(8, "$C_{5}^{1}a^{4}b$ and $C_{5}^{4}ab^{4}$")]
                giai = (r"The expansion of $\left(a + b\right)^{5}$ has $6$ terms - an EVEN number, so there is NO single middle term." +
                        "\\\\\nThe two middle terms are the $3$rd and $4$th terms, corresponding to $k = 2$ and $k = 3$:" +
                        "\\\\\n$C_{5}^{2}a^{3}b^{2} = 10a^{3}b^{2}$ and $C_{5}^{3}a^{2}b^{3} = 10a^{2}b^{3}$.")
                debai = (r"In the expansion of $\left(a + b\right)^{5}$ in decreasing powers of $a$, the middle term is")
        cauTN += MC_SA_answer_text(debai, dung, list(nhieu), giai, 0, 0,
                                   dang)
    return cauTN


# =====================================================================
# BỔ SUNG 01/01/2027 - các dạng còn thiếu khi đối chiếu SGK, SBT (Kết nối tri thức), cô Lan duyệt bảng dạng 01/01/2027.
# Chỉ lấy ý tưởng dạng bài; lời, số liệu, bối cảnh viết mới. Mã lỗi dùng lại mã sẵn có của đơn vị.
# =====================================================================
_C8 = math.comb
_A8 = math.perm


def _cau8t(socau, cac_kieu, dang):
    """Như _cau8 nhưng đáp số, phương án nhiễu là chuỗi LaTeX (số thập phân 1{,}08)."""
    xoay, da_co, cau, thu = _xoay8(len(cac_kieu)), set(), "", 0
    while len(da_co) < socau:
        thu += 1
        if thu > 300 * socau:
            raise CauHongError("Chuong 8: khong sinh du %d cau khac nhau" % socau)
        de, kq, nhieu, giai = cac_kieu[next(xoay)]()
        gia_tri, ma = _ma8(kq, nhieu, uu_tien=dang == 2)
        if de in da_co or len(gia_tri) < 3 or (dang == 2 and len(kq.replace(DAU8, ",")) > 4):
            continue
        da_co.add(de)
        cau += MC_SA_answer_text(de, "$%s$" % kq, [_gan8(x, ma, "$%s$") for x in gia_tri[:3]], giai, 0, 0, dang)
    return cau


def _tp8(x, so=6):
    """Số thập phân viết kiểu Việt Nam trong công thức: 1.05 -> 1{,}05."""
    return ("%.*f" % (so, x)).rstrip("0").rstrip(".").replace(".", DAU8)


# ---------- VD130_C: hai phương án có phần chung ----------
def _kieu_chung_chia_het():
    p, q = random.choice([(2, 3), (2, 5), (3, 5), (2, 7), (3, 7), (5, 7)])
    n = random.randint(6, 20) * 10
    a, b, c = n // p, n // q, n // (p * q)
    de = r"How many natural numbers from $1$ to $%d$ are divisible by $%d$ or divisible by $%d$?" % (n, p, q)
    giai = (r"From $1$ to $%d$ there are $%d$ numbers divisible by $%d$ and $%d$ numbers divisible by $%d$." % (n, a, p, b, q)
            + XD8 + r"The numbers divisible by both $%d$ and $%d$ are the numbers divisible by $%d$; there are $%d$ of them, and they have been counted twice." % (p, q, p * q, c)
            + XD8 + r"So the number of required numbers is $%d + %d - %d = %d$." % (a, b, c, a + b - c))
    return de, a + b - c, [(a + b, 5), (a + b - 2 * c, 5), c, (a * b, 1)], giai


def _kieu_khong_nguyen_to():
    p, q = random.choice([(2, 3), (2, 5), (3, 5), (2, 7), (3, 7), (5, 7)])
    n = random.randint(3, 9) * 10
    a, b, c = n // p, n // q, n // (p * q)
    de = (r"Two natural numbers are called coprime if their greatest common divisor is $1$. How many natural numbers from $1$ to $%d$ are \textbf{not} coprime to $%d$?" % (n, p * q))
    giai = (r"Since $%d = %d\cdot %d$, a number is not coprime to $%d$ when it is divisible by $%d$ or divisible by $%d$." % (p * q, p, q, p * q, p, q)
            + XD8 + r"From $1$ to $%d$ there are $%d$ numbers divisible by $%d$ and $%d$ numbers divisible by $%d$, of which $%d$ numbers are divisible by both." % (n, a, p, b, q, c)
            + XD8 + r"So the number of required numbers is $%d + %d - %d = %d$." % (a, b, c, a + b - c))
    return de, a + b - c, [(a + b, 5), (n - (a + b - c), 84), c, (a + b - 2 * c, 5)], giai


CHUNG8_DANG_KI = [
    (r"In class 10A, $%d$ students sign up for swimming, $%d$ students sign up for martial arts, and $%d$ of them sign up for both. The teacher chooses one student among those who signed up for at least one of the two. How many ways are there to choose?",
     r"swimming", r"martial arts"),
    (r"In a club, $%d$ members can play chess, $%d$ members can play Chinese chess, and $%d$ of them can play both games. One member who can play at least one of these games is to be chosen. How many ways are there to choose?",
     r"chess", r"Chinese chess"),
    (r"A library has $%d$ books about history, $%d$ books about Hanoi, and $%d$ of them are about the history of Hanoi (belonging to both kinds). Mai borrows one book belonging to at least one of the two kinds. How many ways are there to choose?",
     r"history books", r"books about Hanoi"),
]


def _kieu_chung_dang_ki(mau):
    de, x, y = mau
    a, b = random.sample(range(12, 31), 2)
    c = random.randint(3, min(a, b) - 4)
    giai = (r"If we add $%d + %d = %d$, the elements belonging to both groups (%s and %s) are counted twice." % (a, b, a + b, x, y)
            + XD8 + r"There are $%d$ elements belonging to both groups, so we must subtract $%d$." % (c, c)
            + XD8 + r"So the number of ways to choose is $%d + %d - %d = %d$." % (a, b, c, a + b - c))
    return de % (a, b, c), a + b - c, [(a + b, 5), (a + b - 2 * c, 5), (a * b, 1), (a + b + c, 5)], giai


def _kieu_chung_the():
    m, n = random.randint(3, 5), random.randint(7, 12)
    ch = n // 2
    kq = n + m * ch - ch
    de = (r"A set of cards has $%d$ colors, one of which is red; each color has $%d$ cards numbered from $1$ to $%d$. Nam takes all the red cards and all the cards with even numbers. How many cards does Nam take?" % (m, n, n))
    giai = (r"There are $%d$ red cards. Each color has $%d$ cards with even numbers, so there are $%d\cdot %d = %d$ cards with even numbers." % (n, ch, m, ch, m * ch)
            + XD8 + r"Among them, $%d$ cards that are red and have even numbers have been counted twice." % ch
            + XD8 + r"So the number of cards taken is $%d + %d - %d = %d$." % (n, m * ch, ch, kq))
    return de, kq, [(n + m * ch, 5), (n + ch, 5), (m * n, 4), (kq - ch, 5)], giai


def _cac_kieu_vd130_c():
    return [_kieu_chung_chia_het, _kieu_khong_nguyen_to, _kieu_chung_the] + [lambda m=m: _kieu_chung_dang_ki(m) for m in CHUNG8_DANG_KI]


def L10_C8_B23_VD130_MC_C_01(socau, dang=1):
    """Đếm khi hai phương án có phần chung: cộng rồi bớt phần được đếm hai lần; sáu kiểu bài.

    CLAUDE THEM 01/01/2027 - đối chiếu SGK Bài 23 (Ví dụ 2, Luyện tập 1), co Lan duyet bang dang.
    """
    return _cau8(socau, _cac_kieu_vd130_c(), dang)


def L10_C8_B23_VD130_SA_C_01(socau):
    """Trả lời ngắn, cùng các kiểu bài với VD130_MC_C.

    CLAUDE THEM 01/01/2027 - co Lan duyet bang dang.
    """
    return _cau8(socau, _cac_kieu_vd130_c(), 2)


# ---------- VD130_A_02: mật khẩu, mã số, số điện thoại ----------
def _kieu_mk_so_sanh():
    m, d = random.randint(12, 26), random.choice([2, 3])
    cu, moi = 10 ** d, m * 10 ** (d - 1)
    de = (r"Under the old rule, a password of a software program has $%d$ characters, each of which is a digit (from $0$ to $9$). Under the new rule, a password still has $%d$ characters, but the first character is one of $%d$ given letters and the other characters are digits. How many more passwords does the new rule allow than the old rule?"
          % (d, d, m))
    giai = (r"Old rule: each character can be chosen in $10$ ways, so there are $10^{%d} = %d$ passwords." % (d, cu)
            + XD8 + r"New rule: the first character can be chosen in $%d$ ways and each of the others in $10$ ways, so there are $%d\cdot 10%s = %d$ passwords." % (m, m, "^{2}" if d == 3 else "", moi)
            + XD8 + r"The new rule allows $%d - %d = %d$ more passwords." % (moi, cu, moi - cu))
    return de, moi - cu, [(moi, 84), (moi + cu, 84), (m + 10 * (d - 1), 1), (cu, 84)], giai


def _kieu_mk_hai_do_dai():
    m = random.randint(4, 26)
    a, b = m * 10, m * 100
    de = (r"The password of a meeting room door has two or three characters: the first character is one of $%d$ given letters, and each of the other characters is a digit (from $0$ to $9$). How many different passwords can be set?" % m)
    giai = (r"$\bullet$ Passwords with two characters: $%d\cdot 10 = %d$ ways." % (m, a)
            + XD8 + r"$\bullet$ Passwords with three characters: $%d\cdot 10\cdot 10 = %d$ ways." % (m, b)
            + XD8 + r"By the addition rule, the number of passwords is $%d + %d = %d$." % (a, b, a + b))
    return de, a + b, [(b, 5), (a * b, 1), ((m + 10) + (m + 20), 1), (m * 10 + m * 90, 4)], giai


def _kieu_ma_ve():
    m = random.randint(4, 12)
    de = (r"The code of each movie ticket consists of two \textbf{different} letters taken from $%d$ given letters, followed by a digit (from $0$ to $9$). At most how many tickets with different codes can be printed?" % m)
    kq = m * (m - 1) * 10
    giai = (r"The first letter can be chosen in $%d$ ways, the second letter is different from the first, so it can be chosen in $%d$ ways, and the digit can be chosen in $10$ ways." % (m, m - 1)
            + XD8 + r"By the multiplication rule, the number of tickets is $%d\cdot %d\cdot 10 = %d$." % (m, m - 1, kq))
    return de, kq, [(m * m * 10, 4), (m + (m - 1) + 10, 1), m * (m - 1) * 9, (m * (m - 1) * 5, 5)], giai


def _kieu_thue_bao():
    p = random.randint(4, 9)
    x = random.randint(12, 10 * p - 5)
    de = (r"Each phone number of a mobile network has $10$ digits; the first three digits form one of the $%d$ prefixes of the network, and the other digits are arbitrary. The network has already issued $%d$ million numbers. How many million more numbers can the network issue?" % (p, x))
    giai = (r"Each prefix is followed by $7$ arbitrary digits, which gives $10^{7}$ numbers, that is, $10$ million numbers."
            + XD8 + r"With $%d$ prefixes there are $%d\cdot 10 = %d$ million numbers." % (p, p, 10 * p)
            + XD8 + r"The network can issue $%d - %d = %d$ million more numbers." % (10 * p, x, 10 * p - x))
    return de, 10 * p - x, [(10 * p, 84), 10 * p + x, (100 * p - x, 1), x], giai


def _kieu_nhan_ghe():
    m, n = random.randint(5, 20), random.randint(6, 20)
    s = random.randint(10, m * n // 2)
    de = (r"The seats in a theater are labeled with a letter (taken from $%d$ given letters) followed by an integer from $1$ to $%d$. So far $%d$ seats have been labeled. At most how many more seats can be given different labels?" % (m, n, s))
    giai = (r"The letter can be chosen in $%d$ ways and the number in $%d$ ways, so there are $%d\cdot %d = %d$ different labels." % (m, n, m, n, m * n)
            + XD8 + r"The number of seats that can still be labeled is $%d - %d = %d$." % (m * n, s, m * n - s))
    return de, m * n - s, [(m * n, 84), (m + n, 1), m * n + s, (m * (n - 1), 4)], giai


MK8_KIEU = [_kieu_mk_so_sanh, _kieu_mk_hai_do_dai, _kieu_ma_ve, _kieu_thue_bao, _kieu_nhan_ghe]


def L10_C8_B23_VD130_MC_A_02(socau, dang=1):
    """Đếm mật khẩu, mã số, số điện thoại, nhãn ghế; so sánh hai quy định; năm kiểu bài MK8_KIEU.

    CLAUDE THEM 01/01/2027 - đối chiếu SGK 8.5, Ví dụ 5 Bài 23; SBT 8.4, co Lan duyet bang dang.
    """
    return _cau8(socau, MK8_KIEU, dang)


def L10_C8_B23_VD130_SA_A_02(socau):
    """Trả lời ngắn, cùng năm kiểu bài MK8_KIEU với VD130_MC_A_02.

    CLAUDE THEM 01/01/2027 - co Lan duyet bang dang.
    """
    return _cau8(socau, MK8_KIEU, 2)


# ---------- VD130_MC_B_02, _03: lập số có điều kiện ----------
def L10_C8_B23_VD130_MC_B_02(socau, dang=1):
    """Từ các chữ số khác 0 cho trước, đếm số có ba chữ số khác nhau chia hết cho 3 (hoặc cho 9), hoặc không chia hết cho 3.

    CLAUDE THEM 01/01/2027 - đối chiếu SGK 8.23, co Lan duyet bang dang.
    """
    def chia_het(m, phu):
        while True:
            tap = sorted(random.sample(range(1, 10), random.choice([5, 6])))
            bo = [t for t in itertools.combinations(tap, 3) if sum(t) % m == 0]
            if 2 <= len(bo) <= 8:
                break
        k, tat = len(bo), _A8(len(tap), 3)
        kq = tat - 6 * k if phu else 6 * k
        cs = "; ".join("$%d$" % x for x in tap)
        de = (r"From the digits %s, how many natural numbers can be formed that have three different digits and are %s $%d$?"
              % (cs, r"\textbf{not} divisible by" if phu else r"divisible by", m))
        giai = (r"A number is divisible by $%d$ when the sum of its digits is divisible by $%d$." % (m, m)
                + XD8 + r"The sets of three digits whose sum is divisible by $%d$ are: %s; there are $%d$ sets." % (m, "; ".join(r"$\{%d; %d; %d\}$" % t for t in bo), k)
                + XD8 + r"Each set gives $3! = 6$ numbers, so there are $%d\cdot 6 = %d$ numbers divisible by $%d$." % (k, 6 * k, m))
        if phu:
            giai += XD8 + r"There are $A_{%d}^{3} = %d$ numbers with three different digits in all, so the number of required numbers is $%d - %d = %d$." % (len(tap), tat, tat, 6 * k, kq)
        return de, kq, [(tat, 4), (k, 5), (6 * k, 84) if phu else (tat - 6 * k, 84), (3 * k, 5), 6 * (k + 1)], giai
    return _cau8(socau, [lambda: chia_het(3, False), lambda: chia_het(3, True), lambda: chia_het(9, False)], dang)


def L10_C8_B23_VD130_MC_B_03(socau, dang=1):
    """Số có các chữ số khác nhau nằm trong một khoảng, hoặc có bốn chữ số khác nhau chia hết cho 5, là số chẵn.

    CLAUDE THEM 01/01/2027 - đối chiếu SGK 8.11, SBT 8.20, co Lan duyet bang dang.
    """
    def trong_khoang_chia5():
        n = random.randint(6, 9)
        h = random.choice([x for x in range(1, n + 1) if x != 5])
        kq = _A8(n - 2, 2)
        de = (r"From the digits $1$; $2$; $\ldots$; $%d$, how many natural numbers can be formed that are greater than $%d$, less than $%d$, divisible by $5$ and have all digits different?" % (n, 1000 * h, 1000 * (h + 1)))
        giai = (r"The number has four digits and its thousands digit is $%d$. A number divisible by $5$ without the digit $0$ must have units digit $5$." % h
                + XD8 + r"The other two digits are taken from the $%d$ digits different from $%d$ and $5$, and the order matters: $%d\cdot %d = %d$ ways." % (n - 2, h, n - 2, n - 3, kq))
        return de, kq, [(_C8(n - 2, 2), 5), (_A8(n, 2), 4), ((n - 2) ** 2, 4), (n * n, 4)], giai

    def trong_khoang_chan():
        n = random.randint(5, 9)
        h = random.randint(1, n)
        ch = [x for x in range(2, n + 1, 2) if x != h]
        kq = len(ch) * (n - 2)
        de = (r"From the digits $1$; $2$; $\ldots$; $%d$, how many even natural numbers can be formed that are greater than $%d$, less than $%d$ and have all digits different?" % (n, 100 * h, 100 * (h + 1)))
        giai = (r"The number has three digits and its hundreds digit is $%d$." % h
                + XD8 + r"The units digit is an even digit different from $%d$: $%d$ ways to choose." % (h, len(ch))
                + XD8 + r"The tens digit is different from the two chosen digits: $%d$ ways to choose." % (n - 2)
                + XD8 + r"So there are $%d\cdot %d = %d$ numbers." % (len(ch), n - 2, kq))
        return de, kq, [((n // 2) * n, 4), (len(ch) + n - 2, 1), (_A8(n - 1, 2), 4), (len(ch) * (n - 1), 4)], giai

    def bon_chu_so():
        loai = random.choice([0, 1])
        d = random.choice([3, 4])
        c0 = _A8(9, d - 1)
        if loai == 0:                                     # chia hết cho 5: tận cùng 0 hoặc 5
            c1, ten, cuoi, k = 8 * _A8(8, d - 2), r"is divisible by $5$", r"$5$", 1
        else:                                             # số chẵn: tận cùng 0 hoặc 2; 4; 6; 8
            c1, ten, cuoi, k = 4 * 8 * _A8(8, d - 2), r"is even", r"$2$, $4$, $6$ or $8$", 4
        de = r"How many natural numbers are there such that the number has $%d$ different digits and %s?" % (d, ten)
        sau = r"\cdot 8" if d == 3 else r"\cdot 8\cdot 7"
        giai = (r"$\bullet$ The last digit is $0$: the other digits are different from each other and from $0$, which gives $A_{9}^{%d} = %d$ numbers." % (d - 1, c0)
                + XD8 + r"$\bullet$ The last digit is %s: the first digit is different from $0$ and from the last digit, so there are $8$ ways; then choose the digits in between. There are $%s8%s = %d$ numbers."
                % (cuoi, r"4\cdot " if k == 4 else "", sau, c1)
                + XD8 + r"So there are $%d + %d = %d$ numbers." % (c0, c1, c0 + c1))
        return de, c0 + c1, [((k + 1) * c0, 4), (c1, 5), (c0, 5), (9 * 10 ** (d - 2) * (k + 1), 4)], giai
    return _cau8(socau, [trong_khoang_chia5, trong_khoang_chan, bon_chu_so], dang)


# ---------- VD138_C: chọn nhóm có đủ đại diện ba loại, có ít nhất hai, nhiều nhất hai ----------
NHOM8_BA = [
    (r"The school performing arts team has $%d$ students of grade 10, $%d$ students of grade 11 and $%d$ students of grade 12. Choose $4$ students to perform so that \textbf{every grade has at least one chosen student}. How many ways are there to choose?",
     r"grade 10", r"grade 11", r"grade 12"),
    (r"A box contains $%d$ red marbles, $%d$ blue marbles and $%d$ yellow marbles, all different from each other. Take $4$ marbles at the same time so that \textbf{all three colors appear}. How many ways are there to take them?",
     r"the red color", r"the blue color", r"the yellow color"),
    (r"Classes 10A, 10B and 10C have $%d$, $%d$ and $%d$ students, respectively, who sign up for the school duty team. The school chooses $4$ students so that \textbf{every class has at least one chosen student}. How many ways are there to choose?",
     r"class 10A", r"class 10B", r"class 10C"),
]


def _kieu_du_ba(mau):
    a, b, c = [random.randint(3, 7) for _ in range(3)]
    x, y, z = _C8(a, 2) * b * c, a * _C8(b, 2) * c, a * b * _C8(c, 2)
    kq, n = x + y + z, a + b + c
    giai = (r"When $4$ elements are chosen from three groups and every group is represented, one group gives $2$ elements and each of the other two groups gives $1$ element."
            + XD8 + r"$\bullet$ Two elements from %s: $C_{%d}^{2}\cdot %d\cdot %d = %d$ ways." % (mau[1], a, b, c, x)
            + XD8 + r"$\bullet$ Two elements from %s: $%d\cdot C_{%d}^{2}\cdot %d = %d$ ways." % (mau[2], a, b, c, y)
            + XD8 + r"$\bullet$ Two elements from %s: $%d\cdot %d\cdot C_{%d}^{2} = %d$ ways." % (mau[3], a, b, c, z)
            + XD8 + r"So the number of ways to choose is $%d + %d + %d = %d$." % (x, y, z, kq))
    return mau[0] % (a, b, c), kq, [(a * b * c * (n - 3), 9), (_C8(n, 4), 8), (x, 9), (_C8(n, 4) - _C8(a, 4) - _C8(b, 4) - _C8(c, 4), 8)], giai


NHOM8_HAI = [
    (r"A volunteer team has $%d$ men and $%d$ women. A group of $%d$ people is to be chosen with", r"nam", r"women"),
    (r"A bookcase has $%d$ storybooks and $%d$ science books, all different from each other. Lan chooses $%d$ books to take away with", r"storybooks", r"science books"),
    (r"A subject department has $%d$ math teachers and $%d$ computer science teachers. An exam-writing committee of $%d$ teachers is to be formed with", r"math teachers", r"computer science teachers"),
]


def _kieu_it_nhieu_hai(mau, it):
    a, b, s = random.randint(4, 8), random.randint(4, 7), random.choice([4, 5])
    ds = [j for j in range(s + 1) if (j >= 2 if it else j <= 2) and s - j <= a and j <= b]
    so = [_C8(b, j) * _C8(a, s - j) for j in ds]
    kq, n = sum(so), a + b
    de = mau[0] % (a, b, s) + " " + (r"\textbf{at least $2$ %s}. How many ways are there to choose?" if it else r"\textbf{at most $2$ %s}. How many ways are there to choose?") % mau[2]
    dong = []
    for j, v in zip(ds, so):
        dong.append(r"$\bullet$ $%d$ %s and $%d$ %s: $C_{%d}^{%d}\cdot C_{%d}^{%d} = %d$ ways." % (j, mau[2], s - j, mau[1], b, j, a, s - j, v))
    giai = XD8.join(dong) + XD8 + r"So the number of ways to choose is $%s = %d$." % (" + ".join("%d" % v for v in so), kq)
    dung2 = _C8(b, 2) * _C8(a, s - 2)
    if it:
        nhieu = [(dung2, 8), (_C8(b, 2) * _C8(n - 2, s - 2), 9), (_C8(n, s) - _C8(a, s), 8), (_C8(n, s), 8)]
    else:
        nhieu = [(dung2, 8), (kq - so[0], 9), (_C8(n, s) - kq, 84), (_C8(n, s), 8)]
    return de, kq, nhieu, giai


def _cac_kieu_vd138_c():
    return [lambda m=m: _kieu_du_ba(m) for m in NHOM8_BA] + [lambda m=m, i=i: _kieu_it_nhieu_hai(m, i) for m in NHOM8_HAI for i in (True, False)]


def L10_C8_B24_VD138_MC_C_01(socau, dang=1):
    """Chọn nhóm có đủ đại diện ba loại, có ít nhất hai hoặc nhiều nhất hai người của một loại; sáu bối cảnh.

    CLAUDE THEM 01/01/2027 - đối chiếu SGK Bài 23 (Vận dụng), SBT 8.24, co Lan duyet bang dang.
    """
    return _cau8(socau, _cac_kieu_vd138_c(), dang)


def L10_C8_B24_VD138_SA_C_01(socau):
    """Trả lời ngắn, cùng các kiểu bài với VD138_MC_C.

    CLAUDE THEM 01/01/2027 - co Lan duyet bang dang.
    """
    return _cau8(socau, _cac_kieu_vd138_c(), 2)


# ---------- VD138_D: công việc gồm nhiều công đoạn, mỗi công đoạn dùng tổ hợp hoặc chỉnh hợp ----------
def _kieu_doi_hinh():
    a, b, c = random.randint(4, 8), random.randint(4, 8), random.randint(3, 5)
    x, y, z = random.choice([(2, 3, 1), (3, 2, 1), (2, 2, 2), (3, 4, 3), (4, 3, 3)])
    p, q, r = _C8(a, x), _C8(b, y), _C8(c, z)
    de = (r"A soccer team has $%d$ defenders, $%d$ midfielders and $%d$ forwards. The coach has already chosen the goalkeeper and needs $%d$ defenders, $%d$ midfielders and $%d$ forwards for the starting lineup. How many ways are there to choose?" % (a, b, c, x, y, z))
    giai = (r"Choose the defenders: $C_{%d}^{%d} = %d$ ways. Choose the midfielders: $C_{%d}^{%d} = %d$ ways. Choose the forwards: $C_{%d}^{%d} = %d$ ways." % (a, x, p, b, y, q, c, z, r)
            + XD8 + r"By the multiplication rule, the number of ways to choose is $%d\cdot %d\cdot %d = %d$." % (p, q, r, p * q * r))
    return de, p * q * r, [(p + q + r, 7), (_A8(a, x) * _A8(b, y) * _A8(c, z), 1), (_C8(a + b + c, x + y + z), 8)], giai


BAN8 = [(r"A club has $%d$ members. The club needs to elect a board consisting of $1$ president, $1$ vice president and $%d$ committee members. How many ways are there to elect the board?"),
        (r"In class 10A, $%d$ students are nominated for the class committee, which consists of $1$ monitor, $1$ secretary and $%d$ vice monitors with the same role. How many ways are there to choose the class committee?")]


def _kieu_ban_quan_li(mau):
    n, k = random.randint(6, 12), random.choice([2, 3])
    x, y = _A8(n, 2), _C8(n - 2, k)
    giai = (r"The first two positions are different, so the order matters: $A_{%d}^{2} = %d$ ways." % (n, x)
            + XD8 + r"Choose the other $%d$ people, who have the same role, from $%d$ people: $C_{%d}^{%d} = %d$ ways." % (k, n - 2, n - 2, k, y)
            + XD8 + r"By the multiplication rule, the number of ways is $%d\cdot %d = %d$." % (x, y, x * y))
    return mau % (n, k), x * y, [(_C8(n, k + 2), 1), (x * _C8(n, k), 8), (x + y, 7), (_A8(n, k + 2), 1)], giai


def _kieu_trang_phuc():
    p = random.choice([2, 3])
    h, w = random.randint(p + 1, 7), random.randint(p + 1, 6)
    x, y = _A8(h, p), _A8(w, p)
    de = (r"A drama team has $%d$ different comedians, $%d$ different hats and $%d$ different wigs. Each comedian chooses one hat and one wig. How many ways are there to choose?" % (p, h, w))
    giai = (r"Give hats to the $%d$ comedians: $A_{%d}^{%d} = %d$ ways." % (p, h, p, x)
            + XD8 + r"Give wigs to the $%d$ comedians: $A_{%d}^{%d} = %d$ ways." % (p, w, p, y)
            + XD8 + r"By the multiplication rule, the number of ways is $%d\cdot %d = %d$." % (x, y, x * y))
    return de, x * y, [(_C8(h, p) * _C8(w, p), 1), (x + y, 7), ((h * w) ** p, 8), h * w * p], giai


def _kieu_chon_roi_phan_cong():
    a, b = random.randint(3, 6), random.randint(3, 6)
    i, j = random.choice([(2, 1), (1, 2), (2, 2)])
    s = i + j
    x, y, g = _C8(a, i), _C8(b, j), _hv(s)
    de = (r"A group has $%d$ boys and $%d$ girls. The teacher chooses $%d$ boys and $%d$ girls and then assigns these $%d$ students to $%d$ different tasks, one task per student. How many ways are there to do this?" % (a, b, i, j, s, s))
    giai = (r"Choose the boys: $C_{%d}^{%d} = %d$ ways. Choose the girls: $C_{%d}^{%d} = %d$ ways." % (a, i, x, b, j, y)
            + XD8 + r"Assign $%d$ students to $%d$ different tasks: $%d! = %d$ ways." % (s, s, s, g)
            + XD8 + r"By the multiplication rule, the number of ways is $%d\cdot %d\cdot %d = %d$." % (x, y, g, x * y * g))
    return de, x * y * g, [(x * y, 7), (_A8(a, i) * _A8(b, j), 7), (x * y + g, 7), (_A8(a + b, s), 8)], giai


def _cac_kieu_vd138_d():
    return [_kieu_doi_hinh, _kieu_trang_phuc, _kieu_chon_roi_phan_cong] + [lambda m=m: _kieu_ban_quan_li(m) for m in BAN8]


def L10_C8_B24_VD138_MC_D_01(socau, dang=1):
    """Công việc gồm nhiều công đoạn, mỗi công đoạn dùng tổ hợp, chỉnh hợp hoặc hoán vị; năm kiểu bài.

    CLAUDE THEM 01/01/2027 - đối chiếu SGK Bài 24 (Ví dụ 5, Vận dụng), SBT 8.10, co Lan duyet bang dang.
    """
    return _cau8(socau, _cac_kieu_vd138_d(), dang)


def L10_C8_B24_VD138_SA_D_01(socau):
    """Trả lời ngắn, cùng các kiểu bài với VD138_MC_D.

    CLAUDE THEM 01/01/2027 - co Lan duyet bang dang.
    """
    return _cau8(socau, _cac_kieu_vd138_d(), 2)


# ---------- VD138_E: xếp thành hàng theo nhóm ----------
def _kieu_xen_ke():
    k = random.choice([2, 3, 4])
    bang = random.choice([True, False])
    m = k if bang else k + 1
    nam, nu = (m, k) if random.random() < 0.5 else (k, m)
    kq = 2 * _hv(k) ** 2 if bang else _hv(m) * _hv(k)
    de = (r"For a photo, $%d$ boys and $%d$ girls stand in a row so that the boys and girls \textbf{alternate} (no two people standing next to each other are of the same gender). How many arrangements are there?" % (nam, nu))
    if bang:
        giai = (r"The number of boys equals the number of girls, so the first person on the left can be a boy or a girl: $2$ ways to choose the positions of the two groups."
                + XD8 + r"Arrange the boys in the positions for boys: $%d!$ ways; arrange the girls in the positions for girls: $%d!$ ways." % (k, k)
                + XD8 + r"So the number of arrangements is $2\cdot %d!\cdot %d! = %d$." % (k, k, kq))
    else:
        giai = (r"The larger group has $%d$ people and the other group has $%d$ people, so both ends of the row must be taken by the larger group; the positions of each group are determined." % (m, k)
                + XD8 + r"Arrange the group of $%d$ people: $%d!$ ways; arrange the group of $%d$ people: $%d!$ ways." % (m, m, k, k)
                + XD8 + r"So the number of arrangements is $%d!\cdot %d! = %d$." % (m, k, kq))
    return de, kq, [(_hv(k) ** 2, 9) if bang else (2 * kq, 9), (_hv(k + m), 8), (_hv(k) + _hv(m), 7), 2 * _hv(m)], giai


def _kieu_nhom_lien():
    a, b = random.randint(2, 4), random.randint(2, 4)
    ca_hai = random.choice([True, False])
    mau = random.choice([
        (r"A group of $%d$ boys and $%d$ girls sit on $%d$ adjacent seats in a movie theater so that ", r"the girls sit next to each other", r"all the boys sit together and all the girls sit together"),
        (r"Arrange $%d$ different math books and $%d$ different literature books in a row of $%d$ books on a shelf so that ", r"the literature books are next to each other", r"the books of the same subject are next to each other")])
    kq = 2 * _hv(a) * _hv(b) if ca_hai else _hv(a + 1) * _hv(b)
    de = mau[0] % (a, b, a + b) + r"\textbf{%s}. How many arrangements are there?" % mau[2 if ca_hai else 1]
    if ca_hai:
        giai = (r"Consider each group as a block; the two blocks can be arranged in $2$ ways."
                + XD8 + r"There are $%d!$ arrangements within the first block and $%d!$ arrangements within the second block." % (a, b)
                + XD8 + r"So the number of arrangements is $2\cdot %d!\cdot %d! = %d$." % (a, b, kq))
        nhieu = [(_hv(a) * _hv(b), 5), (_hv(a) + _hv(b), 7), (_hv(a + b), 8), (2, 5)]
    else:
        giai = (r"Consider the $%d$ elements that must be together as one block. Arrange this block with the other $%d$ elements: $%d! = %d$ ways." % (b, a, a + 1, _hv(a + 1))
                + XD8 + r"Arrange the elements within the block: $%d! = %d$ ways." % (b, _hv(b))
                + XD8 + r"So the number of arrangements is $%d\cdot %d = %d$." % (_hv(a + 1), _hv(b), kq))
        nhieu = [(_hv(a) * _hv(b), 5), (_hv(a + 1), 5), (_hv(a + b), 8), (2 * _hv(a + 1), 5)]
    return de, kq, nhieu, giai


def _kieu_cap():
    p = random.choice([3, 4])
    de = random.choice([
        r"There are $%d$ pairs of siblings going to the movies with $%d$ tickets for adjacent seats in a row. How many ways are there to seat them so that the two siblings of each pair always \textbf{sit next to each other}?",
        r"There are $%d$ singing duos with $%d$ different people standing in a row to greet the audience. How many arrangements are there such that the two people of each duo always \textbf{stand next to each other}?"]) % (p, 2 * p)
    kq = _hv(p) * 2 ** p
    giai = (r"Consider each pair as a block. Arrange the $%d$ blocks: $%d! = %d$ ways." % (p, p, _hv(p))
            + XD8 + r"Within each block, the two people can switch places in $2$ ways; there are $%d$ blocks, so there are $2^{%d} = %d$ ways." % (p, p, 2 ** p)
            + XD8 + r"So the number of arrangements is $%d\cdot %d = %d$." % (_hv(p), 2 ** p, kq))
    return de, kq, [(_hv(p), 5), (2 * _hv(p), 5), (_hv(2 * p), 8), (_hv(p) * 2 * p, 7)], giai


def _kieu_ngay_truoc():
    n = random.randint(4, 7)
    de = random.choice([
        r"In a presentation session, there are representatives of $%d$ groups, and each group presents once. Group A must present \textbf{immediately before} group B. How many ways are there to order the presentations?",
        r"Mr. Hung has $%d$ different tasks to do during the day, one at a time, and watering the plants must be done \textbf{immediately after} adding fertilizer. How many ways are there to order the tasks?"]) % n
    kq = _hv(n - 1)
    giai = (r"The two elements must be next to each other in exactly one order, so consider them as one block; there is only $1$ arrangement within the block."
            + XD8 + r"Arrange this block with the other $%d$ elements: $%d! = %d$ ways." % (n - 2, n - 1, kq))
    return de, kq, [(2 * kq, 8), (_hv(n), 8), (_hv(n - 2), 5), (_hv(n) // 2, 8)], giai


def _kieu_hai_dau_nam():
    a, b = random.randint(3, 5), random.randint(2, 3)
    n = a + b
    de = (r"Arrange $%d$ boys and $%d$ girls in a row so that the two people at the two ends are \textbf{both boys}. How many arrangements are there?" % (a, b))
    x, y = _A8(a, 2), _hv(n - 2)
    giai = (r"Choose two boys and place them at the two ends: $A_{%d}^{2} = %d$ ways." % (a, x)
            + XD8 + r"Arrange the other $%d$ people in the middle positions: $%d! = %d$ ways." % (n - 2, n - 2, y)
            + XD8 + r"So the number of arrangements is $%d\cdot %d = %d$." % (x, y, x * y))
    return de, x * y, [(_C8(a, 2) * y, 1), (_hv(n), 8), (x + y, 7), (2 * y, 8)], giai


XEP8_KIEU = [_kieu_xen_ke, _kieu_nhom_lien, _kieu_cap, _kieu_ngay_truoc, _kieu_hai_dau_nam]


def L10_C8_B24_VD138_MC_E_01(socau, dang=1):
    """Xếp thành hàng theo nhóm: xen kẽ, cả nhóm liền nhau, từng cặp cạnh nhau, ngay trước, hai đầu cùng nhóm.

    CLAUDE THEM 01/01/2027 - đối chiếu SBT 8.12, 8.23, 8.25, 8.28, 8.31, co Lan duyet bang dang.
    """
    return _cau8(socau, XEP8_KIEU, dang)


def L10_C8_B24_VD138_SA_E_01(socau):
    """Trả lời ngắn, cùng năm kiểu bài XEP8_KIEU với VD138_MC_E.

    CLAUDE THEM 01/01/2027 - co Lan duyet bang dang.
    """
    return _cau8(socau, XEP8_KIEU, 2)


TL8_XEP = [
    (r"For a photo, $%d$ boys and $%d$ girls stand in a row.", r"boys", r"girls", r"stand"),
    (r"Arrange $%d$ different math books and $%d$ different physics books in a row on a shelf.", r"math books", r"physics books", r"are placed"),
    (r"A circus sets the order of $%d$ animal acts and $%d$ acrobatic acts, all different from each other.", r"animal acts", r"acrobatic acts", r"are performed"),
]


def L10_C8_B24_VD138_TL_A_02(socau, dong=1):
    """Tự luận: xếp thứ tự hai nhóm; hai trong bốn câu hỏi (cả nhóm liền nhau, xen kẽ, hai đầu cùng nhóm, không có hai phần tử liền nhau).

    CLAUDE THEM 01/01/2027 - đối chiếu SBT 8.28, 8.31, co Lan duyet bang dang.
    """
    xoay, da_co, cauTN = _xoay8(len(TL8_XEP)), set(), ""
    while len(da_co) < socau:
        mau, x, y, v = TL8_XEP[next(xoay)]
        b = random.choice([2, 3])
        a = random.choice([b + 1, b + 2])
        debai = mau % (a, b)
        if debai in da_co and len(da_co) < 15:
            continue
        da_co.add(debai if debai not in da_co else debai + str(len(da_co)))
        n = a + b
        lien = _hv(a + 1) * _hv(b)
        y_lien = (r"How many arrangements are there such that all the %s %s next to each other?" % (y, v), "%d" % lien,
                  r"Consider the $%d$ %s as one block. Arrange this block with the $%d$ %s: $%d! = %d$ ways." % (b, y, a, x, a + 1, _hv(a + 1))
                  + XD8 + r"Arrange the elements within the block: $%d! = %d$ ways." % (b, _hv(b))
                  + XD8 + r"So the number of arrangements is $%d\cdot %d = %d$." % (_hv(a + 1), _hv(b), lien))
        dau = _A8(a, 2) * _hv(n - 2)
        y_dau = (r"How many arrangements are there such that the first and the last positions are both taken by %s?" % x, "%d" % dau,
                 r"Choose two of the %s for the first and the last positions: $A_{%d}^{2} = %d$ ways." % (x, a, _A8(a, 2))
                 + XD8 + r"Arrange the other $%d$ elements in the middle: $%d! = %d$ ways." % (n - 2, n - 2, _hv(n - 2))
                 + XD8 + r"So the number of arrangements is $%d\cdot %d = %d$." % (_A8(a, 2), _hv(n - 2), dau))
        tach = _hv(a) * _A8(a + 1, b)
        y_tach = (r"How many arrangements are there such that no two %s %s next to each other?" % (y, v), "%d" % tach,
                  r"Arrange the $%d$ %s first: $%d! = %d$ ways. This creates $%d$ gaps (including the two ends)." % (a, x, a, _hv(a), a + 1)
                  + XD8 + r"Place the $%d$ %s in $%d$ of the $%d$ gaps, at most one in each gap: $A_{%d}^{%d} = %d$ ways." % (b, y, b, a + 1, a + 1, b, _A8(a + 1, b))
                  + XD8 + r"So the number of arrangements is $%d\cdot %d = %d$." % (_hv(a), _A8(a + 1, b), tach))
        y_tat = ("How many ways are there to arrange them?", "%d" % _hv(n),
                 r"Each arrangement is a permutation of $%d$ elements, so the number of arrangements is $%d! = %d$." % (n, n, _hv(n)))
        cauTN += TL_answer_text(debai, random.choice([[y_tat, y_lien], [y_tat, y_dau], [y_lien, y_tach], [y_dau, y_tach], [y_lien, y_dau]]), 0, 0, dong)
    return cauTN


# ---------- VD138_F: xếp vào chỗ có điều kiện ----------
def _kieu_ghe_cua_so():
    w, t = random.randint(3, 5), random.randint(3, 5)
    k, m = random.randint(1, min(w, 3)), random.randint(1, 2)
    n = w + t
    de = (r"A coach has $%d$ empty seats left, of which $%d$ are window seats. A group of $%d$ passengers gets on, of whom $%d$ get carsick and want to \textbf{sit by the window}; the others can take any seats. How many ways are there to seat the group?" % (n, w, k + m, k))
    x, y = _A8(w, k), _A8(n - k, m)
    giai = (r"Seat the $%d$ carsick passengers on the $%d$ window seats: $A_{%d}^{%d} = %d$ ways." % (k, w, w, k, x)
            + XD8 + r"There are $%d$ empty seats left; seat the other $%d$ passengers: $A_{%d}^{%d} = %d$ ways." % (n - k, m, n - k, m, y)
            + XD8 + r"By the multiplication rule, the number of arrangements is $%d\cdot %d = %d$." % (x, y, x * y))
    return de, x * y, [(_A8(n, k + m), 8), (_C8(w, k) * _C8(n - k, m), 1), (x * _A8(t, m) if t >= m else 0, 8), (x + y, 7)], giai


def _kieu_o_do_xe():
    n = random.randint(5, 7)
    s = random.randint(1, 3)
    l = random.randint(2, min(3, n - s))
    de = (r"A parking lot has $%d$ spaces, of which $%d$ are narrow. Park $%d$ different cars in these $%d$ spaces, one car per space, given that $%d$ large cars \textbf{do not fit in the narrow spaces}. How many arrangements are there?" % (n, s, n, n, l))
    x, y = _A8(n - s, l), _hv(n - l)
    giai = (r"Park the $%d$ large cars in the $%d$ spaces that are not narrow: $A_{%d}^{%d} = %d$ ways." % (l, n - s, n - s, l, x)
            + XD8 + r"Park the other $%d$ cars in the remaining $%d$ spaces: $%d! = %d$ ways." % (n - l, n - l, n - l, y)
            + XD8 + r"By the multiplication rule, the number of arrangements is $%d\cdot %d = %d$." % (x, y, x * y))
    return de, x * y, [(_hv(n), 8), (_C8(n - s, l) * y, 1), (x + y, 7), (_hv(l) * y, 8)], giai


def _kieu_viec_can_nghe():
    n, v = random.randint(5, 7), 2
    f = random.randint(3, n - 1)
    de = (r"A store has $%d$ employees, of whom $%d$ speak English. The store assigns the $%d$ employees to $%d$ different jobs, one job per person, and $%d$ of the jobs \textbf{must be given to people who speak English}. How many assignments are there?" % (n, f, n, n, v))
    x, y = _A8(f, v), _hv(n - v)
    giai = (r"Choose people who speak English for these $%d$ jobs, where the order matters: $A_{%d}^{%d} = %d$ ways." % (v, f, v, x)
            + XD8 + r"Assign the other $%d$ jobs to the remaining $%d$ people: $%d! = %d$ ways." % (n - v, n - v, n - v, y)
            + XD8 + r"By the multiplication rule, the number of assignments is $%d\cdot %d = %d$." % (x, y, x * y))
    return de, x * y, [(_hv(n), 8), (_C8(f, v) * y, 1), (x + y, 7), (v * y, 8)], giai


def _kieu_khong_dung_dau():
    n = random.randint(5, 7)
    k = random.randint(1, 2)
    ten = r"An" if k == 1 else r"An and Binh"
    de = (r"Arrange $%d$ students, including %s, in a line so that %s \textbf{%s}. How many arrangements are there?" % (n, ten, ten, r"are both not at the front of the line" if k == 2 else r"is not at the front of the line"))
    x, y = n - k, _hv(n - 1)
    giai = (r"Front of the line: choose one of the other $%d$ students, which gives $%d$ ways." % (x, x)
            + XD8 + r"Arrange the remaining $%d$ students in the $%d$ positions behind: $%d! = %d$ ways." % (n - 1, n - 1, n - 1, y)
            + XD8 + r"By the multiplication rule, the number of arrangements is $%d\cdot %d = %d$." % (x, y, x * y))
    return de, x * y, [(_hv(n), 8), (k * y, 84), (y, 8), (x + y, 7)], giai


CHO8_KIEU = [_kieu_ghe_cua_so, _kieu_o_do_xe, _kieu_viec_can_nghe, _kieu_khong_dung_dau]


def L10_C8_B24_VD138_MC_F_01(socau, dang=1):
    """Xếp vào chỗ, giao việc có điều kiện cho một số phần tử (xếp các phần tử có điều kiện trước); bốn kiểu bài CHO8_KIEU.

    CLAUDE THEM 01/01/2027 - đối chiếu SBT 8.9, 8.30, co Lan duyet bang dang.
    """
    return _cau8(socau, CHO8_KIEU, dang)


def L10_C8_B24_VD138_SA_F_01(socau):
    """Trả lời ngắn, cùng bốn kiểu bài CHO8_KIEU với VD138_MC_F.

    CLAUDE THEM 01/01/2027 - co Lan duyet bang dang.
    """
    return _cau8(socau, CHO8_KIEU, 2)


# ---------- VD138_G: chọn xong chỉ còn một cách xếp ----------
def _kieu_son_nha():
    m, t = random.randint(7, 12), random.randint(3, 5)
    de = (r"Mr. Nam paints a building with $%d$ floors, one color per floor. The store has $%d$ shades of green. He wants the colors of the floors to \textbf{get lighter from bottom to top}. How many ways are there to choose the colors for the building?" % (t, m))
    kq = _C8(m, t)
    giai = (r"For each choice of $%d$ different shades, there is exactly $1$ arrangement that gets lighter from bottom to top." % t
            + XD8 + r"So the number of ways is the number of ways to choose $%d$ of the $%d$ shades: $C_{%d}^{%d} = %d$." % (t, m, m, t, kq))
    return de, kq, [(_A8(m, t), 1), (m ** t, 8), (m * t, 7), (_hv(t), 84)], giai


def _kieu_chu_so_tang():
    k, tang = random.randint(2, 6), random.choice([True, False])
    n = 9 if tang else 10
    kq = _C8(n, k)
    de = (r"How many natural numbers with $%d$ digits have digits in \textbf{%s} order from left to right?" % (k, r"increasing" if tang else r"decreasing"))
    if tang:
        ly = r"The first digit is not $0$ and the digits are increasing, so the digit $0$ does not appear; the digits are taken from the $9$ digits $1$; $2$; $\ldots$; $9$."
    else:
        ly = r"The digits are taken from the $10$ digits $0$; $1$; $\ldots$; $9$; since the digits are decreasing, the first digit is never $0$."
    giai = (ly + XD8 + r"For each choice of $%d$ different digits, there is exactly $1$ suitable arrangement." % k
            + XD8 + r"So there are $C_{%d}^{%d} = %d$ numbers." % (n, k, kq))
    return de, kq, [(_A8(n, k), 1), (_C8(19 - n, k), 8), (9 * _A8(9, k - 1), 8)], giai


def _kieu_xep_chieu_cao():
    n, k = random.randint(7, 14), random.randint(3, 5)
    de = (r"A team has $%d$ students with different heights. Choose $%d$ students and arrange them in a line \textbf{from shortest to tallest}. How many different lines can be formed?" % (n, k))
    kq = _C8(n, k)
    giai = (r"Once $%d$ students are chosen, there is only $1$ arrangement from shortest to tallest." % k
            + XD8 + r"So the number of lines is the number of ways to choose $%d$ of the $%d$ students: $C_{%d}^{%d} = %d$." % (k, n, n, k, kq))
    return de, kq, [(_A8(n, k), 1), (n * k, 7), (_hv(k), 84), (_C8(n, k) * k, 8)], giai


def _kieu_phat_the():
    n, k = random.randint(8, 15), random.randint(2, 4)
    de = (r"A box has $%d$ cards numbered from $1$ to $%d$. Take $%d$ cards at the same time and place them in a row so that the numbers are in \textbf{decreasing} order from left to right. How many different rows can be obtained?" % (n, n, k))
    kq = _C8(n, k)
    giai = (r"For each choice of $%d$ cards, there is exactly $1$ way to place them in decreasing order." % k
            + XD8 + r"So the number of rows is $C_{%d}^{%d} = %d$." % (n, k, kq))
    return de, kq, [(_A8(n, k), 1), (n * k, 7), (n ** k, 8), (_hv(k), 84)], giai


MOT_CACH8 = [_kieu_son_nha, _kieu_chu_so_tang, _kieu_xep_chieu_cao, _kieu_phat_the]


def L10_C8_B24_VD138_MC_G_01(socau, dang=1):
    """Chọn xong chỉ có một cách xếp (màu nhạt dần, chữ số tăng dần, từ thấp đến cao) nên dùng tổ hợp; bốn kiểu bài MOT_CACH8.

    CLAUDE THEM 01/01/2027 - đối chiếu SBT 8.8, co Lan duyet bang dang.
    """
    return _cau8(socau, MOT_CACH8, dang)


def L10_C8_B24_VD138_SA_G_01(socau):
    """Trả lời ngắn, cùng bốn kiểu bài MOT_CACH8 với VD138_MC_G.

    CLAUDE THEM 01/01/2027 - co Lan duyet bang dang.
    """
    return _cau8(socau, MOT_CACH8, 2)


# ---------- VD138_H: biết kết quả đếm, tìm số phần tử ----------
NGUOC8 = [
    (r"At a meeting, any two people shake hands exactly once. There are $%d$ handshakes in all. How many people are at the meeting?", 1, r"handshake"),
    (r"In a single round-robin chess tournament, any two players play exactly one game against each other. There are $%d$ games in all. How many players take part?", 1, r"game"),
    (r"After graduation, each member of a group of friends sends a postcard to each of the other members. The group has sent $%d$ postcards in all. How many friends are in the group?", 2, r"postcards"),
    (r"In a double round-robin soccer tournament with two rounds, any two teams play exactly one match against each other in each round. There are $%d$ matches in all. How many teams take part?", 2, r"matches"),
]


def _kieu_nguoc_cap(mau):
    de, lan, dv = mau
    n = random.randint(6, 20)
    so = n * (n - 1) * lan // 2
    tich = n * (n - 1)
    giai = (r"Let $n$ be the required number ($n \ge 2$)."
            + XD8 + (r"Each %s corresponds to a choice of $2$ elements where the order does not matter, so $C_n^2 = \dfrac{n(n-1)}{2} = %d$." % (dv, so) if lan == 1
                     else r"The number of %s is the number of ways to choose $2$ elements where the order matters, so $A_n^2 = n(n-1) = %d$." % (dv, so))
            + XD8 + r"Hence $n(n-1) = %d = %d\cdot %d$, so $n = %d$." % (tich, n, n - 1, n))
    return de % so, n, [n - 1, n + 1, (so // 2, 84), n + 2], giai


def _kieu_song_ca():
    n, p = random.randint(4, 9), random.choice([2, 3, 4])
    T = _C8(n, 2) * p
    de = (r"At a party, any two people sing a duet together exactly once; each duet lasts $%d$ minutes and the duets follow one another without a break. The duets last $%d$ minutes in all. How many people are at the party?" % (p, T))
    giai = (r"The number of duets is $%d : %d = %d$." % (T, p, T // p)
            + XD8 + r"Let $n$ be the number of people ($n \ge 2$). Then $C_n^2 = \dfrac{n(n-1)}{2} = %d$, that is, $n(n-1) = %d = %d\cdot %d$." % (T // p, 2 * (T // p), n, n - 1)
            + XD8 + r"So there are $%d$ people." % n)
    return de, n, [(T // p, 84), n - 1, n + 1, n + 2], giai


def _kieu_diem_tren_duong_tron():
    if random.random() < 0.5:
        t = random.randint(1, 4)
        n = 3 * t + 2
        ten, a, b = (r"the number of line segments whose endpoints are two of these points", 3, 2)
        ty = r"\dfrac{n-2}{3}"
        de_lon = r"the number of triangles whose vertices are three of these points"
    else:
        t = random.randint(1, 3)
        n = 4 * t + 3
        ten, a, b = (r"the number of triangles whose vertices are three of these points", 4, 3)
        ty = r"\dfrac{n-3}{4}"
        de_lon = r"the number of quadrilaterals whose vertices are four of these points"
    so_sanh = r"equal to" if t == 1 else r"$%d$ times" % t
    de = (r"Take $n$ distinct points on a circle ($n \ge 4$). Given that %s is %s %s. Find $n$." % (de_lon, so_sanh, ten))
    giai = (r"No three points on a circle are collinear, so each choice of points gives exactly one figure."
            + XD8 + r"According to the problem, $C_n^{%d} = %sC_n^{%d}$." % (a, "" if t == 1 else r"%d\cdot " % t, b)
            + XD8 + r"Since $C_n^{%d} = C_n^{%d}\cdot %s$, we have $%s = %d$, so $n = %d$." % (a, b, ty, ty, t, n))
    return de, n, [n - 1, n + 1, n + 2, n - 2], giai


def _cac_kieu_vd138_h():
    return [lambda m=m: _kieu_nguoc_cap(m) for m in NGUOC8] + [_kieu_song_ca, _kieu_diem_tren_duong_tron]


def L10_C8_B24_VD138_MC_H_01(socau, dang=1):
    """Biết số cái bắt tay, số trận đấu, số tam giác, ... tìm số người, số đội, số điểm; sáu kiểu bài.

    CLAUDE THEM 01/01/2027 - đối chiếu SBT 8.21, 8.32, co Lan duyet bang dang.
    """
    return _cau8(socau, _cac_kieu_vd138_h(), dang)


def L10_C8_B24_VD138_SA_H_01(socau):
    """Trả lời ngắn, cùng các kiểu bài với VD138_MC_H.

    CLAUDE THEM 01/01/2027 - co Lan duyet bang dang.
    """
    return _cau8(socau, _cac_kieu_vd138_h(), 2)


# ---------- VD138_I: sắp thứ tự có phần tử giống nhau (LUYỆN TẬP THÊM, ngoài YCCĐ) ----------
CHU8_LAP = ["THANH", "NHANH", "NGANG", "HANH", "TOANHOC", "KHOAHOC", "NGHIENG", "THANHCONG", "LOPHOC", "CHUCHOA", "TRANGTRI"]


def _dem_chu8(tu):
    return [(c, tu.count(c)) for c in dict.fromkeys(tu)]


def _kieu_chu_cai():
    tu = random.choice(CHU8_LAP)
    n, lap = len(tu), [(c, k) for c, k in _dem_chu8(tu) if k > 1]
    mau = 1
    for _, k in lap:
        mau *= _hv(k)
    kq = _hv(n) // mau
    de = (r"Mai has $%d$ cards, each with one letter, which form the string %s. Mai arranges these $%d$ cards in a row in different orders (the resulting string may have no meaning). How many different strings can be obtained, including the string %s?" % (n, tu, n, tu))
    con, buoc, tich = n, [], []
    for c, k in lap:
        buoc.append(r"Choose $%d$ positions for the $%d$ letters %s among $%d$ positions: $C_{%d}^{%d} = %d$ ways." % (k, k, c, con, con, k, _C8(con, k)))
        tich.append("%d" % _C8(con, k))
        con -= k
    if con:
        buoc.append(r"Arrange the remaining $%d$ letters (all different) in the remaining $%d$ positions: $%d! = %d$ ways." % (con, con, con, _hv(con)) if con > 1
                    else r"The remaining letter takes the remaining position: $1$ way.")
        tich.append("%d" % _hv(con))
    giai = XD8.join(buoc) + XD8 + r"By the multiplication rule, the number of strings is $%s = %d$." % (r"\cdot ".join(tich), kq)
    return de, kq, [(_hv(n), 9), (_hv(n) // 2 if mau != 2 else _hv(n - 1), 9), (_hv(len(_dem_chu8(tu))), 8), kq // 2], giai


def _kieu_chu_so_lap():
    m, r = random.randint(2, 4), random.randint(2, 3)
    n = m + r
    cs = random.sample(range(1, 10), m + 1)
    lap, khac = cs[0], sorted(cs[1:])
    kq = _C8(n, r) * _hv(m)
    de = (r"How many natural numbers with $%d$ digits are there such that the digit $%d$ appears exactly $%d$ times and each of the digits %s appears exactly once?"
          % (n, lap, r, "; ".join("$%d$" % x for x in khac)))
    giai = (r"Choose $%d$ of the $%d$ positions for the digit $%d$: $C_{%d}^{%d} = %d$ ways." % (r, n, lap, n, r, _C8(n, r))
            + XD8 + r"Arrange the other $%d$ digits in the remaining $%d$ positions: $%d! = %d$ ways." % (m, m, m, _hv(m))
            + XD8 + r"By the multiplication rule, there are $%d\cdot %d = %d$ numbers." % (_C8(n, r), _hv(m), kq))
    return de, kq, [(_hv(n), 9), (_A8(n, r) * _hv(m), 1), (_C8(n, r) + _hv(m), 7), (_hv(m + 1), 8)], giai


def _kieu_bi_giong():
    a, b = random.randint(2, 6), random.randint(2, 5)
    n = a + b
    kq = _C8(n, a)
    de = (r"There are $%d$ identical red marbles and $%d$ identical blue marbles. Arrange all these marbles in a row. How many different arrangements are there?" % (a, b))
    giai = (r"Marbles of the same color are identical, so an arrangement is determined by the $%d$ positions of the red marbles." % a
            + XD8 + r"The number of ways to choose $%d$ of the $%d$ positions is $C_{%d}^{%d} = %d$." % (a, n, n, a, kq))
    return de, kq, [(_hv(n), 9), (_A8(n, a), 1), (_hv(a) * _hv(b), 9), (a * b, 7)], giai


LAP8_KIEU = [_kieu_chu_cai, _kieu_chu_so_lap, _kieu_bi_giong]


def L10_C8_B24_VD138_MC_I_01(socau, dang=1):
    """LUYỆN TẬP THÊM (vượt YCCĐ): sắp thứ tự có phần tử giống nhau, giải bằng cách chọn vị trí; ba kiểu bài LAP8_KIEU.

    CLAUDE THEM 01/01/2027 - đối chiếu SBT 8.35, co Lan duyet bang dang.
    """
    return _cau8(socau, LAP8_KIEU, dang)


def L10_C8_B24_VD138_SA_I_01(socau):
    """LUYỆN TẬP THÊM (vượt YCCĐ): trả lời ngắn, cùng ba kiểu bài LAP8_KIEU với VD138_MC_I.

    CLAUDE THEM 01/01/2027 - co Lan duyet bang dang.
    """
    return _cau8(socau, LAP8_KIEU, 2)


# ---------- TH134_C: tìm n từ đẳng thức có chỉnh hợp, tổ hợp (LUYỆN TẬP THÊM, ngoài YCCĐ) ----------
def _kieu_tim_n(loai):
    n = random.randint(4, 15)
    if loai == 0:                                         # A_n^2 = k
        N = n * (n - 1)
        vt, pt = r"A_n^2 = %d" % N, r"n(n-1) = %d" % N
    elif loai == 1:                                       # C_n^2 = k
        N = _C8(n, 2)
        vt, pt = r"C_n^2 = %d" % N, r"\dfrac{n(n-1)}{2} = %d" % N
    elif loai == 2:                                       # A_n^2 + m C_n^2 = N
        m = random.choice([2, 4, 6])
        N = n * (n - 1) * (1 + m // 2)
        vt, pt = r"A_n^2 + %dC_n^2 = %d" % (m, N), r"n(n-1) + %s = %d" % (r"n(n-1)" if m == 2 else r"%dn(n-1)" % (m // 2), N)
    elif loai == 3:                                       # C_n^1 + C_n^2 = N
        N = n + _C8(n, 2)
        vt, pt = r"C_n^1 + C_n^2 = %d" % N, r"n + \dfrac{n(n-1)}{2} = %d" % N
    else:                                                 # A_n^2 - C_n^1 = N
        N = n * (n - 1) - n
        vt, pt = r"A_n^2 - C_n^1 = %d" % N, r"n(n-1) - n = %d" % N
    b, c = {0: (-1, -n * (n - 1)), 1: (-1, -n * (n - 1)), 2: (-1, -n * (n - 1)), 3: (1, -n * (n + 1)), 4: (-2, -n * (n - 2))}[loai]
    kia = -b - n
    bac1 = {-1: "- n", 1: "+ n", -2: "- 2n"}[b]
    de = random.choice([r"Find the natural number $n$ such that $%s$.", r"Given that $n$ is a natural number such that $%s$. What is the value of $n$?"]) % vt
    giai = (r"Condition: $n \ge 2$, $n \in \mathbb{N}$."
            + XD8 + r"We have $%s$, that is, $n^2 %s - %d = 0$." % (pt, bac1, -c)
            + XD8 + r"The equation has two roots $n = %d$ and $n = %d$; only $n = %d$ satisfies the condition." % (n, kia, n))
    return de, n, [(-kia, 9) if -kia != n else n + 3, (n + 1, 9), (n - 1, 9), n + 2], giai


def L10_C8_B24_TH134_MC_C_01(socau, dang=1):
    """LUYỆN TẬP THÊM (vượt YCCĐ): tìm n từ đẳng thức chứa chỉnh hợp, tổ hợp; năm dạng đẳng thức đưa về phương trình bậc hai.

    CLAUDE THEM 01/01/2027 - đối chiếu SBT, bài tập ôn tập cuối năm 10, co Lan duyet bang dang.
    """
    return _cau8(socau, [lambda k=k: _kieu_tim_n(k) for k in range(5)], dang)


def L10_C8_B24_TH134_SA_C_01(socau):
    """LUYỆN TẬP THÊM (vượt YCCĐ): trả lời ngắn, cùng năm dạng đẳng thức với TH134_MC_C.

    CLAUDE THEM 01/01/2027 - co Lan duyet bang dang.
    """
    return _cau8(socau, [lambda k=k: _kieu_tim_n(k) for k in range(5)], 2)


# ---------- TH139_A_02, TH140_A_02: khai triển nhị thức có hai biến ----------
def _hang8(c, i, j):
    """Đơn thức c.x^i.y^j (không dấu ngoài)."""
    bien = ("" if i == 0 else _luy8(i)) + ("" if j == 0 else _luy8(j, "y"))
    return ("" if c == 1 and bien else "-" if c == -1 and bien else "%d" % c) + bien


def _da_thuc2(hs):
    """Đa thức hai biến: tổng hs[k].x^(n-k).y^k."""
    n = len(hs) - 1
    s = ""
    for k, c in enumerate(hs):
        h = _hang8(abs(c), n - k, k)
        s += (("-" if c < 0 else "") if not s else " - " if c < 0 else " + ") + h
    return "$" + s + "$"


def _lt8(c, x, e):
    """(c.x)^e viết gọn: x^3, (2x)^3, 2x khi e = 1, rỗng khi e = 0."""
    if e == 0:
        return ""
    goc = _hang8(c, 1, 0) if x == "x" else _hang8(c, 0, 1)
    if e == 1 and c > 0:
        return goc if c == 1 else r"\cdot %s" % goc
    return (goc if c == 1 else r"\left(%s\right)" % goc) + ("" if e == 1 else "^{%d}" % e)


def _nhi_thuc2(a, b):
    return r"%sx %s %sy" % ("" if a == 1 else a, "+" if b > 0 else "-", "" if abs(b) == 1 else abs(b))


def _bo_ab8(socau):
    """Các cặp hệ số (a, b) khác nhau, không lấy a = 1, |b| = 1."""
    tat = [(a, b) for a in (1, 2, 3) for b in (1, 2, 3, -1, -2, -3) if not (a == 1 and abs(b) == 1) and abs(a) != abs(b)]
    i = _xoay8(len(tat))
    return [tat[next(i)] for _ in range(socau)]


def _khai_trien2(socau, dang, n):
    cau = ""
    for a, b in _bo_ab8(socau):
        C = [_C8(n, k) for k in range(n + 1)]
        hs = [C[k] * a ** (n - k) * b ** k for k in range(n + 1)]
        quen = [C[k] * (a if k < n else 1) * (b if k > 0 else 1) for k in range(n + 1)]
        dung = _da_thuc2(hs)
        nhieu = [loi(1, _da_thuc2(quen)), loi(2, _da_thuc2([a ** (n - k) * b ** k for k in range(n + 1)])),
                 loi(3, _da_thuc2([abs(v) if b < 0 else v * (-1) ** k for k, v in enumerate(hs)]))]
        ax, by = _hang8(a, 1, 0), _hang8(b, 0, 1)
        dong = [r"$C_{%d}^{%d}%s%s = %s$" % (n, k, _lt8(a, "x", n - k), _lt8(b, "y", k), _hang8(hs[k], n - k, k)) for k in range(n + 1)]
        giai = (r"Apply the expansion formula for $\left(u + v\right)^{%d}$ with $u = %s$, $v = %s$. The terms are, in order:" % (n, ax, by)
                + XD8 + (";" + XD8).join(dong) + "." + XD8 + r"Adding them gives %s." % dung)
        cau += MC_SA_answer_text(r"Which of the following is the binomial expansion of $\left(%s\right)^{%d}$?" % (_nhi_thuc2(a, b), n), dung, nhieu, giai, 0, 0, dang)
    return cau


def _he_so2(n):
    a, b = _bo_ab8(1)[0]
    k = random.randint(1, n - 1)
    c, kq = _C8(n, k), _C8(n, k) * a ** (n - k) * b ** k
    de = r"Find the coefficient of $%s$ in the expansion of $\left(%s\right)^{%d}$." % (_hang8(1, n - k, k), _nhi_thuc2(a, b), n)
    giai = (r"The term containing $%s$ is $C_{%d}^{%d}%s%s$." % (_hang8(1, n - k, k), n, k, _lt8(a, "x", n - k), _lt8(b, "y", k))
            + XD8 + r"The required coefficient is $%d\cdot %d\cdot %s = %d$." % (c, a ** (n - k), _ng8(b ** k), kq))
    return de, kq, [(-kq, 3), (a ** (n - k) * b ** k, 2), (c * a * b, 1), (c * a ** k * b ** (n - k), 6)], giai


def L10_C8_B25_TH139_MC_A_02(socau, dang=1):
    """Khai triển nhị thức (ax + by)^4 có hai biến.

    CLAUDE THEM 01/01/2027 - đối chiếu SGK 8.12, SBT 8.13, co Lan duyet bang dang.
    """
    return _khai_trien2(socau, dang, 4)


def L10_C8_B25_TH140_MC_A_02(socau, dang=1):
    """Khai triển nhị thức (ax + by)^5 có hai biến.

    CLAUDE THEM 01/01/2027 - đối chiếu SGK 8.12, co Lan duyet bang dang.
    """
    return _khai_trien2(socau, dang, 5)


def L10_C8_B25_TH139_SA_A_02(socau):
    """Trả lời ngắn: hệ số của một đơn thức trong khai triển (ax + by)^4.

    CLAUDE THEM 01/01/2027 - co Lan duyet bang dang.
    """
    return _cau8(socau, [lambda: _he_so2(4)], 2)


def L10_C8_B25_TH140_SA_A_02(socau):
    """Trả lời ngắn: hệ số của một đơn thức trong khai triển (ax + by)^5.

    CLAUDE THEM 01/01/2027 - co Lan duyet bang dang.
    """
    return _cau8(socau, [lambda: _he_so2(5)], 2)


# ---------- VD141_B: tổng, hiệu hai khai triển; biểu thức chứa căn bậc hai ----------
def _kieu_tong_hieu():
    n, a, dau = random.choice([4, 5]), random.randint(1, 5), random.choice([1, -1])
    con = [k for k in range(n + 1) if (k % 2 == 0) == (dau == 1)]          # các k (số mũ của a) không bị triệt tiêu
    k = random.choice([x for x in con if 0 < x])
    m = n - k                                                                # số mũ của x
    c = _C8(n, k) * a ** k
    d = "+" if dau == 1 else "-"
    P = r"\left(x + %d\right)^{%d} %s \left(x - %d\right)^{%d}" % (a, n, d, a, n)
    ten = r"the coefficient of $%s$" % _luy8(m) if m else r"the term that does not contain $x$"
    de = r"Simplify the expression $P = %s$ into a polynomial. Find %s in this polynomial." % (P, ten)
    sau = r"coefficient of $%s$" % _luy8(m) if m else r"constant term"
    giai = (r"In the expansion of $\left(x + %d\right)^{%d}$, the %s is $C_{%d}^{%d}\cdot %d^{%d} = %d$." % (a, n, sau, n, k, a, k, c)
            + XD8 + r"In the expansion of $\left(x - %d\right)^{%d}$, the %s is $C_{%d}^{%d}\cdot \left(-%d\right)^{%d} = %d$." % (a, n, sau, n, k, a, k, c * (-1) ** k)
            + XD8 + r"So the required result is $%d %s %s = %d$." % (c, d, _ng8(c * (-1) ** k), 2 * c))
    return de, 2 * c, [(c, 84), (0, 80), (2 * a ** k, 1), (2 * _C8(n, k) * a, 8), (-2 * c, 80)], giai


def _can8(n, p, q):
    """(p + căn q)^n = u + v.căn q."""
    u = sum(_C8(n, k) * p ** (n - k) * q ** (k // 2) for k in range(0, n + 1, 2))
    v = sum(_C8(n, k) * p ** (n - k) * q ** (k // 2) for k in range(1, n + 1, 2))
    return u, v


def _dong_can8(n, p, q):
    """Khai triển (p + căn q)^n viết từng số hạng."""
    ra = []
    for k in range(n + 1):
        c, m = _C8(n, k) * p ** (n - k), q ** (k // 2)
        so = "%d" % (c * m) if 1 in (c, m) else r"%d\cdot %d" % (c, m)
        ra.append(so if k % 2 == 0 else ("" if so == "1" else so) + r"\sqrt{%d}" % q)
    return " + ".join(ra)


def _kieu_can_a_b():
    n, p, q = random.choice([4, 5]), random.randint(1, 3), random.choice([2, 3, 5])
    u, v = _can8(n, p, q)
    hoi = random.choice(["a", "b", "a + b", "a - b"])
    kq = {"a": u, "b": v, "a + b": u + v, "a - b": u - v}[hoi]
    de = (r"Given that $\left(%d + \sqrt{%d}\right)^{%d} = a + b\sqrt{%d}$, where $a$, $b$ are integers. Find $%s$." % (p, q, n, q, hoi))
    giai = (r"By the binomial theorem:"
            + XD8 + r"$\left(%d + \sqrt{%d}\right)^{%d} = %s$." % (p, q, n, _dong_can8(n, p, q))
            + XD8 + r"Grouping the terms without the radical and the terms with $\sqrt{%d}$, we get $%d + %d\sqrt{%d}$, so $a = %d$, $b = %d$." % (q, u, v, q, u, v)
            + (XD8 + r"So $%s = %d$." % (hoi, kq) if len(hoi) > 1 else ""))
    nh = {"a": [(v, 84), (p ** n, 8)], "b": [(u, 84), _C8(n, 1) * p ** (n - 1)], "a + b": [(u - v, 80), (u, 84), (v, 84)], "a - b": [(u + v, 80), (v - u, 80)]}[hoi]
    return de, kq, nh + [(p ** n + q * q, 8), kq + 2, kq - 2], giai


def _kieu_can_tong_hieu():
    n, p, q = random.choice([4, 5]), random.randint(1, 4), random.choice([2, 3, 5, 7])
    u, v = _can8(n, p, q)
    tong = random.choice([True, False])
    if tong:
        de = r"What is the value of the expression $\left(%d + \sqrt{%d}\right)^{%d} + \left(%d - \sqrt{%d}\right)^{%d}$?" % (p, q, n, p, q, n)
        kq = 2 * u
        cuoi = r"When we add, the terms with $\sqrt{%d}$ cancel out, and the result is $2\cdot %d = %d$." % (q, u, kq)
        nhieu = [(u, 84), (2 * p ** n, 8), (0, 80), (2 * v, 84)]
    else:
        de = r"Given that $\left(%d + \sqrt{%d}\right)^{%d} - \left(%d - \sqrt{%d}\right)^{%d} = m\sqrt{%d}$, where $m$ is an integer. Find $m$." % (p, q, n, p, q, n, q)
        kq = 2 * v
        cuoi = r"When we subtract, the terms without the radical cancel out, and the difference is $2\cdot %d\sqrt{%d} = %d\sqrt{%d}$. So $m = %d$." % (v, q, kq, q, kq)
        nhieu = [(v, 84), 2 * n * p ** (n - 1), (2 * u, 84), 2 * v + 2 * q]
    giai = (r"$\left(%d + \sqrt{%d}\right)^{%d} = %s = %d + %d\sqrt{%d}$." % (p, q, n, _dong_can8(n, p, q), u, v, q)
            + XD8 + r"Replacing $\sqrt{%d}$ with $-\sqrt{%d}$, the terms with odd powers of $\sqrt{%d}$ change sign: $\left(%d - \sqrt{%d}\right)^{%d} = %d - %d\sqrt{%d}$." % (q, q, q, p, q, n, u, v, q)
            + XD8 + cuoi)
    return de, kq, nhieu, giai


TONG8_KIEU = [_kieu_tong_hieu, _kieu_can_a_b, _kieu_can_tong_hieu]


def L10_C8_B25_VD141_MC_B_01(socau, dang=1):
    """Tổng, hiệu hai khai triển (x + a)^n và (x - a)^n; biểu thức (p + căn q)^n viết dạng a + b.căn q; ba kiểu bài TONG8_KIEU.

    CLAUDE THEM 01/01/2027 - đối chiếu SGK 8.12, 8.14; SBT 8.27, 8.36, co Lan duyet bang dang.
    """
    return _cau8(socau, TONG8_KIEU, dang)


def L10_C8_B25_VD141_SA_B_01(socau):
    """Trả lời ngắn, cùng ba kiểu bài TONG8_KIEU với VD141_MC_B.

    CLAUDE THEM 01/01/2027 - co Lan duyet bang dang.
    """
    return _cau8(socau, TONG8_KIEU, 2)


# ---------- VD141_C: tính gần đúng bằng các số hạng đầu của khai triển ----------
def _kieu_gan_dung():
    n, d, so = random.choice([4, 5]), random.choice([1, 2, 3, 4, 5, -1, -2, -3]), random.choice([2, 3])
    x = Fraction(d, 100)
    gt = 1 + n * x + (_C8(n, 2) * x * x if so == 3 else 0)
    nh = "%s %s" % ("1", ("+ " if d > 0 else "- ") + _tp8(abs(d) / 100))
    de = (r"Using the first %s of the expansion of $\left(%s\right)^{%d}$, the approximate value obtained for $%s^{%d}$ is" % (r"two terms" if so == 2 else r"three terms", nh, n, _tp8(1 + d / 100), n))
    ba = r"; $C_{%d}^{2}\cdot %s^{2} = %s$" % (n, _ngt8(x), _tp8(float(_C8(n, 2) * x * x))) if so == 3 else ""
    giai = (r"The first terms of the expansion are $1$; $C_{%d}^{1}\cdot %s = %s$" % (n, _ngt8(x), _tp8(float(n * x))) + ba + "."
            + XD8 + r"So $%s^{%d} \approx %s$." % (_tp8(1 + d / 100), n, r"1 %s %s%s = %s" % ("+" if d > 0 else "-", _tp8(abs(float(n * x))), r" + %s" % _tp8(float(_C8(n, 2) * x * x)) if so == 3 else "", _tp8(float(gt)))))
    sai = [(_tp8(float(1 + x)), 1), (_tp8(float(1 - n * x)), 80), (_tp8(float(1 + n * x + (n * x * x if so == 3 else 0))) if so == 3 else _tp8(float(1 + n * x + x * x)), 1 if so == 3 else 8),
           (_tp8(float(1 + n * x)), 8) if so == 3 else _tp8(float(1 + (n + 1) * x))]
    return de, _tp8(float(gt)), sai, giai


def _ngt8(x):
    s = _tp8(float(x))
    return s if x >= 0 else r"\left(%s\right)" % s


def _kieu_sai_so():
    n, d = random.choice([4, 5]), random.choice([5, 6, 7, 8, 9, 10, 15])
    x = d / 100
    gan, dung = 1 + n * x, (1 + x) ** n
    kq = round(dung - gan + 1e-12, 2)
    de = (r"Nam uses the first two terms of the expansion of $\left(1 + %s\right)^{%d}$ to approximate $%s^{%d}$. Use a calculator to find the absolute error of this approximation (round to the nearest hundredth)." % (_tp8(x), n, _tp8(1 + x), n))
    giai = (r"The approximate value is $1 + %d\cdot %s = %s$." % (n, _tp8(x), _tp8(gan))
            + XD8 + r"Using a calculator, $%s^{%d} \approx %s$." % (_tp8(1 + x), n, _tp8(dung, 4))
            + XD8 + r"The absolute error is $\left|%s - %s\right| \approx %s$." % (_tp8(dung, 4), _tp8(gan), _tp8(kq, 2)))
    return de, _tp8(kq, 2), [(_tp8(dung, 2), 84), (_tp8(gan, 2), 84), (_tp8(n * x, 2), 84), _tp8(kq + 0.01, 2), _tp8(kq + 0.02, 2)], giai


TANG8 = [
    (r"The population of a province is now $%d$ thousand people. Suppose that each year the population increases by $%s\%%$ compared with the previous year. Using the first two terms of the expansion of $\left(1 + %s\right)^{%d}$, estimate the population of the province after $%d$ years (in thousands of people).", r"thousand people", 1, 5),
    (r"Mr. Hoa deposits $%d$ million dong in a bank at an interest rate of $%s\%%$ per year, and the interest of each year is added to the principal. Using the first two terms of the expansion of $\left(1 + %s\right)^{%d}$, estimate the amount Mr. Hoa has after $%d$ years (in millions of dong).", r"million dong", 8, 14),
    (r"A planted forest now has $%d$ thousand trees. Suppose that each year the number of trees increases by $%s\%%$ compared with the previous year. Using the first two terms of the expansion of $\left(1 + %s\right)^{%d}$, estimate the number of trees in the forest after $%d$ years (in thousands of trees).", r"thousand trees", 4, 12),
]


def _so_tang8(tu, den):
    """(số ban đầu, phần trăm tăng, số năm) để kết quả ước tính là số nguyên; mức tăng từ tu/2 đến den/2 (%)."""
    while True:
        P, r2, n = random.randint(2, 18) * 50, random.randint(tu, den), random.choice([4, 5])      # r = r2 / 2 (%)
        if P * n * r2 % 200 == 0:
            return P, r2, n


def _kieu_tang_truong(mau):
    de, dv, tu, den = mau
    P, r2, n = _so_tang8(tu, den)
    r, tang = r2 / 2, P * n * r2 // 200
    x = _tp8(r / 100)
    mot = P * (200 + r2) / 200
    giai = (r"Each year the quantity is multiplied by $1 + %s$, so after $%d$ years it is $%d\cdot \left(1 + %s\right)^{%d}$ (%s)." % (x, n, P, x, n, dv)
            + XD8 + r"Using the first two terms: $\left(1 + %s\right)^{%d} \approx 1 + %d\cdot %s = %s$." % (x, n, n, x, _tp8(1 + n * r / 100))
            + XD8 + r"The estimate is $%d\cdot %s = %d$ (%s)." % (P, _tp8(1 + n * r / 100), P + tang, dv))
    return (de % (P, _tp8(r), x, n, n), "%d" % (P + tang),
            [(_tp8(mot), 1), ("%d" % tang, 84), ("%d" % (P - tang), 80), "%d" % (P + 2 * tang), "%d" % (P + tang + 5)], giai)


def _cac_kieu_vd141_c():
    return [_kieu_gan_dung, _kieu_sai_so] + [lambda m=m: _kieu_tang_truong(m) for m in TANG8]


def L10_C8_B25_VD141_MC_C_01(socau, dang=1):
    """Dùng các số hạng đầu của khai triển để tính gần đúng, tìm sai số tuyệt đối, ước tính dân số, tiền gửi; năm kiểu bài.

    CLAUDE THEM 01/01/2027 - đối chiếu SGK Bài 25 (Vận dụng), 8.15, 8.16; SBT 8.15, co Lan duyet bang dang.
    """
    return _cau8t(socau, _cac_kieu_vd141_c(), dang)


def L10_C8_B25_VD141_SA_C_01(socau):
    """Trả lời ngắn, cùng các kiểu bài với VD141_MC_C.

    CLAUDE THEM 01/01/2027 - co Lan duyet bang dang.
    """
    return _cau8t(socau, _cac_kieu_vd141_c(), 2)


def L10_C8_B25_VD141_TL_A_02(socau, dong=1):
    """Tự luận: tính gần đúng bằng hai số hạng đầu rồi tìm sai số tuyệt đối; hoặc lập công thức sau n năm rồi ước tính.

    CLAUDE THEM 01/01/2027 - đối chiếu SGK 8.15, 8.16, co Lan duyet bang dang.
    """
    xoay, da_co, cauTN = _xoay8(4), set(), ""
    while len(da_co) < socau:
        k = next(xoay)
        if k == 3:
            n, d = random.choice([4, 5]), random.randint(2, 9)
            x = d / 100
            gan, dung = 1 + n * x, (1 + x) ** n
            debai = r"Consider the binomial expansion of $\left(1 + %s\right)^{%d}$." % (_tp8(x), n)
            y1 = (r"Use the first two terms of the expansion to find an approximate value of $%s^{%d}$." % (_tp8(1 + x), n), _tp8(gan),
                  r"The first two terms are $C_{%d}^{0} = 1$ and $C_{%d}^{1}\cdot %s = %s$." % (n, n, _tp8(x), _tp8(n * x))
                  + XD8 + r"So $%s^{%d} \approx 1 + %s = %s$." % (_tp8(1 + x), n, _tp8(n * x), _tp8(gan)))
            y2 = (r"Use a calculator to compute $%s^{%d}$, then find the absolute error of the approximate value in part a) (round to the nearest thousandth)." % (_tp8(1 + x), n),
                  _tp8(dung - gan, 3),
                  r"We have $%s^{%d} \approx %s$." % (_tp8(1 + x), n, _tp8(dung, 5))
                  + XD8 + r"The absolute error is $\left|%s - %s\right| \approx %s$." % (_tp8(dung, 5), _tp8(gan), _tp8(dung - gan, 3)))
        else:
            dan, dv, dl, tu, den = [
                (r"The population of a city is now $%d$ thousand people. Suppose that each year the population increases by $%s\%%$ compared with the previous year.", r"thousand people", r"the population of the city", 1, 5),
                (r"Ms. Hoa has a savings deposit of $%d$ million dong at an interest rate of $%s\%%$ per year, and the interest of each year is added to the principal.", r"million dong", r"the amount Ms. Hoa has", 8, 14),
                (r"A farm now has $%d$ thousand fish. Suppose that each year the number of fish increases by $%s\%%$ compared with the previous year.", r"thousand fish", r"the number of fish on the farm", 4, 12)][k]
            P, r2, n = _so_tang8(tu, den)
            r, kq = r2 / 2, P + P * n * r2 // 200
            x = _tp8(r / 100)
            debai = dan % (P, _tp8(r))
            y1 = (r"Write an expression for %s after $%d$ years (unit: %s)." % (dl, n, dv), r"%d\cdot \left(1 + %s\right)^{%d}" % (P, x, n),
                  r"After $1$ year, the quantity is $%d + %d\cdot %s = %d\cdot \left(1 + %s\right)$." % (P, P, x, P, x)
                  + XD8 + r"Each year the quantity is multiplied by $1 + %s$, so after $%d$ years it is $%d\cdot \left(1 + %s\right)^{%d}$." % (x, n, P, x, n))
            y2 = (r"Using the first two terms of the expansion of $\left(1 + %s\right)^{%d}$, estimate %s after $%d$ years (unit: %s)." % (x, n, dl, n, dv), "%d" % kq,
                  r"$\left(1 + %s\right)^{%d} \approx 1 + %d\cdot %s = %s$." % (x, n, n, x, _tp8(1 + n * r / 100))
                  + XD8 + r"The estimated quantity is $%d\cdot %s = %d$ (%s)." % (P, _tp8(1 + n * r / 100), kq, dv))
        if debai in da_co:
            continue
        da_co.add(debai)
        cauTN += TL_answer_text(debai, [y1, y2], 0, 0, dong)
    return cauTN


# ---------- VD141_A_02, _03 ----------
def _mu8(c, k):
    """Nhân tử c^k trong công thức hệ số; bỏ hẳn khi c = 1."""
    return "" if c == 1 else r"\cdot %s" % _ng8(c) + ("" if k == 1 else "^{%s}" % k)


def _kieu_khong_chua_x():
    # (x^p + c/x^q)^n: số hạng thứ k có số mũ p(n-k) - qk = 0
    p, q, n, k = random.choice([(1, 1, 4, 2), (2, 2, 4, 2), (3, 1, 4, 3), (1, 3, 4, 1), (4, 1, 5, 4), (1, 4, 5, 1), (2, 3, 5, 2), (3, 2, 5, 3)])
    c = random.choice([1, 2, 3, 4, -1, -2, -3])
    kq = _C8(n, k) * c ** k
    nh = r"\left(%s %s \dfrac{%d}{%s}\right)^{%d}" % (_luy8(p), "+" if c > 0 else "-", abs(c), _luy8(q), n)
    de = r"Find the term that does not contain $x$ in the expansion of $%s$ ($x \neq 0$)." % nh
    giai = (r"The terms of the expansion have the form $C_{%d}^{k}\left(%s\right)^{%d-k}\left(\dfrac{%d}{%s}\right)^{k}$; the exponent of $x$ is $%s(%d-k) - %sk$." % (n, _luy8(p), n, c, _luy8(q), "" if p == 1 else p, n, "" if q == 1 else q)
            + XD8 + r"For the term that does not contain $x$, $%s(%d-k) - %sk = 0$, that is, $k = %d$." % ("" if p == 1 else p, n, "" if q == 1 else q, k)
            + XD8 + r"The required term is $C_{%d}^{%d}%s = %d$." % (n, k, _mu8(c, k), kq))
    return de, kq, [(_C8(n, k), 1), (c ** k, 1), (-kq, 80), (_C8(n, k) * c, 8), (c ** n, 8)], giai


def _kieu_he_so_phan_thuc():
    n = random.choice([4, 5])
    c, k = random.choice([1, 2, 3, -1, -2, -3]), random.randint(1, (n - 1) // 2)
    m = n - 2 * k
    kq = _C8(n, k) * c ** k
    de = r"Find the coefficient of $%s$ in the expansion of $\left(x %s \dfrac{%d}{x}\right)^{%d}$ ($x \neq 0$)." % (_luy8(m), "+" if c > 0 else "-", abs(c), n)
    giai = (r"The terms of the expansion have the form $C_{%d}^{k}\,x^{%d-k}\left(\dfrac{%d}{x}\right)^{k} = C_{%d}^{k}%s\cdot x^{%d-2k}$." % (n, n, c, n, _mu8(c, "k"), n)
            + XD8 + r"For the term containing $%s$, $%d - 2k = %d$, that is, $k = %d$." % (_luy8(m), n, m, k)
            + XD8 + r"The required coefficient is $C_{%d}^{%d}%s = %d$." % (n, k, _mu8(c, k), kq))
    return de, kq, [(_C8(n, k), 1), (-kq, 80), (_C8(n, m) * c ** m, 8), (c ** k, 1)], giai


def _kieu_tim_t():
    p, q, n, k = random.choice([(3, 1, 4, 3), (1, 3, 4, 1), (4, 1, 5, 4), (2, 3, 5, 2), (3, 2, 5, 3), (1, 1, 4, 2)])
    t = random.randint(2, 5)
    c = _C8(n, k)
    de = (r"Let $t$ be a positive real number. Given that the term that does not contain $x$ in the expansion of $\left(%s + \dfrac{t}{%s}\right)^{%d}$ ($x \neq 0$) is $%d$. Find $t$." % (_luy8(p), _luy8(q), n, c * t ** k))
    giai = (r"In term number $k + 1$ of the expansion, the exponent of $x$ is $%s(%d-k) - %sk$, which is $0$ when $k = %d$." % ("" if p == 1 else p, n, "" if q == 1 else q, k)
            + XD8 + r"The term that does not contain $x$ is $C_{%d}^{%d}%s = %d%s$." % (n, k, _luy8(k, "t"), c, _luy8(k, "t"))
            + XD8 + r"We have $%d%s = %d$, so $%s = %d$" % (c, _luy8(k, "t"), c * t ** k, _luy8(k, "t"), t ** k) + (r". Since $t > 0$, $t = %d$." % t if k > 1 else "."))
    return de, t, [(t ** k, 8), (c, 1), t + 1, t - 1, t + 2], giai


PHAN8_KIEU = [_kieu_khong_chua_x, _kieu_he_so_phan_thuc, _kieu_tim_t]


def L10_C8_B25_VD141_MC_A_02(socau, dang=1):
    """Số hạng không chứa x, hệ số của x^m trong khai triển (x^p + c/x^q)^n; tìm tham số; ba kiểu bài PHAN8_KIEU.

    CLAUDE THEM 01/01/2027 - đối chiếu SBT 8.16, 8.17, 8.37, co Lan duyet bang dang.
    """
    return _cau8(socau, PHAN8_KIEU, dang)


def L10_C8_B25_VD141_SA_A_02(socau):
    """Trả lời ngắn, cùng ba kiểu bài PHAN8_KIEU với VD141_MC_A_02.

    CLAUDE THEM 01/01/2027 - co Lan duyet bang dang.
    """
    return _cau8(socau, PHAN8_KIEU, 2)


THU8 = {2: r"second", 3: r"third", 4: r"fourth"}


def _bo_cd8():
    while True:
        c, d, n = random.choice([1, 2, 3, 4, 5, -1, -2, -3]), random.choice([1, 2, 3, 4, 5]), random.choice([4, 5])
        if abs(c) != d:
            return c, d, n


def _kieu_so_hang_thu():
    c, d, n = _bo_cd8()                                        # (dx + c)^n
    t, tang = random.choice([2, 3, 4]), random.choice([True, False])
    h = _hs8(c, d, n)
    k = t - 1 if tang else n - t + 1                            # số mũ của x
    kq = h[k]
    nh = r"\left(%sx %s %d\right)^{%d}" % ("" if d == 1 else d, "+" if c > 0 else "-", abs(c), n)
    de = (r"Arrange the terms of the expansion of $%s$ in \textbf{%s} powers of $x$. The coefficient of the %s term is" % (nh, r"increasing" if tang else r"decreasing", THU8[t]))
    giai = (r"In %s powers of $x$, the %s term is the term containing $%s$." % (r"increasing" if tang else r"decreasing", THU8[t], _luy8(k))
            + XD8 + r"The coefficient of this term is $C_{%d}^{%d}\cdot %d^{%d}\cdot %s^{%d} = %d$." % (n, k, d, k, _ng8(c), n - k, kq))
    return de, kq, [(h[n - k], 8), (h[min(k + 1, n)], 8), (_C8(n, k), 1), (-kq, 80), h[max(k - 1, 0)]], giai


def _kieu_so_sanh_he_so():
    c, d, n = _bo_cd8()
    c = abs(c)
    h = _hs8(c, d, n)
    while True:
        i, j = random.sample(range(1, n + 1), 2)
        if h[i] != h[j]:
            break
    if h[i] < h[j]:
        i, j = j, i
    de = (r"In the binomial expansion of $\left(%sx + %d\right)^{%d}$, by how much is the coefficient of $%s$ greater than the coefficient of $%s$?" % ("" if d == 1 else d, c, n, _luy8(i), _luy8(j)))
    giai = (r"The coefficient of $%s$ is $C_{%d}^{%d}\cdot %d^{%d}\cdot %d^{%d} = %d$." % (_luy8(i), n, i, d, i, c, n - i, h[i])
            + XD8 + r"The coefficient of $%s$ is $C_{%d}^{%d}\cdot %d^{%d}\cdot %d^{%d} = %d$." % (_luy8(j), n, j, d, j, c, n - j, h[j])
            + XD8 + r"The difference of the two coefficients is $%d - %d = %d$." % (h[i], h[j], h[i] - h[j]))
    return de, h[i] - h[j], [(h[i] + h[j], 80), (h[i], 84), (h[j], 84), (abs(_C8(n, i) - _C8(n, j)), 1)], giai


def _kieu_he_so_lon_nhat():
    c, d, n = _bo_cd8()
    c = abs(c)
    h = _hs8(c, d, n)
    kq = max(h)
    de = r"In the binomial expansion of $\left(%sx + %d\right)^{%d}$, what is the greatest coefficient?" % ("" if d == 1 else d, c, n)
    giai = (r"The coefficients of the expansion, in increasing powers of $x$, are $%s$, respectively." % "$; $".join("%d" % v for v in h)
            + XD8 + r"The greatest coefficient is $%d$." % kq)
    con = sorted(set(h) - {kq}, reverse=True)
    return de, kq, [(con[0], 8), (max(_C8(n, t) for t in range(n + 1)), 1), (max(c, d) ** n, 1), con[1]], giai


THU8_KIEU = [_kieu_so_hang_thu, _kieu_so_sanh_he_so, _kieu_he_so_lon_nhat]


def L10_C8_B25_VD141_MC_A_03(socau, dang=1):
    """Hệ số của số hạng thứ k, so sánh hai hệ số, hệ số lớn nhất trong khai triển; ba kiểu bài THU8_KIEU.

    CLAUDE THEM 01/01/2027 - đối chiếu SGK 8.26, SBT 8.14, co Lan duyet bang dang.
    """
    return _cau8(socau, THU8_KIEU, dang)


def L10_C8_B25_VD141_SA_A_03(socau):
    """Trả lời ngắn, cùng ba kiểu bài THU8_KIEU với VD141_MC_A_03.

    CLAUDE THEM 01/01/2027 - co Lan duyet bang dang.
    """
    return _cau8(socau, THU8_KIEU, 2)


# ---------- Tự luận hai đơn vị kiến thức: VD130 và VD138 ----------
TL8_LOP = [
    (r"The school team for an academic competition has $%d$ boys and $%d$ girls.", r"boys", r"girls", r"students", r"of the same gender"),
    (r"A store has $%d$ pots of orchids and $%d$ pots of daisies, all different from each other.", r"pots of orchids", r"pots of daisies", r"pots of flowers", r"of the same kind of flower"),
    (r"A question bank has $%d$ algebra questions and $%d$ geometry questions, all different from each other.", r"algebra questions", r"geometry questions", r"questions", r"on the same topic"),
]


def L10_C8_VD130_VD138_TL_A_01(socau, dong=1):
    """Tự luận hai đơn vị: a) quy tắc cộng, quy tắc nhân (chọn hai phần tử cùng loại, khác loại); b) tổ hợp có điều kiện.

    CLAUDE THEM 01/01/2027 - co Lan duyet bang dang.
    """
    xoay, da_co, cauTN = _xoay8(len(TL8_LOP)), set(), ""
    while len(da_co) < socau:
        mau, x, y, ten, cung = TL8_LOP[next(xoay)]
        a, b = random.sample(range(5, 11), 2)
        debai = mau % (a, b)
        if debai in da_co:
            continue
        da_co.add(debai)
        if random.random() < 0.5:
            v = a * b
            y1 = (r"Use the multiplication rule to find the number of ways to choose $2$ %s consisting of $1$ of the %s and $1$ of the %s." % (ten, x, y), "%d" % v,
                  r"Choosing $1$ of the %s: $%d$ ways; choosing $1$ of the %s: $%d$ ways." % (x, a, y, b) + XD8 + r"By the multiplication rule, the number of ways to choose is $%d\cdot %d = %d$." % (a, b, v))
        else:
            p, q = a * (a - 1), b * (b - 1)
            v = p + q
            y1 = (r"Choose $2$ %s %s, one after the other (the order matters). Use the addition rule and the multiplication rule to find the number of ways." % (ten, cung), "%d" % v,
                  r"$\bullet$ Both are %s: $%d\cdot %d = %d$ ways." % (x, a, a - 1, p)
                  + XD8 + r"$\bullet$ Both are %s: $%d\cdot %d = %d$ ways." % (y, b, b - 1, q)
                  + XD8 + r"By the addition rule, the number of ways to choose is $%d + %d = %d$." % (p, q, v))
        if random.random() < 0.5:
            s2, s3 = _C8(b, 2) * _C8(a, 1), _C8(b, 3)
            w = s2 + s3
            y2 = (r"Choose $3$ %s at the same time. How many choices have at least $2$ %s?" % (ten, y), "%d" % w,
                  r"$\bullet$ $2$ of the %s and $1$ of the %s: $C_{%d}^{2}\cdot %d = %d$ ways." % (y, x, b, a, s2)
                  + XD8 + r"$\bullet$ $3$ %s: $C_{%d}^{3} = %d$ ways." % (y, b, s3)
                  + XD8 + r"Hence the number of ways to choose is $%d + %d = %d$." % (s2, s3, w))
        else:
            t, u, z = _C8(a + b, 4), _C8(a, 4), _C8(b, 4)
            w = t - u - z
            y2 = (r"Choose $4$ %s at the same time. How many choices include both kinds?" % ten, "%d" % w,
                  r"Choose any $4$ %s: $C_{%d}^{4} = %d$ ways." % (ten, a + b, t)
                  + XD8 + r"Only %s: $C_{%d}^{4} = %d$ ways; only %s: $C_{%d}^{4} = %d$ ways." % (x, a, u, y, b, z)
                  + XD8 + r"So the number of ways to choose is $%d - %d - %d = %d$." % (t, u, z, w))
        cauTN += TL_answer_text(debai, [y1, y2], 0, 0, dong)
    return cauTN


def L10_C8_VD130_VD138_TL_A_02(socau, dong=1):
    """Tự luận hai đơn vị: a) lập số có điều kiện bằng quy tắc nhân, quy tắc cộng; b) lập số dùng chỉnh hợp, tổ hợp.

    CLAUDE THEM 01/01/2027 - co Lan duyet bang dang.
    """
    da_co, cauTN = set(), ""
    while len(da_co) < socau:
        tap = [0] + sorted(random.sample(range(1, 10), random.randint(4, 6)))
        ch, le = [x for x in tap if x % 2 == 0 and x], [x for x in tap if x % 2]
        debai = r"Let $X = \{%s\}$ be a set." % "; ".join("%d" % x for x in tap)
        if debai in da_co or not ch or not le:
            continue
        da_co.add(debai)
        m = len(tap)                                            # kể cả chữ số 0
        if random.random() < 0.5:
            p, q = (m - 1) * (m - 2), len(ch) * (m - 2) ** 2
            v = p + q
            y1 = (r"From the digits in $X$, how many even natural numbers with three different digits can be formed?", "%d" % v,
                  r"$\bullet$ The units digit is $0$: $%d$ ways for the hundreds digit and $%d$ ways for the tens digit, which gives $%d\cdot %d = %d$ numbers." % (m - 1, m - 2, m - 1, m - 2, p)
                  + XD8 + r"$\bullet$ The units digit is even and not $0$: $%d$ ways; the hundreds digit is not $0$ and different from the units digit: $%d$ ways; the tens digit: $%d$ ways, which gives $%d\cdot %d\cdot %d = %d$ numbers."
                  % (len(ch), m - 2, m - 2, len(ch), m - 2, m - 2, q)
                  + XD8 + r"By the addition rule, there are $%d + %d = %d$ numbers." % (p, q, v))
        else:
            v = len(le) * (m - 2) ** 2
            y1 = (r"From the digits in $X$, how many odd natural numbers with three different digits can be formed?", "%d" % v,
                  r"The units digit is odd: $%d$ ways." % len(le)
                  + XD8 + r"The hundreds digit is not $0$ and different from the units digit: $%d$ ways. The tens digit is different from the two chosen digits: $%d$ ways." % (m - 2, m - 2)
                  + XD8 + r"By the multiplication rule, there are $%d\cdot %d\cdot %d = %d$ numbers." % (len(le), m - 2, m - 2, v))
        if random.random() < 0.5:
            w = _C8(m - 1, 3)
            y2 = (r"From the digits in $X$, how many three-digit natural numbers can be formed with digits in increasing order from left to right?", "%d" % w,
                  r"The first digit is not $0$ and the digits are increasing, so the digit $0$ does not appear."
                  + XD8 + r"Each choice of $3$ of the $%d$ digits different from $0$ gives exactly one suitable number." % (m - 1)
                  + XD8 + r"So there are $C_{%d}^{3} = %d$ numbers." % (m - 1, w))
        else:
            t, u = _A8(m, 4), _A8(m - 1, 3)
            w = t - u
            y2 = (r"From the digits in $X$, how many natural numbers with four different digits can be formed?", "%d" % w,
                  r"The number of ways to arrange $4$ of the $%d$ digits in a sequence is $A_{%d}^{4} = %d$." % (m, m, t)
                  + XD8 + r"Sequences starting with $0$: arrange $3$ of the $%d$ digits different from $0$ in the last three positions, which gives $A_{%d}^{3} = %d$ sequences." % (m - 1, m - 1, u)
                  + XD8 + r"So there are $%d - %d = %d$ numbers." % (t, u, w))
        cauTN += TL_answer_text(debai, [y1, y2], 0, 0, dong)
    return cauTN


# ---------- Câu Đúng/Sai: lập số tự nhiên từ các chữ số 1; 2; ...; n ----------
def L10_C8_TF_C_01(socau, socot=1):
    """Đúng/Sai - lập số tự nhiên từ các chữ số 1; 2; ...; n. Mỗi ý ít nhất 4 phát biểu đúng, 4 phát biểu sai, mức độ tăng dần.

    CLAUDE THEM 01/01/2027 - co Lan duyet bang dang.
    """
    C, A = _C8, _A8
    da_co, cauTF = set(), ""
    while len(da_co) < socau:
        n = random.randint(5, 9)
        debai = mot_cach8(r"Let $X = \{1; 2; \ldots; %d\}$ be a set. Consider the natural numbers formed from the digits in $X$. || From the digits $1$; $2$; $\ldots$; $%d$, natural numbers are formed. || Ha forms natural numbers whose digits are all taken from the set $X = \{1; 2; \ldots; %d\}$.") % n
        if debai in da_co and len(da_co) < 15:
            continue
        ch, le = n // 2, n - n // 2
        ba = A(n, 3)
        c3 = 6 * sum(1 for t in itertools.combinations(range(1, n + 1), 3) if sum(t) % 3 == 0)
        bo3, tat3 = c3 // 6, n ** 3
        k = random.choice([x for x in range(1, n + 1) if x != 5])
        try:
            ds_abcd = [
                _y8([
                    (r"The number of numbers with $%d$ different digits is $%%s$" % n, "%d!" % n, [("%d^{2}" % n, 2), (r"%d^{%d}" % (n, n), 2)],
                     r"Each number is an arrangement of all $%d$ digits, so there are $%d!$ numbers." % (n, n), "L10_C8_B24_NB131"),
                    (r"The number of numbers with three different digits is $%s$", "A_{%d}^{3}" % n, [("C_{%d}^{3}" % n, 1), ("3!", 2)],
                     r"Each number is a choice of $3$ of the $%d$ digits where the order matters, so there are $A_{%d}^{3}$ numbers." % (n, n), "L10_C8_B24_NB132"),
                    (r"The number of numbers with two different digits is $%s$", "A_{%d}^{2}" % n, [("C_{%d}^{2}" % n, 1), ("2!", 2)],
                     r"Each number is a choice of $2$ of the $%d$ digits where the order matters, so there are $A_{%d}^{2}$ numbers." % (n, n), "L10_C8_B24_NB132"),
                    (r"The number of subsets with $3$ digits of the set of given digits is $%s$", "C_{%d}^{3}" % n, [("A_{%d}^{3}" % n, 1), ("3!", 2)],
                     r"The order does not matter in a subset, so the number of subsets with $3$ elements is $C_{%d}^{3}$." % n, "L10_C8_B24_NB133"),
                    (r"The number of three-digit numbers (digits may be repeated) is $%s$", "%d^{3}" % n, [(r"3\cdot %d" % n, 1), (r"3^{%d}" % n, 1)],
                     r"Each digit can be chosen in $%d$ ways, so by the multiplication rule there are $%d^{3}$ numbers." % (n, n), "L10_C8_B23_NB126"),
                ]),
                _y8([
                    (r"There are $%s$ numbers with three different digits", ba, [(C(n, 3), 1), (tat3, 3)], r"The number of such numbers is $A_{%d}^{3} = %d\cdot %d\cdot %d = %d$." % (n, n, n - 1, n - 2, ba), "L10_C8_B24_TH138"),
                    (r"There are $%s$ numbers with two different digits", A(n, 2), [(C(n, 2), 1), (n * n, 3)], r"The number of such numbers is $A_{%d}^{2} = %d\cdot %d = %d$." % (n, n, n - 1, A(n, 2)), "L10_C8_B24_TH138"),
                    (r"There are $%s$ three-digit numbers (digits may be repeated)", tat3, [(ba, 8), (3 * n, 4)], r"By the multiplication rule, there are $%d^{3} = %d$ numbers." % (n, tat3), "L10_C8_B24_TH138"),
                    (r"There are $%s$ ways to choose $3$ different digits (order does not matter) from the given digits", C(n, 3), [(ba, 2), (3 * n, 4)], r"The number of ways to choose is $C_{%d}^{3} = %d$." % (n, C(n, 3)), "L10_C8_B24_TH138"),
                ]),
                _y8([
                    (r"There are $%s$ even numbers with three different digits", ch * A(n - 1, 2), [(ch * n * n, 3), (ba, 8), (ch + A(n - 1, 2), 7)],
                     r"Even units digit: $%d$ ways; the other two digits: $A_{%d}^{2} = %d$ ways. There are $%d\cdot %d = %d$ numbers." % (ch, n - 1, A(n - 1, 2), ch, A(n - 1, 2), ch * A(n - 1, 2)), "L10_C8_B24_VD138"),
                    (r"There are $%s$ odd numbers with three different digits", le * A(n - 1, 2), [(le * n * n, 3), (ba, 8), (le + A(n - 1, 2), 7)],
                     r"Odd units digit: $%d$ ways; the other two digits: $A_{%d}^{2} = %d$ ways. There are $%d\cdot %d = %d$ numbers." % (le, n - 1, A(n - 1, 2), le, A(n - 1, 2), le * A(n - 1, 2)), "L10_C8_B24_VD138"),
                    (r"There are $%s$ numbers divisible by $5$ with three different digits", A(n - 1, 2), [(C(n - 1, 2), 1), (n * n, 3), (2 * A(n - 1, 2), 9)],
                     r"The units digit must be $5$; the other two digits: $A_{%d}^{2} = %d$ ways." % (n - 1, A(n - 1, 2)), "L10_C8_B24_VD138"),
                    (r"There are $%%s$ numbers with three different digits that contain the digit $%d$" % k, 3 * A(n - 1, 2), [(A(n - 1, 2), 9), (3 * C(n - 1, 2), 1), (ba, 8)],
                     r"The digit $%d$ can take any of $3$ positions; the other two positions: $A_{%d}^{2} = %d$ ways. There are $3\cdot %d = %d$ numbers." % (k, n - 1, A(n - 1, 2), A(n - 1, 2), 3 * A(n - 1, 2)), "L10_C8_B24_VD138"),
                ]),
                _y8([
                    (r"There are $%s$ three-digit numbers with at least two equal digits", tat3 - ba, [(ba, 11), (3 * n * (n - 1), 9), (tat3, 8)],
                     r"From all $%d^{3} = %d$ three-digit numbers, subtract the $A_{%d}^{3} = %d$ numbers with different digits; $%d$ numbers remain." % (n, tat3, n, ba, tat3 - ba), "L10_C8_B24_VDC138"),
                    (r"There are $%s$ numbers divisible by $3$ with three different digits", c3, [(bo3, 21), (ba, 8), (ba - c3, 11)],
                     r"There are $%d$ sets of three different digits whose sum is divisible by $3$; each set gives $3! = 6$ numbers, so there are $%d\cdot 6 = %d$ numbers." % (bo3, bo3, c3), "L10_C8_B24_VDC138"),
                    (r"There are $%s$ three-digit numbers with digits in increasing order from left to right", C(n, 3), [(ba, 2), (tat3, 3), (6 * C(n, 3) // 2, 9)],
                     r"Each choice of $3$ digits has exactly one increasing arrangement, so there are $C_{%d}^{3} = %d$ numbers." % (n, C(n, 3)), "L10_C8_B24_VDC138"),
                    (r"There are $%%s$ numbers with $%d$ different digits in which the digits $1$ and $2$ are next to each other" % n, 2 * _hv(n - 1), [(_hv(n - 1), 5), (_hv(n), 8), (2 * _hv(n - 2), 24)],
                     r"Consider the digits $1$ and $2$ as one block; $%d$ objects can be arranged in $%d!$ ways, and there are $2$ arrangements within the block, so there are $2\cdot %d! = %d$ numbers." % (n - 1, n - 1, n - 1, 2 * _hv(n - 1)), "L10_C8_B24_VDC138"),
                ]),
            ]
        except _Lai8:
            continue
        da_co.add(debai if debai not in da_co else debai + str(len(da_co)))
        cauTF += TF_baitoan_du(debai, ds_abcd, 0, 0, socot)
    return cauTF


# ----------------------------------------------------------------------
# CLAUDE THEM 30/09/2026 - goi ex_test TU THEM dau "." sau moi phuong an
# \choice, nen phuong an KHONG duoc tu cham cuoi (neu co se ra ".." tren PDF).
# Cac ham trac nghiem co phuong an la cau van (vd "Mot tuan co $7$ ngay.")
# goi _MC_khong_cham thay cho MC_SA_answer_text; math_type giu nguyen.
# ----------------------------------------------------------------------
def _bo_cham_cuoi(s):
    """Bo dau "." o cuoi phuong an (giu "\\right." cua he/tuyen va "...")."""
    s = str(s).rstrip()
    while s.endswith(".") and not s.endswith(r"\right.") and not s.endswith("..."):
        s = s[:-1].rstrip()
    return s


def _MC_khong_cham(debai, dung, nhieu, *con_lai):
    """Nhu MC_SA_answer_text nhung bo dau "." cuoi cua 4 phuong an."""
    return MC_SA_answer_text(debai, _bo_cham_cuoi(dung),
                             [_bo_cham_cuoi(x) for x in nhieu], *con_lai)


# ----- CLAUDE 29/12/2026 (co Lan): doi cau dan ngau nhien ngay trong ID, xem cach_hoi_chung.py -----
from cach_hoi_chung import ap_dung_chung

ap_dung_chung(globals(), r"^L10_C8_.*_\d\d$")
