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


def _cach(n):
    """Viết số cách kèm đơn vị, dùng chung cho phần đếm."""
    return "$%d$ ways" % n


# =====================================================================
# BÀI 23. QUY TẮC ĐẾM
# =====================================================================

# Tình huống dùng quy tắc CỘNG: hai phương án LOẠI TRỪ nhau ("hoặc"),
# làm xong một việc là xong. Tình huống dùng quy tắc NHÂN: phải làm
# LẦN LƯỢT đủ các công đoạn ("và") thì mới xong một kết quả.
TINH_HUONG_CONG = [
    "Choose one student to attend a conference, from team $1$ or from team $2$",
    "Choose to buy one book, either a Math book or a Literature book",
    "Go from home to school by bus or by bicycle",
    "Choose one honor student, who is either a boy or a girl",
]
TINH_HUONG_NHAN = [
    "Choose an outfit consisting of one shirt and one pair of pants",
    "Create a password consisting of a letter followed by a digit",
    "Choose a main dish and a dessert for a meal",
    "Going from $A$ to $C$ requires passing through $B$",
]


def L10_C8_B23_TH125_MC_A_01(socau, dang=1):
    """Giải thích quy tắc cộng qua ví dụ thực tiễn.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.

    Đáp án đúng lấy từ nhóm tình huống "hoặc", ba phương án nhiễu lấy từ
    nhóm "và" nên chắc chắn chỉ có một phương án đúng.
    """
    gt = []
    while len(gt) < socau:
        i = random.randrange(len(TINH_HUONG_CONG))
        if i not in gt:
            gt.append(i)
        if len(gt) >= len(TINH_HUONG_CONG):
            break

    cauTN = ""
    for i in gt:
        dung = "%s." % TINH_HUONG_CONG[i]
        nhieu = ["%s." % t for t in TINH_HUONG_NHAN]
        debai = (r"In which of the following situations is the number of ways counted by the \textbf{addition rule}?")
        giai = ("The addition rule is used when a task has several \\textbf{mutually exclusive} options: once one option is chosen, the task is done.\\\\\nThe multiplication rule is used when a task must be done through several \\textbf{successive} steps, and is not finished if one step is missing.\\\\\nThe situation ``%s'' gives two mutually exclusive options, so the addition rule is used." % TINH_HUONG_CONG[i])
        cauTN += _MC_khong_cham(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C8_B23_TH126_MC_A_01(socau, dang=1):
    """Giải thích quy tắc nhân qua ví dụ thực tiễn.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        i = random.randrange(len(TINH_HUONG_NHAN))
        if i not in gt:
            gt.append(i)
        if len(gt) >= len(TINH_HUONG_NHAN):
            break

    cauTN = ""
    for i in gt:
        dung = "%s." % TINH_HUONG_NHAN[i]
        nhieu = ["%s." % t for t in TINH_HUONG_CONG]
        debai = (r"In which of the following situations is the number of ways counted by the \textbf{multiplication rule}?")
        giai = ("The multiplication rule is used when a task must be done through several \\textbf{successive} steps, and is not completed if one step is missing.\\\\\nThe situation ``%s'' requires all steps to be done, so the multiplication rule is used." % TINH_HUONG_NHAN[i])
        cauTN += _MC_khong_cham(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C8_B23_TH127_MC_A_01(socau, dang=1):
    """Đếm số cách chọn bằng quy tắc cộng.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        a = random.randint(12, 25)
        b = random.randint(12, 25)
        if a == b or (a, b) in gt:
            continue
        gt.append((a, b))

    cauTN = ""
    for a, b in gt:
        kq = a + b
        dung = _cach(kq)
        nhieu = [_cach(x) for x in _ba_nhieu8(
            kq, [a * b, abs(a - b), a * b - kq, kq + 2],
            buoc=lambda t: kq + 3 * t)]
        debai = ("A class has $%d$ boys and $%d$ girls. The teacher must choose $1$ student of the class to attend the school's youth union congress. How many ways are there to choose?" % (a, b))
        giai = ("To choose $1$ student, we choose either a boy or a girl - these two options are mutually exclusive, so the addition rule is used.\\\\\nChoosing a boy: $%d$ ways. Choosing a girl: $%d$ ways.\\\\\nHence the number of ways is $%d + %d = %d$." % (a, b, a, b, kq))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C8_B23_TH127_SA_A_01(socau):
    r"""Số cách chọn theo quy tắc cộng - chọn hai viên bi cùng màu.

    Giữ nguyên bài của cô Lan (K10_8_23_2_Ngan_1_NB), chỉ sửa phần LaTeX:
    bản cũ viết $C_{blue}^{2}$ bằng f-string nên ra "C_9^2" không có ngoặc,
    số có hai chữ số sẽ hiển thị sai (C_10^2 thành $C_1$ rồi $0^2$).
    """
    gt = []
    while len(gt) < socau:
        person = random.choice(["Hung", "Ha", "Tuan", "Lan", "Minh"])
        blue = random.randint(5, 12)
        red = random.randint(5, 12)
        v = (person, blue, red)
        if v not in gt:
            gt.append(v)

    cau = ""
    for person, blue, red in gt:
        c_blue = calculate_coefficient(blue, 2)
        c_red = calculate_coefficient(red, 2)
        kq = c_blue + c_red

        debai = (r"%s has $%d$ blue marbles and $%d$ red marbles, all distinct. In how many ways can %s choose exactly two marbles of the \textbf{same color}?"
                 % (person, blue, red, person))
        giai = ("Two marbles of the same color are either both blue or both red - two mutually exclusive options, so the addition rule is used.\\\\\nChoosing two blue marbles: $C_{%d}^{2} = %d$ ways.\\\\\nChoosing two red marbles: $C_{%d}^{2} = %d$ ways.\\\\\nHence the number of ways is $%d + %d = %d$."
                % (blue, c_blue, red, c_red, c_blue, c_red, kq))
        nhieu = _ba_nhieu8(kq, [c_blue * c_red, abs(c_blue - c_red),
                                calculate_coefficient(blue + red, 2), kq + 5],
                           buoc=lambda t: kq + 7 * t)
        cau += MC_SA_answer_const(debai, kq, nhieu, giai, 0, 0, 2)
    return cau


def L10_C8_B23_TH128_MC_A_01(socau, dang=1):
    """Đếm số cách chọn bằng quy tắc nhân.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        a = random.randint(4, 9)
        b = random.randint(4, 9)
        if (a, b) in gt:
            continue
        gt.append((a, b))

    cauTN = ""
    for a, b in gt:
        kq = a * b
        dung = _cach(kq)
        nhieu = [_cach(x) for x in _ba_nhieu8(
            kq, [a + b, a ** b if a ** b < 10 ** 6 else kq + 1, kq - a, kq + b],
            buoc=lambda t: kq + 4 * t)]
        debai = (r"A store has $%d$ types of shirts and $%d$ types of pants. A customer wants to buy an outfit consisting of \textbf{one shirt and one pair of pants}. In how many ways can the customer choose?" % (a, b))
        giai = ("To get an outfit, both steps must be done: choose a shirt \\textbf{and then} choose pants, so the multiplication rule is used.\\\\\nStep of choosing a shirt: $%d$ ways. For each shirt, step of choosing pants: $%d$ ways.\\\\\nHence the number of ways is $%d \\cdot %d = %d$."
                % (a, b, a, b, kq))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C8_B23_TH128_SA_A_01(socau):
    """Số cách chọn theo quy tắc nhân - lập số từ tập chữ số.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        k = random.choice([5, 6, 7, 8])
        d = random.choice([3, 4])
        if (k, d) not in gt:
            gt.append((k, d))

    cau = ""
    for k, d in gt:
        kq = k ** d
        debai = (r"Given the set $A = \{1;\ 2;\ \ldots;\ %d\}$. How many natural numbers with $%d$ digits are there whose digits all belong to $A$ and \textbf{may repeat}?" % (k, d))
        giai = ("The number to be formed has $%d$ digits, and each digit is a step done in succession, so the multiplication rule is used." % d +
                "\\\\\nSince digits may repeat, each step has $%d$ choices." % k +
                "\\\\\nHence the number of such numbers is $%d^{%d} = %d$." % (k, d, kq))
        nhieu = _ba_nhieu8(kq, [d ** k, k * d, calculate_permutations(k, d),
                                kq + k],
                           buoc=lambda t: kq + 10 * t)
        cau += MC_SA_answer_const(debai, kq, nhieu, giai, 0, 0, 2)
    return cau


def L10_C8_B23_TH129_MC_A_01(socau, dang=1):
    """Dùng sơ đồ hình cây đếm số kết quả.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        v = (random.randint(2, 4), random.randint(2, 4), random.randint(2, 3))
        if v not in gt:
            gt.append(v)

    cauTN = ""
    for a, b, c in gt:
        kq = a * b * c
        dung = _cach(kq)
        nhieu = [_cach(x) for x in _ba_nhieu8(
            kq, [a + b + c, a * b + c, a + b * c, kq + a],
            buoc=lambda t: kq + 3 * t)]
        debai = ("A restaurant has $%d$ appetizers, $%d$ main dishes and $%d$ desserts. A diner draws a tree diagram to choose a meal consisting of all three courses, one of each kind. How many branches does that tree diagram have at the last level?" % (a, b, c))
        giai = ("The tree diagram has three levels, corresponding to the three choices.\\\\\nThe first level has $%d$ branches (appetizers); each of them splits into $%d$ branches (main dishes); each new branch splits again into $%d$ branches (desserts)." % (a, b, c) +
                "\\\\\nHence the number of branches at the last level is $%d \\cdot %d \\cdot %d = %d$."
                % (a, b, c, kq))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C8_B23_VD130_MC_A_01(socau, dang=1):
    """Bài toán đếm thực tiễn dùng CẢ quy tắc cộng và quy tắc nhân.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        v = (random.randint(2, 5), random.randint(2, 5), random.randint(3, 6))
        if v[0] != v[1] and v not in gt:
            gt.append(v)

    cauTN = ""
    for m, n, p in gt:
        kq = (m + n) * p
        dung = _cach(kq)
        nhieu = [_cach(x) for x in _ba_nhieu8(
            kq, [m + n + p, m * n * p, m * p + n, m + n * p],
            buoc=lambda t: kq + 5 * t)]
        debai = ("Going from city $A$ to city $C$ requires passing through city $B$. From $A$ to $B$ there are $%d$ road routes and $%d$ waterway routes; from $B$ to $C$ there are $%d$ road routes. In how many ways can one travel from $A$ to $C$?" % (m, n, p))
        giai = ("Leg $A \\to B$: go by road \\textbf{or} by waterway, two mutually exclusive options, so the addition rule is used:\\\\\n$%d + %d = %d$ ways." % (m, n, m + n) +
                "\\\\\nTo go from $A$ to $C$ one must go leg $A \\to B$ \\textbf{and then} leg $B \\to C$, so the multiplication rule is used:\\\\\n$%d \\cdot %d = %d$ ways." % (m + n, p, kq))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C8_B23_VD130_TL_A_01(socau, dong=1):
    """Tự luận: bài toán đếm có nội dung thực tiễn.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        v = (random.randint(10, 18), random.randint(10, 18))
        if v[0] != v[1] and v not in gt:
            gt.append(v)

    cauTN = ""
    for nam, nu in gt:
        tong = nam + nu

        debai = ("A club has $%d$ boys and $%d$ girls, all distinct." % (nam, nu))

        hoi_a = "Choose $1$ student of the club to attend a conference. How many ways are there to choose?"
        giai_a = ("Choose a boy or a girl, two mutually exclusive options, so the addition rule is used:\\\\\n$%d + %d = %d$ (ways)." % (nam, nu, tong))

        kq_b = nam * nu
        hoi_b = "Choose $2$ students, $1$ boy and $1$ girl, to attend a conference. How many ways are there to choose?"
        giai_b = ("We must choose a boy \\textbf{and then} a girl, so the multiplication rule is used:\\\\\n$%d \\cdot %d = %d$ (ways)." % (nam, nu, kq_b))

        kq_c = calculate_coefficient(tong, 2) - kq_b
        hoi_c = r"Choose $2$ students of the \textbf{same gender}. How many ways are there to choose?"
        giai_c = ("Two students of the same gender are either both boys or both girls:\\\\\n$C_{%d}^{2} + C_{%d}^{2} = %d + %d = %d$ (ways)."
                  % (nam, nu, calculate_coefficient(nam, 2),
                     calculate_coefficient(nu, 2), kq_c) +
                  "\\\\\nWe can check by taking the total number of ways to choose any $2$ students and subtracting the number of ways to choose $1$ boy and $1$ girl: $C_{%d}^{2} - %d = %d - %d = %d$."
                  % (tong, kq_b, calculate_coefficient(tong, 2), kq_b, kq_c))

        ds_abcd = [(hoi_a, "%d" % tong, giai_a),
                   (hoi_b, "%d" % kq_b, giai_b),
                   (hoi_c, "%d" % kq_c, giai_c)]
        cauTN += TL_answer_text(debai, ds_abcd, 0, 0, dong)
    return cauTN


# =====================================================================
# BÀI 24. HOÁN VỊ, CHỈNH HỢP, TỔ HỢP
# =====================================================================

# Ba nhóm tình huống, dùng chung cho ba dạng nhận biết NB131/132/133.
# Mỗi nhóm chỉ chứa tình huống của ĐÚNG một khái niệm, nên khi lấy đáp án
# từ một nhóm và phương án nhiễu từ hai nhóm kia thì không bao giờ có hai
# đáp án đúng.
TH_HOAN_VI = [
    "Arrange all $5$ students in a single line",
    "Set the playing order for all $6$ teams",
    "Place all $4$ different books on a shelf",
]
TH_CHINH_HOP = [
    "Choose $3$ of $10$ students to be class president, vice president and treasurer",
    "Choose $2$ of $8$ athletes to receive the gold medal and the silver medal",
    "Form a $3$-digit number with distinct digits from the digits $1$ to $9$",
]
TH_TO_HOP = [
    "Choose $3$ of $10$ students to do cleaning duty together",
    "Choose $5$ of $12$ players to take the field",
    "Choose $2$ of $7$ books to take home to read",
]


def _nhan_biet_PAC(socau, dang, nhom_dung, nhom_khac, ten, ly_do):
    """Khung chung cho ba dạng nhận biết hoán vị / chỉnh hợp / tổ hợp."""
    gt = []
    while len(gt) < socau:
        i = random.randrange(len(nhom_dung))
        if i not in gt:
            gt.append(i)
        if len(gt) >= len(nhom_dung):
            break

    cauTN = ""
    for i in gt:
        dung = "%s." % nhom_dung[i]
        nhieu = ["%s." % t for nh in nhom_khac for t in nh]
        random.shuffle(nhieu)
        debai = (r"Which of the following counting problems is a \textbf{%s} problem?" % ten)
        giai = (ly_do + "\\\\\n" +
                "The situation ``%s'' is exactly a %s problem."
                % (nhom_dung[i], ten))
        cauTN += _MC_khong_cham(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C8_B24_NB131_MC_A_01(socau, dang=1):
    """Nhận ra bài toán hoán vị.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    return _nhan_biet_PAC(
        socau, dang, TH_HOAN_VI, [TH_CHINH_HOP, TH_TO_HOP], "permutation",
        "Permutation: arrange \\textbf{ALL} $n$ elements in some order; the number of ways is $P_n = n!$.\\\\\nArrangement (k-permutation): choose $k$ of $n$ elements \\textbf{with} the order distinguished.\\\\\nCombination: choose $k$ of $n$ elements \\textbf{without} distinguishing the order.")


def L10_C8_B24_NB132_MC_A_01(socau, dang=1):
    """Nhận ra bài toán chỉnh hợp.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    return _nhan_biet_PAC(
        socau, dang, TH_CHINH_HOP, [TH_HOAN_VI, TH_TO_HOP], "k-permutation",
        "A $k$-permutation of $n$: choose $k$ of $n$ elements and then \\textbf{arrange} those $k$ elements in order; the number of ways is $A_n^k$.\\\\\nHow to recognize it: the chosen positions have \\textbf{different roles} (different offices, different prizes, units digit versus tens digit).")


def L10_C8_B24_NB133_MC_A_01(socau, dang=1):
    """Nhận ra bài toán tổ hợp.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    return _nhan_biet_PAC(
        socau, dang, TH_TO_HOP, [TH_HOAN_VI, TH_CHINH_HOP], "combination",
        "A combination of $k$ from $n$: choose a \\textbf{group} of $k$ elements from $n$ elements, \\textbf{without} distinguishing the order; the number of ways is $C_n^k$.\\\\\nHow to recognize it: the chosen elements have the \\textbf{same role}, and swapping them still gives the same result.")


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
        ung_vien = [_tinh_PAC("A", n, k), _tinh_PAC("C", n, k),
                    _tinh_PAC("P", k, k), _tinh_PAC("A", n, n - k),
                    _tinh_PAC("C", n, n - k) + 1]
        nhieu = ["$%d$" % x for x in _ba_nhieu8(
            kq, ung_vien, buoc=lambda t: kq + 3 * t)]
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
        nhieu = _ba_nhieu8(kq, [a - c, a * c, a, c],
                           buoc=lambda t: kq + 11 * t)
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
            n, k = random.randint(8, 11), 0
        else:
            n = random.randint(11, 16)
            k = random.randint(3, 6)
        if (n, k) not in gt:
            gt.append((n, k))

    cauTN = ""
    for n, k in gt:
        kq = _tinh_PAC(loai, n, k)
        ung_vien = [_tinh_PAC("A", n, k) if loai != "A" else _tinh_PAC("C", n, k),
                    _tinh_PAC("C", n, k) if loai != "C" else _tinh_PAC("A", n, k),
                    _tinh_PAC("P", n, k) if loai != "P" else _hv(n - 1),
                    kq // 2 if kq > 1 else kq + 1]
        nhieu = ["$%d$" % x for x in _ba_nhieu8(
            kq, ung_vien, buoc=lambda t: kq + 13 * t)]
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


def L10_C8_B24_VD138_MC_A_01(socau, dang=1):
    """Bài toán đếm thực tiễn dùng hoán vị, chỉnh hợp, tổ hợp.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        n = random.randint(9, 15)
        k = random.choice([3, 4])
        co_thu_tu = random.choice([True, False])
        v = (n, k, co_thu_tu)
        if v not in gt:
            gt.append(v)

    cauTN = ""
    for n, k, co_thu_tu in gt:
        if co_thu_tu:
            kq = calculate_permutations(n, k)
            viec = (r"choose $%d$ members to hold $%d$ \textbf{different} offices of the club" % (k, k))
            ly_do = ("The offices are different, so the order of the $%d$ chosen members matters: this is a k-permutation problem." % k)
            ct = r"$A_{%d}^{%d} = %d$" % (n, k, kq)
        else:
            kq = calculate_coefficient(n, k)
            viec = ("choose $%d$ members to join a volunteer team" % k)
            ly_do = ("The members of the team have the same role, and swapping them still gives the same team: this is a combination problem.")
            ct = r"$C_{%d}^{%d} = %d$" % (n, k, kq)

        ung_vien = [calculate_permutations(n, k), calculate_coefficient(n, k),
                    _hv(k), calculate_coefficient(n, k) * _hv(k) + 1]
        nhieu = ["$%d$" % x for x in _ba_nhieu8(
            kq, ung_vien, buoc=lambda t: kq + 17 * t)]

        debai = ("A club has $%d$ members. We need to %s. How many ways are there?" % (n, viec))
        giai = ly_do + "\\\\\n" + "Hence the number of ways is %s." % ct
        cauTN += MC_SA_answer_text(debai, "$%d$" % kq, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C8_B24_VD138_TL_A_01(socau, dong=1):
    """Tự luận: bài toán đếm có điều kiện ràng buộc.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.

    Bài xếp hàng có hai bạn phải đứng cạnh nhau - cách làm "buộc hai bạn
    thành một khối" là cách chuẩn của SGK lớp 10, không dùng gì ngoài
    hoán vị.
    """
    gt = []
    while len(gt) < socau:
        n = random.randint(5, 8)
        if n not in gt:
            gt.append(n)
        if len(gt) >= 4:
            break

    cauTN = ""
    for n in gt:
        tong = _hv(n)
        canh_nhau = 2 * _hv(n - 1)
        khong_canh = tong - canh_nhau

        debai = ("Arrange $%d$ students, including two students An and Binh, in a row. The students are all distinct." % n)

        hoi_a = "How many ways are there to arrange them?"
        giai_a = ("Arranging all $%d$ students in order is a permutation of $%d$ elements:" % (n, n) +
                  "\\\\\n$P_{%d} = %d! = %d$ (ways)." % (n, n, tong))

        hoi_b = r"How many ways are there to arrange them so that An and Binh \textbf{stand next to each other}?"
        giai_b = ("Tie An and Binh together into one block; then we arrange $%d$ objects (that block and the other $%d$ students):" % (n - 1, n - 2) +
                  "\\\\\n$P_{%d} = %d! = %d$ (ways)." % (n - 1, n - 1, _hv(n - 1)) +
                  "\\\\\nWithin the block, An and Binh can swap places in $2$ ways.\\\\\nHence the number of arrangements is $%d \\cdot 2 = %d$ (ways)."
                  % (_hv(n - 1), canh_nhau))

        hoi_c = r"How many ways are there to arrange them so that An and Binh \textbf{do not stand next to each other}?"
        giai_c = ("Take the total number of arrangements and subtract the number of arrangements in which An and Binh stand next to each other:\\\\\n$%d - %d = %d$ (ways)." % (tong, canh_nhau, khong_canh))

        ds_abcd = [(hoi_a, "%d" % tong, giai_a),
                   (hoi_b, "%d" % canh_nhau, giai_b),
                   (hoi_c, "%d" % khong_canh, giai_c)]
        cauTN += TL_answer_text(debai, ds_abcd, 0, 0, dong)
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
        a = random.choice([2, 3, -2, -3])
        if a not in gt:
            gt.append(a)
        if len(gt) >= 4:
            break

    cauTN = ""
    for a in gt:
        dung_hs = [calculate_coefficient(n, k) * a ** k for k in range(n + 1)]
        sai1 = [calculate_coefficient(n, k) * a for k in range(n + 1)]
        sai2 = [a ** k for k in range(n + 1)]
        sai3 = [(-1) ** k * calculate_coefficient(n, k) * a ** k
                for k in range(n + 1)]
        dung = _da_thuc(dung_hs)
        nhieu = _ba_nhieu8(dung, [_da_thuc(sai1), _da_thuc(sai2),
                                  _da_thuc(sai3)],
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
        ung_vien = [calculate_coefficient(n, k) * a ** k * b ** (n - k),
                    calculate_coefficient(n, k) * b ** k,
                    a ** (n - k) * b ** k,
                    -kq]
        nhieu = _ba_nhieu8(kq, ung_vien, buoc=lambda t: kq + 7 * t)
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


def L10_C8_B25_VD141_MC_A_01(socau, dang=1):
    """Tìm hệ số của một số hạng trong khai triển.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.

    Khác dạng TH139/TH140 ở chỗ phải khai triển HAI nhị thức rồi cộng hệ
    số cùng bậc lại - không thay thẳng vào một công thức được.
    """
    gt = []
    while len(gt) < socau:
        a = random.choice([1, 2, -2])
        b = random.choice([1, 2, -2, 3])
        k = random.choice([2, 3])
        v = (a, b, k)
        if v not in gt:
            gt.append(v)

    def _viet(he_so):
        return ("1 + %dx" % he_so) if he_so > 0 else ("1 - %dx" % abs(he_so))

    cauTN = ""
    for a, b, k in gt:
        p4 = calculate_coefficient(4, k) * a ** k
        p5 = calculate_coefficient(5, k) * b ** k
        kq = p4 + p5
        ung_vien = [p4, p5, p4 * p5, abs(p4 - p5)]
        nhieu = ["$%d$" % x for x in _ba_nhieu8(
            kq, ung_vien, buoc=lambda t: kq + 9 * t)]

        debai = (r"Find the coefficient of $x^{%d}$ in the expansion of the expression $P(x) = \left(%s\right)^{4} + \left(%s\right)^{5}$."
                 % (k, _viet(a), _viet(b)))
        giai = (r"The coefficient of $x^{%d}$ in $\left(%s\right)^{4}$ is $C_{4}^{%d}\cdot\left(%d\right)^{%d} = %d$."
                % (k, _viet(a), k, a, k, p4) +
                "\\\\\nThe coefficient of $x^{%d}$ in $\\left(%s\\right)^{5}$ is $C_{5}^{%d}\\cdot\\left(%d\\right)^{%d} = %d$."
                % (k, _viet(b), k, b, k, p5) +
                "\\\\\nThe two expansions are added, so coefficients of the same degree add: $%d + %d = %d$." % (p4, p5, kq))
        cauTN += MC_SA_answer_text(debai, "$%d$" % kq, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C8_B25_VD141_SA_A_01(socau):
    """Hệ số của số hạng chứa x mũ k - tổng các hệ số của khai triển.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.

    Tổng các hệ số bằng giá trị của biểu thức tại x = 1; cách này nằm
    trọn trong lớp 10 và là chỗ hay hỏi ở mức vận dụng.
    """
    gt = []
    while len(gt) < socau:
        a = random.choice([2, 3, -2])
        n = random.choice([4, 5])
        if (a, n) not in gt:
            gt.append((a, n))

    cau = ""
    for a, n in gt:
        kq = (1 + a) ** n
        dau = "+" if a > 0 else "-"
        cac_hs = [calculate_coefficient(n, k) * a ** k for k in range(n + 1)]
        debai = (r"Find the sum of all the coefficients in the expansion of $\left(1 %s %dx\right)^{%d}$." % (dau, abs(a), n))
        giai = (r"The expansion has the form $a_0 + a_1x + \ldots + a_{%d}x^{%d}$, so the sum of the coefficients $a_0 + a_1 + \ldots + a_{%d}$ is exactly the value of the expression at $x = 1$." % (n, n, n) +
                "\\\\\n"
                r"Thay $x = 1$: $\left(1 %s %d\right)^{%d} = "
                r"\left(%d\right)^{%d} = %d$."
                % (dau, abs(a), n, 1 + a, n, kq) +
                "\\\\\nCheck by adding directly: $%s = %d$."
                % (" + ".join(("%d" % c) if c >= 0 else ("(%d)" % c)
                              for c in cac_hs), kq))
        nhieu = _ba_nhieu8(kq, [(1 - a) ** n, 2 ** n, (1 + a) * n, a ** n],
                           buoc=lambda t: kq + 6 * t)
        cau += MC_SA_answer_const(debai, kq, nhieu, giai, 0, 0, 2)
    return cau


# =====================================================================
# CÂU ĐÚNG/SAI - bốn ý phải TĂNG DẦN mức độ NB, TH, VD, VDC
# =====================================================================

def L10_C8_TF_A_01(socau, socot=1):
    """Đúng/Sai - quy tắc đếm; hoán vị, chỉnh hợp, tổ hợp.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        nam = random.randint(5, 8)
        nu = random.randint(4, 7)
        if (nam, nu) not in gt:
            gt.append((nam, nu))

    cauTF = ''
    for nam, nu in gt:
        tong = nam + nu
        chon2 = calculate_coefficient(tong, 2)
        a2 = calculate_permutations(tong, 2)
        mot_nam_mot_nu = nam * nu
        cung_gioi = chon2 - mot_nam_mot_nu

        debai = ("A group has $%d$ boys and $%d$ girls, all distinct." % (nam, nu))

        ds_abcd = (
            # a) NB - nhắc lại một công thức
            [
                (r"{\True The number of ways to arrange all $%d$ students of the group in a line is $%d!$}" % (tong, tong),
                 "True. Arranging all $%d$ elements in order is a permutation: $P_{%d} = %d!$." % (tong, tong, tong)),
                ("{The number of ways to arrange all $%d$ students of the group in a line is $%d^{2}$}" % (tong, tong),
                 "False. This is a permutation of $%d$ elements, so it equals $%d!$, not $%d^{2}$." % (tong, tong, tong)),
            ],
            # b) TH - thay số vào đúng một công thức
            [
                (r"{\True The number of ways to choose any $2$ students of the group is $%d$}"
                 % chon2,
                 "True. The two chosen students have the same role, so this is a combination: $C_{%d}^{2} = %d$." % (tong, chon2)),
                ("{The number of ways to choose any $2$ students of the group is $%d$}" % a2,
                 "False. $%d$ is $A_{%d}^{2}$, used when the two positions have different roles. Here the two students are alike, so we must use $C_{%d}^{2} = %d$." % (a2, tong, tong, chon2)),
            ],
            # c) VD - phải có kết quả ý trước mới làm được
            [
                (r"{\True The number of ways to choose $2$ students, $1$ boy and $1$ girl, is $%d$}" % mot_nam_mot_nu,
                 r"True. Choose a boy and then a girl, using the multiplication rule: $%d \cdot %d = %d$." % (nam, nu, mot_nam_mot_nu)),
                ("{The number of ways to choose $2$ students, $1$ boy and $1$ girl, is $%d$}"
                 % tong,
                 r"False. $%d$ is the number of ways to choose ONE student at random (addition rule). Choosing one boy and one girl requires the multiplication rule: $%d \cdot %d = %d$." % (tong, nam, nu, mot_nam_mot_nu)),
            ],
            # d) VDC - phải tự nghĩ ra cách, không có công thức sẵn
            [
                (r"{\True The number of ways to choose $2$ students of the same gender is $%d$}"
                 % cung_gioi,
                 "True. Take the total number of ways to choose any $2$ students and subtract the number of ways to choose $1$ boy and $1$ girl: $%d - %d = %d$.\\\\\nAlternatively: $C_{%d}^{2} + C_{%d}^{2} = %d + %d = %d$."
                 % (chon2, mot_nam_mot_nu, cung_gioi, nam, nu,
                    calculate_coefficient(nam, 2),
                    calculate_coefficient(nu, 2), cung_gioi)),
                ("{The number of ways to choose $2$ students of the same gender is $%d$}" % chon2,
                 r"False. $%d$ is the number of ways to choose \textbf{any} $2$ students. We must subtract the $%d$ ways to choose $1$ boy and $1$ girl to get $%d$."
                 % (chon2, mot_nam_mot_nu, cung_gioi)),
            ])
        cauTF += TF_baitoan_du(debai, ds_abcd, 0, 0, socot)
    return cauTF


def L10_C8_TF_B_01(socau, socot=1):
    """Đúng/Sai - nhị thức Newton.

    Dựa trên bài K10_8_DS_1_TH của cô Lan, xếp lại bốn ý theo đúng thang
    NB - TH - VD - VDC (bản cũ bốn ý ngang mức nhau), và bỏ vòng lặp
    "while l > n: k = np.randint([1, n-1])" - vòng đó truyền một LIST cho
    randint và không cập nhật l, nếu rơi vào thì treo máy.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        n = random.choice([4, 5])
        k = random.randint(1, n - 1)
        a = random.randint(2, 4)
        v = (n, k, a)
        if v not in gt:
            gt.append(v)

    cauTF = ''
    for n, k, a in gt:
        # nhị thức (a + a x)^n
        he_so = calculate_coefficient(n, k) * a ** n
        tong_he_so = (a + a) ** n
        k_lech = k + 1 if k + 1 != n - k else max(1, k - 1)

        debai = (r"Consider the binomial expansion of $\left(%d + %dx\right)^{%d}$." % (a, a, n))

        ds_abcd = (
            # a) NB - nhắc lại một tính chất
            [
                (r"{\True This expansion has $%d$ terms}" % (n + 1),
                 r"True. The expansion of $\left(a + bx\right)^{n}$ has $n + 1$ terms, corresponding to $k = 0,\ 1,\ \ldots,\ %d$." % n),
                ("{This expansion has $%d$ terms}" % n,
                 "False. The index $k$ runs from $0$ to $%d$, so there are $%d$ terms."
                 % (n, n + 1)),
            ],
            # b) TH - thay số vào đúng một công thức
            [
                (r"{\True The coefficient of $x^{%d}$ in the expansion equals $%d$}"
                 % (k, he_so),
                 r"True. The term containing $x^{%d}$ is $C_{%d}^{%d}\cdot %d^{%d}\cdot\left(%dx\right)^{%d} = %dx^{%d}$."
                 % (k, n, k, a, n - k, a, k, he_so, k)),
                ("{The coefficient of $x^{%d}$ in the expansion equals $%d$}"
                 % (k, calculate_coefficient(n, k)),
                 r"False. $C_{%d}^{%d} = %d$ is only the binomial coefficient; it must still be multiplied by $%d^{%d}\cdot %d^{%d}$, giving $%d$."
                 % (n, k, calculate_coefficient(n, k), a, n - k, a, k, he_so)),
            ],
            # c) VD - phải hiểu ý trước mới kết luận được
            [
                (r"{\True The coefficient of $x^{%d}$ equals the coefficient of $x^{%d}$}"
                 % (k, n - k),
                 r"True. The coefficient of $x^{k}$ is $C_{%d}^{k}\cdot %d^{%d-k}\cdot %d^{k} = C_{%d}^{k}\cdot %d^{%d}$ - the power part does NOT depend on $k$ because the two terms of the binomial are equal. Since $C_{%d}^{%d} = C_{%d}^{%d}$, the two coefficients are equal."
                 % (n, a, n, a, n, a, n, n, k, n, n - k)),
                ("{The coefficient of $x^{%d}$ equals the coefficient of $x^{%d}$}"
                 % (k, k_lech),
                 "False. By symmetry the coefficient of $x^{%d}$ equals the coefficient of $x^{%d}$, not of $x^{%d}$." % (k, n - k, k_lech)),
            ],
            # d) VDC - phải tự nghĩ ra cách, không có công thức sẵn
            [
                (r"{\True The sum of all the coefficients of the expansion equals $%d$}"
                 % tong_he_so,
                 r"True. Write the expansion as $a_0 + a_1x + \ldots + a_{%d}x^{%d}$. Substituting $x = 1$: the right-hand side becomes exactly the sum of the coefficients, and the left-hand side becomes $\left(%d + %d\right)^{%d} = %d$."
                 % (n, n, a, a, n, tong_he_so)),
                ("{The sum of all the coefficients of the expansion equals $%d$}" % (a ** n),
                 r"False. Substituting $x = 1$ gives $\left(%d + %d\right)^{%d} = %d$, not $%d^{%d} = %d$."
                 % (a, a, n, tong_he_so, a, n, a ** n)),
            ])
        cauTF += TF_baitoan_du(debai, ds_abcd, 0, 0, socot)
    return cauTF


# ---------------------------------------------------------------------
# Ba dạng bổ sung: bộ chọn câu cần TRẢ LỜI NGẮN cho VD130, VD138 và
# TỰ LUẬN cho VD141, nhưng Mapping chưa khai nên đề hệ số 1 bị thiếu câu.
# CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
# ---------------------------------------------------------------------

def L10_C8_B23_VD130_SA_A_01(socau):
    """Trả lời ngắn: bài toán đếm thực tiễn dùng quy tắc cộng và nhân.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        v = (random.randint(3, 6), random.randint(3, 6), random.randint(2, 5))
        if v[0] != v[1] and v not in gt:
            gt.append(v)

    cau = ""
    for m, n, p in gt:
        kq = (m + n) * p
        debai = ("Going from city $A$ to city $C$ requires passing through city $B$. From $A$ to $B$ there are $%d$ bus routes and $%d$ train routes; from $B$ to $C$ there are $%d$ bus routes. In how many ways can one travel from $A$ to $C$?" % (m, n, p))
        giai = (r"Leg $A \to B$: go by bus \textbf{or} by train, two mutually exclusive options, so the addition rule gives $%d + %d = %d$ ways." % (m, n, m + n) +
                "\\\\\nTo go from $A$ to $C$ one must go leg $A \\to B$ \\textbf{and then} leg $B \\to C$, so the multiplication rule is used:\\\\\n$%d \\cdot %d = %d$ (ways)." % (m + n, p, kq))
        nhieu = _ba_nhieu8(kq, [m + n + p, m * n * p, m * p + n, m + n * p],
                           buoc=lambda t: kq + 5 * t)
        cau += MC_SA_answer_const(debai, kq, nhieu, giai, 0, 0, 2)
    return cau


def L10_C8_B24_VD138_SA_A_01(socau):
    """Trả lời ngắn: đếm thực tiễn dùng tổ hợp, có điều kiện về thành phần.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        nam = random.randint(6, 10)
        nu = random.randint(5, 9)
        v = (nam, nu)
        if v not in gt:
            gt.append(v)

    cau = ""
    for nam, nu in gt:
        c_nam = calculate_coefficient(nam, 2)
        kq = c_nam * nu
        debai = (r"A group has $%d$ boys and $%d$ girls. A team of $3$ students is to be chosen, with \textbf{exactly $2$ boys and $1$ girl}, and the members of the team have the same role. How many ways are there to choose?" % (nam, nu))
        giai = ("Choose $2$ boys from $%d$ boys; the boys have the same role, so this is a combination: $C_{%d}^{2} = %d$ ways."
                % (nam, nam, c_nam) +
                "\\\\\nChoose $1$ girl from $%d$ girls: $%d$ ways." % (nu, nu) +
                "\\\\\nBoth steps must be done, so the multiplication rule is used:\\\\\n$%d \\cdot %d = %d$ (ways)." % (c_nam, nu, kq))
        nhieu = _ba_nhieu8(
            kq, [c_nam + nu, calculate_coefficient(nam + nu, 3),
                 calculate_permutations(nam, 2) * nu,
                 calculate_coefficient(nam, 2) * calculate_coefficient(nu, 2)],
            buoc=lambda t: kq + 13 * t)
        cau += MC_SA_answer_const(debai, kq, nhieu, giai, 0, 0, 2)
    return cau


def L10_C8_B25_VD141_TL_A_01(socau, dong=1):
    """Tự luận: khai triển nhị thức Newton và các hệ số.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        n = random.choice([4, 5])
        a = random.choice([2, 3, -2])
        k = random.randint(1, n - 1)
        v = (n, a, k)
        if v not in gt:
            gt.append(v)

    cauTN = ""
    for n, a, k in gt:
        dau = "+" if a > 0 else "-"
        cac_hs = [calculate_coefficient(n, j) * a ** j for j in range(n + 1)]
        he_so_k = cac_hs[k]
        tong = (1 + a) ** n
        lon_nhat = max(cac_hs)
        vi_tri = [j for j, c in enumerate(cac_hs) if c == lon_nhat]

        debai = (r"Given the expression $P(x) = \left(1 %s %dx\right)^{%d}$."
                 % (dau, abs(a), n))

        hoi_a = "Write the binomial expansion of $P(x)$."
        # _da_thuc da tu boc $...$ - bo ra de khong thanh "$P(x) = $...$$"
        giai_a = (r"$P(x) = %s$." % _da_thuc(list(reversed(cac_hs))).strip("$") +
                  "\\\\\n(The term containing $x^{j}$ has coefficient $C_{%d}^{j}\\cdot \\left(%d\\right)^{j}$.)" % (n, a))

        hoi_b = "Find the coefficient of $x^{%d}$ in the expansion." % k
        giai_b = (r"The coefficient of $x^{%d}$ is $C_{%d}^{%d}\cdot\left(%d\right)^{%d} = %d\cdot %d = %d$."
                  % (k, n, k, a, k, calculate_coefficient(n, k),
                     a ** k, he_so_k))

        hoi_c = "Find the sum of all the coefficients in the expansion of $P(x)$."
        giai_c = ("The sum of the coefficients is the value of $P(x)$ at $x = 1$:\\\\\n$P(1) = \\left(1 %s %d\\right)^{%d} = \\left(%d\\right)^{%d} = %d$."
                  % (dau, abs(a), n, 1 + a, n, tong) +
                  "\\\\\nCheck by adding directly: $%s = %d$."
                  % (" + ".join(("%d" % c) if c >= 0 else ("(%d)" % c)
                                for c in cac_hs), tong))

        ds_abcd = [(hoi_a, r"P(x) = %s" % _da_thuc(list(reversed(cac_hs))).strip("$"), giai_a),
                   (hoi_b, "%d" % he_so_k, giai_b),
                   (hoi_c, "%d" % tong, giai_c)]
        cauTN += TL_answer_text(debai, ds_abcd, 0, 0, dong)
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
    r"""Đếm số tự nhiên có n chữ số bằng quy tắc nhân.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    Ý tưởng lấy từ tệp D12.py cũ của cô (D12B1_6, D12B1_6_1).
    """
    gt = []
    while len(gt) < socau:
        n = random.choice([3, 4, 5])
        loai = random.choice(["bat_ki", "chan", "le"])
        if (n, loai) not in gt:
            gt.append((n, loai))

    cauTN = ""
    for n, loai in gt:
        if loai == "bat_ki":
            so = 9 * 10 ** (n - 1)
            mo_ta = ""
            lap_luan = ("The first digit is not $0$, so there are $9$ choices." +
                        "\\\\\nEach remaining digit has $10$ choices, and there are $%d$ such digits." % (n - 1) +
                        "\\\\\nBy the multiplication rule: $9\\cdot 10^{%d} = %d$."
                        % (n - 1, so))
        elif loai == "chan":
            so = 9 * 10 ** (n - 2) * 5
            mo_ta = " EVEN"
            lap_luan = (r"The last digit must be even, so it is in $\left\{0; 2; 4; 6; 8\right\}$: $5$ choices." +
                        "\\\\\nThe first digit is not $0$: $9$ choices." +
                        "\\\\\nEach middle digit has $10$ choices, and there are $%d$ such digits." % (n - 2) +
                        "\\\\\nBy the multiplication rule: $9\\cdot 10^{%d}\\cdot 5 = %d$." % (n - 2, so))
        else:
            so = 9 * 10 ** (n - 2) * 5
            mo_ta = " ODD"
            lap_luan = (r"The last digit must be odd, so it is in $\left\{1; 3; 5; 7; 9\right\}$: $5$ choices." +
                        "\\\\\nThe first digit is not $0$: $9$ choices." +
                        "\\\\\nEach middle digit has $10$ choices, and there are $%d$ such digits." % (n - 2) +
                        "\\\\\nBy the multiplication rule: $9\\cdot 10^{%d}\\cdot 5 = %d$." % (n - 2, so))
        dung = "$%d$" % so
        nhieu = _ba_nhieu8(dung,
                           ["$%d$" % (10 ** n), "$%d$" % (9 * 10 ** n),
                            "$%d$" % (10 ** (n - 1) * 5)],
                           buoc=lambda t: "$%d$" % (so + t))
        debai = ("How many%s natural numbers have $%d$ digits?"
                 % (mo_ta, n))
        giai = (r"Let the required number be $\overline{a_1a_2\ldots a_{%d}}$ with $a_1 \neq 0$." % n +
                "\\\\\n" + lap_luan)
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C8_B23_TH128_SA_B_01(socau):
    r"""Lập số tự nhiên từ một tập chữ số - trả lời ngắn.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    Ý tưởng lấy từ tệp D12.py cũ của cô (D12Y1_5, D12K1_10).
    """
    gt = []
    while len(gt) < socau:
        m = random.choice([4, 5, 6])      # so chu so trong tap, khong co 0
        k = random.choice([2, 3])         # so chu so cua so can lap
        khac = random.choice([True, False])
        if (m, k, khac) not in gt:
            gt.append((m, k, khac))

    cau = ""
    for m, k, khac in gt:
        tap = ", ".join("$%d$" % (i + 1) for i in range(m))
        if khac:
            so = math.factorial(m) // math.factorial(m - k)
            mo_ta = "all distinct"
            lap_luan = ("Choosing $%d$ of the $%d$ digits in order, so this is a $%d$-PERMUTATION of $%d$ elements."
                        % (k, m, k, m) +
                        "\\\\\n"
                        r"$A_{%d}^{%d} = \dfrac{%d!}{\left(%d - %d"
                        r"\right)!} = %d$." % (m, k, m, m, k, so))
        else:
            so = m ** k
            mo_ta = "not necessarily distinct"
            lap_luan = ("Each digit has $%d$ choices (repetition allowed), and there are $%d$ positions." % (m, k) +
                        "\\\\\nBy the multiplication rule: $%d^{%d} = %d$."
                        % (m, k, so))
        debai = ("Using the digits %s, how many natural numbers with $%d$ digits that are %s can be formed?" % (tap, k, mo_ta))
        giai = lap_luan
        nhieu = _ba_nhieu8(str(so), [str(m ** k), str(m * k),
                                     str(math.factorial(m))],
                           buoc=lambda t: str(so + t))
        cau += MC_SA_answer_const(debai, str(so), nhieu, giai, 0, 0, 2)
    return cau


def L10_C8_B23_VD130_MC_B_01(socau, dang=1):
    r"""Đếm số tự nhiên thoả điều kiện chia hết.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    Ý tưởng lấy từ tệp D12.py cũ của cô (D12K1_13).
    """
    gt = []
    while len(gt) < socau:
        m = random.choice([5, 6, 7])
        if m not in gt:
            gt.append(m)

    cauTN = ""
    for m in gt:
        # tap {0, 1, ..., m-1}; so co 3 chu so doi mot khac nhau chia het 5
        # TH1: chu so cuoi = 0 -> (m-1)(m-2)
        # TH2: chu so cuoi = 5 (neu 5 < m) -> (m-2)(m-2)
        th1 = (m - 1) * (m - 2)
        th2 = (m - 2) * (m - 2) if m > 5 else 0
        so = th1 + th2
        tap = "; ".join("$%d$" % i for i in range(m))
        dung = "$%d$" % so
        nhieu = _ba_nhieu8(dung, ["$%d$" % th1, "$%d$" % (th1 + th1),
                                  "$%d$" % ((m - 1) * (m - 1))],
                           buoc=lambda t: "$%d$" % (so + t))
        debai = ("Using the digits %s, how many three-digit natural numbers with DISTINCT digits that are divisible by $5$ can be formed?"
                 % tap)
        if th2:
            giai = ("A number divisible by $5$ has units digit $0$ or $5$; we split into two DISJOINT cases and then ADD." +
                    "\\\\\nCase 1 - ends in $0$: the hundreds digit has $%d$ choices (not $0$), the tens digit has $%d$ choices, giving $%d\\cdot %d = %d$ numbers."
                    % (m - 1, m - 2, m - 1, m - 2, th1) +
                    "\\\\\nCase 2 - ends in $5$: the hundreds digit is neither $0$ nor $5$, so it has $%d$ choices, the tens digit has $%d$ choices, giving $%d\\cdot %d = %d$ numbers."
                    % (m - 2, m - 2, m - 2, m - 2, th2) +
                    "\\\\\nBy the addition rule: $%d + %d = %d$ numbers."
                    % (th1, th2, so))
        else:
            giai = ("A number divisible by $5$ has units digit $0$ or $5$; here the given set has no digit $5$, so only the case ending in $0$ remains." +
                    "\\\\\nThe hundreds digit has $%d$ choices (not $0$, which is already used), the tens digit has $%d$ choices." % (m - 1, m - 2) +
                    "\\\\\nBy the multiplication rule: $%d\\cdot %d = %d$ numbers."
                    % (m - 1, m - 2, so))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C8_B23_VD130_SA_B_01(socau):
    r"""Đếm số tự nhiên có ràng buộc về vị trí chữ số - trả lời ngắn.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    Ý tưởng lấy từ tệp D12.py cũ của cô (D12B1_8, D12K1_9).
    """
    MAU = [
        ("How many $5$-digit natural numbers are there in which digits equidistant from the middle digit are equal?", 900,
         r"The number has the form $\overline{abcba}$ with $a \neq 0$." + "\\\\\n" +
         "$a$ has $9$ choices (not $0$), $b$ has $10$ choices, $c$ has $10$ choices." + "\\\\\n" +
         "The other two digits are FORCED by $a$ and $b$, so there are no further choices." + "\\\\\n" +
         r"By the multiplication rule: $9\cdot 10\cdot 10 = 900$ numbers."),
        ("How many two-digit natural numbers have the tens digit GREATER THAN the units digit?", 45,
         r"Let the number be $\overline{ab}$ with $a > b$ and $a \neq 0$." +
         "\\\\\n" +
         r"For each $a$ from $1$ to $9$, the digit $b$ may only be taken from $\left\{0; 1; \ldots; a-1\right\}$, so there are exactly $a$ choices." + "\\\\\n" +
         r"The total number of ways is $1 + 2 + \cdots + 9 = \dfrac{9\cdot 10}{2} = 45$."),
        ("How many two-digit natural numbers have the tens digit LESS THAN the units digit?", 36,
         r"Let the number be $\overline{ab}$ with $a < b$ and $a \neq 0$." +
         "\\\\\n" +
         r"For each $a$ from $1$ to $8$, the digit $b$ is taken from $\left\{a+1; \ldots; 9\right\}$, so there are $9 - a$ choices." +
         "\\\\\n" +
         r"The total number of ways is $8 + 7 + \cdots + 1 = \dfrac{8\cdot 9}{2} = 36$."),
    ]
    gt = _chon_chi_muc8(len(MAU), socau)

    cau = ""
    for i in gt:
        hoi, dap, giai = MAU[i]
        nhieu = _ba_nhieu8(str(dap), [str(dap + 10), str(dap * 2),
                                      str(90)],
                           buoc=lambda t: str(dap + t))
        cau += MC_SA_answer_const(hoi, str(dap), nhieu, giai, 0, 0, 2)
    return cau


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
        nhieu = _ba_nhieu8(dung,
                           ["$%d$" % _to_hop8(n, a),
                            "$%d$" % _to_hop8(n + 1, c),
                            "$%d$" % (n * c)],
                           buoc=lambda t: "$%d$" % (kq + t))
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
    r"""Số đường chéo của đa giác lồi.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    Ý tưởng lấy từ tệp D12.py cũ của cô (D12K2_4).
    """
    gt = []
    while len(gt) < socau:
        n = random.choice([6, 7, 8, 9, 10, 12, 15, 20])
        if n not in gt:
            gt.append(n)

    cauTN = ""
    for n in gt:
        so = _to_hop8(n, 2) - n
        dung = "$%d$" % so
        nhieu = _ba_nhieu8(dung,
                           ["$%d$" % _to_hop8(n, 2), "$%d$" % n,
                            "$%d$" % (n * (n - 3))],
                           buoc=lambda t: "$%d$" % (so + t))
        debai = ("How many diagonals does a convex polygon with $%d$ sides have?" % n)
        giai = ("Each segment joining two vertices of the polygon is either a SIDE or a DIAGONAL." +
                "\\\\\nThe number of segments joining two of the $%d$ vertices is $C_{%d}^{2} = %d$." % (n, n, _to_hop8(n, 2)) +
                "\\\\\nExactly $%d$ of them are sides of the polygon." % n +
                "\\\\\nThe number of diagonals $= %d - %d = %d$."
                % (_to_hop8(n, 2), n, so) +
                "\\\\\n(General formula: $\\dfrac{n\\left(n-3\\right)}{2} = \\dfrac{%d\\cdot %d}{2} = %d$.)" % (n, n - 3, so))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C8_B24_VD138_SA_B_01(socau):
    r"""Đếm tam giác từ một tập điểm có điểm thẳng hàng - trả lời ngắn.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    Ý tưởng lấy từ tệp D12.py cũ của cô (D12K2_10, D12K2_16).
    """
    gt = []
    while len(gt) < socau:
        p = random.choice([4, 5, 6])      # so diem tren duong thang a
        q = random.choice([3, 4, 5])      # so diem tren duong thang b
        if (p, q) not in gt:
            gt.append((p, q))

    cau = ""
    for p, q in gt:
        n = p + q
        so = _to_hop8(n, 3) - _to_hop8(p, 3) - _to_hop8(q, 3)
        debai = ("Given two parallel lines $a$ and $b$. On line $a$ take $%d$ distinct points, and on line $b$ take $%d$ distinct points. How many triangles have their three vertices among these points?" % (p, q))
        giai = ("Choose any $3$ of the $%d$ points: $C_{%d}^{3} = %d$ ways." % (n, n, _to_hop8(n, 3)) +
                "\\\\\nThree points do NOT form a triangle when they are collinear, that is, all on $a$ or all on $b$." +
                "\\\\\nThe number of collinear triples: $C_{%d}^{3} + C_{%d}^{3} = %d + %d = %d$."
                % (p, q, _to_hop8(p, 3), _to_hop8(q, 3),
                   _to_hop8(p, 3) + _to_hop8(q, 3)) +
                "\\\\\nThe number of triangles $= %d - %d = %d$."
                % (_to_hop8(n, 3),
                   _to_hop8(p, 3) + _to_hop8(q, 3), so) +
                "\\\\\nAlternatively: a triangle has $2$ vertices on $a$ and $1$ vertex on $b$, or the reverse: $C_{%d}^{2}C_{%d}^{1} + C_{%d}^{1}C_{%d}^{2} = %d$."
                % (p, q, p, q, so))
        nhieu = _ba_nhieu8(str(so), [str(_to_hop8(n, 3)), str(p * q),
                                     str(_to_hop8(p, 3) + _to_hop8(q, 3))],
                           buoc=lambda t: str(so + t))
        cau += MC_SA_answer_const(debai, str(so), nhieu, giai, 0, 0, 2)
    return cau


def L10_C8_B24_VD138_TL_B_01(socau, dong=1):
    r"""Tự luận: bài toán đếm thực tiễn dùng tổ hợp.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    Ý tưởng lấy từ tệp D12.py cũ của cô (D12K2_2, D12B2_14).
    """
    gt = []
    while len(gt) < socau:
        n = random.choice([8, 10, 12, 14, 16])
        if n not in gt:
            gt.append(n)

    cauTN = ""
    for n in gt:
        luot_di = _to_hop8(n, 2)
        ca_mua = 2 * luot_di
        debai = ("A national football championship has $%d$ clubs taking part. The teams play a double round-robin: a first leg and a second leg, any two teams meeting exactly once in each leg." % n)

        hoi_a = "Find the number of matches in the FIRST LEG."
        giai_a = ("Each first-leg match corresponds to a way of choosing $2$ teams from $%d$ teams, WITHOUT regard to order." % n +
                  "\\\\\nThe number of matches is $C_{%d}^{2} = \\dfrac{%d\\cdot %d}{2} = %d$."
                  % (n, n, n - 1, luot_di))

        hoi_b = "Find the total number of matches in the WHOLE SEASON."
        giai_b = ("The second leg has the same number of matches as the first leg." +
                  "\\\\\nTotal number of matches $= 2\\cdot %d = %d$."
                  % (luot_di, ca_mua))

        hoi_c = ("Explain why in part a) a COMBINATION must be used rather than a permutation.")
        giai_c = ("The match between team $X$ and team $Y$ is also the match between $Y$ and $X$ - the order does NOT matter." +
                  "\\\\\nHence this is a COMBINATION problem." +
                  "\\\\\nIf we used the arrangement $A_{%d}^{2} = %d$, each match would be counted twice; that number is exactly the total number of matches in the WHOLE SEASON (because the first and second legs differ in which team is home or away)." % (n, ca_mua))

        ds_abcd = [(hoi_a, r"C_{%d}^{2} = %d" % (n, luot_di), giai_a),
                   (hoi_b, r"%d \text{ matches}" % ca_mua, giai_b),
                   (hoi_c, r"\text{Because order does not matter}", giai_c)]
        cauTN += TL_answer_text(debai, ds_abcd, 0, 0, dong)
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
        if (n, hoi) not in gt:
            gt.append((n, hoi))

    cauTN = ""
    for n, hoi in gt:
        if hoi == "so_hang":
            so = n + 1
            dung = "$%d$" % so
            nhieu = _ba_nhieu8(dung, ["$%d$" % n, "$%d$" % (n - 1),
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
                nhieu = [r"$C_{4}^{2}a^{3}b$", r"$C_{4}^{1}a^{3}b$",
                         r"$C_{4}^{3}ab^{3}$"]
                giai = (r"The expansion of $\left(a + b\right)^{4}$ has $5$ terms, so the MIDDLE term is the $3$rd term." +
                        "\\\\\nThe $3$rd term corresponds to $k = 2$: $C_{4}^{2}a^{4-2}b^{2} = C_{4}^{2}a^{2}b^{2} = 6a^{2}b^{2}$.")
                debai = (r"In the expansion of $\left(a + b\right)^{4}$ in decreasing powers of $a$, the middle term is")
            else:
                dung = ("$C_{5}^{2}a^{3}b^{2}$ and $C_{5}^{3}a^{2}b^{3}$")
                nhieu = ["only $C_{5}^{2}a^{3}b^{2}$",
                         "only $C_{5}^{3}a^{2}b^{3}$",
                         "$C_{5}^{1}a^{4}b$ and $C_{5}^{4}ab^{4}$"]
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
