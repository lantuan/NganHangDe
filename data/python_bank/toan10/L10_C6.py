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
        (r"Quãng đường $s$ của một ô tô chạy đều phụ thuộc vào thời gian $t$",
         r"với mỗi thời điểm $t$ chỉ có \textbf{đúng một} quãng đường"),
        (r"Tiền cước taxi $y$ phụ thuộc vào số ki-lô-mét $x$ đã đi",
         r"với mỗi số ki-lô-mét $x$ chỉ có \textbf{đúng một} số tiền phải trả"),
        (r"Diện tích $S$ của hình vuông phụ thuộc vào độ dài cạnh $a$",
         r"với mỗi độ dài cạnh $a$ chỉ có \textbf{đúng một} diện tích"),
    ]
    KHONG_HAM = [
        _ml(1, r"Ứng với mỗi học sinh của lớp, ta ghi lại các môn học mà bạn ấy "
        r"thích (một bạn có thể thích nhiều môn)"),
        _ml(1, r"Ứng với mỗi số thực $x$, ta ghi lại các số $y$ sao cho $y^2 = x$"),
        _ml(1, r"Ứng với mỗi tháng trong năm, ta ghi lại các ngày có mưa"),
        _ml(1, r"Ứng với mỗi lớp trong trường, ta ghi lại tên các bạn học sinh "
        r"của lớp"),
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
        nhieu = [_ml(1, r"$D = \left(%d;\ +\infty\right) \setminus \left\{%d\right\}$"
                 % (a, b)),
                 _ml(91, r"$D = \left[%d;\ +\infty\right)$" % a),
                 _ml(92, r"$D = \mathbb{R} \setminus \left\{%d\right\}$" % b),
                 _ml(6, r"$D = \left[%d;\ %d\right)$" % (a, b))]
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
        nhieu = [_ml(1, r"Hàm số %s trên khoảng $\left(%d;\ %d\right)$"
                 % (nguoc, x1, x2))]
        for j in range(len(diem) - 1):
            if j == i:
                continue
            (u1, v1), (u2, v2) = diem[j], diem[j + 1]
            sai_chieu = "nghịch biến" if v2 > v1 else "đồng biến"
            nhieu.append(_ml(1, r"Hàm số %s trên khoảng $\left(%d;\ %d\right)$"
                         % (sai_chieu, u1, u2)))

        debai = (r"Cho đồ thị hàm số $y = f(x)$ như hình vẽ. Khẳng định nào "
                 r"sau đây \textbf{đúng}?")
        giai = (r"Trên một khoảng, hàm số \textbf{đồng biến} nếu đồ thị đi "
                r"\textbf{lên} từ trái sang phải, \textbf{nghịch biến} nếu "
                r"đồ thị đi \textbf{xuống}."
                "\\\\\n"
                r"Trên khoảng $\left(%d;\ %d\right)$, đồ thị đi từ điểm "
                r"$\left(%d;\ %d\right)$ tới điểm $\left(%d;\ %d\right)$: "
                r"giá trị $y$ %s từ $%d$ đến $%d$."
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
        ung_vien = [_ml(1, tron * 1000 + tong_phut * them),
                    _ml(2, tron * 1000), _ml(3, vuot * them),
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
        nhieu = [r"$%d$ phút" % v for v in _ba_nhieu6(x, [_ml(4, vuot), _ml(5, M // c), _ml(5, (M // c) + B), x + 10],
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
        sai = [_ml(2, round(1000 * T / d)), round(1000 * T / (d - c)), _ml(80, round((1000 * T + c * B) / (d - c)))]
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
        sai = [_ml(6, x * p3), _ml(6, x * p1), _ml(7, a * p1 + (x - a) * p2)]
        nhieu = [r"$%s$ nghìn đồng" % gan_ma.noi(v, _nghin6(v))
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
        nhieu = [_ml(1, r"$I\left(%s;\ %s\right)$, trục đối xứng $x = %s$"
                 % (_xx6(-xi), _xx6(yi), _xx6(-xi))),
                 _ml(2, r"$I\left(%s;\ %s\right)$, trục đối xứng $x = %s$"
                 % (_xx6(yi), _xx6(xi), _xx6(yi))),
                 _ml(6, r"$I\left(%s;\ %s\right)$, trục đối xứng $y = %s$"
                 % (_xx6(xi), _xx6(yi), _xx6(yi))),
                 _ml(7, r"$I\left(%s;\ %s\right)$, trục đối xứng $x = %s$"
                 % (_xx6(xi), _xx6(-yi), _xx6(xi)))]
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
        nhieu = [_ml(2, _bang([-v for v in cac_y])),
                 _ml(1, _bang([a * t + b for t in cac_x])),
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
            nhieu = [_ml(3, r"Hàm số đồng biến trên $\left(-\infty;\ %s\right)$ và "
                     r"nghịch biến trên $\left(%s;\ +\infty\right)$"
                     % (_xx6(xi), _xx6(xi))),
                     _ml(4, r"Hàm số đồng biến trên toàn bộ $\mathbb{R}$"),
                     _ml(4, r"Hàm số nghịch biến trên toàn bộ $\mathbb{R}$"),
                     _ml(2, r"Hàm số đồng biến trên $\left(-\infty;\ %s\right)$ và "
                     r"nghịch biến trên $\left(%s;\ +\infty\right)$"
                     % (_xx6(yi), _xx6(yi)))]
            ly_do = (r"Vì $a = %d > 0$ nên parabol quay bề lõm lên trên: hàm "
                     r"số nghịch biến trước đỉnh rồi đồng biến sau đỉnh." % a)
        else:
            dung = (r"Hàm số đồng biến trên $\left(-\infty;\ %s\right)$ và "
                    r"nghịch biến trên $\left(%s;\ +\infty\right)$"
                    % (_xx6(xi), _xx6(xi)))
            nhieu = [_ml(3, r"Hàm số nghịch biến trên $\left(-\infty;\ %s\right)$ và "
                     r"đồng biến trên $\left(%s;\ +\infty\right)$"
                     % (_xx6(xi), _xx6(xi))),
                     _ml(4, r"Hàm số đồng biến trên toàn bộ $\mathbb{R}$"),
                     _ml(4, r"Hàm số nghịch biến trên toàn bộ $\mathbb{R}$"),
                     _ml(2, r"Hàm số nghịch biến trên $\left(-\infty;\ %s\right)$ và "
                     r"đồng biến trên $\left(%s;\ +\infty\right)$"
                     % (_xx6(yi), _xx6(yi)))]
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
        nhieu = [_ml(1, r"$y = %s$" % _tam_thuc(-a, b, c)),
                 _ml(2, r"$y = %s$" % _tam_thuc(a, -b, c)),
                 _ml(1, r"$y = %s$" % _tam_thuc(-a, -b, -c)),
                 _ml(3, r"$y = %s$" % _tam_thuc(a, b, -c))]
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
        nhieu = [_ml(5, r"Hàm số đạt giá trị %s nhất bằng $%s$ tại $x = %s$"
                 % ("lớn" if a > 0 else "nhỏ", _xx6(yi), _xx6(xi))),
                 _ml(1, r"Hàm số đạt giá trị %s nhất bằng $%s$ tại $x = %s$"
                 % (cuc, _xx6(xi), _xx6(yi))),
                 _ml(5, r"Hàm số không có giá trị %s nhất" % cuc),
                 _ml(3, r"Hàm số đạt giá trị %s nhất bằng $%s$ tại $x = %s$"
                 % (cuc, _xx6(yi), _xx6(x1)))]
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
            _xx6(y0), [_ml(6, _xx6(h)), _ml(6, _xx6(h - y0)), _xx6(y0 * 2), _xx6(x0)],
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
        nhieu = [_ml(7, r"$f(x) = %dx %s %d$" % (a, "+" if c >= 0 else "-", abs(c))),
                 _ml(7, r"$f(x) = %dx^3 %s %d$" % (a, "+" if c >= 0 else "-",
                                            abs(c))),
                 _ml(7, r"$f(x) = \dfrac{%d}{x} %s %d$"
                 % (a, "+" if c >= 0 else "-", abs(c))),
                 _ml(7, r"$f(x) = %s$" % (("%d" % c) if c else "5"))]
        debai = (r"Trong các biểu thức sau, biểu thức nào là \textbf{tam "
                 r"thức bậc hai}?")
        giai = (r"Tam thức bậc hai (một ẩn) là biểu thức có dạng "
                r"$f(x) = ax^2 + bx + c$ với $a \ne 0$."
                "\\\\\n"
                r"Chỉ $f(x) = %s$ có đúng dạng ấy với $a = %d \ne 0$."
                % (_tam_thuc(a, b, c), a) +
                "\\\\\n"
                r"Các biểu thức còn lại không có dạng ấy nên không phải là tam thức bậc hai.")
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
        nhieu = [_ml(3, r"$f(x) %s 0$ khi $x \in \left(%s;\ %s\right)$ và "
                 r"$f(x) %s 0$ khi $x$ ở ngoài đoạn $\left[%s;\ %s\right]$"
                 % (ngoai, _xx6(x1), _xx6(x2), trong, _xx6(x1), _xx6(x2))),
                 _ml(5, r"$f(x) %s 0$ với mọi $x \in \mathbb{R}$" % ngoai),
                 _ml(5, r"$f(x) %s 0$ với mọi $x \in \mathbb{R}$" % trong),
                 _ml(4, r"$f(x) %s 0$ khi $x < %s$ và $f(x) %s 0$ khi $x > %s$"
                 % (trong, _xx6(x1), ngoai, _xx6(x2)))]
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
        nhieu = [_ml(3 if "mathbb" in t or "varnothing" in t else (2 if ("cup" in t) != trong_khoang else 1), t, True) for t in nhieu if t != dung]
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
                (r"Dấu $%s$ là dấu \textbf{ngặt} nên hai nghiệm \textbf{không} thuộc "
                 r"tập nghiệm." % dau if mo else
                 r"Dấu $%s$ cho phép lấy dấu bằng nên hai nghiệm \textbf{thuộc} tập "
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
        dung = r"$%s$ giây" % _xx6(khoang)
        nhieu = [r"$%s$ giây" % x for x in _ba_nhieu6(
            _xx6(khoang), [_ml(1, _xx6(t1)), _ml(1, _xx6(t2)), _ml(80, _xx6(t1 + t2)),
                           _xx6(v0 / 5.0)],
            buoc=lambda t: _xx6(khoang + t))]
        debai = (r"Một quả bóng được ném thẳng đứng lên cao. Giả sử độ cao của bóng (tính bằng mét) sau $t$ "
                 r"giây là $h(t) = -5t^2 + %dt$. Hỏi bóng ở độ cao lớn hơn "
                 r"$%d$ m trong khoảng thời gian bao lâu?" % (v0, h))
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

        debai = (r"Một quả bóng được ném thẳng đứng lên cao. Giả sử độ cao của bóng (mét) sau $t$ giây là "
                 r"$h(t) = -5t^2 + %dt$." % v0)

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
        nhieu = [_ml(1, r"$S = \left\{%s\right\}$" % ";\\ ".join("%d" % x
                                                          for x in hq)),
                 _ml(2, r"$S = \varnothing$"),
                 _ml(2, r"$S = \left\{%d\right\}$" % hq[-1]),
                 _ml(2, r"$S = \left\{%d\right\}$" % hq[0])]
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
        nhieu = _ba_nhieu6(kq, [_ml(1, len(hq)), _ml(2, 0), kq + 2],
                           buoc=lambda t: kq + t)
        cau += MC_SA_answer_const(debai, kq, nhieu, giai, 0, 0, 2)
    return cau


# =====================================================================
# CÂU ĐÚNG/SAI - bốn ý phải TĂNG DẦN mức độ NB, TH, VD, VDC
# =====================================================================

def _nd6(kho_dung, kho_sai, dung, sai, giai):
    """Thêm vào một ý: một phát biểu đúng và các phát biểu sai cùng khuôn (TF_A, TF_B)."""
    kho_dung.append((r"{\True %s}" % dung, "Đúng. %s" % giai))
    kho_sai.extend((r"{%s}" % p, "Sai. %s" % giai) for p in sai)


def _nd6y(kho_dung, kho_sai, dung, sai, giai):
    """Như _nd6, dùng cho TF_C đến TF_F."""
    kho_dung.append(_T(dung, giai))
    kho_sai.extend(_F(p, giai) for p in sai)


def _ket_tf(de):
    """Câu dẫn của câu Đúng/Sai, có thể kèm một lời yêu cầu (lấy ngẫu nhiên)."""
    ket = mot_cach(r" || Xét tính đúng, sai của mỗi phát biểu sau. || Mỗi phát biểu sau đây đúng hay sai? || Hãy cho biết mỗi phát biểu sau đúng hay sai. || Trong các phát biểu sau, phát biểu nào đúng, phát biểu nào sai?")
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
            (_ml(6, r"{Đây là hàm số bậc nhất}"),
             r"Sai. Hàm số chứa $x^2$ với hệ số $a = %d \ne 0$ nên là hàm số "
             r"bậc hai." % a),
            (_ml(3, r"{Tập xác định của hàm số là $\mathbb{R}\setminus\left\{0\right\}$}"),
             r"Sai. Không có mẫu và không có căn nên không loại giá trị nào; "
             r"tập xác định là $\mathbb{R}$."),
            (_ml(6, r"{Đồ thị của hàm số là một đường thẳng}"),
             r"Sai. Vì $a = %d \ne 0$ nên đây là hàm số bậc hai, đồ thị là "
             r"parabol chứ không phải đường thẳng." % a),
            (_ml(1, r"{Đồ thị của hàm số có bề lõm quay %s}" % lom_sai),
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
            (_ml(2, (r"{Đỉnh của parabol là $I\left(%s;\ %s\right)$}"
              % (_xx6(yi), _xx6(xi))) if xi_n != yi_n else
             (r"{Đỉnh của parabol là $I\left(%s;\ %s\right)$}"
              % (_xx6(xi), _xx6(yi + 1)))),
             (r"Sai. Hai toạ độ bị viết ngược: đỉnh là "
              r"$I\left(%s;\ %s\right)$." % (_xx6(xi), _xx6(yi)))
             if xi_n != yi_n else
             (r"Sai. Tung độ đỉnh là $y_I = f\left(%s\right) = %s$."
              % (_xx6(xi), _xx6(yi)))),
            (_ml(1, (r"{Trục đối xứng của đồ thị là đường thẳng $x = %s$}" % _xx6(-xi))
             if xi_n != 0 else
             r"{Trục đối xứng của đồ thị là trục hoành}"),
             (r"Sai. Trục đối xứng là $x = -\dfrac{b}{2a} = %s$, không đổi dấu."
              % _xx6(xi)) if xi_n != 0 else
             r"Sai. Trục đối xứng là $x = -\dfrac{b}{2a} = 0$, tức trục tung."),
            (_ml(5, r"{Đồ thị cắt trục tung tại điểm $\left(0;\ %d\right)$}" % c_sai),
             r"Sai. Cho $x = 0$ được $y = f(0) = %d$, không phải $%d$."
             % (c, c_sai)),
            (_ml(80, r"{Điểm $M\left(1;\ %d\right)$ thuộc đồ thị của hàm số}" % f1_sai),
             r"Sai. $f(1) = a + b + c = %d$, không phải $%d$." % (f1, f1_sai)),
            (_ml(80, r"{Giá trị của hàm số tại $x = -1$ bằng $%d$}" % fm1_sai),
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
            (_ml(5, r"{Với mọi $x$ ta có $f(x) %s %s$}"
             % (r"\le" if a > 0 else r"\ge", _xx6(yi))),
             r"Sai. Vì $a = %d %s 0$ nên $f(x) %s %s$ với mọi $x$, bất đẳng "
             r"thức đã cho bị ngược." % (a, dau_a, r"\ge" if a > 0 else r"\le",
                                         _xx6(yi))),
            (_ml(5, r"{Hàm số đạt giá trị %s nhất bằng $%s$}" % (ngc, _xx6(yi))),
             r"Sai. Với $a = %d %s 0$ thì hàm số chỉ có giá trị %s nhất, "
             r"KHÔNG có giá trị %s nhất." % (a, dau_a, cuc, ngc)),
            (_ml(4, r"{Hàm số %s trên khoảng $\left(%s;\ +\infty\right)$}"
             % (bien_sai, _xx6(xi))),
             r"Sai. Vì $a = %d %s 0$ nên bên phải đỉnh hàm số %s, không phải "
             r"%s." % (a, dau_a, bien, bien_sai)),
            (_ml(5, r"{Tập giá trị của hàm số là $%s$}"
             % (r"\left(-\infty;\ %s\right]" % _xx6(yi) if a > 0
                else r"\left[%s;\ +\infty\right)" % _xx6(yi))),
             r"Sai. Với $a = %d %s 0$ hàm số chỉ có giá trị %s nhất bằng "
             r"$%s$ nên tập giá trị là $%s$."
             % (a, dau_a, cuc, _xx6(yi),
                r"\left[%s;\ +\infty\right)" % _xx6(yi) if a > 0
                else r"\left(-\infty;\ %s\right]" % _xx6(yi))),
            (_ml(9, r"{$f\left(%s\right) > f\left(%s\right)$}"
             % (_xx6(xi + 1), _xx6(xi - 1))),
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
            (_ml(10, r"{Phương trình $f(x) = %s$ có hai nghiệm phân biệt}" % _xx6(yi)),
             r"Sai. Đường thẳng $y = %s$ đi qua đỉnh của parabol nên chỉ có "
             r"một điểm chung, phương trình có nghiệm kép $x = %s$."
             % (_xx6(yi), _xx6(xi))),
            (_ml(11, r"{Đồ thị hàm số không cắt trục hoành}"),
             r"Sai. $\Delta = \left(%d\right)^2 - 4\cdot %d\cdot %d = %d > 0$ "
             r"nên phương trình $f(x) = 0$ có hai nghiệm phân biệt, đồ thị "
             r"cắt trục hoành tại hai điểm." % (b, a, c, b * b - 4 * a * c)),
            (_ml(12, r"{Gọi $A$, $B$ là hai giao điểm của đồ thị với trục hoành thì "
             r"$AB = %d$}" % (d_ab // 2)),
             r"Sai. Hai giao điểm là $A\left(%d;\ 0\right)$ và "
             r"$B\left(%d;\ 0\right)$ nên $AB = %d$ (không phải một nửa)."
             % (x1, x2, d_ab)),
            (_ml(13, r"{Gọi $I$ là đỉnh, $A$, $B$ là hai giao điểm của đồ thị với "
             r"trục hoành thì tam giác $IAB$ có diện tích bằng $%d$}"
             % (d_ab * abs(yi_n))),
             r"Sai. $S = \dfrac{1}{2}\cdot AB\cdot d\left(I,\ Ox\right) = "
             r"\dfrac{1}{2}\cdot %d\cdot %d = %d$ (đã quên hệ số "
             r"$\dfrac{1}{2}$)." % (d_ab, abs(yi_n), dien_tich)),
            (_ml(80, r"{Tổng các hoành độ giao điểm của đồ thị với trục hoành bằng "
             r"$%d$}" % tong_sai),
             r"Sai. Theo định lí Viète, $x_1 + x_2 = -\dfrac{b}{a} = %d$, "
             r"không phải $%d$." % (tong, tong_sai)),
        ]
        # THÊM 29/12/2026 (cô Lan: mỗi ý nên có nhiều hơn 3 phát biểu đúng, 3 phát biểu sai)
        dau = 1 if a > 0 else -1
        ss1, ss2 = (">", "<") if a > 0 else ("<", ">")
        _nd6(ya_dung, ya_sai,
              mot_cach(r"Hoành độ đỉnh của đồ thị được tính theo công thức $x = -\dfrac{b}{2a}$ || Công thức tính hoành độ đỉnh của parabol là $x = -\dfrac{b}{2a}$"),
              [_ml(4, mot_cach(r"Hoành độ đỉnh của đồ thị được tính theo công thức $x = -\dfrac{b}{a}$ || Công thức tính hoành độ đỉnh của parabol là $x = -\dfrac{b}{a}$"))],
              r"Đỉnh của parabol $y = ax^2 + bx + c$ có hoành độ $-\dfrac{b}{2a}$.")
        _nd6(ya_dung, ya_sai,
              mot_cach(r"Hệ số tự do của hàm số bằng $%d$ || Hàm số có hệ số tự do $c = %d$") % (c,),
              [_ml(8, mot_cach(r"Hệ số tự do của hàm số bằng $%d$ || Hàm số có hệ số tự do $c = %d$") % (c_sai,))] if list(map(str, (c_sai,))) != list(map(str, (c,))) else [],
              r"Các hệ số là $a = %d$, $b = %d$, $c = %d$." % (a, b, c,))
        _nd6(yb_dung, yb_sai,
              mot_cach(r"Khi $x = 2$ thì $f(x) = %d$ || Ta có $f(2) = %d$") % (4 * a + 2 * b + c,),
              [_ml(80, mot_cach(r"Khi $x = 2$ thì $f(x) = %d$ || Ta có $f(2) = %d$") % (4 * a - 2 * b + c,))] if list(map(str, (4 * a - 2 * b + c,))) != list(map(str, (4 * a + 2 * b + c,))) else [],
              r"$f(2) = 4a + 2b + c = %d$." % (4 * a + 2 * b + c,))
        _nd6(yb_dung, yb_sai,
              mot_cach(r"Đỉnh của đồ thị cách trục hoành một khoảng bằng $%d$ || Khoảng cách từ đỉnh của parabol đến trục hoành là $%d$") % (abs(yi_n),),
              [mot_cach(r"Đỉnh của đồ thị cách trục hoành một khoảng bằng $%d$ || Khoảng cách từ đỉnh của parabol đến trục hoành là $%d$") % (abs(yi_n) + 1,)] if list(map(str, (abs(yi_n) + 1,))) != list(map(str, (abs(yi_n),))) else [],
              r"Tung độ đỉnh là $y_I = %s$ nên khoảng cách bằng $%d$." % (_xx6(yi), abs(yi_n),))
        _nd6(yc_dung, yc_sai,
              r"Hàm số %s trên khoảng $\left(-\infty;\ %s\right)$" % (bien_sai, _xx6(xi),),
              [_ml(4, r"Hàm số %s trên khoảng $\left(-\infty;\ %s\right)$" % (bien, _xx6(xi),))] if list(map(str, (bien, _xx6(xi),))) != list(map(str, (bien_sai, _xx6(xi),))) else [],
              r"Vì $a = %d$ nên bên trái đỉnh hàm số %s." % (a, bien_sai,))
        _nd6(yc_dung, yc_sai,
              mot_cach(r"So sánh hai giá trị của hàm số ta được $f\left(%s\right) %s f\left(%s\right)$ || Ta có $f\left(%s\right) %s f\left(%s\right)$") % (_xx6(xi + 3), ss1, _xx6(xi + 1),),
              [_ml(9, mot_cach(r"So sánh hai giá trị của hàm số ta được $f\left(%s\right) %s f\left(%s\right)$ || Ta có $f\left(%s\right) %s f\left(%s\right)$") % (_xx6(xi + 3), ss2, _xx6(xi + 1),))] if list(map(str, (_xx6(xi + 3), ss2, _xx6(xi + 1),))) != list(map(str, (_xx6(xi + 3), ss1, _xx6(xi + 1),))) else [],
              r"Hai điểm này cùng nằm bên phải đỉnh, ở đó hàm số %s." % (bien,))
        _nd6(yd_dung, yd_sai,
              mot_cach(r"Đường thẳng $y = %s$ cắt đồ thị tại hai điểm phân biệt || Đồ thị của hàm số và đường thẳng $y = %s$ có đúng hai điểm chung") % (_xx6(yi + dau),),
              [_ml(11, mot_cach(r"Đường thẳng $y = %s$ cắt đồ thị tại hai điểm phân biệt || Đồ thị của hàm số và đường thẳng $y = %s$ có đúng hai điểm chung") % (_xx6(yi - dau),))] if list(map(str, (_xx6(yi - dau),))) != list(map(str, (_xx6(yi + dau),))) else [],
              r"Đỉnh có tung độ $%s$ và bề lõm quay %s nên chỉ các đường thẳng $y = m$ nằm về phía bề lõm so với đỉnh mới cắt đồ thị tại hai điểm." % (_xx6(yi), lom,))
        _nd6(yd_dung, yd_sai,
              mot_cach(r"Tích các hoành độ giao điểm của đồ thị với trục hoành bằng $%d$ || Đồ thị cắt trục hoành tại hai điểm có tích hai hoành độ bằng $%d$") % (x1 * x2,),
              [_ml(80, mot_cach(r"Tích các hoành độ giao điểm của đồ thị với trục hoành bằng $%d$ || Đồ thị cắt trục hoành tại hai điểm có tích hai hoành độ bằng $%d$") % (-x1 * x2,))] if list(map(str, (-x1 * x2,))) != list(map(str, (x1 * x2,))) else [],
              r"Theo định lí Viète, $x_1x_2 = \dfrac{c}{a} = \dfrac{%d}{%d} = %d$." % (c, a, x1 * x2,))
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
            (_ml(3, r"{Biệt thức của tam thức là $\Delta = %d$}" % delta_sai),
             r"Sai. Công thức là $b^2 - 4ac$ chứ không phải $b^2 + 4ac$; "
             r"giá trị đúng là $%d$." % delta),
            (_ml(8, r"{Vì $\Delta = %d > 0$ nên $f(x) = 0$ có nghiệm kép}" % delta),
             r"Sai. Nghiệm kép chỉ xảy ra khi $\Delta = 0$; ở đây $\Delta > 0$ "
             r"nên có hai nghiệm phân biệt."),
            (_ml(4, r"{Nếu $\Delta < 0$ thì $f(x)$ trái dấu với hệ số $a$ với mọi "
             r"$x \in \mathbb{R}$}"),
             r"Sai. Khi $\Delta < 0$ tam thức luôn cùng dấu với $a$."),
            (_ml(4, r"{Nếu $\Delta = 0$ thì $f(x)$ trái dấu với hệ số $a$ với mọi "
             r"$x \ne -\dfrac{b}{2a}$}"),
             r"Sai. Khi $\Delta = 0$ tam thức cùng dấu với $a$ với mọi "
             r"$x \ne -\dfrac{b}{2a}$."),
            (_ml(1, r"{Hệ số $a$ của tam thức bằng $%d$}" % b if b != a else
             r"{Hệ số $a$ của tam thức bằng $%d$}" % (a + 1)),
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
            (_ml(6, r"{Tam thức vô nghiệm}"),
             r"Sai. $\Delta = %d > 0$ nên tam thức có hai nghiệm phân biệt."
             % delta),
            (_ml(80, r"{Tổng hai nghiệm của tam thức bằng $%d$}" % tong_sai),
             r"Sai. Theo định lí Viète, $x_1 + x_2 = -\dfrac{b}{a} = %d$, "
             r"không phải $%d$." % (tong, tong_sai)),
            (_ml(80, r"{Tích hai nghiệm của tam thức bằng $%d$}" % tich_sai),
             r"Sai. Theo định lí Viète, $x_1 x_2 = \dfrac{c}{a} = %d$, "
             r"không phải $%d$." % (tich, tich_sai)),
            (_ml(3, r"{Tại $x = %s$ thì $f(x)$ cùng dấu với $a$}" % _xx6(x1 + 1)),
             r"Sai. $x = %s$ nằm trong khoảng hai nghiệm $\left(%s;\ %s\right)$ "
             r"nên $f(x)$ trái dấu với $a$." % (_xx6(x1 + 1), s1, s2)),
            (_ml(6, r"{$x = %s$ là một nghiệm của tam thức}" % _xx6(x1 - 1)),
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
            (_ml(1, r"{$f(x)$ %s khi $x$ nằm trong khoảng hai nghiệm}" % ngoai),
             r"Sai. Trong khoảng hai nghiệm thì $f(x)$ %s, còn ngoài khoảng "
             r"hai nghiệm mới %s." % (trong, ngoai)),
            (_ml(1, r"{$f\left(%s\right)$ %s}" % (_xx6(xi), ngoai)),
             r"Sai. $x = %s$ nằm giữa hai nghiệm $%s$ và $%s$ nên $f(x)$ %s."
             % (_xx6(xi), s1, s2, trong)),
            (_ml(2, r"{Bất phương trình $f(x) %s 0$ có đúng $%d$ nghiệm nguyên}"
             % (op, N + 2)),
             r"Sai. Dấu $%s$ không lấy hai đầu mút nên chỉ có $%d$ số nguyên "
             r"trong khoảng $%s$." % (op, N, trong_mo)),
            (_ml(2, r"{Bất phương trình $f(x) %s 0$ có đúng $%d$ nghiệm nguyên}"
             % (op_le, N)),
             r"Sai. Dấu $%s$ lấy cả hai đầu mút $%s$ và $%s$ nên có $%d$ số "
             r"nguyên, không phải $%d$." % (op_le, s1, s2, N + 2, N)),
            (_ml(2, r"{Bất phương trình $f(x) %s 0$ và $f(x) %s 0$ có cùng tập "
             r"nghiệm}" % (op, op_le)),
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
            (_ml(3, r"{Bất phương trình $f(x) < 0$ vô nghiệm}"),
             r"Sai. Tam thức có hai nghiệm phân biệt nên nó đổi dấu, chắc "
             r"chắn có khoảng làm $f(x) < 0$; tập nghiệm là $%s$." % S_lt),
            (_ml(1, r"{Tập nghiệm của bất phương trình $f(x) < 0$ là $%s$}"
             % S_lt_sai),
             r"Sai. Với $a = %d %s 0$, $f(x) < 0$ khi $x \in %s$; tập đã cho "
             r"là tập của $f(x) > 0$." % (a, dau_a, S_lt)),
            (_ml(2, r"{Tập nghiệm của bất phương trình $f(x) \ge 0$ là $%s$}"
             % (ngoai_mo if a > 0 else trong_mo)),
             r"Sai. Bất phương trình có dấu $\ge$ nên phải lấy cả hai đầu "
             r"mút $%s$ và $%s$; tập nghiệm đúng là $%s$." % (s1, s2, S_ge)),
            (_ml(2, r"{Tập nghiệm của bất phương trình $f(x) \le 0$ là $%s$}"
             % (trong_mo if a > 0 else ngoai_mo)),
             r"Sai. Bất phương trình có dấu $\le$ nên phải lấy cả hai đầu "
             r"mút $%s$ và $%s$; tập nghiệm đúng là $%s$." % (s1, s2, S_le)),
            (_ml(3, r"{Bất phương trình $f(x) \ge 0$ nghiệm đúng với mọi $x \in "
             r"\mathbb{R}$}"),
             r"Sai. $\Delta = %d > 0$ nên tam thức đổi dấu, không thể "
             r"$f(x) \ge 0$ với mọi $x$." % delta),
        ]
        # THÊM 29/12/2026 (cô Lan: mỗi ý nên có nhiều hơn 3 phát biểu đúng, 3 phát biểu sai)
        yd6 = a * xi * xi + b * xi + c
        cuc6 = "nhỏ nhất" if a > 0 else "lớn nhất"
        S6 = sum(range(x1 + 1, x2))
        gg1, gg2 = (">", "<") if a > 0 else ("<", ">")
        _nd6(ya_dung, ya_sai,
              mot_cach(r"Hệ số $b$ của tam thức bằng $%d$ || Tam thức đã cho có $b = %d$") % (b,),
              [_ml(2, mot_cach(r"Hệ số $b$ của tam thức bằng $%d$ || Tam thức đã cho có $b = %d$") % (-b,))] if list(map(str, (-b,))) != list(map(str, (b,))) else [],
              r"Hệ số của $x$ là $%d$." % (b,))
        _nd6(ya_dung, ya_sai,
              mot_cach(r"Hệ số tự do của tam thức bằng $%d$ || Tam thức đã cho có $c = %d$") % (c,),
              [_ml(2, mot_cach(r"Hệ số tự do của tam thức bằng $%d$ || Tam thức đã cho có $c = %d$") % (-c,))] if list(map(str, (-c,))) != list(map(str, (c,))) else [],
              r"Hạng tử không chứa $x$ là $%d$." % (c,))
        _nd6(yb_dung, yb_sai,
              mot_cach(r"Giá trị của tam thức tại $x = %s$ bằng $0$ || Khi $x = %s$ thì $f(x) = 0$") % (s2,),
              [_ml(6, mot_cach(r"Giá trị của tam thức tại $x = %s$ bằng $0$ || Khi $x = %s$ thì $f(x) = 0$") % (_xx6(x2 + 1),))] if list(map(str, (_xx6(x2 + 1),))) != list(map(str, (s2,))) else [],
              r"Tam thức chỉ bằng $0$ tại $x = %s$ và $x = %s$." % (s1, s2,))
        _nd6(yb_dung, yb_sai,
              mot_cach(r"Nghiệm lớn hơn nghiệm nhỏ của tam thức $%d$ đơn vị || Hiệu giữa nghiệm lớn và nghiệm nhỏ của tam thức bằng $%d$") % (x2 - x1,),
              [_ml(1, mot_cach(r"Nghiệm lớn hơn nghiệm nhỏ của tam thức $%d$ đơn vị || Hiệu giữa nghiệm lớn và nghiệm nhỏ của tam thức bằng $%d$") % (x2 - x1 + 1,))] if list(map(str, (x2 - x1 + 1,))) != list(map(str, (x2 - x1,))) else [],
              r"Hai nghiệm là $%s$ và $%s$ nên hiệu bằng $%d$." % (s1, s2, x2 - x1,))
        _nd6(yc_dung, yc_sai,
              mot_cach(r"Với mọi $x > %s$ thì $f(x)$ luôn mang dấu của $a$ || Khi $x > %s$, giá trị $f(x)$ luôn cùng dấu với $a$") % (s2,),
              [_ml(1, mot_cach(r"Với mọi $x > %s$ thì $f(x)$ luôn mang dấu của $a$ || Khi $x > %s$, giá trị $f(x)$ luôn cùng dấu với $a$") % (s1,))] if list(map(str, (s1,))) != list(map(str, (s2,))) else [],
              r"$f(x)$ cùng dấu với $a$ khi $x < %s$ hoặc $x > %s$, trái dấu với $a$ khi $%s < x < %s$." % (s1, s2, s1, s2,))
        _nd6(yc_dung, yc_sai,
              mot_cach(r"Tổng các nghiệm nguyên của bất phương trình $f(x) %s 0$ bằng $%d$ || Cộng tất cả các nghiệm nguyên của bất phương trình $f(x) %s 0$ được $%d$") % (op, S6,),
              [mot_cach(r"Tổng các nghiệm nguyên của bất phương trình $f(x) %s 0$ bằng $%d$ || Cộng tất cả các nghiệm nguyên của bất phương trình $f(x) %s 0$ được $%d$") % (op, S6 + 1,)] if list(map(str, (op, S6 + 1,))) != list(map(str, (op, S6,))) else [],
              r"Tập nghiệm là $%s$; tổng các số nguyên thuộc khoảng này bằng $%d$." % (trong_mo, S6,))
        _nd6(yd_dung, yd_sai,
              mot_cach(r"Điều kiện cần và đủ để phương trình $f(x) = m$ có hai nghiệm phân biệt là $m %s %d$ || Muốn phương trình $f(x) = m$ có hai nghiệm phân biệt thì điều kiện cần và đủ là $m %s %d$") % (gg1, yd6,),
              [_ml(6, mot_cach(r"Điều kiện cần và đủ để phương trình $f(x) = m$ có hai nghiệm phân biệt là $m %s %d$ || Muốn phương trình $f(x) = m$ có hai nghiệm phân biệt thì điều kiện cần và đủ là $m %s %d$") % (gg2, yd6,))] if list(map(str, (gg2, yd6,))) != list(map(str, (gg1, yd6,))) else [],
              r"Phương trình viết lại thành $f(x) - m = 0$; biệt thức dương khi và chỉ khi $m %s %d$." % (gg1, yd6,))
        _nd6(yd_dung, yd_sai,
              r"Giá trị %s của $f(x)$ trên đoạn $%s$ bằng $%d$" % (cuc6, trong_dong, yd6,),
              [r"Giá trị %s của $f(x)$ trên đoạn $%s$ bằng $%d$" % (cuc6, trong_dong, 0,)] if list(map(str, (cuc6, trong_dong, 0,))) != list(map(str, (cuc6, trong_dong, yd6,))) else [],
              r"Hoành độ đỉnh $x = %d$ thuộc đoạn đó và $f\left(%d\right) = %d$; tại hai đầu mút $f(x) = 0$." % (xi, xi, yd6,))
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
        debai = (r"Một quả bóng được ném thẳng đứng lên cao, độ cao sau $t$ "
                 r"giây là $h(t) = -5t^2 + %dt$ (mét). Hỏi bóng ở độ cao "
                 r"lớn hơn $%d$ m trong bao nhiêu giây?" % (v0, h))
        giai = (r"$h(t) > %d \Leftrightarrow -5t^2 + %dt - %d > 0$."
                % (h, v0, h) +
                "\\\\\n"
                r"Tam thức có hai nghiệm $t = %d$, $t = %d$; hệ số "
                r"$a = -5 < 0$ nên tam thức dương ở trong khoảng hai nghiệm."
                % (t1, t2) +
                "\\\\\n"
                r"$t \in \left(%d;\ %d\right)$, dài $%d - %d = %d$ (giây)."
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
                r"Các số nguyên thuộc khoảng là $%s$, gồm $%d$ số."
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
                r"Các số nguyên thuộc khoảng là $%s$, gồm $%d$ số."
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
            cau_hoi = r"Công thức nào sau đây \textbf{không} cho ta $y$ là hàm số của $x$?"
        else:
            chon = random.sample(khong, 3)
            dung, nhieu, vd = random.choice(la_ham), [t[0] for t in chon], chon[0]
            cau_hoi = r"Công thức nào sau đây cho ta $y$ là hàm số của $x$?"
        if (dung, tuple(nhieu)) in da_co:
            continue
        da_co.add((dung, tuple(nhieu)))
        giai = (r"$y$ là hàm số của $x$ khi ứng với \textbf{mỗi} giá trị của $x$ thuộc tập xác định "
                r"chỉ có \textbf{đúng một} giá trị của $y$." "\\\\\n"
                r"Với công thức %s, lấy $x = %d$ thì %s, suy ra $y = %s$ hoặc $y = -%s$: một giá trị "
                r"của $x$ ứng với \textbf{hai} giá trị của $y$, nên $y$ không phải là hàm số của $x$."
                % (vd[0], vd[1], vd[2], vd[3], vd[3]) + "\\\\\n")
        if hoi_khong:
            giai += r"Với ba công thức còn lại, mỗi giá trị của $x$ chỉ cho đúng một giá trị của $y$."
        else:
            giai += (r"Hai công thức %s và %s cũng không cho hàm số vì lí do tương tự." % (nhieu[1], nhieu[2])
                     + "\\\\\n"
                     r"Với công thức %s, mỗi giá trị của $x$ chỉ cho đúng một giá trị của $y$, nên $y$ là "
                     r"hàm số của $x$." % dung)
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
            giai = (r"Hàm số xác định khi biểu thức dưới dấu căn không âm:" "\\\\\n"
                    r"$%s \ge 0 \Leftrightarrow x %s %d$." % (bt, r"\ge" if a > 0 else r"\le", r))
            if a < 0:
                giai += ("\\\\\n" r"(Chia hai vế cho số âm $%d$ thì bất phương trình đổi chiều.)" % a)
        else:
            ct = r"\dfrac{%d}{%s}" % (tu, bt)
            dung = tru_r
            nhieu = [_ml(80, r"$D = \mathbb{R} \setminus \left\{%d\right\}$" % (-r)),
                     _ml(7, r"$D = \left(%d;\ +\infty\right)$" % r), _ml(91, r"$D = \mathbb{R}$")]
            giai = (r"Hàm số xác định khi mẫu thức khác $0$:" "\\\\\n"
                    r"$%s \ne 0 \Leftrightarrow x \ne %d$." % (bt, r))
        giai += "\\\\\n" r"Vậy %s." % dung
        cauTN += MC_SA_answer_text(r"Tập xác định $D$ của hàm số $y = %s$ là" % ct, dung, nhieu, giai,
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
        debai = (r"Tập xác định của hàm số $y = \sqrt{%s}$ là nửa khoảng $%s$. Tìm số $m$." % (bt, tap))
        giai = (r"Hàm số xác định khi biểu thức dưới dấu căn không âm:" "\\\\\n"
                r"$%s \ge 0 \Leftrightarrow x %s %d$." % (bt, r"\ge" if a > 0 else r"\le", r) + "\\\\\n"
                r"Tập xác định là $%s$. Vậy $m = %d$." % (tap.replace("m", str(r)), r))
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
    return (r"Tập giá trị của hàm số gồm tung độ của tất cả các điểm thuộc đồ thị." "\\\\\n"
            r"Điểm thấp nhất của đồ thị có tung độ $%d$, điểm cao nhất có tung độ $%d$, và đồ thị là một "
            r"đường liền nét nên $y$ nhận mọi giá trị từ $%d$ đến $%d$." % (m, M, m, M) + "\\\\\n"
            r"Vậy tập giá trị của hàm số là $\left[%d;\ %d\right]$" % (m, M))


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
        debai = (r"Cho hàm số $y = f(x)$ xác định trên đoạn $\left[%d;\ %d\right]$ và có đồ thị như hình vẽ. "
                 r"Tập giá trị của hàm số là" % (xs[0], xs[-1]))
        giai = (_giai_tap_gia_tri6(m, M) + "." "\\\\\n"
                r"Chú ý: đoạn $\left[%d;\ %d\right]$ là tập xác định (đọc trên trục $Ox$), không phải tập "
                r"giá trị (đọc trên trục $Oy$)." % (xs[0], xs[-1]))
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
        debai = (r"Cho hàm số $y = f(x)$ xác định trên đoạn $\left[%d;\ %d\right]$ và có đồ thị như hình vẽ. "
                 r"Tập giá trị của hàm số có bao nhiêu số nguyên?" % (xs[0], xs[-1]))
        giai = (_giai_tap_gia_tri6(m, M) + ", có $%d$ số nguyên: $%s$."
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
        debai = (r"Hình nào sau đây \textbf{không} phải là đồ thị của một hàm số $y = f(x)$?" if hoi_khong else
                 r"Hình nào sau đây là đồ thị của một hàm số $y = f(x)$?")
        giai = (r"Mỗi giá trị $x$ thuộc tập xác định ứng với đúng một giá trị $y$, nên mọi đường thẳng song "
                r"song hoặc trùng với trục $Oy$ cắt đồ thị của hàm số tại \textbf{không quá một} điểm." "\\\\\n")
        giai += (r"Ở hình được chọn, có đường thẳng song song với trục $Oy$ cắt đường đã vẽ tại nhiều hơn một "
                 r"điểm, nên đó không phải là đồ thị của hàm số. Ba hình còn lại đều là đồ thị của hàm số."
                 if hoi_khong else
                 r"Chỉ có hình được chọn thoả mãn điều này. Ở ba hình còn lại, có đường thẳng song song với trục "
                 r"$Oy$ cắt đường đã vẽ tại nhiều hơn một điểm.")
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
        debai = r"Điểm nào sau đây thuộc đồ thị của hàm số $y = %s$?" % ct
        giai = (r"Điểm $\left(x_0;\ y_0\right)$ thuộc đồ thị của hàm số $y = f(x)$ khi và chỉ khi "
                r"$y_0 = f\left(x_0\right)$." "\\\\\n"
                r"Thay $x = %d$: $y = %s = %d$, nên điểm %s thuộc đồ thị." % (x0, thay(x0), y0, ten[0] % (x0, y0))
                + "\\\\\n"
                r"Ba điểm còn lại không thoả mãn, chẳng hạn với $x = %d$ thì $y = %s = %d \ne %d$."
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
        debai = r"Biết điểm $M\left(%d;\ m\right)$ thuộc đồ thị của hàm số $y = %s$. Tìm $m$." % (x0, ct)
        giai = (r"Điểm $M\left(%d;\ m\right)$ thuộc đồ thị nên $m$ là giá trị của hàm số tại $x = %d$:" % (x0, x0)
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
    debai = (r"Hàm số $y = f(x)$ được cho bằng bảng sau:" "\n" + bang + "\n"
             r"Tính $f\left(%d\right) + f\left(%d\right)$." % (X[u], X[v]))
    y2 = ("%d" if Y[v] >= 0 else r"\left(%d\right)") % Y[v]
    giai = (r"Giá trị $f\left(%d\right)$ là số ở dòng $y$, cùng cột với $x = %d$: $f\left(%d\right) = %d$."
            % (X[u], X[u], X[u], Y[u]) + "\\\\\n"
            r"Tương tự $f\left(%d\right) = %d$." % (X[v], Y[v]) + "\\\\\n"
            r"Vậy $f\left(%d\right) + f\left(%d\right) = %d + %s = %d$." % (X[u], X[v], Y[u], y2, kq))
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
    debai = (r"Cho hàm số $f(x) = \begin{cases} %s & \text{nếu } x < %d \\ %s & \text{nếu } x \ge %d \end{cases}$. "
             r"Tính $f\left(%d\right)$." % (bt1, moc, bt2, moc, x0))
    so = ("%d" if x0 >= 0 else r"\left(%d\right)") % x0
    if x0 < moc:
        thay = r"%d\cdot %s %s %d" % (a, so, "+" if b > 0 else "-", abs(b))
    else:
        thay = r"%s^2 %s %d" % (so, "+" if d > 0 else "-", abs(d))
    giai = (r"Vì $%d %s %d$ nên dùng công thức $f(x) = %s$:" % (x0, "<" if x0 < moc else r"\ge", moc,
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
        chieu, di = ("đồng biến", "lên") if tang else ("nghịch biến", "xuống")
        debai = (r"Cho hàm số $y = f(x)$ có đồ thị như hình vẽ. Hàm số %s trên khoảng nào sau đây?" % chieu)
        giai = (r"Hàm số %s trên khoảng mà đồ thị đi \textbf{%s} từ trái sang phải." % (chieu, di) + "\\\\\n"
                r"Trong bốn khoảng đã cho, đồ thị đi %s trên cả khoảng chỉ ở $%s$." % (di, _khoang6(x1, x2))
                + "\\\\\n"
                r"Trên khoảng $%s$ đồ thị vừa đi lên vừa đi xuống; trên hai khoảng còn lại đồ thị đi %s."
                % (_khoang6(*gop), "xuống" if tang else "lên"))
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
        chieu, di = ("đồng biến", "lên") if y2 > y1 else ("nghịch biến", "xuống")
        kq = a + b
        debai = (r"Cho hàm số $y = f(x)$ xác định trên đoạn $\left[%d;\ %d\right]$ và có đồ thị như hình vẽ. "
                 r"Khoảng dài nhất mà trên đó hàm số %s là $\left(a;\ b\right)$. Tính $a + b$." % (x0, x3, chieu))
        giai = (r"Hàm số %s trên khoảng mà đồ thị đi \textbf{%s} từ trái sang phải." % (chieu, di) + "\\\\\n"
                r"Nhìn hình, đồ thị đi %s trên khoảng $%s$, nên $a = %d$, $b = %d$." % (di, _khoang6(a, b), a, b)
                + "\\\\\n" r"Vậy $a + b = %d$." % kq)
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
    debai = (r"Cho hàm số $y = f(x)$ xác định trên đoạn $\left[%d;\ %d\right]$ và có đồ thị như hình vẽ. "
             r"Trên đoạn đó, hàm số đạt giá trị %s nhất tại $x$ bằng bao nhiêu?"
             % (xs[0], xs[-1], "lớn" if lon else "nhỏ"))
    giai = (r"Hàm số đạt giá trị %s nhất tại hoành độ của điểm \textbf{%s nhất} trên đồ thị."
            % (("lớn", "cao") if lon else ("nhỏ", "thấp")) + "\\\\\n"
            r"Điểm đó là $\left(%d;\ %d\right)$." % (x0, y0) + "\\\\\n"
            r"Vậy hàm số đạt giá trị %s nhất bằng $%d$ tại $x = %d$." % ("lớn" if lon else "nhỏ", y0, x0))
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
    return (r"Một hãng taxi tính tiền như sau: $1$ km đầu tiên giá $%d$ nghìn đồng; từ km thứ $2$ đến hết km thứ "
            r"$%d$ giá $%d$ nghìn đồng/km; từ km thứ $%d$ trở đi giá $%d$ nghìn đồng/km."
            % (t, B, p1, B + 1, p2))


def _ham_taxi6(t, p1, p2, B):
    return (r"Gọi $x$ (km) là quãng đường đi, $y$ (nghìn đồng) là số tiền phải trả. Ta có" "\\\\\n"
            r"$y = \begin{cases} %d & \text{nếu } 0 < x \le 1 \\ %d + %d\left(x - 1\right) & \text{nếu } 1 < x \le %d "
            r"\\ %d + %d\left(x - %d\right) & \text{nếu } x > %d \end{cases}$"
            % (t, t, p1, B, t + p1 * (B - 1), p2, B, B) + "\\\\\n"
            r"trong đó đi đủ $%d$ km phải trả $%d + %d\cdot %d = %d$ (nghìn đồng)."
            % (B, t, p1, B - 1, t + p1 * (B - 1)))


def _de_taxi_thuan6():
    t, p1, p2, B, them = _bo_taxi6()
    x, day = B + them, t + p1 * (B - 1)
    kq = day + p2 * them
    de = _loi_dan_taxi6(t, p1, p2, B) + r" Bạn An đi quãng đường $%d$ km." % x
    ung = [_ml(7, t + p1 * (x - 1)), _ml(8, t + p1 * B + p2 * them), _ml(7, t + p2 * (x - 1))]
    giai = (_ham_taxi6(t, p1, p2, B) + "\\\\\n"
            r"Vì $%d > %d$ nên $y = %d + %d\cdot\left(%d - %d\right) = %d$ (nghìn đồng)."
            % (x, B, day, p2, x, B, kq))
    return de, kq, _ba_nhieu6(kq, ung, buoc=lambda k: kq + 10 * k), giai


def L10_C6_B15_VD092_MC_A_02(socau, dang=1):
    r"""Tiền taxi (VD): hàm số bậc nhất trên từng khoảng, biết quãng đường tính số tiền."""
    cauTN = ""
    for _ in range(socau):
        de, kq, ung, giai = _de_taxi_thuan6()
        cauTN += MC_SA_answer_text(de + r" Số tiền An phải trả là", r"$%d$ nghìn đồng" % kq,
                                   [r"$%d$ nghìn đồng" % int(v) for v in ung], giai, 0, 0, dang)
    return cauTN


def L10_C6_B15_VD092_SA_A_02(socau, dang=2):
    r"""Trả lời ngắn - tiền taxi (VD), đơn vị nghìn đồng (cặp với MC_A_02)."""
    cau = ""
    for _ in range(socau):
        de, kq, ung, giai = _de_taxi_thuan6()
        cau += MC_SA_answer_const(de + r" Tính số tiền An phải trả (đơn vị: nghìn đồng).", kq, ung, giai, 0, 0, dang)
    return cau


def _de_taxi_nguoc6():
    t, p1, p2, B, them = _bo_taxi6()
    x, day = B + them, t + p1 * (B - 1)
    M = day + p2 * them
    de = _loi_dan_taxi6(t, p1, p2, B) + r" Bạn An đã trả $%d$ nghìn đồng cho một chuyến đi." % M
    ung = [_ml(4, them), x - 1, x + 1, B + them + 2]
    giai = (_ham_taxi6(t, p1, p2, B) + "\\\\\n"
            r"Vì $%d > %d$ nên An đã đi quá $%d$ km:" % (M, day, B) + "\\\\\n"
            r"$%d + %d\left(x - %d\right) = %d \Leftrightarrow x - %d = %d \Leftrightarrow x = %d$."
            % (day, p2, B, M, B, them, x))
    return de, x, _ba_nhieu6(x, ung), giai


def L10_C6_B15_VD092_MC_B_04(socau, dang=1):
    r"""Tiền taxi (VDC): biết số tiền, tìm quãng đường - phải xét số tiền thuộc khoảng nào."""
    cauTN = ""
    for _ in range(socau):
        de, kq, ung, giai = _de_taxi_nguoc6()
        cauTN += MC_SA_answer_text(de + r" Quãng đường An đã đi là", r"$%d$ km" % kq,
                                   [r"$%d$ km" % int(v) for v in ung], giai, 0, 0, dang)
    return cauTN


def L10_C6_B15_VD092_SA_B_04(socau, dang=2):
    r"""Trả lời ngắn - tiền taxi (VDC): biết số tiền, tìm quãng đường (cặp với MC_B_04)."""
    cau = ""
    for _ in range(socau):
        de, kq, ung, giai = _de_taxi_nguoc6()
        cau += MC_SA_answer_const(de + r" Tính quãng đường An đã đi (đơn vị: km).", kq, ung, giai, 0, 0, dang)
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
        giai = "\\\\\n".join("%d. %s" % (i + 1, "Đúng." if p[1] is None else "Sai. " + p[1] + ".")
                             for i, p in enumerate(pb))
        return dict(dan=dan + r" Trong các phát biểu sau, có bao nhiêu phát biểu \textbf{đúng}?" "\\\\\n" + liet,
                    mc="", sa="", kq=so_dung, nh=_nhieu6(so_dung, [(4 - so_dung, None)], lambda k: k % 5),
                    giai=giai + "\\\\\n" + r"Vậy có $%d$ phát biểu đúng." % so_dung)
    if hoi_sai:
        giai = r"Phát biểu đã chọn là phát biểu sai. Sửa lại: %s. Ba phát biểu còn lại đều đúng." % (
            pb[0][1][0].lower() + pb[0][1][1:] if pb[0][1][0] != "$" else pb[0][1])
        nh = [(p[0], 98) for p in pb[1:]]
    else:
        giai = (r"Phát biểu đã chọn là đúng. Ba phát biểu còn lại sai, sửa lại như sau:" "\\\\\n"
                + "\\\\\n".join(r"$\bullet$ %s." % p[1] for p in pb[1:]))
        nh = [(p[0], p[2]) for p in pb[1:]]
    return dict(dan=dan + r" Phát biểu nào sau đây \textbf{%s}?" % ("sai" if hoi_sai else "đúng"), mc="", sa="",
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
    return dict(dan=r"Parabol nào sau đây có trục đối xứng là đường thẳng %s?" % hoi, mc="", sa="",
                kq=pt(a, b, c), nh=nh, tho=True,
                giai=r"Parabol $y = ax^2 + bx + c$ có trục đối xứng là đường thẳng $x = -\dfrac{b}{2a}$." "\\\\\n"
                     r"Với parabol $y = %s$: $-\dfrac{b}{2a} = -\dfrac{%d}{2\cdot %s} = %d$, đúng yêu cầu." % (
                         _tam_thuc(a, b, c), b, _so6(a), xi) + "\\\\\n"
                     r"Ba parabol còn lại có trục đối xứng lần lượt là $x = %s$, $x = %s$, $x = %s$, không thoả mãn."
                     % tuple(_xx6(v) for v in sorted([-xi, xi / 2.0, -xi])))


def L10_C6_B16_NB096_MC_A_02(socau, dang=1):
    r"""Hỏi ngược: parabol nào có trục đối xứng $x = k$."""
    return _ra6(socau, _de_truc_nguoc6, "MC")


def _de_tung_do_dinh6():
    a, b, c, xi, yi = _bac_hai_dinh6(khac_0=False)
    return dict(dan=r"Parabol $y = %s$ có đỉnh $I$. Tìm tung độ của điểm $I$." % _tam_thuc(a, b, c), mc="", sa="",
                kq=yi, nh=_nhieu6(yi, [(xi, 3), (a * xi * xi - b * xi + c, 1), (c, None)], lambda k: yi + k),
                giai=_giai_xi6(a, b, xi) + "." "\\\\\n"
                     r"Tung độ đỉnh là giá trị của hàm số tại $x_I = %d$:" % xi + "\\\\\n"
                     r"$y_I = %s = %d$." % (_thay6(a, b, c, xi), yi))


def L10_C6_B16_NB096_SA_A_02(socau):
    r"""Trả lời ngắn: tung độ đỉnh của parabol."""
    return _ra6(socau, _de_tung_do_dinh6, "SA")


def _de_giao_oy6(mc):
    a, b, c, xi, yi = _bac_hai_dinh6(khac_0=False)
    if len({a, b, c, 0}) < 4:
        return _de_giao_oy6(mc)
    giai = (r"Giao điểm với trục tung có hoành độ $x = 0$. Thay $x = 0$ vào công thức: $y = %d$." % c + "\\\\\n")
    dan = r"Parabol $y = %s$ cắt trục tung tại điểm" % _tam_thuc(a, b, c)
    if mc:
        def d(x, y):
            return r"$\left(%d;\ %d\right)$" % (x, y)
        return dict(dan=dan + " có toạ độ là", mc="", sa="", kq=d(0, c), tho=True,
                    nh=[(d(c, 0), 5), (d(0, b), 5), (d(0, a), 5)],
                    giai=giai + r"Vậy parabol cắt trục tung tại điểm $\left(0;\ %d\right)$." % c)
    return dict(dan=dan + r" có tung độ bằng bao nhiêu?", mc="", sa="", kq=c, nh=[(b, 5), (a, 5), (xi, None)] if
                xi not in (a, b, c) else _nhieu6(c, [(b, 5), (a, 5)], lambda k: c + k),
                giai=giai + r"Vậy tung độ của giao điểm là $%d$." % c)


def L10_C6_B16_NB096_MC_B_01(socau, dang=1):
    r"""Giao điểm của parabol với trục tung."""
    return _ra6(socau, lambda: _de_giao_oy6(True), "MC")


def L10_C6_B16_NB096_SA_B_01(socau):
    r"""Trả lời ngắn: tung độ giao điểm của parabol với trục tung."""
    return _ra6(socau, lambda: _de_giao_oy6(False), "SA")


_KHO_PARABOL6 = {
    "dinh": ([r"Đỉnh của $(P)$ là điểm $I\left(-\dfrac{b}{2a};\ -\dfrac{\Delta}{4a}\right)$"],
             [(r"Đỉnh của $(P)$ là điểm $I\left(\dfrac{b}{2a};\ \dfrac{\Delta}{4a}\right)$",
               r"Đỉnh của $(P)$ là điểm $I\left(-\dfrac{b}{2a};\ -\dfrac{\Delta}{4a}\right)$"),
              (r"Đỉnh của $(P)$ là điểm $I\left(-\dfrac{\Delta}{4a};\ -\dfrac{b}{2a}\right)$",
               r"Đỉnh của $(P)$ là điểm $I\left(-\dfrac{b}{2a};\ -\dfrac{\Delta}{4a}\right)$")], 6),
    "truc": ([r"Trục đối xứng của $(P)$ là đường thẳng $x = -\dfrac{b}{2a}$"],
             [(r"Trục đối xứng của $(P)$ là đường thẳng $x = \dfrac{b}{2a}$",
               r"Trục đối xứng của $(P)$ là đường thẳng $x = -\dfrac{b}{2a}$"),
              (r"Trục đối xứng của $(P)$ là đường thẳng $y = -\dfrac{\Delta}{4a}$",
               r"Trục đối xứng của $(P)$ là đường thẳng $x = -\dfrac{b}{2a}$")], 6),
    "tung": ([r"$(P)$ cắt trục tung tại điểm có tung độ bằng $c$"],
             [(r"$(P)$ cắt trục tung tại điểm có tung độ bằng $b$",
               r"$(P)$ cắt trục tung tại điểm có tung độ bằng $c$"),
              (r"$(P)$ cắt trục tung tại điểm có tung độ bằng $a$",
               r"$(P)$ cắt trục tung tại điểm có tung độ bằng $c$")], 5),
    "lom": ([r"Nếu $a > 0$ thì $(P)$ có bề lõm quay lên trên", r"Nếu $a < 0$ thì $(P)$ có bề lõm quay xuống dưới"],
            [(r"Nếu $a > 0$ thì $(P)$ có bề lõm quay xuống dưới", r"Nếu $a > 0$ thì $(P)$ có bề lõm quay lên trên"),
             (r"Nếu $a < 0$ thì $(P)$ có bề lõm quay lên trên", r"Nếu $a < 0$ thì $(P)$ có bề lõm quay xuống dưới")], 6),
    "thuoc": ([r"Đỉnh của $(P)$ luôn nằm trên trục đối xứng của $(P)$"],
              [(r"Đỉnh của $(P)$ luôn nằm trên trục tung", r"Đỉnh của $(P)$ luôn nằm trên trục đối xứng của $(P)$"),
               (r"Đỉnh của $(P)$ luôn nằm trên trục hoành", r"Đỉnh của $(P)$ luôn nằm trên trục đối xứng của $(P)$")], 6),
}
_DAN_PARABOL6 = r"Cho parabol $(P)$: $y = ax^2 + bx + c$ $(a \ne 0)$ và $\Delta = b^2 - 4ac$."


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
    return dict(dan=r"Cho bảng giá trị của hàm số $y = %s$:" % _tam_thuc(a, b, c) + "\n" + bang + "\n",
                mc=r"Giá trị của $m$ bằng", sa=r"Tìm $m$.", kq=kq, nh=nh,
                giai=r"Ô cần tìm ứng với $x = %d$ nên $m$ là giá trị của hàm số tại $x = %d$:" % (x0, x0) + "\\\\\n"
                     r"$m = %s = %d$." % (_thay6(a, b, c, x0), kq) + "\\\\\n"
                     r"(Kiểm tra lại: hai giá trị của $x$ đối xứng nhau qua $x_I = %d$ cho cùng một giá trị của $y$.)" % xi)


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
    return dict(dan=r"Bảng biến thiên trong hình vẽ là của hàm số nào sau đây?", mc="", sa="", kq=pt(a, xi, yi),
                nh=nh, tho=True, hinh=_hinh_bang_bien_thien(a, b, c),
                giai=r"Từ bảng biến thiên: đỉnh của parabol là $I\left(%d;\ %d\right)$ và hàm số đạt giá trị %s nhất tại "
                     r"đỉnh nên $a %s 0$." % (xi, yi, "nhỏ" if a > 0 else "lớn", ">" if a > 0 else "<") + "\\\\\n"
                     r"Hàm số $y = %s$ có $a = %d %s 0$, " % (_tam_thuc(a, b, c), a, ">" if a > 0 else "<")
                     + _giai_xi6(a, b, xi) + r" và $y_I = %d$ nên thoả mãn." % yi + "\\\\\n"
                     r"Ba hàm số còn lại hoặc có dấu của $a$ không đúng, hoặc có đỉnh khác.")


def L10_C6_B16_TH094_MC_A_02(socau, dang=1):
    r"""Cho bảng biến thiên (hình), chọn hàm số tương ứng."""
    return _ra6(socau, _de_tu_bang_bien_thien6, "MC")


def _de_he_so_b6():
    a, b, c, xi, yi = _bac_hai_dinh6()
    return dict(dan=r"Hàm số $y = %s + bx + c$ có bảng biến thiên như hình vẽ. Tìm hệ số $b$." % _tam_thuc(a, 0, 0),
                mc="", sa="", kq=b, nh=_nhieu6(b, [(-b, 1), (-2 * a * yi, 2), (-a * xi, None), (xi, None)], lambda k: b + k),
                hinh=_hinh_bang_bien_thien(a, b, c),
                giai=r"Từ bảng biến thiên, đỉnh có hoành độ $x_I = %d$." % xi + "\\\\\n"
                     r"Mà $x_I = -\dfrac{b}{2a}$ nên $b = -2a\cdot x_I = -2\cdot %s\cdot %s = %d$." % (_so6(a), _so6(xi), b))


def L10_C6_B16_TH094_SA_A_02(socau):
    r"""Trả lời ngắn: cho bảng biến thiên (hình) và hệ số $a$, tìm $b$."""
    return _ra6(socau, _de_he_so_b6, "SA")


# ---------------------------------------------------------------------- TH095
def _de_chon_hinh6():
    a, b, c, xi, yi = _bac_hai_dinh6(ds_a=(-1, 1), m=3, n=3)
    h = _hinh_parabol_nho
    return dict(dan=r"Đồ thị của hàm số $y = %s$ là hình nào sau đây?" % _tam_thuc(a, b, c), mc="", sa="",
                kq=h(a, xi, yi), nh=[(h(-a, xi, yi), 1), (h(a, -xi, yi), 2), (h(a, xi, -yi), 3)], tho=True,
                giai=r"Vì $a = %d %s 0$ nên parabol có bề lõm quay %s." % (
                    a, ">" if a > 0 else "<", "lên trên" if a > 0 else "xuống dưới") + "\\\\\n"
                     + _giai_xi6(a, b, xi) + r"; $y_I = %s = %d$." % (_thay6(a, b, c, xi), yi) + "\\\\\n"
                     r"Vậy đồ thị là parabol có đỉnh $I\left(%d;\ %d\right)$, bề lõm quay %s." % (
                         xi, yi, "lên trên" if a > 0 else "xuống dưới"))


def L10_C6_B16_TH095_MC_A_02(socau, dang=1):
    r"""Cho công thức, chọn đồ thị đúng trong bốn hình vẽ."""
    return _ra6(socau, _de_chon_hinh6, "MC")


# ---------------------------------------------------------------------- TH097
def _de_don_dieu_do_thi6(mc):
    a, b, c, xi, yi = _bac_hai_dinh6(ds_a=(-1, 1), m=3, n=3)
    dong = random.choice([True, False])
    sang_phai = dong == (a > 0)          # khoảng (xi; +vc)
    ten = "đồng biến" if dong else "nghịch biến"

    def k(m, phai):
        return r"$\left(%d;\ +\infty\right)$" % m if phai else r"$\left(-\infty;\ %d\right)$" % m
    giai = (r"Đỉnh của parabol là $I\left(%d;\ %d\right)$ và bề lõm quay %s." % (
        xi, yi, "lên trên" if a > 0 else "xuống dưới") + "\\\\\n"
        r"Từ trái sang phải, đồ thị đi %s trên khoảng %s nên hàm số %s trên khoảng đó."
        % ("lên" if dong else "xuống", k(xi, sang_phai), ten))
    hinh = _hinh_parabol_luoi(a, xi, yi)
    if mc:
        # nhiễu phải SAI thật: khoảng cùng phía chỉ sai khi nó chứa đỉnh ở bên trong (khoảng con thì vẫn đơn điệu)
        ung = [(k(yi, p), 1) for p in (sang_phai, not sang_phai)
               if p != sang_phai or (yi < xi if sang_phai else yi > xi)]
        ung += [(k(-xi, p), 2) for p in (sang_phai, not sang_phai)
                if p != sang_phai or (-xi < xi if sang_phai else -xi > xi)]
        return dict(dan=r"Hàm số bậc hai $y = f(x)$ có đồ thị như hình vẽ. Hàm số %s trên khoảng nào sau đây?" % ten,
                    mc="", sa="", kq=k(xi, sang_phai), tho=True, hinh=hinh, giai=giai,
                    nh=_nhieu6(k(xi, sang_phai), [(k(xi, not sang_phai), 4)] + ung, lambda t: k(xi + t, not sang_phai)))
    m_khoang = r"\left(m;\ +\infty\right)" if sang_phai else r"\left(-\infty;\ m\right)"
    return dict(dan=r"Hàm số bậc hai $y = f(x)$ có đồ thị như hình vẽ. Biết $%s$ là khoảng lớn nhất mà trên đó hàm số %s. "
                    r"Tìm $m$." % (m_khoang, ten), mc="", sa="", kq=xi, hinh=hinh,
                giai=giai + "\\\\\n" r"Vậy $m = %d$." % xi,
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
    d = lambda u, v: r"$a %s 0$ và $c %s 0$" % (">" if u > 0 else "<", ">" if v > 0 else "<")
    return dict(dan=r"Hàm số $y = ax^2 + bx + c$ có đồ thị như hình vẽ. Khẳng định nào sau đây \textbf{đúng}?", mc="",
                sa="", kq=d(a, c), nh=[(d(-a, c), 5), (d(a, -c), 6), (d(-a, -c), 5)], tho=True,
                hinh=_hinh_parabol_luoi(a, xi, yi),
                giai=r"Bề lõm của parabol quay %s nên $a %s 0$." % (
                    ("lên trên", ">") if a > 0 else ("xuống dưới", "<")) + "\\\\\n"
                     r"Parabol cắt trục tung tại điểm có tung độ $c$; điểm này nằm phía %s trục hoành nên $c %s 0$."
                     % (("trên", ">") if c > 0 else ("dưới", "<")))


def L10_C6_B16_TH097_MC_A_03(socau, dang=1):
    r"""Đọc dấu của hệ số $a$ và $c$ từ đồ thị."""
    return _ra6(socau, _de_dau_a_c6, "MC")


def _de_xac_dinh6(mc):
    """Đồ thị có lưới của y = ax^2 + bx + c (biết a): tìm b và c."""
    while True:
        a, b, c, xi, yi = _bac_hai_dinh6(ds_a=(-1, 1), m=2, n=4)
        if abs(c - yi) <= 5 and b != c:
            break
    dan = r"Hàm số $y = %s + bx + c$ có đồ thị như hình vẽ." % _tam_thuc(a, 0, 0)
    giai = (r"Đồ thị cắt trục tung tại điểm $\left(0;\ %d\right)$ nên $c = %d$." % (c, c) + "\\\\\n"
            r"Đỉnh có hoành độ $x_I = %d$, mà $x_I = -\dfrac{b}{2a}$ nên $b = -2a\cdot x_I = -2\cdot %s\cdot %s = %d$."
            % (xi, _so6(a), _so6(xi), b))
    hinh = _hinh_parabol_luoi(a, xi, yi)
    if mc:
        d = lambda u, v: r"$b = %d$, $c = %d$" % (u, v)
        nh = _nhieu6(d(b, c), [(d(-b, c), 7), (d(b, yi), 8), (d(-b, yi), 7), (d(xi, yi), 8)])
        return dict(dan=dan + r" Giá trị của $b$ và $c$ là", mc="", sa="", kq=d(b, c), nh=nh, tho=True, hinh=hinh, giai=giai)
    kq = b + c
    return dict(dan=dan + r" Tính $b + c$.", mc="", sa="", kq=kq, hinh=hinh,
                nh=_nhieu6(kq, [(-b + c, 7), (b + yi, 8), (xi + yi, 8)], lambda t: kq + t),
                giai=giai + "\\\\\n" r"Vậy $b + c = %d + %s = %d$." % (b, _so6(c), kq))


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
    dan = (r"Một cầu treo có dây cáp chính dạng parabol, hai đầu dây gắn vào đỉnh hai trụ cầu cách nhau $%d$ m. Đỉnh trụ "
           r"cao $%d$ m so với mặt cầu; điểm thấp nhất của dây nằm chính giữa hai trụ và cách mặt cầu $%d$ m."
           % (2 * nua, H, thap))
    hoi = r" Tại vị trí trên mặt cầu cách điểm chính giữa cầu $%d$ m, dây cáp cao bao nhiêu mét so với mặt cầu?" % d
    g = math.gcd(H - thap, nua * nua)
    tu, mau = (H - thap) // g, nua * nua // g          # a = tu / mau, phân số tối giản
    kqs = _xx6(kq)
    nh = _nhieu6(kqs, [(_xx6(kq - thap), 1), (_xx6(thap + (H - thap) * d / float(nua), 1), 2),
                       (_xx6(H * d * d / float(nua * nua), 1), 1)], lambda k: _xx6(kq + k))
    return dict(dan=dan, mc=hoi, sa=hoi, kq=kqs, nh=nh, dv=" m",
                giai=r"Chọn hệ trục $Oxy$: gốc $O$ là điểm chính giữa cầu, trục $Ox$ nằm trên mặt cầu, đơn vị là mét." "\\\\\n"
                     r"Dây cáp là một phần của parabol có đỉnh $\left(0;\ %d\right)$ nên có phương trình $y = ax^2 + %d$."
                     % (thap, thap) + "\\\\\n"
                     r"Parabol đi qua đỉnh trụ $\left(%d;\ %d\right)$ nên $a\cdot %d^2 + %d = %d$, suy ra "
                     r"$a = \dfrac{%d}{%d}$." % (nua, H, nua, thap, H, tu, mau) + "\\\\\n"
                     r"Tại $x = %d$: $y = \dfrac{%d}{%d}\cdot %d^2 + %d = %s$ (m)." % (d, tu, mau, d, thap, kqs))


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
    dan = (r"Một chiếc cổng dạng parabol có hai chân cổng cách nhau $%d$ m. Tại vị trí trên mặt đất nằm giữa hai chân "
           r"cổng và cách một chân cổng $%d$ m, chiều cao từ mặt đất lên cổng là $%s$ m." % (L, x0, y0s))
    nh = _nhieu6(_xx6(h), [(_xx6(y0 * L / (2.0 * x0), 1), 2), (_xx6(y0 * L / float(x0), 1), 2), (_xx6(2 * y0, 1), None)],
                 lambda k: _xx6(h + k))
    g = math.gcd(4 * h, L * L)
    pa = r"\dfrac{%d}{%d}" % (4 * h // g, L * L // g)     # |a| = 4h / L^2, phân số tối giản
    return dict(dan=dan, mc=r" Chiều cao của cổng (tính từ mặt đất đến điểm cao nhất) là",
                sa=r" Tính chiều cao của cổng, tính từ mặt đất đến điểm cao nhất (đơn vị: mét).", kq=h, nh=nh, dv=" m",
                giai=r"Chọn hệ trục $Oxy$: gốc $O$ tại chân cổng nói trên, trục $Ox$ đi qua chân cổng còn lại, đơn vị là mét."
                     "\\\\\n"
                     r"Parabol đi qua $O\left(0;\ 0\right)$ và $\left(%d;\ 0\right)$ nên có dạng $y = ax\left(x - %d\right)$."
                     % (L, L) + "\\\\\n"
                     r"Tại $x = %d$ thì $y = %s$ nên $a\cdot %d\cdot\left(%d - %d\right) = %s$, suy ra $a = -%s$."
                     % (x0, y0s, x0, x0, L, y0s, pa) + "\\\\\n"
                     r"Điểm cao nhất ứng với $x = %d$: $y = -%s\cdot %d\cdot\left(%d - %d\right) = %d$ (m)."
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
    dan = (r"Bác Nam dùng $%d$ m lưới để rào một mảnh vườn hình chữ nhật. Một cạnh của mảnh vườn là bức tường có sẵn nên "
           r"chỉ cần rào ba cạnh còn lại." % L)
    nh = _nhieu6(S, [(L * L // 16, 4), (L * L // 4, 4), (L // 4, 3), (L // 2, 3)])
    return dict(dan=dan, mc=r" Diện tích lớn nhất của mảnh vườn là",
                sa=r" Tính diện tích lớn nhất của mảnh vườn (đơn vị: mét vuông).", kq=S, nh=nh, dv=r" m$^2$",
                giai=r"Gọi $x$ (m) là độ dài mỗi cạnh vuông góc với bức tường $\left(0 < x < %d\right)$. Cạnh song song với "
                     r"bức tường dài $%d - 2x$ (m)." % (L // 2, L) + "\\\\\n"
                     r"Diện tích mảnh vườn: $S = x\left(%d - 2x\right) = -2x^2 + %dx$." % (L, L) + "\\\\\n"
                     r"Đây là hàm số bậc hai có $a = -2 < 0$ nên $S$ lớn nhất khi $x = -\dfrac{%d}{2\cdot\left(-2\right)} = %d$ "
                     r"(thoả mãn)." % (L, L // 4) + "\\\\\n"
                     r"Khi đó $S = %d\cdot\left(%d - 2\cdot %d\right) = %d$ (m$^2$)." % (L // 4, L, L // 4, S))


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
    dan = (r"Một quả bóng được đá lên cao. Giả sử độ cao $h$ (mét) của quả bóng so với mặt đất sau $t$ giây được cho bởi "
           r"công thức $h = %s$." % ct)
    nh = _nhieu6(_xx6(kq), [(_xx6(t), 3), (_xx6(kq - h0), 1), (_xx6(-5 + v + h0), None), (_xx6(h0), None)],
                 lambda k: _xx6(kq + k))
    return dict(dan=dan, mc=r" Độ cao lớn nhất của quả bóng là",
                sa=r" Tính độ cao lớn nhất của quả bóng (đơn vị: mét).", kq=_xx6(kq), nh=nh, dv=" m",
                giai=r"$h$ là hàm số bậc hai của $t$ có $a = -5 < 0$ nên $h$ lớn nhất tại đỉnh:" "\\\\\n"
                     r"$t = -\dfrac{b}{2a} = -\dfrac{%d}{2\cdot\left(-5\right)} = %s$ (giây)." % (v, _xx6(t)) + "\\\\\n"
                     r"Độ cao lớn nhất: $h = -5\cdot %s^2 + %d\cdot %s + %s = %s$ (m)."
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
    return (r"Một câu lạc bộ kịch bán vé với giá $%d$ nghìn đồng thì mỗi buổi diễn có $%d$ người mua vé. Khảo sát cho thấy "
            r"cứ giảm giá vé $%d$ nghìn đồng thì có thêm $%d$ người mua vé." % (p0, n0, d, m))


def _giai_doanh_thu6(d, m, p0, n0):
    a, b, c = -d * m, p0 * m - d * n0, p0 * n0
    return a, b, c, (r"$y = \left(%d - %dx\right)\left(%d + %dx\right) = %s$ (nghìn đồng)"
                     % (p0, d, n0, m, _tam_thuc(a, b, c)))


def _de_doanh_thu6():
    d, m, k, p0, n0 = _bo_doanh_thu6()
    a, b, c, ct = _giai_doanh_thu6(d, m, p0, n0)
    kq = p0 - d * k
    nh = _nhieu6(kq, [(p0 - 2 * d * k, None), (k, 5), (kq + d, None), (kq - d, None)])
    return dict(dan=_loi_dan_ve6(d, m, p0, n0),
                mc=r" Để doanh thu mỗi buổi diễn lớn nhất, giá vé cần đặt là",
                sa=r" Tính giá vé để doanh thu mỗi buổi diễn lớn nhất (đơn vị: nghìn đồng).", kq=kq, nh=nh,
                dv=" nghìn đồng",
                giai=r"Gọi $x$ là số lần giảm giá, mỗi lần $%d$ nghìn đồng $\left(0 \le x < %s\right)$. Khi đó giá vé là "
                     r"$%d - %dx$ (nghìn đồng) và số người mua vé là $%d + %dx$." % (d, _xx6(p0 / float(d)), p0, d, n0, m)
                     + "\\\\\n" r"Doanh thu: " + ct + "." "\\\\\n"
                     r"Vì $a = %d < 0$ nên doanh thu lớn nhất khi $x = -\dfrac{%d}{2\cdot\left(%d\right)} = %d$."
                     % (a, b, a, k) + "\\\\\n"
                     r"Giá vé cần đặt: $%d - %d\cdot %d = %d$ (nghìn đồng)." % (p0, d, k, kq))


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
        ys = [(r"Gọi $x$ là số lần giảm giá vé, mỗi lần giảm $%d$ nghìn đồng. Viết công thức tính doanh thu $y$ (nghìn "
               r"đồng) của mỗi buổi diễn theo $x$." % d, "y = %s" % _tam_thuc(a, b, c),
               r"Sau $x$ lần giảm, giá vé là $%d - %dx$ (nghìn đồng), số người mua vé là $%d + %dx$." % (p0, d, n0, m)
               + "\\\\\n" + ct + "."),
              (r"Giá vé bằng bao nhiêu thì doanh thu mỗi buổi diễn lớn nhất? Tính doanh thu đó.",
               r"%d \text{ nghìn đồng; } %s \text{ nghìn đồng}" % (p0 - d * k, _tien6(a * k * k + b * k + c)),
               r"$y = %s$ là hàm số bậc hai có $a = %d < 0$ nên $y$ lớn nhất khi $x = -\dfrac{%d}{2\cdot\left(%d\right)} = %d$."
               % (_tam_thuc(a, b, c), a, b, a, k) + "\\\\\n"
               r"Giá vé khi đó: $%d - %d\cdot %d = %d$ (nghìn đồng)." % (p0, d, k, p0 - d * k) + "\\\\\n"
               r"Doanh thu lớn nhất: $%d\cdot\left(%d + %d\cdot %d\right) = %s$ (nghìn đồng)."
               % (p0 - d * k, n0, m, k, _tien6(a * k * k + b * k + c)))]
        cau += TL_answer_text(_loi_dan_ve6(d, m, p0, n0), ys, 0, 0, dong)
    return cau


def L10_C6_B16_VD098_TL_B_02(socau, dong=1):
    r"""Tự luận hai ý - rào vườn sát tường: a) (VD) lập công thức diện tích, b) (VDC) kích thước để diện tích lớn nhất."""
    cau = ""
    for L in random.sample(range(12, 84, 4), socau):
        S = L * L // 8
        ys = [(r"Gọi $x$ (m) là độ dài mỗi cạnh vuông góc với bức tường. Viết công thức tính diện tích $S$ (m$^2$) của mảnh "
               r"vườn theo $x$.", r"S = -2x^2 + %dx" % L,
               r"Cạnh song song với bức tường dài $%d - 2x$ (m), với $0 < x < %d$." % (L, L // 2) + "\\\\\n"
               r"$S = x\left(%d - 2x\right) = -2x^2 + %dx$." % (L, L)),
              (r"Tìm kích thước của mảnh vườn để diện tích lớn nhất và tính diện tích đó.",
               r"%d \text{ m, } %d \text{ m; } %d \text{ m}^2" % (L // 4, L // 2, S),
               r"$S = -2x^2 + %dx$ là hàm số bậc hai có $a = -2 < 0$ nên $S$ lớn nhất khi "
               r"$x = -\dfrac{%d}{2\cdot\left(-2\right)} = %d$ (thoả mãn)." % (L, L, L // 4) + "\\\\\n"
               r"Cạnh song song với bức tường: $%d - 2\cdot %d = %d$ (m)." % (L, L // 4, L // 2) + "\\\\\n"
               r"Diện tích lớn nhất: $%d\cdot %d = %d$ (m$^2$)." % (L // 4, L // 2, S))]
        cau += TL_answer_text(
            r"Bác Nam dùng $%d$ m lưới để rào một mảnh vườn hình chữ nhật. Một cạnh của mảnh vườn là bức tường có sẵn nên "
            r"chỉ cần rào ba cạnh còn lại." % L, ys, 0, 0, dong)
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
    return dict(dan=r"Tam thức bậc hai $f(x) = %s$ có các hệ số $a$, $b$, $c$ lần lượt là" % bt, mc="", sa="",
                kq=d(a, b, c), nh=nh, tho=True,
                giai=r"Viết lại theo luỹ thừa giảm dần của $x$: $f(x) = %s$." % _tam_thuc(a, b, c) + "\\\\\n"
                     r"Đối chiếu với $f(x) = ax^2 + bx + c$: %s." % d(a, b, c))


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
    giai = (r"Biểu thức $ax^2 + bx + c$ là tam thức bậc hai khi và chỉ khi $a \ne 0$." "\\\\\n")
    if mc:
        return dict(dan=r"Biểu thức $f(x) = %s$ là tam thức bậc hai (ẩn $x$) khi và chỉ khi" % bt, mc="", sa="", tho=True,
                    kq=r"$m \ne %d$" % k, nh=[(r"$m = %d$" % k, 6), (r"$m \ne %d$" % -k, 2), (r"$m > %d$" % k, 6)],
                    giai=giai + r"Ở đây $a = %s$ nên điều kiện là $%s \ne 0 \Leftrightarrow m \ne %d$." % (hs, hs, k))
    return dict(dan=r"Biểu thức $f(x) = %s$ (ẩn $x$) \textbf{không} phải là tam thức bậc hai khi $m$ bằng bao nhiêu?" % bt,
                mc="", sa="", kq=k, nh=_nhieu6(k, [(-k, 2), (q * k, None), (-q * k, 2)], lambda t: k + t),
                giai=giai + r"Do đó $f(x)$ không phải là tam thức bậc hai khi $%s = 0 \Leftrightarrow m = %d$." % (hs, k))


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
    return dict(dan=r"Biệt thức $\Delta$ của tam thức bậc hai $f(x) = %s$ " % _tam_thuc(a, b, c), mc="là",
                sa="bằng bao nhiêu?", kq=kq, nh=nh,
                giai=r"Tam thức có $a = %d$, $b = %d$, $c = %d$." % (a, b, c) + "\\\\\n"
                     r"$\Delta = b^2 - 4ac = %s^2 - 4\cdot %s\cdot %s = %d$." % (_so6(b), _so6(a), _so6(c), kq))


def L10_C6_B17_NB099_MC_B_01(socau, dang=1):
    r"""Biệt thức của tam thức bậc hai."""
    return _ra6(socau, _de_biet_thuc6, "MC")


def L10_C6_B17_NB099_SA_B_01(socau):
    r"""Trả lời ngắn: biệt thức của tam thức bậc hai (cặp với MC_B)."""
    return _ra6(socau, _de_biet_thuc6, "SA")


_HAI_NGHIEM6 = r"Nếu $\Delta > 0$ và $x_1 < x_2$ là hai nghiệm của $f(x)$ thì $f(x)$ %s dấu với $a$ với mọi $x \in %s$"
_TRONG6, _NGOAI6 = r"\left(x_1;\ x_2\right)", r"\left(-\infty;\ x_1\right) \cup \left(x_2;\ +\infty\right)"
_KHO_DAU6 = {
    "am": ([r"Nếu $\Delta < 0$ thì $f(x)$ cùng dấu với $a$ với mọi $x \in \mathbb{R}$"],
           [(r"Nếu $\Delta < 0$ thì $f(x)$ trái dấu với $a$ với mọi $x \in \mathbb{R}$",
             r"Nếu $\Delta < 0$ thì $f(x)$ cùng dấu với $a$ với mọi $x \in \mathbb{R}$"),
            (r"Nếu $\Delta < 0$ thì $f(x) < 0$ với mọi $x \in \mathbb{R}$",
             r"Nếu $\Delta < 0$ thì $f(x)$ cùng dấu với $a$ với mọi $x \in \mathbb{R}$")], 4),
    "khong": ([r"Nếu $\Delta = 0$ thì $f(x)$ cùng dấu với $a$ với mọi $x \ne -\dfrac{b}{2a}$"],
              [(r"Nếu $\Delta = 0$ thì $f(x)$ cùng dấu với $a$ với mọi $x \in \mathbb{R}$",
                r"Nếu $\Delta = 0$ thì $f(x)$ cùng dấu với $a$ với mọi $x \ne -\dfrac{b}{2a}$"),
               (r"Nếu $\Delta = 0$ thì $f(x)$ trái dấu với $a$ với mọi $x \ne -\dfrac{b}{2a}$",
                r"Nếu $\Delta = 0$ thì $f(x)$ cùng dấu với $a$ với mọi $x \ne -\dfrac{b}{2a}$")], 4),
    "trong": ([_HAI_NGHIEM6 % ("trái", _TRONG6)], [(_HAI_NGHIEM6 % ("cùng", _TRONG6), _HAI_NGHIEM6 % ("trái", _TRONG6))], 4),
    "ngoai": ([_HAI_NGHIEM6 % ("cùng", _NGOAI6)], [(_HAI_NGHIEM6 % ("trái", _NGOAI6), _HAI_NGHIEM6 % ("cùng", _NGOAI6))], 4),
}
_DAN_DAU6 = r"Cho tam thức bậc hai $f(x) = ax^2 + bx + c$ $(a \ne 0)$ có $\Delta = b^2 - 4ac$."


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
    ten = "dương" if s > 0 else "âm"
    return dict(dan=r"Tam thức bậc hai nào sau đây luôn nhận giá trị %s với mọi $x \in \mathbb{R}$?" % ten, mc="", sa="",
                kq=pt(am), nh=[(pt(khong), 5), (pt(duong), 5), (pt(nguoc), 4)], tho=True,
                giai=r"Tam thức luôn %s với mọi $x \in \mathbb{R}$ khi $a %s 0$ và $\Delta < 0$." % (ten, ">" if s > 0 else "<")
                     + "\\\\\n" + "\\\\\n".join(
                         r"$\bullet$ %s có $a = %d$, $\Delta = %d$: %s." % (pt(t), t[0], _delta6(t), kl) for t, kl in (
                             (am, "thoả mãn"), (khong, "bằng $0$ tại $x = %s$ nên không thoả mãn" % _xx6(-khong[1] / (2.0 * khong[0]))),
                             (duong, "có hai nghiệm phân biệt nên đổi dấu, không thoả mãn"),
                             (nguoc, "luôn %s, không thoả mãn" % ("âm" if s > 0 else "dương")))))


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
    return dict(dan=r"Bảng xét dấu trong hình vẽ là của tam thức bậc hai nào sau đây?", mc="", sa="", kq=pt(a, x1, x2),
                nh=[(pt(-a, x1, x2), 4), (pt(a, -x1, -x2), None), (pt(-a, -x1, -x2), 4)], tho=True,
                hinh=_hinh_bang_xet_dau("f(x)", [r"-\infty", _xx6(x1), _xx6(x2), r"+\infty"], [ng, tr, ng]),
                giai=r"Từ bảng xét dấu: $f(x)$ có hai nghiệm $x = %d$ và $x = %d$; ở ngoài khoảng hai nghiệm $f(x)$ mang dấu "
                     r"``$%s$'' nên $a %s 0$." % (x1, x2, ng, ">" if a > 0 else "<") + "\\\\\n"
                     r"Tam thức $%s$ có $a = %d %s 0$ và có hai nghiệm $%d$, $%d$ nên thoả mãn."
                     % (_tam_thuc(a, b, c), a, ">" if a > 0 else "<", x1, x2))


def L10_C6_B17_TH100_MC_A_03(socau, dang=1):
    r"""Cho bảng xét dấu (hình), chọn tam thức tương ứng."""
    return _ra6(socau, _de_tu_bang_xet_dau6, "MC")


def _de_khoang_dau6():
    a, b, c, x1, x2 = _bo_bac_hai_dep()
    x2 = x1 + random.randint(2, 9)
    b, c = -a * (x1 + x2), a * x1 * x2
    ten = "âm" if a > 0 else "dương"
    kq = x2 - x1
    return dict(dan=r"Tam thức bậc hai $f(x) = %s$ nhận giá trị %s khi và chỉ khi $x \in \left(m;\ n\right)$. Tính $n - m$."
                    % (_tam_thuc(a, b, c), ten), mc="", sa="", kq=kq,
                nh=_nhieu6(kq, [(x1 + x2, None), (-kq, None), (x2, None), (x1, None)], lambda t: kq + t),
                giai=r"$f(x) = 0$ có hai nghiệm $x_1 = %d$, $x_2 = %d$; hệ số $a = %d %s 0$." % (
                    x1, x2, a, ">" if a > 0 else "<") + "\\\\\n"
                     r"$f(x)$ trái dấu với $a$ khi $x$ nằm trong khoảng hai nghiệm, nên $f(x)$ %s khi và chỉ khi "
                     r"$x \in \left(%d;\ %d\right)$." % (ten, x1, x2) + "\\\\\n"
                     r"Vậy $m = %d$, $n = %d$ và $n - m = %d$." % (x1, x2, kq))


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
    giai = (r"$f(x)$ có $a = 1 > 0$ nên $f(x) > 0$ với mọi $x \in \mathbb{R}$ khi và chỉ khi $\Delta' < 0$." "\\\\\n"
            r"$\Delta' = %s < 0 \Leftrightarrow -%d < %s < %d%s$."
            % (dlt, k, mp, k, r" \Leftrightarrow %d < m < %d" % (lo, hi) if p else ""))
    dan = r"Cho tam thức bậc hai $f(x) = %s$, với $m$ là tham số. " % ct
    if mc:
        return dict(dan=dan + r"$f(x) > 0$ với mọi $x \in \mathbb{R}$ khi và chỉ khi", mc="", sa="", tho=True,
                    kq=r"$%d < m < %d$" % (lo, hi), giai=giai,
                    nh=[(r"$%d \le m \le %d$" % (lo, hi), 5), (r"$m < %d$ hoặc $m > %d$" % (lo, hi), 3), (r"$m < %d$" % hi, 5)])
    kq = hi - lo - 1
    return dict(dan=dan + r"Có bao nhiêu số nguyên $m$ để $f(x) > 0$ với mọi $x \in \mathbb{R}$?", mc="", sa="", kq=kq,
                nh=[(kq + 2, 5), (kq + 1, 1), (k - 1, None)],
                giai=giai + "\\\\\n" r"Các số nguyên $m$ thoả mãn: $%s$, có $%d$ số." % (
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
        giai = (r"Tam thức $%s$ có $\Delta = %d < 0$ và $a = %d %s 0$ nên luôn %s; do đó bất phương trình $%s %s 0$ vô "
                r"nghiệm." % (_tam_thuc(*am), _delta6(am), am[0], cung, "dương" if s > 0 else "âm", _tam_thuc(*am), trai)
                + "\\\\\n"
                r"Trong ba bất phương trình còn lại: %s có tập nghiệm $\mathbb{R}$; %s có nghiệm duy nhất $x = %s$; %s có vô "
                r"số nghiệm (nằm giữa hai nghiệm của tam thức)." % (nh[0][0], nh[1][0], h0, nh[2][0]))
        hoi = r"Bất phương trình nào sau đây vô nghiệm?"
    else:
        kq, nh = pt(am, cung), [(pt(am, trai), 3), (pt(khong, cung), 3), (pt(duong, cung), 3)]
        giai = (r"Tam thức $%s$ có $\Delta = %d < 0$ và $a = %d %s 0$ nên luôn %s; do đó bất phương trình $%s %s 0$ nghiệm "
                r"đúng với mọi $x \in \mathbb{R}$." % (_tam_thuc(*am), _delta6(am), am[0], cung, "dương" if s > 0 else "âm",
                                                       _tam_thuc(*am), cung) + "\\\\\n"
                r"Trong ba bất phương trình còn lại: %s vô nghiệm; %s không đúng tại $x = %s$; %s không đúng với các giá trị "
                r"$x$ nằm giữa hai nghiệm của tam thức." % (nh[0][0], nh[1][0], h0, nh[2][0]))
        hoi = r"Bất phương trình nào sau đây có tập nghiệm là $\mathbb{R}$?"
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
    return dict(dan=r"Tìm nghiệm nguyên %s nhất của bất phương trình $%s %s 0$." % ("lớn" if lon else "nhỏ", tt, dau),
                mc="", sa="", kq=kq, nh=_nhieu6(kq, [(kia, 2), (x1 + chat if lon else x2 - chat, None), (-kq, None)],
                                               lambda t: kq + 2 * t),
                giai=r"Tam thức $%s$ có hai nghiệm $x_1 = %d$, $x_2 = %d$ và $a = %d %s 0$." % (
                    tt, x1, x2, a, ">" if a > 0 else "<") + "\\\\\n"
                     r"Tập nghiệm của bất phương trình là $S = %s$." % S + "\\\\\n"
                     r"Nghiệm nguyên %s nhất là $%d$." % ("lớn" if lon else "nhỏ", kq))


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
    giai = (r"$%s %s %s \Leftrightarrow %s %s 0$." % (_tam_thuc(a, b1, c1), dau, vp, _tam_thuc(a, b, c), dau) + "\\\\\n"
            r"Tam thức $%s$ có hai nghiệm $x_1 = %d$, $x_2 = %d$ và $a = %d %s 0$." % (
                _tam_thuc(a, b, c), x1, x2, a, ">" if a > 0 else "<") + "\\\\\n"
            r"Vậy tập nghiệm của bất phương trình là $S = %s$." % tap(trong, chat))
    if mc:
        return dict(dan=r"Tập nghiệm $S$ của bất phương trình %s là" % de, mc="", sa="", tho=True, giai=giai,
                    kq="$S = %s$" % tap(trong, chat),
                    nh=[("$S = %s$" % tap(not trong, chat), 1), ("$S = %s$" % tap(trong, not chat), 2),
                        ("$S = %s$" % tap(not trong, not chat), 1)])
    lo, hi = (x1 + 1, x2 - 1) if chat else (x1, x2)
    kq = hi - lo + 1
    return dict(dan=r"Bất phương trình %s có bao nhiêu nghiệm nguyên?" % de, mc="", sa="", kq=kq,
                nh=_nhieu6(kq, [(x2 - x1 + 1 if chat else x2 - x1 - 1, 2), (x2 - x1, 5)], lambda t: kq + 2 + t),
                giai=giai + "\\\\\n" r"Các nghiệm nguyên: $%s$, có $%d$ số." % (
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
    giai = (r"Nghiệm của bất phương trình $f(x) %s 0$ là hoành độ các điểm của đồ thị nằm phía %s trục hoành%s." % (
        dau, "dưới" if nho else "trên", "" if chat else " hoặc nằm trên trục hoành") + "\\\\\n"
        r"Đồ thị cắt trục hoành tại $x = %d$ và $x = %d$." % (x1, x2) + "\\\\\n"
        r"Nhìn hình, tập nghiệm là $S = %s$." % tap(trong, chat))
    dan = r"Hàm số bậc hai $y = f(x)$ có đồ thị như hình vẽ. "
    hinh = _hinh_parabol_luoi(a, xi, yi)
    if mc:
        return dict(dan=dan + r"Tập nghiệm $S$ của bất phương trình $f(x) %s 0$ là" % dau, mc="", sa="", tho=True, hinh=hinh,
                    kq="$S = %s$" % tap(trong, chat), giai=giai,
                    nh=[("$S = %s$" % tap(not trong, chat), 3), ("$S = %s$" % tap(trong, not chat), 2),
                        ("$S = %s$" % tap(not trong, not chat), 3)])
    lo, hi = (x1 + 1, x2 - 1) if chat else (x1, x2)
    kq = hi - lo + 1
    return dict(dan=dan + r"Bất phương trình $f(x) %s 0$ có bao nhiêu nghiệm nguyên?" % dau, mc="", sa="", kq=kq, hinh=hinh,
                nh=_nhieu6(kq, [(x2 - x1 + 1 if chat else x2 - x1 - 1, 2), (x2 - x1, 1)], lambda t: kq + 2 + t),
                giai=giai + "\\\\\n" r"Các nghiệm nguyên: $%s$, có $%d$ số." % (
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
        vi_tri = r"Đồ thị nằm hoàn toàn phía %s trục hoành nên $f(x) %s 0$ với mọi $x \in \mathbb{R}$." % (
            ("trên", ">") if a > 0 else ("dưới", "<"))
    else:
        kq = (bo if chat else R) if cung else (rong if chat else mot)
        vi_tri = (r"Đồ thị tiếp xúc với trục hoành tại $x = %d$, các điểm còn lại đều nằm phía %s trục hoành: $f(%d) = 0$ và "
                  r"$f(x) %s 0$ với mọi $x \ne %d$." % (xi, "trên" if a > 0 else "dưới", xi, ">" if a > 0 else "<", xi))
    return dict(dan=r"Hàm số bậc hai $y = f(x)$ có đồ thị như hình vẽ. Tập nghiệm $S$ của bất phương trình $f(x) %s 0$ là" % dau,
                mc="", sa="", kq=kq, nh=[(t, 4) for t in (R, rong, mot, bo) if t != kq], tho=True,
                hinh=_hinh_parabol_luoi(a, xi, yi, 4), giai=vi_tri + "\\\\\n" + r"Vậy %s." % kq)


def L10_C6_B17_TH102_MC_A_03(socau, dang=1):
    r"""Đọc tập nghiệm khi parabol tiếp xúc hoặc không cắt trục hoành."""
    return _ra6(socau, _de_tiep_xuc6, "MC")


# ---------------------------------------------------------------------- VD103
def _de_manh_vuon6(mc):
    r = random.randint(3, 15)
    s = random.choice([v for v in range(2 * r + 4, 2 * r + 24)])
    S, d = r * (s - r), s - r
    dan = (r"Một mảnh vườn hình chữ nhật có chu vi $%d$ m và diện tích không nhỏ hơn $%d$ m$^2$." % (2 * s, S))
    giai = (r"Gọi $x$ (m) là độ dài một cạnh $\left(0 < x < %d\right)$, cạnh kia dài $%d - x$ (m)." % (s, s) + "\\\\\n"
            r"Theo đề bài: $x\left(%d - x\right) \ge %d \Leftrightarrow -x^2 + %dx - %d \ge 0$." % (s, S, s, S) + "\\\\\n"
            r"Tam thức $-x^2 + %dx - %d$ có hai nghiệm $%d$ và $%d$, hệ số $a = -1 < 0$ nên $%d \le x \le %d$."
            % (s, S, r, d, r, d))
    if mc:
        return dict(dan=dan + r" Gọi $x$ (m) là độ dài một cạnh của mảnh vườn. Tất cả các giá trị có thể của $x$ là", mc="",
                    sa="", kq=r"$%d \le x \le %d$" % (r, d), tho=True, giai=giai,
                    nh=[(r"$%d < x < %d$" % (r, d), 5), (r"$0 < x \le %d$ hoặc $%d \le x < %d$" % (r, d, s), 4),
                        (r"$0 < x \le %d$" % d, 1)])
    return dict(dan=dan + r" Hỏi mỗi cạnh của mảnh vườn dài ít nhất bao nhiêu mét?", mc="", sa="", kq=r,
                nh=_nhieu6(r, [(d, 1), (s, None), (d - r, 1)], lambda t: r + t),
                giai=giai + "\\\\\n" r"Vậy mỗi cạnh dài ít nhất $%d$ m." % r)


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
    return (r"Một tiệm bánh làm mỗi chiếc bánh hết $%d$ nghìn đồng. Nếu bán mỗi chiếc với giá $x$ nghìn đồng thì mỗi ngày tiệm "
            r"bán được $%d - %dx$ chiếc." % (v, A, B))


def _giai_loi_nhuan6(B, v, r1, r2, A, L):
    b, c = A + B * v, -A * v
    return (r"Bán một chiếc bánh lãi $x - %d$ (nghìn đồng) nên lợi nhuận mỗi ngày là" % v + "\\\\\n"
            r"$y = \left(x - %d\right)\left(%d - %dx\right) = %s$ (nghìn đồng)." % (v, A, B, _tam_thuc(-B, b, c)),
            r"$y \ge %d \Leftrightarrow %s \ge 0$." % (L, _tam_thuc(-B, b, c - L)) + "\\\\\n"
            r"Tam thức có hai nghiệm $x = %d$ và $x = %d$, hệ số $a = -%d < 0$ nên $%d \le x \le %d$."
            % (r1, r2, B, r1, r2))


def _de_loi_nhuan6(mc):
    B, v, r1, r2, A, L = _bo_loi_nhuan6()
    g1, g2 = _giai_loi_nhuan6(B, v, r1, r2, A, L)
    dan = _loi_dan_banh6(B, v, A)
    if mc:
        return dict(dan=dan + r" Để lợi nhuận mỗi ngày không thấp hơn $%d$ nghìn đồng thì giá bán $x$ phải thoả mãn" % L,
                    mc="", sa="", kq=r"$%d \le x \le %d$" % (r1, r2), tho=True, giai=g1 + "\\\\\n" + g2,
                    nh=[(r"$%d < x < %d$" % (r1, r2), 5), (r"$x \le %d$ hoặc $x \ge %d$" % (r1, r2), 4), (r"$x \ge %d$" % r1, 1)])
    return dict(dan=dan + r" Để lợi nhuận mỗi ngày không thấp hơn $%d$ nghìn đồng thì giá bán mỗi chiếc bánh cao nhất là bao "
                r"nhiêu nghìn đồng?" % L, mc="", sa="", kq=r2,
                nh=_nhieu6(r2, [(r1, 1), ((r1 + r2) // 2, None), (r2 - v, 3)], lambda t: r2 + t),
                giai=g1 + "\\\\\n" + g2 + "\\\\\n" r"Vậy giá bán cao nhất là $%d$ nghìn đồng." % r2)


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
        ys = [(r"Viết công thức tính lợi nhuận $y$ (nghìn đồng) mỗi ngày của tiệm theo $x$.",
               "y = %s" % _tam_thuc(-B, A + B * v, -A * v), g1),
              (r"Giá bán $x$ nằm trong khoảng nào thì lợi nhuận mỗi ngày không thấp hơn $%d$ nghìn đồng?" % L,
               r"%d \le x \le %d" % (r1, r2), g2 + "\\\\\n"
               r"Vậy giá bán mỗi chiếc bánh từ $%d$ nghìn đồng đến $%d$ nghìn đồng." % (r1, r2))]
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
    return (r"Bình phương hai vế: $%s = %s \Leftrightarrow %s = 0 \Leftrightarrow x = %d$ hoặc $x = %d$."
            % (_tam_thuc(*p), _tam_thuc(*q), _tam_thuc(*h), hq[0], hq[1]) + "\\\\\n"
            r"Thử lại, giá trị của $%s$ tại từng nghiệm:" % _tam_thuc(*q) + "\\\\\n"
            + "\\\\\n".join(r"$\bullet$ $x = %d$: bằng $%s$ nên %s." % (
                x, "%d %s 0" % (f[x], ">" if f[x] > 0 else "<") if f[x] else "0", "nhận" if f[x] >= 0 else "loại")
                for x in hq))


def _de_hai_can6(mc):
    t = _pt_hai_tam_thuc6()
    p, q, h, hq, that, f = t
    pt = r"\sqrt{%s} = \sqrt{%s}" % (_tam_thuc(*p), _tam_thuc(*q))
    if mc:
        return dict(dan=r"Tập nghiệm $S$ của phương trình $%s$ là" % pt, mc="", sa="", kq=_tap6(that), tho=True,
                    nh=_nhieu_nghiem6(hq, that), giai=_giai_hai_can6(*t) + "\\\\\n" r"Vậy %s." % _tap6(that))
    kq = max(that)
    khac = min(hq) if kq == hq[1] else hq[1]
    return dict(dan=r"Tìm nghiệm lớn nhất của phương trình $%s$." % pt, mc="", sa="", kq=kq,
                nh=_nhieu6(kq, [(khac, 1 if khac not in that else None), (-kq, 3), (hq[0] + hq[1], None)], lambda u: kq + u),
                giai=_giai_hai_can6(*t) + "\\\\\n" r"Vậy nghiệm lớn nhất của phương trình là $x = %d$." % kq)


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
    return dict(dan=r"Số nghiệm của phương trình $%s$ " % pt, mc="là", sa="bằng bao nhiêu?", kq=kq, nh=_nh_so_nghiem6(kq),
                giai=_giai_hai_can6(*t) + "\\\\\n" + (r"Vậy phương trình có $%d$ nghiệm." % kq if kq else
                                                      r"Vậy phương trình vô nghiệm, số nghiệm bằng $0$."))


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
    return (r"Bình phương hai vế: $%s = \left(%s\right)^2 \Leftrightarrow %s = 0 \Leftrightarrow x = %d$ hoặc $x = %d$."
            % (_tam_thuc(*p), vp, _tam_thuc(*h), hq[0], hq[1]) + "\\\\\n"
            r"Vế trái không âm nên vế phải $%s$ phải không âm. Thử lại:" % vp + "\\\\\n"
            + "\\\\\n".join(r"$\bullet$ $x = %d$: vế phải bằng $%d$ nên %s." % (
                x, f[x], "nhận" if f[x] >= 0 else "loại") for x in hq))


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
        return dict(dan=r"Tập nghiệm $S$ của phương trình $%s$ là" % pt, mc="", sa="", kq=_tap6(that), tho=True,
                    nh=_nhieu_nghiem6(hq, that), giai=giai + "\\\\\n" r"Vậy %s." % _tap6(that))
    kq = that[0]
    loai_ = [x for x in hq if x != kq][0]
    return dict(dan=r"Tìm nghiệm của phương trình $%s$." % pt, mc="", sa="", kq=kq,
                nh=_nhieu6(kq, [(loai_, 4), (-kq, 3), (hq[0] + hq[1], None)], lambda u: kq + u),
                giai=giai + "\\\\\n" r"Vậy phương trình có nghiệm $x = %d$." % kq)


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
    return dict(dan=r"Số nghiệm của phương trình $%s$ " % pt, mc="là", sa="bằng bao nhiêu?", kq=kq, nh=_nh_so_nghiem6(kq),
                giai=_giai_can_nhi_thuc6(*t) + "\\\\\n" + (r"Vậy phương trình có $%d$ nghiệm." % kq if kq else
                                                           r"Vậy phương trình vô nghiệm, số nghiệm bằng $0$."))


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
    return dict(dan=r"Phương trình $\sqrt{%s} = %s$ tương đương với hệ nào sau đây?" % (f, g), mc="", sa="", tho=True,
                kq=he(r"%s \ge 0" % g, "%s = %s" % (f, vuong)),
                nh=[(he(r"%s \ge 0" % f, "%s = %s" % (f, vuong)), 4), (he(r"%s \ge 0" % g, "%s = %s" % (f, g)), 5),
                    (he(r"%s \le 0" % g, "%s = %s" % (f, vuong)), 4)],
                giai=r"Vế trái là căn bậc hai nên không âm, do đó vế phải phải không âm: $%s \ge 0$." % g + "\\\\\n"
                     r"Khi đó bình phương hai vế ta được phương trình tương đương $%s = %s$." % (f, vuong) + "\\\\\n"
                     r"Không cần thêm điều kiện $%s \ge 0$ vì biểu thức này bằng một bình phương nên đã không âm." % f)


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
    return (r"Giải bất phương trình $%s %s 0$." % (tt, dau), "S = " + S,
            r"Tam thức $%s$ có hai nghiệm $x_1 = %d$, $x_2 = %d$ và hệ số $a = %d %s 0$." % (
                tt, x1, x2, a, ">" if a > 0 else "<") + "\\\\\n"
            r"Tam thức %s dấu với $a$ khi $x$ nằm %s khoảng hai nghiệm." % (("trái", "trong") if trong else ("cùng", "ngoài"))
            + "\\\\\n" r"Vậy tập nghiệm của bất phương trình là $S = %s$." % S)


def _de_tl_bbt_can6():
    a, b, c, xi, yi = _bac_hai_dinh6()
    t = _pt_can_nhi_thuc6(1)
    cuc = "nhỏ" if a > 0 else "lớn"
    pt = r"\sqrt{%s} = %s" % (_tam_thuc(*t[0]), _tam_thuc_bac_nhat6(t[1], t[2]))
    return (r"Thực hiện các yêu cầu sau.",
            [(r"Lập bảng biến thiên của hàm số $y = %s$. Từ đó tìm giá trị %s nhất của hàm số." % (_tam_thuc(a, b, c), cuc),
              r"\text{Giá trị %s nhất bằng } %d \text{ tại } x = %d" % (cuc, yi, xi),
              r"Hàm số có $a = %d %s 0$; đỉnh có %s, $y_I = %d$." % (a, ">" if a > 0 else "<", _giai_xi6(a, b, xi), yi)
              + "\\\\\n" r"Bảng biến thiên:" "\\\\\n" + _hinh_bang_bien_thien(a, b, c) + "\\\\\n"
              r"Vậy giá trị %s nhất của hàm số bằng $%d$, đạt được khi $x = %d$." % (cuc, yi, xi)),
             (r"Giải phương trình $%s$." % pt, r"x = %d" % t[5][0],
              _giai_can_nhi_thuc6(*t) + "\\\\\n" r"Vậy phương trình có nghiệm $x = %d$." % t[5][0])])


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
    return (r"Cho hàm số $y = %s$." % _tam_thuc(a, b, c),
            [(r"Vẽ đồ thị của hàm số.", r"\text{Parabol có đỉnh } I\left(%d;\ %d\right)" % (xi, yi),
              r"Đồ thị là parabol có đỉnh $I\left(%d;\ %d\right)$, trục đối xứng $x = %d$, bề lõm quay %s." % (
                  xi, yi, xi, "lên trên" if a > 0 else "xuống dưới") + "\\\\\n"
              r"Parabol đi qua các điểm: %s." % ", ".join(r"$\left(%d;\ %d\right)$" % t for t in cac if t[0] != xi) + "\\\\\n"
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
    return (r"Thực hiện các yêu cầu sau.",
            [_y_giai_bpt6(a, b, c, x1, x2),
             (r"Giải phương trình $%s$." % pt, r"x = %d" % t[4][0],
              _giai_hai_can6(*t) + "\\\\\n" r"Vậy phương trình có nghiệm $x = %d$." % t[4][0])])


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
    dan = mot_cach(r"Bảng sau cho biết các giá trị tương ứng của hai đại lượng $x$ và $y$, trong đó $y$ là hàm số của $x$. || "
                   r"Hàm số $y = f(x)$ được cho bởi bảng giá trị sau.") + bang
    giai = (r"Tập xác định gồm các giá trị của $x$ trong bảng: $%s$." % _tap_so6(X) + _XD6
            + r"Tập giá trị gồm các giá trị của $y$ trong bảng, mỗi giá trị chỉ ghi một lần: $%s$." % _tap_so6(Y))
    if not mc:
        return dict(dan=dan, mc="", sa=r"Tập giá trị của hàm số có bao nhiêu phần tử?", kq=4,
                    nh=[(6, 12), (Y[-1] - Y[0] + 1, 10), (8, None), (3, None)], giai=giai + _XD6 + r"Vậy tập giá trị có $4$ phần tử.")
    hoi_gt = random.choice([True, False])
    dung, kia = (Y, X) if hoi_gt else (X, Y)
    b = lambda s: "$%s$" % s
    nh = [(b(_tap_so6(kia)), 2), (b(_doan6(dung[0], dung[-1])), 10), (b(_tap_so6([dung[0], dung[-1]])), 11)]
    return dict(dan=dan, mc=(r"Tập giá trị của hàm số là" if hoi_gt else r"Tập xác định của hàm số là"), sa="",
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
        giai = (r"Hàm số xác định khi $%s \ne 0 \Leftrightarrow x \ne %d$ và $x \ne %d$."
                % (_tam_thuc(1, -r1 - r2, r1 * r2), r1, r2))
        if p == r1:
            giai += _XD6 + r"Không rút gọn phân thức trước khi tìm tập xác định, vì như thế sẽ bỏ sót điều kiện $x \ne %d$." % r1
        kq = R + r" \setminus " + _tap_so6([r1, r2])
        nh = [(b(R + r" \setminus " + _tap_so6([r2 if p == r1 else r1])), 13), (b(R + r" \setminus " + _tap_so6([-r2, -r1])), 80),
              (b(R), 91), (b(_doan6(r1, r2, False)), None)]
        sa = (r"Biết tập xác định của hàm số $y = %s$ là $\mathbb{R} \setminus \left\{m;\ n\right\}$ với $m < n$. Tính $n - m$."
              % ct, r2 - r1, [(abs(r1 + r2), 80), (r2, 13), (r1 * r2, None)], r"Vậy $n - m = %d - %s = %d$." % (r2, _so6(r1), r2 - r1))
    elif kieu == "canmau":
        a, r = random.choice([1, 2, 3, -1, -2]), random.choice([v for v in range(-6, 8) if v])
        bt = _tam_thuc_bac_nhat6(a, -a * r)
        ct = r"\dfrac{%d}{\sqrt{%s}}" % (random.randint(1, 6), bt)
        kq = _doan6(r, None, False) if a > 0 else _doan6(None, r, False)
        kin = r"\left[%d;\ +\infty\right)" % r if a > 0 else r"\left(-\infty;\ %d\right]" % r
        giai = (r"Căn thức nằm ở mẫu nên biểu thức dưới căn phải dương: $%s > 0 \Leftrightarrow x %s %d$."
                % (bt, ">" if a > 0 else "<", r))
        nh = [(b(kin), 91), (b(R + r" \setminus " + _tap_so6([r])), 7),
              (b(_doan6(None, r, False) if a > 0 else _doan6(r, None, False)), 92 if a > 0 else 94)]
        sa = ((r"Tìm số nguyên nhỏ nhất thuộc tập xác định của hàm số $y = %s$." if a > 0 else
               r"Tìm số nguyên lớn nhất thuộc tập xác định của hàm số $y = %s$.") % ct, r + (1 if a > 0 else -1),
              [(r, 91), (-r, 80), (r + (2 if a > 0 else -2), None)], r"Vậy số nguyên cần tìm là $%d$." % (r + (1 if a > 0 else -1)))
    else:
        p, q = random.randint(-4, 2), random.randint(3, 8)
        k = random.choice([1, 2])
        ct = r"\sqrt{%s} + \sqrt{%s}" % (_tam_thuc_bac_nhat6(k, -k * p), "%d - x" % q)
        kq = _doan6(p, q)
        giai = (r"Hàm số xác định khi $%s \ge 0$ và $%d - x \ge 0$, tức là $x \ge %d$ và $x \le %d$."
                % (_tam_thuc_bac_nhat6(k, -k * p), q, p, q))
        nh = [(b(_doan6(p, q, False)), 1), (b(r"\left(-\infty;\ %d\right] \cup \left[%d;\ +\infty\right)" % (p, q)), 6),
              (b(r"\left[%d;\ +\infty\right)" % p), 6)]
    if mc:
        return dict(dan=mot_cach(r"Tìm tập xác định $D$ của hàm số $y = %s$. || Tập xác định $D$ của hàm số $y = %s$ là") % ct,
                    mc="", sa="", kq=b(kq), nh=nh, tho=True, giai=giai + _XD6 + r"Vậy %s." % b(kq))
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
        giai = (r"Với mọi $x \in \mathbb{R}$ ta có $x^2 \ge 0$ nên $%s %s 0$, suy ra $y %s %d$; dấu bằng xảy ra khi $x = 0$."
                % (_tam_thuc(a, 0, 0), dau, dau, k) + _XD6 + r"Vậy tập giá trị của hàm số là $%s$." % dung)
        return dict(dan=mot_cach(r"Tập giá trị của hàm số $y = %s$ là || Tìm tập giá trị của hàm số $y = %s$.") % ct, mc="", sa="",
                    kq=b(dung), nh=[(b(nguoc), 14), (b(R), 15), (b(ho), 1)], giai=giai, tho=True)
    a, c = random.choice([-3, -2, -1, 1, 2, 3]), random.choice([v for v in range(-6, 7) if v])
    u = random.randint(-3, 2)
    v = u + random.randint(2, 5)
    fu, fv = a * u + c, a * v + c
    lo, hi = min(fu, fv), max(fu, fv)
    ct = _tam_thuc_bac_nhat6(a, c)
    dan = r"Xét hàm số $y = %s$ với $x \in \left[%d;\ %d\right]$. " % (ct, u, v)
    giai = (r"Khi $x = %d$ thì $y = %d$; khi $x = %d$ thì $y = %d$." % (u, fu, v, fv) + _XD6
            + r"Đồ thị là một đoạn thẳng nên $y$ nhận mọi giá trị từ $%d$ đến $%d$: tập giá trị là $\left[%d;\ %d\right]$."
            % (lo, hi, lo, hi))
    if mc:
        if (u, v) == (lo, hi):
            return _de_tap_gia_tri_ct6(mc)
        nh = _nhieu6(b(_doan6(lo, hi)), [(b(_doan6(u, v)), 2), (b(R), 15), (b(_doan6(lo, hi, False)), 1)])
        return dict(dan=dan + r"Tập giá trị của hàm số là", mc="", sa="", kq=b(_doan6(lo, hi)), nh=nh, giai=giai, tho=True)
    kq = hi - lo + 1
    return dict(dan=dan + r"Tập giá trị của hàm số có bao nhiêu số nguyên?", mc="", sa="", kq=kq,
                nh=_nhieu6(kq, [(kq - 1, 5), (v - u + 1, 2)], lambda t: kq + t),
                giai=giai + _XD6 + r"Trong đoạn này có $%d - %s + 1 = %d$ số nguyên." % (hi, _so6(lo), kq))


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
    return dict(dan=mot_cach(r"Biểu đồ trong hình vẽ cho ta hàm số $y = f(x)$: chiều cao của cột ghi số $x$ là giá trị $f(x)$. || "
                             r"Hàm số $y = f(x)$ được cho bằng biểu đồ cột như hình vẽ, cột ghi số $x$ có chiều cao bằng $f(x)$."),
                mc=r" Kết quả của phép tính $%s$ là" % bt, sa=r" Tính $%s$." % bt, kq=kq, nh=nh, hinh=_hinh_cot6(xs, ys),
                giai=r"Đọc chiều cao các cột: $f\left(%d\right) = %d$, $f\left(%d\right) = %d$." % (xs[i], fi, xs[j], fj) + _XD6
                     + r"Vậy $%s = %d %s %d = %d$." % (bt, fi, dau_, fj, kq))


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
        return dict(dan=r"Cho hàm số $f(x) = %s$. " % _tam_thuc_bac_nhat6(a, c),
                    mc=r"Giá trị của $x$ để $f(x) = %d$ là" % k, sa=r"Tìm $x$ để $f(x) = %d$." % k, kq=x, nh=nh,
                    giai=r"$f(x) = %d \Leftrightarrow %s = %d \Leftrightarrow %dx = %d \Leftrightarrow x = %d$."
                         % (k, _tam_thuc_bac_nhat6(a, c), k, a, a * x, x))
    a, c = random.choice([-3, -2, -1, 1, 2, 3]), random.randint(-6, 6)
    x = random.randint(2, 6)
    k = a * x * x + c
    ct = _tam_thuc(a, 0, c)
    dan = r"Cho hàm số $f(x) = %s$. " % ct
    giai = r"$f(x) = %d \Leftrightarrow %s = %d \Leftrightarrow x^2 = %d \Leftrightarrow x = %d$ hoặc $x = -%d$." % (
        k, ct, k, x * x, x, x)
    if mc:
        g = lambda s: "$%s$" % s
        return dict(dan=dan + r"Tất cả các giá trị của $x$ để $f(x) = %d$ là" % k, mc="", sa="", tho=True, giai=giai,
                    kq=g(r"x = %d;\ x = -%d" % (x, x)),
                    nh=[(g("x = %d" % x), 9), (g("x = -%d" % x), 9), (g(r"x = %d;\ x = -%d" % (x * x, x * x)), 10)])
    return dict(dan=dan + r"Tìm số $x$ dương để $f(x) = %d$." % k, mc="", sa="", kq=x,
                nh=_nhieu6(x, [(x * x, 10), (-x, None)], lambda t: x + t), giai=giai + _XD6 + r"Vì $x > 0$ nên $x = %d$." % x)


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
        tg = "tăng" if a > 0 else "giảm"
        return dict(dan=r"Cho hàm số $y = %s$. Khi $x$ tăng thêm $%d$ đơn vị thì $y$ %s bao nhiêu đơn vị?"
                        % (_tam_thuc_bac_nhat6(a, c), d, tg), mc="", sa="", kq=kq,
                    nh=_nhieu6(kq, [(abs(a), 9), (kq + c, 10)], lambda t: kq + t),
                    giai=r"$\left[%d\left(x + %d\right) + %d\right] - \left(%dx + %d\right) = %d\cdot %d = %d$."
                         % (a, d, c, a, c, a, d, a * d) + _XD6 + r"Vậy $y$ %s $%d$ đơn vị." % (tg, kq))
    b = lambda s: "$y = %s$" % s
    dong = random.choice([True, False])
    ten = "đồng biến" if dong else "nghịch biến"
    if random.choice([True, False]):
        s = 1 if dong else -1
        a1, a2, a3 = (random.randint(2, 6) for _ in range(3))
        c1, c2, c3 = (random.choice([v for v in range(-7, 8) if v]) for _ in range(3))
        kq = b(_tam_thuc_bac_nhat6(s * a1, c1))
        nh = [(b(_tam_thuc_bac_nhat6(-s * a2, c2)), 7), (b(_tam_thuc(s * a3, 0, 0)), 8), (b(_tam_thuc(-s * a3, 0, c3)), 8)]
        giai = (r"Hàm số $y = ax + b$ đồng biến trên $\mathbb{R}$ khi $a > 0$, nghịch biến trên $\mathbb{R}$ khi $a < 0$. "
                r"Hàm số dạng $y = ax^2 + c$ đổi chiều biến thiên tại $x = 0$ nên không đồng biến, không nghịch biến trên cả $\mathbb{R}$."
                + _XD6 + r"Vậy hàm số %s trên $\mathbb{R}$ là %s." % (ten, kq))
        return dict(dan=mot_cach(r"Hàm số nào sau đây %s trên $\mathbb{R}$? || Trong các hàm số sau, hàm số nào %s trên $\mathbb{R}$?")
                        % ten, mc="", sa="", kq=kq, nh=nh, giai=giai, tho=True)
    a = random.choice([-5, -4, -3, -2, 2, 3, 4, 5])
    am, duong = r"$\left(-\infty;\ 0\right)$", r"$\left(0;\ +\infty\right)$"
    kq, sai = (duong, am) if (a > 0) == dong else (am, duong)
    lech = random.randint(1, 4)
    giai = (r"Đồ thị hàm số $y = %s$ là parabol đỉnh $O$, bề lõm quay %s nên hàm số %s trên $\left(-\infty;\ 0\right)$ và %s trên "
            r"$\left(0;\ +\infty\right)$." % (_tam_thuc(a, 0, 0), "lên trên" if a > 0 else "xuống dưới",
                                               "nghịch biến" if a > 0 else "đồng biến", "đồng biến" if a > 0 else "nghịch biến"))
    return dict(dan=r"Hàm số $y = %s$ %s trên khoảng nào sau đây?" % (_tam_thuc(a, 0, 0), ten), mc="", sa="", kq=kq,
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
    vat, don = random.choice([("một chiếc ô tô tự lái", "thuê xe"), ("một phòng khách sạn", "thuê phòng"),
                              ("một gian hàng hội chợ", "thuê gian hàng")])
    dan = (mot_cach(r"Giá thuê %s là $%d$ nghìn đồng một ngày cho $%d$ ngày đầu tiên và $%d$ nghìn đồng cho mỗi ngày tiếp theo. || "
                    r"Khi thuê %s, khách trả $%d$ nghìn đồng một ngày trong $%d$ ngày đầu và trả $%d$ nghìn đồng cho mỗi ngày sau đó.")
           % (vat, p1, n0, p2))
    ham = (r"Gọi $x$ là số ngày thuê, $T(x)$ (nghìn đồng) là số tiền phải trả. Ta có $T(x) = \begin{cases} %dx & \text{nếu } 0 < x \le %d "
           r"\\ %d + %d\left(x - %d\right) & \text{nếu } x > %d \end{cases}$." % (p1, n0, p1 * n0, p2, n0, n0))
    return n0, p1, p2, don, dan, ham


def _de_thue_thuan6():
    n0, p1, p2, don, dan, ham = _bo_thue6()
    x = n0 + random.randint(2, 7)
    kq = p1 * n0 + p2 * (x - n0)
    nh = _nhieu6(kq, [(p1 * x, 6), (p2 * x, 6), (p1 * n0 + p2 * x, 8), (p2 * (x - n0), 7)])
    return dict(dan=dan, mc=r" Số tiền phải trả khi %s trong $%d$ ngày là" % (don, x), dv=" nghìn đồng",
                sa=r" Tính số tiền phải trả khi %s trong $%d$ ngày (đơn vị: nghìn đồng)." % (don, x), kq=kq, nh=nh,
                giai=ham + _XD6 + r"Vì $%d > %d$ nên $T\left(%d\right) = %d + %d\cdot\left(%d - %d\right) = %d$ (nghìn đồng)."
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
    return dict(dan=dan + r" Một người có $%d$ nghìn đồng để %s." % (M, don), dv=" ngày",
                mc=r" Người đó thuê được nhiều nhất bao nhiêu ngày liên tiếp?", sa=r" Người đó thuê được nhiều nhất bao nhiêu ngày liên tiếp?",
                kq=kq, nh=nh,
                giai=ham + _XD6 + r"Vì $%d > %d$ nên thuê được hơn $%d$ ngày: $%d + %d\left(x - %d\right) \le %d \Leftrightarrow x - %d "
                     r"\le \dfrac{%d}{%d}$." % (M, p1 * n0, n0, p1 * n0, p2, n0, M, n0, d, p2) + _XD6
                     + r"Số nguyên lớn nhất thoả mãn là $x - %d = %d$, tức là $x = %d$." % (n0, them, kq))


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
    ten, dvi = ("điện", "kWh") if dien else ("nước", "m$^3$")
    n = lambda v: r"%d\,%03d" % (v // 1000, v % 1000)
    dan = (r"Giả sử tiền %s sinh hoạt mỗi tháng được tính theo ba bậc: $%d$ %s đầu tiên giá $%s$ đồng/%s; từ trên $%d$ %s đến $%d$ %s giá "
           r"$%s$ đồng/%s; phần trên $%d$ %s giá $%s$ đồng/%s. Tháng này gia đình bạn An dùng $%d$ %s."
           % (ten, w, dvi, n(g1), dvi, w, dvi, 2 * w, dvi, n(g2), dvi, 2 * w, dvi, n(g3), dvi, x, dvi))
    s = lambda v: _xx6(v / 1000.0, 1)
    nh = _nhieu6(kq, [(g3 * x // 1000, 6), (m1 + g3 * (x - w) // 1000, 7), (m1 + 2 * m2 + m3, 8), (m1 + m3, 7)])
    return dict(dan=dan, mc=r" Số tiền gia đình An phải trả là", sa=r" Tính số tiền gia đình An phải trả (đơn vị: nghìn đồng).",
                kq=kq, nh=nh, dv=" nghìn đồng",
                giai=r"Tính theo đơn vị nghìn đồng. Bậc một: $%d\cdot %s = %d$. Bậc hai: $%d\cdot %s = %d$. Bậc ba: "
                     r"$\left(%d - %d\right)\cdot %s = %d$." % (w, s(g1), m1, w, s(g2), m2, x, 2 * w, s(g3), m3) + _XD6
                     + r"Số tiền phải trả: $%d + %d + %d = %d$ (nghìn đồng)." % (m1, m2, m3, kq))


def L10_C6_B15_VD092_MC_B_06(socau, dang=1):
    r"""Tiền điện, tiền nước tính theo ba bậc (VDC)."""
    return _ra6(socau, _de_bac_thang_dien_nuoc6, "MC")


def L10_C6_B15_VD092_SA_B_06(socau):
    r"""Trả lời ngắn - tiền điện, tiền nước theo ba bậc (cặp với MC_B_06)."""
    return _ra6(socau, _de_bac_thang_dien_nuoc6, "SA")


def _de_duoi_kip6():
    while True:
        cham, v1, xe, v2 = random.choice([("đoàn xe đạp", 12, "xe máy", 36), ("đoàn xe đạp", 15, "xe máy", 40), ("xe tải", 40, "ô tô con", 60),
                                          ("đoàn xe đạp", 12, "xe máy", 32), ("xe tải", 45, "ô tô con", 70), ("xe tải", 50, "ô tô con", 75)])
        k, d = random.choice([1, 1.5, 2]), random.choice([0, 0, 4, 6, 10])
        t = (v2 * k + d) / float(v2 - v1)
        kq = v1 * t
        if _dep6(t, 2) and _dep6(kq, 1) and len(_xx6(kq)) <= 4 and t <= 6:
            break
    h0 = random.randint(6, 8)
    gio = lambda g: (r"$%d$ giờ $30$ phút" if g % 1 else r"$%d$ giờ") % int(g)
    dan = (r"Lúc %s, một %s rời trường và đi với tốc độ không đổi $%d$ km/h. Lúc %s, một %s đi cùng đường, cùng chiều với tốc độ "
           r"không đổi $%d$ km/h, xuất phát từ " % (gio(h0), cham, v1, gio(h0 + k), xe, v2))
    dan += (r"một nhà kho nằm phía sau trường $%d$ km." % d) if d else r"trường."
    nh = _nhieu6(_xx6(kq), [(_xx6(v1 * k), 10), (_xx6(v2 * t), 11), (_xx6(t), 12)], lambda u: _xx6(kq + 2 * u))
    y2 = r"%d\left(t - %s\right)" % (v2, _xx6(k)) + (" - %d" % d if d else "")
    return dict(dan=dan, mc=r" Vị trí hai xe gặp nhau cách trường bao nhiêu ki-lô-mét?", sa=r" Vị trí hai xe gặp nhau cách trường bao nhiêu ki-lô-mét?",
                kq=_xx6(kq), nh=nh, dv=" km",
                giai=r"Gọi $t$ (giờ) là thời gian tính từ lúc %s. Khoảng cách từ trường đến xe đi trước là $y_1 = %dt$, đến xe đi sau là "
                     r"$y_2 = %s$ (km, với $t \ge %s$)." % (gio(h0), v1, y2, _xx6(k)) + _XD6
                     + r"Hai xe gặp nhau khi $%dt = %s \Leftrightarrow t = %s$." % (v1, y2, _xx6(t)) + _XD6
                     + r"Khi đó hai xe cách trường $%d\cdot %s = %s$ (km)." % (v1, _xx6(t), _xx6(kq)))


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
            + r"Vì $a = %d %s 0$ nên $%d$ là giá trị %s nhất của hàm số. Tập giá trị là $%s$."
            % (a, ">" if a > 0 else "<", yi, "nhỏ" if a > 0 else "lớn", doan(yi)))
    if mc:
        g = lambda s: "$%s$" % s
        return dict(dan=mot_cach(r"Tập giá trị của hàm số $y = %s$ là || Tìm tập giá trị của hàm số $y = %s$. || Hàm số $y = %s$ có tập giá trị là") % ct, mc="", sa="",
                    kq=g(doan(yi)), nh=_nhieu6(g(doan(yi)), [(g(nguoc), 3), (g(doan(xi)), 2), (g(doan(fd)), 1), (g(doan(-yi)), 80)]), giai=giai, tho=True)
    return dict(dan=r"Hàm số $y = %s$ có tập giá trị là $%s$. Tìm $m$." % (ct, r"\left[m;\ +\infty\right)" if a > 0 else r"\left(-\infty;\ m\right]"),
                mc="", sa="", kq=yi, nh=_nhieu6(yi, [(xi, 2), (fd, 1), (-yi, 80)], lambda t: yi + t),
                giai=giai + _XD6 + r"Vậy $m = %d$." % yi)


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
        pa = lambda u, v: r"$b %s 0$ và $\Delta %s 0$" % (d(u), d(v))
        return dict(dan=mot_cach(r"Parabol trong hình vẽ là đồ thị của hàm số $y = ax^2 + bx + c$ có biệt thức $\Delta = b^2 - 4ac$. || "
                                 r"Cho hàm số $y = ax^2 + bx + c$ có đồ thị như hình vẽ và $\Delta = b^2 - 4ac$."),
                    mc=r" Khẳng định nào sau đây đúng?", sa="", kq=pa(sb, sd), tho=True, hinh=_hinh_parabol_tron6(a, xi, yi),
                    nh=[(pa(-sb, sd), 7), (pa(sb, -sd), 16), (pa(-sb, -sd), None)],
                    giai=r"Bề lõm quay %s nên $a %s 0$. Đỉnh nằm %s trục tung nên $-\dfrac{b}{2a} %s 0$, suy ra $b %s 0$."
                         % ("lên trên" if a > 0 else "xuống dưới", d(a), "bên phải" if xi > 0 else "bên trái", d(xi), d(sb)) + _XD6
                         + r"Parabol %s nên $\Delta %s 0$." % (r"cắt trục hoành tại hai điểm phân biệt" if sd > 0
                                                                else r"không cắt trục hoành", d(sd)))
    pa = lambda u, dau: r"$a %s 0$ và $\Delta %s 0$" % (d(u), dau)
    vt, dau, sai = random.choice([
        (r"nằm hoàn toàn phía trên trục hoành" if a > 0 else r"nằm hoàn toàn phía dưới trục hoành", "<", ">"),
        (r"cắt trục hoành tại hai điểm phân biệt và có đỉnh nằm phía dưới trục hoành" if a > 0
         else r"cắt trục hoành tại hai điểm phân biệt và có đỉnh nằm phía trên trục hoành", ">", "<"),
        (r"tiếp xúc với trục hoành, các điểm còn lại nằm phía trên trục hoành" if a > 0
         else r"tiếp xúc với trục hoành, các điểm còn lại nằm phía dưới trục hoành", "=", ">")])
    return dict(dan=r"Đồ thị của hàm số bậc hai $y = ax^2 + bx + c$ %s. Gọi $\Delta = b^2 - 4ac$. Khẳng định nào sau đây đúng?" % vt,
                mc="", sa="", kq=pa(a, dau), nh=[(pa(-a, dau), 5), (pa(a, sai), 16), (pa(-a, sai), None)], tho=True,
                giai=r"Từ vị trí của parabol, bề lõm quay %s nên $a %s 0$." % ("lên trên" if a > 0 else "xuống dưới", d(a)) + _XD6
                     + r"Số điểm chung với trục hoành là $%d$ nên $\Delta %s 0$." % ({"<": 0, "=": 1, ">": 2}[dau], dau))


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
        dan = r"Parabol $y = ax^2 + bx %s %d$ đi qua hai điểm $A%s$ và $B%s$." % ("+" if c > 0 else "-", abs(c), n(x1), n(x2))
        he = lambda x: "%s = %d" % (_bac_nhat_ab6(x * x, x), f(x) - c)
        giai = (r"Thay toạ độ của $A$, $B$ vào phương trình parabol, thu gọn được $\begin{cases} %s \\ %s \end{cases}$, "
                r"suy ra $a = %d$, $b = %d$." % (he(x1), he(x2), a, b))
        nh = [((b, a, c), 17), ((a, -b, c), 82), ((-a, b, c), 82)]
    else:
        xi = -b // (2 * a)
        if kieu == 2:
            x1 = random.choice([v for v in (-3, -2, -1, 1, 2, 3) if v not in (xi, 2 * xi)])
            dan = (r"Parabol $y = ax^2 + bx %s %d$ đi qua điểm $A%s$ và có trục đối xứng là đường thẳng $x = %d$."
                   % ("+" if c > 0 else "-", abs(c), n(x1), xi))
            giai = (r"Trục đối xứng $x = -\dfrac{b}{2a} = %d$ nên $b = %da$. Parabol đi qua $A$ nên $%s = %d$." 
                    % (xi, -2 * xi, _bac_nhat_ab6(x1 * x1, x1), f(x1) - c) + _XD6
                    + r"Thay $b = %da$ được $%da = %d$, suy ra $a = %d$, $b = %d$." % (-2 * xi, x1 * x1 - 2 * xi * x1, f(x1) - c, a, b))
            nh = [((a, -b, c), 7), ((b, a, c), 17), ((-a, -b, c), 82)]
        else:
            x1 = random.choice([v for v in (xi - 2, xi - 1, xi + 1, xi + 2)])
            yi = f(xi)
            dan = r"Parabol $y = ax^2 + bx + c$ có đỉnh $I%s$ và đi qua điểm $A%s$." % (n(xi), n(x1))
            tru = "x %s %d" % ("-" if xi > 0 else "+", abs(xi))
            giai = (r"Parabol có đỉnh $I%s$ nên có dạng $y = a\left(%s\right)^2 %s$." % (n(xi), tru, ("+ %d" % yi if yi > 0 else "- %d" % -yi) if yi else "")
                    + _XD6 + r"Parabol đi qua $A$ nên $%s %s = %d$, suy ra $a = %d$." % (
                        "a" if abs(x1 - xi) == 1 else "%da" % (x1 - xi) ** 2, ("+ %d" % yi if yi > 0 else "- %d" % -yi) if yi else "", f(x1), a) + _XD6
                    + r"Khai triển được %s, tức là $a = %d$, $b = %d$, $c = %d$." % (g(a, b, c), a, b, c))
            nh = [((a, -b, c), 7), ((-a, b, 2 * yi - c), 5), ((a, b, yi), 8)]
    if mc:
        ds = _nhieu6((a, b, c), nh)
        them = [(a, b, c + 1), (a, b + 2 * a, c), (2 * a, b, c)]
        ds = _nhieu6((a, b, c), ds + [(t, None) for t in them])[:4]
        return dict(dan=dan + r" Phương trình của parabol là", mc="", sa="", kq=g(a, b, c), nh=[(g(*h), m) for h, m in ds[:3]],
                    giai=giai, tho=True)
    kq = a - b
    return dict(dan=dan + r" Tính $a - b$.", mc="", sa="", kq=kq,
                nh=_nhieu6(kq, [(h[0] - h[1], m) for h, m in nh], lambda t: kq + t),
                giai=giai + _XD6 + r"Vậy $a - b = %d - %s = %d$." % (a, _so6(b), kq))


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
        dan = (r"Bác Nam dùng hết $%d$ m lưới để rào kín bốn phía một mảnh vườn hình chữ nhật và rào thêm một hàng lưới ở giữa, song song "
               r"với một cạnh, để chia mảnh vườn thành hai phần." % L)
        giai = (r"Gọi $x$ (m) là độ dài hàng lưới ở giữa. Có ba hàng lưới dài $x$ nên cạnh còn lại dài $\dfrac{%d - 3x}{2}$ (m)." % L + _XD6
                + r"Diện tích: $S = x\cdot\dfrac{%d - 3x}{2} = -\dfrac{3}{2}x^2 + %dx$ $\left(0 < x < %d\right)$." % (L, L // 2, L // 3) + _XD6
                + r"$S$ lớn nhất khi $x = -\dfrac{b}{2a} = %d$, khi đó cạnh còn lại dài $%d$ m và $S = %d$ (m$^2$)." % (x, y, S))
        nh = _nhieu6(S, [((L // 4) ** 2, 4), (L * L // 12, 4), (x, 3), (L * L // 8, 4)])
    else:
        x = random.randint(4, 25)
        L, S = 4 * x, x * x
        dan = r"Bác Nam dùng hết $%d$ m lưới để rào kín bốn phía một mảnh vườn hình chữ nhật." % L
        giai = (r"Gọi $x$ (m) là độ dài một cạnh $\left(0 < x < %d\right)$. Nửa chu vi bằng $%d$ m nên cạnh còn lại dài $%d - x$ (m)."
                % (L // 2, L // 2, L // 2) + _XD6 + r"Diện tích: $S = x\left(%d - x\right) = -x^2 + %dx$." % (L // 2, L // 2) + _XD6
                + r"$S$ lớn nhất khi $x = -\dfrac{b}{2a} = %d$, khi đó $S = %d\cdot %d = %d$ (m$^2$)." % (x, x, x, S))
        nh = _nhieu6(S, [(4 * x * x, 4), (2 * x * x, 4), (x, 3)])
    return dict(dan=dan, mc=r" Diện tích lớn nhất của mảnh vườn là", sa=r" Tính diện tích lớn nhất của mảnh vườn (đơn vị: mét vuông).",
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
    mon = random.choice(["một mẫu sổ tay", "một loại móc khoá", "một loại bình nước", "một mẫu túi vải"])
    dan = (r"Một cửa hàng bán %s. Nếu giá bán mỗi sản phẩm là $x$ nghìn đồng thì mỗi tháng bán được $%d - %dx$ sản phẩm $\left(0 < x < %d\right)$."
           % (mon, a, b, 2 * kq))
    nh = _nhieu6(kq, [(2 * kq, 10), (b * kq, 11), (a, 6)], lambda t: kq + 5 * t)
    return dict(dan=dan, mc=r" Để doanh thu mỗi tháng lớn nhất, giá bán mỗi sản phẩm cần đặt là",
                sa=r" Tính giá bán mỗi sản phẩm để doanh thu mỗi tháng lớn nhất (đơn vị: nghìn đồng).", kq=kq, nh=nh, dv=" nghìn đồng",
                giai=r"Doanh thu mỗi tháng: $R = x\left(%d - %dx\right) = -%dx^2 + %dx$ (nghìn đồng)." % (a, b, b, a) + _XD6
                     + r"Vì $-%d < 0$ nên $R$ lớn nhất khi $x = -\dfrac{%d}{2\cdot\left(-%d\right)} = %d$." % (b, a, b, kq))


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
    return dict(dan=r"Từ ban công cách mặt đất $%s$ m, một quả bóng được tung lên. Giả sử sau $t$ giây, độ cao của bóng so với mặt đất là "
                    r"$h = %s$ (mét)." % (_xx6(h0), ct), dv=" giây",
                mc=r" Bóng chạm đất sau bao nhiêu giây kể từ lúc tung?", sa=r" Bóng chạm đất sau bao nhiêu giây kể từ lúc tung?",
                kq=_xx6(t1), nh=nh,
                giai=r"Bóng chạm đất khi $h = 0$: $%s = 0 \Leftrightarrow t = %s$ hoặc $t = -%s$." % (ct, _xx6(t1), _xx6(s)) + _XD6
                     + r"Vì $t > 0$ nên bóng chạm đất sau $%s$ giây." % _xx6(t1))


def _de_tam_xa6():
    a = random.choice([0.02, 0.04, 0.05, 0.1])
    R, s = random.choice(range(6, 41, 2)), random.choice([1, 2, 4, 5])
    b, h0 = a * (R - s), a * R * s
    if not (_dep6(b, 2) and _dep6(h0, 1) and 1 <= h0 <= 3 and 0.3 <= b <= 1.6):
        return _de_tam_xa6()
    ct = r"-%sx^2 + %sx + %s" % (_xx6(a), _xx6(b), _xx6(h0))
    vat = random.choice(["quả bóng rổ", "quả bóng ném", "chiếc cầu lông"])
    nh = _nhieu6(_xx6(R), [(_xx6((R - s) / 2.0), 7), (_xx6(R - s), 8), (_xx6(s), 80), (_xx6(R + s), None)], lambda k: _xx6(R + k))
    return dict(dan=r"Một %s được ném lên từ độ cao $%s$ m. Giả sử khi cách vị trí ném $x$ mét theo phương ngang, độ cao của nó so với mặt đất "
                    r"là $y = %s$ (mét)." % (vat, _xx6(h0), ct), dv=" m",
                mc=r" Điểm chạm đất cách vị trí ném bao nhiêu mét theo phương ngang?",
                sa=r" Điểm chạm đất cách vị trí ném bao nhiêu mét theo phương ngang?", kq=_xx6(R), nh=nh,
                giai=r"Tại điểm chạm đất $y = 0$: $%s = 0 \Leftrightarrow x = %d$ hoặc $x = -%d$." % (ct, R, s) + _XD6
                     + r"Vì $x > 0$ nên khoảng cách cần tìm là $%d$ m." % R)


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
    vat, dvi = random.choice([("số lượt mượn sách của một thư viện", "trăm lượt"), ("số khách của một khu du lịch", "nghìn khách"),
                              ("số sản phẩm bán được của một xưởng gốm", "trăm sản phẩm")])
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
    dan = (r"Giả sử %s mỗi năm được mô tả bởi hàm số bậc hai $y = at^2 + bt + c$, trong đó $t$ là số năm tính từ năm $%d$ và $y$ tính bằng "
           r"%s. " % (vat, nam, dvi))
    if biet_dinh:
        dan += (r"Năm $%d$ có $y = %s$, năm $%d$ có $y = %s$ và điểm $\left(0;\ %s\right)$ là đỉnh của đồ thị."
                % (nam, x(c), nam + 1, x(f(1)), x(c)))
        giai = (r"Đỉnh $\left(0;\ %s\right)$ nên $b = 0$, $c = %s$. Khi $t = 1$: $a + %s = %s$, suy ra $a = %s$."
                % (x(c), x(c), x(c), x(f(1)), x(a)))
    else:
        dan += (r"Các năm $%d$, $%d$, $%d$ lần lượt có $y = %s$, $y = %s$, $y = %s$."
                % (nam, nam + 1, nam + 2, x(c), x(f(1)), x(f(2))))
        giai = (r"Khi $t = 0$: $c = %s$. Khi $t = 1$ và $t = 2$: $\begin{cases} a + b = %s \\ 4a + 2b = %s \end{cases}$, suy ra $a = %s$, $b = %s$."
                % (x(c), x(a + b), x(4 * a + 2 * b), x(a), x(b)))
    hoi = r" Theo mô hình này, năm $%d$ có $y$ bằng bao nhiêu?" % (nam + k)
    nh = _nhieu6(x(kq), [(x(c + k * (a + b)), 9), (x(kq - c), 1), (x(a * k + b * k + c + a), None), (x(a * k * k + c), None)],
                 lambda u: x(kq + u))
    return dict(dan=dan, mc=hoi, sa=hoi, kq=x(kq), nh=nh,
                giai=giai + _XD6 + r"Vậy $%s$. Năm $%d$ ứng với $t = %d$: $y = %s\cdot %d^2 %s+ %s = %s$."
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
    hoi = (r"$f(x) > 0$ với mọi $x \in \mathbb{R}$" if chat else r"bất phương trình $f(x) < 0$ vô nghiệm")
    dl = _tam_thuc(1, -s, r1 * r2).replace("x", "m")
    giai = ((r"Vì $a = 1 > 0$ nên $f(x) > 0$ với mọi $x \in \mathbb{R}$ khi và chỉ khi $\Delta < 0$." if chat else
             r"$f(x) < 0$ vô nghiệm khi và chỉ khi $f(x) \ge 0$ với mọi $x \in \mathbb{R}$. Vì $a = 1 > 0$ nên điều kiện là $\Delta \le 0$.")
            + _XD6 + r"$\Delta = \left(m %s %d\right)^2 - 4\left(%s %s %d\right) = %s$." % ("+" if p > 0 else "-", abs(p), qm,
                                                                                         "+" if r > 0 else "-", abs(r), dl) + _XD6)
    ss = "<" if chat else r"\le"
    giai += r"$%s %s 0 \Leftrightarrow %d %s m %s %d$." % (dl, ss, r1, ss, ss, r2)
    dan = r"Cho tam thức bậc hai $f(x) = %s$, với $m$ là tham số. " % ct
    pa = lambda u: r"$%d %s m %s %d$" % (r1, u, u, r2)
    if mc:
        ngoai = r"$m < %d$ hoặc $m > %d$" % (r1, r2)
        return dict(dan=dan + r"Tất cả các giá trị của $m$ để %s là" % hoi, mc="", sa="", tho=True, kq=pa(ss), giai=giai,
                    nh=[(pa(r"\le" if chat else "<"), 5), (ngoai, 3), (r"$m > %d$" % r1, 5)])
    kq = r2 - r1 + (-1 if chat else 1)
    return dict(dan=dan + r"Có bao nhiêu số nguyên $m$ để %s?" % hoi, mc="", sa="", kq=kq,
                nh=[(kq + 2 if chat else kq - 2, 5), (r2 - r1, 1), (kq + 3, None)],
                giai=giai + _XD6 + r"Có $%d$ số nguyên $m$ thoả mãn." % kq)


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
    d, ss, s2 = (r"có hai nghiệm phân biệt", ">", "<") if pb else (r"có nghiệm", r"\ge", r"\le")
    giai = (r"Phương trình %s khi và chỉ khi $\Delta' %s 0$." % (d, ss) + _XD6
            + r"$\Delta' = \left(%s\right)^2 - %d %s 0 \Leftrightarrow m %s %d$ hoặc $m %s %d$." % (mp, k * k, ss, s2, lo, ss, hi))
    pa = lambda u, v: r"$m %s %d$ hoặc $m %s %d$" % (u, lo, v, hi)
    dan = r"Cho phương trình $%s$, với $m$ là tham số. " % pt
    if mc:
        return dict(dan=dan + r"Tất cả các giá trị của $m$ để phương trình %s là" % d, mc="", sa="", tho=True, kq=pa(s2, ss), giai=giai,
                    nh=[(pa(r"\le", r"\ge") if pb else pa("<", ">"), 8), (r"$%d %s m %s %d$" % (lo, s2, s2, hi), 3),
                        (r"$m %s %d$" % (ss, hi), 9)])
    loai_ = hi - lo + (1 if pb else -1)
    kq = 21 - loai_
    return dict(dan=dan + r"Có bao nhiêu số nguyên $m$ thuộc đoạn $\left[-10;\ 10\right]$ để phương trình %s?" % d, mc="", sa="", kq=kq,
                nh=_nhieu6(kq, [(kq + 2 if pb else kq - 2, 8), (loai_, 3), (10 - hi + (0 if pb else 1), 9)], lambda t: kq + t),
                giai=giai + _XD6 + r"Đoạn $\left[-10;\ 10\right]$ có $21$ số nguyên, trong đó $%d$ số không thoả mãn, nên có $%d$ số $m$."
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
    dan = r"Cho phương trình $x^2 - 2\left(m %s %d\right)x + %s = 0$, với $m$ là tham số. " % ("+" if q > 0 else "-", abs(q), c)
    giai = (r"Phương trình bậc hai có hai nghiệm trái dấu khi và chỉ khi $ac < 0$." + _XD6
            + r"$1\cdot\left(%s\right) < 0 \Leftrightarrow %d < m < %d$." % (c, r1, r2))
    if mc:
        return dict(dan=dan + r"Tất cả các giá trị của $m$ để phương trình có hai nghiệm trái dấu là", mc="", sa="", tho=True, giai=giai,
                    kq=r"$%d < m < %d$" % (r1, r2),
                    nh=[(r"$m < %d$ hoặc $m > %d$" % (r1, r2), 7), (r"$%d \le m \le %d$" % (r1, r2), 8), (r"$%d < m < %d$" % (-r2, -r1), 80)])
    kq = r2 - r1 - 1
    return dict(dan=dan + r"Có bao nhiêu số nguyên $m$ để phương trình có hai nghiệm trái dấu?", mc="", sa="", kq=kq,
                nh=[(kq + 2, 8), (kq + 1, 1), (kq + 3, None)], giai=giai + _XD6 + r"Có $%d$ số nguyên $m$ thoả mãn." % kq)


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
    return dict(dan=mot_cach(r"Tập nghiệm $S$ của bất phương trình $%s %s 0$ là || Tìm tập nghiệm $S$ của bất phương trình $%s %s 0$.") % (ct, dau),
                mc="", sa="", kq=kq, nh=[(tap(nho, not trong, kin), 1), (tap(nho, trong, not kin), 2), (tap(doi, trong, kin), 80)], tho=True,
                giai=r"Tam thức $%s$ có $\Delta' = %d > 0$, hai nghiệm $x_1 = %s$, $x_2 = %s$ và $a = %d %s 0$."
                     % (ct, d, nho[0], nho[1], a, ">" if a > 0 else "<") + _XD6 + r"Lập bảng xét dấu, ta được %s." % kq)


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
    giai = (r"Hàm số xác định khi $%s \ge 0$. Tam thức có hai nghiệm $x = %d$, $x = %d$ và $a = %d %s 0$." % (ct, r1, r2, a, ">" if a > 0 else "<")
            + _XD6 + r"Vậy tập xác định là $D = %s$." % dung(True))
    if mc:
        return dict(dan=mot_cach(r"Tập xác định $D$ của hàm số $y = \sqrt{%s}$ là || Tìm tập xác định $D$ của hàm số $y = \sqrt{%s}$.") % ct,
                    mc="", sa="", kq=g(dung(True)), nh=[(g(kia(True)), 1), (g(dung(False)), 2), (g(r"\mathbb{R}"), 92)], giai=giai, tho=True)
    kq = r2 - r1 + 1
    return dict(dan=r"Tập xác định của hàm số $y = \sqrt{%s}$ có bao nhiêu số nguyên?" % ct, mc="", sa="", kq=kq,
                nh=_nhieu6(kq, [(kq - 1, 5), (kq - 2, 2)], lambda t: kq + t), giai=giai + _XD6 + r"Trong đó có $%d$ số nguyên." % kq)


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
    dan = r"Cho đoạn thẳng $AB = %d$ cm và điểm $M$ di chuyển trên đoạn $AB$. Đặt $AM = x$ (cm). " % d
    if random.choice([True, False]):
        Q = r1 * r1 + r2 * r2
        dan += (r"Dựng hai hình vuông có cạnh lần lượt là $AM$ và $MB$ như hình vẽ. Biết tổng diện tích hai hình vuông không vượt quá $%d$ cm$^2$." % Q)
        hinh = (r"\begin{tikzpicture}[scale=0.5]\draw[thick] (0,0) rectangle (2,2) (2,0) rectangle (5,3);"
                r"\node[below] at (0,0) {$A$};\node[below] at (2,0) {$M$};\node[below] at (5,0) {$B$};\end{tikzpicture}")
        giai = (r"Tổng diện tích hai hình vuông là $x^2 + \left(%d - x\right)^2$ với $0 \le x \le %d$." % (d, d) + _XD6
                + r"$x^2 + \left(%d - x\right)^2 \le %d \Leftrightarrow %s \le 0 \Leftrightarrow %d \le x \le %d$."
                % (d, Q, _tam_thuc(2, -2 * d, 2 * r1 * r2), r1, r2))
    else:
        k2 = r1 * r2
        S = (r"%d\pi" % (k2 // 2)) if k2 % 2 == 0 else r"\dfrac{%d\pi}{2}" % k2
        dan += (r"Vẽ ba đường tròn đường kính $AB$, $AM$, $MB$ như hình vẽ. Biết diện tích phần tô đậm (nằm trong hình tròn lớn và nằm ngoài "
                r"hai hình tròn nhỏ) không nhỏ hơn $%s$ cm$^2$." % S)
        hinh = (r"\begin{tikzpicture}[scale=0.5]\draw[fill=gray!40] (0,0) circle (3);\draw[fill=white] (-1.8,0) circle (1.2) (1.2,0) circle (1.8);"
                r"\draw (-3,0) -- (3,0);\node[left] at (-3,0) {$A$};\node[above] at (-0.6,0) {$M$};\node[right] at (3,0) {$B$};\end{tikzpicture}")
        giai = (r"Diện tích phần tô đậm: $\dfrac{\pi}{4}\left[%d^2 - x^2 - \left(%d - x\right)^2\right] = \dfrac{\pi}{2}x\left(%d - x\right)$ "
                r"với $0 \le x \le %d$." % (d, d, d, d) + _XD6
                + r"$\dfrac{\pi}{2}x\left(%d - x\right) \ge %s \Leftrightarrow %s \le 0 \Leftrightarrow %d \le x \le %d$."
                % (d, S, _tam_thuc(1, -d, k2), r1, r2))
    if mc:
        return dict(dan=dan + r" Tất cả các giá trị của $x$ là", mc="", sa="", tho=True, hinh=hinh, giai=giai, kq=r"$%d \le x \le %d$" % (r1, r2),
                    nh=[(r"$0 \le x \le %d$ hoặc $%d \le x \le %d$" % (r1, r2, d), 4), (r"$%d < x < %d$" % (r1, r2), 5),
                        (r"$0 \le x \le %d$" % r2, 7)])
    return dict(dan=dan + r" Giá trị lớn nhất của $x$ bằng bao nhiêu?", mc="", sa="", hinh=hinh, kq=r2,
                nh=_nhieu6(r2, [(r1, 1), (d, None)], lambda t: r2 + t), giai=giai + _XD6 + r"Vậy giá trị lớn nhất của $x$ là $%d$." % r2)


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
    vat = random.choice(["Một quả bóng được đá lên từ mặt đất", "Một tia nước được phun lên từ mặt đất"])
    dan = (vat + r". Giả sử tại điểm cách vị trí xuất phát $x$ mét theo phương ngang, độ cao so với mặt đất là $y = %s$ (mét)." % ct)
    giai = (r"$y > %s \Leftrightarrow %s > %s \Leftrightarrow %s < 0 \Leftrightarrow %d < x < %d$."
            % (_xx6(H), ct, _xx6(H), _tam_thuc(1, -r1 - r2, r1 * r2), r1, r2))
    if mc:
        return dict(dan=dan + r" Độ cao lớn hơn $%s$ m khi và chỉ khi" % _xx6(H), mc="", sa="", tho=True, kq=r"$%d < x < %d$" % (r1, r2), giai=giai,
                    nh=[(r"$0 < x < %d$ hoặc $%d < x < %d$" % (r1, r2, r1 + r2), 4), (r"$0 < x < %d$" % (r1 + r2), 6), (r"$x > %d$" % r1, 7)])
    kq = r2 - r1
    return dict(dan=dan + r" Phần quỹ đạo có độ cao lớn hơn $%s$ m trải dài bao nhiêu mét theo phương ngang?" % _xx6(H), mc="", sa="", kq=kq,
                nh=_nhieu6(kq, [(r1 + r2, 6), (r2, 1), (r1, 1)], lambda t: kq + t),
                giai=giai + _XD6 + r"Khoảng cách theo phương ngang là $%d - %d = %d$ (m)." % (r2, r1, kq))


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
    return dict(dan=mot_cach(r"Tập nghiệm $S$ của phương trình $%s$ là || Tìm tập nghiệm $S$ của phương trình $%s$.") % pt, mc="", sa="",
                kq=S(x2), nh=[(S(x1, x2), 1), (S(x1), 2), (r"$S = \varnothing$", 2)], tho=True,
                giai=r"Bình phương hai vế: $%s = \left(%s\right)^2 \Leftrightarrow %s = 0 \Leftrightarrow x = %s$ hoặc $x = %s$."
                     % (_tam_thuc(*p), vp, _tam_thuc(1, -2 * h, h * h - d), x1, x2) + _XD6
                     + r"Vế phải phải không âm. Với $x = %s$ thì $%s < 0$ (loại); với $x = %s$ thì $%s > 0$ (nhận)." % (x1, vp, x2, vp) + _XD6
                     + r"Vậy %s." % S(x2))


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
    dan = (r"Một trạm quan sát ở vị trí $A$ trên hồ cách bờ hồ thẳng $%d$ km, $B$ là điểm trên bờ gần $A$ nhất. Vị trí $C$ trên bờ cách $B$ $%d$ km. "
           r"Cùng một lúc, bác Tâm chèo thuyền thẳng từ $A$ đến điểm $M$ trên đoạn $BC$ với tốc độ $%d$ km/h, anh Hải đạp xe từ $C$ dọc bờ đến $M$ "
           r"với tốc độ $%d$ km/h, và hai người đến $M$ cùng lúc." % (d, L, v1, v2))
    hoi = r" Điểm $M$ cách $B$ bao nhiêu ki-lô-mét?"
    nh = _nhieu6(str(x), [(str(y), 7), (str(h), 7), (_xx6((L * L - d * d) / (2.0 * L), 1), 8)], lambda t: str(x + t))
    return dict(dan=dan, mc=hoi, sa=hoi, kq=x, nh=nh, dv=" km",
                giai=r"Đặt $BM = x$ (km), $0 \le x \le %d$. Tam giác $ABM$ vuông tại $B$ nên $AM = \sqrt{x^2 + %d}$ và $CM = %d - x$." % (L, d * d, L)
                     + _XD6 + r"Hai người đi hết thời gian như nhau: $\dfrac{\sqrt{x^2 + %d}}{%d} = \dfrac{%d - x}{%d}$." % (d * d, v1, L, v2)
                     + _XD6 + r"Bình phương hai vế, thu gọn: $%s = 0 \Leftrightarrow x = %d$ (nhận) hoặc $x = %s$ (loại)." % (pt, x, kia)
                     + _XD6 + r"Vậy $M$ cách $B$ $%d$ km." % x)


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
    hoi = r" Tính độ dài đoạn $AM$ (đơn vị: xăng-ti-mét)."
    return dict(dan=r"Cho hình chữ nhật $ABCD$ có $AB = %d$ cm, $AD = %d$ cm. Điểm $M$ nằm trên cạnh $AD$ sao cho $BM = %d MD$." % (a, L, k),
                mc=r" Độ dài đoạn $AM$ là", sa=hoi, kq=x, nh=nh, dv=" cm", hinh=hinh,
                giai=r"Đặt $AM = x$ (cm), $0 \le x \le %d$. Tam giác $ABM$ vuông tại $A$ nên $BM = \sqrt{x^2 + %d}$; $MD = %d - x$." % (L, a * a, L)
                     + _XD6 + r"Ta có $\sqrt{x^2 + %d} = %d\left(%d - x\right)$." % (a * a, k, L)
                     + _XD6 + r"Bình phương hai vế, thu gọn: $%s = 0 \Leftrightarrow x = %d$ (nhận) hoặc $x = %s$ (loại)." % (pt, x, kia)
                     + _XD6 + r"Vậy $AM = %d$ cm." % x)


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
                _F(_ml(80, r"Tập xác định của hàm số $y=%s$ là $%s=%s\setminus\{%s\}$" % (ya, _D, _R, _f(-r))),
                   r"Mẫu bằng $0$ khi $x=%s$ nên phải loại $x=%s$, \textbf{không phải} $x=%s$." % (_f(r), _f(r), _f(-r))),
                _F(_ml(91, r"Hàm số $y=%s$ xác định tại $x=%s$" % (ya, _f(r))),
                   r"Tại $x=%s$ mẫu bằng $0$ nên hàm số \textbf{không xác định}." % _f(r)),
                _F(_ml(91, r"Tập xác định của hàm số $y=%s$ là $%s=%s$" % (ya, _D, _R)),
                   r"Hàm số phân thức còn phải loại điểm làm mẫu bằng $0$, đó là $x=%s$." % _f(r)),
                _F(_ml(3, r"Hàm số $y=%s$ không xác định tại $x=%s$" % (ya, _f(t))),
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
                _F(_ml(1, r"Tập xác định của hàm số $y=%s$ là $%s=%s$" % (yb, _D, dsai[0])),
                   r"Biểu thức dưới căn được phép bằng $0$ nên phải lấy cả $x=%s$: $%s=%s$." % (_f(b0), _D, dok)),
                _F(_ml(92, r"Tập xác định của hàm số $y=%s$ là $%s=%s$" % (yb, _D, dsai[1])),
                   r"Giải $%s\ge0$ ra $x%s%s$ nên $%s=%s$." % (_lin(p, q), cmp_, _f(b0), _D, dok)),
                _F(_ml(80, r"Tập xác định của hàm số $y=%s$ là $%s=%s$" % (yb, _D, dsai[2])),
                   r"Đầu mút của tập xác định là nghiệm của $%s=0$, tức $x=%s$ (không phải $x=%s$)." % (_lin(p, q), _f(b0), _f(-b0))),
                _F(_ml(92, r"Hàm số $y=%s$ xác định tại $x=%s$" % (yb, _f(b0 - sg))),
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
                _F(_ml(91, r"Tập xác định của hàm số $y=%s$ là $%s=%s$" % (yc, _D, _half(c0, True))),
                   r"Còn phải loại $x=%s$ vì làm mẫu bằng $0$: $%s=%s$." % (_f(r2), _D, dok2)),
                _F(_ml(1, r"Tập xác định của hàm số $y=%s$ là $%s=%s\setminus\{%s\}$" % (yc, _D, _half(c0, True, False), _f(r2))),
                   r"Tại $x=%s$ biểu thức dưới căn bằng $0$ vẫn xác định nên phải lấy cả $x=%s$." % (_f(c0), _f(c0))),
                _F(_ml(91, r"Hàm số $y=%s$ xác định tại $x=%s$" % (yc, _f(r2))),
                   r"Tại $x=%s$ mẫu bằng $0$ nên hàm số không xác định." % _f(r2)),
                _F(_ml(92, r"Tập xác định của hàm số $y=%s$ là $%s=%s\setminus\{%s\}$" % (yc, _D, _R, _f(r2))),
                   r"Phải thêm điều kiện của căn: $x\ge%s$." % _f(c0)),
                _F(_ml(1, r"Hàm số $y=%s$ không xác định tại $x=%s$" % (yc, _f(c0))),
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
                _F(_ml(91, r"Hàm số $y=%s$ có tập xác định là $%s$ khi và chỉ khi $m\ge%s$" % (yd, _R, _f(pa * pa))),
                   r"Với $m=%s$ mẫu bằng $(x-%s)^2$ triệt tiêu tại $x=%s$, nên $m=%s$ \textbf{không} thoả; điều kiện đúng là $m>%s$." % (_f(pa * pa), _f(pa), _f(pa), _f(pa * pa), _f(pa * pa))),
                _F(_ml(9, r"Hàm số $y=%s$ có tập xác định là $%s$ khi và chỉ khi $m<%s$" % (yd, _R, _f(pa * pa))),
                   r"Khi $m<%s$ thì $\Delta'>0$, mẫu có nghiệm nên phải loại các điểm đó; điều kiện đúng là $m>%s$." % (_f(pa * pa), _f(pa * pa))),
                _F(_ml(9, r"Với $m=%s$, hàm số $y=%s$ có tập xác định là $%s\setminus\{%s\}$" % (_f(m1), yd, _R, _f(pa))),
                   r"Với $m=%s>%s$ mẫu luôn khác $0$ nên tập xác định là $%s$." % (_f(m1), _f(pa * pa), _R)),
                _F(_ml(91, r"Với $m=%s$, hàm số $y=%s$ có tập xác định là $%s$" % (_f(pa * pa), yd, _R)),
                   r"Với $m=%s$ mẫu là $(x-%s)^2=0$ tại $x=%s$ nên phải loại $x=%s$." % (_f(pa * pa), _f(pa), _f(pa), _f(pa))),
                _F(_ml(91, r"Với $m=%s$, hàm số $y=%s$ có tập xác định là $%s$" % (_f(m2), yd, _R)),
                   r"Với $m=%s<%s$ thì $\Delta'>0$, mẫu bằng $0$ tại $x=%s$ và $x=%s$." % (_f(m2), _f(pa * pa), _f(pa - s2), _f(pa + s2))),
            ]
            # THÊM 29/12/2026 (cô Lan: mỗi ý nên có nhiều hơn 3 phát biểu đúng, 3 phát biểu sai)
            nho6 = -((-b0.numerator) // b0.denominator) if right else b0.numerator // b0.denominator
            cucn = "nhỏ" if right else "lớn"
            dem6 = r2 + 2 - c0
            hrm = 10 - pa * pa
            _nd6y(sa, fa,
                  mot_cach(r"Điều kiện xác định của hàm số $y=%s$ là $x\ne%s$ || Hàm số $y=%s$ có điều kiện xác định $x\ne%s$") % (ya, _f(r),),
                  [_ml(80, mot_cach(r"Điều kiện xác định của hàm số $y=%s$ là $x\ne%s$ || Hàm số $y=%s$ có điều kiện xác định $x\ne%s$") % (ya, _f(-r),))] if list(map(str, (ya, _f(-r),))) != list(map(str, (ya, _f(r),))) else [],
                  r"Mẫu $%s\ne0\Leftrightarrow x\ne%s$." % (ma, _f(r),))
            _nd6y(sa, fa,
                  mot_cach(r"Có đúng một số thực không thuộc tập xác định của hàm số $y=%s$ || Tập xác định của hàm số $y=%s$ là tập các số thực bỏ đi đúng một số") % (ya,),
                  [_ml(91, mot_cach(r"Mọi số thực đều thuộc tập xác định của hàm số $y=%s$ || Không có số thực nào bị loại khỏi tập xác định của hàm số $y=%s$") % (ya,))],
                  r"Chỉ có $x=%s$ làm mẫu bằng $0$." % (_f(r),))
            _nd6y(sa, fa,
                  r"Hàm số $y=%s$ xác định trên khoảng $(%s;+\infty)$" % (ya, _f(r),),
                  [_ml(91, r"Hàm số $y=%s$ xác định trên khoảng $(%s;+\infty)$" % (ya, _f(r - 1),))] if list(map(str, (ya, _f(r - 1),))) != list(map(str, (ya, _f(r),))) else [],
                  r"Khoảng đã cho nằm trong tập xác định khi và chỉ khi nó không chứa $x=%s$." % (_f(r),))
            _nd6y(sb, fb,
                  mot_cach(r"Điều kiện xác định của hàm số $y=%s$ là $%s\ge0$ || Hàm số $y=%s$ có điều kiện xác định $%s\ge0$") % (yb, _lin(p, q),),
                  [_ml(1, mot_cach(r"Điều kiện xác định của hàm số $y=%s$ là $%s>0$ || Hàm số $y=%s$ có điều kiện xác định $%s>0$") % (yb, _lin(p, q),))],
                  r"Biểu thức dưới căn bậc hai phải không âm; nó được phép bằng $0$ tại $x=%s$." % (_f(b0),))
            _nd6y(sb, fb,
                  r"Số nguyên %s nhất thuộc tập xác định của hàm số $y=%s$ là $%s$" % (cucn, yb, _f(nho6),),
                  [_ml(92, r"Số nguyên %s nhất thuộc tập xác định của hàm số $y=%s$ là $%s$" % (cucn, yb, _f(nho6 - sg),))] if list(map(str, (cucn, yb, _f(nho6 - sg),))) != list(map(str, (cucn, yb, _f(nho6),))) else [],
                  r"Tập xác định là $%s$." % (dok,))
            _nd6y(sb, fb,
                  mot_cach(r"Mọi số thuộc khoảng $%s$ đều thuộc tập xác định của hàm số $y=%s$ || Khoảng $%s$ là một tập con của tập xác định của hàm số $y=%s$") % (_half(b0, right, False), yb,),
                  [_ml(92, mot_cach(r"Mọi số thuộc khoảng $%s$ đều thuộc tập xác định của hàm số $y=%s$ || Khoảng $%s$ là một tập con của tập xác định của hàm số $y=%s$") % (_half(b0, not right, False), yb,))] if list(map(str, (_half(b0, not right, False), yb,))) != list(map(str, (_half(b0, right, False), yb,))) else [],
                  r"Tập xác định là $%s$." % (dok,))
            _nd6y(sc, fc,
                  mot_cach(r"Điều kiện xác định của hàm số $y=%s$ là $x\ge%s$ và $x\ne%s$ || Hàm số $y=%s$ có điều kiện xác định $x\ge%s$ và $x\ne%s$") % (yc, _f(c0), _f(r2),),
                  [_ml(1, mot_cach(r"Điều kiện xác định của hàm số $y=%s$ là $x>%s$ và $x\ne%s$ || Hàm số $y=%s$ có điều kiện xác định $x>%s$ và $x\ne%s$") % (yc, _f(c0), _f(r2),))],
                  r"Cần $%s\ge0$ và $%s\ne0$." % (_lin(p2, q2), _lin(1, -r2),))
            _nd6y(sc, fc,
                  r"Trong đoạn $[%s;%s]$ có đúng $%d$ số nguyên thuộc tập xác định của hàm số $y=%s$" % (_f(c0 - 2), _f(r2 + 2), dem6, yc,),
                  [_ml(91, r"Trong đoạn $[%s;%s]$ có đúng $%d$ số nguyên thuộc tập xác định của hàm số $y=%s$" % (_f(c0 - 2), _f(r2 + 2), dem6 + 1, yc,))] if list(map(str, (_f(c0 - 2), _f(r2 + 2), dem6 + 1, yc,))) != list(map(str, (_f(c0 - 2), _f(r2 + 2), dem6, yc,))) else [],
                  r"Đó là các số nguyên từ $%s$ đến $%s$, trừ số $%s$." % (_f(c0), _f(r2 + 2), _f(r2),))
            _nd6y(sd, fd,
                  mot_cach(r"Có đúng $%d$ số nguyên $m$ thuộc đoạn $[-10;10]$ để hàm số $y=%s$ có tập xác định là $%s$ || Với đúng $%d$ giá trị nguyên của $m$ thuộc đoạn $[-10;10]$, hàm số $y=%s$ xác định trên $%s$") % (hrm, yd, _R,),
                  [_ml(91, mot_cach(r"Có đúng $%d$ số nguyên $m$ thuộc đoạn $[-10;10]$ để hàm số $y=%s$ có tập xác định là $%s$ || Với đúng $%d$ giá trị nguyên của $m$ thuộc đoạn $[-10;10]$, hàm số $y=%s$ xác định trên $%s$") % (hrm + 1, yd, _R,))] if list(map(str, (hrm + 1, yd, _R,))) != list(map(str, (hrm, yd, _R,))) else [],
                  r"Điều kiện là $m>%s$; các số nguyên từ $%s$ đến $10$ gồm $%d$ số." % (_f(pa * pa), _f(pa * pa + 1), hrm,))
            _nd6y(sd, fd,
                  mot_cach(r"Với mọi $m<%s$, tập xác định của hàm số $y=%s$ là tập $%s$ bỏ đi đúng hai số || Khi $m<%s$, có đúng hai số thực không thuộc tập xác định của hàm số $y=%s$ trên $%s$") % (_f(pa * pa), yd, _R,),
                  [_ml(9, mot_cach(r"Với mọi $m<%s$, tập xác định của hàm số $y=%s$ là tập $%s$ bỏ đi đúng một số || Khi $m<%s$, có đúng một số thực không thuộc tập xác định của hàm số $y=%s$ trên $%s$") % (_f(pa * pa), yd, _R,))],
                  r"Khi $m<%s$ thì $\Delta'=%s-m>0$ nên mẫu có hai nghiệm phân biệt." % (_f(pa * pa), _f(pa * pa),))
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
                _F(_ml(1, r"Đỉnh của $(P)$ là điểm $I%s$" % _pt(-h, k)),
                   r"Hoành độ đỉnh $x_I=-\dfrac{b}{2a}=%s$ (không phải $%s$); đỉnh là $I%s$." % (_f(h), _f(-h), I)),
                _F(_ml(7, r"Đỉnh của $(P)$ là điểm $I%s$" % _pt(h, -k)),
                   r"Tung độ đỉnh $y_I=f(%s)=%s$ (không phải $%s$)." % (_f(h), _f(k), _f(-k))),
                _F(_ml(1, r"Trục đối xứng của $(P)$ là đường thẳng $x=%s$" % _f(-h)),
                   r"Trục đối xứng là $x=-\dfrac{b}{2a}=%s$." % _f(h)),
                _F(_ml(5, r"$(P)$ cắt trục tung tại điểm $%s$" % _pt(0, b)),
                   r"Giao điểm với $Oy$ có tung độ $c=%s$, không phải hệ số $b$." % _f(c)),
                _F(_ml(6, r"Parabol $(P)$ có bề lõm hướng %s" % ct2),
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
                _F(_ml(4, r"Hàm số %s trên khoảng $(%s;+\infty)$" % (right_f, _f(h))),
                   r"Vì $a%s0$ nên hàm số %s (không phải %s) trên $(%s;+\infty)$." % (">" if up else "<", right_t, right_f, _f(h))),
                _F(_ml(4, r"Hàm số %s trên khoảng $(-\infty;%s)$" % (right_t, _f(h))),
                   r"Vì $a%s0$ nên hàm số %s (không phải %s) trên $(-\infty;%s)$." % (">" if up else "<", right_f, right_t, _f(h))),
                _F(_ml(5, r"Hàm số đạt giá trị %s bằng $%s$ tại $x=%s$" % (ext_f, _f(k), _f(h))),
                   r"Vì $a%s0$ nên $y_I=%s$ là giá trị %s, hàm số không có giá trị %s." % (">" if up else "<", _f(k), ext_t, ext_f)),
                _F(_ml(2, r"Hàm số đạt giá trị %s bằng $%s$ tại $x=%s$" % (ext_t, _f(k), _f(-h))),
                   r"Giá trị %s đạt tại đỉnh, tức $x=%s$ (không phải $x=%s$)." % (ext_t, _f(h), _f(-h))),
                _F(_ml(4, r"Hàm số đồng biến trên $%s$" % _R),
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
                _F(_ml(14, r"Điểm $N%s$ thuộc đồ thị $(P)$" % _pt(t, yt + dd)),
                   r"Với $x=%s$ thì $y=%s\ne%s$." % (_f(t), _f(yt), _f(yt + dd))),
                _F(_ml(11, r"Đồ thị $(P)$ có đúng $%d$ điểm chung với trục hoành" % n_bad),
                   r"$\Delta=%s$ nên số điểm chung là $%d$, không phải $%d$." % (_f(disc), n_ox, n_bad)),
                _F(_ml(5, r"Tập giá trị của hàm số là $%s$" % rng_f),
                   r"Vì $a%s0$ nên tập giá trị là $%s$." % (">" if up else "<", rng_t)),
                _F(_ml(5, r"Tập giá trị của hàm số là $%s$" % _R),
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
                _F(_ml(5, r"Đường thẳng $y=m$ cắt $(P)$ tại hai điểm phân biệt khi và chỉ khi $m%s%s$" % (ineq_f, _f(k))),
                   r"Với $m%s%s$ đường thẳng $y=m$ nằm ngoài miền giá trị nên không cắt $(P)$; điều kiện đúng là $m%s%s$." % (ineq_f, _f(k), ineq, _f(k))),
                _F(_ml(10, r"Đường thẳng $y=m$ cắt $(P)$ tại hai điểm phân biệt khi và chỉ khi $m%s%s$" % (ineq_e, _f(k))),
                   r"Với $m=%s$ đường thẳng chỉ có một điểm chung với $(P)$ nên phải là $m%s%s$." % (_f(k), ineq, _f(k))),
                _F(_ml(10, r"Có đúng $%d$ giá trị nguyên của $m$ thuộc đoạn $[%s;%s]$ để đường thẳng $y=m$ cắt $(P)$ tại hai điểm phân biệt" % (cnt + 1, _f(-M), _f(M))),
                   r"Điều kiện $m%s%s$ chỉ cho $%d$ giá trị nguyên (không tính $m=%s$)." % (ineq, _f(k), cnt, _f(k))),
                _F(r"Giá trị %s của hàm số trên đoạn $[%s;%s]$ bằng $%s$" % (ext_e, _f(u), _f(v), _f(val + dd)),
                   r"Giá trị %s là $%s$ (so sánh $f(%s)=%s$ và $f(%s)=%s$)." % (ext_e, _f(val), _f(u), _f(f(u)), _f(v), _f(f(v)))),
                _F(_ml(10, r"Đường thẳng $y=%s$ không có điểm chung với $(P)$" % _f(k)),
                   r"Đường thẳng $y=%s$ chạm $(P)$ tại đỉnh $I%s$." % (_f(k), I)),
            ]
            # THÊM 29/12/2026 (cô Lan: mỗi ý nên có nhiều hơn 3 phát biểu đúng, 3 phát biểu sai)
            ge6, le6 = (r"\ge", r"\le") if up else (r"\le", r"\ge")
            du6 = 1 if up else -1
            _nd6y(sa, fa,
                  mot_cach(r"Đỉnh của $(P)$ có hoành độ bằng $%s$ || Hoành độ đỉnh của parabol $(P)$ là $%s$") % (_f(h),),
                  [_ml(1, mot_cach(r"Đỉnh của $(P)$ có hoành độ bằng $%s$ || Hoành độ đỉnh của parabol $(P)$ là $%s$") % (_f(-h),))] if list(map(str, (_f(-h),))) != list(map(str, (_f(h),))) else [],
                  r"$x_I=-\dfrac{b}{2a}=%s$." % (_f(h),))
            _nd6y(sa, fa,
                  mot_cach(r"Hệ số $a$ của hàm số bằng $%s$ || Trong công thức của hàm số, hệ số của $x^2$ là $%s$") % (_f(a),),
                  [_ml(8, mot_cach(r"Hệ số $a$ của hàm số bằng $%s$ || Trong công thức của hàm số, hệ số của $x^2$ là $%s$") % (_f(b),))] if list(map(str, (_f(b),))) != list(map(str, (_f(a),))) else [],
                  r"Hệ số của $x^2$ là $%s$, hệ số của $x$ là $%s$." % (_f(a), _f(b),))
            _nd6y(sb, fb,
                  r"Hàm số %s trên khoảng $%s$" % (right_t, _pt(h + 1, h + 4),),
                  [_ml(4, r"Hàm số %s trên khoảng $%s$" % (right_f, _pt(h + 1, h + 4),))] if list(map(str, (right_f, _pt(h + 1, h + 4),))) != list(map(str, (right_t, _pt(h + 1, h + 4),))) else [],
                  r"Khoảng này nằm bên phải hoành độ đỉnh $x=%s$, ở đó hàm số %s." % (_f(h), right_t,))
            _nd6y(sb, fb,
                  mot_cach(r"Giá trị của hàm số tại $x=%s$ bằng $%s$ || Khi $x=%s$ thì $y=%s$") % (_f(h + 1), _f(k + a),),
                  [_ml(80, mot_cach(r"Giá trị của hàm số tại $x=%s$ bằng $%s$ || Khi $x=%s$ thì $y=%s$") % (_f(h + 1), _f(k - a),))] if list(map(str, (_f(h + 1), _f(k - a),))) != list(map(str, (_f(h + 1), _f(k + a),))) else [],
                  r"Thay $x=%s$ được $y=%s$." % (_f(h + 1), _f(k + a),))
            _nd6y(sb, fb,
                  r"Hàm số không có giá trị %s trên $%s$" % (ext_f, _R,),
                  [_ml(5, r"Hàm số không có giá trị %s trên $%s$" % (ext_t, _R,))] if list(map(str, (ext_t, _R,))) != list(map(str, (ext_f, _R,))) else [],
                  r"Hệ số $a=%s$ nên trên $%s$ hàm số chỉ có giá trị %s." % (_f(a), _R, ext_t,))
            _nd6y(sc, fc,
                  mot_cach(r"Hai điểm của $(P)$ có hoành độ $%s$ và $%s$ có cùng tung độ || Tại $x=%s$ và $x=%s$, hàm số nhận cùng một giá trị") % (_f(h - 2), _f(h + 2),),
                  [_ml(9, mot_cach(r"Hai điểm của $(P)$ có hoành độ $%s$ và $%s$ có cùng tung độ || Tại $x=%s$ và $x=%s$, hàm số nhận cùng một giá trị") % (_f(h - 2), _f(h + 1),))] if list(map(str, (_f(h - 2), _f(h + 1),))) != list(map(str, (_f(h - 2), _f(h + 2),))) else [],
                  r"Hai điểm của $(P)$ có cùng tung độ khi hai hoành độ đối xứng nhau qua trục $x=%s$." % (_f(h),))
            _nd6y(sc, fc,
                  mot_cach(r"Mọi điểm $(x;y)$ thuộc $(P)$ đều thoả mãn $y%s%s$ || Tung độ của mọi điểm thuộc $(P)$ thoả mãn $y%s%s$") % (ge6, _f(k),),
                  [_ml(5, mot_cach(r"Mọi điểm $(x;y)$ thuộc $(P)$ đều thoả mãn $y%s%s$ || Tung độ của mọi điểm thuộc $(P)$ thoả mãn $y%s%s$") % (le6, _f(k),))] if list(map(str, (le6, _f(k),))) != list(map(str, (ge6, _f(k),))) else [],
                  r"Tại đỉnh $I%s$, hàm số đạt giá trị %s." % (I, ext_t,))
            _nd6y(sc, fc,
                  mot_cach(r"Đỉnh của $(P)$ cách trục hoành một khoảng bằng $%s$ || Khoảng cách từ đỉnh của $(P)$ đến trục hoành là $%s$") % (_f(abs(k)),),
                  [_ml(1, mot_cach(r"Đỉnh của $(P)$ cách trục hoành một khoảng bằng $%s$ || Khoảng cách từ đỉnh của $(P)$ đến trục hoành là $%s$") % (_f(abs(h)),))] if list(map(str, (_f(abs(h)),))) != list(map(str, (_f(abs(k)),))) else [],
                  r"Đỉnh là $I%s$, khoảng cách đến trục hoành bằng giá trị tuyệt đối của tung độ." % (I,))
            _nd6y(sd, fd,
                  mot_cach(r"Phương trình $%s=%s$ vô nghiệm || Không có giá trị nào của $x$ để $%s=%s$") % (yq, _f(k - du6),),
                  [_ml(11, mot_cach(r"Phương trình $%s=%s$ vô nghiệm || Không có giá trị nào của $x$ để $%s=%s$") % (yq, _f(k + du6),))] if list(map(str, (yq, _f(k + du6),))) != list(map(str, (yq, _f(k - du6),))) else [],
                  r"Phương trình có nghiệm khi và chỉ khi vế phải thuộc tập giá trị $%s$." % (rng_t,))
            _nd6y(sd, fd,
                  r"Trên đoạn $[%s;%s]$, hàm số có giá trị %s bằng $%s$" % (_f(h + 1), _f(h + 3), ext_t, _f(k + a),),
                  [_ml(15, r"Trên đoạn $[%s;%s]$, hàm số có giá trị %s bằng $%s$" % (_f(h + 1), _f(h + 3), ext_t, _f(k),))] if list(map(str, (_f(h + 1), _f(h + 3), ext_t, _f(k),))) != list(map(str, (_f(h + 1), _f(h + 3), ext_t, _f(k + a),))) else [],
                  r"Hoành độ đỉnh $x=%s$ không thuộc đoạn này; trên đoạn này hàm số %s nên giá trị %s đạt tại $x=%s$ và bằng $%s$." % (_f(h), right_t, ext_t, _f(h + 1), _f(k + a),))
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
                _F(_ml(80, r"Tam thức $f(x)$ có hai nghiệm phân biệt $x=%s$ và $x=%s$" % (_f(-r1), _f(-r2))),
                   r"Nghiệm của $f(x)$ là $%s$ và $%s$ (thử: $f(%s)=0$)." % (_f(r1), _f(r2), _f(r1))),
                _F(_ml(3, r"Biệt thức của $f(x)$ là $\Delta=%s$" % _f(Dsai)),
                   r"$\Delta=b^2-4ac=%s$." % _f(D0)),
                _F(_ml(8, r"Tam thức $f(x)$ vô nghiệm"),
                   r"$\Delta=%s>0$ nên $f(x)$ có hai nghiệm phân biệt." % _f(D0)),
                _F(_ml(80, r"Tổng hai nghiệm của $f(x)$ bằng $%s$" % _f(-(r1 + r2))),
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
                _F(_ml(3, r"$f(%s)%s0$" % (_f(t_in2), op(t_in2))),
                   r"$f(%s)=%s$ nên $f(%s)%s0$." % (_f(t_in2), _f(f(t_in2)), _f(t_in2), sg(t_in2))),
                _F(_ml(3, r"$f(%s)%s0$" % (_f(t_r), op(t_r))),
                   r"$f(%s)=%s$ nên $f(%s)%s0$." % (_f(t_r), _f(f(t_r)), _f(t_r), sg(t_r))),
                _F(_ml(3, r"$f(x)$ cùng dấu với hệ số $a$ khi $x\in(%s;%s)$" % (_f(r1), _f(r2))),
                   r"Trong khoảng hai nghiệm, $f(x)$ trái dấu với $a=%s$ (mang dấu %s)." % (_f(a), opp)),
                _F(_ml(3, r"$f(x)$ trái dấu với hệ số $a$ khi $x\in(-\infty;%s)$" % _f(r1)),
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
                _F(_ml(2, r"Tập nghiệm của bất phương trình $f(x)%s0$ là $(%s;%s)$" % (sym, _f(r1), _f(r2))),
                   r"Dấu $%s$ cho phép lấy cả hai nghiệm $%s$ và $%s$: tập nghiệm là $[%s;%s]$." % (sym, _f(r1), _f(r2), _f(r1), _f(r2))),
                _F(_ml(5, r"Bất phương trình $f(x)%s0$ có đúng $%d$ nghiệm nguyên" % (sym, N + 1)),
                   r"Có $%d$ nghiệm nguyên từ $%s$ đến $%s$." % (N, _f(r1), _f(r2))),
                _F(r"Tổng các nghiệm nguyên của bất phương trình $f(x)%s0$ bằng $%s$" % (sym, _f(S2)),
                   r"Tổng các số nguyên từ $%s$ đến $%s$ bằng $%s$." % (_f(r1), _f(r2), _f(S))),
                _F(_ml(1, r"$x=%s$ là một nghiệm của bất phương trình $f(x)%s0$" % (_f(r2 + 1), sym)),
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
                _F(_ml(6, r"$g(x)>0$ với mọi $x\in%s$ khi và chỉ khi $m\ge%s$" % (_R, _f(pm * pm))),
                   r"Với $m=%s$ thì $g(%s)=0$ nên $g(x)>0$ không còn đúng với mọi $x$; điều kiện đúng là $m>%s$." % (_f(pm * pm), _f(pm), _f(pm * pm))),
                _F(_ml(6, r"$g(x)>0$ với mọi $x\in%s$ khi và chỉ khi $m<%s$" % (_R, _f(pm * pm))),
                   r"Với $m<%s$ thì $\Delta'>0$, $g$ đổi dấu; điều kiện đúng là $m>%s$." % (_f(pm * pm), _f(pm * pm))),
                _F(_ml(6, r"Với $m=%s$ thì $g(x)>0$ với mọi $x\in%s$" % (_f(pm * pm), _R)),
                   r"Với $m=%s$ thì $g(%s)=0$, không phải $>0$." % (_f(pm * pm), _f(pm))),
                _F(_ml(6, r"Với $m=%s$ thì $g(x)\ge0$ với mọi $x\in%s$" % (_f(pm * pm - 1), _R)),
                   r"Với $m=%s$ thì $\Delta'=1>0$ nên $g$ nhận cả giá trị âm (vd $g(%s)=-1$)." % (_f(pm * pm - 1), _f(pm))),
                _F(_ml(6, r"Có đúng $%d$ giá trị nguyên của $m$ thuộc đoạn $[%s;%s]$ để $g(x)\ge0$ với mọi $x\in%s$" % (cnt + 1, _f(-M), _f(M), _R)),
                   r"Điều kiện $m\ge%s$ cho $%d$ giá trị nguyên trong đoạn." % (_f(pm * pm), cnt)),
            ]
            # THÊM 29/12/2026 (cô Lan: mỗi ý nên có nhiều hơn 3 phát biểu đúng, 3 phát biểu sai)
            dau6, dau7 = ("trái dấu", "cùng dấu") if r1 * r2 < 0 else ("cùng dấu", "trái dấu")
            op6 = ">" if leq else "<"
            _nd6y(sa, fa,
                  mot_cach(r"Hệ số $a$ của tam thức $f(x)$ bằng $%s$ || Hệ số của $x^2$ trong $f(x)$ là $%s$") % (_f(a),),
                  [_ml(2, mot_cach(r"Hệ số $a$ của tam thức $f(x)$ bằng $%s$ || Hệ số của $x^2$ trong $f(x)$ là $%s$") % (_f(-a),))] if list(map(str, (_f(-a),))) != list(map(str, (_f(a),))) else [],
                  r"$f(x)=%s$ có $a=%s$." % (fx, _f(a),))
            _nd6y(sa, fa,
                  mot_cach(r"Tích hai nghiệm của $f(x)$ bằng $%s$ || Hai nghiệm của $f(x)$ có tích bằng $%s$") % (_f(r1 * r2),),
                  [_ml(80, mot_cach(r"Tích hai nghiệm của $f(x)$ bằng $%s$ || Hai nghiệm của $f(x)$ có tích bằng $%s$") % (_f(-r1 * r2),))] if list(map(str, (_f(-r1 * r2),))) != list(map(str, (_f(r1 * r2),))) else [],
                  r"Theo Vi-ét: $x_1x_2=\dfrac{c}{a}=%s$." % (_f(r1 * r2),))
            _nd6y(sa, fa,
                  mot_cach(r"Hệ số tự do của $f(x)$ bằng $%s$ || Khi $x=0$ thì $f(x)=%s$") % (_f(c),),
                  [_ml(2, mot_cach(r"Hệ số tự do của $f(x)$ bằng $%s$ || Khi $x=0$ thì $f(x)=%s$") % (_f(-c),))] if list(map(str, (_f(-c),))) != list(map(str, (_f(c),))) else [],
                  r"$f(0)=c=%s$." % (_f(c),))
            _nd6y(sb, fb,
                  mot_cach(r"$f(x)$ trái dấu với hệ số $a$ khi $x\in(%s;%s)$ || Khi $x\in(%s;%s)$, $f(x)$ và hệ số $a$ trái dấu nhau") % (_f(r1), _f(r2),),
                  [_ml(3, mot_cach(r"$f(x)$ trái dấu với hệ số $a$ khi $x\in(%s;%s)$ || Khi $x\in(%s;%s)$, $f(x)$ và hệ số $a$ trái dấu nhau") % (_f(r2), _f(r2 + 2),))] if list(map(str, (_f(r2), _f(r2 + 2),))) != list(map(str, (_f(r1), _f(r2),))) else [],
                  r"$f(x)$ chỉ trái dấu với $a$ ở trong khoảng hai nghiệm $(%s;%s)$." % (_f(r1), _f(r2),))
            _nd6y(sb, fb,
                  mot_cach(r"Hai nghiệm của $f(x)$ %s || Phương trình $f(x)=0$ có hai nghiệm %s") % (dau6,),
                  [mot_cach(r"Hai nghiệm của $f(x)$ %s || Phương trình $f(x)=0$ có hai nghiệm %s") % (dau7,)] if list(map(str, (dau7,))) != list(map(str, (dau6,))) else [],
                  r"Hai nghiệm là $%s$ và $%s$, tích hai nghiệm bằng $%s$." % (_f(r1), _f(r2), _f(r1 * r2),))
            _nd6y(sb, fb,
                  mot_cach(r"Giá trị của $f(x)$ tại $x=%s$ bằng $0$ || Khi $x=%s$ thì $f(x)=0$") % (_f(r2),),
                  [_ml(6, mot_cach(r"Giá trị của $f(x)$ tại $x=%s$ bằng $0$ || Khi $x=%s$ thì $f(x)=0$") % (_f(r2 + 1),))] if list(map(str, (_f(r2 + 1),))) != list(map(str, (_f(r2),))) else [],
                  r"$f(x)$ chỉ bằng $0$ tại $x=%s$ và $x=%s$." % (_f(r1), _f(r2),))
            _nd6y(sc, fc,
                  mot_cach(r"Nghiệm nguyên lớn nhất của bất phương trình $f(x)%s0$ là $%s$ || Trong các nghiệm nguyên của bất phương trình $f(x)%s0$, số lớn nhất là $%s$") % (sym, _f(r2),),
                  [_ml(2, mot_cach(r"Nghiệm nguyên lớn nhất của bất phương trình $f(x)%s0$ là $%s$ || Trong các nghiệm nguyên của bất phương trình $f(x)%s0$, số lớn nhất là $%s$") % (sym, _f(r2 - 1),))] if list(map(str, (sym, _f(r2 - 1),))) != list(map(str, (sym, _f(r2),))) else [],
                  r"Tập nghiệm là $[%s;%s]$." % (_f(r1), _f(r2),))
            _nd6y(sc, fc,
                  mot_cach(r"Bất phương trình $f(x)%s0$ nghiệm đúng khi $x<%s$ hoặc $x>%s$ || Các nghiệm của bất phương trình $f(x)%s0$ là $x<%s$ hoặc $x>%s$") % (op6, _f(r1), _f(r2),),
                  [_ml(1, mot_cach(r"Bất phương trình $f(x)%s0$ nghiệm đúng khi $%s<x<%s$ || Các nghiệm của bất phương trình $f(x)%s0$ là $%s<x<%s$") % (op6, _f(r1), _f(r2),))],
                  r"$f(x)$ cùng dấu với $a=%s$ ở ngoài đoạn $[%s;%s]$ và trái dấu với $a$ ở trong khoảng hai nghiệm." % (_f(a), _f(r1), _f(r2),))
            _nd6y(sd, fd,
                  mot_cach(r"Điều kiện cần và đủ để phương trình $g(x)=0$ có hai nghiệm phân biệt là $m<%s$ || Tam thức $g(x)$ có hai nghiệm phân biệt khi và chỉ khi $m<%s$") % (_f(pm * pm),),
                  [_ml(6, mot_cach(r"Điều kiện cần và đủ để phương trình $g(x)=0$ có hai nghiệm phân biệt là $m>%s$ || Tam thức $g(x)$ có hai nghiệm phân biệt khi và chỉ khi $m>%s$") % (_f(pm * pm),))],
                  r"$\Delta'=%s-m>0\Leftrightarrow m<%s$." % (_f(pm * pm), _f(pm * pm),))
            _nd6y(sd, fd,
                  mot_cach(r"Giá trị nhỏ nhất của $g(x)$ bằng $m-%s$ || Khi $x$ thay đổi, $g(x)$ có giá trị nhỏ nhất là $m-%s$") % (_f(pm * pm),),
                  [_ml(80, mot_cach(r"Giá trị nhỏ nhất của $g(x)$ bằng $m+%s$ || Khi $x$ thay đổi, $g(x)$ có giá trị nhỏ nhất là $m+%s$") % (_f(pm * pm),))],
                  r"$g(x)=(x-%s)^2+m-%s\ge m-%s$, dấu bằng xảy ra khi $x=%s$." % (_f(pm), _f(pm * pm), _f(pm * pm), _f(pm),))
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
                _F(_ml(1, r"$x=%s$ là nghiệm của phương trình (1)" % _f(rb)),
                   r"Với $x=%s$ vế phải bằng $%s<0$ trong khi vế trái $\ge0$ nên không thoả." % (_f(rb), _f(-w))),
                _F(_ml(2, r"$x=%s$ không là nghiệm của phương trình (1)" % _f(rg)),
                   r"Thay $x=%s$ hai vế cùng bằng $%s$ nên $x=%s$ là nghiệm." % (_f(rg), _f(u), _f(rg))),
                _F(_ml(4, r"Nghiệm của phương trình (1) (nếu có) phải thoả $x\le%s$" % _f(s)),
                   r"Cần vế phải $x-%s\ge0$, tức $x\ge%s$." % (_f(s) if s >= 0 else "(%s)" % _f(s), _f(s))),
                _F(_ml(1, r"Phương trình (1) có hai nghiệm là $x=%s$ và $x=%s$" % (_f(rg), _f(rb))),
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
                _F(_ml(82, r"Bình phương hai vế của (1) ta được phương trình hệ quả $%s=0$" % hq_sai),
                   r"Khai triển $(x-%s)^2$ đúng sẽ được $%s=0$." % (_f(s), hq)),
                _F(_ml(1, r"Tập nghiệm của phương trình (1) là $S=\{%s;%s\}$" % (_f(rb), _f(rg))),
                   r"$x=%s$ không thoả điều kiện $x\ge%s$ nên bị loại; $S=\{%s\}$." % (_f(rb), _f(s), _f(rg))),
                _F(_ml(1, r"Tập nghiệm của phương trình (1) là $S=\{%s\}$" % _f(rb)),
                   r"Chính $x=%s$ mới thoả (1), còn $x=%s$ là nghiệm ngoại lai." % (_f(rg), _f(rb))),
                _F(_ml(2, r"Phương trình (1) vô nghiệm"),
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
                _F(_ml(1, r"Phương trình (1) có đúng hai nghiệm"),
                   r"Nghiệm $x=%s$ bị loại do vế phải âm, (1) chỉ có một nghiệm." % _f(rb)),
                # 29/12/2026: khi rb = 0 thì rg + rb = rg nên phát biểu này lại ĐÚNG - chỉ dùng khi rb khác 0
                *([_F(_ml(1, r"Tổng các nghiệm của phương trình (1) bằng $%s$" % _f(rg + rb)),
                   r"$%s$ là tổng hai nghiệm của phương trình hệ quả; (1) chỉ có nghiệm $x=%s$ nên tổng bằng $%s$." % (_f(rg + rb), _f(rg), _f(rg)))] if rb else []),
                _F(_ml(4, r"Phương trình $\sqrt{%s}=%s$ có nghiệm $x=%s$" % (rad, _lin(-1, s), _f(rg))),
                   r"Với $x=%s$ vế phải bằng $%s<0$ nên không thoả; phương trình này chỉ có nghiệm $x=%s$." % (_f(rg), _f(-u), _f(rb))),
                _F(_ml(2, r"Phương trình (1) vô nghiệm"),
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
                _F(_ml(6, r"Phương trình (2) có nghiệm khi và chỉ khi $m\le%s$" % _fr(m0)),
                   r"Điều kiện đúng là $m\ge%s$." % _fr(m0)),
                _F(_ml(6, r"Có đúng $%d$ giá trị nguyên của $m$ thuộc đoạn $[%s;%s]$ để phương trình (2) có nghiệm" % (cnt + 1, _f(-M), _f(M))),
                   r"Điều kiện $m\ge%s$ cho $%d$ giá trị nguyên trong đoạn." % (_fr(m0), cnt)),
                _F(_ml(6, r"Với $m=%s$ thì phương trình (2) có nghiệm" % _f(ceil_m0 - 1)),
                   r"Có $m=%s<%s$ nên $\Delta<0$, (2) vô nghiệm." % (_f(ceil_m0 - 1), _fr(m0))),
                _F(_ml(6, r"Phương trình (2) có nghiệm với mọi giá trị của $m$"),
                   r"Với $m<%s$ phương trình (2) vô nghiệm." % _fr(m0)),
            ]
            # THÊM 29/12/2026 (cô Lan: mỗi ý nên có nhiều hơn 3 phát biểu đúng, 3 phát biểu sai)
            _nd6y(sa, fa,
                  r"Khi $x=%s$, biểu thức dưới dấu căn của phương trình (1) bằng $%s$" % (_f(rg), _f(u * u),),
                  [r"Khi $x=%s$, biểu thức dưới dấu căn của phương trình (1) bằng $%s$" % (_f(rg), _f(u),)] if list(map(str, (_f(rg), _f(u),))) != list(map(str, (_f(rg), _f(u * u),))) else [],
                  r"Thay $x=%s$ vào $%s$ được $%s$." % (_f(rg), rad, _f(u * u),))
            _nd6y(sa, fa,
                  mot_cach(r"Khi $x=%s$, vế phải của phương trình (1) bằng $%s$ || Tại $x=%s$, vế phải của phương trình (1) nhận giá trị $%s$") % (_f(rb), _f(-w),),
                  [_ml(80, mot_cach(r"Khi $x=%s$, vế phải của phương trình (1) bằng $%s$ || Tại $x=%s$, vế phải của phương trình (1) nhận giá trị $%s$") % (_f(rb), _f(w),))] if list(map(str, (_f(rb), _f(w),))) != list(map(str, (_f(rb), _f(-w),))) else [],
                  r"Vế phải là $%s$; thay $x=%s$ được $%s$." % (_lin(1, -s), _f(rb), _f(-w),))
            _nd6y(sa, fa,
                  mot_cach(r"Khi giải phương trình (1) bằng cách bình phương hai vế, cần thử lại các nghiệm tìm được || Bình phương hai vế của phương trình (1) có thể làm xuất hiện nghiệm ngoại lai"),
                  [_ml(1, mot_cach(r"Khi giải phương trình (1) bằng cách bình phương hai vế, không cần thử lại các nghiệm tìm được || Bình phương hai vế của phương trình (1) không bao giờ làm xuất hiện nghiệm ngoại lai"))],
                  r"Bình phương hai vế chỉ cho phương trình hệ quả; ở đây $x=%s$ là nghiệm ngoại lai." % (_f(rb),))
            _nd6y(sb, fb,
                  mot_cach(r"$x=%s$ là nghiệm của phương trình hệ quả $%s=0$ nhưng không thoả mãn (1) || Số $%s$ là nghiệm của phương trình hệ quả $%s=0$ nhưng bị loại khi thử lại vào (1)") % (_f(rb), hq,),
                  [_ml(2, mot_cach(r"$x=%s$ là nghiệm của phương trình hệ quả $%s=0$ nhưng không thoả mãn (1) || Số $%s$ là nghiệm của phương trình hệ quả $%s=0$ nhưng bị loại khi thử lại vào (1)") % (_f(rg), hq,))] if list(map(str, (_f(rg), hq,))) != list(map(str, (_f(rb), hq,))) else [],
                  r"Phương trình hệ quả có hai nghiệm $%s$ và $%s$; chỉ $x=%s$ thoả mãn (1)." % (_f(rb), _f(rg), _f(rg),))
            _nd6y(sb, fb,
                  mot_cach(r"Tích hai nghiệm của phương trình hệ quả $%s=0$ bằng $%s$ || Phương trình hệ quả $%s=0$ có hai nghiệm với tích bằng $%s$") % (hq, _f(rg * rb),),
                  [_ml(80, mot_cach(r"Tích hai nghiệm của phương trình hệ quả $%s=0$ bằng $%s$ || Phương trình hệ quả $%s=0$ có hai nghiệm với tích bằng $%s$") % (hq, _f(-rg * rb),))] if list(map(str, (hq, _f(-rg * rb),))) != list(map(str, (hq, _f(rg * rb),))) else [],
                  r"Hai nghiệm là $%s$ và $%s$." % (_f(rb), _f(rg),))
            _nd6y(sc, fc,
                  mot_cach(r"Nghiệm của phương trình (1) thuộc khoảng $(%s;%s)$ || Khoảng $(%s;%s)$ chứa nghiệm của phương trình (1)") % (_f(s), _f(rg + 1),),
                  [_ml(4, mot_cach(r"Nghiệm của phương trình (1) thuộc khoảng $(%s;%s)$ || Khoảng $(%s;%s)$ chứa nghiệm của phương trình (1)") % (_f(rb - 1), _f(s),))] if list(map(str, (_f(rb - 1), _f(s),))) != list(map(str, (_f(s), _f(rg + 1),))) else [],
                  r"Phương trình (1) chỉ có nghiệm $x=%s$." % (_f(rg),))
            _nd6y(sc, fc,
                  mot_cach(r"Số nghiệm của phương trình (1) nhỏ hơn số nghiệm của phương trình hệ quả $%s=0$ || Phương trình (1) có ít nghiệm hơn phương trình hệ quả $%s=0$") % (hq,),
                  [_ml(1, mot_cach(r"Số nghiệm của phương trình (1) bằng số nghiệm của phương trình hệ quả $%s=0$ || Phương trình (1) và phương trình hệ quả $%s=0$ có số nghiệm bằng nhau") % (hq,))],
                  r"Phương trình hệ quả có hai nghiệm, trong đó $x=%s$ bị loại." % (_f(rb),))
            _nd6y(sc, fc,
                  r"Phương trình $\sqrt{%s}=%s$ có nghiệm $x=%s$" % (rad, _lin(-1, s), _f(rb),),
                  [],
                  r"Tại $x=%s$ hai vế cùng bằng $%s$." % (_f(rb), _f(w),))
            _nd6y(sd, fd,
                  mot_cach(r"Khi $m=%s$ thì phương trình (2) vô nghiệm || Phương trình (2) không có nghiệm nào khi $m=%s$") % (_f(ceil_m0 - 1),),
                  [_ml(6, mot_cach(r"Khi $m=%s$ thì phương trình (2) vô nghiệm || Phương trình (2) không có nghiệm nào khi $m=%s$") % (_f(m_in),))] if list(map(str, (_f(m_in),))) != list(map(str, (_f(ceil_m0 - 1),))) else [],
                  r"Phương trình (2) có nghiệm khi và chỉ khi $m\ge%s$." % (_fr(m0),))
            _nd6y(sd, fd,
                  mot_cach(r"Số nguyên $m$ nhỏ nhất để phương trình (2) có nghiệm là $%s$ || Giá trị nguyên nhỏ nhất của $m$ để phương trình (2) có nghiệm bằng $%s$") % (_f(ceil_m0),),
                  [_ml(6, mot_cach(r"Số nguyên $m$ nhỏ nhất để phương trình (2) có nghiệm là $%s$ || Giá trị nguyên nhỏ nhất của $m$ để phương trình (2) có nghiệm bằng $%s$") % (_f(ceil_m0 + 1),))] if list(map(str, (_f(ceil_m0 + 1),))) != list(map(str, (_f(ceil_m0),))) else [],
                  r"Phương trình (2) có nghiệm khi và chỉ khi $m\ge%s$." % (_fr(m0),))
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
    [r"Hàm số @1 nghịch biến trên khoảng nào sau đây?",
     r"Khoảng nào sau đây là khoảng nghịch biến của hàm số @1?",
     r"Trên khoảng nào sau đây, hàm số @1 nghịch biến?"],
    [r"Hàm số @1 đồng biến trên khoảng nào sau đây?",
     r"Khoảng nào sau đây là khoảng đồng biến của hàm số @1?",
     r"Trên khoảng nào sau đây, hàm số @1 đồng biến?"],
    [r"Tìm số nguyên lớn nhất thuộc tập xác định của hàm số @1.",
     r"Số nguyên lớn nhất thuộc tập xác định của hàm số @1 là bao nhiêu?",
     r"Trong tập xác định của hàm số @1, số nguyên lớn nhất bằng bao nhiêu?"],
    [r"Tìm số nguyên nhỏ nhất thuộc tập xác định của hàm số @1.",
     r"Số nguyên nhỏ nhất thuộc tập xác định của hàm số @1 là bao nhiêu?",
     r"Trong tập xác định của hàm số @1, số nguyên nhỏ nhất bằng bao nhiêu?"],
    [r"Người đó thuê được nhiều nhất bao nhiêu ngày liên tiếp?",
     r"Hỏi người đó thuê được nhiều nhất bao nhiêu ngày liên tiếp?",
     r"Số ngày liên tiếp nhiều nhất mà người đó thuê được là bao nhiêu?",
     r"Với số tiền đó, người ấy thuê được nhiều nhất bao nhiêu ngày liên tiếp?"],
    [r"Vị trí hai xe gặp nhau cách trường bao nhiêu ki-lô-mét?",
     r"Hỏi hai xe gặp nhau tại vị trí cách trường bao nhiêu ki-lô-mét?",
     r"Khi gặp nhau, hai xe cách trường bao nhiêu ki-lô-mét?",
     r"Tính khoảng cách từ trường đến vị trí hai xe gặp nhau (đơn vị: ki-lô-mét)."],
    [r"nằm hoàn toàn phía dưới trục hoành. Gọi",
     r"luôn nằm phía dưới trục hoành. Gọi",
     r"không cắt trục hoành và nằm phía dưới trục hoành. Gọi"],
    [r"nằm hoàn toàn phía trên trục hoành. Gọi",
     r"luôn nằm phía trên trục hoành. Gọi",
     r"không cắt trục hoành và nằm phía trên trục hoành. Gọi"],
    [r"Để doanh thu mỗi tháng lớn nhất, giá bán mỗi sản phẩm cần đặt là",
     r"Doanh thu mỗi tháng lớn nhất khi giá bán mỗi sản phẩm là",
     r"Muốn có doanh thu mỗi tháng lớn nhất thì giá bán mỗi sản phẩm phải là"],
    [r"Tính giá bán mỗi sản phẩm để doanh thu mỗi tháng lớn nhất (đơn vị: nghìn đồng).",
     r"Để doanh thu mỗi tháng lớn nhất, giá bán mỗi sản phẩm bằng bao nhiêu (đơn vị: nghìn đồng)?",
     r"Hỏi phải bán mỗi sản phẩm với giá bao nhiêu để doanh thu mỗi tháng lớn nhất (đơn vị: nghìn đồng)?"],
    [r"Điểm chạm đất cách vị trí ném bao nhiêu mét theo phương ngang?",
     r"Theo phương ngang, điểm chạm đất cách vị trí ném bao nhiêu mét?",
     r"Hỏi quả bóng chạm đất tại điểm cách vị trí ném bao nhiêu mét theo phương ngang?",
     r"Tính khoảng cách theo phương ngang từ vị trí ném đến điểm chạm đất (đơn vị: mét)."],
    [r"Theo mô hình này, năm @1 có @2 bằng bao nhiêu?",
     r"Theo mô hình trên, giá trị của @2 trong năm @1 là bao nhiêu?",
     r"Dùng mô hình này, hãy dự đoán giá trị của @2 trong năm @1.",
     r"Dựa vào hàm số đó, tính @2 trong năm @1."],
    [r"Số tiền phải trả khi thuê phòng trong @1 ngày là",
     r"Thuê phòng trong @1 ngày thì số tiền phải trả là",
     r"Khi thuê phòng @1 ngày, số tiền phải trả là"],
    [r"Tính số tiền phải trả khi thuê phòng trong @1 ngày (đơn vị: nghìn đồng).",
     r"Thuê phòng trong @1 ngày thì phải trả bao nhiêu nghìn đồng?",
     r"Hỏi số tiền phải trả khi thuê phòng trong @1 ngày là bao nhiêu (đơn vị: nghìn đồng)?"],
    [r"Số tiền phải trả khi thuê xe trong @1 ngày là",
     r"Thuê xe trong @1 ngày thì số tiền phải trả là",
     r"Khi thuê xe @1 ngày, số tiền phải trả là"],
    [r"Tính số tiền phải trả khi thuê xe trong @1 ngày (đơn vị: nghìn đồng).",
     r"Thuê xe trong @1 ngày thì phải trả bao nhiêu nghìn đồng?",
     r"Hỏi số tiền phải trả khi thuê xe trong @1 ngày là bao nhiêu (đơn vị: nghìn đồng)?"],
    [r"Số tiền phải trả khi thuê gian hàng trong @1 ngày là",
     r"Thuê gian hàng trong @1 ngày thì số tiền phải trả là",
     r"Khi thuê gian hàng @1 ngày, số tiền phải trả là"],
    [r"Tính số tiền phải trả khi thuê gian hàng trong @1 ngày (đơn vị: nghìn đồng).",
     r"Thuê gian hàng trong @1 ngày thì phải trả bao nhiêu nghìn đồng?",
     r"Hỏi số tiền phải trả khi thuê gian hàng trong @1 ngày là bao nhiêu (đơn vị: nghìn đồng)?"],
    [r"Một nhà mạng có hai gói cước. Gói A: @1 nghìn đồng một tháng, được gọi miễn phí @2 phút, mỗi phút vượt quá @3 phút trả thêm @4 đồng. Gói B: không mất cước tháng, mỗi phút gọi trả @5 đồng.",
     r"Khách hàng của một nhà mạng được chọn một trong hai gói cước. Gói A: mỗi tháng trả @1 nghìn đồng, có @2 phút gọi miễn phí, sau @3 phút thì mỗi phút trả thêm @4 đồng. Gói B: không có cước tháng, gọi phút nào trả phút ấy với giá @5 đồng/phút.",
     r"Một nhà mạng đưa ra hai cách tính cước. Gói A: cước tháng @1 nghìn đồng, miễn phí @2 phút gọi, mỗi phút ngoài @3 phút đó tính thêm @4 đồng. Gói B: không thu cước tháng, mỗi phút gọi tính @5 đồng."],
    [r"Một nhà mạng tính cước gọi điện theo ba mức: @1 phút đầu tiên giá @2 đồng/phút; từ phút thứ @3 đến phút thứ @4 giá @5 đồng/phút; từ phút thứ @6 trở đi giá @7 đồng/phút.",
     r"Cước gọi điện hằng tháng của một nhà mạng chia làm ba mức: @1 phút đầu tính @2 đồng/phút; các phút từ thứ @3 đến thứ @4 tính @5 đồng/phút; kể từ phút thứ @6 tính @7 đồng/phút.",
     r"Khách hàng của một nhà mạng trả @2 đồng/phút cho @1 phút gọi đầu tiên trong tháng, trả @5 đồng/phút từ phút thứ @3 đến phút thứ @4 và trả @7 đồng/phút từ phút thứ @6 trở đi."],
    [r"Một hãng taxi tính tiền như sau: @1 km đầu tiên giá @2 nghìn đồng; từ km thứ @3 đến hết km thứ @4 giá @5 nghìn đồng/km; từ km thứ @6 trở đi giá @7 nghìn đồng/km.",
     r"Bảng giá của một hãng taxi: @1 km đầu tiên giá @2 nghìn đồng; các km từ thứ @3 đến hết thứ @4 giá @5 nghìn đồng/km; kể từ km thứ @6 giá @7 nghìn đồng/km.",
     r"Khi đi taxi của một hãng, hành khách trả @2 nghìn đồng cho @1 km đầu tiên, trả @5 nghìn đồng/km từ km thứ @3 đến hết km thứ @4 và trả @7 nghìn đồng/km từ km thứ @6 trở đi."],
    [r"Một gói cước điện thoại có giá @1 nghìn đồng một tháng và được gọi miễn phí @2 phút. Mỗi phút gọi vượt quá @3 phút phải trả thêm @4 đồng.",
     r"Một nhà mạng bán gói cước @1 nghìn đồng mỗi tháng, trong đó có @2 phút gọi miễn phí. Từ sau phút thứ @3, mỗi phút gọi tính thêm @4 đồng.",
     r"Với gói cước @1 nghìn đồng một tháng, khách hàng được gọi miễn phí @2 phút. Khi gọi quá @3 phút, mỗi phút vượt thêm phải trả @4 đồng."],
    [r"Một gói cước điện thoại có giá @1 nghìn đồng một tháng, được gọi miễn phí @2 phút; mỗi phút gọi vượt quá @3 phút phải trả thêm @4 đồng.",
     r"Một nhà mạng bán gói cước @1 nghìn đồng mỗi tháng, trong đó có @2 phút gọi miễn phí; từ sau phút thứ @3, mỗi phút gọi tính thêm @4 đồng.",
     r"Với gói cước @1 nghìn đồng một tháng, khách hàng được gọi miễn phí @2 phút. Khi gọi quá @3 phút, mỗi phút vượt thêm phải trả @4 đồng."],
    [r"Cho hàm số @1. Lập bảng giá trị của hàm số khi @2 nhận lần lượt các giá trị @3. Tổng các giá trị của @4 trong bảng bằng bao nhiêu?",
     r"Lập bảng giá trị của hàm số @1 với @2 lần lượt bằng @3. Tính tổng các giá trị của @4 trong bảng.",
     r"Khi @2 lần lượt bằng @3, hàm số @1 nhận các giá trị @4 tương ứng. Tính tổng các giá trị @4 đó."],
    [r"Gọi @1 là số lần giảm giá vé, mỗi lần giảm @2 nghìn đồng. Viết công thức tính doanh thu @3 (nghìn đồng) của mỗi buổi diễn theo @4.",
     r"Giả sử có @1 đợt giảm giá vé, mỗi đợt giảm @2 nghìn đồng. Lập công thức biểu thị doanh thu @3 (nghìn đồng) của mỗi buổi diễn theo @4.",
     r"Mỗi lần giảm giá vé @2 nghìn đồng, gọi @1 là số lần giảm. Hãy biểu diễn doanh thu @3 (nghìn đồng) của mỗi buổi diễn theo @4."],
    [r"Một gói cước điện thoại giá @1 nghìn đồng một tháng, được gọi miễn phí @2 phút; mỗi phút vượt quá @3 phút phải trả thêm @4 đồng.",
     r"Một nhà mạng bán gói cước @1 nghìn đồng mỗi tháng, trong đó có @2 phút gọi miễn phí; từ sau phút thứ @3, mỗi phút gọi tính thêm @4 đồng.",
     r"Với gói cước @1 nghìn đồng một tháng, khách hàng được gọi miễn phí @2 phút. Khi gọi quá @3 phút, mỗi phút vượt thêm phải trả @4 đồng."],
    [r"Một quả bóng được đá lên cao. Giả sử độ cao @1 (mét) của quả bóng so với mặt đất sau @2 giây được cho bởi công thức @3.",
     r"Bạn Hùng đá một quả bóng lên cao. Sau @2 giây, quả bóng ở độ cao @1 (mét) so với mặt đất, với @3.",
     r"Sau khi được đá lên @2 giây, một quả bóng có độ cao so với mặt đất là @1 (mét), tính theo công thức @3."],
    [r"Gọi @1 (m) là độ dài mỗi cạnh vuông góc với bức tường. Viết công thức tính diện tích @2 (m@3) của mảnh vườn theo @4.",
     r"Biết mỗi cạnh vuông góc với bức tường dài @1 (m). Lập công thức biểu thị diện tích @2 (m@3) của mảnh vườn theo @4.",
     r"Đặt @1 (m) là độ dài mỗi cạnh vuông góc với bức tường. Hãy biểu diễn diện tích @2 (m@3) của mảnh vườn theo @4."],
    [r"Tại vị trí trên mặt đất nằm giữa hai chân cổng và cách một chân cổng @1 m, chiều cao từ mặt đất lên cổng là @2 m.",
     r"Từ một điểm trên mặt đất nằm giữa hai chân cổng và cách một chân cổng @1 m, người ta đo được chiều cao lên đến cổng là @2 m.",
     r"Biết tại điểm trên mặt đất nằm giữa hai chân cổng, cách một chân cổng @1 m thì cổng cao @2 m."],
    [r"Để lợi nhuận mỗi ngày không thấp hơn @1 nghìn đồng thì giá bán mỗi chiếc bánh cao nhất là bao nhiêu nghìn đồng?",
     r"Muốn mỗi ngày lãi ít nhất @1 nghìn đồng thì chỉ được bán mỗi chiếc bánh với giá cao nhất là bao nhiêu nghìn đồng?",
     r"Tính giá bán cao nhất (nghìn đồng) của mỗi chiếc bánh để lợi nhuận mỗi ngày đạt từ @1 nghìn đồng trở lên."],
    [r"Lập bảng biến thiên của hàm số @1. Biết hàm số đồng biến trên khoảng @2 và nghịch biến trên khoảng @3. Tìm @4.",
     r"Hàm số @1 đồng biến trên khoảng @2 và nghịch biến trên khoảng @3. Lập bảng biến thiên của hàm số rồi tìm @4.",
     r"Dựa vào bảng biến thiên của hàm số @1, tìm số @4 sao cho hàm số nghịch biến trên khoảng @3 và đồng biến trên khoảng @2."],
    [r"Lập bảng biến thiên của hàm số @1. Biết hàm số nghịch biến trên khoảng @2 và đồng biến trên khoảng @3. Tìm @4.",
     r"Hàm số @1 nghịch biến trên khoảng @2 và đồng biến trên khoảng @3. Lập bảng biến thiên của hàm số rồi tìm @4.",
     r"Dựa vào bảng biến thiên của hàm số @1, tìm số @4 sao cho hàm số đồng biến trên khoảng @3 và nghịch biến trên khoảng @2."],
    [r"Cho các bảng giá trị tương ứng của hai đại lượng @1 và @2. Bảng nào cho ta @3 là \textbf{hàm số} của @4?",
     r"Mỗi bảng sau ghi các giá trị tương ứng của hai đại lượng @1 và @2. Đại lượng @3 là \textbf{hàm số} của @4 trong bảng nào?",
     r"Hai đại lượng @1 và @2 nhận các giá trị tương ứng như trong các bảng dưới đây. Bảng nào xác định @3 là \textbf{hàm số} của @4?",
     r"Dưới đây là các bảng giá trị tương ứng của @1 và @2. Theo bảng nào thì @3 là \textbf{hàm số} của @4?"],
    [r"Gọi @1 là đỉnh, @2, @3 là hai giao điểm của đồ thị với trục hoành thì tam giác @4 có diện tích bằng @5",
     r"Đồ thị có đỉnh @1 và cắt trục hoành tại @2, @3; khi đó diện tích tam giác @4 bằng @5",
     r"Tam giác @4 có diện tích bằng @5, trong đó @1 là đỉnh còn @2, @3 là hai giao điểm của đồ thị với trục hoành"],
    [r"Gọi @1 là số phút gọi trong tháng. Khi @2, viết công thức tính số tiền @3 (đồng) phải trả theo gói A.",
     r"Một khách hàng dùng gói A gọi @1 phút trong tháng. Khi @2, hãy biểu thị số tiền @3 (đồng) phải trả theo @1.",
     r"Kí hiệu @1 là số phút gọi trong tháng. Lập công thức tính số tiền @3 (đồng) phải trả theo gói A khi @2."],
    [r"Đỉnh trụ cao @1 m so với mặt cầu; điểm thấp nhất của dây nằm chính giữa hai trụ và cách mặt cầu @2 m.",
     r"Biết đỉnh mỗi trụ cao hơn mặt cầu @1 m, còn điểm thấp nhất của dây ở chính giữa hai trụ và cao hơn mặt cầu @2 m.",
     r"Điểm thấp nhất của dây ở chính giữa hai trụ, cách mặt cầu @2 m; hai đỉnh trụ cùng cao @1 m so với mặt cầu."],
    [r"Một quả bóng được ném thẳng đứng lên cao. Giả sử độ cao của bóng (tính bằng mét) sau @1 giây là @2.",
     r"Từ mặt đất, bạn Hùng ném một quả bóng thẳng đứng lên cao; sau @1 giây, độ cao của bóng (tính bằng mét) là @2.",
     r"Độ cao (tính bằng mét) của một quả bóng sau khi được ném thẳng đứng lên @1 giây là @2."],
    [r"Một cầu treo có dây cáp chính dạng parabol, hai đầu dây gắn vào đỉnh hai trụ cầu cách nhau @1 m.",
     r"Dây cáp chính của một cây cầu treo có dạng parabol, được mắc vào đỉnh của hai trụ cầu cách nhau @1 m.",
     r"Hai trụ của một cây cầu treo cách nhau @1 m. Dây cáp chính nối hai đỉnh trụ có dạng parabol."],
    [r"Tại vị trí trên mặt cầu cách điểm chính giữa cầu @1 m, dây cáp cao bao nhiêu mét so với mặt cầu?",
     r"Hỏi tại điểm trên mặt cầu cách điểm chính giữa cầu @1 m, dây cáp cách mặt cầu bao nhiêu mét?",
     r"Tính độ cao (mét) của dây cáp so với mặt cầu tại vị trí cách điểm chính giữa cầu @1 m."],
    [r"Một chiếc cổng trường có dạng parabol, chân cổng rộng @1 m và đỉnh cổng cao @2 m so với mặt đất.",
     r"Cổng của một trường học có dạng parabol với bề rộng chân cổng là @1 m; điểm cao nhất của cổng cách mặt đất @2 m.",
     r"Một trường học xây cổng hình parabol. Hai chân cổng cách nhau @1 m, đỉnh cổng cách mặt đất @2 m."],
    [r"Có đúng @1 giá trị nguyên của @2 thuộc đoạn @3 để đường thẳng @4 cắt @5 tại hai điểm phân biệt",
     r"Trên đoạn @3 có đúng @1 số nguyên @2 sao cho đường thẳng @4 cắt @5 tại hai điểm phân biệt",
     r"Số giá trị nguyên của @2 thuộc đoạn @3 để đường thẳng @4 có hai điểm chung phân biệt với @5 là @1"],
    [r"Gọi @1 là số phút gọi trong tháng và @2 là số tiền cước (đồng). Viết công thức của hàm số @3.",
     r"Biết @2 (đồng) là số tiền cước khi gọi @1 phút trong tháng. Lập công thức của hàm số @3.",
     r"Kí hiệu @1 là số phút gọi trong tháng, @2 là số tiền cước tính bằng đồng. Hãy viết công thức biểu thị hàm số @3."],
    [r"Một chiếc cổng có dạng parabol, chân cổng rộng @1 m và đỉnh cổng cao @2 m so với mặt đất.",
     r"Cổng vào một công viên có dạng parabol với bề rộng chân cổng là @1 m; điểm cao nhất của cổng cách mặt đất @2 m.",
     r"Người ta xây một cổng chào hình parabol. Hai chân cổng cách nhau @1 m, đỉnh cổng cách mặt đất @2 m."],
    [r"Một quả bóng được ném thẳng đứng lên cao. Giả sử độ cao của bóng (mét) sau @1 giây là @2.",
     r"Từ mặt đất, bạn Hùng ném một quả bóng thẳng đứng lên cao; sau @1 giây, độ cao của bóng (mét) là @2.",
     r"Độ cao (mét) của một quả bóng sau khi được ném thẳng đứng lên @1 giây là @2."],
    [r"Cho tam thức bậc hai @1, với @2 là tham số. Có bao nhiêu số nguyên @3 để @4 với mọi @5?",
     r"Cho tam thức bậc hai @1 (@2 là tham số). Đếm số giá trị nguyên của @3 sao cho @4 với mọi @5.",
     r"Có bao nhiêu giá trị nguyên của tham số @2 để tam thức bậc hai @1 thoả mãn @4 với mọi @5?"],
    [r"Gọi @1 là số phút gọi trong tháng. Khi @2, viết công thức tính số tiền cước @3 (đồng).",
     r"Một khách hàng gọi @1 phút trong tháng. Khi @2, hãy biểu thị số tiền cước @3 (đồng) theo @1.",
     r"Kí hiệu @1 là số phút gọi trong tháng. Lập công thức tính số tiền cước @3 (đồng) khi @2."],
    [r"Một câu lạc bộ kịch bán vé với giá @1 nghìn đồng thì mỗi buổi diễn có @2 người mua vé.",
     r"Khi giá vé là @1 nghìn đồng, mỗi buổi diễn của một câu lạc bộ kịch có @2 người mua vé.",
     r"Một câu lạc bộ kịch đang bán vé @1 nghìn đồng và có @2 người mua vé cho mỗi buổi diễn."],
    [r"Giá bán @1 nằm trong khoảng nào thì lợi nhuận mỗi ngày không thấp hơn @2 nghìn đồng?",
     r"Tìm các giá trị của giá bán @1 để lợi nhuận mỗi ngày ít nhất là @2 nghìn đồng.",
     r"Muốn mỗi ngày lãi từ @2 nghìn đồng trở lên thì giá bán @1 phải thoả mãn điều kiện gì?"],
    [r"Biểu thức @1 (ẩn @2) \textbf{không} phải là tam thức bậc hai khi @3 bằng bao nhiêu?",
     r"Với giá trị nào của @3 thì biểu thức @1 (ẩn @2) \textbf{không} phải là tam thức bậc hai?",
     r"Tìm @3 để biểu thức @1 (ẩn @2) \textbf{không} phải là tam thức bậc hai.",
     r"Cho biểu thức @1 (ẩn @2). Biểu thức đó \textbf{không} là tam thức bậc hai khi @3 bằng bao nhiêu?"],
    [r"Trong một tháng, gọi bao nhiêu phút thì số tiền phải trả theo hai gói bằng nhau?",
     r"Hai gói cước có số tiền phải trả bằng nhau khi số phút gọi trong tháng bằng bao nhiêu?",
     r"Hỏi phải gọi bao nhiêu phút trong một tháng để dùng gói nào cũng trả số tiền như nhau?"],
    [r"Gọi @1 (m) là độ dài một cạnh của mảnh vườn. Tất cả các giá trị có thể của @2 là",
     r"Kí hiệu @1 (m) là độ dài một cạnh của mảnh vườn. Khi đó @2 có thể nhận tất cả các giá trị thoả mãn",
     r"Biết một cạnh của mảnh vườn dài @1 (m). Tìm tất cả các giá trị có thể của @2."],
    [r"Để lợi nhuận mỗi ngày không thấp hơn @1 nghìn đồng thì giá bán @2 phải thoả mãn",
     r"Muốn mỗi ngày lãi ít nhất @1 nghìn đồng thì giá bán @2 phải thoả mãn",
     r"Lợi nhuận mỗi ngày đạt từ @1 nghìn đồng trở lên khi và chỉ khi giá bán @2 thoả mãn"],
    [r"Giá vé bằng bao nhiêu thì doanh thu mỗi buổi diễn lớn nhất? Tính doanh thu đó.",
     r"Tìm giá vé để doanh thu mỗi buổi diễn lớn nhất và tính doanh thu lớn nhất đó.",
     r"Doanh thu lớn nhất của mỗi buổi diễn là bao nhiêu và khi đó giá vé bằng bao nhiêu?"],
    [r"Chọn hệ trục @1 với gốc @2 tại chân cổng bên trái và trục @3 nằm dọc mặt đất.",
     r"Đặt hệ trục @1 sao cho gốc @2 trùng với chân cổng bên trái, trục @3 nằm dọc mặt đất.",
     r"Xét hệ trục @1 có trục @3 nằm dọc mặt đất, gốc @2 là chân cổng bên trái."],
    [r"Một mảnh vườn hình chữ nhật có chu vi @1 m và diện tích không nhỏ hơn @2 m@3.",
     r"Người ta muốn làm một mảnh vườn hình chữ nhật có chu vi @1 m sao cho diện tích ít nhất là @2 m@3.",
     r"Một mảnh vườn dạng hình chữ nhật có chu vi bằng @1 m, diện tích của nó từ @2 m@3 trở lên."],
    [r"Có đúng @1 giá trị nguyên của @2 thuộc đoạn @3 để phương trình (@4) có nghiệm",
     r"Trên đoạn @3 có đúng @1 số nguyên @2 sao cho phương trình (@4) có nghiệm",
     r"Số giá trị nguyên của @2 thuộc đoạn @3 để phương trình (@4) có nghiệm là @1"],
    [r"Tính số phút gọi trong một tháng để số tiền phải trả theo hai gói bằng nhau.",
     r"Hai gói cước có số tiền phải trả bằng nhau khi số phút gọi trong tháng bằng bao nhiêu?",
     r"Hỏi phải gọi bao nhiêu phút trong một tháng để dùng gói nào cũng trả số tiền như nhau?"],
    [r"Tính chiều cao của cổng tại điểm cách chân cổng bên trái @1 m (đơn vị: mét).",
     r"Tại điểm cách chân cổng bên trái @1 m, cổng cao bao nhiêu mét?",
     r"Hỏi tại vị trí cách chân cổng bên trái @1 m thì chiều cao của cổng là bao nhiêu mét?"],
    [r"Nếu bán mỗi chiếc với giá @1 nghìn đồng thì mỗi ngày tiệm bán được @2 chiếc.",
     r"Với giá bán @1 nghìn đồng một chiếc, mỗi ngày tiệm bán được @2 chiếc.",
     r"Mỗi ngày tiệm bán được @2 chiếc nếu giá bán mỗi chiếc là @1 nghìn đồng."],
    [r"Một cạnh của mảnh vườn là bức tường có sẵn nên chỉ cần rào ba cạnh còn lại.",
     r"Vì có một cạnh là bức tường có sẵn nên bác chỉ phải rào ba cạnh còn lại.",
     r"Bác tận dụng một bức tường có sẵn làm một cạnh và chỉ rào ba cạnh còn lại."],
    [r"Khảo sát cho thấy cứ giảm giá vé @1 nghìn đồng thì có thêm @2 người mua vé.",
     r"Qua khảo sát, mỗi lần giảm giá vé @1 nghìn đồng thì số người mua vé tăng thêm @2 người.",
     r"Theo khảo sát, cứ mỗi @1 nghìn đồng giảm trên giá vé sẽ có thêm @2 người mua vé."],
    [r"Trong tháng, bạn An gọi hết @1 phút. Hỏi An phải trả bao nhiêu tiền cước?",
     r"Tháng vừa rồi, bạn An gọi tổng cộng @1 phút. Số tiền cước An phải trả là bao nhiêu?",
     r"Biết trong tháng bạn An đã gọi @1 phút, tính số tiền cước An phải trả."],
    [r"Tính chiều cao của cổng, tính từ mặt đất đến điểm cao nhất (đơn vị: mét).",
     r"Khoảng cách từ điểm cao nhất của cổng đến mặt đất là bao nhiêu mét?",
     r"Hỏi điểm cao nhất của cổng cách mặt đất bao nhiêu mét?"],
    [r"Một quả bóng được ném thẳng đứng lên cao, độ cao sau @1 giây là @2 (mét).",
     r"Từ mặt đất, bạn Hùng ném một quả bóng thẳng đứng lên cao; sau @1 giây, bóng ở độ cao @2 (mét).",
     r"Độ cao của một quả bóng sau khi được ném thẳng đứng lên @1 giây là @2 (mét)."],
    [r"Lập bảng biến thiên của hàm số @1. Từ đó tìm giá trị nhỏ nhất của hàm số.",
     r"Tìm giá trị nhỏ nhất của hàm số @1 bằng cách lập bảng biến thiên.",
     r"Lập bảng biến thiên rồi suy ra giá trị nhỏ nhất của hàm số @1."],
    [r"Lập bảng biến thiên của hàm số @1. Từ đó tìm giá trị lớn nhất của hàm số.",
     r"Tìm giá trị lớn nhất của hàm số @1 bằng cách lập bảng biến thiên.",
     r"Lập bảng biến thiên rồi suy ra giá trị lớn nhất của hàm số @1."],
    [r"Tìm kích thước của mảnh vườn để diện tích lớn nhất và tính diện tích đó.",
     r"Mảnh vườn có kích thước như thế nào thì diện tích lớn nhất? Tính diện tích lớn nhất đó.",
     r"Tính diện tích lớn nhất của mảnh vườn và cho biết khi đó mảnh vườn có kích thước bao nhiêu."],
    [r"Cho tam thức bậc hai @1, với @2 là tham số. @3 với mọi @4 khi và chỉ khi",
     r"Cho tam thức bậc hai @1 (@2 là tham số). Điều kiện để @3 với mọi @4 là",
     r"Tìm tất cả các giá trị của tham số @2 để tam thức bậc hai @1 thoả mãn @3 với mọi @4."],
    [r"Viết công thức tính lợi nhuận @1 (nghìn đồng) mỗi ngày của tiệm theo @2.",
     r"Lập công thức biểu thị lợi nhuận mỗi ngày @1 (nghìn đồng) của tiệm theo @2.",
     r"Hãy biểu diễn lợi nhuận @1 (nghìn đồng) mà tiệm thu được mỗi ngày theo @2."],
    [r"Phương trình (@1) là trường hợp riêng của phương trình (@2) ứng với @3",
     r"Khi @3, phương trình (@2) trở thành phương trình (@1)",
     r"Thay @3 vào phương trình (@2) ta được phương trình (@1)"],
    [r"Tính giá vé để doanh thu mỗi buổi diễn lớn nhất (đơn vị: nghìn đồng).",
     r"Doanh thu mỗi buổi diễn lớn nhất khi giá vé bằng bao nhiêu nghìn đồng?",
     r"Hỏi phải bán vé với giá bao nhiêu nghìn đồng để doanh thu mỗi buổi diễn lớn nhất?"],
    [r"Xét tính đúng, sai của các khẳng định sau về tập xác định của hàm số.",
     r"Mỗi khẳng định sau về tập xác định của hàm số đúng hay sai?",
     r"Cho các khẳng định sau về tập xác định của hàm số. Xác định khẳng định nào đúng, khẳng định nào sai.",
     r"Các khẳng định sau nói về tập xác định của hàm số. Khẳng định nào đúng, khẳng định nào sai?",
     r"Hãy cho biết mỗi khẳng định sau về tập xác định của hàm số là đúng hay sai.",
     r"Dưới đây là một số khẳng định về tập xác định của hàm số. Xét tính đúng, sai của từng khẳng định.",
     r"Bạn hãy kiểm tra các khẳng định sau về tập xác định của hàm số rồi cho biết khẳng định nào đúng, khẳng định nào sai."],
    [r"Trong các tình huống sau, tình huống nào cho ta một \textbf{hàm số}?",
     r"Tình huống nào dưới đây xác định một \textbf{hàm số}?",
     r"Hãy chọn tình huống cho ta một \textbf{hàm số}.",
     r"Có một \textbf{hàm số} trong tình huống nào sau đây?"],
    [r"Một chiếc xe tải cao @1 m có thể đi qua cổng được không? Giải thích.",
     r"Hỏi một xe tải có chiều cao @1 m có đi qua được cổng không? Vì sao?",
     r"Một xe tải cao @1 m muốn đi qua cổng. Xe có đi qua được không? Giải thích."],
    [r"Trong các biểu thức sau, biểu thức nào là \textbf{tam thức bậc hai}?",
     r"Biểu thức nào dưới đây là \textbf{tam thức bậc hai}?",
     r"Hãy chọn biểu thức là \textbf{tam thức bậc hai}.",
     r"Biểu thức nào sau đây là một \textbf{tam thức bậc hai}?"],
    [r"Một chiếc cổng dạng parabol có chân cổng rộng @1 m và đỉnh cao @2 m.",
     r"Cổng vào một công viên có dạng parabol với bề rộng chân cổng là @1 m; điểm cao nhất của cổng cách mặt đất @2 m.",
     r"Người ta xây một cổng chào hình parabol. Hai chân cổng cách nhau @1 m, đỉnh cổng cách mặt đất @2 m."],
    [r"Tập xác định của hàm số có bao nhiêu phần tử là \textbf{số nguyên}?",
     r"Có bao nhiêu \textbf{số nguyên} thuộc tập xác định của hàm số?",
     r"Trong tập xác định của hàm số có tất cả bao nhiêu \textbf{số nguyên}?",
     r"Đếm số các \textbf{số nguyên} thuộc tập xác định của hàm số đó."],
    [r"Tam thức bậc hai @1 nhận giá trị dương khi và chỉ khi @2. Tính @3.",
     r"Biết tam thức bậc hai @1 dương khi và chỉ khi @2. Giá trị của @3 bằng bao nhiêu?",
     r"Cho tam thức bậc hai @1. Biết tam thức mang dấu dương khi và chỉ khi @2, tính @3."],
    [r"Hình nào sau đây \textbf{không} phải là đồ thị của một hàm số @1?",
     r"Đường cong trong hình nào dưới đây \textbf{không} là đồ thị của một hàm số @1?",
     r"Hãy chọn hình \textbf{không} biểu diễn đồ thị của một hàm số dạng @1.",
     r"Trong các hình sau, hình nào \textbf{không} phải là đồ thị của hàm số @1?"],
    [r"Biết @1 là khoảng lớn nhất mà trên đó hàm số nghịch biến. Tìm @2.",
     r"Gọi @1 là khoảng nghịch biến lớn nhất của hàm số. Tính @2.",
     r"Khoảng nghịch biến lớn nhất của hàm số là @1. Số @2 bằng bao nhiêu?"],
    [r"Công thức nào sau đây \textbf{không} cho ta @1 là hàm số của @2?",
     r"Với công thức nào dưới đây thì @1 \textbf{không} phải là hàm số của @2?",
     r"Đại lượng @1 \textbf{không} phải là hàm số của @2 khi hai đại lượng liên hệ với nhau bởi công thức nào sau đây?",
     r"Hãy chọn công thức \textbf{không} xác định @1 là một hàm số của biến số @2."],
    [r"Trên đoạn đó, hàm số đạt giá trị lớn nhất tại @1 bằng bao nhiêu?",
     r"Tìm giá trị của @1 mà tại đó hàm số đạt giá trị lớn nhất trên đoạn đã cho.",
     r"Hàm số đạt giá trị lớn nhất trên đoạn đó khi @1 bằng bao nhiêu?"],
    [r"Trên đoạn đó, hàm số đạt giá trị nhỏ nhất tại @1 bằng bao nhiêu?",
     r"Tìm giá trị của @1 mà tại đó hàm số đạt giá trị nhỏ nhất trên đoạn đã cho.",
     r"Hàm số đạt giá trị nhỏ nhất trên đoạn đó khi @1 bằng bao nhiêu?"],
    [r"Tam thức bậc hai nào sau đây luôn nhận giá trị dương với mọi @1?",
     r"Trong các tam thức bậc hai dưới đây, tam thức nào luôn dương với mọi @1?",
     r"Với mọi @1, tam thức bậc hai nào sau đây chỉ nhận giá trị dương?",
     r"Hãy chọn tam thức bậc hai luôn mang dấu dương với mọi @1."],
    [r"Biết @1 là khoảng lớn nhất mà trên đó hàm số đồng biến. Tìm @2.",
     r"Gọi @1 là khoảng đồng biến lớn nhất của hàm số. Tính @2.",
     r"Khoảng đồng biến lớn nhất của hàm số là @1. Số @2 bằng bao nhiêu?"],
    [r"Bảng xét dấu trong hình vẽ là của tam thức bậc hai nào sau đây?",
     r"Tam thức bậc hai nào dưới đây có bảng xét dấu như hình vẽ?",
     r"Hình vẽ bên là bảng xét dấu của tam thức bậc hai nào sau đây?",
     r"Trong các tam thức bậc hai sau, tam thức nào có bảng xét dấu cho trong hình vẽ?"],
    [r"Tam thức bậc hai @1 nhận giá trị âm khi và chỉ khi @2. Tính @3.",
     r"Biết tam thức bậc hai @1 âm khi và chỉ khi @2. Giá trị của @3 bằng bao nhiêu?",
     r"Cho tam thức bậc hai @1. Biết tam thức mang dấu âm khi và chỉ khi @2, tính @3."],
    [r"Có đúng @1 giá trị nguyên của @2 thuộc đoạn @3 để @4 với mọi @5",
     r"Trên đoạn @3 có đúng @1 số nguyên @2 sao cho @4 với mọi @5",
     r"Số giá trị nguyên của @2 thuộc đoạn @3 để @4 với mọi @5 là @1"],
    [r"Tháng đó bạn An trả @1 đồng tiền cước. Tính số phút An đã gọi.",
     r"Tiền cước tháng đó của bạn An là @1 đồng. Hỏi An đã gọi bao nhiêu phút?",
     r"Bạn An đã gọi bao nhiêu phút nếu tiền cước tháng đó là @1 đồng?"],
    [r"Trong các phát biểu sau, có bao nhiêu phát biểu \textbf{đúng}?",
     r"Có bao nhiêu phát biểu \textbf{đúng} trong các phát biểu dưới đây?",
     r"Đếm số phát biểu \textbf{đúng} trong các phát biểu sau."],
    [r"Tính chiều cao của cổng tại điểm cách chân cổng bên trái @1 m.",
     r"Tại điểm cách chân cổng bên trái @1 m, cổng cao bao nhiêu mét?",
     r"Hỏi tại vị trí cách chân cổng bên trái @1 m thì chiều cao của cổng là bao nhiêu mét?"],
    [r"Hỏi bóng ở độ cao lớn hơn @1 m trong khoảng thời gian bao lâu?",
     r"Trong bao lâu thì bóng ở cao hơn @1 m?",
     r"Khoảng thời gian bóng ở độ cao trên @1 m kéo dài bao lâu?"],
    [r"Đồ thị hàm số cắt trục hoành tại hai điểm có hoành độ @1 và @2",
     r"Hai giao điểm của đồ thị hàm số với trục hoành có hoành độ là @1 và @2",
     r"Trục hoành cắt đồ thị hàm số tại hai điểm có hoành độ lần lượt là @1 và @2"],
    [r"Đường thẳng @1 cắt @2 tại hai điểm phân biệt khi và chỉ khi @3",
     r"Điều kiện cần và đủ để đường thẳng @1 cắt @2 tại hai điểm phân biệt là @3",
     r"Đường thẳng @1 và @2 có hai điểm chung phân biệt khi và chỉ khi @3"],
    [r"Cho hàm số @1 xác định trên đoạn @2 và có đồ thị như hình vẽ.",
     r"Hình vẽ bên là đồ thị của hàm số @1 xác định trên đoạn @2.",
     r"Hàm số @1 có tập xác định là @2 và có đồ thị cho trong hình vẽ.",
     r"Quan sát đồ thị của hàm số @1 trên đoạn @2 trong hình vẽ."],
    [r"Khoảng dài nhất mà trên đó hàm số nghịch biến là @1. Tính @2.",
     r"Gọi @1 là khoảng nghịch biến có độ dài lớn nhất của hàm số. Tính @2.",
     r"Trong các khoảng nghịch biến của hàm số, khoảng dài nhất là @1. Giá trị của @2 bằng bao nhiêu?"],
    [r"Cho hàm số @1. Toạ độ đỉnh @2 và trục đối xứng của parabol là",
     r"Parabol @1 có toạ độ đỉnh @2 và trục đối xứng là",
     r"Đồ thị của hàm số @1 là một parabol. Toạ độ đỉnh @2 và trục đối xứng của parabol đó là",
     r"Tìm toạ độ đỉnh @2 và trục đối xứng của parabol @1."],
    [r"Tam thức bậc hai nào sau đây luôn nhận giá trị âm với mọi @1?",
     r"Trong các tam thức bậc hai dưới đây, tam thức nào luôn âm với mọi @1?",
     r"Với mọi @1, tam thức bậc hai nào sau đây chỉ nhận giá trị âm?",
     r"Hãy chọn tam thức bậc hai luôn mang dấu âm với mọi @1."],
    [r"Tổng các hoành độ giao điểm của đồ thị với trục hoành bằng @1",
     r"Các giao điểm của đồ thị với trục hoành có tổng các hoành độ bằng @1",
     r"Cộng các hoành độ giao điểm của đồ thị với trục hoành ta được @1"],
    [r"Cho hàm số @1. Tìm giá trị lớn nhất của hàm số trên đoạn @2.",
     r"Trên đoạn @2, hàm số @1 có giá trị lớn nhất bằng bao nhiêu?",
     r"Giá trị lớn nhất của hàm số @1 trên đoạn @2 bằng bao nhiêu?",
     r"Khi $x$ thay đổi trên đoạn @2, giá trị lớn nhất của hàm số @1 bằng bao nhiêu?"],
    [r"Parabol @1 cắt trục tung tại điểm có tung độ bằng bao nhiêu?",
     r"Tính tung độ giao điểm của parabol @1 với trục tung.",
     r"Đồ thị của hàm số @1 cắt trục $Oy$ tại điểm có tung độ bằng bao nhiêu?",
     r"Giao điểm của trục tung và đồ thị hàm số @1 có tung độ bằng bao nhiêu?"],
    [r"Một chiếc cổng dạng parabol có hai chân cổng cách nhau @1 m.",
     r"Cổng của một khu du lịch có dạng parabol, khoảng cách giữa hai chân cổng là @1 m.",
     r"Người ta dựng một cổng chào hình parabol, hai chân cổng cách nhau @1 m."],
    [r"Gọi @1, @2 là hai giao điểm của đồ thị với trục hoành thì @3",
     r"Đồ thị cắt trục hoành tại hai điểm @1, @2 thoả mãn @3",
     r"Biết đồ thị cắt trục hoành tại @1 và @2, khi đó @3"],
    [r"Khoảng dài nhất mà trên đó hàm số đồng biến là @1. Tính @2.",
     r"Gọi @1 là khoảng đồng biến có độ dài lớn nhất của hàm số. Tính @2.",
     r"Trong các khoảng đồng biến của hàm số, khoảng dài nhất là @1. Giá trị của @2 bằng bao nhiêu?"],
    [r"Tính tổng độ dài các khoảng mà trên đó hàm số nghịch biến.",
     r"Tổng độ dài tất cả các khoảng nghịch biến của hàm số bằng bao nhiêu?",
     r"Hãy tính tổng độ dài các khoảng nghịch biến của hàm số."],
    [r"Bác Nam dùng @1 m lưới để rào một mảnh vườn hình chữ nhật.",
     r"Bác Nam có @1 m lưới và dùng hết số lưới đó để rào một mảnh vườn hình chữ nhật.",
     r"Để rào một mảnh vườn hình chữ nhật, bác Nam dùng hết @1 m lưới."],
    [r"Tính diện tích lớn nhất của mảnh vườn (đơn vị: mét vuông).",
     r"Mảnh vườn có diện tích lớn nhất bằng bao nhiêu mét vuông?",
     r"Hỏi có thể rào được mảnh vườn có diện tích lớn nhất là bao nhiêu mét vuông?"],
    [r"Cho các phương trình @1 (@2) và @3 (@4) với @5 là tham số.",
     r"Xét hai phương trình: @1 (@2) và @3 (@4), trong đó @5 là tham số.",
     r"Với @5 là tham số, cho hai phương trình @1 (@2) và @3 (@4).",
     r"Cho hai phương trình @1 (@2) và @3 (@4), ở đó @5 là tham số thực.",
     r"Ta xét hai phương trình sau, với @5 là tham số: @1 (@2) và @3 (@4).",
     r"Có hai phương trình chứa căn thức: @1 (@2) và @3 (@4), trong đó @5 là tham số.",
     r"Hai phương trình được cho như sau: @1 (@2) và @3 (@4), với @5 là tham số thực."],
    [r"Bình phương hai vế của (@1) ta được phương trình hệ quả @2",
     r"Phương trình hệ quả thu được khi bình phương hai vế của (@1) là @2",
     r"Từ (@1), bình phương hai vế và rút gọn ta được phương trình @2"],
    [r"Cho hàm số @1. Bảng giá trị nào sau đây là \textbf{đúng}?",
     r"Bảng nào dưới đây là bảng giá trị \textbf{đúng} của hàm số @1?",
     r"Khi lập bảng giá trị của hàm số @1, ta được bảng nào sau đây là \textbf{đúng}?",
     r"Hãy chọn bảng giá trị \textbf{đúng} của hàm số @1."],
    [r"Chiều cao của cổng (tính từ mặt đất đến điểm cao nhất) là",
     r"Khoảng cách từ điểm cao nhất của cổng đến mặt đất là",
     r"Hỏi điểm cao nhất của cổng cách mặt đất bao nhiêu mét?"],
    [r"Tính tổng độ dài các khoảng mà trên đó hàm số đồng biến.",
     r"Tổng độ dài tất cả các khoảng đồng biến của hàm số bằng bao nhiêu?",
     r"Hãy tính tổng độ dài các khoảng đồng biến của hàm số."],
    [r"Giá trị nhỏ nhất của hàm số trên đoạn đó bằng bao nhiêu?",
     r"Trên đoạn đó, hàm số có giá trị nhỏ nhất bằng bao nhiêu?",
     r"Tìm giá trị nhỏ nhất của hàm số trên đoạn đã cho.",
     r"Dựa vào đồ thị, hãy tìm giá trị nhỏ nhất của hàm số trên đoạn đó."],
    [r"Giá trị lớn nhất của hàm số trên đoạn đó bằng bao nhiêu?",
     r"Trên đoạn đó, hàm số có giá trị lớn nhất bằng bao nhiêu?",
     r"Tìm giá trị lớn nhất của hàm số trên đoạn đã cho.",
     r"Dựa vào đồ thị, hãy tìm giá trị lớn nhất của hàm số trên đoạn đó."],
    [r"Nếu tháng đó phải trả @1 đồng thì đã gọi bao nhiêu phút?",
     r"Biết tiền cước tháng đó là @1 đồng, tính số phút đã gọi.",
     r"Tháng đó đã gọi bao nhiêu phút nếu số tiền phải trả là @1 đồng?"],
    [r"Bảng biến thiên trong hình vẽ là của hàm số nào sau đây?",
     r"Hàm số nào dưới đây có bảng biến thiên như hình vẽ?",
     r"Hình vẽ bên là bảng biến thiên của hàm số nào sau đây?",
     r"Trong các hàm số sau, hàm số nào có bảng biến thiên cho trong hình vẽ?"],
    [r"Parabol trong hình bên là đồ thị của hàm số nào sau đây?",
     r"Hàm số nào dưới đây có đồ thị là parabol ở hình bên?",
     r"Đường cong ở hình bên là đồ thị của hàm số nào sau đây?",
     r"Trong các hàm số sau, hàm số nào có đồ thị như hình bên?"],
    [r"Bất phương trình @1 có bao nhiêu nghiệm \textbf{nguyên}?",
     r"Có bao nhiêu số \textbf{nguyên} là nghiệm của bất phương trình @1?",
     r"Đếm số nghiệm \textbf{nguyên} của bất phương trình @1.",
     r"Số nghiệm \textbf{nguyên} của bất phương trình @1 bằng bao nhiêu?"],
    [r"Bất phương trình @1 có tập nghiệm khác tập nghiệm của @2",
     r"Hai bất phương trình @1 và @2 có tập nghiệm khác nhau",
     r"Tập nghiệm của @1 không trùng với tập nghiệm của @2"],
    [r"Tập xác định của hàm số @1 là nửa khoảng @2. Tìm số @3.",
     r"Biết hàm số @1 có tập xác định là nửa khoảng @2. Số @3 bằng bao nhiêu?",
     r"Hàm số @1 xác định khi và chỉ khi $x$ thuộc nửa khoảng @2. Tính @3.",
     r"Cho hàm số @1 có tập xác định là @2. Tính giá trị của @3."],
    [r"Cho đồ thị hàm số @1 xác định trên đoạn @2 như hình vẽ.",
     r"Hình vẽ bên là đồ thị của hàm số @1 xác định trên đoạn @2.",
     r"Hàm số @1 xác định trên đoạn @2 có đồ thị cho trong hình vẽ.",
     r"Quan sát đồ thị của hàm số @1 trên đoạn @2 trong hình vẽ."],
    [r"Parabol nào sau đây có trục đối xứng là đường thẳng @1?",
     r"Đường thẳng @1 là trục đối xứng của parabol nào sau đây?",
     r"Trong các parabol dưới đây, parabol nào nhận đường thẳng @1 làm trục đối xứng?",
     r"Hàm số nào sau đây có đồ thị nhận đường thẳng @1 làm trục đối xứng?"],
    [r"Hàm số @1 có bảng biến thiên như hình vẽ. Tìm hệ số @2.",
     r"Hình vẽ bên là bảng biến thiên của hàm số @1. Hệ số @2 bằng bao nhiêu?",
     r"Biết hàm số @1 có bảng biến thiên cho trong hình vẽ. Tính hệ số @2."],
    [r"Biểu thức @1 là tam thức bậc hai (ẩn @2) khi và chỉ khi",
     r"Điều kiện để biểu thức @1 là tam thức bậc hai (ẩn @2) là",
     r"Với điều kiện nào thì biểu thức @1 là một tam thức bậc hai theo ẩn @2?",
     r"Cho biểu thức @1. Biểu thức đó là tam thức bậc hai (ẩn @2) khi và chỉ khi"],
    [r"Tam thức bậc hai @1 có các hệ số @2, @3, @4 lần lượt là",
     r"Cho tam thức bậc hai @1. Các hệ số @2, @3, @4 của tam thức lần lượt bằng",
     r"Viết tam thức bậc hai @1 dưới dạng $ax^2 + bx + c$ thì @2, @3, @4 lần lượt là",
     r"Tìm các hệ số @2, @3, @4 (theo thứ tự đó) của tam thức bậc hai @1."],
    [r"Để doanh thu mỗi buổi diễn lớn nhất, giá vé cần đặt là",
     r"Doanh thu mỗi buổi diễn lớn nhất khi giá vé bằng",
     r"Hỏi phải bán vé với giá bao nhiêu để doanh thu mỗi buổi diễn lớn nhất?"],
    [r"Tổng các nghiệm nguyên của bất phương trình @1 bằng @2",
     r"Bất phương trình @1 có tổng các nghiệm nguyên bằng @2",
     r"Cộng tất cả các nghiệm nguyên của bất phương trình @1 ta được @2"],
    [r"Viết công thức hàm số biểu diễn hình dạng chiếc cổng.",
     r"Tìm hàm số bậc hai có đồ thị là hình dạng của chiếc cổng.",
     r"Lập công thức của hàm số bậc hai mô tả hình dạng chiếc cổng."],
    [r"Cho tam thức bậc hai @1 có bảng xét dấu như hình bên.",
     r"Hình bên là bảng xét dấu của tam thức bậc hai @1.",
     r"Tam thức bậc hai @1 có bảng xét dấu cho trong hình bên.",
     r"Quan sát bảng xét dấu của tam thức bậc hai @1 ở hình bên."],
    [r"Hỏi mỗi cạnh của mảnh vườn dài ít nhất bao nhiêu mét?",
     r"Độ dài mỗi cạnh của mảnh vườn nhỏ nhất có thể là bao nhiêu mét?",
     r"Tính độ dài nhỏ nhất có thể của một cạnh mảnh vườn (đơn vị: mét)."],
    [r"@1 trái dấu với @2 khi @3 nằm trong khoảng hai nghiệm",
     r"Khi @3 nằm trong khoảng hai nghiệm, @1 và @2 trái dấu",
     r"Với @3 ở trong khoảng hai nghiệm thì @1 trái dấu với @2"],
    [r"@1 cùng dấu với @2 khi @3 nằm trong khoảng hai nghiệm",
     r"Khi @3 nằm trong khoảng hai nghiệm, @1 và @2 cùng dấu",
     r"Với @3 ở trong khoảng hai nghiệm thì @1 cùng dấu với @2"],
    [r"Biệt thức @1 của tam thức bậc hai @2 bằng bao nhiêu?",
     r"Tính biệt thức @1 của tam thức bậc hai @2.",
     r"Tam thức bậc hai @2 có biệt thức @1 bằng bao nhiêu?",
     r"Cho tam thức bậc hai @2. Tính giá trị của biệt thức @1."],
    [r"Hỏi bóng ở độ cao lớn hơn @1 m trong bao nhiêu giây?",
     r"Trong bao nhiêu giây thì bóng ở cao hơn @1 m?",
     r"Khoảng thời gian bóng ở độ cao trên @1 m kéo dài bao nhiêu giây?"],
    [r"Tính số tiền cước An phải trả (đơn vị: nghìn đồng).",
     r"Hỏi An phải trả bao nhiêu nghìn đồng tiền cước?",
     r"Số tiền cước An phải trả là bao nhiêu nghìn đồng?"],
    [r"Tìm nghiệm nguyên nhỏ nhất của bất phương trình @1.",
     r"Số nguyên nhỏ nhất thoả mãn bất phương trình @1 là số nào?",
     r"Nghiệm nguyên nhỏ nhất của bất phương trình @1 bằng bao nhiêu?",
     r"Trong các số nguyên thoả mãn bất phương trình @1, tìm số nhỏ nhất."],
    [r"Tìm nghiệm nguyên lớn nhất của bất phương trình @1.",
     r"Số nguyên lớn nhất thoả mãn bất phương trình @1 là số nào?",
     r"Nghiệm nguyên lớn nhất của bất phương trình @1 bằng bao nhiêu?",
     r"Trong các số nguyên thoả mãn bất phương trình @1, tìm số lớn nhất."],
    [r"Một tiệm bánh làm mỗi chiếc bánh hết @1 nghìn đồng.",
     r"Chi phí để một tiệm bánh làm ra mỗi chiếc bánh là @1 nghìn đồng.",
     r"Một tiệm bánh tốn @1 nghìn đồng để làm ra một chiếc bánh."],
    [r"Hàm số đạt giá trị lớn nhất tại @1 bằng bao nhiêu?",
     r"Tìm giá trị của @1 mà tại đó hàm số đạt giá trị lớn nhất.",
     r"Với @1 bằng bao nhiêu thì hàm số đạt giá trị lớn nhất?"],
    [r"Hàm số đạt giá trị nhỏ nhất tại @1 bằng bao nhiêu?",
     r"Tìm giá trị của @1 mà tại đó hàm số đạt giá trị nhỏ nhất.",
     r"Với @1 bằng bao nhiêu thì hàm số đạt giá trị nhỏ nhất?"],
    [r"Phương trình (@1) có nghiệm với mọi giá trị của @2",
     r"Với mọi giá trị của @2, phương trình (@1) đều có nghiệm",
     r"Phương trình (@1) luôn có nghiệm, không phụ thuộc giá trị của @2"],
    [r"Công thức nào sau đây cho ta @1 là hàm số của @2?",
     r"Với công thức nào dưới đây thì @1 là hàm số của @2?",
     r"Đại lượng @1 là hàm số của @2 khi hai đại lượng liên hệ với nhau bởi công thức nào sau đây?",
     r"Hãy chọn công thức xác định @1 là một hàm số của biến số @2."],
    [r"Bất phương trình nào sau đây có tập nghiệm là @1?",
     r"Tập @1 là tập nghiệm của bất phương trình nào sau đây?",
     r"Trong các bất phương trình dưới đây, bất phương trình nào có tập nghiệm bằng @1?",
     r"Hãy chọn bất phương trình có tập nghiệm là @1."],
    [r"Hàm số @1 có tập xác định là @2 khi và chỉ khi @3",
     r"Tập xác định của hàm số @1 là @2 khi và chỉ khi @3",
     r"Điều kiện cần và đủ để hàm số @1 có tập xác định @2 là @3"],
    [r"Biết điểm @1 thuộc đồ thị của hàm số @2. Tìm @3.",
     r"Đồ thị của hàm số @2 đi qua điểm @1. Tính @3.",
     r"Cho hàm số @2. Tìm @3 để điểm @1 nằm trên đồ thị của hàm số.",
     r"Điểm @1 nằm trên đồ thị của hàm số @2. Giá trị của @3 bằng bao nhiêu?"],
    [r"Tính độ cao lớn nhất của quả bóng (đơn vị: mét).",
     r"Quả bóng đạt độ cao lớn nhất bằng bao nhiêu mét?",
     r"Hỏi quả bóng lên đến độ cao lớn nhất là bao nhiêu mét?"],
    [r"Tìm khoảng thời gian bóng ở độ cao lớn hơn @1 m.",
     r"Trong khoảng thời gian nào thì bóng ở cao hơn @1 m?",
     r"Xác định khoảng thời gian mà độ cao của bóng vượt quá @1 m."],
    [r"Tính tổng tất cả các nghiệm của phương trình @1.",
     r"Tổng các nghiệm của phương trình @1 bằng bao nhiêu?",
     r"Giải phương trình @1 rồi tính tổng các nghiệm tìm được.",
     r"Cho phương trình @1. Tính tổng các nghiệm của phương trình đó."],
    [r"Bất phương trình @1 không nghiệm đúng với mọi @2",
     r"Không phải mọi @2 đều thoả mãn bất phương trình @1",
     r"Có giá trị @2 không thoả mãn bất phương trình @1"],
    [r"Giá trị lớn nhất của hàm số trên đoạn @1 bằng @2",
     r"Trên đoạn @1, hàm số có giá trị lớn nhất bằng @2",
     r"Hàm số đạt giá trị lớn nhất trên đoạn @1 bằng @2"],
    [r"Giá trị nhỏ nhất của hàm số trên đoạn @1 bằng @2",
     r"Trên đoạn @1, hàm số có giá trị nhỏ nhất bằng @2",
     r"Hàm số đạt giá trị nhỏ nhất trên đoạn @1 bằng @2"],
    [r"Cho hàm số được cho bằng công thức @1. Tính @2.",
     r"Hàm số @1 nhận giá trị @2 bằng bao nhiêu?",
     r"Xét hàm số @1. Giá trị @2 bằng bao nhiêu?",
     r"Cho hàm số @1. Hãy tính giá trị @2."],
    [r"Tính số tiền phải trả nếu tháng đó gọi @1 phút.",
     r"Tháng đó gọi @1 phút thì phải trả bao nhiêu tiền?",
     r"Nếu gọi @1 phút trong tháng thì số tiền phải trả là bao nhiêu?"],
    [r"Parabol @1 có đỉnh @2. Tìm tung độ của điểm @3.",
     r"Gọi @2 là đỉnh của parabol @1. Tung độ của điểm @3 bằng bao nhiêu?",
     r"Đồ thị của hàm số @1 là một parabol có đỉnh @2. Tính tung độ của @3.",
     r"Cho parabol @1 với đỉnh @2. Điểm @3 có tung độ bằng bao nhiêu?"],
    [r"bất phương trình @1 có bao nhiêu nghiệm nguyên?",
     r"có bao nhiêu số nguyên là nghiệm của bất phương trình @1?",
     r"số nghiệm nguyên của bất phương trình @1 bằng bao nhiêu?"],
    [r"Bất phương trình @1 có bao nhiêu nghiệm nguyên?",
     r"Có bao nhiêu số nguyên là nghiệm của bất phương trình @1?",
     r"Đếm số nghiệm nguyên của bất phương trình @1.",
     r"Số nghiệm nguyên của bất phương trình @1 bằng bao nhiêu?"],
    [r"Phương trình @1 tương đương với hệ nào sau đây?",
     r"Hệ nào dưới đây tương đương với phương trình @1?",
     r"Để giải phương trình @1, ta đưa về hệ tương đương nào sau đây?",
     r"Hãy chọn hệ tương đương với phương trình @1."],
    [r"Tập giá trị của hàm số có bao nhiêu số nguyên?",
     r"Có bao nhiêu số nguyên thuộc tập giá trị của hàm số?",
     r"Trong tập giá trị của hàm số có tất cả bao nhiêu số nguyên?",
     r"Đếm số các số nguyên thuộc tập giá trị của hàm số đó."],
    [r"Bạn An đã trả @1 nghìn đồng cho một chuyến đi.",
     r"Một chuyến đi của bạn An hết @1 nghìn đồng.",
     r"Sau một chuyến đi, bạn An phải trả @1 nghìn đồng."],
    [r"Tính số tiền An phải trả (đơn vị: nghìn đồng).",
     r"Hỏi An phải trả bao nhiêu nghìn đồng?",
     r"Số tiền An phải trả là bao nhiêu nghìn đồng?"],
    [r"Parabol @1 cắt trục tung tại điểm có toạ độ là",
     r"Toạ độ giao điểm của parabol @1 với trục tung là",
     r"Đồ thị của hàm số @1 cắt trục $Oy$ tại điểm nào sau đây?",
     r"Giao điểm của trục tung và đồ thị hàm số @1 có toạ độ là"],
    [r"Cho hàm số @1 có bảng biến thiên như hình bên.",
     r"Hàm số @1 có bảng biến thiên cho trong hình bên.",
     r"Hình bên là bảng biến thiên của hàm số @1.",
     r"Quan sát bảng biến thiên của hàm số @1 ở hình bên."],
    [r"Cho tam thức bậc hai @1 và @2 (@3 là tham số).",
     r"Xét hai tam thức bậc hai @1 và @2, trong đó @3 là tham số.",
     r"Với @3 là tham số, cho hai tam thức bậc hai @1 và @2.",
     r"Cho @1 và @2 là hai tam thức bậc hai, @3 là tham số.",
     r"Có hai tam thức bậc hai @1 và @2, với @3 là tham số thực.",
     r"Hai tam thức bậc hai được cho bởi @1 và @2 (@3 là tham số thực).",
     r"Ta xét hai tam thức bậc hai @1 và @2, ở đó @3 là tham số."],
    [r"Đồ thị @1 có đúng @2 điểm chung với trục hoành",
     r"Số điểm chung của @1 và trục hoành bằng @2",
     r"Trục hoành và đồ thị @1 có đúng @2 điểm chung"],
    [r"Hình nào sau đây là đồ thị của một hàm số @1?",
     r"Đường cong trong hình nào dưới đây là đồ thị của một hàm số @1?",
     r"Hãy chọn hình biểu diễn đồ thị của một hàm số dạng @1.",
     r"Trong các hình sau, hình nào là đồ thị của hàm số @1?"],
    [r"Tháng đó bạn An trả tất cả @1 đồng tiền cước.",
     r"Tiền cước tháng đó của bạn An là @1 đồng.",
     r"Cuối tháng, bạn An phải trả tổng cộng @1 đồng tiền cước."],
    [r"Cho hàm số @1. Tìm hoành độ đỉnh của parabol.",
     r"Parabol @1 có đỉnh với hoành độ bằng bao nhiêu?",
     r"Đồ thị của hàm số @1 là một parabol. Hoành độ đỉnh của parabol đó bằng bao nhiêu?",
     r"Tính hoành độ đỉnh của parabol @1."],
    [r"Số nghiệm của phương trình @1 bằng bao nhiêu?",
     r"Phương trình @1 có tất cả bao nhiêu nghiệm?",
     r"Tìm số nghiệm của phương trình @1.",
     r"Đếm số nghiệm của phương trình @1."],
    [r"Phương trình hệ quả @1 có hai nghiệm @2 và @3",
     r"Hai nghiệm của phương trình hệ quả @1 là @2 và @3",
     r"Giải phương trình hệ quả @1 ta được hai nghiệm @2 và @3"],
    [r"Tổng các nghiệm của phương trình (@1) bằng @2",
     r"Phương trình (@1) có tổng các nghiệm bằng @2",
     r"Cộng các nghiệm của phương trình (@1) ta được @2"],
    [r"Phương trình (@1) có nghiệm khi và chỉ khi @2",
     r"Điều kiện cần và đủ để phương trình (@1) có nghiệm là @2",
     r"Phương trình (@1) có ít nhất một nghiệm khi và chỉ khi @2"],
    [r"Điểm nào sau đây thuộc đồ thị của hàm số @1?",
     r"Đồ thị của hàm số @1 đi qua điểm nào sau đây?",
     r"Trong các điểm dưới đây, điểm nào nằm trên đồ thị của hàm số @1?",
     r"Cho hàm số @1. Đồ thị của hàm số đó đi qua điểm nào sau đây?"],
    [r"Bất phương trình @1 và @2 có cùng tập nghiệm",
     r"Hai bất phương trình @1 và @2 tương đương với nhau",
     r"Tập nghiệm của @1 trùng với tập nghiệm của @2"],
    [r"Bất phương trình @1 có đúng @2 nghiệm nguyên",
     r"Có đúng @2 số nguyên thoả mãn bất phương trình @1",
     r"Số nghiệm nguyên của bất phương trình @1 bằng @2"],
    [r"Đường thẳng @1 có đúng một điểm chung với @2",
     r"Đường thẳng @1 và @2 có một điểm chung duy nhất",
     r"Số điểm chung của đường thẳng @1 với @2 bằng một"],
    [r"Hàm số nghịch biến trên khoảng nào sau đây?",
     r"Khoảng nào dưới đây là khoảng nghịch biến của hàm số?",
     r"Trên khoảng nào sau đây thì hàm số nghịch biến?",
     r"Hàm số đã cho nghịch biến trên khoảng"],
    [r"Hàm số đạt giá trị nhỏ nhất bằng bao nhiêu?",
     r"Giá trị nhỏ nhất của hàm số bằng bao nhiêu?",
     r"Tìm giá trị nhỏ nhất của hàm số."],
    [r"Hàm số đạt giá trị lớn nhất bằng bao nhiêu?",
     r"Giá trị lớn nhất của hàm số bằng bao nhiêu?",
     r"Tìm giá trị lớn nhất của hàm số."],
    [r"Tìm tập nghiệm @1 của bất phương trình @2.",
     r"Tập nghiệm @1 của bất phương trình @2 là",
     r"Giải bất phương trình @2, ta được tập nghiệm @1 là",
     r"Bất phương trình @2 có tập nghiệm @1 bằng"],
    [r"Trục đối xứng của đồ thị là đường thẳng @1",
     r"Đường thẳng @1 là trục đối xứng của đồ thị hàm số",
     r"Đồ thị hàm số nhận đường thẳng @1 làm trục đối xứng"],
    [r"Hàm số đạt giá trị lớn nhất bằng @1 tại @2",
     r"Khi @2, hàm số đạt giá trị lớn nhất và giá trị đó bằng @1",
     r"Giá trị lớn nhất của hàm số là @1, đạt được khi @2"],
    [r"Hàm số đạt giá trị nhỏ nhất bằng @1 tại @2",
     r"Khi @2, hàm số đạt giá trị nhỏ nhất và giá trị đó bằng @1",
     r"Giá trị nhỏ nhất của hàm số là @1, đạt được khi @2"],
    [r"Bất phương trình @1 nghiệm đúng với mọi @2",
     r"Mọi @2 đều thoả mãn bất phương trình @1",
     r"Bất phương trình @1 đúng với tất cả @2"],
    [r"Hàm số đồng biến trên khoảng nào sau đây?",
     r"Khoảng nào dưới đây là khoảng đồng biến của hàm số?",
     r"Trên khoảng nào sau đây thì hàm số đồng biến?",
     r"Hàm số đã cho đồng biến trên khoảng"],
    [r"Đồ thị của hàm số @1 là hình nào sau đây?",
     r"Hình nào dưới đây là đồ thị của hàm số @1?",
     r"Hàm số @1 có đồ thị là đường cong trong hình nào sau đây?",
     r"Hãy chọn hình vẽ đúng đồ thị của hàm số @1."],
    [r"Tam thức có hai nghiệm phân biệt @1 và @2",
     r"Hai nghiệm phân biệt của tam thức là @1 và @2",
     r"Tam thức có đúng hai nghiệm là @1 và @2"],
    [r"Đường thẳng @1 không có điểm chung với @2",
     r"Đường thẳng @1 không cắt @2",
     r"Đường thẳng @1 và @2 không có điểm chung nào"],
    [r"Phương trình @1 có hai nghiệm là @2 và @3",
     r"Hai nghiệm của phương trình @1 là @2 và @3",
     r"Giải phương trình @1 ta được hai nghiệm @2 và @3"],
    [r"Hàm số bậc hai @1 có đồ thị như hình vẽ.",
     r"Parabol trong hình vẽ là đồ thị của hàm số bậc hai @1.",
     r"Cho hàm số bậc hai @1 có đồ thị là parabol trong hình vẽ.",
     r"Hình vẽ bên là đồ thị của hàm số bậc hai @1."],
    [r"Tập nghiệm @1 của bất phương trình @2 là",
     r"Tìm tập nghiệm @1 của bất phương trình @2.",
     r"Bất phương trình @2 có tập nghiệm @1 bằng",
     r"Tập hợp @1 các nghiệm của bất phương trình @2 là"],
    [r"Tìm nghiệm lớn nhất của phương trình @1.",
     r"Nghiệm lớn nhất của phương trình @1 bằng bao nhiêu?",
     r"Giải phương trình @1 và cho biết nghiệm lớn nhất.",
     r"Trong các nghiệm của phương trình @1, tìm nghiệm lớn nhất."],
    [r"Tập nghiệm của bất phương trình @1 là @2",
     r"Bất phương trình @1 có tập nghiệm là @2",
     r"Giải bất phương trình @1 ta được tập nghiệm @2"],
    [r"@1 là một nghiệm của bất phương trình @2",
     r"Bất phương trình @2 nhận @1 làm một nghiệm",
     r"Giá trị @1 thoả mãn bất phương trình @2"],
    [r"Tính quãng đường An đã đi (đơn vị: km).",
     r"Hỏi An đã đi bao nhiêu km?",
     r"Quãng đường An đã đi dài bao nhiêu km?"],
    [r"Biệt thức @1 của tam thức bậc hai @2 là",
     r"Tam thức bậc hai @2 có biệt thức @1 bằng",
     r"Tính biệt thức @1 của tam thức bậc hai @2.",
     r"Cho tam thức bậc hai @2. Giá trị của biệt thức @1 là"],
    [r"Bất phương trình nào sau đây vô nghiệm?",
     r"Trong các bất phương trình dưới đây, bất phương trình nào không có nghiệm?",
     r"Tập nghiệm của bất phương trình nào sau đây là tập rỗng?",
     r"Hãy chọn bất phương trình vô nghiệm."],
    [r"Tìm tập nghiệm của bất phương trình @1.",
     r"Tập nghiệm của bất phương trình @1 là",
     r"Từ đồ thị suy ra tập nghiệm của bất phương trình @1 là",
     r"Dựa vào đồ thị, tìm tập nghiệm của bất phương trình @1."],
    [r"Phương trình @1 có hai nghiệm phân biệt",
     r"Có đúng hai số thực phân biệt là nghiệm của phương trình @1",
     r"Phương trình @1 có đúng hai nghiệm thực khác nhau"],
    [r"Với @1, hàm số @2 có tập xác định là @3",
     r"Khi @1 thì tập xác định của hàm số @2 là @3",
     r"Hàm số @2 có tập xác định là @3 khi @1"],
    [r"Tính số phút An đã gọi trong tháng đó.",
     r"Hỏi trong tháng đó An đã gọi tất cả bao nhiêu phút?",
     r"Số phút An đã gọi trong tháng đó là bao nhiêu?"],
    [r"Có bao nhiêu số nguyên @1 thoả mãn @2?",
     r"Đếm số các số nguyên @1 thoả mãn @2.",
     r"Số các số nguyên @1 để @2 là bao nhiêu?"],
    [r"Tính độ cao lớn nhất mà bóng đạt được.",
     r"Bóng lên đến độ cao lớn nhất là bao nhiêu mét?",
     r"Tìm độ cao lớn nhất của bóng."],
    [r"Cho hàm số @1 có đồ thị là parabol @2.",
     r"Gọi @2 là parabol biểu diễn đồ thị của hàm số @1.",
     r"Xét parabol @2 là đồ thị của hàm số @1.",
     r"Đồ thị của hàm số @1 là parabol @2.",
     r"Trong mặt phẳng toạ độ, parabol @2 là đồ thị của hàm số @1.",
     r"Một hàm số có công thức @1, đồ thị của hàm số đó là parabol @2.",
     r"Vẽ đồ thị của hàm số @1 ta được parabol @2."],
    [r"Trục đối xứng của đồ thị là trục hoành",
     r"Đồ thị hàm số nhận trục hoành làm trục đối xứng",
     r"Trục hoành là trục đối xứng của đồ thị hàm số"],
    [r"Tập nghiệm của phương trình (@1) là @2",
     r"Phương trình (@1) có tập nghiệm là @2",
     r"Giải phương trình (@1) ta được tập nghiệm @2"],
    [r"Với @1 thì phương trình (@2) có nghiệm",
     r"Khi @1, phương trình (@2) có nghiệm",
     r"Phương trình (@2) có ít nhất một nghiệm khi @1"],
    [r"Khẳng định nào sau đây \textbf{đúng}?",
     r"Mệnh đề nào dưới đây \textbf{đúng}?",
     r"Trong các khẳng định sau, khẳng định nào \textbf{đúng}?",
     r"Hãy chọn khẳng định \textbf{đúng}."],
    [r"Cho hàm số @1 có đồ thị như hình vẽ.",
     r"Đường cong trong hình vẽ là đồ thị của hàm số @1.",
     r"Hình vẽ bên là đồ thị của hàm số @1.",
     r"Hàm số @1 có đồ thị cho trong hình vẽ."],
    [r"Phát biểu nào sau đây \textbf{đúng}?",
     r"Mệnh đề nào dưới đây \textbf{đúng}?",
     r"Trong các phát biểu sau, phát biểu nào \textbf{đúng}?",
     r"Hãy chọn phát biểu \textbf{đúng}."],
    [r"Tập nghiệm @1 của phương trình @2 là",
     r"Tìm tập nghiệm @1 của phương trình @2.",
     r"Phương trình @2 có tập nghiệm @1 bằng",
     r"Giải phương trình @2, ta được tập nghiệm @1 là"],
    [r"Phương trình @1 có bao nhiêu nghiệm?",
     r"Tìm số nghiệm của phương trình @1.",
     r"Số nghiệm của phương trình @1 bằng bao nhiêu?",
     r"Đếm số nghiệm của phương trình @1."],
    [r"Tích hai nghiệm của tam thức bằng @1",
     r"Tam thức có hai nghiệm với tích bằng @1",
     r"Nhân hai nghiệm của tam thức với nhau ta được @1"],
    [r"Tổng hai nghiệm của tam thức bằng @1",
     r"Tam thức có hai nghiệm với tổng bằng @1",
     r"Cộng hai nghiệm của tam thức ta được @1"],
    [r"Phương trình (@1) có đúng một nghiệm",
     r"Phương trình (@1) có nghiệm duy nhất",
     r"Số nghiệm của phương trình (@1) bằng một"],
    [r"Phương trình (@1) có đúng hai nghiệm",
     r"Phương trình (@1) có hai nghiệm phân biệt",
     r"Số nghiệm của phương trình (@1) bằng hai"],
    [r"Phát biểu nào sau đây \textbf{sai}?",
     r"Mệnh đề nào dưới đây \textbf{sai}?",
     r"Trong các phát biểu sau, phát biểu nào \textbf{sai}?",
     r"Hãy chọn phát biểu \textbf{sai}."],
    [r"Diện tích lớn nhất của mảnh vườn là",
     r"Mảnh vườn có diện tích lớn nhất bằng",
     r"Hỏi diện tích mảnh vườn lớn nhất là bao nhiêu?"],
    [r"Hàm số đạt giá trị lớn nhất bằng @1",
     r"Giá trị lớn nhất của hàm số bằng @1",
     r"Hàm số có giá trị lớn nhất là @1"],
    [r"Hàm số đạt giá trị nhỏ nhất bằng @1",
     r"Giá trị nhỏ nhất của hàm số bằng @1",
     r"Hàm số có giá trị nhỏ nhất là @1"],
    [r"Tìm tập xác định @1 của hàm số @2.",
     r"Tập xác định @1 của hàm số @2 là tập hợp nào sau đây?",
     r"Hàm số @2 có tập xác định @1 là",
     r"Cho hàm số @2. Tập xác định @1 của hàm số đó là"],
    [r"Cho đồ thị hàm số @1 như hình bên.",
     r"Hàm số @1 có đồ thị cho trong hình bên.",
     r"Hình bên là đồ thị của hàm số @1.",
     r"Quan sát đồ thị của hàm số @1 ở hình bên."],
    [r"Tháng đó An đã gọi bao nhiêu phút?",
     r"Hỏi trong tháng đó An đã gọi tất cả bao nhiêu phút?",
     r"Số phút An đã gọi trong tháng đó là bao nhiêu?"],
    [r"Đồ thị hàm số không cắt trục hoành",
     r"Đồ thị hàm số và trục hoành không có điểm chung",
     r"Trục hoành không cắt đồ thị của hàm số"],
    [r"@1 là nghiệm của phương trình (@2)",
     r"Phương trình (@2) nhận @1 làm nghiệm",
     r"Giá trị @1 thoả mãn phương trình (@2)"],
    [r"Hàm số @1 được cho bằng bảng sau:",
     r"Cho hàm số @1 xác định bởi bảng giá trị dưới đây:",
     r"Bảng sau ghi các giá trị của hàm số @1:",
     r"Một hàm số @1 có các giá trị cho trong bảng:"],
    [r"Cho đồ thị hàm số @1 như hình vẽ.",
     r"Hàm số @1 có đồ thị cho trong hình vẽ.",
     r"Hình vẽ bên là đồ thị của hàm số @1.",
     r"Quan sát đồ thị của hàm số @1 trong hình vẽ."],
    [r"Cho tam thức bậc hai @1 @2 có @3.",
     r"Xét tam thức bậc hai @1 @2, đặt @3.",
     r"Kí hiệu @3 là biệt thức của tam thức bậc hai @1 @2."],
    [r"Giá trị của hàm số tại @1 bằng @2",
     r"Khi @1 thì hàm số nhận giá trị @2",
     r"Tại @1, hàm số có giá trị bằng @2"],
    [r"Hàm số nghịch biến trên khoảng @1",
     r"Trên khoảng @1, hàm số nghịch biến",
     r"Khoảng @1 là một khoảng nghịch biến của hàm số"],
    [r"Tập xác định @1 của hàm số @2 là",
     r"Tìm tập xác định @1 của hàm số @2.",
     r"Hàm số @2 có tập xác định @1 là",
     r"Cho hàm số @2. Khi đó tập xác định @1 của hàm số là"],
    [r"Hàm số @1 có đồ thị như hình vẽ.",
     r"Parabol trong hình vẽ là đồ thị của hàm số @1.",
     r"Cho hàm số @1 có đồ thị là parabol trong hình vẽ.",
     r"Hình vẽ bên là đồ thị của hàm số @1."],
    [r"Số nghiệm của phương trình @1 là",
     r"Phương trình @1 có số nghiệm là",
     r"Phương trình @1 có tất cả bao nhiêu nghiệm?",
     r"Tìm số nghiệm của phương trình @1."],
    [r"Đồ thị cắt trục tung tại điểm @1",
     r"Giao điểm của đồ thị với trục tung là @1",
     r"Đồ thị hàm số cắt trục $Oy$ tại @1"],
    [r"Phương trình @1 có nghiệm kép @2",
     r"Nghiệm kép của phương trình @1 là @2",
     r"Phương trình @1 có đúng một nghiệm (nghiệm kép) là @2"],
    [r"Tập xác định của hàm số @1 là @2",
     r"Hàm số @1 có tập xác định là @2",
     r"Hàm số @1 xác định khi và chỉ khi $x$ thuộc @2"],
    [r"Cho bảng giá trị của hàm số @1:",
     r"Bảng sau ghi một số giá trị của hàm số @1:",
     r"Bạn Hoa lập bảng giá trị của hàm số @1 như sau:",
     r"Dưới đây là bảng giá trị của hàm số @1:"],
    [r"Độ cao lớn nhất của quả bóng là",
     r"Quả bóng đạt độ cao lớn nhất bằng",
     r"Hỏi quả bóng lên đến độ cao lớn nhất là bao nhiêu mét?"],
    [r"Tìm nghiệm của phương trình @1.",
     r"Giải phương trình @1.",
     r"Nghiệm của phương trình @1 bằng bao nhiêu?",
     r"Số nào là nghiệm của phương trình @1?"],
    [r"Điểm @1 thuộc đồ thị của hàm số",
     r"Đồ thị của hàm số đi qua điểm @1",
     r"Điểm @1 nằm trên đồ thị hàm số"],
    [r"Hàm số đồng biến trên khoảng @1",
     r"Trên khoảng @1, hàm số đồng biến",
     r"Khoảng @1 là một khoảng đồng biến của hàm số"],
    [r"Hàm số @1 không xác định tại @2",
     r"Tại @2, hàm số @1 không xác định",
     r"Hàm số @1 không xác định khi @2"],
    [r"@1 cùng dấu với hệ số @2 khi @3",
     r"Khi @3 thì @1 và hệ số @2 cùng dấu",
     r"Với @3, @1 mang dấu của hệ số @2"],
    [r"@1 trái dấu với hệ số @2 khi @3",
     r"Khi @3 thì @1 và hệ số @2 trái dấu",
     r"Với @3, @1 mang dấu ngược với dấu của hệ số @2"],
    [r"@1 với mọi @2 khi và chỉ khi @3",
     r"Điều kiện cần và đủ để @1 với mọi @2 là @3",
     r"Ta có @1 đúng với mọi @2 khi và chỉ khi @3"],
    [r"Sau bao lâu thì bóng chạm đất?",
     r"Hỏi bóng chạm đất sau bao nhiêu giây?",
     r"Tính thời gian từ lúc ném đến lúc bóng chạm đất."],
    [r"Hệ số @1 của tam thức bằng @2",
     r"Tam thức có hệ số @1 bằng @2",
     r"Trong tam thức đã cho, hệ số @1 là @2"],
    [r"@1 là một nghiệm của tam thức",
     r"Số @1 là nghiệm của tam thức đã cho",
     r"Tam thức nhận @1 làm một nghiệm"],
    [r"Tại @1 thì @2 cùng dấu với @3",
     r"Khi @1, @2 và @3 cùng dấu",
     r"Với @1 thì @2 và @3 có cùng dấu"],
    [r"Bất phương trình @1 vô nghiệm",
     r"Tập nghiệm của bất phương trình @1 là tập rỗng",
     r"Không có số thực nào thoả mãn bất phương trình @1"],
    [r"Bạn An đi quãng đường @1 km.",
     r"Bạn An đi một chuyến dài @1 km.",
     r"Một chuyến đi của bạn An dài @1 km."],
    [r"Tháng đó bạn An gọi @1 phút.",
     r"Trong tháng, bạn An gọi tổng cộng @1 phút.",
     r"Bạn An đã gọi @1 phút trong tháng đó."],
    [r"Cho parabol @1: @2 @3 và @4.",
     r"Xét parabol @1 có phương trình @2 @3, đặt @4.",
     r"Gọi @1 là đồ thị của hàm số @2 @3 và kí hiệu @4.",
     r"Trong mặt phẳng toạ độ, cho parabol @1 có phương trình @2 @3 với @4."],
    [r"Tập giá trị của hàm số là @1",
     r"Hàm số có tập giá trị là @1",
     r"Tập hợp tất cả các giá trị của hàm số là @1"],
    [r"Phương trình @1 có nghiệm @2",
     r"@2 là nghiệm của phương trình @1",
     r"Giá trị @2 thoả mãn phương trình @1"],
    [r"Số tiền cước An phải trả là",
     r"Bạn An phải trả số tiền cước là",
     r"Hỏi An phải trả bao nhiêu tiền cước?"],
    [r"Phương trình (@1) vô nghiệm",
     r"Phương trình (@1) không có nghiệm",
     r"Không có giá trị nào của $x$ thoả mãn phương trình (@1)"],
    [r"Thực hiện các yêu cầu sau.",
     r"Giải các bài toán sau.",
     r"Em hãy làm các ý sau."],
    [r"Tập giá trị của hàm số là",
     r"Hàm số đã cho có tập giá trị là",
     r"Tìm tập giá trị của hàm số đó.",
     r"Dựa vào đồ thị, tập giá trị của hàm số là"],
    [r"Giải bất phương trình @1.",
     r"Tìm tập nghiệm của bất phương trình @1.",
     r"Tìm tất cả các giá trị của $x$ thoả mãn bất phương trình @1."],
    [r"Hàm số @1 xác định tại @2",
     r"Tại @2, hàm số @1 xác định",
     r"Hàm số @1 có xác định khi @2"],
    [r"Cho tam thức bậc hai @1.",
     r"Xét tam thức bậc hai @1.",
     r"Cho biểu thức @1 là một tam thức bậc hai.",
     r"Cho @1 là một tam thức bậc hai.",
     r"Một tam thức bậc hai được cho bởi công thức @1.",
     r"Ta xét tam thức bậc hai có công thức @1."],
    [r"Với @1 thì @2 với mọi @3",
     r"Khi @1, ta có @2 với mọi @3",
     r"Nếu @1 thì @2 đúng với mọi @3"],
    [r"Quãng đường An đã đi là",
     r"Độ dài quãng đường An đã đi là",
     r"Hỏi An đã đi quãng đường dài bao nhiêu?"],
    [r"Giá trị của @1 và @2 là",
     r"Các hệ số @1 và @2 lần lượt là",
     r"Tìm các hệ số @1 và @2.",
     r"Dựa vào đồ thị, giá trị của @1 và @2 là"],
    [r"Điểm @1 thuộc đồ thị @2",
     r"Đồ thị @2 đi qua điểm @1",
     r"Điểm @1 nằm trên @2"],
    [r"Số tiền An phải trả là",
     r"Bạn An phải trả số tiền là",
     r"Hỏi An phải trả bao nhiêu tiền?"],
    [r"Đỉnh của parabol là @1",
     r"Đồ thị hàm số là một parabol có đỉnh @1",
     r"Parabol có đỉnh là điểm @1"],
    [r"Giải phương trình @1.",
     r"Tìm tất cả các nghiệm của phương trình @1.",
     r"Tìm nghiệm của phương trình @1."],
    [r"Vẽ đồ thị của hàm số.",
     r"Vẽ parabol là đồ thị của hàm số đã cho.",
     r"Hãy vẽ đồ thị hàm số trên mặt phẳng toạ độ."],
    [r"Đây là hàm số bậc hai",
     r"Hàm số đã cho là hàm số bậc hai",
     r"Hàm số trên là một hàm số bậc hai"],
    [r"Giá trị của @1 bằng",
     r"Số @1 trong bảng bằng",
     r"Giá trị thích hợp của @1 trong bảng là",
     r"Trong bảng trên, @1 bằng"],
    [r"@1 trái dấu với @2}",
     r"@1 và @2 trái dấu}",
     r"@1 và @2 có dấu ngược nhau}"],
    [r"@1 cùng dấu với @2}",
     r"@1 và @2 cùng dấu}",
     r"@1 và @2 có cùng một dấu}"],
    [r"Với mọi @1 ta có @2",
     r"Bất đẳng thức @2 đúng với mọi @1",
     r"Ta luôn có @2 với mọi @1"],
    [r"Tam thức vô nghiệm",
     r"Tam thức đã cho không có nghiệm",
     r"Không có số thực nào là nghiệm của tam thức"],
    [r"Cho hàm số @1.",
     r"Xét hàm số @1.",
     r"Cho hàm số có công thức @1.",
     r"Một hàm số được cho bởi công thức @1.",
     r"Ta xét hàm số có công thức @1.",
     r"Có một hàm số với công thức @1."],
    [r"Tính @1.",
     r"Hãy tính giá trị của @1.",
     r"Giá trị của @1 bằng bao nhiêu?",
     r"Tìm giá trị của @1."],
    [r"Tìm @1.",
     r"Tính @1.",
     r"Hỏi @1 bằng bao nhiêu?",
     r"Xác định giá trị của @1."],
    # ----- 31/12/2026: các dạng bổ sung theo SGK, SBT -----
    [r"Tập giá trị của hàm số có bao nhiêu phần tử?",
     r"Có bao nhiêu phần tử trong tập giá trị của hàm số?",
     r"Số phần tử của tập giá trị của hàm số bằng bao nhiêu?"],
    [r"Kết quả của phép tính @1 là",
     r"Khi đó @1 bằng",
     r"Từ biểu đồ suy ra @1 bằng"],
    [r"Phương trình của parabol là",
     r"Parabol đó có phương trình là",
     r"Khi đó phương trình của parabol là"],
    [r"Bóng chạm đất sau bao nhiêu giây kể từ lúc tung?",
     r"Kể từ lúc tung, sau bao nhiêu giây thì bóng chạm đất?",
     r"Hỏi sau khi được tung bao nhiêu giây thì bóng chạm đất?"],
    [r"Tất cả các giá trị của @1 để",
     r"Các giá trị của @1 để",
     r"Những giá trị của @1 để"],
    [r"Có bao nhiêu số nguyên @1 thuộc đoạn @2 để",
     r"Trong đoạn @2 có bao nhiêu số nguyên @1 để",
     r"Hỏi có bao nhiêu số nguyên @1 trong đoạn @2 để"],
    [r"Có bao nhiêu số nguyên @1 để",
     r"Có tất cả bao nhiêu số nguyên @1 để",
     r"Hỏi có bao nhiêu số nguyên @1 để"],
    [r"Tập xác định của hàm số @1 có bao nhiêu số nguyên?",
     r"Có bao nhiêu số nguyên thuộc tập xác định của hàm số @1?",
     r"Trong tập xác định của hàm số @1 có tất cả bao nhiêu số nguyên?"],
    [r"Tất cả các giá trị của @1 là",
     r"Các giá trị của @1 là",
     r"Khi đó tất cả các giá trị của @1 là"],
    [r"Giá trị lớn nhất của @1 bằng bao nhiêu?",
     r"Tìm giá trị lớn nhất của @1.",
     r"Hỏi @1 lớn nhất bằng bao nhiêu?"],
    [r"Độ cao lớn hơn @1 m khi và chỉ khi",
     r"Điều kiện để độ cao lớn hơn @1 m là",
     r"Độ cao vượt quá @1 m khi và chỉ khi"],
    [r"Phần quỹ đạo có độ cao lớn hơn @1 m trải dài bao nhiêu mét theo phương ngang?",
     r"Theo phương ngang, phần quỹ đạo cao hơn @1 m dài bao nhiêu mét?",
     r"Hỏi phần quỹ đạo có độ cao trên @1 m kéo dài bao nhiêu mét theo phương ngang?"],
    [r"Điểm @1 cách @2 bao nhiêu ki-lô-mét?",
     r"Tính khoảng cách từ @1 đến @2 (đơn vị: ki-lô-mét).",
     r"Hỏi khoảng cách từ @1 đến @2 là bao nhiêu ki-lô-mét?"],
    [r"Độ dài đoạn @1 là",
     r"Đoạn @1 có độ dài là",
     r"Khi đó độ dài đoạn @1 là"],
    [r"Tính độ dài đoạn @1 (đơn vị: xăng-ti-mét).",
     r"Đoạn @1 dài bao nhiêu xăng-ti-mét?",
     r"Độ dài đoạn @1 bằng bao nhiêu xăng-ti-mét?"],
]

BOI_CANH = [
    (r"_VD092_", [[("An", t)] for t in ("An", "Minh", "Linh", "Huy", "Trang", "Khoa", "Mai", "Long")]),
    (r"_VD098_", [[("Nam", t)] for t in ("Nam", "Long", "Minh", "Khoa", "Sang", "Thanh")]),
    (r"_VD(?:098|103)_", [[("mảnh vườn", "mảnh vườn")], [("mảnh vườn", "khu đất")], [("mảnh vườn", "sân chơi")]]),
    (r"_VD098_", [[("câu lạc bộ kịch", "câu lạc bộ kịch")], [("câu lạc bộ kịch", "đoàn xiếc")],
                  [("câu lạc bộ kịch", "đoàn múa rối")]]),
    (r"_VD103_", [[("tiệm bánh", "tiệm bánh")],
                  [("tiệm bánh", "tiệm thủ công"), ("chiếc bánh", "chiếc túi"), ("tiệm", "tiệm")],
                  [("tiệm bánh", "tiệm lưu niệm"), ("chiếc bánh", "chiếc nón"), ("tiệm", "tiệm")]]),
]

# ----- MÃ LỖI (cô Lan 29/12/2026): xem gan_ma.py, bảng data/ma_loi/L10_C6.json -----
gan_ma.ap_dung(globals(), r"^L10_C6_.*_\d\d$")


ap_dung(globals(), r"^L10_C6_.*_\d\d$", CACH_HOI, BOI_CANH)
