# ==========================================================
# CHƯƠNG 6 (lớp 10): HÀM SỐ, ĐỒ THỊ VÀ ỨNG DỤNG
#   Bài 15. Hàm số
#   Bài 16. Hàm số bậc hai
#   Bài 17. Dấu của tam thức bậc hai
#   Bài 18. Phương trình quy về phương trình bậc hai
#
# Nguồn: tệp LopXChuong6.py của cô Lan. Tệp ấy ở FORM CŨ (tự mở tệp
# de.tex rồi de.write), nên viết lại cho đúng khuôn math_type -
# math_type.py GIỮ NGUYÊN, không sửa một dòng nào.
#
# HAI LỖI trong tệp của cô đã tránh khi viết lại:
#   1. K10_6_15_1_1 hỏi "đại lượng y nào LÀ hàm số của x" nhưng đặt
#      \True vào bảng X1 - chính là bảng cô chú thích "# KHÔNG phải hàm
#      số" (có một giá trị x lặp lại). Đáp án đặt nhầm vào phương án sai.
#   2. K10_6_18_1_1 lấy nghiem_hq[1] nên IndexError khi phương trình có
#      ít hơn hai nghiệm; và viết {$\True S = \varnothing$} - đặt \True
#      BÊN TRONG $...$ nên LaTeX hỏng.
#
# HÌNH VẼ: bảng xét dấu và bảng biến thiên vẽ bằng TikZ THUẦN, không
# dùng tkz-tab. Lý do: tkz-tab cần tabvar.sty, máy cô Lan không có gói
# này (đã gặp khi dịch PDF), còn TikZ thuần thì chạy ở mọi nơi.
# ==========================================================
import math
import random

from math_type import *
from sa_bon_ki_tu import sa_bon_ki_tu  # trả lời ngắn: đáp số tối đa 4 kí tự (cô Lan 28/10/2026)

DAU_THAP_PHAN = "."


def _xx6(x, n=2):
    """Làm tròn n chữ số thập phân rồi viết theo cách viết Việt Nam."""
    s = ("%%.%df" % n) % float(x)
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    if s in ("-0", ""):
        s = "0"
    return s.replace(".", DAU_THAP_PHAN)


def _toa6(x):
    """Số dùng LÀM TOẠ ĐỘ TikZ - luôn dấu CHẤM, không phải dấu phẩy."""
    s = "%.4f" % float(x)
    return s.rstrip("0").rstrip(".") or "0"


def _ba_nhieu6(dapso, ung_vien, buoc=None):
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


def _tam_thuc(a, b, c):
    r"""Viết $ax^2 + bx + c$ thành LaTeX gọn."""
    phan = []
    if a == 1:
        phan.append("x^2")
    elif a == -1:
        phan.append("-x^2")
    else:
        phan.append("%dx^2" % a)
    if b:
        if b == 1:
            phan.append("+ x")
        elif b == -1:
            phan.append("- x")
        elif b > 0:
            phan.append("+ %dx" % b)
        else:
            phan.append("- %dx" % (-b))
    if c:
        phan.append(("+ %d" % c) if c > 0 else ("- %d" % (-c)))
    return " ".join(phan)


def _nghiem_bac_hai(a, b, c):
    """Hai nghiệm của ax^2+bx+c=0 nếu delta > 0, ngược lại None."""
    delta = b * b - 4 * a * c
    if delta <= 0:
        return None
    can = math.isqrt(delta)
    if can * can != delta:
        return None
    x1 = (-b - can) / (2.0 * a)
    x2 = (-b + can) / (2.0 * a)
    return (min(x1, x2), max(x1, x2))


def _dinh(a, b, c):
    """Toạ độ đỉnh của parabol y = ax^2 + bx + c."""
    xi = -b / (2.0 * a)
    yi = a * xi * xi + b * xi + c
    return xi, yi


# ---------------------------------------------------------------------
# HÌNH VẼ - TikZ thuần
# ---------------------------------------------------------------------

def _hinh_parabola(a, b, c, x_tu=None, x_den=None):
    """Đồ thị parabol y = ax^2 + bx + c với trục toạ độ và đỉnh."""
    xi, yi = _dinh(a, b, c)
    if x_tu is None:
        x_tu, x_den = xi - 3, xi + 3
    # lấy biên y theo giá trị thực của hàm ở hai đầu và ở đỉnh
    cac_y = [a * t * t + b * t + c for t in (x_tu, x_den, xi)]
    y_tu, y_den = min(cac_y) - 1, max(cac_y) + 1
    return (
        "\\begin{tikzpicture}[>=stealth,x=0.8cm,y=0.55cm,thick,"
        "line join=round]\n"
        "\\draw[->] (%s,0) -- (%s,0) node[below right]{\\footnotesize $x$};\n"
        % (_toa6(x_tu - 0.5), _toa6(x_den + 0.5)) +
        "\\draw[->] (0,%s) -- (0,%s) node[left]{\\footnotesize $y$};\n"
        % (_toa6(y_tu - 0.5), _toa6(y_den + 0.5)) +
        "\\node[below left] at (0,0) {\\footnotesize $O$};\n"
        "\\clip (%s,%s) rectangle (%s,%s);\n"
        % (_toa6(x_tu - 0.5), _toa6(y_tu - 0.5),
           _toa6(x_den + 0.5), _toa6(y_den + 0.5)) +
        "\\draw[very thick,smooth,samples=120,domain=%s:%s] "
        "plot(\\x,{(%s)*(\\x)*(\\x) + (%s)*(\\x) + (%s)});\n"
        % (_toa6(x_tu), _toa6(x_den), _toa6(a), _toa6(b), _toa6(c)) +
        "\\fill[black] (%s,%s) circle[radius=2pt];\n"
        % (_toa6(xi), _toa6(yi)) +
        "\\end{tikzpicture}")


def _hinh_gap_khuc(diem):
    """Đồ thị gấp khúc qua danh sách điểm, có lưới và trục."""
    xs = [p[0] for p in diem]
    ys = [p[1] for p in diem]
    x_tu, x_den = min(xs) - 1, max(xs) + 1
    y_tu, y_den = min(ys) - 1, max(ys) + 1
    ra = ["\\begin{tikzpicture}[>=stealth,x=0.8cm,y=0.8cm,thick,"
          "line join=round]"]
    ra.append("\\draw[help lines,line width=0.2pt] (%s,%s) grid (%s,%s);"
              % (_toa6(x_tu), _toa6(y_tu), _toa6(x_den), _toa6(y_den)))
    ra.append("\\draw[->] (%s,0) -- (%s,0) node[below right]"
              "{\\footnotesize $x$};" % (_toa6(x_tu), _toa6(x_den)))
    ra.append("\\draw[->] (0,%s) -- (0,%s) node[left]{\\footnotesize $y$};"
              % (_toa6(y_tu), _toa6(y_den)))
    ra.append("\\node[below left] at (0,0) {\\footnotesize $O$};")
    duong = " -- ".join("(%s,%s)" % (_toa6(x), _toa6(y)) for x, y in diem)
    ra.append("\\draw[very thick] %s;" % duong)
    for x, y in diem:
        ra.append("\\fill[black] (%s,%s) circle[radius=2pt];"
                  % (_toa6(x), _toa6(y)))
    ra.append("\\end{tikzpicture}")
    return "\n".join(ra)


def _hinh_bang_xet_dau(ten_ham, moc, dau):
    r"""Bảng xét dấu vẽ bằng TikZ thuần (không dùng tkz-tab).

    moc: nhãn các mốc, đã gồm -\infty ở đầu và +\infty ở cuối.
    dau: dấu trên từng khoảng, đúng len(moc) - 1 phần tử.

    Bản đầu đặt mốc đầu và mốc cuối ĐÚNG TẠI viền nên $-\infty$ chồng
    lên khung, còn số $0$ tại nghiệm thì đè lên dấu. Nay chừa lề hai bên
    và tách hẳn hàng dấu ra khỏi vị trí nghiệm.
    """
    n = len(moc)
    rong = 2.6
    le = 0.7                      # lề hai bên để nhãn vô cực không tràn
    x_nhan = -1.5                 # cột nhãn bên trái
    tong = 2 * le + rong * (n - 1)

    def X(i):
        return le + rong * i

    ra = ["\\begin{tikzpicture}[x=1cm,y=1cm,thick]"]
    ra.append("\\draw (%s,0) rectangle (%s,1.7);" % (_toa6(x_nhan),
                                                     _toa6(tong)))
    ra.append("\\draw (%s,0.85) -- (%s,0.85);" % (_toa6(x_nhan),
                                                  _toa6(tong)))
    ra.append("\\draw (0,0) -- (0,1.7);")
    ra.append("\\node at (%s,1.28) {\\footnotesize $x$};"
              % _toa6(x_nhan / 2))
    ra.append("\\node at (%s,0.42) {\\footnotesize $%s$};"
              % (_toa6(x_nhan / 2), ten_ham))
    for i, m in enumerate(moc):
        ra.append("\\node at (%s,1.28) {\\footnotesize $%s$};"
                  % (_toa6(X(i)), m))
    for i, d in enumerate(dau):
        ra.append("\\node at (%s,0.42) {\\footnotesize $%s$};"
                  % (_toa6((X(i) + X(i + 1)) / 2), d))
    # tại mỗi nghiệm: vạch đứt và số 0
    for i in range(1, n - 1):
        ra.append("\\draw[dashed,line width=0.4pt] (%s,0) -- (%s,0.85);"
                  % (_toa6(X(i)), _toa6(X(i))))
        # nền trắng để đường nét đứt không gạch ngang qua số 0
        ra.append("\\node[fill=white,inner sep=1.5pt] at (%s,0.42) "
                  "{\\footnotesize $0$};" % _toa6(X(i)))
    ra.append("\\end{tikzpicture}")
    return "\n".join(ra)


def _hinh_bang_bien_thien(a, b, c):
    """Bảng biến thiên của hàm số bậc hai, vẽ bằng TikZ thuần."""
    xi, yi = _dinh(a, b, c)
    ra = ["\\begin{tikzpicture}[x=1cm,y=1cm,thick]"]
    ra.append("\\draw (-1.5,0) rectangle (7.5,2.6);")
    ra.append("\\draw (-1.5,1.9) -- (7.5,1.9);")
    ra.append("\\draw (0,0) -- (0,2.6);")
    ra.append("\\node at (-0.75,2.25) {\\footnotesize $x$};")
    ra.append("\\node at (-0.75,0.95) {\\footnotesize $y$};")
    ra.append("\\node at (0.7,2.25) {\\footnotesize $-\\infty$};")
    ra.append("\\node at (3.75,2.25) {\\footnotesize $%s$};" % _xx6(xi))
    ra.append("\\node at (6.8,2.25) {\\footnotesize $+\\infty$};")
    ra.append("\\draw[dashed,line width=0.4pt] (3.75,0) -- (3.75,1.9);")
    if a > 0:
        ra.append("\\node at (0.7,1.6) {\\footnotesize $+\\infty$};")
        ra.append("\\node at (6.8,1.6) {\\footnotesize $+\\infty$};")
        ra.append("\\node[fill=white,inner sep=1.5pt] at (3.75,0.5) {\\footnotesize $%s$};" % _xx6(yi))
        ra.append("\\draw[->] (1.25,1.5) -- (3.3,0.68);")
        ra.append("\\draw[->] (4.2,0.68) -- (6.25,1.5);")
    else:
        ra.append("\\node at (0.7,0.35) {\\footnotesize $-\\infty$};")
        ra.append("\\node at (6.8,0.35) {\\footnotesize $-\\infty$};")
        ra.append("\\node[fill=white,inner sep=1.5pt] at (3.75,1.45) {\\footnotesize $%s$};" % _xx6(yi))
        ra.append("\\draw[->] (1.25,0.55) -- (3.3,1.32);")
        ra.append("\\draw[->] (4.2,1.32) -- (6.25,0.55);")
    ra.append("\\end{tikzpicture}")
    return "\n".join(ra)


# =====================================================================
# BÀI 15. HÀM SỐ
# =====================================================================

