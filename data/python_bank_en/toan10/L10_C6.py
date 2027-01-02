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
import functools
import math
import random
import re

from cach_hoi import ap_dung, mot_cach  # đa dạng lời văn (cô Lan 29/12/2026)
from math_type import *
import gan_ma
from gan_ma import ml as _ml  # mã lỗi của phương án nhiễu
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


def _ba_nhieu6(dapso, ung_vien, buoc=None, ma=None, dinh_dang=None):
    """Ba phương án nhiễu đôi một khác nhau và khác đáp số.

    ma: {giá trị nhiễu: mã lỗi NN} (CLAUDE THEM 14/12/2026 - cô Lan duyệt lại) - nhiễu nào có trong ma
    thì gắn mã lỗi (bảng data/ma_loi/L10_C6.json, NN đếm riêng từng đơn vị kiến thức).
    dinh_dang: hàm đổi giá trị thành chuỗi hiển thị (vd lambda v: r"$%d$" % v); không có thì giữ nguyên
    giá trị (nhiễu có mã khi đó là chuỗi str(giá trị))."""
    ma = ma or {}
    ds = []
    for v in ung_vien:
        if v != dapso and v not in ds:
            ds.append(v)
        if len(ds) == 3:
            break
    k = 1
    while len(ds) < 3:
        v = buoc(k) if buoc else str(k)
        if v != dapso and v not in ds:
            ds.append(v)
        k += 1
    kq = []
    for v in ds:
        hien = dinh_dang(v) if dinh_dang else v
        if v in ma:
            hien = loi(ma[v], str(hien))
        kq.append(hien)
    return kq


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
    """Đồ thị parabol y = ax^2 + bx + c, có gióng toạ độ đỉnh và ghi giao điểm với trục hoành.

    SUA 29/12/2026: bản cũ không ghi số nào trên hai trục nên học sinh không đọc được đỉnh và nghiệm từ hình."""
    xi, yi = _dinh(a, b, c)
    ng = _nghiem_bac_hai(a, b, c)
    if x_tu is None:
        t = (ng[1] - ng[0]) / 2.0 + 0.7 if ng else 2.2
        x_tu, x_den = xi - t, xi + t
    cac_y = [a * t * t + b * t + c for t in (x_tu, x_den, xi)] + [0]
    y_tu, y_den = min(cac_y) - 0.6, max(cac_y) + 0.6
    x_trai, x_phai = min(x_tu, 0) - 0.6, max(x_den, 0) + 0.6
    dv = min(0.55, 5.5 / (y_den - y_tu))
    ra = ["\\begin{tikzpicture}[>=stealth,x=0.8cm,y=%scm,thick,line join=round]" % _toa6(dv),
          "\\draw[->] (%s,0) -- (%s,0) node[below]{\\footnotesize $x$};" % (_toa6(x_trai), _toa6(x_phai)),
          "\\draw[->] (0,%s) -- (0,%s) node[left]{\\footnotesize $y$};" % (_toa6(y_tu), _toa6(y_den)),
          "\\node[below left,inner sep=1.5pt] at (0,0) {\\footnotesize $O$};",
          "\\draw[very thick,smooth,samples=120,domain=%s:%s] plot(\\x,{(%s)*(\\x)*(\\x) + (%s)*(\\x) + (%s)});"
          % (_toa6(x_tu), _toa6(x_den), _toa6(a), _toa6(b), _toa6(c))]
    if yi:
        if xi:
            ra.append("\\draw[dashed,thin] (%s,0) node[%s]{\\scriptsize $%s$} -- (%s,%s) -- (0,%s) node[%s]"
                      "{\\scriptsize $%s$};" % (_toa6(xi), "above" if yi < 0 else "below", _xx6(xi), _toa6(xi), _toa6(yi),
                                               _toa6(yi), "left" if xi > 0 else "right", _xx6(yi)))
        else:
            ra.append("\\node[%s right] at (0,%s) {\\scriptsize $%s$};" % ("below" if yi < 0 else "above", _toa6(yi), _xx6(yi)))
    for x, ben in zip(ng or (), ("left", "right")):
        if x:
            ra.append("\\node[%s %s,inner sep=2pt] at (%s,0) {\\scriptsize $%s$};"
                      % ("below" if a > 0 else "above", ben, _toa6(x), _xx6(x)))
    ra.append("\\fill[black] (%s,%s) circle[radius=2pt];" % (_toa6(xi), _toa6(yi)))
    ra.append("\\end{tikzpicture}")
    return "\n".join(ra)


def _hinh_gap_khuc(diem):
    """Đồ thị gấp khúc qua danh sách điểm, có lưới và trục."""
    xs = [p[0] for p in diem]
    ys = [p[1] for p in diem]
    x_tu, x_den = min(xs) - 1, max(xs) + 1
    y_tu, y_den = min(ys) - 1, max(ys) + 1
    ra = ["\\begin{tikzpicture}[>=stealth,x=0.8cm,y=0.8cm,thick,"
          "line join=round]"]
    ra.append("\\draw[help lines,line width=0.2pt] (%s,%s) grid[step=1] (%s,%s);"
              % (_toa6(x_tu), _toa6(y_tu), _toa6(x_den), _toa6(y_den)))
    ra.append("\\draw[->] (%s,0) -- (%s,0) node[below right]"
              "{\\footnotesize $x$};" % (_toa6(x_tu), _toa6(x_den)))
    ra.append("\\draw[->] (0,%s) -- (0,%s) node[left]{\\footnotesize $y$};"
              % (_toa6(y_tu), _toa6(y_den)))
    ra.append("\\node[below left] at (0,0) {\\footnotesize $O$};")
    # 29/12/2026: lưới bước 1 ĐƠN VỊ (trước là 1 cm nên lệch số nguyên) và ghi số trên hai trục
    for v in range(x_tu + 1, x_den):
        if v:
            ra.append("\\draw (%d,0.08) -- (%d,-0.08) node[below,inner sep=1pt]{\\scriptsize $%d$};" % (v, v, v))
    for v in range(y_tu + 1, y_den):
        if v:
            ra.append("\\draw (0.08,%d) -- (-0.08,%d) node[left,inner sep=1pt]{\\scriptsize $%d$};" % (v, v, v))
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
        _ml(1, "For each student in the class, we record the subjects that student likes (a student may like several subjects)"),
        _ml(1, "For each real number $x$, we record the numbers $y$ such that $y^2 = x$"),
        _ml(1, "For each month of the year, we record the days on which it rains"),
        _ml(1, "For each class in the school, we record the names of the students in that class"),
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
        nhieu = [_ml(1, r"$D = \left(%d;\ +\infty\right) \setminus \left\{%d\right\}$"
                 % (a, b)),
                 _ml(91, r"$D = \left[%d;\ +\infty\right)$" % a),
                 _ml(92, r"$D = \mathbb{R} \setminus \left\{%d\right\}$" % b),
                 _ml(6, r"$D = \left[%d;\ %d\right)$" % (a, b))]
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
        nhieu = _ba_nhieu6(kq, [_ml(5, b - a), kq + 1, abs(a) + abs(b)],
                           buoc=lambda t: kq + 2 * t)
        cau += MC_SA_answer_const(debai, kq, nhieu, giai, 0, 0, 2)
    return cau


def L10_C6_B15_NB086_MC_A_03(socau, dang=1):
    r"""Nhận ra BẢNG giá trị cho $y$ là hàm số của $x$ (29/12/2026: chuyển từ NB089_MC_A_01, cô Lan duyệt).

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
            nhieu.append(_ml(1, _bang_xy(Xs, Ys)))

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
        nhieu = _ba_nhieu6(
            kq, [a * x0 + b, (a * x0) ** 2 + b, a * x0 * x0 - b, -kq],
            buoc=lambda t: kq + 3 * t,
            ma={a * x0 + b: 1, (a * x0) ** 2 + b: 2, a * x0 * x0 - b: 3, -kq: 4},
            dinh_dang=lambda v: r"$%d$" % v)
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
        nhieu = [_ml(1, r"The function is %s on the interval $\left(%d;\ %d\right)$"
                 % (nguoc, x1, x2))]
        for j in range(len(diem) - 1):
            if j == i:
                continue
            (u1, v1), (u2, v2) = diem[j], diem[j + 1]
            sai_chieu = "decreasing" if v2 > v1 else "increasing"
            nhieu.append(_ml(1, r"The function is %s on the interval $\left(%d;\ %d\right)$"
                         % (sai_chieu, u1, u2)))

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
        nhieu = _ba_nhieu6(
            kq, [nho if hoi_lon else lon, x_lon, min(xs), max(xs)],
            buoc=lambda t: kq + t,
            ma={(nho if hoi_lon else lon): 1, x_lon: 2, min(xs): 2, max(xs): 2},
            dinh_dang=lambda v: r"$%d$" % v)
        debai = (r"Given the graph of the function $y = f(x)$ defined on $\left[%d;\ %d\right]$ as shown. What is the %s value of the function on that interval?"
                 % (min(xs), max(xs), "largest" if hoi_lon else "smallest"))
        giai = ("The maximum (minimum) value of a function on an interval is the y-coordinate of the \\textbf{highest} (lowest) point on the graph over that interval.\\\\\nFrom the graph, the highest point has y-coordinate $%d$ and the lowest point has y-coordinate $%d$." % (lon, nho) +
                "\\\\\nHence the %s value equals $%d$. Note that the question asks for the \\textbf{value} of the function (the y-coordinate), not the position $x$ at which the function attains it."
                % ("largest" if hoi_lon else "smallest", kq))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, hinh, 0, dang)
    return cauTN


@sa_bon_ki_tu
def L10_C6_B15_TH091_SA_B_01(socau):
    r"""Giá trị lớn nhất của hàm bậc hai trên một đoạn - trả lời ngắn (cặp với TH091_MC_B).

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    SUA 14/12/2026: đổi tên SA_A -> SA_B vì đây là bài ĐẠI SỐ, không phải đọc
    từ đồ thị như YCCĐ và như MC_A; NGOÀI YCCĐ (luyện tập thêm).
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
                           buoc=lambda t: _xx6(kq + 2 * t),
                           ma={_xx6(min(cac_y)): 1, _xx6(xi): 2})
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
        ung_vien = [_ml(1, tron * 1000 + tong_phut * them),
                    _ml(2, tron * 1000), _ml(3, vuot * them),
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
        nhieu = ["$%d$ minutes" % v for v in _ba_nhieu6(x, [_ml(4, vuot), _ml(5, M // c), _ml(5, (M // c) + B), x + 10],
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
        sai = [_ml(2, round(1000 * T / d)), round(1000 * T / (d - c)), _ml(80, round((1000 * T + c * B) / (d - c)))]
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
        sai = [_ml(6, x * p3), _ml(6, x * p1), _ml(7, a * p1 + (x - a) * p2)]
        nhieu = ["$%s$ thousand VND" % gan_ma.noi(v, _nghin6(v))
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
        hoi_b = r"In a month, how many minutes must be used for the amounts to pay under the two plans to be equal?"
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
        nhieu = [_ml(1, r"$I\left(%s;\ %s\right)$, axis of symmetry $x = %s$"
                 % (_xx6(-xi), _xx6(yi), _xx6(-xi))),
                 _ml(2, r"$I\left(%s;\ %s\right)$, axis of symmetry $x = %s$"
                 % (_xx6(yi), _xx6(xi), _xx6(yi))),
                 _ml(6, r"$I\left(%s;\ %s\right)$, axis of symmetry $y = %s$"
                 % (_xx6(xi), _xx6(yi), _xx6(yi))),
                 _ml(7, r"$I\left(%s;\ %s\right)$, axis of symmetry $x = %s$"
                 % (_xx6(xi), _xx6(-yi), _xx6(xi)))]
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
                           buoc=lambda t: _xx6(xi + t),
                           ma={_xx6(-xi): 1, _xx6(yi): 2})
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
        nhieu = [_ml(2, _bang([-v for v in cac_y])),
                 _ml(1, _bang([a * t + b for t in cac_x])),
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
            nhieu = [_ml(3, r"The function is increasing on $\left(-\infty;\ %s\right)$ and decreasing on $\left(%s;\ +\infty\right)$"
                     % (_xx6(xi), _xx6(xi))),
                     _ml(4, r"The function is increasing on all of $\mathbb{R}$"),
                     _ml(4, r"The function is decreasing on all of $\mathbb{R}$"),
                     _ml(2, r"The function is increasing on $\left(-\infty;\ %s\right)$ and decreasing on $\left(%s;\ +\infty\right)$"
                     % (_xx6(yi), _xx6(yi)))]
            ly_do = ("Since $a = %d > 0$, the parabola opens upward: the function is decreasing before the vertex and increasing after it." % a)
        else:
            dung = (r"The function is increasing on $\left(-\infty;\ %s\right)$ and decreasing on $\left(%s;\ +\infty\right)$"
                    % (_xx6(xi), _xx6(xi)))
            nhieu = [_ml(3, r"The function is decreasing on $\left(-\infty;\ %s\right)$ and increasing on $\left(%s;\ +\infty\right)$"
                     % (_xx6(xi), _xx6(xi))),
                     _ml(4, r"The function is increasing on all of $\mathbb{R}$"),
                     _ml(4, r"The function is decreasing on all of $\mathbb{R}$"),
                     _ml(2, r"The function is decreasing on $\left(-\infty;\ %s\right)$ and increasing on $\left(%s;\ +\infty\right)$"
                     % (_xx6(yi), _xx6(yi)))]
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
        nhieu = [_ml(1, r"$y = %s$" % _tam_thuc(-a, b, c)),
                 _ml(2, r"$y = %s$" % _tam_thuc(a, -b, c)),
                 _ml(1, r"$y = %s$" % _tam_thuc(-a, -b, -c)),
                 _ml(3, r"$y = %s$" % _tam_thuc(a, b, -c))]
        debai = (r"The parabola in the figure is the graph of which of the following functions?")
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
        nhieu = [_ml(5, "The function attains its %s value of $%s$ at $x = %s$"
                 % ("largest" if a > 0 else "smallest", _xx6(yi), _xx6(xi))),
                 _ml(1, "The function attains its %s value of $%s$ at $x = %s$"
                 % (cuc, _xx6(xi), _xx6(yi))),
                 _ml(5, "The function has no %s value" % cuc),
                 _ml(3, "The function attains its %s value of $%s$ at $x = %s$"
                 % (cuc, _xx6(yi), _xx6(x1)))]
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
            _xx6(y0), [_ml(6, _xx6(h)), _ml(6, _xx6(h - y0)), _xx6(y0 * 2), _xx6(x0)],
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

        hoi_a = r"Write the formula of the function representing the shape of the gate."
        giai_a = (r"The gate meets the x-axis at $x = 0$ and $x = %d$, so it has the form $y = ax\left(x - %d\right)$." % (L, L) +
                  "\\\\\nThe vertex is in the middle, at $x = %s$, and is $%d$ m high, so"
                  % (_xx6(L / 2.0), h) +
                  "\\\\\n"
                  r"$a\cdot %s\cdot\left(%s - %d\right) = %d "
                  r"\Rightarrow a = %s$."
                  % (_xx6(L / 2.0), _xx6(L / 2.0), L, h, _xx6(a, 4)) +
                  "\\\\\nHence $y = %s\\,x\\left(x - %d\\right)$." % (_xx6(a, 4), L))

        hoi_b = ("Find the height of the gate at the point $%d$ m from the left foot of the gate." % x0)
        giai_b = (r"Substitute $x = %d$: $y = %s\cdot %d\cdot\left(%d - %d\right) "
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
        nhieu = [_ml(7, r"$f(x) = %dx %s %d$" % (a, "+" if c >= 0 else "-", abs(c))),
                 _ml(7, r"$f(x) = %dx^3 %s %d$" % (a, "+" if c >= 0 else "-",
                                            abs(c))),
                 _ml(7, r"$f(x) = \dfrac{%d}{x} %s %d$"
                 % (a, "+" if c >= 0 else "-", abs(c))),
                 _ml(7, r"$f(x) = %s$" % (("%d" % c) if c else "5"))]
        debai = (r"Which of the following expressions is a \textbf{quadratic trinomial}?")
        giai = ("A quadratic trinomial (in one variable) is an expression of the form $f(x) = ax^2 + bx + c$ with $a \\ne 0$.\\\\\nOnly $f(x) = %s$ has exactly that form, with $a = %d \\ne 0$."
                % (_tam_thuc(a, b, c), a) +
                "\\\\\nThe other expressions do not have that form, so they are not quadratic trinomials.")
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
        # SUA 14/12/2026: "+"/"-" chỉ dành cho BẢNG xét dấu; trong lời văn phải là "<"/">"
        # (bản cũ in "f(x) - 0" thay vì "f(x) < 0").
        ngoai = ">" if a > 0 else "<"
        trong = "<" if a > 0 else ">"
        dung = (r"$f(x) %s 0$ when $x \in \left(%s;\ %s\right)$ and $f(x) %s 0$ when $x$ is outside the interval $\left[%s;\ %s\right]$"
                % (trong, _xx6(x1), _xx6(x2), ngoai, _xx6(x1), _xx6(x2)))
        nhieu = [_ml(3, r"$f(x) %s 0$ when $x \in \left(%s;\ %s\right)$ and $f(x) %s 0$ when $x$ is outside the interval $\left[%s;\ %s\right]$"
                 % (ngoai, _xx6(x1), _xx6(x2), trong, _xx6(x1), _xx6(x2))),
                 _ml(5, r"$f(x) %s 0$ for all $x \in \mathbb{R}$" % ngoai),
                 _ml(5, r"$f(x) %s 0$ for all $x \in \mathbb{R}$" % trong),
                 _ml(4, "$f(x) %s 0$ when $x < %s$ and $f(x) %s 0$ when $x > %s$"
                 % (trong, _xx6(x1), ngoai, _xx6(x2)))]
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
        nhieu = [_ml(3 if "mathbb" in t or "varnothing" in t else (2 if ("cup" in t) != trong_khoang else 1), t, True) for t in nhieu if t != dung]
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
                ("The sign $%s$ is \\textbf{strict}, so the two roots are \\textbf{not} in the solution set." % dau if mo else
                 "The sign $%s$ allows equality, so the two roots \\textbf{are} in the solution set." % dau) +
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
                                _ml(5, int(x2 - x1))],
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
        nhieu = [_ml(4 if "mathbb" in t else (2 if ("cup" in t) != trong_khoang else 3), t, True) for t in nhieu if t != dung]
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
        v0 = random.choice([20, 25, 30, 35, 40])
        # chọn mức h sao cho hai nghiệm đẹp
        t1 = random.choice([1, 2, 3])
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
            _xx6(khoang), [_ml(1, _xx6(t1)), _ml(1, _xx6(t2)), _ml(80, _xx6(t1 + t2)),
                           _xx6(v0 / 5.0)],
            buoc=lambda t: _xx6(khoang + t))]
        debai = ("A ball is thrown straight up. Suppose the height of the ball (in meters) after $t$ seconds is $h(t) = -5t^2 + %dt$. For how long is the ball higher than $%d$ m?" % (v0, h))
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
        t1 = random.choice([1, 2, 3])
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

        debai = ("A ball is thrown straight up. Suppose the height of the ball (in meters) after $t$ seconds is $h(t) = -5t^2 + %dt$." % v0)

        hoi_a = r"Find the maximum height the ball reaches."
        giai_a = ("$h(t)$ is a quadratic function with $a = -5 < 0$, so it attains its maximum at the vertex.\\\\\n$t = -\\dfrac{b}{2a} = -\\dfrac{%d}{2\\cdot\\left(-5\\right)} = %s$ (seconds)." % (v0, _xx6(t_dinh)) +
                  "\\\\\n"
                  r"$h\left(%s\right) = %s$ (m)."
                  % (_xx6(t_dinh), _xx6(h_max)))

        hoi_b = r"How long does it take for the ball to hit the ground?"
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
        nhieu = [_ml(1, r"$S = \left\{%s\right\}$" % ";\\ ".join("%d" % x
                                                          for x in hq)),
                 _ml(2, r"$S = \varnothing$"),
                 _ml(2, r"$S = \left\{%d\right\}$" % hq[-1]),
                 _ml(2, r"$S = \left\{%d\right\}$" % hq[0])]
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
        nhieu = _ba_nhieu6(kq, [_ml(1, sum(hq)), kq + 1, _ml(3, -kq)],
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
        nhieu = [_ml(1, r"$S = \left\{%s\right\}$" % ";\\ ".join("%d" % x
                                                          for x in hq)),
                 _ml(2, r"$S = \varnothing$"),
                 _ml(2, r"$S = \left\{%d\right\}$" % hq[-1]),
                 _ml(2, r"$S = \left\{%d\right\}$" % hq[0])]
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
        nhieu = _ba_nhieu6(kq, [_ml(1, len(hq)), _ml(2, 0), kq + 2],
                           buoc=lambda t: kq + t)
        cau += MC_SA_answer_const(debai, kq, nhieu, giai, 0, 0, 2)
    return cau


# =====================================================================
# CÂU ĐÚNG/SAI - bốn ý phải TĂNG DẦN mức độ NB, TH, VD, VDC
# =====================================================================

def _nd6(kho_dung, kho_sai, dung, sai, giai):
    """Thêm vào một ý: một phát biểu đúng và các phát biểu sai cùng khuôn (TF_A, TF_B)."""
    kho_dung.append((r"{\True %s}" % dung, "True. %s" % giai))
    kho_sai.extend((r"{%s}" % p, "False. %s" % giai) for p in sai)


def _nd6y(kho_dung, kho_sai, dung, sai, giai):
    """Như _nd6, dùng cho TF_C đến TF_F."""
    kho_dung.append(_T(dung, giai))
    kho_sai.extend(_F(p, giai) for p in sai)


def _ket_tf(de):
    """Câu dẫn của câu Đúng/Sai, có thể kèm một lời yêu cầu (lấy ngẫu nhiên)."""
    ket = mot_cach(r" || Determine whether each of the following statements is true or false. || Is each of the following statements true or false? || State whether each statement below is true or false. || Which of the following statements are true and which are false?")
    return de + (" " + ket if ket else "")


def L10_C6_TF_A_01(socau, socot=1):
    r"""Đúng/Sai - hàm số; hàm số bậc hai.

    Mỗi ý có kho 4 câu ĐÚNG và 4 câu SAI (>= 3 mỗi loại, cô Lan 01/10/2026);
    mỗi lần ra đề chọn ngẫu nhiên một câu cho từng ý.
    SUA 14/12/2026: nở kho từ 1 đúng + 1 sai lên 4 + 4; chặn các trường hợp
    câu "sai" vô tình đúng (đỉnh có hoành độ bằng tung độ, b = 0, c = 0).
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
        xi_n, yi_n = int(round(xi)), int(round(yi))
        cuc = "smallest" if a > 0 else "largest"
        ngc = "largest" if a > 0 else "smallest"
        lom = "upward" if a > 0 else "downward"
        lom_sai = "downward" if a > 0 else "upward"
        dau_a = ">" if a > 0 else "<"
        bien = "increasing" if a > 0 else "decreasing"
        bien_sai = "decreasing" if a > 0 else "increasing"
        d_ab = x2 - x1                              # AB
        dien_tich = d_ab * abs(yi_n) // 2           # diện tích tam giác IAB (nguyên)
        tong = x1 + x2
        tong_sai = -tong if tong != 0 else 1
        c_sai = a if a != c else c + 1
        f1 = a + b + c
        f1_sai = a + b - c if c != 0 else f1 + 1
        fm1 = a - b + c
        fm1_sai = f1 if b != 0 else fm1 + 1       # b != 0 thì a+b+c khác a-b+c
        debai = ("Given the function $y = f(x) = %s$." % _tam_thuc(a, b, c))

        # a) NB - nhắc lại tính chất, công thức
        ya_dung = [
            (r"{\True The domain of the function is $\mathbb{R}$}",
             "True. A quadratic function is a polynomial, so it is defined for every real number $x$."),
            ("{\\True The graph of the function is a parabola}",
             "True. The graph of a quadratic function $y = ax^2 + bx + c$ $(a \\ne 0)$ is a parabola."),
            ("{\\True The graph of the function opens %s}" % lom,
             "True. The coefficient $a = %d %s 0$, so the parabola opens %s."
             % (a, dau_a, lom)),
            ("{\\True The line $x = -\\dfrac{b}{2a}$ is the axis of symmetry of the graph}",
             "True. This is the equation of the axis of symmetry of the parabola $y = ax^2 + bx + c$."),
            ("{\\True This is a quadratic function}",
             "True. The function has the form $y = ax^2 + bx + c$ with $a = %d \\ne 0$." % a),
        ]
        ya_sai = [
            (_ml(6, "{This is a linear function}"),
             "False. The function contains $x^2$ with coefficient $a = %d \\ne 0$, so it is a quadratic function." % a),
            (_ml(3, "{The domain of the function is $\\mathbb{R}\\setminus\\left\\{0\\right\\}$}"),
             "False. There is no denominator and no root, so no values are excluded; the domain is $\\mathbb{R}$."),
            (_ml(6, "{The graph of the function is a straight line}"),
             "False. Since $a = %d \\ne 0$, this is a quadratic function; its graph is a parabola, not a line." % a),
            (_ml(1, "{The graph of the function opens %s}" % lom_sai),
             "False. Since $a = %d %s 0$, the parabola opens %s, not %s."
             % (a, dau_a, lom, lom_sai)),
        ]
        if b != 0:
            ya_sai.append(
                ("{The line $x = \\dfrac{b}{2a}$ is the axis of symmetry of the graph}",
                 "False. The axis of symmetry is $x = -\\dfrac{b}{2a}$ (with a minus sign)."))
        else:
            ya_sai.append(
                ("{The x-axis is the axis of symmetry of the graph}",
                 "False. The axis of symmetry of the parabola is the line $x = -\\dfrac{b}{2a}$, not the x-axis."))

        # b) TH - thay số vào đúng một công thức
        yb_dung = [
            (r"{\True The vertex of the parabola is $I\left(%s;\ %s\right)$}"
             % (_xx6(xi), _xx6(yi)),
             "True. $x_I = -\\dfrac{b}{2a} = -\\dfrac{%d}{2\\cdot %d} = %s$ and $y_I = f\\left(%s\\right) = %s$."
             % (b, a, _xx6(xi), _xx6(xi), _xx6(yi))),
            ("{\\True The axis of symmetry of the graph is the line $x = %s$}"
             % _xx6(xi),
             "True. The axis of symmetry passes through the vertex: $x = -\\dfrac{b}{2a} = %s$."
             % _xx6(xi)),
            ("{\\True The graph meets the y-axis at the point $\\left(0;\\ %d\\right)$}" % c,
             "True. Setting $x = 0$ gives $y = f(0) = %d$." % c),
            ("{\\True The point $M\\left(1;\\ %d\\right)$ lies on the graph of the function}" % f1,
             "True. $f(1) = a + b + c = %d$." % f1),
            ("{\\True The value of the function at $x = -1$ is $%d$}" % fm1,
             "True. $f(-1) = a - b + c = %d$." % fm1),
        ]
        yb_sai = [
            (_ml(2, (r"{The vertex of the parabola is $I\left(%s;\ %s\right)$}"
              % (_xx6(yi), _xx6(xi))) if xi_n != yi_n else
             (r"{The vertex of the parabola is $I\left(%s;\ %s\right)$}"
              % (_xx6(xi), _xx6(yi + 1)))),
             ("False. The two coordinates are swapped: the vertex is $I\\left(%s;\\ %s\\right)$." % (_xx6(xi), _xx6(yi)))
             if xi_n != yi_n else
             ("False. The y-coordinate of the vertex is $y_I = f\\left(%s\\right) = %s$."
              % (_xx6(xi), _xx6(yi)))),
            (_ml(1, ("{The axis of symmetry of the graph is the line $x = %s$}" % _xx6(-xi))
             if xi_n != 0 else
             "{The axis of symmetry of the graph is the x-axis}"),
             ("False. The axis of symmetry is $x = -\\dfrac{b}{2a} = %s$; the sign must not be changed."
              % _xx6(xi)) if xi_n != 0 else
             "False. The axis of symmetry is $x = -\\dfrac{b}{2a} = 0$, that is, the y-axis."),
            (_ml(5, "{The graph meets the y-axis at the point $\\left(0;\\ %d\\right)$}" % c_sai),
             "False. Setting $x = 0$ gives $y = f(0) = %d$, not $%d$."
             % (c, c_sai)),
            (_ml(80, "{The point $M\\left(1;\\ %d\\right)$ lies on the graph of the function}" % f1_sai),
             "False. $f(1) = a + b + c = %d$, not $%d$." % (f1, f1_sai)),
            (_ml(80, "{The value of the function at $x = -1$ is $%d$}" % fm1_sai),
             "False. $f(-1) = a - b + c = %d$, not $%d$." % (fm1, fm1_sai)),
        ]

        # c) VD - phải dùng đỉnh, chiều bề lõm
        yc_dung = [
            (r"{\True The function attains its %s value of $%s$}" % (cuc, _xx6(yi)),
             "True. Since $a = %d %s 0$, the parabola opens %s, so the function attains its %s value at the vertex, equal to $y_I = %s$."
             % (a, dau_a, lom, cuc, _xx6(yi))),
            ("{\\True The function is %s on the interval $\\left(%s;\\ +\\infty\\right)$}"
             % (bien, _xx6(xi)),
             "True. Since $a = %d %s 0$, the function is %s on the interval $\\left(%s;\\ +\\infty\\right)$ (to the right of the vertex)."
             % (a, dau_a, bien, _xx6(xi))),
            ("{\\True The range of the function is $%s$}"
             % (r"\left[%s;\ +\infty\right)" % _xx6(yi) if a > 0
                else r"\left(-\infty;\ %s\right]" % _xx6(yi)),
             "True. The function attains its %s value, $%s$, at the vertex, so the range is $%s$."
             % (cuc, _xx6(yi),
                r"\left[%s;\ +\infty\right)" % _xx6(yi) if a > 0
                else r"\left(-\infty;\ %s\right]" % _xx6(yi))),
            (r"{\True $f\left(%s\right) = f\left(%s\right)$}"
             % (_xx6(xi + 1), _xx6(xi - 1)),
             "True. The points $x = %s$ and $x = %s$ are symmetric about the axis of symmetry $x = %s$, so $f$ takes the same value at both."
             % (_xx6(xi + 1), _xx6(xi - 1), _xx6(xi))),
            ("{\\True For every $x$ we have $f(x) %s %s$}"
             % (r"\ge" if a > 0 else r"\le", _xx6(yi)),
             "True. The %s value of the function is $%s$, so $f(x) %s %s$ for every $x$."
             % (cuc, _xx6(yi), r"\ge" if a > 0 else r"\le", _xx6(yi))),
        ]
        yc_sai = [
            (_ml(5, "{For every $x$ we have $f(x) %s %s$}"
             % (r"\le" if a > 0 else r"\ge", _xx6(yi))),
             "False. Since $a = %d %s 0$, $f(x) %s %s$ for every $x$; the given inequality is reversed." % (a, dau_a, r"\ge" if a > 0 else r"\le",
                                         _xx6(yi))),
            (_ml(5, "{The function attains its %s value of $%s$}" % (ngc, _xx6(yi))),
             "False. With $a = %d %s 0$, the function has only a %s value and has NO %s value." % (a, dau_a, cuc, ngc)),
            (_ml(4, "{The function is %s on the interval $\\left(%s;\\ +\\infty\\right)$}"
             % (bien_sai, _xx6(xi))),
             "False. Since $a = %d %s 0$, to the right of the vertex the function is %s, not %s." % (a, dau_a, bien, bien_sai)),
            (_ml(5, "{The range of the function is $%s$}"
             % (r"\left(-\infty;\ %s\right]" % _xx6(yi) if a > 0
                else r"\left[%s;\ +\infty\right)" % _xx6(yi))),
             "False. With $a = %d %s 0$, the function has only a %s value, $%s$, so the range is $%s$."
             % (a, dau_a, cuc, _xx6(yi),
                r"\left[%s;\ +\infty\right)" % _xx6(yi) if a > 0
                else r"\left(-\infty;\ %s\right]" % _xx6(yi))),
            (_ml(9, r"{$f\left(%s\right) > f\left(%s\right)$}"
             % (_xx6(xi + 1), _xx6(xi - 1))),
             "False. The points $x = %s$ and $x = %s$ are symmetric about the axis of symmetry $x = %s$, so $f\\left(%s\\right) = f\\left(%s\\right)$."
             % (_xx6(xi + 1), _xx6(xi - 1), _xx6(xi),
                _xx6(xi + 1), _xx6(xi - 1))),
        ]

        # d) VDC - phải tự nghĩ cách, nhiều bước
        yd_dung = [
            ("{\\True The graph of the function meets the x-axis at two points with x-coordinates $%s$ and $%s$}" % (_xx6(x1), _xx6(x2)),
             "True. The x-coordinates of the intersections with the x-axis are the roots of $f(x) = 0$.\\\\\nSolving $%s = 0$ gives $x = %s$ and $x = %s$."
             % (_tam_thuc(a, b, c), _xx6(x1), _xx6(x2)) +
             "\\\\\nCheck: the mean of the two roots is $%s$, exactly the x-coordinate of the vertex - consistent with the symmetry of the parabola."
             % _xx6(xi)),
            ("{\\True Let $A$, $B$ be the two intersections of the graph with the x-axis; then $AB = %d$}" % d_ab,
             "True. The two intersections are $A\\left(%d;\\ 0\\right)$ and $B\\left(%d;\\ 0\\right)$.\\\\\nSo $AB = \\left|%d - \\left(%d\\right)\\right| = %d$."
             % (x1, x2, x2, x1, d_ab)),
            ("{\\True Let $I$ be the vertex and $A$, $B$ the two intersections of the graph with the x-axis; then triangle $IAB$ has area $%d$}"
             % dien_tich,
             "True. $AB = %d$ and the distance from $I\\left(%s;\\ %s\\right)$ to the x-axis is $\\left|%s\\right| = %d$.\\\\\nThe area is $S = \\dfrac{1}{2}\\cdot %d\\cdot %d = %d$."
             % (d_ab, _xx6(xi), _xx6(yi), _xx6(yi), abs(yi_n),
                d_ab, abs(yi_n), dien_tich)),
            ("{\\True The sum of the x-coordinates of the intersections of the graph with the x-axis is $%d$}" % tong,
             "True. By Vieta's formulas, $x_1 + x_2 = -\\dfrac{b}{a} = -\\dfrac{%d}{%d} = %d$." % (b, a, tong)),
            ("{\\True The equation $f(x) = %s$ has the double root $x = %s$}"
             % (_xx6(yi), _xx6(xi)),
             "True. $f(x) = %s$ is the equation for the intersections of the parabola with the line $y = %s$ through the vertex, so it has exactly one root $x = %s$." % (_xx6(yi), _xx6(yi), _xx6(xi))),
        ]
        yd_sai = [
            (_ml(10, "{The equation $f(x) = %s$ has two distinct roots}" % _xx6(yi)),
             "False. The line $y = %s$ passes through the vertex of the parabola, so there is only one common point and the equation has the double root $x = %s$."
             % (_xx6(yi), _xx6(xi))),
            (_ml(11, "{The graph of the function does not meet the x-axis}"),
             "False. $\\Delta = \\left(%d\\right)^2 - 4\\cdot %d\\cdot %d = %d > 0$, so the equation $f(x) = 0$ has two distinct roots and the graph meets the x-axis at two points." % (b, a, c, b * b - 4 * a * c)),
            (_ml(12, "{Let $A$, $B$ be the two intersections of the graph with the x-axis; then $AB = %d$}" % (d_ab // 2)),
             "False. The two intersections are $A\\left(%d;\\ 0\\right)$ and $B\\left(%d;\\ 0\\right)$, so $AB = %d$ (not half of it)."
             % (x1, x2, d_ab)),
            (_ml(13, "{Let $I$ be the vertex and $A$, $B$ the two intersections of the graph with the x-axis; then triangle $IAB$ has area $%d$}"
             % (d_ab * abs(yi_n))),
             "False. $S = \\dfrac{1}{2}\\cdot AB\\cdot d\\left(I,\\ Ox\\right) = \\dfrac{1}{2}\\cdot %d\\cdot %d = %d$ (the factor $\\dfrac{1}{2}$ was forgotten)." % (d_ab, abs(yi_n), dien_tich)),
            (_ml(80, "{The sum of the x-coordinates of the intersections of the graph with the x-axis is $%d$}" % tong_sai),
             "False. By Vieta's formulas, $x_1 + x_2 = -\\dfrac{b}{a} = %d$, not $%d$." % (tong, tong_sai)),
        ]
        # THÊM 29/12/2026 (cô Lan: mỗi ý nên có nhiều hơn 3 phát biểu đúng, 3 phát biểu sai)
        dau = 1 if a > 0 else -1
        ss1, ss2 = (">", "<") if a > 0 else ("<", ">")
        _nd6(ya_dung, ya_sai,
              mot_cach(r"The x-coordinate of the vertex of the graph is given by $x = -\dfrac{b}{2a}$ || The formula for the x-coordinate of the vertex of the parabola is $x = -\dfrac{b}{2a}$"),
              [_ml(4, mot_cach(r"The x-coordinate of the vertex of the graph is given by $x = -\dfrac{b}{a}$ || The formula for the x-coordinate of the vertex of the parabola is $x = -\dfrac{b}{a}$"))],
              r"The vertex of the parabola $y = ax^2 + bx + c$ has x-coordinate $-\dfrac{b}{2a}$.")
        _nd6(ya_dung, ya_sai,
              mot_cach(r"The constant term of the function is $%d$ || The function has constant term $c = %d$") % (c,),
              [_ml(8, mot_cach(r"The constant term of the function is $%d$ || The function has constant term $c = %d$") % (c_sai,))] if list(map(str, (c_sai,))) != list(map(str, (c,))) else [],
              r"The coefficients are $a = %d$, $b = %d$, $c = %d$." % (a, b, c,))
        _nd6(yb_dung, yb_sai,
              mot_cach(r"When $x = 2$, $f(x) = %d$ || We have $f(2) = %d$") % (4 * a + 2 * b + c,),
              [_ml(80, mot_cach(r"When $x = 2$, $f(x) = %d$ || We have $f(2) = %d$") % (4 * a - 2 * b + c,))] if list(map(str, (4 * a - 2 * b + c,))) != list(map(str, (4 * a + 2 * b + c,))) else [],
              r"$f(2) = 4a + 2b + c = %d$." % (4 * a + 2 * b + c,))
        _nd6(yb_dung, yb_sai,
              mot_cach(r"The vertex of the graph is at a distance of $%d$ from the x-axis || The distance from the vertex of the parabola to the x-axis is $%d$") % (abs(yi_n),),
              [mot_cach(r"The vertex of the graph is at a distance of $%d$ from the x-axis || The distance from the vertex of the parabola to the x-axis is $%d$") % (abs(yi_n) + 1,)] if list(map(str, (abs(yi_n) + 1,))) != list(map(str, (abs(yi_n),))) else [],
              r"The y-coordinate of the vertex is $y_I = %s$, so the distance is $%d$." % (_xx6(yi), abs(yi_n),))
        _nd6(yc_dung, yc_sai,
              r"The function is %s on the interval $\left(-\infty;\ %s\right)$" % (bien_sai, _xx6(xi),),
              [_ml(4, r"The function is %s on the interval $\left(-\infty;\ %s\right)$" % (bien, _xx6(xi),))] if list(map(str, (bien, _xx6(xi),))) != list(map(str, (bien_sai, _xx6(xi),))) else [],
              r"Since $a = %d$, to the left of the vertex the function is %s." % (a, bien_sai,))
        _nd6(yc_dung, yc_sai,
              mot_cach(r"Comparing two values of the function, we get $f\left(%s\right) %s f\left(%s\right)$ || We have $f\left(%s\right) %s f\left(%s\right)$") % (_xx6(xi + 3), ss1, _xx6(xi + 1),),
              [_ml(9, mot_cach(r"Comparing two values of the function, we get $f\left(%s\right) %s f\left(%s\right)$ || We have $f\left(%s\right) %s f\left(%s\right)$") % (_xx6(xi + 3), ss2, _xx6(xi + 1),))] if list(map(str, (_xx6(xi + 3), ss2, _xx6(xi + 1),))) != list(map(str, (_xx6(xi + 3), ss1, _xx6(xi + 1),))) else [],
              r"Both points are to the right of the vertex, where the function is %s." % (bien,))
        _nd6(yd_dung, yd_sai,
              mot_cach(r"The line $y = %s$ meets the graph at two distinct points || The graph of the function and the line $y = %s$ have exactly two common points") % (_xx6(yi + dau),),
              [_ml(11, mot_cach(r"The line $y = %s$ meets the graph at two distinct points || The graph of the function and the line $y = %s$ have exactly two common points") % (_xx6(yi - dau),))] if list(map(str, (_xx6(yi - dau),))) != list(map(str, (_xx6(yi + dau),))) else [],
              r"The vertex has y-coordinate $%s$ and the parabola opens %s, so only the lines $y = m$ on the concave side of the vertex meet the graph at two points." % (_xx6(yi), lom,))
        _nd6(yd_dung, yd_sai,
              mot_cach(r"The product of the x-coordinates of the intersections of the graph with the x-axis is $%d$ || The graph meets the x-axis at two points whose x-coordinates have product $%d$") % (x1 * x2,),
              [_ml(80, mot_cach(r"The product of the x-coordinates of the intersections of the graph with the x-axis is $%d$ || The graph meets the x-axis at two points whose x-coordinates have product $%d$") % (-x1 * x2,))] if list(map(str, (-x1 * x2,))) != list(map(str, (x1 * x2,))) else [],
              r"By Vieta's theorem, $x_1x_2 = \dfrac{c}{a} = \dfrac{%d}{%d} = %d$." % (c, a, x1 * x2,))
        ds_abcd = (ya_dung + ya_sai, yb_dung + yb_sai,
                   yc_dung + yc_sai, yd_dung + yd_sai)
        cauTF += TF_baitoan_du(_ket_tf(debai), ds_abcd, 0, 0, socot)
    return cauTF


def L10_C6_TF_B_01(socau, socot=1):
    r"""Đúng/Sai - dấu tam thức bậc hai; bất phương trình bậc hai.

    Mỗi ý có kho >= 4 câu ĐÚNG và >= 4 câu SAI (>= 3 mỗi loại, cô Lan
    01/10/2026); mỗi lần ra đề chọn ngẫu nhiên một câu cho từng ý.
    SUA 14/12/2026: nở kho từ 1 đúng + 1 sai lên 5 + 5; chặn các trường hợp
    câu "sai" vô tình đúng (c = 0 làm b^2 + 4ac = b^2 - 4ac).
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
        delta_sai = (b * b + 4 * a * c) if c != 0 else -delta
        ngoai = "of the same sign as $a$"
        trong = "of the opposite sign to $a$"
        dau_a = ">" if a > 0 else "<"
        s1, s2 = _xx6(x1), _xx6(x2)
        xi = (x1 + x2) // 2
        tong, tich = x1 + x2, x1 * x2
        tong_sai = -tong if tong != 0 else 1
        tich_sai = -tich if tich != 0 else 1
        # Các tập nghiệm (x1 < x2)
        trong_mo = r"\left(%s;\ %s\right)" % (s1, s2)
        trong_dong = r"\left[%s;\ %s\right]" % (s1, s2)
        ngoai_mo = (r"\left(-\infty;\ %s\right) \cup \left(%s;\ +\infty\right)"
                    % (s1, s2))
        ngoai_dong = (r"\left(-\infty;\ %s\right] \cup \left[%s;\ +\infty\right)"
                      % (s1, s2))
        # f(x) < 0 | f(x) > 0 | f(x) <= 0 | f(x) >= 0
        S_lt = trong_mo if a > 0 else ngoai_mo
        S_gt = ngoai_mo if a > 0 else trong_mo
        S_le = trong_dong if a > 0 else ngoai_dong
        S_ge = ngoai_dong if a > 0 else trong_dong
        S_lt_sai = S_gt          # nhầm sang tập bù
        # Bất phương trình có tập nghiệm BỊ CHẶN: f<0 (a>0) hoặc f>0 (a<0)
        op = "<" if a > 0 else ">"
        op_le = r"\le" if a > 0 else r"\ge"
        N = x2 - x1 - 1                       # số nghiệm nguyên trong (x1; x2)
        debai = ("Given the quadratic trinomial $f(x) = %s$." % _tam_thuc(a, b, c))

        # a) NB - nhắc lại công thức, định lí
        ya_dung = [
            (r"{\True The discriminant of the trinomial is $\Delta = %d$}" % delta,
             "True. $\\Delta = b^2 - 4ac = \\left(%d\\right)^2 - 4\\cdot %d\\cdot\\left(%d\\right) = %d$." % (b, a, c, delta)),
            ("{\\True Since $\\Delta = %d > 0$, $f(x) = 0$ has two distinct roots}" % delta,
             "True. A quadratic equation with $\\Delta > 0$ has two distinct roots."),
            ("{\\True If $\\Delta < 0$, then $f(x)$ has the same sign as the coefficient $a$ for every $x \\in \\mathbb{R}$}",
             "True. A trinomial with no roots does not change sign and always has the same sign as $a$."),
            ("{\\True If $\\Delta = 0$, then $f(x)$ has the same sign as the coefficient $a$ for every $x \\ne -\\dfrac{b}{2a}$}",
             "True. A trinomial with the double root $x_0 = -\\dfrac{b}{2a}$ has the same sign as $a$ for every $x \\ne x_0$."),
            ("{\\True The coefficient $a$ of the trinomial is $%d$}" % a,
             "True. In $f(x) = %s$ the coefficient of $x^2$ is $a = %d$."
             % (_tam_thuc(a, b, c), a)),
        ]
        ya_sai = [
            (_ml(3, r"{The discriminant of the trinomial is $\Delta = %d$}" % delta_sai),
             "False. The formula is $b^2 - 4ac$, not $b^2 + 4ac$; the correct value is $%d$." % delta),
            (_ml(8, "{Since $\\Delta = %d > 0$, $f(x) = 0$ has a double root}" % delta),
             "False. A double root occurs only when $\\Delta = 0$; here $\\Delta > 0$, so there are two distinct roots."),
            (_ml(4, "{If $\\Delta < 0$, then $f(x)$ has the opposite sign to the coefficient $a$ for every $x \\in \\mathbb{R}$}"),
             "False. When $\\Delta < 0$ the trinomial always has the same sign as $a$."),
            (_ml(4, "{If $\\Delta = 0$, then $f(x)$ has the opposite sign to the coefficient $a$ for every $x \\ne -\\dfrac{b}{2a}$}"),
             "False. When $\\Delta = 0$ the trinomial has the same sign as $a$ for every $x \\ne -\\dfrac{b}{2a}$."),
            (_ml(1, "{The coefficient $a$ of the trinomial is $%d$}" % b if b != a else
             "{The coefficient $a$ of the trinomial is $%d$}" % (a + 1)),
             "False. $a$ is the coefficient of $x^2$, which is $%d$." % a),
        ]

        # b) TH - thay số vào đúng một quy tắc
        yb_dung = [
            (r"{\True The trinomial has two distinct roots $%s$ and $%s$}" % (s1, s2),
             "True. Since $\\Delta = %d > 0$ there are two distinct roots; solving gives $x = %s$ and $x = %s$." % (delta, s1, s2)),
            ("{\\True The sum of the two roots of the trinomial is $%d$}" % tong,
             "True. By Vieta's formulas, $x_1 + x_2 = -\\dfrac{b}{a} = %d$."
             % tong),
            ("{\\True The product of the two roots of the trinomial is $%d$}" % tich,
             "True. By Vieta's formulas, $x_1 x_2 = \\dfrac{c}{a} = %d$." % tich),
            ("{\\True At $x = %s$, $f(x)$ has the same sign as $a$}" % _xx6(x2 + 1),
             "True. $x = %s$ lies outside the interval between the roots $\\left(%s;\\ %s\\right)$, so $f(x)$ has the same sign as $a$." % (_xx6(x2 + 1), s1, s2)),
            ("{\\True $x = %s$ is a root of the trinomial}" % s1,
             "True. Substituting $x = %s$ into $f(x)$ gives $0$." % s1),
        ]
        yb_sai = [
            (_ml(6, "{The trinomial has no roots}"),
             "False. $\\Delta = %d > 0$, so the trinomial has two distinct roots."
             % delta),
            (_ml(80, "{The sum of the two roots of the trinomial is $%d$}" % tong_sai),
             "False. By Vieta's formulas, $x_1 + x_2 = -\\dfrac{b}{a} = %d$, not $%d$." % (tong, tong_sai)),
            (_ml(80, "{The product of the two roots of the trinomial is $%d$}" % tich_sai),
             "False. By Vieta's formulas, $x_1 x_2 = \\dfrac{c}{a} = %d$, not $%d$." % (tich, tich_sai)),
            (_ml(3, "{At $x = %s$, $f(x)$ has the same sign as $a$}" % _xx6(x1 + 1)),
             "False. $x = %s$ lies in the interval between the roots $\\left(%s;\\ %s\\right)$, so $f(x)$ has the opposite sign to $a$." % (_xx6(x1 + 1), s1, s2)),
            (_ml(6, "{$x = %s$ is a root of the trinomial}" % _xx6(x1 - 1)),
             "False. The two roots of the trinomial are $%s$ and $%s$; $%s$ is not one of them."
             % (s1, s2, _xx6(x1 - 1))),
        ]

        # c) VD - phải dùng quy tắc dấu, có kết quả ý trước
        yc_dung = [
            (r"{\True $f(x)$ is %s when $x$ lies between the two roots}" % trong,
             "True. When a trinomial has two distinct roots, $f(x)$ has the opposite sign to $a$ BETWEEN the two roots and the same sign as $a$ OUTSIDE the two roots.\\\\\nHere $a = %d$, so on $\\left(%s;\\ %s\\right)$ $f(x)$ is %s." % (a, s1, s2, trong)),
            (r"{\True $f\left(%s\right)$ is %s}" % (_xx6(xi), trong),
             "True. $x = %s$ lies between the two roots $%s$ and $%s$, so $f(x)$ is %s."
             % (_xx6(xi), s1, s2, trong)),
            ("{\\True The inequality $f(x) %s 0$ has exactly $%d$ integer solutions}"
             % (op, N),
             "True. The solution set is $%s$; the integers in this set are $%s, \\dots, %s$, a total of $%d$." % (trong_mo, _xx6(x1 + 1),
                                                  _xx6(x2 - 1), N)),
            ("{\\True The inequality $f(x) %s 0$ has exactly $%d$ integer solutions}" % (op_le, N + 2),
             "True. The solution set is $%s$ (both endpoints included); it contains the integers from $%s$ to $%s$, that is, $%d$ integers."
             % (trong_dong, s1, s2, N + 2)),
            ("{\\True The solution set of the inequality $f(x) %s 0$ is different from that of $f(x) %s 0$}" % (op, op_le),
             "True. The two solution sets differ exactly in the two endpoints $%s$ and $%s$, because $f\\left(%s\\right) = f\\left(%s\\right) = 0$."
             % (s1, s2, s1, s2)),
        ]
        yc_sai = [
            (_ml(1, "{$f(x)$ is %s when $x$ lies between the two roots}" % ngoai),
             "False. Between the two roots $f(x)$ is %s, and only outside the two roots is it %s." % (trong, ngoai)),
            (_ml(1, r"{$f\left(%s\right)$ is %s}" % (_xx6(xi), ngoai)),
             "False. $x = %s$ lies between the two roots $%s$ and $%s$, so $f(x)$ is %s."
             % (_xx6(xi), s1, s2, trong)),
            (_ml(2, "{The inequality $f(x) %s 0$ has exactly $%d$ integer solutions}"
             % (op, N + 2)),
             "False. The sign $%s$ excludes the two endpoints, so there are only $%d$ integers in the interval $%s$." % (op, N, trong_mo)),
            (_ml(2, "{The inequality $f(x) %s 0$ has exactly $%d$ integer solutions}"
             % (op_le, N)),
             "False. The sign $%s$ includes both endpoints $%s$ and $%s$, so there are $%d$ integers, not $%d$." % (op_le, s1, s2, N + 2, N)),
            (_ml(2, "{The inequalities $f(x) %s 0$ and $f(x) %s 0$ have the same solution set}" % (op, op_le)),
             "False. The solution set of $f(x) %s 0$ also includes the two endpoints $%s$ and $%s$, the roots of $f(x) = 0$." % (op_le, s1, s2)),
        ]

        # d) VDC - phải tự lập luận, nhiều bước
        yd_dung = [
            ("{\\True The solution set of the inequality $f(x) < 0$ is $%s$}"
             % S_lt,
             "True. We determine the sign of $f(x)$ by the sign rule for quadratic trinomials.\\\\\nWith $a = %d %s 0$, the trinomial is %s between the two roots and %s outside them."
             % (a, dau_a, "negative" if a > 0 else "positive",
                "positive" if a > 0 else "negative") +
             "\\\\\nTherefore $f(x) < 0$ when $x \\in %s$." % S_lt),
            ("{\\True The solution set of the inequality $f(x) \\ge 0$ is $%s$}"
             % S_ge,
             "True. With $a = %d %s 0$, $f(x) \\ge 0$ when $x$ is %s the two roots, endpoints included (since $f(x) = 0$ there); the solution set is $%s$." % (a, dau_a, "outside" if a > 0 else "between", S_ge)),
            ("{\\True The solution set of the inequality $f(x) > 0$ is $%s$}"
             % S_gt,
             "True. With $a = %d %s 0$, $f(x) > 0$ when $x$ is %s the two roots, endpoints excluded; the solution set is $%s$."
             % (a, dau_a, "outside" if a > 0 else "between", S_gt)),
            ("{\\True The solution set of the inequality $f(x) \\le 0$ is $%s$}"
             % S_le,
             "True. With $a = %d %s 0$, $f(x) \\le 0$ when $x$ is %s the two roots, endpoints included; the solution set is $%s$."
             % (a, dau_a, "between" if a > 0 else "outside", S_le)),
            ("{\\True The inequality $f(x) \\ge 0$ does not hold for every $x \\in \\mathbb{R}$}",
             "True. $\\Delta = %d > 0$, so the trinomial changes sign, and for some $x$ the sign of $f(x)$ is opposite to that of $a$." % delta),
        ]
        yd_sai = [
            (_ml(3, "{The inequality $f(x) < 0$ has no solution}"),
             "False. The trinomial has two distinct roots, so it changes sign, and there is certainly an interval where $f(x) < 0$; the solution set is $%s$." % S_lt),
            (_ml(1, "{The solution set of the inequality $f(x) < 0$ is $%s$}"
             % S_lt_sai),
             "False. With $a = %d %s 0$, $f(x) < 0$ when $x \\in %s$; the given set is the solution set of $f(x) > 0$." % (a, dau_a, S_lt)),
            (_ml(2, "{The solution set of the inequality $f(x) \\ge 0$ is $%s$}"
             % (ngoai_mo if a > 0 else trong_mo)),
             "False. The inequality uses $\\ge$, so both endpoints $%s$ and $%s$ must be included; the correct solution set is $%s$." % (s1, s2, S_ge)),
            (_ml(2, "{The solution set of the inequality $f(x) \\le 0$ is $%s$}"
             % (trong_mo if a > 0 else ngoai_mo)),
             "False. The inequality uses $\\le$, so both endpoints $%s$ and $%s$ must be included; the correct solution set is $%s$." % (s1, s2, S_le)),
            (_ml(3, "{The inequality $f(x) \\ge 0$ holds for every $x \\in \\mathbb{R}$}"),
             "False. $\\Delta = %d > 0$, so the trinomial changes sign, and $f(x) \\ge 0$ cannot hold for every $x$." % delta),
        ]
        # THÊM 29/12/2026 (cô Lan: mỗi ý nên có nhiều hơn 3 phát biểu đúng, 3 phát biểu sai)
        yd6 = a * xi * xi + b * xi + c
        cuc6 = "smallest value" if a > 0 else "largest value"
        S6 = sum(range(x1 + 1, x2))
        gg1, gg2 = (">", "<") if a > 0 else ("<", ">")
        _nd6(ya_dung, ya_sai,
              mot_cach(r"The coefficient $b$ of the trinomial is $%d$ || The given trinomial has $b = %d$") % (b,),
              [_ml(2, mot_cach(r"The coefficient $b$ of the trinomial is $%d$ || The given trinomial has $b = %d$") % (-b,))] if list(map(str, (-b,))) != list(map(str, (b,))) else [],
              r"The coefficient of $x$ is $%d$." % (b,))
        _nd6(ya_dung, ya_sai,
              mot_cach(r"The constant term of the trinomial is $%d$ || The given trinomial has $c = %d$") % (c,),
              [_ml(2, mot_cach(r"The constant term of the trinomial is $%d$ || The given trinomial has $c = %d$") % (-c,))] if list(map(str, (-c,))) != list(map(str, (c,))) else [],
              r"The term without $x$ is $%d$." % (c,))
        _nd6(yb_dung, yb_sai,
              mot_cach(r"The value of the trinomial at $x = %s$ is $0$ || When $x = %s$, $f(x) = 0$") % (s2,),
              [_ml(6, mot_cach(r"The value of the trinomial at $x = %s$ is $0$ || When $x = %s$, $f(x) = 0$") % (_xx6(x2 + 1),))] if list(map(str, (_xx6(x2 + 1),))) != list(map(str, (s2,))) else [],
              r"The trinomial is $0$ only at $x = %s$ and $x = %s$." % (s1, s2,))
        _nd6(yb_dung, yb_sai,
              mot_cach(r"The larger root of the trinomial exceeds the smaller root by $%d$ || The difference between the larger and the smaller root of the trinomial is $%d$") % (x2 - x1,),
              [_ml(1, mot_cach(r"The larger root of the trinomial exceeds the smaller root by $%d$ || The difference between the larger and the smaller root of the trinomial is $%d$") % (x2 - x1 + 1,))] if list(map(str, (x2 - x1 + 1,))) != list(map(str, (x2 - x1,))) else [],
              r"The two roots are $%s$ and $%s$, so the difference is $%d$." % (s1, s2, x2 - x1,))
        _nd6(yc_dung, yc_sai,
              mot_cach(r"For all $x > %s$, $f(x)$ has the same sign as $a$ || When $x > %s$, the value $f(x)$ always has the same sign as $a$") % (s2,),
              [_ml(1, mot_cach(r"For all $x > %s$, $f(x)$ has the same sign as $a$ || When $x > %s$, the value $f(x)$ always has the same sign as $a$") % (s1,))] if list(map(str, (s1,))) != list(map(str, (s2,))) else [],
              r"$f(x)$ has the same sign as $a$ when $x < %s$ or $x > %s$, and the opposite sign to $a$ when $%s < x < %s$." % (s1, s2, s1, s2,))
        _nd6(yc_dung, yc_sai,
              mot_cach(r"The sum of the integer solutions of the inequality $f(x) %s 0$ is $%d$ || Adding all the integer solutions of the inequality $f(x) %s 0$ gives $%d$") % (op, S6,),
              [mot_cach(r"The sum of the integer solutions of the inequality $f(x) %s 0$ is $%d$ || Adding all the integer solutions of the inequality $f(x) %s 0$ gives $%d$") % (op, S6 + 1,)] if list(map(str, (op, S6 + 1,))) != list(map(str, (op, S6,))) else [],
              r"The solution set is $%s$; the sum of the integers in this interval is $%d$." % (trong_mo, S6,))
        _nd6(yd_dung, yd_sai,
              mot_cach(r"The equation $f(x) = m$ has two distinct solutions if and only if $m %s %d$ || The condition for the equation $f(x) = m$ to have two distinct solutions is $m %s %d$") % (gg1, yd6,),
              [_ml(6, mot_cach(r"The equation $f(x) = m$ has two distinct solutions if and only if $m %s %d$ || The condition for the equation $f(x) = m$ to have two distinct solutions is $m %s %d$") % (gg2, yd6,))] if list(map(str, (gg2, yd6,))) != list(map(str, (gg1, yd6,))) else [],
              r"The equation can be written as $f(x) - m = 0$; its discriminant is positive if and only if $m %s %d$." % (gg1, yd6,))
        _nd6(yd_dung, yd_sai,
              r"The %s of $f(x)$ on the closed interval $%s$ is $%d$" % (cuc6, trong_dong, yd6,),
              [r"The %s of $f(x)$ on the closed interval $%s$ is $%d$" % (cuc6, trong_dong, 0,)] if list(map(str, (cuc6, trong_dong, 0,))) != list(map(str, (cuc6, trong_dong, yd6,))) else [],
              r"The x-coordinate $x = %d$ of the vertex belongs to that interval and $f\left(%d\right) = %d$; at the two endpoints $f(x) = 0$." % (xi, xi, yd6,))
        ds_abcd = (ya_dung + ya_sai, yb_dung + yb_sai,
                   yc_dung + yc_sai, yd_dung + yd_sai)
        cauTF += TF_baitoan_du(_ket_tf(debai), ds_abcd, 0, 0, socot)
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
        nhieu = [gan_ma.noi(v, _nghin6(v)) for v in _ba_nhieu6(kq, [_ml(1, tron * 1000 + tong_phut * them), _ml(2, tron * 1000),
                                                    _ml(3, vuot * them)], buoc=lambda t: kq + 1000 * t)]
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
        nhieu = _ba_nhieu6(_xx6(y0), [_ml(6, _xx6(h)), _ml(6, _xx6(h - y0)), _xx6(y0 * 2)],
                           buoc=lambda t: _xx6(y0 + t / 2.0))
        cau += MC_SA_answer_text(debai, _xx6(y0), nhieu, giai, 0, 0, 2)
    return cau


def L10_C6_B17_VD103_SA_A_01(socau):
    """Trả lời ngắn: khoảng thời gian vật cao hơn một mức cho trước."""
    gt = []
    while len(gt) < socau:
        v0 = random.choice([20, 25, 30, 35, 40])
        t1 = random.choice([1, 2, 3])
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
                "\\\\\nThe trinomial has two roots $t = %d$, $t = %d$; the coefficient $a = -5 < 0$, so the trinomial is positive between the two roots."
                % (t1, t2) +
                "\\\\\n$t \\in \\left(%d;\\ %d\\right)$, of length $%d - %d = %d$ (seconds)."
                % (t1, t2, t2, t1, kq))
        nhieu = _ba_nhieu6(kq, [_ml(1, t1), _ml(1, t2), _ml(80, t1 + t2), int(v0 / 5)],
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


# ======================================================================
# CLAUDE THEM 14/12/2026 - co Lan duyet lai.
# Kiem tra chuong 6 lop 10 theo yeu cau cua co: (1) moi dang MC co ban SA
# tuong dong (cung chu, cung "Dang"); (2) dung/sai moi y >= 3 dung, >= 3 sai;
# (3) cau dung YCCD. Phan nay bo sung cac ban SA con thieu va sua loi in.
# ======================================================================

@sa_bon_ki_tu
def L10_C6_B15_TH088_SA_A_01(socau):
    r"""Cách cho hàm số bằng công thức: tính f(x0) - trả lời ngắn (cặp với TH088_MC_A)."""
    gt = []
    while len(gt) < socau:
        a = random.randint(2, 6)
        b = random.randint(-8, 8)
        x0 = random.randint(-4, 5)
        if (a, b, x0) not in gt:
            gt.append((a, b, x0))

    cau = ""
    for a, b, x0 in gt:
        kq = a * x0 * x0 + b
        debai = ("A function is given by the formula $f(x) = %s$. Find $f\\left(%d\\right)$." % (_tam_thuc(a, 0, b), x0))
        giai = ("Substitute $x = %d$ into the formula:" % x0 +
                "\\\\\n"
                r"$f\left(%d\right) = %d\cdot\left(%d\right)^2 %s %d = "
                r"%d\cdot %d %s %d = %d$."
                % (x0, a, x0, "+" if b >= 0 else "-", abs(b),
                   a, x0 * x0, "+" if b >= 0 else "-", abs(b), kq) +
                "\\\\\nNote that you must square \\textbf{first} and then multiply by the coefficient.")
        nhieu = _ba_nhieu6(kq, [a * x0 + b, (a * x0) ** 2 + b,
                                a * x0 * x0 - b, -kq],
                           buoc=lambda t: kq + 3 * t,
                           ma={a * x0 + b: 1, (a * x0) ** 2 + b: 2,
                               a * x0 * x0 - b: 3, -kq: 4})
        cau += MC_SA_answer_const(debai, kq, nhieu, giai, 0, 0, 2)
    return cau


@sa_bon_ki_tu
def L10_C6_B15_TH090_SA_A_01(socau):
    r"""Đọc khoảng đồng biến, nghịch biến từ ĐỒ THỊ - trả lời ngắn (cặp với TH090_MC_A).

    Hỏi TỔNG ĐỘ DÀI các khoảng đồng biến (hoặc nghịch biến); khoảng cách
    giữa các điểm gãy được sinh ngẫu nhiên (1 hoặc 2 đơn vị) nên đáp số
    không đoán được.
    """
    gt = []
    while len(gt) < socau:
        xs = [random.randint(-4, -3)]
        for _ in range(4):
            xs.append(xs[-1] + random.randint(1, 2))
        len_truoc = random.choice([True, False])      # đoạn đầu đi lên?
        ys = [(random.randint(-3, -1) if (i % 2 == 0) == len_truoc
               else random.randint(1, 3)) for i in range(5)]
        v = tuple(zip(xs, ys))
        if v not in gt:
            gt.append(v)

    cau = ""
    for diem in gt:
        diem = list(diem)
        hinh = _hinh_gap_khuc(diem)
        hoi_tang = random.choice([True, False])
        cac_doan = []
        for i in range(4):
            (x1, y1), (x2, y2) = diem[i], diem[i + 1]
            cac_doan.append((x1, x2, y2 > y1))
        dai = [(x2 - x1) for x1, x2, tang in cac_doan if tang == hoi_tang]
        dai_kia = [(x2 - x1) for x1, x2, tang in cac_doan if tang != hoi_tang]
        kq = sum(dai)
        tuong = "increasing" if hoi_tang else "decreasing"
        debai = ("Given the graph of the function $y = f(x)$ defined on $\\left[%d;\\ %d\\right]$ as shown. Find the total length of the intervals on which the function is %s." % (diem[0][0], diem[-1][0],
                                                    tuong))
        khoang = "; ".join(r"$\left(%d;\ %d\right)$" % (x1, x2)
                           for x1, x2, tang in cac_doan if tang == hoi_tang)
        giai = ("A function is \\textbf{increasing} on an interval where the graph goes \\textbf{up} and \\textbf{decreasing} on an interval where the graph goes \\textbf{down} (from left to right).\\\\\nThe function is %s on the intervals: %s." % (tuong, khoang) +
                "\\\\\nThe total length is $%s = %d$."
                % (" + ".join(str(d) for d in dai), kq))
        nhieu = _ba_nhieu6(kq, [sum(dai_kia), len(dai), kq + sum(dai_kia)],
                           buoc=lambda t: kq + t,
                           ma={sum(dai_kia): 1, len(dai): 2, kq + sum(dai_kia): 3})
        cau += MC_SA_answer_const(debai, kq, nhieu, giai, hinh, 0, 2)
    return cau


@sa_bon_ki_tu
def L10_C6_B15_TH091_SA_A_01(socau):
    r"""Đọc giá trị lớn nhất, nhỏ nhất từ ĐỒ THỊ - trả lời ngắn (cặp với TH091_MC_A).

    SUA 14/12/2026: bản cũ của ID này là bài ĐẠI SỐ (tìm GTLN của hàm bậc hai
    trên đoạn), không phải đọc từ đồ thị như MC_A và như YCCĐ - đã chuyển
    thành TH091_SA_B (cùng MC_B), còn SA_A nay đọc từ đồ thị cho khớp MC_A.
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

    cau = ""
    for diem in gt:
        diem = list(diem)
        hinh = _hinh_gap_khuc(diem)
        ys = [p[1] for p in diem]
        xs = [p[0] for p in diem]
        lon, nho = max(ys), min(ys)
        x_lon = xs[ys.index(lon)]
        hoi_lon = random.choice([True, False])
        kq = lon if hoi_lon else nho
        nhieu = _ba_nhieu6(kq, [nho if hoi_lon else lon, x_lon, min(xs),
                                max(xs)], buoc=lambda t: kq + t,
                           ma={(nho if hoi_lon else lon): 1, x_lon: 2,
                               min(xs): 2, max(xs): 2})
        debai = (r"Given the graph of the function $y = f(x)$ defined on $\left[%d;\ %d\right]$ as shown. What is the %s value of the function on that interval?"
                 % (min(xs), max(xs), "largest" if hoi_lon else "smallest"))
        giai = ("The maximum (minimum) value of a function on an interval is the y-coordinate of the \\textbf{highest} (lowest) point on the graph over that interval.\\\\\nFrom the graph, the highest point has y-coordinate $%d$ and the lowest point has y-coordinate $%d$." % (lon, nho) +
                "\\\\\nSo the %s value equals $%d$." % ("largest" if hoi_lon
                                                    else "smallest", kq))
        cau += MC_SA_answer_const(debai, kq, nhieu, giai, hinh, 0, 2)
    return cau


def L10_C6_B15_TH091_MC_B_01(socau, dang=1):
    r"""Giá trị lớn nhất của hàm bậc hai trên một đoạn - trắc nghiệm (cặp với TH091_SA_B).

    NGOÀI YCCĐ (YCCĐ chỉ đọc từ đồ thị): luyện tập thêm, đã đánh dấu ngoai_yccd.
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
        xi, _yi = _dinh(a, b, c)
        cac_x = [xt, xp] + ([xi] if xt <= xi <= xp else [])
        cac_y = [a * t * t + b * t + c for t in cac_x]
        kq = max(cac_y)
        debai = (r"Given the function $y = %s$. Find the maximum value of the function on the interval $\left[%d;\ %d\right]$."
                 % (_tam_thuc(a, b, c), xt, xp))
        dong = [r"$f\left(%s\right) = %s$" % (_xx6(t), _xx6(y))
                for t, y in zip(cac_x, cac_y)]
        giai = (r"The vertex of the parabola has x-coordinate $x_I = -\dfrac{b}{2a} = %s$." % _xx6(xi) +
                "\\\\\n" +
                (r"The x-coordinate of the vertex \textbf{lies in} the interval, so we must consider both the vertex and the two endpoints."
                 if xt <= xi <= xp else
                 r"The x-coordinate of the vertex \textbf{does not lie in} the interval, so the function is monotonic on the interval and we only need the two endpoints.") +
                "\\\\\n" + ", ".join(dong) + "." +
                "\\\\\nHence the maximum value equals $%s$." % _xx6(kq))
        nhieu = _ba_nhieu6(
            _xx6(kq), [_xx6(min(cac_y)), _xx6(xi), _xx6(kq + 1)],
            buoc=lambda t: _xx6(kq + 2 * t),
            ma={_xx6(min(cac_y)): 1, _xx6(xi): 2},
            dinh_dang=lambda v: r"$%s$" % v)
        cau += MC_SA_answer_text(debai, r"$%s$" % _xx6(kq), nhieu, giai,
                                 0, 0, dang)
    return cau


@sa_bon_ki_tu
def L10_C6_B16_TH093_SA_A_01(socau):
    r"""Lập bảng giá trị của hàm số bậc hai - trả lời ngắn (cặp với TH093_MC_A)."""
    gt = []
    while len(gt) < socau:
        v = _bo_bac_hai_dep()
        if v is None or v in gt:
            continue
        gt.append(v)

    cau = ""
    for a, b, c, _x1, _x2 in gt:
        xi, _yi = _dinh(a, b, c)
        cac_x = [int(xi) - 2, int(xi) - 1, int(xi), int(xi) + 1, int(xi) + 2]
        cac_y = [a * t * t + b * t + c for t in cac_x]
        kq = sum(cac_y)
        debai = ("Given the function $y = %s$. Make a table of values of the function for $x$ equal to $%s$ in turn. What is the sum of the values of $y$ in the table?"
                 % (_tam_thuc(a, b, c), r";\ ".join(str(t) for t in cac_x)))
        dong = ["$f\\left(%d\\right) = %s$" % (t, _xx6(y))
                for t, y in zip(cac_x, cac_y)]
        giai = ("Substitute each value of $x$ in turn into the formula $y = %s$:" % _tam_thuc(a, b, c) +
                "\\\\\n" + "; ".join(dong) + "." +
                "\\\\\nThe sum of the values of $y$ is $%s = %d$."
                % (" + ".join("(%d)" % y if y < 0 else str(y)
                              for y in cac_y), kq))
        nhieu = _ba_nhieu6(kq, [-kq, sum(abs(y) for y in cac_y), kq + 1,
                                sum(a * t + b for t in cac_x)],
                           buoc=lambda t: kq + 2 * t,
                           ma={sum(a * t + b for t in cac_x): 1,
                               sum(abs(y) for y in cac_y): 2})
        cau += MC_SA_answer_const(debai, kq, nhieu, giai, 0, 0, 2)
    return cau


@sa_bon_ki_tu
def L10_C6_B16_TH094_SA_A_01(socau):
    r"""Lập bảng biến thiên của hàm số bậc hai - trả lời ngắn (cặp với TH094_MC_A).

    Không vẽ sẵn bảng biến thiên: học sinh phải tự lập (tìm đỉnh) rồi đọc
    khoảng đơn điệu, đúng YCCĐ "lập được bảng biến thiên".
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
        kq = int(xi)
        bien = "increasing" if a > 0 else "decreasing"
        debai = ("Make the variation table of the function $y = %s$. The function is %s on the interval $\\left(m;\\ +\\infty\\right)$ and %s on the interval $\\left(-\\infty;\\ m\\right)$. Find $m$."
                 % (_tam_thuc(a, b, c), bien,
                    "decreasing" if a > 0 else "increasing"))
        giai = ("The x-coordinate of the vertex is $x_I = -\\dfrac{b}{2a} = %d$." % kq +
                "\\\\\nSince $a = %d %s 0$, the function is %s on $\\left(%d;\\ +\\infty\\right)$ and %s on $\\left(-\\infty;\\ %d\\right)$."
                % (a, ">" if a > 0 else "<", bien, kq,
                   "decreasing" if a > 0 else "increasing", kq) +
                "\\\\\nSo $m = %d$." % kq)
        nhieu = _ba_nhieu6(kq, [-kq, int(yi), kq + 1, kq - 1],
                           buoc=lambda t: kq + 2 * t,
                           ma={-kq: 1, int(yi): 2})
        cau += MC_SA_answer_const(debai, kq, nhieu, giai, 0, 0, 2)
    return cau


@sa_bon_ki_tu
def L10_C6_B16_TH097_SA_A_01(socau):
    r"""Đọc tính chất của hàm số bậc hai từ ĐỒ THỊ - trả lời ngắn (cặp với TH097_MC_A)."""
    gt = []
    while len(gt) < socau:
        v = _bo_bac_hai_dep()
        if v is None or v in gt:
            continue
        gt.append(v)

    cau = ""
    for a, b, c, x1, x2 in gt:
        xi, yi = _dinh(a, b, c)
        hinh = _hinh_parabola(a, b, c)
        cuc = "smallest" if a > 0 else "largest"
        hoi_vi_tri = random.choice([True, False])
        kq = int(xi) if hoi_vi_tri else int(yi)
        debai = ("Given the graph of the function $y = %s$ as shown. The %s value of the function %s?"
                 % (_tam_thuc(a, b, c), cuc,
                    "is attained at which value of $x$" if hoi_vi_tri
                    else "is equal to what number"))
        giai = (r"The coefficient $a = %d %s 0$, so the parabola opens %s, hence the function attains its %s value at the \textbf{vertex}."
                % (a, ">" if a > 0 else "<",
                   "upward" if a > 0 else "downward", cuc) +
                "\\\\\nThe vertex is $I\\left(%s;\\ %s\\right)$, where $%s$ is the \\textbf{position} $x$ and $%s$ is the \\textbf{value} of the function." % (_xx6(xi), _xx6(yi), _xx6(xi), _xx6(yi)) +
                "\\\\\nSo the answer is $%d$." % kq)
        nhieu = _ba_nhieu6(kq, [int(yi) if hoi_vi_tri else int(xi), -kq,
                                x1, x2], buoc=lambda t: kq + t,
                           ma={(int(yi) if hoi_vi_tri else int(xi)): 1,
                               -kq: 2, x1: 3, x2: 3})
        cau += MC_SA_answer_const(debai, kq, nhieu, giai, hinh, 0, 2)
    return cau


@sa_bon_ki_tu
def L10_C6_B17_TH100_SA_A_01(socau):
    r"""Xét dấu của tam thức bậc hai - trả lời ngắn, CÓ BẢNG XÉT DẤU (cặp với TH100_MC_A)."""
    gt = []
    while len(gt) < socau:
        v = _bo_bac_hai_dep()
        if v is None or v in gt:
            continue
        gt.append(v)

    cau = ""
    for a, b, c, x1, x2 in gt:
        ngoai = "+" if a > 0 else "-"
        trong = "-" if a > 0 else "+"
        hinh = _hinh_bang_xet_dau(
            "f(x)", [r"-\infty", _xx6(x1), _xx6(x2), r"+\infty"],
            [ngoai, trong, ngoai])
        dau_hoi = "<" if a > 0 else ">"        # tập nghiệm là khoảng (x1; x2)
        kq = x2 - x1 - 1
        debai = ("Given the quadratic trinomial $f(x) = %s$ with the sign table shown. How many integers $x$ satisfy $f(x) %s 0$?" % (_tam_thuc(a, b, c), dau_hoi))
        giai = ("From the sign table, $f(x) %s 0$ when $x \\in \\left(%s;\\ %s\\right)$ (strict inequality, so the endpoints are not included)."
                % (dau_hoi, _xx6(x1), _xx6(x2)) +
                "\\\\\nThe integers in the interval are $%s$, a total of $%d$."
                % (r";\ ".join(str(v) for v in range(x1 + 1, x2 - 1 + 1)), kq))
        nhieu = _ba_nhieu6(kq, [kq + 1, kq + 2, kq - 1 if kq > 1 else kq + 3],
                           buoc=lambda t: kq + 3 + t, ma={kq + 1: 1, kq + 2: 2})
        cau += MC_SA_answer_const(debai, kq, nhieu, giai, hinh, 0, 2)
    return cau


@sa_bon_ki_tu
def L10_C6_B17_TH102_SA_A_01(socau):
    r"""Đọc tập nghiệm của bất phương trình bậc hai từ ĐỒ THỊ - trả lời ngắn (cặp với TH102_MC_A)."""
    gt = []
    while len(gt) < socau:
        v = _bo_bac_hai_dep()
        if v is None or v in gt:
            continue
        gt.append(v)

    cau = ""
    for a, b, c, x1, x2 in gt:
        hinh = _hinh_parabola(a, b, c)
        dau = "<" if a > 0 else ">"            # tập nghiệm là khoảng (x1; x2)
        phia = "below" if a > 0 else "above"
        kq = x2 - x1 - 1
        debai = ("Given the graph of the function $y = f(x) = %s$ as shown. Based on the graph, how many integer solutions does the inequality $f(x) %s 0$ have?" % (_tam_thuc(a, b, c), dau))
        giai = (r"$f(x) %s 0$ means the graph lies \textbf{%s} the x-axis." % (dau, phia) +
                "\\\\\nThe graph meets the x-axis at $x = %s$ and $x = %s$; the part %s the x-axis corresponds to $x \\in \\left(%s;\\ %s\\right)$ (strict inequality, so the two roots are not included)."
                % (_xx6(x1), _xx6(x2), phia, _xx6(x1), _xx6(x2)) +
                "\\\\\nThe integers in the interval are $%s$, a total of $%d$."
                % (r";\ ".join(str(v) for v in range(x1 + 1, x2 - 1 + 1)), kq))
        nhieu = _ba_nhieu6(kq, [kq + 1, kq + 2, kq - 1 if kq > 1 else kq + 3],
                           buoc=lambda t: kq + 3 + t, ma={kq + 1: 1, kq + 2: 2})
        cau += MC_SA_answer_const(debai, kq, nhieu, giai, hinh, 0, 2)
    return cau


# ======================================================================
# BÀI 15. HÀM SỐ - BỔ SUNG CÁCH HỎI (CLAUDE THEM 29/12/2026 - co Lan duyet lai).
# Trước đợt này mỗi dạng của Bài 15 chỉ có một hàm _01 nên đề hay lặp lại một kiểu câu.
#   Biến thể _02, _03: cùng dạng, khác cách cho / cách hỏi.
#   Dạng mới (chữ B): NB087_B tập giá trị từ đồ thị; NB089_B điểm thuộc đồ thị.
# Đặt TRƯỚC vòng bọc _lam_sach_latex để các hàm này cũng được làm sạch.
# ======================================================================
def _gap_khuc6(so_doan, buoc=(1, 2), y_max=4):
    """Đồ thị gấp khúc đổi chiều liên tiếp, so_doan đoạn, hoành độ cách nhau 1 hoặc 2.

    Các tung độ đôi một khác nhau nên điểm cao nhất, thấp nhất là duy nhất."""
    while True:
        xs = [random.randint(-4, -2)]
        for _ in range(so_doan):
            xs.append(xs[-1] + random.randint(*buoc))
        ys = random.sample(range(-3, y_max + 1), so_doan + 1)
        d = [ys[i + 1] - ys[i] for i in range(so_doan)]
        if all(d[i] * d[i + 1] < 0 for i in range(so_doan - 1)):
            return list(zip(xs, ys))


def _khoang6(a, b):
    return r"\left(%d;\ %d\right)" % (a, b)


def _hinh_nho6(net):
    """Hình nhỏ cho phương án: hệ trục và một đường (net: danh sách lệnh vẽ)."""
    return (r"\begin{tikzpicture}[>=stealth,x=0.55cm,y=0.55cm,line join=round]"
            r"\draw[->] (-2.6,0) -- (2.8,0) node[below]{\footnotesize $x$};"
            r"\draw[->] (0,-2.4) -- (0,2.7) node[left]{\footnotesize $y$};"
            r"\node[below left] at (0,0) {\footnotesize $O$};"
            + "".join(r"\draw[very thick,smooth] %s;" % n for n in net)
            + r"\end{tikzpicture}")


def L10_C6_B15_NB086_MC_A_02(socau, dang=1):
    r"""Nhận ra công thức cho (hoặc không cho) $y$ là hàm số của $x$."""
    cauTN, da_co = "", set()
    while len(da_co) < socau:
        a, b, c, k, r = (random.randint(2, 6), random.randint(1, 9), random.randint(2, 5),
                         random.randint(2, 9), random.randint(2, 6))
        la_ham = [_ml(98, r"$y = %dx + %d$" % (a, b)), _ml(98, r"$y = %dx^2$" % c), _ml(98, r"$y = \left|x\right| + %d$" % k),
                  _ml(98, r"$2x + y = %d$" % (b + 3)), _ml(98, r"$y = x^2 - %dx$" % a)]
        khong = [(_ml(1, r"$y^2 = %dx$" % c), c, r"$y^2 = %d$" % (c * c), "%d" % c),
                 (_ml(1, r"$x^2 + y^2 = %d$" % (r * r)), 0, r"$y^2 = %d$" % (r * r), "%d" % r),
                 (_ml(1, r"$\left|y\right| = x + %d$" % k), 0, r"$\left|y\right| = %d$" % k, "%d" % k),
                 (_ml(1, r"$x = y^2 - %d$" % (c * c)), 0, r"$y^2 = %d$" % (c * c), "%d" % c)]
        hoi_khong = random.choice([True, False])
        if hoi_khong:
            sai = random.choice(khong)
            dung, nhieu, vd = sai[0], random.sample(la_ham, 3), sai
            cau_hoi = "Which of the following formulas does \\textbf{not} define $y$ as a function of $x$?"
        else:
            chon = random.sample(khong, 3)
            dung, nhieu, vd = random.choice(la_ham), [t[0] for t in chon], chon[0]
            cau_hoi = "Which of the following formulas defines $y$ as a function of $x$?"
        if (dung, tuple(nhieu)) in da_co:
            continue
        da_co.add((dung, tuple(nhieu)))
        giai = ("$y$ is a function of $x$ when \\textbf{each} value of $x$ in the domain corresponds to \\textbf{exactly one} value of $y$.\\\\\nFor the formula %s, take $x = %d$; then %s, so $y = %s$ or $y = -%s$: one value of $x$ corresponds to \\textbf{two} values of $y$, so $y$ is not a function of $x$."
                % (vd[0], vd[1], vd[2], vd[3], vd[3]) + "\\\\\n")
        if hoi_khong:
            giai += "For the other three formulas, each value of $x$ gives exactly one value of $y$."
        else:
            giai += ("The formulas %s and %s do not define functions either, for a similar reason." % (nhieu[1], nhieu[2])
                     + "\\\\\nFor the formula %s, each value of $x$ gives exactly one value of $y$, so $y$ is a function of $x$." % dung)
        cauTN += MC_SA_answer_text(cau_hoi, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C6_B15_NB087_MC_A_02(socau, dang=1):
    r"""Tập xác định của hàm chỉ có MỘT điều kiện: căn bậc hai hoặc phân thức."""
    cauTN, da_co = "", set()
    while len(da_co) < socau:
        can = random.choice([True, False])
        a = random.choice([-3, -2, -1, 1, 2, 3, 4])
        r = random.choice([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5])
        tu = random.randint(1, 9)
        if (can, a, r) in da_co:
            continue
        da_co.add((can, a, r))
        bt = _tam_thuc_bac_nhat6(a, -a * r)
        tru_r = r"$D = \mathbb{R} \setminus \left\{%d\right\}$" % r
        phai, trai = r"$D = \left[%d;\ +\infty\right)$" % r, r"$D = \left(-\infty;\ %d\right]$" % r
        if can:
            ct = r"\sqrt{%s}" % bt
            dung, nguoc = (phai, trai) if a > 0 else (trai, phai)
            ho = (r"$D = \left(%d;\ +\infty\right)$" if a > 0 else r"$D = \left(-\infty;\ %d\right)$") % r
            nhieu = [_ml((92,94)[a<0], nguoc), _ml(1, ho), _ml(7, tru_r)]
            giai = ("The function is defined when the expression under the square root is nonnegative:\\\\\n$%s \\ge 0 \\Leftrightarrow x %s %d$." % (bt, r"\ge" if a > 0 else r"\le", r))
            if a < 0:
                giai += ("\\\\\n(Dividing both sides by the negative number $%d$ reverses the inequality.)" % a)
        else:
            ct = r"\dfrac{%d}{%s}" % (tu, bt)
            dung = tru_r
            nhieu = [_ml(80, r"$D = \mathbb{R} \setminus \left\{%d\right\}$" % (-r)),
                     _ml(7, r"$D = \left(%d;\ +\infty\right)$" % r), _ml(91, r"$D = \mathbb{R}$")]
            giai = ("The function is defined when the denominator is not $0$:\\\\\n$%s \\ne 0 \\Leftrightarrow x \\ne %d$." % (bt, r))
        giai += "\\\\\nSo %s." % dung
        cauTN += MC_SA_answer_text("The domain $D$ of the function $y = %s$ is" % ct, dung, nhieu, giai,
                                   0, 0, dang)
    return cauTN


def _tam_thuc_bac_nhat6(a, b):
    """ax + b viết gọn (a khác 0)."""
    s = {1: "x", -1: "-x"}.get(a, "%dx" % a)
    return s if b == 0 else "%s %s %d" % (s, "+" if b > 0 else "-", abs(b))


def L10_C6_B15_NB087_SA_A_02(socau):
    r"""Trả lời ngắn: tập xác định của $\sqrt{ax + b}$ là nửa khoảng, tìm đầu mút $m$."""
    cau, da_co = "", set()
    while len(da_co) < socau:
        a = random.choice([-5, -4, -3, -2, 2, 3, 4, 5])
        r = random.choice([v for v in range(-9, 13) if v != 0])
        if (a, r) in da_co:
            continue
        da_co.add((a, r))
        b = -a * r
        bt = _tam_thuc_bac_nhat6(a, b)
        tap = r"\left[m;\ +\infty\right)" if a > 0 else r"\left(-\infty;\ m\right]"
        debai = ("The domain of the function $y = \\sqrt{%s}$ is the interval $%s$. Find the number $m$." % (bt, tap))
        giai = ("The function is defined when the expression under the square root is nonnegative:\\\\\n$%s \\ge 0 \\Leftrightarrow x %s %d$." % (bt, r"\ge" if a > 0 else r"\le", r) + "\\\\\nThe domain is $%s$. So $m = %d$." % (tap.replace("m", str(r)), r))
        nhieu = _ba_nhieu6(r, [_ml(80, -r), b, _ml(82, -b)], buoc=lambda t, r=r: r + t)
        cau += MC_SA_answer_const(debai, r, nhieu, giai, 0, 0, 2)
    return cau


def _de_tap_gia_tri6():
    """Đồ thị gấp khúc 3 hoặc 4 đoạn; tập giá trị khác đoạn [x đầu; x cuối] và khác đoạn tạo bởi hai đầu mút."""
    while True:
        diem = _gap_khuc6(random.choice([3, 4]))
        xs, ys = [p[0] for p in diem], [p[1] for p in diem]
        m, M = min(ys), max(ys)
        if (m, M) != (xs[0], xs[-1]) and {m, M} != {ys[0], ys[-1]}:
            return diem, xs, ys, m, M


def _giai_tap_gia_tri6(m, M):
    return ("The range of the function consists of the y-coordinates of all points on the graph.\\\\\nThe lowest point of the graph has y-coordinate $%d$, the highest point has y-coordinate $%d$, and the graph is one unbroken line, so $y$ takes every value from $%d$ to $%d$." % (m, M, m, M) + "\\\\\nSo the range of the function is $\\left[%d;\\ %d\\right]$" % (m, M))


def L10_C6_B15_NB087_MC_B_01(socau, dang=1):
    r"""Đọc tập giá trị của hàm số từ đồ thị - có hình vẽ."""
    cauTN, da_co = "", set()
    while len(da_co) < socau:
        diem, xs, ys, m, M = _de_tap_gia_tri6()
        if tuple(diem) in da_co:
            continue
        da_co.add(tuple(diem))

        def doan(u, v):
            return r"$\left[%d;\ %d\right]$" % (min(u, v), max(u, v))
        nhieu = _ba_nhieu6(doan(m, M), [_ml(2, doan(xs[0], xs[-1])), _ml(4, doan(ys[0], ys[-1])), doan(0, M), doan(m, 0)],
                           buoc=lambda t, m=m, M=M: doan(m, M + t))
        debai = ("The function $y = f(x)$ is defined on $\\left[%d;\\ %d\\right]$ and has the graph shown. The range of the function is" % (xs[0], xs[-1]))
        giai = (_giai_tap_gia_tri6(m, M) + ".\\\\\nNote: $\\left[%d;\\ %d\\right]$ is the domain (read on the $Ox$ axis), not the range (read on the $Oy$ axis)." % (xs[0], xs[-1]))
        cauTN += MC_SA_answer_text(debai, doan(m, M), nhieu, giai, _hinh_gap_khuc(diem), 0, dang)
    return cauTN


def L10_C6_B15_NB087_SA_B_01(socau):
    r"""Trả lời ngắn: tập giá trị đọc từ đồ thị có bao nhiêu số nguyên."""
    cau, da_co = "", set()
    while len(da_co) < socau:
        diem, xs, ys, m, M = _de_tap_gia_tri6()
        if tuple(diem) in da_co:
            continue
        da_co.add(tuple(diem))
        kq = M - m + 1
        debai = ("The function $y = f(x)$ is defined on $\\left[%d;\\ %d\\right]$ and has the graph shown. How many integers are in the range of the function?" % (xs[0], xs[-1]))
        giai = (_giai_tap_gia_tri6(m, M) + ", which contains $%d$ integers: $%s$."
                % (kq, r";\ ".join(str(v) for v in range(m, M + 1))))
        nhieu = _ba_nhieu6(kq, [_ml(5, M - m), _ml(2, xs[-1] - xs[0] + 1), len(ys)], buoc=lambda t, kq=kq: kq + t)
        cau += MC_SA_answer_const(debai, kq, nhieu, giai, _hinh_gap_khuc(diem), 0, 2)
    return cau


def L10_C6_B15_NB089_MC_A_01(socau, dang=1):
    r"""Nhận ra hình nào là (không là) đồ thị của một hàm số - bốn phương án là bốn hình vẽ."""
    cauTN = ""
    for _ in range(socau):
        s = random.choice([1, -1])          # lật trên/dưới hoặc trái/phải
        h = random.choice([-0.5, 0, 0.5])   # dịch nhẹ để hình thay đổi
        la_ham = [
            [r"plot[domain=-1.6:1.6,samples=60] ({\x+%s},{%d*(1.5*\x*\x-1.8)})" % (_toa6(h), s)],
            [r"plot[domain=-1.75:1.75,samples=80] ({\x},{%d*(\x*\x*\x-2*\x)*0.95})" % s],
            ["(-2.2,%s) -- (%s,%s) -- (2.2,%s)" % (_toa6(s * 1.9), _toa6(h), _toa6(-s * 1.2), _toa6(s * 1.6))],
            ["(-2.2,%s) -- (2.2,%s)" % (_toa6(-s * 1.5), _toa6(s * 2))],
        ]
        khong = [
            [r"plot[domain=-1.9:1.9,samples=60] ({%d*(\x*\x-1.6)},{\x})" % s],
            [r"(%s,0.2) circle[radius=1.5]" % _toa6(h)],
            [r"plot[domain=-1.75:1.75,samples=80] ({%d*(\x*\x*\x-2*\x)*0.95},{\x})" % s],
            ["(%s,1.9) -- (%s,0) -- (%s,-1.9)" % (_toa6(s * 2), _toa6(-s * 1.4), _toa6(s * 2))],
        ]
        hoi_khong = random.choice([True, False])
        nhom_dung, nhom_nhieu = (khong, la_ham) if hoi_khong else (la_ham, khong)
        dung = _hinh_nho6(random.choice(nhom_dung))
        nhieu = [_ml(98 if hoi_khong else 3, _hinh_nho6(n), True) for n in random.sample(nhom_nhieu, 3)]
        debai = ("Which of the following figures is \\textbf{not} the graph of a function $y = f(x)$?" if hoi_khong else
                 "Which of the following figures is the graph of a function $y = f(x)$?")
        giai = ("Each value of $x$ in the domain corresponds to exactly one value of $y$, so every line parallel to or coinciding with the $Oy$ axis meets the graph of a function in \\textbf{at most one} point.\\\\\n")
        giai += ("In the chosen figure, some line parallel to the $Oy$ axis meets the curve in more than one point, so it is not the graph of a function. The other three figures are all graphs of functions."
                 if hoi_khong else
                 "Only the chosen figure satisfies this. In each of the other three figures, some line parallel to the $Oy$ axis meets the curve in more than one point.")
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def _ham_va_diem6():
    """Hàm bậc nhất hoặc bậc hai đơn giản: (chuỗi công thức, hàm tính, hàm viết phép thay số, hệ số tự do)."""
    a = random.choice([-3, -2, 2, 3])
    b = random.choice([v for v in range(-7, 8) if v != 0])
    duoi = "%s %d" % ("+" if b > 0 else "-", abs(b))
    if random.choice([True, False]):
        return ("%dx %s" % (a, duoi), lambda x: a * x + b,
                lambda x: r"%d\cdot %s %s" % (a, ("%d" if x >= 0 else r"\left(%d\right)") % x, duoi), b)
    return ("%dx^2 %s" % (a, duoi), lambda x: a * x * x + b,
            lambda x: r"%d\cdot %s^2 %s" % (a, ("%d" if x >= 0 else r"\left(%d\right)") % x, duoi), b)


def L10_C6_B15_NB089_MC_B_01(socau, dang=1):
    r"""Điểm nào thuộc đồ thị của hàm số cho bằng công thức."""
    cauTN, da_co = "", set()
    while len(da_co) < socau:
        ct, f, thay, b = _ham_va_diem6()
        xs = random.sample([-3, -2, -1, 1, 2, 3], 3)
        x0 = xs[0]
        y0 = f(x0)
        # nhiễu: đổi chỗ hoành độ và tung độ; quên cộng hệ số tự do; nhầm dấu hệ số tự do
        sai = [_ml(1, (y0, x0)), _ml(2, (xs[1], f(xs[1]) - b)), _ml(2, (xs[2], f(xs[2]) - 2 * b))]
        if f(y0) == x0 or (x0, y0) in sai or (ct, x0) in da_co:
            continue
        da_co.add((ct, x0))
        ten = r"$M\left(%d;\ %d\right)$", r"$N\left(%d;\ %d\right)$", r"$P\left(%d;\ %d\right)$", r"$Q\left(%d;\ %d\right)$"
        ten = random.sample(ten, 4)
        x1, y1 = sai[-1]
        debai = "Which of the following points lies on the graph of the function $y = %s$?" % ct
        giai = ("The point $\\left(x_0;\\ y_0\\right)$ lies on the graph of the function $y = f(x)$ if and only if $y_0 = f\\left(x_0\\right)$.\\\\\nSubstitute $x = %d$: $y = %s = %d$, so the point %s lies on the graph." % (x0, thay(x0), y0, ten[0] % (x0, y0))
                + "\\\\\nThe other three points do not satisfy this; for example, for $x = %d$ we have $y = %s = %d \\ne %d$."
                % (x1, thay(x1), f(x1), y1))
        cauTN += MC_SA_answer_text(debai, ten[0] % (x0, y0), [t % d for t, d in zip(ten[1:], sai)], giai,
                                   0, 0, dang)
    return cauTN


@sa_bon_ki_tu
def L10_C6_B15_NB089_SA_B_01(socau):
    r"""Trả lời ngắn: điểm $M(x_0; m)$ thuộc đồ thị, tìm $m$."""
    cau = ""
    for _ in range(socau):
        ct, f, thay, b = _ham_va_diem6()
        x0 = random.choice([-4, -3, -2, -1, 2, 3, 4])
        kq = f(x0)
        debai = "The point $M\\left(%d;\\ m\\right)$ lies on the graph of the function $y = %s$. Find $m$." % (x0, ct)
        giai = ("The point $M\\left(%d;\\ m\\right)$ lies on the graph, so $m$ is the value of the function at $x = %d$:" % (x0, x0)
                + "\\\\\n" r"$m = %s = %d$." % (thay(x0), kq))
        nhieu = _ba_nhieu6(kq, [_ml(80, -kq), _ml(80, f(-x0)), _ml(1, x0)], buoc=lambda t, kq=kq: kq + 2 * t)
        cau += MC_SA_answer_const(debai, kq, nhieu, giai, 0, 0, 2)
    return cau


def _de_bang6():
    """Hàm số cho bằng bảng năm cột: đề, đáp số, nhiễu, lời giải của câu f(u) + f(v)."""
    while True:
        X = sorted(random.sample(range(-4, 7), 5))
        Y = random.sample(range(-6, 10), 5)
        u, v = random.sample(range(5), 2)
        kq = Y[u] + Y[v]
        ung = [_ml(5, X[u] + X[v]), _ml(80, Y[u] - Y[v]), _ml(4, -kq)]
        if len(set(ung + [kq])) == 4:
            break
    bang = (r"\begin{center}" "\n" r"\begin{tabular}{|c|c|c|c|c|c|}\hline $x$ & %s \\\hline $y$ & %s \\\hline"
            r"\end{tabular}" "\n" r"\end{center}"
            % (" & ".join("$%d$" % t for t in X), " & ".join("$%d$" % t for t in Y)))
    debai = ("The function $y = f(x)$ is given by the following table:\n" + bang + "\nFind $f\\left(%d\\right) + f\\left(%d\\right)$." % (X[u], X[v]))
    y2 = ("%d" if Y[v] >= 0 else r"\left(%d\right)") % Y[v]
    giai = ("The value $f\\left(%d\\right)$ is the number in the $y$ row, in the same column as $x = %d$: $f\\left(%d\\right) = %d$."
            % (X[u], X[u], X[u], Y[u]) + "\\\\\nSimilarly, $f\\left(%d\\right) = %d$." % (X[v], Y[v]) + "\\\\\nSo $f\\left(%d\\right) + f\\left(%d\\right) = %d + %s = %d$." % (X[u], X[v], Y[u], y2, kq))
    return debai, kq, ung, giai


def L10_C6_B15_TH088_MC_A_02(socau, dang=1):
    r"""Hàm số cho bằng BẢNG: tính $f(a) + f(b)$."""
    cauTN = ""
    for _ in range(socau):
        debai, kq, ung, giai = _de_bang6()
        cauTN += MC_SA_answer_text(debai, "$%d$" % kq, ["$%d$" % t for t in ung], giai, 0, 0, dang)
    return cauTN


def L10_C6_B15_TH088_SA_A_02(socau):
    r"""Trả lời ngắn: hàm số cho bằng BẢNG, tính $f(a) + f(b)$ (cặp với MC_A_02)."""
    cau = ""
    for _ in range(socau):
        debai, kq, ung, giai = _de_bang6()
        cau += MC_SA_answer_const(debai, kq, ung, giai, 0, 0, 2)
    return cau


def _de_hai_cong_thuc6():
    """Hàm số cho bằng hai công thức trên hai khoảng: đề, đáp số, nhiễu, lời giải."""
    while True:
        moc = random.randint(-1, 3)
        a, b = random.choice([-3, -2, 2, 3, 4]), random.choice([v for v in range(-6, 7) if v])
        d = random.choice([v for v in range(-6, 7) if v])
        x0 = random.choice([t for t in range(moc - 3, moc + 4)])
        tren, duoi = a * x0 + b, x0 * x0 + d
        kq, kia = (tren, duoi) if x0 < moc else (duoi, tren)
        ung = [_ml(6, kia), _ml(7, kq + kia), _ml(4, -kq)]
        if x0 != 0 and len(set(ung + [kq])) == 4:
            break
    bt1, bt2 = _tam_thuc_bac_nhat6(a, b), _tam_thuc(1, 0, d)
    debai = ("Given the function $f(x) = \\begin{cases} %s & \\text{if } x < %d \\\\ %s & \\text{if } x \\ge %d \\end{cases}$. Find $f\\left(%d\\right)$." % (bt1, moc, bt2, moc, x0))
    so = ("%d" if x0 >= 0 else r"\left(%d\right)") % x0
    if x0 < moc:
        thay = r"%d\cdot %s %s %d" % (a, so, "+" if b > 0 else "-", abs(b))
    else:
        thay = r"%s^2 %s %d" % (so, "+" if d > 0 else "-", abs(d))
    giai = ("Since $%d %s %d$, use the formula $f(x) = %s$:" % (x0, "<" if x0 < moc else r"\ge", moc,
                                                               bt1 if x0 < moc else bt2) + "\\\\\n"
            r"$f\left(%d\right) = %s = %d$." % (x0, thay, kq))
    return debai, kq, ung, giai


def L10_C6_B15_TH088_MC_A_03(socau, dang=1):
    r"""Hàm số cho bằng HAI CÔNG THỨC trên hai khoảng: tính $f(x_0)$."""
    cauTN = ""
    for _ in range(socau):
        debai, kq, ung, giai = _de_hai_cong_thuc6()
        cauTN += MC_SA_answer_text(debai, "$%d$" % kq, ["$%d$" % t for t in ung], giai, 0, 0, dang)
    return cauTN


def L10_C6_B15_TH088_SA_A_03(socau):
    r"""Trả lời ngắn: hàm số cho bằng HAI CÔNG THỨC, tính $f(x_0)$ (cặp với MC_A_03)."""
    cau = ""
    for _ in range(socau):
        debai, kq, ung, giai = _de_hai_cong_thuc6()
        cau += MC_SA_answer_const(debai, kq, ung, giai, 0, 0, 2)
    return cau


def L10_C6_B15_TH090_MC_A_02(socau, dang=1):
    r"""Hỏi thẳng: hàm số đồng biến (nghịch biến) trên khoảng nào; phương án là bốn khoảng."""
    cauTN, da_co = "", set()
    while len(da_co) < socau:
        diem = _gap_khuc6(4)
        if tuple(diem) in da_co:
            continue
        da_co.add(tuple(diem))
        tang = random.choice([True, False])
        doan = [(diem[i][0], diem[i + 1][0], diem[i + 1][1] > diem[i][1]) for i in range(4)]
        cung, nguoc = [d for d in doan if d[2] == tang], [d for d in doan if d[2] != tang]
        x1, x2, _ = random.choice(cung)
        gop = random.choice([(diem[i][0], diem[i + 2][0]) for i in range(3)])   # phủ cả hai chiều
        chieu, di = ("increasing", "up") if tang else ("decreasing", "down")
        debai = ("The function $y = f(x)$ has the graph shown. On which of the following intervals is the function %s?" % chieu)
        giai = ("The function is %s on an interval where the graph goes \\textbf{%s} from left to right." % (chieu, di) + "\\\\\nAmong the four given intervals, the graph goes %s on the whole interval only for $%s$." % (di, _khoang6(x1, x2))
                + "\\\\\nOn the interval $%s$ the graph goes both up and down; on the other two intervals the graph goes %s."
                % (_khoang6(*gop), "down" if tang else "up"))
        nhieu = [_ml(1, "$%s$" % _khoang6(u, v), True) for u, v, _t in nguoc] + [_ml(4, "$%s$" % _khoang6(*gop))]
        cauTN += MC_SA_answer_text(debai, "$%s$" % _khoang6(x1, x2), nhieu, giai, _hinh_gap_khuc(diem), 0, dang)
    return cauTN


def L10_C6_B15_TH090_SA_A_02(socau):
    r"""Trả lời ngắn: khoảng dài nhất mà hàm số đồng biến (nghịch biến) là $(a; b)$, tính $a + b$."""
    cau, da_co = "", set()
    while len(da_co) < socau:
        diem = _gap_khuc6(3, buoc=(1, 3))
        (x0, y0), (a, y1), (b, y2), (x3, y3) = diem
        if a + b == 0 or tuple(diem) in da_co:
            continue
        da_co.add(tuple(diem))
        chieu, di = ("increasing", "up") if y2 > y1 else ("decreasing", "down")
        kq = a + b
        debai = ("The function $y = f(x)$ is defined on $\\left[%d;\\ %d\\right]$ and has the graph shown. The longest interval on which the function is %s is $\\left(a;\\ b\\right)$. Find $a + b$." % (x0, x3, chieu))
        giai = ("The function is %s on an interval where the graph goes \\textbf{%s} from left to right." % (chieu, di) + "\\\\\nFrom the figure, the graph goes %s on the interval $%s$, so $a = %d$, $b = %d$." % (di, _khoang6(a, b), a, b)
                + "\\\\\nSo $a + b = %d$." % kq)
        nhieu = _ba_nhieu6(kq, [_ml(5, y1 + y2), _ml(6, b - a), x0 + x3], buoc=lambda t, kq=kq: kq + t)
        cau += MC_SA_answer_const(debai, kq, nhieu, giai, _hinh_gap_khuc(diem), 0, 2)
    return cau


def _de_vi_tri6():
    """Hỏi hoành độ điểm cao nhất (thấp nhất): đề, đáp số, nhiễu, lời giải, hình."""
    while True:
        diem = _gap_khuc6(4)
        xs, ys = [p[0] for p in diem], [p[1] for p in diem]
        lon = random.choice([True, False])
        y0, y_kia = (max(ys), min(ys)) if lon else (min(ys), max(ys))
        x0, x_kia = xs[ys.index(y0)], xs[ys.index(y_kia)]
        if x0 != y0:          # để đọc nhầm tung độ thì ra kết quả khác
            break
    con = [x for x in xs if x not in (x0, x_kia, y0)]
    nhieu = _ba_nhieu6(x0, [_ml(3, y0), _ml(1, x_kia)] + random.sample(con, len(con)))
    debai = ("The function $y = f(x)$ is defined on $\\left[%d;\\ %d\\right]$ and has the graph shown. On this interval, at which value of $x$ does the function attain its %s value?"
             % (xs[0], xs[-1], "largest" if lon else "smallest"))
    giai = ("The function attains its %s value at the x-coordinate of the \\textbf{%s} point of the graph."
            % (("largest", "highest") if lon else ("smallest", "lowest")) + "\\\\\nThat point is $\\left(%d;\\ %d\\right)$." % (x0, y0) + "\\\\\nSo the function attains its %s value, $%d$, at $x = %d$." % ("largest" if lon else "smallest", y0, x0))
    return debai, x0, nhieu, giai, _hinh_gap_khuc(diem)


def L10_C6_B15_TH091_MC_A_02(socau, dang=1):
    r"""Đọc từ đồ thị: hàm số đạt giá trị lớn nhất (nhỏ nhất) tại $x$ bằng bao nhiêu."""
    cauTN = ""
    for _ in range(socau):
        debai, kq, nhieu, giai, hinh = _de_vi_tri6()
        cauTN += MC_SA_answer_text(debai, "$%d$" % kq, ["$%d$" % int(t) for t in nhieu], giai, hinh, 0, dang)
    return cauTN


def L10_C6_B15_TH091_SA_A_02(socau):
    r"""Trả lời ngắn: hàm số đạt giá trị lớn nhất (nhỏ nhất) tại $x$ bằng bao nhiêu (cặp với MC_A_02)."""
    cau = ""
    for _ in range(socau):
        debai, kq, nhieu, giai, hinh = _de_vi_tri6()
        cau += MC_SA_answer_const(debai, kq, nhieu, giai, hinh, 0, 2)
    return cau


def _bo_taxi6():
    """Giá mở cửa t (1 km đầu), p1 cho các km tiếp theo đến hết km thứ B, p2 từ km thứ B + 1 (nghìn đồng)."""
    p1 = random.randint(13, 17)
    return random.randint(18, 22), p1, p1 - random.randint(2, 4), random.choice([10, 15, 20, 25]), random.randint(3, 12)


def _loi_dan_taxi6(t, p1, p2, B):
    return ("A taxi company charges as follows: the first $1$ km costs $%d$ thousand VND; from km $2$ to the end of km $%d$ the price is $%d$ thousand VND/km; from km $%d$ onward the price is $%d$ thousand VND/km."
            % (t, B, p1, B + 1, p2))


def _ham_taxi6(t, p1, p2, B):
    return ("Let $x$ (km) be the distance traveled and $y$ (thousand VND) the fare. We have\\\\\n$y = \\begin{cases} %d & \\text{if } 0 < x \\le 1 \\\\ %d + %d\\left(x - 1\\right) & \\text{if } 1 < x \\le %d \\\\ %d + %d\\left(x - %d\\right) & \\text{if } x > %d \\end{cases}$"
            % (t, t, p1, B, t + p1 * (B - 1), p2, B, B) + "\\\\\nwhere traveling exactly $%d$ km costs $%d + %d\\cdot %d = %d$ (thousand VND)."
            % (B, t, p1, B - 1, t + p1 * (B - 1)))


def _de_taxi_thuan6():
    t, p1, p2, B, them = _bo_taxi6()
    x, day = B + them, t + p1 * (B - 1)
    kq = day + p2 * them
    de = _loi_dan_taxi6(t, p1, p2, B) + " An travels $%d$ km." % x
    ung = [_ml(7, t + p1 * (x - 1)), _ml(8, t + p1 * B + p2 * them), _ml(7, t + p2 * (x - 1))]
    giai = (_ham_taxi6(t, p1, p2, B) + "\\\\\nSince $%d > %d$, $y = %d + %d\\cdot\\left(%d - %d\\right) = %d$ (thousand VND)."
            % (x, B, day, p2, x, B, kq))
    return de, kq, _ba_nhieu6(kq, ung, buoc=lambda k: kq + 10 * k), giai


def L10_C6_B15_VD092_MC_A_02(socau, dang=1):
    r"""Tiền taxi (VD): hàm số bậc nhất trên từng khoảng, biết quãng đường tính số tiền."""
    cauTN = ""
    for _ in range(socau):
        de, kq, ung, giai = _de_taxi_thuan6()
        cauTN += MC_SA_answer_text(de + " The fare An has to pay is", "$%d$ thousand VND" % kq,
                                   ["$%d$ thousand VND" % int(v) for v in ung], giai, 0, 0, dang)
    return cauTN


def L10_C6_B15_VD092_SA_A_02(socau, dang=2):
    r"""Trả lời ngắn - tiền taxi (VD), đơn vị nghìn đồng (cặp với MC_A_02)."""
    cau = ""
    for _ in range(socau):
        de, kq, ung, giai = _de_taxi_thuan6()
        cau += MC_SA_answer_const(de + " Find the fare An has to pay (in thousand VND).", kq, ung, giai, 0, 0, dang)
    return cau


def _de_taxi_nguoc6():
    t, p1, p2, B, them = _bo_taxi6()
    x, day = B + them, t + p1 * (B - 1)
    M = day + p2 * them
    de = _loi_dan_taxi6(t, p1, p2, B) + " An paid $%d$ thousand VND for a trip." % M
    ung = [_ml(4, them), x - 1, x + 1, B + them + 2]
    giai = (_ham_taxi6(t, p1, p2, B) + "\\\\\nSince $%d > %d$, An traveled more than $%d$ km:" % (M, day, B) + "\\\\\n"
            r"$%d + %d\left(x - %d\right) = %d \Leftrightarrow x - %d = %d \Leftrightarrow x = %d$."
            % (day, p2, B, M, B, them, x))
    return de, x, _ba_nhieu6(x, ung), giai


def L10_C6_B15_VD092_MC_B_04(socau, dang=1):
    r"""Tiền taxi (VDC): biết số tiền, tìm quãng đường - phải xét số tiền thuộc khoảng nào."""
    cauTN = ""
    for _ in range(socau):
        de, kq, ung, giai = _de_taxi_nguoc6()
        cauTN += MC_SA_answer_text(de + " The distance An traveled is", r"$%d$ km" % kq,
                                   [r"$%d$ km" % int(v) for v in ung], giai, 0, 0, dang)
    return cauTN


def L10_C6_B15_VD092_SA_B_04(socau, dang=2):
    r"""Trả lời ngắn - tiền taxi (VDC): biết số tiền, tìm quãng đường (cặp với MC_B_04)."""
    cau = ""
    for _ in range(socau):
        de, kq, ung, giai = _de_taxi_nguoc6()
        cau += MC_SA_answer_const(de + " Find the distance An traveled (in km).", kq, ung, giai, 0, 0, dang)
    return cau


# ======================================================================
# BÀI 16, 17, 18 - BỔ SUNG CÁCH HỎI (CLAUDE THEM 29/12/2026 - co Lan duyet lai).
# Biến thể _02, _03: cùng dạng, khác cách cho / cách hỏi. Chữ mới (B, C): dạng mới.
# Mỗi đề do một hàm _de_... sinh ra, dùng chung cho bản MC và bản SA cùng dạng nên hai bản luôn khớp nhau.
# Đặt TRƯỚC vòng bọc _lam_sach_latex để các hàm này cũng được làm sạch.
# ======================================================================
def _so6(v):
    """Số viết trong lời giải: số âm đặt trong ngoặc."""
    s = _xx6(v, 4)
    return r"\left(%s\right)" % s if s.startswith("-") else s


def _nhieu6(kq, ds, buoc=None):
    """Từ [(giá trị, mã lỗi hoặc None)] lấy các nhiễu khác nhau, khác đáp số; thiếu thì thêm bằng buoc(k)."""
    ra, co = [], {kq}
    for v, ma in ds:
        if v not in co:
            co.add(v)
            ra.append((v, ma))
    k = 1
    while len(ra) < 3 and buoc:
        v = buoc(k)
        if v not in co:
            co.add(v)
            ra.append((v, None))
        k += 1
    return ra[:4] if len(ra) > 3 else ra


def _ra6(socau, ham_de, loai):
    """Sinh socau câu khác nhau từ ham_de. loai: 'MC' hoặc 'SA'.

    ham_de() trả về dict: dan (câu dẫn), mc / sa (câu hỏi của từng loại), kq (đáp số), nh [(nhiễu, mã lỗi)],
    giai, và tuỳ chọn hinh, dv (đơn vị đặt sau số ở phương án), tho=True (kq, nh là chuỗi LaTeX viết sẵn)."""
    cau, da_co, thu = "", set(), 0
    while len(da_co) < socau:
        thu += 1
        if thu > 400 * max(1, socau):
            raise CauHongError("%s: khong sinh du %d cau khac nhau" % (ham_de.__name__, socau))
        d = ham_de()
        de = d["dan"] + d["mc" if loai == "MC" else "sa"]
        hinh = d.get("hinh", 0)
        if loai == "SA" and len(str(d["kq"])) > 4:
            continue
        khoa = (de, str(hinh), str(d["kq"]))
        if khoa in da_co:
            continue
        da_co.add(khoa)

        def viet(v, d=d):
            if d.get("tho") or loai == "SA":
                return str(v)
            return "$%s$%s" % (v, d.get("dv", ""))
        nh = [loi(ma, viet(v)) if ma else viet(v) for v, ma in d["nh"]]
        if loai == "MC":
            cau += MC_SA_answer_text(de, viet(d["kq"]), nh, d["giai"], hinh, 0, 1)
        else:
            cau += MC_SA_answer_const(de, str(d["kq"]), nh, d["giai"], hinh, 0, 2)
    return cau


def _cau_phat_bieu6(kho, dan, hoi_dem):
    """Câu nhận biết từ kho phát biểu {chủ đề: ([câu đúng], [(câu sai, câu sửa)], mã lỗi)}.

    MC: bốn phát biểu của bốn chủ đề khác nhau, một đúng ba sai (hoặc một sai ba đúng).
    SA: đếm số phát biểu đúng trong bốn phát biểu. Không bao giờ có hai phát biểu cùng chủ đề trong một câu."""
    chu_de = random.sample(list(kho), 4)
    if hoi_dem:
        so_dung = random.choice([1, 2, 3])
        la_dung = [True] * so_dung + [False] * (4 - so_dung)
        random.shuffle(la_dung)
    else:
        hoi_sai = random.choice([True, False])
        la_dung = [not hoi_sai] + [hoi_sai] * 3
    pb = []
    for t, d in zip(chu_de, la_dung):
        ds_dung, ds_sai, ma = kho[t]
        if d:
            pb.append((random.choice(ds_dung), None, ma))
        else:
            s, sua = random.choice(ds_sai)
            pb.append((s, sua, ma))
    if hoi_dem:
        liet = "\\\\\n".join("%d. %s." % (i + 1, p[0]) for i, p in enumerate(pb))
        giai = "\\\\\n".join("%d. %s" % (i + 1, "True." if p[1] is None else "False. " + p[1] + ".")
                             for i, p in enumerate(pb))
        return dict(dan=dan + " How many of the following statements are \\textbf{true}?\\\\\n" + liet,
                    mc="", sa="", kq=so_dung, nh=_nhieu6(so_dung, [(4 - so_dung, None)], lambda k: k % 5),
                    giai=giai + "\\\\\n" + "So there are $%d$ true statements." % so_dung)
    if hoi_sai:
        giai = "The chosen statement is false. Correction: %s. The other three statements are all true." % (
            pb[0][1][0].lower() + pb[0][1][1:] if pb[0][1][0] != "$" else pb[0][1])
        nh = [(p[0], 98) for p in pb[1:]]
    else:
        giai = ("The chosen statement is true. The other three statements are false; here are the corrections:\\\\\n"
                + "\\\\\n".join(r"$\bullet$ %s." % p[1] for p in pb[1:]))
        nh = [(p[0], p[2]) for p in pb[1:]]
    return dict(dan=dan + " Which of the following statements is \\textbf{%s}?" % ("false" if hoi_sai else "true"), mc="", sa="",
                kq=pb[0][0], nh=nh, giai=giai, tho=True)


# ----------------------------------------------------------------------
# HÌNH parabol có lưới 1 đơn vị và số trên trục / hình nhỏ cho phương án
# ----------------------------------------------------------------------
def _hinh_parabol_luoi(a, xi, yi, cao=5):
    r"""Parabol $y = a(x - x_I)^2 + y_I$ trên lưới ô vuông 1 đơn vị, có số trên hai trục."""
    t = math.sqrt(cao / abs(a)) + 0.12
    y1, y2 = (yi - 1, yi + cao + 1) if a > 0 else (yi - cao - 1, yi + 1)
    y1, y2 = min(math.floor(y1), -1), max(math.ceil(y2), 1)
    x1, x2 = min(math.floor(xi - t), -1), max(math.ceil(xi + t), 1)
    ra = [r"\begin{tikzpicture}[>=stealth,x=0.6cm,y=0.6cm,thick,line join=round]",
          r"\draw[help lines,line width=0.2pt] (%d,%d) grid[step=1] (%d,%d);" % (x1, y1, x2, y2),
          r"\draw[->] (%d,0) -- (%s,0) node[below]{\footnotesize $x$};" % (x1, _toa6(x2 + 0.5)),
          r"\draw[->] (0,%d) -- (0,%s) node[left]{\footnotesize $y$};" % (y1, _toa6(y2 + 0.5)),
          r"\node[below left,inner sep=1.5pt] at (0,0) {\footnotesize $O$};"]
    for v in range(x1, x2 + 1):
        if v:
            ra.append(r"\draw (%d,0.08) -- (%d,-0.08) node[below,inner sep=1pt]{\scriptsize $%d$};" % (v, v, v))
    for v in range(y1, y2 + 1):
        if v:
            ra.append(r"\draw (0.08,%d) -- (-0.08,%d) node[left,inner sep=1pt]{\scriptsize $%d$};" % (v, v, v))
    ra.append(r"\draw[very thick,smooth,samples=100,domain=%s:%s] plot(\x,{(%s)*(\x-(%s))*(\x-(%s))+(%s)});"
              % (_toa6(xi - t), _toa6(xi + t), _toa6(a), _toa6(xi), _toa6(xi), _toa6(yi)))
    ra.append(r"\fill (%s,%s) circle[radius=2pt];" % (_toa6(xi), _toa6(yi)))
    ra.append(r"\end{tikzpicture}")
    return "\n".join(ra)


def _hinh_parabol_nho(a, xi, yi):
    """Hình nhỏ cho phương án: chỉ ghi toạ độ đỉnh trên hai trục (gióng nét đứt). xi, yi khác 0."""
    t = math.sqrt(4.4 / abs(a))
    y1, y2 = (min(yi, 0) - 0.6, max(yi + 4.4, 0) + 0.5) if a > 0 else (min(yi - 4.4, 0) - 0.5, max(yi, 0) + 1.8)
    x1, x2 = min(xi - t, 0) - 0.6, max(xi + t, 0) + 1.3
    return (r"\begin{tikzpicture}[>=stealth,x=0.42cm,y=0.36cm,line join=round]"
            r"\draw[->] (%s,0) -- (%s,0) node[below]{\footnotesize $x$};" % (_toa6(x1), _toa6(x2)) +
            r"\draw[->] (0,%s) -- (0,%s) node[left]{\footnotesize $y$};" % (_toa6(y1), _toa6(y2)) +
            r"\node[below %s,inner sep=1.5pt] at (0,0) {\footnotesize $O$};" % ("left" if xi > 0 else "right") +
            r"\draw[very thick,smooth,samples=80,domain=%s:%s] plot(\x,{(%s)*(\x-(%s))*(\x-(%s))+(%s)});"
            % (_toa6(xi - t), _toa6(xi + t), _toa6(a), _toa6(xi), _toa6(xi), _toa6(yi)) +
            r"\draw[dashed] (%s,0) node[%s]{\footnotesize $%d$} -- (%s,%s) -- (0,%s) node[%s]{\footnotesize $%d$};"
            % (_toa6(xi), "below" if yi > 0 else "above", xi, _toa6(xi), _toa6(yi), _toa6(yi),
               "left" if xi > 0 else "right", yi) +
            r"\end{tikzpicture}")


def _bac_hai_dinh6(ds_a=(-2, -1, 1, 2), khac_0=True, m=4, n=5):
    """Bộ (a, b, c, xi, yi) có đỉnh nguyên, b và c khác 0."""
    while True:
        a, xi, yi = random.choice(ds_a), random.randint(-m, m), random.randint(-n, n)
        b, c = -2 * a * xi, a * xi * xi + yi
        if c == 0 or abs(c) > 30 or (khac_0 and (xi == 0 or yi == 0)) or xi == yi or b == 0:
            continue
        return a, b, c, xi, yi


def _giai_xi6(a, b, xi):
    return r"$x_I = -\dfrac{b}{2a} = -\dfrac{%d}{2\cdot %s} = %d$" % (b, _so6(a), xi)


def _thay6(a, b, c, x):
    """Chuỗi thay số của ax^2 + bx + c tại x nguyên."""
    s = _so6(x)
    dau = "" if a == 1 else r"%d\cdot " % a          # a = -1 viết rõ -1.x^2 để khỏi nhầm với (-x)^2
    ra = "%s%s^2" % (dau, s)
    if b:
        ra += " %s %s" % ("+" if b > 0 else "-", (r"%d\cdot %s" % (abs(b), s)) if abs(b) != 1 else s)
    if c:
        ra += " %s %d" % ("+" if c > 0 else "-", abs(c))
    return ra


# ---------------------------------------------------------------------- NB096
def _de_truc_nguoc6():
    a, b, c, xi, yi = _bac_hai_dinh6()
    hoi = r"$x = %d$" % xi

    def pt(a, b, c):
        return "$y = %s$" % _tam_thuc(a, b, c)
    c2, c3 = random.choice([v for v in range(-8, 9) if v]), random.choice([v for v in range(-8, 9) if v])
    nh = [(pt(a, -b, c), 1), (pt(a, -a * xi, c2), 4), (pt(-a, b, c3), 1)]
    return dict(dan="Which of the following parabolas has the line %s as its axis of symmetry?" % hoi, mc="", sa="",
                kq=pt(a, b, c), nh=nh, tho=True,
                giai="The parabola $y = ax^2 + bx + c$ has the line $x = -\\dfrac{b}{2a}$ as its axis of symmetry.\\\\\nFor the parabola $y = %s$: $-\\dfrac{b}{2a} = -\\dfrac{%d}{2\\cdot %s} = %d$, as required." % (
                         _tam_thuc(a, b, c), b, _so6(a), xi) + "\\\\\nThe other three parabolas have axes of symmetry $x = %s$, $x = %s$, $x = %s$, which do not satisfy the requirement."
                     % tuple(_xx6(v) for v in sorted([-xi, xi / 2.0, -xi])))


def L10_C6_B16_NB096_MC_A_02(socau, dang=1):
    r"""Hỏi ngược: parabol nào có trục đối xứng $x = k$."""
    return _ra6(socau, _de_truc_nguoc6, "MC")


def _de_tung_do_dinh6():
    a, b, c, xi, yi = _bac_hai_dinh6(khac_0=False)
    return dict(dan="The parabola $y = %s$ has vertex $I$. Find the y-coordinate of the point $I$." % _tam_thuc(a, b, c), mc="", sa="",
                kq=yi, nh=_nhieu6(yi, [(xi, 3), (a * xi * xi - b * xi + c, 1), (c, None)], lambda k: yi + k),
                giai=_giai_xi6(a, b, xi) + ".\\\\\nThe y-coordinate of the vertex is the value of the function at $x_I = %d$:" % xi + "\\\\\n"
                     r"$y_I = %s = %d$." % (_thay6(a, b, c, xi), yi))


def L10_C6_B16_NB096_SA_A_02(socau):
    r"""Trả lời ngắn: tung độ đỉnh của parabol."""
    return _ra6(socau, _de_tung_do_dinh6, "SA")


def _de_giao_oy6(mc):
    a, b, c, xi, yi = _bac_hai_dinh6(khac_0=False)
    if len({a, b, c, 0}) < 4:
        return _de_giao_oy6(mc)
    giai = ("The intersection with the y-axis has x-coordinate $x = 0$. Substituting $x = 0$ into the formula gives $y = %d$." % c + "\\\\\n")
    dan = "The parabola $y = %s$ meets the y-axis at the point" % _tam_thuc(a, b, c)
    if mc:
        def d(x, y):
            return r"$\left(%d;\ %d\right)$" % (x, y)
        return dict(dan=dan + " with coordinates", mc="", sa="", kq=d(0, c), tho=True,
                    nh=[(d(c, 0), 5), (d(0, b), 5), (d(0, a), 5)],
                    giai=giai + "So the parabola meets the y-axis at the point $\\left(0;\\ %d\\right)$." % c)
    return dict(dan=dan + " with what y-coordinate?", mc="", sa="", kq=c, nh=[(b, 5), (a, 5), (xi, None)] if
                xi not in (a, b, c) else _nhieu6(c, [(b, 5), (a, 5)], lambda k: c + k),
                giai=giai + "So the y-coordinate of the intersection is $%d$." % c)


def L10_C6_B16_NB096_MC_B_01(socau, dang=1):
    r"""Giao điểm của parabol với trục tung."""
    return _ra6(socau, lambda: _de_giao_oy6(True), "MC")


def L10_C6_B16_NB096_SA_B_01(socau):
    r"""Trả lời ngắn: tung độ giao điểm của parabol với trục tung."""
    return _ra6(socau, lambda: _de_giao_oy6(False), "SA")


_KHO_PARABOL6 = {
    "dinh": (["The vertex of $(P)$ is the point $I\\left(-\\dfrac{b}{2a};\\ -\\dfrac{\\Delta}{4a}\\right)$"],
             [("The vertex of $(P)$ is the point $I\\left(\\dfrac{b}{2a};\\ \\dfrac{\\Delta}{4a}\\right)$",
               "The vertex of $(P)$ is the point $I\\left(-\\dfrac{b}{2a};\\ -\\dfrac{\\Delta}{4a}\\right)$"),
              ("The vertex of $(P)$ is the point $I\\left(-\\dfrac{\\Delta}{4a};\\ -\\dfrac{b}{2a}\\right)$",
               "The vertex of $(P)$ is the point $I\\left(-\\dfrac{b}{2a};\\ -\\dfrac{\\Delta}{4a}\\right)$")], 6),
    "truc": (["The axis of symmetry of $(P)$ is the line $x = -\\dfrac{b}{2a}$"],
             [("The axis of symmetry of $(P)$ is the line $x = \\dfrac{b}{2a}$",
               "The axis of symmetry of $(P)$ is the line $x = -\\dfrac{b}{2a}$"),
              ("The axis of symmetry of $(P)$ is the line $y = -\\dfrac{\\Delta}{4a}$",
               "The axis of symmetry of $(P)$ is the line $x = -\\dfrac{b}{2a}$")], 6),
    "tung": (["$(P)$ meets the y-axis at the point with y-coordinate $c$"],
             [("$(P)$ meets the y-axis at the point with y-coordinate $b$",
               "$(P)$ meets the y-axis at the point with y-coordinate $c$"),
              ("$(P)$ meets the y-axis at the point with y-coordinate $a$",
               "$(P)$ meets the y-axis at the point with y-coordinate $c$")], 5),
    "lom": (["If $a > 0$, then $(P)$ opens upward", "If $a < 0$, then $(P)$ opens downward"],
            [("If $a > 0$, then $(P)$ opens downward", "If $a > 0$, then $(P)$ opens upward"),
             ("If $a < 0$, then $(P)$ opens upward", "If $a < 0$, then $(P)$ opens downward")], 6),
    "thuoc": (["The vertex of $(P)$ always lies on the axis of symmetry of $(P)$"],
              [("The vertex of $(P)$ always lies on the y-axis", "The vertex of $(P)$ always lies on the axis of symmetry of $(P)$"),
               ("The vertex of $(P)$ always lies on the x-axis", "The vertex of $(P)$ always lies on the axis of symmetry of $(P)$")], 6),
}
_DAN_PARABOL6 = "Given the parabola $(P)$: $y = ax^2 + bx + c$ $(a \\ne 0)$ and $\\Delta = b^2 - 4ac$."


def L10_C6_B16_NB096_MC_C_01(socau, dang=1):
    r"""Nhận biết tính chất, công thức của parabol: chọn phát biểu đúng (sai)."""
    return _ra6(socau, lambda: _cau_phat_bieu6(_KHO_PARABOL6, _DAN_PARABOL6, False), "MC")


def L10_C6_B16_NB096_SA_C_01(socau):
    r"""Trả lời ngắn: có bao nhiêu phát biểu đúng về parabol."""
    return _ra6(socau, lambda: _cau_phat_bieu6(_KHO_PARABOL6, _DAN_PARABOL6, True), "SA")


# ---------------------------------------------------------------------- TH093
def _de_o_trong6():
    """Bảng giá trị có một ô trống m."""
    a, b, c, xi, yi = _bac_hai_dinh6(khac_0=False, m=3)
    X = [xi - 2, xi - 1, xi, xi + 1, xi + 2]
    Y = [a * x * x + b * x + c for x in X]
    i = random.choice([0, 1, 3, 4])
    x0, kq = X[i], Y[i]
    if x0 == 0:
        return _de_o_trong6()
    hang = " & ".join("$m$" if j == i else "$%d$" % y for j, y in enumerate(Y))
    bang = (r"\begin{center}" "\n" r"\begin{tabular}{|c|c|c|c|c|c|}\hline $x$ & %s \\\hline $y$ & %s \\\hline"
            r"\end{tabular}" "\n" r"\end{center}" % (" & ".join("$%d$" % x for x in X), hang))
    nh = _nhieu6(kq, [(-a * x0 * x0 + b * x0 + c, 3), (a * x0 + b, 1), (a * x0 * x0 - b * x0 + c, None), (-kq, 2)],
                 lambda k: kq + k)
    return dict(dan="Given the table of values of the function $y = %s$:" % _tam_thuc(a, b, c) + "\n" + bang + "\n",
                mc="The value of $m$ is", sa="Find $m$.", kq=kq, nh=nh,
                giai="The missing entry corresponds to $x = %d$, so $m$ is the value of the function at $x = %d$:" % (x0, x0) + "\\\\\n"
                     r"$m = %s = %d$." % (_thay6(a, b, c, x0), kq) + "\\\\\n(Check: two values of $x$ symmetric about $x_I = %d$ give the same value of $y$.)" % xi)


def L10_C6_B16_TH093_MC_A_02(socau, dang=1):
    r"""Điền ô trống $m$ trong bảng giá trị."""
    return _ra6(socau, _de_o_trong6, "MC")


def L10_C6_B16_TH093_SA_A_02(socau):
    r"""Trả lời ngắn: điền ô trống $m$ trong bảng giá trị (cặp với MC_A_02)."""
    return _ra6(socau, _de_o_trong6, "SA")


# ---------------------------------------------------------------------- TH094
def _de_tu_bang_bien_thien6():
    a, b, c, xi, yi = _bac_hai_dinh6()

    def pt(a, xi, yi):
        return "$y = %s$" % _tam_thuc(a, -2 * a * xi, a * xi * xi + yi)
    nh = [(pt(-a, xi, yi), 3), (pt(a, -xi, yi), 1), (pt(a, yi, xi), 2)]
    return dict(dan=r"The variation table in the figure belongs to which of the following functions?", mc="", sa="", kq=pt(a, xi, yi),
                nh=nh, tho=True, hinh=_hinh_bang_bien_thien(a, b, c),
                giai="From the variation table, the vertex of the parabola is $I\\left(%d;\\ %d\\right)$ and the function attains its %s value at the vertex, so $a %s 0$." % (xi, yi, "smallest" if a > 0 else "largest", ">" if a > 0 else "<") + "\\\\\nThe function $y = %s$ has $a = %d %s 0$, " % (_tam_thuc(a, b, c), a, ">" if a > 0 else "<")
                     + _giai_xi6(a, b, xi) + " and $y_I = %d$, so it satisfies the requirement." % yi + "\\\\\nEach of the other three functions either has the wrong sign of $a$ or has a different vertex.")


def L10_C6_B16_TH094_MC_A_02(socau, dang=1):
    r"""Cho bảng biến thiên (hình), chọn hàm số tương ứng."""
    return _ra6(socau, _de_tu_bang_bien_thien6, "MC")


def _de_he_so_b6():
    a, b, c, xi, yi = _bac_hai_dinh6()
    return dict(dan="The function $y = %s + bx + c$ has the variation table shown. Find the coefficient $b$." % _tam_thuc(a, 0, 0),
                mc="", sa="", kq=b, nh=_nhieu6(b, [(-b, 1), (-2 * a * yi, 2), (-a * xi, None), (xi, None)], lambda k: b + k),
                hinh=_hinh_bang_bien_thien(a, b, c),
                giai="From the variation table, the vertex has x-coordinate $x_I = %d$." % xi + "\\\\\nSince $x_I = -\\dfrac{b}{2a}$, $b = -2a\\cdot x_I = -2\\cdot %s\\cdot %s = %d$." % (_so6(a), _so6(xi), b))


def L10_C6_B16_TH094_SA_A_02(socau):
    r"""Trả lời ngắn: cho bảng biến thiên (hình) và hệ số $a$, tìm $b$."""
    return _ra6(socau, _de_he_so_b6, "SA")


# ---------------------------------------------------------------------- TH095
def _de_chon_hinh6():
    a, b, c, xi, yi = _bac_hai_dinh6(ds_a=(-1, 1), m=3, n=3)
    h = _hinh_parabol_nho
    return dict(dan="Which of the following figures is the graph of the function $y = %s$?" % _tam_thuc(a, b, c), mc="", sa="",
                kq=h(a, xi, yi), nh=[(h(-a, xi, yi), 1), (h(a, -xi, yi), 2), (h(a, xi, -yi), 3)], tho=True,
                giai="Since $a = %d %s 0$, the parabola opens %s." % (
                    a, ">" if a > 0 else "<", "upward" if a > 0 else "downward") + "\\\\\n"
                     + _giai_xi6(a, b, xi) + r"; $y_I = %s = %d$." % (_thay6(a, b, c, xi), yi) + "\\\\\nSo the graph is the parabola with vertex $I\\left(%d;\\ %d\\right)$ that opens %s." % (
                         xi, yi, "upward" if a > 0 else "downward"))


def L10_C6_B16_TH095_MC_A_02(socau, dang=1):
    r"""Cho công thức, chọn đồ thị đúng trong bốn hình vẽ."""
    return _ra6(socau, _de_chon_hinh6, "MC")


# ---------------------------------------------------------------------- TH097
def _de_don_dieu_do_thi6(mc):
    a, b, c, xi, yi = _bac_hai_dinh6(ds_a=(-1, 1), m=3, n=3)
    dong = random.choice([True, False])
    sang_phai = dong == (a > 0)          # khoảng (xi; +vc)
    ten = "increasing" if dong else "decreasing"

    def k(m, phai):
        return r"$\left(%d;\ +\infty\right)$" % m if phai else r"$\left(-\infty;\ %d\right)$" % m
    giai = ("The vertex of the parabola is $I\\left(%d;\\ %d\\right)$ and the parabola opens %s." % (
        xi, yi, "upward" if a > 0 else "downward") + "\\\\\nFrom left to right, the graph goes %s on the interval %s, so the function is %s on that interval."
        % ("up" if dong else "down", k(xi, sang_phai), ten))
    hinh = _hinh_parabol_luoi(a, xi, yi)
    if mc:
        # nhiễu phải SAI thật: khoảng cùng phía chỉ sai khi nó chứa đỉnh ở bên trong (khoảng con thì vẫn đơn điệu)
        ung = [(k(yi, p), 1) for p in (sang_phai, not sang_phai)
               if p != sang_phai or (yi < xi if sang_phai else yi > xi)]
        ung += [(k(-xi, p), 2) for p in (sang_phai, not sang_phai)
                if p != sang_phai or (-xi < xi if sang_phai else -xi > xi)]
        return dict(dan="The quadratic function $y = f(x)$ has the graph shown. On which of the following intervals is the function %s?" % ten,
                    mc="", sa="", kq=k(xi, sang_phai), tho=True, hinh=hinh, giai=giai,
                    nh=_nhieu6(k(xi, sang_phai), [(k(xi, not sang_phai), 4)] + ung, lambda t: k(xi + t, not sang_phai)))
    m_khoang = r"\left(m;\ +\infty\right)" if sang_phai else r"\left(-\infty;\ m\right)"
    return dict(dan="The quadratic function $y = f(x)$ has the graph shown. The interval $%s$ is the largest interval on which the function is %s. Find $m$." % (m_khoang, ten), mc="", sa="", kq=xi, hinh=hinh,
                giai=giai + "\\\\\nSo $m = %d$." % xi,
                nh=_nhieu6(xi, [(yi, 1), (-xi, 2)], lambda t: xi + t))


def L10_C6_B16_TH097_MC_A_02(socau, dang=1):
    r"""Đọc khoảng đồng biến, nghịch biến của hàm số bậc hai từ đồ thị (không cho công thức)."""
    return _ra6(socau, lambda: _de_don_dieu_do_thi6(True), "MC")


def L10_C6_B16_TH097_SA_A_02(socau):
    r"""Trả lời ngắn: đọc đầu mút $m$ của khoảng đồng biến, nghịch biến từ đồ thị."""
    return _ra6(socau, lambda: _de_don_dieu_do_thi6(False), "SA")


def _de_dau_a_c6():
    while True:
        a, b, c, xi, yi = _bac_hai_dinh6(ds_a=(-1, 1), m=2, n=4)
        if abs(c) <= 6 and abs(c - yi) <= 5:
            break
    d = lambda u, v: "$a %s 0$ and $c %s 0$" % (">" if u > 0 else "<", ">" if v > 0 else "<")
    return dict(dan="The function $y = ax^2 + bx + c$ has the graph shown. Which of the following statements is \\textbf{true}?", mc="",
                sa="", kq=d(a, c), nh=[(d(-a, c), 5), (d(a, -c), 6), (d(-a, -c), 5)], tho=True,
                hinh=_hinh_parabol_luoi(a, xi, yi),
                giai="The parabola opens %s, so $a %s 0$." % (
                    ("upward", ">") if a > 0 else ("downward", "<")) + "\\\\\nThe parabola meets the y-axis at the point with y-coordinate $c$; this point lies %s the x-axis, so $c %s 0$."
                     % (("above", ">") if c > 0 else ("below", "<")))


def L10_C6_B16_TH097_MC_A_03(socau, dang=1):
    r"""Đọc dấu của hệ số $a$ và $c$ từ đồ thị."""
    return _ra6(socau, _de_dau_a_c6, "MC")


def _de_xac_dinh6(mc):
    """Đồ thị có lưới của y = ax^2 + bx + c (biết a): tìm b và c."""
    while True:
        a, b, c, xi, yi = _bac_hai_dinh6(ds_a=(-1, 1), m=2, n=4)
        if abs(c - yi) <= 5 and b != c:
            break
    dan = "The function $y = %s + bx + c$ has the graph shown." % _tam_thuc(a, 0, 0)
    giai = ("The graph meets the y-axis at the point $\\left(0;\\ %d\\right)$, so $c = %d$." % (c, c) + "\\\\\nThe vertex has x-coordinate $x_I = %d$ and $x_I = -\\dfrac{b}{2a}$, so $b = -2a\\cdot x_I = -2\\cdot %s\\cdot %s = %d$."
            % (xi, _so6(a), _so6(xi), b))
    hinh = _hinh_parabol_luoi(a, xi, yi)
    if mc:
        d = lambda u, v: r"$b = %d$, $c = %d$" % (u, v)
        nh = _nhieu6(d(b, c), [(d(-b, c), 7), (d(b, yi), 8), (d(-b, yi), 7), (d(xi, yi), 8)])
        return dict(dan=dan + " The values of $b$ and $c$ are", mc="", sa="", kq=d(b, c), nh=nh, tho=True, hinh=hinh, giai=giai)
    kq = b + c
    return dict(dan=dan + " Find $b + c$.", mc="", sa="", kq=kq, hinh=hinh,
                nh=_nhieu6(kq, [(-b + c, 7), (b + yi, 8), (xi + yi, 8)], lambda t: kq + t),
                giai=giai + "\\\\\nSo $b + c = %d + %s = %d$." % (b, _so6(c), kq))


def L10_C6_B16_TH097_MC_B_01(socau, dang=1):
    r"""Tìm hệ số $b$, $c$ của hàm số bậc hai từ đồ thị."""
    return _ra6(socau, lambda: _de_xac_dinh6(True), "MC")


def L10_C6_B16_TH097_SA_B_01(socau):
    r"""Trả lời ngắn: tìm $b + c$ từ đồ thị hàm số bậc hai (cặp với MC_B)."""
    return _ra6(socau, lambda: _de_xac_dinh6(False), "SA")


# ---------------------------------------------------------------------- VD098
def _dep6(v, n=2):
    return abs(v * 10 ** n - round(v * 10 ** n)) < 1e-9


def _de_cau_treo6():
    """Dây cáp cầu treo dạng parabol: tính độ cao của dây tại một vị trí."""
    while True:
        nua = random.choice([20, 30, 40, 50, 60, 100])
        thap = random.choice([2, 3, 4, 5])
        H = thap + random.choice([10, 15, 18, 20, 25])
        d = random.choice([t for t in range(10, nua, 5)])
        kq = thap + (H - thap) * d * d / float(nua * nua)
        if _dep6(kq, 1):
            break
    dan = ("The main cable of a suspension bridge has the shape of a parabola, and its two ends are attached to the tops of two towers $%d$ m apart. The tops of the towers are $%d$ m above the bridge deck; the lowest point of the cable is midway between the towers and $%d$ m above the deck."
           % (2 * nua, H, thap))
    hoi = " At the point on the deck $%d$ m from the midpoint of the bridge, how many meters above the deck is the cable?" % d
    g = math.gcd(H - thap, nua * nua)
    tu, mau = (H - thap) // g, nua * nua // g          # a = tu / mau, phân số tối giản
    kqs = _xx6(kq)
    nh = _nhieu6(kqs, [(_xx6(kq - thap), 1), (_xx6(thap + (H - thap) * d / float(nua), 1), 2),
                       (_xx6(H * d * d / float(nua * nua), 1), 1)], lambda k: _xx6(kq + k))
    return dict(dan=dan, mc=hoi, sa=hoi, kq=kqs, nh=nh, dv=" m",
                giai="Choose the coordinate system $Oxy$ with origin $O$ at the midpoint of the bridge, the $Ox$ axis on the deck, and the meter as the unit.\\\\\nThe cable is part of a parabola with vertex $\\left(0;\\ %d\\right)$, so its equation is $y = ax^2 + %d$."
                     % (thap, thap) + "\\\\\nThe parabola passes through the top of a tower $\\left(%d;\\ %d\\right)$, so $a\\cdot %d^2 + %d = %d$, hence $a = \\dfrac{%d}{%d}$." % (nua, H, nua, thap, H, tu, mau) + "\\\\\nAt $x = %d$: $y = \\dfrac{%d}{%d}\\cdot %d^2 + %d = %s$ (m)." % (d, tu, mau, d, thap, kqs))


def L10_C6_B16_VD098_MC_A_02(socau, dang=1):
    r"""Cầu treo có dây cáp dạng parabol (VD): độ cao của dây tại một vị trí."""
    return _ra6(socau, _de_cau_treo6, "MC")


def L10_C6_B16_VD098_SA_A_02(socau):
    r"""Trả lời ngắn - cầu treo có dây cáp dạng parabol (cặp với MC_A_02)."""
    return _ra6(socau, _de_cau_treo6, "SA")


def _de_cong_nguoc6():
    """Cổng parabol: biết độ cao tại một điểm gần chân, tính chiều cao của cổng."""
    while True:
        L = random.choice([8, 10, 12, 16, 20])
        h = random.randint(4, 15)
        x0 = random.choice([1, 2, 3])
        y0 = 4.0 * h * x0 * (L - x0) / (L * L)
        if x0 < L / 2 - 1 and _dep6(y0) and h < 1.3 * L:
            break
    y0s = _xx6(y0)
    dan = ("A gate has the shape of a parabola, and its two feet are $%d$ m apart. At the point on the ground between the two feet and $%d$ m from one foot, the height from the ground to the gate is $%s$ m." % (L, x0, y0s))
    nh = _nhieu6(_xx6(h), [(_xx6(y0 * L / (2.0 * x0), 1), 2), (_xx6(y0 * L / float(x0), 1), 2), (_xx6(2 * y0, 1), None)],
                 lambda k: _xx6(h + k))
    g = math.gcd(4 * h, L * L)
    pa = r"\dfrac{%d}{%d}" % (4 * h // g, L * L // g)     # |a| = 4h / L^2, phân số tối giản
    return dict(dan=dan, mc=" The height of the gate (from the ground to the highest point) is",
                sa=" Find the height of the gate from the ground to the highest point (in meters).", kq=h, nh=nh, dv=" m",
                giai="Choose the coordinate system $Oxy$ with origin $O$ at that foot of the gate, the $Ox$ axis passing through the other foot, and the meter as the unit.\\\\\nThe parabola passes through $O\\left(0;\\ 0\\right)$ and $\\left(%d;\\ 0\\right)$, so it has the form $y = ax\\left(x - %d\\right)$."
                     % (L, L) + "\\\\\nAt $x = %d$ we have $y = %s$, so $a\\cdot %d\\cdot\\left(%d - %d\\right) = %s$, hence $a = -%s$."
                     % (x0, y0s, x0, x0, L, y0s, pa) + "\\\\\nThe highest point corresponds to $x = %d$: $y = -%s\\cdot %d\\cdot\\left(%d - %d\\right) = %d$ (m)."
                     % (L // 2, pa, L // 2, L // 2, L, h))


def L10_C6_B16_VD098_MC_A_03(socau, dang=1):
    r"""Cổng parabol (VD), hỏi ngược: biết độ cao tại một điểm, tính chiều cao cổng."""
    return _ra6(socau, _de_cong_nguoc6, "MC")


def L10_C6_B16_VD098_SA_A_03(socau):
    r"""Trả lời ngắn - cổng parabol, hỏi ngược (cặp với MC_A_03)."""
    return _ra6(socau, _de_cong_nguoc6, "SA")


def _de_rao_vuon6():
    """Rào ba cạnh mảnh vườn hình chữ nhật sát bờ tường: diện tích lớn nhất."""
    L = random.choice(range(12, 84, 4))
    S = L * L // 8
    dan = ("Mr. Nam uses $%d$ m of wire mesh to fence a rectangular garden. One side of the garden is an existing wall, so only the other three sides need fencing." % L)
    nh = _nhieu6(S, [(L * L // 16, 4), (L * L // 4, 4), (L // 4, 3), (L // 2, 3)])
    return dict(dan=dan, mc=" The largest possible area of the garden is",
                sa=" Find the largest possible area of the garden (in square meters).", kq=S, nh=nh, dv=r" m$^2$",
                giai="Let $x$ (m) be the length of each side perpendicular to the wall $\\left(0 < x < %d\\right)$. The side parallel to the wall is $%d - 2x$ (m) long." % (L // 2, L) + "\\\\\nThe area of the garden: $S = x\\left(%d - 2x\\right) = -2x^2 + %dx$." % (L, L) + "\\\\\nThis is a quadratic function with $a = -2 < 0$, so $S$ is largest when $x = -\\dfrac{%d}{2\\cdot\\left(-2\\right)} = %d$ (valid)." % (L, L // 4) + "\\\\\nThen $S = %d\\cdot\\left(%d - 2\\cdot %d\\right) = %d$ (m$^2$)." % (L // 4, L, L // 4, S))


def L10_C6_B16_VD098_MC_B_01(socau, dang=1):
    r"""Rào vườn sát tường (VD): diện tích lớn nhất."""
    return _ra6(socau, _de_rao_vuon6, "MC")


def L10_C6_B16_VD098_SA_B_01(socau):
    r"""Trả lời ngắn - rào vườn sát tường, diện tích lớn nhất (cặp với MC_B_01)."""
    return _ra6(socau, _de_rao_vuon6, "SA")


def _de_do_cao_bong6():
    """Độ cao của quả bóng cho bằng công thức bậc hai: độ cao lớn nhất."""
    v = random.choice([8, 10, 12, 14, 16, 18, 20])
    h0 = random.choice([1, 1.2, 1.5, 2])
    t = v / 10.0
    kq = v * v / 20.0 + h0
    ct = r"-5t^2 + %dt + %s" % (v, _xx6(h0))
    dan = ("A ball is kicked into the air. Suppose the height $h$ (in meters) of the ball above the ground after $t$ seconds is given by the formula $h = %s$." % ct)
    nh = _nhieu6(_xx6(kq), [(_xx6(t), 3), (_xx6(kq - h0), 1), (_xx6(-5 + v + h0), None), (_xx6(h0), None)],
                 lambda k: _xx6(kq + k))
    return dict(dan=dan, mc=" The greatest height of the ball is",
                sa=" Find the greatest height of the ball (in meters).", kq=_xx6(kq), nh=nh, dv=" m",
                giai="$h$ is a quadratic function of $t$ with $a = -5 < 0$, so $h$ is largest at the vertex:\\\\\n$t = -\\dfrac{b}{2a} = -\\dfrac{%d}{2\\cdot\\left(-5\\right)} = %s$ (seconds)." % (v, _xx6(t)) + "\\\\\nThe greatest height: $h = -5\\cdot %s^2 + %d\\cdot %s + %s = %s$ (m)."
                     % (_xx6(t), v, _xx6(t), _xx6(h0), _xx6(kq)))


def L10_C6_B16_VD098_MC_B_02(socau, dang=1):
    r"""Độ cao lớn nhất của quả bóng (VD), công thức cho sẵn."""
    return _ra6(socau, _de_do_cao_bong6, "MC")


def L10_C6_B16_VD098_SA_B_02(socau):
    r"""Trả lời ngắn - độ cao lớn nhất của quả bóng (cặp với MC_B_02)."""
    return _ra6(socau, _de_do_cao_bong6, "SA")


def _bo_doanh_thu6():
    """Giá p0 (nghìn đồng) bán n0 vé; mỗi lần giảm d nghìn thì bán thêm m vé; tối ưu sau k lần giảm (k nguyên)."""
    while True:
        d, m, k = random.choice([2, 5]), random.choice([10, 20]), random.randint(2, 5)
        A = random.randint(12, 24)               # p0 = d.A
        B = A - 2 * k                            # n0 = m.B
        p0, n0 = d * A, m * B
        if B >= 6 and p0 % 5 == 0 and 30 <= p0 <= 100 and n0 <= 400:
            return d, m, k, p0, n0


def _loi_dan_ve6(d, m, p0, n0):
    return ("When a drama club sells tickets at $%d$ thousand VND, $%d$ people buy tickets for each show. A survey shows that every price cut of $%d$ thousand VND brings $%d$ more ticket buyers." % (p0, n0, d, m))


def _giai_doanh_thu6(d, m, p0, n0):
    a, b, c = -d * m, p0 * m - d * n0, p0 * n0
    return a, b, c, ("$y = \\left(%d - %dx\\right)\\left(%d + %dx\\right) = %s$ (thousand VND)"
                     % (p0, d, n0, m, _tam_thuc(a, b, c)))


def _de_doanh_thu6():
    d, m, k, p0, n0 = _bo_doanh_thu6()
    a, b, c, ct = _giai_doanh_thu6(d, m, p0, n0)
    kq = p0 - d * k
    nh = _nhieu6(kq, [(p0 - 2 * d * k, None), (k, 5), (kq + d, None), (kq - d, None)])
    return dict(dan=_loi_dan_ve6(d, m, p0, n0),
                mc=" To make the revenue of each show as large as possible, the ticket price should be",
                sa=" Find the ticket price that makes the revenue of each show as large as possible (in thousand VND).", kq=kq, nh=nh,
                dv=" thousand VND",
                giai="Let $x$ be the number of price cuts of $%d$ thousand VND each $\\left(0 \\le x < %s\\right)$. Then the ticket price is $%d - %dx$ (thousand VND) and the number of ticket buyers is $%d + %dx$." % (d, _xx6(p0 / float(d)), p0, d, n0, m)
                     + "\\\\\n" r"Doanh thu: " + ct + ".\\\\\nSince $a = %d < 0$, the revenue is largest when $x = -\\dfrac{%d}{2\\cdot\\left(%d\\right)} = %d$."
                     % (a, b, a, k) + "\\\\\nThe ticket price should be $%d - %d\\cdot %d = %d$ (thousand VND)." % (p0, d, k, kq))


def L10_C6_B16_VD098_MC_C_01(socau, dang=1):
    r"""Giá vé để doanh thu lớn nhất (VDC): tự lập hàm số bậc hai."""
    return _ra6(socau, _de_doanh_thu6, "MC")


def L10_C6_B16_VD098_SA_C_01(socau):
    r"""Trả lời ngắn - giá vé để doanh thu lớn nhất (VDC, cặp với MC_C)."""
    return _ra6(socau, _de_doanh_thu6, "SA")


def L10_C6_B16_VD098_TL_B_01(socau, dong=1):
    r"""Tự luận hai ý - giá vé: a) (VD) lập công thức doanh thu, b) (VDC) giá vé để doanh thu lớn nhất."""
    cau, da_co = "", set()
    while len(da_co) < socau:
        v = _bo_doanh_thu6()
        if v in da_co:
            continue
        da_co.add(v)
        d, m, k, p0, n0 = v
        a, b, c, ct = _giai_doanh_thu6(d, m, p0, n0)
        ys = [("Let $x$ be the number of price cuts of $%d$ thousand VND each. Write a formula for the revenue $y$ (thousand VND) of each show in terms of $x$." % d, "y = %s" % _tam_thuc(a, b, c),
               "After $x$ cuts, the ticket price is $%d - %dx$ (thousand VND) and the number of ticket buyers is $%d + %dx$." % (p0, d, n0, m)
               + "\\\\\n" + ct + "."),
              (r"What ticket price makes the revenue of each show as large as possible? Find that revenue.",
               "%d \\text{ thousand VND; } %s \\text{ thousand VND}" % (p0 - d * k, _tien6(a * k * k + b * k + c)),
               "$y = %s$ is a quadratic function with $a = %d < 0$, so $y$ is largest when $x = -\\dfrac{%d}{2\\cdot\\left(%d\\right)} = %d$."
               % (_tam_thuc(a, b, c), a, b, a, k) + "\\\\\nThe ticket price is then $%d - %d\\cdot %d = %d$ (thousand VND)." % (p0, d, k, p0 - d * k) + "\\\\\nThe largest revenue: $%d\\cdot\\left(%d + %d\\cdot %d\\right) = %s$ (thousand VND)."
               % (p0 - d * k, n0, m, k, _tien6(a * k * k + b * k + c)))]
        cau += TL_answer_text(_loi_dan_ve6(d, m, p0, n0), ys, 0, 0, dong)
    return cau


def L10_C6_B16_VD098_TL_B_02(socau, dong=1):
    r"""Tự luận hai ý - rào vườn sát tường: a) (VD) lập công thức diện tích, b) (VDC) kích thước để diện tích lớn nhất."""
    cau = ""
    for L in random.sample(range(12, 84, 4), socau):
        S = L * L // 8
        ys = [("Let $x$ (m) be the length of each side perpendicular to the wall. Write a formula for the area $S$ (m$^2$) of the garden in terms of $x$.", r"S = -2x^2 + %dx" % L,
               "The side parallel to the wall is $%d - 2x$ (m) long, with $0 < x < %d$." % (L, L // 2) + "\\\\\n"
               r"$S = x\left(%d - 2x\right) = -2x^2 + %dx$." % (L, L)),
              (r"Find the dimensions of the garden that give the largest area, and find that area.",
               r"%d \text{ m, } %d \text{ m; } %d \text{ m}^2" % (L // 4, L // 2, S),
               "$S = -2x^2 + %dx$ is a quadratic function with $a = -2 < 0$, so $S$ is largest when $x = -\\dfrac{%d}{2\\cdot\\left(-2\\right)} = %d$ (valid)." % (L, L, L // 4) + "\\\\\nThe side parallel to the wall: $%d - 2\\cdot %d = %d$ (m)." % (L, L // 4, L // 2) + "\\\\\nThe largest area: $%d\\cdot %d = %d$ (m$^2$)." % (L // 4, L // 2, S))]
        cau += TL_answer_text(
            "Mr. Nam uses $%d$ m of wire mesh to fence a rectangular garden. One side of the garden is an existing wall, so only the other three sides need fencing." % L, ys, 0, 0, dong)
    return cau


# ---------------------------------------------------------------------- BÀI 17: NB099
def _de_he_so6():
    """Đọc hệ số a, b, c của tam thức viết không theo thứ tự luỹ thừa giảm dần."""
    a, b, c = random.choice([-4, -3, -2, -1, 1, 2, 3, 4]), random.choice([v for v in range(-7, 8) if v]), \
        random.choice([v for v in range(-9, 10) if v])
    if len({a, b, c}) < 3 or len({abs(a), abs(b), abs(c)}) < 3:
        return _de_he_so6()

    def hang(k, x):
        return ("" if abs(k) == 1 and x else str(abs(k))) + x
    ds = [(a, "x^2"), (b, "x"), (c, "")]
    thu_tu = random.choice([(2, 1, 0), (2, 0, 1), (1, 0, 2), (1, 2, 0)])
    bt = ""
    for i in thu_tu:
        k, x = ds[i]
        bt += (("-" if k < 0 else "") if not bt else (" - " if k < 0 else " + ")) + hang(k, x)

    def d(u, v, w):
        return r"$a = %d$, $b = %d$, $c = %d$" % (u, v, w)
    viet = [ds[i][0] for i in thu_tu]
    nh = _nhieu6(d(a, b, c), [(d(*viet), 1), (d(abs(a), abs(b), abs(c)), 2), (d(-a, -b, -c), 2), (d(a, c, b), 1)])
    return dict(dan="The coefficients $a$, $b$, $c$ of the quadratic trinomial $f(x) = %s$ are, respectively," % bt, mc="", sa="",
                kq=d(a, b, c), nh=nh, tho=True,
                giai="Rewrite in descending powers of $x$: $f(x) = %s$." % _tam_thuc(a, b, c) + "\\\\\nCompare with $f(x) = ax^2 + bx + c$: %s." % d(a, b, c))


def L10_C6_B17_NB099_MC_A_02(socau, dang=1):
    r"""Đọc các hệ số $a$, $b$, $c$ của tam thức bậc hai."""
    return _ra6(socau, _de_he_so6, "MC")


def _de_dieu_kien_m6(mc):
    k = random.choice([v for v in range(-9, 10) if v])
    q = random.choice([1, 2, 3])
    p, r = random.choice([v for v in range(-7, 8) if v]), random.choice([v for v in range(-9, 10) if v])
    hs = _tam_thuc_bac_nhat6(q, -q * k).replace("x", "m")
    bt = r"\left(%s\right)x^2 %s %s %s %d" % (hs, "+" if p > 0 else "-", "x" if abs(p) == 1 else "%dx" % abs(p),
                                             "+" if r > 0 else "-", abs(r))
    giai = ("The expression $ax^2 + bx + c$ is a quadratic trinomial if and only if $a \\ne 0$.\\\\\n")
    if mc:
        return dict(dan="The expression $f(x) = %s$ is a quadratic trinomial (in $x$) if and only if" % bt, mc="", sa="", tho=True,
                    kq=r"$m \ne %d$" % k, nh=[(r"$m = %d$" % k, 6), (r"$m \ne %d$" % -k, 2), (r"$m > %d$" % k, 6)],
                    giai=giai + "Here $a = %s$, so the condition is $%s \\ne 0 \\Leftrightarrow m \\ne %d$." % (hs, hs, k))
    return dict(dan="For what value of $m$ is the expression $f(x) = %s$ (in $x$) \\textbf{not} a quadratic trinomial?" % bt,
                mc="", sa="", kq=k, nh=_nhieu6(k, [(-k, 2), (q * k, None), (-q * k, 2)], lambda t: k + t),
                giai=giai + "Therefore $f(x)$ is not a quadratic trinomial when $%s = 0 \\Leftrightarrow m = %d$." % (hs, k))


def L10_C6_B17_NB099_MC_A_03(socau, dang=1):
    r"""Điều kiện của $m$ để biểu thức là tam thức bậc hai."""
    return _ra6(socau, lambda: _de_dieu_kien_m6(True), "MC")


def L10_C6_B17_NB099_SA_A_01(socau):
    r"""Trả lời ngắn: giá trị $m$ để biểu thức không phải là tam thức bậc hai (cặp với MC_A_03)."""
    return _ra6(socau, lambda: _de_dieu_kien_m6(False), "SA")


def _de_biet_thuc6():
    a, b, c = random.choice([-3, -2, -1, 1, 2, 3]), random.choice([v for v in range(-7, 8) if v]), \
        random.choice([v for v in range(-6, 7) if v])
    kq = b * b - 4 * a * c
    nh = _nhieu6(kq, [(b * b + 4 * a * c, 3), (b * b - a * c, 3), (-b * b - 4 * a * c, 3), (b - 4 * a * c, 3)],
                 lambda k: kq + 4 * k)
    return dict(dan="The discriminant $\\Delta$ of the quadratic trinomial $f(x) = %s$ " % _tam_thuc(a, b, c), mc="is",
                sa="is equal to what number?", kq=kq, nh=nh,
                giai="The trinomial has $a = %d$, $b = %d$, $c = %d$." % (a, b, c) + "\\\\\n"
                     r"$\Delta = b^2 - 4ac = %s^2 - 4\cdot %s\cdot %s = %d$." % (_so6(b), _so6(a), _so6(c), kq))


def L10_C6_B17_NB099_MC_B_01(socau, dang=1):
    r"""Biệt thức của tam thức bậc hai."""
    return _ra6(socau, _de_biet_thuc6, "MC")


def L10_C6_B17_NB099_SA_B_01(socau):
    r"""Trả lời ngắn: biệt thức của tam thức bậc hai (cặp với MC_B)."""
    return _ra6(socau, _de_biet_thuc6, "SA")


_HAI_NGHIEM6 = "If $\\Delta > 0$ and $x_1 < x_2$ are the two roots of $f(x)$, then the sign of $f(x)$ is %s that of $a$ for every $x \\in %s$"
_TRONG6, _NGOAI6 = r"\left(x_1;\ x_2\right)", r"\left(-\infty;\ x_1\right) \cup \left(x_2;\ +\infty\right)"
_KHO_DAU6 = {
    "am": (["If $\\Delta < 0$, then $f(x)$ has the same sign as $a$ for every $x \\in \\mathbb{R}$"],
           [("If $\\Delta < 0$, then $f(x)$ has the opposite sign to $a$ for every $x \\in \\mathbb{R}$",
             "If $\\Delta < 0$, then $f(x)$ has the same sign as $a$ for every $x \\in \\mathbb{R}$"),
            ("If $\\Delta < 0$, then $f(x) < 0$ for every $x \\in \\mathbb{R}$",
             "If $\\Delta < 0$, then $f(x)$ has the same sign as $a$ for every $x \\in \\mathbb{R}$")], 4),
    "khong": (["If $\\Delta = 0$, then $f(x)$ has the same sign as $a$ for every $x \\ne -\\dfrac{b}{2a}$"],
              [("If $\\Delta = 0$, then $f(x)$ has the same sign as $a$ for every $x \\in \\mathbb{R}$",
                "If $\\Delta = 0$, then $f(x)$ has the same sign as $a$ for every $x \\ne -\\dfrac{b}{2a}$"),
               ("If $\\Delta = 0$, then $f(x)$ has the opposite sign to $a$ for every $x \\ne -\\dfrac{b}{2a}$",
                "If $\\Delta = 0$, then $f(x)$ has the same sign as $a$ for every $x \\ne -\\dfrac{b}{2a}$")], 4),
    "trong": ([_HAI_NGHIEM6 % ("opposite to", _TRONG6)], [(_HAI_NGHIEM6 % ("the same as", _TRONG6), _HAI_NGHIEM6 % ("opposite to", _TRONG6))], 4),
    "ngoai": ([_HAI_NGHIEM6 % ("the same as", _NGOAI6)], [(_HAI_NGHIEM6 % ("opposite to", _NGOAI6), _HAI_NGHIEM6 % ("the same as", _NGOAI6))], 4),
}
_DAN_DAU6 = "Given the quadratic trinomial $f(x) = ax^2 + bx + c$ $(a \\ne 0)$ with $\\Delta = b^2 - 4ac$."


def L10_C6_B17_NB099_MC_C_01(socau, dang=1):
    r"""Nhận biết định lí về dấu của tam thức bậc hai: chọn phát biểu đúng (sai)."""
    return _ra6(socau, lambda: _cau_phat_bieu6(_KHO_DAU6, _DAN_DAU6, False), "MC")


def L10_C6_B17_NB099_SA_C_01(socau):
    r"""Trả lời ngắn: có bao nhiêu phát biểu đúng về dấu của tam thức bậc hai."""
    return _ra6(socau, lambda: _cau_phat_bieu6(_KHO_DAU6, _DAN_DAU6, True), "SA")


# ---------------------------------------------------------------------- TH100
def _khai_trien6(a, h, k):
    """a(x - h)^2 + k -> (a, b, c)."""
    return a, -2 * a * h, a * h * h + k


def _bo_ba_loai6(s):
    """Ba tam thức có hệ số a cùng dấu s: (Δ < 0, Δ = 0, Δ > 0), và một tam thức Δ < 0 có a trái dấu s."""
    def a():
        return random.choice([1, 2]) * s

    def h():
        return random.choice([v for v in range(-4, 5) if v])
    am = _khai_trien6(a(), h(), s * random.randint(1, 5))
    khong = _khai_trien6(a(), h(), 0)
    duong = _khai_trien6(s, h(), -s * random.choice([1, 4, 9]))
    nguoc = _khai_trien6(-a(), h(), -s * random.randint(1, 5))
    return am, khong, duong, nguoc


def _delta6(t):
    return t[1] ** 2 - 4 * t[0] * t[2]


def _de_luon_mot_dau6():
    s = random.choice([1, -1])
    am, khong, duong, nguoc = _bo_ba_loai6(s)
    if 0 in am + duong + nguoc:
        return _de_luon_mot_dau6()

    def pt(t):
        return "$f(x) = %s$" % _tam_thuc(*t)
    ten = "positive" if s > 0 else "negative"
    return dict(dan="Which of the following quadratic trinomials is always %s for every $x \\in \\mathbb{R}$?" % ten, mc="", sa="",
                kq=pt(am), nh=[(pt(khong), 5), (pt(duong), 5), (pt(nguoc), 4)], tho=True,
                giai="A trinomial is always %s for every $x \\in \\mathbb{R}$ when $a %s 0$ and $\\Delta < 0$." % (ten, ">" if s > 0 else "<")
                     + "\\\\\n" + "\\\\\n".join(
                         "$\\bullet$ %s has $a = %d$, $\\Delta = %d$: %s." % (pt(t), t[0], _delta6(t), kl) for t, kl in (
                             (am, "satisfies the requirement"), (khong, "equal to $0$ at $x = %s$, so it does not satisfy the requirement" % _xx6(-khong[1] / (2.0 * khong[0]))),
                             (duong, "it has two distinct roots, so it changes sign and does not satisfy the requirement"),
                             (nguoc, "always %s, so it does not satisfy the requirement" % ("negative" if s > 0 else "positive")))))


def L10_C6_B17_TH100_MC_A_02(socau, dang=1):
    r"""Tam thức nào luôn dương (luôn âm) với mọi $x$ - xét cả $\Delta < 0$, $\Delta = 0$, $\Delta > 0$."""
    return _ra6(socau, _de_luon_mot_dau6, "MC")


def _de_tu_bang_xet_dau6():
    a, b, c, x1, x2 = _bo_bac_hai_dep()
    if x1 + x2 == 0 or c == 0:
        return _de_tu_bang_xet_dau6()

    def pt(a, u, v):
        return "$f(x) = %s$" % _tam_thuc(a, -a * (u + v), a * u * v)
    ng, tr = ("+", "-") if a > 0 else ("-", "+")
    return dict(dan=r"The sign table in the figure belongs to which of the following quadratic trinomials?", mc="", sa="", kq=pt(a, x1, x2),
                nh=[(pt(-a, x1, x2), 4), (pt(a, -x1, -x2), None), (pt(-a, -x1, -x2), 4)], tho=True,
                hinh=_hinh_bang_xet_dau("f(x)", [r"-\infty", _xx6(x1), _xx6(x2), r"+\infty"], [ng, tr, ng]),
                giai="From the sign table, $f(x)$ has two roots $x = %d$ and $x = %d$; outside the two roots $f(x)$ has the sign ``$%s$'', so $a %s 0$." % (x1, x2, ng, ">" if a > 0 else "<") + "\\\\\nThe trinomial $%s$ has $a = %d %s 0$ and the two roots $%d$, $%d$, so it satisfies the requirement."
                     % (_tam_thuc(a, b, c), a, ">" if a > 0 else "<", x1, x2))


def L10_C6_B17_TH100_MC_A_03(socau, dang=1):
    r"""Cho bảng xét dấu (hình), chọn tam thức tương ứng."""
    return _ra6(socau, _de_tu_bang_xet_dau6, "MC")


def _de_khoang_dau6():
    a, b, c, x1, x2 = _bo_bac_hai_dep()
    x2 = x1 + random.randint(2, 9)
    b, c = -a * (x1 + x2), a * x1 * x2
    ten = "negative" if a > 0 else "positive"
    kq = x2 - x1
    return dict(dan="The quadratic trinomial $f(x) = %s$ is %s if and only if $x \\in \\left(m;\\ n\\right)$. Find $n - m$."
                    % (_tam_thuc(a, b, c), ten), mc="", sa="", kq=kq,
                nh=_nhieu6(kq, [(x1 + x2, None), (-kq, None), (x2, None), (x1, None)], lambda t: kq + t),
                giai="$f(x) = 0$ has two roots $x_1 = %d$, $x_2 = %d$; the coefficient $a = %d %s 0$." % (
                    x1, x2, a, ">" if a > 0 else "<") + "\\\\\n$f(x)$ has the opposite sign to $a$ when $x$ is between the two roots, so $f(x)$ is %s if and only if $x \\in \\left(%d;\\ %d\\right)$." % (ten, x1, x2) + "\\\\\nSo $m = %d$, $n = %d$ and $n - m = %d$." % (x1, x2, kq))


def L10_C6_B17_TH100_SA_A_02(socau):
    r"""Trả lời ngắn: tam thức âm (dương) trên khoảng $(m; n)$, tính $n - m$."""
    return _ra6(socau, _de_khoang_dau6, "SA")


def _de_tham_so_m6(mc):
    """x^2 + 2(m + p)x + k^2 > 0 với mọi x <=> -k - p < m < k - p."""
    k, p, s = random.randint(2, 6), random.choice([-3, -2, -1, 0, 1, 2, 3]), random.choice([1, -1])
    he = r"\left(m %s %d\right)x" % ("+" if p > 0 else "-", abs(p)) if p else "mx"
    ct = r"x^2 %s 2%s + %d" % ("+" if s > 0 else "-", he, k * k)
    lo, hi = -k - p, k - p
    mp = "m %s %d" % ("+" if p > 0 else "-", abs(p)) if p else "m"
    dlt = (r"\left(%s\right)^2" % mp if p else "m^2") + " - %d" % (k * k)
    giai = ("$f(x)$ has $a = 1 > 0$, so $f(x) > 0$ for every $x \\in \\mathbb{R}$ if and only if $\\Delta' < 0$.\\\\\n$\\Delta' = %s < 0 \\Leftrightarrow -%d < %s < %d%s$."
            % (dlt, k, mp, k, r" \Leftrightarrow %d < m < %d" % (lo, hi) if p else ""))
    dan = "Given the quadratic trinomial $f(x) = %s$, where $m$ is a parameter. " % ct
    if mc:
        return dict(dan=dan + "$f(x) > 0$ for every $x \\in \\mathbb{R}$ if and only if", mc="", sa="", tho=True,
                    kq=r"$%d < m < %d$" % (lo, hi), giai=giai,
                    nh=[(r"$%d \le m \le %d$" % (lo, hi), 5), ("$m < %d$ or $m > %d$" % (lo, hi), 3), (r"$m < %d$" % hi, 5)])
    kq = hi - lo - 1
    return dict(dan=dan + "How many integers $m$ are there such that $f(x) > 0$ for every $x \\in \\mathbb{R}$?", mc="", sa="", kq=kq,
                nh=[(kq + 2, 5), (kq + 1, 1), (k - 1, None)],
                giai=giai + "\\\\\nThe integers $m$ that satisfy this are $%s$, a total of $%d$." % (
                    r";\ ".join(str(v) for v in range(lo + 1, hi)), kq))


def L10_C6_B17_TH100_MC_B_01(socau, dang=1):
    r"""Tìm tham số $m$ để tam thức luôn dương (luyện tập thêm, mức VD)."""
    return _ra6(socau, lambda: _de_tham_so_m6(True), "MC")


def L10_C6_B17_TH100_SA_B_01(socau):
    r"""Trả lời ngắn: đếm số nguyên $m$ để tam thức luôn dương (cặp với MC_B)."""
    return _ra6(socau, lambda: _de_tham_so_m6(False), "SA")


# ---------------------------------------------------------------------- TH101
def _de_vo_nghiem6():
    s = random.choice([1, -1])
    am, khong, duong, nguoc = _bo_ba_loai6(s)
    if 0 in am + duong + nguoc:
        return _de_vo_nghiem6()
    vo = random.choice([True, False])
    cung, trai = (">", "<") if s > 0 else ("<", ">")
    dk = r"\ge" if trai == ">" else r"\le"

    def pt(t, dau):
        return "$%s %s 0$" % (_tam_thuc(*t), dau)
    h0 = _xx6(-khong[1] / (2.0 * khong[0]))
    if vo:
        kq, nh = pt(am, trai), [(pt(am, cung), 3), (pt(khong, dk), 3), (pt(duong, trai), 3)]
        giai = ("The trinomial $%s$ has $\\Delta = %d < 0$ and $a = %d %s 0$, so it is always %s; therefore the inequality $%s %s 0$ has no solution." % (_tam_thuc(*am), _delta6(am), am[0], cung, "positive" if s > 0 else "negative", _tam_thuc(*am), trai)
                + "\\\\\nAmong the other three inequalities: %s has solution set $\\mathbb{R}$; %s has the unique solution $x = %s$; %s has infinitely many solutions (between the two roots of the trinomial)." % (nh[0][0], nh[1][0], h0, nh[2][0]))
        hoi = r"Which of the following inequalities has no solution?"
    else:
        kq, nh = pt(am, cung), [(pt(am, trai), 3), (pt(khong, cung), 3), (pt(duong, cung), 3)]
        giai = ("The trinomial $%s$ has $\\Delta = %d < 0$ and $a = %d %s 0$, so it is always %s; therefore the inequality $%s %s 0$ holds for every $x \\in \\mathbb{R}$." % (_tam_thuc(*am), _delta6(am), am[0], cung, "positive" if s > 0 else "negative",
                                                       _tam_thuc(*am), cung) + "\\\\\nAmong the other three inequalities: %s has no solution; %s fails at $x = %s$; %s fails for the values of $x$ between the two roots of the trinomial." % (nh[0][0], nh[1][0], h0, nh[2][0]))
        hoi = "Which of the following inequalities has solution set $\\mathbb{R}$?"
    return dict(dan=hoi, mc="", sa="", kq=kq, nh=nh, giai=giai, tho=True)


def L10_C6_B17_TH101_MC_A_02(socau, dang=1):
    r"""Bất phương trình bậc hai nào vô nghiệm (có tập nghiệm $\mathbb{R}$)."""
    return _ra6(socau, _de_vo_nghiem6, "MC")


def _de_nghiem_nguyen6():
    a = random.choice([-2, -1, 1, 2])
    x1 = random.randint(-7, 5)
    x2 = x1 + random.randint(3, 9)
    chat = random.choice([True, False])
    dau = {(True, True): "<", (True, False): r"\le", (False, True): ">", (False, False): r"\ge"}[(a > 0, chat)]
    lon = random.choice([True, False])
    kq = (x2 - chat) if lon else (x1 + chat)
    kia = (x2 if chat else x2 - 1) if lon else (x1 if chat else x1 + 1)
    tt = _tam_thuc(a, -a * (x1 + x2), a * x1 * x2)
    S = (r"\left(%d;\ %d\right)" if chat else r"\left[%d;\ %d\right]") % (x1, x2)
    return dict(dan="Find the %s integer solution of the inequality $%s %s 0$." % ("largest" if lon else "smallest", tt, dau),
                mc="", sa="", kq=kq, nh=_nhieu6(kq, [(kia, 2), (x1 + chat if lon else x2 - chat, None), (-kq, None)],
                                               lambda t: kq + 2 * t),
                giai="The trinomial $%s$ has two roots $x_1 = %d$, $x_2 = %d$ and $a = %d %s 0$." % (
                    tt, x1, x2, a, ">" if a > 0 else "<") + "\\\\\nThe solution set of the inequality is $S = %s$." % S + "\\\\\nThe %s integer solution is $%d$." % ("largest" if lon else "smallest", kq))


def L10_C6_B17_TH101_SA_A_02(socau):
    r"""Trả lời ngắn: nghiệm nguyên lớn nhất (nhỏ nhất) của bất phương trình bậc hai."""
    return _ra6(socau, _de_nghiem_nguyen6, "SA")


def _de_chuyen_ve6(mc):
    """Bất phương trình phải chuyển vế: ax^2 + bx + c (dấu) px + q."""
    a = random.choice([-1, 1, 2])
    x1 = random.randint(-6, 4)
    x2 = x1 + random.randint(3, 8)
    p, q = random.choice([v for v in range(-6, 7) if v]), random.choice([v for v in range(-9, 10) if v])
    b, c = -a * (x1 + x2), a * x1 * x2
    b1, c1 = b + p, c + q
    if b1 == 0 or c1 == 0 or b == 0 or abs(b1) > 15 or abs(c1) > 40:
        return _de_chuyen_ve6(mc)
    trong = True if not mc else random.choice([True, False])
    chat = random.choice([True, False])
    nho = trong == (a > 0)
    dau = ("<" if chat else r"\le") if nho else (">" if chat else r"\ge")
    vp = _tam_thuc_bac_nhat6(p, q)

    def tap(trong, chat):
        if trong:
            return (r"\left(%d;\ %d\right)" if chat else r"\left[%d;\ %d\right]") % (x1, x2)
        return (r"\left(-\infty;\ %d\right) \cup \left(%d;\ +\infty\right)" if chat else
                r"\left(-\infty;\ %d\right] \cup \left[%d;\ +\infty\right)") % (x1, x2)
    de = "$%s %s %s$" % (_tam_thuc(a, b1, c1), dau, vp)
    giai = (r"$%s %s %s \Leftrightarrow %s %s 0$." % (_tam_thuc(a, b1, c1), dau, vp, _tam_thuc(a, b, c), dau) + "\\\\\nThe trinomial $%s$ has two roots $x_1 = %d$, $x_2 = %d$ and $a = %d %s 0$." % (
                _tam_thuc(a, b, c), x1, x2, a, ">" if a > 0 else "<") + "\\\\\nSo the solution set of the inequality is $S = %s$." % tap(trong, chat))
    if mc:
        return dict(dan="The solution set $S$ of the inequality %s is" % de, mc="", sa="", tho=True, giai=giai,
                    kq="$S = %s$" % tap(trong, chat),
                    nh=[("$S = %s$" % tap(not trong, chat), 1), ("$S = %s$" % tap(trong, not chat), 2),
                        ("$S = %s$" % tap(not trong, not chat), 1)])
    lo, hi = (x1 + 1, x2 - 1) if chat else (x1, x2)
    kq = hi - lo + 1
    return dict(dan="How many integer solutions does the inequality %s have?" % de, mc="", sa="", kq=kq,
                nh=_nhieu6(kq, [(x2 - x1 + 1 if chat else x2 - x1 - 1, 2), (x2 - x1, 5)], lambda t: kq + 2 + t),
                giai=giai + "\\\\\nThe integer solutions are $%s$, a total of $%d$." % (
                    r";\ ".join(str(v) for v in range(lo, hi + 1)), kq))


def L10_C6_B17_TH101_MC_A_03(socau, dang=1):
    r"""Bất phương trình bậc hai phải chuyển vế mới về dạng chuẩn."""
    return _ra6(socau, lambda: _de_chuyen_ve6(True), "MC")


def L10_C6_B17_TH101_SA_A_03(socau):
    r"""Trả lời ngắn: số nghiệm nguyên của bất phương trình phải chuyển vế (cặp với MC_A_03)."""
    return _ra6(socau, lambda: _de_chuyen_ve6(False), "SA")


# ---------------------------------------------------------------------- TH102
def _parabol_cat_ox6():
    a, h = random.choice([1, -1]), random.choice([1, 2])
    xi = random.randint(-3, 3)
    return a, xi, -a * h * h, xi - h, xi + h


def _de_do_thi_bpt6(mc):
    a, xi, yi, x1, x2 = _parabol_cat_ox6()
    chat = random.choice([True, False])
    trong = random.choice([True, False]) if mc else True
    nho = trong == (a > 0)
    dau = ("<" if chat else r"\le") if nho else (">" if chat else r"\ge")

    def tap(trong, chat):
        if trong:
            return (r"\left(%d;\ %d\right)" if chat else r"\left[%d;\ %d\right]") % (x1, x2)
        return (r"\left(-\infty;\ %d\right) \cup \left(%d;\ +\infty\right)" if chat else
                r"\left(-\infty;\ %d\right] \cup \left[%d;\ +\infty\right)") % (x1, x2)
    giai = ("The solutions of the inequality $f(x) %s 0$ are the x-coordinates of the points of the graph that lie %s the x-axis%s." % (
        dau, "below" if nho else "above", "" if chat else " or on the x-axis") + "\\\\\nThe graph meets the x-axis at $x = %d$ and $x = %d$." % (x1, x2) + "\\\\\nFrom the figure, the solution set is $S = %s$." % tap(trong, chat))
    dan = "The quadratic function $y = f(x)$ has the graph shown. "
    hinh = _hinh_parabol_luoi(a, xi, yi)
    if mc:
        return dict(dan=dan + "The solution set $S$ of the inequality $f(x) %s 0$ is" % dau, mc="", sa="", tho=True, hinh=hinh,
                    kq="$S = %s$" % tap(trong, chat), giai=giai,
                    nh=[("$S = %s$" % tap(not trong, chat), 3), ("$S = %s$" % tap(trong, not chat), 2),
                        ("$S = %s$" % tap(not trong, not chat), 3)])
    lo, hi = (x1 + 1, x2 - 1) if chat else (x1, x2)
    kq = hi - lo + 1
    return dict(dan=dan + "How many integer solutions does the inequality $f(x) %s 0$ have?" % dau, mc="", sa="", kq=kq, hinh=hinh,
                nh=_nhieu6(kq, [(x2 - x1 + 1 if chat else x2 - x1 - 1, 2), (x2 - x1, 1)], lambda t: kq + 2 + t),
                giai=giai + "\\\\\nThe integer solutions are $%s$, a total of $%d$." % (
                    r";\ ".join(str(v) for v in range(lo, hi + 1)), kq))


def L10_C6_B17_TH102_MC_A_02(socau, dang=1):
    r"""Đọc tập nghiệm từ đồ thị có lưới, không cho công thức, cả dấu $\le$, $\ge$."""
    return _ra6(socau, lambda: _de_do_thi_bpt6(True), "MC")


def L10_C6_B17_TH102_SA_A_02(socau):
    r"""Trả lời ngắn: số nghiệm nguyên đọc từ đồ thị, không cho công thức (cặp với MC_A_02)."""
    return _ra6(socau, lambda: _de_do_thi_bpt6(False), "SA")


def _de_tiep_xuc6():
    """Parabol tiếp xúc hoặc không cắt trục hoành."""
    a, xi = random.choice([1, -1]), random.choice([-3, -2, -1, 1, 2, 3])
    yi = random.choice([0, 0, a * 1, a * 2])
    dau = random.choice(["<", r"\le", ">", r"\ge"])
    R, rong, mot, bo = (r"$S = \mathbb{R}$", r"$S = \varnothing$", r"$S = \left\{%d\right\}$" % xi,
                        r"$S = \mathbb{R} \setminus \left\{%d\right\}$" % xi)
    cung = (dau in (">", r"\ge")) == (a > 0)       # bất phương trình lấy phía có đồ thị
    chat = dau in ("<", ">")
    if yi:
        kq = R if cung else rong
        vi_tri = "The graph lies entirely %s the x-axis, so $f(x) %s 0$ for every $x \\in \\mathbb{R}$." % (
            ("above", ">") if a > 0 else ("below", "<"))
    else:
        kq = (bo if chat else R) if cung else (rong if chat else mot)
        vi_tri = ("The graph is tangent to the x-axis at $x = %d$, and all its other points lie %s the x-axis: $f(%d) = 0$ and $f(x) %s 0$ for every $x \\ne %d$." % (xi, "above" if a > 0 else "below", xi, ">" if a > 0 else "<", xi))
    return dict(dan="The quadratic function $y = f(x)$ has the graph shown. The solution set $S$ of the inequality $f(x) %s 0$ is" % dau,
                mc="", sa="", kq=kq, nh=[(t, 4) for t in (R, rong, mot, bo) if t != kq], tho=True,
                hinh=_hinh_parabol_luoi(a, xi, yi, 4), giai=vi_tri + "\\\\\n" + "So %s." % kq)


def L10_C6_B17_TH102_MC_A_03(socau, dang=1):
    r"""Đọc tập nghiệm khi parabol tiếp xúc hoặc không cắt trục hoành."""
    return _ra6(socau, _de_tiep_xuc6, "MC")


# ---------------------------------------------------------------------- VD103
def _de_manh_vuon6(mc):
    r = random.randint(3, 15)
    s = random.choice([v for v in range(2 * r + 4, 2 * r + 24)])
    S, d = r * (s - r), s - r
    dan = ("A rectangular garden has perimeter $%d$ m and area at least $%d$ m$^2$." % (2 * s, S))
    giai = ("Let $x$ (m) be the length of one side $\\left(0 < x < %d\\right)$; the other side is $%d - x$ (m) long." % (s, s) + "\\\\\nFrom the problem: $x\\left(%d - x\\right) \\ge %d \\Leftrightarrow -x^2 + %dx - %d \\ge 0$." % (s, S, s, S) + "\\\\\nThe trinomial $-x^2 + %dx - %d$ has two roots $%d$ and $%d$, and $a = -1 < 0$, so $%d \\le x \\le %d$."
            % (s, S, r, d, r, d))
    if mc:
        return dict(dan=dan + " Let $x$ (m) be the length of one side of the garden. All possible values of $x$ are", mc="",
                    sa="", kq=r"$%d \le x \le %d$" % (r, d), tho=True, giai=giai,
                    nh=[(r"$%d < x < %d$" % (r, d), 5), ("$0 < x \\le %d$ or $%d \\le x < %d$" % (r, d, s), 4),
                        (r"$0 < x \le %d$" % d, 1)])
    return dict(dan=dan + " What is the least possible length, in meters, of a side of the garden?", mc="", sa="", kq=r,
                nh=_nhieu6(r, [(d, 1), (s, None), (d - r, 1)], lambda t: r + t),
                giai=giai + "\\\\\nSo each side is at least $%d$ m long." % r)


def L10_C6_B17_VD103_MC_B_01(socau, dang=1):
    r"""Kích thước mảnh vườn biết chu vi và diện tích tối thiểu (VD)."""
    return _ra6(socau, lambda: _de_manh_vuon6(True), "MC")


def L10_C6_B17_VD103_SA_B_01(socau):
    r"""Trả lời ngắn - cạnh nhỏ nhất của mảnh vườn (VD, cặp với MC_B)."""
    return _ra6(socau, lambda: _de_manh_vuon6(False), "SA")


def _bo_loi_nhuan6():
    """Giá vốn v, bán giá x thì bán được A - Bx chiếc; lợi nhuận >= L khi r1 <= x <= r2."""
    B, v = random.choice([2, 4, 5, 10]), random.randint(8, 20)
    r1 = v + random.randint(2, 6)
    r2 = r1 + random.choice([4, 6, 8, 10])
    return B, v, r1, r2, B * (r1 + r2 - v), B * (r1 - v) * (r2 - v)


def _loi_dan_banh6(B, v, A):
    return ("It costs a bakery $%d$ thousand VND to make each cake. If each cake is sold for $x$ thousand VND, the bakery sells $%d - %dx$ cakes per day." % (v, A, B))


def _giai_loi_nhuan6(B, v, r1, r2, A, L):
    b, c = A + B * v, -A * v
    return ("The profit on each cake is $x - %d$ (thousand VND), so the daily profit is" % v + "\\\\\n$y = \\left(x - %d\\right)\\left(%d - %dx\\right) = %s$ (thousand VND)." % (v, A, B, _tam_thuc(-B, b, c)),
            r"$y \ge %d \Leftrightarrow %s \ge 0$." % (L, _tam_thuc(-B, b, c - L)) + "\\\\\nThe trinomial has two roots $x = %d$ and $x = %d$, and $a = -%d < 0$, so $%d \\le x \\le %d$."
            % (r1, r2, B, r1, r2))


def _de_loi_nhuan6(mc):
    B, v, r1, r2, A, L = _bo_loi_nhuan6()
    g1, g2 = _giai_loi_nhuan6(B, v, r1, r2, A, L)
    dan = _loi_dan_banh6(B, v, A)
    if mc:
        return dict(dan=dan + " For the daily profit to be at least $%d$ thousand VND, the selling price $x$ must satisfy" % L,
                    mc="", sa="", kq=r"$%d \le x \le %d$" % (r1, r2), tho=True, giai=g1 + "\\\\\n" + g2,
                    nh=[(r"$%d < x < %d$" % (r1, r2), 5), ("$x \\le %d$ or $x \\ge %d$" % (r1, r2), 4), (r"$x \ge %d$" % r1, 1)])
    return dict(dan=dan + " For the daily profit to be at least $%d$ thousand VND, what is the highest possible selling price of each cake, in thousand VND?" % L, mc="", sa="", kq=r2,
                nh=_nhieu6(r2, [(r1, 1), ((r1 + r2) // 2, None), (r2 - v, 3)], lambda t: r2 + t),
                giai=g1 + "\\\\\n" + g2 + "\\\\\nSo the highest selling price is $%d$ thousand VND." % r2)


def L10_C6_B17_VD103_MC_C_01(socau, dang=1):
    r"""Khoảng giá bán để lợi nhuận không thấp hơn mức cho trước (VDC)."""
    return _ra6(socau, lambda: _de_loi_nhuan6(True), "MC")


def L10_C6_B17_VD103_SA_C_01(socau):
    r"""Trả lời ngắn - giá bán cao nhất để đạt lợi nhuận cho trước (VDC, cặp với MC_C)."""
    return _ra6(socau, lambda: _de_loi_nhuan6(False), "SA")


def L10_C6_B17_VD103_TL_B_01(socau, dong=1):
    r"""Tự luận hai ý - tiệm bánh: a) (VD) lập công thức lợi nhuận, b) (VDC) khoảng giá bán."""
    cau, da_co = "", set()
    while len(da_co) < socau:
        t = _bo_loi_nhuan6()
        if t in da_co:
            continue
        da_co.add(t)
        B, v, r1, r2, A, L = t
        g1, g2 = _giai_loi_nhuan6(*t)
        ys = [("Write a formula for the daily profit $y$ (thousand VND) of the bakery in terms of $x$.",
               "y = %s" % _tam_thuc(-B, A + B * v, -A * v), g1),
              ("For which selling prices $x$ is the daily profit at least $%d$ thousand VND?" % L,
               r"%d \le x \le %d" % (r1, r2), g2 + "\\\\\nSo the selling price of each cake is from $%d$ thousand VND to $%d$ thousand VND." % (r1, r2))]
        cau += TL_answer_text(_loi_dan_banh6(B, v, A), ys, 0, 0, dong)
    return cau


# ---------------------------------------------------------------------- BÀI 18: TH104, TH105
def _tap6(ds):
    return r"$S = \left\{%s\right\}$" % r";\ ".join("%d" % x for x in ds) if ds else r"$S = \varnothing$"


def _nhieu_nghiem6(hq, that):
    """Nhiễu của câu tìm tập nghiệm: quên thử lại, loại nhầm, đổi dấu."""
    ds = [(_tap6(hq), 1)]
    loai_ = [x for x in hq if x not in that]
    if loai_ and that:
        ds += [(_tap6(loai_), 2), (_tap6([]), 2)]
    else:
        ds += [(_tap6([hq[0]]), 2), (_tap6([hq[1]]), 2), (_tap6([]), 2)]
    ds.append((_tap6(sorted(-x for x in hq)), 3))
    return _nhieu6(_tap6(that), ds)


def _pt_hai_tam_thuc6(so_nghiem=None):
    """sqrt(P) = sqrt(Q), P, Q đều bậc hai, P - Q = k(x - r1)(x - r2). Trả (P, Q, hiệu, [r1, r2], nghiệm thật)."""
    while True:
        r1 = random.randint(-6, 5)
        r2 = r1 + random.randint(1, 7)
        k = random.choice([-2, -1, 1, 2])
        q = (random.choice([-2, -1, 1, 2]), random.randint(-6, 6), random.randint(-9, 9))
        h = (k, -k * (r1 + r2), k * r1 * r2)
        p = tuple(u + v for u, v in zip(q, h))
        if 0 in (p[0], q[1], q[2], p[1], p[2], h[1], h[2]) or max(map(abs, p + q)) > 20:
            continue
        f = {x: q[0] * x * x + q[1] * x + q[2] for x in (r1, r2)}
        that = [x for x in (r1, r2) if f[x] >= 0]
        if so_nghiem is None and not that:
            continue
        if so_nghiem is not None and len(that) != so_nghiem:
            continue
        return p, q, h, [r1, r2], that, f


def _giai_hai_can6(p, q, h, hq, that, f):
    return ("Square both sides: $%s = %s \\Leftrightarrow %s = 0 \\Leftrightarrow x = %d$ or $x = %d$."
            % (_tam_thuc(*p), _tam_thuc(*q), _tam_thuc(*h), hq[0], hq[1]) + "\\\\\nCheck the value of $%s$ at each root:" % _tam_thuc(*q) + "\\\\\n"
            + "\\\\\n".join("$\\bullet$ $x = %d$: the value is $%s$, so it is %s." % (
                x, "%d %s 0" % (f[x], ">" if f[x] > 0 else "<") if f[x] else "0", "accepted" if f[x] >= 0 else "rejected")
                for x in hq))


def _de_hai_can6(mc):
    t = _pt_hai_tam_thuc6()
    p, q, h, hq, that, f = t
    pt = r"\sqrt{%s} = \sqrt{%s}" % (_tam_thuc(*p), _tam_thuc(*q))
    if mc:
        return dict(dan="The solution set $S$ of the equation $%s$ is" % pt, mc="", sa="", kq=_tap6(that), tho=True,
                    nh=_nhieu_nghiem6(hq, that), giai=_giai_hai_can6(*t) + "\\\\\nSo %s." % _tap6(that))
    kq = max(that)
    khac = min(hq) if kq == hq[1] else hq[1]
    return dict(dan="Find the largest solution of the equation $%s$." % pt, mc="", sa="", kq=kq,
                nh=_nhieu6(kq, [(khac, 1 if khac not in that else None), (-kq, 3), (hq[0] + hq[1], None)], lambda u: kq + u),
                giai=_giai_hai_can6(*t) + "\\\\\nSo the largest solution of the equation is $x = %d$." % kq)


def L10_C6_B18_TH104_MC_A_02(socau, dang=1):
    r"""Hai căn bằng nhau, cả hai biểu thức dưới dấu căn đều là tam thức bậc hai: tìm tập nghiệm."""
    return _ra6(socau, lambda: _de_hai_can6(True), "MC")


def L10_C6_B18_TH104_SA_A_02(socau):
    r"""Trả lời ngắn: nghiệm lớn nhất của phương trình hai căn bằng nhau (cặp với MC_A_02)."""
    return _ra6(socau, lambda: _de_hai_can6(False), "SA")


def _nh_so_nghiem6(kq):
    return [(v, (1 if v > kq else 2)) for v in (0, 1, 2) if v != kq] + [(3, None)]


def _de_so_nghiem_hai_can6():
    kq = random.choice([0, 1, 1, 2])
    t = _pt_hai_tam_thuc6(kq)
    pt = r"\sqrt{%s} = \sqrt{%s}" % (_tam_thuc(*t[0]), _tam_thuc(*t[1]))
    return dict(dan="The number of solutions of the equation $%s$ " % pt, mc="is", sa="is equal to what number?", kq=kq, nh=_nh_so_nghiem6(kq),
                giai=_giai_hai_can6(*t) + "\\\\\n" + ("So the number of solutions of the equation is $%d$." % kq if kq else
                                                      "So the equation has no solution; the number of solutions is $0$."))


def L10_C6_B18_TH104_MC_A_03(socau, dang=1):
    r"""Số nghiệm của phương trình hai căn bằng nhau (có trường hợp vô nghiệm)."""
    return _ra6(socau, _de_so_nghiem_hai_can6, "MC")


def L10_C6_B18_TH104_SA_A_03(socau):
    r"""Trả lời ngắn: số nghiệm của phương trình hai căn bằng nhau (cặp với MC_A_03)."""
    return _ra6(socau, _de_so_nghiem_hai_can6, "SA")


def _pt_can_nhi_thuc6(so_nghiem):
    """sqrt(P) = dx + e, P - (dx + e)^2 = k(x - r1)(x - r2)."""
    while True:
        r1 = random.randint(-6, 6)
        r2 = r1 + random.randint(1, 7)
        d, e = random.choice([-2, -1, 1, 1, 2]), random.choice([v for v in range(-7, 8) if v])
        k = random.choice([-3, -2, 1, 2, 3])
        p = (d * d + k, 2 * d * e - k * (r1 + r2), e * e + k * r1 * r2)
        if 0 in p or max(map(abs, p)) > 25 or r1 + r2 == 0 or r1 * r2 == 0:
            continue
        f = {x: d * x + e for x in (r1, r2)}
        that = [x for x in (r1, r2) if f[x] >= 0]
        if len(that) != so_nghiem:
            continue
        h = (k, -k * (r1 + r2), k * r1 * r2)
        return p, d, e, h, [r1, r2], that, f


def _giai_can_nhi_thuc6(p, d, e, h, hq, that, f):
    vp = _tam_thuc_bac_nhat6(d, e)
    return ("Square both sides: $%s = \\left(%s\\right)^2 \\Leftrightarrow %s = 0 \\Leftrightarrow x = %d$ or $x = %d$."
            % (_tam_thuc(*p), vp, _tam_thuc(*h), hq[0], hq[1]) + "\\\\\nThe left side is nonnegative, so the right side $%s$ must be nonnegative. Check:" % vp + "\\\\\n"
            + "\\\\\n".join("$\\bullet$ $x = %d$: the right side is $%d$, so it is %s." % (
                x, f[x], "accepted" if f[x] >= 0 else "rejected") for x in hq))


def _de_can_nhi_thuc6(mc):
    """Phương trình phải chuyển vế: sqrt(P) - dx = e (hoặc sqrt(P) - e = dx), đúng một nghiệm."""
    t = _pt_can_nhi_thuc6(1)
    p, d, e, h, hq, that, f = t
    can = r"\sqrt{%s}" % _tam_thuc(*p)
    dx = {1: "x", -1: "-x"}.get(d, "%dx" % d)
    if random.choice([True, False]):
        pt = "%s %s %s = %d" % (can, "-" if d > 0 else "+", dx.lstrip("-"), e)
    else:
        pt = "%s %s %d = %s" % (can, "-" if e > 0 else "+", abs(e), dx)
    giai = (r"$%s \Leftrightarrow %s = %s$." % (pt, can, _tam_thuc_bac_nhat6(d, e)) + "\\\\\n" + _giai_can_nhi_thuc6(*t))
    if mc:
        return dict(dan="The solution set $S$ of the equation $%s$ is" % pt, mc="", sa="", kq=_tap6(that), tho=True,
                    nh=_nhieu_nghiem6(hq, that), giai=giai + "\\\\\nSo %s." % _tap6(that))
    kq = that[0]
    loai_ = [x for x in hq if x != kq][0]
    return dict(dan="Find the solution of the equation $%s$." % pt, mc="", sa="", kq=kq,
                nh=_nhieu6(kq, [(loai_, 4), (-kq, 3), (hq[0] + hq[1], None)], lambda u: kq + u),
                giai=giai + "\\\\\nSo the equation has the solution $x = %d$." % kq)


def L10_C6_B18_TH105_MC_A_02(socau, dang=1):
    r"""Phương trình chứa căn phải chuyển vế về dạng $\sqrt{ax^2+bx+c} = dx+e$: tìm tập nghiệm."""
    return _ra6(socau, lambda: _de_can_nhi_thuc6(True), "MC")


def L10_C6_B18_TH105_SA_A_02(socau):
    r"""Trả lời ngắn: nghiệm của phương trình chứa căn phải chuyển vế (cặp với MC_A_02)."""
    return _ra6(socau, lambda: _de_can_nhi_thuc6(False), "SA")


def _de_so_nghiem_nhi_thuc6():
    kq = random.choice([0, 1, 1, 2])
    t = _pt_can_nhi_thuc6(kq)
    pt = r"\sqrt{%s} = %s" % (_tam_thuc(*t[0]), _tam_thuc_bac_nhat6(t[1], t[2]))
    return dict(dan="The number of solutions of the equation $%s$ " % pt, mc="is", sa="is equal to what number?", kq=kq, nh=_nh_so_nghiem6(kq),
                giai=_giai_can_nhi_thuc6(*t) + "\\\\\n" + ("So the number of solutions of the equation is $%d$." % kq if kq else
                                                           "So the equation has no solution; the number of solutions is $0$."))


def L10_C6_B18_TH105_MC_A_03(socau, dang=1):
    r"""Số nghiệm của phương trình căn bằng nhị thức (có trường hợp vô nghiệm)."""
    return _ra6(socau, _de_so_nghiem_nhi_thuc6, "MC")


def _de_he_tuong_duong6():
    t = _pt_can_nhi_thuc6(1)
    while t[6][t[5][0]] in (0, 1):        # khi đó hệ quên bình phương vẫn ra đúng nghiệm nên nhiễu không còn sai
        t = _pt_can_nhi_thuc6(1)
    f, g = _tam_thuc(*t[0]), _tam_thuc_bac_nhat6(t[1], t[2])
    vuong = r"\left(%s\right)^2" % g

    def he(u, v):
        return r"$\begin{cases} %s \\ %s \end{cases}$" % (u, v)
    return dict(dan="The equation $\\sqrt{%s} = %s$ is equivalent to which of the following systems?" % (f, g), mc="", sa="", tho=True,
                kq=he(r"%s \ge 0" % g, "%s = %s" % (f, vuong)),
                nh=[(he(r"%s \ge 0" % f, "%s = %s" % (f, vuong)), 4), (he(r"%s \ge 0" % g, "%s = %s" % (f, g)), 5),
                    (he(r"%s \le 0" % g, "%s = %s" % (f, vuong)), 4)],
                giai="The left side is a square root, so it is nonnegative; hence the right side must be nonnegative: $%s \\ge 0$." % g + "\\\\\nThen squaring both sides gives the equivalent equation $%s = %s$." % (f, vuong) + "\\\\\nThe condition $%s \\ge 0$ is not needed because this expression equals a square, so it is already nonnegative." % f)


def L10_C6_B18_TH105_MC_B_01(socau, dang=1):
    r"""Chọn hệ tương đương với phương trình $\sqrt{ax^2+bx+c} = dx+e$."""
    return _ra6(socau, _de_he_tuong_duong6, "MC")


# ---------------------------------------------------------------------- TỰ LUẬN HAI Ý, HAI ĐƠN VỊ KIẾN THỨC
def _tl6(socau, ham_de, dong):
    cau, da_co = "", set()
    while len(da_co) < socau:
        debai, ys = ham_de()
        if (debai, ys[0][0], ys[1][0]) in da_co:
            continue
        da_co.add((debai, ys[0][0], ys[1][0]))
        cau += TL_answer_text(debai, ys, 0, 0, dong)
    return cau


def _y_giai_bpt6(a, b, c, x1, x2):
    """Ý giải bất phương trình bậc hai có hai nghiệm nguyên."""
    chat, nho = random.choice([True, False]), random.choice([True, False])
    dau = ("<" if chat else r"\le") if nho else (">" if chat else r"\ge")
    trong = nho == (a > 0)
    if trong:
        S = (r"\left(%d;\ %d\right)" if chat else r"\left[%d;\ %d\right]") % (x1, x2)
    else:
        S = (r"\left(-\infty;\ %d\right) \cup \left(%d;\ +\infty\right)" if chat else
             r"\left(-\infty;\ %d\right] \cup \left[%d;\ +\infty\right)") % (x1, x2)
    tt = _tam_thuc(a, b, c)
    return ("Solve the inequality $%s %s 0$." % (tt, dau), "S = " + S,
            "The trinomial $%s$ has two roots $x_1 = %d$, $x_2 = %d$ and the coefficient $a = %d %s 0$." % (
                tt, x1, x2, a, ">" if a > 0 else "<") + "\\\\\nThe sign of the trinomial is %s that of $a$ when $x$ is %s the two roots." % (("opposite to", "between") if trong else ("the same as", "outside"))
            + "\\\\\nSo the solution set of the inequality is $S = %s$." % S)


def _de_tl_bbt_can6():
    a, b, c, xi, yi = _bac_hai_dinh6()
    t = _pt_can_nhi_thuc6(1)
    cuc = "smallest" if a > 0 else "largest"
    pt = r"\sqrt{%s} = %s" % (_tam_thuc(*t[0]), _tam_thuc_bac_nhat6(t[1], t[2]))
    return (r"Do the following tasks.",
            [("Make the variation table of the function $y = %s$. Then find the %s value of the function." % (_tam_thuc(a, b, c), cuc),
              "\\text{The %s value is } %d \\text{ at } x = %d" % (cuc, yi, xi),
              "The function has $a = %d %s 0$; the vertex has %s, $y_I = %d$." % (a, ">" if a > 0 else "<", _giai_xi6(a, b, xi), yi)
              + "\\\\\nVariation table:\\\\\n" + _hinh_bang_bien_thien(a, b, c) + "\\\\\nSo the %s value of the function is $%d$, attained at $x = %d$." % (cuc, yi, xi)),
             ("Solve the equation $%s$." % pt, r"x = %d" % t[5][0],
              _giai_can_nhi_thuc6(*t) + "\\\\\nSo the equation has the solution $x = %d$." % t[5][0])])


def L10_C6_TH094_TH105_TL_A_01(socau, dong=1):
    r"""Tự luận hai ý: a) lập bảng biến thiên, tìm giá trị lớn (nhỏ) nhất; b) giải phương trình chứa căn."""
    return _tl6(socau, _de_tl_bbt_can6, dong)


def _de_tl_do_thi_bpt6():
    while True:
        a, h, xi = random.choice([1, -1]), random.choice([1, 2]), random.choice([-3, -2, -1, 1, 2, 3])
        x1, x2, yi = xi - h, xi + h, -a * h * h
        b, c = -2 * a * xi, a * x1 * x2
        if c:
            break
    cac = [(x, a * x * x + b * x + c) for x in range(xi - 2, xi + 3)]
    return ("Given the function $y = %s$." % _tam_thuc(a, b, c),
            [(r"Draw the graph of the function.", "\\text{The parabola with vertex } I\\left(%d;\\ %d\\right)" % (xi, yi),
              "The graph is the parabola with vertex $I\\left(%d;\\ %d\\right)$ and axis of symmetry $x = %d$; it opens %s." % (
                  xi, yi, xi, "upward" if a > 0 else "downward") + "\\\\\nThe parabola passes through the points %s." % ", ".join(r"$\left(%d;\ %d\right)$" % t for t in cac if t[0] != xi) + "\\\\\n"
              + _hinh_parabol_luoi(a, xi, yi)),
             _y_giai_bpt6(a, b, c, x1, x2)])


def L10_C6_TH095_TH101_TL_A_01(socau, dong=1):
    r"""Tự luận hai ý: a) vẽ đồ thị hàm số bậc hai; b) giải bất phương trình bậc hai."""
    return _tl6(socau, _de_tl_do_thi_bpt6, dong)


def _de_tl_bpt_can6():
    a, b, c, x1, x2 = _bo_bac_hai_dep()
    t = _pt_hai_tam_thuc6(1)
    pt = r"\sqrt{%s} = \sqrt{%s}" % (_tam_thuc(*t[0]), _tam_thuc(*t[1]))
    if b == 0 or c == 0:
        return _de_tl_bpt_can6()
    return (r"Do the following tasks.",
            [_y_giai_bpt6(a, b, c, x1, x2),
             ("Solve the equation $%s$." % pt, r"x = %d" % t[4][0],
              _giai_hai_can6(*t) + "\\\\\nSo the equation has the solution $x = %d$." % t[4][0])])


def L10_C6_TH101_TH104_TL_A_01(socau, dong=1):
    r"""Tự luận hai ý: a) giải bất phương trình bậc hai; b) giải phương trình hai căn bằng nhau."""
    return _tl6(socau, _de_tl_bpt_can6, dong)


# ======================================================================
# ĐỐI CHIẾU SGK, SBT TOÁN 10 (Kết nối tri thức) - BỔ SUNG DẠNG CÒN THIẾU
# CLAUDE THEM 31/12/2026 - cô Lan duyệt bảng dạng (dòng 1-23) ngày 31/12/2026; ID mới do Claude đặt, cô kiểm tra lại.
# Chỉ lấy ý tưởng dạng bài; lời, số liệu, bối cảnh tự viết. Mã lỗi ghi ngay ở từng phương án nhiễu (bảng data/ma_loi/L10_C6.json).
# ======================================================================
_XD6 = "\\\\\n"


def _tap_so6(ds):
    return r"\left\{%s\right\}" % r";\ ".join(str(v) for v in ds)


def _doan6(a, b, kin=True):
    """Đoạn [a; b] hoặc khoảng (a; b); None là vô cực."""
    t = r"\left(-\infty" if a is None else (r"\left[%s" if kin else r"\left(%s") % a
    p = r"+\infty\right)" if b is None else (r"%s\right]" if kin else r"%s\right)") % b
    return t + r";\ " + p


# ---------------------------------------------------------------------- NB087_C: tập xác định, tập giá trị từ bảng
def _de_bang_tap6(mc):
    xs = sorted(random.sample(range(-6, 10), 6))
    ys = random.sample([v for v in range(-5, 12) if v not in xs], 4)
    ys = ys + random.sample(ys, 2)
    random.shuffle(ys)
    X, Y = sorted(xs), sorted(set(ys))
    bang = (r"\begin{center}\begin{tabular}{|c|c|c|c|c|c|c|}\hline $x$ & %s \\\hline $y$ & %s \\\hline\end{tabular}\end{center}"
            % (" & ".join("$%d$" % v for v in xs), " & ".join("$%d$" % v for v in ys)))
    dan = mot_cach(r"The table below gives the corresponding values of two quantities $x$ and $y$, where $y$ is a function of $x$. || The function $y = f(x)$ is given by the following table of values.") + bang
    giai = (r"The domain consists of the values of $x$ in the table: $%s$." % _tap_so6(X) + _XD6
            + r"The range consists of the values of $y$ in the table, each value written once: $%s$." % _tap_so6(Y))
    if not mc:
        return dict(dan=dan, mc="", sa=r"How many elements does the range of the function have?", kq=4,
                    nh=[(6, 12), (Y[-1] - Y[0] + 1, 10), (8, None), (3, None)], giai=giai + _XD6 + r"So the range has $4$ elements.")
    hoi_gt = random.choice([True, False])
    dung, kia = (Y, X) if hoi_gt else (X, Y)
    b = lambda s: "$%s$" % s
    nh = [(b(_tap_so6(kia)), 2), (b(_doan6(dung[0], dung[-1])), 10), (b(_tap_so6([dung[0], dung[-1]])), 11)]
    return dict(dan=dan, mc=(r"The range of the function is" if hoi_gt else r"The domain of the function is"), sa="",
                kq=b(_tap_so6(dung)), nh=nh, giai=giai, tho=True)


def L10_C6_B15_NB087_MC_C_01(socau, dang=1):
    r"""Tập xác định, tập giá trị của hàm số cho bằng bảng."""
    return _ra6(socau, lambda: _de_bang_tap6(True), "MC")


def L10_C6_B15_NB087_SA_C_01(socau):
    r"""Trả lời ngắn: số phần tử của tập giá trị khi hàm số cho bằng bảng (cặp với MC_C)."""
    return _ra6(socau, lambda: _de_bang_tap6(False), "SA")


# ---------------------------------------------------------------------- NB087_A_03: mẫu bậc hai, căn ở mẫu, tổng hai căn
def _de_txd6(mc):
    kieu = random.choice(["mau2", "canmau", "haican"] if mc else ["mau2", "canmau"])
    b = lambda s: "$D = %s$" % s
    R = r"\mathbb{R}"
    if kieu == "mau2":
        r1, r2 = sorted(random.sample([v for v in range(-6, 7) if v], 2))
        if r1 + r2 == 0:
            return _de_txd6(mc)
        p = random.choice([r1, random.choice([v for v in range(-5, 6) if v not in (r1, r2, 0)])])
        ct = r"\dfrac{%s}{%s}" % (_tam_thuc_bac_nhat6(1, -p), _tam_thuc(1, -r1 - r2, r1 * r2))
        giai = (r"The function is defined when $%s \ne 0 \Leftrightarrow x \ne %d$ and $x \ne %d$."
                % (_tam_thuc(1, -r1 - r2, r1 * r2), r1, r2))
        if p == r1:
            giai += _XD6 + r"Do not simplify the fraction before finding the domain, because the condition $x \ne %d$ would be lost." % r1
        kq = R + r" \setminus " + _tap_so6([r1, r2])
        nh = [(b(R + r" \setminus " + _tap_so6([r2 if p == r1 else r1])), 13), (b(R + r" \setminus " + _tap_so6([-r2, -r1])), 80),
              (b(R), 91), (b(_doan6(r1, r2, False)), None)]
        sa = (r"The function $y = %s$ has domain $\mathbb{R} \setminus \left\{m;\ n\right\}$, where $m < n$. Find $n - m$."
              % ct, r2 - r1, [(abs(r1 + r2), 80), (r2, 13), (r1 * r2, None)], r"So $n - m = %d - %s = %d$." % (r2, _so6(r1), r2 - r1))
    elif kieu == "canmau":
        a, r = random.choice([1, 2, 3, -1, -2]), random.choice([v for v in range(-6, 8) if v])
        bt = _tam_thuc_bac_nhat6(a, -a * r)
        ct = r"\dfrac{%d}{\sqrt{%s}}" % (random.randint(1, 6), bt)
        kq = _doan6(r, None, False) if a > 0 else _doan6(None, r, False)
        kin = r"\left[%d;\ +\infty\right)" % r if a > 0 else r"\left(-\infty;\ %d\right]" % r
        giai = (r"The square root is in the denominator, so the expression under the root must be positive: $%s > 0 \Leftrightarrow x %s %d$."
                % (bt, ">" if a > 0 else "<", r))
        nh = [(b(kin), 91), (b(R + r" \setminus " + _tap_so6([r])), 7),
              (b(_doan6(None, r, False) if a > 0 else _doan6(r, None, False)), 92 if a > 0 else 94)]
        sa = ((r"Find the least integer in the domain of the function $y = %s$." if a > 0 else
               r"Find the greatest integer in the domain of the function $y = %s$.") % ct, r + (1 if a > 0 else -1),
              [(r, 91), (-r, 80), (r + (2 if a > 0 else -2), None)], r"So the required integer is $%d$." % (r + (1 if a > 0 else -1)))
    else:
        p, q = random.randint(-4, 2), random.randint(3, 8)
        k = random.choice([1, 2])
        ct = r"\sqrt{%s} + \sqrt{%s}" % (_tam_thuc_bac_nhat6(k, -k * p), "%d - x" % q)
        kq = _doan6(p, q)
        giai = (r"The function is defined when $%s \ge 0$ and $%d - x \ge 0$, that is $x \ge %d$ and $x \le %d$."
                % (_tam_thuc_bac_nhat6(k, -k * p), q, p, q))
        nh = [(b(_doan6(p, q, False)), 1), (b(r"\left(-\infty;\ %d\right] \cup \left[%d;\ +\infty\right)" % (p, q)), 6),
              (b(r"\left[%d;\ +\infty\right)" % p), 6)]
    if mc:
        return dict(dan=mot_cach(r"Find the domain $D$ of the function $y = %s$. || The domain $D$ of the function $y = %s$ is") % ct,
                    mc="", sa="", kq=b(kq), nh=nh, tho=True, giai=giai + _XD6 + "So %s." % b(kq))
    return dict(dan=sa[0], mc="", sa="", kq=sa[1], nh=_nhieu6(sa[1], sa[2], lambda u: sa[1] + u), giai=giai + _XD6 + sa[3])


def L10_C6_B15_NB087_MC_A_03(socau, dang=1):
    r"""Tập xác định: mẫu là tam thức bậc hai, căn ở mẫu, tổng hai căn."""
    return _ra6(socau, lambda: _de_txd6(True), "MC")


def L10_C6_B15_NB087_SA_A_03(socau):
    r"""Trả lời ngắn: tập xác định khi mẫu là tam thức bậc hai hoặc căn ở mẫu (cặp với MC_A_03)."""
    return _ra6(socau, lambda: _de_txd6(False), "SA")


# ---------------------------------------------------------------------- NB087_D: tập giá trị từ công thức
def _de_tap_gia_tri_ct6(mc):
    b = lambda s: "$%s$" % s
    R = r"\mathbb{R}"
    if mc and random.choice([True, False]):
        a, k = random.choice([-3, -2, -1, 1, 2, 3]), random.choice([-5, -3, -2, 0, 1, 2, 4])
        ct = _tam_thuc(a, 0, k)
        dung = r"\left[%d;\ +\infty\right)" % k if a > 0 else r"\left(-\infty;\ %d\right]" % k
        nguoc = r"\left(-\infty;\ %d\right]" % k if a > 0 else r"\left[%d;\ +\infty\right)" % k
        ho = _doan6(k, None, False) if a > 0 else _doan6(None, k, False)
        dau = r"\ge" if a > 0 else r"\le"
        giai = (r"For every $x \in \mathbb{R}$ we have $x^2 \ge 0$, so $%s %s 0$ and hence $y %s %d$; equality holds when $x = 0$."
                % (_tam_thuc(a, 0, 0), dau, dau, k) + _XD6 + r"So the range of the function is $%s$." % dung)
        return dict(dan=mot_cach(r"The range of the function $y = %s$ is || Find the range of the function $y = %s$.") % ct, mc="", sa="",
                    kq=b(dung), nh=[(b(nguoc), 14), (b(R), 15), (b(ho), 1)], giai=giai, tho=True)
    a, c = random.choice([-3, -2, -1, 1, 2, 3]), random.choice([v for v in range(-6, 7) if v])
    u = random.randint(-3, 2)
    v = u + random.randint(2, 5)
    fu, fv = a * u + c, a * v + c
    lo, hi = min(fu, fv), max(fu, fv)
    ct = _tam_thuc_bac_nhat6(a, c)
    dan = r"Consider the function $y = %s$ with $x \in \left[%d;\ %d\right]$. " % (ct, u, v)
    giai = (r"When $x = %d$, $y = %d$; when $x = %d$, $y = %d$." % (u, fu, v, fv) + _XD6
            + r"The graph is a line segment, so $y$ takes every value from $%d$ to $%d$: the range is $\left[%d;\ %d\right]$."
            % (lo, hi, lo, hi))
    if mc:
        if (u, v) == (lo, hi):
            return _de_tap_gia_tri_ct6(mc)
        nh = _nhieu6(b(_doan6(lo, hi)), [(b(_doan6(u, v)), 2), (b(R), 15), (b(_doan6(lo, hi, False)), 1)])
        return dict(dan=dan + r"The range of the function is", mc="", sa="", kq=b(_doan6(lo, hi)), nh=nh, giai=giai, tho=True)
    kq = hi - lo + 1
    return dict(dan=dan + r"How many integers are in the range of the function?", mc="", sa="", kq=kq,
                nh=_nhieu6(kq, [(kq - 1, 5), (v - u + 1, 2)], lambda t: kq + t),
                giai=giai + _XD6 + r"This interval contains $%d - %s + 1 = %d$ integers." % (hi, _so6(lo), kq))


def L10_C6_B15_NB087_MC_D_01(socau, dang=1):
    r"""Tập giá trị của hàm số bậc nhất trên một đoạn, của hàm số $y = ax^2 + k$ (cho bằng công thức)."""
    return _ra6(socau, lambda: _de_tap_gia_tri_ct6(True), "MC")


def L10_C6_B15_NB087_SA_D_01(socau):
    r"""Trả lời ngắn: số số nguyên thuộc tập giá trị, hàm số cho bằng công thức (cặp với MC_D)."""
    return _ra6(socau, lambda: _de_tap_gia_tri_ct6(False), "SA")


# ---------------------------------------------------------------------- TH088_A_04: hàm số cho bằng biểu đồ
def _hinh_cot6(xs, ys):
    """Biểu đồ cột có lưới ngang và số trên hai trục."""
    n, cao = len(xs), max(ys) + 1
    ra = [r"\begin{tikzpicture}[>=stealth,x=0.75cm,y=0.45cm]"]
    for v in range(1, cao + 1):
        ra.append(r"\draw[help lines,line width=0.2pt] (0,%d) -- (%d,%d);\node[left] at (0,%d) {\scriptsize $%d$};"
                  % (v, n + 1, v, v, v))
    for i, (x, y) in enumerate(zip(xs, ys)):
        ra.append(r"\draw[fill=gray!40] (%s,0) rectangle (%s,%d);\node[below] at (%d,0) {\scriptsize $%d$};"
                  % (_toa6(i + 0.7), _toa6(i + 1.3), y, i + 1, x))
    ra.append(r"\draw[->] (0,0) -- (%s,0) node[right]{\footnotesize $x$};" % _toa6(n + 1.2))
    ra.append(r"\draw[->] (0,0) -- (0,%s) node[left]{\footnotesize $y$};" % _toa6(cao + 0.8))
    ra.append(r"\end{tikzpicture}")
    return "\n".join(ra)


def _de_bieu_do6():
    dau = random.randint(1, 4)
    xs = [dau + i for i in range(5)]
    ys = random.sample(range(1, 10), 5)
    i, j = random.sample(range(5), 2)
    fi, fj = ys[i], ys[j]
    cong = random.choice([True, False])
    if not cong and fi < fj:
        i, j, fi, fj = j, i, fj, fi
    fk = ys[i + 1] if i < 4 else ys[i - 1]                  # đọc nhầm cột bên cạnh
    dau_, kq = ("+", fi + fj) if cong else ("-", fi - fj)
    bt = r"f\left(%d\right) %s f\left(%d\right)" % (xs[i], dau_, xs[j])
    nh = _nhieu6(kq, [(xs[i] + xs[j] if cong else abs(xs[i] - xs[j]), 5), (fk + fj if cong else abs(fk - fj), 11), (fi - fj if cong else fi + fj, None)],
                 lambda t: kq + t)
    if len(nh) != 3 or not any(m for _, m in nh):
        return _de_bieu_do6()
    return dict(dan=mot_cach(r"The chart in the figure gives the function $y = f(x)$: the height of the column labeled $x$ is the value $f(x)$. || The function $y = f(x)$ is given by the column chart in the figure; the column labeled $x$ has height $f(x)$."),
                mc=r" The result of $%s$ is" % bt, sa=r" Find $%s$." % bt, kq=kq, nh=nh, hinh=_hinh_cot6(xs, ys),
                giai=r"Read the heights of the columns: $f\left(%d\right) = %d$, $f\left(%d\right) = %d$." % (xs[i], fi, xs[j], fj) + _XD6
                     + r"So $%s = %d %s %d = %d$." % (bt, fi, dau_, fj, kq))


def L10_C6_B15_TH088_MC_A_04(socau, dang=1):
    r"""Tính giá trị của hàm số cho bằng biểu đồ."""
    return _ra6(socau, _de_bieu_do6, "MC")


def L10_C6_B15_TH088_SA_A_04(socau):
    r"""Trả lời ngắn: giá trị của hàm số cho bằng biểu đồ (cặp với MC_A_04)."""
    return _ra6(socau, _de_bieu_do6, "SA")


# ---------------------------------------------------------------------- TH088_B: biết giá trị của hàm số, tìm x
def _de_tim_x6(mc):
    if random.choice([True, False]):
        a, c = random.choice([-4, -3, -2, 2, 3, 4]), random.choice([v for v in range(-7, 8) if v])
        x = random.choice([v for v in range(-6, 7) if v])
        k = a * x + c
        nh = _nhieu6(x, [(a * k + c, 8), (-x, 80), (a * x, 82)], lambda t: x + t)
        return dict(dan=r"Given the function $f(x) = %s$. " % _tam_thuc_bac_nhat6(a, c),
                    mc=r"The value of $x$ such that $f(x) = %d$ is" % k, sa=r"Find $x$ such that $f(x) = %d$." % k, kq=x, nh=nh,
                    giai=r"$f(x) = %d \Leftrightarrow %s = %d \Leftrightarrow %dx = %d \Leftrightarrow x = %d$."
                         % (k, _tam_thuc_bac_nhat6(a, c), k, a, a * x, x))
    a, c = random.choice([-3, -2, -1, 1, 2, 3]), random.randint(-6, 6)
    x = random.randint(2, 6)
    k = a * x * x + c
    ct = _tam_thuc(a, 0, c)
    dan = r"Given the function $f(x) = %s$. " % ct
    giai = r"$f(x) = %d \Leftrightarrow %s = %d \Leftrightarrow x^2 = %d \Leftrightarrow x = %d$ or $x = -%d$." % (
        k, ct, k, x * x, x, x)
    if mc:
        g = lambda s: "$%s$" % s
        return dict(dan=dan + r"All values of $x$ such that $f(x) = %d$ are" % k, mc="", sa="", tho=True, giai=giai,
                    kq=g(r"x = %d;\ x = -%d" % (x, x)),
                    nh=[(g("x = %d" % x), 9), (g("x = -%d" % x), 9), (g(r"x = %d;\ x = -%d" % (x * x, x * x)), 10)])
    return dict(dan=dan + r"Find the positive number $x$ such that $f(x) = %d$." % k, mc="", sa="", kq=x,
                nh=_nhieu6(x, [(x * x, 10), (-x, None)], lambda t: x + t), giai=giai + _XD6 + r"Since $x > 0$, $x = %d$." % x)


def L10_C6_B15_TH088_MC_B_01(socau, dang=1):
    r"""Biết giá trị của hàm số, tìm $x$."""
    return _ra6(socau, lambda: _de_tim_x6(True), "MC")


def L10_C6_B15_TH088_SA_B_01(socau):
    r"""Trả lời ngắn: biết giá trị của hàm số, tìm $x$ (cặp với MC_B)."""
    return _ra6(socau, lambda: _de_tim_x6(False), "SA")


# ---------------------------------------------------------------------- TH090_B: đồng biến, nghịch biến từ công thức
def _de_don_dieu_ct6(mc):
    if not mc:
        a, c, d = random.choice([-7, -6, -5, -4, -3, -2, 2, 3, 4, 5, 6, 7]), random.randint(1, 9), random.randint(2, 6)
        kq = abs(a) * d
        tg = "increases" if a > 0 else "decreases"
        return dict(dan=r"Given the function $y = %s$. When $x$ increases by $%d$ units, $y$ %s by how many units?"
                        % (_tam_thuc_bac_nhat6(a, c), d, tg), mc="", sa="", kq=kq,
                    nh=_nhieu6(kq, [(abs(a), 9), (kq + c, 10)], lambda t: kq + t),
                    giai=r"$\left[%d\left(x + %d\right) + %d\right] - \left(%dx + %d\right) = %d\cdot %d = %d$."
                         % (a, d, c, a, c, a, d, a * d) + _XD6 + r"So $y$ %s by $%d$ units." % (tg, kq))
    b = lambda s: "$y = %s$" % s
    dong = random.choice([True, False])
    ten = "increasing" if dong else "decreasing"
    if random.choice([True, False]):
        s = 1 if dong else -1
        a1, a2, a3 = (random.randint(2, 6) for _ in range(3))
        c1, c2, c3 = (random.choice([v for v in range(-7, 8) if v]) for _ in range(3))
        kq = b(_tam_thuc_bac_nhat6(s * a1, c1))
        nh = [(b(_tam_thuc_bac_nhat6(-s * a2, c2)), 7), (b(_tam_thuc(s * a3, 0, 0)), 8), (b(_tam_thuc(-s * a3, 0, c3)), 8)]
        giai = (r"The function $y = ax + b$ is increasing on $\mathbb{R}$ when $a > 0$ and decreasing on $\mathbb{R}$ when $a < 0$. A function of the form $y = ax^2 + c$ changes direction at $x = 0$, so it is neither increasing nor decreasing on all of $\mathbb{R}$."
                + _XD6 + r"So the function that is %s on $\mathbb{R}$ is %s." % (ten, kq))
        return dict(dan=mot_cach(r"Which of the following functions is %s on $\mathbb{R}$? || Among the functions below, which one is %s on $\mathbb{R}$?")
                        % ten, mc="", sa="", kq=kq, nh=nh, giai=giai, tho=True)
    a = random.choice([-5, -4, -3, -2, 2, 3, 4, 5])
    am, duong = r"$\left(-\infty;\ 0\right)$", r"$\left(0;\ +\infty\right)$"
    kq, sai = (duong, am) if (a > 0) == dong else (am, duong)
    lech = random.randint(1, 4)
    giai = (r"The graph of $y = %s$ is a parabola with vertex $O$ opening %s, so the function is %s on $\left(-\infty;\ 0\right)$ and %s on $\left(0;\ +\infty\right)$." % (_tam_thuc(a, 0, 0), "upward" if a > 0 else "downward",
                                               "decreasing" if a > 0 else "increasing", "increasing" if a > 0 else "decreasing"))
    return dict(dan=r"The function $y = %s$ is %s on which of the following intervals?" % (_tam_thuc(a, 0, 0), ten), mc="", sa="", kq=kq,
                nh=[(sai, 7), (r"$\left(-\infty;\ +\infty\right)$", 8), (r"$\left(-%d;\ %d\right)$" % (lech, lech), 4)],
                giai=giai, tho=True)


def L10_C6_B15_TH090_MC_B_01(socau, dang=1):
    r"""Tính đồng biến, nghịch biến của hàm số $y = ax + b$, $y = ax^2$ cho bằng công thức."""
    return _ra6(socau, lambda: _de_don_dieu_ct6(True), "MC")


def L10_C6_B15_TH090_SA_B_01(socau):
    r"""Trả lời ngắn: $y$ tăng (giảm) bao nhiêu khi $x$ tăng, hàm số $y = ax + b$ (cặp với MC_B)."""
    return _ra6(socau, lambda: _de_don_dieu_ct6(False), "SA")


# ---------------------------------------------------------------------- VD092: thuê theo ngày, điện, nước, hai xe
def _bo_thue6():
    n0 = random.choice([2, 3])
    p1 = random.choice([500, 600, 700, 800, 900])
    p2 = p1 - random.choice([100, 150, 200])
    vat, don = random.choice([(r"a self-drive car", r"the car rental"), (r"a hotel room", r"the room rental"),
                              (r"a trade fair booth", r"the booth rental")])
    dan = (mot_cach(r"The price of renting %s is $%d$ thousand VND per day for the first $%d$ days and $%d$ thousand VND for each following day. || When renting %s, a customer pays $%d$ thousand VND per day for the first $%d$ days and $%d$ thousand VND for each day after that.")
           % (vat, p1, n0, p2))
    ham = (r"Let $x$ be the number of rental days and $T(x)$ (thousand VND) the amount to pay. We have $T(x) = \begin{cases} %dx & \text{if } 0 < x \le %d \\ %d + %d\left(x - %d\right) & \text{if } x > %d \end{cases}$." % (p1, n0, p1 * n0, p2, n0, n0))
    return n0, p1, p2, don, dan, ham


def _de_thue_thuan6():
    n0, p1, p2, don, dan, ham = _bo_thue6()
    x = n0 + random.randint(2, 7)
    kq = p1 * n0 + p2 * (x - n0)
    nh = _nhieu6(kq, [(p1 * x, 6), (p2 * x, 6), (p1 * n0 + p2 * x, 8), (p2 * (x - n0), 7)])
    return dict(dan=dan, mc=r" The amount to pay for %s for $%d$ days is" % (don, x), dv=" thousand VND",
                sa=r" Find the amount to pay for %s for $%d$ days (in thousand VND)." % (don, x), kq=kq, nh=nh,
                giai=ham + _XD6 + r"Since $%d > %d$, $T\left(%d\right) = %d + %d\cdot\left(%d - %d\right) = %d$ (thousand VND)."
                     % (x, n0, x, p1 * n0, p2, x, n0, kq))


def L10_C6_B15_VD092_MC_A_03(socau, dang=1):
    r"""Thuê xe, thuê phòng theo ngày (VD): hàm số bậc nhất trên từng khoảng."""
    return _ra6(socau, _de_thue_thuan6, "MC")


def L10_C6_B15_VD092_SA_A_03(socau):
    r"""Trả lời ngắn - thuê xe, thuê phòng theo ngày (cặp với MC_A_03)."""
    return _ra6(socau, _de_thue_thuan6, "SA")


def _de_thue_nguoc6():
    n0, p1, p2, don, dan, ham = _bo_thue6()
    them = random.randint(3, 9)
    M = (p1 * n0 + p2 * them) // 100 * 100 + 100
    d = M - p1 * n0
    them = d // p2
    kq = n0 + them
    nh = _nhieu6(kq, [(them, 4), (M // p1, 6), (kq + 1, 9), (M // p2, 6)], lambda t: kq + 1 + t)
    return dict(dan=dan + r" A person has $%d$ thousand VND for %s." % (M, don), dv=r" days",
                mc=r" What is the greatest number of consecutive days that this person can rent?", sa=r" What is the greatest number of consecutive days that this person can rent?",
                kq=kq, nh=nh,
                giai=ham + _XD6 + r"Since $%d > %d$, the person can rent for more than $%d$ days: $%d + %d\left(x - %d\right) \le %d \Leftrightarrow x - %d \le \dfrac{%d}{%d}$." % (M, p1 * n0, n0, p1 * n0, p2, n0, M, n0, d, p2) + _XD6
                     + r"The greatest integer satisfying this is $x - %d = %d$, that is $x = %d$." % (n0, them, kq))


def L10_C6_B15_VD092_MC_B_05(socau, dang=1):
    r"""Thuê xe, thuê phòng theo ngày (VDC): biết số tiền, tìm số ngày nhiều nhất."""
    return _ra6(socau, _de_thue_nguoc6, "MC")


def L10_C6_B15_VD092_SA_B_05(socau):
    r"""Trả lời ngắn - biết số tiền, tìm số ngày thuê nhiều nhất (cặp với MC_B_05)."""
    return _ra6(socau, _de_thue_nguoc6, "SA")


def _de_bac_thang_dien_nuoc6():
    dien = random.choice([True, False])
    w = 50 if dien else 10
    g1 = random.choice([1800, 1900, 2000] if dien else [6000, 7000, 8000])
    g2 = g1 + random.choice([100, 200] if dien else [1000, 2000])
    g3 = g2 + random.choice([300, 400, 500] if dien else [2000, 3000])
    x = 2 * w + random.choice([10, 20, 30, 40, 50, 60, 80] if dien else range(3, 13))
    m1, m2, m3 = g1 * w // 1000, g2 * w // 1000, g3 * (x - 2 * w)
    if m3 % 1000:
        return _de_bac_thang_dien_nuoc6()
    m3 //= 1000
    kq = m1 + m2 + m3
    ten, dvi = (r"electricity", "kWh") if dien else (r"water", "m$^3$")
    n = lambda v: r"%d\,%03d" % (v // 1000, v % 1000)
    dan = (r"Suppose the monthly household %s bill is computed in three tiers: the first $%d$ %s cost $%s$ VND/%s; from above $%d$ %s to $%d$ %s the price is $%s$ VND/%s; the part above $%d$ %s costs $%s$ VND/%s. This month An's family uses $%d$ %s."
           % (ten, w, dvi, n(g1), dvi, w, dvi, 2 * w, dvi, n(g2), dvi, 2 * w, dvi, n(g3), dvi, x, dvi))
    s = lambda v: _xx6(v / 1000.0, 1)
    nh = _nhieu6(kq, [(g3 * x // 1000, 6), (m1 + g3 * (x - w) // 1000, 7), (m1 + 2 * m2 + m3, 8), (m1 + m3, 7)])
    return dict(dan=dan, mc=r" The amount An's family has to pay is", sa=r" Find the amount An's family has to pay (in thousand VND).",
                kq=kq, nh=nh, dv=" thousand VND",
                giai=r"Compute in thousand VND. Tier one: $%d\cdot %s = %d$. Tier two: $%d\cdot %s = %d$. Tier three: $\left(%d - %d\right)\cdot %s = %d$." % (w, s(g1), m1, w, s(g2), m2, x, 2 * w, s(g3), m3) + _XD6
                     + r"The amount to pay: $%d + %d + %d = %d$ (thousand VND)." % (m1, m2, m3, kq))


def L10_C6_B15_VD092_MC_B_06(socau, dang=1):
    r"""Tiền điện, tiền nước tính theo ba bậc (VDC)."""
    return _ra6(socau, _de_bac_thang_dien_nuoc6, "MC")


def L10_C6_B15_VD092_SA_B_06(socau):
    r"""Trả lời ngắn - tiền điện, tiền nước theo ba bậc (cặp với MC_B_06)."""
    return _ra6(socau, _de_bac_thang_dien_nuoc6, "SA")


def _de_duoi_kip6():
    while True:
        cham, v1, xe, v2 = random.choice([(r"group of cyclists", 12, r"motorbike", 36), (r"group of cyclists", 15, r"motorbike", 40), (r"truck", 40, r"car", 60),
                                          (r"group of cyclists", 12, r"motorbike", 32), (r"truck", 45, r"car", 70), (r"truck", 50, r"car", 75)])
        k, d = random.choice([1, 1.5, 2]), random.choice([0, 0, 4, 6, 10])
        t = (v2 * k + d) / float(v2 - v1)
        kq = v1 * t
        if _dep6(t, 2) and _dep6(kq, 1) and len(_xx6(kq)) <= 4 and t <= 6:
            break
    h0 = random.randint(6, 8)
    gio = lambda g: (r"$%d$:$30$ a.m." if g % 1 else r"$%d$ a.m.") % int(g)
    dan = (r"At %s, a %s leaves a school and travels at a constant speed of $%d$ km/h. At %s, a %s travels along the same road in the same direction at a constant speed of $%d$ km/h, starting from " % (gio(h0), cham, v1, gio(h0 + k), xe, v2))
    dan += (r"a warehouse $%d$ km behind the school." % d) if d else r"the school."
    nh = _nhieu6(_xx6(kq), [(_xx6(v1 * k), 10), (_xx6(v2 * t), 11), (_xx6(t), 12)], lambda u: _xx6(kq + 2 * u))
    y2 = r"%d\left(t - %s\right)" % (v2, _xx6(k)) + (" - %d" % d if d else "")
    return dict(dan=dan, mc=r" How many kilometers from the school do the two meet?", sa=r" How many kilometers from the school do the two meet?",
                kq=_xx6(kq), nh=nh, dv=" km",
                giai=r"Let $t$ (hours) be the time counted from %s. The distance from the school is $y_1 = %dt$ for the first vehicle and $y_2 = %s$ for the second one (km, with $t \ge %s$)." % (gio(h0), v1, y2, _xx6(k)) + _XD6
                     + r"They meet when $%dt = %s \Leftrightarrow t = %s$." % (v1, y2, _xx6(t)) + _XD6
                     + r"At that time they are $%d\cdot %s = %s$ (km) from the school." % (v1, _xx6(t), _xx6(kq)))


def L10_C6_B15_VD092_MC_C_01(socau, dang=1):
    r"""Hai xe đuổi kịp nhau (VDC): lập hai hàm số bậc nhất theo thời gian."""
    return _ra6(socau, _de_duoi_kip6, "MC")


def L10_C6_B15_VD092_SA_C_01(socau):
    r"""Trả lời ngắn - hai xe đuổi kịp nhau (cặp với MC_C)."""
    return _ra6(socau, _de_duoi_kip6, "SA")


# ---------------------------------------------------------------------- TH094_B: tập giá trị của hàm số bậc hai
def _de_tgt_bac_hai6(mc):
    a, b, c, xi, yi = _bac_hai_dinh6(m=4, n=8)
    ct = _tam_thuc(a, b, c)
    fd = a * xi * xi - b * xi + c                     # f(-x_I): nhầm dấu hoành độ đỉnh
    doan = lambda v: r"\left[%d;\ +\infty\right)" % v if a > 0 else r"\left(-\infty;\ %d\right]" % v
    nguoc = r"\left(-\infty;\ %d\right]" % yi if a > 0 else r"\left[%d;\ +\infty\right)" % yi
    giai = (_giai_xi6(a, b, xi) + r", $y_I = %s = %d$." % (_thay6(a, b, c, xi), yi) + _XD6
            + r"Since $a = %d %s 0$, $%d$ is the %s value of the function. The range is $%s$."
            % (a, ">" if a > 0 else "<", yi, "smallest" if a > 0 else "largest", doan(yi)))
    if mc:
        g = lambda s: "$%s$" % s
        return dict(dan=mot_cach(r"The range of the function $y = %s$ is || Find the range of the function $y = %s$. || The function $y = %s$ has range") % ct, mc="", sa="",
                    kq=g(doan(yi)), nh=_nhieu6(g(doan(yi)), [(g(nguoc), 3), (g(doan(xi)), 2), (g(doan(fd)), 1), (g(doan(-yi)), 80)]), giai=giai, tho=True)
    return dict(dan=r"The function $y = %s$ has range $%s$. Find $m$." % (ct, r"\left[m;\ +\infty\right)" if a > 0 else r"\left(-\infty;\ m\right]"),
                mc="", sa="", kq=yi, nh=_nhieu6(yi, [(xi, 2), (fd, 1), (-yi, 80)], lambda t: yi + t),
                giai=giai + _XD6 + r"So $m = %d$." % yi)


def L10_C6_B16_TH094_MC_B_01(socau, dang=1):
    r"""Tập giá trị của hàm số bậc hai cho bằng công thức."""
    return _ra6(socau, lambda: _de_tgt_bac_hai6(True), "MC")


def L10_C6_B16_TH094_SA_B_01(socau):
    r"""Trả lời ngắn: đầu mút của tập giá trị hàm số bậc hai (cặp với MC_B)."""
    return _ra6(socau, lambda: _de_tgt_bac_hai6(False), "SA")


# ---------------------------------------------------------------------- TH097_A_04: dấu của b, dấu của biệt thức
def _hinh_parabol_tron6(a, xi, yi):
    """Parabol trên hệ trục, không ghi số (để hỏi dấu của các hệ số)."""
    t = math.sqrt(4.0 / abs(a))
    y1, y2 = (min(yi, 0) - 0.7, max(yi + 4, 0) + 0.7) if a > 0 else (min(yi - 4, 0) - 0.7, max(yi, 0) + 0.9)
    x1, x2 = min(xi - t, 0) - 0.7, max(xi + t, 0) + 0.8
    return (r"\begin{tikzpicture}[>=stealth,x=0.6cm,y=0.5cm,line join=round]"
            r"\draw[->] (%s,0) -- (%s,0) node[below]{\footnotesize $x$};" % (_toa6(x1), _toa6(x2)) +
            r"\draw[->] (0,%s) -- (0,%s) node[left]{\footnotesize $y$};" % (_toa6(y1), _toa6(y2)) +
            r"\node[below %s,inner sep=1.5pt] at (0,0) {\footnotesize $O$};" % ("left" if xi > 0 else "right") +
            r"\draw[very thick,smooth,samples=80,domain=%s:%s] plot(\x,{(%s)*(\x-(%s))*(\x-(%s))+(%s)});"
            % (_toa6(xi - t), _toa6(xi + t), _toa6(a), _toa6(xi), _toa6(xi), _toa6(yi)) +
            r"\draw[dashed] (%s,0) -- (%s,%s);" % (_toa6(xi), _toa6(xi), _toa6(yi)) + r"\end{tikzpicture}")


def _de_dau_b_delta6():
    d = lambda v: ">" if v > 0 else "<"
    a = random.choice([1, -1])
    if random.choice([True, False]):
        xi, yi = random.choice([-2, -1.5, 1.5, 2]), random.choice([-2, -1.5, 1.2, 1.8])
        sb, sd = -a * xi, -a * yi                     # dấu của b và của biệt thức
        pa = lambda u, v: r"$b %s 0$ and $\Delta %s 0$" % (d(u), d(v))
        return dict(dan=mot_cach(r"The parabola in the figure is the graph of the function $y = ax^2 + bx + c$ with discriminant $\Delta = b^2 - 4ac$. || Given the function $y = ax^2 + bx + c$ with the graph shown in the figure and $\Delta = b^2 - 4ac$."),
                    mc=r" Which of the following statements is true?", sa="", kq=pa(sb, sd), tho=True, hinh=_hinh_parabol_tron6(a, xi, yi),
                    nh=[(pa(-sb, sd), 7), (pa(sb, -sd), 16), (pa(-sb, -sd), None)],
                    giai=r"The parabola opens %s, so $a %s 0$. The vertex is %s the vertical axis, so $-\dfrac{b}{2a} %s 0$, hence $b %s 0$."
                         % ("upward" if a > 0 else "downward", d(a), "to the right of" if xi > 0 else "to the left of", d(xi), d(sb)) + _XD6
                         + r"The parabola %s, so $\Delta %s 0$." % (r"meets the horizontal axis at two distinct points" if sd > 0
                                                                else r"does not meet the horizontal axis", d(sd)))
    pa = lambda u, dau: r"$a %s 0$ and $\Delta %s 0$" % (d(u), dau)
    vt, dau, sai = random.choice([
        (r"lies entirely above the horizontal axis" if a > 0 else r"lies entirely below the horizontal axis", "<", ">"),
        (r"meets the horizontal axis at two distinct points and has its vertex below the horizontal axis" if a > 0
         else r"meets the horizontal axis at two distinct points and has its vertex above the horizontal axis", ">", "<"),
        (r"is tangent to the horizontal axis, and all its other points lie above the horizontal axis" if a > 0
         else r"is tangent to the horizontal axis, and all its other points lie below the horizontal axis", "=", ">")])
    return dict(dan=r"The graph of the quadratic function $y = ax^2 + bx + c$ %s. Let $\Delta = b^2 - 4ac$. Which of the following statements is true?" % vt,
                mc="", sa="", kq=pa(a, dau), nh=[(pa(-a, dau), 5), (pa(a, sai), 16), (pa(-a, sai), None)], tho=True,
                giai=r"From the position of the parabola, it opens %s, so $a %s 0$." % ("upward" if a > 0 else "downward", d(a)) + _XD6
                     + r"The number of common points with the horizontal axis is $%d$, so $\Delta %s 0$." % ({"<": 0, "=": 1, ">": 2}[dau], dau))


def L10_C6_B16_TH097_MC_A_04(socau, dang=1):
    r"""Dấu của $a$, $b$ và biệt thức từ vị trí của parabol."""
    return _ra6(socau, _de_dau_b_delta6, "MC")


# ---------------------------------------------------------------------- TH097_C: xác định parabol (luyện tập thêm)
def _de_xac_dinh_parabol6(kieu, mc):
    g = lambda *h: "$y = %s$" % _tam_thuc(*h)
    while True:
        a = random.choice([-3, -2, -1, 1, 2, 3])
        b, c = random.choice([v for v in range(-8, 9) if v]), random.choice([v for v in range(-6, 7) if v])
        if kieu != 1:
            if b % (2 * a):
                continue
        if abs(b) != abs(a) and a - b != 0:
            break
    f = lambda x: a * x * x + b * x + c
    n = lambda x: r"\left(%d;\ %d\right)" % (x, f(x))
    if kieu == 1:
        x1, x2 = random.sample([-3, -2, 1, 2, 3], 2)
        dan = r"The parabola $y = ax^2 + bx %s %d$ passes through the two points $A%s$ and $B%s$." % ("+" if c > 0 else "-", abs(c), n(x1), n(x2))
        he = lambda x: "%s = %d" % (_bac_nhat_ab6(x * x, x), f(x) - c)
        giai = (r"Substituting the coordinates of $A$, $B$ into the equation of the parabola and simplifying gives $\begin{cases} %s \\ %s \end{cases}$, hence $a = %d$, $b = %d$." % (he(x1), he(x2), a, b))
        nh = [((b, a, c), 17), ((a, -b, c), 82), ((-a, b, c), 82)]
    else:
        xi = -b // (2 * a)
        if kieu == 2:
            x1 = random.choice([v for v in (-3, -2, -1, 1, 2, 3) if v not in (xi, 2 * xi)])
            dan = (r"The parabola $y = ax^2 + bx %s %d$ passes through the point $A%s$ and has the line $x = %d$ as its axis of symmetry."
                   % ("+" if c > 0 else "-", abs(c), n(x1), xi))
            giai = (r"The axis of symmetry is $x = -\dfrac{b}{2a} = %d$, so $b = %da$. The parabola passes through $A$, so $%s = %d$." 
                    % (xi, -2 * xi, _bac_nhat_ab6(x1 * x1, x1), f(x1) - c) + _XD6
                    + r"Substituting $b = %da$ gives $%da = %d$, hence $a = %d$, $b = %d$." % (-2 * xi, x1 * x1 - 2 * xi * x1, f(x1) - c, a, b))
            nh = [((a, -b, c), 7), ((b, a, c), 17), ((-a, -b, c), 82)]
        else:
            x1 = random.choice([v for v in (xi - 2, xi - 1, xi + 1, xi + 2)])
            yi = f(xi)
            dan = r"The parabola $y = ax^2 + bx + c$ has vertex $I%s$ and passes through the point $A%s$." % (n(xi), n(x1))
            tru = "x %s %d" % ("-" if xi > 0 else "+", abs(xi))
            giai = (r"The parabola has vertex $I%s$, so its equation has the form $y = a\left(%s\right)^2 %s$." % (n(xi), tru, ("+ %d" % yi if yi > 0 else "- %d" % -yi) if yi else "")
                    + _XD6 + r"The parabola passes through $A$, so $%s %s = %d$, hence $a = %d$." % (
                        "a" if abs(x1 - xi) == 1 else "%da" % (x1 - xi) ** 2, ("+ %d" % yi if yi > 0 else "- %d" % -yi) if yi else "", f(x1), a) + _XD6
                    + r"Expanding gives %s, that is $a = %d$, $b = %d$, $c = %d$." % (g(a, b, c), a, b, c))
            nh = [((a, -b, c), 7), ((-a, b, 2 * yi - c), 5), ((a, b, yi), 8)]
    if mc:
        ds = _nhieu6((a, b, c), nh)
        them = [(a, b, c + 1), (a, b + 2 * a, c), (2 * a, b, c)]
        ds = _nhieu6((a, b, c), ds + [(t, None) for t in them])[:4]
        return dict(dan=dan + r" The equation of the parabola is", mc="", sa="", kq=g(a, b, c), nh=[(g(*h), m) for h, m in ds[:3]],
                    giai=giai, tho=True)
    kq = a - b
    return dict(dan=dan + r" Find $a - b$.", mc="", sa="", kq=kq,
                nh=_nhieu6(kq, [(h[0] - h[1], m) for h, m in nh], lambda t: kq + t),
                giai=giai + _XD6 + r"So $a - b = %d - %s = %d$." % (a, _so6(b), kq))


def _bac_nhat_ab6(p, q):
    """pa + qb viết gọn (p > 0, q khác 0)."""
    dau = "+" if q > 0 else "-"
    return "%sa %s %sb" % ("" if p == 1 else p, dau, "" if abs(q) == 1 else abs(q))


def L10_C6_B16_TH097_MC_C_01(socau, dang=1):
    r"""Xác định parabol đi qua hai điểm (luyện tập thêm)."""
    return _ra6(socau, lambda: _de_xac_dinh_parabol6(1, True), "MC")


def L10_C6_B16_TH097_SA_C_01(socau):
    r"""Trả lời ngắn: xác định parabol đi qua hai điểm (cặp với MC_C_01)."""
    return _ra6(socau, lambda: _de_xac_dinh_parabol6(1, False), "SA")


def L10_C6_B16_TH097_MC_C_02(socau, dang=1):
    r"""Xác định parabol đi qua một điểm và biết trục đối xứng (luyện tập thêm)."""
    return _ra6(socau, lambda: _de_xac_dinh_parabol6(2, True), "MC")


def L10_C6_B16_TH097_SA_C_02(socau):
    r"""Trả lời ngắn: xác định parabol biết một điểm và trục đối xứng (cặp với MC_C_02)."""
    return _ra6(socau, lambda: _de_xac_dinh_parabol6(2, False), "SA")


def L10_C6_B16_TH097_MC_C_03(socau, dang=1):
    r"""Xác định parabol biết đỉnh và một điểm (luyện tập thêm)."""
    return _ra6(socau, lambda: _de_xac_dinh_parabol6(3, True), "MC")


def L10_C6_B16_TH097_SA_C_03(socau):
    r"""Trả lời ngắn: xác định parabol biết đỉnh và một điểm (cặp với MC_C_03)."""
    return _ra6(socau, lambda: _de_xac_dinh_parabol6(3, False), "SA")


# ---------------------------------------------------------------------- VD098_B_03: rào đủ bốn phía
def _de_rao_bon_phia6():
    chia = random.choice([True, False])
    if chia:
        k = random.randint(2, 12)
        L = 12 * k                                    # 3x + 2y = L
        x, y = L // 6, L // 4
        S = x * y
        dan = (r"Mr. Nam uses all of $%d$ m of netting to fence all four sides of a rectangular garden and to add one more row of netting in the middle, parallel to one side, dividing the garden into two parts." % L)
        giai = (r"Let $x$ (m) be the length of the middle row. There are three rows of length $x$, so the other side is $\dfrac{%d - 3x}{2}$ (m) long." % L + _XD6
                + r"Area: $S = x\cdot\dfrac{%d - 3x}{2} = -\dfrac{3}{2}x^2 + %dx$ $\left(0 < x < %d\right)$." % (L, L // 2, L // 3) + _XD6
                + r"$S$ is greatest when $x = -\dfrac{b}{2a} = %d$; then the other side is $%d$ m long and $S = %d$ (m$^2$)." % (x, y, S))
        nh = _nhieu6(S, [((L // 4) ** 2, 4), (L * L // 12, 4), (x, 3), (L * L // 8, 4)])
    else:
        x = random.randint(4, 25)
        L, S = 4 * x, x * x
        dan = r"Mr. Nam uses all of $%d$ m of netting to fence all four sides of a rectangular garden." % L
        giai = (r"Let $x$ (m) be the length of one side $\left(0 < x < %d\right)$. Half of the perimeter is $%d$ m, so the other side is $%d - x$ (m) long."
                % (L // 2, L // 2, L // 2) + _XD6 + r"Area: $S = x\left(%d - x\right) = -x^2 + %dx$." % (L // 2, L // 2) + _XD6
                + r"$S$ is greatest when $x = -\dfrac{b}{2a} = %d$; then $S = %d\cdot %d = %d$ (m$^2$)." % (x, x, x, S))
        nh = _nhieu6(S, [(4 * x * x, 4), (2 * x * x, 4), (x, 3)])
    return dict(dan=dan, mc=" The largest possible area of the garden is", sa=" Find the largest possible area of the garden (in square meters).",
                kq=S, nh=nh, dv=r" m$^2$", giai=giai)


def L10_C6_B16_VD098_MC_B_03(socau, dang=1):
    r"""Rào kín bốn phía mảnh vườn hình chữ nhật, có thể ngăn đôi (VD): diện tích lớn nhất."""
    return _ra6(socau, _de_rao_bon_phia6, "MC")


def L10_C6_B16_VD098_SA_B_03(socau):
    r"""Trả lời ngắn - rào kín bốn phía mảnh vườn (cặp với MC_B_03)."""
    return _ra6(socau, _de_rao_bon_phia6, "SA")


# ---------------------------------------------------------------------- VD098_C_02: doanh thu theo giá bán
def _de_doanh_thu_gia6():
    b, kq = random.choice([2, 3, 4, 5, 6, 8, 10]), random.randint(12, 60)
    a = 2 * b * kq
    mon = random.choice([r"a type of notebook", r"a type of key ring", r"a type of water bottle", r"a type of cloth bag"])
    dan = (r"A shop sells %s. If the price of each item is $x$ thousand VND, the shop sells $%d - %dx$ items per month $\left(0 < x < %d\right)$."
           % (mon, a, b, 2 * kq))
    nh = _nhieu6(kq, [(2 * kq, 10), (b * kq, 11), (a, 6)], lambda t: kq + 5 * t)
    return dict(dan=dan, mc=r" For the monthly revenue to be greatest, the price of each item should be",
                sa=r" Find the price of each item so that the monthly revenue is greatest (in thousand VND).", kq=kq, nh=nh, dv=" thousand VND",
                giai=r"Monthly revenue: $R = x\left(%d - %dx\right) = -%dx^2 + %dx$ (thousand VND)." % (a, b, b, a) + _XD6
                     + r"Since $-%d < 0$, $R$ is greatest when $x = -\dfrac{%d}{2\cdot\left(-%d\right)} = %d$." % (b, a, b, kq))


def L10_C6_B16_VD098_MC_C_02(socau, dang=1):
    r"""Lượng bán phụ thuộc giá (VDC): giá bán để doanh thu lớn nhất."""
    return _ra6(socau, _de_doanh_thu_gia6, "MC")


def L10_C6_B16_VD098_SA_C_02(socau):
    r"""Trả lời ngắn - giá bán để doanh thu lớn nhất (cặp với MC_C_02)."""
    return _ra6(socau, _de_doanh_thu_gia6, "SA")


# ---------------------------------------------------------------------- VD098_D: chạm đất, tầm xa
def _de_cham_dat6():
    t1, s = random.choice([1.5, 2, 2.5, 3, 3.5, 4]), random.choice([0.2, 0.4, 0.6, 1])
    b, h0 = 5 * (t1 - s), 5 * t1 * s
    if not (_dep6(b, 1) and _dep6(h0, 1)) or h0 > 12 or b <= 0:
        return _de_cham_dat6()
    ct = r"-5t^2 + %st + %s" % (_xx6(b), _xx6(h0))
    dinh = b / 10.0
    nh = _nhieu6(_xx6(t1), [(_xx6(dinh), 7), (_xx6(2 * dinh), 8), (_xx6(s), 80), (_xx6(h0), None)], lambda k: _xx6(t1 + k))
    return dict(dan=r"A ball is thrown upward from a balcony $%s$ m above the ground. Suppose that after $t$ seconds the height of the ball above the ground is $h = %s$ (meters)." % (_xx6(h0), ct), dv=r" seconds",
                mc=r" How many seconds after being thrown does the ball hit the ground?", sa=r" How many seconds after being thrown does the ball hit the ground?",
                kq=_xx6(t1), nh=nh,
                giai=r"The ball hits the ground when $h = 0$: $%s = 0 \Leftrightarrow t = %s$ or $t = -%s$." % (ct, _xx6(t1), _xx6(s)) + _XD6
                     + r"Since $t > 0$, the ball hits the ground after $%s$ seconds." % _xx6(t1))


def _de_tam_xa6():
    a = random.choice([0.02, 0.04, 0.05, 0.1])
    R, s = random.choice(range(6, 41, 2)), random.choice([1, 2, 4, 5])
    b, h0 = a * (R - s), a * R * s
    if not (_dep6(b, 2) and _dep6(h0, 1) and 1 <= h0 <= 3 and 0.3 <= b <= 1.6):
        return _de_tam_xa6()
    ct = r"-%sx^2 + %sx + %s" % (_xx6(a), _xx6(b), _xx6(h0))
    vat = random.choice([r"basketball", r"handball", r"shuttlecock"])
    nh = _nhieu6(_xx6(R), [(_xx6((R - s) / 2.0), 7), (_xx6(R - s), 8), (_xx6(s), 80), (_xx6(R + s), None)], lambda k: _xx6(R + k))
    return dict(dan=r"A %s is thrown from a height of $%s$ m. Suppose that when it is $x$ meters horizontally from the throwing position, its height above the ground is $y = %s$ (meters)." % (vat, _xx6(h0), ct), dv=" m",
                mc=r" How many meters horizontally from the throwing position is the landing point?",
                sa=r" How many meters horizontally from the throwing position is the landing point?", kq=_xx6(R), nh=nh,
                giai=r"At the landing point $y = 0$: $%s = 0 \Leftrightarrow x = %d$ or $x = -%d$." % (ct, R, s) + _XD6
                     + r"Since $x > 0$, the required distance is $%d$ m." % R)


def L10_C6_B16_VD098_MC_D_01(socau, dang=1):
    r"""Thời điểm chạm đất của quả bóng (VD), công thức độ cao cho sẵn."""
    return _ra6(socau, _de_cham_dat6, "MC")


def L10_C6_B16_VD098_SA_D_01(socau):
    r"""Trả lời ngắn - thời điểm chạm đất (cặp với MC_D_01)."""
    return _ra6(socau, _de_cham_dat6, "SA")


def L10_C6_B16_VD098_MC_D_02(socau, dang=1):
    r"""Tầm xa của vật ném (VD), công thức quỹ đạo cho sẵn."""
    return _ra6(socau, _de_tam_xa6, "MC")


def L10_C6_B16_VD098_SA_D_02(socau):
    r"""Trả lời ngắn - tầm xa của vật ném (cặp với MC_D_02)."""
    return _ra6(socau, _de_tam_xa6, "SA")


# ---------------------------------------------------------------------- VD098_E: lập hàm số bậc hai từ số liệu rồi dự đoán
def _de_mo_hinh6(biet_dinh):
    vat, dvi = random.choice([(r"the number of book loans of a library", r"hundreds of loans"), (r"the number of visitors to a resort", r"thousands of visitors"),
                              (r"the number of products sold by a pottery workshop", r"hundreds of products")])
    nam, k = random.randint(2015, 2021), random.randint(4, 8)
    a = random.choice([0.2, 0.3, 0.4, 0.5, 0.6])
    c = random.randint(20, 60) / 10.0
    b = 0 if biet_dinh else random.choice([0.2, 0.4, 0.5, 0.8, 1])
    f = lambda t: a * t * t + b * t + c
    kq = f(k)
    x = lambda v: _xx6(v, 1)
    if len(x(kq)) > 4 or not _dep6(kq, 1):
        return _de_mo_hinh6(biet_dinh)
    ct = "y = %st^2" % x(a) + (" + %st" % (x(b) if b != 1 else "") if b else "") + " + " + x(c)
    dan = (r"Suppose %s each year is modeled by the quadratic function $y = at^2 + bt + c$, where $t$ is the number of years since $%d$ and $y$ is measured in %s. " % (vat, nam, dvi))
    if biet_dinh:
        dan += (r"In $%d$, $y = %s$; in $%d$, $y = %s$; and the point $\left(0;\ %s\right)$ is the vertex of the graph."
                % (nam, x(c), nam + 1, x(f(1)), x(c)))
        giai = (r"The vertex is $\left(0;\ %s\right)$, so $b = 0$, $c = %s$. When $t = 1$: $a + %s = %s$, hence $a = %s$."
                % (x(c), x(c), x(c), x(f(1)), x(a)))
    else:
        dan += (r"In the years $%d$, $%d$, $%d$ we have $y = %s$, $y = %s$, $y = %s$ respectively."
                % (nam, nam + 1, nam + 2, x(c), x(f(1)), x(f(2))))
        giai = (r"When $t = 0$: $c = %s$. When $t = 1$ and $t = 2$: $\begin{cases} a + b = %s \\ 4a + 2b = %s \end{cases}$, hence $a = %s$, $b = %s$."
                % (x(c), x(a + b), x(4 * a + 2 * b), x(a), x(b)))
    hoi = r" According to this model, what is $y$ in the year $%d$?" % (nam + k)
    nh = _nhieu6(x(kq), [(x(c + k * (a + b)), 9), (x(kq - c), 1), (x(a * k + b * k + c + a), None), (x(a * k * k + c), None)],
                 lambda u: x(kq + u))
    return dict(dan=dan, mc=hoi, sa=hoi, kq=x(kq), nh=nh,
                giai=giai + _XD6 + r"So $%s$. The year $%d$ corresponds to $t = %d$: $y = %s\cdot %d^2 %s+ %s = %s$."
                     % (ct, nam + k, k, x(a), k, r"+ %s\cdot %d " % (x(b), k) if b else "", x(c), x(kq)))


def L10_C6_B16_VD098_MC_E_01(socau, dang=1):
    r"""Lập hàm số bậc hai từ số liệu (biết đỉnh) rồi dự đoán (VDC)."""
    return _ra6(socau, lambda: _de_mo_hinh6(True), "MC")


def L10_C6_B16_VD098_SA_E_01(socau):
    r"""Trả lời ngắn - lập hàm số bậc hai biết đỉnh rồi dự đoán (cặp với MC_E_01)."""
    return _ra6(socau, lambda: _de_mo_hinh6(True), "SA")


def L10_C6_B16_VD098_MC_E_02(socau, dang=1):
    r"""Lập hàm số bậc hai từ ba số liệu rồi dự đoán (VDC)."""
    return _ra6(socau, lambda: _de_mo_hinh6(False), "MC")


def L10_C6_B16_VD098_SA_E_02(socau):
    r"""Trả lời ngắn - lập hàm số bậc hai từ ba số liệu rồi dự đoán (cặp với MC_E_02)."""
    return _ra6(socau, lambda: _de_mo_hinh6(False), "SA")


# ---------------------------------------------------------------------- TH100_B_02, TH100_C: tham số m (luyện tập thêm)
def _de_m_hai_he_so6(mc):
    """x^2 + (m + p)x + qm + r: biệt thức là (m - r1)(m - r2)."""
    while True:
        r1 = random.randint(-6, 5)
        r2 = r1 + random.randint(2, 9)
        q, s = random.choice([1, 2, 3, -1]), r1 + r2
        if s % 2:
            continue
        p = (4 * q - s) // 2
        if (p * p - r1 * r2) % 4 == 0:
            r = (p * p - r1 * r2) // 4
            if p and r and abs(p) <= 9 and abs(r) <= 20:
                break
    qm = {1: "m", -1: "-m"}.get(q, "%dm" % q)
    ct = r"x^2 + \left(m %s %d\right)x %s %s %d" % ("+" if p > 0 else "-", abs(p), "+ " + qm if q > 0 else "- m", "+" if r > 0 else "-", abs(r))
    chat = random.choice([True, False])
    hoi = (r"$f(x) > 0$ for every $x \in \mathbb{R}$" if chat else r"the inequality $f(x) < 0$ has no solution")
    dl = _tam_thuc(1, -s, r1 * r2).replace("x", "m")
    giai = ((r"Since $a = 1 > 0$, $f(x) > 0$ for all $x \in \mathbb{R}$ if and only if $\Delta < 0$." if chat else
             r"$f(x) < 0$ has no solution if and only if $f(x) \ge 0$ for all $x \in \mathbb{R}$. Since $a = 1 > 0$, the condition is $\Delta \le 0$.")
            + _XD6 + r"$\Delta = \left(m %s %d\right)^2 - 4\left(%s %s %d\right) = %s$." % ("+" if p > 0 else "-", abs(p), qm,
                                                                                         "+" if r > 0 else "-", abs(r), dl) + _XD6)
    ss = "<" if chat else r"\le"
    giai += r"$%s %s 0 \Leftrightarrow %d %s m %s %d$." % (dl, ss, r1, ss, ss, r2)
    dan = "Given the quadratic trinomial $f(x) = %s$, where $m$ is a parameter. " % ct
    pa = lambda u: r"$%d %s m %s %d$" % (r1, u, u, r2)
    if mc:
        ngoai = "$m < %d$ or $m > %d$" % (r1, r2)
        return dict(dan=dan + r"All values of $m$ such that %s are" % hoi, mc="", sa="", tho=True, kq=pa(ss), giai=giai,
                    nh=[(pa(r"\le" if chat else "<"), 5), (ngoai, 3), (r"$m > %d$" % r1, 5)])
    kq = r2 - r1 + (-1 if chat else 1)
    return dict(dan=dan + r"How many integers $m$ are there such that %s?" % hoi, mc="", sa="", kq=kq,
                nh=[(kq + 2 if chat else kq - 2, 5), (r2 - r1, 1), (kq + 3, None)],
                giai=giai + _XD6 + r"There are $%d$ such integers $m$." % kq)


def L10_C6_B17_TH100_MC_B_02(socau, dang=1):
    r"""Tam thức luôn dương (bất phương trình vô nghiệm) khi $m$ có mặt ở cả $b$ và $c$ (luyện tập thêm)."""
    return _ra6(socau, lambda: _de_m_hai_he_so6(True), "MC")


def L10_C6_B17_TH100_SA_B_02(socau):
    r"""Trả lời ngắn: đếm số nguyên $m$ (cặp với MC_B_02)."""
    return _ra6(socau, lambda: _de_m_hai_he_so6(False), "SA")


def _de_m_co_nghiem6(mc):
    k, p = random.randint(1, 5), random.choice([-3, -2, -1, 1, 2, 3])
    lo, hi = -k - p, k - p
    pb = random.choice([True, False])
    mp = "m %s %d" % ("+" if p > 0 else "-", abs(p))
    pt = r"x^2 - 2\left(%s\right)x + %d = 0" % (mp, k * k)
    d, ss, s2 = (r"has two distinct roots", ">", "<") if pb else (r"has real roots", r"\ge", r"\le")
    giai = (r"The equation %s if and only if $\Delta' %s 0$." % (d, ss) + _XD6
            + r"$\Delta' = \left(%s\right)^2 - %d %s 0 \Leftrightarrow m %s %d$ or $m %s %d$." % (mp, k * k, ss, s2, lo, ss, hi))
    pa = lambda u, v: r"$m %s %d$ or $m %s %d$" % (u, lo, v, hi)
    dan = r"Given the equation $%s$, where $m$ is a parameter. " % pt
    if mc:
        return dict(dan=dan + r"All values of $m$ such that the equation %s are" % d, mc="", sa="", tho=True, kq=pa(s2, ss), giai=giai,
                    nh=[(pa(r"\le", r"\ge") if pb else pa("<", ">"), 8), (r"$%d %s m %s %d$" % (lo, s2, s2, hi), 3),
                        (r"$m %s %d$" % (ss, hi), 9)])
    loai_ = hi - lo + (1 if pb else -1)
    kq = 21 - loai_
    return dict(dan=dan + r"How many integers $m$ in the interval $\left[-10;\ 10\right]$ are there such that the equation %s?" % d, mc="", sa="", kq=kq,
                nh=_nhieu6(kq, [(kq + 2 if pb else kq - 2, 8), (loai_, 3), (10 - hi + (0 if pb else 1), 9)], lambda t: kq + t),
                giai=giai + _XD6 + r"The interval $\left[-10;\ 10\right]$ contains $21$ integers, of which $%d$ do not satisfy the condition, so there are $%d$ values of $m$."
                     % (loai_, kq))


def L10_C6_B17_TH100_MC_C_01(socau, dang=1):
    r"""Tìm $m$ để phương trình bậc hai có nghiệm, có hai nghiệm phân biệt (luyện tập thêm)."""
    return _ra6(socau, lambda: _de_m_co_nghiem6(True), "MC")


def L10_C6_B17_TH100_SA_C_01(socau):
    r"""Trả lời ngắn: đếm số nguyên $m$ để phương trình có nghiệm (cặp với MC_C_01)."""
    return _ra6(socau, lambda: _de_m_co_nghiem6(False), "SA")


def _de_m_trai_dau6(mc):
    r1 = random.randint(-7, 4)
    r2 = r1 + random.randint(2, 9)
    q = random.choice([-3, -2, -1, 1, 2, 3])
    if r1 + r2 == 0 or r1 * r2 == 0:
        return _de_m_trai_dau6(mc)
    c = _tam_thuc(1, -r1 - r2, r1 * r2).replace("x", "m")
    dan = r"Given the equation $x^2 - 2\left(m %s %d\right)x + %s = 0$, where $m$ is a parameter. " % ("+" if q > 0 else "-", abs(q), c)
    giai = (r"A quadratic equation has two roots of opposite signs if and only if $ac < 0$." + _XD6
            + r"$1\cdot\left(%s\right) < 0 \Leftrightarrow %d < m < %d$." % (c, r1, r2))
    if mc:
        return dict(dan=dan + r"All values of $m$ such that the equation has two roots of opposite signs are", mc="", sa="", tho=True, giai=giai,
                    kq=r"$%d < m < %d$" % (r1, r2),
                    nh=[("$m < %d$ or $m > %d$" % (r1, r2), 7), (r"$%d \le m \le %d$" % (r1, r2), 8), (r"$%d < m < %d$" % (-r2, -r1), 80)])
    kq = r2 - r1 - 1
    return dict(dan=dan + r"How many integers $m$ are there such that the equation has two roots of opposite signs?", mc="", sa="", kq=kq,
                nh=[(kq + 2, 8), (kq + 1, 1), (kq + 3, None)], giai=giai + _XD6 + r"There are $%d$ such integers $m$." % kq)


def L10_C6_B17_TH100_MC_C_02(socau, dang=1):
    r"""Tìm $m$ để phương trình bậc hai có hai nghiệm trái dấu (luyện tập thêm)."""
    return _ra6(socau, lambda: _de_m_trai_dau6(True), "MC")


def L10_C6_B17_TH100_SA_C_02(socau):
    r"""Trả lời ngắn: đếm số nguyên $m$ để phương trình có hai nghiệm trái dấu (cặp với MC_C_02)."""
    return _ra6(socau, lambda: _de_m_trai_dau6(False), "SA")


# ---------------------------------------------------------------------- TH101: nghiệm chứa căn; tập xác định của căn tam thức
def _de_nghiem_can6():
    h, d, a = random.choice([-4, -3, -2, -1, 1, 2, 3, 4]), random.choice([2, 3, 5, 6, 7, 10]), random.choice([1, -1])
    c = h * h - d
    if c == 0:
        return _de_nghiem_can6()
    dau = random.choice(["<", ">", r"\le", r"\ge"])
    nho = r"%d - \sqrt{%d}" % (h, d), r"%d + \sqrt{%d}" % (h, d)
    doi = r"%d - \sqrt{%d}" % (-h, d), r"%d + \sqrt{%d}" % (-h, d)
    trong = (a > 0) == (dau in ("<", r"\le"))
    kin = dau in (r"\le", r"\ge")

    def tap(x, tr, k):
        if tr:
            return r"$S = %s$" % _doan6(x[0], x[1], k)
        return r"$S = \left(-\infty;\ %s%s \cup %s%s;\ +\infty\right)$" % (
            x[0], r"\right]" if k else r"\right)", r"\left[" if k else r"\left(", x[1])
    kq = tap(nho, trong, kin)
    ct = _tam_thuc(a, -2 * a * h, a * c)
    return dict(dan=mot_cach(r"The solution set $S$ of the inequality $%s %s 0$ is || Find the solution set $S$ of the inequality $%s %s 0$.") % (ct, dau),
                mc="", sa="", kq=kq, nh=[(tap(nho, not trong, kin), 1), (tap(nho, trong, not kin), 2), (tap(doi, trong, kin), 80)], tho=True,
                giai=r"The quadratic $%s$ has $\Delta' = %d > 0$, two zeros $x_1 = %s$, $x_2 = %s$ and $a = %d %s 0$."
                     % (ct, d, nho[0], nho[1], a, ">" if a > 0 else "<") + _XD6 + r"From the sign table we get %s." % kq)


def L10_C6_B17_TH101_MC_A_04(socau, dang=1):
    r"""Bất phương trình bậc hai có hai nghiệm chứa căn thức."""
    return _ra6(socau, _de_nghiem_can6, "MC")


def _de_txd_can_tam_thuc6(mc):
    a = random.choice([1, -1, 2, -2]) if mc else random.choice([-1, -2])
    r1 = random.randint(-6, 4)
    r2 = r1 + random.randint(2, 8)
    b, c = -a * (r1 + r2), a * r1 * r2
    ct = _tam_thuc(a, b, c)
    ngoai = lambda k: r"\left(-\infty;\ %d%s \cup %s%d;\ +\infty\right)" % (r1, r"\right]" if k else r"\right)", r"\left[" if k else r"\left(", r2)
    trong = lambda k: _doan6(r1, r2, k)
    dung, kia = (ngoai, trong) if a > 0 else (trong, ngoai)
    g = lambda s: "$D = %s$" % s
    giai = (r"The function is defined when $%s \ge 0$. The quadratic has two zeros $x = %d$, $x = %d$ and $a = %d %s 0$." % (ct, r1, r2, a, ">" if a > 0 else "<")
            + _XD6 + r"So the domain is $D = %s$." % dung(True))
    if mc:
        return dict(dan=mot_cach(r"The domain $D$ of the function $y = \sqrt{%s}$ is || Find the domain $D$ of the function $y = \sqrt{%s}$.") % ct,
                    mc="", sa="", kq=g(dung(True)), nh=[(g(kia(True)), 1), (g(dung(False)), 2), (g(r"\mathbb{R}"), 92)], giai=giai, tho=True)
    kq = r2 - r1 + 1
    return dict(dan=r"How many integers are in the domain of the function $y = \sqrt{%s}$?" % ct, mc="", sa="", kq=kq,
                nh=_nhieu6(kq, [(kq - 1, 5), (kq - 2, 2)], lambda t: kq + t), giai=giai + _XD6 + r"It contains $%d$ integers." % kq)


def L10_C6_B17_TH101_MC_B_01(socau, dang=1):
    r"""Tập xác định của hàm số chứa căn bậc hai của một tam thức bậc hai."""
    return _ra6(socau, lambda: _de_txd_can_tam_thuc6(True), "MC")


def L10_C6_B17_TH101_SA_B_01(socau):
    r"""Trả lời ngắn: số số nguyên thuộc tập xác định của căn tam thức bậc hai (cặp với MC_B)."""
    return _ra6(socau, lambda: _de_txd_can_tam_thuc6(False), "SA")


# ---------------------------------------------------------------------- VD103_D: hình học; VD103_E: vật bay theo parabol
def _de_hinh_hoc_bpt6(mc):
    r1 = random.randint(1, 5)
    r2 = r1 + random.randint(2, 8)
    d = r1 + r2
    dan = r"Given a line segment $AB = %d$ cm and a point $M$ moving on segment $AB$. Let $AM = x$ (cm). " % d
    if random.choice([True, False]):
        Q = r1 * r1 + r2 * r2
        dan += (r"Two squares with sides $AM$ and $MB$ are drawn as shown. The total area of the two squares does not exceed $%d$ cm$^2$." % Q)
        hinh = (r"\begin{tikzpicture}[scale=0.5]\draw[thick] (0,0) rectangle (2,2) (2,0) rectangle (5,3);"
                r"\node[below] at (0,0) {$A$};\node[below] at (2,0) {$M$};\node[below] at (5,0) {$B$};\end{tikzpicture}")
        giai = (r"The total area of the two squares is $x^2 + \left(%d - x\right)^2$ with $0 \le x \le %d$." % (d, d) + _XD6
                + r"$x^2 + \left(%d - x\right)^2 \le %d \Leftrightarrow %s \le 0 \Leftrightarrow %d \le x \le %d$."
                % (d, Q, _tam_thuc(2, -2 * d, 2 * r1 * r2), r1, r2))
    else:
        k2 = r1 * r2
        S = (r"%d\pi" % (k2 // 2)) if k2 % 2 == 0 else r"\dfrac{%d\pi}{2}" % k2
        dan += (r"Three circles with diameters $AB$, $AM$, $MB$ are drawn as shown. The area of the shaded region (inside the large circle and outside the two small circles) is not less than $%s$ cm$^2$." % S)
        hinh = (r"\begin{tikzpicture}[scale=0.5]\draw[fill=gray!40] (0,0) circle (3);\draw[fill=white] (-1.8,0) circle (1.2) (1.2,0) circle (1.8);"
                r"\draw (-3,0) -- (3,0);\node[left] at (-3,0) {$A$};\node[above] at (-0.6,0) {$M$};\node[right] at (3,0) {$B$};\end{tikzpicture}")
        giai = (r"Area of the shaded region: $\dfrac{\pi}{4}\left[%d^2 - x^2 - \left(%d - x\right)^2\right] = \dfrac{\pi}{2}x\left(%d - x\right)$ with $0 \le x \le %d$." % (d, d, d, d) + _XD6
                + r"$\dfrac{\pi}{2}x\left(%d - x\right) \ge %s \Leftrightarrow %s \le 0 \Leftrightarrow %d \le x \le %d$."
                % (d, S, _tam_thuc(1, -d, k2), r1, r2))
    if mc:
        return dict(dan=dan + r" All possible values of $x$ are", mc="", sa="", tho=True, hinh=hinh, giai=giai, kq=r"$%d \le x \le %d$" % (r1, r2),
                    nh=[(r"$0 \le x \le %d$ or $%d \le x \le %d$" % (r1, r2, d), 4), (r"$%d < x < %d$" % (r1, r2), 5),
                        (r"$0 \le x \le %d$" % r2, 7)])
    return dict(dan=dan + r" What is the greatest value of $x$?", mc="", sa="", hinh=hinh, kq=r2,
                nh=_nhieu6(r2, [(r1, 1), (d, None)], lambda t: r2 + t), giai=giai + _XD6 + r"So the greatest value of $x$ is $%d$." % r2)


def L10_C6_B17_VD103_MC_D_01(socau, dang=1):
    r"""Bất phương trình bậc hai từ bài toán diện tích có điểm di chuyển (VDC)."""
    return _ra6(socau, lambda: _de_hinh_hoc_bpt6(True), "MC")


def L10_C6_B17_VD103_SA_D_01(socau):
    r"""Trả lời ngắn - bài toán diện tích có điểm di chuyển (cặp với MC_D)."""
    return _ra6(socau, lambda: _de_hinh_hoc_bpt6(False), "SA")


def _de_quy_dao6(mc):
    a = random.choice([0.02, 0.04, 0.05, 0.1])
    r1 = random.randint(2, 10)
    r2 = r1 + random.randint(4, 24)
    b, H = a * (r1 + r2), a * r1 * r2
    if not (_dep6(b, 1) and _dep6(H, 1) and 0.5 <= b <= 1.6 and 2 <= H <= 12):
        return _de_quy_dao6(mc)
    ct = r"-%sx^2 + %sx" % (_xx6(a), _xx6(b))
    vat = random.choice([r"A ball is kicked up from the ground", r"A jet of water is sprayed up from the ground"])
    dan = (vat + r". Suppose that at the point $x$ meters horizontally from the starting position, the height above the ground is $y = %s$ (meters)." % ct)
    giai = (r"$y > %s \Leftrightarrow %s > %s \Leftrightarrow %s < 0 \Leftrightarrow %d < x < %d$."
            % (_xx6(H), ct, _xx6(H), _tam_thuc(1, -r1 - r2, r1 * r2), r1, r2))
    if mc:
        return dict(dan=dan + r" The height is greater than $%s$ m if and only if" % _xx6(H), mc="", sa="", tho=True, kq=r"$%d < x < %d$" % (r1, r2), giai=giai,
                    nh=[(r"$0 < x < %d$ or $%d < x < %d$" % (r1, r2, r1 + r2), 4), (r"$0 < x < %d$" % (r1 + r2), 6), (r"$x > %d$" % r1, 7)])
    kq = r2 - r1
    return dict(dan=dan + r" How many meters horizontally does the part of the path higher than $%s$ m extend?" % _xx6(H), mc="", sa="", kq=kq,
                nh=_nhieu6(kq, [(r1 + r2, 6), (r2, 1), (r1, 1)], lambda t: kq + t),
                giai=giai + _XD6 + r"The horizontal distance is $%d - %d = %d$ (m)." % (r2, r1, kq))


def L10_C6_B17_VD103_MC_E_01(socau, dang=1):
    r"""Vật bay theo đường parabol (VD): khoảng cách ngang để độ cao vượt mức cho trước."""
    return _ra6(socau, lambda: _de_quy_dao6(True), "MC")


def L10_C6_B17_VD103_SA_E_01(socau):
    r"""Trả lời ngắn - vật bay theo đường parabol (cặp với MC_E)."""
    return _ra6(socau, lambda: _de_quy_dao6(False), "SA")


# ---------------------------------------------------------------------- TH105_A_04: nghiệm vô tỉ
def _de_can_vo_ti6():
    while True:
        h, d, e = random.randint(-4, 4), random.choice([2, 3, 5, 6, 7]), random.choice([v for v in range(-5, 6) if v])
        k = random.choice([1, 2, 3])
        n1, n2 = h - math.sqrt(d), h + math.sqrt(d)
        p = (1 + k, 2 * e - 2 * k * h, e * e + k * (h * h - d))
        if h and 0 not in p and max(map(abs, p)) <= 25 and h * h != d and n1 < -e < n2:
            break
    x1, x2 = r"%d - \sqrt{%d}" % (h, d), r"%d + \sqrt{%d}" % (h, d)
    S = lambda *v: r"$S = \left\{%s\right\}$" % r";\ ".join(v)
    vp = _tam_thuc_bac_nhat6(1, e)
    pt = r"\sqrt{%s} = %s" % (_tam_thuc(*p), vp)
    return dict(dan=mot_cach(r"The solution set $S$ of the equation $%s$ is || Find the solution set $S$ of the equation $%s$.") % pt, mc="", sa="",
                kq=S(x2), nh=[(S(x1, x2), 1), (S(x1), 2), (r"$S = \varnothing$", 2)], tho=True,
                giai=r"Square both sides: $%s = \left(%s\right)^2 \Leftrightarrow %s = 0 \Leftrightarrow x = %s$ or $x = %s$."
                     % (_tam_thuc(*p), vp, _tam_thuc(1, -2 * h, h * h - d), x1, x2) + _XD6
                     + r"The right-hand side must be non-negative. For $x = %s$, $%s < 0$ (rejected); for $x = %s$, $%s > 0$ (accepted)." % (x1, vp, x2, vp) + _XD6
                     + "So %s." % S(x2))


def L10_C6_B18_TH105_MC_A_04(socau, dang=1):
    r"""Phương trình căn thức bằng nhị thức bậc nhất, nghiệm chứa căn."""
    return _ra6(socau, _de_can_vo_ti6, "MC")


# ---------------------------------------------------------------------- TH105_C: bài toán dẫn đến phương trình chứa căn (luyện tập thêm)
def _giai_canh6(d, L, tu, mau, x):
    """sqrt(x^2 + d^2) = (tu/mau)(L - x), 0 < x < L: hai nghiệm của phương trình sau khi bình phương (Fraction)."""
    from fractions import Fraction
    A, B, C = mau * mau - tu * tu, 2 * tu * tu * L, mau * mau * d * d - tu * tu * L * L
    kia = Fraction(-B) / A - Fraction(x)
    g = math.gcd(math.gcd(int(A), int(B)), int(C))
    A, B, C = A // g, B // g, C // g
    if A < 0:
        A, B, C = -A, -B, -C
    s = str(kia) if kia.denominator == 1 else r"%s\dfrac{%d}{%d}" % ("-" if kia < 0 else "", abs(kia.numerator), kia.denominator)
    return _tam_thuc(int(A), int(B), int(C)), s


def _de_chung_toi6():
    """Chèo thuyền vào bờ gặp người đi bộ (chạy xe) dọc bờ, cùng thời gian."""
    while True:
        d, x, h = random.choice([(3, 4, 5), (4, 3, 5), (6, 8, 10), (8, 6, 10)])
        v1, v2 = random.choice([2, 3, 4, 5]), random.choice([6, 7, 8, 9, 10, 12, 14, 15])
        if v1 != v2 and (h * v2) % v1 == 0 and v1 < v2:
            y = h * v2 // v1
            if y <= 30:
                break
    L = x + y
    g = math.gcd(v1, v2)
    pt, kia = _giai_canh6(d, L, v1 // g, v2 // g, x)
    dan = (r"An observation station at $A$ on a lake is $%d$ km from the straight shore, and $B$ is the point on the shore nearest to $A$. The point $C$ on the shore is $%d$ km from $B$. At the same time, Mr. Tam rows straight from $A$ to a point $M$ on segment $BC$ at $%d$ km/h, and Hai cycles from $C$ along the shore to $M$ at $%d$ km/h, and the two arrive at $M$ at the same time." % (d, L, v1, v2))
    hoi = r" How many kilometers is $M$ from $B$?"
    nh = _nhieu6(str(x), [(str(y), 7), (str(h), 7), (_xx6((L * L - d * d) / (2.0 * L), 1), 8)], lambda t: str(x + t))
    return dict(dan=dan, mc=hoi, sa=hoi, kq=x, nh=nh, dv=" km",
                giai=r"Let $BM = x$ (km), $0 \le x \le %d$. Triangle $ABM$ is right-angled at $B$, so $AM = \sqrt{x^2 + %d}$ and $CM = %d - x$." % (L, d * d, L)
                     + _XD6 + r"The two travel for the same time: $\dfrac{\sqrt{x^2 + %d}}{%d} = \dfrac{%d - x}{%d}$." % (d * d, v1, L, v2)
                     + _XD6 + r"Squaring both sides and simplifying: $%s = 0 \Leftrightarrow x = %d$ (accepted) or $x = %s$ (rejected)." % (pt, x, kia)
                     + _XD6 + r"So $M$ is $%d$ km from $B$." % x)


def _de_diem_tren_canh6():
    """Hình chữ nhật ABCD, M trên AD, BM = k.MD: tính AM."""
    while True:
        a, x, h = random.choice([(3, 4, 5), (4, 3, 5), (6, 8, 10), (8, 6, 10), (12, 5, 13), (5, 12, 13), (12, 9, 15), (9, 12, 15), (8, 15, 17)])
        k = random.choice([2, 3, 5])
        if h % k == 0:
            break
    y = h // k
    L = x + y
    pt, kia = _giai_canh6(a, L, k, 1, x)
    hinh = (r"\begin{tikzpicture}[scale=0.8]\draw[thick] (0,0) -- (0,2) -- (4,2) -- (4,0) -- cycle;\draw[thick] (0,2) -- (2.6,0);"
            r"\node[below] at (0,0) {$A$};\node[above] at (0,2) {$B$};\node[above] at (4,2) {$C$};\node[below] at (4,0) {$D$};"
            r"\node[below] at (2.6,0) {$M$};\end{tikzpicture}")
    nh = _nhieu6(str(x), [(str(y), 7), (str(h), 7), (_xx6((L * L - a * a) / (2.0 * L), 1), 8)], lambda t: str(x + t))
    hoi = r" Find the length of segment $AM$ (in centimeters)."
    return dict(dan=r"Given a rectangle $ABCD$ with $AB = %d$ cm, $AD = %d$ cm. The point $M$ lies on side $AD$ such that $BM = %d MD$." % (a, L, k),
                mc=r" The length of segment $AM$ is", sa=hoi, kq=x, nh=nh, dv=" cm", hinh=hinh,
                giai=r"Let $AM = x$ (cm), $0 \le x \le %d$. Triangle $ABM$ is right-angled at $A$, so $BM = \sqrt{x^2 + %d}$; $MD = %d - x$." % (L, a * a, L)
                     + _XD6 + r"We have $\sqrt{x^2 + %d} = %d\left(%d - x\right)$." % (a * a, k, L)
                     + _XD6 + r"Squaring both sides and simplifying: $%s = 0 \Leftrightarrow x = %d$ (accepted) or $x = %s$ (rejected)." % (pt, x, kia)
                     + _XD6 + r"So $AM = %d$ cm." % x)


def L10_C6_B18_TH105_MC_C_01(socau, dang=1):
    r"""Bài toán hai người đến cùng lúc, dẫn đến phương trình chứa căn (luyện tập thêm, mức VD)."""
    return _ra6(socau, _de_chung_toi6, "MC")


def L10_C6_B18_TH105_SA_C_01(socau):
    r"""Trả lời ngắn - bài toán hai người đến cùng lúc (cặp với MC_C_01)."""
    return _ra6(socau, _de_chung_toi6, "SA")


def L10_C6_B18_TH105_MC_C_02(socau, dang=1):
    r"""Điểm trên cạnh hình chữ nhật, dẫn đến phương trình chứa căn (luyện tập thêm, mức VD)."""
    return _ra6(socau, _de_diem_tren_canh6, "MC")


def L10_C6_B18_TH105_SA_C_02(socau):
    r"""Trả lời ngắn - điểm trên cạnh hình chữ nhật (cặp với MC_C_02)."""
    return _ra6(socau, _de_diem_tren_canh6, "SA")


# ----------------------------------------------------------------------
# LÀM SẠCH LATEX (14/12/2026): nhiều hàm cũ in "1x", "x - 0", "x^2 + 0",
# "+ -3", "0x". Gói mọi hàm L10_C6_* để chuỗi trả về luôn gọn, đúng toán học.
# ----------------------------------------------------------------------
def _lam_sach_latex(s):
    s = re.sub(r"(?<![\d.,^}])(?<!\^\{)1x(?![A-Za-z0-9])", "x", s)  # 29/12/2026: cả "\sqrt{1x - 2}"
    # 29/12/2026: không bỏ "+ 0" sau số âm trong ngoặc, vd tổng (-3) + 0 + 1
    s = re.sub(r"(?:(?<=[x}])|(?<=[^\d]\))|(?<=\^\d)) [+-] 0(?![\d.,A-Za-z])", "", s)
    s = re.sub(r" [+-] 0x(?![\^A-Za-z])", "", s)
    s = re.sub(r"\\cdot -(\d+(?:,\d+)?)", r"\\cdot \\left(-\1\\right)", s)
    s = re.sub(r"\+ -(?=\d)", "- ", s)
    s = re.sub(r"- -(?=\d)", "+ ", s)
    return s


def _boc_lam_sach(ham):
    @functools.wraps(ham)
    def boc(*a, **k):
        return _lam_sach_latex(ham(*a, **k))
    return boc


for _ten, _ham in list(globals().items()):
    if re.match(r"^L10_C6_.*_\d\d$", _ten) and callable(_ham):
        globals()[_ten] = _boc_lam_sach(_ham)


# ======================================================================
# ĐÚNG/SAI TF_C..TF_F lấy từ NGÂN HÀNG ĐỀ CỐ ĐỊNH (CLAUDE THEM 14/12/2026 - cô Lan duyệt lại).
# Nguồn: NganHangDe_CoDinh/python_web/L10_C6_TF_bosung.py (01/12/2026). Mỗi ý có >= 3 đúng và >= 3 sai.
# Đặt SAU vòng bọc _lam_sach_latex vì các hàm này tự định dạng số ({,} và \, ) - không bọc lại.
# ======================================================================
from fractions import Fraction as Fr

_R = r"\mathbb{R}"
_D = r"\mathscr{D}"


def _f(x):
    """Số (int/Fraction) -> chuỗi LaTeX: dấu phẩy thập phân {,}, nghìn cách \\,."""
    if isinstance(x, str):
        return x
    x = Fr(x)
    t = x * 10000
    assert t.denominator == 1, "khong huu han"
    neg = x < 0
    x = abs(x)
    ng, le = divmod(x.numerator * 10000 // x.denominator, 10000)
    s = format(ng, ",d").replace(",", r"\,")
    if le:
        s += "{,}" + ("%04d" % le).rstrip("0")
    return ("-" if neg else "") + s


def _fr(x):
    """Số hữu tỉ bất kỳ: nguyên -> số; phân số -> \\dfrac{p}{q}."""
    x = Fr(x)
    if x.denominator == 1:
        return _f(x)
    return r"%s\dfrac{%d}{%d}" % ("-" if x < 0 else "", abs(x.numerator), x.denominator)


def _Y(T, F):
    """T: [(mẫu, giá trị, lời giải)] ; F: [(mẫu, giá trị sai, giá trị đúng, lý do)]. {v} -> $giá trị$."""
    F = [x for x in F if ("{v}" not in x[0]) or x[1] != x[2]]
    assert len(T) >= 3 and len(F) >= 3
    out = []
    for tpl, v, g in T:
        out.append((r"{\True %s}" % tpl.replace("{v}", "$%s$" % _f(v)), "True. " + g))
    for tpl, v, d, g in F:
        out.append((r"{%s}" % tpl.replace("{v}", "$%s$" % _f(v)), ("False. %s The correct result is $%s$." % (g, _f(d))) if "{v}" in tpl else ("False. " + g)))
    return out


def _T(t, g):
    return (t, 0, g)


def _F(t, g):
    return (t, 0, 0, g)


def _lap(xay):
    for _ in range(2000):
        try:
            return xay()
        except AssertionError:
            continue
    raise RuntimeError("khong xay duoc cau TF")


def _lin(a, b):
    """ax+b dạng LaTeX."""
    a, b = Fr(a), Fr(b)
    s = ""
    if a != 0:
        s = ("" if a == 1 else "-" if a == -1 else _f(a)) + "x"
    if b != 0:
        s += ("+" if (b > 0 and s) else "") + _f(b)
    return s or "0"


def _quad(a, b, c):
    """ax^2+bx+c dạng LaTeX."""
    a, b, c = Fr(a), Fr(b), Fr(c)
    s = ""
    if a != 0:
        s = ("" if a == 1 else "-" if a == -1 else _f(a)) + "x^2"
    if b != 0:
        s += ("-" if b < 0 else ("+" if s else "")) + ("" if abs(b) == 1 else _f(abs(b))) + "x"
    if c != 0:
        s += ("-" if c < 0 else ("+" if s else "")) + _f(abs(c))
    return s or "0"


def _sq(h):
    """(x-h) dạng LaTeX."""
    return "x" if h == 0 else ("x-%s" % _f(h) if h > 0 else "x+%s" % _f(-h))


def _pt(x, y):
    return "(%s;%s)" % (_f(x), _f(y))


def _half(b0, right, closed=True):
    b = _f(b0)
    if right:
        return (r"[%s;+\infty)" if closed else r"(%s;+\infty)") % b
    return (r"(-\infty;%s]" if closed else r"(-\infty;%s)") % b


# ---------- TF_C: tập xác định của hàm số ----------
def L10_C6_TF_C_01(socau, socot=1):
    r"""Đúng/Sai - tập xác định của hàm số: phân thức bậc nhất, căn bậc nhất, căn chia nhị thức, phân thức có tham số."""
    cauTF = ''
    for _ in range(socau):
        def xay():
            # a) NB: phân thức bậc nhất
            A = random.choice([1, 2, 3, 4, -1, -2, -3])
            B = random.choice([-5, -3, -2, -1, 1, 2, 3, 5])
            r = random.choice([-4, -3, -2, -1, 1, 2, 3, 4])
            t = random.choice([x for x in range(-5, 6) if x not in (r, -r)])
            ya = r"\dfrac{%s}{%s}" % (_lin(A, B), _lin(1, -r))
            ma = _lin(1, -r)
            sa = [
                _T("The domain of the function $y=%s$ is $%s=%s\\setminus\\{%s\\}$" % (ya, _D, _R, _f(r)),
                   "The function is defined when $%s\\ne0\\Leftrightarrow x\\ne %s$." % (ma, _f(r))),
                _T("The function $y=%s$ is defined at $x=%s$" % (ya, _f(t)),
                   "At $x=%s$ the denominator is $%s\\ne0$." % (_f(t), _f(t - r))),
                _T("The function $y=%s$ is not defined at $x=%s$" % (ya, _f(r)),
                   "At $x=%s$ the denominator $%s=0$." % (_f(r), ma)),
            ]
            fa = [
                _F(_ml(80, "The domain of the function $y=%s$ is $%s=%s\\setminus\\{%s\\}$" % (ya, _D, _R, _f(-r))),
                   "The denominator is $0$ when $x=%s$, so $x=%s$ must be excluded, \\textbf{not} $x=%s$." % (_f(r), _f(r), _f(-r))),
                _F(_ml(91, "The function $y=%s$ is defined at $x=%s$" % (ya, _f(r))),
                   "At $x=%s$ the denominator is $0$, so the function is \\textbf{not defined}." % _f(r)),
                _F(_ml(91, "The domain of the function $y=%s$ is $%s=%s$" % (ya, _D, _R)),
                   "For a rational function, the point where the denominator is $0$ must be excluded, namely $x=%s$." % _f(r)),
                _F(_ml(3, "The function $y=%s$ is not defined at $x=%s$" % (ya, _f(t))),
                   "At $x=%s$ the denominator is $%s\\ne0$, so the function is defined." % (_f(t), _f(t - r))),
            ]
            # b) TH: căn thức bậc nhất
            p = random.choice([1, 2, -1, -2])
            q = random.choice([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5])
            b0 = Fr(-q, p)
            assert b0 != 0
            right = p > 0
            sg = 1 if right else -1
            yb = r"\sqrt{%s}" % _lin(p, q)
            dok = _half(b0, right)
            dsai = [_half(b0, right, False), _half(b0, not right), _half(-b0, right)]
            cmp_ = r"\ge" if right else r"\le"
            sb = [
                _T("The domain of the function $y=%s$ is $%s=%s$" % (yb, _D, dok),
                   "The function is defined when $%s\\ge0\\Leftrightarrow x%s%s$, so $%s=%s$." % (_lin(p, q), cmp_, _f(b0), _D, dok)),
                _T("The function $y=%s$ is defined at $x=%s$" % (yb, _f(b0)),
                   "At $x=%s$ the expression under the root is $0\\ge0$." % _f(b0)),
                _T("The function $y=%s$ is not defined at $x=%s$" % (yb, _f(b0 - sg)),
                   "At $x=%s$ the expression under the root is $%s<0$." % (_f(b0 - sg), _f(p * (b0 - sg) + q))),
            ]
            fb = [
                _F(_ml(1, "The domain of the function $y=%s$ is $%s=%s$" % (yb, _D, dsai[0])),
                   "The expression under the root may be $0$, so $x=%s$ must be included: $%s=%s$." % (_f(b0), _D, dok)),
                _F(_ml(92, "The domain of the function $y=%s$ is $%s=%s$" % (yb, _D, dsai[1])),
                   "Solving $%s\\ge0$ gives $x%s%s$, so $%s=%s$." % (_lin(p, q), cmp_, _f(b0), _D, dok)),
                _F(_ml(80, "The domain of the function $y=%s$ is $%s=%s$" % (yb, _D, dsai[2])),
                   "The endpoint of the domain is the root of $%s=0$, that is, $x=%s$ (not $x=%s$)." % (_lin(p, q), _f(b0), _f(-b0))),
                _F(_ml(92, "The function $y=%s$ is defined at $x=%s$" % (yb, _f(b0 - sg))),
                   "At $x=%s$ the expression under the root is $%s<0$, so the function is not defined." % (_f(b0 - sg), _f(p * (b0 - sg) + q))),
            ]
            # c) VD: căn chia nhị thức
            p2 = random.choice([1, 2])
            c0 = random.randint(-3, 3)
            q2 = -p2 * c0
            r2 = c0 + random.randint(1, 3)
            t2 = random.choice([c0 + k for k in range(0, 5) if c0 + k != r2])
            yc = r"\dfrac{\sqrt{%s}}{%s}" % (_lin(p2, q2), _lin(1, -r2))
            dok2 = r"%s\setminus\{%s\}" % (_half(c0, True), _f(r2))
            sc = [
                _T("The domain of the function $y=%s$ is $%s=%s$" % (yc, _D, dok2),
                   "Conditions: $%s\\ge0$ and $%s\\ne0$, that is, $x\\ge%s$ and $x\\ne%s$ (and $%s>%s$, so $x=%s$ really must be excluded)." % (_lin(p2, q2), _lin(1, -r2), _f(c0), _f(r2), _f(r2), _f(c0), _f(r2))),
                _T("The function $y=%s$ is defined at $x=%s$" % (yc, _f(c0)),
                   "At $x=%s$ the expression under the root is $0$ and the denominator is $%s\\ne0$." % (_f(c0), _f(c0 - r2))),
                _T("The function $y=%s$ is not defined at $x=%s$" % (yc, _f(r2)),
                   "At $x=%s$ the denominator is $0$." % _f(r2)),
                _T("The function $y=%s$ is defined at $x=%s$" % (yc, _f(t2)),
                   "At $x=%s$: $%s\\ge0$ and the denominator is $%s\\ne0$." % (_f(t2), _f(p2 * t2 + q2), _f(t2 - r2))),
            ]
            fc = [
                _F(_ml(91, "The domain of the function $y=%s$ is $%s=%s$" % (yc, _D, _half(c0, True))),
                   "We must also exclude $x=%s$ because it makes the denominator $0$: $%s=%s$." % (_f(r2), _D, dok2)),
                _F(_ml(1, "The domain of the function $y=%s$ is $%s=%s\\setminus\\{%s\\}$" % (yc, _D, _half(c0, True, False), _f(r2))),
                   "At $x=%s$ the expression under the root is $0$, which is still defined, so $x=%s$ must be included." % (_f(c0), _f(c0))),
                _F(_ml(91, "The function $y=%s$ is defined at $x=%s$" % (yc, _f(r2))),
                   "At $x=%s$ the denominator is $0$, so the function is not defined." % _f(r2)),
                _F(_ml(92, "The domain of the function $y=%s$ is $%s=%s\\setminus\\{%s\\}$" % (yc, _D, _R, _f(r2))),
                   "The condition for the root must be added: $x\\ge%s$." % _f(c0)),
                _F(_ml(1, "The function $y=%s$ is not defined at $x=%s$" % (yc, _f(c0))),
                   "At $x=%s$ the expression under the root is $0$ and the denominator is $%s\\ne0$, so the function is defined." % (_f(c0), _f(c0 - r2))),
            ]
            # d) VDC: phân thức chứa tham số m
            pa = random.choice([1, 2, 3])
            u = random.randint(1, 3)
            m1 = pa * pa + u
            s2 = random.choice([1, 2])
            m2 = pa * pa - s2 * s2
            yd = r"\dfrac{1}{x^2-%sx+m}" % _f(2 * pa)
            sd = [
                _T("The function $y=%s$ has domain $%s$ if and only if $m>%s$" % (yd, _R, _f(pa * pa)),
                   "Defined on $%s$ $\\Leftrightarrow x^2-%sx+m\\ne0$ for every $x$ $\\Leftrightarrow \\Delta'=%s-m<0\\Leftrightarrow m>%s$." % (_R, _f(2 * pa), _f(pa * pa), _f(pa * pa))),
                _T("For $m=%s$, the function $y=%s$ has domain $%s$" % (_f(m1), yd, _R),
                   "Since $m=%s>%s$, $\\Delta'=%s-%s<0$, so the denominator is never $0$." % (_f(m1), _f(pa * pa), _f(pa * pa), _f(m1))),
                _T("For $m=%s$, the function $y=%s$ has domain $%s\\setminus\\{%s\\}$" % (_f(pa * pa), yd, _R, _f(pa)),
                   "For $m=%s$ the denominator is $(x-%s)^2$, which is $0$ only at $x=%s$." % (_f(pa * pa), _f(pa), _f(pa))),
                _T("For $m=%s$, the function $y=%s$ has domain $%s\\setminus\\{%s;%s\\}$" % (_f(m2), yd, _R, _f(pa - s2), _f(pa + s2)),
                   "For $m=%s$ the denominator is $(x-%s)^2-%s=(x-%s)(x-%s)$, which is $0$ at $x=%s$ or $x=%s$." % (_f(m2), _f(pa), _f(s2 * s2), _f(pa - s2), _f(pa + s2), _f(pa - s2), _f(pa + s2))),
            ]
            fd = [
                _F(_ml(91, "The function $y=%s$ has domain $%s$ if and only if $m\\ge%s$" % (yd, _R, _f(pa * pa))),
                   "For $m=%s$ the denominator is $(x-%s)^2$, which vanishes at $x=%s$, so $m=%s$ does \\textbf{not} work; the correct condition is $m>%s$." % (_f(pa * pa), _f(pa), _f(pa), _f(pa * pa), _f(pa * pa))),
                _F(_ml(9, "The function $y=%s$ has domain $%s$ if and only if $m<%s$" % (yd, _R, _f(pa * pa))),
                   "When $m<%s$, $\\Delta'>0$, so the denominator has roots that must be excluded; the correct condition is $m>%s$." % (_f(pa * pa), _f(pa * pa))),
                _F(_ml(9, "For $m=%s$, the function $y=%s$ has domain $%s\\setminus\\{%s\\}$" % (_f(m1), yd, _R, _f(pa))),
                   "For $m=%s>%s$ the denominator is never $0$, so the domain is $%s$." % (_f(m1), _f(pa * pa), _R)),
                _F(_ml(91, "For $m=%s$, the function $y=%s$ has domain $%s$" % (_f(pa * pa), yd, _R)),
                   "For $m=%s$ the denominator $(x-%s)^2=0$ at $x=%s$, so $x=%s$ must be excluded." % (_f(pa * pa), _f(pa), _f(pa), _f(pa))),
                _F(_ml(91, "For $m=%s$, the function $y=%s$ has domain $%s$" % (_f(m2), yd, _R)),
                   "For $m=%s<%s$, $\\Delta'>0$, so the denominator is $0$ at $x=%s$ and $x=%s$." % (_f(m2), _f(pa * pa), _f(pa - s2), _f(pa + s2))),
            ]
            # THÊM 29/12/2026 (cô Lan: mỗi ý nên có nhiều hơn 3 phát biểu đúng, 3 phát biểu sai)
            nho6 = -((-b0.numerator) // b0.denominator) if right else b0.numerator // b0.denominator
            cucn = "smallest" if right else "largest"
            dem6 = r2 + 2 - c0
            hrm = 10 - pa * pa
            _nd6y(sa, fa,
                  mot_cach(r"The condition for the function $y=%s$ to be defined is $x\ne%s$ || The function $y=%s$ is defined under the condition $x\ne%s$") % (ya, _f(r),),
                  [_ml(80, mot_cach(r"The condition for the function $y=%s$ to be defined is $x\ne%s$ || The function $y=%s$ is defined under the condition $x\ne%s$") % (ya, _f(-r),))] if list(map(str, (ya, _f(-r),))) != list(map(str, (ya, _f(r),))) else [],
                  r"The denominator $%s\ne0\Leftrightarrow x\ne%s$." % (ma, _f(r),))
            _nd6y(sa, fa,
                  mot_cach(r"Exactly one real number does not belong to the domain of the function $y=%s$ || The domain of the function $y=%s$ is the set of real numbers with exactly one number removed") % (ya,),
                  [_ml(91, mot_cach(r"Every real number belongs to the domain of the function $y=%s$ || No real number is removed from the domain of the function $y=%s$") % (ya,))],
                  r"Only $x=%s$ makes the denominator $0$." % (_f(r),))
            _nd6y(sa, fa,
                  r"The function $y=%s$ is defined on the interval $(%s;+\infty)$" % (ya, _f(r),),
                  [_ml(91, r"The function $y=%s$ is defined on the interval $(%s;+\infty)$" % (ya, _f(r - 1),))] if list(map(str, (ya, _f(r - 1),))) != list(map(str, (ya, _f(r),))) else [],
                  r"The given interval lies in the domain if and only if it does not contain $x=%s$." % (_f(r),))
            _nd6y(sb, fb,
                  mot_cach(r"The condition for the function $y=%s$ to be defined is $%s\ge0$ || The function $y=%s$ is defined under the condition $%s\ge0$") % (yb, _lin(p, q),),
                  [_ml(1, mot_cach(r"The condition for the function $y=%s$ to be defined is $%s>0$ || The function $y=%s$ is defined under the condition $%s>0$") % (yb, _lin(p, q),))],
                  r"The expression under the square root must be non-negative; it may be $0$ at $x=%s$." % (_f(b0),))
            _nd6y(sb, fb,
                  r"The %s integer in the domain of the function $y=%s$ is $%s$" % (cucn, yb, _f(nho6),),
                  [_ml(92, r"The %s integer in the domain of the function $y=%s$ is $%s$" % (cucn, yb, _f(nho6 - sg),))] if list(map(str, (cucn, yb, _f(nho6 - sg),))) != list(map(str, (cucn, yb, _f(nho6),))) else [],
                  r"The domain is $%s$." % (dok,))
            _nd6y(sb, fb,
                  mot_cach(r"Every number in the interval $%s$ belongs to the domain of the function $y=%s$ || The interval $%s$ is a subset of the domain of the function $y=%s$") % (_half(b0, right, False), yb,),
                  [_ml(92, mot_cach(r"Every number in the interval $%s$ belongs to the domain of the function $y=%s$ || The interval $%s$ is a subset of the domain of the function $y=%s$") % (_half(b0, not right, False), yb,))] if list(map(str, (_half(b0, not right, False), yb,))) != list(map(str, (_half(b0, right, False), yb,))) else [],
                  r"The domain is $%s$." % (dok,))
            _nd6y(sc, fc,
                  mot_cach(r"The condition for the function $y=%s$ to be defined is $x\ge%s$ and $x\ne%s$ || The function $y=%s$ is defined under the condition $x\ge%s$ and $x\ne%s$") % (yc, _f(c0), _f(r2),),
                  [_ml(1, mot_cach(r"The condition for the function $y=%s$ to be defined is $x>%s$ and $x\ne%s$ || The function $y=%s$ is defined under the condition $x>%s$ and $x\ne%s$") % (yc, _f(c0), _f(r2),))],
                  r"We need $%s\ge0$ and $%s\ne0$." % (_lin(p2, q2), _lin(1, -r2),))
            _nd6y(sc, fc,
                  r"In the closed interval $[%s;%s]$ there are exactly $%d$ integers in the domain of the function $y=%s$" % (_f(c0 - 2), _f(r2 + 2), dem6, yc,),
                  [_ml(91, r"In the closed interval $[%s;%s]$ there are exactly $%d$ integers in the domain of the function $y=%s$" % (_f(c0 - 2), _f(r2 + 2), dem6 + 1, yc,))] if list(map(str, (_f(c0 - 2), _f(r2 + 2), dem6 + 1, yc,))) != list(map(str, (_f(c0 - 2), _f(r2 + 2), dem6, yc,))) else [],
                  r"They are the integers from $%s$ to $%s$, except $%s$." % (_f(c0), _f(r2 + 2), _f(r2),))
            _nd6y(sd, fd,
                  mot_cach(r"There are exactly $%d$ integers $m$ in the closed interval $[-10;10]$ for which the function $y=%s$ has domain $%s$ || For exactly $%d$ integer values of $m$ in the closed interval $[-10;10]$, the function $y=%s$ is defined on $%s$") % (hrm, yd, _R,),
                  [_ml(91, mot_cach(r"There are exactly $%d$ integers $m$ in the closed interval $[-10;10]$ for which the function $y=%s$ has domain $%s$ || For exactly $%d$ integer values of $m$ in the closed interval $[-10;10]$, the function $y=%s$ is defined on $%s$") % (hrm + 1, yd, _R,))] if list(map(str, (hrm + 1, yd, _R,))) != list(map(str, (hrm, yd, _R,))) else [],
                  r"The condition is $m>%s$; from $%s$ to $10$ there are $%d$ integers." % (_f(pa * pa), _f(pa * pa + 1), hrm,))
            _nd6y(sd, fd,
                  mot_cach(r"For all $m<%s$, the domain of the function $y=%s$ is the set $%s$ with exactly two numbers removed || When $m<%s$, exactly two real numbers do not belong to the domain of the function $y=%s$ on $%s$") % (_f(pa * pa), yd, _R,),
                  [_ml(9, mot_cach(r"For all $m<%s$, the domain of the function $y=%s$ is the set $%s$ with exactly one number removed || When $m<%s$, exactly one real number does not belong to the domain of the function $y=%s$ on $%s$") % (_f(pa * pa), yd, _R,))],
                  r"When $m<%s$, $\Delta'=%s-m>0$, so the denominator has two distinct zeros." % (_f(pa * pa), _f(pa * pa),))
            ds = [_Y(sa, fa), _Y(sb, fb), _Y(sc, fc), _Y(sd, fd)]
            debai = r"Determine whether each of the following statements about the domain of a function is true or false."
            return debai, ds
        debai, ds = _lap(xay)
        cauTF += TF_baitoan_du(debai, ds, 0, 0, socot)
    return cauTF


# ---------- TF_D: hàm số bậc hai cho bằng công thức ----------
def L10_C6_TF_D_01(socau, socot=1):
    r"""Đúng/Sai - hàm số bậc hai y=ax^2+bx+c: đỉnh, trục đối xứng, tính đơn điệu, giá trị cực trị, giao điểm với Ox và y=m, GTLN/GTNN trên đoạn."""
    cauTF = ''
    for _ in range(socau):
        def xay():
            a = random.choice([1, 2, 3, -1, -2, -3])
            h = random.choice([-3, -2, -1, 1, 2, 3])
            k = random.randint(-6, 6)
            assert k != 0
            b, c = -2 * a * h, a * h * h + k
            assert b != c and c != 0
            f = lambda x: a * x * x + b * x + c
            assert f(h) == k
            up = a > 0
            ct = "up" if up else "down"
            ct2 = "down" if up else "up"
            yq = _quad(a, b, c)
            debai = "The graph of the function $y=%s$ is the parabola $(P)$." % yq
            I = _pt(h, k)
            # a) NB
            sa = [
                _T("The vertex of $(P)$ is the point $I%s$" % I,
                   r"$x_I=-\dfrac{b}{2a}=-\dfrac{%s}{%s}=%s$; $y_I=f(%s)=%s$." % (_f(b), _f(2 * a), _f(h), _f(h), _f(k))),
                _T("The axis of symmetry of $(P)$ is the line $x=%s$" % _f(h),
                   "The axis of symmetry is $x=-\\dfrac{b}{2a}=%s$." % _f(h)),
                _T("$(P)$ meets the y-axis at the point $%s$" % _pt(0, c),
                   "Setting $x=0$ gives $y=%s$." % _f(c)),
                _T("The parabola $(P)$ opens %s" % ct,
                   "The coefficient $a=%s%s0$, so the parabola opens %s." % (_f(a), ">" if up else "<", ct)),
            ]
            fa = [
                _F(_ml(1, "The vertex of $(P)$ is the point $I%s$" % _pt(-h, k)),
                   "The x-coordinate of the vertex is $x_I=-\\dfrac{b}{2a}=%s$ (not $%s$); the vertex is $I%s$." % (_f(h), _f(-h), I)),
                _F(_ml(7, "The vertex of $(P)$ is the point $I%s$" % _pt(h, -k)),
                   "The y-coordinate of the vertex is $y_I=f(%s)=%s$ (not $%s$)." % (_f(h), _f(k), _f(-k))),
                _F(_ml(1, "The axis of symmetry of $(P)$ is the line $x=%s$" % _f(-h)),
                   "The axis of symmetry is $x=-\\dfrac{b}{2a}=%s$." % _f(h)),
                _F(_ml(5, "$(P)$ meets the y-axis at the point $%s$" % _pt(0, b)),
                   "The intersection with $Oy$ has y-coordinate $c=%s$, not the coefficient $b$." % _f(c)),
                _F(_ml(6, "The parabola $(P)$ opens %s" % ct2),
                   "The coefficient $a=%s%s0$, so the parabola opens %s." % (_f(a), ">" if up else "<", ct)),
            ]
            # b) TH: đơn điệu, cực trị
            right_t = "increasing" if up else "decreasing"
            right_f = "decreasing" if up else "increasing"
            ext_t = "smallest value" if up else "largest value"
            ext_f = "largest value" if up else "smallest value"
            sb = [
                _T("The function is %s on the interval $(%s;+\\infty)$" % (right_t, _f(h)),
                   "Since $a%s0$, the function is %s on $(%s;+\\infty)$." % (">" if up else "<", right_t, _f(h))),
                _T("The function is %s on the interval $(-\\infty;%s)$" % (right_f, _f(h)),
                   "Since $a%s0$, the function is %s on $(-\\infty;%s)$." % (">" if up else "<", right_f, _f(h))),
                _T("The function attains its %s, $%s$, at $x=%s$" % (ext_t, _f(k), _f(h)),
                   "Since $a%s0$, the %s is $y_I=%s$, attained at $x=%s$." % (">" if up else "<", ext_t, _f(k), _f(h))),
            ]
            fb = [
                _F(_ml(4, "The function is %s on the interval $(%s;+\\infty)$" % (right_f, _f(h))),
                   "Since $a%s0$, the function is %s (not %s) on $(%s;+\\infty)$." % (">" if up else "<", right_t, right_f, _f(h))),
                _F(_ml(4, "The function is %s on the interval $(-\\infty;%s)$" % (right_t, _f(h))),
                   "Since $a%s0$, the function is %s (not %s) on $(-\\infty;%s)$." % (">" if up else "<", right_f, right_t, _f(h))),
                _F(_ml(5, "The function attains its %s, $%s$, at $x=%s$" % (ext_f, _f(k), _f(h))),
                   "Since $a%s0$, $y_I=%s$ is the %s; the function has no %s." % (">" if up else "<", _f(k), ext_t, ext_f)),
                _F(_ml(2, "The function attains its %s, $%s$, at $x=%s$" % (ext_t, _f(k), _f(-h))),
                   "The %s is attained at the vertex, that is, at $x=%s$ (not $x=%s$)." % (ext_t, _f(h), _f(-h))),
                _F(_ml(4, "The function is increasing on $%s$" % _R),
                   "A quadratic function changes direction at the x-coordinate of the vertex $x=%s$, so it is not monotonic on all of $%s$." % (_f(h), _R)),
            ]
            # c) VD: điểm thuộc đồ thị, giao Ox, tập giá trị
            t = random.choice([x for x in range(-4, 5) if x != h])
            yt = f(t)
            disc = b * b - 4 * a * c
            assert disc == -4 * a * k
            n_ox = 2 if disc > 0 else (1 if disc == 0 else 0)
            n_bad = random.choice([n for n in (0, 1, 2) if n != n_ox])
            dd = random.choice([1, 2])
            rng_t = r"[%s;+\infty)" % _f(k) if up else r"(-\infty;%s]" % _f(k)
            rng_f = r"(-\infty;%s]" % _f(k) if up else r"[%s;+\infty)" % _f(k)
            sc = [
                _T("The point $M%s$ lies on the graph $(P)$" % _pt(t, yt),
                   r"Substitute $x=%s$: $y=%s$." % (_f(t), _f(yt))),
                _T("The graph $(P)$ has exactly $%d$ common point(s) with the x-axis" % n_ox,
                   r"$\Delta=b^2-4ac=%s$, %s." % (_f(disc), "$\\Delta>0$, so there are two roots" if n_ox == 2 else ("$\\Delta=0$, so there is a double root" if n_ox == 1 else "$\\Delta<0$, so there are no roots"))),
                _T("The range of the function is $%s$" % rng_t,
                   "Since $a%s0$ and $y_I=%s$, the range is $%s$." % (">" if up else "<", _f(k), rng_t)),
            ]
            fc = [
                _F(_ml(14, "The point $N%s$ lies on the graph $(P)$" % _pt(t, yt + dd)),
                   "At $x=%s$ we have $y=%s\\ne%s$." % (_f(t), _f(yt), _f(yt + dd))),
                _F(_ml(11, "The graph $(P)$ has exactly $%d$ common point(s) with the x-axis" % n_bad),
                   "$\\Delta=%s$, so the number of common points is $%d$, not $%d$." % (_f(disc), n_ox, n_bad)),
                _F(_ml(5, "The range of the function is $%s$" % rng_f),
                   "Since $a%s0$, the range is $%s$." % (">" if up else "<", rng_t)),
                _F(_ml(5, "The range of the function is $%s$" % _R),
                   "A quadratic function has an extreme value at the vertex, so its range is not all of $%s$." % _R),
            ]
            # d) VDC: y=m, đoạn
            M = random.randint(6, 9)
            cnt = sum(1 for m in range(-M, M + 1) if (m > k if up else m < k))
            assert cnt >= 1
            pp, qq = random.randint(1, 3), random.randint(1, 3)
            u, v = h - pp, h + qq
            # kiểm vét cạn trên lưới nửa đơn vị
            grid = [Fr(u) + Fr(i, 2) for i in range(int((v - u) * 2) + 1)]
            vals = [a * g * g + b * g + c for g in grid]
            val = max(vals) if up else min(vals)
            assert val == max(f(u), f(v)) if up else val == min(f(u), f(v))
            ext_e = "largest value" if up else "smallest value"
            ext_o = "smallest value" if up else "largest value"
            ineq = (">" if up else "<")
            ineq_f = ("<" if up else ">")
            ineq_e = (r"\ge" if up else r"\le")
            sd = [
                _T("The line $y=m$ meets $(P)$ at two distinct points if and only if $m%s%s$" % (ineq, _f(k)),
                   "The equation $%s=m$ has two distinct roots $\\Leftrightarrow$ $m$ is %s the extreme value $y_I=%s$, that is, $m%s%s$." % (yq, "above" if up else "below", _f(k), ineq, _f(k))),
                _T("The line $y=%s$ has exactly one common point with $(P)$" % _f(k),
                   "The line $y=%s$ passes through the vertex $I%s$ and is parallel to the x-axis, so it is tangent to $(P)$ at $I$." % (_f(k), I)),
                _T("There are exactly $%d$ integers $m$ in $[%s;%s]$ for which the line $y=m$ meets $(P)$ at two distinct points" % (cnt, _f(-M), _f(M)),
                   "The condition $m%s%s$ with $m\\in\\mathbb{Z}$, $-%s\\le m\\le %s$ gives $%d$ values." % (ineq, _f(k), _f(M), _f(M), cnt)),
                _T("The %s of the function on $[%s;%s]$ is $%s$" % (ext_e, _f(u), _f(v), _f(val)),
                   "The vertex $x=%s\\in[%s;%s]$; compare $f(%s)=%s$ and $f(%s)=%s$ (the vertex gives the %s $%s$), so the %s is $%s$." % (_f(h), _f(u), _f(v), _f(u), _f(f(u)), _f(v), _f(f(v)), ext_o, _f(k), ext_e, _f(val))),
            ]
            fd = [
                _F(_ml(5, "The line $y=m$ meets $(P)$ at two distinct points if and only if $m%s%s$" % (ineq_f, _f(k))),
                   "For $m%s%s$ the line $y=m$ lies outside the range, so it does not meet $(P)$; the correct condition is $m%s%s$." % (ineq_f, _f(k), ineq, _f(k))),
                _F(_ml(10, "The line $y=m$ meets $(P)$ at two distinct points if and only if $m%s%s$" % (ineq_e, _f(k))),
                   "For $m=%s$ the line has only one common point with $(P)$, so the condition must be $m%s%s$." % (_f(k), ineq, _f(k))),
                _F(_ml(10, "There are exactly $%d$ integers $m$ in $[%s;%s]$ for which the line $y=m$ meets $(P)$ at two distinct points" % (cnt + 1, _f(-M), _f(M))),
                   "The condition $m%s%s$ gives only $%d$ integers ($m=%s$ is not counted)." % (ineq, _f(k), cnt, _f(k))),
                _F("The %s of the function on $[%s;%s]$ is $%s$" % (ext_e, _f(u), _f(v), _f(val + dd)),
                   "The %s is $%s$ (compare $f(%s)=%s$ and $f(%s)=%s$)." % (ext_e, _f(val), _f(u), _f(f(u)), _f(v), _f(f(v)))),
                _F(_ml(10, "The line $y=%s$ has no common point with $(P)$" % _f(k)),
                   "The line $y=%s$ touches $(P)$ at the vertex $I%s$." % (_f(k), I)),
            ]
            # THÊM 29/12/2026 (cô Lan: mỗi ý nên có nhiều hơn 3 phát biểu đúng, 3 phát biểu sai)
            ge6, le6 = (r"\ge", r"\le") if up else (r"\le", r"\ge")
            du6 = 1 if up else -1
            _nd6y(sa, fa,
                  mot_cach(r"The vertex of $(P)$ has x-coordinate $%s$ || The x-coordinate of the vertex of the parabola $(P)$ is $%s$") % (_f(h),),
                  [_ml(1, mot_cach(r"The vertex of $(P)$ has x-coordinate $%s$ || The x-coordinate of the vertex of the parabola $(P)$ is $%s$") % (_f(-h),))] if list(map(str, (_f(-h),))) != list(map(str, (_f(h),))) else [],
                  r"$x_I=-\dfrac{b}{2a}=%s$." % (_f(h),))
            _nd6y(sa, fa,
                  mot_cach(r"The coefficient $a$ of the function is $%s$ || In the formula of the function, the coefficient of $x^2$ is $%s$") % (_f(a),),
                  [_ml(8, mot_cach(r"The coefficient $a$ of the function is $%s$ || In the formula of the function, the coefficient of $x^2$ is $%s$") % (_f(b),))] if list(map(str, (_f(b),))) != list(map(str, (_f(a),))) else [],
                  r"The coefficient of $x^2$ is $%s$ and the coefficient of $x$ is $%s$." % (_f(a), _f(b),))
            _nd6y(sb, fb,
                  r"The function is %s on the interval $%s$" % (right_t, _pt(h + 1, h + 4),),
                  [_ml(4, r"The function is %s on the interval $%s$" % (right_f, _pt(h + 1, h + 4),))] if list(map(str, (right_f, _pt(h + 1, h + 4),))) != list(map(str, (right_t, _pt(h + 1, h + 4),))) else [],
                  r"This interval is to the right of the x-coordinate $x=%s$ of the vertex, where the function is %s." % (_f(h), right_t,))
            _nd6y(sb, fb,
                  mot_cach(r"The value of the function at $x=%s$ is $%s$ || When $x=%s$, $y=%s$") % (_f(h + 1), _f(k + a),),
                  [_ml(80, mot_cach(r"The value of the function at $x=%s$ is $%s$ || When $x=%s$, $y=%s$") % (_f(h + 1), _f(k - a),))] if list(map(str, (_f(h + 1), _f(k - a),))) != list(map(str, (_f(h + 1), _f(k + a),))) else [],
                  r"Substituting $x=%s$ gives $y=%s$." % (_f(h + 1), _f(k + a),))
            _nd6y(sb, fb,
                  r"The function has no %s on $%s$" % (ext_f, _R,),
                  [_ml(5, r"The function has no %s on $%s$" % (ext_t, _R,))] if list(map(str, (ext_t, _R,))) != list(map(str, (ext_f, _R,))) else [],
                  r"The coefficient $a=%s$, so on $%s$ the function has only a %s." % (_f(a), _R, ext_t,))
            _nd6y(sc, fc,
                  mot_cach(r"The two points of $(P)$ with x-coordinates $%s$ and $%s$ have the same y-coordinate || At $x=%s$ and $x=%s$, the function takes the same value") % (_f(h - 2), _f(h + 2),),
                  [_ml(9, mot_cach(r"The two points of $(P)$ with x-coordinates $%s$ and $%s$ have the same y-coordinate || At $x=%s$ and $x=%s$, the function takes the same value") % (_f(h - 2), _f(h + 1),))] if list(map(str, (_f(h - 2), _f(h + 1),))) != list(map(str, (_f(h - 2), _f(h + 2),))) else [],
                  r"Two points of $(P)$ have the same y-coordinate when their x-coordinates are symmetric about the axis $x=%s$." % (_f(h),))
            _nd6y(sc, fc,
                  mot_cach(r"Every point $(x;y)$ of $(P)$ satisfies $y%s%s$ || The y-coordinate of every point of $(P)$ satisfies $y%s%s$") % (ge6, _f(k),),
                  [_ml(5, mot_cach(r"Every point $(x;y)$ of $(P)$ satisfies $y%s%s$ || The y-coordinate of every point of $(P)$ satisfies $y%s%s$") % (le6, _f(k),))] if list(map(str, (le6, _f(k),))) != list(map(str, (ge6, _f(k),))) else [],
                  r"At the vertex $I%s$ the function attains its %s." % (I, ext_t,))
            _nd6y(sc, fc,
                  mot_cach(r"The vertex of $(P)$ is at a distance of $%s$ from the x-axis || The distance from the vertex of $(P)$ to the x-axis is $%s$") % (_f(abs(k)),),
                  [_ml(1, mot_cach(r"The vertex of $(P)$ is at a distance of $%s$ from the x-axis || The distance from the vertex of $(P)$ to the x-axis is $%s$") % (_f(abs(h)),))] if list(map(str, (_f(abs(h)),))) != list(map(str, (_f(abs(k)),))) else [],
                  r"The vertex is $I%s$; its distance to the x-axis is the absolute value of its y-coordinate." % (I,))
            _nd6y(sd, fd,
                  mot_cach(r"The equation $%s=%s$ has no solution || No value of $x$ satisfies $%s=%s$") % (yq, _f(k - du6),),
                  [_ml(11, mot_cach(r"The equation $%s=%s$ has no solution || No value of $x$ satisfies $%s=%s$") % (yq, _f(k + du6),))] if list(map(str, (yq, _f(k + du6),))) != list(map(str, (yq, _f(k - du6),))) else [],
                  r"The equation has a solution if and only if the right-hand side belongs to the range $%s$." % (rng_t,))
            _nd6y(sd, fd,
                  r"On the closed interval $[%s;%s]$, the function has %s $%s$" % (_f(h + 1), _f(h + 3), ext_t, _f(k + a),),
                  [_ml(15, r"On the closed interval $[%s;%s]$, the function has %s $%s$" % (_f(h + 1), _f(h + 3), ext_t, _f(k),))] if list(map(str, (_f(h + 1), _f(h + 3), ext_t, _f(k),))) != list(map(str, (_f(h + 1), _f(h + 3), ext_t, _f(k + a),))) else [],
                  r"The x-coordinate $x=%s$ of the vertex is not in this interval; the function is %s on it, so the %s is attained at $x=%s$ and equals $%s$." % (_f(h), right_t, ext_t, _f(h + 1), _f(k + a),))
            ds = [_Y(sa, fa), _Y(sb, fb), _Y(sc, fc), _Y(sd, fd)]
            return debai, ds
        debai, ds = _lap(xay)
        cauTF += TF_baitoan_du(_ket_tf(debai), ds, 0, 0, socot)
    return cauTF


# ---------- TF_E: tam thức bậc hai - dấu, bất phương trình, tham số ----------
def L10_C6_TF_E_01(socau, socot=1):
    r"""Đúng/Sai - dấu của tam thức bậc hai, bất phương trình bậc hai (tập nghiệm, nghiệm nguyên), tam thức chứa tham số."""
    cauTF = ''
    for _ in range(socau):
        def xay():
            r1 = random.randint(-4, 1)
            r2 = r1 + random.randint(3, 6)
            a = random.choice([1, 2, 3, -1, -2, -3])
            assert r1 + r2 != 0 and r1 * r2 != 0
            b, c = -a * (r1 + r2), a * r1 * r2
            f = lambda x: a * x * x + b * x + c
            assert f(r1) == 0 and f(r2) == 0
            D0 = b * b - 4 * a * c
            assert D0 == a * a * (r2 - r1) ** 2
            fx = _quad(a, b, c)
            pm = random.choice([1, 2, 3])
            gx = r"x^2-%sx+m" % _f(2 * pm)
            debai = "Given the quadratic trinomials $f(x)=%s$ and $g(x)=%s$ ($m$ is a parameter)." % (fx, gx)
            # a) NB
            Dsai = D0 + random.choice([a * a, -a * a, 4 * abs(a)])
            assert Dsai != D0
            sa = [
                _T("The trinomial $f(x)$ has two distinct roots $x=%s$ and $x=%s$" % (_f(r1), _f(r2)),
                   "We have $f(%s)=0$ and $f(%s)=0$, and since $f$ is quadratic these are its only two roots." % (_f(r1), _f(r2))),
                _T("The discriminant of $f(x)$ is $\\Delta=%s$" % _f(D0),
                   r"$\Delta=b^2-4ac=(%s)^2-4\cdot(%s)\cdot(%s)=%s$." % (_f(b), _f(a), _f(c), _f(D0))),
                _T("The sum of the two roots of $f(x)$ is $%s$" % _f(r1 + r2),
                   "By Vieta's formulas: $x_1+x_2=-\\dfrac{b}{a}=%s$." % _f(r1 + r2)),
            ]
            fa = [
                _F(_ml(80, "The trinomial $f(x)$ has two distinct roots $x=%s$ and $x=%s$" % (_f(-r1), _f(-r2))),
                   "The roots of $f(x)$ are $%s$ and $%s$ (check: $f(%s)=0$)." % (_f(r1), _f(r2), _f(r1))),
                _F(_ml(3, "The discriminant of $f(x)$ is $\\Delta=%s$" % _f(Dsai)),
                   r"$\Delta=b^2-4ac=%s$." % _f(D0)),
                _F(_ml(8, "The trinomial $f(x)$ has no roots"),
                   "$\\Delta=%s>0$, so $f(x)$ has two distinct roots." % _f(D0)),
                _F(_ml(80, "The sum of the two roots of $f(x)$ is $%s$" % _f(-(r1 + r2))),
                   "By Vieta's formulas: $x_1+x_2=-\\dfrac{b}{a}=%s$." % _f(r1 + r2)),
            ]
            # b) TH: xét dấu
            t_in = random.randint(r1 + 1, r2 - 1)
            t_in2 = random.choice([x for x in range(r1 + 1, r2) if x != t_in] or [t_in])
            t_l = r1 - random.randint(1, 2)
            t_r = r2 + random.randint(1, 2)
            sg = lambda x: ">" if f(x) > 0 else "<"
            op = lambda x: "<" if f(x) > 0 else ">"
            assert all(f(x) != 0 for x in (t_in, t_in2, t_l, t_r))
            same = ("positive" if a > 0 else "negative")
            opp = ("negative" if a > 0 else "positive")
            sb = [
                _T(r"$f(%s)%s0$" % (_f(t_in), sg(t_in)),
                   r"$f(%s)=%s$." % (_f(t_in), _f(f(t_in)))),
                _T(r"$f(%s)%s0$" % (_f(t_l), sg(t_l)),
                   r"$f(%s)=%s$." % (_f(t_l), _f(f(t_l)))),
                _T("$f(x)$ has the same sign as the coefficient $a$ when $x\\in(-\\infty;%s)\\cup(%s;+\\infty)$" % (_f(r1), _f(r2)),
                   "Outside the two roots, $f(x)$ has the same sign as $a=%s$ (that is, $f(x)$ is %s)." % (_f(a), same)),
            ]
            fb = [
                _F(_ml(3, r"$f(%s)%s0$" % (_f(t_in2), op(t_in2))),
                   "$f(%s)=%s$, so $f(%s)%s0$." % (_f(t_in2), _f(f(t_in2)), _f(t_in2), sg(t_in2))),
                _F(_ml(3, r"$f(%s)%s0$" % (_f(t_r), op(t_r))),
                   "$f(%s)=%s$, so $f(%s)%s0$." % (_f(t_r), _f(f(t_r)), _f(t_r), sg(t_r))),
                _F(_ml(3, "$f(x)$ has the same sign as the coefficient $a$ when $x\\in(%s;%s)$" % (_f(r1), _f(r2))),
                   "Between the two roots, $f(x)$ has the opposite sign to $a=%s$ (it is %s)." % (_f(a), opp)),
                _F(_ml(3, "$f(x)$ has the opposite sign to the coefficient $a$ when $x\\in(-\\infty;%s)$" % _f(r1)),
                   "For $x<%s$, $f(x)$ has the same sign as $a$." % _f(r1)),
            ]
            # c) VD: bất phương trình
            leq = a > 0
            sym = r"\le" if leq else r"\ge"
            sol = [x for x in range(r1 - 3, r2 + 4) if (f(x) <= 0 if leq else f(x) >= 0)]
            assert sol == list(range(r1, r2 + 1))
            N = len(sol)
            S = sum(sol)
            S2 = S + random.choice([1, 2, -1, -2, r2])
            assert S2 != S
            sc = [
                _T("The solution set of the inequality $f(x)%s0$ is $[%s;%s]$" % (sym, _f(r1), _f(r2)),
                   "$f(x)=0\\Leftrightarrow x\\in\\{%s;%s\\}$ and $a%s0$, so $f(x)%s0\\Leftrightarrow %s\\le x\\le %s$." % (_f(r1), _f(r2), ">" if leq else "<", sym, _f(r1), _f(r2))),
                _T("The inequality $f(x)%s0$ has exactly $%d$ integer solutions" % (sym, N),
                   "The integer solutions are $%s,\\ldots,%s$, a total of $%s-%s+1=%d$." % (_f(r1), _f(r2), _f(r2), _f(r1) if r1 >= 0 else "(%s)" % _f(r1), N)),
                _T("The sum of the integer solutions of the inequality $f(x)%s0$ is $%s$" % (sym, _f(S)),
                   "Adding the integers from $%s$ to $%s$ gives $%s$." % (_f(r1), _f(r2), _f(S))),
                _T("$x=%s$ is a solution of the inequality $f(x)%s0$" % (_f(t_in), sym),
                   r"$f(%s)=%s$ %s $0$." % (_f(t_in), _f(f(t_in)), "$\\le$" if leq else "$\\ge$")),
            ]
            fc = [
                _F(_ml(2, "The solution set of the inequality $f(x)%s0$ is $(%s;%s)$" % (sym, _f(r1), _f(r2))),
                   "The sign $%s$ allows both roots $%s$ and $%s$: the solution set is $[%s;%s]$." % (sym, _f(r1), _f(r2), _f(r1), _f(r2))),
                _F(_ml(5, "The inequality $f(x)%s0$ has exactly $%d$ integer solutions" % (sym, N + 1)),
                   "There are $%d$ integer solutions, from $%s$ to $%s$." % (N, _f(r1), _f(r2))),
                _F("The sum of the integer solutions of the inequality $f(x)%s0$ is $%s$" % (sym, _f(S2)),
                   "The sum of the integers from $%s$ to $%s$ is $%s$." % (_f(r1), _f(r2), _f(S))),
                _F(_ml(1, "$x=%s$ is a solution of the inequality $f(x)%s0$" % (_f(r2 + 1), sym)),
                   "$f(%s)=%s$ does not satisfy $f(x)%s0$." % (_f(r2 + 1), _f(f(r2 + 1)), sym)),
            ]
            # d) VDC: tham số m
            u = random.randint(1, 3)
            m1 = pm * pm + u
            M = random.randint(6, 10)
            assert M >= pm * pm
            cnt = sum(1 for m in range(-M, M + 1) if pm * pm - m <= 0)
            assert cnt == M - pm * pm + 1
            sd = [
                _T("$g(x)>0$ for every $x\\in%s$ if and only if $m>%s$" % (_R, _f(pm * pm)),
                   "$a=1>0$, so $g(x)>0,\\forall x\\Leftrightarrow\\Delta'=%s-m<0\\Leftrightarrow m>%s$." % (_f(pm * pm), _f(pm * pm))),
                _T("For $m=%s$, $g(x)>0$ for every $x\\in%s$" % (_f(m1), _R),
                   "Since $m=%s>%s$, $\\Delta'=%s<0$." % (_f(m1), _f(pm * pm), _f(pm * pm - m1))),
                _T("For $m=%s$, $g(x)\\ge0$ for every $x\\in%s$ and $g(%s)=0$" % (_f(pm * pm), _R, _f(pm)),
                   "$g(x)=(x-%s)^2\\ge0$, equal to $0$ at $x=%s$." % (_f(pm), _f(pm))),
                _T("There are exactly $%d$ integers $m$ in $[%s;%s]$ such that $g(x)\\ge0$ for every $x\\in%s$" % (cnt, _f(-M), _f(M), _R),
                   "$g(x)\\ge0,\\forall x\\Leftrightarrow\\Delta'\\le0\\Leftrightarrow m\\ge%s$; the integers $%s,\\ldots,%s$ make a total of $%d$." % (_f(pm * pm), _f(pm * pm), _f(M), cnt)),
            ]
            fd = [
                _F(_ml(6, "$g(x)>0$ for every $x\\in%s$ if and only if $m\\ge%s$" % (_R, _f(pm * pm))),
                   "For $m=%s$, $g(%s)=0$, so $g(x)>0$ no longer holds for every $x$; the correct condition is $m>%s$." % (_f(pm * pm), _f(pm), _f(pm * pm))),
                _F(_ml(6, "$g(x)>0$ for every $x\\in%s$ if and only if $m<%s$" % (_R, _f(pm * pm))),
                   "For $m<%s$, $\\Delta'>0$, so $g$ changes sign; the correct condition is $m>%s$." % (_f(pm * pm), _f(pm * pm))),
                _F(_ml(6, "For $m=%s$, $g(x)>0$ for every $x\\in%s$" % (_f(pm * pm), _R)),
                   "For $m=%s$, $g(%s)=0$, which is not $>0$." % (_f(pm * pm), _f(pm))),
                _F(_ml(6, "For $m=%s$, $g(x)\\ge0$ for every $x\\in%s$" % (_f(pm * pm - 1), _R)),
                   "For $m=%s$, $\\Delta'=1>0$, so $g$ also takes negative values (e.g. $g(%s)=-1$)." % (_f(pm * pm - 1), _f(pm))),
                _F(_ml(6, "There are exactly $%d$ integers $m$ in $[%s;%s]$ such that $g(x)\\ge0$ for every $x\\in%s$" % (cnt + 1, _f(-M), _f(M), _R)),
                   "The condition $m\\ge%s$ gives $%d$ integers in the interval." % (_f(pm * pm), cnt)),
            ]
            # THÊM 29/12/2026 (cô Lan: mỗi ý nên có nhiều hơn 3 phát biểu đúng, 3 phát biểu sai)
            dau6, dau7 = ("opposite signs", "the same sign") if r1 * r2 < 0 else ("the same sign", "opposite signs")
            op6 = ">" if leq else "<"
            _nd6y(sa, fa,
                  mot_cach(r"The coefficient $a$ of the trinomial $f(x)$ is $%s$ || The coefficient of $x^2$ in $f(x)$ is $%s$") % (_f(a),),
                  [_ml(2, mot_cach(r"The coefficient $a$ of the trinomial $f(x)$ is $%s$ || The coefficient of $x^2$ in $f(x)$ is $%s$") % (_f(-a),))] if list(map(str, (_f(-a),))) != list(map(str, (_f(a),))) else [],
                  r"$f(x)=%s$ has $a=%s$." % (fx, _f(a),))
            _nd6y(sa, fa,
                  mot_cach(r"The product of the two roots of $f(x)$ is $%s$ || The two roots of $f(x)$ have product $%s$") % (_f(r1 * r2),),
                  [_ml(80, mot_cach(r"The product of the two roots of $f(x)$ is $%s$ || The two roots of $f(x)$ have product $%s$") % (_f(-r1 * r2),))] if list(map(str, (_f(-r1 * r2),))) != list(map(str, (_f(r1 * r2),))) else [],
                  r"By Vieta's theorem, $x_1x_2=\dfrac{c}{a}=%s$." % (_f(r1 * r2),))
            _nd6y(sa, fa,
                  mot_cach(r"The constant term of $f(x)$ is $%s$ || When $x=0$, $f(x)=%s$") % (_f(c),),
                  [_ml(2, mot_cach(r"The constant term of $f(x)$ is $%s$ || When $x=0$, $f(x)=%s$") % (_f(-c),))] if list(map(str, (_f(-c),))) != list(map(str, (_f(c),))) else [],
                  r"$f(0)=c=%s$." % (_f(c),))
            _nd6y(sb, fb,
                  mot_cach(r"$f(x)$ has the opposite sign to the coefficient $a$ when $x\in(%s;%s)$ || When $x\in(%s;%s)$, $f(x)$ and the coefficient $a$ have opposite signs") % (_f(r1), _f(r2),),
                  [_ml(3, mot_cach(r"$f(x)$ has the opposite sign to the coefficient $a$ when $x\in(%s;%s)$ || When $x\in(%s;%s)$, $f(x)$ and the coefficient $a$ have opposite signs") % (_f(r2), _f(r2 + 2),))] if list(map(str, (_f(r2), _f(r2 + 2),))) != list(map(str, (_f(r1), _f(r2),))) else [],
                  r"$f(x)$ has the opposite sign to $a$ only between the two roots, on $(%s;%s)$." % (_f(r1), _f(r2),))
            _nd6y(sb, fb,
                  mot_cach(r"The two roots of $f(x)$ have %s || The equation $f(x)=0$ has two solutions with %s") % (dau6,),
                  [mot_cach(r"The two roots of $f(x)$ have %s || The equation $f(x)=0$ has two solutions with %s") % (dau7,)] if list(map(str, (dau7,))) != list(map(str, (dau6,))) else [],
                  r"The two roots are $%s$ and $%s$; their product is $%s$." % (_f(r1), _f(r2), _f(r1 * r2),))
            _nd6y(sb, fb,
                  mot_cach(r"The value of $f(x)$ at $x=%s$ is $0$ || When $x=%s$, $f(x)=0$") % (_f(r2),),
                  [_ml(6, mot_cach(r"The value of $f(x)$ at $x=%s$ is $0$ || When $x=%s$, $f(x)=0$") % (_f(r2 + 1),))] if list(map(str, (_f(r2 + 1),))) != list(map(str, (_f(r2),))) else [],
                  r"$f(x)$ is $0$ only at $x=%s$ and $x=%s$." % (_f(r1), _f(r2),))
            _nd6y(sc, fc,
                  mot_cach(r"The greatest integer solution of the inequality $f(x)%s0$ is $%s$ || Among the integer solutions of the inequality $f(x)%s0$, the greatest is $%s$") % (sym, _f(r2),),
                  [_ml(2, mot_cach(r"The greatest integer solution of the inequality $f(x)%s0$ is $%s$ || Among the integer solutions of the inequality $f(x)%s0$, the greatest is $%s$") % (sym, _f(r2 - 1),))] if list(map(str, (sym, _f(r2 - 1),))) != list(map(str, (sym, _f(r2),))) else [],
                  r"The solution set is $[%s;%s]$." % (_f(r1), _f(r2),))
            _nd6y(sc, fc,
                  mot_cach(r"The inequality $f(x)%s0$ holds when $x<%s$ or $x>%s$ || The solutions of the inequality $f(x)%s0$ are $x<%s$ or $x>%s$") % (op6, _f(r1), _f(r2),),
                  [_ml(1, mot_cach(r"The inequality $f(x)%s0$ holds when $%s<x<%s$ || The solutions of the inequality $f(x)%s0$ are $%s<x<%s$") % (op6, _f(r1), _f(r2),))],
                  r"$f(x)$ has the same sign as $a=%s$ outside the interval $[%s;%s]$ and the opposite sign to $a$ between the two roots." % (_f(a), _f(r1), _f(r2),))
            _nd6y(sd, fd,
                  mot_cach(r"The equation $g(x)=0$ has two distinct solutions if and only if $m<%s$ || The condition for $g(x)$ to have two distinct roots is $m<%s$") % (_f(pm * pm),),
                  [_ml(6, mot_cach(r"The equation $g(x)=0$ has two distinct solutions if and only if $m>%s$ || The condition for $g(x)$ to have two distinct roots is $m>%s$") % (_f(pm * pm),))],
                  r"$\Delta'=%s-m>0\Leftrightarrow m<%s$." % (_f(pm * pm), _f(pm * pm),))
            _nd6y(sd, fd,
                  mot_cach(r"The least value of $g(x)$ is $m-%s$ || As $x$ varies, $g(x)$ has least value $m-%s$") % (_f(pm * pm),),
                  [_ml(80, mot_cach(r"The least value of $g(x)$ is $m+%s$ || As $x$ varies, $g(x)$ has least value $m+%s$") % (_f(pm * pm),))],
                  r"$g(x)=(x-%s)^2+m-%s\ge m-%s$, with equality when $x=%s$." % (_f(pm), _f(pm * pm), _f(pm * pm), _f(pm),))
            ds = [_Y(sa, fa), _Y(sb, fb), _Y(sc, fc), _Y(sd, fd)]
            return debai, ds
        debai, ds = _lap(xay)
        cauTF += TF_baitoan_du(_ket_tf(debai), ds, 0, 0, socot)
    return cauTF


# ---------- TF_F: phương trình chứa căn thức quy về bậc hai ----------
def L10_C6_TF_F_01(socau, socot=1):
    r"""Đúng/Sai - phương trình căn(ax+b)=x-s: nghiệm, nghiệm ngoại lai, tập nghiệm, số nghiệm, biện luận theo tham số."""
    cauTF = ''
    for _ in range(socau):
        def xay():
            s = random.choice([-3, -2, -1, 1, 2, 3])
            u = random.randint(2, 5)
            w = random.randint(1, u - 1)           # u>w => a>0
            rg, rb = s + u, s - w                  # nghiệm thật, nghiệm ngoại lai
            a = rg + rb - 2 * s
            b = s * s - rg * rb
            assert a > 0
            # kiểm: bình phương hai vế cho đúng hai nghiệm rg, rb
            for x0 in (rg, rb):
                assert a * x0 + b == (x0 - s) ** 2
            rad = _lin(a, b)
            P1 = r"\sqrt{%s}=%s" % (rad, _lin(1, -s))
            debai = "Given the equations $%s$ (1) and $\\sqrt{%s}=x-m$ (2), where $m$ is a parameter." % (P1, rad)
            hq = _quad(1, -(2 * s + a), s * s - b)
            hq_sai = _quad(1, -(a - 2 * s), s * s - b)
            assert hq != hq_sai
            # a) NB
            sa = [
                _T("$x=%s$ is a solution of equation (1)" % _f(rg),
                   "Substitute $x=%s$: the left side is $\\sqrt{%s}=%s$ and the right side is $%s-%s=%s$ (equal)." % (_f(rg), _f(a * rg + b), _f(u), _f(rg), _f(s) if s >= 0 else "(%s)" % _f(s), _f(u))),
                _T("$x=%s$ is not a solution of equation (1)" % _f(rb),
                   "Substitute $x=%s$: the left side is $\\sqrt{%s}=%s\\ge0$ but the right side is $%s-%s=%s<0$, so it does not satisfy the equation (an extraneous root)." % (_f(rb), _f(a * rb + b), _f(w), _f(rb), _f(s) if s >= 0 else "(%s)" % _f(s), _f(-w))),
                _T("Any solution of equation (1) must satisfy $x\\ge%s$" % _f(s),
                   "The left side is a square root, so it is $\\ge0$; hence the right side $x-%s\\ge0$, that is, $x\\ge%s$." % (_f(s) if s >= 0 else "(%s)" % _f(s), _f(s))),
            ]
            fa = [
                _F(_ml(1, "$x=%s$ is a solution of equation (1)" % _f(rb)),
                   "For $x=%s$ the right side is $%s<0$ while the left side is $\\ge0$, so it does not satisfy the equation." % (_f(rb), _f(-w))),
                _F(_ml(2, "$x=%s$ is not a solution of equation (1)" % _f(rg)),
                   "Substituting $x=%s$, both sides equal $%s$, so $x=%s$ is a solution." % (_f(rg), _f(u), _f(rg))),
                _F(_ml(4, "Any solution of equation (1) must satisfy $x\\le%s$" % _f(s)),
                   "The right side must satisfy $x-%s\\ge0$, that is, $x\\ge%s$." % (_f(s) if s >= 0 else "(%s)" % _f(s), _f(s))),
                _F(_ml(1, "Equation (1) has two solutions, $x=%s$ and $x=%s$" % (_f(rg), _f(rb))),
                   "$x=%s$ is an extraneous root; (1) has only the solution $x=%s$." % (_f(rb), _f(rg))),
            ]
            # b) TH
            sb = [
                _T("Squaring both sides of (1) gives the equation $%s=0$" % hq,
                   r"$%s=(x-%s)^2\Leftrightarrow %s=0$." % (rad, _f(s), hq)),
                _T("The equation $%s=0$ obtained by squaring has two roots, $x=%s$ and $x=%s$" % (hq, _f(rb), _f(rg)),
                   "Solving the quadratic equation gives $x=%s$ or $x=%s$." % (_f(rb), _f(rg))),
                _T("The solution set of equation (1) is $S=\\{%s\\}$" % _f(rg),
                   "Of the two roots of the squared equation, only $x=%s$ satisfies $x\\ge%s$; $x=%s$ is rejected." % (_f(rg), _f(s), _f(rb))),
            ]
            fb = [
                _F(_ml(82, "Squaring both sides of (1) gives the equation $%s=0$" % hq_sai),
                   "Expanding $(x-%s)^2$ correctly gives $%s=0$." % (_f(s), hq)),
                _F(_ml(1, "The solution set of equation (1) is $S=\\{%s;%s\\}$" % (_f(rb), _f(rg))),
                   "$x=%s$ does not satisfy $x\\ge%s$, so it is rejected; $S=\\{%s\\}$." % (_f(rb), _f(s), _f(rg))),
                _F(_ml(1, "The solution set of equation (1) is $S=\\{%s\\}$" % _f(rb)),
                   "It is $x=%s$ that satisfies (1), while $x=%s$ is an extraneous root." % (_f(rg), _f(rb))),
                _F(_ml(2, "Equation (1) has no solution"),
                   "The equation has the solution $x=%s$." % _f(rg)),
            ]
            # c) VD
            s_ = _f(s) if s >= 0 else "(%s)" % _f(s)
            sc = [
                _T("Equation (1) has exactly one solution",
                   "The squared equation has two roots, but only $x=%s$ satisfies $x\\ge%s$." % (_f(rg), _f(s))),
                _T("The sum of the solutions of equation (1) is $%s$" % _f(rg),
                   "(1) has only the solution $x=%s$, so the sum is $%s$." % (_f(rg), _f(rg))),
                _T("The equation $\\sqrt{%s}=|%s|$ has two solutions, $x=%s$ and $x=%s$" % (rad, _lin(1, -s), _f(rb), _f(rg)),
                   "Since $|%s|\\ge0$, it is enough to square: $%s=(x-%s)^2$; the two roots $%s$ and $%s$ both satisfy the equation." % (_lin(1, -s), rad, s_, _f(rb), _f(rg))),
            ]
            fc = [
                _F(_ml(1, "Equation (1) has exactly two solutions"),
                   "The root $x=%s$ is rejected because the right side is negative; (1) has only one solution." % _f(rb)),
                # 29/12/2026: khi rb = 0 thì rg + rb = rg nên phát biểu này lại ĐÚNG - chỉ dùng khi rb khác 0
                *([_F(_ml(1, "The sum of the solutions of equation (1) is $%s$" % _f(rg + rb)),
                   "$%s$ is the sum of the two roots of the squared equation; (1) has only the solution $x=%s$, so the sum is $%s$." % (_f(rg + rb), _f(rg), _f(rg)))] if rb else []),
                _F(_ml(4, r"The equation $\sqrt{%s}=%s$ has the solution $x=%s$" % (rad, _lin(-1, s), _f(rg))),
                   "For $x=%s$ the right side is $%s<0$, so it does not satisfy the equation; this equation has only the solution $x=%s$." % (_f(rg), _f(-u), _f(rb))),
                _F(_ml(2, "Equation (1) has no solution"),
                   "$x=%s$ is a solution of (1)." % _f(rg)),
            ]
            # d) VDC: tham số m, (2) có nghiệm
            # (2): căn(ax+b)=x-m ; hệ quả x^2-(2m+a)x+m^2-b=0, Delta2=4am+a^2+4b
            m0 = Fr(-(a * a + 4 * b), 4 * a)
            M = random.randint(7, 10)

            def co_nghiem(m):
                D2 = 4 * a * m + a * a + 4 * b
                if D2 < 0:
                    return False
                sq = math.sqrt(D2)
                for x0 in (((2 * m + a) + sq) / 2, ((2 * m + a) - sq) / 2):
                    if x0 - m >= -1e-9 and a * x0 + b >= -1e-9:
                        return True
                return False
            cnt = sum(1 for m in range(-M, M + 1) if co_nghiem(m))
            ceil_m0 = -((-m0.numerator) // m0.denominator)
            assert cnt == max(0, min(M, M) - max(-M, ceil_m0) + 1)
            assert 1 <= cnt <= 2 * M
            m_in = ceil_m0 + random.randint(0, 2)
            assert co_nghiem(m_in) and not co_nghiem(ceil_m0 - 1)
            assert co_nghiem(s)
            sd = [
                _T("Equation (2) has a solution if and only if $m\\ge%s$" % _fr(m0),
                   "The squared equation $x^2-(2m+%s)x+m^2-%s=0$ has $\\Delta=4\\cdot%s\\cdot m+%s=%s\\ge0\\Leftrightarrow m\\ge%s$; then the larger root $x=\\dfrac{2m+%s+\\sqrt\\Delta}{2}>m$, so it satisfies $x\\ge m$." % (_f(a), _f(b) if b >= 0 else "(%s)" % _f(b), _f(a), _f(a * a + 4 * b) if a * a + 4 * b >= 0 else "(%s)" % _f(a * a + 4 * b), _lin(4 * a, a * a + 4 * b).replace("x", "m"), _fr(m0), _f(a))),
                _T("There are exactly $%d$ integers $m$ in $[%s;%s]$ for which equation (2) has a solution" % (cnt, _f(-M), _f(M)),
                   "The conditions $m\\ge%s$, $m\\in\\mathbb{Z}$, $-%s\\le m\\le %s$ give $%d$ values." % (_fr(m0), _f(M), _f(M), cnt)),
                _T("For $m=%s$, equation (2) has a solution" % _f(m_in),
                   "Since $m=%s\\ge%s$, (2) has a solution." % (_f(m_in), _fr(m0))),
                _T("Equation (1) is the special case of equation (2) with $m=%s$" % _f(s),
                   "Substituting $m=%s$ into (2) gives $\\sqrt{%s}=%s$, which is (1)." % (_f(s), rad, _lin(1, -s))),
            ]
            fd = [
                _F(_ml(6, "Equation (2) has a solution if and only if $m\\le%s$" % _fr(m0)),
                   "The correct condition is $m\\ge%s$." % _fr(m0)),
                _F(_ml(6, "There are exactly $%d$ integers $m$ in $[%s;%s]$ for which equation (2) has a solution" % (cnt + 1, _f(-M), _f(M))),
                   "The condition $m\\ge%s$ gives $%d$ integers in the interval." % (_fr(m0), cnt)),
                _F(_ml(6, "For $m=%s$, equation (2) has a solution" % _f(ceil_m0 - 1)),
                   "Since $m=%s<%s$, $\\Delta<0$ and (2) has no solution." % (_f(ceil_m0 - 1), _fr(m0))),
                _F(_ml(6, "Equation (2) has a solution for every value of $m$"),
                   "For $m<%s$, equation (2) has no solution." % _fr(m0)),
            ]
            # THÊM 29/12/2026 (cô Lan: mỗi ý nên có nhiều hơn 3 phát biểu đúng, 3 phát biểu sai)
            _nd6y(sa, fa,
                  r"When $x=%s$, the expression under the square root in equation (1) equals $%s$" % (_f(rg), _f(u * u),),
                  [r"When $x=%s$, the expression under the square root in equation (1) equals $%s$" % (_f(rg), _f(u),)] if list(map(str, (_f(rg), _f(u),))) != list(map(str, (_f(rg), _f(u * u),))) else [],
                  r"Substituting $x=%s$ into $%s$ gives $%s$." % (_f(rg), rad, _f(u * u),))
            _nd6y(sa, fa,
                  mot_cach(r"When $x=%s$, the right-hand side of equation (1) equals $%s$ || At $x=%s$, the right-hand side of equation (1) takes the value $%s$") % (_f(rb), _f(-w),),
                  [_ml(80, mot_cach(r"When $x=%s$, the right-hand side of equation (1) equals $%s$ || At $x=%s$, the right-hand side of equation (1) takes the value $%s$") % (_f(rb), _f(w),))] if list(map(str, (_f(rb), _f(w),))) != list(map(str, (_f(rb), _f(-w),))) else [],
                  r"The right-hand side is $%s$; substituting $x=%s$ gives $%s$." % (_lin(1, -s), _f(rb), _f(-w),))
            _nd6y(sa, fa,
                  mot_cach(r"When solving equation (1) by squaring both sides, the solutions found must be checked || Squaring both sides of equation (1) may introduce extraneous solutions"),
                  [_ml(1, mot_cach(r"When solving equation (1) by squaring both sides, the solutions found need not be checked || Squaring both sides of equation (1) never introduces extraneous solutions"))],
                  r"Squaring both sides only gives a consequence equation; here $x=%s$ is an extraneous solution." % (_f(rb),))
            _nd6y(sb, fb,
                  mot_cach(r"$x=%s$ is a solution of the consequence equation $%s=0$ but does not satisfy (1) || The number $%s$ is a solution of the consequence equation $%s=0$ but is rejected when checked in (1)") % (_f(rb), hq,),
                  [_ml(2, mot_cach(r"$x=%s$ is a solution of the consequence equation $%s=0$ but does not satisfy (1) || The number $%s$ is a solution of the consequence equation $%s=0$ but is rejected when checked in (1)") % (_f(rg), hq,))] if list(map(str, (_f(rg), hq,))) != list(map(str, (_f(rb), hq,))) else [],
                  r"The consequence equation has two solutions $%s$ and $%s$; only $x=%s$ satisfies (1)." % (_f(rb), _f(rg), _f(rg),))
            _nd6y(sb, fb,
                  mot_cach(r"The product of the two solutions of the consequence equation $%s=0$ is $%s$ || The consequence equation $%s=0$ has two solutions whose product is $%s$") % (hq, _f(rg * rb),),
                  [_ml(80, mot_cach(r"The product of the two solutions of the consequence equation $%s=0$ is $%s$ || The consequence equation $%s=0$ has two solutions whose product is $%s$") % (hq, _f(-rg * rb),))] if list(map(str, (hq, _f(-rg * rb),))) != list(map(str, (hq, _f(rg * rb),))) else [],
                  r"The two solutions are $%s$ and $%s$." % (_f(rb), _f(rg),))
            _nd6y(sc, fc,
                  mot_cach(r"The solution of equation (1) belongs to the interval $(%s;%s)$ || The interval $(%s;%s)$ contains the solution of equation (1)") % (_f(s), _f(rg + 1),),
                  [_ml(4, mot_cach(r"The solution of equation (1) belongs to the interval $(%s;%s)$ || The interval $(%s;%s)$ contains the solution of equation (1)") % (_f(rb - 1), _f(s),))] if list(map(str, (_f(rb - 1), _f(s),))) != list(map(str, (_f(s), _f(rg + 1),))) else [],
                  r"Equation (1) has the only solution $x=%s$." % (_f(rg),))
            _nd6y(sc, fc,
                  mot_cach(r"Equation (1) has fewer solutions than the consequence equation $%s=0$ || The number of solutions of (1) is less than that of the consequence equation $%s=0$") % (hq,),
                  [_ml(1, mot_cach(r"Equation (1) has as many solutions as the consequence equation $%s=0$ || Equation (1) and the consequence equation $%s=0$ have the same number of solutions") % (hq,))],
                  r"The consequence equation has two solutions, of which $x=%s$ is rejected." % (_f(rb),))
            _nd6y(sc, fc,
                  r"The equation $\sqrt{%s}=%s$ has the solution $x=%s$" % (rad, _lin(-1, s), _f(rb),),
                  [],
                  r"At $x=%s$ both sides equal $%s$." % (_f(rb), _f(w),))
            _nd6y(sd, fd,
                  mot_cach(r"When $m=%s$, equation (2) has no solution || Equation (2) has no solutions when $m=%s$") % (_f(ceil_m0 - 1),),
                  [_ml(6, mot_cach(r"When $m=%s$, equation (2) has no solution || Equation (2) has no solutions when $m=%s$") % (_f(m_in),))] if list(map(str, (_f(m_in),))) != list(map(str, (_f(ceil_m0 - 1),))) else [],
                  r"Equation (2) has a solution if and only if $m\ge%s$." % (_fr(m0),))
            _nd6y(sd, fd,
                  mot_cach(r"The least integer $m$ for which equation (2) has a solution is $%s$ || The least integer value of $m$ for which equation (2) has a solution is $%s$") % (_f(ceil_m0),),
                  [_ml(6, mot_cach(r"The least integer $m$ for which equation (2) has a solution is $%s$ || The least integer value of $m$ for which equation (2) has a solution is $%s$") % (_f(ceil_m0 + 1),))] if list(map(str, (_f(ceil_m0 + 1),))) != list(map(str, (_f(ceil_m0),))) else [],
                  r"Equation (2) has a solution if and only if $m\ge%s$." % (_fr(m0),))
            ds = [_Y(sa, fa), _Y(sb, fb), _Y(sc, fc), _Y(sd, fd)]
            return debai, ds
        debai, ds = _lap(xay)
        cauTF += TF_baitoan_du(_ket_tf(debai), ds, 0, 0, socot)
    return cauTF


def _lam_sach_tf(ham):
    """TF_C..TF_F: "(x--2)" -> "(x+2)", "(x-0)" -> "x", "m^2-0" -> "m^2" (CLAUDE THEM 29/12/2026)."""
    @functools.wraps(ham)
    def boc(*a, **k):
        s = re.sub(r"\(x--(?=\d)", "(x+", ham(*a, **k))
        s = re.sub(r"\(x-0\)", "x", s)
        return re.sub(r"m\^2-0(?![\d{.,])", "m^2", s)
    return boc


for _ten in ("L10_C6_TF_C_01", "L10_C6_TF_D_01", "L10_C6_TF_E_01", "L10_C6_TF_F_01"):
    globals()[_ten] = _lam_sach_tf(globals()[_ten])


# ======================================================================
# CÁCH HỎI (cô Lan 29/12/2026): cùng số liệu, cùng đáp án, khác lời văn. Xem cach_hoi.py.
# Mỗi dòng: [câu gốc, các cách nói tương đương]. Muốn thêm cách hỏi: thêm một chuỗi vào dòng tương ứng.
# ======================================================================
CACH_HOI = [
    # ----- 01/01/2027: câu hỏi trước đó mới có 1, 2 cách viết -----
    [r"The function @1 is decreasing on which of the following intervals?",
     r"Which of the following is an interval on which the function @1 is decreasing?",
     r"On which of the following intervals is the function @1 decreasing?"],
    [r"The function @1 is increasing on which of the following intervals?",
     r"Which of the following is an interval on which the function @1 is increasing?",
     r"On which of the following intervals is the function @1 increasing?"],
    [r"Find the greatest integer in the domain of the function @1.",
     r"What is the greatest integer in the domain of the function @1?",
     r"Determine the greatest integer that belongs to the domain of the function @1."],
    [r"Find the least integer in the domain of the function @1.",
     r"What is the least integer in the domain of the function @1?",
     r"Determine the least integer that belongs to the domain of the function @1."],
    [r"What is the greatest number of consecutive days that this person can rent?",
     r"For at most how many consecutive days can this person rent?",
     r"Find the greatest number of consecutive days that this person can rent.",
     r"With this amount, at most how many consecutive days can this person rent?"],
    [r"How many kilometers from the school do the two meet?",
     r"At the moment they meet, how many kilometers are the two from the school?",
     r"What is the distance in kilometers from the school to the point where the two meet?",
     r"Find the distance from the school to the point where the two meet (in kilometers)."],
    [r"lies entirely below the horizontal axis. Let",
     r"always lies below the horizontal axis. Let",
     r"does not meet the horizontal axis and lies below it. Let"],
    [r"lies entirely above the horizontal axis. Let",
     r"always lies above the horizontal axis. Let",
     r"does not meet the horizontal axis and lies above it. Let"],
    [r"For the monthly revenue to be greatest, the price of each item should be",
     r"The monthly revenue is greatest when the price of each item is",
     r"To get the greatest monthly revenue, the price of each item must be"],
    [r"Find the price of each item so that the monthly revenue is greatest (in thousand VND).",
     r"For the monthly revenue to be greatest, what should the price of each item be (in thousand VND)?",
     r"At what price should each item be sold so that the monthly revenue is greatest (in thousand VND)?"],
    [r"How many meters horizontally from the throwing position is the landing point?",
     r"What is the horizontal distance in meters from the throwing position to the landing point?",
     r"How many meters horizontally from the throwing position does the ball hit the ground?",
     r"Find the horizontal distance from the throwing position to the landing point (in meters)."],
    [r"According to this model, what is @2 in the year @1?",
     r"By this model, what is the value of @2 in the year @1?",
     r"Use this model to predict the value of @2 in the year @1.",
     r"Based on this function, calculate @2 in the year @1."],
    [r"The amount to pay for the room rental for @1 days is",
     r"For the room rental for @1 days, the amount to pay is",
     r"Renting the room for @1 days costs"],
    [r"Find the amount to pay for the room rental for @1 days (in thousand VND).",
     r"How many thousand VND must be paid for the room rental for @1 days?",
     r"What is the amount to pay for the room rental for @1 days (in thousand VND)?"],
    [r"The amount to pay for the car rental for @1 days is",
     r"For the car rental for @1 days, the amount to pay is",
     r"Renting the car for @1 days costs"],
    [r"Find the amount to pay for the car rental for @1 days (in thousand VND).",
     r"How many thousand VND must be paid for the car rental for @1 days?",
     r"What is the amount to pay for the car rental for @1 days (in thousand VND)?"],
    [r"The amount to pay for the booth rental for @1 days is",
     r"For the booth rental for @1 days, the amount to pay is",
     r"Renting the booth for @1 days costs"],
    [r"Find the amount to pay for the booth rental for @1 days (in thousand VND).",
     r"How many thousand VND must be paid for the booth rental for @1 days?",
     r"What is the amount to pay for the booth rental for @1 days (in thousand VND)?"],
    [r"A carrier has two plans. Plan A: @1 thousand VND per month, @2 free minutes, and each minute over @3 minutes costs an additional @4 VND. Plan B: no monthly fee, each minute used costs @5 VND.",
     r"Customers of a carrier may choose one of two plans. Plan A: pay @1 thousand VND per month, get @2 free minutes, and after @3 minutes each minute costs an additional @4 VND. Plan B: no monthly fee, pay for every minute used at @5 VND/minute.",
     r"A carrier offers two ways of charging. Plan A: a monthly fee of @1 thousand VND, @2 free minutes, and each minute beyond those @3 minutes costs an additional @4 VND. Plan B: no monthly fee is charged, each minute used costs @5 VND."],
    [r"A carrier charges for calls at three rates: the first @1 minutes cost @2 VND/minute; from minute @3 to minute @4 the price is @5 VND/minute; from minute @6 onward the price is @7 VND/minute.",
     r"The monthly call charges of a carrier are divided into three levels: the first @1 minutes cost @2 VND/minute; the minutes from minute @3 to minute @4 cost @5 VND/minute; starting from minute @6 the price is @7 VND/minute.",
     r"Customers of a carrier pay @2 VND/minute for the first @1 minutes of the month, @5 VND/minute from minute @3 to minute @4 and @7 VND/minute from minute @6 onward."],
    [r"A taxi company charges as follows: the first @1 km costs @2 thousand VND; from km @3 to the end of km @4 the price is @5 thousand VND/km; from km @6 onward the price is @7 thousand VND/km.",
     r"The price list of a taxi company: the first @1 km costs @2 thousand VND; each km from km @3 to the end of km @4 costs @5 thousand VND/km; starting from km @6 the price is @7 thousand VND/km.",
     r"When taking a taxi of a certain company, a passenger pays @2 thousand VND for the first @1 km, @5 thousand VND/km from km @3 to the end of km @4 and @7 thousand VND/km from km @6 onward."],
    [r"A phone plan costs @1 thousand VND per month and includes @2 free minutes. Each minute over @3 minutes costs an additional @4 VND.",
     r"A carrier sells a plan at @1 thousand VND per month with @2 free minutes. After minute @3, each minute costs an additional @4 VND.",
     r"With a plan at @1 thousand VND per month, a customer gets @2 free minutes. Beyond @3 minutes, each extra minute costs @4 VND."],
    [r"A phone plan costs @1 thousand VND per month and includes @2 free minutes; each minute over @3 minutes costs an additional @4 VND.",
     r"A carrier sells a plan at @1 thousand VND per month with @2 free minutes; after minute @3, each minute costs an additional @4 VND.",
     r"With a plan at @1 thousand VND per month, a customer gets @2 free minutes. Beyond @3 minutes, each extra minute costs @4 VND."],
    [r"Given the function @1. Make a table of values of the function for @2 equal to @3 in turn. What is the sum of the values of @4 in the table?",
     r"Make a table of values of the function @1 with @2 equal to @3 in turn. Find the sum of the values of @4 in the table.",
     r"When @2 equals @3 in turn, the function @1 takes the corresponding values @4. Find the sum of these values @4."],
    [r"Let @1 be the number of price cuts of @2 thousand VND each. Write a formula for the revenue @3 (thousand VND) of each show in terms of @4.",
     r"Suppose there are @1 price cuts, each of @2 thousand VND. Set up a formula for the revenue @3 (thousand VND) of each show in terms of @4.",
     r"With each price cut being @2 thousand VND, let @1 be the number of cuts. Express the revenue @3 (thousand VND) of each show in terms of @4."],
    [r"A phone plan costs @1 thousand VND per month and includes @2 free minutes; each minute over @3 minutes costs an additional @4 VND.",
     r"A carrier sells a plan at @1 thousand VND per month with @2 free minutes; after minute @3, each minute costs an additional @4 VND.",
     r"With a plan at @1 thousand VND per month, a customer gets @2 free minutes. Beyond @3 minutes, each extra minute costs @4 VND."],
    [r"A ball is kicked into the air. Suppose the height @1 (in meters) of the ball above the ground after @2 seconds is given by the formula @3.",
     r"Hung kicks a ball into the air. After @2 seconds, the ball is at a height of @1 (meters) above the ground, where @3.",
     r"@2 seconds after being kicked up, a ball has height @1 (meters) above the ground, given by the formula @3."],
    [r"Let @1 (m) be the length of each side perpendicular to the wall. Write a formula for the area @2 (m@3) of the garden in terms of @4.",
     r"Each side perpendicular to the wall is @1 (m) long. Set up a formula for the area @2 (m@3) of the garden in terms of @4.",
     r"Denote by @1 (m) the length of each side perpendicular to the wall. Express the area @2 (m@3) of the garden in terms of @4."],
    [r"At the point on the ground between the two feet and @1 m from one foot, the height from the ground to the gate is @2 m.",
     r"From a point on the ground between the two feet and @1 m from one foot, the height up to the gate is measured to be @2 m.",
     r"It is known that at the point on the ground between the two feet, @1 m from one foot, the gate is @2 m high."],
    [r"For the daily profit to be at least @1 thousand VND, what is the highest possible selling price of each cake, in thousand VND?",
     r"To earn a profit of no less than @1 thousand VND per day, what is the highest price, in thousand VND, at which each cake may be sold?",
     r"Find the highest selling price (in thousand VND) of each cake for which the daily profit is @1 thousand VND or more."],
    [r"Make the variation table of the function @1. The function is increasing on the interval @2 and decreasing on the interval @3. Find @4.",
     r"The function @1 is increasing on the interval @2 and decreasing on the interval @3. Make the variation table of the function, then find @4.",
     r"Use the variation table of the function @1 to find the number @4 such that the function is decreasing on the interval @3 and increasing on the interval @2."],
    [r"Make the variation table of the function @1. The function is decreasing on the interval @2 and increasing on the interval @3. Find @4.",
     r"The function @1 is decreasing on the interval @2 and increasing on the interval @3. Make the variation table of the function, then find @4.",
     r"Use the variation table of the function @1 to find the number @4 such that the function is increasing on the interval @3 and decreasing on the interval @2."],
    [r"Given tables of corresponding values of two quantities @1 and @2. Which table shows @3 as a \textbf{function} of @4?",
     r"Each table below lists corresponding values of two quantities @1 and @2. In which table is @3 a \textbf{function} of @4?",
     r"Two quantities @1 and @2 take the corresponding values in the tables below. Which table defines @3 as a \textbf{function} of @4?",
     r"Below are tables of corresponding values of @1 and @2. According to which table is @3 a \textbf{function} of @4?"],
    [r"Let @1 be the vertex and @2, @3 the two intersections of the graph with the x-axis; then triangle @4 has area @5",
     r"The graph has vertex @1 and meets the x-axis at @2, @3; then the area of triangle @4 is @5",
     r"Triangle @4 has area @5, where @1 is the vertex and @2, @3 are the two intersections of the graph with the x-axis"],
    [r"Let @1 be the number of minutes used in the month. For @2, write the formula for the amount @3 (VND) to pay under plan A.",
     r"A customer on plan A uses @1 minutes in the month. For @2, express the amount @3 (VND) to pay in terms of @1.",
     r"Denote by @1 the number of minutes used in the month. Set up the formula for the amount @3 (VND) to pay under plan A when @2."],
    [r"The tops of the towers are @1 m above the bridge deck; the lowest point of the cable is midway between the towers and @2 m above the deck.",
     r"The top of each tower is @1 m higher than the deck, while the lowest point of the cable is midway between the towers and @2 m higher than the deck.",
     r"The lowest point of the cable is midway between the towers, @2 m above the deck; the tops of both towers are @1 m above the deck."],
    [r"A ball is thrown straight up. Suppose the height of the ball (in meters) after @1 seconds is @2.",
     r"From the ground, Hung throws a ball straight up; after @1 seconds, the height of the ball (in meters) is @2.",
     r"The height (in meters) of a ball @1 seconds after being thrown straight up is @2."],
    [r"The main cable of a suspension bridge has the shape of a parabola, and its two ends are attached to the tops of two towers @1 m apart.",
     r"The main cable of a hanging bridge is parabolic and is fastened to the tops of two towers @1 m apart.",
     r"The two towers of a suspension bridge are @1 m apart. The main cable joining the tops of the towers has the shape of a parabola."],
    [r"At the point on the deck @1 m from the midpoint of the bridge, how many meters above the deck is the cable?",
     r"How many meters is the cable from the deck at the point on the deck @1 m from the midpoint of the bridge?",
     r"Find the height (in meters) of the cable above the deck at the position @1 m from the midpoint of the bridge."],
    [r"A school gate is shaped like a parabola; its base is @1 m wide and its top is @2 m above the ground.",
     r"The gate of a school is shaped like a parabola with a base @1 m wide; the highest point of the gate is @2 m above the ground.",
     r"A school builds a parabolic gate. The two feet of the gate are @1 m apart and the top of the gate is @2 m above the ground."],
    [r"There are exactly @1 integers @2 in @3 for which the line @4 meets @5 at two distinct points",
     r"In @3 there are exactly @1 integers @2 such that the line @4 meets @5 at two distinct points",
     r"The number of integers @2 in @3 for which the line @4 has two distinct common points with @5 is @1"],
    [r"Let @1 be the number of minutes used in the month and @2 the bill (in VND). Write the formula of the function @3.",
     r"Suppose @2 (VND) is the bill when @1 minutes are used in the month. Set up the formula of the function @3.",
     r"Denote by @1 the number of minutes used in the month and by @2 the bill in VND. Write the formula expressing the function @3."],
    [r"A gate is shaped like a parabola; its base is @1 m wide and its top is @2 m above the ground.",
     r"The entrance gate of a park is shaped like a parabola with a base @1 m wide; the highest point of the gate is @2 m above the ground.",
     r"A parabolic welcome gate is built. The two feet of the gate are @1 m apart and the top of the gate is @2 m above the ground."],
    [r"A ball is thrown straight up. Suppose the height of the ball (in meters) after @1 seconds is @2.",
     r"From the ground, Hung throws a ball straight up; after @1 seconds, the height of the ball (in meters) is @2.",
     r"The height (in meters) of a ball @1 seconds after being thrown straight up is @2."],
    [r"Given the quadratic trinomial @1, where @2 is a parameter. How many integers @3 are there such that @4 for every @5?",
     r"Given the quadratic trinomial @1 (@2 is a parameter). Count the integer values of @3 such that @4 for every @5.",
     r"How many integer values of the parameter @2 are there such that the quadratic trinomial @1 satisfies @4 for every @5?"],
    [r"Let @1 be the number of minutes used in the month. For @2, write the formula for the bill @3 (VND).",
     r"A customer uses @1 minutes in the month. For @2, express the bill @3 (VND) in terms of @1.",
     r"Denote by @1 the number of minutes used in the month. Set up the formula for the bill @3 (VND) when @2."],
    [r"When a drama club sells tickets at @1 thousand VND, @2 people buy tickets for each show.",
     r"When the ticket price is @1 thousand VND, each show of a drama club has @2 ticket buyers.",
     r"A drama club is selling tickets at @1 thousand VND and has @2 ticket buyers for each show."],
    [r"For which selling prices @1 is the daily profit at least @2 thousand VND?",
     r"Find the values of the selling price @1 for which the daily profit is no less than @2 thousand VND.",
     r"To earn a daily profit of @2 thousand VND or more, what condition must the selling price @1 satisfy?"],
    [r"For what value of @3 is the expression @1 (in @2) \textbf{not} a quadratic trinomial?",
     r"Which value of @3 makes the expression @1 (in @2) \textbf{not} a quadratic trinomial?",
     r"Find @3 such that the expression @1 (in @2) is \textbf{not} a quadratic trinomial.",
     r"Given the expression @1 (in @2). What number must @3 be for this expression \textbf{not} to be a quadratic trinomial?"],
    [r"In a month, how many minutes must be used for the amounts to pay under the two plans to be equal?",
     r"For what number of minutes used in a month do the two plans cost the same amount?",
     r"How many minutes must be used in a month so that either plan costs the same amount?"],
    [r"Let @1 (m) be the length of one side of the garden. All possible values of @2 are",
     r"Denote by @1 (m) the length of one side of the garden. Then @2 can take all values satisfying",
     r"One side of the garden is @1 (m) long. Find all possible values of @2."],
    [r"For the daily profit to be at least @1 thousand VND, the selling price @2 must satisfy",
     r"To earn a profit of no less than @1 thousand VND per day, the selling price @2 must satisfy",
     r"The daily profit is @1 thousand VND or more if and only if the selling price @2 satisfies"],
    [r"What ticket price makes the revenue of each show as large as possible? Find that revenue.",
     r"Find the ticket price that makes the revenue of each show largest, and find that largest revenue.",
     r"What is the largest revenue of each show, and what is the ticket price then?"],
    [r"Choose the coordinate system @1 with origin @2 at the left foot of the gate and the @3 axis along the ground.",
     r"Place the coordinate system @1 so that the origin @2 is at the left foot of the gate and the @3 axis lies along the ground.",
     r"Consider the coordinate system @1 with the @3 axis along the ground and the origin @2 at the left foot of the gate."],
    [r"A rectangular garden has perimeter @1 m and area at least @2 m@3.",
     r"People want to make a rectangular garden with perimeter @1 m so that its area is no less than @2 m@3.",
     r"A garden in the shape of a rectangle has a perimeter of @1 m, and its area is @2 m@3 or more."],
    [r"There are exactly @1 integers @2 in @3 for which equation (@4) has a solution",
     r"In @3 there are exactly @1 integers @2 such that equation (@4) has a solution",
     r"The number of integers @2 in @3 for which equation (@4) has a solution is @1"],
    [r"Find the number of minutes used in a month for the amounts to pay under the two plans to be equal.",
     r"For what number of minutes used in a month do the two plans cost the same amount?",
     r"How many minutes must be used in a month so that either plan costs the same amount?"],
    [r"Find the height of the gate at the point @1 m from the left foot of the gate (in meters).",
     r"At the point @1 m from the left foot of the gate, how many meters high is the gate?",
     r"At the position @1 m from the left foot of the gate, what is the height of the gate in meters?"],
    [r"If each cake is sold for @1 thousand VND, the bakery sells @2 cakes per day.",
     r"At a price of @1 thousand VND per cake, the bakery sells @2 cakes per day.",
     r"The bakery sells @2 cakes per day if the price of each cake is @1 thousand VND."],
    [r"One side of the garden is an existing wall, so only the other three sides need fencing.",
     r"Since one side is an existing wall, he only has to fence the other three sides.",
     r"He uses an existing wall as one side and fences only the other three sides."],
    [r"A survey shows that every price cut of @1 thousand VND brings @2 more ticket buyers.",
     r"According to a survey, each time the ticket price is cut by @1 thousand VND, the number of buyers increases by @2 people.",
     r"A survey indicates that for every @1 thousand VND taken off the ticket price, @2 more people buy tickets."],
    [r"In the month, An used @1 minutes. How much does An have to pay?",
     r"Last month, An used @1 minutes in total. What is the bill An has to pay?",
     r"Given that An used @1 minutes in the month, find the bill An has to pay."],
    [r"Find the height of the gate from the ground to the highest point (in meters).",
     r"What is the distance, in meters, from the highest point of the gate to the ground?",
     r"How many meters is the highest point of the gate above the ground?"],
    [r"A ball is thrown straight up; its height after @1 seconds is @2 (meters).",
     r"From the ground, Hung throws a ball straight up; after @1 seconds, the ball is at height @2 (meters).",
     r"The height of a ball @1 seconds after being thrown straight up is @2 (meters)."],
    [r"Make the variation table of the function @1. Then find the smallest value of the function.",
     r"Find the smallest value of the function @1 by making its variation table.",
     r"Make the variation table, then deduce the smallest value of the function @1."],
    [r"Make the variation table of the function @1. Then find the largest value of the function.",
     r"Find the largest value of the function @1 by making its variation table.",
     r"Make the variation table, then deduce the largest value of the function @1."],
    [r"Find the dimensions of the garden that give the largest area, and find that area.",
     r"What dimensions of the garden give the largest area? Find that largest area.",
     r"Find the largest area of the garden and state its dimensions in that case."],
    [r"Given the quadratic trinomial @1, where @2 is a parameter. @3 for every @4 if and only if",
     r"Given the quadratic trinomial @1 (@2 is a parameter). The condition for @3 for every @4 is",
     r"Find all values of the parameter @2 such that the quadratic trinomial @1 satisfies @3 for every @4."],
    [r"Write a formula for the daily profit @1 (thousand VND) of the bakery in terms of @2.",
     r"Set up a formula expressing the daily profit @1 (thousand VND) of the bakery in terms of @2.",
     r"Express the profit @1 (thousand VND) that the bakery earns per day in terms of @2."],
    [r"Equation (@1) is the special case of equation (@2) with @3",
     r"When @3, equation (@2) becomes equation (@1)",
     r"Substituting @3 into equation (@2) gives equation (@1)"],
    [r"Find the ticket price that makes the revenue of each show as large as possible (in thousand VND).",
     r"At what ticket price, in thousand VND, is the revenue of each show largest?",
     r"How many thousand VND should a ticket cost to make the revenue of each show as large as possible?"],
    [r"Determine whether each of the following statements about the domain of a function is true or false.",
     r"Is each of the following statements about the domain of a function true or false?",
     r"Given the following statements about the domain of a function. Identify which are true and which are false.",
     r"The following statements are about the domain of a function. Which are true and which are false?",
     r"State whether each of the following statements about the domain of a function is true or false.",
     r"Below are some statements about the domain of a function. Determine whether each statement is true or false.",
     r"Check the following statements about the domain of a function and say which are true and which are false."],
    [r"Which of the following situations gives a \textbf{function}?",
     r"Which situation below defines a \textbf{function}?",
     r"Choose the situation that gives a \textbf{function}.",
     r"In which of the following situations is there a \textbf{function}?"],
    [r"Can a truck @1 m tall pass through the gate? Explain.",
     r"Is a truck with a height of @1 m able to pass through the gate? Why?",
     r"A truck @1 m tall wants to pass through the gate. Can it get through? Explain."],
    [r"Which of the following expressions is a \textbf{quadratic trinomial}?",
     r"Which expression below is a \textbf{quadratic trinomial}?",
     r"Choose the expression that is a \textbf{quadratic trinomial}.",
     r"Among the following expressions, which one is a \textbf{quadratic trinomial}?"],
    [r"A gate shaped like a parabola has a base @1 m wide and a top @2 m high.",
     r"The entrance gate of a park is shaped like a parabola with a base @1 m wide; the highest point of the gate is @2 m above the ground.",
     r"A parabolic welcome gate is built. The two feet of the gate are @1 m apart and the top of the gate is @2 m above the ground."],
    [r"How many \textbf{integers} are in the domain of the function?",
     r"How many \textbf{integers} belong to the domain of the function?",
     r"What is the total number of \textbf{integers} in the domain of the function?",
     r"Count the \textbf{integers} in the domain of this function."],
    [r"The quadratic trinomial @1 is positive if and only if @2. Find @3.",
     r"The quadratic trinomial @1 takes positive values if and only if @2. What is the value of @3?",
     r"Given the quadratic trinomial @1. Knowing that it has a positive sign if and only if @2, find @3."],
    [r"Which of the following figures is \textbf{not} the graph of a function @1?",
     r"In which figure below is the curve \textbf{not} the graph of a function @1?",
     r"Choose the figure that does \textbf{not} show the graph of a function of the form @1.",
     r"Among the following figures, which one is \textbf{not} the graph of a function @1?"],
    [r"The interval @1 is the largest interval on which the function is decreasing. Find @2.",
     r"Let @1 be the largest interval of decrease of the function. Find @2.",
     r"The largest interval of decrease of the function is @1. What is the number @2?"],
    [r"Which of the following formulas does \textbf{not} define @1 as a function of @2?",
     r"With which formula below is @1 \textbf{not} a function of @2?",
     r"The quantity @1 is \textbf{not} a function of @2 when the two quantities are related by which of the following formulas?",
     r"Choose the formula that does \textbf{not} define @1 as a function of the variable @2."],
    [r"On this interval, at which value of @1 does the function attain its largest value?",
     r"Find the value of @1 at which the function attains its largest value on the given interval.",
     r"For which value of @1 does the function reach its largest value on this interval?"],
    [r"On this interval, at which value of @1 does the function attain its smallest value?",
     r"Find the value of @1 at which the function attains its smallest value on the given interval.",
     r"For which value of @1 does the function reach its smallest value on this interval?"],
    [r"Which of the following quadratic trinomials is always positive for every @1?",
     r"Among the quadratic trinomials below, which one is always positive for every @1?",
     r"For every @1, which of the following quadratic trinomials takes only positive values?",
     r"Choose the quadratic trinomial that always has a positive sign for every @1."],
    [r"The interval @1 is the largest interval on which the function is increasing. Find @2.",
     r"Let @1 be the largest interval of increase of the function. Find @2.",
     r"The largest interval of increase of the function is @1. What is the number @2?"],
    [r"The sign table in the figure belongs to which of the following quadratic trinomials?",
     r"Which quadratic trinomial below has the sign table shown?",
     r"The figure shows the sign table of which of the following quadratic trinomials?",
     r"Among the following quadratic trinomials, which one has the sign table given in the figure?"],
    [r"The quadratic trinomial @1 is negative if and only if @2. Find @3.",
     r"The quadratic trinomial @1 takes negative values if and only if @2. What is the value of @3?",
     r"Given the quadratic trinomial @1. Knowing that it has a negative sign if and only if @2, find @3."],
    [r"There are exactly @1 integers @2 in @3 such that @4 for every @5",
     r"In @3 there are exactly @1 integers @2 for which @4 for every @5",
     r"The number of integers @2 in @3 such that @4 for every @5 is @1"],
    [r"That month An paid @1 VND in charges. Find the number of minutes An used.",
     r"The bill of An that month was @1 VND. How many minutes did An use?",
     r"How many minutes did An use if the bill that month was @1 VND?"],
    [r"How many of the following statements are \textbf{true}?",
     r"What is the number of \textbf{true} statements among the statements below?",
     r"Count the \textbf{true} statements among the following."],
    [r"Find the height of the gate at the point @1 m from the left foot of the gate.",
     r"At the point @1 m from the left foot of the gate, how many meters high is the gate?",
     r"At the position @1 m from the left foot of the gate, what is the height of the gate in meters?"],
    [r"For how long is the ball higher than @1 m?",
     r"How long is the ball above @1 m?",
     r"How long does the period last during which the ball is over @1 m high?"],
    [r"The graph of the function meets the x-axis at two points with x-coordinates @1 and @2",
     r"The two intersections of the graph with the x-axis have x-coordinates @1 and @2",
     r"The x-axis meets the graph of the function at two points with x-coordinates @1 and @2, respectively"],
    [r"The line @1 meets @2 at two distinct points if and only if @3",
     r"A necessary and sufficient condition for the line @1 to meet @2 at two distinct points is @3",
     r"The line @1 and @2 have two distinct common points if and only if @3"],
    [r"The function @1 is defined on @2 and has the graph shown.",
     r"The figure shows the graph of the function @1 defined on @2.",
     r"The function @1 has domain @2 and its graph is given in the figure.",
     r"Observe the graph of the function @1 on @2 in the figure."],
    [r"The longest interval on which the function is decreasing is @1. Find @2.",
     r"Let @1 be the interval of decrease of the function with the greatest length. Find @2.",
     r"Among the intervals of decrease of the function, the longest is @1. What is the value of @2?"],
    [r"Given the function @1. The coordinates of the vertex @2 and the axis of symmetry of the parabola are",
     r"The parabola @1 has vertex @2 and axis of symmetry",
     r"The graph of the function @1 is a parabola. The coordinates of the vertex @2 and the axis of symmetry of this parabola are",
     r"Find the coordinates of the vertex @2 and the axis of symmetry of the parabola @1."],
    [r"Which of the following quadratic trinomials is always negative for every @1?",
     r"Among the quadratic trinomials below, which one is always negative for every @1?",
     r"For every @1, which of the following quadratic trinomials takes only negative values?",
     r"Choose the quadratic trinomial that always has a negative sign for every @1."],
    [r"The sum of the x-coordinates of the intersections of the graph with the x-axis is @1",
     r"The intersections of the graph with the x-axis have x-coordinates whose sum is @1",
     r"Adding the x-coordinates of the intersections of the graph with the x-axis gives @1"],
    [r"Given the function @1. Find the maximum value of the function on the interval @2.",
     r"On the interval @2, what is the maximum value of the function @1?",
     r"What is the maximum value of the function @1 on the interval @2?",
     r"As $x$ varies over the interval @2, what is the maximum value of the function @1?"],
    [r"The parabola @1 meets the y-axis at the point with what y-coordinate?",
     r"Find the y-coordinate of the intersection of the parabola @1 with the y-axis.",
     r"The graph of the function @1 meets the axis $Oy$ at a point with what y-coordinate?",
     r"What is the y-coordinate of the intersection of the y-axis and the graph of the function @1?"],
    [r"A gate has the shape of a parabola, and its two feet are @1 m apart.",
     r"The gate of a resort is shaped like a parabola, and the distance between its two feet is @1 m.",
     r"A parabolic welcome gate is put up with its two feet @1 m apart."],
    [r"Let @1, @2 be the two intersections of the graph with the x-axis; then @3",
     r"The graph meets the x-axis at two points @1, @2 satisfying @3",
     r"Given that the graph meets the x-axis at @1 and @2, we have @3"],
    [r"The longest interval on which the function is increasing is @1. Find @2.",
     r"Let @1 be the interval of increase of the function with the greatest length. Find @2.",
     r"Among the intervals of increase of the function, the longest is @1. What is the value of @2?"],
    [r"Find the total length of the intervals on which the function is decreasing.",
     r"What is the total length of all intervals of decrease of the function?",
     r"Calculate the total length of the intervals of decrease of the function."],
    [r"Mr. Nam uses @1 m of wire mesh to fence a rectangular garden.",
     r"Mr. Nam has @1 m of wire mesh and uses all of it to fence a rectangular garden.",
     r"To fence a rectangular garden, Mr. Nam uses up @1 m of wire mesh."],
    [r"Find the largest possible area of the garden (in square meters).",
     r"What is the largest possible area of the garden in square meters?",
     r"How many square meters is the largest garden that can be fenced?"],
    [r"Given the equations @1 (@2) and @3 (@4), where @5 is a parameter.",
     r"Consider the two equations @1 (@2) and @3 (@4), in which @5 is a parameter.",
     r"With @5 as a parameter, given the two equations @1 (@2) and @3 (@4).",
     r"Given two equations @1 (@2) and @3 (@4), where @5 is a real parameter.",
     r"We consider the following two equations, with @5 as a parameter: @1 (@2) and @3 (@4).",
     r"There are two equations containing radicals: @1 (@2) and @3 (@4), in which @5 is a parameter.",
     r"Two equations are given as follows: @1 (@2) and @3 (@4), with @5 a real parameter."],
    [r"Squaring both sides of (@1) gives the equation @2",
     r"The equation obtained by squaring both sides of (@1) is @2",
     r"From (@1), squaring both sides and simplifying gives the equation @2"],
    [r"Given the function @1. Which of the following tables of values is \textbf{correct}?",
     r"Which table below is a \textbf{correct} table of values of the function @1?",
     r"When making a table of values of the function @1, which of the following tables is \textbf{correct}?",
     r"Choose the \textbf{correct} table of values of the function @1."],
    [r"The height of the gate (from the ground to the highest point) is",
     r"The distance from the highest point of the gate to the ground is",
     r"How many meters is the highest point of the gate above the ground?"],
    [r"Find the total length of the intervals on which the function is increasing.",
     r"What is the total length of all intervals of increase of the function?",
     r"Calculate the total length of the intervals of increase of the function."],
    [r"What is the smallest value of the function on that interval?",
     r"On that interval, what is the least value the function takes?",
     r"Find the smallest value of the function on the given interval.",
     r"Use the graph to find the smallest value of the function on that interval."],
    [r"What is the largest value of the function on that interval?",
     r"On that interval, what is the greatest value the function takes?",
     r"Find the largest value of the function on the given interval.",
     r"Use the graph to find the largest value of the function on that interval."],
    [r"If the bill that month is @1 VND, how many minutes were used?",
     r"Given that the bill that month was @1 VND, find the number of minutes used.",
     r"How many minutes were used that month if the amount to pay was @1 VND?"],
    [r"The variation table in the figure belongs to which of the following functions?",
     r"Which function below has the variation table shown?",
     r"The figure shows the variation table of which of the following functions?",
     r"Among the following functions, which one has the variation table given in the figure?"],
    [r"The parabola in the figure is the graph of which of the following functions?",
     r"Which function below has the parabola in the figure as its graph?",
     r"The curve in the figure is the graph of which of the following functions?",
     r"Among the following functions, which one has the graph shown?"],
    [r"How many \textbf{integer} solutions does the inequality @1 have?",
     r"How many \textbf{integers} are solutions of the inequality @1?",
     r"Count the \textbf{integer} solutions of the inequality @1.",
     r"What is the number of \textbf{integer} solutions of the inequality @1?"],
    [r"The solution set of the inequality @1 is different from that of @2",
     r"The two inequalities @1 and @2 have different solution sets",
     r"The solution set of @1 does not coincide with that of @2"],
    [r"The domain of the function @1 is the interval @2. Find the number @3.",
     r"The function @1 is known to have the interval @2 as its domain. What is the number @3?",
     r"The function @1 is defined if and only if $x$ belongs to the interval @2. Find @3.",
     r"Given the function @1 with domain @2. Find the value of @3."],
    [r"Given the graph of the function @1 defined on @2 as shown.",
     r"The figure shows the graph of the function @1 defined on @2.",
     r"The function @1 defined on @2 has its graph given in the figure.",
     r"Observe the graph of the function @1 on @2 in the figure."],
    [r"Which of the following parabolas has the line @1 as its axis of symmetry?",
     r"The line @1 is the axis of symmetry of which of the following parabolas?",
     r"Among the parabolas below, which one is symmetric about the line @1?",
     r"Which of the following functions has a graph symmetric about the line @1?"],
    [r"The function @1 has the variation table shown. Find the coefficient @2.",
     r"The figure shows the variation table of the function @1. What is the coefficient @2?",
     r"The function @1 has the variation table given in the figure. Calculate the coefficient @2."],
    [r"The expression @1 is a quadratic trinomial (in @2) if and only if",
     r"The condition for the expression @1 to be a quadratic trinomial (in @2) is",
     r"Under what condition is the expression @1 a quadratic trinomial in @2?",
     r"Given the expression @1. This expression is a quadratic trinomial (in @2) if and only if"],
    [r"The coefficients @2, @3, @4 of the quadratic trinomial @1 are, respectively,",
     r"Given the quadratic trinomial @1. The coefficients @2, @3, @4 of the trinomial are, respectively,",
     r"When the quadratic trinomial @1 is written in the form $ax^2 + bx + c$, then @2, @3, @4 are, respectively,",
     r"Find the coefficients @2, @3, @4 (in that order) of the quadratic trinomial @1."],
    [r"To make the revenue of each show as large as possible, the ticket price should be",
     r"The revenue of each show is largest when the ticket price equals",
     r"At what price should tickets be sold to make the revenue of each show as large as possible?"],
    [r"The sum of the integer solutions of the inequality @1 is @2",
     r"The inequality @1 has integer solutions whose sum is @2",
     r"Adding all integer solutions of the inequality @1 gives @2"],
    [r"Write the formula of the function representing the shape of the gate.",
     r"Find the quadratic function whose graph is the shape of the gate.",
     r"Set up the formula of the quadratic function describing the shape of the gate."],
    [r"Given the quadratic trinomial @1 with the sign table shown.",
     r"The figure shows the sign table of the quadratic trinomial @1.",
     r"The quadratic trinomial @1 has its sign table given in the figure.",
     r"Observe the sign table of the quadratic trinomial @1 in the figure."],
    [r"What is the least possible length, in meters, of a side of the garden?",
     r"How many meters is the smallest possible length of a side of the garden?",
     r"Find the smallest possible length of a side of the garden (in meters)."],
    [r"@1 is of the opposite sign to @2 when @3 lies between the two roots",
     r"When @3 lies between the two roots, @1 and @2 have opposite signs",
     r"For @3 between the two roots, @1 has the opposite sign to @2"],
    [r"@1 is of the same sign as @2 when @3 lies between the two roots",
     r"When @3 lies between the two roots, @1 and @2 have the same sign",
     r"For @3 between the two roots, @1 has the same sign as @2"],
    [r"The discriminant @1 of the quadratic trinomial @2 is equal to what number?",
     r"Calculate the discriminant @1 of the quadratic trinomial @2.",
     r"What discriminant @1 does the quadratic trinomial @2 have?",
     r"Given the quadratic trinomial @2. Calculate the value of the discriminant @1."],
    [r"For how many seconds is the ball higher than @1 m?",
     r"How many seconds is the ball above @1 m?",
     r"How many seconds does the period last during which the ball is over @1 m high?"],
    [r"Find the bill An has to pay (in thousand VND).",
     r"How many thousand VND does An have to pay?",
     r"What is the bill An has to pay, in thousand VND?"],
    [r"Find the smallest integer solution of the inequality @1.",
     r"Which is the smallest integer satisfying the inequality @1?",
     r"What is the smallest integer solution of the inequality @1?",
     r"Among the integers satisfying the inequality @1, find the smallest one."],
    [r"Find the largest integer solution of the inequality @1.",
     r"Which is the largest integer satisfying the inequality @1?",
     r"What is the largest integer solution of the inequality @1?",
     r"Among the integers satisfying the inequality @1, find the largest one."],
    [r"It costs a bakery @1 thousand VND to make each cake.",
     r"The cost for a bakery to make each cake is @1 thousand VND.",
     r"A bakery spends @1 thousand VND to make one cake."],
    [r"The largest value of the function is attained at which value of @1?",
     r"Find the value of @1 at which the function attains its largest value.",
     r"For which @1 does the function attain its largest value?"],
    [r"The smallest value of the function is attained at which value of @1?",
     r"Find the value of @1 at which the function attains its smallest value.",
     r"For which @1 does the function attain its smallest value?"],
    [r"Equation (@1) has a solution for every value of @2",
     r"For every value of @2, equation (@1) has a solution",
     r"Equation (@1) always has a solution, whatever the value of @2"],
    [r"Which of the following formulas defines @1 as a function of @2?",
     r"With which formula below is @1 a function of @2?",
     r"The quantity @1 is a function of @2 when the two quantities are related by which of the following formulas?",
     r"Choose the formula that defines @1 as a function of the variable @2."],
    [r"Which of the following inequalities has solution set @1?",
     r"The set @1 is the solution set of which of the following inequalities?",
     r"Among the inequalities below, which one has solution set equal to @1?",
     r"Choose the inequality whose solution set is @1."],
    [r"The function @1 has domain @2 if and only if @3",
     r"The domain of the function @1 is @2 if and only if @3",
     r"A necessary and sufficient condition for the function @1 to have domain @2 is @3"],
    [r"The point @1 lies on the graph of the function @2. Find @3.",
     r"The graph of the function @2 passes through the point @1. Determine @3.",
     r"Given the function @2. Find @3 so that the point @1 lies on the graph of the function.",
     r"The point @1 is on the graph of the function @2. What is the value of @3?"],
    [r"Find the greatest height of the ball (in meters).",
     r"How many meters is the greatest height of the ball?",
     r"What is the greatest height, in meters, that the ball reaches?"],
    [r"Find the length of time the ball is higher than @1 m.",
     r"During which period of time is the ball above @1 m?",
     r"Determine the period of time during which the height of the ball exceeds @1 m."],
    [r"Find the sum of all solutions of the equation @1.",
     r"What is the sum of the solutions of the equation @1?",
     r"Solve the equation @1, then find the sum of the solutions found.",
     r"Given the equation @1. Find the sum of its solutions."],
    [r"The inequality @1 does not hold for every @2",
     r"Not every @2 satisfies the inequality @1",
     r"Some @2 does not satisfy the inequality @1"],
    [r"The largest value of the function on @1 is @2",
     r"On @1, the function has largest value @2",
     r"The function attains a largest value on @1 equal to @2"],
    [r"The smallest value of the function on @1 is @2",
     r"On @1, the function has smallest value @2",
     r"The function attains a smallest value on @1 equal to @2"],
    [r"Given the function defined by the formula @1. Compute @2.",
     r"For the function @1, what number does @2 equal?",
     r"Consider the function @1. What is the value @2?",
     r"Given the function @1. Calculate the value @2."],
    [r"Find the amount to pay if @1 minutes are used that month.",
     r"If @1 minutes are used that month, how much must be paid?",
     r"When @1 minutes are used in the month, what is the amount to pay?"],
    [r"The parabola @1 has vertex @2. Find the y-coordinate of the point @3.",
     r"Let @2 be the vertex of the parabola @1. What is the y-coordinate of the point @3?",
     r"The graph of the function @1 is a parabola with vertex @2. Calculate the y-coordinate of @3.",
     r"Given the parabola @1 with vertex @2. What y-coordinate does the point @3 have?"],
    [r"how many integer solutions does the inequality @1 have?",
     r"how many integers are solutions of the inequality @1?",
     r"what is the number of integer solutions of the inequality @1?"],
    [r"How many integer solutions does the inequality @1 have?",
     r"How many integers are solutions of the inequality @1?",
     r"Count the integer solutions of the inequality @1.",
     r"What is the number of integer solutions of the inequality @1?"],
    [r"The equation @1 is equivalent to which of the following systems?",
     r"Which system below is equivalent to the equation @1?",
     r"To solve the equation @1, we rewrite it as which of the following equivalent systems?",
     r"Choose the system equivalent to the equation @1."],
    [r"How many integers are in the range of the function?",
     r"How many integers belong to the range of the function?",
     r"What is the total number of integers in the range of the function?",
     r"Count the integers in the range of this function."],
    [r"An paid @1 thousand VND for a trip.",
     r"A trip taken by An cost @1 thousand VND.",
     r"After a trip, An had to pay @1 thousand VND."],
    [r"Find the fare An has to pay (in thousand VND).",
     r"How many thousand VND does An have to pay?",
     r"What is the fare An has to pay, in thousand VND?"],
    [r"The parabola @1 meets the y-axis at the point with coordinates",
     r"The coordinates of the intersection of the parabola @1 with the y-axis are",
     r"The graph of the function @1 meets the axis $Oy$ at which of the following points?",
     r"The intersection of the y-axis and the graph of the function @1 has coordinates"],
    [r"Given the function @1 with the variation table shown.",
     r"The function @1 has its variation table given in the figure.",
     r"The figure shows the variation table of the function @1.",
     r"Observe the variation table of the function @1 in the figure."],
    [r"Given the quadratic trinomials @1 and @2 (@3 is a parameter).",
     r"Consider the two quadratic trinomials @1 and @2, where @3 is a parameter.",
     r"With @3 as a parameter, given the two quadratic trinomials @1 and @2.",
     r"Let @1 and @2 be two quadratic trinomials, where @3 is a parameter.",
     r"There are two quadratic trinomials @1 and @2, with @3 a real parameter.",
     r"Two quadratic trinomials are given by @1 and @2 (@3 is a real parameter).",
     r"We consider two quadratic trinomials @1 and @2, in which @3 is a parameter."],
    [r"The graph @1 has exactly @2 common point(s) with the x-axis",
     r"The number of common points of @1 and the x-axis is @2",
     r"The x-axis and the graph @1 have exactly @2 common point(s)"],
    [r"Which of the following figures is the graph of a function @1?",
     r"In which figure below is the curve the graph of a function @1?",
     r"Choose the figure that shows the graph of a function of the form @1.",
     r"Among the following figures, which one is the graph of a function @1?"],
    [r"That month An paid a total of @1 VND in charges.",
     r"The bill of An that month was @1 VND.",
     r"At the end of the month, An had to pay a total of @1 VND."],
    [r"Given the function @1. Find the x-coordinate of the vertex of the parabola.",
     r"What is the x-coordinate of the vertex of the parabola @1?",
     r"The graph of the function @1 is a parabola. What is the x-coordinate of its vertex?",
     r"Calculate the x-coordinate of the vertex of the parabola @1."],
    [r"The number of solutions of the equation @1 is equal to what number?",
     r"How many solutions in total does the equation @1 have?",
     r"Find the number of solutions of the equation @1.",
     r"Count the solutions of the equation @1."],
    [r"The equation @1 obtained by squaring has two roots, @2 and @3",
     r"The two roots of the equation @1 obtained by squaring are @2 and @3",
     r"Solving the equation @1 obtained by squaring gives two roots, @2 and @3"],
    [r"The sum of the solutions of equation (@1) is @2",
     r"Equation (@1) has solutions whose sum is @2",
     r"Adding the solutions of equation (@1) gives @2"],
    [r"Equation (@1) has a solution if and only if @2",
     r"A necessary and sufficient condition for equation (@1) to have a solution is @2",
     r"Equation (@1) has at least one solution if and only if @2"],
    [r"Which of the following points lies on the graph of the function @1?",
     r"The graph of the function @1 passes through which of the following points?",
     r"Among the points below, which one is on the graph of the function @1?",
     r"Given the function @1. The graph of this function passes through which of the following points?"],
    [r"The inequalities @1 and @2 have the same solution set",
     r"The two inequalities @1 and @2 are equivalent",
     r"The solution set of @1 coincides with that of @2"],
    [r"The inequality @1 has exactly @2 integer solutions",
     r"Exactly @2 integers satisfy the inequality @1",
     r"The number of integer solutions of the inequality @1 is @2"],
    [r"The line @1 has exactly one common point with @2",
     r"The line @1 and @2 have a unique common point",
     r"The number of common points of the line @1 with @2 is one"],
    [r"On which of the following intervals is the function decreasing?",
     r"Which interval below is an interval of decrease of the function?",
     r"The function is decreasing on which of the following intervals?",
     r"The given function is decreasing on the interval"],
    [r"The smallest value of the function is equal to what number?",
     r"What is the smallest value of the function?",
     r"Find the smallest value of the function."],
    [r"The largest value of the function is equal to what number?",
     r"What is the largest value of the function?",
     r"Find the largest value of the function."],
    [r"Find the solution set @1 of the inequality @2.",
     r"The solution set @1 of the inequality @2 is",
     r"Solving the inequality @2, we get the solution set @1 equal to",
     r"The inequality @2 has solution set @1 equal to"],
    [r"The axis of symmetry of the graph is the line @1",
     r"The line @1 is the axis of symmetry of the graph",
     r"The graph of the function is symmetric about the line @1"],
    [r"The function attains its largest value, @1, at @2",
     r"When @2, the function attains its largest value, which equals @1",
     r"The largest value of the function is @1, attained when @2"],
    [r"The function attains its smallest value, @1, at @2",
     r"When @2, the function attains its smallest value, which equals @1",
     r"The smallest value of the function is @1, attained when @2"],
    [r"The inequality @1 holds for every @2",
     r"Every @2 satisfies the inequality @1",
     r"The inequality @1 is true for all @2"],
    [r"On which of the following intervals is the function increasing?",
     r"Which interval below is an interval of increase of the function?",
     r"The function is increasing on which of the following intervals?",
     r"The given function is increasing on the interval"],
    [r"Which of the following figures is the graph of the function @1?",
     r"Which figure below shows the graph of the function @1?",
     r"The function @1 has as its graph the curve in which of the following figures?",
     r"Choose the figure that correctly shows the graph of the function @1."],
    [r"The trinomial has two distinct roots @1 and @2",
     r"The two distinct roots of the trinomial are @1 and @2",
     r"The trinomial has exactly two roots, @1 and @2"],
    [r"The line @1 has no common point with @2",
     r"The line @1 does not meet @2",
     r"The line @1 and @2 do not have any common point"],
    [r"The equation @1 has two solutions, @2 and @3",
     r"The two solutions of the equation @1 are @2 and @3",
     r"Solving the equation @1 gives two solutions, @2 and @3"],
    [r"The quadratic function @1 has the graph shown.",
     r"The parabola in the figure is the graph of the quadratic function @1.",
     r"Given the quadratic function @1 whose graph is the parabola in the figure.",
     r"The figure shows the graph of the quadratic function @1."],
    [r"The solution set @1 of the inequality @2 is",
     r"Find the solution set @1 of the inequality @2.",
     r"The inequality @2 has solution set @1 equal to",
     r"The set @1 of solutions of the inequality @2 is"],
    [r"Find the largest solution of the equation @1.",
     r"What is the largest solution of the equation @1?",
     r"Solve the equation @1 and state the largest solution.",
     r"Among the solutions of the equation @1, find the largest one."],
    [r"The solution set of the inequality @1 is @2",
     r"The inequality @1 has solution set @2",
     r"Solving the inequality @1 gives the solution set @2"],
    [r"@1 is a solution of the inequality @2",
     r"The inequality @2 has @1 as a solution",
     r"The value @1 satisfies the inequality @2"],
    [r"Find the distance An traveled (in km).",
     r"How many km did An travel?",
     r"How many km long is the route An traveled?"],
    [r"The discriminant @1 of the quadratic trinomial @2 is",
     r"The quadratic trinomial @2 has discriminant @1 equal to",
     r"Calculate the discriminant @1 of the quadratic trinomial @2.",
     r"Given the quadratic trinomial @2. The value of the discriminant @1 is"],
    [r"Which of the following inequalities has no solution?",
     r"Among the inequalities below, which one does not have any solution?",
     r"Which of the following inequalities has the empty set as its solution set?",
     r"Choose the inequality that has no solution."],
    [r"Find the solution set of the inequality @1.",
     r"The solution set of the inequality @1 is",
     r"From the graph, the solution set of the inequality @1 is",
     r"Use the graph to find the solution set of the inequality @1."],
    [r"The equation @1 has two distinct roots",
     r"Exactly two distinct real numbers are solutions of the equation @1",
     r"The equation @1 has exactly two different real solutions"],
    [r"For @1, the function @2 has domain @3",
     r"When @1, the domain of the function @2 is @3",
     r"The function @2 has domain @3 when @1"],
    [r"Find the number of minutes An used that month.",
     r"How many minutes in total did An use that month?",
     r"What is the number of minutes An used that month?"],
    [r"How many integers @1 satisfy @2?",
     r"Count the integers @1 that satisfy @2.",
     r"What is the number of integers @1 for which @2?"],
    [r"Find the maximum height the ball reaches.",
     r"What is the maximum height, in meters, that the ball reaches?",
     r"Find the greatest height of the ball."],
    [r"The graph of the function @1 is the parabola @2.",
     r"Let @2 be the parabola representing the graph of the function @1.",
     r"Consider the parabola @2, the graph of the function @1.",
     r"The function @1 has the parabola @2 as its graph.",
     r"In the coordinate plane, the parabola @2 is the graph of the function @1.",
     r"A function has the formula @1, and its graph is the parabola @2.",
     r"Drawing the graph of the function @1 gives the parabola @2."],
    [r"The axis of symmetry of the graph is the x-axis",
     r"The graph of the function is symmetric about the x-axis",
     r"The x-axis is the axis of symmetry of the graph"],
    [r"The solution set of equation (@1) is @2",
     r"Equation (@1) has solution set @2",
     r"Solving equation (@1) gives the solution set @2"],
    [r"For @1, equation (@2) has a solution",
     r"When @1, equation (@2) has a solution",
     r"Equation (@2) has at least one solution when @1"],
    [r"Which of the following statements is \textbf{true}?",
     r"Which statement below is \textbf{true}?",
     r"Among the following statements, which one is \textbf{true}?",
     r"Choose the \textbf{true} statement."],
    [r"The function @1 has the graph shown.",
     r"The curve in the figure is the graph of the function @1.",
     r"The figure shows the graph of the function @1.",
     r"The graph of the function @1 is given in the figure."],
    [r"Which of the following statements is \textbf{true}?",
     r"Which statement below is \textbf{true}?",
     r"Among the following statements, which one is \textbf{true}?",
     r"Choose the \textbf{true} statement."],
    [r"The solution set @1 of the equation @2 is",
     r"Find the solution set @1 of the equation @2.",
     r"The equation @2 has solution set @1 equal to",
     r"Solving the equation @2, we get the solution set @1 equal to"],
    [r"How many solutions does the equation @1 have?",
     r"Find the number of solutions of the equation @1.",
     r"The number of solutions of the equation @1 is equal to what number?",
     r"Count the solutions of the equation @1."],
    [r"The product of the two roots of the trinomial is @1",
     r"The trinomial has two roots whose product is @1",
     r"Multiplying the two roots of the trinomial gives @1"],
    [r"The sum of the two roots of the trinomial is @1",
     r"The trinomial has two roots whose sum is @1",
     r"Adding the two roots of the trinomial gives @1"],
    [r"Equation (@1) has exactly one solution",
     r"Equation (@1) has a unique solution",
     r"The number of solutions of equation (@1) is one"],
    [r"Equation (@1) has exactly two solutions",
     r"Equation (@1) has two distinct solutions",
     r"The number of solutions of equation (@1) is two"],
    [r"Which of the following statements is \textbf{false}?",
     r"Which statement below is \textbf{false}?",
     r"Among the following statements, which one is \textbf{false}?",
     r"Choose the \textbf{false} statement."],
    [r"The largest possible area of the garden is",
     r"The garden has a largest possible area of",
     r"What is the largest possible area of the garden?"],
    [r"The function attains its largest value of @1",
     r"The largest value of the function is @1",
     r"The function has largest value @1"],
    [r"The function attains its smallest value of @1",
     r"The smallest value of the function is @1",
     r"The function has smallest value @1"],
    [r"Find the domain @1 of the function @2.",
     r"The domain @1 of the function @2 is which of the following sets?",
     r"The function @2 has domain @1 equal to",
     r"Given the function @2. The domain @1 of this function is"],
    [r"Given the graph of the function @1 as shown.",
     r"The graph of the function @1 is given in the figure.",
     r"The figure shows the graph of the function @1.",
     r"Observe the graph of the function @1 in the figure."],
    [r"How many minutes did An use that month?",
     r"How many minutes in total did An use that month?",
     r"What is the number of minutes An used that month?"],
    [r"The graph of the function does not meet the x-axis",
     r"The graph of the function and the x-axis have no common point",
     r"The x-axis does not meet the graph of the function"],
    [r"@1 is a solution of equation (@2)",
     r"Equation (@2) has @1 as a solution",
     r"The value @1 satisfies equation (@2)"],
    [r"The function @1 is given by the following table:",
     r"Given the function @1 defined by the table of values below:",
     r"The following table lists the values of the function @1:",
     r"A function @1 has the values given in the table:"],
    [r"Given the graph of the function @1 as shown.",
     r"The graph of the function @1 is given in the figure.",
     r"The figure shows the graph of the function @1.",
     r"Observe the graph of the function @1 in the figure."],
    [r"Given the quadratic trinomial @1 @2 with @3.",
     r"Consider the quadratic trinomial @1 @2, and let @3.",
     r"Denote by @3 the discriminant of the quadratic trinomial @1 @2."],
    [r"The value of the function at @1 is @2",
     r"When @1, the function takes the value @2",
     r"At @1, the function has value @2"],
    [r"The function is decreasing on the interval @1",
     r"On the interval @1, the function is decreasing",
     r"The interval @1 is an interval of decrease of the function"],
    [r"The domain @1 of the function @2 is",
     r"Find the domain @1 of the function @2.",
     r"The function @2 has domain @1 equal to",
     r"Given the function @2. Then the domain @1 of the function is"],
    [r"The function @1 has the graph shown.",
     r"The parabola in the figure is the graph of the function @1.",
     r"Given the function @1 whose graph is the parabola in the figure.",
     r"The figure shows the graph of the function @1."],
    [r"The number of solutions of the equation @1 is",
     r"The equation @1 has a number of solutions equal to",
     r"How many solutions in total does the equation @1 have?",
     r"Find the number of solutions of the equation @1."],
    [r"The graph meets the y-axis at the point @1",
     r"The intersection of the graph with the y-axis is @1",
     r"The graph of the function meets the axis $Oy$ at @1"],
    [r"The equation @1 has the double root @2",
     r"The double root of the equation @1 is @2",
     r"The equation @1 has exactly one solution (a double root), namely @2"],
    [r"The domain of the function @1 is @2",
     r"The function @1 has domain @2",
     r"The function @1 is defined if and only if $x$ belongs to @2"],
    [r"Given the table of values of the function @1:",
     r"The following table lists some values of the function @1:",
     r"Hoa made a table of values of the function @1 as follows:",
     r"Below is the table of values of the function @1:"],
    [r"The greatest height of the ball is",
     r"The ball reaches a greatest height of",
     r"What is the greatest height, in meters, that the ball reaches?"],
    [r"Find the solution of the equation @1.",
     r"Solve the equation @1.",
     r"What is the solution of the equation @1?",
     r"Which number is the solution of the equation @1?"],
    [r"The point @1 lies on the graph of the function",
     r"The graph of the function passes through the point @1",
     r"The point @1 is on the graph of the function"],
    [r"The function is increasing on the interval @1",
     r"On the interval @1, the function is increasing",
     r"The interval @1 is an interval of increase of the function"],
    [r"The function @1 is not defined at @2",
     r"At @2, the function @1 is not defined",
     r"The function @1 is not defined when @2"],
    [r"@1 has the same sign as the coefficient @2 when @3",
     r"When @3, @1 and the coefficient @2 have the same sign",
     r"For @3, @1 takes the sign of the coefficient @2"],
    [r"@1 has the opposite sign to the coefficient @2 when @3",
     r"When @3, @1 and the coefficient @2 have opposite signs",
     r"For @3, @1 takes the sign opposite to that of the coefficient @2"],
    [r"@1 for every @2 if and only if @3",
     r"A necessary and sufficient condition for @1 for every @2 is @3",
     r"We have @1 true for every @2 if and only if @3"],
    [r"How long does it take for the ball to hit the ground?",
     r"After how many seconds does the ball hit the ground?",
     r"Find the time from the throw until the ball hits the ground."],
    [r"The coefficient @1 of the trinomial is @2",
     r"The trinomial has coefficient @1 equal to @2",
     r"In the given trinomial, the coefficient @1 is @2"],
    [r"@1 is a root of the trinomial",
     r"The number @1 is a root of the given trinomial",
     r"The trinomial has @1 as one of its roots"],
    [r"At @1, @2 has the same sign as @3",
     r"When @1, @2 and @3 have the same sign",
     r"For @1, @2 and @3 are of the same sign"],
    [r"The inequality @1 has no solution",
     r"The solution set of the inequality @1 is the empty set",
     r"No real number satisfies the inequality @1"],
    [r"An travels @1 km.",
     r"An takes a trip of @1 km.",
     r"A trip taken by An is @1 km long."],
    [r"That month An used @1 minutes.",
     r"During the month, An used @1 minutes in total.",
     r"An had @1 minutes of calls that month."],
    [r"Given the parabola @1: @2 @3 and @4.",
     r"Consider the parabola @1 with equation @2 @3, and let @4.",
     r"Let @1 be the graph of the function @2 @3 and denote @4.",
     r"In the coordinate plane, given the parabola @1 with equation @2 @3, where @4."],
    [r"The range of the function is @1",
     r"The function has range @1",
     r"The set of all values of the function is @1"],
    [r"The equation @1 has the solution @2",
     r"@2 is a solution of the equation @1",
     r"The value @2 satisfies the equation @1"],
    [r"The bill An has to pay is",
     r"The amount of the bill An has to pay is",
     r"How much does An have to pay?"],
    [r"Equation (@1) has no solution",
     r"Equation (@1) does not have any solution",
     r"No value of $x$ satisfies equation (@1)"],
    [r"Do the following tasks.",
     r"Solve the following problems.",
     r"Work through the following parts."],
    [r"The range of the function is",
     r"The given function has range",
     r"Find the range of this function.",
     r"Based on the graph, the range of the function is"],
    [r"Solve the inequality @1.",
     r"Find the solution set of the inequality @1.",
     r"Find all values of $x$ that satisfy the inequality @1."],
    [r"The function @1 is defined at @2",
     r"At @2, the function @1 is defined",
     r"The function @1 is defined when @2"],
    [r"Given the quadratic trinomial @1.",
     r"Consider the quadratic trinomial @1.",
     r"Given the expression @1, which is a quadratic trinomial.",
     r"Let @1 be a quadratic trinomial.",
     r"A quadratic trinomial is given by the formula @1.",
     r"We consider the quadratic trinomial with formula @1."],
    [r"For @1, @2 for every @3",
     r"When @1, we have @2 for every @3",
     r"If @1, then @2 is true for every @3"],
    [r"The distance An traveled is",
     r"The length of the route An traveled is",
     r"How long is the route An traveled?"],
    [r"The values of @1 and @2 are",
     r"The coefficients @1 and @2 are, respectively,",
     r"Find the coefficients @1 and @2.",
     r"Based on the graph, the values of @1 and @2 are"],
    [r"The point @1 lies on the graph @2",
     r"The graph @2 passes through the point @1",
     r"The point @1 is on @2"],
    [r"The fare An has to pay is",
     r"The amount An has to pay is",
     r"How much does An have to pay?"],
    [r"The vertex of the parabola is @1",
     r"The graph of the function is a parabola with vertex @1",
     r"The parabola has its vertex at the point @1"],
    [r"Solve the equation @1.",
     r"Find all solutions of the equation @1.",
     r"Find the solution of the equation @1."],
    [r"Draw the graph of the function.",
     r"Draw the parabola that is the graph of the given function.",
     r"Draw the graph of the function in the coordinate plane."],
    [r"This is a quadratic function",
     r"The given function is a quadratic function",
     r"The function above is a quadratic function"],
    [r"The value of @1 is",
     r"The number @1 in the table equals",
     r"The correct value of @1 in the table is",
     r"In the table above, @1 equals"],
    [r"@1 is of the opposite sign to @2}",
     r"@1 and @2 have opposite signs}",
     r"@1 and @2 are of opposite signs}"],
    [r"@1 is of the same sign as @2}",
     r"@1 and @2 have the same sign}",
     r"@1 and @2 share the same sign}"],
    [r"For every @1 we have @2",
     r"The inequality @2 is true for every @1",
     r"We always have @2 for every @1"],
    [r"The trinomial has no roots",
     r"The given trinomial does not have any root",
     r"No real number is a root of the trinomial"],
    [r"Given the function @1.",
     r"Consider the function @1.",
     r"Given the function with formula @1.",
     r"A function is given by the formula @1.",
     r"We consider the function with formula @1.",
     r"There is a function with the formula @1."],
    [r"Find @1.",
     r"Calculate the value of @1.",
     r"What is the value of @1?",
     r"Find the value of @1."],
    [r"Find @1.",
     r"Find @1.",
     r"What number is @1?",
     r"Determine the value of @1."],
    # ----- 31/12/2026: các dạng bổ sung theo SGK, SBT -----
    [r"How many elements does the range of the function have?",
     r"How many elements are there in the range of the function?",
     r"What is the number of elements in the range of the function?"],
    [r"The result of @1 is",
     r"Then @1 equals",
     r"From the chart, @1 equals"],
    [r"The equation of the parabola is",
     r"This parabola has the equation",
     r"Then the equation of the parabola is"],
    [r"How many seconds after being thrown does the ball hit the ground?",
     r"After how many seconds from the throw does the ball hit the ground?",
     r"How many seconds does the ball take to hit the ground after it is thrown?"],
    [r"All values of @1 such that",
     r"The values of @1 such that",
     r"All possible values of @1 such that"],
    [r"How many integers @1 in the interval @2 are there such that",
     r"In the interval @2, how many integers @1 are there such that",
     r"What is the number of integers @1 in the interval @2 such that"],
    [r"How many integers @1 are there such that",
     r"How many integer values of @1 are there such that",
     r"What is the number of integers @1 such that"],
    [r"How many integers are in the domain of the function @1?",
     r"How many integers belong to the domain of the function @1?",
     r"What is the total number of integers in the domain of the function @1?"],
    [r"All possible values of @1 are",
     r"The values of @1 are",
     r"Then all values of @1 are"],
    [r"What is the greatest value of @1?",
     r"Find the greatest value of @1.",
     r"What is the largest that @1 can be?"],
    [r"The height is greater than @1 m if and only if",
     r"The condition for the height to be greater than @1 m is",
     r"The height exceeds @1 m if and only if"],
    [r"How many meters horizontally does the part of the path higher than @1 m extend?",
     r"Horizontally, how many meters long is the part of the path above @1 m?",
     r"What is the horizontal length in meters of the part of the path higher than @1 m?"],
    [r"How many kilometers is @1 from @2?",
     r"Find the distance from @1 to @2 (in kilometers).",
     r"What is the distance from @1 to @2 in kilometers?"],
    [r"The length of segment @1 is",
     r"Segment @1 has length",
     r"Then the length of segment @1 is"],
    [r"Find the length of segment @1 (in centimeters).",
     r"How many centimeters long is segment @1?",
     r"What is the length of segment @1 in centimeters?"],
]

BOI_CANH = [
    (r"_VD092_", [[("An", t)] for t in ("An", "Minh", "Linh", "Huy", "Trang", "Khoa", "Mai", "Long")]),
    (r"_VD098_", [[("Nam", t)] for t in ("Nam", "Long", "Minh", "Khoa", "Sang", "Thanh")]),
    (r"_VD(?:098|103)_", [[("garden", "garden")], [("garden", "plot of land")], [("garden", "playground")]]),
    (r"_VD098_", [[("drama club", "drama club")], [("drama club", "circus")],
                  [("drama club", "puppet troupe")]]),
    (r"_VD103_", [[("bakery", "bakery")],
                  [("bakery", "craft shop"), ("cake", "bag"), ("shop", "shop")],
                  [("bakery", "souvenir shop"), ("cake", "hat"), ("shop", "shop")]]),
]

# ----- MÃ LỖI (cô Lan 29/12/2026): xem gan_ma.py, bảng data/ma_loi/L10_C6.json -----
gan_ma.ap_dung(globals(), r"^L10_C6_.*_\d\d$")


ap_dung(globals(), r"^L10_C6_.*_\d\d$", CACH_HOI, BOI_CANH)
