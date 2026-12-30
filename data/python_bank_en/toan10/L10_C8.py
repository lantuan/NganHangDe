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
import math
import random

from num2words import num2words
from sympy import Symbol, expand, latex

from math_type import *
from sa_bon_ki_tu import sa_bon_ki_tu  # trả lời ngắn: đáp số tối đa 4 kí tự (cô Lan 28/10/2026)
from DefChung import calculate_coefficient, calculate_permutations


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