def L10_C6_B15_NB086_MC_A_01(socau, dang=1):
    """Nhận ra mô hình thực tế dẫn đến khái niệm hàm số.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    LA_HAM = [
        ("The distance $s$ traveled by a car moving at a constant speed depends on the time $t$",
         r"for each time $t$ there is \textbf{exactly one} distance"),
        ("A taxi fare $y$ depends on the number of kilometers $x$ traveled",
         r"for each number of kilometers $x$ there is \textbf{exactly one} amount to pay"),
        ("The area $S$ of a square depends on the side length $a$",
         r"for each side length $a$ there is \textbf{exactly one} area"),
    ]
    KHONG_HAM = [
        "For each student in the class, we record the subjects that student likes (a student may like several subjects)",
        "For each real number $x$, we record the numbers $y$ such that $y^2 = x$",
        "For each month of the year, we record the days on which it rains",
        "For each class in the school, we record the names of the students in that class",
    ]
    gt = []
    while len(gt) < socau:
        i = random.randrange(len(LA_HAM))
        if i not in gt:
            gt.append(i)
        if len(gt) >= len(LA_HAM):
            break

    cauTN = ""
    for i in gt:
        mo_ta, ly_do = LA_HAM[i]
        debai = (r"Which of the following situations gives a \textbf{function}?")
        giai = ("A rule is a function when \\textbf{each} value of the first quantity corresponds to \\textbf{exactly one} value of the second quantity.\\\\\n``%s'' is a function because %s." % (mo_ta, ly_do) +
                "\\\\\nThe other situations are not functions because some value of the first quantity corresponds to \\textbf{several} values of the second quantity (for example, $y^2 = x$ with $x > 0$ gives \\textbf{two} values of $y$).")
        cauTN += _MC_khong_cham(debai, "%s." % mo_ta,
                                   ["%s." % t for t in KHONG_HAM],
                                   giai, 0, 0, dang)
    return cauTN


def L10_C6_B15_NB087_MC_A_01(socau, dang=1):
    r"""Tìm tập xác định của hàm số.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        a = random.randint(-5, 3)
        b = random.randint(a + 1, a + 6)
        if (a, b) not in gt:
            gt.append((a, b))

    cauTN = ""
    for a, b in gt:
        dung = (r"$D = \left[%d;\ +\infty\right) \setminus \left\{%d\right\}$"
                % (a, b))
        nhieu = [r"$D = \left(%d;\ +\infty\right) \setminus \left\{%d\right\}$"
                 % (a, b),
                 r"$D = \left[%d;\ +\infty\right)$" % a,
                 r"$D = \mathbb{R} \setminus \left\{%d\right\}$" % b,
                 r"$D = \left[%d;\ %d\right)$" % (a, b)]
        debai = (r"Find the domain $D$ of the function $y = \dfrac{\sqrt{x %s %d}}{x %s %d}$."
                 % ("-" if a >= 0 else "+", abs(a),
                    "-" if b >= 0 else "+", abs(b)))
        giai = ("The function is defined when both of the following hold:\\\\\n$\\bullet$ the expression under the root is nonnegative: $x %s %d \\ge 0 \\Leftrightarrow x \\ge %d$;"
                % ("-" if a >= 0 else "+", abs(a), a) +
                "\\\\\n$\\bullet$ the denominator is not $0$: $x %s %d \\ne 0 \\Leftrightarrow x \\ne %d$."
                % ("-" if b >= 0 else "+", abs(b), b) +
                "\\\\\nSince $%d > %d$, the value $x = %d$ lies in the half-open interval $\\left[%d;\\ +\\infty\\right)$ and must be excluded."
                % (b, a, b, a) +
                "\\\\\nHence $D = \\left[%d;\\ +\\infty\\right) \\setminus \\left\\{%d\\right\\}$." % (a, b))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C6_B15_NB087_SA_A_01(socau):
    r"""Số phần tử nguyên của tập xác định.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.

    Dùng hàm có tập xác định là ĐOẠN để số phần tử nguyên là hữu hạn.
    """
    gt = []
    while len(gt) < socau:
        a = random.randint(-6, 0)
        b = random.randint(a + 3, a + 12)
        if (a, b) not in gt:
            gt.append((a, b))

    cau = ""
    for a, b in gt:
        kq = b - a + 1
        debai = (r"Given the function $y = \sqrt{x %s %d} + \sqrt{%d - x}$. How many \textbf{integers} are in the domain of the function?" % ("-" if a >= 0 else "+", abs(a), b))
        giai = ("The function is defined when both expressions under the roots are nonnegative:\\\\\n$x %s %d \\ge 0 \\Leftrightarrow x \\ge %d$ and $%d - x \\ge 0 \\Leftrightarrow x \\le %d$."
                % ("-" if a >= 0 else "+", abs(a), a, b, b) +
                "\\\\\nHence $D = \\left[%d;\\ %d\\right]$." % (a, b) +
                "\\\\\nThe integers in $D$ are $%d;\\ %d;\\ \\ldots;\\ %d$, which is $%d - \\left(%d\\right) + 1 = %d$ numbers."
                % (a, a + 1, b, b, a, kq))
        nhieu = _ba_nhieu6(kq, [b - a, kq + 1, abs(a) + abs(b)],
                           buoc=lambda t: kq + 2 * t)
        cau += MC_SA_answer_const(debai, kq, nhieu, giai, 0, 0, 2)
    return cau


def L10_C6_B15_NB089_MC_A_01(socau, dang=1):
    r"""Nhận ra đồ thị của một hàm số.

    Chính là bài K10_6_15_1_1 của cô Lan, nhưng SỬA LỖI: bản của cô hỏi
    "đại lượng $y$ nào LÀ hàm số của $x$" mà lại đặt \True vào bảng $X1$
    - đúng bảng cô chú thích "# KHÔNG phải hàm số" vì có một giá trị $x$
    lặp lại. Đáp án đặt nhầm vào phương án sai.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    def _bang_xy(X, Y):
        cot = "|" + "c|" * (len(X) + 1)
        d1 = " & ".join("$%d$" % v for v in X)
        d2 = " & ".join("$%d$" % v for v in Y)
        return (r"\begin{tabular}{%s}\hline $x$ & %s \\\hline "
                r"$y$ & %s \\\hline\end{tabular}" % (cot, d1, d2))

    gt = []
    while len(gt) < socau:
        n = 5
        # bảng ĐÚNG là hàm số: x đôi một khác nhau (y được phép lặp)
        X_dung = sorted(random.sample(range(-6, 10), n))
        Y_dung = [random.randint(-8, 12) for _ in range(n)]
        v = (tuple(X_dung), tuple(Y_dung))
        if v not in gt:
            gt.append(v)

    cauTN = ""
    for X_dung, Y_dung in gt:
        X_dung, Y_dung = list(X_dung), list(Y_dung)
        dung = _bang_xy(X_dung, Y_dung)
        # ba bảng SAI: đều có một giá trị x lặp lại
        nhieu = []
        for _ in range(3):
            Xs = sorted(random.sample(range(-6, 10), 4))
            lap = random.choice(Xs)
            Xs = sorted(Xs + [lap])
            Ys = random.sample(range(-8, 12), 5)
            nhieu.append(_bang_xy(Xs, Ys))

        debai = (r"Given tables of corresponding values of two quantities $x$ and $y$. Which table shows $y$ as a \textbf{function} of $x$?")
        giai = ("$y$ is a function of $x$ when \\textbf{each} value of $x$ corresponds to \\textbf{exactly one} value of $y$.\\\\\nIn the correct table, the values of $x$ are \\textbf{pairwise distinct}, so each $x$ corresponds to only one $y$.\\\\\nIn the other three tables, some value of $x$ \\textbf{appears twice} with two different values of $y$, so $y$ is not a function of $x$.\\\\\nNote: values of $y$ \\textbf{may} repeat - this does not matter.")
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C6_B15_TH088_MC_A_01(socau, dang=1):
    r"""Cách cho hàm số bằng bảng, bằng biểu đồ, bằng công thức.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        a = random.randint(2, 6)
        b = random.randint(-8, 8)
        x0 = random.randint(-4, 5)
        if (a, b, x0) not in gt:
            gt.append((a, b, x0))

    cauTN = ""
    for a, b, x0 in gt:
        kq = a * x0 * x0 + b
        dung = r"$%d$" % kq
        nhieu = [r"$%d$" % x for x in _ba_nhieu6(
            kq, [a * x0 + b, (a * x0) ** 2 + b, a * x0 * x0 - b, -kq],
            buoc=lambda t: kq + 3 * t)]
        debai = (r"Given the function defined by the formula $f(x) = %dx^2 %s %d$. Compute $f\left(%d\right)$."
                 % (a, "+" if b >= 0 else "-", abs(b), x0))
        giai = ("Substitute $x = %d$ into the formula:" % x0 +
                "\\\\\n"
                r"$f\left(%d\right) = %d\cdot\left(%d\right)^2 %s %d = "
                r"%d\cdot %d %s %d = %d$."
                % (x0, a, x0, "+" if b >= 0 else "-", abs(b),
                   a, x0 * x0, "+" if b >= 0 else "-", abs(b), kq) +
                "\\\\\nNote that you must square \\textbf{first} and then multiply by the coefficient.")
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def _do_thi_gap_khuc_ngau_nhien():
    """Năm điểm của một đồ thị gấp khúc, các đoạn đổi chiều rõ ràng."""
    x = [-4, -2, 0, 2, 4]
    y = [random.randint(-3, -1), random.randint(1, 3),
         random.randint(-3, -1), random.randint(1, 3),
         random.randint(-3, -1)]
    return list(zip(x, y))


def L10_C6_B15_TH090_MC_A_01(socau, dang=1):
    r"""Đọc khoảng đồng biến, nghịch biến từ ĐỒ THỊ - CÓ HÌNH VẼ.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.

    Đồ thị gấp khúc được sinh sao cho các đoạn ĐỔI CHIỀU luân phiên, nên
    khoảng đồng biến/nghịch biến đọc được chắc chắn - khác bản của cô
    (K10_6_15_1_2) vốn ghi cứng kết luận theo dấu của một hệ số mà không
    đối chiếu với các điểm thật.
    """
    gt = []
    while len(gt) < socau:
        diem = _do_thi_gap_khuc_ngau_nhien()
        v = tuple(diem)
        if v not in gt:
            gt.append(v)

    cauTN = ""
    for diem in gt:
        diem = list(diem)
        hinh = _hinh_gap_khuc(diem)
        # chọn một đoạn và hỏi về nó
        i = random.randrange(len(diem) - 1)
        (x1, y1), (x2, y2) = diem[i], diem[i + 1]
        tang = y2 > y1
        chieu = "increasing" if tang else "decreasing"
        nguoc = "decreasing" if tang else "increasing"
        dung = (r"The function is %s on the interval $\left(%d;\ %d\right)$"
                % (chieu, x1, x2))
        nhieu = [r"The function is %s on the interval $\left(%d;\ %d\right)$"
                 % (nguoc, x1, x2)]
        for j in range(len(diem) - 1):
            if j == i:
                continue
            (u1, v1), (u2, v2) = diem[j], diem[j + 1]
            sai_chieu = "decreasing" if v2 > v1 else "increasing"
            nhieu.append(r"The function is %s on the interval $\left(%d;\ %d\right)$"
                         % (sai_chieu, u1, u2))

        debai = (r"Given the graph of the function $y = f(x)$ as shown. Which of the following statements is \textbf{true}?")
        giai = ("On an interval, a function is \\textbf{increasing} if its graph goes \\textbf{up} from left to right and \\textbf{decreasing} if the graph goes \\textbf{down}.\\\\\nOn the interval $\\left(%d;\\ %d\\right)$, the graph goes from the point $\\left(%d;\\ %d\\right)$ to the point $\\left(%d;\\ %d\\right)$: the value of $y$ %s from $%d$ to $%d$."
                % (x1, x2, x1, y1, x2, y2,
                   "increases" if tang else "decreases", y1, y2) +
                "\\\\\nHence the function is %s on the interval $\\left(%d;\\ %d\\right)$."
                % (chieu, x1, x2))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, hinh, 0, dang)
    return cauTN


def L10_C6_B15_TH091_MC_A_01(socau, dang=1):
    r"""Đọc giá trị lớn nhất, nhỏ nhất từ ĐỒ THỊ - CÓ HÌNH VẼ.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        diem = _do_thi_gap_khuc_ngau_nhien()
        ys = [p[1] for p in diem]
        if len(set(ys)) < 4:
            continue
        v = tuple(diem)
        if v not in gt:
            gt.append(v)

    cauTN = ""
    for diem in gt:
        diem = list(diem)
        hinh = _hinh_gap_khuc(diem)
        ys = [p[1] for p in diem]
        xs = [p[0] for p in diem]
        lon = max(ys)
        x_lon = xs[ys.index(lon)]
        nho = min(ys)
        hoi_lon = random.choice([True, False])
        kq = lon if hoi_lon else nho
        dung = r"$%d$" % kq
        nhieu = [r"$%d$" % x for x in _ba_nhieu6(
            kq, [nho if hoi_lon else lon, x_lon, min(xs), max(xs)],
            buoc=lambda t: kq + t)]
        debai = (r"Given the graph of the function $y = f(x)$ defined on the interval $\left[%d;\ %d\right]$ as shown. What is the %s value of the function on that interval?"
                 % (min(xs), max(xs), "largest" if hoi_lon else "smallest"))
        giai = ("The maximum (minimum) value of a function on an interval is the y-coordinate of the \\textbf{highest} (lowest) point on the graph over that interval.\\\\\nFrom the graph, the highest point has y-coordinate $%d$ and the lowest point has y-coordinate $%d$." % (lon, nho) +
                "\\\\\nHence the %s value equals $%d$. Note that the question asks for the \\textbf{value} of the function (the y-coordinate), not the position $x$ at which the function attains it."
                % ("largest" if hoi_lon else "smallest", kq))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, hinh, 0, dang)
    return cauTN


@sa_bon_ki_tu
def L10_C6_B15_TH091_SA_A_01(socau):
    r"""Giá trị lớn nhất của hàm số trên một đoạn - trả lời ngắn.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        a = random.choice([-3, -2, -1, 1, 2, 3])
        b = random.randint(-6, 6)
        c = random.randint(-8, 8)
        xt = random.randint(-4, 0)
        xp = random.randint(1, 5)
        v = (a, b, c, xt, xp)
        if v not in gt:
            gt.append(v)

    cau = ""
    for a, b, c, xt, xp in gt:
        # giá trị lớn nhất của hàm bậc hai trên đoạn: xét đỉnh (nếu thuộc
        # đoạn) và hai đầu mút
        xi, _yi = _dinh(a, b, c)
        cac_x = [xt, xp] + ([xi] if xt <= xi <= xp else [])
        cac_y = [a * t * t + b * t + c for t in cac_x]
        kq = max(cac_y)
        debai = (r"Given the function $y = %s$. Find the maximum value of the function on the interval $\left[%d;\ %d\right]$."
                 % (_tam_thuc(a, b, c), xt, xp))
        dong = []
        for t, y in zip(cac_x, cac_y):
            dong.append(r"$f\left(%s\right) = %s$" % (_xx6(t), _xx6(y)))
        giai = (r"The vertex of the parabola has x-coordinate $x_I = -\dfrac{b}{2a} = %s$." % _xx6(xi) +
                "\\\\\n" +
                (r"The x-coordinate of the vertex \textbf{lies in} the interval, so we must consider both the vertex and the two endpoints."
                 if xt <= xi <= xp else
                 r"The x-coordinate of the vertex \textbf{does not lie in} the interval, so the function is monotonic on the interval and we only need the two endpoints.") +
                "\\\\\n" + ", ".join(dong) + "." +
                "\\\\\nHence the maximum value equals $%s$." % _xx6(kq))
        nhieu = _ba_nhieu6(_xx6(kq), [_xx6(min(cac_y)), _xx6(xi),
                                      _xx6(kq + 1)],
                           buoc=lambda t: _xx6(kq + 2 * t))
        cau += MC_SA_answer_text(debai, _xx6(kq), nhieu, giai, 0, 0, 2)
    return cau


