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

from math_type import *
from sa_bon_ki_tu import sa_bon_ki_tu  # trả lời ngắn: đáp số tối đa 4 kí tự (cô Lan 28/10/2026)

DAU_THAP_PHAN = ","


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
        (r"Quãng đường $s$ của một ô tô chạy đều phụ thuộc vào thời gian $t$",
         r"với mỗi thời điểm $t$ chỉ có \textbf{đúng một} quãng đường"),
        (r"Tiền cước taxi $y$ phụ thuộc vào số ki-lô-mét $x$ đã đi",
         r"với mỗi số ki-lô-mét $x$ chỉ có \textbf{đúng một} số tiền phải trả"),
        (r"Diện tích $S$ của hình vuông phụ thuộc vào độ dài cạnh $a$",
         r"với mỗi độ dài cạnh $a$ chỉ có \textbf{đúng một} diện tích"),
    ]
    KHONG_HAM = [
        r"Ứng với mỗi học sinh của lớp, ta ghi lại các môn học mà bạn ấy "
        r"thích (một bạn có thể thích nhiều môn)",
        r"Ứng với mỗi số thực $x$, ta ghi lại các số $y$ sao cho $y^2 = x$",
        r"Ứng với mỗi tháng trong năm, ta ghi lại các ngày có mưa",
        r"Ứng với mỗi lớp trong trường, ta ghi lại tên các bạn học sinh "
        r"của lớp",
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
        debai = (r"Trong các tình huống sau, tình huống nào cho ta một "
                 r"\textbf{hàm số}?")
        giai = (r"Một quy tắc là hàm số khi ứng với \textbf{mỗi} giá trị của "
                r"đại lượng thứ nhất, ta được \textbf{đúng một} giá trị của "
                r"đại lượng thứ hai."
                "\\\\\n"
                r"``%s'' là hàm số vì %s." % (mo_ta, ly_do) +
                "\\\\\n"
                r"Các tình huống còn lại đều không phải hàm số vì có giá trị "
                r"của đại lượng thứ nhất ứng với \textbf{nhiều} giá trị của "
                r"đại lượng thứ hai (chẳng hạn $y^2 = x$ với $x > 0$ cho "
                r"\textbf{hai} giá trị $y$).")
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
        debai = (r"Tìm tập xác định $D$ của hàm số "
                 r"$y = \dfrac{\sqrt{x %s %d}}{x %s %d}$."
                 % ("-" if a >= 0 else "+", abs(a),
                    "-" if b >= 0 else "+", abs(b)))
        giai = (r"Hàm số xác định khi đồng thời:"
                "\\\\\n"
                r"$\bullet$ biểu thức dưới căn không âm: "
                r"$x %s %d \ge 0 \Leftrightarrow x \ge %d$;"
                % ("-" if a >= 0 else "+", abs(a), a) +
                "\\\\\n"
                r"$\bullet$ mẫu khác $0$: "
                r"$x %s %d \ne 0 \Leftrightarrow x \ne %d$."
                % ("-" if b >= 0 else "+", abs(b), b) +
                "\\\\\n"
                r"Vì $%d > %d$ nên giá trị $x = %d$ nằm trong nửa khoảng "
                r"$\left[%d;\ +\infty\right)$ và phải loại ra."
                % (b, a, b, a) +
                "\\\\\n"
                r"Vậy $D = \left[%d;\ +\infty\right) \setminus "
                r"\left\{%d\right\}$." % (a, b))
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
        debai = (r"Cho hàm số $y = \sqrt{x %s %d} + \sqrt{%d - x}$. Tập xác "
                 r"định của hàm số có bao nhiêu phần tử là \textbf{số "
                 r"nguyên}?" % ("-" if a >= 0 else "+", abs(a), b))
        giai = (r"Hàm số xác định khi cả hai biểu thức dưới căn đều không âm:"
                "\\\\\n"
                r"$x %s %d \ge 0 \Leftrightarrow x \ge %d$ và "
                r"$%d - x \ge 0 \Leftrightarrow x \le %d$."
                % ("-" if a >= 0 else "+", abs(a), a, b, b) +
                "\\\\\n"
                r"Vậy $D = \left[%d;\ %d\right]$." % (a, b) +
                "\\\\\n"
                r"Các số nguyên thuộc $D$ là $%d;\ %d;\ \ldots;\ %d$, gồm "
                r"$%d - \left(%d\right) + 1 = %d$ số."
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

        debai = (r"Cho các bảng giá trị tương ứng của hai đại lượng $x$ và "
                 r"$y$. Bảng nào cho ta $y$ là \textbf{hàm số} của $x$?")
        giai = (r"$y$ là hàm số của $x$ khi ứng với \textbf{mỗi} giá trị của "
                r"$x$ chỉ có \textbf{đúng một} giá trị của $y$."
                "\\\\\n"
                r"Trong bảng đúng, các giá trị của $x$ \textbf{đôi một khác "
                r"nhau} nên mỗi $x$ chỉ ứng với một $y$."
                "\\\\\n"
                r"Ba bảng còn lại đều có một giá trị $x$ \textbf{xuất hiện "
                r"hai lần} với hai giá trị $y$ khác nhau, nên $y$ không phải "
                r"là hàm số của $x$."
                "\\\\\n"
                r"Chú ý: giá trị của $y$ \textbf{được phép} lặp lại - điều "
                r"đó không ảnh hưởng gì.")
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
        debai = (r"Cho hàm số được cho bằng công thức "
                 r"$f(x) = %dx^2 %s %d$. Tính $f\left(%d\right)$."
                 % (a, "+" if b >= 0 else "-", abs(b), x0))
        giai = (r"Thay $x = %d$ vào công thức:" % x0 +
                "\\\\\n"
                r"$f\left(%d\right) = %d\cdot\left(%d\right)^2 %s %d = "
                r"%d\cdot %d %s %d = %d$."
                % (x0, a, x0, "+" if b >= 0 else "-", abs(b),
                   a, x0 * x0, "+" if b >= 0 else "-", abs(b), kq) +
                "\\\\\n"
                r"Chú ý phải bình phương \textbf{trước} rồi mới nhân với "
                r"hệ số.")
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
        chieu = "đồng biến" if tang else "nghịch biến"
        nguoc = "nghịch biến" if tang else "đồng biến"
        dung = (r"Hàm số %s trên khoảng $\left(%d;\ %d\right)$"
                % (chieu, x1, x2))
        nhieu = [r"Hàm số %s trên khoảng $\left(%d;\ %d\right)$"
                 % (nguoc, x1, x2)]
        for j in range(len(diem) - 1):
            if j == i:
                continue
            (u1, v1), (u2, v2) = diem[j], diem[j + 1]
            sai_chieu = "nghịch biến" if v2 > v1 else "đồng biến"
            nhieu.append(r"Hàm số %s trên khoảng $\left(%d;\ %d\right)$"
                         % (sai_chieu, u1, u2))

        debai = (r"Cho đồ thị hàm số $y = f(x)$ như hình vẽ. Khẳng định nào "
                 r"sau đây \textbf{đúng}?")
        giai = (r"Trên một khoảng, hàm số \textbf{đồng biến} nếu đồ thị đi "
                r"\textbf{lên} từ trái sang phải, \textbf{nghịch biến} nếu "
                r"đồ thị đi \textbf{xuống}."
                "\\\\\n"
                r"Trên khoảng $\left(%d;\ %d\right)$, đồ thị đi từ điểm "
                r"$\left(%d;\ %d\right)$ tới điểm $\left(%d;\ %d\right)$: "
                r"giá trị $y$ %s từ $%d$ lên $%d$."
                % (x1, x2, x1, y1, x2, y2,
                   "tăng" if tang else "giảm", y1, y2) +
                "\\\\\n"
                r"Vậy hàm số %s trên khoảng $\left(%d;\ %d\right)$."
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
        debai = (r"Cho đồ thị hàm số $y = f(x)$ xác định trên đoạn "
                 r"$\left[%d;\ %d\right]$ như hình vẽ. Giá trị %s nhất của "
                 r"hàm số trên đoạn đó bằng bao nhiêu?"
                 % (min(xs), max(xs), "lớn" if hoi_lon else "nhỏ"))
        giai = (r"Giá trị lớn nhất (nhỏ nhất) của hàm số trên một đoạn là "
                r"tung độ của điểm \textbf{cao nhất} (thấp nhất) trên đồ "
                r"thị ứng với đoạn ấy."
                "\\\\\n"
                r"Nhìn đồ thị, điểm cao nhất có tung độ $%d$, điểm thấp "
                r"nhất có tung độ $%d$." % (lon, nho) +
                "\\\\\n"
                r"Vậy giá trị %s nhất bằng $%d$. Chú ý câu hỏi đòi "
                r"\textbf{giá trị} của hàm số (tung độ), không phải vị trí "
                r"$x$ mà tại đó hàm số đạt giá trị ấy."
                % ("lớn" if hoi_lon else "nhỏ", kq))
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
        debai = (r"Cho hàm số $y = %s$. Tìm giá trị lớn nhất của hàm số "
                 r"trên đoạn $\left[%d;\ %d\right]$."
                 % (_tam_thuc(a, b, c), xt, xp))
        dong = []
        for t, y in zip(cac_x, cac_y):
            dong.append(r"$f\left(%s\right) = %s$" % (_xx6(t), _xx6(y)))
        giai = (r"Đỉnh của parabol có hoành độ "
                r"$x_I = -\dfrac{b}{2a} = %s$." % _xx6(xi) +
                "\\\\\n" +
                (r"Hoành độ đỉnh \textbf{thuộc} đoạn nên phải xét cả đỉnh "
                 r"lẫn hai đầu mút."
                 if xt <= xi <= xp else
                 r"Hoành độ đỉnh \textbf{không thuộc} đoạn nên hàm số đơn "
                 r"điệu trên đoạn, chỉ cần xét hai đầu mút.") +
                "\\\\\n" + ", ".join(dong) + "." +
                "\\\\\n"
                r"Vậy giá trị lớn nhất bằng $%s$." % _xx6(kq))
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
        dung = r"$%s$ đồng" % "{:,}".format(kq).replace(",", "\\,")
        ung_vien = [tron * 1000 + tong_phut * them,
                    tron * 1000, vuot * them,
                    tron * 1000 + bao * them]
        nhieu = [r"$%s$ đồng" % "{:,}".format(x).replace(",", "\\,")
                 for x in _ba_nhieu6(kq, ung_vien,
                                     buoc=lambda t: kq + 1000 * t)]
        debai = (r"Một gói cước điện thoại có giá $%d$ nghìn đồng một tháng, "
                 r"được gọi miễn phí $%d$ phút; mỗi phút gọi vượt quá $%d$ "
                 r"phút phải trả thêm $%d$ đồng. Trong tháng, bạn An gọi hết "
                 r"$%d$ phút. Hỏi An phải trả bao nhiêu tiền cước?"
                 % (tron, bao, bao, them, tong_phut))
        giai = (r"Gọi $x$ là số phút gọi trong tháng, $y$ là số tiền cước "
                r"(đồng). Khi đó $y$ là hàm số bậc nhất trên từng khoảng:"
                "\\\\\n"
                r"$y = %d\,000$ nếu $0 \le x \le %d$;" % (tron, bao) +
                "\\\\\n"
                r"$y = %d\,000 + %d\left(x - %d\right)$ nếu $x > %d$."
                % (tron, them, bao, bao) +
                "\\\\\n"
                r"Vì $%d > %d$ nên dùng công thức thứ hai:" % (tong_phut, bao) +
                "\\\\\n"
                r"$y = %d\,000 + %d\cdot\left(%d - %d\right) = %d\,000 + "
                r"%d\cdot %d = %s$ (đồng)."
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

        debai = (r"Một gói cước điện thoại có giá $%d$ nghìn đồng một tháng "
                 r"và được gọi miễn phí $%d$ phút. Mỗi phút gọi vượt quá "
                 r"$%d$ phút phải trả thêm $%d$ đồng."
                 % (tron, bao, bao, them))

        hoi_a = (r"Gọi $x$ là số phút gọi trong tháng và $y$ là số tiền cước "
                 r"(đồng). Viết công thức của hàm số $y = f(x)$.")
        giai_a = (r"Nếu $0 \le x \le %d$ thì chỉ phải trả tiền gói: "
                  r"$y = %d\,000$." % (bao, tron) +
                  "\\\\\n"
                  r"Nếu $x > %d$ thì ngoài tiền gói còn phải trả cho $x - %d$ "
                  r"phút vượt: $y = %d\,000 + %d\left(x - %d\right)$."
                  % (bao, bao, tron, them, bao))

        hoi_b = r"Tính số tiền phải trả nếu tháng đó gọi $%d$ phút." % tong_phut
        giai_b = (r"Vì $%d > %d$ nên dùng công thức thứ hai:"
                  % (tong_phut, bao) +
                  "\\\\\n"
                  r"$y = %d\,000 + %d\left(%d - %d\right) = %s$ (đồng)."
                  % (tron, them, tong_phut, bao,
                     "{:,}".format(tien).replace(",", "\\,")))

        muc = tron * 1000 + 100 * them
        hoi_c = (r"Nếu tháng đó phải trả $%s$ đồng thì đã gọi bao nhiêu phút?"
                 % "{:,}".format(muc).replace(",", "\\,"))
        giai_c = (r"Số tiền lớn hơn $%d\,000$ đồng nên chắc chắn đã gọi quá "
                  r"$%d$ phút." % (tron, bao) +
                  "\\\\\n"
                  r"Giải $%d\,000 + %d\left(x - %d\right) = %s$:"
                  % (tron, them, bao,
                     "{:,}".format(muc).replace(",", "\\,")) +
                  "\\\\\n"
                  r"$%d\left(x - %d\right) = %s \Rightarrow x - %d = 100 "
                  r"\Rightarrow x = %d$ (phút)."
                  % (them, bao, "{:,}".format(100 * them).replace(",", "\\,"),
                     bao, bao + 100))

        ds_abcd = [(hoi_a, r"y = %d\,000 \text{ hoặc } %d\,000 + %d(x - %d)"
                    % (tron, tron, them, bao), giai_a),
                   (hoi_b, r"%s \text{ đồng}"
                    % "{:,}".format(tien).replace(",", "\\,"), giai_b),
                   (hoi_c, r"%d \text{ phút}" % (bao + 100), giai_c)]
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
    return (r"$y = \begin{cases} %s & \text{nếu } 0 \le %s \le %d \\ "
            r"%s + %d\left(%s - %d\right) & \text{nếu } %s > %d \end{cases}$"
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
    return (r"Một nhà mạng tính cước gọi điện theo ba mức: $%d$ phút đầu tiên giá $%s$ đồng/phút; "
            r"từ phút thứ $%d$ đến phút thứ $%d$ giá $%s$ đồng/phút; từ phút thứ $%d$ trở đi giá "
            r"$%s$ đồng/phút." % (a, _tien6(p1), a + 1, b, _tien6(p2), b + 1, _tien6(p3)))


def _ham_bac_thang(a, b, p1, p2, p3):
    f_a, f_b = a * p1, a * p1 + (b - a) * p2
    return (r"$y = \begin{cases} %d x & \text{nếu } 0 \le x \le %d \\ "
            r"%s + %d\left(x - %d\right) & \text{nếu } %d < x \le %d \\ "
            r"%s + %d\left(x - %d\right) & \text{nếu } x > %d \end{cases}$"
            % (p1, a, _tien6(f_a), p2, a, a, b, _tien6(f_b), p3, b, b))


def _de_hai_goi(T, B, c, d):
    return (r"Một nhà mạng có hai gói cước. Gói A: $%d$ nghìn đồng một tháng, được gọi miễn phí "
            r"$%d$ phút, mỗi phút vượt quá $%d$ phút trả thêm $%d$ đồng. Gói B: không mất cước "
            r"tháng, mỗi phút gọi trả $%s$ đồng." % (T, B, B, c, _tien6(d)))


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
    return (r"Gọi $x$ là số phút gọi trong tháng. Tiền gói A (đồng):" "\\\\\n"
            + _ham_goi_tron(T, B, c) + "\\\\\n"
            r"Tiền gói B: $y = %d x$." % d + "\\\\\n"
            r"$\bullet$ Nếu $0 \le x \le %d$: $%d x = %s \Leftrightarrow x = %s > %d$, loại." "\\\\\n"
            % (B, d, _tien6(T * 1000), _so_gon6(1000 * T, d), B)
            + r"$\bullet$ Nếu $x > %d$: $%d x = %s + %d\left(x - %d\right) \Leftrightarrow %d x = %s "
            r"\Leftrightarrow x = %d$ (thoả mãn)."
            % (B, d, _tien6(T * 1000), c, B, d - c, _tien6(1000 * T - c * B), x))


def _giai_bac_thang_tien(a, b, p1, p2, p3, x, y):
    return (r"Gọi $x$ là số phút gọi, $y$ là tiền cước (đồng). Ta có hàm số trên từng khoảng:"
            "\\\\\n" + _ham_bac_thang(a, b, p1, p2, p3) + "\\\\\n"
            r"Vì $%d > %d$ nên $y = %s + %d\cdot\left(%d - %d\right) = %s$ (đồng), tức là "
            r"$%s$ nghìn đồng."
            % (x, b, _tien6(a * p1 + (b - a) * p2), p3, x, b, _tien6(y), _nghin6(y)))


def _giai_bac_thang_phut(a, b, p1, p2, p3, x, y):
    f_a, f_b = a * p1, a * p1 + (b - a) * p2
    return (r"Gọi $x$ là số phút gọi, $y$ là tiền cước (đồng). Ta có hàm số trên từng khoảng:"
            "\\\\\n" + _ham_bac_thang(a, b, p1, p2, p3) + "\\\\\n"
            r"Gọi đủ $%d$ phút hết $%s$ đồng, gọi đủ $%d$ phút hết $%s$ đồng. Vì $%s > %s$ nên "
            r"$x > %d$:" "\\\\\n"
            r"$%s + %d\left(x - %d\right) = %s \Leftrightarrow x - %d = %d \Leftrightarrow x = %d$ (phút)."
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
        dap = r"$%d$ phút" % x
        nhieu = [r"$%d$ phút" % v for v in _ba_nhieu6(x, [vuot, M // c, (M // c) + B, x + 10],
                                                        buoc=lambda t: x + 10 * t)]
        debai = (r"Một gói cước điện thoại giá $%d$ nghìn đồng một tháng, được gọi miễn phí $%d$ "
                 r"phút; mỗi phút vượt quá $%d$ phút phải trả thêm $%d$ đồng. Tháng đó bạn An trả "
                 r"tất cả $%s$ đồng tiền cước. Tháng đó An đã gọi bao nhiêu phút?"
                 % (T, B, B, c, _tien6(M)))
        giai = (r"Gọi $x$ là số phút gọi, $y$ là tiền cước (đồng):" "\\\\\n" + _ham_goi_tron(T, B, c)
                + "\\\\\n"
                r"Vì $%s > %s$ nên An đã gọi quá $%d$ phút:" "\\\\\n"
                r"$%s + %d\left(x - %d\right) = %s \Leftrightarrow x - %d = %d \Leftrightarrow x = %d$."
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
        dap = r"$%d$ phút" % x
        sai = [round(1000 * T / d), round(1000 * T / (d - c)), round((1000 * T + c * B) / (d - c))]
        nhieu = [r"$%d$ phút" % v for v in _ba_nhieu6(x, sai, buoc=lambda t: x + 10 * t)]
        debai = _de_hai_goi(T, B, c, d) + r" Trong một tháng, gọi bao nhiêu phút thì số tiền phải trả theo hai gói bằng nhau?"
        cau += MC_SA_answer_text(debai, dap, nhieu, _giai_hai_goi(T, B, c, d, x), 0, 0, dang)
    return cau


def L10_C6_B15_VD092_MC_B_03(socau, dang=1):
    r"""Cước điện thoại (VDC): giá bậc thang 3 mức, tính tiền khi gọi vào mức thứ ba.

    CLAUDE THEM 01/10/2026 - co Lan duyet lai.
    """
    cau = ""
    for _ in range(socau):
        a, b, p1, p2, p3, x, y = _bo_bac_thang()
        dap = r"$%s$ nghìn đồng" % _nghin6(y)
        sai = [x * p3, x * p1, a * p1 + (x - a) * p2]
        nhieu = [r"$%s$ nghìn đồng" % _nghin6(v)
                 for v in _ba_nhieu6(y, sai, buoc=lambda t: y + 5000 * t)]
        debai = _de_bac_thang(a, b, p1, p2, p3) + r" Tháng đó bạn An gọi $%d$ phút. Số tiền cước An phải trả là" % x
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
        debai = (r"Một gói cước điện thoại giá $%d$ nghìn đồng một tháng, được gọi miễn phí $%d$ "
                 r"phút; mỗi phút vượt quá $%d$ phút phải trả thêm $%d$ đồng. Tháng đó bạn An trả "
                 r"tất cả $%s$ đồng tiền cước. Tính số phút An đã gọi trong tháng đó."
                 % (T, B, B, c, _tien6(M)))
        giai = (r"Gọi $x$ là số phút gọi, $y$ là tiền cước (đồng):" "\\\\\n" + _ham_goi_tron(T, B, c)
                + "\\\\\n"
                r"Vì $%s > %s$ nên An đã gọi quá $%d$ phút:" "\\\\\n"
                r"$%s + %d\left(x - %d\right) = %s \Leftrightarrow x = %d$."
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
        debai = _de_hai_goi(T, B, c, d) + r" Tính số phút gọi trong một tháng để số tiền phải trả theo hai gói bằng nhau."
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
        debai = (_de_bac_thang(a, b, p1, p2, p3) + r" Tháng đó bạn An gọi $%d$ phút. Tính số tiền cước "
                 r"An phải trả (đơn vị: nghìn đồng)." % x)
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
        hoi_a = (r"Gọi $x$ là số phút gọi trong tháng. Khi $x > %d$, viết công thức tính số tiền "
                 r"$y$ (đồng) phải trả theo gói A." % B)
        giai_a = (r"Khi $x > %d$, ngoài $%s$ đồng tiền gói còn phải trả cho $x - %d$ phút vượt, "
                  r"nên $y = %s + %d\left(x - %d\right) = %d x + %s$."
                  % (B, _tien6(T * 1000), B, _tien6(T * 1000), c, B, c, _tien6(T * 1000 - c * B)))
        hoi_b = r"Trong một tháng, gọi bao nhiêu phút thì số tiền phải trả theo hai gói bằng nhau?"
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
        hoi_a = (r"Gọi $x$ là số phút gọi trong tháng. Khi $%d < x \le %d$, viết công thức tính số "
                 r"tiền cước $y$ (đồng)." % (a, b))
        giai_a = (r"Khi $%d < x \le %d$: $%d$ phút đầu hết $%d\cdot %s = %s$ đồng, $x - %d$ phút còn lại "
                  r"giá $%s$ đồng/phút, nên $y = %s + %d\left(x - %d\right) = %d x + %s$."
                  % (a, b, a, a, _tien6(p1), _tien6(a * p1), a, _tien6(p2), _tien6(a * p1), p2, a,
                     p2, _tien6(a * (p1 - p2))))
        hoi_b = r"Tháng đó bạn An trả $%s$ đồng tiền cước. Tính số phút An đã gọi." % _tien6(y)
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
        dung = (r"$I\left(%s;\ %s\right)$, trục đối xứng $x = %s$"
                % (_xx6(xi), _xx6(yi), _xx6(xi)))
        nhieu = [r"$I\left(%s;\ %s\right)$, trục đối xứng $x = %s$"
                 % (_xx6(-xi), _xx6(yi), _xx6(-xi)),
                 r"$I\left(%s;\ %s\right)$, trục đối xứng $x = %s$"
                 % (_xx6(yi), _xx6(xi), _xx6(yi)),
                 r"$I\left(%s;\ %s\right)$, trục đối xứng $y = %s$"
                 % (_xx6(xi), _xx6(yi), _xx6(yi)),
                 r"$I\left(%s;\ %s\right)$, trục đối xứng $x = %s$"
                 % (_xx6(xi), _xx6(-yi), _xx6(xi))]
        debai = (r"Cho hàm số $y = %s$. Toạ độ đỉnh $I$ và trục đối xứng của "
                 r"parabol là" % _tam_thuc(a, b, c))
        giai = (r"Parabol $y = ax^2 + bx + c$ có đỉnh "
                r"$I\left(-\dfrac{b}{2a};\ -\dfrac{\Delta}{4a}\right)$ và "
                r"trục đối xứng là đường thẳng $x = -\dfrac{b}{2a}$."
                "\\\\\n"
                r"$x_I = -\dfrac{%d}{2\cdot %d} = %s$."
                % (b, a, _xx6(xi)) +
                "\\\\\n"
                r"$y_I = f\left(%s\right) = %s$." % (_xx6(xi), _xx6(yi)) +
                "\\\\\n"
                r"Vậy $I\left(%s;\ %s\right)$ và trục đối xứng là "
                r"$x = %s$ - một đường thẳng \textbf{đứng}."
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
        debai = (r"Cho hàm số $y = %s$. Tìm hoành độ đỉnh của parabol."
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
        nhieu = [_bang([-v for v in cac_y]),
                 _bang([a * t + b for t in cac_x]),
                 _bang([v + 1 for v in cac_y])]
        debai = (r"Cho hàm số $y = %s$. Bảng giá trị nào sau đây là "
                 r"\textbf{đúng}?" % _tam_thuc(a, b, c))
        dong = ["$f\\left(%d\\right) = %s$" % (t, _xx6(y))
                for t, y in zip(cac_x, cac_y)]
        giai = (r"Thay lần lượt từng giá trị của $x$ vào công thức "
                r"$y = %s$:" % _tam_thuc(a, b, c) +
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
            dung = (r"Hàm số nghịch biến trên $\left(-\infty;\ %s\right)$ và "
                    r"đồng biến trên $\left(%s;\ +\infty\right)$"
                    % (_xx6(xi), _xx6(xi)))
            nhieu = [r"Hàm số đồng biến trên $\left(-\infty;\ %s\right)$ và "
                     r"nghịch biến trên $\left(%s;\ +\infty\right)$"
                     % (_xx6(xi), _xx6(xi)),
                     r"Hàm số đồng biến trên toàn bộ $\mathbb{R}$",
                     r"Hàm số nghịch biến trên toàn bộ $\mathbb{R}$",
                     r"Hàm số đồng biến trên $\left(-\infty;\ %s\right)$ và "
                     r"nghịch biến trên $\left(%s;\ +\infty\right)$"
                     % (_xx6(yi), _xx6(yi))]
            ly_do = (r"Vì $a = %d > 0$ nên parabol quay bề lõm lên trên: hàm "
                     r"số nghịch biến trước đỉnh rồi đồng biến sau đỉnh." % a)
        else:
            dung = (r"Hàm số đồng biến trên $\left(-\infty;\ %s\right)$ và "
                    r"nghịch biến trên $\left(%s;\ +\infty\right)$"
                    % (_xx6(xi), _xx6(xi)))
            nhieu = [r"Hàm số nghịch biến trên $\left(-\infty;\ %s\right)$ và "
                     r"đồng biến trên $\left(%s;\ +\infty\right)$"
                     % (_xx6(xi), _xx6(xi)),
                     r"Hàm số đồng biến trên toàn bộ $\mathbb{R}$",
                     r"Hàm số nghịch biến trên toàn bộ $\mathbb{R}$",
                     r"Hàm số nghịch biến trên $\left(-\infty;\ %s\right)$ và "
                     r"đồng biến trên $\left(%s;\ +\infty\right)$"
                     % (_xx6(yi), _xx6(yi))]
            ly_do = (r"Vì $a = %d < 0$ nên parabol quay bề lõm xuống dưới: "
                     r"hàm số đồng biến trước đỉnh rồi nghịch biến sau đỉnh."
                     % a)

        hinh = _hinh_bang_bien_thien(a, b, c)
        debai = (r"Cho hàm số $y = %s$ có bảng biến thiên như hình bên. "
                 r"Khẳng định nào sau đây \textbf{đúng}?" % _tam_thuc(a, b, c))
        giai = (r"Hoành độ đỉnh $x_I = -\dfrac{b}{2a} = %s$." % _xx6(xi) +
                "\\\\\n" + ly_do +
                "\\\\\n"
                r"Bảng biến thiên cho thấy hàm số đạt giá trị %s nhất bằng "
                r"$%s$ tại $x = %s$."
                % ("nhỏ" if a > 0 else "lớn", _xx6(yi), _xx6(xi)))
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
        debai = (r"Parabol trong hình bên là đồ thị của hàm số nào sau đây?")
        giai = (r"Nhìn hình: bề lõm quay %s nên $a %s 0$; parabol cắt trục "
                r"hoành tại hai điểm có hoành độ $%s$ và $%s$."
                % ("lên trên" if a > 0 else "xuống dưới",
                   ">" if a > 0 else "<", _xx6(x1), _xx6(x2)) +
                "\\\\\n"
                r"Đỉnh có hoành độ $x_I = \dfrac{%s + %s}{2} = %s$ - đúng là "
                r"trung điểm của hai nghiệm."
                % (_xx6(x1), _xx6(x2), _xx6(xi)) +
                "\\\\\n"
                r"Thử hàm số $y = %s$: $-\dfrac{b}{2a} = %s$ và "
                r"$f\left(%s\right) = %s$, khớp với đồ thị."
                % (_tam_thuc(a, b, c), _xx6(xi), _xx6(x1), _xx6(0)) +
                "\\\\\n"
                r"Vậy đồ thị là của hàm số $y = %s$." % _tam_thuc(a, b, c))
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
        cuc = "nhỏ" if a > 0 else "lớn"
        dung = (r"Hàm số đạt giá trị %s nhất bằng $%s$ tại $x = %s$"
                % (cuc, _xx6(yi), _xx6(xi)))
        nhieu = [r"Hàm số đạt giá trị %s nhất bằng $%s$ tại $x = %s$"
                 % ("lớn" if a > 0 else "nhỏ", _xx6(yi), _xx6(xi)),
                 r"Hàm số đạt giá trị %s nhất bằng $%s$ tại $x = %s$"
                 % (cuc, _xx6(xi), _xx6(yi)),
                 r"Hàm số không có giá trị %s nhất" % cuc,
                 r"Hàm số đạt giá trị %s nhất bằng $%s$ tại $x = %s$"
                 % (cuc, _xx6(yi), _xx6(x1))]
        debai = (r"Cho đồ thị hàm số $y = %s$ như hình bên. Khẳng định nào "
                 r"sau đây \textbf{đúng}?" % _tam_thuc(a, b, c))
        giai = (r"Hệ số $a = %d %s 0$ nên bề lõm quay %s, do đó hàm số đạt "
                r"giá trị %s nhất tại \textbf{đỉnh}."
                % (a, ">" if a > 0 else "<",
                   "lên trên" if a > 0 else "xuống dưới", cuc) +
                "\\\\\n"
                r"Đỉnh $I\left(%s;\ %s\right)$, trong đó $%s$ là "
                r"\textbf{vị trí} $x$ còn $%s$ là \textbf{giá trị} của hàm "
                r"số." % (_xx6(xi), _xx6(yi), _xx6(xi), _xx6(yi)) +
                "\\\\\n"
                r"Vậy hàm số đạt giá trị %s nhất bằng $%s$ tại $x = %s$."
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
        debai = (r"Một chiếc cổng có dạng parabol, chân cổng rộng $%d$ m và "
                 r"đỉnh cổng cao $%d$ m so với mặt đất. Tính chiều cao của "
                 r"cổng tại điểm cách chân cổng bên trái $%d$ m."
                 % (L, h, x0))
        giai = (r"Chọn hệ trục $Oxy$ với gốc $O$ tại chân cổng bên trái, "
                r"trục $Ox$ dọc mặt đất."
                "\\\\\n"
                r"Cổng đi qua $O\left(0;\ 0\right)$ và $A\left(%d;\ 0\right)$ "
                r"nên có dạng $y = ax\left(x - %d\right)$." % (L, L) +
                "\\\\\n"
                r"Đỉnh ở chính giữa, tại $x = %s$, và cao $%d$ m:"
                % (_xx6(L / 2.0), h) +
                "\\\\\n"
                r"$a\cdot %s\cdot\left(%s - %d\right) = %d \Rightarrow "
                r"a = %s$."
                % (_xx6(L / 2.0), _xx6(L / 2.0), L, h,
                   _xx6(-4.0 * h / (L * L), 4)) +
                "\\\\\n"
                r"Tại $x = %d$: $y = %s\cdot %d\cdot\left(%d - %d\right) "
                r"= %s$ (m)."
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

        debai = (r"Một chiếc cổng trường có dạng parabol, chân cổng rộng "
                 r"$%d$ m và đỉnh cổng cao $%d$ m so với mặt đất. Chọn hệ "
                 r"trục $Oxy$ với gốc $O$ tại chân cổng bên trái và trục "
                 r"$Ox$ nằm dọc mặt đất." % (L, h))

        hoi_a = r"Viết công thức hàm số biểu diễn hình dạng chiếc cổng."
        giai_a = (r"Cổng cắt trục hoành tại $x = 0$ và $x = %d$ nên có dạng "
                  r"$y = ax\left(x - %d\right)$." % (L, L) +
                  "\\\\\n"
                  r"Đỉnh ở giữa, tại $x = %s$, cao $%d$ m nên"
                  % (_xx6(L / 2.0), h) +
                  "\\\\\n"
                  r"$a\cdot %s\cdot\left(%s - %d\right) = %d "
                  r"\Rightarrow a = %s$."
                  % (_xx6(L / 2.0), _xx6(L / 2.0), L, h, _xx6(a, 4)) +
                  "\\\\\n"
                  r"Vậy $y = %s\,x\left(x - %d\right)$." % (_xx6(a, 4), L))

        hoi_b = (r"Tính chiều cao của cổng tại điểm cách chân cổng bên trái "
                 r"$%d$ m." % x0)
        giai_b = (r"Thay $x = %d$: $y = %s\cdot %d\cdot\left(%d - %d\right) "
                  r"= %s$ (m)." % (x0, _xx6(a, 4), x0, x0, L, _xx6(y0)))

        cao_xe = 3
        # nửa bề rộng nơi cổng còn cao hơn cao_xe
        delta = math.sqrt(max(h * h - h * cao_xe * 1.0, 0))
        hoi_c = (r"Một chiếc xe tải cao $%d$ m có thể đi qua cổng được "
                 r"không? Giải thích." % cao_xe)
        giai_c = (r"Đỉnh cổng cao $%d$ m $> %d$ m nên ở giữa cổng xe đi lọt."
                  % (h, cao_xe) +
                  "\\\\\n"
                  r"Giải $y = %d$ để tìm hai mép của phần cổng cao hơn "
                  r"$%d$ m:" % (cao_xe, cao_xe) +
                  "\\\\\n"
                  r"$%s\,x\left(x - %d\right) = %d$." % (_xx6(a, 4), L,
                                                         cao_xe) +
                  "\\\\\n"
                  r"Giải phương trình bậc hai này được hai nghiệm; khoảng "
                  r"giữa hai nghiệm chính là bề rộng mà xe cao $%d$ m đi "
                  r"lọt. Nếu bề rộng ấy lớn hơn bề ngang của xe thì xe qua "
                  r"được." % cao_xe +
                  "\\\\\n"
                  r"Vì đỉnh cổng cao $%d$ m nên với xe cao $%d$ m, câu trả "
                  r"lời là \textbf{có}, miễn là xe đi vào giữa cổng."
                  % (h, cao_xe))

        ds_abcd = [(hoi_a, r"y = %s\,x(x - %d)" % (_xx6(a, 4), L), giai_a),
                   (hoi_b, r"%s\ \text{m}" % _xx6(y0), giai_b),
                   (hoi_c, r"\text{Có}", giai_c)]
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
        debai = (r"Trong các biểu thức sau, biểu thức nào là \textbf{tam "
                 r"thức bậc hai}?")
        giai = (r"Tam thức bậc hai (một ẩn) là biểu thức có dạng "
                r"$f(x) = ax^2 + bx + c$ với $a \ne 0$."
                "\\\\\n"
                r"Chỉ $f(x) = %s$ có đúng dạng ấy với $a = %d \ne 0$."
                % (_tam_thuc(a, b, c), a) +
                "\\\\\n"
                r"Các biểu thức còn lại: một cái bậc nhất, một cái bậc ba, "
                r"một cái có ẩn ở mẫu, một cái là hằng số - đều không phải "
                r"tam thức bậc hai.")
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
        dung = (r"$f(x) %s 0$ khi $x \in \left(%s;\ %s\right)$ và "
                r"$f(x) %s 0$ khi $x$ ở ngoài đoạn $\left[%s;\ %s\right]$"
                % (trong, _xx6(x1), _xx6(x2), ngoai, _xx6(x1), _xx6(x2)))
        nhieu = [r"$f(x) %s 0$ khi $x \in \left(%s;\ %s\right)$ và "
                 r"$f(x) %s 0$ khi $x$ ở ngoài đoạn $\left[%s;\ %s\right]$"
                 % (ngoai, _xx6(x1), _xx6(x2), trong, _xx6(x1), _xx6(x2)),
                 r"$f(x) %s 0$ với mọi $x \in \mathbb{R}$" % ngoai,
                 r"$f(x) %s 0$ với mọi $x \in \mathbb{R}$" % trong,
                 r"$f(x) %s 0$ khi $x \in \left(%s;\ %s\right)$"
                 % (trong, _xx6(x2), _xx6(x1))]
        debai = (r"Cho tam thức bậc hai $f(x) = %s$ có bảng xét dấu như hình "
                 r"bên. Khẳng định nào sau đây \textbf{đúng}?"
                 % _tam_thuc(a, b, c))
        giai = (r"Giải $f(x) = 0$ được hai nghiệm phân biệt $x_1 = %s$ và "
                r"$x_2 = %s$." % (_xx6(x1), _xx6(x2)) +
                "\\\\\n"
                r"Quy tắc dấu tam thức bậc hai có hai nghiệm phân biệt: "
                r"$f(x)$ cùng dấu với hệ số $a$ ở \textbf{ngoài} khoảng hai "
                r"nghiệm, và trái dấu với $a$ ở \textbf{trong} khoảng hai "
                r"nghiệm."
                "\\\\\n"
                r"Ở đây $a = %d %s 0$ nên $f(x) %s 0$ khi "
                r"$x \in \left(%s;\ %s\right)$ và $f(x) %s 0$ khi "
                r"$x < %s$ hoặc $x > %s$."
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
        debai = (r"Tìm tập nghiệm $S$ của bất phương trình "
                 r"$%s %s 0$." % (_tam_thuc(a, b, c), dau))
        giai = (r"Tam thức $f(x) = %s$ có hai nghiệm $x_1 = %s$, "
                r"$x_2 = %s$ và $a = %d %s 0$."
                % (_tam_thuc(a, b, c), _xx6(x1), _xx6(x2), a,
                   ">" if a > 0 else "<") +
                "\\\\\n"
                r"$f(x)$ %s dấu với $a$ trong khoảng hai nghiệm, %s dấu với "
                r"$a$ ngoài khoảng hai nghiệm." % ("trái", "cùng") +
                "\\\\\n" +
                (r"Bất phương trình đòi $f(x) %s 0$, tức là lấy phần "
                 r"\textbf{trong} khoảng hai nghiệm." % dau
                 if trong_khoang else
                 r"Bất phương trình đòi $f(x) %s 0$, tức là lấy phần "
                 r"\textbf{ngoài} khoảng hai nghiệm." % dau) +
                "\\\\\n" +
                (r"Dấu %s là dấu \textbf{ngặt} nên hai nghiệm KHÔNG thuộc "
                 r"tập nghiệm." % dau if mo else
                 r"Dấu %s cho phép lấy dấu bằng nên hai nghiệm THUỘC tập "
                 r"nghiệm." % dau) +
                "\\\\\n"
                r"Vậy $%s$." % S)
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
        debai = (r"Bất phương trình $%s %s 0$ có bao nhiêu nghiệm "
                 r"\textbf{nguyên}?" % (_tam_thuc(a, b, c), dau))
        giai = (r"Tam thức có hai nghiệm $x_1 = %s$, $x_2 = %s$ và "
                r"$a = %d > 0$." % (_xx6(x1), _xx6(x2), a) +
                "\\\\\n"
                r"Vì $a > 0$ nên $f(x) %s 0$ ở \textbf{trong} khoảng hai "
                r"nghiệm: $S = %s$." % (dau, S) +
                "\\\\\n"
                r"Các số nguyên thuộc $S$ là: %s."
                % (", ".join("$%d$" % t for t in cac) if cac else "không có") +
                "\\\\\n"
                r"Vậy có $%d$ nghiệm nguyên." % kq)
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
        debai = (r"Cho đồ thị hàm số $y = f(x) = %s$ như hình bên. Tìm tập "
                 r"nghiệm của bất phương trình $f(x) %s 0$."
                 % (_tam_thuc(a, b, c), dau))
        giai = (r"$f(x) %s 0$ nghĩa là đồ thị nằm \textbf{phía %s} trục "
                r"hoành." % (dau, "trên" if tren else "dưới") +
                "\\\\\n"
                r"Đồ thị cắt trục hoành tại $x = %s$ và $x = %s$."
                % (_xx6(x1), _xx6(x2)) +
                "\\\\\n" +
                (r"Nhìn hình, phần đồ thị nằm phía %s trục hoành ứng với "
                 r"$x$ \textbf{trong} khoảng hai nghiệm."
                 % ("trên" if tren else "dưới") if trong_khoang else
                 r"Nhìn hình, phần đồ thị nằm phía %s trục hoành ứng với "
                 r"$x$ \textbf{ngoài} khoảng hai nghiệm."
                 % ("trên" if tren else "dưới")) +
                "\\\\\n"
                r"Dấu ngặt nên không lấy hai nghiệm. Vậy $S = %s$." % S)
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
        dung = r"$%s$ giây" % _xx6(khoang)
        nhieu = [r"$%s$ giây" % x for x in _ba_nhieu6(
            _xx6(khoang), [_xx6(t1), _xx6(t2), _xx6(t1 + t2),
                           _xx6(v0 / 5.0)],
            buoc=lambda t: _xx6(khoang + t))]
        debai = (r"Một quả bóng được ném thẳng đứng lên cao với vận tốc ban "
                 r"đầu $%d$ m/s. Độ cao của bóng (tính bằng mét) sau $t$ "
                 r"giây là $h(t) = -5t^2 + %dt$. Hỏi bóng ở độ cao lớn hơn "
                 r"$%d$ m trong khoảng thời gian bao lâu?" % (v0, v0, h))
        giai = (r"Yêu cầu dẫn tới bất phương trình $h(t) > %d$:" % h +
                "\\\\\n"
                r"$-5t^2 + %dt > %d \Leftrightarrow -5t^2 + %dt - %d > 0$."
                % (v0, h, v0, h) +
                "\\\\\n"
                r"Tam thức $-5t^2 + %dt - %d$ có hai nghiệm $t_1 = %d$ và "
                r"$t_2 = %d$." % (v0, h, t1, t2) +
                "\\\\\n"
                r"Hệ số $a = -5 < 0$ nên tam thức \textbf{dương} ở trong "
                r"khoảng hai nghiệm:"
                "\\\\\n"
                r"$t \in \left(%d;\ %d\right)$." % (t1, t2) +
                "\\\\\n"
                r"Vậy bóng ở độ cao lớn hơn $%d$ m trong $%d - %d = %s$ giây."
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

        debai = (r"Một quả bóng được ném thẳng đứng lên cao với vận tốc ban "
                 r"đầu $%d$ m/s. Độ cao của bóng (mét) sau $t$ giây là "
                 r"$h(t) = -5t^2 + %dt$." % (v0, v0))

        hoi_a = r"Tính độ cao lớn nhất mà bóng đạt được."
        giai_a = (r"$h(t)$ là hàm số bậc hai với $a = -5 < 0$ nên đạt giá "
                  r"trị lớn nhất tại đỉnh."
                  "\\\\\n"
                  r"$t = -\dfrac{b}{2a} = -\dfrac{%d}{2\cdot\left(-5\right)} "
                  r"= %s$ (giây)." % (v0, _xx6(t_dinh)) +
                  "\\\\\n"
                  r"$h\left(%s\right) = %s$ (m)."
                  % (_xx6(t_dinh), _xx6(h_max)))

        hoi_b = r"Sau bao lâu thì bóng chạm đất?"
        giai_b = (r"Bóng chạm đất khi $h(t) = 0$:"
                  "\\\\\n"
                  r"$-5t^2 + %dt = 0 \Leftrightarrow "
                  r"t\left(-5t + %d\right) = 0$." % (v0, v0) +
                  "\\\\\n"
                  r"$t = 0$ (lúc ném) hoặc $t = %s$ (giây)."
                  % _xx6(v0 / 5.0) +
                  "\\\\\n"
                  r"Vậy sau $%s$ giây thì bóng chạm đất."
                  % _xx6(v0 / 5.0))

        hoi_c = (r"Tìm khoảng thời gian bóng ở độ cao lớn hơn $%d$ m." % h)
        giai_c = (r"$h(t) > %d \Leftrightarrow -5t^2 + %dt - %d > 0$."
                  % (h, v0, h) +
                  "\\\\\n"
                  r"Tam thức có hai nghiệm $t = %d$ và $t = %d$; hệ số "
                  r"$a = -5 < 0$ nên tam thức dương ở \textbf{trong} khoảng "
                  r"hai nghiệm." % (t1, t2) +
                  "\\\\\n"
                  r"Vậy $t \in \left(%d;\ %d\right)$, tức là trong $%d$ giây."
                  % (t1, t2, t2 - t1))

        ds_abcd = [(hoi_a, r"%s\ \text{m}" % _xx6(h_max), giai_a),
                   (hoi_b, r"%s\ \text{giây}" % _xx6(v0 / 5.0), giai_b),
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
        debai = (r"Giải phương trình $\sqrt{%s} = \sqrt{%s}$."
                 % (_tam_thuc(a, b, c), ve_phai))
        giai = (r"Hai căn bậc hai bằng nhau khi và chỉ khi hai biểu thức "
                r"dưới căn bằng nhau \textbf{và} cùng không âm:"
                "\\\\\n"
                r"$\sqrt{f(x)} = \sqrt{g(x)} \Leftrightarrow "
                r"\begin{cases} g(x) \ge 0 \\ f(x) = g(x) \end{cases}$"
                "\\\\\n"
                r"Phương trình $f(x) = g(x)$:"
                "\\\\\n"
                r"$%s = %s \Leftrightarrow x^2 %s %dx %s %d = 0$."
                % (_tam_thuc(a, b, c), ve_phai,
                   "+" if (b - d) >= 0 else "-", abs(b - d),
                   "+" if (c - e) >= 0 else "-", abs(c - e)) +
                "\\\\\n"
                r"Nghiệm: %s." % ", ".join("$x = %d$" % x for x in hq) +
                "\\\\\n"
                r"Thử lại điều kiện $%s \ge 0$:" % ve_phai +
                "\\\\\n" +
                "; ".join(r"$x = %d$ cho $%d$ nên %s"
                          % (x, d * x + e,
                             "\\textbf{nhận}" if d * x + e >= 0
                             else "\\textbf{loại}")
                          for x in hq) + "." +
                "\\\\\n"
                r"Vậy $S = \left\{%s\right\}$."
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
        debai = (r"Tính tổng tất cả các nghiệm của phương trình "
                 r"$\sqrt{%s} = \sqrt{%s}$." % (_tam_thuc(a, b, c), ve_phai))
        giai = (r"Bình phương hai vế và giải phương trình bậc hai được "
                r"%s." % ", ".join("$x = %d$" % x for x in hq) +
                "\\\\\n"
                r"Thử lại điều kiện $%s \ge 0$ thì chỉ giữ được %s."
                % (ve_phai, ", ".join("$x = %d$" % x for x in nghiem)) +
                "\\\\\n"
                r"Vậy tổng các nghiệm bằng $%d$." % kq)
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
        debai = (r"Giải phương trình $\sqrt{%s} = %s$."
                 % (_tam_thuc(a, b, c), ve_phai))
        giai = (r"Căn bậc hai luôn không âm nên vế phải cũng phải không âm:"
                "\\\\\n"
                r"$\sqrt{f(x)} = g(x) \Leftrightarrow "
                r"\begin{cases} g(x) \ge 0 \\ f(x) = \left[g(x)\right]^2 "
                r"\end{cases}$"
                "\\\\\n"
                r"Bình phương hai vế: $%s = \left(%s\right)^2$, thu gọn "
                r"được phương trình bậc hai với nghiệm %s."
                % (_tam_thuc(a, b, c), ve_phai,
                   " và ".join("$x = %d$" % x for x in hq)) +
                "\\\\\n"
                r"Thử lại điều kiện $%s \ge 0$:" % ve_phai +
                "\\\\\n" +
                "; ".join(r"$x = %d$ cho vế phải bằng $%d$ nên %s"
                          % (x, d * x + e,
                             "\\textbf{nhận}" if d * x + e >= 0
                             else "\\textbf{loại}")
                          for x in hq) + "." +
                "\\\\\n"
                r"Vậy $S = \left\{%s\right\}$."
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
        debai = (r"Phương trình $\sqrt{%s} = %s$ có bao nhiêu nghiệm?"
                 % (_tam_thuc(a, b, c), ve_phai))
        giai = (r"Bình phương hai vế được phương trình hệ quả với nghiệm "
                r"%s." % " và ".join("$x = %d$" % x for x in hq) +
                "\\\\\n"
                r"Nhưng phải có $%s \ge 0$ thì căn mới bằng vế phải:"
                % ve_phai +
                "\\\\\n" +
                "; ".join(r"$x = %d \Rightarrow %d$ nên %s"
                          % (x, d * x + e,
                             "\\textbf{nhận}" if d * x + e >= 0
                             else "\\textbf{loại}")
                          for x in hq) + "." +
                "\\\\\n"
                r"Vậy phương trình có $%d$ nghiệm." % kq)
        nhieu = _ba_nhieu6(kq, [len(hq), 0, kq + 2],
                           buoc=lambda t: kq + t)
        cau += MC_SA_answer_const(debai, kq, nhieu, giai, 0, 0, 2)
    return cau


# =====================================================================
# CÂU ĐÚNG/SAI - bốn ý phải TĂNG DẦN mức độ NB, TH, VD, VDC
# =====================================================================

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
        cuc = "nhỏ" if a > 0 else "lớn"
        ngc = "lớn" if a > 0 else "nhỏ"
        lom = "lên trên" if a > 0 else "xuống dưới"
        lom_sai = "xuống dưới" if a > 0 else "lên trên"
        dau_a = ">" if a > 0 else "<"
        bien = "đồng biến" if a > 0 else "nghịch biến"
        bien_sai = "nghịch biến" if a > 0 else "đồng biến"
        d_ab = x2 - x1                              # AB
        dien_tich = d_ab * abs(yi_n) // 2           # diện tích tam giác IAB (nguyên)
        tong = x1 + x2
        tong_sai = -tong if tong != 0 else 1
        c_sai = a if a != c else c + 1
        f1 = a + b + c
        f1_sai = a + b - c if c != 0 else f1 + 1
        fm1 = a - b + c
        fm1_sai = f1 if b != 0 else fm1 + 1       # b != 0 thì a+b+c khác a-b+c
        debai = (r"Cho hàm số $y = f(x) = %s$." % _tam_thuc(a, b, c))

        # a) NB - nhắc lại tính chất, công thức
        ya_dung = [
            (r"{\True Tập xác định của hàm số là $\mathbb{R}$}",
             r"Đúng. Hàm số bậc hai là đa thức nên xác định với mọi số thực $x$."),
            (r"{\True Đồ thị của hàm số là một đường parabol}",
             r"Đúng. Đồ thị của hàm số bậc hai $y = ax^2 + bx + c$ $(a \ne 0)$ "
             r"là một parabol."),
            (r"{\True Đồ thị của hàm số có bề lõm quay %s}" % lom,
             r"Đúng. Hệ số $a = %d %s 0$ nên bề lõm của parabol quay %s."
             % (a, dau_a, lom)),
            (r"{\True Đồ thị của hàm số nhận đường thẳng $x = -\dfrac{b}{2a}$ "
             r"làm trục đối xứng}",
             r"Đúng. Đây là phương trình trục đối xứng của parabol "
             r"$y = ax^2 + bx + c$."),
            (r"{\True Đây là hàm số bậc hai}",
             r"Đúng. Hàm số có dạng $y = ax^2 + bx + c$ với $a = %d \ne 0$." % a),
        ]
        ya_sai = [
            (r"{Đây là hàm số bậc nhất}",
             r"Sai. Hàm số chứa $x^2$ với hệ số $a = %d \ne 0$ nên là hàm số "
             r"bậc hai." % a),
            (r"{Tập xác định của hàm số là $\mathbb{R}\setminus\left\{0\right\}$}",
             r"Sai. Không có mẫu và không có căn nên không loại giá trị nào; "
             r"tập xác định là $\mathbb{R}$."),
            (r"{Đồ thị của hàm số là một đường thẳng}",
             r"Sai. Vì $a = %d \ne 0$ nên đây là hàm số bậc hai, đồ thị là "
             r"parabol chứ không phải đường thẳng." % a),
            (r"{Đồ thị của hàm số có bề lõm quay %s}" % lom_sai,
             r"Sai. Vì $a = %d %s 0$ nên bề lõm quay %s, không phải %s."
             % (a, dau_a, lom, lom_sai)),
        ]
        if b != 0:
            ya_sai.append(
                (r"{Đồ thị của hàm số nhận đường thẳng $x = \dfrac{b}{2a}$ "
                 r"làm trục đối xứng}",
                 r"Sai. Trục đối xứng là $x = -\dfrac{b}{2a}$ (có dấu trừ)."))
        else:
            ya_sai.append(
                (r"{Đồ thị của hàm số nhận trục hoành làm trục đối xứng}",
                 r"Sai. Parabol nhận đường thẳng $x = -\dfrac{b}{2a}$ làm "
                 r"trục đối xứng, không phải trục hoành."))

        # b) TH - thay số vào đúng một công thức
        yb_dung = [
            (r"{\True Đỉnh của parabol là $I\left(%s;\ %s\right)$}"
             % (_xx6(xi), _xx6(yi)),
             r"Đúng. $x_I = -\dfrac{b}{2a} = -\dfrac{%d}{2\cdot %d} = %s$ và "
             r"$y_I = f\left(%s\right) = %s$."
             % (b, a, _xx6(xi), _xx6(xi), _xx6(yi))),
            (r"{\True Trục đối xứng của đồ thị là đường thẳng $x = %s$}"
             % _xx6(xi),
             r"Đúng. Trục đối xứng đi qua đỉnh: $x = -\dfrac{b}{2a} = %s$."
             % _xx6(xi)),
            (r"{\True Đồ thị cắt trục tung tại điểm $\left(0;\ %d\right)$}" % c,
             r"Đúng. Cho $x = 0$ được $y = f(0) = %d$." % c),
            (r"{\True Điểm $M\left(1;\ %d\right)$ thuộc đồ thị của hàm số}" % f1,
             r"Đúng. $f(1) = a + b + c = %d$." % f1),
            (r"{\True Giá trị của hàm số tại $x = -1$ bằng $%d$}" % fm1,
             r"Đúng. $f(-1) = a - b + c = %d$." % fm1),
        ]
        yb_sai = [
            ((r"{Đỉnh của parabol là $I\left(%s;\ %s\right)$}"
              % (_xx6(yi), _xx6(xi))) if xi_n != yi_n else
             (r"{Đỉnh của parabol là $I\left(%s;\ %s\right)$}"
              % (_xx6(xi), _xx6(yi + 1))),
             (r"Sai. Hai toạ độ bị viết ngược: đỉnh là "
              r"$I\left(%s;\ %s\right)$." % (_xx6(xi), _xx6(yi)))
             if xi_n != yi_n else
             (r"Sai. Tung độ đỉnh là $y_I = f\left(%s\right) = %s$."
              % (_xx6(xi), _xx6(yi)))),
            ((r"{Trục đối xứng của đồ thị là đường thẳng $x = %s$}" % _xx6(-xi))
             if xi_n != 0 else
             r"{Trục đối xứng của đồ thị là trục hoành}",
             (r"Sai. Trục đối xứng là $x = -\dfrac{b}{2a} = %s$, không đổi dấu."
              % _xx6(xi)) if xi_n != 0 else
             r"Sai. Trục đối xứng là $x = -\dfrac{b}{2a} = 0$, tức trục tung."),
            (r"{Đồ thị cắt trục tung tại điểm $\left(0;\ %d\right)$}" % c_sai,
             r"Sai. Cho $x = 0$ được $y = f(0) = %d$, không phải $%d$."
             % (c, c_sai)),
            (r"{Điểm $M\left(1;\ %d\right)$ thuộc đồ thị của hàm số}" % f1_sai,
             r"Sai. $f(1) = a + b + c = %d$, không phải $%d$." % (f1, f1_sai)),
            (r"{Giá trị của hàm số tại $x = -1$ bằng $%d$}" % fm1_sai,
             r"Sai. $f(-1) = a - b + c = %d$, không phải $%d$." % (fm1, fm1_sai)),
        ]

        # c) VD - phải dùng đỉnh, chiều bề lõm
        yc_dung = [
            (r"{\True Hàm số đạt giá trị %s nhất bằng $%s$}" % (cuc, _xx6(yi)),
             r"Đúng. Vì $a = %d %s 0$ nên bề lõm quay %s, hàm số đạt giá trị "
             r"%s nhất tại đỉnh, bằng $y_I = %s$."
             % (a, dau_a, lom, cuc, _xx6(yi))),
            (r"{\True Hàm số %s trên khoảng $\left(%s;\ +\infty\right)$}"
             % (bien, _xx6(xi)),
             r"Đúng. Vì $a = %d %s 0$ nên hàm số %s trên khoảng "
             r"$\left(%s;\ +\infty\right)$ (bên phải đỉnh)."
             % (a, dau_a, bien, _xx6(xi))),
            (r"{\True Tập giá trị của hàm số là $%s$}"
             % (r"\left[%s;\ +\infty\right)" % _xx6(yi) if a > 0
                else r"\left(-\infty;\ %s\right]" % _xx6(yi)),
             r"Đúng. Hàm số đạt giá trị %s nhất bằng $%s$ tại đỉnh nên tập "
             r"giá trị là $%s$."
             % (cuc, _xx6(yi),
                r"\left[%s;\ +\infty\right)" % _xx6(yi) if a > 0
                else r"\left(-\infty;\ %s\right]" % _xx6(yi))),
            (r"{\True $f\left(%s\right) = f\left(%s\right)$}"
             % (_xx6(xi + 1), _xx6(xi - 1)),
             r"Đúng. Hai điểm $x = %s$ và $x = %s$ đối xứng nhau qua trục "
             r"đối xứng $x = %s$ nên $f$ nhận cùng một giá trị."
             % (_xx6(xi + 1), _xx6(xi - 1), _xx6(xi))),
            (r"{\True Với mọi $x$ ta có $f(x) %s %s$}"
             % (r"\ge" if a > 0 else r"\le", _xx6(yi)),
             r"Đúng. Hàm số đạt giá trị %s nhất bằng $%s$ nên $f(x) %s %s$ "
             r"với mọi $x$."
             % (cuc, _xx6(yi), r"\ge" if a > 0 else r"\le", _xx6(yi))),
        ]
        yc_sai = [
            (r"{Với mọi $x$ ta có $f(x) %s %s$}"
             % (r"\le" if a > 0 else r"\ge", _xx6(yi)),
             r"Sai. Vì $a = %d %s 0$ nên $f(x) %s %s$ với mọi $x$, bất đẳng "
             r"thức đã cho bị ngược." % (a, dau_a, r"\ge" if a > 0 else r"\le",
                                         _xx6(yi))),
            (r"{Hàm số đạt giá trị %s nhất bằng $%s$}" % (ngc, _xx6(yi)),
             r"Sai. Với $a = %d %s 0$ thì hàm số chỉ có giá trị %s nhất, "
             r"KHÔNG có giá trị %s nhất." % (a, dau_a, cuc, ngc)),
            (r"{Hàm số %s trên khoảng $\left(%s;\ +\infty\right)$}"
             % (bien_sai, _xx6(xi)),
             r"Sai. Vì $a = %d %s 0$ nên bên phải đỉnh hàm số %s, không phải "
             r"%s." % (a, dau_a, bien, bien_sai)),
            (r"{Tập giá trị của hàm số là $%s$}"
             % (r"\left(-\infty;\ %s\right]" % _xx6(yi) if a > 0
                else r"\left[%s;\ +\infty\right)" % _xx6(yi)),
             r"Sai. Với $a = %d %s 0$ hàm số chỉ có giá trị %s nhất bằng "
             r"$%s$ nên tập giá trị là $%s$."
             % (a, dau_a, cuc, _xx6(yi),
                r"\left[%s;\ +\infty\right)" % _xx6(yi) if a > 0
                else r"\left(-\infty;\ %s\right]" % _xx6(yi))),
            (r"{$f\left(%s\right) > f\left(%s\right)$}"
             % (_xx6(xi + 1), _xx6(xi - 1)),
             r"Sai. Hai điểm $x = %s$ và $x = %s$ đối xứng nhau qua trục đối "
             r"xứng $x = %s$ nên $f\left(%s\right) = f\left(%s\right)$."
             % (_xx6(xi + 1), _xx6(xi - 1), _xx6(xi),
                _xx6(xi + 1), _xx6(xi - 1))),
        ]

        # d) VDC - phải tự nghĩ cách, nhiều bước
        yd_dung = [
            (r"{\True Đồ thị hàm số cắt trục hoành tại hai điểm có hoành độ "
             r"$%s$ và $%s$}" % (_xx6(x1), _xx6(x2)),
             r"Đúng. Hoành độ giao điểm với trục hoành là nghiệm của $f(x) = 0$."
             "\\\\\n"
             r"Giải $%s = 0$ được $x = %s$ và $x = %s$."
             % (_tam_thuc(a, b, c), _xx6(x1), _xx6(x2)) +
             "\\\\\n"
             r"Kiểm lại: trung bình cộng hai nghiệm bằng $%s$, đúng bằng "
             r"hoành độ đỉnh - phù hợp với tính đối xứng của parabol."
             % _xx6(xi)),
            (r"{\True Gọi $A$, $B$ là hai giao điểm của đồ thị với trục hoành "
             r"thì $AB = %d$}" % d_ab,
             r"Đúng. Hai giao điểm là $A\left(%d;\ 0\right)$ và "
             r"$B\left(%d;\ 0\right)$."
             "\\\\\n"
             r"Vậy $AB = \left|%d - \left(%d\right)\right| = %d$."
             % (x1, x2, x2, x1, d_ab)),
            (r"{\True Gọi $I$ là đỉnh, $A$, $B$ là hai giao điểm của đồ thị "
             r"với trục hoành thì tam giác $IAB$ có diện tích bằng $%d$}"
             % dien_tich,
             r"Đúng. $AB = %d$ và khoảng cách từ $I\left(%s;\ %s\right)$ đến "
             r"trục hoành là $\left|%s\right| = %d$."
             "\\\\\n"
             r"Diện tích $S = \dfrac{1}{2}\cdot %d\cdot %d = %d$."
             % (d_ab, _xx6(xi), _xx6(yi), _xx6(yi), abs(yi_n),
                d_ab, abs(yi_n), dien_tich)),
            (r"{\True Tổng các hoành độ giao điểm của đồ thị với trục hoành "
             r"bằng $%d$}" % tong,
             r"Đúng. Theo định lí Viète, $x_1 + x_2 = -\dfrac{b}{a} = "
             r"-\dfrac{%d}{%d} = %d$." % (b, a, tong)),
            (r"{\True Phương trình $f(x) = %s$ có nghiệm kép $x = %s$}"
             % (_xx6(yi), _xx6(xi)),
             r"Đúng. $f(x) = %s$ chính là phương trình hoành độ giao điểm của "
             r"parabol với đường thẳng $y = %s$ đi qua đỉnh nên có đúng một "
             r"nghiệm $x = %s$." % (_xx6(yi), _xx6(yi), _xx6(xi))),
        ]
        yd_sai = [
            (r"{Phương trình $f(x) = %s$ có hai nghiệm phân biệt}" % _xx6(yi),
             r"Sai. Đường thẳng $y = %s$ đi qua đỉnh của parabol nên chỉ có "
             r"một điểm chung, phương trình có nghiệm kép $x = %s$."
             % (_xx6(yi), _xx6(xi))),
            (r"{Đồ thị hàm số không cắt trục hoành}",
             r"Sai. $\Delta = \left(%d\right)^2 - 4\cdot %d\cdot %d = %d > 0$ "
             r"nên phương trình $f(x) = 0$ có hai nghiệm phân biệt, đồ thị "
             r"cắt trục hoành tại hai điểm." % (b, a, c, b * b - 4 * a * c)),
            (r"{Gọi $A$, $B$ là hai giao điểm của đồ thị với trục hoành thì "
             r"$AB = %d$}" % (d_ab // 2),
             r"Sai. Hai giao điểm là $A\left(%d;\ 0\right)$ và "
             r"$B\left(%d;\ 0\right)$ nên $AB = %d$ (không phải một nửa)."
             % (x1, x2, d_ab)),
            (r"{Gọi $I$ là đỉnh, $A$, $B$ là hai giao điểm của đồ thị với "
             r"trục hoành thì tam giác $IAB$ có diện tích bằng $%d$}"
             % (d_ab * abs(yi_n)),
             r"Sai. $S = \dfrac{1}{2}\cdot AB\cdot d\left(I,\ Ox\right) = "
             r"\dfrac{1}{2}\cdot %d\cdot %d = %d$ (đã quên hệ số "
             r"$\dfrac{1}{2}$)." % (d_ab, abs(yi_n), dien_tich)),
            (r"{Tổng các hoành độ giao điểm của đồ thị với trục hoành bằng "
             r"$%d$}" % tong_sai,
             r"Sai. Theo định lí Viète, $x_1 + x_2 = -\dfrac{b}{a} = %d$, "
             r"không phải $%d$." % (tong, tong_sai)),
        ]
        ds_abcd = (ya_dung + ya_sai, yb_dung + yb_sai,
                   yc_dung + yc_sai, yd_dung + yd_sai)
        cauTF += TF_baitoan_du(debai, ds_abcd, 0, 0, socot)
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
        ngoai = "cùng dấu với $a$"
        trong = "trái dấu với $a$"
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
        debai = (r"Cho tam thức bậc hai $f(x) = %s$." % _tam_thuc(a, b, c))

        # a) NB - nhắc lại công thức, định lí
        ya_dung = [
            (r"{\True Biệt thức của tam thức là $\Delta = %d$}" % delta,
             r"Đúng. $\Delta = b^2 - 4ac = \left(%d\right)^2 - "
             r"4\cdot %d\cdot\left(%d\right) = %d$." % (b, a, c, delta)),
            (r"{\True Vì $\Delta = %d > 0$ nên $f(x) = 0$ có hai nghiệm phân "
             r"biệt}" % delta,
             r"Đúng. Phương trình bậc hai có $\Delta > 0$ thì có hai nghiệm "
             r"phân biệt."),
            (r"{\True Nếu $\Delta < 0$ thì $f(x)$ cùng dấu với hệ số $a$ với "
             r"mọi $x \in \mathbb{R}$}",
             r"Đúng. Tam thức vô nghiệm thì không đổi dấu và luôn cùng dấu "
             r"với $a$."),
            (r"{\True Nếu $\Delta = 0$ thì $f(x)$ cùng dấu với hệ số $a$ với "
             r"mọi $x \ne -\dfrac{b}{2a}$}",
             r"Đúng. Tam thức có nghiệm kép $x_0 = -\dfrac{b}{2a}$ thì cùng "
             r"dấu với $a$ với mọi $x \ne x_0$."),
            (r"{\True Hệ số $a$ của tam thức bằng $%d$}" % a,
             r"Đúng. $f(x) = %s$ có hệ số của $x^2$ là $a = %d$."
             % (_tam_thuc(a, b, c), a)),
        ]
        ya_sai = [
            (r"{Biệt thức của tam thức là $\Delta = %d$}" % delta_sai,
             r"Sai. Công thức là $b^2 - 4ac$ chứ không phải $b^2 + 4ac$; "
             r"giá trị đúng là $%d$." % delta),
            (r"{Vì $\Delta = %d > 0$ nên $f(x) = 0$ có nghiệm kép}" % delta,
             r"Sai. Nghiệm kép chỉ xảy ra khi $\Delta = 0$; ở đây $\Delta > 0$ "
             r"nên có hai nghiệm phân biệt."),
            (r"{Nếu $\Delta < 0$ thì $f(x)$ trái dấu với hệ số $a$ với mọi "
             r"$x \in \mathbb{R}$}",
             r"Sai. Khi $\Delta < 0$ tam thức luôn cùng dấu với $a$."),
            (r"{Nếu $\Delta = 0$ thì $f(x)$ trái dấu với hệ số $a$ với mọi "
             r"$x \ne -\dfrac{b}{2a}$}",
             r"Sai. Khi $\Delta = 0$ tam thức cùng dấu với $a$ với mọi "
             r"$x \ne -\dfrac{b}{2a}$."),
            (r"{Hệ số $a$ của tam thức bằng $%d$}" % b if b != a else
             r"{Hệ số $a$ của tam thức bằng $%d$}" % (a + 1),
             r"Sai. $a$ là hệ số của $x^2$, bằng $%d$." % a),
        ]

        # b) TH - thay số vào đúng một quy tắc
        yb_dung = [
            (r"{\True Tam thức có hai nghiệm phân biệt $%s$ và $%s$}" % (s1, s2),
             r"Đúng. Vì $\Delta = %d > 0$ nên có hai nghiệm phân biệt; giải ra "
             r"được $x = %s$ và $x = %s$." % (delta, s1, s2)),
            (r"{\True Tổng hai nghiệm của tam thức bằng $%d$}" % tong,
             r"Đúng. Theo định lí Viète, $x_1 + x_2 = -\dfrac{b}{a} = %d$."
             % tong),
            (r"{\True Tích hai nghiệm của tam thức bằng $%d$}" % tich,
             r"Đúng. Theo định lí Viète, $x_1 x_2 = \dfrac{c}{a} = %d$." % tich),
            (r"{\True Tại $x = %s$ thì $f(x)$ cùng dấu với $a$}" % _xx6(x2 + 1),
             r"Đúng. $x = %s$ nằm ngoài khoảng hai nghiệm $\left(%s;\ %s\right)$ "
             r"nên $f(x)$ cùng dấu với $a$." % (_xx6(x2 + 1), s1, s2)),
            (r"{\True $x = %s$ là một nghiệm của tam thức}" % s1,
             r"Đúng. Thay $x = %s$ vào $f(x)$ được $0$." % s1),
        ]
        yb_sai = [
            (r"{Tam thức vô nghiệm}",
             r"Sai. $\Delta = %d > 0$ nên tam thức có hai nghiệm phân biệt."
             % delta),
            (r"{Tổng hai nghiệm của tam thức bằng $%d$}" % tong_sai,
             r"Sai. Theo định lí Viète, $x_1 + x_2 = -\dfrac{b}{a} = %d$, "
             r"không phải $%d$." % (tong, tong_sai)),
            (r"{Tích hai nghiệm của tam thức bằng $%d$}" % tich_sai,
             r"Sai. Theo định lí Viète, $x_1 x_2 = \dfrac{c}{a} = %d$, "
             r"không phải $%d$." % (tich, tich_sai)),
            (r"{Tại $x = %s$ thì $f(x)$ cùng dấu với $a$}" % _xx6(x1 + 1),
             r"Sai. $x = %s$ nằm trong khoảng hai nghiệm $\left(%s;\ %s\right)$ "
             r"nên $f(x)$ trái dấu với $a$." % (_xx6(x1 + 1), s1, s2)),
            (r"{$x = %s$ là một nghiệm của tam thức}" % _xx6(x1 - 1),
             r"Sai. Hai nghiệm của tam thức là $%s$ và $%s$, không có $%s$."
             % (s1, s2, _xx6(x1 - 1))),
        ]

        # c) VD - phải dùng quy tắc dấu, có kết quả ý trước
        yc_dung = [
            (r"{\True $f(x)$ %s khi $x$ nằm trong khoảng hai nghiệm}" % trong,
             r"Đúng. Khi tam thức có hai nghiệm phân biệt, $f(x)$ trái dấu với "
             r"hệ số $a$ ở TRONG khoảng hai nghiệm và cùng dấu với $a$ ở "
             r"NGOÀI khoảng hai nghiệm."
             "\\\\\n"
             r"Ở đây $a = %d$ nên trong khoảng $\left(%s;\ %s\right)$ thì "
             r"$f(x)$ %s." % (a, s1, s2, trong)),
            (r"{\True $f\left(%s\right)$ %s}" % (_xx6(xi), trong),
             r"Đúng. $x = %s$ nằm giữa hai nghiệm $%s$ và $%s$ nên $f(x)$ %s."
             % (_xx6(xi), s1, s2, trong)),
            (r"{\True Bất phương trình $f(x) %s 0$ có đúng $%d$ nghiệm nguyên}"
             % (op, N),
             r"Đúng. Tập nghiệm là $%s$, các số nguyên thuộc tập này là "
             r"$%s, \dots, %s$, gồm $%d$ số." % (trong_mo, _xx6(x1 + 1),
                                                  _xx6(x2 - 1), N)),
            (r"{\True Bất phương trình $f(x) %s 0$ có đúng $%d$ nghiệm "
             r"nguyên}" % (op_le, N + 2),
             r"Đúng. Tập nghiệm là $%s$ (lấy cả hai đầu mút), gồm các số "
             r"nguyên từ $%s$ đến $%s$, tức $%d$ số."
             % (trong_dong, s1, s2, N + 2)),
            (r"{\True Bất phương trình $f(x) %s 0$ có tập nghiệm khác tập "
             r"nghiệm của $f(x) %s 0$}" % (op, op_le),
             r"Đúng. Hai tập nghiệm khác nhau đúng hai đầu mút $%s$ và $%s$, "
             r"vì $f\left(%s\right) = f\left(%s\right) = 0$."
             % (s1, s2, s1, s2)),
        ]
        yc_sai = [
            (r"{$f(x)$ %s khi $x$ nằm trong khoảng hai nghiệm}" % ngoai,
             r"Sai. Trong khoảng hai nghiệm thì $f(x)$ %s, còn ngoài khoảng "
             r"hai nghiệm mới %s." % (trong, ngoai)),
            (r"{$f\left(%s\right)$ %s}" % (_xx6(xi), ngoai),
             r"Sai. $x = %s$ nằm giữa hai nghiệm $%s$ và $%s$ nên $f(x)$ %s."
             % (_xx6(xi), s1, s2, trong)),
            (r"{Bất phương trình $f(x) %s 0$ có đúng $%d$ nghiệm nguyên}"
             % (op, N + 2),
             r"Sai. Dấu $%s$ không lấy hai đầu mút nên chỉ có $%d$ số nguyên "
             r"trong khoảng $%s$." % (op, N, trong_mo)),
            (r"{Bất phương trình $f(x) %s 0$ có đúng $%d$ nghiệm nguyên}"
             % (op_le, N),
             r"Sai. Dấu $%s$ lấy cả hai đầu mút $%s$ và $%s$ nên có $%d$ số "
             r"nguyên, không phải $%d$." % (op_le, s1, s2, N + 2, N)),
            (r"{Bất phương trình $f(x) %s 0$ và $f(x) %s 0$ có cùng tập "
             r"nghiệm}" % (op, op_le),
             r"Sai. Tập nghiệm của $f(x) %s 0$ lấy thêm hai đầu mút $%s$ và "
             r"$%s$ là nghiệm của $f(x) = 0$." % (op_le, s1, s2)),
        ]

        # d) VDC - phải tự lập luận, nhiều bước
        yd_dung = [
            (r"{\True Tập nghiệm của bất phương trình $f(x) < 0$ là $%s$}"
             % S_lt,
             r"Đúng. Ta xét dấu của $f(x)$ theo quy tắc dấu tam thức."
             "\\\\\n"
             r"Với $a = %d %s 0$, tam thức %s trong khoảng hai nghiệm và %s "
             r"ngoài khoảng ấy."
             % (a, dau_a, "âm" if a > 0 else "dương",
                "dương" if a > 0 else "âm") +
             "\\\\\n"
             r"Do đó $f(x) < 0$ khi $x \in %s$." % S_lt),
            (r"{\True Tập nghiệm của bất phương trình $f(x) \ge 0$ là $%s$}"
             % S_ge,
             r"Đúng. Với $a = %d %s 0$, $f(x) \ge 0$ khi $x$ ở %s khoảng hai "
             r"nghiệm, kể cả hai đầu mút (vì $f(x) = 0$ tại đó); tập nghiệm "
             r"là $%s$." % (a, dau_a, "ngoài" if a > 0 else "trong", S_ge)),
            (r"{\True Tập nghiệm của bất phương trình $f(x) > 0$ là $%s$}"
             % S_gt,
             r"Đúng. Với $a = %d %s 0$, $f(x) > 0$ khi $x$ ở %s khoảng hai "
             r"nghiệm, không lấy hai đầu mút; tập nghiệm là $%s$."
             % (a, dau_a, "ngoài" if a > 0 else "trong", S_gt)),
            (r"{\True Tập nghiệm của bất phương trình $f(x) \le 0$ là $%s$}"
             % S_le,
             r"Đúng. Với $a = %d %s 0$, $f(x) \le 0$ khi $x$ ở %s khoảng hai "
             r"nghiệm, kể cả hai đầu mút; tập nghiệm là $%s$."
             % (a, dau_a, "trong" if a > 0 else "ngoài", S_le)),
            (r"{\True Bất phương trình $f(x) \ge 0$ không nghiệm đúng với mọi "
             r"$x \in \mathbb{R}$}",
             r"Đúng. $\Delta = %d > 0$ nên tam thức đổi dấu, có $x$ làm "
             r"$f(x)$ trái dấu với $a$." % delta),
        ]
        yd_sai = [
            (r"{Bất phương trình $f(x) < 0$ vô nghiệm}",
             r"Sai. Tam thức có hai nghiệm phân biệt nên nó đổi dấu, chắc "
             r"chắn có khoảng làm $f(x) < 0$; tập nghiệm là $%s$." % S_lt),
            (r"{Tập nghiệm của bất phương trình $f(x) < 0$ là $%s$}"
             % S_lt_sai,
             r"Sai. Với $a = %d %s 0$, $f(x) < 0$ khi $x \in %s$; tập đã cho "
             r"là tập của $f(x) > 0$." % (a, dau_a, S_lt)),
            (r"{Tập nghiệm của bất phương trình $f(x) \ge 0$ là $%s$}"
             % (ngoai_mo if a > 0 else trong_mo),
             r"Sai. Bất phương trình có dấu $\ge$ nên phải lấy cả hai đầu "
             r"mút $%s$ và $%s$; tập nghiệm đúng là $%s$." % (s1, s2, S_ge)),
            (r"{Tập nghiệm của bất phương trình $f(x) \le 0$ là $%s$}"
             % (trong_mo if a > 0 else ngoai_mo),
             r"Sai. Bất phương trình có dấu $\le$ nên phải lấy cả hai đầu "
             r"mút $%s$ và $%s$; tập nghiệm đúng là $%s$." % (s1, s2, S_le)),
            (r"{Bất phương trình $f(x) \ge 0$ nghiệm đúng với mọi $x \in "
             r"\mathbb{R}$}",
             r"Sai. $\Delta = %d > 0$ nên tam thức đổi dấu, không thể "
             r"$f(x) \ge 0$ với mọi $x$." % delta),
        ]
        ds_abcd = (ya_dung + ya_sai, yb_dung + yb_sai,
                   yc_dung + yc_sai, yd_dung + yd_sai)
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
        debai = (r"Một gói cước điện thoại giá $%d$ nghìn đồng một tháng, "
                 r"được gọi miễn phí $%d$ phút; mỗi phút vượt quá $%d$ phút "
                 r"phải trả thêm $%d$ đồng. Tháng đó bạn An gọi $%d$ phút. "
                 r"Tính số tiền cước An phải trả (đơn vị: nghìn đồng)."
                 % (tron, bao, bao, them, tong_phut))
        giai = (r"Số phút vượt: $%d - %d = %d$ (phút)."
                % (tong_phut, bao, vuot) +
                "\\\\\n"
                r"Tiền cước $= %d\,000 + %d\cdot %d = %s$ (đồng) $= %s$ (nghìn đồng)."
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
        debai = (r"Một chiếc cổng dạng parabol có chân cổng rộng $%d$ m và "
                 r"đỉnh cao $%d$ m. Tính chiều cao của cổng tại điểm cách "
                 r"chân cổng bên trái $%d$ m (đơn vị: mét)." % (L, h, x0))
        giai = (r"Chọn gốc toạ độ tại chân cổng bên trái, cổng có dạng "
                r"$y = ax\left(x - %d\right)$." % L +
                "\\\\\n"
                r"Đỉnh tại $x = %s$ cao $%d$ m nên $a = %s$."
                % (_xx6(L / 2.0), h, _xx6(a, 4)) +
                "\\\\\n"
                r"Tại $x = %d$: $y = %s\cdot %d\cdot\left(%d - %d\right) "
                r"= %s$ (m)." % (x0, _xx6(a, 4), x0, x0, L, _xx6(y0)))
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
        debai = (r"Một quả bóng được ném thẳng đứng lên cao, độ cao sau $t$ "
                 r"giây là $h(t) = -5t^2 + %dt$ (mét). Hỏi bóng ở độ cao "
                 r"lớn hơn $%d$ m trong bao nhiêu giây?" % (v0, h))
        giai = (r"$h(t) > %d \Leftrightarrow -5t^2 + %dt - %d > 0$."
                % (h, v0, h) +
                "\\\\\n"
                r"Tam thức có hai nghiệm $t = %d$, $t = %d$; hệ số "
                r"$a = -5 < 0$ nên tam thức dương ở TRONG khoảng hai nghiệm."
                % (t1, t2) +
                "\\\\\n"
                r"$t \in \left(%d;\ %d\right)$, dài $%d - %d = %d$ (giây)."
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
        debai = (r"Cho hàm số được cho bằng công thức $f(x) = %s$. Tính "
                 r"$f\left(%d\right)$." % (_tam_thuc(a, 0, b), x0))
        giai = (r"Thay $x = %d$ vào công thức:" % x0 +
                "\\\\\n"
                r"$f\left(%d\right) = %d\cdot\left(%d\right)^2 %s %d = "
                r"%d\cdot %d %s %d = %d$."
                % (x0, a, x0, "+" if b >= 0 else "-", abs(b),
                   a, x0 * x0, "+" if b >= 0 else "-", abs(b), kq) +
                "\\\\\n"
                r"Chú ý phải bình phương \textbf{trước} rồi mới nhân với "
                r"hệ số.")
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
        tuong = "đồng biến" if hoi_tang else "nghịch biến"
        debai = (r"Cho đồ thị hàm số $y = f(x)$ xác định trên đoạn "
                 r"$\left[%d;\ %d\right]$ như hình vẽ. Tính tổng độ dài các "
                 r"khoảng mà trên đó hàm số %s." % (diem[0][0], diem[-1][0],
                                                    tuong))
        khoang = "; ".join(r"$\left(%d;\ %d\right)$" % (x1, x2)
                           for x1, x2, tang in cac_doan if tang == hoi_tang)
        giai = (r"Hàm số \textbf{đồng biến} trên khoảng mà đồ thị đi "
                r"\textbf{lên}, \textbf{nghịch biến} trên khoảng mà đồ thị "
                r"đi \textbf{xuống} (từ trái sang phải)."
                "\\\\\n"
                r"Hàm số %s trên các khoảng: %s." % (tuong, khoang) +
                "\\\\\n"
                r"Tổng độ dài là $%s = %d$."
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
        debai = (r"Cho đồ thị hàm số $y = f(x)$ xác định trên đoạn "
                 r"$\left[%d;\ %d\right]$ như hình vẽ. Giá trị %s nhất của "
                 r"hàm số trên đoạn đó bằng bao nhiêu?"
                 % (min(xs), max(xs), "lớn" if hoi_lon else "nhỏ"))
        giai = (r"Giá trị lớn nhất (nhỏ nhất) của hàm số trên một đoạn là "
                r"tung độ của điểm \textbf{cao nhất} (thấp nhất) trên đồ "
                r"thị ứng với đoạn ấy."
                "\\\\\n"
                r"Nhìn đồ thị, điểm cao nhất có tung độ $%d$, điểm thấp "
                r"nhất có tung độ $%d$." % (lon, nho) +
                "\\\\\n"
                r"Vậy giá trị %s nhất bằng $%d$." % ("lớn" if hoi_lon
                                                    else "nhỏ", kq))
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
        debai = (r"Cho hàm số $y = %s$. Tìm giá trị lớn nhất của hàm số "
                 r"trên đoạn $\left[%d;\ %d\right]$."
                 % (_tam_thuc(a, b, c), xt, xp))
        dong = [r"$f\left(%s\right) = %s$" % (_xx6(t), _xx6(y))
                for t, y in zip(cac_x, cac_y)]
        giai = (r"Đỉnh của parabol có hoành độ "
                r"$x_I = -\dfrac{b}{2a} = %s$." % _xx6(xi) +
                "\\\\\n" +
                (r"Hoành độ đỉnh \textbf{thuộc} đoạn nên phải xét cả đỉnh "
                 r"lẫn hai đầu mút."
                 if xt <= xi <= xp else
                 r"Hoành độ đỉnh \textbf{không thuộc} đoạn nên hàm số đơn "
                 r"điệu trên đoạn, chỉ cần xét hai đầu mút.") +
                "\\\\\n" + ", ".join(dong) + "." +
                "\\\\\n"
                r"Vậy giá trị lớn nhất bằng $%s$." % _xx6(kq))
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
        debai = (r"Cho hàm số $y = %s$. Lập bảng giá trị của hàm số khi $x$ "
                 r"nhận lần lượt các giá trị $%s$. Tổng các giá trị của $y$ "
                 r"trong bảng bằng bao nhiêu?"
                 % (_tam_thuc(a, b, c), r";\ ".join(str(t) for t in cac_x)))
        dong = ["$f\\left(%d\\right) = %s$" % (t, _xx6(y))
                for t, y in zip(cac_x, cac_y)]
        giai = (r"Thay lần lượt từng giá trị của $x$ vào công thức "
                r"$y = %s$:" % _tam_thuc(a, b, c) +
                "\\\\\n" + "; ".join(dong) + "." +
                "\\\\\n"
                r"Tổng các giá trị của $y$ là $%s = %d$."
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
        bien = "đồng biến" if a > 0 else "nghịch biến"
        debai = (r"Lập bảng biến thiên của hàm số $y = %s$. Biết hàm số %s "
                 r"trên khoảng $\left(m;\ +\infty\right)$ và %s trên khoảng "
                 r"$\left(-\infty;\ m\right)$. Tìm $m$."
                 % (_tam_thuc(a, b, c), bien,
                    "nghịch biến" if a > 0 else "đồng biến"))
        giai = (r"Hoành độ đỉnh $x_I = -\dfrac{b}{2a} = %d$." % kq +
                "\\\\\n"
                r"Vì $a = %d %s 0$ nên hàm số %s trên $\left(%d;\ +\infty"
                r"\right)$ và %s trên $\left(-\infty;\ %d\right)$."
                % (a, ">" if a > 0 else "<", bien, kq,
                   "nghịch biến" if a > 0 else "đồng biến", kq) +
                "\\\\\n"
                r"Vậy $m = %d$." % kq)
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
        cuc = "nhỏ" if a > 0 else "lớn"
        hoi_vi_tri = random.choice([True, False])
        kq = int(xi) if hoi_vi_tri else int(yi)
        debai = (r"Cho đồ thị hàm số $y = %s$ như hình bên. Hàm số đạt giá "
                 r"trị %s nhất %s?"
                 % (_tam_thuc(a, b, c), cuc,
                    "tại $x$ bằng bao nhiêu" if hoi_vi_tri
                    else "bằng bao nhiêu"))
        giai = (r"Hệ số $a = %d %s 0$ nên bề lõm quay %s, do đó hàm số đạt "
                r"giá trị %s nhất tại \textbf{đỉnh}."
                % (a, ">" if a > 0 else "<",
                   "lên trên" if a > 0 else "xuống dưới", cuc) +
                "\\\\\n"
                r"Đỉnh $I\left(%s;\ %s\right)$, trong đó $%s$ là "
                r"\textbf{vị trí} $x$ còn $%s$ là \textbf{giá trị} của hàm "
                r"số." % (_xx6(xi), _xx6(yi), _xx6(xi), _xx6(yi)) +
                "\\\\\n"
                r"Vậy đáp số là $%d$." % kq)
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
        debai = (r"Cho tam thức bậc hai $f(x) = %s$ có bảng xét dấu như "
                 r"hình bên. Có bao nhiêu số nguyên $x$ thoả mãn "
                 r"$f(x) %s 0$?" % (_tam_thuc(a, b, c), dau_hoi))
        giai = (r"Từ bảng xét dấu, $f(x) %s 0$ khi $x \in "
                r"\left(%s;\ %s\right)$ (dấu ngặt nên không lấy hai đầu mút)."
                % (dau_hoi, _xx6(x1), _xx6(x2)) +
                "\\\\\n"
                r"Các số nguyên thuộc khoảng là $%d;\ \ldots;\ %d$, gồm "
                r"$%d$ số." % (x1 + 1, x2 - 1, kq))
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
        phia = "dưới" if a > 0 else "trên"
        kq = x2 - x1 - 1
        debai = (r"Cho đồ thị hàm số $y = f(x) = %s$ như hình bên. Dựa vào "
                 r"đồ thị, bất phương trình $f(x) %s 0$ có bao nhiêu nghiệm "
                 r"nguyên?" % (_tam_thuc(a, b, c), dau))
        giai = (r"$f(x) %s 0$ nghĩa là đồ thị nằm \textbf{phía %s} trục "
                r"hoành." % (dau, phia) +
                "\\\\\n"
                r"Đồ thị cắt trục hoành tại $x = %s$ và $x = %s$; phần nằm "
                r"phía %s trục hoành ứng với $x \in \left(%s;\ %s\right)$ "
                r"(dấu ngặt nên không lấy hai nghiệm)."
                % (_xx6(x1), _xx6(x2), phia, _xx6(x1), _xx6(x2)) +
                "\\\\\n"
                r"Các số nguyên thuộc khoảng là $%d;\ \ldots;\ %d$, gồm "
                r"$%d$ số." % (x1 + 1, x2 - 1, kq))
        nhieu = _ba_nhieu6(kq, [kq + 1, kq + 2, kq - 1 if kq > 1 else kq + 3],
                           buoc=lambda t: kq + 3 + t, ma={kq + 1: 1, kq + 2: 2})
        cau += MC_SA_answer_const(debai, kq, nhieu, giai, hinh, 0, 2)
    return cau


# ----------------------------------------------------------------------
# LÀM SẠCH LATEX (14/12/2026): nhiều hàm cũ in "1x", "x - 0", "x^2 + 0",
# "+ -3", "0x". Gói mọi hàm L10_C6_* để chuỗi trả về luôn gọn, đúng toán học.
# ----------------------------------------------------------------------
def _lam_sach_latex(s):
    s = re.sub(r"(?<![\d.,^{])1x(?![A-Za-z0-9])", "x", s)
    s = re.sub(r"(?:(?<=[x)}])|(?<=\^\d)) [+-] 0(?![\d.,A-Za-z])", "", s)
    s = re.sub(r" [+-] 0x(?![\^A-Za-z])", "", s)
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
        out.append((r"{\True %s}" % tpl.replace("{v}", "$%s$" % _f(v)), "Đúng. " + g))
    for tpl, v, d, g in F:
        out.append((r"{%s}" % tpl.replace("{v}", "$%s$" % _f(v)), ("Sai. %s Kết quả đúng là $%s$." % (g, _f(d))) if "{v}" in tpl else ("Sai. " + g)))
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
                _T(r"Tập xác định của hàm số $y=%s$ là $%s=%s\setminus\{%s\}$" % (ya, _D, _R, _f(r)),
                   r"Hàm số xác định khi $%s\ne0\Leftrightarrow x\ne %s$." % (ma, _f(r))),
                _T(r"Hàm số $y=%s$ xác định tại $x=%s$" % (ya, _f(t)),
                   r"Tại $x=%s$ mẫu bằng $%s\ne0$." % (_f(t), _f(t - r))),
                _T(r"Hàm số $y=%s$ không xác định tại $x=%s$" % (ya, _f(r)),
                   r"Tại $x=%s$ mẫu $%s=0$." % (_f(r), ma)),
            ]
            fa = [
                _F(r"Tập xác định của hàm số $y=%s$ là $%s=%s\setminus\{%s\}$" % (ya, _D, _R, _f(-r)),
                   r"Mẫu bằng $0$ khi $x=%s$ nên phải loại $x=%s$, \textbf{không phải} $x=%s$." % (_f(r), _f(r), _f(-r))),
                _F(r"Hàm số $y=%s$ xác định tại $x=%s$" % (ya, _f(r)),
                   r"Tại $x=%s$ mẫu bằng $0$ nên hàm số \textbf{không xác định}." % _f(r)),
                _F(r"Tập xác định của hàm số $y=%s$ là $%s=%s$" % (ya, _D, _R),
                   r"Hàm số phân thức còn phải loại điểm làm mẫu bằng $0$, đó là $x=%s$." % _f(r)),
                _F(r"Hàm số $y=%s$ không xác định tại $x=%s$" % (ya, _f(t)),
                   r"Tại $x=%s$ mẫu bằng $%s\ne0$ nên hàm số xác định." % (_f(t), _f(t - r))),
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
                _T(r"Tập xác định của hàm số $y=%s$ là $%s=%s$" % (yb, _D, dok),
                   r"Hàm số xác định khi $%s\ge0\Leftrightarrow x%s%s$, nên $%s=%s$." % (_lin(p, q), cmp_, _f(b0), _D, dok)),
                _T(r"Hàm số $y=%s$ xác định tại $x=%s$" % (yb, _f(b0)),
                   r"Tại $x=%s$ biểu thức dưới căn bằng $0\ge0$." % _f(b0)),
                _T(r"Hàm số $y=%s$ không xác định tại $x=%s$" % (yb, _f(b0 - sg)),
                   r"Tại $x=%s$ biểu thức dưới căn bằng $%s<0$." % (_f(b0 - sg), _f(p * (b0 - sg) + q))),
            ]
            fb = [
                _F(r"Tập xác định của hàm số $y=%s$ là $%s=%s$" % (yb, _D, dsai[0]),
                   r"Biểu thức dưới căn được phép bằng $0$ nên phải lấy cả $x=%s$: $%s=%s$." % (_f(b0), _D, dok)),
                _F(r"Tập xác định của hàm số $y=%s$ là $%s=%s$" % (yb, _D, dsai[1]),
                   r"Giải $%s\ge0$ ra $x%s%s$ nên $%s=%s$." % (_lin(p, q), cmp_, _f(b0), _D, dok)),
                _F(r"Tập xác định của hàm số $y=%s$ là $%s=%s$" % (yb, _D, dsai[2]),
                   r"Đầu mút của tập xác định là nghiệm của $%s=0$, tức $x=%s$ (không phải $x=%s$)." % (_lin(p, q), _f(b0), _f(-b0))),
                _F(r"Hàm số $y=%s$ xác định tại $x=%s$" % (yb, _f(b0 - sg)),
                   r"Tại $x=%s$ biểu thức dưới căn bằng $%s<0$ nên hàm số không xác định." % (_f(b0 - sg), _f(p * (b0 - sg) + q))),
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
                _T(r"Tập xác định của hàm số $y=%s$ là $%s=%s$" % (yc, _D, dok2),
                   r"Điều kiện: $%s\ge0$ và $%s\ne0$, tức $x\ge%s$ và $x\ne%s$ (và $%s>%s$ nên $x=%s$ là điểm bị loại thật sự)." % (_lin(p2, q2), _lin(1, -r2), _f(c0), _f(r2), _f(r2), _f(c0), _f(r2))),
                _T(r"Hàm số $y=%s$ xác định tại $x=%s$" % (yc, _f(c0)),
                   r"Tại $x=%s$: biểu thức dưới căn bằng $0$ và mẫu bằng $%s\ne0$." % (_f(c0), _f(c0 - r2))),
                _T(r"Hàm số $y=%s$ không xác định tại $x=%s$" % (yc, _f(r2)),
                   r"Tại $x=%s$ mẫu bằng $0$." % _f(r2)),
                _T(r"Hàm số $y=%s$ xác định tại $x=%s$" % (yc, _f(t2)),
                   r"Tại $x=%s$: $%s\ge0$ và mẫu bằng $%s\ne0$." % (_f(t2), _f(p2 * t2 + q2), _f(t2 - r2))),
            ]
            fc = [
                _F(r"Tập xác định của hàm số $y=%s$ là $%s=%s$" % (yc, _D, _half(c0, True)),
                   r"Còn phải loại $x=%s$ vì làm mẫu bằng $0$: $%s=%s$." % (_f(r2), _D, dok2)),
                _F(r"Tập xác định của hàm số $y=%s$ là $%s=%s\setminus\{%s\}$" % (yc, _D, _half(c0, True, False), _f(r2)),
                   r"Tại $x=%s$ biểu thức dưới căn bằng $0$ vẫn xác định nên phải lấy cả $x=%s$." % (_f(c0), _f(c0))),
                _F(r"Hàm số $y=%s$ xác định tại $x=%s$" % (yc, _f(r2)),
                   r"Tại $x=%s$ mẫu bằng $0$ nên hàm số không xác định." % _f(r2)),
                _F(r"Tập xác định của hàm số $y=%s$ là $%s=%s\setminus\{%s\}$" % (yc, _D, _R, _f(r2)),
                   r"Phải thêm điều kiện của căn: $x\ge%s$." % _f(c0)),
                _F(r"Hàm số $y=%s$ không xác định tại $x=%s$" % (yc, _f(c0)),
                   r"Tại $x=%s$ biểu thức dưới căn bằng $0$, mẫu bằng $%s\ne0$ nên hàm số xác định." % (_f(c0), _f(c0 - r2))),
            ]
            # d) VDC: phân thức chứa tham số m
            pa = random.choice([1, 2, 3])
            u = random.randint(1, 3)
            m1 = pa * pa + u
            s2 = random.choice([1, 2])
            m2 = pa * pa - s2 * s2
            yd = r"\dfrac{1}{x^2-%sx+m}" % _f(2 * pa)
            sd = [
                _T(r"Hàm số $y=%s$ có tập xác định là $%s$ khi và chỉ khi $m>%s$" % (yd, _R, _f(pa * pa)),
                   r"Xác định trên $%s$ $\Leftrightarrow x^2-%sx+m\ne0$ với mọi $x$ $\Leftrightarrow \Delta'=%s-m<0\Leftrightarrow m>%s$." % (_R, _f(2 * pa), _f(pa * pa), _f(pa * pa))),
                _T(r"Với $m=%s$, hàm số $y=%s$ có tập xác định là $%s$" % (_f(m1), yd, _R),
                   r"Có $m=%s>%s$ nên $\Delta'=%s-%s<0$, mẫu không bao giờ bằng $0$." % (_f(m1), _f(pa * pa), _f(pa * pa), _f(m1))),
                _T(r"Với $m=%s$, hàm số $y=%s$ có tập xác định là $%s\setminus\{%s\}$" % (_f(pa * pa), yd, _R, _f(pa)),
                   r"Với $m=%s$ mẫu là $(x-%s)^2$, chỉ bằng $0$ tại $x=%s$." % (_f(pa * pa), _f(pa), _f(pa))),
                _T(r"Với $m=%s$, hàm số $y=%s$ có tập xác định là $%s\setminus\{%s;%s\}$" % (_f(m2), yd, _R, _f(pa - s2), _f(pa + s2)),
                   r"Với $m=%s$ mẫu là $(x-%s)^2-%s=(x-%s)(x-%s)$, bằng $0$ tại $x=%s$ hoặc $x=%s$." % (_f(m2), _f(pa), _f(s2 * s2), _f(pa - s2), _f(pa + s2), _f(pa - s2), _f(pa + s2))),
            ]
            fd = [
                _F(r"Hàm số $y=%s$ có tập xác định là $%s$ khi và chỉ khi $m\ge%s$" % (yd, _R, _f(pa * pa)),
                   r"Với $m=%s$ mẫu bằng $(x-%s)^2$ triệt tiêu tại $x=%s$, nên $m=%s$ \textbf{không} thoả; điều kiện đúng là $m>%s$." % (_f(pa * pa), _f(pa), _f(pa), _f(pa * pa), _f(pa * pa))),
                _F(r"Hàm số $y=%s$ có tập xác định là $%s$ khi và chỉ khi $m<%s$" % (yd, _R, _f(pa * pa)),
                   r"Khi $m<%s$ thì $\Delta'>0$, mẫu có nghiệm nên phải loại các điểm đó; điều kiện đúng là $m>%s$." % (_f(pa * pa), _f(pa * pa))),
                _F(r"Với $m=%s$, hàm số $y=%s$ có tập xác định là $%s\setminus\{%s\}$" % (_f(m1), yd, _R, _f(pa)),
                   r"Với $m=%s>%s$ mẫu luôn khác $0$ nên tập xác định là $%s$." % (_f(m1), _f(pa * pa), _R)),
                _F(r"Với $m=%s$, hàm số $y=%s$ có tập xác định là $%s$" % (_f(pa * pa), yd, _R),
                   r"Với $m=%s$ mẫu là $(x-%s)^2=0$ tại $x=%s$ nên phải loại $x=%s$." % (_f(pa * pa), _f(pa), _f(pa), _f(pa))),
                _F(r"Với $m=%s$, hàm số $y=%s$ có tập xác định là $%s$" % (_f(m2), yd, _R),
                   r"Với $m=%s<%s$ thì $\Delta'>0$, mẫu bằng $0$ tại $x=%s$ và $x=%s$." % (_f(m2), _f(pa * pa), _f(pa - s2), _f(pa + s2))),
            ]
            ds = [_Y(sa, fa), _Y(sb, fb), _Y(sc, fc), _Y(sd, fd)]
            debai = r"Xét tính đúng, sai của các khẳng định sau về tập xác định của hàm số."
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
            ct = "lên" if up else "xuống"
            ct2 = "xuống" if up else "lên"
            yq = _quad(a, b, c)
            debai = r"Cho hàm số $y=%s$ có đồ thị là parabol $(P)$." % yq
            I = _pt(h, k)
            # a) NB
            sa = [
                _T(r"Đỉnh của $(P)$ là điểm $I%s$" % I,
                   r"$x_I=-\dfrac{b}{2a}=-\dfrac{%s}{%s}=%s$; $y_I=f(%s)=%s$." % (_f(b), _f(2 * a), _f(h), _f(h), _f(k))),
                _T(r"Trục đối xứng của $(P)$ là đường thẳng $x=%s$" % _f(h),
                   r"Trục đối xứng là $x=-\dfrac{b}{2a}=%s$." % _f(h)),
                _T(r"$(P)$ cắt trục tung tại điểm $%s$" % _pt(0, c),
                   r"Cho $x=0$ được $y=%s$." % _f(c)),
                _T(r"Parabol $(P)$ có bề lõm hướng %s" % ct,
                   r"Hệ số $a=%s%s0$ nên bề lõm hướng %s." % (_f(a), ">" if up else "<", ct)),
            ]
            fa = [
                _F(r"Đỉnh của $(P)$ là điểm $I%s$" % _pt(-h, k),
                   r"Hoành độ đỉnh $x_I=-\dfrac{b}{2a}=%s$ (không phải $%s$); đỉnh là $I%s$." % (_f(h), _f(-h), I)),
                _F(r"Đỉnh của $(P)$ là điểm $I%s$" % _pt(h, -k),
                   r"Tung độ đỉnh $y_I=f(%s)=%s$ (không phải $%s$)." % (_f(h), _f(k), _f(-k))),
                _F(r"Trục đối xứng của $(P)$ là đường thẳng $x=%s$" % _f(-h),
                   r"Trục đối xứng là $x=-\dfrac{b}{2a}=%s$." % _f(h)),
                _F(r"$(P)$ cắt trục tung tại điểm $%s$" % _pt(0, b),
                   r"Giao điểm với $Oy$ có tung độ $c=%s$, không phải hệ số $b$." % _f(c)),
                _F(r"Parabol $(P)$ có bề lõm hướng %s" % ct2,
                   r"Hệ số $a=%s%s0$ nên bề lõm hướng %s." % (_f(a), ">" if up else "<", ct)),
            ]
            # b) TH: đơn điệu, cực trị
            right_t = r"đồng biến" if up else r"nghịch biến"
            right_f = r"nghịch biến" if up else r"đồng biến"
            ext_t = r"nhỏ nhất" if up else r"lớn nhất"
            ext_f = r"lớn nhất" if up else r"nhỏ nhất"
            sb = [
                _T(r"Hàm số %s trên khoảng $(%s;+\infty)$" % (right_t, _f(h)),
                   r"Vì $a%s0$ nên hàm số %s trên $(%s;+\infty)$." % (">" if up else "<", right_t, _f(h))),
                _T(r"Hàm số %s trên khoảng $(-\infty;%s)$" % (right_f, _f(h)),
                   r"Vì $a%s0$ nên hàm số %s trên $(-\infty;%s)$." % (">" if up else "<", right_f, _f(h))),
                _T(r"Hàm số đạt giá trị %s bằng $%s$ tại $x=%s$" % (ext_t, _f(k), _f(h)),
                   r"Vì $a%s0$ nên giá trị %s là $y_I=%s$ tại $x=%s$." % (">" if up else "<", ext_t, _f(k), _f(h))),
            ]
            fb = [
                _F(r"Hàm số %s trên khoảng $(%s;+\infty)$" % (right_f, _f(h)),
                   r"Vì $a%s0$ nên hàm số %s (không phải %s) trên $(%s;+\infty)$." % (">" if up else "<", right_t, right_f, _f(h))),
                _F(r"Hàm số %s trên khoảng $(-\infty;%s)$" % (right_t, _f(h)),
                   r"Vì $a%s0$ nên hàm số %s (không phải %s) trên $(-\infty;%s)$." % (">" if up else "<", right_f, right_t, _f(h))),
                _F(r"Hàm số đạt giá trị %s bằng $%s$ tại $x=%s$" % (ext_f, _f(k), _f(h)),
                   r"Vì $a%s0$ nên $y_I=%s$ là giá trị %s, hàm số không có giá trị %s." % (">" if up else "<", _f(k), ext_t, ext_f)),
                _F(r"Hàm số đạt giá trị %s bằng $%s$ tại $x=%s$" % (ext_t, _f(k), _f(-h)),
                   r"Giá trị %s đạt tại đỉnh, tức $x=%s$ (không phải $x=%s$)." % (ext_t, _f(h), _f(-h))),
                _F(r"Hàm số đồng biến trên $%s$" % _R,
                   r"Hàm số bậc hai đổi chiều biến thiên tại hoành độ đỉnh $x=%s$ nên không đơn điệu trên toàn $%s$." % (_f(h), _R)),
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
                _T(r"Điểm $M%s$ thuộc đồ thị $(P)$" % _pt(t, yt),
                   r"Thay $x=%s$: $y=%s$." % (_f(t), _f(yt))),
                _T(r"Đồ thị $(P)$ có đúng $%d$ điểm chung với trục hoành" % n_ox,
                   r"$\Delta=b^2-4ac=%s$, %s." % (_f(disc), "$\\Delta>0$ nên có hai nghiệm" if n_ox == 2 else ("$\\Delta=0$ nên có nghiệm kép" if n_ox == 1 else "$\\Delta<0$ nên vô nghiệm"))),
                _T(r"Tập giá trị của hàm số là $%s$" % rng_t,
                   r"Vì $a%s0$ và $y_I=%s$ nên tập giá trị là $%s$." % (">" if up else "<", _f(k), rng_t)),
            ]
            fc = [
                _F(r"Điểm $N%s$ thuộc đồ thị $(P)$" % _pt(t, yt + dd),
                   r"Với $x=%s$ thì $y=%s\ne%s$." % (_f(t), _f(yt), _f(yt + dd))),
                _F(r"Đồ thị $(P)$ có đúng $%d$ điểm chung với trục hoành" % n_bad,
                   r"$\Delta=%s$ nên số điểm chung là $%d$, không phải $%d$." % (_f(disc), n_ox, n_bad)),
                _F(r"Tập giá trị của hàm số là $%s$" % rng_f,
                   r"Vì $a%s0$ nên tập giá trị là $%s$." % (">" if up else "<", rng_t)),
                _F(r"Tập giá trị của hàm số là $%s$" % _R,
                   r"Hàm số bậc hai có giá trị cực trị tại đỉnh nên tập giá trị không phải toàn $%s$." % _R),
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
            ext_e = "lớn nhất" if up else "nhỏ nhất"
            ext_o = "nhỏ nhất" if up else "lớn nhất"
            ineq = (">" if up else "<")
            ineq_f = ("<" if up else ">")
            ineq_e = (r"\ge" if up else r"\le")
            sd = [
                _T(r"Đường thẳng $y=m$ cắt $(P)$ tại hai điểm phân biệt khi và chỉ khi $m%s%s$" % (ineq, _f(k)),
                   r"Phương trình $%s=m$ có hai nghiệm phân biệt $\Leftrightarrow$ $m$ nằm %s giá trị cực trị $y_I=%s$, tức $m%s%s$." % (yq, "trên" if up else "dưới", _f(k), ineq, _f(k))),
                _T(r"Đường thẳng $y=%s$ có đúng một điểm chung với $(P)$" % _f(k),
                   r"Đường thẳng $y=%s$ đi qua đỉnh $I%s$ và song song với trục hoành nên tiếp xúc với $(P)$ tại $I$." % (_f(k), I)),
                _T(r"Có đúng $%d$ giá trị nguyên của $m$ thuộc đoạn $[%s;%s]$ để đường thẳng $y=m$ cắt $(P)$ tại hai điểm phân biệt" % (cnt, _f(-M), _f(M)),
                   r"Điều kiện $m%s%s$ với $m\in\mathbb{Z}$, $-%s\le m\le %s$ cho $%d$ giá trị." % (ineq, _f(k), _f(M), _f(M), cnt)),
                _T(r"Giá trị %s của hàm số trên đoạn $[%s;%s]$ bằng $%s$" % (ext_e, _f(u), _f(v), _f(val)),
                   r"Đỉnh $x=%s\in[%s;%s]$; so sánh $f(%s)=%s$ và $f(%s)=%s$ (đỉnh cho giá trị %s $%s$) nên giá trị %s là $%s$." % (_f(h), _f(u), _f(v), _f(u), _f(f(u)), _f(v), _f(f(v)), ext_o, _f(k), ext_e, _f(val))),
            ]
            fd = [
                _F(r"Đường thẳng $y=m$ cắt $(P)$ tại hai điểm phân biệt khi và chỉ khi $m%s%s$" % (ineq_f, _f(k)),
                   r"Với $m%s%s$ đường thẳng $y=m$ nằm ngoài miền giá trị nên không cắt $(P)$; điều kiện đúng là $m%s%s$." % (ineq_f, _f(k), ineq, _f(k))),
                _F(r"Đường thẳng $y=m$ cắt $(P)$ tại hai điểm phân biệt khi và chỉ khi $m%s%s$" % (ineq_e, _f(k)),
                   r"Với $m=%s$ đường thẳng chỉ có một điểm chung với $(P)$ nên phải là $m%s%s$." % (_f(k), ineq, _f(k))),
                _F(r"Có đúng $%d$ giá trị nguyên của $m$ thuộc đoạn $[%s;%s]$ để đường thẳng $y=m$ cắt $(P)$ tại hai điểm phân biệt" % (cnt + 1, _f(-M), _f(M)),
                   r"Điều kiện $m%s%s$ chỉ cho $%d$ giá trị nguyên (không tính $m=%s$)." % (ineq, _f(k), cnt, _f(k))),
                _F(r"Giá trị %s của hàm số trên đoạn $[%s;%s]$ bằng $%s$" % (ext_e, _f(u), _f(v), _f(val + dd)),
                   r"Giá trị %s là $%s$ (so sánh $f(%s)=%s$ và $f(%s)=%s$)." % (ext_e, _f(val), _f(u), _f(f(u)), _f(v), _f(f(v)))),
                _F(r"Đường thẳng $y=%s$ không có điểm chung với $(P)$" % _f(k),
                   r"Đường thẳng $y=%s$ chạm $(P)$ tại đỉnh $I%s$." % (_f(k), I)),
            ]
            ds = [_Y(sa, fa), _Y(sb, fb), _Y(sc, fc), _Y(sd, fd)]
            return debai, ds
        debai, ds = _lap(xay)
        cauTF += TF_baitoan_du(debai, ds, 0, 0, socot)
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
            debai = r"Cho tam thức bậc hai $f(x)=%s$ và $g(x)=%s$ ($m$ là tham số)." % (fx, gx)
            # a) NB
            Dsai = D0 + random.choice([a * a, -a * a, 4 * abs(a)])
            assert Dsai != D0
            sa = [
                _T(r"Tam thức $f(x)$ có hai nghiệm phân biệt $x=%s$ và $x=%s$" % (_f(r1), _f(r2)),
                   r"Ta có $f(%s)=0$ và $f(%s)=0$, mà $f$ bậc hai nên chỉ có hai nghiệm này." % (_f(r1), _f(r2))),
                _T(r"Biệt thức của $f(x)$ là $\Delta=%s$" % _f(D0),
                   r"$\Delta=b^2-4ac=(%s)^2-4\cdot(%s)\cdot(%s)=%s$." % (_f(b), _f(a), _f(c), _f(D0))),
                _T(r"Tổng hai nghiệm của $f(x)$ bằng $%s$" % _f(r1 + r2),
                   r"Theo Vi-ét: $x_1+x_2=-\dfrac{b}{a}=%s$." % _f(r1 + r2)),
            ]
            fa = [
                _F(r"Tam thức $f(x)$ có hai nghiệm phân biệt $x=%s$ và $x=%s$" % (_f(-r1), _f(-r2)),
                   r"Nghiệm của $f(x)$ là $%s$ và $%s$ (thử: $f(%s)=0$)." % (_f(r1), _f(r2), _f(r1))),
                _F(r"Biệt thức của $f(x)$ là $\Delta=%s$" % _f(Dsai),
                   r"$\Delta=b^2-4ac=%s$." % _f(D0)),
                _F(r"Tam thức $f(x)$ vô nghiệm",
                   r"$\Delta=%s>0$ nên $f(x)$ có hai nghiệm phân biệt." % _f(D0)),
                _F(r"Tổng hai nghiệm của $f(x)$ bằng $%s$" % _f(-(r1 + r2)),
                   r"Theo Vi-ét: $x_1+x_2=-\dfrac{b}{a}=%s$." % _f(r1 + r2)),
            ]
            # b) TH: xét dấu
            t_in = random.randint(r1 + 1, r2 - 1)
            t_in2 = random.choice([x for x in range(r1 + 1, r2) if x != t_in] or [t_in])
            t_l = r1 - random.randint(1, 2)
            t_r = r2 + random.randint(1, 2)
            sg = lambda x: ">" if f(x) > 0 else "<"
            op = lambda x: "<" if f(x) > 0 else ">"
            assert all(f(x) != 0 for x in (t_in, t_in2, t_l, t_r))
            same = ("dương" if a > 0 else "âm")
            opp = ("âm" if a > 0 else "dương")
            sb = [
                _T(r"$f(%s)%s0$" % (_f(t_in), sg(t_in)),
                   r"$f(%s)=%s$." % (_f(t_in), _f(f(t_in)))),
                _T(r"$f(%s)%s0$" % (_f(t_l), sg(t_l)),
                   r"$f(%s)=%s$." % (_f(t_l), _f(f(t_l)))),
                _T(r"$f(x)$ cùng dấu với hệ số $a$ khi $x\in(-\infty;%s)\cup(%s;+\infty)$" % (_f(r1), _f(r2)),
                   r"Ngoài đoạn hai nghiệm, $f(x)$ cùng dấu với $a=%s$ (tức $f(x)$ mang dấu %s)." % (_f(a), same)),
            ]
            fb = [
                _F(r"$f(%s)%s0$" % (_f(t_in2), op(t_in2)),
                   r"$f(%s)=%s$ nên $f(%s)%s0$." % (_f(t_in2), _f(f(t_in2)), _f(t_in2), sg(t_in2))),
                _F(r"$f(%s)%s0$" % (_f(t_r), op(t_r)),
                   r"$f(%s)=%s$ nên $f(%s)%s0$." % (_f(t_r), _f(f(t_r)), _f(t_r), sg(t_r))),
                _F(r"$f(x)$ cùng dấu với hệ số $a$ khi $x\in(%s;%s)$" % (_f(r1), _f(r2)),
                   r"Trong khoảng hai nghiệm, $f(x)$ trái dấu với $a=%s$ (mang dấu %s)." % (_f(a), opp)),
                _F(r"$f(x)$ trái dấu với hệ số $a$ khi $x\in(-\infty;%s)$" % _f(r1),
                   r"Với $x<%s$ thì $f(x)$ cùng dấu với $a$." % _f(r1)),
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
                _T(r"Tập nghiệm của bất phương trình $f(x)%s0$ là $[%s;%s]$" % (sym, _f(r1), _f(r2)),
                   r"$f(x)=0\Leftrightarrow x\in\{%s;%s\}$ và $a%s0$ nên $f(x)%s0\Leftrightarrow %s\le x\le %s$." % (_f(r1), _f(r2), ">" if leq else "<", sym, _f(r1), _f(r2))),
                _T(r"Bất phương trình $f(x)%s0$ có đúng $%d$ nghiệm nguyên" % (sym, N),
                   r"Các nghiệm nguyên là $%s,\ldots,%s$, gồm $%s-%s+1=%d$ số." % (_f(r1), _f(r2), _f(r2), _f(r1) if r1 >= 0 else "(%s)" % _f(r1), N)),
                _T(r"Tổng các nghiệm nguyên của bất phương trình $f(x)%s0$ bằng $%s$" % (sym, _f(S)),
                   r"Cộng các số nguyên từ $%s$ đến $%s$ được $%s$." % (_f(r1), _f(r2), _f(S))),
                _T(r"$x=%s$ là một nghiệm của bất phương trình $f(x)%s0$" % (_f(t_in), sym),
                   r"$f(%s)=%s$ %s $0$." % (_f(t_in), _f(f(t_in)), "$\\le$" if leq else "$\\ge$")),
            ]
            fc = [
                _F(r"Tập nghiệm của bất phương trình $f(x)%s0$ là $(%s;%s)$" % (sym, _f(r1), _f(r2)),
                   r"Dấu $%s$ cho phép lấy cả hai nghiệm $%s$ và $%s$: tập nghiệm là $[%s;%s]$." % (sym, _f(r1), _f(r2), _f(r1), _f(r2))),
                _F(r"Bất phương trình $f(x)%s0$ có đúng $%d$ nghiệm nguyên" % (sym, N + 1),
                   r"Có $%d$ nghiệm nguyên từ $%s$ đến $%s$." % (N, _f(r1), _f(r2))),
                _F(r"Tổng các nghiệm nguyên của bất phương trình $f(x)%s0$ bằng $%s$" % (sym, _f(S2)),
                   r"Tổng các số nguyên từ $%s$ đến $%s$ bằng $%s$." % (_f(r1), _f(r2), _f(S))),
                _F(r"$x=%s$ là một nghiệm của bất phương trình $f(x)%s0$" % (_f(r2 + 1), sym),
                   r"$f(%s)=%s$ không thoả $f(x)%s0$." % (_f(r2 + 1), _f(f(r2 + 1)), sym)),
            ]
            # d) VDC: tham số m
            u = random.randint(1, 3)
            m1 = pm * pm + u
            M = random.randint(6, 10)
            assert M >= pm * pm
            cnt = sum(1 for m in range(-M, M + 1) if pm * pm - m <= 0)
            assert cnt == M - pm * pm + 1
            sd = [
                _T(r"$g(x)>0$ với mọi $x\in%s$ khi và chỉ khi $m>%s$" % (_R, _f(pm * pm)),
                   r"$a=1>0$ nên $g(x)>0,\forall x\Leftrightarrow\Delta'=%s-m<0\Leftrightarrow m>%s$." % (_f(pm * pm), _f(pm * pm))),
                _T(r"Với $m=%s$ thì $g(x)>0$ với mọi $x\in%s$" % (_f(m1), _R),
                   r"Có $m=%s>%s$ nên $\Delta'=%s<0$." % (_f(m1), _f(pm * pm), _f(pm * pm - m1))),
                _T(r"Với $m=%s$ thì $g(x)\ge0$ với mọi $x\in%s$ và $g(%s)=0$" % (_f(pm * pm), _R, _f(pm)),
                   r"$g(x)=(x-%s)^2\ge0$, bằng $0$ tại $x=%s$." % (_f(pm), _f(pm))),
                _T(r"Có đúng $%d$ giá trị nguyên của $m$ thuộc đoạn $[%s;%s]$ để $g(x)\ge0$ với mọi $x\in%s$" % (cnt, _f(-M), _f(M), _R),
                   r"$g(x)\ge0,\forall x\Leftrightarrow\Delta'\le0\Leftrightarrow m\ge%s$; các giá trị nguyên $%s,\ldots,%s$ gồm $%d$ số." % (_f(pm * pm), _f(pm * pm), _f(M), cnt)),
            ]
            fd = [
                _F(r"$g(x)>0$ với mọi $x\in%s$ khi và chỉ khi $m\ge%s$" % (_R, _f(pm * pm)),
                   r"Với $m=%s$ thì $g(%s)=0$ nên $g(x)>0$ không còn đúng với mọi $x$; điều kiện đúng là $m>%s$." % (_f(pm * pm), _f(pm), _f(pm * pm))),
                _F(r"$g(x)>0$ với mọi $x\in%s$ khi và chỉ khi $m<%s$" % (_R, _f(pm * pm)),
                   r"Với $m<%s$ thì $\Delta'>0$, $g$ đổi dấu; điều kiện đúng là $m>%s$." % (_f(pm * pm), _f(pm * pm))),
                _F(r"Với $m=%s$ thì $g(x)>0$ với mọi $x\in%s$" % (_f(pm * pm), _R),
                   r"Với $m=%s$ thì $g(%s)=0$, không phải $>0$." % (_f(pm * pm), _f(pm))),
                _F(r"Với $m=%s$ thì $g(x)\ge0$ với mọi $x\in%s$" % (_f(pm * pm - 1), _R),
                   r"Với $m=%s$ thì $\Delta'=1>0$ nên $g$ nhận cả giá trị âm (vd $g(%s)=-1$)." % (_f(pm * pm - 1), _f(pm))),
                _F(r"Có đúng $%d$ giá trị nguyên của $m$ thuộc đoạn $[%s;%s]$ để $g(x)\ge0$ với mọi $x\in%s$" % (cnt + 1, _f(-M), _f(M), _R),
                   r"Điều kiện $m\ge%s$ cho $%d$ giá trị nguyên trong đoạn." % (_f(pm * pm), cnt)),
            ]
            ds = [_Y(sa, fa), _Y(sb, fb), _Y(sc, fc), _Y(sd, fd)]
            return debai, ds
        debai, ds = _lap(xay)
        cauTF += TF_baitoan_du(debai, ds, 0, 0, socot)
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
            debai = r"Cho các phương trình $%s$ (1) và $\sqrt{%s}=x-m$ (2) với $m$ là tham số." % (P1, rad)
            hq = _quad(1, -(2 * s + a), s * s - b)
            hq_sai = _quad(1, -(a - 2 * s), s * s - b)
            assert hq != hq_sai
            # a) NB
            sa = [
                _T(r"$x=%s$ là nghiệm của phương trình (1)" % _f(rg),
                   r"Thay $x=%s$: vế trái $\sqrt{%s}=%s$, vế phải $%s-%s=%s$ (bằng nhau)." % (_f(rg), _f(a * rg + b), _f(u), _f(rg), _f(s) if s >= 0 else "(%s)" % _f(s), _f(u))),
                _T(r"$x=%s$ không là nghiệm của phương trình (1)" % _f(rb),
                   r"Thay $x=%s$: vế trái $\sqrt{%s}=%s\ge0$ nhưng vế phải $%s-%s=%s<0$ nên không thoả (nghiệm ngoại lai)." % (_f(rb), _f(a * rb + b), _f(w), _f(rb), _f(s) if s >= 0 else "(%s)" % _f(s), _f(-w))),
                _T(r"Nghiệm của phương trình (1) (nếu có) phải thoả $x\ge%s$" % _f(s),
                   r"Vế trái là căn bậc hai nên $\ge0$, suy ra vế phải $x-%s\ge0$, tức $x\ge%s$." % (_f(s) if s >= 0 else "(%s)" % _f(s), _f(s))),
            ]
            fa = [
                _F(r"$x=%s$ là nghiệm của phương trình (1)" % _f(rb),
                   r"Với $x=%s$ vế phải bằng $%s<0$ trong khi vế trái $\ge0$ nên không thoả." % (_f(rb), _f(-w))),
                _F(r"$x=%s$ không là nghiệm của phương trình (1)" % _f(rg),
                   r"Thay $x=%s$ hai vế cùng bằng $%s$ nên $x=%s$ là nghiệm." % (_f(rg), _f(u), _f(rg))),
                _F(r"Nghiệm của phương trình (1) (nếu có) phải thoả $x\le%s$" % _f(s),
                   r"Cần vế phải $x-%s\ge0$, tức $x\ge%s$." % (_f(s) if s >= 0 else "(%s)" % _f(s), _f(s))),
                _F(r"Phương trình (1) có hai nghiệm là $x=%s$ và $x=%s$" % (_f(rg), _f(rb)),
                   r"$x=%s$ là nghiệm ngoại lai, (1) chỉ có nghiệm $x=%s$." % (_f(rb), _f(rg))),
            ]
            # b) TH
            sb = [
                _T(r"Bình phương hai vế của (1) ta được phương trình hệ quả $%s=0$" % hq,
                   r"$%s=(x-%s)^2\Leftrightarrow %s=0$." % (rad, _f(s), hq)),
                _T(r"Phương trình hệ quả $%s=0$ có hai nghiệm $x=%s$ và $x=%s$" % (hq, _f(rb), _f(rg)),
                   r"Giải phương trình bậc hai được $x=%s$ hoặc $x=%s$." % (_f(rb), _f(rg))),
                _T(r"Tập nghiệm của phương trình (1) là $S=\{%s\}$" % _f(rg),
                   r"Trong hai nghiệm của phương trình hệ quả, chỉ $x=%s$ thoả $x\ge%s$; $x=%s$ bị loại." % (_f(rg), _f(s), _f(rb))),
            ]
            fb = [
                _F(r"Bình phương hai vế của (1) ta được phương trình hệ quả $%s=0$" % hq_sai,
                   r"Khai triển $(x-%s)^2$ đúng sẽ được $%s=0$." % (_f(s), hq)),
                _F(r"Tập nghiệm của phương trình (1) là $S=\{%s;%s\}$" % (_f(rb), _f(rg)),
                   r"$x=%s$ không thoả điều kiện $x\ge%s$ nên bị loại; $S=\{%s\}$." % (_f(rb), _f(s), _f(rg))),
                _F(r"Tập nghiệm của phương trình (1) là $S=\{%s\}$" % _f(rb),
                   r"Chính $x=%s$ mới thoả (1), còn $x=%s$ là nghiệm ngoại lai." % (_f(rg), _f(rb))),
                _F(r"Phương trình (1) vô nghiệm",
                   r"Phương trình có nghiệm $x=%s$." % _f(rg)),
            ]
            # c) VD
            s_ = _f(s) if s >= 0 else "(%s)" % _f(s)
            sc = [
                _T(r"Phương trình (1) có đúng một nghiệm",
                   r"Hệ quả có hai nghiệm nhưng chỉ $x=%s$ thoả $x\ge%s$." % (_f(rg), _f(s))),
                _T(r"Tổng các nghiệm của phương trình (1) bằng $%s$" % _f(rg),
                   r"(1) chỉ có nghiệm $x=%s$ nên tổng bằng $%s$." % (_f(rg), _f(rg))),
                _T(r"Phương trình $\sqrt{%s}=|%s|$ có hai nghiệm là $x=%s$ và $x=%s$" % (rad, _lin(1, -s), _f(rb), _f(rg)),
                   r"Vì $|%s|\ge0$ nên chỉ cần bình phương: $%s=(x-%s)^2$, hai nghiệm $%s$ và $%s$ đều thoả." % (_lin(1, -s), rad, s_, _f(rb), _f(rg))),
            ]
            fc = [
                _F(r"Phương trình (1) có đúng hai nghiệm",
                   r"Nghiệm $x=%s$ bị loại do vế phải âm, (1) chỉ có một nghiệm." % _f(rb)),
                _F(r"Tổng các nghiệm của phương trình (1) bằng $%s$" % _f(rg + rb),
                   r"$%s$ là tổng hai nghiệm của phương trình hệ quả; (1) chỉ có nghiệm $x=%s$ nên tổng bằng $%s$." % (_f(rg + rb), _f(rg), _f(rg))),
                _F(r"Phương trình $\sqrt{%s}=%s$ có nghiệm $x=%s$" % (rad, _lin(-1, s), _f(rg)),
                   r"Với $x=%s$ vế phải bằng $%s<0$ nên không thoả; phương trình này chỉ có nghiệm $x=%s$." % (_f(rg), _f(-u), _f(rb))),
                _F(r"Phương trình (1) vô nghiệm",
                   r"$x=%s$ là nghiệm của (1)." % _f(rg)),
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
                _T(r"Phương trình (2) có nghiệm khi và chỉ khi $m\ge%s$" % _fr(m0),
                   r"Hệ quả $x^2-(2m+%s)x+m^2-%s=0$ có $\Delta=4\cdot%s\cdot m+%s=%s\ge0\Leftrightarrow m\ge%s$; khi đó nghiệm lớn $x=\dfrac{2m+%s+\sqrt\Delta}{2}>m$ nên thoả điều kiện $x\ge m$." % (_f(a), _f(b) if b >= 0 else "(%s)" % _f(b), _f(a), _f(a * a + 4 * b) if a * a + 4 * b >= 0 else "(%s)" % _f(a * a + 4 * b), _lin(4 * a, a * a + 4 * b).replace("x", "m"), _fr(m0), _f(a))),
                _T(r"Có đúng $%d$ giá trị nguyên của $m$ thuộc đoạn $[%s;%s]$ để phương trình (2) có nghiệm" % (cnt, _f(-M), _f(M)),
                   r"Điều kiện $m\ge%s$, $m\in\mathbb{Z}$, $-%s\le m\le %s$ cho $%d$ giá trị." % (_fr(m0), _f(M), _f(M), cnt)),
                _T(r"Với $m=%s$ thì phương trình (2) có nghiệm" % _f(m_in),
                   r"Có $m=%s\ge%s$ nên (2) có nghiệm." % (_f(m_in), _fr(m0))),
                _T(r"Phương trình (1) là trường hợp riêng của phương trình (2) ứng với $m=%s$" % _f(s),
                   r"Thay $m=%s$ vào (2) được $\sqrt{%s}=%s$, chính là (1)." % (_f(s), rad, _lin(1, -s))),
            ]
            fd = [
                _F(r"Phương trình (2) có nghiệm khi và chỉ khi $m\le%s$" % _fr(m0),
                   r"Điều kiện đúng là $m\ge%s$." % _fr(m0)),
                _F(r"Có đúng $%d$ giá trị nguyên của $m$ thuộc đoạn $[%s;%s]$ để phương trình (2) có nghiệm" % (cnt + 1, _f(-M), _f(M)),
                   r"Điều kiện $m\ge%s$ cho $%d$ giá trị nguyên trong đoạn." % (_fr(m0), cnt)),
                _F(r"Với $m=%s$ thì phương trình (2) có nghiệm" % _f(ceil_m0 - 1),
                   r"Có $m=%s<%s$ nên $\Delta<0$, (2) vô nghiệm." % (_f(ceil_m0 - 1), _fr(m0))),
                _F(r"Phương trình (2) có nghiệm với mọi giá trị của $m$",
                   r"Với $m<%s$ phương trình (2) vô nghiệm." % _fr(m0)),
            ]
            ds = [_Y(sa, fa), _Y(sb, fb), _Y(sc, fc), _Y(sd, fd)]
            return debai, ds
        debai, ds = _lap(xay)
        cauTF += TF_baitoan_du(debai, ds, 0, 0, socot)
    return cauTF