def L10_C6_B15_VD092_MC_A_01(socau, dang=1):
    r"""Hàm số bậc nhất trên từng khoảng: bài toán cước điện thoại.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        tron = random.choice([20, 25, 30, 40])      # nghìn đồng
        bao = random.choice([100, 150, 200])        # phút trong gói
        them = random.choice([200, 250, 300, 400])  # đồng mỗi phút vượt
        vuot = random.choice([20, 30, 40, 50, 60])
        v = (tron, bao, them, vuot)
        if v not in gt:
            gt.append(v)

    cauTN = ""
    for tron, bao, them, vuot in gt:
        tong_phut = bao + vuot
        kq = tron * 1000 + vuot * them
        dung = "$%s$ VND" % "{:,}".format(kq).replace(",", "\\,")
        ung_vien = [tron * 1000 + tong_phut * them,
                    tron * 1000, vuot * them,
                    tron * 1000 + bao * them]
        nhieu = ["$%s$ VND" % "{:,}".format(x).replace(",", "\\,")
                 for x in _ba_nhieu6(kq, ung_vien,
                                     buoc=lambda t: kq + 1000 * t)]
        debai = ("A phone plan costs $%d$ thousand VND per month and includes $%d$ free minutes; each minute over $%d$ minutes costs an additional $%d$ VND. In the month, An used $%d$ minutes. How much does An have to pay?"
                 % (tron, bao, bao, them, tong_phut))
        giai = ("Let $x$ be the number of minutes used in the month and $y$ the bill (in VND). Then $y$ is a linear function on each interval:\\\\\n$y = %d\\,000$ if $0 \\le x \\le %d$;" % (tron, bao) +
                "\\\\\n$y = %d\\,000 + %d\\left(x - %d\\right)$ if $x > %d$."
                % (tron, them, bao, bao) +
                "\\\\\nSince $%d > %d$, use the second formula:" % (tong_phut, bao) +
                "\\\\\n$y = %d\\,000 + %d\\cdot\\left(%d - %d\\right) = %d\\,000 + %d\\cdot %d = %s$ (VND)."
                % (tron, them, tong_phut, bao, tron, them, vuot,
                   "{:,}".format(kq).replace(",", "\\,")))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C6_B15_VD092_TL_A_01(socau, dong=1):
    r"""Tự luận: bài toán thực tiễn giải bằng hàm số.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        tron = random.choice([25, 30, 40])
        bao = random.choice([100, 150, 200])
        them = random.choice([200, 250, 300])
        vuot = random.choice([30, 40, 50, 60])
        v = (tron, bao, them, vuot)
        if v not in gt:
            gt.append(v)

    cauTN = ""
    for tron, bao, them, vuot in gt:
        tong_phut = bao + vuot
        tien = tron * 1000 + vuot * them

        debai = ("A phone plan costs $%d$ thousand VND per month and includes $%d$ free minutes. Each minute over $%d$ minutes costs an additional $%d$ VND."
                 % (tron, bao, bao, them))

        hoi_a = ("Let $x$ be the number of minutes used in the month and $y$ the bill (in VND). Write the formula of the function $y = f(x)$.")
        giai_a = (r"If $0 \le x \le %d$, only the plan fee is paid: $y = %d\,000$." % (bao, tron) +
                  "\\\\\nIf $x > %d$, besides the plan fee we must pay for the $x - %d$ extra minutes: $y = %d\\,000 + %d\\left(x - %d\\right)$."
                  % (bao, bao, tron, them, bao))

        hoi_b = "Find the amount to pay if $%d$ minutes are used that month." % tong_phut
        giai_b = ("Since $%d > %d$, use the second formula:"
                  % (tong_phut, bao) +
                  "\\\\\n$y = %d\\,000 + %d\\left(%d - %d\\right) = %s$ (VND)."
                  % (tron, them, tong_phut, bao,
                     "{:,}".format(tien).replace(",", "\\,")))

        muc = tron * 1000 + 100 * them
        hoi_c = ("If the bill that month is $%s$ VND, how many minutes were used?"
                 % "{:,}".format(muc).replace(",", "\\,"))
        giai_c = (r"The amount is greater than $%d\,000$ VND, so more than $%d$ minutes were certainly used." % (tron, bao) +
                  "\\\\\nSolve $%d\\,000 + %d\\left(x - %d\\right) = %s$:"
                  % (tron, them, bao,
                     "{:,}".format(muc).replace(",", "\\,")) +
                  "\\\\\n$%d\\left(x - %d\\right) = %s \\Rightarrow x - %d = 100 \\Rightarrow x = %d$ (minutes)."
                  % (them, bao, "{:,}".format(100 * them).replace(",", "\\,"),
                     bao, bao + 100))

        ds_abcd = [(hoi_a, r"y = %d\,000 \text{ or } %d\,000 + %d(x - %d)"
                    % (tron, tron, them, bao), giai_a),
                   (hoi_b, r"%s \text{ VND}"
                    % "{:,}".format(tien).replace(",", "\\,"), giai_b),
                   (hoi_c, r"%d \text{ minutes}" % (bao + 100), giai_c)]
        cauTN += TL_answer_text(debai, ds_abcd, 0, 0, dong)
    return cauTN


# ---------------------------------------------------------------------
# Cước điện thoại - dạng VẬN DỤNG CAO (muc_do_dang VDC ở mapping) và tự luận
# a) VD viết hàm trên một khoảng, b) VDC buộc phải dùng hàm trên từng khoảng.
# CLAUDE THEM 01/10/2026 - theo y co Lan (toi da 3 muc gia; ba kieu hoi: biet
# tien tim so phut, so sanh hai goi, gia bac thang). Co Lan duyet lai.
# ---------------------------------------------------------------------

def _tien6(x):
    """Số tiền (đồng, số nguyên) viết có dấu cách nghìn: 52\\,000."""
    return "{:,}".format(int(x)).replace(",", "\\,")


def _nghin6(x_dong):
    """Đổi đồng sang nghìn đồng, viết gọn (32,5)."""
    return _xx6(x_dong / 1000, 3)


def _bo_goi_tron():
    """Gói trọn T nghìn đồng, miễn phí B phút, vượt c đồng/phút; chọn số phút vượt trước."""
    T = random.choice([25, 30, 40, 50])
    B = random.choice([100, 150, 200])
    c = random.choice([200, 250, 300, 400])
    vuot = random.choice([20, 30, 40, 50, 60, 80])
    return T, B, c, vuot


def _ham_goi_tron(T, B, c, bien="x"):
    """Hàm tiền cước (đồng) của gói trọn, viết trên từng khoảng."""
    return (r"$y = \begin{cases} %s & \text{if } 0 \le %s \le %d \\ %s + %d\left(%s - %d\right) & \text{if } %s > %d \end{cases}$"
            % (_tien6(T * 1000), bien, B, _tien6(T * 1000), c, bien, B, bien, B))


def _bo_hai_goi():
    """Gói A: T nghìn, miễn phí B phút, vượt c đ/phút. Gói B: d đ/phút, không cước tháng.
    Chọn sao cho hai gói bằng tiền tại x > B (giải nhầm ở khoảng đầu ra x0 = 1000T/d > B)."""
    while True:
        T = random.choice([60, 70, 80, 90, 100, 120])
        B = random.choice([30, 40, 50, 60])
        c = random.choice([200, 250, 300, 400, 500])
        d = random.choice([800, 1000, 1200, 1500])
        if d <= c or d * B >= 1000 * T:
            continue
        tu = 1000 * T - c * B
        if tu % (d - c):
            continue
        x = tu // (d - c)
        if B < x <= 400:
            return T, B, c, d, x


def _bo_bac_thang():
    """Cước bậc thang 3 mức (cô Lan: không quá 3 mức): a phút đầu p1 đ/phút,
    từ phút a+1 đến b: p2 đ/phút, từ phút b+1: p3 đ/phút. Chọn số phút x > b trước."""
    while True:
        a = random.choice([50, 100])
        b = a + random.choice([50, 100])
        p1 = random.choice([1000, 1200])
        p2 = random.choice([800, 900])
        p3 = random.choice([500, 600])
        x = b + random.choice([20, 30, 40, 50, 60, 80, 100])
        y = a * p1 + (b - a) * p2 + (x - b) * p3
        if len(_nghin6(y)) <= 4:
            return a, b, p1, p2, p3, x, y


def _de_bac_thang(a, b, p1, p2, p3):
    return ("A carrier charges for calls at three rates: the first $%d$ minutes cost $%s$ VND/minute; from minute $%d$ to minute $%d$ the price is $%s$ VND/minute; from minute $%d$ onward the price is $%s$ VND/minute." % (a, _tien6(p1), a + 1, b, _tien6(p2), b + 1, _tien6(p3)))


def _ham_bac_thang(a, b, p1, p2, p3):
    f_a, f_b = a * p1, a * p1 + (b - a) * p2
    return (r"$y = \begin{cases} %d x & \text{if } 0 \le x \le %d \\ %s + %d\left(x - %d\right) & \text{if } %d < x \le %d \\ %s + %d\left(x - %d\right) & \text{if } x > %d \end{cases}$"
            % (p1, a, _tien6(f_a), p2, a, a, b, _tien6(f_b), p3, b, b))


def _de_hai_goi(T, B, c, d):
    return ("A carrier has two plans. Plan A: $%d$ thousand VND per month, $%d$ free minutes, and each minute over $%d$ minutes costs an additional $%d$ VND. Plan B: no monthly fee, each minute used costs $%s$ VND." % (T, B, B, c, _tien6(d)))


def _so_gon6(tu, mau):
    """tu/mau viết gọn: số nguyên, số thập phân hữu hạn, hoặc phân số tối giản."""
    from fractions import Fraction
    f = Fraction(tu, mau)
    if f.denominator == 1:
        return str(f.numerator)
    q = f.denominator
    while q % 2 == 0:
        q //= 2
    while q % 5 == 0:
        q //= 5
    if q == 1:
        return _xx6(float(f), 6)
    return r"\dfrac{%d}{%d}" % (f.numerator, f.denominator)


def _giai_hai_goi(T, B, c, d, x):
    return ("Let $x$ be the number of minutes used in the month. The cost of plan A (VND):\\\\\n"
            + _ham_goi_tron(T, B, c) + "\\\\\nThe cost of plan B: $y = %d x$." % d + "\\\\\n$\\bullet$ If $0 \\le x \\le %d$: $%d x = %s \\Leftrightarrow x = %s > %d$, rejected.\\\\\n"
            % (B, d, _tien6(T * 1000), _so_gon6(1000 * T, d), B)
            + r"$\bullet$ If $x > %d$: $%d x = %s + %d\left(x - %d\right) \Leftrightarrow %d x = %s \Leftrightarrow x = %d$ (valid)."
            % (B, d, _tien6(T * 1000), c, B, d - c, _tien6(1000 * T - c * B), x))


def _giai_bac_thang_tien(a, b, p1, p2, p3, x, y):
    return ("Let $x$ be the number of minutes used and $y$ the bill (in VND). We have a function defined piecewise:\\\\\n" + _ham_bac_thang(a, b, p1, p2, p3) + "\\\\\nSince $%d > %d$, $y = %s + %d\\cdot\\left(%d - %d\\right) = %s$ (VND), that is, $%s$ thousand VND."
            % (x, b, _tien6(a * p1 + (b - a) * p2), p3, x, b, _tien6(y), _nghin6(y)))


def _giai_bac_thang_phut(a, b, p1, p2, p3, x, y):
    f_a, f_b = a * p1, a * p1 + (b - a) * p2
    return ("Let $x$ be the number of minutes used and $y$ the bill (in VND). We have a function defined piecewise:\\\\\n" + _ham_bac_thang(a, b, p1, p2, p3) + "\\\\\nUsing exactly $%d$ minutes costs $%s$ VND, and using exactly $%d$ minutes costs $%s$ VND. Since $%s > %s$, we have $x > %d$:\\\\\n$%s + %d\\left(x - %d\\right) = %s \\Leftrightarrow x - %d = %d \\Leftrightarrow x = %d$ (minutes)."
            % (a, _tien6(f_a), b, _tien6(f_b), _tien6(y), _tien6(f_b), b,
               _tien6(f_b), p3, b, _tien6(y), b, x - b, x))


def L10_C6_B15_VD092_MC_B_01(socau, dang=1):
    r"""Cước điện thoại (VDC): biết số tiền phải trả, tìm số phút đã gọi - phải xét
    số tiền thuộc khoảng nào của hàm số trên từng khoảng.

    CLAUDE THEM 01/10/2026 - co Lan duyet lai.
    """
    cau = ""
    for _ in range(socau):
        T, B, c, vuot = _bo_goi_tron()
        M = T * 1000 + vuot * c
        x = B + vuot
        dap = "$%d$ minutes" % x
        nhieu = ["$%d$ minutes" % v for v in _ba_nhieu6(x, [vuot, M // c, (M // c) + B, x + 10],
                                                        buoc=lambda t: x + 10 * t)]
        debai = ("A phone plan costs $%d$ thousand VND per month and includes $%d$ free minutes; each minute over $%d$ minutes costs an additional $%d$ VND. That month An paid a total of $%s$ VND in charges. How many minutes did An use that month?"
                 % (T, B, B, c, _tien6(M)))
        giai = ("Let $x$ be the number of minutes used and $y$ the bill (in VND):\\\\\n" + _ham_goi_tron(T, B, c)
                + "\\\\\nSince $%s > %s$, An used more than $%d$ minutes:\\\\\n$%s + %d\\left(x - %d\\right) = %s \\Leftrightarrow x - %d = %d \\Leftrightarrow x = %d$."
                % (_tien6(M), _tien6(T * 1000), B, _tien6(T * 1000), c, B, _tien6(M), B, vuot, x))
        cau += MC_SA_answer_text(debai, dap, nhieu, giai, 0, 0, dang)
    return cau


def L10_C6_B15_VD092_MC_B_02(socau, dang=1):
    r"""Cước điện thoại (VDC): so sánh hai gói cước, tìm số phút để hai gói bằng tiền -
    phải xét từng khoảng của hàm số gói trọn (khoảng đầu cho nghiệm bị loại).

    CLAUDE THEM 01/10/2026 - co Lan duyet lai.
    """
    cau = ""
    for _ in range(socau):
        T, B, c, d, x = _bo_hai_goi()
        dap = "$%d$ minutes" % x
        sai = [round(1000 * T / d), round(1000 * T / (d - c)), round((1000 * T + c * B) / (d - c))]
        nhieu = ["$%d$ minutes" % v for v in _ba_nhieu6(x, sai, buoc=lambda t: x + 10 * t)]
        debai = _de_hai_goi(T, B, c, d) + " In a month, how many minutes must be used for the amounts to pay under the two plans to be equal?"
        cau += MC_SA_answer_text(debai, dap, nhieu, _giai_hai_goi(T, B, c, d, x), 0, 0, dang)
    return cau


def L10_C6_B15_VD092_MC_B_03(socau, dang=1):
    r"""Cước điện thoại (VDC): giá bậc thang 3 mức, tính tiền khi gọi vào mức thứ ba.

    CLAUDE THEM 01/10/2026 - co Lan duyet lai.
    """
    cau = ""
    for _ in range(socau):
        a, b, p1, p2, p3, x, y = _bo_bac_thang()
        dap = "$%s$ thousand VND" % _nghin6(y)
        sai = [x * p3, x * p1, a * p1 + (x - a) * p2]
        nhieu = ["$%s$ thousand VND" % _nghin6(v)
                 for v in _ba_nhieu6(y, sai, buoc=lambda t: y + 5000 * t)]
        debai = _de_bac_thang(a, b, p1, p2, p3) + " That month An used $%d$ minutes. The bill An has to pay is" % x
        cau += MC_SA_answer_text(debai, dap, nhieu, _giai_bac_thang_tien(a, b, p1, p2, p3, x, y), 0, 0, dang)
    return cau


def L10_C6_B15_VD092_SA_B_01(socau, dang=2):
    r"""Trả lời ngắn - cước điện thoại (VDC): biết số tiền phải trả, tìm số phút đã gọi.

    CLAUDE THEM 01/10/2026 - co Lan duyet lai.
    """
    cau = ""
    for _ in range(socau):
        T, B, c, vuot = _bo_goi_tron()
        M = T * 1000 + vuot * c
        x = B + vuot
        debai = ("A phone plan costs $%d$ thousand VND per month and includes $%d$ free minutes; each minute over $%d$ minutes costs an additional $%d$ VND. That month An paid a total of $%s$ VND in charges. Find the number of minutes An used that month."
                 % (T, B, B, c, _tien6(M)))
        giai = ("Let $x$ be the number of minutes used and $y$ the bill (in VND):\\\\\n" + _ham_goi_tron(T, B, c)
                + "\\\\\nSince $%s > %s$, An used more than $%d$ minutes:\\\\\n$%s + %d\\left(x - %d\\right) = %s \\Leftrightarrow x = %d$."
                % (_tien6(M), _tien6(T * 1000), B, _tien6(T * 1000), c, B, _tien6(M), x))
        cau += MC_SA_answer_const(debai, str(x), [str(x + k) for k in (10, -10, 20)], giai, 0, 0, dang)
    return cau


def L10_C6_B15_VD092_SA_B_02(socau, dang=2):
    r"""Trả lời ngắn - cước điện thoại (VDC): số phút để hai gói cước bằng tiền.

    CLAUDE THEM 01/10/2026 - co Lan duyet lai.
    """
    cau = ""
    for _ in range(socau):
        T, B, c, d, x = _bo_hai_goi()
        debai = _de_hai_goi(T, B, c, d) + " Find the number of minutes used in a month for the amounts to pay under the two plans to be equal."
        cau += MC_SA_answer_const(debai, str(x), [str(x + k) for k in (10, -10, 20)],
                                  _giai_hai_goi(T, B, c, d, x), 0, 0, dang)
    return cau


def L10_C6_B15_VD092_SA_B_03(socau, dang=2):
    r"""Trả lời ngắn - cước điện thoại (VDC): giá bậc thang 3 mức, tính tiền (nghìn đồng).

    CLAUDE THEM 01/10/2026 - co Lan duyet lai.
    """
    cau = ""
    for _ in range(socau):
        a, b, p1, p2, p3, x, y = _bo_bac_thang()
        dap = _nghin6(y)
        debai = (_de_bac_thang(a, b, p1, p2, p3) + " That month An used $%d$ minutes. Find the bill An has to pay (in thousand VND)." % x)
        cau += MC_SA_answer_const(debai, dap, [_nghin6(y + k) for k in (5000, -5000, 10000)],
                                  _giai_bac_thang_tien(a, b, p1, p2, p3, x, y), 0, 0, dang)
    return cau


def L10_C6_B15_VD092_TL_B_01(socau, dong=1):
    r"""Tự luận - hai gói cước điện thoại.
    a) (VD) Viết công thức tiền gói A theo số phút $x$ khi $x > B$ (hàm trên một khoảng).
    b) (VDC) Tìm số phút để hai gói bằng tiền (buộc xét hàm trên từng khoảng).

    CLAUDE THEM 01/10/2026 - theo y co Lan. Co Lan duyet lai.
    """
    cau = ""
    for _ in range(socau):
        T, B, c, d, x = _bo_hai_goi()
        hoi_a = ("Let $x$ be the number of minutes used in the month. For $x > %d$, write the formula for the amount $y$ (VND) to pay under plan A." % B)
        giai_a = (r"When $x > %d$, besides the plan fee of $%s$ VND we must pay for the $x - %d$ extra minutes, so $y = %s + %d\left(x - %d\right) = %d x + %s$."
                  % (B, _tien6(T * 1000), B, _tien6(T * 1000), c, B, c, _tien6(T * 1000 - c * B)))
        hoi_b = "In a month, how many minutes must be used for the amounts to pay under the two plans to be equal?"
        ds = [(hoi_a, r"y = %d x + %s" % (c, _tien6(T * 1000 - c * B)), giai_a),
              (hoi_b, r"x = %d" % x, _giai_hai_goi(T, B, c, d, x))]
        cau += TL_answer_text(_de_hai_goi(T, B, c, d), ds, 0, 0, dong)
    return cau


def L10_C6_B15_VD092_TL_B_02(socau, dong=1):
    r"""Tự luận - cước bậc thang 3 mức.
    a) (VD) Viết công thức tiền cước khi số phút thuộc mức thứ hai (hàm trên một khoảng).
    b) (VDC) Biết số tiền đã trả, tìm số phút (buộc xét hàm trên từng khoảng).

    CLAUDE THEM 01/10/2026 - theo y co Lan. Co Lan duyet lai.
    """
    cau = ""
    for _ in range(socau):
        a, b, p1, p2, p3, x, y = _bo_bac_thang()
        hoi_a = (r"Let $x$ be the number of minutes used in the month. For $%d < x \le %d$, write the formula for the bill $y$ (VND)." % (a, b))
        giai_a = (r"When $%d < x \le %d$: the first $%d$ minutes cost $%d\cdot %s = %s$ VND, the remaining $x - %d$ minutes cost $%s$ VND/minute, so $y = %s + %d\left(x - %d\right) = %d x + %s$."
                  % (a, b, a, a, _tien6(p1), _tien6(a * p1), a, _tien6(p2), _tien6(a * p1), p2, a,
                     p2, _tien6(a * (p1 - p2))))
        hoi_b = "That month An paid $%s$ VND in charges. Find the number of minutes An used." % _tien6(y)
        ds = [(hoi_a, r"y = %d x + %s" % (p2, _tien6(a * (p1 - p2))), giai_a),
              (hoi_b, r"x = %d" % x, _giai_bac_thang_phut(a, b, p1, p2, p3, x, y))]
        cau += TL_answer_text(_de_bac_thang(a, b, p1, p2, p3), ds, 0, 0, dong)
    return cau


# =====================================================================
# BÀI 16. HÀM SỐ BẬC HAI
# =====================================================================

def _bo_bac_hai_dep(lan_thu=300):
    """Bộ (a, b, c) cho đỉnh có toạ độ đẹp và hai nghiệm nguyên."""
    for _ in range(lan_thu):
        a = random.choice([-2, -1, 1, 2])
        x1 = random.randint(-5, 3)
        x2 = x1 + random.choice([2, 4, 6])   # tổng chẵn -> đỉnh nguyên
        b = -a * (x1 + x2)
        c = a * x1 * x2
        if abs(b) > 12 or abs(c) > 30:
            continue
        return a, b, c, x1, x2
    return None


def L10_C6_B16_NB096_MC_A_01(socau, dang=1):
    r"""Toạ độ đỉnh và trục đối xứng của parabol.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        v = _bo_bac_hai_dep()
        if v is None or v in gt:
            continue
        gt.append(v)

    cauTN = ""
    for a, b, c, _x1, _x2 in gt:
        xi, yi = _dinh(a, b, c)
        dung = (r"$I\left(%s;\ %s\right)$, axis of symmetry $x = %s$"
                % (_xx6(xi), _xx6(yi), _xx6(xi)))
        nhieu = [r"$I\left(%s;\ %s\right)$, axis of symmetry $x = %s$"
                 % (_xx6(-xi), _xx6(yi), _xx6(-xi)),
                 r"$I\left(%s;\ %s\right)$, axis of symmetry $x = %s$"
                 % (_xx6(yi), _xx6(xi), _xx6(yi)),
                 r"$I\left(%s;\ %s\right)$, axis of symmetry $y = %s$"
                 % (_xx6(xi), _xx6(yi), _xx6(yi)),
                 r"$I\left(%s;\ %s\right)$, axis of symmetry $x = %s$"
                 % (_xx6(xi), _xx6(-yi), _xx6(xi))]
        debai = ("Given the function $y = %s$. The coordinates of the vertex $I$ and the axis of symmetry of the parabola are" % _tam_thuc(a, b, c))
        giai = ("The parabola $y = ax^2 + bx + c$ has vertex $I\\left(-\\dfrac{b}{2a};\\ -\\dfrac{\\Delta}{4a}\\right)$ and its axis of symmetry is the line $x = -\\dfrac{b}{2a}$.\\\\\n$x_I = -\\dfrac{%d}{2\\cdot %d} = %s$."
                % (b, a, _xx6(xi)) +
                "\\\\\n"
                r"$y_I = f\left(%s\right) = %s$." % (_xx6(xi), _xx6(yi)) +
                "\\\\\nHence $I\\left(%s;\\ %s\\right)$ and the axis of symmetry is $x = %s$ - a \\textbf{vertical} line."
                % (_xx6(xi), _xx6(yi), _xx6(xi)))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C6_B16_NB096_SA_A_01(socau):
    r"""Hoành độ đỉnh của parabol - trả lời ngắn.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        v = _bo_bac_hai_dep()
        if v is None or v in gt:
            continue
        gt.append(v)

    cau = ""
    for a, b, c, _x1, _x2 in gt:
        xi, yi = _dinh(a, b, c)
        debai = ("Given the function $y = %s$. Find the x-coordinate of the vertex of the parabola."
                 % _tam_thuc(a, b, c))
        giai = (r"$x_I = -\dfrac{b}{2a} = -\dfrac{%d}{2\cdot %d} = %s$."
                % (b, a, _xx6(xi)))
        nhieu = _ba_nhieu6(_xx6(xi), [_xx6(-xi), _xx6(yi), _xx6(xi + 1)],
                           buoc=lambda t: _xx6(xi + t))
        cau += MC_SA_answer_text(debai, _xx6(xi), nhieu, giai, 0, 0, 2)
    return cau


def L10_C6_B16_TH093_MC_A_01(socau, dang=1):
    r"""Lập bảng giá trị của hàm số bậc hai.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        v = _bo_bac_hai_dep()
        if v is None or v in gt:
            continue
        gt.append(v)

    cauTN = ""
    for a, b, c, _x1, _x2 in gt:
        xi, _yi = _dinh(a, b, c)
        cac_x = [int(xi) - 2, int(xi) - 1, int(xi), int(xi) + 1, int(xi) + 2]
        cac_y = [a * t * t + b * t + c for t in cac_x]

        def _bang(ys):
            cot = "|" + "c|" * (len(cac_x) + 1)
            d1 = " & ".join("$%d$" % v for v in cac_x)
            d2 = " & ".join("$%s$" % _xx6(v) for v in ys)
            return (r"\begin{tabular}{%s}\hline $x$ & %s \\\hline "
                    r"$y$ & %s \\\hline\end{tabular}" % (cot, d1, d2))

        dung = _bang(cac_y)
        nhieu = [_bang([-v for v in cac_y]),
                 _bang([a * t + b for t in cac_x]),
                 _bang([v + 1 for v in cac_y])]
        debai = (r"Given the function $y = %s$. Which of the following tables of values is \textbf{correct}?" % _tam_thuc(a, b, c))
        dong = ["$f\\left(%d\\right) = %s$" % (t, _xx6(y))
                for t, y in zip(cac_x, cac_y)]
        giai = ("Substitute each value of $x$ in turn into the formula $y = %s$:" % _tam_thuc(a, b, c) +
                "\\\\\n" + "; ".join(dong) + ".")
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C6_B16_TH094_MC_A_01(socau, dang=1):
    r"""Lập bảng biến thiên của hàm số bậc hai - CÓ HÌNH VẼ.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        v = _bo_bac_hai_dep()
        if v is None or v in gt:
            continue
        gt.append(v)

    cauTN = ""
    for a, b, c, _x1, _x2 in gt:
        xi, yi = _dinh(a, b, c)
        if a > 0:
            dung = (r"The function is decreasing on $\left(-\infty;\ %s\right)$ and increasing on $\left(%s;\ +\infty\right)$"
                    % (_xx6(xi), _xx6(xi)))
            nhieu = [r"The function is increasing on $\left(-\infty;\ %s\right)$ and decreasing on $\left(%s;\ +\infty\right)$"
                     % (_xx6(xi), _xx6(xi)),
                     r"The function is increasing on all of $\mathbb{R}$",
                     r"The function is decreasing on all of $\mathbb{R}$",
                     r"The function is increasing on $\left(-\infty;\ %s\right)$ and decreasing on $\left(%s;\ +\infty\right)$"
                     % (_xx6(yi), _xx6(yi))]
            ly_do = ("Since $a = %d > 0$, the parabola opens upward: the function is decreasing before the vertex and increasing after it." % a)
        else:
            dung = (r"The function is increasing on $\left(-\infty;\ %s\right)$ and decreasing on $\left(%s;\ +\infty\right)$"
                    % (_xx6(xi), _xx6(xi)))
            nhieu = [r"The function is decreasing on $\left(-\infty;\ %s\right)$ and increasing on $\left(%s;\ +\infty\right)$"
                     % (_xx6(xi), _xx6(xi)),
                     r"The function is increasing on all of $\mathbb{R}$",
                     r"The function is decreasing on all of $\mathbb{R}$",
                     r"The function is decreasing on $\left(-\infty;\ %s\right)$ and increasing on $\left(%s;\ +\infty\right)$"
                     % (_xx6(yi), _xx6(yi))]
            ly_do = ("Since $a = %d < 0$, the parabola opens downward: the function is increasing before the vertex and decreasing after it."
                     % a)

        hinh = _hinh_bang_bien_thien(a, b, c)
        debai = (r"Given the function $y = %s$ with the variation table shown. Which of the following statements is \textbf{true}?" % _tam_thuc(a, b, c))
        giai = (r"The x-coordinate of the vertex is $x_I = -\dfrac{b}{2a} = %s$." % _xx6(xi) +
                "\\\\\n" + ly_do +
                "\\\\\nThe variation table shows that the function attains its %s value of $%s$ at $x = %s$."
                % ("smallest" if a > 0 else "largest", _xx6(yi), _xx6(xi)))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, hinh, 0, dang)
    return cauTN


def L10_C6_B16_TH095_MC_A_01(socau, dang=1):
    r"""Chọn ĐỒ THỊ đúng của hàm số bậc hai cho trước - CÓ HÌNH VẼ.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        v = _bo_bac_hai_dep()
        if v is None or v in gt:
            continue
        gt.append(v)

    cauTN = ""
    for a, b, c, x1, x2 in gt:
        xi, yi = _dinh(a, b, c)
        hinh = _hinh_parabola(a, b, c)
        dung = r"$y = %s$" % _tam_thuc(a, b, c)
        nhieu = [r"$y = %s$" % _tam_thuc(-a, b, c),
                 r"$y = %s$" % _tam_thuc(a, -b, c),
                 r"$y = %s$" % _tam_thuc(-a, -b, -c),
                 r"$y = %s$" % _tam_thuc(a, b, -c)]
        debai = ("The parabola in the figure is the graph of which of the following functions?")
        giai = ("From the figure: the parabola opens %s, so $a %s 0$; the parabola meets the x-axis at two points with x-coordinates $%s$ and $%s$."
                % ("upward" if a > 0 else "downward",
                   ">" if a > 0 else "<", _xx6(x1), _xx6(x2)) +
                "\\\\\nThe vertex has x-coordinate $x_I = \\dfrac{%s + %s}{2} = %s$ - indeed the midpoint of the two roots."
                % (_xx6(x1), _xx6(x2), _xx6(xi)) +
                "\\\\\nCheck the function $y = %s$: $-\\dfrac{b}{2a} = %s$ and $f\\left(%s\\right) = %s$, which matches the graph."
                % (_tam_thuc(a, b, c), _xx6(xi), _xx6(x1), _xx6(0)) +
                "\\\\\nHence the graph is that of the function $y = %s$." % _tam_thuc(a, b, c))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, hinh, 0, dang)
    return cauTN


def L10_C6_B16_TH097_MC_A_01(socau, dang=1):
    r"""Đọc tính chất của hàm số bậc hai từ ĐỒ THỊ - CÓ HÌNH VẼ.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        v = _bo_bac_hai_dep()
        if v is None or v in gt:
            continue
        gt.append(v)

    cauTN = ""
    for a, b, c, x1, x2 in gt:
        xi, yi = _dinh(a, b, c)
        hinh = _hinh_parabola(a, b, c)
        cuc = "smallest" if a > 0 else "largest"
        dung = ("The function attains its %s value of $%s$ at $x = %s$"
                % (cuc, _xx6(yi), _xx6(xi)))
        nhieu = ["The function attains its %s value of $%s$ at $x = %s$"
                 % ("largest" if a > 0 else "smallest", _xx6(yi), _xx6(xi)),
                 "The function attains its %s value of $%s$ at $x = %s$"
                 % (cuc, _xx6(xi), _xx6(yi)),
                 "The function has no %s value" % cuc,
                 "The function attains its %s value of $%s$ at $x = %s$"
                 % (cuc, _xx6(yi), _xx6(x1))]
        debai = (r"Given the graph of the function $y = %s$ as shown. Which of the following statements is \textbf{true}?" % _tam_thuc(a, b, c))
        giai = (r"The coefficient $a = %d %s 0$, so the parabola opens %s, hence the function attains its %s value at the \textbf{vertex}."
                % (a, ">" if a > 0 else "<",
                   "upward" if a > 0 else "downward", cuc) +
                "\\\\\nThe vertex is $I\\left(%s;\\ %s\\right)$, where $%s$ is the \\textbf{position} $x$ and $%s$ is the \\textbf{value} of the function." % (_xx6(xi), _xx6(yi), _xx6(xi), _xx6(yi)) +
                "\\\\\nHence the function attains its %s value of $%s$ at $x = %s$."
                % (cuc, _xx6(yi), _xx6(xi)))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, hinh, 0, dang)
    return cauTN


def L10_C6_B16_VD098_MC_A_01(socau, dang=1):
    r"""Bài toán cổng, cầu dạng parabol.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.

    Đặt gốc toạ độ tại chân cổng bên trái để parabol có dạng
    $y = ax(x - L)$ - cách làm trọn trong chương trình lớp 10.
    """
    gt = []
    while len(gt) < socau:
        L = random.choice([8, 10, 12, 16, 20])
        h = random.choice([4, 5, 6, 8, 9])
        x0 = random.choice([2, 3, 4])
        if x0 >= L / 2:
            continue
        # chiều cao tại x0 phải ra số đẹp
        y0 = 4.0 * h * x0 * (L - x0) / (L * L)
        if not (abs(y0 * 100 - round(y0 * 100)) < 1e-9):
            continue
        v = (L, h, x0)
        if v not in gt:
            gt.append(v)

    cauTN = ""
    for L, h, x0 in gt:
        y0 = 4.0 * h * x0 * (L - x0) / (L * L)
        dung = r"$%s$ m" % _xx6(y0)
        nhieu = [r"$%s$ m" % x for x in _ba_nhieu6(
            _xx6(y0), [_xx6(h), _xx6(h - y0), _xx6(y0 * 2), _xx6(x0)],
            buoc=lambda t: _xx6(y0 + t / 2.0))]
        debai = ("A gate is shaped like a parabola; its base is $%d$ m wide and its top is $%d$ m above the ground. Find the height of the gate at the point $%d$ m from the left foot of the gate."
                 % (L, h, x0))
        giai = ("Choose the coordinate system $Oxy$ with origin $O$ at the left foot of the gate and the $Ox$ axis along the ground.\\\\\nThe gate passes through $O\\left(0;\\ 0\\right)$ and $A\\left(%d;\\ 0\\right)$, so it has the form $y = ax\\left(x - %d\\right)$." % (L, L) +
                "\\\\\nThe vertex is in the middle, at $x = %s$, and is $%d$ m high:"
                % (_xx6(L / 2.0), h) +
                "\\\\\n"
                r"$a\cdot %s\cdot\left(%s - %d\right) = %d \Rightarrow "
                r"a = %s$."
                % (_xx6(L / 2.0), _xx6(L / 2.0), L, h,
                   _xx6(-4.0 * h / (L * L), 4)) +
                "\\\\\nAt $x = %d$: $y = %s\\cdot %d\\cdot\\left(%d - %d\\right) = %s$ (m)."
                % (x0, _xx6(-4.0 * h / (L * L), 4), x0, x0, L, _xx6(y0)))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C6_B16_VD098_TL_A_01(socau, dong=1):
    r"""Tự luận: bài toán thực tiễn về hàm số bậc hai.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        L = random.choice([8, 10, 12, 16, 20])
        h = random.choice([4, 5, 6, 8])
        x0 = random.choice([2, 4])
        if x0 >= L / 2:
            continue
        y0 = 4.0 * h * x0 * (L - x0) / (L * L)
        if abs(y0 * 100 - round(y0 * 100)) > 1e-9:
            continue
        v = (L, h, x0)
        if v not in gt:
            gt.append(v)

    cauTN = ""
    for L, h, x0 in gt:
        a = -4.0 * h / (L * L)
        y0 = a * x0 * (x0 - L)

        debai = ("A school gate is shaped like a parabola; its base is $%d$ m wide and its top is $%d$ m above the ground. Choose the coordinate system $Oxy$ with origin $O$ at the left foot of the gate and the $Ox$ axis along the ground." % (L, h))

        hoi_a = "Write the formula of the function representing the shape of the gate."
        giai_a = (r"The gate meets the x-axis at $x = 0$ and $x = %d$, so it has the form $y = ax\left(x - %d\right)$." % (L, L) +
                  "\\\\\nThe vertex is in the middle, at $x = %s$, and is $%d$ m high, so"
                  % (_xx6(L / 2.0), h) +
                  "\\\\\n"
                  r"$a\cdot %s\cdot\left(%s - %d\right) = %d "
                  r"\Rightarrow a = %s$."
                  % (_xx6(L / 2.0), _xx6(L / 2.0), L, h, _xx6(a, 4)) +
                  "\\\\\nHence $y = %s\\,x\\left(x - %d\\right)$." % (_xx6(a, 4), L))

        hoi_b = ("Find the height of the gate at the point $%d$ m from the left foot of the gate." % x0)
        giai_b = (r"Thay $x = %d$: $y = %s\cdot %d\cdot\left(%d - %d\right) "
                  r"= %s$ (m)." % (x0, _xx6(a, 4), x0, x0, L, _xx6(y0)))

        cao_xe = 3
        # nửa bề rộng nơi cổng còn cao hơn cao_xe
        delta = math.sqrt(max(h * h - h * cao_xe * 1.0, 0))
        hoi_c = ("Can a truck $%d$ m tall pass through the gate? Explain." % cao_xe)
        giai_c = ("The top of the gate is $%d$ m $> %d$ m high, so the truck clears the middle of the gate."
                  % (h, cao_xe) +
                  "\\\\\nSolve $y = %d$ to find the two edges of the part of the gate higher than $%d$ m:" % (cao_xe, cao_xe) +
                  "\\\\\n"
                  r"$%s\,x\left(x - %d\right) = %d$." % (_xx6(a, 4), L,
                                                         cao_xe) +
                  "\\\\\nSolving this quadratic equation gives two roots; the interval between them is exactly the width through which a truck $%d$ m tall can pass. If that width is larger than the width of the truck, the truck can get through." % cao_xe +
                  "\\\\\nSince the top of the gate is $%d$ m high, for a truck $%d$ m tall the answer is \\textbf{yes}, as long as the truck goes through the middle of the gate."
                  % (h, cao_xe))

        ds_abcd = [(hoi_a, r"y = %s\,x(x - %d)" % (_xx6(a, 4), L), giai_a),
                   (hoi_b, r"%s\ \text{m}" % _xx6(y0), giai_b),
                   (hoi_c, r"\text{Yes}", giai_c)]
        cauTN += TL_answer_text(debai, ds_abcd, 0, 0, dong)
    return cauTN


# =====================================================================
# BÀI 17. DẤU CỦA TAM THỨC BẬC HAI
# =====================================================================

def L10_C6_B17_NB099_MC_A_01(socau, dang=1):
    r"""Nhận ra tam thức bậc hai.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        a = random.choice([-3, -2, -1, 1, 2, 3])
        b = random.randint(-6, 6)
        c = random.randint(-9, 9)
        v = (a, b, c)
        if v not in gt:
            gt.append(v)

    cauTN = ""
    for a, b, c in gt:
        dung = r"$f(x) = %s$" % _tam_thuc(a, b, c)
        nhieu = [r"$f(x) = %dx %s %d$" % (a, "+" if c >= 0 else "-", abs(c)),
                 r"$f(x) = %dx^3 %s %d$" % (a, "+" if c >= 0 else "-",
                                            abs(c)),
                 r"$f(x) = \dfrac{%d}{x} %s %d$"
                 % (a, "+" if c >= 0 else "-", abs(c)),
                 r"$f(x) = %s$" % (("%d" % c) if c else "5")]
        debai = (r"Which of the following expressions is a \textbf{quadratic trinomial}?")
        giai = ("A quadratic trinomial (in one variable) is an expression of the form $f(x) = ax^2 + bx + c$ with $a \\ne 0$.\\\\\nOnly $f(x) = %s$ has exactly that form, with $a = %d \\ne 0$."
                % (_tam_thuc(a, b, c), a) +
                "\\\\\nThe other expressions - one linear, one cubic, one with the variable in the denominator, one constant - are not quadratic trinomials.")
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C6_B17_TH100_MC_A_01(socau, dang=1):
    r"""Xét dấu của tam thức bậc hai - CÓ HÌNH VẼ (bảng xét dấu).

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        v = _bo_bac_hai_dep()
        if v is None or v in gt:
            continue
        gt.append(v)

    cauTN = ""
    for a, b, c, x1, x2 in gt:
        ngoai = "+" if a > 0 else "-"
        trong = "-" if a > 0 else "+"
        hinh = _hinh_bang_xet_dau(
            "f(x)", [r"-\infty", _xx6(x1), _xx6(x2), r"+\infty"],
            [ngoai, trong, ngoai])
        dung = (r"$f(x) %s 0$ when $x \in \left(%s;\ %s\right)$ and $f(x) %s 0$ when $x$ is outside the interval $\left[%s;\ %s\right]$"
                % (trong, _xx6(x1), _xx6(x2), ngoai, _xx6(x1), _xx6(x2)))
        nhieu = [r"$f(x) %s 0$ when $x \in \left(%s;\ %s\right)$ and $f(x) %s 0$ when $x$ is outside the interval $\left[%s;\ %s\right]$"
                 % (ngoai, _xx6(x1), _xx6(x2), trong, _xx6(x1), _xx6(x2)),
                 r"$f(x) %s 0$ for all $x \in \mathbb{R}$" % ngoai,
                 r"$f(x) %s 0$ for all $x \in \mathbb{R}$" % trong,
                 r"$f(x) %s 0$ khi $x \in \left(%s;\ %s\right)$"
                 % (trong, _xx6(x2), _xx6(x1))]
        debai = (r"Given the quadratic trinomial $f(x) = %s$ with the sign table shown. Which of the following statements is \textbf{true}?"
                 % _tam_thuc(a, b, c))
        giai = ("Solving $f(x) = 0$ gives two distinct roots $x_1 = %s$ and $x_2 = %s$." % (_xx6(x1), _xx6(x2)) +
                "\\\\\nSign rule for a quadratic trinomial with two distinct roots: $f(x)$ has the same sign as the coefficient $a$ \\textbf{outside} the interval between the roots, and the opposite sign to $a$ \\textbf{inside} the interval between the roots.\\\\\nHere $a = %d %s 0$, so $f(x) %s 0$ when $x \\in \\left(%s;\\ %s\\right)$ and $f(x) %s 0$ when $x < %s$ or $x > %s$."
                % (a, ">" if a > 0 else "<", trong, _xx6(x1), _xx6(x2),
                   ngoai, _xx6(x1), _xx6(x2)))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, hinh, 0, dang)
    return cauTN


def L10_C6_B17_TH101_MC_A_01(socau, dang=1):
    r"""Giải bất phương trình bậc hai một ẩn.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        v = _bo_bac_hai_dep()
        if v is None:
            continue
        dau = random.choice(["<", r"\le", ">", r"\ge"])
        w = v + (dau,)
        if w not in gt:
            gt.append(w)

    cauTN = ""
    for a, b, c, x1, x2, dau in gt:
        mo = dau in ("<", ">")
        # f(x) trái dấu a trong khoảng, cùng dấu a ngoài khoảng
        trong_khoang = (dau in ("<", r"\le")) == (a > 0)
        if trong_khoang:
            if mo:
                S = r"S = \left(%s;\ %s\right)" % (_xx6(x1), _xx6(x2))
            else:
                S = r"S = \left[%s;\ %s\right]" % (_xx6(x1), _xx6(x2))
        else:
            if mo:
                S = (r"S = \left(-\infty;\ %s\right) \cup "
                     r"\left(%s;\ +\infty\right)" % (_xx6(x1), _xx6(x2)))
            else:
                S = (r"S = \left(-\infty;\ %s\right] \cup "
                     r"\left[%s;\ +\infty\right)" % (_xx6(x1), _xx6(x2)))
        dung = "$%s$" % S
        nhieu = [r"$S = \left(%s;\ %s\right)$" % (_xx6(x1), _xx6(x2)),
                 r"$S = \left[%s;\ %s\right]$" % (_xx6(x1), _xx6(x2)),
                 r"$S = \left(-\infty;\ %s\right) \cup "
                 r"\left(%s;\ +\infty\right)$" % (_xx6(x1), _xx6(x2)),
                 r"$S = \left(-\infty;\ %s\right] \cup "
                 r"\left[%s;\ +\infty\right)$" % (_xx6(x1), _xx6(x2)),
                 r"$S = \mathbb{R}$", r"$S = \varnothing$"]
        nhieu = [t for t in nhieu if t != dung]
        debai = ("Find the solution set $S$ of the inequality $%s %s 0$." % (_tam_thuc(a, b, c), dau))
        giai = ("The trinomial $f(x) = %s$ has two roots $x_1 = %s$, $x_2 = %s$ and $a = %d %s 0$."
                % (_tam_thuc(a, b, c), _xx6(x1), _xx6(x2), a,
                   ">" if a > 0 else "<") +
                "\\\\\nThe sign of $f(x)$ is %s the sign of $a$ between the two roots, and %s the sign of $a$ outside the two roots." % ("opposite to", "the same as") +
                "\\\\\n" +
                (r"The inequality requires $f(x) %s 0$, so we take the part \textbf{between} the two roots." % dau
                 if trong_khoang else
                 r"The inequality requires $f(x) %s 0$, so we take the part \textbf{outside} the two roots." % dau) +
                "\\\\\n" +
                (r"The sign %s is \textbf{strict}, so the two roots are NOT in the solution set." % dau if mo else
                 "The sign %s allows equality, so the two roots ARE in the solution set." % dau) +
                "\\\\\nHence $%s$." % S)
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C6_B17_TH101_SA_A_01(socau):
    r"""Số nghiệm nguyên của bất phương trình bậc hai - trả lời ngắn.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.

    Chỉ lấy trường hợp tập nghiệm là ĐOẠN/KHOẢNG hữu hạn, để số nghiệm
    nguyên là hữu hạn.
    """
    gt = []
    while len(gt) < socau:
        v = _bo_bac_hai_dep()
        if v is None:
            continue
        a, b, c, x1, x2 = v
        if a < 0:
            continue                    # để "$\le 0$" cho ra đoạn
        dau = random.choice(["<", r"\le"])
        w = (a, b, c, x1, x2, dau)
        if w not in gt:
            gt.append(w)

    cau = ""
    for a, b, c, x1, x2, dau in gt:
        if dau == "<":
            cac = [t for t in range(int(math.ceil(x1)), int(x2) + 1)
                   if x1 < t < x2]
            S = r"\left(%s;\ %s\right)" % (_xx6(x1), _xx6(x2))
        else:
            cac = [t for t in range(int(math.ceil(x1)), int(x2) + 1)
                   if x1 <= t <= x2]
            S = r"\left[%s;\ %s\right]" % (_xx6(x1), _xx6(x2))
        kq = len(cac)
        debai = (r"How many \textbf{integer} solutions does the inequality $%s %s 0$ have?" % (_tam_thuc(a, b, c), dau))
        giai = ("The trinomial has two roots $x_1 = %s$, $x_2 = %s$ and $a = %d > 0$." % (_xx6(x1), _xx6(x2), a) +
                "\\\\\nSince $a > 0$, $f(x) %s 0$ \\textbf{between} the two roots: $S = %s$." % (dau, S) +
                "\\\\\nThe integers in $S$ are: %s."
                % (", ".join("$%d$" % t for t in cac) if cac else "none") +
                "\\\\\nHence there are $%d$ integer solutions." % kq)
        nhieu = _ba_nhieu6(kq, [kq + 2, kq - 1 if kq > 1 else kq + 1,
                                int(x2 - x1)],
                           buoc=lambda t: kq + 3 * t)
        cau += MC_SA_answer_const(debai, kq, nhieu, giai, 0, 0, 2)
    return cau


def L10_C6_B17_TH102_MC_A_01(socau, dang=1):
    r"""Đọc tập nghiệm của bất phương trình bậc hai từ ĐỒ THỊ - CÓ HÌNH VẼ.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        v = _bo_bac_hai_dep()
        if v is None:
            continue
        w = v + (random.choice([">", "<"]),)
        if w not in gt:
            gt.append(w)

    cauTN = ""
    for a, b, c, x1, x2, dau in gt:
        hinh = _hinh_parabola(a, b, c)
        tren = (dau == ">")
        # f(x) > 0 <=> đồ thị nằm TRÊN trục hoành
        trong_khoang = (a < 0) == tren
        if trong_khoang:
            S = r"\left(%s;\ %s\right)" % (_xx6(x1), _xx6(x2))
        else:
            S = (r"\left(-\infty;\ %s\right) \cup \left(%s;\ +\infty\right)"
                 % (_xx6(x1), _xx6(x2)))
        dung = "$S = %s$" % S
        nhieu = [r"$S = \left(%s;\ %s\right)$" % (_xx6(x1), _xx6(x2)),
                 r"$S = \left(-\infty;\ %s\right) \cup "
                 r"\left(%s;\ +\infty\right)$" % (_xx6(x1), _xx6(x2)),
                 r"$S = \left[%s;\ %s\right]$" % (_xx6(x1), _xx6(x2)),
                 r"$S = \mathbb{R}$"]
        nhieu = [t for t in nhieu if t != dung]
        debai = ("Given the graph of the function $y = f(x) = %s$ as shown. Find the solution set of the inequality $f(x) %s 0$."
                 % (_tam_thuc(a, b, c), dau))
        giai = (r"$f(x) %s 0$ means the graph lies \textbf{%s} the x-axis." % (dau, "above" if tren else "below") +
                "\\\\\nThe graph meets the x-axis at $x = %s$ and $x = %s$."
                % (_xx6(x1), _xx6(x2)) +
                "\\\\\n" +
                (r"From the figure, the part of the graph %s the x-axis corresponds to $x$ \textbf{between} the two roots."
                 % ("above" if tren else "below") if trong_khoang else
                 r"From the figure, the part of the graph %s the x-axis corresponds to $x$ \textbf{outside} the two roots."
                 % ("above" if tren else "below")) +
                "\\\\\nThe inequality is strict, so the two roots are not included. Hence $S = %s$." % S)
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, hinh, 0, dang)
    return cauTN


def L10_C6_B17_VD103_MC_A_01(socau, dang=1):
    r"""Bài toán thực tiễn dẫn đến bất phương trình bậc hai.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.

    Vật ném lên: $h(t) = -5t^2 + v_0 t$. Hỏi khoảng thời gian vật cao
    hơn một mức cho trước - đúng dạng bất phương trình bậc hai.
    """
    gt = []
    while len(gt) < socau:
        v0 = random.choice([20, 25, 30, 40])
        # chọn mức h sao cho hai nghiệm đẹp
        t1 = random.choice([1, 2])
        t2 = v0 / 5.0 - t1
        if t2 <= t1 or abs(t2 - round(t2)) > 1e-9:
            continue
        h = -5.0 * t1 * t1 + v0 * t1
        if abs(h - round(h)) > 1e-9:
            continue
        v = (v0, t1, int(t2), int(h))
        if v not in gt:
            gt.append(v)

    cauTN = ""
    for v0, t1, t2, h in gt:
        khoang = t2 - t1
        dung = "$%s$ seconds" % _xx6(khoang)
        nhieu = ["$%s$ seconds" % x for x in _ba_nhieu6(
            _xx6(khoang), [_xx6(t1), _xx6(t2), _xx6(t1 + t2),
                           _xx6(v0 / 5.0)],
            buoc=lambda t: _xx6(khoang + t))]
        debai = ("A ball is thrown straight up with an initial speed of $%d$ m/s. The height of the ball (in meters) after $t$ seconds is $h(t) = -5t^2 + %dt$. For how long is the ball higher than $%d$ m?" % (v0, v0, h))
        giai = ("The requirement leads to the inequality $h(t) > %d$:" % h +
                "\\\\\n"
                r"$-5t^2 + %dt > %d \Leftrightarrow -5t^2 + %dt - %d > 0$."
                % (v0, h, v0, h) +
                "\\\\\nThe trinomial $-5t^2 + %dt - %d$ has two roots $t_1 = %d$ and $t_2 = %d$." % (v0, h, t1, t2) +
                "\\\\\nThe coefficient $a = -5 < 0$, so the trinomial is \\textbf{positive} between the two roots:\\\\\n$t \\in \\left(%d;\\ %d\\right)$." % (t1, t2) +
                "\\\\\nHence the ball is higher than $%d$ m for $%d - %d = %s$ seconds."
                % (h, t2, t1, _xx6(khoang)))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C6_B17_VD103_TL_A_01(socau, dong=1):
    r"""Tự luận: bài toán thực tiễn về chiều cao, khoảng cách.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        v0 = random.choice([20, 30, 40])
        t1 = random.choice([1, 2])
        t2 = v0 / 5.0 - t1
        if t2 <= t1 or abs(t2 - round(t2)) > 1e-9:
            continue
        h = -5.0 * t1 * t1 + v0 * t1
        v = (v0, t1, int(t2), int(h))
        if v not in gt:
            gt.append(v)

    cauTN = ""
    for v0, t1, t2, h in gt:
        t_dinh = v0 / 10.0
        h_max = -5.0 * t_dinh * t_dinh + v0 * t_dinh

        debai = ("A ball is thrown straight up with an initial speed of $%d$ m/s. The height of the ball (in meters) after $t$ seconds is $h(t) = -5t^2 + %dt$." % (v0, v0))

        hoi_a = "Find the maximum height the ball reaches."
        giai_a = ("$h(t)$ is a quadratic function with $a = -5 < 0$, so it attains its maximum at the vertex.\\\\\n$t = -\\dfrac{b}{2a} = -\\dfrac{%d}{2\\cdot\\left(-5\\right)} = %s$ (seconds)." % (v0, _xx6(t_dinh)) +
                  "\\\\\n"
                  r"$h\left(%s\right) = %s$ (m)."
                  % (_xx6(t_dinh), _xx6(h_max)))

        hoi_b = "How long does it take for the ball to hit the ground?"
        giai_b = ("The ball hits the ground when $h(t) = 0$:\\\\\n$-5t^2 + %dt = 0 \\Leftrightarrow t\\left(-5t + %d\\right) = 0$." % (v0, v0) +
                  "\\\\\n$t = 0$ (when thrown) or $t = %s$ (seconds)."
                  % _xx6(v0 / 5.0) +
                  "\\\\\nHence the ball hits the ground after $%s$ seconds."
                  % _xx6(v0 / 5.0))

        hoi_c = ("Find the length of time the ball is higher than $%d$ m." % h)
        giai_c = (r"$h(t) > %d \Leftrightarrow -5t^2 + %dt - %d > 0$."
                  % (h, v0, h) +
                  "\\\\\nThe trinomial has two roots $t = %d$ and $t = %d$; the coefficient $a = -5 < 0$, so the trinomial is positive \\textbf{between} the two roots." % (t1, t2) +
                  "\\\\\nHence $t \\in \\left(%d;\\ %d\\right)$, that is, for $%d$ seconds."
                  % (t1, t2, t2 - t1))

        ds_abcd = [(hoi_a, r"%s\ \text{m}" % _xx6(h_max), giai_a),
                   (hoi_b, r"%s\ \text{seconds}" % _xx6(v0 / 5.0), giai_b),
                   (hoi_c, r"t \in \left(%d;\ %d\right)" % (t1, t2), giai_c)]
        cauTN += TL_answer_text(debai, ds_abcd, 0, 0, dong)
    return cauTN


# =====================================================================
# BÀI 18. PHƯƠNG TRÌNH QUY VỀ PHƯƠNG TRÌNH BẬC HAI
# =====================================================================

def _pt_hai_can(lan_thu=300):
    r"""Bộ số cho phương trình $\sqrt{ax^2+bx+c} = \sqrt{dx+e}$.

    Sinh NGƯỢC từ nghiệm để nghiệm luôn đẹp, rồi kiểm tra điều kiện
    $dx + e \ge 0$ để biết nghiệm nào bị loại - tránh hẳn lỗi
    IndexError của bản cũ (K10_6_18_1_1 lấy nghiem_hq[1] khi phương
    trình hệ quả có ít hơn hai nghiệm).
    """
    for _ in range(lan_thu):
        x1 = random.randint(-6, 6)
        x2 = random.randint(-6, 6)
        if x1 == x2:
            continue
        d = random.choice([1, 2, -1, -2])
        e = random.randint(-6, 6)
        # ax^2+bx+c - (dx+e) = (x-x1)(x-x2)  =>  a=1
        a, b, c = 1, -(x1 + x2) + d, x1 * x2 + e
        nghiem = sorted({x for x in (x1, x2) if d * x + e >= 0})
        if not nghiem:
            continue
        return a, b, c, d, e, sorted({x1, x2}), nghiem
    return None


def L10_C6_B18_TH104_MC_A_01(socau, dang=1):
    r"""Giải phương trình dạng hai căn thức bằng nhau.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        v = _pt_hai_can()
        if v is None:
            continue
        w = (v[0], v[1], v[2], v[3], v[4], tuple(v[5]), tuple(v[6]))
        if w not in gt:
            gt.append(w)

    cauTN = ""
    for a, b, c, d, e, hq, nghiem in gt:
        hq, nghiem = list(hq), list(nghiem)
        dung = r"$S = \left\{%s\right\}$" % ";\\ ".join(
            "%d" % x for x in nghiem)
        nhieu = [r"$S = \left\{%s\right\}$" % ";\\ ".join("%d" % x
                                                          for x in hq),
                 r"$S = \varnothing$",
                 r"$S = \left\{%d\right\}$" % hq[-1],
                 r"$S = \left\{%d\right\}$" % hq[0]]
        nhieu = [t for t in nhieu if t != dung]
        ve_phai = "%dx %s %d" % (d, "+" if e >= 0 else "-", abs(e))
        debai = (r"Solve the equation $\sqrt{%s} = \sqrt{%s}$."
                 % (_tam_thuc(a, b, c), ve_phai))
        giai = ("Two square roots are equal if and only if the two expressions under the roots are equal \\textbf{and} nonnegative:\\\\\n$\\sqrt{f(x)} = \\sqrt{g(x)} \\Leftrightarrow \\begin{cases} g(x) \\ge 0 \\\\ f(x) = g(x) \\end{cases}$\\\\\nThe equation $f(x) = g(x)$:\\\\\n$%s = %s \\Leftrightarrow x^2 %s %dx %s %d = 0$."
                % (_tam_thuc(a, b, c), ve_phai,
                   "+" if (b - d) >= 0 else "-", abs(b - d),
                   "+" if (c - e) >= 0 else "-", abs(c - e)) +
                "\\\\\nSolutions: %s." % ", ".join("$x = %d$" % x for x in hq) +
                "\\\\\nCheck the condition $%s \\ge 0$:" % ve_phai +
                "\\\\\n" +
                "; ".join("$x = %d$ gives $%d$, so it is %s"
                          % (x, d * x + e,
                             r"\textbf{accepted}" if d * x + e >= 0
                             else r"\textbf{rejected}")
                          for x in hq) + "." +
                "\\\\\nHence $S = \\left\\{%s\\right\\}$."
                % ";\\ ".join("%d" % x for x in nghiem))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C6_B18_TH104_SA_A_01(socau):
    r"""Tổng các nghiệm của phương trình - trả lời ngắn.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        v = _pt_hai_can()
        if v is None:
            continue
        w = (v[0], v[1], v[2], v[3], v[4], tuple(v[5]), tuple(v[6]))
        if w not in gt:
            gt.append(w)

    cau = ""
    for a, b, c, d, e, hq, nghiem in gt:
        hq, nghiem = list(hq), list(nghiem)
        kq = sum(nghiem)
        ve_phai = "%dx %s %d" % (d, "+" if e >= 0 else "-", abs(e))
        debai = (r"Find the sum of all solutions of the equation $\sqrt{%s} = \sqrt{%s}$." % (_tam_thuc(a, b, c), ve_phai))
        giai = ("Squaring both sides and solving the quadratic equation gives %s." % ", ".join("$x = %d$" % x for x in hq) +
                "\\\\\nChecking the condition $%s \\ge 0$, only %s is kept."
                % (ve_phai, ", ".join("$x = %d$" % x for x in nghiem)) +
                "\\\\\nHence the sum of the solutions is $%d$." % kq)
        nhieu = _ba_nhieu6(kq, [sum(hq), kq + 1, -kq],
                           buoc=lambda t: kq + 2 * t)
        cau += MC_SA_answer_const(debai, kq, nhieu, giai, 0, 0, 2)
    return cau


def _pt_can_bang_nhi_thuc(lan_thu=400):
    r"""Bộ số cho $\sqrt{ax^2+bx+c} = dx + e$, sinh NGƯỢC từ nghiệm.

    Trả về (a,b,c,d,e, nghiem_he_qua, nghiem_that).
    """
    for _ in range(lan_thu):
        x1 = random.randint(-5, 5)
        x2 = random.randint(-5, 5)
        if x1 == x2:
            continue
        d = random.choice([1, 2])
        e = random.randint(-5, 5)
        # ax^2+bx+c = (dx+e)^2 + (x-x1)(x-x2) - (x-x1)(x-x2) ... dựng:
        # đặt f(x) - (dx+e)^2 = (x - x1)(x - x2)
        a = 1 + d * d
        b = -(x1 + x2) + 2 * d * e
        c = x1 * x2 + e * e
        nghiem = sorted({x for x in (x1, x2) if d * x + e >= 0})
        if not nghiem:
            continue
        return a, b, c, d, e, sorted({x1, x2}), nghiem
    return None


def L10_C6_B18_TH105_MC_A_01(socau, dang=1):
    r"""Giải phương trình dạng căn thức bằng nhị thức bậc nhất.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        v = _pt_can_bang_nhi_thuc()
        if v is None:
            continue
        w = (v[0], v[1], v[2], v[3], v[4], tuple(v[5]), tuple(v[6]))
        if w not in gt:
            gt.append(w)

    cauTN = ""
    for a, b, c, d, e, hq, nghiem in gt:
        hq, nghiem = list(hq), list(nghiem)
        dung = r"$S = \left\{%s\right\}$" % ";\\ ".join("%d" % x
                                                        for x in nghiem)
        nhieu = [r"$S = \left\{%s\right\}$" % ";\\ ".join("%d" % x
                                                          for x in hq),
                 r"$S = \varnothing$",
                 r"$S = \left\{%d\right\}$" % hq[-1],
                 r"$S = \left\{%d\right\}$" % hq[0]]
        nhieu = [t for t in nhieu if t != dung]
        ve_phai = "%dx %s %d" % (d, "+" if e >= 0 else "-", abs(e))
        debai = (r"Solve the equation $\sqrt{%s} = %s$."
                 % (_tam_thuc(a, b, c), ve_phai))
        giai = ("A square root is always nonnegative, so the right-hand side must also be nonnegative:\\\\\n$\\sqrt{f(x)} = g(x) \\Leftrightarrow \\begin{cases} g(x) \\ge 0 \\\\ f(x) = \\left[g(x)\\right]^2 \\end{cases}$\\\\\nSquaring both sides: $%s = \\left(%s\\right)^2$, which simplifies to a quadratic equation with solutions %s."
                % (_tam_thuc(a, b, c), ve_phai,
                   " and ".join("$x = %d$" % x for x in hq)) +
                "\\\\\nCheck the condition $%s \\ge 0$:" % ve_phai +
                "\\\\\n" +
                "; ".join("$x = %d$ gives a right-hand side of $%d$, so it is %s"
                          % (x, d * x + e,
                             r"\textbf{accepted}" if d * x + e >= 0
                             else r"\textbf{rejected}")
                          for x in hq) + "." +
                "\\\\\nHence $S = \\left\\{%s\\right\\}$."
                % ";\\ ".join("%d" % x for x in nghiem))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C6_B18_TH105_SA_A_01(socau):
    r"""Số nghiệm của phương trình chứa căn - trả lời ngắn.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        v = _pt_can_bang_nhi_thuc()
        if v is None:
            continue
        w = (v[0], v[1], v[2], v[3], v[4], tuple(v[5]), tuple(v[6]))
        if w not in gt:
            gt.append(w)

    cau = ""
    for a, b, c, d, e, hq, nghiem in gt:
        hq, nghiem = list(hq), list(nghiem)
        kq = len(nghiem)
        ve_phai = "%dx %s %d" % (d, "+" if e >= 0 else "-", abs(e))
        debai = (r"How many solutions does the equation $\sqrt{%s} = %s$ have?"
                 % (_tam_thuc(a, b, c), ve_phai))
        giai = ("Squaring both sides gives a consequence equation with solutions %s." % " and ".join("$x = %d$" % x for x in hq) +
                "\\\\\nBut we need $%s \\ge 0$ for the root to equal the right-hand side:"
                % ve_phai +
                "\\\\\n" +
                "; ".join(r"$x = %d \Rightarrow %d$, so it is %s"
                          % (x, d * x + e,
                             r"\textbf{accepted}" if d * x + e >= 0
                             else r"\textbf{rejected}")
                          for x in hq) + "." +
                "\\\\\nHence the equation has $%d$ solutions." % kq)
        nhieu = _ba_nhieu6(kq, [len(hq), 0, kq + 2],
                           buoc=lambda t: kq + t)
        cau += MC_SA_answer_const(debai, kq, nhieu, giai, 0, 0, 2)
    return cau


# =====================================================================
# CÂU ĐÚNG/SAI - bốn ý phải TĂNG DẦN mức độ NB, TH, VD, VDC
# =====================================================================

def L10_C6_TF_A_01(socau, socot=1):
    r"""Đúng/Sai - hàm số; hàm số bậc hai.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        v = _bo_bac_hai_dep()
        if v is None or v in gt:
            continue
        gt.append(v)

    cauTF = ''
    for a, b, c, x1, x2 in gt:
        xi, yi = _dinh(a, b, c)
        cuc = "smallest" if a > 0 else "largest"
        debai = ("Given the function $y = f(x) = %s$." % _tam_thuc(a, b, c))

        ds_abcd = (
            # a) NB - nhắc lại một tính chất
            [
                (r"{\True The domain of the function is $\mathbb{R}$}",
                 "True. A quadratic function is a polynomial, so it is defined for every real number $x$."),
                (r"{The domain of the function is $\mathbb{R}\setminus\left\{0\right\}$}",
                 r"False. There is no denominator and no root, so no values need to be excluded; the domain is $\mathbb{R}$."),
            ],
            # b) TH - thay số vào đúng một công thức
            [
                (r"{\True The vertex of the parabola is $I\left(%s;\ %s\right)$}"
                 % (_xx6(xi), _xx6(yi)),
                 r"True. $x_I = -\dfrac{b}{2a} = -\dfrac{%d}{2\cdot %d} = %s$ and $y_I = f\left(%s\right) = %s$."
                 % (b, a, _xx6(xi), _xx6(xi), _xx6(yi))),
                (r"{The vertex of the parabola is $I\left(%s;\ %s\right)$}"
                 % (_xx6(yi), _xx6(xi)),
                 r"False. The two coordinates are swapped: the vertex is $I\left(%s;\ %s\right)$." % (_xx6(xi), _xx6(yi))),
            ],
            # c) VD - phải có đỉnh mới kết luận được
            [
                (r"{\True The function attains its %s value of $%s$}"
                 % (cuc, _xx6(yi)),
                 "True. Since $a = %d %s 0$, the parabola opens %s, so the function attains its %s value at the vertex, equal to $y_I = %s$."
                 % (a, ">" if a > 0 else "<",
                    "upward" if a > 0 else "downward", cuc, _xx6(yi))),
                ("{The function attains its %s value of $%s$}"
                 % ("largest" if a > 0 else "smallest", _xx6(yi)),
                 "False. With $a = %d %s 0$, the function has only a %s value and has NO %s value."
                 % (a, ">" if a > 0 else "<", cuc,
                    "largest" if a > 0 else "smallest")),
            ],
            # d) VDC - phải tự nghĩ ra cách, không có công thức sẵn
            [
                (r"{\True The graph of the function meets the x-axis at two points with x-coordinates $%s$ and $%s$}" % (_xx6(x1), _xx6(x2)),
                 "True. The x-coordinates of the intersections with the x-axis are the roots of $f(x) = 0$.\\\\\nSolving $%s = 0$ gives $x = %s$ and $x = %s$."
                 % (_tam_thuc(a, b, c), _xx6(x1), _xx6(x2)) +
                 "\\\\\nCheck: the mean of the two roots equals $%s$, exactly the x-coordinate of the vertex - consistent with the symmetry of the parabola." % _xx6(xi)),
                ("{The graph of the function does not meet the x-axis}",
                 r"False. $\Delta = \left(%d\right)^2 - 4\cdot %d\cdot %d = %d > 0$, so the equation $f(x) = 0$ has two distinct roots and the graph meets the x-axis at two points."
                 % (b, a, c, b * b - 4 * a * c)),
            ])
        cauTF += TF_baitoan_du(debai, ds_abcd, 0, 0, socot)
    return cauTF


def L10_C6_TF_B_01(socau, socot=1):
    r"""Đúng/Sai - dấu tam thức bậc hai; phương trình quy về bậc hai.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        v = _bo_bac_hai_dep()
        if v is None or v in gt:
            continue
        gt.append(v)

    cauTF = ''
    for a, b, c, x1, x2 in gt:
        delta = b * b - 4 * a * c
        ngoai = "of the same sign as $a$"
        trong = "of the opposite sign to $a$"
        if a > 0:
            S_am = r"\left(%s;\ %s\right)" % (_xx6(x1), _xx6(x2))
            dau_trong = "<"
        else:
            S_am = (r"\left(-\infty;\ %s\right) \cup \left(%s;\ +\infty"
                    r"\right)" % (_xx6(x1), _xx6(x2)))
            dau_trong = "<"

        debai = ("Given the quadratic trinomial $f(x) = %s$." % _tam_thuc(a, b, c))

        ds_abcd = (
            # a) NB - nhắc lại một công thức
            [
                (r"{\True The discriminant of the trinomial is $\Delta = %d$}" % delta,
                 r"True. $\Delta = b^2 - 4ac = \left(%d\right)^2 - 4\cdot %d\cdot\left(%d\right) = %d$."
                 % (b, a, c, delta)),
                (r"{The discriminant of the trinomial is $\Delta = %d$}"
                 % (b * b + 4 * a * c),
                 "False. The formula is $b^2 - 4ac$, not $b^2 + 4ac$; the correct value is $%d$." % delta),
            ],
            # b) TH - thay số vào đúng một quy tắc
            [
                (r"{\True The trinomial has two distinct roots $%s$ and $%s$}"
                 % (_xx6(x1), _xx6(x2)),
                 r"True. Since $\Delta = %d > 0$ there are two distinct roots; solving gives $x = %s$ and $x = %s$."
                 % (delta, _xx6(x1), _xx6(x2))),
                ("{The trinomial has no roots}",
                 r"False. $\Delta = %d > 0$, so the trinomial has two distinct roots." % delta),
            ],
            # c) VD - phải dùng quy tắc dấu, có kết quả ý trước
            [
                (r"{\True $f(x)$ is %s when $x$ lies between the two roots}"
                 % trong,
                 "True. When a quadratic trinomial has two distinct roots, $f(x)$ has the sign opposite to the coefficient $a$ BETWEEN the two roots and the same sign as $a$ OUTSIDE the two roots.\\\\\nHere $a = %d$, so on $\\left(%s;\\ %s\\right)$ $f(x)$ is %s."
                 % (a, _xx6(x1), _xx6(x2), trong)),
                ("{$f(x)$ is %s when $x$ lies between the two roots}" % ngoai,
                 "False. Between the two roots $f(x)$ is %s, and only outside the two roots is it %s." % (trong, ngoai)),
            ],
            # d) VDC - phải tự lập luận, không có công thức sẵn
            [
                (r"{\True The solution set of the inequality $f(x) %s 0$ is $%s$}" % (dau_trong, S_am),
                 "True. We determine the sign of $f(x)$ by the sign rule for quadratic trinomials.\\\\\nWith $a = %d %s 0$, the trinomial is %s between the two roots and %s outside them."
                 % (a, ">" if a > 0 else "<",
                    "negative" if a > 0 else "positive",
                    "positive" if a > 0 else "negative") +
                 "\\\\\nTherefore $f(x) < 0$ when $x \\in %s$." % S_am),
                ("{The inequality $f(x) %s 0$ has no solution}" % dau_trong,
                 "False. The trinomial has two distinct roots, so it changes sign, and there is certainly an interval where $f(x) < 0$; the solution set is $%s$."
                 % S_am),
            ])
        cauTF += TF_baitoan_du(debai, ds_abcd, 0, 0, socot)
    return cauTF


# ---------------------------------------------------------------------
# Ba dạng TRẢ LỜI NGẮN bổ sung cho các yêu cầu mức Vận dụng - bộ chọn
# câu cần mà Mapping chưa khai, đề hệ số 1 chương 6 vì thế mất 16/96 câu.
# CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
# ---------------------------------------------------------------------

def L10_C6_B15_VD092_SA_A_01(socau, dang=2):
    """Trả lời ngắn: tiền cước theo hàm số bậc nhất trên từng khoảng.

    01/10/2026 (cô Lan báo lỗi): đáp số 52000 quá 4 kí tự - đổi sang đơn vị nghìn đồng."""
    gt = []
    while len(gt) < socau:
        tron = random.choice([20, 25, 30, 40])
        bao = random.choice([100, 150, 200])
        them = random.choice([200, 250, 300, 400])
        vuot = random.choice([20, 30, 40, 50, 60])
        v = (tron, bao, them, vuot)
        if v not in gt:
            gt.append(v)

    cau = ""
    for tron, bao, them, vuot in gt:
        tong_phut = bao + vuot
        kq = tron * 1000 + vuot * them
        debai = ("A phone plan costs $%d$ thousand VND per month and includes $%d$ free minutes; each minute over $%d$ minutes costs an additional $%d$ VND. That month An used $%d$ minutes. Find the bill An has to pay (in thousand VND)."
                 % (tron, bao, bao, them, tong_phut))
        giai = ("Extra minutes: $%d - %d = %d$ (minutes)."
                % (tong_phut, bao, vuot) +
                "\\\\\nBill $= %d\\,000 + %d\\cdot %d = %s$ (VND) $= %s$ (thousand VND)."
                % (tron, them, vuot, _tien6(kq), _nghin6(kq)))
        dap = _nghin6(kq)
        nhieu = [_nghin6(v) for v in _ba_nhieu6(kq, [tron * 1000 + tong_phut * them, tron * 1000,
                                                    vuot * them], buoc=lambda t: kq + 1000 * t)]
        cau += MC_SA_answer_const(debai, dap, nhieu, giai, 0, 0, dang)
    return cau


def L10_C6_B16_VD098_SA_A_01(socau):
    """Trả lời ngắn: chiều cao cổng parabol tại một vị trí."""
    gt = []
    while len(gt) < socau:
        L = random.choice([8, 10, 12, 16, 20])
        h = random.choice([4, 5, 6, 8, 9])
        x0 = random.choice([2, 3, 4])
        if x0 >= L / 2:
            continue
        y0 = 4.0 * h * x0 * (L - x0) / (L * L)
        if abs(y0 * 100 - round(y0 * 100)) > 1e-9:
            continue
        v = (L, h, x0)
        if v not in gt:
            gt.append(v)

    cau = ""
    for L, h, x0 in gt:
        a = -4.0 * h / (L * L)
        y0 = a * x0 * (x0 - L)
        debai = ("A gate shaped like a parabola has a base $%d$ m wide and a top $%d$ m high. Find the height of the gate at the point $%d$ m from the left foot of the gate (in meters)." % (L, h, x0))
        giai = (r"Choose the origin at the left foot of the gate; the gate has the form $y = ax\left(x - %d\right)$." % L +
                "\\\\\nThe vertex at $x = %s$ is $%d$ m high, so $a = %s$."
                % (_xx6(L / 2.0), h, _xx6(a, 4)) +
                "\\\\\nAt $x = %d$: $y = %s\\cdot %d\\cdot\\left(%d - %d\\right) = %s$ (m)." % (x0, _xx6(a, 4), x0, x0, L, _xx6(y0)))
        nhieu = _ba_nhieu6(_xx6(y0), [_xx6(h), _xx6(h - y0), _xx6(y0 * 2)],
                           buoc=lambda t: _xx6(y0 + t / 2.0))
        cau += MC_SA_answer_text(debai, _xx6(y0), nhieu, giai, 0, 0, 2)
    return cau


def L10_C6_B17_VD103_SA_A_01(socau):
    """Trả lời ngắn: khoảng thời gian vật cao hơn một mức cho trước."""
    gt = []
    while len(gt) < socau:
        v0 = random.choice([20, 25, 30, 40])
        t1 = random.choice([1, 2])
        t2 = v0 / 5.0 - t1
        if t2 <= t1 or abs(t2 - round(t2)) > 1e-9:
            continue
        h = -5.0 * t1 * t1 + v0 * t1
        if abs(h - round(h)) > 1e-9:
            continue
        w = (v0, t1, int(t2), int(h))
        if w not in gt:
            gt.append(w)

    cau = ""
    for v0, t1, t2, h in gt:
        kq = t2 - t1
        debai = ("A ball is thrown straight up; its height after $t$ seconds is $h(t) = -5t^2 + %dt$ (meters). For how many seconds is the ball higher than $%d$ m?" % (v0, h))
        giai = (r"$h(t) > %d \Leftrightarrow -5t^2 + %dt - %d > 0$."
                % (h, v0, h) +
                "\\\\\nThe trinomial has two roots $t = %d$, $t = %d$; the coefficient $a = -5 < 0$, so the trinomial is positive BETWEEN the two roots."
                % (t1, t2) +
                "\\\\\n$t \\in \\left(%d;\\ %d\\right)$, of length $%d - %d = %d$ (seconds)."
                % (t1, t2, t2, t1, kq))
        nhieu = _ba_nhieu6(kq, [t1, t2, t1 + t2, int(v0 / 5)],
                           buoc=lambda t: kq + t)
        cau += MC_SA_answer_const(debai, kq, nhieu, giai, 0, 0, 2)
    return cau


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
