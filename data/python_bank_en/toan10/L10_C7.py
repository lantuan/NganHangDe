# ==========================================================
# CHƯƠNG 7 (lớp 10): PHƯƠNG PHÁP TOẠ ĐỘ TRONG MẶT PHẲNG
#   Bài 19. Phương trình đường thẳng
#   Bài 20. Vị trí tương đối giữa hai đường thẳng. Góc và khoảng cách
#   Bài 21. Đường tròn trong mặt phẳng toạ độ
#   Bài 22. Ba đường conic
#
# VIẾT MỚI HOÀN TOÀN. Tệp "LopXChuong7.py" cô Lan gửi (cả hai lần) đều
# là nội dung CHƯƠNG 9 (xác suất, toàn hàm K10_9_*), không phải chương 7,
# nên không có gì để chuyển. math_type.py GIỮ NGUYÊN, không sửa dòng nào.
#
# Số liệu được chọn để đáp số ra ĐẸP:
#   - khoảng cách từ điểm đến đường thẳng: vectơ pháp tuyến lấy từ bộ ba
#     Pytago nên mẫu $\sqrt{a^2+b^2}$ là số nguyên;
#   - góc giữa hai đường thẳng: chỉ dùng các cặp cho góc 0, 45, 90 độ -
#     với vectơ pháp tuyến NGUYÊN thì góc 30 và 60 độ không dựng được
#     (cần $b^2 = 3a^2$, vô nghiệm nguyên);
#   - đường tròn: tâm nguyên, bán kính nguyên.
# ==========================================================
import functools
import math
import random
import re
from fractions import Fraction

from cach_hoi import ap_dung, mot_cach  # đa dạng lời văn (cô Lan 29/12/2026)
from math_type import *
import gan_ma
from gan_ma import ml as _ml  # mã lỗi của phương án nhiễu
from sa_bon_ki_tu import sa_bon_ki_tu  # trả lời ngắn: đáp số tối đa 4 kí tự (cô Lan 28/10/2026)

DAU_THAP_PHAN = "."


def _xx7(x, n=2):
    """Làm tròn n chữ số thập phân rồi viết theo cách viết Việt Nam."""
    s = ("%%.%df" % n) % float(x)
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    if s in ("-0", ""):
        s = "0"
    return s.replace(".", DAU_THAP_PHAN)


def _toa7(x):
    """Số dùng LÀM TOẠ ĐỘ TikZ - luôn dấu CHẤM, không phải dấu phẩy."""
    s = "%.4f" % float(x)
    return s.rstrip("0").rstrip(".") or "0"


def _ba_nhieu7(dapso, ung_vien, buoc=None):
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


def _chon_chi_muc7(n, socau):
    r"""Chọn socau chỉ mục trong 0..n-1, KHÔNG trùng nhau chừng nào còn
    đủ; hết mẫu thì quay vòng (tránh vòng lặp vô hạn khi socau > n)."""
    ds = []
    while len(ds) < socau:
        thieu = socau - len(ds)
        ds += random.sample(range(n), min(n, thieu))
    return ds


def _pt_duong_thang(a, b, c):
    r"""Viết $ax + by + c = 0$ thành LaTeX gọn."""
    phan = []
    if a:
        phan.append("x" if a == 1 else ("-x" if a == -1 else "%dx" % a))
    if b:
        if not phan:
            phan.append("y" if b == 1 else ("-y" if b == -1 else "%dy" % b))
        elif b == 1:
            phan.append("+ y")
        elif b == -1:
            phan.append("- y")
        elif b > 0:
            phan.append("+ %dy" % b)
        else:
            phan.append("- %dy" % (-b))
    if c:
        if not phan:
            phan.append("%d" % c)
        else:
            phan.append(("+ %d" % c) if c > 0 else ("- %d" % (-c)))
    if not phan:
        phan.append("0")
    return " ".join(phan) + " = 0"


def _toado7(x, y):
    return r"\left(%s;\ %s\right)" % (_xx7(x), _xx7(y))


def _pt_tham_so(px, py, vx, vy):
    r"""Viết hệ phương trình tham số, bỏ hệ số 1 và bỏ hạng tử 0."""
    def _dong(ten, hang, he_so):
        if he_so == 0:
            return r"%s = %d" % (ten, hang)
        if he_so == 1:
            duoi = "t"
        elif he_so == -1:
            duoi = "-t"
        else:
            duoi = "%dt" % he_so
        if hang == 0:
            return r"%s = %s" % (ten, duoi)
        return r"%s = %d %s %st" % (ten, hang, "+" if he_so > 0 else "-",
                                    "" if abs(he_so) == 1
                                    else "%d" % abs(he_so))
    return (r"$\begin{cases} %s \\ %s \end{cases}$"
            % (_dong("x", px, vx), _dong("y", py, vy)))


def _tong7(u, v):
    r"""Viết $u + v$ cho đúng dấu: $-4 + (-2)$ phải thành $-4 - 2$."""
    return r"%d %s %d" % (u, "+" if v >= 0 else "-", abs(v))


def _ngoac7(ten, t):
    r"""Viết $\left(x - t\right)$; nếu $t = 0$ thì chỉ còn $x$."""
    if t == 0:
        return ten
    return r"\left(%s %s %d\right)" % (ten, "-" if t > 0 else "+", abs(t))


def _khai_trien7(a, b, x0, y0):
    r"""Viết $a\left(x-x_0\right) + b\left(y-y_0\right) = 0$ cho đúng dấu,
    bỏ hệ số 1 và bỏ hẳn hạng tử có hệ số 0."""
    phan = []
    if a:
        he = "" if a == 1 else ("-" if a == -1 else "%d" % a)
        phan.append(he + _ngoac7("x", x0))
    if b:
        he = "" if abs(b) == 1 else "%d" % abs(b)
        cum = he + _ngoac7("y", y0)
        phan.append(cum if not phan else
                    ("+ " if b > 0 else "- ") + cum)
        if len(phan) == 1 and b < 0:
            phan[0] = "-" + phan[0]
    return " ".join(phan) + " = 0"


def _don_thuc7(k, bien, dau_dau=True):
    r"""Viết hạng tử $k\cdot\text{bien}$: bỏ hệ số 1, bỏ hẳn khi $k = 0$.

    dau_dau=True: đứng đầu biểu thức (dấu cộng thì không viết).
    """
    if k == 0:
        return ""
    he = "" if abs(k) == 1 else "%d" % abs(k)
    if dau_dau:
        return ("-" if k < 0 else "") + he + bien
    return ("+ " if k > 0 else "- ") + he + bien


def _so7(t):
    r"""Số âm phải đóng ngoặc: $\left(-4\right)^2$ chứ không phải $-4^2$."""
    return "%d" % t if t >= 0 else r"\left(%d\right)" % t


def _can7(n):
    r"""Viết $\sqrt{n}$, rút thành số nguyên khi $n$ là số chính phương."""
    g = int(round(math.sqrt(n)))
    return "%d" % g if g * g == n else r"\sqrt{%d}" % n


def _tich7(u, v):
    r"""Viết $u\cdot v$, đóng ngoặc số âm: $0\cdot\left(-1\right)$."""
    def _so(t):
        return "%d" % t if t >= 0 else r"\left(%d\right)" % t
    return r"%s\cdot %s" % (_so(u), _so(v))


def _cong_tich7(k, t):
    r"""Viết hạng tử cộng thêm $k\cdot t$ cho đúng dấu:
    $3\cdot\left(-4\right) - 2\cdot\left(-1\right)$, không để "+ -2"."""
    return "%s %s" % ("+" if k >= 0 else "-", _tich7(abs(k), t))


def _rut_gon7(a, b, c):
    r"""Chia cả phương trình cho ước chung và chuẩn hoá dấu hệ số đầu."""
    g = math.gcd(math.gcd(abs(a), abs(b)), abs(c)) or 1
    a, b, c = a // g, b // g, c // g
    if a < 0 or (a == 0 and b < 0):
        a, b, c = -a, -b, -c
    return a, b, c


# Bộ ba Pytago dùng làm vectơ pháp tuyến để mẫu căn ra SỐ NGUYÊN.
PYTAGO7 = [(3, 4, 5), (4, 3, 5), (6, 8, 10), (8, 6, 10),
           (5, 12, 13), (12, 5, 13), (8, 15, 17), (15, 8, 17)]


# =====================================================================
# BÀI 19. PHƯƠNG TRÌNH ĐƯỜNG THẲNG
# =====================================================================

def L10_C7_B19_NB106_MC_A_01(socau, dang=1):
    r"""Nhận ra phương trình tổng quát của đường thẳng.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        a = random.randint(-5, 5)
        b = random.randint(-5, 5)
        c = random.randint(-9, 9)
        # cả hai hệ số đều khác 0 thì phương án nhiễu không còn hạng tử "0y"
        if a == 0 or b == 0:
            continue
        if (a, b, c) not in gt:
            gt.append((a, b, c))

    cauTN = ""
    for a, b, c in gt:
        dung = r"$%s$" % _pt_duong_thang(a, b, c)
        nhieu = [_ml(4, r"$x^2 %s %dy %s %d = 0$"
                 % ("+" if b >= 0 else "-", abs(b),
                    "+" if c >= 0 else "-", abs(c))),
                 _ml(4, r"$\dfrac{%d}{x} %s %dy %s %d = 0$"
                 % (a if a else 1, "+" if b >= 0 else "-", abs(b),
                    "+" if c >= 0 else "-", abs(c))),
                 _ml(4, r"$%dxy %s %d = 0$" % (a if a else 1,
                                        "+" if c >= 0 else "-", abs(c))),
                 _ml(4, r"$%dx^2 %s %dy^2 = %d$" % (a if a else 1,
                                             "+" if b >= 0 else "-", abs(b),
                                             abs(c) + 1))]
        debai = (r"Which of the following equations is the \textbf{general equation} of a line?")
        giai = ("The general equation of a line has the form $ax + by + c = 0$ with $a^2 + b^2 \\ne 0$ - that is, both $x$ and $y$ are of \\textbf{first degree}, with no $x^2$, $y^2$, $xy$, or $x$ in a denominator.\\\\\nOnly $%s$ has exactly that form, with $a = %d$, $b = %d$, $c = %d$." % (_pt_duong_thang(a, b, c), a, b, c))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C7_B19_NB106_MC_B_01(socau, dang=1):
    r"""Nhận ra phương trình tham số của đường thẳng.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        x0 = random.randint(-5, 5)
        y0 = random.randint(-5, 5)
        u1 = random.randint(-4, 4)
        u2 = random.randint(-4, 4)
        # chặn các trường hợp làm bốn phương án trùng nhau
        if u1 == 0 and u2 == 0:
            continue
        # 29/12/2026: nhiễu không được là cùng một đường thẳng với đáp án
        if 0 in (u1, u2) or abs(u1) == abs(u2) or x0 * u2 == y0 * u1:
            continue
        if math.gcd(abs(u1), abs(u2)) != 1:
            continue
        if (x0, y0, u1, u2) not in gt:
            gt.append((x0, y0, u1, u2))

    cauTN = ""
    for x0, y0, u1, u2 in gt:
        dung = _pt_tham_so(x0, y0, u1, u2)
        nhieu = _ba_nhieu7(
            dung,
            [_ml(3, _pt_tham_so(u1, u2, x0, y0)), _ml(2, _pt_tham_so(x0, y0, u2, u1)),
             _ml(80, _pt_tham_so(-x0, -y0, u1, u2))],
            buoc=lambda t: _pt_tham_so(x0 + t, y0, u1, u2))
        debai = (r"The line $d$ passes through the point $M%s$ and has direction vector $\overrightarrow{u} = %s$. The parametric equations of $d$ are"
                 % (_toado7(x0, y0), _toado7(u1, u2)))
        giai = ("The line through $M\\left(x_0;\\ y_0\\right)$ with direction vector $\\overrightarrow{u} = \\left(u_1;\\ u_2\\right)$ has parametric equations\\\\\n$\\begin{cases} x = x_0 + u_1t \\\\ y = y_0 + u_2t \\end{cases}$\\\\\nSubstituting $x_0 = %d$, $y_0 = %d$, $u_1 = %d$, $u_2 = %d$ gives the result." % (x0, y0, u1, u2) +
                "\\\\\nNote that the \\textbf{coordinates of the point} go in the constant part, while the \\textbf{coordinates of the vector} go with the parameter $t$ - swapping the two is wrong.")
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C7_B19_TH107_MC_A_01(socau, dang=1):
    r"""Lập phương trình đường thẳng qua một điểm và có vectơ pháp tuyến.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        x0 = random.randint(-5, 5)
        y0 = random.randint(-5, 5)
        a = random.randint(-5, 5)
        b = random.randint(-5, 5)
        # hai toạ độ khác 0 và nguyên tố cùng nhau => phương trình đã gọn
        if a == 0 or b == 0 or math.gcd(abs(a), abs(b)) != 1:
            continue
        if (x0, y0, a, b) not in gt:
            gt.append((x0, y0, a, b))

    cauTN = ""
    for x0, y0, a, b in gt:
        c = -(a * x0 + b * y0)
        dung = r"$%s$" % _pt_duong_thang(a, b, c)
        dung = _dt7(a, b, c)
        nhieu = _nhieu_dt7((a, b, c), [_ml(80, (a, b, -c)), _ml(3, (b, a, c)), _ml(2, (-b, a, c))])
        debai = (r"Write the general equation of the line $d$ passing through the point $M%s$ with normal vector $\overrightarrow{n} = %s$."
                 % (_toado7(x0, y0), _toado7(a, b)))
        giai = ("The line through $M\\left(x_0;\\ y_0\\right)$ with normal vector $\\overrightarrow{n} = \\left(a;\\ b\\right)$ has equation\\\\\n$a\\left(x - x_0\\right) + b\\left(y - y_0\\right) = 0$.\\\\\n$%s$" % _khai_trien7(a, b, x0, y0) +
                "\\\\\nExpanding and simplifying: $%s$." % _pt_duong_thang(a, b, c) +
                "\\\\\nCheck: substituting $M%s$ into the left-hand side gives $%s + %s %s %d = 0$."
                % (_toado7(x0, y0), _tich7(a, x0), _tich7(b, y0),
                   "+" if c >= 0 else "-", abs(c)))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C7_B19_TH107_MC_B_01(socau, dang=1):
    r"""Lập phương trình đường thẳng đi qua hai điểm.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        xa = random.randint(-5, 5)
        ya = random.randint(-5, 5)
        xb = random.randint(-5, 5)
        yb = random.randint(-5, 5)
        # hai toạ độ của vectơ AB khác 0 và khác nhau về độ lớn: tránh nhiễu trùng đáp án (29/12/2026)
        if xa == xb or ya == yb or abs(xa - xb) == abs(ya - yb):
            continue
        if (xa, ya, xb, yb) not in gt:
            gt.append((xa, ya, xb, yb))

    cauTN = ""
    for xa, ya, xb, yb in gt:
        u1, u2 = xb - xa, yb - ya      # vectơ chỉ phương
        a, b = u2, -u1                  # vectơ pháp tuyến
        c = -(a * xa + b * ya)
        dung = r"$%s$" % _pt_duong_thang(a, b, c)
        dung = _dt7(a, b, c)
        nhieu = _nhieu_dt7((a, b, c), [_ml(1, (u1, u2, -(u1 * xa + u2 * ya))), _ml(80, (a, b, -c)), _ml(80, (-a, b, c))])
        debai = ("Write the general equation of the line passing through the two points $A%s$ and $B%s$."
                 % (_toado7(xa, ya), _toado7(xb, yb)))
        giai = (r"Direction vector: $\overrightarrow{AB} = %s$."
                % _toado7(u1, u2) +
                "\\\\\nA normal vector is perpendicular to $\\overrightarrow{AB}$, so take $\\overrightarrow{n} = %s$ (swap the two coordinates, then change the sign of one)." % _toado7(a, b) +
                "\\\\\nThe line through $A%s$ with normal vector $%s$:"
                % (_toado7(xa, ya), _toado7(a, b)) +
                "\\\\\n"
                r"$%s \Leftrightarrow %s$."
                % (_khai_trien7(a, b, xa, ya),
                   _pt_duong_thang(*_rut_gon7(a, b, c))) +
                "\\\\\nCheck: both $A$ and $B$ satisfy this equation.")
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C7_B19_TH107_SA_A_01(socau):
    r"""Hệ số trong phương trình đường thẳng - trả lời ngắn.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        xa = random.randint(-5, 5)
        ya = random.randint(-5, 5)
        xb = random.randint(-5, 5)
        yb = random.randint(-5, 5)
        if (xa, ya) == (xb, yb) or yb == ya:
            continue
        if (xa, ya, xb, yb) not in gt:
            gt.append((xa, ya, xb, yb))

    cau = ""
    for xa, ya, xb, yb in gt:
        u1, u2 = xb - xa, yb - ya
        a, b = u2, -u1
        c = -(a * xa + b * ya)
        debai = ("The line through the two points $A%s$ and $B%s$ has a general equation of the form $%dx + by + c = 0$. Find $b$."
                 % (_toado7(xa, ya), _toado7(xb, yb), a))
        giai = (r"$\overrightarrow{AB} = %s$, so a normal vector is $\overrightarrow{n} = %s$." % (_toado7(u1, u2),
                                                 _toado7(a, b)) +
                "\\\\\nGeneral equation: $%s$." % _pt_duong_thang(a, b, c) +
                "\\\\\nComparing with the form $%dx + by + c = 0$ gives $b = %d$." % (a, b))
        nhieu = _ba_nhieu7(b, [a, _ml(80, -b), _ml(7, c), _ml(1, u2)], buoc=lambda t: b + 2 * t)
        cau += MC_SA_answer_const(debai, b, nhieu, giai, 0, 0, 2)
    return cau


def L10_C7_B19_TH108_MC_A_01(socau, dang=1):
    r"""Liên hệ giữa đồ thị hàm số bậc nhất và đường thẳng.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        k = random.choice([-3, -2, -1, 1, 2, 3])
        m = random.choice([i for i in range(-9, 10) if i])  # m = 0 thì có nhiễu trùng đáp án (29/12/2026)
        if (k, m) not in gt:
            gt.append((k, m))

    cauTN = ""
    for k, m in gt:
        # y = kx + m  <=>  kx - y + m = 0
        dung = r"$%s$" % _pt_duong_thang(k, -1, m)
        nhieu = _ba_nhieu7(
            dung,
            [_ml(1, r"$%s$" % _pt_duong_thang(k, 1, m)),
             _ml(2, r"$%s$" % _pt_duong_thang(k, -1, -m)),
             _ml(3, r"$%s$" % _pt_duong_thang(1, -k, m)),
             _ml(1, r"$%s$" % _pt_duong_thang(-k, -1, m))],
            buoc=lambda t: r"$%s$" % _pt_duong_thang(k, -1, m + t))
        debai = ("The graph of the linear function $y = %dx %s %d$ is a line. The general equation of that line is"
                 % (k, "+" if m >= 0 else "-", abs(m)))
        giai = ("Move everything to one side:\\\\\n$y = %dx %s %d \\Leftrightarrow %dx - y %s %d = 0$."
                % (k, "+" if m >= 0 else "-", abs(m),
                   k, "+" if m >= 0 else "-", abs(m)) +
                "\\\\\nHence the general equation is $%s$, with normal vector $\\overrightarrow{n} = %s$."
                % (_pt_duong_thang(k, -1, m), _toado7(k, -1)) +
                "\\\\\nNote that the slope $k = %d$ is the coefficient of $x$ in the form $y = kx + m$, not the coefficient of $y$." % k)
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C7_B19_VD107_MC_A_01(socau, dang=1):
    r"""Lập phương trình đường thẳng từ điều kiện không trực tiếp.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.

    Đường trung trực của đoạn thẳng: phải tự tìm trung điểm rồi lấy
    $\overrightarrow{AB}$ làm pháp tuyến - không thay thẳng vào công
    thức nào được.
    """
    gt = []
    while len(gt) < socau:
        xa = random.randint(-5, 5)
        ya = random.randint(-5, 5)
        # chọn B sao cho trung điểm có toạ độ nguyên; (p, q) nguyên tố
        # cùng nhau để phương trình trung trực đã ở dạng gọn nhất
        p = random.randint(-3, 3)
        q = random.randint(-3, 3)
        if (p, q) == (0, 0) or math.gcd(abs(p), abs(q)) != 1:
            continue
        xb, yb = xa + 2 * p, ya + 2 * q
        if (xa, ya, xb, yb) not in gt:
            gt.append((xa, ya, xb, yb))

    cauTN = ""
    for xa, ya, xb, yb in gt:
        xm, ym = (xa + xb) // 2, (ya + yb) // 2
        ux, uy = xb - xa, yb - ya        # vectơ AB
        a, b = ux // 2, uy // 2          # pháp tuyến GỌN, cùng phương AB
        c = -(a * xm + b * ym)
        dung = r"$%s$" % _pt_duong_thang(a, b, c)
        nhieu = _ba_nhieu7(
            dung,
            [_ml(4, r"$%s$" % _pt_duong_thang(a, b, -(a * xa + b * ya))),
             _ml(5, r"$%s$" % _pt_duong_thang(-b, a, -(-b * xm + a * ym))),
             _ml(80, r"$%s$" % _pt_duong_thang(a, b, -c)),
             r"$%s$" % _pt_duong_thang(a, b, c + 2)],
            buoc=lambda t: r"$%s$" % _pt_duong_thang(a, b, c + 2 + t))
        debai = ("Write the equation of the perpendicular bisector of the segment $AB$ with $A%s$ and $B%s$." % (_toado7(xa, ya), _toado7(xb, yb)))
        giai = ("The perpendicular bisector of $AB$ passes through the \\textbf{midpoint} $M$ of $AB$ and is \\textbf{perpendicular} to $AB$.\\\\\nMidpoint: $M\\left(\\dfrac{%s}{2};\\ \\dfrac{%s}{2}\\right) = M%s$."
                % (_tong7(xa, xb), _tong7(ya, yb), _toado7(xm, ym)) +
                "\\\\\nSince the perpendicular bisector is perpendicular to $AB$, it has $\\overrightarrow{AB} = %s$ as a \\textbf{normal vector}; simplify to take the parallel vector $\\overrightarrow{n} = %s$."
                % (_toado7(ux, uy), _toado7(a, b)) +
                "\\\\\nEquation: $%s \\Leftrightarrow %s$."
                % (_khai_trien7(a, b, xm, ym),
                   _pt_duong_thang(a, b, c)) +
                "\\\\\nCheck: $M$ satisfies the equation, and $A$, $B$ are equidistant from this line.")
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C7_B19_VD107_TL_A_01(socau, dong=1):
    r"""Tự luận: lập phương trình đường thẳng thoả điều kiện cho trước.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        xa = random.randint(-4, 4)
        ya = random.randint(-4, 4)
        xb = xa + 2 * random.randint(-3, 3)
        yb = ya + 2 * random.randint(-3, 3)
        if (xa, ya) == (xb, yb) or xa == xb:
            continue
        if (xa, ya, xb, yb) not in gt:
            gt.append((xa, ya, xb, yb))

    cauTN = ""
    for xa, ya, xb, yb in gt:
        u1, u2 = xb - xa, yb - ya
        a, b, c = _rut_gon7(u2, -u1, -(u2 * xa - u1 * ya))
        xm, ym = (xa + xb) // 2, (ya + yb) // 2
        a2, b2, c2 = _rut_gon7(u1, u2, -(u1 * xm + u2 * ym))

        debai = ("In the coordinate plane $Oxy$, given two points $A%s$ and $B%s$."
                 % (_toado7(xa, ya), _toado7(xb, yb)))

        hoi_a = "Write the general equation of the line $AB$."
        giai_a = (r"$\overrightarrow{AB} = %s$ is a direction vector, so a normal vector is $%s$; simplify to take $\overrightarrow{n} = %s$."
                  % (_toado7(u1, u2), _toado7(u2, -u1), _toado7(a, b)) +
                  "\\\\\nThe line through $A%s$: $%s$."
                  % (_toado7(xa, ya), _pt_duong_thang(a, b, c)))

        hoi_b = "Find the coordinates of the midpoint $M$ of the segment $AB$."
        giai_b = (r"$M\left(\dfrac{x_A + x_B}{2};\ "
                  r"\dfrac{y_A + y_B}{2}\right) = M%s$." % _toado7(xm, ym))

        hoi_c = "Write the equation of the perpendicular bisector of the segment $AB$."
        giai_c = (r"The perpendicular bisector passes through $M%s$ and is perpendicular to $AB$, so it has $\overrightarrow{AB} = %s$ as a normal vector; simplify to take $\overrightarrow{n} = %s$."
                  % (_toado7(xm, ym), _toado7(u1, u2), _toado7(a2, b2)) +
                  "\\\\\n"
                  r"$%s \Leftrightarrow %s$."
                  % (_khai_trien7(a2, b2, xm, ym),
                     _pt_duong_thang(a2, b2, c2)))

        ds_abcd = [(hoi_a, _pt_duong_thang(a, b, c), giai_a),
                   (hoi_b, r"M\left(%d;\ %d\right)" % (xm, ym), giai_b),
                   (hoi_c, _pt_duong_thang(a2, b2, c2), giai_c)]
        cauTN += TL_answer_text(debai, ds_abcd, 0, 0, dong)
    return cauTN


# =====================================================================
# BÀI 20. VỊ TRÍ TƯƠNG ĐỐI, GÓC VÀ KHOẢNG CÁCH
# =====================================================================

def L10_C7_B20_TH109_MC_A_01(socau, dang=1):
    r"""Xét vị trí tương đối của hai đường thẳng bằng toạ độ.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    KIEU = ["cat", "song_song", "trung"]
    gt = []
    while len(gt) < socau:
        a1 = random.randint(-4, 4)
        b1 = random.randint(-4, 4)
        c1 = random.randint(-6, 6)
        # ba hệ số đều khác 0 thì mọi tỉ số trong lời giải đều có nghĩa
        if a1 == 0 or b1 == 0 or c1 == 0:
            continue
        kieu = random.choice(KIEU)
        k = random.choice([2, 3, -2])
        if kieu == "cat":
            a2, b2 = b1, a1 + 1
            if a1 * b2 - a2 * b1 == 0:
                continue
            # cắt nhau mà lại vuông góc thì câu có HAI đáp án đúng
            if a1 * a2 + b1 * b2 == 0:
                continue
            c2 = random.randint(-6, 6)
        elif kieu == "song_song":
            a2, b2 = k * a1, k * b1
            c2 = k * c1 + random.choice([1, 2, -1, -2])
        else:
            a2, b2, c2 = k * a1, k * b1, k * c1
        v = (a1, b1, c1, a2, b2, c2, kieu)
        if v not in gt:
            gt.append(v)

    cauTN = ""
    for a1, b1, c1, a2, b2, c2, kieu in gt:
        ten = {"cat": "Intersecting", "song_song": "Parallel",
               "trung": "Coincident"}[kieu]
        dung = ten
        nhieu = [_ml(1 if t in ("Perpendicular", "Perpendicular") else (9 if kieu == "cat" else 2), t, True) for t in ("Intersecting", "Parallel", "Coincident",
                             "Perpendicular") if t != ten]
        dinh_thuc = a1 * b2 - a2 * b1
        debai = ("Determine the relative position of the two lines $d_1: %s$ and $d_2: %s$."
                 % (_pt_duong_thang(a1, b1, c1), _pt_duong_thang(a2, b2, c2)))
        if kieu == "cat":
            ly_do = (r"$a_1b_2 - a_2b_1 = %s - %s = %d \ne 0$, so the two normal vectors are \textbf{not parallel}: the two lines intersect."
                     % (_tich7(a1, b2), _tich7(a2, b1), dinh_thuc))
        elif kieu == "song_song":
            ly_do = (r"$\dfrac{%d}{%d} = \dfrac{%d}{%d}$ but $\dfrac{%d}{%d}$ differs from that ratio, so the two lines are \textbf{parallel}." % (a2, a1, b2, b1, c2, c1))
        else:
            ly_do = (r"$\dfrac{%d}{%d} = \dfrac{%d}{%d} = \dfrac{%d}{%d}$, so the two equations are \textbf{proportional}: they describe the same line." % (a2, a1, b2, b1, c2, c1))
        giai = ("Compare the two sets of coefficients $\\left(a_1;\\ b_1;\\ c_1\\right)$ and $\\left(a_2;\\ b_2;\\ c_2\\right)$.\\\\\n" + ly_do)
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C7_B20_TH110_MC_A_01(socau, dang=1):
    r"""Tính khoảng cách từ một điểm đến một đường thẳng.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.

    Vectơ pháp tuyến lấy từ bộ ba Pytago nên mẫu $\sqrt{a^2+b^2}$ là số
    nguyên, khoảng cách ra số thập phân hữu hạn.
    """
    gt = []
    while len(gt) < socau:
        a, b, n = random.choice(PYTAGO7)
        if random.choice([True, False]):
            a = -a
        c = random.randint(-9, 9)
        x0 = random.randint(-5, 5)
        y0 = random.randint(-5, 5)
        tu = abs(a * x0 + b * y0 + c)
        # khoảng cách phải viết đúng bằng số thập phân hữu hạn, không làm tròn (29/12/2026)
        if tu == 0 or tu * 100 % n:
            continue
        v = (a, b, n, c, x0, y0)
        if v not in gt:
            gt.append(v)

    cauTN = ""
    for a, b, n, c, x0, y0 in gt:
        tu = abs(a * x0 + b * y0 + c)
        d = tu / float(n)
        dung = r"$%s$" % _xx7(d)
        nhieu = [r"$%s$" % x for x in _ba_nhieu7(
            _xx7(d), [_ml(1, _xx7(tu)), _ml(2, _xx7(tu / (n * n))), _xx7(d * n),
                      _ml((4,0)[a*x0+b*y0+c>0], _xx7(a * x0 + b * y0 + c))],
            buoc=lambda t: _xx7(d + t / 2.0))]
        debai = (r"Find the distance from the point $M%s$ to the line $\Delta: %s$." % (_toado7(x0, y0),
                                     _pt_duong_thang(a, b, c)))
        giai = ("The distance formula from $M\\left(x_0;\\ y_0\\right)$ to $\\Delta: ax + by + c = 0$:\\\\\n$d\\left(M;\\ \\Delta\\right) = \\dfrac{\\left|ax_0 + by_0 + c\\right|}{\\sqrt{a^2 + b^2}}$.\\\\\nNumerator: $\\left|%s + %s %s %d\\right| = \\left|%d\\right| = %d$."
                % (_tich7(a, x0), _tich7(b, y0),
                   "+" if c >= 0 else "-", abs(c),
                   a * x0 + b * y0 + c, tu) +
                "\\\\\nDenominator: $\\sqrt{%s^2 + %s^2} = \\sqrt{%d} = %d$."
                % (_so7(a), _so7(b), a * a + b * b, n) +
                "\\\\\nHence $d = \\dfrac{%d}{%d} = %s$." % (tu, n, _xx7(d)) +
                "\\\\\nNote that the numerator has an \\textbf{absolute value}, so the distance is always nonnegative.")
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C7_B20_TH110_SA_A_01(socau):
    r"""Khoảng cách từ điểm đến đường thẳng - trả lời ngắn.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        a, b, n = random.choice(PYTAGO7)
        if random.choice([True, False]):
            a = -a
        c = random.randint(-9, 9)
        x0 = random.randint(-5, 5)
        y0 = random.randint(-5, 5)
        tu = abs(a * x0 + b * y0 + c)
        if tu == 0:
            continue
        d = tu / float(n)
        if abs(d * 100 - round(d * 100)) > 1e-9:
            continue
        v = (a, b, n, c, x0, y0)
        if v not in gt:
            gt.append(v)

    cau = ""
    for a, b, n, c, x0, y0 in gt:
        tu = abs(a * x0 + b * y0 + c)
        d = tu / float(n)
        debai = (r"Find the distance from the point $M%s$ to the line $\Delta: %s$." % (_toado7(x0, y0),
                                     _pt_duong_thang(a, b, c)))
        giai = (r"$d = \dfrac{\left|%s + %s %s %d\right|}"
                r"{\sqrt{%s^2 + %s^2}} = \dfrac{%d}{%d} = %s$."
                % (_tich7(a, x0), _tich7(b, y0),
                   "+" if c >= 0 else "-", abs(c),
                   _so7(a), _so7(b), tu, n, _xx7(d)))
        nhieu = _ba_nhieu7(_xx7(d), [_ml(1, _xx7(tu)), _ml(2, _xx7(tu / (n * n))),
                                     _xx7(d * n)],
                           buoc=lambda t: _xx7(d + t / 2.0))
        cau += MC_SA_answer_text(debai, _xx7(d), nhieu, giai, 0, 0, 2)
    return cau


# Các cặp vectơ pháp tuyến cho góc ĐẸP giữa hai đường thẳng.
# Với vectơ pháp tuyến NGUYÊN, góc 30 và 60 độ không dựng được
# (cần b^2 = 3a^2, vô nghiệm nguyên), nên chỉ dùng 0, 45, 90 độ.
# Giá trị cos CHÍNH XÁC của các góc dùng trong CAP_GOC7 (không dùng
# số thập phân gần đúng trong lời giải).
COS_GOC7 = {0: "1", 45: r"\dfrac{\sqrt{2}}{2}", 90: "0"}

CAP_GOC7 = [
    ((1, 0), (1, 1), 45), ((1, 0), (1, -1), 45),
    ((0, 1), (1, 1), 45), ((0, 1), (1, -1), 45),
    ((1, 2), (2, -1), 90), ((3, 4), (4, -3), 90),
    ((1, 0), (0, 1), 90), ((2, 3), (3, -2), 90),
    ((1, 2), (2, 4), 0), ((3, 1), (6, 2), 0),
]


def L10_C7_B20_TH111_MC_A_01(socau, dang=1):
    r"""Tính góc giữa hai đường thẳng.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        i = random.randrange(len(CAP_GOC7))
        c1 = random.randint(-6, 6)
        c2 = random.randint(-6, 6)
        v = (i, c1, c2)
        if v not in gt:
            gt.append(v)

    cauTN = ""
    for i, c1, c2 in gt:
        (a1, b1), (a2, b2), goc = CAP_GOC7[i]
        tich = a1 * a2 + b1 * b2
        n1 = math.sqrt(a1 * a1 + b1 * b1)
        n2 = math.sqrt(a2 * a2 + b2 * b2)
        dung = r"$%d^{\circ}$" % goc
        nhieu = [_ml(89, r"$%d^{\circ}$" % g, True) for g in (0, 30, 45, 60, 90)
                 if g != goc]
        random.shuffle(nhieu)
        debai = ("Find the angle between the two lines $d_1: %s$ and $d_2: %s$."
                 % (_pt_duong_thang(a1, b1, c1),
                    _pt_duong_thang(a2, b2, c2)))
        giai = (r"The angle between two lines is computed from the two normal vectors $\overrightarrow{n_1} = %s$, $\overrightarrow{n_2} = %s$:"
                % (_toado7(a1, b1), _toado7(a2, b2)) +
                "\\\\\n$\\cos\\varphi = \\dfrac{\\left|\\overrightarrow{n_1}\\cdot\\overrightarrow{n_2}\\right|}{\\left|\\overrightarrow{n_1}\\right|\\cdot\\left|\\overrightarrow{n_2}\\right|}$.\\\\\nNumerator: $\\left|%s + %s\\right| = %d$."
                % (_tich7(a1, a2), _tich7(b1, b2), abs(tich)) +
                "\\\\\nDenominator: $\\sqrt{%d}\\cdot\\sqrt{%d} = %s$."
                % (a1 * a1 + b1 * b1, a2 * a2 + b2 * b2,
                   _can7((a1 * a1 + b1 * b1) * (a2 * a2 + b2 * b2))) +
                "\\\\\n$\\cos\\varphi = %s$, so $\\varphi = %d^{\\circ}$."
                % (COS_GOC7[goc], goc) +
                "\\\\\nNote that there is an \\textbf{absolute value} in the numerator, so the angle between two lines always lies in $\\left[0^{\\circ};\\ 90^{\\circ}\\right]$.")
        cauTN += MC_SA_answer_text(debai, dung, nhieu[:4], giai, 0, 0, dang)
    return cauTN


def L10_C7_B20_TH111_SA_A_01(socau):
    r"""Số đo góc giữa hai đường thẳng - trả lời ngắn (đơn vị độ).

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        i = random.randrange(len(CAP_GOC7))
        c1 = random.randint(-6, 6)
        c2 = random.randint(-6, 6)
        v = (i, c1, c2)
        if v not in gt:
            gt.append(v)

    cau = ""
    for i, c1, c2 in gt:
        (a1, b1), (a2, b2), goc = CAP_GOC7[i]
        tich = a1 * a2 + b1 * b2
        n1 = math.sqrt(a1 * a1 + b1 * b1)
        n2 = math.sqrt(a2 * a2 + b2 * b2)
        debai = ("Find the measure of the angle between the two lines $d_1: %s$ and $d_2: %s$ (in degrees, write only the number)."
                 % (_pt_duong_thang(a1, b1, c1),
                    _pt_duong_thang(a2, b2, c2)))
        giai = (r"$\cos\varphi = \dfrac{\left|%s + %s\right|}"
                r"{\sqrt{%d}\cdot\sqrt{%d}} = %s$."
                % (_tich7(a1, a2), _tich7(b1, b2),
                   a1 * a1 + b1 * b1, a2 * a2 + b2 * b2, COS_GOC7[goc]) +
                "\\\\\nHence $\\varphi = %d^{\\circ}$." % goc)
        nhieu = _ba_nhieu7(goc, [_ml(89, g, True) for g in (0, 30, 45, 60, 90) if g != goc],
                           buoc=lambda t: goc + 10 * t)
        cau += MC_SA_answer_const(debai, goc, nhieu, giai, 0, 0, 2)
    return cau


def L10_C7_B20_VD109_MC_A_01(socau, dang=1):
    r"""Tìm tham số để hai đường thẳng song song hoặc vuông góc.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        a1 = random.choice([1, 2, 3, -2])
        b1 = random.choice([1, 2, 3, -3])
        c1 = random.randint(-6, 6)
        c2 = random.randint(-6, 6)
        kieu = random.choice(["song_song", "vuong_goc"])
        # vuông góc thì m = -b1^2/a1 phải NGUYÊN, nếu không thì bỏ bộ số
        if kieu == "vuong_goc" and (b1 * b1) % a1 != 0:
            continue
        # song song: c2 phải KHÁC c1, nếu bằng thì hai đường TRÙNG nhau
        if kieu == "song_song" and c2 == c1:
            continue
        v = (a1, b1, c1, c2, kieu)
        if v not in gt:
            gt.append(v)

    cauTN = ""
    for a1, b1, c1, c2, kieu in gt:
        if kieu == "song_song":
            # d2: a1 x + m y + c2 = 0 song song d1  =>  m = b1
            m = b1
            dk = (r"Two lines are parallel when their normal vectors are \textbf{parallel}: $\dfrac{a_2}{a_1} = \dfrac{b_2}{b_1}$.")
            tinh = (r"$\dfrac{a_2}{a_1} = \dfrac{%d}{%d} = 1$, so $\dfrac{m}{%d} = 1$, which gives $m = %d$."
                    % (a1, a1, b1, m) +
                    "\\\\\nCheck the constant terms: $%d \\ne %d$, so the two lines are \\textbf{parallel} and not coincident." % (c2, c1))
            mo_ta = "parallel to"
        else:
            # d2: m x + b1' y + c2 = 0 vuong goc d1: a1 x + b1 y + c1 = 0
            # n1 . n2 = 0  =>  a1*m + b1*b1 = 0  =>  m = -b1^2/a1
            m = -(b1 * b1) // a1
            dk = (r"Two lines are perpendicular when their normal vectors are \textbf{perpendicular}: $\overrightarrow{n_1}\cdot\overrightarrow{n_2} = 0$.")
            tinh = (r"$%s + %s = 0 \Rightarrow %s = %d \Rightarrow m = %d$."
                    % (_don_thuc7(a1, "m"), _tich7(b1, b1),
                       _don_thuc7(a1, "m"), -(b1 * b1), m))
            mo_ta = "perpendicular to"

        dung = r"$m = %d$" % m
        nhieu = [r"$m = %d$" % x for x in _ba_nhieu7(
            m, [_ml(80, -m), m + 1, m - 1, _ml(6, a1)], buoc=lambda t: m + 2 * t)]
        if kieu == "song_song":
            d2 = r"%s + my %s %d = 0" % (_don_thuc7(a1, "x"),
                                         "+" if c2 >= 0 else "-", abs(c2))
        else:
            d2 = r"mx %s %s %d = 0" % (_don_thuc7(b1, "y", False),
                                       "+" if c2 >= 0 else "-", abs(c2))
        debai = ("Find $m$ such that the line $d_2: %s$ is %s the line $d_1: %s$." % (d2, mo_ta, _pt_duong_thang(a1, b1, c1)))
        giai = (r"$\overrightarrow{n_1} = %s$." % _toado7(a1, b1) +
                "\\\\\n" + dk + "\\\\\n" + tinh)
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C7_B20_VD109_SA_A_01(socau):
    r"""Giá trị tham số thoả điều kiện - trả lời ngắn.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        a1 = random.choice([1, 2, 3])
        b1 = random.choice([1, 2, 3, 4, 6])
        if (b1 * b1) % a1 != 0:
            continue
        c1 = random.randint(-6, 6)
        c2 = random.randint(-6, 6)
        v = (a1, b1, c1, c2)
        if v not in gt:
            gt.append(v)

    cau = ""
    for a1, b1, c1, c2 in gt:
        m = -(b1 * b1) // a1
        debai = ("Find $m$ such that the line $d_2: mx %s %s %d = 0$ is perpendicular to the line $d_1: %s$."
                 % (_don_thuc7(b1, "y", False),
                    "+" if c2 >= 0 else "-", abs(c2),
                    _pt_duong_thang(a1, b1, c1)))
        giai = (r"$\overrightarrow{n_1} = %s$, $\overrightarrow{n_2} = "
                r"\left(m;\ %d\right)$." % (_toado7(a1, b1), b1) +
                "\\\\\nTwo lines are perpendicular when $\\overrightarrow{n_1}\\cdot\\overrightarrow{n_2} = 0$:\\\\\n$%s + %s = 0 \\Rightarrow m = %d$."
                % (_don_thuc7(a1, "m"), _tich7(b1, b1), m))
        nhieu = _ba_nhieu7(m, [_ml(80, -m), _ml(6, a1), _ml(6, b1)], buoc=lambda t: m + 2 * t)
        cau += MC_SA_answer_const(debai, m, nhieu, giai, 0, 0, 2)
    return cau


# =====================================================================
# BÀI 21. ĐƯỜNG TRÒN TRONG MẶT PHẲNG TOẠ ĐỘ
# =====================================================================

def _pt_duong_tron(a, b, R):
    r"""Viết $(x-a)^2 + (y-b)^2 = R^2$."""
    px = ("x" if a == 0 else
          (r"\left(x %s %d\right)" % ("-" if a > 0 else "+", abs(a))))
    py = ("y" if b == 0 else
          (r"\left(y %s %d\right)" % ("-" if b > 0 else "+", abs(b))))
    return r"%s^2 + %s^2 = %d" % (px, py, R * R)


def L10_C7_B21_TH112_MC_A_01(socau, dang=1):
    r"""Lập phương trình đường tròn khi biết tâm và bán kính.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        a = random.randint(-5, 5)
        b = random.randint(-5, 5)
        R = random.randint(2, 8)
        if (a, b, R) not in gt:
            gt.append((a, b, R))

    cauTN = ""
    for a, b, R in gt:
        dung = r"$%s$" % _pt_duong_tron(a, b, R)
        nhieu = _ba_nhieu7(
            dung,
            [_ml(1, r"$%s$" % _pt_duong_tron(-a, -b, R)),
             r"$%s$" % _pt_duong_tron(a, b, R + 1),
             _ml(3, r"$%s$" % _pt_duong_tron(b, a, R)),
             _ml(2, "$%s$" % _tron7(a, b, R))],
            buoc=lambda t: r"$%s$" % _pt_duong_tron(a, b, R + 1 + t))
        debai = ("Write the equation of the circle with center $I%s$ and radius $R = %d$." % (_toado7(a, b), R))
        giai = ("The circle with center $I\\left(a;\\ b\\right)$ and radius $R$ has equation\\\\\n$\\left(x - a\\right)^2 + \\left(y - b\\right)^2 = R^2$.\\\\\nSubstituting $a = %d$, $b = %d$, $R = %d$:" % (a, b, R) +
                "\\\\\n"
                r"$%s$." % _pt_duong_tron(a, b, R) +
                "\\\\\nNote that the right-hand side is $R^2 = %d$, not $R = %d$; and inside the parentheses we have $x - a$, so the sign is \\textbf{opposite} to that of the center's coordinate." % (R * R, R))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C7_B21_TH115_MC_A_01(socau, dang=1):
    r"""Xác định tâm và bán kính từ phương trình đường tròn.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.

    Dùng dạng khai triển $x^2+y^2-2ax-2by+c=0$ để học sinh phải đưa về
    dạng chính tắc, đúng mức Thông hiểu.
    """
    gt = []
    while len(gt) < socau:
        a = random.randint(-5, 5)
        b = random.randint(-5, 5)
        R = random.randint(2, 7)
        if (a, b, R) not in gt:
            gt.append((a, b, R))

    cauTN = ""
    for a, b, R in gt:
        c = a * a + b * b - R * R
        dung = r"$I%s$, $R = %d$" % (_toado7(a, b), R)
        nhieu = _ba_nhieu7(
            dung,
            [_ml(1, r"$I%s$, $R = %d$" % (_toado7(-a, -b), R)),
             _ml(2, r"$I%s$, $R = %d$" % (_toado7(a, b), R * R)),
             _ml(3, r"$I%s$, $R = %d$" % (_toado7(2 * a, 2 * b), R)),
             r"$I%s$, $R = %d$" % (_toado7(a, b), R + 1)],
            buoc=lambda t: r"$I%s$, $R = %d$" % (_toado7(a, b), R + 1 + t))
        ve_trai = _tron_khai_trien(a, b, c)
        debai = ("Find the center $I$ and the radius $R$ of the circle $%s$." % ve_trai)
        giai = ("An equation of the form $x^2 + y^2 - 2ax - 2by + c = 0$ is a circle with center $I\\left(a;\\ b\\right)$ and radius $R = \\sqrt{a^2 + b^2 - c}$ (when the expression under the root is positive).\\\\\nComparing coefficients: $-2a = %d \\Rightarrow a = %d$; $-2b = %d \\Rightarrow b = %d$; $c = %d$."
                % (-2 * a, a, -2 * b, b, c) +
                "\\\\\n"
                r"$R = \sqrt{%s^2 + %s^2 - %s} = \sqrt{%d} = %d$."
                % (_so7(a), _so7(b), _so7(c), R * R, R) +
                "\\\\\nHence $I%s$ and $R = %d$." % (_toado7(a, b), R))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C7_B21_TH115_SA_A_01(socau):
    r"""Bán kính của đường tròn cho trước - trả lời ngắn.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        a = random.randint(-5, 5)
        b = random.randint(-5, 5)
        R = random.randint(2, 9)
        if (a, b, R) not in gt:
            gt.append((a, b, R))

    cau = ""
    for a, b, R in gt:
        c = a * a + b * b - R * R
        ve_trai = _tron_khai_trien(a, b, c)
        debai = ("Find the radius of the circle $%s$." % ve_trai)
        giai = ("Comparing with $x^2 + y^2 - 2ax - 2by + c = 0$ gives $a = %d$, $b = %d$, $c = %d$." % (a, b, c) +
                "\\\\\n"
                r"$R = \sqrt{a^2 + b^2 - c} = \sqrt{%d + %d - %s} "
                r"= \sqrt{%d} = %d$."
                % (a * a, b * b, _so7(c), R * R, R))
        nhieu = _ba_nhieu7(R, [_ml(2, R * R), _ml(8, abs(a)), _ml(8, abs(b)), R + 1],
                           buoc=lambda t: R + 2 * t)
        cau += MC_SA_answer_const(debai, R, nhieu, giai, 0, 0, 2)
    return cau


def L10_C7_B21_TH116_MC_A_01(socau, dang=1):
    r"""Lập phương trình tiếp tuyến tại một điểm của đường tròn.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        a = random.randint(-4, 4)
        b = random.randint(-4, 4)
        u, v, R = random.choice(PYTAGO7)
        if random.choice([True, False]):
            u = -u
        if random.choice([True, False]):
            v = -v
        w = (a, b, u, v, R)
        if w not in gt:
            gt.append(w)

    cauTN = ""
    for a, b, u, v, R in gt:
        xm, ym = a + u, b + v          # điểm M trên đường tròn
        # tiếp tuyến tại M: pháp tuyến là IM = (u; v); rút gọn và chuẩn
        # hoá dấu để phương trình không bắt đầu bằng dấu trừ
        pn, qn, cn = _rut_gon7(u, v, -(u * xm + v * ym))
        dung = r"$%s$" % _pt_duong_thang(pn, qn, cn)
        nhieu = _ba_nhieu7(
            dung,
            [_ml(80, r"$%s$" % _pt_duong_thang(pn, qn, -cn)),
             _ml(1, r"$%s$" % _pt_duong_thang(-qn, pn, -(-qn * xm + pn * ym))),
             _ml(2, r"$%s$" % _pt_duong_thang(pn, qn, -(pn * a + qn * b))),
             _ml(3, r"$%s$" % _pt_duong_thang(qn, pn, cn))],
            buoc=lambda t: r"$%s$" % _pt_duong_thang(pn, qn, cn + t))
        debai = (r"Given the circle $\left(C\right): %s$ and the point $M%s$ on $\left(C\right)$. Write the equation of the tangent line to $\left(C\right)$ at $M$."
                 % (_pt_duong_tron(a, b, R), _toado7(xm, ym)))
        giai = ("The center of the circle is $I%s$." % _toado7(a, b) +
                "\\\\\nThe tangent at $M$ is \\textbf{perpendicular} to the radius $IM$, so it has $\\overrightarrow{IM} = %s$ (or a parallel vector) as a normal vector; choose $%s$ for simplicity."
                % (_toado7(u, v), _toado7(pn, qn)) +
                "\\\\\nThe tangent passes through $M%s$ with normal vector $%s$:"
                % (_toado7(xm, ym), _toado7(pn, qn)) +
                "\\\\\n"
                r"$%s \Leftrightarrow %s$."
                % (_khai_trien7(pn, qn, xm, ym),
                   _pt_duong_thang(pn, qn, cn)) +
                "\\\\\nCheck: the distance from $I%s$ to this line is $\\dfrac{\\left|%d\\right|}{%s} = %d = R$."
                % (_toado7(a, b), abs(pn * a + qn * b + cn),
                   _can7(pn * pn + qn * qn), R))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def _tron_khai_trien(a, b, c):
    r"""Viết $x^2+y^2-2ax-2by+c = 0$, bỏ hẳn hạng tử có hệ số 0."""
    ve = "x^2 + y^2"
    ve += _don_thuc7(-2 * a, "x", False) and \
        (" " + _don_thuc7(-2 * a, "x", False))
    ve += _don_thuc7(-2 * b, "y", False) and \
        (" " + _don_thuc7(-2 * b, "y", False))
    if c:
        ve += " %s %d" % ("+" if c > 0 else "-", abs(c))
    return ve + " = 0"


def _ba_diem_duong_tron(lan_thu=300):
    """Ba điểm nằm trên một đường tròn có tâm và bán kính NGUYÊN."""
    for _ in range(lan_thu):
        a = random.randint(-4, 4)
        b = random.randint(-4, 4)
        R = random.choice([5, 10, 13, 17])
        # các vectơ độ dài R từ bộ ba Pytago
        cap = [(u, v) for u, v, n in PYTAGO7 if n == R]
        cap = cap + [(-u, v) for u, v in cap] + [(u, -v) for u, v in cap] \
            + [(-u, -v) for u, v in cap] + [(R, 0), (-R, 0), (0, R), (0, -R)]
        cap = list({c for c in cap})
        if len(cap) < 3:
            continue
        ba = random.sample(cap, 3)
        diem = [(a + u, b + v) for u, v in ba]
        # ba điểm không thẳng hàng
        (x1, y1), (x2, y2), (x3, y3) = diem
        if (x2 - x1) * (y3 - y1) - (y2 - y1) * (x3 - x1) == 0:
            continue
        return a, b, R, diem
    return None


def L10_C7_B21_VD113_MC_A_01(socau, dang=1):
    r"""Lập phương trình đường tròn đi qua ba điểm.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    thu = 0
    while len(gt) < socau and thu < 60:
        thu += 1
        v = _ba_diem_duong_tron()
        if v is None:
            continue
        a, b, R, diem = v
        w = (a, b, R, tuple(diem))
        if w not in gt:
            gt.append(w)

    cauTN = ""
    for a, b, R, diem in gt:
        diem = list(diem)
        dung = r"$%s$" % _pt_duong_tron(a, b, R)
        nhieu = _ba_nhieu7(
            dung,
            [_ml(1, r"$%s$" % _pt_duong_tron(-a, -b, R)),
             r"$%s$" % _pt_duong_tron(a, b, R + 1),
             _ml(4, r"$%s$" % _pt_duong_tron(b, a, R)),
             r"$%s$" % _pt_duong_tron(a + 1, b, R)],
            buoc=lambda t: r"$%s$" % _pt_duong_tron(a, b, R + 1 + t))
        ten = "ABC"
        mo_ta = ", ".join("$%s%s$" % (ten[i], _toado7(*diem[i]))
                          for i in range(3))
        debai = ("Write the equation of the circle passing through the three points %s." % mo_ta)
        giai = ("Let the circle be $x^2 + y^2 - 2ax - 2by + c = 0$. Substituting the coordinates of the three points gives a system of three linear equations in $a$, $b$, $c$.\\\\\nSolving the system gives $a = %d$, $b = %d$, $c = %d$."
                % (a, b, a * a + b * b - R * R) +
                "\\\\\nCenter $I%s$, radius $R = \\sqrt{a^2 + b^2 - c} = %d$."
                % (_toado7(a, b), R) +
                "\\\\\nCheck each point: the distance from $I$ to each point equals $%d$." % R +
                "\\\\\nHence the circle is $%s$." % _pt_duong_tron(a, b, R))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C7_B21_VD113_TL_A_01(socau, dong=1):
    r"""Tự luận: viết phương trình đường tròn ngoại tiếp tam giác.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    thu = 0
    while len(gt) < socau and thu < 60:
        thu += 1
        v = _ba_diem_duong_tron()
        if v is None:
            continue
        a, b, R, diem = v
        w = (a, b, R, tuple(diem))
        if w not in gt:
            gt.append(w)

    cauTN = ""
    for a, b, R, diem in gt:
        diem = list(diem)
        c = a * a + b * b - R * R
        (x1, y1), (x2, y2), (x3, y3) = diem

        debai = ("In the coordinate plane $Oxy$, given triangle $ABC$ with $A%s$, $B%s$, $C%s$."
                 % (_toado7(x1, y1), _toado7(x2, y2), _toado7(x3, y3)))

        hoi_a = ("Let the circumscribed circle of the triangle have equation $x^2 + y^2 - 2ax - 2by + c = 0$. Find the coordinates of its center $I$.")
        giai_a = ("Substitute the coordinates of the three points in turn into the equation:\\\\\n$%d - 2a\\cdot %s - 2b\\cdot %s + c = 0$;"
                  % (x1 * x1 + y1 * y1, _so7(x1), _so7(y1)) +
                  "\\\\\n"
                  r"$%d - 2a\cdot %s - 2b\cdot %s + c = 0$;"
                  % (x2 * x2 + y2 * y2, _so7(x2), _so7(y2)) +
                  "\\\\\n"
                  r"$%d - 2a\cdot %s - 2b\cdot %s + c = 0$."
                  % (x3 * x3 + y3 * y3, _so7(x3), _so7(y3)) +
                  "\\\\\nSubtract the equations in pairs to eliminate $c$, then solve the remaining system of two linear equations: $a = %d$, $b = %d$, $c = %d$."
                  % (a, b, c) +
                  "\\\\\nHence the center is $I%s$." % _toado7(a, b))

        hoi_b = "Find the radius $R$ of the circumscribed circle of the triangle."
        giai_b = (r"$R = \sqrt{a^2 + b^2 - c} = \sqrt{%d + %d - %s} = "
                  r"\sqrt{%d} = %d$."
                  % (a * a, b * b, _so7(c), R * R, R) +
                  "\\\\\nAlternatively: $R = IA = \\sqrt{%d + %d} = %d$."
                  % ((x1 - a) ** 2, (y1 - b) ** 2, R))

        hoi_c = "Write the equation of the circumscribed circle of triangle $ABC$."
        giai_c = (r"$%s$." % _pt_duong_tron(a, b, R) +
                  "\\\\\nCheck: $IA = IB = IC = %d$, so $I$ is indeed the circumcenter." % R)

        ds_abcd = [(hoi_a, r"I\left(%d;\ %d\right)" % (a, b), giai_a),
                   (hoi_b, r"R = %d" % R, giai_b),
                   (hoi_c, _pt_duong_tron(a, b, R), giai_c)]
        cauTN += TL_answer_text(debai, ds_abcd, 0, 0, dong)
    return cauTN


def L10_C7_B21_VD114_MC_A_01(socau, dang=1):
    r"""Lập phương trình đường tròn từ điều kiện không trực tiếp.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.

    Đường tròn có tâm cho trước và TIẾP XÚC một đường thẳng: bán kính
    chính là khoảng cách từ tâm tới đường thẳng.
    """
    gt = []
    while len(gt) < socau:
        a = random.randint(-4, 4)
        b = random.randint(-4, 4)
        u, v, n = random.choice(PYTAGO7)
        R = random.randint(2, 6)
        # chọn c để khoảng cách từ I tới đường thẳng đúng bằng R
        c = R * n - (u * a + v * b)
        w = (a, b, u, v, n, R, c)
        if w not in gt:
            gt.append(w)

    cauTN = ""
    for a, b, u, v, n, R, c in gt:
        dung = r"$%s$" % _pt_duong_tron(a, b, R)
        # tâm O thì (-a; -b) trùng đáp án nên phải lọc trùng (29/12/2026)
        nhieu = _nhieu_tron7((a, b, R * R), [_ml(1, (-a, -b, R * R)), _ml(2, (a, b, R)), (a, b, (R + 1) ** 2), _ml(8, (a, b, 2 * R))])
        debai = (r"Write the equation of the circle with center $I%s$ that is tangent to the line $\Delta: %s$."
                 % (_toado7(a, b), _pt_duong_thang(u, v, c)))
        giai = ("A circle is tangent to $\\Delta$ means the distance from the center to $\\Delta$ \\textbf{equals} the radius.\\\\\n$R = d\\left(I;\\ \\Delta\\right) = \\dfrac{\\left|%s + %s %s %d\\right|}{\\sqrt{%s^2 + %s^2}}$"
                % (_tich7(u, a), _tich7(v, b),
                   "+" if c >= 0 else "-", abs(c), _so7(u), _so7(v)) +
                "\\\\\n"
                r"$= \dfrac{%d}{%d} = %d$."
                % (abs(u * a + v * b + c), n, R) +
                "\\\\\nHence the circle is $%s$." % _pt_duong_tron(a, b, R))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C7_B21_VD114_SA_A_01(socau):
    r"""Bán kính đường tròn thoả điều kiện - trả lời ngắn.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        a = random.randint(-4, 4)
        b = random.randint(-4, 4)
        u, v, n = random.choice(PYTAGO7)
        R = random.randint(2, 8)
        c = R * n - (u * a + v * b)
        w = (a, b, u, v, n, R, c)
        if w not in gt:
            gt.append(w)

    cau = ""
    for a, b, u, v, n, R, c in gt:
        debai = (r"A circle has center $I%s$ and is tangent to the line $\Delta: %s$. Find the radius of the circle."
                 % (_toado7(a, b), _pt_duong_thang(u, v, c)))
        giai = ("Tangent means $R = d\\left(I;\\ \\Delta\\right)$:\\\\\n$R = \\dfrac{\\left|%s + %s %s %d\\right|}{\\sqrt{%s^2 + %s^2}} = \\dfrac{%d}{%d} = %d$."
                % (_tich7(u, a), _tich7(v, b),
                   "+" if c >= 0 else "-", abs(c), _so7(u), _so7(v),
                   abs(u * a + v * b + c), n, R))
        nhieu = _ba_nhieu7(R, [_ml(9, R * R), _ml(7, n), _ml(7, abs(u * a + v * b + c))],
                           buoc=lambda t: R + 2 * t)
        cau += MC_SA_answer_const(debai, R, nhieu, giai, 0, 0, 2)
    return cau


def L10_C7_B21_VD117_MC_A_01(socau, dang=1):
    r"""Bài toán thực tiễn: đường bay dạng đường tròn.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        a = random.randint(-3, 3)
        b = random.randint(-3, 3)
        R = random.choice([5, 10, 13])
        cap = [(u, v) for u, v, n in PYTAGO7 if n == R]
        if not cap:
            continue
        u, v = random.choice(cap)
        w = (a, b, R, u, v)
        if w not in gt:
            gt.append(w)

    cauTN = ""
    for a, b, R, u, v in gt:
        xm, ym = a + u, b + v
        dung = r"$%s$" % _pt_duong_tron(a, b, R)
        nhieu = _ba_nhieu7(
            dung,
            [_ml(1, r"$%s$" % _pt_duong_tron(xm, ym, R)),
             r"$%s$" % _pt_duong_tron(a, b, R + 1),
             _ml(80, r"$%s$" % _pt_duong_tron(-a, -b, R)),
             _ml(8, r"$%s$" % _pt_duong_tron(a, b, R * 2))],
            buoc=lambda t: r"$%s$" % _pt_duong_tron(a, b, R + 1 + t))
        debai = ("A model plane flies along a circle with center $I%s$ in the coordinate plane $Oxy$ (the unit on each axis is the meter). At a certain moment, the plane is at the point $M%s$. The equation of the flight path of the plane is"
                 % (_toado7(a, b), _toado7(xm, ym)))
        giai = ("The flight path is the circle with center $I$ and radius $R = IM$.\\\\\n$\\overrightarrow{IM} = %s$, so $R = \\sqrt{%d^2 + %d^2} = \\sqrt{%d} = %d$."
                % (_toado7(u, v), u, v, u * u + v * v, R) +
                "\\\\\nHence the flight path has equation $%s$." % _pt_duong_tron(a, b, R) +
                "\\\\\nNote that the center of the circle is $I$, not the position $M$ of the plane.")
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C7_B21_VD117_TL_A_01(socau, dong=1):
    r"""Tự luận: bài toán thực tiễn về đường tròn.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        a = random.randint(-3, 3)
        b = random.randint(-3, 3)
        R = random.choice([5, 10, 13])
        cap = [(u, v) for u, v, n in PYTAGO7 if n == R]
        if not cap:
            continue
        u, v = random.choice(cap)
        w = (a, b, R, u, v)
        if w not in gt:
            gt.append(w)

    cauTN = ""
    for a, b, R, u, v in gt:
        xm, ym = a + u, b + v
        c = -(u * xm + v * ym)

        debai = ("A transmitter station at $I%s$ has a coverage radius $R$ (in kilometers). The point $M%s$ lies exactly on the boundary of the coverage area."
                 % (_toado7(a, b), _toado7(xm, ym)))

        hoi_a = "Find the coverage radius $R$."
        giai_a = ("$M$ lies on the boundary, so $R = IM$.\\\\\n$\\overrightarrow{IM} = %s$, so $R = \\sqrt{%d^2 + %d^2} = %d$ (km)."
                  % (_toado7(u, v), u, v, R))

        hoi_b = r"Write the equation of the circle that forms the boundary of the coverage area."
        giai_b = ("The circle with center $I%s$ and radius $R = %d$:"
                  % (_toado7(a, b), R) +
                  "\\\\\n"
                  r"$%s$." % _pt_duong_tron(a, b, R))

        # điểm N ở trong vùng phủ sóng
        xn, yn = a + u // 2, b + v // 2
        p_in, q_in = xn - a, yn - b
        s_in = p_in * p_in + q_in * q_in
        hoi_c = ("Does the point $N%s$ lie within the coverage area? Explain."
                 % _toado7(xn, yn))
        giai_c = ("Compare $IN$ with $R$ by comparing SQUARES, so there is no need to compute a root:\\\\\n$IN^2 = %s^2 + %s^2 = %d$ and $R^2 = %d$."
                  % (_so7(p_in), _so7(q_in), s_in, R * R) +
                  "\\\\\nSince $%d < %d$, we have $IN < R$: the point $N$ \\textbf{lies inside} the coverage area." % (s_in, R * R))

        ds_abcd = [(hoi_a, r"R = %d\ \text{km}" % R, giai_a),
                   (hoi_b, _pt_duong_tron(a, b, R), giai_b),
                   (hoi_c, r"\text{Yes}", giai_c)]
        cauTN += TL_answer_text(debai, ds_abcd, 0, 0, dong)
    return cauTN


# =====================================================================
# BÀI 22. BA ĐƯỜNG CONIC
# =====================================================================

def L10_C7_B22_NB118_MC_A_01(socau, dang=1):
    r"""Nhận ra elip, hypebol, parabol bằng hình học.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    MO_TA = [
        ("ellipse", r"The set of points $M$ for which the \textbf{sum} of the distances to two fixed points $F_1$, $F_2$ equals a constant greater than $F_1F_2$",
         "A constant sum $MF_1 + MF_2$ is characteristic of an ellipse."),
        ("hyperbola", r"The set of points $M$ for which the \textbf{absolute value of the difference} of the distances to two fixed points $F_1$, $F_2$ equals a constant less than $F_1F_2$",
         r"A constant difference $\left|MF_1 - MF_2\right|$ is characteristic of a hyperbola."),
        ("parabola", r"The set of points $M$ that are \textbf{equidistant} from a fixed point $F$ and a fixed line not passing through $F$",
         "Being equidistant from a point and a line is characteristic of a parabola."),
    ]
    gt = []
    while len(gt) < socau:
        i = random.randrange(len(MO_TA))
        if i not in gt:
            gt.append(i)
        if len(gt) >= len(MO_TA):
            break

    cauTN = ""
    for i in gt:
        ten, mo_ta, ly_do = MO_TA[i]
        dung = ten.capitalize()
        nhieu = [_ml(1, t.capitalize(), True) for t, _m, _l in MO_TA if t != ten]
        nhieu.append("Circle")
        debai = "%s is which of the following conic sections?" % mo_ta
        giai = (ly_do +
                "\\\\\nRecall: an ellipse uses the \\textbf{sum} of the distances to the two foci, a hyperbola uses the \\textbf{difference} of the distances to the two foci, and a parabola uses the distance to \\textbf{one} focus and \\textbf{one} directrix.\\\\\nA circle is the set of points equidistant from \\textbf{one} fixed point; it is not one of the three conic sections above.")
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C7_B22_NB119_MC_A_01(socau, dang=1):
    r"""Nhận ra phương trình chính tắc của ba đường conic.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        a = random.choice([3, 4, 5, 6])
        b = random.choice([2, 3, 4])
        if a <= b:
            continue
        loai = random.choice(["ellipse", "hyperbola", "parabola"])
        p = random.choice([2, 4, 6, 8])
        v = (a, b, loai, p)
        if v not in gt:
            gt.append(v)

    cauTN = ""
    for a, b, loai, p in gt:
        pt_elip = r"\dfrac{x^2}{%d} + \dfrac{y^2}{%d} = 1" % (a * a, b * b)
        pt_hyp = r"\dfrac{x^2}{%d} - \dfrac{y^2}{%d} = 1" % (a * a, b * b)
        pt_par = r"y^2 = %dx" % (2 * p)
        pt_tron = r"x^2 + y^2 = %d" % (a * a)
        bang = {"ellipse": pt_elip, "hyperbola": pt_hyp, "parabola": pt_par}
        dung = r"$%s$" % bang[loai]
        nhieu = [_ml(1, r"$%s$" % v, True) for k, v in bang.items() if k != loai]
        nhieu.append(r"$%s$" % pt_tron)
        debai = (r"Which of the following equations is the standard equation of the \textbf{%s}?" % loai)
        giai = ("The standard equations of the three conic sections:\\\\\n$\\bullet$ Ellipse: $\\dfrac{x^2}{a^2} + \\dfrac{y^2}{b^2} = 1$ - the two terms are \\textbf{added}.\\\\\n$\\bullet$ Hyperbola: $\\dfrac{x^2}{a^2} - \\dfrac{y^2}{b^2} = 1$ - the two terms are \\textbf{subtracted}.\\\\\n$\\bullet$ Parabola: $y^2 = 2px$ with $p > 0$ - only \\textbf{one} variable is squared.\\\\\nHence the equation of the %s is $%s$." % (loai, bang[loai]))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def _bo_elip():
    """Bộ (a, b, c) cho elip có tiêu cự NGUYÊN: a^2 - b^2 là chính phương."""
    BO = ELIP7
    return random.choice(BO)


def L10_C7_B22_TH120_MC_A_01(socau, dang=1):
    r"""Lập phương trình chính tắc của elip.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        a, b = sorted(random.sample(range(2, 13), 2), reverse=True)
        if (a, b) not in gt and a * a != 2 * b * b:
            gt.append((a, b))

    cauTN = ""
    for a, b in gt:
        dung = r"$\dfrac{x^2}{%d} + \dfrac{y^2}{%d} = 1$" % (a * a, b * b)
        nhieu = [_ml(1, r"$\dfrac{x^2}{%d} + \dfrac{y^2}{%d} = 1$" % (b * b, a * a)),
                 _ml(2, r"$\dfrac{x^2}{%d} - \dfrac{y^2}{%d} = 1$" % (a * a, b * b)),
                 _ml(3, r"$\dfrac{x^2}{%d} + \dfrac{y^2}{%d} = 1$" % (a, b)),
                 _ml(4, r"$\dfrac{x^2}{%d} + \dfrac{y^2}{%d} = 1$"
                 % (a * a, a * a - b * b))]
        debai = ("Write the standard equation of the ellipse whose major axis has length $%d$ and whose minor axis has length $%d$."
                 % (2 * a, 2 * b))
        giai = ("The standard ellipse $\\dfrac{x^2}{a^2} + \\dfrac{y^2}{b^2} = 1$ has major axis of length $2a$ and minor axis of length $2b$ (with $a > b > 0$).\\\\\n$2a = %d \\Rightarrow a = %d$; $2b = %d \\Rightarrow b = %d$."
                % (2 * a, a, 2 * b, b) +
                "\\\\\nHence the equation is $\\dfrac{x^2}{%d} + \\dfrac{y^2}{%d} = 1$."
                % (a * a, b * b) +
                "\\\\\nNote that the denominators are $a^2$ and $b^2$, not $a$ and $b$.")
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C7_B22_TH120_SA_A_01(socau):
    r"""Tiêu cự, độ dài trục của elip - trả lời ngắn.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        v = _bo_elip()
        hoi = random.choice(["tieu_cu", "truc_lon", "truc_nho"])
        w = v + (hoi,)
        if w not in gt:
            gt.append(w)

    cau = ""
    for a, b, c, hoi in gt:
        if hoi == "tieu_cu":
            kq = 2 * c
            ten = "the focal length $F_1F_2$"
            tinh = (r"$c^2 = a^2 - b^2 = %d - %d = %d \Rightarrow c = %d$."
                    % (a * a, b * b, c * c, c) +
                    "\\\\\nThe focal length is $F_1F_2 = 2c = %d$." % (2 * c))
        elif hoi == "truc_lon":
            kq = 2 * a
            ten = "the length of the major axis"
            tinh = (r"$a^2 = %d \Rightarrow a = %d$, so the major axis has length $2a = %d$." % (a * a, a, 2 * a))
        else:
            kq = 2 * b
            ten = "the length of the minor axis"
            tinh = (r"$b^2 = %d \Rightarrow b = %d$, so the minor axis has length $2b = %d$." % (b * b, b, 2 * b))
        debai = (r"Given the ellipse $\left(E\right): \dfrac{x^2}{%d} + \dfrac{y^2}{%d} = 1$. Find %s."
                 % (a * a, b * b, ten))
        giai = ("The standard ellipse has $a^2 = %d$, $b^2 = %d$ with $a > b > 0$."
                % (a * a, b * b) +
                "\\\\\n" + tinh)
        nhieu = _ba_nhieu7(kq, [_ml(6, a), _ml(6, b), _ml(6, c), _ml(1, 2 * a if kq != 2 * a else 2 * b)],
                           buoc=lambda t: kq + 2 * t)
        cau += MC_SA_answer_const(debai, kq, nhieu, giai, 0, 0, 2)
    return cau


def L10_C7_B22_TH121_MC_A_01(socau, dang=1):
    r"""Lập phương trình chính tắc của hypebol.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    # (a, b, c) với c^2 = a^2 + b^2
    BO = HYP7
    gt = [BO[i] for i in _chon_chi_muc7(len(BO), socau)]

    cauTN = ""
    for a, b, c in gt:
        dung = r"$\dfrac{x^2}{%d} - \dfrac{y^2}{%d} = 1$" % (a * a, b * b)
        nhieu = [_ml(1, r"$\dfrac{x^2}{%d} + \dfrac{y^2}{%d} = 1$" % (a * a, b * b)),
                 _ml(2, r"$\dfrac{x^2}{%d} - \dfrac{y^2}{%d} = 1$" % (b * b, a * a)),
                 _ml(3, r"$\dfrac{x^2}{%d} - \dfrac{y^2}{%d} = 1$" % (a, b)),
                 _ml(4, r"$\dfrac{x^2}{%d} - \dfrac{y^2}{%d} = 1$" % (a * a, c * c))]
        debai = ("Write the standard equation of the hyperbola whose transverse axis has length $%d$ and whose focal length is $%d$." % (2 * a, 2 * c))
        giai = ("The standard hyperbola $\\dfrac{x^2}{a^2} - \\dfrac{y^2}{b^2} = 1$ has transverse axis of length $2a$, focal length $2c$, and $c^2 = a^2 + b^2$.\\\\\n$2a = %d \\Rightarrow a = %d$; $2c = %d \\Rightarrow c = %d$."
                % (2 * a, a, 2 * c, c) +
                "\\\\\n"
                r"$b^2 = c^2 - a^2 = %d - %d = %d$."
                % (c * c, a * a, b * b) +
                "\\\\\nHence the equation is $\\dfrac{x^2}{%d} - \\dfrac{y^2}{%d} = 1$."
                % (a * a, b * b) +
                "\\\\\nNote that for a hyperbola $c^2 = a^2 + b^2$ (unlike the ellipse, where $c^2 = a^2 - b^2$).")
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C7_B22_TH122_MC_A_01(socau, dang=1):
    r"""Lập phương trình chính tắc của parabol.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        p = random.randint(1, 16)
        if p not in gt:
            gt.append(p)
        if len(gt) >= 16:
            break

    cauTN = ""
    for p in gt:
        dung = r"$y^2 = %s$" % _don_thuc7(2 * p, "x")
        nhieu = _ba_nhieu7(
            dung,
            [_ml(1, r"$y^2 = %s$" % _don_thuc7(p, "x")),
             _ml(1, r"$y^2 = %s$" % _don_thuc7(4 * p, "x")),
             _ml(3, r"$x^2 = %s$" % _don_thuc7(2 * p, "y")),
             r"$y^2 = %s$" % _don_thuc7(2 * p + 2, "x")],
            buoc=lambda t: r"$y^2 = %s$" % _don_thuc7(2 * p + 2 + t, "x"))
        debai = (r"Write the standard equation of the parabola with focus $F\left(%s;\ 0\right)$." % _xx7(p / 2.0))
        giai = ("The standard parabola $y^2 = 2px$ (with $p > 0$) has focus $F\\left(\\dfrac{p}{2};\\ 0\\right)$ and directrix $x = -\\dfrac{p}{2}$.\\\\\n$\\dfrac{p}{2} = %s \\Rightarrow p = %d$."
                % (_xx7(p / 2.0), p) +
                "\\\\\nHence the equation is $y^2 = 2\\cdot %d\\cdot x = %s$."
                % (p, _don_thuc7(2 * p, "x")))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C7_B22_VD123_MC_A_01(socau, dang=1):
    r"""Vị trí bộ thu của chảo ăng-ten parabol.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        p = random.randint(4, 40)
        if p not in gt:
            gt.append(p)
        if len(gt) >= 37:
            break

    cauTN = ""
    for p in gt:
        tieu = p / 2.0
        dung = r"$%s$ cm" % _xx7(tieu)
        nhieu = [r"$%s$ cm" % x for x in _ba_nhieu7(
            _xx7(tieu), [_ml(1, _xx7(p)), _ml(2, _xx7(2 * p)), _xx7(tieu / 2), _xx7(p * p)],
            buoc=lambda t: _xx7(tieu + t))]
        debai = ("The cross-section of a satellite dish has the shape of a parabola with equation $y^2 = %dx$ (unit: centimeters) in the chosen coordinate system. The receiver is placed at the focus of the parabola. How far is the receiver from the vertex of the dish?"
                 % (2 * p))
        giai = ("The standard parabola $y^2 = 2px$ has its vertex at the origin $O$ and focus $F\\left(\\dfrac{p}{2};\\ 0\\right)$.\\\\\nComparing $y^2 = %dx$ with $y^2 = 2px$ gives $2p = %d$, so $p = %d$." % (2 * p, 2 * p, p) +
                "\\\\\nThe distance from the focus to the vertex is $\\dfrac{p}{2} = %s$ (cm)." % _xx7(tieu) +
                "\\\\\nThis is why a satellite dish is shaped like a parabola: every ray parallel to the axis passes through the focus after reflection, so the signal is concentrated at the receiver.")
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C7_B22_VD123_TL_A_01(socau, dong=1):
    r"""Tự luận: bài toán thực tiễn về đường conic.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        v = _bo_elip()
        if v not in gt:
            gt.append(v)

    cauTN = ""
    for a, b, c in gt:
        debai = ("A garden is elliptical, with a major axis of length $%d$ m and a minor axis of length $%d$ m. Choose the coordinate system $Oxy$ with origin at the center of the garden and the $Ox$ axis along the major axis."
                 % (2 * a, 2 * b))

        hoi_a = r"Write the standard equation of the ellipse."
        giai_a = (r"Major axis $2a = %d \Rightarrow a = %d$; minor axis $2b = %d \Rightarrow b = %d$." % (2 * a, a, 2 * b, b) +
                  "\\\\\n"
                  r"$\left(E\right): \dfrac{x^2}{%d} + \dfrac{y^2}{%d} = 1$."
                  % (a * a, b * b))

        hoi_b = r"Find the focal length of the ellipse."
        giai_b = (r"$c^2 = a^2 - b^2 = %d - %d = %d \Rightarrow c = %d$."
                  % (a * a, b * b, c * c, c) +
                  "\\\\\nThe focal length is $F_1F_2 = 2c = %d$ (m)." % (2 * c))

        hoi_c = ("To mark the boundary of the garden, two stakes are driven in at the two foci, a closed loop of string is put around the two stakes, and a pointed stick keeps the string tight while drawing on the ground. Find the length of the loop of string.")
        giai_c = ("For every point $M$ on the ellipse, the sum of the distances to the two foci is always $2a$:\\\\\n$MF_1 + MF_2 = 2a = %d$ (m)." % (2 * a) +
                  "\\\\\nThe string consists of the two segments $MF_1$, $MF_2$ and the segment joining the two stakes $F_1F_2 = %d$ m, so its length is" % (2 * c) +
                  "\\\\\n"
                  r"$2a + 2c = %d + %d = %d$ (m)." % (2 * a, 2 * c,
                                                      2 * a + 2 * c))

        ds_abcd = [(hoi_a, r"\dfrac{x^2}{%d} + \dfrac{y^2}{%d} = 1"
                    % (a * a, b * b), giai_a),
                   (hoi_b, r"2c = %d\ \text{m}" % (2 * c), giai_b),
                   (hoi_c, r"%d\ \text{m}" % (2 * a + 2 * c), giai_c)]
        cauTN += TL_answer_text(debai, ds_abcd, 0, 0, dong)
    return cauTN


def L10_C7_B22_VD124_MC_A_01(socau, dang=1):
    r"""Bài toán thực tiễn dùng phương pháp toạ độ.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        a, b, n = random.choice(PYTAGO7)
        c = random.randint(-9, 9)
        x0 = random.randint(-6, 6)
        y0 = random.randint(-6, 6)
        tu = abs(a * x0 + b * y0 + c)
        if tu == 0:
            continue
        d = tu / float(n)
        if abs(d * 100 - round(d * 100)) > 1e-9:
            continue
        v = (a, b, n, c, x0, y0)
        if v not in gt:
            gt.append(v)

    cauTN = ""
    for a, b, n, c, x0, y0 in gt:
        tu = abs(a * x0 + b * y0 + c)
        d = tu / float(n)
        dung = r"$%s$ km" % _xx7(d)
        nhieu = [r"$%s$ km" % x for x in _ba_nhieu7(
            _xx7(d), [_ml(1, _xx7(tu)), _xx7(d * n), _ml(7, _xx7(tu / (n * n)))],
            buoc=lambda t: _xx7(d + t / 2.0))]
        debai = ("On a map placed in the coordinate plane $Oxy$ (unit: kilometers), a straight road has equation $%s$ and a rescue station is at the point $A%s$. Find the shortest distance from the rescue station to the road."
                 % (_pt_duong_thang(a, b, c), _toado7(x0, y0)))
        giai = ("The shortest distance from a point to a line is the perpendicular distance:\\\\\n$d\\left(A;\\ \\Delta\\right) = \\dfrac{\\left|ax_0 + by_0 + c\\right|}{\\sqrt{a^2 + b^2}}$.\\\\\n$= \\dfrac{\\left|%s + %s %s %d\\right|}{\\sqrt{%s^2 + %s^2}} = \\dfrac{%d}{%d} = %s$ (km)."
                % (_tich7(a, x0), _tich7(b, y0),
                   "+" if c >= 0 else "-", abs(c), _so7(a), _so7(b),
                   tu, n, _xx7(d)))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C7_B22_VD124_TL_A_01(socau, dong=1):
    r"""Tự luận: bài toán thực tiễn tổng hợp về toạ độ.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        a, b, n = random.choice(PYTAGO7)
        c = random.randint(-9, 9)
        x0 = random.randint(-6, 6)
        y0 = random.randint(-6, 6)
        tu = abs(a * x0 + b * y0 + c)
        if tu == 0:
            continue
        d = tu / float(n)
        if abs(d * 100 - round(d * 100)) > 1e-9:
            continue
        v = (a, b, n, c, x0, y0)
        if v not in gt:
            gt.append(v)

    cauTN = ""
    for a, b, n, c, x0, y0 in gt:
        tu = abs(a * x0 + b * y0 + c)
        d = tu / float(n)
        # đường thẳng qua A vuông góc với con đường
        a2, b2, c2 = _rut_gon7(-b, a, b * x0 - a * y0)
        R = d
        pt_tron = r"%s^2 + %s^2 = %s" % (_ngoac7("x", x0), _ngoac7("y", y0), _xx7(R * R, 4))

        debai = (r"On a map placed in the coordinate plane $Oxy$ (unit: kilometers), a straight road has equation $\Delta: %s$ and a transmitter station is at $A%s$."
                 % (_pt_duong_thang(a, b, c), _toado7(x0, y0)))

        hoi_a = r"Find the distance from the station $A$ to the road $\Delta$."
        giai_a = (r"$d\left(A;\ \Delta\right) = "
                  r"\dfrac{\left|%s + %s %s %d\right|}"
                  r"{\sqrt{%s^2 + %s^2}} = \dfrac{%d}{%d} = %s$ (km)."
                  % (_tich7(a, x0), _tich7(b, y0),
                     "+" if c >= 0 else "-", abs(c), _so7(a), _so7(b),
                     tu, n, _xx7(d)))

        hoi_b = (r"Write the equation of the line through $A$ perpendicular to $\Delta$.")
        giai_b = (r"$\Delta$ has normal vector $%s$, so a line perpendicular to $\Delta$ has $%s$ as a \textbf{normal vector} (rotate the other vector by $90^{\circ}$)."
                  % (_toado7(a, b), _toado7(a2, b2)) +
                  "\\\\\nThe line through $A%s$: $%s$."
                  % (_toado7(x0, y0), _pt_duong_thang(a2, b2, c2)))

        hoi_c = (r"Write the equation of the circle with center $A$ that is tangent to the road $\Delta$.")
        giai_c = (r"The circle is tangent to $\Delta$, so its radius equals the distance from the center to $\Delta$: $R = %s$ km." % _xx7(R) +
                  "\\\\\nEquation: $%s$." % pt_tron)

        ds_abcd = [(hoi_a, r"%s\ \text{km}" % _xx7(d), giai_a),
                   (hoi_b, _pt_duong_thang(a2, b2, c2), giai_b),
                   (hoi_c, pt_tron, giai_c)]
        cauTN += TL_answer_text(debai, ds_abcd, 0, 0, dong)
    return cauTN


# =====================================================================
# CÂU ĐÚNG/SAI CỦA CHƯƠNG 7 - mỗi ý có ít nhất 3 phát biểu đúng và 3 phát biểu sai (cô Lan 01/12/2026).
# Thang bậc: a) NB - b) TH - c) VD - d) VDC. CLAUDE VIẾT LẠI TF_A, TF_B và THÊM TF_C..TF_F 29/12/2026 - cô Lan duyệt lại.
# =====================================================================
def _dg7(phat_bieu, giai):
    return "{\\True " + phat_bieu + "}", "True. " + giai


def _sg7(phat_bieu, giai):
    return "{" + phat_bieu + "}", "False. " + giai


def _y7(dung, sai):
    """Một ý: chọn đúng hoặc sai với khả năng bằng nhau rồi chọn một phát biểu."""
    return [random.choice(dung if random.random() < 0.5 else sai)]


def _ps7x(p, q):
    """Phân số p/q tối giản viết bằng LaTeX (dấu trừ đứng trước)."""
    k = Fraction(p, q)
    if k.denominator == 1:
        return "%d" % k.numerator
    return r"%s\dfrac{%d}{%d}" % ("-" if k < 0 else "", abs(k.numerator), k.denominator)


def _nd7(y, dung, sai, giai):
    """Thêm vào một ý: một phát biểu đúng và các phát biểu sai cùng khuôn."""
    y[0].append(_dg7(dung, giai))
    y[1].extend(_sg7(p, giai) for p in sai)


def _ket_tf(de):
    """Câu dẫn của câu Đúng/Sai, có thể kèm một lời yêu cầu (lấy ngẫu nhiên)."""
    ket = mot_cach(r" || Determine whether each of the following statements is true or false. || Is each of the following statements true or false? || State whether each statement below is true or false. || Which of the following statements are true and which are false?")
    return de + (" " + ket if ket else "")


def _tf7(socau, xay):
    cau, da_co = "", set()
    while len(da_co) < socau:
        kq = xay()
        if kq is None or kq[0] in da_co:
            continue
        ys = [_y7(*y) for y in kq[1]]
        if not any("\\True" in y[0][0] for y in ys):
            continue
        da_co.add(kq[0])
        cau += TF_baitoan_du(_ket_tf(kq[0]), ys, 0, 0, 1)
    return cau


def _the7(a, b, c, x, y):
    """Biểu thức thay toạ độ vào ax + by + c (không kèm dấu $)."""
    return r"%s %s %s %d" % (_tich7(a, x), _cong_tich7(b, y), "+" if c >= 0 else "-", abs(c))


def _tf_a7():
    a, b, n = random.choice(PYTAGO5_7[:2])
    b *= random.choice([1, -1])
    c, x0, y0 = _k0(-9, 9), random.randint(-6, 6), random.randint(-6, 6)
    tu = a * x0 + b * y0 + c
    if not tu:
        return None
    d = abs(tu) / float(n)
    ds, D = _xx7(d), _pt_duong_thang(a, b, c)
    # điểm nguyên thuộc và không thuộc Delta
    tren = [(x, y) for x in range(-9, 10) for y in range(-9, 10) if a * x + b * y + c == 0]
    if not tren:
        return None
    P = random.choice(tren)
    Q = (P[0] + 1, P[1])
    m = -(a * x0 + b * y0)
    v2 = (b * x0 - a * y0)                      # -b x + a y + v2 = 0 qua A, vuông góc Delta
    vg = _rut_gon7(-b, a, v2)
    ya = ([_dg7("The line $\\Delta$ has a normal vector $\\overrightarrow{n} = %s$" % _toado7(a, b),
                "The coefficients of $x$, $y$ are the coordinates of a normal vector."),
           _dg7("The line $\\Delta$ has a direction vector $\\overrightarrow{u} = %s$" % _toado7(-b, a),
                "$\\overrightarrow{u}$ is perpendicular to the normal vector $%s$." % _toado7(a, b)),
           _dg7("The point $P%s$ lies on the line $\\Delta$" % _toado7(*P), r"$%s = 0$." % _the7(a, b, c, *P)),
           _dg7("The point $A$ does not lie on the line $\\Delta$", r"$%s = %d \ne 0$." % (_the7(a, b, c, x0, y0), tu))],
          [_sg7(_ml(1, "The line $\\Delta$ has a normal vector $\\overrightarrow{n} = %s$" % _toado7(-b, a)),
                "That is a direction vector; a normal vector is $%s$." % _toado7(a, b)),
           _sg7(_ml(1, "The line $\\Delta$ has a direction vector $\\overrightarrow{u} = %s$" % _toado7(a, b)),
                "That is a normal vector; a direction vector is $%s$." % _toado7(-b, a)),
           _sg7(_ml(5, "The point $P%s$ lies on the line $\\Delta$" % _toado7(*Q)), r"$%s = %d \ne 0$." % (_the7(a, b, c, *Q), a)),
           _sg7(_ml(5, "The point $A$ lies on the line $\\Delta$"), r"$%s = %d \ne 0$." % (_the7(a, b, c, x0, y0), tu))])
    k = random.choice([-3, -2, 2, 3])
    yb = ([_dg7("The line passing through $A$ and parallel to $\\Delta$ has equation $%s$" % _pt_duong_thang(a, b, m),
                "The required line has the form $%s + m = 0$; substituting the coordinates of $A$ gives $m = %d$." % (_pt_duong_thang(a, b, 0)[:-4], m)),
           _dg7("The line passing through $A$ and perpendicular to $\\Delta$ has equation $%s$" % _pt_duong_thang(*vg),
                "This line has $%s$ as a normal vector and passes through $A$." % _toado7(vg[0], vg[1])),
           _dg7("The line $%s$ is parallel to $\\Delta$" % _pt_duong_thang(k * a, k * b, k * c + 1),
                "The two normal vectors are parallel and the two equations are not proportional."),
           _dg7("The line $%s$ is perpendicular to $\\Delta$" % _pt_duong_thang(b, -a, k),
                "Dot product of the two normal vectors: $%s %s = 0$." % (_tich7(a, b), _cong_tich7(b, -a)))],
          [_sg7(_ml(7, "The line passing through $A$ and parallel to $\\Delta$ has equation $%s$" % _pt_duong_thang(a, b, m + 1)),
                "Substituting the coordinates of $A$ into the left-hand side gives $1 \\ne 0$; the correct equation is $%s$." % _pt_duong_thang(a, b, m)),
           _sg7(_ml(1, "The line passing through $A$ and perpendicular to $\\Delta$ has equation $%s$" % _pt_duong_thang(a, b, m)),
                "That line is parallel to $\\Delta$; the perpendicular line is $%s$." % _pt_duong_thang(*vg)),
           _sg7(_ml(2, "The line $%s$ is parallel to $\\Delta$" % _pt_duong_thang(k * a, k * b, k * c)),
                "The two equations are proportional, so the two lines coincide."),
           _sg7(_ml(3, "The line $%s$ is perpendicular to $\\Delta$" % _pt_duong_thang(b, a, k)),
                "The dot product of the two normal vectors is $%d \\ne 0$." % (2 * a * b))])
    ds2 = _xx7(2 * d)
    c5 = c - tu                                  # đường thẳng song song qua A
    yc = ([_dg7("The distance from $A$ to $\\Delta$ is $%s$" % ds, r"$d\left(A;\ \Delta\right) = \dfrac{\left|%d\right|}{%d} = %s$." % (tu, n, ds)),
           _dg7("The circle with center $A$ tangent to $\\Delta$ has radius $%s$" % ds,
                "The radius is the distance from $A$ to $\\Delta$: $\\dfrac{\\left|%d\\right|}{%d} = %s$." % (tu, n, ds)),
           _dg7("The distance between $\\Delta$ and the line $%s$ is $%s$" % (_pt_duong_thang(a, b, c5), ds),
                "The two lines are parallel and the second line passes through $A$, so the distance is $d\\left(A;\\ \\Delta\\right) = %s$." % ds)],
          [_sg7(_ml(1, "The distance from $A$ to $\\Delta$ is $%d$" % abs(tu)), "We still have to divide by $\\sqrt{a^2 + b^2} = %d$: the distance is $%s$." % (n, ds)),
           _sg7(_ml(7, "The circle with center $A$ tangent to $\\Delta$ has radius $%s$" % ds2), "The radius is the distance from $A$ to $\\Delta$, that is $%s$." % ds),
           _sg7(_ml(1, "The distance between $\\Delta$ and the line $%s$ is $%d$" % (_pt_duong_thang(a, b, c5), abs(tu))),
                r"$\dfrac{\left|%s\right|}{\sqrt{a^2 + b^2}} = \dfrac{%d}{%d} = %s$." % (_tong7(c, -c5), abs(tu), n, ds))])
    # d) VDC: hình chiếu, đối xứng, điểm trên Ox cách Delta một khoảng
    t = Fraction(-tu, n * n)
    hx, hy = x0 + a * t, y0 + b * t
    f = lambda q: _xx7(float(q), 4)
    if any((q * 100).denominator != 1 for q in (hx, hy)):
        return None
    H = r"\left(%s;\ %s\right)" % (f(hx), f(hy))
    Hs = r"\left(%s;\ %s\right)" % (f(x0 - a * t), f(y0 - b * t))
    A2 = r"\left(%s;\ %s\right)" % (f(2 * hx - x0), f(2 * hy - y0))
    r = random.randint(1, 4)
    giai_h = "The projection $H$ is the intersection of $\\Delta$ and the line through $A$ perpendicular to $\\Delta$: $H%s$." % H
    yd = ([_dg7("The orthogonal projection of $A$ onto $\\Delta$ is $H%s$" % H, giai_h),
           _dg7("The reflection of $A$ across $\\Delta$ is $A'%s$" % A2, giai_h + " $H$ is the midpoint of $AA'$, so $A'%s$." % A2),
           _dg7("There are exactly two points on the axis $Ox$ at a distance of $%d$ from $\\Delta$" % r,
                "The point $\\left(x;\\ 0\\right)$ satisfies $\\dfrac{\\left|%s %s %d\\right|}{%d} = %d$; this equation has exactly two solutions."
                % (_don_thuc7(a, "x"), "+" if c > 0 else "-", abs(c), n, r))],
          [_sg7(_ml(80, "The orthogonal projection of $A$ onto $\\Delta$ is $H%s$" % Hs), "That point does not lie on $\\Delta$. " + giai_h),
           _sg7(_ml(8, "The reflection of $A$ across $\\Delta$ is $A'%s$" % H), "That is the projection of $A$ onto $\\Delta$; the reflection is $A'%s$." % A2),
           _sg7(_ml(9, "There is exactly one point on the axis $Ox$ at a distance of $%d$ from $\\Delta$" % r),
                "The equation $\\dfrac{\\left|%s %s %d\\right|}{%d} = %d$ has two solutions, so there are two points."
                % (_don_thuc7(a, "x"), "+" if c > 0 else "-", abs(c), n, r))])
    # THÊM 29/12/2026 (cô Lan: mỗi ý nên có nhiều hơn 3 phát biểu đúng, 3 phát biểu sai)
    kd = random.choice([q for q in range(1, 6) if q * n != abs(tu)])
    _nd7(ya,
          mot_cach(r"The vector $%s$ is parallel to a normal vector of $\Delta$ || Another normal vector of $\Delta$ is $%s$") % (_toado7(2 * a, 2 * b),),
          [_ml(2, mot_cach(r"The vector $%s$ is parallel to a normal vector of $\Delta$ || Another normal vector of $\Delta$ is $%s$") % (_toado7(2 * b, 2 * a),))] if list(map(str, (_toado7(2 * b, 2 * a),))) != list(map(str, (_toado7(2 * a, 2 * b),))) else [],
          r"Every normal vector of $\Delta$ is parallel to $%s$." % (_toado7(a, b),))
    _nd7(ya,
          mot_cach(r"The line $\Delta$ does not pass through the origin $O$ || The origin $O$ is off the line $\Delta$"),
          [_ml(5, mot_cach(r"The line $\Delta$ passes through the origin $O$ || The origin $O$ lies on the line $\Delta$"))],
          r"Substituting $x = 0$, $y = 0$ into the left-hand side gives $%d \ne 0$." % (c,))
    _nd7(ya,
          mot_cach(r"The given equation of $\Delta$ is a general equation || The line $\Delta$ is given by a general equation"),
          [_ml(4, mot_cach(r"The given equation of $\Delta$ is a parametric equation || The line $\Delta$ is given by a parametric equation"))],
          r"The equation has the form $ax + by + c = 0$ with $a = %d$, $b = %d$." % (a, b,))
    _nd7(yb,
          mot_cach(r"The line $\Delta$ has slope $%s$ || The slope of the line $\Delta$ is $%s$") % (_ps7x(-a, b),),
          [_ml(1, mot_cach(r"The line $\Delta$ has slope $%s$ || The slope of the line $\Delta$ is $%s$") % (_ps7x(a, b),))] if list(map(str, (_ps7x(a, b),))) != list(map(str, (_ps7x(-a, b),))) else [],
          r"Writing the equation in the form $y = kx + m$ gives $k = -\dfrac{a}{b} = %s$." % (_ps7x(-a, b),))
    _nd7(yb,
          mot_cach(r"The line $%s$ intersects $\Delta$ || The two lines $%s$ and $\Delta$ have exactly one common point") % (_pt_duong_thang(a, -b, k),),
          [_ml(2, mot_cach(r"The line $%s$ intersects $\Delta$ || The two lines $%s$ and $\Delta$ have exactly one common point") % (_pt_duong_thang(k * a, k * b, k * c + 1),))] if list(map(str, (_pt_duong_thang(k * a, k * b, k * c + 1),))) != list(map(str, (_pt_duong_thang(a, -b, k),))) else [],
          r"Two lines intersect when their normal vectors are not parallel; $\Delta$ has the normal vector $%s$." % (_toado7(a, b),))
    _nd7(yc,
          mot_cach(r"The distance from the origin $O$ to $\Delta$ is $%s$ || The line $\Delta$ is at a distance of $%s$ from the origin $O$") % (_xx7(abs(c) / float(n)),),
          [_ml(1, mot_cach(r"The distance from the origin $O$ to $\Delta$ is $%s$ || The line $\Delta$ is at a distance of $%s$ from the origin $O$") % (_xx7(abs(c)),))] if list(map(str, (_xx7(abs(c)),))) != list(map(str, (_xx7(abs(c) / float(n)),))) else [],
          r"$d\left(O;\ \Delta\right) = \dfrac{\left|%d\right|}{%d} = %s$." % (c, n, _xx7(abs(c) / float(n)),))
    _nd7(yc,
          mot_cach(r"The triangle formed by $\Delta$ and the two coordinate axes has area $%s$ || The line $\Delta$ and the two coordinate axes form a triangle of area $%s$") % (_ps7x(c * c, 2 * abs(a * b)),),
          [_ml(6, mot_cach(r"The triangle formed by $\Delta$ and the two coordinate axes has area $%s$ || The line $\Delta$ and the two coordinate axes form a triangle of area $%s$") % (_ps7x(c * c, abs(a * b)),))] if list(map(str, (_ps7x(c * c, abs(a * b)),))) != list(map(str, (_ps7x(c * c, 2 * abs(a * b)),))) else [],
          r"$\Delta$ meets the two axes at points at distances $%s$ and $%s$ from $O$, so the area is $\dfrac{1}{2}\cdot %s\cdot %s = %s$." % ((_ps7x(abs(c), a), _ps7x(abs(c), abs(b))) * 2 + (_ps7x(c * c, 2 * abs(a * b)),)))
    _nd7(yc,
          mot_cach(r"The cosine of the angle between $\Delta$ and the axis $Ox$ is $%s$ || The angle between $\Delta$ and the axis $Ox$ has cosine $%s$") % (_xx7(abs(b) / float(n)),),
          [_ml(2, mot_cach(r"The cosine of the angle between $\Delta$ and the axis $Ox$ is $%s$ || The angle between $\Delta$ and the axis $Ox$ has cosine $%s$") % (_xx7(abs(a) / float(n)),))] if list(map(str, (_xx7(abs(a) / float(n)),))) != list(map(str, (_xx7(abs(b) / float(n)),))) else [],
          r"$\Delta$ has the direction vector $%s$ and the axis $Ox$ has the direction vector $\left(1;\ 0\right)$, so the cosine is $\dfrac{%d}{%d} = %s$." % (_toado7(-b, a), abs(b), n, _xx7(abs(b) / float(n)),))
    _nd7(yd,
          mot_cach(r"The line symmetric to $\Delta$ about the point $A$ has equation $%s$ || The reflection about $A$ takes $\Delta$ to the line $%s$") % (_pt_duong_thang(a, b, c - 2 * tu),),
          [_ml(8, mot_cach(r"The line symmetric to $\Delta$ about the point $A$ has equation $%s$ || The reflection about $A$ takes $\Delta$ to the line $%s$") % (_pt_duong_thang(a, b, c - tu),))] if list(map(str, (_pt_duong_thang(a, b, c - tu),))) != list(map(str, (_pt_duong_thang(a, b, c - 2 * tu),))) else [],
          r"The required line is parallel to $\Delta$, at a distance from $A$ equal to $d\left(A;\ \Delta\right)$, and different from $\Delta$: $%s$." % (_pt_duong_thang(a, b, c - 2 * tu),))
    _nd7(yd,
          mot_cach(r"There are exactly two lines parallel to $\Delta$ at a distance of $%d$ from $A$ || The number of lines parallel to $\Delta$ at a distance of $%d$ from $A$ is two") % (kd,),
          [_ml(9, mot_cach(r"There is exactly one line parallel to $\Delta$ at a distance of $%d$ from $A$ || Only one line is parallel to $\Delta$ and at a distance of $%d$ from $A$") % (kd,))],
          r"The line $%s + m = 0$ is at a distance of $%d$ from $A$ when $\left|%s m\right| = %d$; there are two values of $m$ and neither gives $\Delta$." % (_pt_duong_thang(a, b, 0)[:-4], kd, '' if tu == c else '%d +' % (tu - c), kd * n,))
    _nd7(yd,
          mot_cach(r"The point $M$ on $\Delta$ for which $AM$ is shortest has x-coordinate $%s$ || As $M$ moves on $\Delta$, the length $AM$ is smallest if the x-coordinate of $M$ is $%s$") % (f(hx),),
          [_ml(80, mot_cach(r"The point $M$ on $\Delta$ for which $AM$ is shortest has x-coordinate $%s$ || As $M$ moves on $\Delta$, the length $AM$ is smallest if the x-coordinate of $M$ is $%s$") % (f(x0 - a * t),))] if list(map(str, (f(x0 - a * t),))) != list(map(str, (f(hx),))) else [],
          r"$AM$ is shortest when $M$ coincides with the projection $H%s$ of $A$ onto $\Delta$." % (H,))
    return "In the coordinate plane $Oxy$, given the line $\\Delta: %s$ and the point $A%s$." % (D, _toado7(x0, y0)), [ya, yb, yc, yd]


def L10_C7_TF_A_01(socau, socot=1):
    r"""Đúng/Sai - phương trình đường thẳng; vị trí tương đối, khoảng cách từ điểm đến đường thẳng."""
    # a) NB: vectơ pháp tuyến, vectơ chỉ phương, điểm thuộc đường thẳng
    # b) TH: đường thẳng song song, vuông góc
    # c) VD: khoảng cách
    # d) VDC: hình chiếu, điểm đối xứng, điểm trên Ox cách Delta một khoảng
    return _tf7(socau, _tf_a7)


def _tf_b7():
    u, v, R = random.choice([t for t in PYTAGO7 if t[2] <= 13])
    u, v = u * random.choice([1, -1]), v * random.choice([1, -1])
    p, q = _k0(-5, 5), _k0(-(R - 1), R - 1)
    if abs(q) > 9 or abs(p) == R:
        return None
    A, B, c = random.choice(ELIP7)
    M = (p + u, q + v)
    tt = _rut_gon7(u, v, -(u * M[0] + v * M[1]))
    im = _rut_gon7(-v, u, v * M[0] - u * M[1])
    I = _toado7(p, q)
    gt = (R * R - p * p - q * q)
    vt = "inside" if gt > 0 else "outside"
    if gt == 0:
        return None
    ya = ([_dg7("The circle $\\left(C\\right)$ has center $I%s$ and radius $R = %d$" % (I, R), "$R^2 = %d$, so $R = %d$." % (R * R, R)),
           _dg7("The point $M%s$ lies on the circle $\\left(C\\right)$" % _toado7(*M), r"$%s^2 + %s^2 = %d = R^2$." % (_so7(u), _so7(v), R * R)),
           _dg7("The circle $\\left(C\\right)$ has diameter $%d$" % (2 * R), "$R = %d$, so the diameter is $2R = %d$." % (R, 2 * R))],
          [_sg7(_ml(1, "The circle $\\left(C\\right)$ has center $I%s$ and radius $R = %d$" % (_toado7(-p, -q), R)), r"The center is $I%s$." % I),
           _sg7(_ml(2, "The circle $\\left(C\\right)$ has center $I%s$ and radius $R = %d$" % (I, R * R)), "$R^2 = %d$, so $R = %d$." % (R * R, R)),
           _sg7(_ml(9, "The point $M%s$ lies on the circle $\\left(C\\right)$" % _toado7(M[0] + 1, M[1])), r"$IM^2 = %d \ne %d = R^2$." % ((u + 1) ** 2 + v * v, R * R)),
           _sg7(_ml(7, "The circle $\\left(C\\right)$ has diameter $%d$" % R), "$%d$ is the radius; the diameter is $%d$." % (R, 2 * R))])
    dt = _dt7
    yb = ([_dg7("The ellipse $\\left(E\\right)$ has focal length $%d$" % (2 * c), "$c^2 = %d - %d = %d$, so $c = %d$ and $2c = %d$." % (A * A, B * B, c * c, c, 2 * c)),
           _dg7("The ellipse $\\left(E\\right)$ has a major axis of length $%d$" % (2 * A), "$a = %d$, so $2a = %d$." % (A, 2 * A)),
           _dg7("For every point $N$ on $\\left(E\\right)$, the sum of the distances from $N$ to the two foci is $%d$" % (2 * A), "That sum is $2a = %d$." % (2 * A)),
           _dg7("The ellipse $\\left(E\\right)$ has a focus at $F%s$" % _toado7(c, 0), "$c^2 = %d - %d = %d$, so $c = %d$." % (A * A, B * B, c * c, c))],
          [_sg7(_ml(7, "The ellipse $\\left(E\\right)$ has focal length $%d$" % c), "$c = %d$, so the focal length is $2c = %d$." % (c, 2 * c)),
           _sg7(_ml(7, "The ellipse $\\left(E\\right)$ has a major axis of length $%d$" % A), "$a = %d$, so the length of the major axis is $2a = %d$." % (A, 2 * A)),
           _sg7(_ml(5, "For every point $N$ on $\\left(E\\right)$, the sum of the distances from $N$ to the two foci is $%d$" % (2 * B)), "That sum is $2a = %d$." % (2 * A)),
           _sg7(_ml(9, "The ellipse $\\left(E\\right)$ has a focus at $F%s$" % _toado7(0, c)), "The two foci of $\\left(E\\right)$ lie on the axis $Ox$: $F%s$ and $F%s$."
                % (_toado7(-c, 0), _toado7(c, 0)))])
    yc = ([_dg7("The tangent to $\\left(C\\right)$ at the point $M%s$ has equation %s" % (_toado7(*M), dt(*tt)),
                "The tangent has $\\overrightarrow{IM} = %s$ as a normal vector and passes through $M$." % _toado7(u, v)),
           _dg7("The line %s is tangent to the circle $\\left(C\\right)$" % dt(*tt),
                "The distance from $I$ to that line is $\\dfrac{%d}{%s} = %d = R$." % (abs(tt[0] * p + tt[1] * q + tt[2]), _can7(tt[0] ** 2 + tt[1] ** 2), R)),
           _dg7("The origin $O$ lies %s the circle $\\left(C\\right)$" % vt, "$IO^2 = %d$ and $R^2 = %d$." % (p * p + q * q, R * R))],
          [_sg7(_ml(1, "The tangent to $\\left(C\\right)$ at the point $M%s$ has equation %s" % (_toado7(*M), dt(*im))),
                "That is the equation of the line $IM$; the tangent is %s." % dt(*tt)),
           _sg7(_ml(1, "The line %s is tangent to the circle $\\left(C\\right)$" % dt(*im)), "That line passes through the center $I$, so it meets the circle at two points."),
           _sg7(_ml(5, "The origin $O$ lies %s the circle $\\left(C\\right)$" % ("outside" if gt > 0 else "inside")),
                "$IO^2 = %d$ and $R^2 = %d$, so $O$ lies %s the circle." % (p * p + q * q, R * R, vt))])
    k2 = R * R - q * q
    ngang = [t for t in range(-40, 41) if abs(t - q) < R]
    yd = ([_dg7("The circle $\\left(C\\right)$ meets the x-axis at two distinct points", r"$d\left(I;\ Ox\right) = %d < R = %d$." % (abs(q), R)),
           _dg7("The x-axis cuts the circle $\\left(C\\right)$ in a chord of length $%s$" % _can7(4 * k2),
                "$d\\left(I;\\ Ox\\right) = %d$, so the chord has length $2\\sqrt{%d - %d} = %s$." % (abs(q), R * R, q * q, _can7(4 * k2))),
           _dg7("There are exactly $%d$ integers $m$ for which the line $y = m$ meets $\\left(C\\right)$ at two distinct points" % len(ngang),
                "Condition: $\\left|m %s %d\\right| < %d \\Leftrightarrow %d < m < %d$." % ("-" if q > 0 else "+", abs(q), R, q - R, q + R))],
          [_sg7(_ml(6, "The circle $\\left(C\\right)$ has no common point with the x-axis"), "$d\\left(I;\\ Ox\\right) = %d < R = %d$, so there are two common points." % (abs(q), R)),
           _sg7(_ml(4, "The x-axis cuts the circle $\\left(C\\right)$ in a chord of length $%s$" % _can7(k2)),
                "That is half the length of the chord; the chord has length $%s$." % _can7(4 * k2)),
           _sg7(_ml(8, "There are exactly $%d$ integers $m$ for which the line $y = m$ meets $\\left(C\\right)$ at two distinct points" % (len(ngang) + 2)),
                "The two values $m = %d$ and $m = %d$ correspond to tangents, so they must be excluded; $%d$ values remain." % (q - R, q + R, len(ngang)))])
    # THÊM 29/12/2026 (cô Lan: mỗi ý nên có nhiều hơn 3 phát biểu đúng, 3 phát biểu sai)
    oi = p * p + q * q
    oxa = "%d" % (math.isqrt(oi) + R) if math.isqrt(oi) ** 2 == oi else r"\sqrt{%d} + %d" % (oi, R)
    _nd7(ya,
          mot_cach(r"The distance from the point $M%s$ to the center of $\left(C\right)$ is $%d$ || The point $M%s$ is at a distance of $%d$ from the center of $\left(C\right)$") % (_toado7(*M), R,),
          [_ml(2, mot_cach(r"The distance from the point $M%s$ to the center of $\left(C\right)$ is $%d$ || The point $M%s$ is at a distance of $%d$ from the center of $\left(C\right)$") % (_toado7(*M), R * R,))] if list(map(str, (_toado7(*M), R * R,))) != list(map(str, (_toado7(*M), R,))) else [],
          r"$IM = \sqrt{%s^2 + %s^2} = %d$." % (_so7(u), _so7(v), R,))
    _nd7(ya,
          mot_cach(r"The expanded form of the equation of the circle $\left(C\right)$ is $%s$ || Expanding the equation of $\left(C\right)$ gives $%s$") % (_tron_khai_trien(p, q, -gt),),
          [_ml(1, mot_cach(r"The expanded form of the equation of the circle $\left(C\right)$ is $%s$ || Expanding the equation of $\left(C\right)$ gives $%s$") % (_tron_khai_trien(-p, -q, -gt),))] if list(map(str, (_tron_khai_trien(-p, -q, -gt),))) != list(map(str, (_tron_khai_trien(p, q, -gt),))) else [],
          r"Expanding the squares and moving $%d$ to the left-hand side gives $%s$." % (R * R, _tron_khai_trien(p, q, -gt),))
    _nd7(ya,
          mot_cach(r"The center of the circle $\left(C\right)$ has y-coordinate $%d$ || The y-coordinate of the center of the circle $\left(C\right)$ is $%d$") % (q,),
          [_ml(1, mot_cach(r"The center of the circle $\left(C\right)$ has y-coordinate $%d$ || The y-coordinate of the center of the circle $\left(C\right)$ is $%d$") % (-q,))] if list(map(str, (-q,))) != list(map(str, (q,))) else [],
          r"The center is $I%s$." % (I,))
    _nd7(yb,
          mot_cach(r"The length of the minor axis of the ellipse $\left(E\right)$ is $%d$ || The ellipse $\left(E\right)$ has a minor axis of length $%d$") % (2 * B,),
          [_ml(7, mot_cach(r"The length of the minor axis of the ellipse $\left(E\right)$ is $%d$ || The ellipse $\left(E\right)$ has a minor axis of length $%d$") % (B,))] if list(map(str, (B,))) != list(map(str, (2 * B,))) else [],
          r"$b = %d$, so the length of the minor axis is $2b = %d$." % (B, 2 * B,))
    _nd7(yb,
          mot_cach(r"The ellipse $\left(E\right)$ passes through the point $%s$ || The point $%s$ lies on the ellipse $\left(E\right)$") % (_toado7(-A, 0),),
          [_ml(10, mot_cach(r"The ellipse $\left(E\right)$ passes through the point $%s$ || The point $%s$ lies on the ellipse $\left(E\right)$") % (_toado7(-B, 0),))] if list(map(str, (_toado7(-B, 0),))) != list(map(str, (_toado7(-A, 0),))) else [],
          r"$\left(E\right)$ meets the axis $Ox$ at $%s$ and $%s$." % (_toado7(-A, 0), _toado7(A, 0),))
    _nd7(yc,
          mot_cach(r"If $MN$ is a diameter of $\left(C\right)$ with $M%s$, then $N%s$ || The diameter of $\left(C\right)$ through $M%s$ has its other endpoint at $N%s$") % (_toado7(*M), _toado7(p - u, q - v),),
          [_ml(7, mot_cach(r"If $MN$ is a diameter of $\left(C\right)$ with $M%s$, then $N%s$ || The diameter of $\left(C\right)$ through $M%s$ has its other endpoint at $N%s$") % (_toado7(*M), _toado7(p + 2 * u, q + 2 * v),))] if list(map(str, (_toado7(*M), _toado7(p + 2 * u, q + 2 * v),))) != list(map(str, (_toado7(*M), _toado7(p - u, q - v),))) else [],
          r"The center $I%s$ is the midpoint of $MN$, so $N%s$." % (I, _toado7(p - u, q - v),))
    _nd7(yc,
          mot_cach(r"The line $y = %d$ is a tangent to the circle $\left(C\right)$ || The circle $\left(C\right)$ and the line $y = %d$ have exactly one common point") % (q + R,),
          [_ml(5, mot_cach(r"The line $y = %d$ is a tangent to the circle $\left(C\right)$ || The circle $\left(C\right)$ and the line $y = %d$ have exactly one common point") % (q,))] if list(map(str, (q,))) != list(map(str, (q + R,))) else [],
          r"The line $y = k$ is tangent to $\left(C\right)$ when its distance from $I%s$ is $%d$, that is, $k = %d$ or $k = %d$." % (I, R, q + R, q - R,))
    _nd7(yc,
          mot_cach(r"The point $K%s$ is inside the circle $\left(C\right)$ || The circle $\left(C\right)$ contains the point $K%s$ in its interior") % (_toado7(p + 1, q + 2),),
          [_ml(5, mot_cach(r"The point $K%s$ is outside the circle $\left(C\right)$ || The circle $\left(C\right)$ does not contain the point $K%s$ in its interior") % (_toado7(p + 1, q + 2),))],
          r"$IK^2 = 5 < %d = R^2$." % (R * R,))
    _nd7(yd,
          mot_cach(r"The circle $\left(C\right)$ meets the y-axis at two distinct points || The y-axis and the circle $\left(C\right)$ have two distinct common points"),
          [_ml(6, mot_cach(r"The circle $\left(C\right)$ has no common point with the y-axis || The y-axis neither meets nor touches the circle $\left(C\right)$"))],
          r"$d\left(I;\ Oy\right) = %d < R = %d$." % (abs(p), R,))
    _nd7(yd,
          mot_cach(r"For every point $N$ on $\left(E\right)$ but not on $Ox$, triangle $NF_1F_2$ ($F_1$, $F_2$ being the two foci) has perimeter $%d$ || Let $F_1$, $F_2$ be the two foci of $\left(E\right)$. If $N$ is on $\left(E\right)$ but not on $Ox$, then the perimeter of triangle $NF_1F_2$ is $%d$") % (2 * A + 2 * c,),
          [_ml(3, mot_cach(r"For every point $N$ on $\left(E\right)$ but not on $Ox$, triangle $NF_1F_2$ ($F_1$, $F_2$ being the two foci) has perimeter $%d$ || Let $F_1$, $F_2$ be the two foci of $\left(E\right)$. If $N$ is on $\left(E\right)$ but not on $Ox$, then the perimeter of triangle $NF_1F_2$ is $%d$") % (2 * A + c,))] if list(map(str, (2 * A + c,))) != list(map(str, (2 * A + 2 * c,))) else [],
          r"The perimeter is $\left(NF_1 + NF_2\right) + F_1F_2 = 2a + 2c = %d + %d = %d$." % (2 * A, 2 * c, 2 * A + 2 * c,))
    _nd7(yd,
          mot_cach(r"As the point $N$ moves on $\left(C\right)$, the greatest distance from $O$ to $N$ is $%s$ || The distance from $O$ to the point of $\left(C\right)$ farthest from $O$ is $%s$") % (oxa,),
          [mot_cach(r"As the point $N$ moves on $\left(C\right)$, the greatest distance from $O$ to $N$ is $%s$ || The distance from $O$ to the point of $\left(C\right)$ farthest from $O$ is $%s$") % (_can7(oi),)] if list(map(str, (_can7(oi),))) != list(map(str, (oxa,))) else [],
          r"$ON \le OI + IN$, where $OI = %s$, $IN = %d$; equality holds when $I$ is between $O$ and $N$." % (_can7(oi), R,))
    return ("In the coordinate plane $Oxy$, given the circle $\\left(C\\right): %s$ and the ellipse $\\left(E\\right): %s$." % (_tron7(p, q, R * R), _pt_elip7(A * A, B * B)),
            [ya, yb, yc, yd])


def L10_C7_TF_B_01(socau, socot=1):
    r"""Đúng/Sai - đường tròn trong mặt phẳng toạ độ; elip."""
    # a) NB: tâm, bán kính, điểm thuộc đường tròn
    # b) TH: tiêu cự, trục lớn, tiêu điểm của elip
    # c) VD: tiếp tuyến, vị trí của gốc toạ độ
    # d) VDC: dây cung trên trục hoành, đếm giá trị nguyên của m
    return _tf7(socau, _tf_b7)


def _tf_c7():
    A, B, C = _tam_giac7()
    n = (C[0] - B[0], C[1] - B[1])
    if not n[0] or not n[1] or (B[0] + C[0]) % 2 or (B[1] + C[1]) % 2:
        return None
    M = ((B[0] + C[0]) // 2, (B[1] + C[1]) // 2)
    u = (M[0] - A[0], M[1] - A[1])
    S2 = abs((B[0] - A[0]) * (C[1] - A[1]) - (C[0] - A[0]) * (B[1] - A[1]))
    bc = _rut_gon7(n[1], -n[0], -(n[1] * B[0] - n[0] * B[1]))
    cao = _rut_gon7(n[0], n[1], -(n[0] * A[0] + n[1] * A[1]))
    ttr = _rut_gon7(n[0], n[1], -(n[0] * M[0] + n[1] * M[1]))
    tty = _rut_gon7(u[1], -u[0], -(u[1] * A[0] - u[0] * A[1])) if u[0] or u[1] else None
    ss = _rut_gon7(n[1], -n[0], -(n[1] * A[0] - n[0] * A[1]))
    if tty is None or len({cao, ttr, tty}) < 3 or 0 in M or M == A:
        return None
    G3 = (A[0] + B[0] + C[0], A[1] + B[1] + C[1])
    BC2 = n[0] ** 2 + n[1] ** 2
    ya = ([_dg7("The line $BC$ has a direction vector $\\overrightarrow{u} = %s$" % _toado7(*n), r"$\overrightarrow{BC} = %s$." % _toado7(*n)),
           _dg7("The line $BC$ has a normal vector $\\overrightarrow{n} = %s$" % _toado7(n[1], -n[0]),
                "$\\overrightarrow{BC} = %s$ is perpendicular to $\\overrightarrow{n}$." % _toado7(*n)),
           _dg7("The midpoint of the segment $BC$ is $M%s$" % _toado7(*M), r"$\dfrac{%s}{2} = %d$; $\dfrac{%s}{2} = %d$."
                % (_tong7(B[0], C[0]), M[0], _tong7(B[1], C[1]), M[1]))],
          [_sg7(_ml(1, "The line $BC$ has a direction vector $\\overrightarrow{u} = %s$" % _toado7(n[1], -n[0])),
                "That is a normal vector; $\\overrightarrow{BC} = %s$." % _toado7(*n)),
           _sg7(_ml(1, "The line $BC$ has a normal vector $\\overrightarrow{n} = %s$" % _toado7(*n)), "That is $\\overrightarrow{BC}$, a direction vector."),
           _sg7(_ml(7, "The midpoint of the segment $BC$ is $M%s$" % _toado7(B[0] + C[0], B[1] + C[1])), "We still have to divide by $2$: $M%s$." % _toado7(*M))])
    yb = ([_dg7("The line $BC$ has equation %s" % _dt7(*bc), "The coordinates of $B$ and $C$ both satisfy this equation."),
           _dg7("The line passing through $A$ and parallel to $BC$ has equation %s" % _dt7(*ss), "This line has the same normal vector as $BC$ and passes through $A$."),
           _dg7("The length of the segment $BC$ is $%s$" % _can7(BC2), r"$BC = \sqrt{%s^2 + %s^2} = %s$." % (_so7(n[0]), _so7(n[1]), _can7(BC2)))],
          [_sg7(_ml(4, "The line $BC$ has equation %s" % _dt7(*ss)), "That line passes through $A$ and is parallel to $BC$; $BC$ has equation %s." % _dt7(*bc)),
           _sg7(_ml(1, "The line passing through $A$ and parallel to $BC$ has equation %s" % _dt7(*cao)), "That line is perpendicular to $BC$; the correct equation is %s." % _dt7(*ss)),
           _sg7(_ml(10, "The length of the segment $BC$ is $%d$" % (abs(n[0]) + abs(n[1]))), r"$BC = \sqrt{%s^2 + %s^2} = %s$." % (_so7(n[0]), _so7(n[1]), _can7(BC2)))])
    yc = ([_dg7("The altitude from $A$ of triangle $ABC$ has equation %s" % _dt7(*cao), "The altitude passes through $A$ and has $\\overrightarrow{BC} = %s$ as a normal vector." % _toado7(*n)),
           _dg7("The median from $A$ of triangle $ABC$ has equation %s" % _dt7(*tty), "The median passes through $A$ and the midpoint $M%s$ of $BC$." % _toado7(*M)),
           _dg7("The perpendicular bisector of the segment $BC$ has equation %s" % _dt7(*ttr), "The perpendicular bisector passes through $M%s$ and has $\\overrightarrow{BC} = %s$ as a normal vector."
                % (_toado7(*M), _toado7(*n)))],
          [_sg7(_ml(5, "The altitude from $A$ of triangle $ABC$ has equation %s" % _dt7(*tty)), "That is the median from $A$; the altitude is %s." % _dt7(*cao)),
           _sg7(_ml(5, "The median from $A$ of triangle $ABC$ has equation %s" % _dt7(*cao)), "That is the altitude from $A$; the median is %s." % _dt7(*tty)),
           _sg7(_ml(5, "The perpendicular bisector of the segment $BC$ has equation %s" % _dt7(*cao)), "That line passes through $A$ and not through the midpoint of $BC$; the perpendicular bisector is %s." % _dt7(*ttr))])
    tich = (B[0] - A[0]) * (C[0] - A[0]) + (B[1] - A[1]) * (C[1] - A[1])
    D = (A[0] + C[0] - B[0], A[1] + C[1] - B[1])
    goc = "right" if tich == 0 else ("acute" if tich > 0 else "obtuse")
    giai_s = r"$S = \dfrac{1}{2}\cdot BC\cdot d\left(A;\ BC\right) = %s$." % _xx7(S2 / 2.0)
    yd = ([_dg7("The area of triangle $ABC$ is $%s$" % _xx7(S2 / 2.0), giai_s),
           _dg7("The angle $A$ of triangle $ABC$ is %s" % goc, r"$\overrightarrow{AB}\cdot\overrightarrow{AC} = %d$." % tich),
           _dg7("The quadrilateral $ABCD$ is a parallelogram when $D%s$" % _toado7(*D), r"$\overrightarrow{AD} = \overrightarrow{BC} = %s$." % _toado7(*n))],
          [_sg7(_ml(6, "The area of triangle $ABC$ is $%d$" % S2), giai_s),
           _sg7(_ml(11, "The angle $A$ of triangle $ABC$ is %s" % ("obtuse" if goc != "obtuse" else "acute")), "$\\overrightarrow{AB}\\cdot\\overrightarrow{AC} = %d$, so angle $A$ is %s." % (tich, goc)),
           _sg7(_ml(12, "The quadrilateral $ABCD$ is a parallelogram when $D%s$" % _toado7(A[0] + B[0] - C[0], A[1] + B[1] - C[1])),
                "We need $\\overrightarrow{AD} = \\overrightarrow{BC}$, which gives $D%s$." % _toado7(*D))])
    # THÊM 29/12/2026 (cô Lan: mỗi ý nên có nhiều hơn 3 phát biểu đúng, 3 phát biểu sai)
    sbc = math.isqrt(BC2)
    kca = _ps7x(S2, sbc) if sbc * sbc == BC2 else r"\dfrac{%d}{\sqrt{%d}}" % (S2, BC2)
    kcs = _ps7x(2 * S2, sbc) if sbc * sbc == BC2 else r"\dfrac{%d}{\sqrt{%d}}" % (2 * S2, BC2)
    w = (C[0] - A[0], C[1] - A[1])
    v1 = (B[0] - A[0], B[1] - A[1])
    tb = _rut_gon7(2 * n[1], -2 * n[0], -(n[1] * (A[0] + B[0]) - n[0] * (A[1] + B[1])))
    hb = _rut_gon7(w[0], w[1], -(w[0] * B[0] + w[1] * B[1]))
    hbs = _rut_gon7(w[1], -w[0], -(w[1] * B[0] - w[0] * B[1]))
    tich0 = v1[0] * w[0] + v1[1] * w[1]
    vta = "lies outside" if tich0 > 0 else ("lies on" if tich0 == 0 else "lies inside")
    vts = "lies inside" if tich0 > 0 else "lies outside"
    _nd7(ya,
          mot_cach(r"The vector $\overrightarrow{AB}$ has coordinates $%s$ || We have $\overrightarrow{AB} = %s$") % (_toado7(*v1),),
          [_ml(80, mot_cach(r"The vector $\overrightarrow{AB}$ has coordinates $%s$ || We have $\overrightarrow{AB} = %s$") % (_toado7(-v1[0], -v1[1]),))] if list(map(str, (_toado7(-v1[0], -v1[1]),))) != list(map(str, (_toado7(*v1),))) else [],
          r"Subtracting the coordinates of $A$ from those of $B$ gives $%s$." % (_toado7(*v1),))
    _nd7(ya,
          mot_cach(r"The line $BC$ passes through the point $K%s$ || The three points $B$, $C$, $K%s$ are collinear") % (_toado7(C[0] + n[0], C[1] + n[1]),),
          [_ml(5, mot_cach(r"The line $BC$ passes through the point $K%s$ || The three points $B$, $C$, $K%s$ are collinear") % (_toado7(A[0] + n[0], A[1] + n[1]),))] if list(map(str, (_toado7(A[0] + n[0], A[1] + n[1]),))) != list(map(str, (_toado7(C[0] + n[0], C[1] + n[1]),))) else [],
          r"$K$ is on $BC$ if and only if $\overrightarrow{BK}$ is parallel to $\overrightarrow{BC} = %s$." % (_toado7(*n),))
    _nd7(ya,
          mot_cach(r"The centroid of triangle $ABC$ is $G\left(%s;\ %s\right)$ || Triangle $ABC$ has centroid $G\left(%s;\ %s\right)$") % (_ps7x(G3[0], 3), _ps7x(G3[1], 3),),
          [_ml(7, mot_cach(r"The centroid of triangle $ABC$ is $G\left(%s;\ %s\right)$ || Triangle $ABC$ has centroid $G\left(%s;\ %s\right)$") % (_ps7x(G3[0], 1), _ps7x(G3[1], 1),))] if list(map(str, (_ps7x(G3[0], 1), _ps7x(G3[1], 1),))) != list(map(str, (_ps7x(G3[0], 3), _ps7x(G3[1], 3),))) else [],
          r"The coordinates of the centroid are the averages of those of the three vertices: $\dfrac{%d}{3}$ and $\dfrac{%d}{3}$." % (G3[0], G3[1],))
    _nd7(yb,
          mot_cach(r"The distance from $A$ to the line $BC$ is $%s$ || The point $A$ is at a distance of $%s$ from the line $BC$") % (kca,),
          [mot_cach(r"The distance from $A$ to the line $BC$ is $%s$ || The point $A$ is at a distance of $%s$ from the line $BC$") % (kcs,)] if list(map(str, (kcs,))) != list(map(str, (kca,))) else [],
          r"The line $BC$ has equation %s; the distance formula gives $%s$." % (_dt7(*bc), kca,))
    _nd7(yb,
          mot_cach(r"A parametric equation of the line $BC$ is %s || The line $BC$ has the parametric equation %s") % (_pt_tham_so(B[0], B[1], n[0], n[1]),),
          [_ml(9, mot_cach(r"A parametric equation of the line $BC$ is %s || The line $BC$ has the parametric equation %s") % (_pt_tham_so(n[0], n[1], B[0], B[1]),))] if bc[2] and list(map(str, (_pt_tham_so(n[0], n[1], B[0], B[1]),))) != list(map(str, (_pt_tham_so(B[0], B[1], n[0], n[1]),))) else [],
          r"The line $BC$ passes through $B%s$ and has the direction vector $\overrightarrow{BC} = %s$." % (_toado7(*B), _toado7(*n),))
    _nd7(yb,
          mot_cach(r"The side $AB$ has length $%s$ || The distance between the two points $A$ and $B$ is $%s$") % (_can7(v1[0] ** 2 + v1[1] ** 2),),
          [mot_cach(r"The side $AB$ has length $%s$ || The distance between the two points $A$ and $B$ is $%s$") % (_can7(w[0] ** 2 + w[1] ** 2),)] if list(map(str, (_can7(w[0] ** 2 + w[1] ** 2),))) != list(map(str, (_can7(v1[0] ** 2 + v1[1] ** 2),))) else [],
          r"$AB = \sqrt{%s^2 + %s^2} = %s$." % (_so7(v1[0]), _so7(v1[1]), _can7(v1[0] ** 2 + v1[1] ** 2),))
    _nd7(yc,
          mot_cach(r"The line through the midpoint of $AB$ and the midpoint of $AC$ has equation %s || The midline of triangle $ABC$ corresponding to the side $BC$ lies on the line %s") % (_dt7(*tb),),
          [_ml(4, mot_cach(r"The line through the midpoint of $AB$ and the midpoint of $AC$ has equation %s || The midline of triangle $ABC$ corresponding to the side $BC$ lies on the line %s") % (_dt7(*ss),))] if list(map(str, (_dt7(*ss),))) != list(map(str, (_dt7(*tb),))) else [],
          r"This line is parallel to $BC$ and passes through the midpoint of $AB$: %s." % (_dt7(*tb),))
    _nd7(yc,
          mot_cach(r"The altitude from $B$ of triangle $ABC$ has equation %s || The line %s contains the altitude from the vertex $B$ of triangle $ABC$") % (_dt7(*hb),),
          [_ml(1, mot_cach(r"The altitude from $B$ of triangle $ABC$ has equation %s || The line %s contains the altitude from the vertex $B$ of triangle $ABC$") % (_dt7(*hbs),))] if list(map(str, (_dt7(*hbs),))) != list(map(str, (_dt7(*hb),))) else [],
          r"The altitude from $B$ has $\overrightarrow{AC} = %s$ as a normal vector: %s." % (_toado7(*w), _dt7(*hb),))
    _nd7(yc,
          mot_cach(r"The circle with diameter $BC$ has equation $%s$ || The equation of the circle having $BC$ as a diameter is $%s$") % (_tron7(M[0], M[1], BC2 // 4),),
          [_ml(4, mot_cach(r"The circle with diameter $BC$ has equation $%s$ || The equation of the circle having $BC$ as a diameter is $%s$") % (_tron7(M[0], M[1], BC2),))] if list(map(str, (_tron7(M[0], M[1], BC2),))) != list(map(str, (_tron7(M[0], M[1], BC2 // 4),))) else [],
          r"The center is the midpoint $M%s$ of $BC$ and $R^2 = \dfrac{BC^2}{4} = %d$." % (_toado7(*M), BC2 // 4,))
    _nd7(yd,
          mot_cach(r"The point $A$ %s the circle with diameter $BC$ || Relative to the circle with diameter $BC$, the point $A$ %s that circle") % (vta,),
          [_ml(11, mot_cach(r"The point $A$ %s the circle with diameter $BC$ || Relative to the circle with diameter $BC$, the point $A$ %s that circle") % (vts,))] if list(map(str, (vts,))) != list(map(str, (vta,))) else [],
          r"$\overrightarrow{AB}\cdot\overrightarrow{AC} = %d$, so the angle $\widehat{BAC}$ is equal to, less than or greater than $90^\circ$ according as this product is $0$, positive or negative; the position of $A$ follows." % (tich0,))
    _nd7(yd,
          mot_cach(r"The point on the axis $Ox$ equidistant from $B$ and $C$ has x-coordinate $%s$ || On the axis $Ox$, the point equidistant from $B$ and $C$ has x-coordinate $%s$") % (_ps7x(-ttr[2], ttr[0]),),
          [_ml(80, mot_cach(r"The point on the axis $Ox$ equidistant from $B$ and $C$ has x-coordinate $%s$ || On the axis $Ox$, the point equidistant from $B$ and $C$ has x-coordinate $%s$") % (_ps7x(ttr[2], ttr[0]),))] if list(map(str, (_ps7x(ttr[2], ttr[0]),))) != list(map(str, (_ps7x(-ttr[2], ttr[0]),))) else [],
          r"That point is the intersection of $Ox$ and the perpendicular bisector %s of $BC$; $y = 0$ gives $x = %s$." % (_dt7(*ttr), _ps7x(-ttr[2], ttr[0]),))
    _nd7(yd,
          mot_cach(r"Let $G$ be the centroid of triangle $ABC$; then triangle $GBC$ has area $%s$ || Triangle $GBC$, where $G$ is the centroid of triangle $ABC$, has area $%s$") % (_ps7x(S2, 6),),
          [mot_cach(r"Let $G$ be the centroid of triangle $ABC$; then triangle $GBC$ has area $%s$ || Triangle $GBC$, where $G$ is the centroid of triangle $ABC$, has area $%s$") % (_ps7x(S2, 4),)] if list(map(str, (_ps7x(S2, 4),))) != list(map(str, (_ps7x(S2, 6),))) else [],
          r"The distance from $G$ to $BC$ is $\dfrac{1}{3}$ of the distance from $A$ to $BC$, so $S_{GBC} = \dfrac{1}{3}S_{ABC} = %s$." % (_ps7x(S2, 6),))
    return "In the coordinate plane $Oxy$, given triangle $ABC$ with $A%s$, $B%s$, $C%s$." % (_toado7(*A), _toado7(*B), _toado7(*C)), [ya, yb, yc, yd]


def L10_C7_TF_C_01(socau, socot=1):
    r"""Đúng/Sai - tam giác trong mặt phẳng toạ độ: cạnh, đường cao, trung tuyến, trung trực, diện tích."""
    # a) NB: vectơ của BC, trung điểm
    # b) TH: phương trình BC, đường thẳng song song, độ dài
    # c) VD: đường cao, trung tuyến, trung trực
    # d) VDC: diện tích, góc A, hình bình hành
    return _tf7(socau, _tf_c7)


def _tf_d7():
    a, b, R = _k0(-5, 5), _k0(-5, 5), random.randint(2, 7)
    c = a * a + b * b - R * R
    if not c or abs(a) == abs(b) or R in (abs(a), abs(b)):
        return None
    s, dx, dy = a * a + b * b, abs(b), abs(a)      # khoảng cách từ I đến Ox, Oy
    I = _toado7(a, b)
    O = "inside" if s < R * R else "outside"
    ya = ([_dg7("The circle $\\left(C\\right)$ has center $I%s$" % I, "$-2a = %d$, $-2b = %d$, so $a = %d$, $b = %d$." % (-2 * a, -2 * b, a, b)),
           _dg7("The circle $\\left(C\\right)$ has radius $%d$" % R, r"$R = \sqrt{%d + %d - %s} = %d$." % (a * a, b * b, _so7(c), R)),
           _dg7("The equation of $\\left(C\\right)$ can be written in the form $%s$" % _tron7(a, b, R * R), "Center $I%s$, radius $R = %d$." % (I, R))],
          [_sg7(_ml(1, "The circle $\\left(C\\right)$ has center $I%s$" % _toado7(-a, -b)), "$-2a = %d$, $-2b = %d$, so the center is $I%s$." % (-2 * a, -2 * b, I)),
           _sg7(_ml(2, "The circle $\\left(C\\right)$ has radius $%d$" % (R * R)), "$R^2 = %d$, so $R = %d$." % (R * R, R)),
           _sg7(_ml(1, "The equation of $\\left(C\\right)$ can be written in the form $%s$" % _tron7(-a, -b, R * R)), "The correct equation is $%s$." % _tron7(a, b, R * R))])
    yb = ([_dg7("The origin $O$ lies %s the circle $\\left(C\\right)$" % O, r"$IO^2 = %d$, $R^2 = %d$." % (s, R * R)),
           _dg7("The distance from the center of $\\left(C\\right)$ to the axis $Ox$ is $%d$" % dx, "That distance is the absolute value of the y-coordinate of the center $I%s$." % I),
           _dg7("The point $M%s$ lies on the circle $\\left(C\\right)$" % _toado7(a + R, b), r"$IM = %d = R$." % R)],
          [_sg7(_ml(10, "The origin $O$ lies %s the circle $\\left(C\\right)$" % ("outside" if O == "inside" else "inside")), "$IO^2 = %d$, $R^2 = %d$, so $O$ lies %s the circle." % (s, R * R, O)),
           _sg7(_ml(11, "The distance from the center of $\\left(C\\right)$ to the axis $Ox$ is $%d$" % dy), "That is the distance to the axis $Oy$; the distance to the axis $Ox$ is $%d$." % dx),
           _sg7(_ml(9, "The point $M%s$ lies on the circle $\\left(C\\right)$" % _toado7(a + R, b + 1)), r"$IM^2 = %d + 1 = %d \ne %d$." % (R * R, R * R + 1, R * R))])
    vx = "meets the axis $Ox$ at two distinct points" if dx < R else "has no common point with the axis $Ox$"
    vx_s = "has no common point with the axis $Ox$" if dx < R else "meets the axis $Ox$ at two distinct points"
    yc = ([_dg7("The line $x = %d$ is tangent to the circle $\\left(C\\right)$" % (a + R), "The distance from $I$ to that line is $%d = R$." % R),
           _dg7("The circle $\\left(C\\right)$ %s" % vx, r"$d\left(I;\ Ox\right) = %d$, $R = %d$." % (dx, R)),
           _dg7("The tangent to $\\left(C\\right)$ at the point $N%s$ has equation $y = %d$" % (_toado7(a, b + R), b + R),
                "$\\overrightarrow{IN} = %s$ is a normal vector of the tangent." % _toado7(0, R))],
          [_sg7(_ml(5, "The line $x = %d$ is tangent to the circle $\\left(C\\right)$" % a), "That line passes through the center $I$, so it meets the circle at two points."),
           _sg7(_ml(5, "The circle $\\left(C\\right)$ %s" % vx_s), r"$d\left(I;\ Ox\right) = %d$, $R = %d$." % (dx, R)),
           _sg7(_ml(1, "The tangent to $\\left(C\\right)$ at the point $N%s$ has equation $x = %d$" % (_toado7(a, b + R), a)),
                "$\\overrightarrow{IN} = %s$ is a normal vector, so the tangent is $y = %d$." % (_toado7(0, R), b + R))])
    # d) VDC: m trong x^2 + y^2 - 2ax - 2by + m = 0 ; điểm xa nhất, gần nhất
    g = s - 1
    P = random.choice(PYTAGO5_7[:2])
    N = (a + 2 * P[0], b + 2 * P[1])             # IN = 10 > R
    yd = ([_dg7("There are exactly $%d$ positive integers $m$ for which $%s + m = 0$ is the equation of a circle" % (g, _tron_khai_trien(a, b, 0)[:-4]),
                "Condition: $%d + %d - m > 0 \\Leftrightarrow m < %d$." % (a * a, b * b, s)),
           _dg7("The greatest distance from the point $N%s$ to a point of $\\left(C\\right)$ is $%d$" % (_toado7(*N), 10 + R), "$IN = 10$, so the greatest distance is $IN + R = %d$." % (10 + R)),
           _dg7("The least distance from the point $N%s$ to a point of $\\left(C\\right)$ is $%d$" % (_toado7(*N), 10 - R),
                "$IN = 10 > R$, so the least distance is $IN - R = %d$." % (10 - R))],
          [_sg7(_ml(6, "There are exactly $%d$ positive integers $m$ for which $%s + m = 0$ is the equation of a circle" % (s, _tron_khai_trien(a, b, 0)[:-4])),
                "The condition $m < %d$ gives $%d$ integers." % (s, g)),
           _sg7(_ml(13, "The greatest distance from the point $N%s$ to a point of $\\left(C\\right)$ is $10$" % _toado7(*N)), "$IN = 10$; the greatest distance is $IN + R = %d$." % (10 + R)),
           _sg7(_ml(13, "The least distance from the point $N%s$ to a point of $\\left(C\\right)$ is $%d$" % (_toado7(*N), R)), "$IN = 10$; the least distance is $IN - R = %d$." % (10 - R))]
          if R != 5 else
          [_sg7(_ml(6, "There are exactly $%d$ positive integers $m$ for which $%s + m = 0$ is the equation of a circle" % (s, _tron_khai_trien(a, b, 0)[:-4])),
                "The condition $m < %d$ gives $%d$ integers." % (s, g)),
           _sg7(_ml(13, "The greatest distance from the point $N%s$ to a point of $\\left(C\\right)$ is $10$" % _toado7(*N)), "$IN = 10$; the greatest distance is $IN + R = %d$." % (10 + R)),
           _sg7(_ml(13, "The least distance from the point $N%s$ to a point of $\\left(C\\right)$ is $10$" % _toado7(*N)), "$IN = 10$; the least distance is $IN - R = %d$." % (10 - R))])
    # THÊM 29/12/2026 (cô Lan: mỗi ý nên có nhiều hơn 3 phát biểu đúng, 3 phát biểu sai)
    vy = "meets the axis $Oy$ at two distinct points" if dy < R else "has no common point with the axis $Oy$"
    vy_s = "has no common point with the axis $Oy$" if dy < R else "meets the axis $Oy$ at two distinct points"
    _nd7(ya,
          mot_cach(r"When the equation of $\left(C\right)$ is written as $x^2 + y^2 - 2ax - 2by + c = 0$, we have $c = %d$ || In the form $x^2 + y^2 - 2ax - 2by + c = 0$ of the equation of $\left(C\right)$, the coefficient $c$ equals $%d$") % (c,),
          [_ml(80, mot_cach(r"When the equation of $\left(C\right)$ is written as $x^2 + y^2 - 2ax - 2by + c = 0$, we have $c = %d$ || In the form $x^2 + y^2 - 2ax - 2by + c = 0$ of the equation of $\left(C\right)$, the coefficient $c$ equals $%d$") % (-c,))] if list(map(str, (-c,))) != list(map(str, (c,))) else [],
          r"The constant term on the left-hand side is $%d$." % (c,))
    _nd7(ya,
          mot_cach(r"The diameter of the circle $\left(C\right)$ is $%d$ || The circle $\left(C\right)$ has a diameter of length $%d$") % (2 * R,),
          [_ml(7, mot_cach(r"The diameter of the circle $\left(C\right)$ is $%d$ || The circle $\left(C\right)$ has a diameter of length $%d$") % (R,))] if list(map(str, (R,))) != list(map(str, (2 * R,))) else [],
          r"$R = %d$, so the diameter is $%d$." % (R, 2 * R,))
    _nd7(ya,
          mot_cach(r"The x-coordinate of the center of the circle $\left(C\right)$ is $%d$ || The center of $\left(C\right)$ has x-coordinate $%d$") % (a,),
          [_ml(3, mot_cach(r"The x-coordinate of the center of the circle $\left(C\right)$ is $%d$ || The center of $\left(C\right)$ has x-coordinate $%d$") % (-2 * a,))] if list(map(str, (-2 * a,))) != list(map(str, (a,))) else [],
          r"The coefficient of $x$ is $-2a = %d$, so $a = %d$." % (-2 * a, a,))
    _nd7(yb,
          mot_cach(r"The distance from the center of $\left(C\right)$ to the axis $Oy$ is $%d$ || The center of $\left(C\right)$ is at a distance of $%d$ from the axis $Oy$") % (dy,),
          [_ml(11, mot_cach(r"The distance from the center of $\left(C\right)$ to the axis $Oy$ is $%d$ || The center of $\left(C\right)$ is at a distance of $%d$ from the axis $Oy$") % (dx,))] if list(map(str, (dx,))) != list(map(str, (dy,))) else [],
          r"That distance is the absolute value of the x-coordinate of the center $I%s$." % (I,))
    _nd7(yb,
          mot_cach(r"The distance from the origin $O$ to the center of $\left(C\right)$ is $%s$ || The center of $\left(C\right)$ is at a distance of $%s$ from the origin $O$") % (_can7(s),),
          [_ml(2, mot_cach(r"The distance from the origin $O$ to the center of $\left(C\right)$ is $%s$ || The center of $\left(C\right)$ is at a distance of $%s$ from the origin $O$") % (s,))] if list(map(str, (s,))) != list(map(str, (_can7(s),))) else [],
          r"$OI = \sqrt{%s^2 + %s^2} = %s$." % (_so7(a), _so7(b), _can7(s),))
    _nd7(yb,
          mot_cach(r"The point $K%s$ is inside the circle $\left(C\right)$ || The circle $\left(C\right)$ contains the point $K%s$ in its interior") % (_toado7(a, b + 1),),
          [_ml(10, mot_cach(r"The point $K%s$ is outside the circle $\left(C\right)$ || The circle $\left(C\right)$ does not contain the point $K%s$ in its interior") % (_toado7(a, b + 1),))],
          r"$IK = 1 < R = %d$." % (R,))
    _nd7(yc,
          mot_cach(r"The line $y = %d$ cuts $\left(C\right)$ in a chord of length $%d$ || The chord that $\left(C\right)$ cuts off on the line $y = %d$ has length $%d$") % (b, 2 * R,),
          [_ml(6, mot_cach(r"The line $y = %d$ cuts $\left(C\right)$ in a chord of length $%d$ || The chord that $\left(C\right)$ cuts off on the line $y = %d$ has length $%d$") % (b, R,))] if list(map(str, (b, R,))) != list(map(str, (b, 2 * R,))) else [],
          r"The line passes through the center $I%s$, so the chord is a diameter of length $%d$." % (I, 2 * R,))
    _nd7(yc,
          mot_cach(r"The circle with the same center as $\left(C\right)$ passing through $O$ has equation $%s$ || The equation of the circle through the origin $O$ with the same center as $\left(C\right)$ is $%s$") % (_tron7(a, b, s),),
          [mot_cach(r"The circle with the same center as $\left(C\right)$ passing through $O$ has equation $%s$ || The equation of the circle through the origin $O$ with the same center as $\left(C\right)$ is $%s$") % (_tron7(a, b, R * R),)] if list(map(str, (_tron7(a, b, R * R),))) != list(map(str, (_tron7(a, b, s),))) else [],
          r"The radius is $OI$ with $OI^2 = %d$." % (s,))
    _nd7(yc,
          mot_cach(r"The circle $\left(C\right)$ %s || As for their relative position, the circle $\left(C\right)$ %s") % (vy,),
          [_ml(5, mot_cach(r"The circle $\left(C\right)$ %s || As for their relative position, the circle $\left(C\right)$ %s") % (vy_s,))] if list(map(str, (vy_s,))) != list(map(str, (vy,))) else [],
          r"$d\left(I;\ Oy\right) = %d$, $R = %d$." % (dy, R,))
    _nd7(yd,
          mot_cach(r"There are exactly $%d$ integers $m$ such that the line $y = m$ meets $\left(C\right)$ at two distinct points || The line $y = m$ meets $\left(C\right)$ at two distinct points for exactly $%d$ integer values of $m$") % (2 * R - 1,),
          [_ml(6, mot_cach(r"There are exactly $%d$ integers $m$ such that the line $y = m$ meets $\left(C\right)$ at two distinct points || The line $y = m$ meets $\left(C\right)$ at two distinct points for exactly $%d$ integer values of $m$") % (2 * R + 1,))] if list(map(str, (2 * R + 1,))) != list(map(str, (2 * R - 1,))) else [],
          r"Condition: the distance from $I$ to the line is less than $R$, that is, $%d < m < %d$; there are $%d$ integers." % (b - R, b + R, 2 * R - 1,))
    _nd7(yd,
          mot_cach(r"The square inscribed in the circle $\left(C\right)$ has area $%d$ || The area of the square whose four vertices are on $\left(C\right)$ is $%d$") % (2 * R * R,),
          [mot_cach(r"The square inscribed in the circle $\left(C\right)$ has area $%d$ || The area of the square whose four vertices are on $\left(C\right)$ is $%d$") % (4 * R * R,)] if list(map(str, (4 * R * R,))) != list(map(str, (2 * R * R,))) else [],
          r"The square has diagonal $2R = %d$, so its area is $\dfrac{%d^2}{2} = %d$." % (2 * R, 2 * R, 2 * R * R,))
    _nd7(yd,
          mot_cach(r"The point of $\left(C\right)$ with the greatest y-coordinate is $%s$ || Among the points of $\left(C\right)$, the point $%s$ has the greatest y-coordinate") % (_toado7(a, b + R),),
          [_ml(11, mot_cach(r"The point of $\left(C\right)$ with the greatest y-coordinate is $%s$ || Among the points of $\left(C\right)$, the point $%s$ has the greatest y-coordinate") % (_toado7(a + R, b),))] if list(map(str, (_toado7(a + R, b),))) != list(map(str, (_toado7(a, b + R),))) else [],
          r"For every point $\left(x;\ y\right)$ of $\left(C\right)$ we have $y \le %d$, with equality when $x = %d$." % (b + R, a,))
    return "In the coordinate plane $Oxy$, given the circle $\\left(C\\right): %s$." % _tron_khai_trien(a, b, c), [ya, yb, yc, yd]


def L10_C7_TF_D_01(socau, socot=1):
    r"""Đúng/Sai - đường tròn cho ở dạng khai triển: tâm, bán kính, vị trí tương đối, tiếp tuyến."""
    # a) NB: tâm, bán kính, dạng bình phương
    # b) TH: vị trí của điểm, khoảng cách từ tâm đến Ox
    # c) VD: tiếp tuyến, số điểm chung với Ox
    # d) VDC: điều kiện của tham số, khoảng cách lớn nhất, nhỏ nhất
    return _tf7(socau, _tf_d7)


def _tf_e7():
    a, b, c = random.choice(HYP7)
    p = random.randint(1, 10) * 2
    E, F = r"\left(H\right)", r"\left(P\right)"
    H, P = _pt_elip7(a * a, b * b, "-"), r"y^2 = %dx" % (2 * p)
    ya = ([_dg7("The curve $%s$ is a hyperbola" % E, "The equation has the form $\\dfrac{x^2}{a^2} - \\dfrac{y^2}{b^2} = 1$."),
           _dg7("The curve $%s$ is a parabola" % F, "The equation has the form $y^2 = 2px$ with $p > 0$."),
           _dg7("The curve $%s$ passes through the origin $O$" % F, "The coordinates $\\left(0;\\ 0\\right)$ satisfy the equation $%s$." % P)],
          [_sg7(_ml(1, "The curve $%s$ is an ellipse" % E), "The two terms on the left-hand side are subtracted, so $%s$ is a hyperbola." % E),
           _sg7(_ml(1, "The curve $%s$ is a hyperbola" % F), "The equation has the form $y^2 = 2px$, so $%s$ is a parabola." % F),
           _sg7(_ml(11, "The curve $%s$ passes through the origin $O$" % E), "Substituting $x = 0$, $y = 0$ into the equation of $%s$ gives $0 = 1$, which is impossible." % E)])
    yb = ([_dg7("The curve $%s$ has focal length $%d$" % (E, 2 * c), "$c^2 = %d + %d = %d$, so $2c = %d$." % (a * a, b * b, c * c, 2 * c)),
           _dg7("The curve $%s$ has focus $F%s$" % (F, _toado7(p // 2, 0)), "$2p = %d$, so $\\dfrac{p}{2} = %d$." % (2 * p, p // 2)),
           _dg7("The curve $%s$ has directrix $x = -%d$" % (F, p // 2), "$2p = %d$, so the directrix is $x = -\\dfrac{p}{2} = -%d$." % (2 * p, p // 2)),
           _dg7("The curve $%s$ meets the axis $Ox$ at the two points $%s$ and $%s$" % (E, _toado7(-a, 0), _toado7(a, 0)), "Setting $y = 0$ gives $x^2 = %d$." % (a * a))],
          [_sg7(_ml(7, "The curve $%s$ has focal length $%d$" % (E, c)), "$c = %d$, so the focal length is $2c = %d$." % (c, 2 * c)),
           _sg7(_ml(4, "The curve $%s$ has focus $F%s$" % (F, _toado7(p, 0))), "$2p = %d$, so the focus is $F%s$." % (2 * p, _toado7(p // 2, 0))),
           _sg7(_ml(8, "The curve $%s$ has directrix $x = %d$" % (F, p // 2)), "The directrix is $x = -\\dfrac{p}{2} = -%d$." % (p // 2)),
           _sg7(_ml(9, "The curve $%s$ meets the axis $Oy$ at the two points $%s$ and $%s$" % (E, _toado7(0, -b), _toado7(0, b))), "Setting $x = 0$ gives $y^2 = -%d$, which has no solution." % (b * b))])
    # M thuộc (P): x = 2p k^2... lấy x = p/2 * k^2 => y = p k
    k = random.choice([2, 3, 4])
    xm, ym = p // 2 * k * k, p * k
    yc = ([_dg7("For every point $M$ on $%s$, the absolute value of the difference of the distances from $M$ to the two foci is $%d$" % (E, 2 * a), "That value is $2a = %d$." % (2 * a)),
           _dg7("The point $N%s$ lies on $%s$ and its distance from the focus of $%s$ is $%d$" % (_toado7(xm, ym), F, F, xm + p // 2),
                "$%d^2 = %d\\cdot %d$; the distance from $N$ to the focus equals its distance to the directrix: $%d + %d = %d$." % (ym, 2 * p, xm, xm, p // 2, xm + p // 2)),
           _dg7("The distance from the focus to the directrix of $%s$ is $%d$" % (F, p), "That distance is $p = %d$." % p)],
          [_sg7(_ml(5, "For every point $M$ on $%s$, the absolute value of the difference of the distances from $M$ to the two foci is $%d$" % (E, 2 * b)), "That value is $2a = %d$." % (2 * a)),
           _sg7(_ml(6, "The point $N%s$ lies on $%s$ and its distance from the focus of $%s$ is $%d$" % (_toado7(xm, ym), F, F, xm)),
                "The distance from $N$ to the focus equals its distance to the directrix: $%d + %d = %d$." % (xm, p // 2, xm + p // 2)),
           _sg7(_ml(7, "The distance from the focus to the directrix of $%s$ is $%d$" % (F, 2 * p)), "That distance is $p = %d$." % p)])
    a2 = random.choice([t for t in ELIP7 if t[2] == c] or [None])
    yd = [[_dg7("The parabola with equation $y^2 = %dx$ has its focus at one of the foci of $%s$" % (4 * c, E),
                "$2p = %d$, so the focus of the parabola is $%s$, which is a focus of $%s$." % (4 * c, _toado7(c, 0), E)),
           _dg7("The circle with center $O$ passing through the two foci of $%s$ has equation $x^2 + y^2 = %d$" % (E, c * c), "The radius is $c = %d$." % c),
           _dg7("The line passing through the focus of $%s$ and perpendicular to $Ox$ cuts $%s$ in a segment of length $%d$" % (F, F, 2 * p),
                "Substituting $x = %d$ gives $y^2 = %d$, $y = \\pm %d$, so the segment has length $%d$." % (p // 2, p * p, p, 2 * p))],
          [_sg7(_ml(1, "The parabola with equation $y^2 = %dx$ has its focus at one of the foci of $%s$" % (2 * c, E)),
                "The focus of the parabola is $%s$, while the two foci of $%s$ are $%s$ and $%s$." % (_toado7(c / 2.0, 0), E, _toado7(-c, 0), _toado7(c, 0))),
           _sg7(_ml(6, "The circle with center $O$ passing through the two foci of $%s$ has equation $x^2 + y^2 = %d$" % (E, a * a)), "The radius is $c = %d$, so the equation is $x^2 + y^2 = %d$." % (c, c * c)),
           _sg7(_ml(4, "The line passing through the focus of $%s$ and perpendicular to $Ox$ cuts $%s$ in a segment of length $%d$" % (F, F, p)),
                "Substituting $x = %d$ gives $y = \\pm %d$, so the segment has length $%d$." % (p // 2, p, 2 * p))]]
    if a2:
        A, B, _ = a2
        yd[0].append(_dg7("The ellipse $%s$ has the same two foci as $%s$" % (_pt_elip7(A * A, B * B), E), "The ellipse has $c^2 = %d - %d = %d$, the hyperbola has $c^2 = %d + %d = %d$."
                          % (A * A, B * B, c * c, a * a, b * b, c * c)))
    # THÊM 29/12/2026 (cô Lan: mỗi ý nên có nhiều hơn 3 phát biểu đúng, 3 phát biểu sai)
    _nd7(ya,
          mot_cach(r"The equation of $\left(H\right)$ is the standard equation of a hyperbola || The curve $\left(H\right)$ is given by the standard equation of a hyperbola"),
          [_ml(1, mot_cach(r"The equation of $\left(H\right)$ is the standard equation of a parabola || The curve $\left(H\right)$ is given by the standard equation of a parabola"))],
          r"The equation has the form $\dfrac{x^2}{a^2} - \dfrac{y^2}{b^2} = 1$ with $a = %d$, $b = %d$." % (a, b,))
    _nd7(ya,
          mot_cach(r"The coordinates of the point $%s$ satisfy the equation of $\left(H\right)$ || The curve $\left(H\right)$ passes through the point $%s$") % (_toado7(a, 0),),
          [_ml(11, mot_cach(r"The coordinates of the point $%s$ satisfy the equation of $\left(H\right)$ || The curve $\left(H\right)$ passes through the point $%s$") % (_toado7(0, b),))] if list(map(str, (_toado7(0, b),))) != list(map(str, (_toado7(a, 0),))) else [],
          r"Substituting $%s$ into the left-hand side gives $1$; substituting $%s$ gives $-1$." % (_toado7(a, 0), _toado7(0, b),))
    _nd7(ya,
          mot_cach(r"Every point of $\left(P\right)$ has a non-negative x-coordinate || The curve $\left(P\right)$ has no point to the left of the axis $Oy$"),
          [_ml(1, mot_cach(r"Every point of $\left(H\right)$ has a non-negative x-coordinate || The curve $\left(H\right)$ has no point to the left of the axis $Oy$"))],
          r"From $y^2 = %dx$ we get $x \ge 0$ for every point of $\left(P\right)$; the point $%s$ is on $\left(H\right)$." % (2 * p, _toado7(-a, 0),))
    _nd7(yb,
          mot_cach(r"The point $%s$ is a focus of $\left(H\right)$ || The curve $\left(H\right)$ has a focus at $%s$") % (_toado7(-c, 0),),
          [_ml(9, mot_cach(r"The point $%s$ is a focus of $\left(H\right)$ || The curve $\left(H\right)$ has a focus at $%s$") % (_toado7(0, -c),))] if list(map(str, (_toado7(0, -c),))) != list(map(str, (_toado7(-c, 0),))) else [],
          r"The two foci of $\left(H\right)$ are on the axis $Ox$: $%s$ and $%s$." % (_toado7(-c, 0), _toado7(c, 0),))
    _nd7(yb,
          mot_cach(r"The point $%s$ lies on $\left(P\right)$ || The curve $\left(P\right)$ passes through the point $%s$") % (_toado7(p // 2, p),),
          [_ml(4, mot_cach(r"The point $%s$ lies on $\left(P\right)$ || The curve $\left(P\right)$ passes through the point $%s$") % (_toado7(p, p),))] if list(map(str, (_toado7(p, p),))) != list(map(str, (_toado7(p // 2, p),))) else [],
          r"For $y = %d$ we get $x = \dfrac{%d^2}{%d} = %d$." % (p, p, 2 * p, p // 2,))
    _nd7(yc,
          mot_cach(r"A point on $\left(P\right)$ at a distance of $%d$ from the focus of $\left(P\right)$ has x-coordinate $%d$ || If a point of $\left(P\right)$ is at a distance of $%d$ from the focus, then its x-coordinate is $%d$") % (5 * (p // 2), 4 * (p // 2),),
          [_ml(6, mot_cach(r"A point on $\left(P\right)$ at a distance of $%d$ from the focus of $\left(P\right)$ has x-coordinate $%d$ || If a point of $\left(P\right)$ is at a distance of $%d$ from the focus, then its x-coordinate is $%d$") % (5 * (p // 2), 5 * (p // 2),))] if list(map(str, (5 * (p // 2), 5 * (p // 2),))) != list(map(str, (5 * (p // 2), 4 * (p // 2),))) else [],
          r"The distance from the point with x-coordinate $x$ to the focus is $x + \dfrac{p}{2} = x + %d$; hence $x = %d$." % (p // 2, 4 * (p // 2),))
    _nd7(yc,
          mot_cach(r"The line $x = %d$ meets $\left(P\right)$ at two points at a distance of $%d$ from each other || The chord that $\left(P\right)$ cuts off on the line $x = %d$ has length $%d$") % (xm, 2 * ym,),
          [_ml(8, mot_cach(r"The line $x = %d$ meets $\left(P\right)$ at two points at a distance of $%d$ from each other || The chord that $\left(P\right)$ cuts off on the line $x = %d$ has length $%d$") % (xm, ym,))] if list(map(str, (xm, ym,))) != list(map(str, (xm, 2 * ym,))) else [],
          r"Substituting $x = %d$ gives $y = \pm %d$, so the two points are $%d$ apart." % (xm, ym, 2 * ym,))
    _nd7(yc,
          mot_cach(r"The line $x = %d$ has no common point with $\left(H\right)$ || No point of $\left(H\right)$ lies on the line $x = %d$") % (a - 1,),
          [_ml(9, mot_cach(r"The line $x = %d$ has no common point with $\left(H\right)$ || No point of $\left(H\right)$ lies on the line $x = %d$") % (a + 1,))] if list(map(str, (a + 1,))) != list(map(str, (a - 1,))) else [],
          r"Every point $\left(x;\ y\right)$ of $\left(H\right)$ satisfies $x^2 \ge %d$; the line $x = m$ has a common point with $\left(H\right)$ when $\left|m\right| \ge %d$." % (a * a, a,))
    _nd7(yd,
          mot_cach(r"The line through a focus of $\left(H\right)$ perpendicular to $Ox$ meets $\left(H\right)$ at two points at a distance of $%s$ from each other || The chord of $\left(H\right)$ through a focus of $\left(H\right)$ perpendicular to $Ox$ has length $%s$") % (_ps7x(2 * b * b, a),),
          [_ml(4, mot_cach(r"The line through a focus of $\left(H\right)$ perpendicular to $Ox$ meets $\left(H\right)$ at two points at a distance of $%s$ from each other || The chord of $\left(H\right)$ through a focus of $\left(H\right)$ perpendicular to $Ox$ has length $%s$") % (_ps7x(b * b, a),))] if list(map(str, (_ps7x(b * b, a),))) != list(map(str, (_ps7x(2 * b * b, a),))) else [],
          r"Substituting $x = %d$ gives $\left|y\right| = \dfrac{b^2}{a} = %s$, so the distance is $%s$." % (c, _ps7x(b * b, a), _ps7x(2 * b * b, a),))
    _nd7(yd,
          mot_cach(r"The focus of the parabola $y^2 = %dx$ coincides with a vertex of $\left(H\right)$ || A vertex of $\left(H\right)$ is the focus of the parabola $y^2 = %dx$") % (4 * a,),
          [_ml(1, mot_cach(r"The focus of the parabola $y^2 = %dx$ coincides with a vertex of $\left(H\right)$ || A vertex of $\left(H\right)$ is the focus of the parabola $y^2 = %dx$") % (2 * a,))] if list(map(str, (2 * a,))) != list(map(str, (4 * a,))) else [],
          r"The vertex of $\left(H\right)$ with positive x-coordinate is $%s$; the parabola has that focus when $\dfrac{p}{2} = %d$, that is, $2p = %d$." % (_toado7(a, 0), a, 4 * a,))
    _nd7(yd,
          mot_cach(r"The circle whose diameter is the segment joining the two vertices of $\left(H\right)$ has equation $x^2 + y^2 = %d$ || The equation of the circle with center $O$ through the two vertices of $\left(H\right)$ is $x^2 + y^2 = %d$") % (a * a,),
          [mot_cach(r"The circle whose diameter is the segment joining the two vertices of $\left(H\right)$ has equation $x^2 + y^2 = %d$ || The equation of the circle with center $O$ through the two vertices of $\left(H\right)$ is $x^2 + y^2 = %d$") % (4 * a * a,)] if list(map(str, (4 * a * a,))) != list(map(str, (a * a,))) else [],
          r"The two vertices are $%s$ and $%s$, so the center is $O$ and the radius is $%d$." % (_toado7(-a, 0), _toado7(a, 0), a,))
    return "In the coordinate plane $Oxy$, given the two curves $%s: %s$ and $%s: %s$." % (E, H, F, P), [ya, yb, yc, yd]


def L10_C7_TF_E_01(socau, socot=1):
    r"""Đúng/Sai - hypebol và parabol: nhận dạng, tiêu điểm, đường chuẩn, tính chất hình học."""
    # a) NB: nhận dạng hypebol, parabol
    # b) TH: tiêu cự, tiêu điểm, đường chuẩn
    # c) VD: tính chất về khoảng cách đến tiêu điểm, đường chuẩn
    # d) VDC: liên hệ giữa các đường, dây qua tiêu điểm
    return _tf7(socau, _tf_e7)


def _tf_f7():
    d, h, R = random.choice([t for t in PYTAGO7 if t[2] in (5, 10, 13)])
    a, b, n = random.choice(PYTAGO5_7[:2])
    b *= random.choice([1, -1])
    xi, yi = random.randint(-6, 6), random.randint(-6, 6)
    c = random.choice([1, -1]) * d * n - (a * xi + b * yi)
    if not c:
        return None
    u, v = random.choice([(0, R), (R, 0), (-R, 0), (0, -R)])
    M, X = (xi + u, yi + v), (xi + (R + 1 if u >= 0 else -R - 1), yi)
    T = (xi + random.choice([1, 2, -1]), yi + random.choice([1, -2, 2]))
    I = _toado7(xi, yi)
    dt = _pt_duong_thang(a, b, c)
    ktc = r"$d\left(I;\ \Delta\right) = \dfrac{\left|%s\right|}{%d} = %d$ (km)." % (_the7(a, b, c, xi, yi), n, d)
    song = _rut_gon7(a, b, -(a * xi + b * yi))
    vuong = _rut_gon7(b, -a, -(b * xi - a * yi))
    IT = (T[0] - xi) ** 2 + (T[1] - yi) ** 2
    ya = ([_dg7("The boundary of the coverage area is the circle with equation $%s$" % _tron7(xi, yi, R * R), "The circle with center $I%s$ and radius $%d$." % (I, R)),
           _dg7("The position $M%s$ lies on the boundary of the coverage area" % _toado7(*M), "$IM = %d$ (km), equal to the coverage radius." % R),
           _dg7("The line $\\Delta$ has a normal vector $\\overrightarrow{n} = %s$" % _toado7(a, b), "The coefficients of $x$, $y$ in the equation of $\\Delta$ are $%d$ and $%d$." % (a, b))],
          [_sg7(_ml(3, "The boundary of the coverage area is the circle with equation $%s$" % _tron7(xi, yi, R)), "The right-hand side must be $R^2 = %d$." % (R * R)),
           _sg7(_ml(6, "The position $M%s$ lies on the boundary of the coverage area" % _toado7(*X)), "$IM = %d$ (km), different from the coverage radius of $%d$ km." % (R + 1, R)),
           _sg7(_ml(9, "The line $\\Delta$ has a normal vector $\\overrightarrow{n} = %s$" % _toado7(-b, a)), "That is a direction vector of $\\Delta$.")])
    yb = ([_dg7("The distance from the transmitter station to the road is $%d$ km" % d, ktc),
           _dg7("The position $T%s$ lies inside the coverage area" % _toado7(*T), r"$IT^2 = %d < %d = R^2$." % (IT, R * R)),
           _dg7("The line passing through the transmitter station and parallel to the road has equation $%s$" % _pt_duong_thang(*song), "This line has the same normal vector as $\\Delta$ and passes through $I$.")],
          [_sg7(_ml(1, "The distance from the transmitter station to the road is $%d$ km" % (d * n)), ktc),
           _sg7(_ml(4, "The position $T%s$ lies outside the coverage area" % _toado7(*T)), "$IT^2 = %d < %d = R^2$, so $T$ lies inside the coverage area." % (IT, R * R)),
           _sg7(_ml(5, "The line passing through the transmitter station and parallel to the road has equation $%s$" % _pt_duong_thang(*vuong)), "That line is perpendicular to $\\Delta$; the correct equation is $%s$." % _pt_duong_thang(*song))])
    yc = ([_dg7("The part of the road inside the coverage area is $%d$ km long" % (2 * h), "The distance from $I$ to $\\Delta$ is $%d$ km, so that part of the road has length $2\\sqrt{%d^2 - %d^2} = %d$ (km)." % (d, R, d, 2 * h)),
           _dg7(r"Part of the road lies inside the coverage area", "The distance from $I$ to $\\Delta$ is $%d$ km, less than the radius of $%d$ km." % (d, R)),
           _dg7(r"The road meets the boundary of the coverage area at two distinct points", "The distance from $I$ to $\\Delta$ is $%d$ km, less than the radius of $%d$ km." % (d, R))],
          [_sg7(_ml(4, "The part of the road inside the coverage area is $%d$ km long" % h), "$\\sqrt{%d^2 - %d^2} = %d$ (km) is one half; that part of the road is $%d$ km long." % (R, d, h, 2 * h)),
           _sg7(_ml(6, r"The whole road lies outside the coverage area"), "The distance from $I$ to $\\Delta$ is $%d$ km, less than the radius of $%d$ km." % (d, R)),
           _sg7(_ml(6, r"The road is tangent to the boundary of the coverage area"), "The distance from $I$ to $\\Delta$ is $%d$ km, different from the radius of $%d$ km." % (d, R))])
    yd = ([_dg7("If the coverage radius is reduced to $%d$ km, the road has exactly one common point with the boundary of the coverage area" % d, "In that case the distance from $I$ to $\\Delta$ equals the radius, so $\\Delta$ is tangent to the boundary circle."),
           _dg7("For the covered part of the road to be at least $%d$ km long, the coverage radius must be $%s$ km or more" % (4 * d, _can7(5 * d * d)),
                "The radius $r$ must satisfy $2\\sqrt{r^2 - %d} \\ge %d \\Leftrightarrow r^2 \\ge %d$." % (d * d, 4 * d, 5 * d * d)),
           _dg7("A car driving along the road at a constant speed of $%d$ km/h is covered for $%s$ hours" % (8 * h, _xx7(0.25)), "The covered part of the road is $%d$ km long, so the time is $\\dfrac{%d}{%d} = %s$ (hours)." % (2 * h, 2 * h, 8 * h, _xx7(0.25)))],
          [_sg7(_ml(6, "If the coverage radius is reduced to $%d$ km, the road has no common point with the boundary of the coverage area" % d), "In that case the distance from $I$ to $\\Delta$ equals the radius, so there is still exactly one common point."),
           _sg7(_ml(12, "For the covered part of the road to be at least $%d$ km long, it is enough for the coverage radius to be $%d$ km or more" % (4 * d, 2 * d)),
                "The radius $r$ must satisfy $2\\sqrt{r^2 - %d} \\ge %d \\Leftrightarrow r^2 \\ge %d$, while $%d^2 = %d$." % (d * d, 4 * d, 5 * d * d, 2 * d, 4 * d * d)),
           _sg7("A car driving along the road at a constant speed of $%d$ km/h is covered for $%s$ hours" % (8 * h, _xx7(0.5)), "The covered part of the road is $%d$ km long, so the time is $\\dfrac{%d}{%d} = %s$ (hours)." % (2 * h, 2 * h, 8 * h, _xx7(0.25)))])
    # THÊM 29/12/2026 (cô Lan: mỗi ý nên có nhiều hơn 3 phát biểu đúng, 3 phát biểu sai)
    if (xi, yi) == (0, 0):
        return None
    _nd7(ya,
          mot_cach(r"The coverage area has a diameter of $%d$ km || The diameter of the coverage area is $%d$ km") % (2 * R,),
          [_ml(10, mot_cach(r"The coverage area has a diameter of $%d$ km || The diameter of the coverage area is $%d$ km") % (R,))] if list(map(str, (R,))) != list(map(str, (2 * R,))) else [],
          r"The coverage radius is $%d$ km, so the diameter is $%d$ km." % (R, 2 * R,))
    _nd7(ya,
          mot_cach(r"The transmitter station is not on the road || The road does not pass through the position of the transmitter station"),
          [_ml(6, mot_cach(r"The transmitter station is on the road || The road passes through the position of the transmitter station"))],
          r"Substituting the coordinates of $I$ into the left-hand side of the equation of $\Delta$ gives $%d \ne 0$." % (a * xi + b * yi + c,))
    _nd7(ya,
          mot_cach(r"The line $\Delta$ has a direction vector $\overrightarrow{u} = %s$ || A direction vector of $\Delta$ is $\overrightarrow{u} = %s$") % (_toado7(b, -a),),
          [_ml(9, mot_cach(r"The line $\Delta$ has a direction vector $\overrightarrow{u} = %s$ || A direction vector of $\Delta$ is $\overrightarrow{u} = %s$") % (_toado7(a, b),))] if list(map(str, (_toado7(a, b),))) != list(map(str, (_toado7(b, -a),))) else [],
          r"$\Delta$ has the normal vector $%s$, so it has the direction vector $%s$." % (_toado7(a, b), _toado7(b, -a),))
    _nd7(yb,
          mot_cach(r"The line through the transmitter station perpendicular to the road has equation $%s$ || The equation of the line through the transmitter station and perpendicular to the road is $%s$") % (_pt_duong_thang(*vuong),),
          [_ml(5, mot_cach(r"The line through the transmitter station perpendicular to the road has equation $%s$ || The equation of the line through the transmitter station and perpendicular to the road is $%s$") % (_pt_duong_thang(*song),))] if list(map(str, (_pt_duong_thang(*song),))) != list(map(str, (_pt_duong_thang(*vuong),))) else [],
          r"This line has the direction vector $%s$ of $\Delta$ as a normal vector and passes through $I%s$." % (_toado7(b, -a), I,))
    _nd7(yb,
          mot_cach(r"The transmitter station is at a distance of $%s$ km from the origin $O$ || The distance from the origin $O$ to the transmitter station is $%s$ km") % (_can7(xi * xi + yi * yi),),
          [_ml(6, mot_cach(r"The transmitter station is at a distance of $%s$ km from the origin $O$ || The distance from the origin $O$ to the transmitter station is $%s$ km") % (xi * xi + yi * yi,))] if list(map(str, (xi * xi + yi * yi,))) != list(map(str, (_can7(xi * xi + yi * yi),))) else [],
          r"$OI = \sqrt{%s^2 + %s^2} = %s$ (km)." % (_so7(xi), _so7(yi), _can7(xi * xi + yi * yi),))
    _nd7(yb,
          mot_cach(r"The position $W%s$ lies outside the coverage area || The position $W%s$ is outside the coverage area") % (_toado7(xi, yi + R + 1),),
          [_ml(4, mot_cach(r"The position $W%s$ lies inside the coverage area || The position $W%s$ is inside the coverage area") % (_toado7(xi, yi + R + 1),))],
          r"$IW = %d$ (km), greater than the radius $%d$ km." % (R + 1, R,))
    _nd7(yc,
          mot_cach(r"On the road, the position nearest to the transmitter station is $%d$ km from the station || The position of the road nearest to the transmitter station is at a distance of $%d$ km from the station") % (d,),
          [mot_cach(r"On the road, the position nearest to the transmitter station is $%d$ km from the station || The position of the road nearest to the transmitter station is at a distance of $%d$ km from the station") % (R,)] if list(map(str, (R,))) != list(map(str, (d,))) else [],
          r"The nearest position is the projection of $I$ onto $\Delta$, at the distance $d\left(I;\ \Delta\right) = %d$ (km) from $I$." % (d,))
    _nd7(yc,
          mot_cach(r"The transmitter station and the two intersections of the road with the boundary of the coverage area are the vertices of a triangle of area $%d$ km$^2$ || Let $B$, $C$ be the two intersections of the road with the boundary of the coverage area; then the area of triangle $IBC$ is $%d$ km$^2$") % (d * h,),
          [_ml(11, mot_cach(r"The transmitter station and the two intersections of the road with the boundary of the coverage area are the vertices of a triangle of area $%d$ km$^2$ || Let $B$, $C$ be the two intersections of the road with the boundary of the coverage area; then the area of triangle $IBC$ is $%d$ km$^2$") % (2 * d * h,))] if list(map(str, (2 * d * h,))) != list(map(str, (d * h,))) else [],
          r"The base is the part of the road of length $%d$ km and the height is $%d$ km, so the area is $\dfrac{1}{2}\cdot %d\cdot %d = %d$ (km$^2$)." % (2 * h, d, 2 * h, d, d * h,))
    _nd7(yc,
          mot_cach(r"Another straight road at a distance of $%d$ km from the transmitter station does not pass through the coverage area || If there is a second straight road $%d$ km from the transmitter station, that road does not pass through the coverage area") % (R + 1,),
          [_ml(6, mot_cach(r"Another straight road at a distance of $%d$ km from the transmitter station does not pass through the coverage area || If there is a second straight road $%d$ km from the transmitter station, that road does not pass through the coverage area") % (R - 1,))] if list(map(str, (R - 1,))) != list(map(str, (R + 1,))) else [],
          r"A road passes through the coverage area when its distance from the station is less than the radius $%d$ km." % (R,))
    _nd7(yd,
          mot_cach(r"If the coverage radius is doubled, the covered part of the road becomes more than twice as long as before || When the coverage radius is doubled, the covered part of the road is longer than twice the original one"),
          [_ml(13, mot_cach(r"If the coverage radius is doubled, the covered part of the road becomes exactly twice as long as before || When the coverage radius is doubled, the covered part of the road is exactly twice the original one"))],
          r"At first the part of the road is $%d$ km long; with radius $%d$ km it is $2\sqrt{%d^2 - %d^2} = 2\sqrt{%d}$ (km) long, more than $%d$ km." % (2 * h, 2 * R, 2 * R, d, 4 * R * R - d * d, 4 * h,))
    _nd7(yd,
          mot_cach(r"For the covered part of the road to be twice as long as now, the coverage radius must be $%s$ km || The covered part of the road is twice as long as now when the coverage radius is $%s$ km") % (_can7(d * d + 4 * h * h),),
          [_ml(13, mot_cach(r"For the covered part of the road to be twice as long as now, the coverage radius must be $%s$ km || The covered part of the road is twice as long as now when the coverage radius is $%s$ km") % (2 * R,))] if list(map(str, (2 * R,))) != list(map(str, (_can7(d * d + 4 * h * h),))) else [],
          r"Half of that part is then $%d$ km long, so the radius is $\sqrt{%d^2 + %d^2} = %s$ (km)." % (2 * h, d, 2 * h, _can7(d * d + 4 * h * h),))
    _nd7(yd,
          mot_cach(r"If the transmitter station is moved $%d$ km farther from the road, perpendicular to the road (with the same radius), the road becomes tangent to the boundary of the coverage area || With the same radius, if the transmitter station is moved perpendicular to the road, $%d$ km farther from it, the boundary of the coverage area becomes tangent to the road") % (R - d,),
          [mot_cach(r"If the transmitter station is moved $%d$ km farther from the road, perpendicular to the road (with the same radius), the road becomes tangent to the boundary of the coverage area || With the same radius, if the transmitter station is moved perpendicular to the road, $%d$ km farther from it, the boundary of the coverage area becomes tangent to the road") % (R,)] if list(map(str, (R,))) != list(map(str, (R - d,))) else [],
          r"The road is tangent to the boundary when the station is $%d$ km from the road; it is now $%d$ km away, so it must be moved $%d$ km farther." % (R, d, R - d,))
    return ("On a map with coordinate system $Oxy$ (the unit on each axis is the kilometer), a transmitter station at $I%s$ has a coverage radius of $%d$ km, and there is a straight road $\\Delta: %s$." % (I, R, dt), [ya, yb, yc, yd])


def L10_C7_TF_F_01(socau, socot=1):
    r"""Đúng/Sai - bài toán thực tiễn: vùng phủ sóng và con đường."""
    # a) NB: phương trình đường tròn, vectơ pháp tuyến
    # b) TH: khoảng cách, vị trí của điểm
    # c) VD: đoạn đường được phủ sóng
    # d) VDC: thay đổi bán kính, thời gian được phủ sóng
    return _tf7(socau, _tf_f7)


# =====================================================================
# BỔ SUNG 29/09/2026 - các yêu cầu cần đạt mức VD còn thiếu dạng SA/TL
# (Blueprint hệ số 1 gọi tới nhưng Mapping chưa khai, nên đề bị chèn
#  ô trống). Thứ tự theo bài 19 -> 22.
# CLAUDE THEM 29/09/2026 - co Lan kiem tra lai noi dung toan.
# =====================================================================

def L10_C7_B19_VD107_SA_A_01(socau):
    r"""Lập phương trình đường thẳng song song - trả lời ngắn.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.

    Đáp số NGUYÊN: hệ số tự do $m$ của đường thẳng song song.
    """
    gt = []
    while len(gt) < socau:
        a, b = random.choice([(1, 2), (2, 1), (3, -2), (2, -3),
                              (1, -1), (3, 1), (1, 3), (2, 3)])
        c = random.randint(-6, 6)
        x0 = random.randint(-5, 5)
        y0 = random.randint(-5, 5)
        m = -(a * x0 + b * y0)
        if m != c and (a, b, c, x0, y0) not in gt:
            gt.append((a, b, c, x0, y0))

    cau = ""
    for a, b, c, x0, y0 in gt:
        m = -(a * x0 + b * y0)
        debai = (r"The line $d$ passes through the point $M%s$ and is parallel to the line $\Delta: %s$; it has an equation of the form $%s + m = 0$. Find $m$."
                 % (_toado7(x0, y0), _pt_duong_thang(a, b, c),
                    _pt_duong_thang(a, b, 0)[:-4].strip()))
        giai = (r"Since $d \parallel \Delta$, $d$ has the same normal vector $\overrightarrow{n} = %s$ as $\Delta$."
                % _toado7(a, b) +
                "\\\\\nHence $d$ has the form $%s + m = 0$."
                % _pt_duong_thang(a, b, 0)[:-4].strip() +
                "\\\\\nSubstitute the coordinates of $M%s$: $%s %s + m = 0$."
                % (_toado7(x0, y0), _tich7(a, x0), _cong_tich7(b, y0)) +
                "\\\\\n"
                r"$%s + m = 0 \Rightarrow m = %d$."
                % (a * x0 + b * y0, m) +
                "\\\\\nCheck: $m = %d \\neq %d$, so $d$ is truly parallel to $\\Delta$ (not coincident)." % (m, c))
        nhieu = _ba_nhieu7(str(m), [_ml(80, str(-m)), _ml(7, str(c)), _ml(7, "0")],
                           buoc=lambda t: str(m + t))
        cau += MC_SA_answer_const(debai, str(m), nhieu, giai, 0, 0, 2)
    return cau


def L10_C7_B20_VD109_TL_A_01(socau, dong=1):
    r"""Tự luận: vị trí tương đối, tham số và khoảng cách.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.

    Pháp tuyến lấy từ bộ ba Pytago nên khoảng cách ra SỐ HỮU TỈ đẹp.
    """
    gt = []
    while len(gt) < socau:
        a, b, n = random.choice([(3, 4, 5), (4, 3, 5), (6, 8, 10),
                                 (8, 6, 10)])
        c = random.randint(-8, 8)
        x0 = random.randint(-5, 5)
        y0 = random.randint(-5, 5)
        if a * x0 + b * y0 + c == 0:
            continue
        if (a, b, c, x0, y0) not in gt:
            gt.append((a, b, c, x0, y0))

    cauTN = ""
    for a, b, c, x0, y0 in gt:
        # d2 vuông góc d1, đi qua gốc toạ độ
        a2, b2 = -b, a
        tu = abs(a * x0 + b * y0 + c)
        kc = Fraction(tu, n)
        m = -(a * x0 + b * y0)          # để d3: ax + by + m = 0 qua M
        debai = ("In the coordinate plane $Oxy$, given the line $d_1: %s$, the line $d_2: %s$, and the point $M%s$."
                 % (_pt_duong_thang(a, b, c), _pt_duong_thang(a2, b2, 0),
                    _toado7(x0, y0)))

        hoi_a = "Determine the relative position of $d_1$ and $d_2$."
        giai_a = (r"$d_1$ has normal vector $\overrightarrow{n_1} = %s$, and $d_2$ has $\overrightarrow{n_2} = %s$."
                  % (_toado7(a, b), _toado7(a2, b2)) +
                  "\\\\\n"
                  r"$\overrightarrow{n_1}\cdot\overrightarrow{n_2} = "
                  r"%s + %s = 0$."
                  % (_tich7(a, a2), _tich7(b, b2)) +
                  "\\\\\nThe dot product is $0$, so $d_1 \\perp d_2$; the two lines intersect and are perpendicular.")

        hoi_b = ("Write the equation of the line $d_3$ through $M$ parallel to $d_1$.")
        giai_b = (r"$d_3 \parallel d_1$, so $d_3: %s + m = 0$."
                  % _pt_duong_thang(a, b, 0)[:-4].strip() +
                  "\\\\\n"
                  r"Thay $M%s$: $%s %s + m = 0 \Rightarrow m = %d$."
                  % (_toado7(x0, y0), _tich7(a, x0), _cong_tich7(b, y0), m) +
                  "\\\\\nHence $d_3: %s$." % _pt_duong_thang(a, b, m))

        hoi_c = "Find the distance from $M$ to $d_1$."
        giai_c = (r"$d\left(M, d_1\right) = \dfrac{\left|%s %s %s\right|}"
                  r"{\sqrt{%d^2 + %d^2}}$."
                  % (_tich7(a, x0), _cong_tich7(b, y0),
                     ("+ %d" % c) if c >= 0 else ("- %d" % (-c)), a, b) +
                  "\\\\\n"
                  r"$= \dfrac{%d}{\sqrt{%d}} = \dfrac{%d}{%d} = %s$."
                  % (tu, a * a + b * b, tu, n, _xx7(float(kc), 4)))

        ds_abcd = [(hoi_a, r"d_1 \perp d_2", giai_a),
                   (hoi_b, r"d_3: %s" % _pt_duong_thang(a, b, m), giai_b),
                   (hoi_c, r"d\left(M, d_1\right) = \dfrac{%d}{%d}"
                    % (kc.numerator, kc.denominator), giai_c)]
        cauTN += TL_answer_text(debai, ds_abcd, 0, 0, dong)
    return cauTN


def L10_C7_B21_VD113_SA_A_01(socau):
    r"""Đường tròn đi qua ba điểm - trả lời ngắn (đáp số NGUYÊN).

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        bo = _ba_diem_duong_tron()
        if bo is None:
            continue
        a, b, R, diem = bo
        if (a, b, R, tuple(diem)) not in [(x[0], x[1], x[2], tuple(x[3]))
                                          for x in gt]:
            gt.append((a, b, R, diem))

    cau = ""
    for a, b, R, diem in gt:
        kq = a + b + R
        (x1, y1), (x2, y2), (x3, y3) = diem
        debai = (r"The circle passing through the three points $A%s$, $B%s$, $C%s$ has center $I\left(a;\ b\right)$ and radius $R$. Find $a + b + R$."
                 % (_toado7(x1, y1), _toado7(x2, y2), _toado7(x3, y3)))
        giai = ("Let the equation of the circle be $x^2 + y^2 - 2ax - 2by + c = 0$." +
                "\\\\\nSubstituting the coordinates of $A$, $B$, $C$ in turn gives a system of three linear equations in the three unknowns $a$, $b$, $c$." +
                "\\\\\nSolving the system gives $a = %d$, $b = %d$, $c = %d$."
                % (a, b, a * a + b * b - R * R) +
                "\\\\\nThe radius is $R = \\sqrt{a^2 + b^2 - c} = \\sqrt{%d} = %d$." % (R * R, R) +
                "\\\\\nHence $a + b + R = %d %s %s = %d$."
                % (a, ("+ %d" % b) if b >= 0 else ("- %d" % (-b)),
                   "+ %d" % R, kq) +
                "\\\\\nCheck: $IA = IB = IC = %d$." % R)
        nhieu = _ba_nhieu7(str(kq), [_ml(8, str(a + b)), _ml(8, str(R)), _ml(80, str(a + b - R))],
                           buoc=lambda t: str(kq + t))
        cau += MC_SA_answer_const(debai, str(kq), nhieu, giai, 0, 0, 2)
    return cau


def L10_C7_B21_VD114_TL_A_01(socau, dong=1):
    r"""Tự luận: đường tròn tiếp xúc với một đường thẳng.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.

    Pháp tuyến lấy từ bộ ba Pytago nên bán kính ra SỐ HỮU TỈ đẹp.
    """
    gt = []
    while len(gt) < socau:
        a, b, n = random.choice([(3, 4, 5), (4, 3, 5), (6, 8, 10),
                                 (8, 6, 10)])
        xi = random.randint(-4, 4)
        yi = random.randint(-4, 4)
        # chọn c sao cho khoảng cách là SỐ NGUYÊN
        R = random.randint(1, 5)
        c = R * n - (a * xi + b * yi)
        if (a, b, c, xi, yi) not in gt:
            gt.append((a, b, c, xi, yi))

    cauTN = ""
    for a, b, c, xi, yi in gt:
        n = int(round(math.sqrt(a * a + b * b)))
        tu = abs(a * xi + b * yi + c)
        R = tu // n
        debai = (r"In the coordinate plane $Oxy$, given the point $I%s$ and the line $\Delta: %s$."
                 % (_toado7(xi, yi), _pt_duong_thang(a, b, c)))

        hoi_a = r"Find the distance from $I$ to $\Delta$."
        giai_a = (r"$d\left(I, \Delta\right) = \dfrac{\left|%s %s %s"
                  r"\right|}{\sqrt{%d^2 + %d^2}} = \dfrac{%d}{%d} = %d$."
                  % (_tich7(a, xi), _cong_tich7(b, yi),
                     ("+ %d" % c) if c >= 0 else ("- %d" % (-c)),
                     a, b, tu, n, R))

        hoi_b = (r"Write the equation of the circle $\left(C\right)$ with center $I$ that is tangent to $\Delta$.")
        giai_b = (r"The circle is tangent to $\Delta$, so its radius equals the distance from the center to $\Delta$: $R = %d$." % R +
                  "\\\\\nHence $\\left(C\\right): %s$." % _pt_duong_tron(xi, yi, R))

        hoi_c = (r"Does the point $O\left(0;\ 0\right)$ lie inside, on, or outside the circle $\left(C\right)$?")
        d2 = xi * xi + yi * yi
        vt = ("lies inside" if d2 < R * R else
              ("lies on" if d2 == R * R else "lies outside"))
        giai_c = ("$IO^2 = %s + %s = %d$ while $R^2 = %d$."
                  % (_tich7(xi, xi), _tich7(yi, yi), d2, R * R) +
                  "\\\\\nSince $%d %s %d$, $O$ %s the circle."
                  % (d2, "<" if d2 < R * R else ("=" if d2 == R * R else ">"),
                     R * R, vt))

        ds_abcd = [(hoi_a, r"d\left(I, \Delta\right) = %d" % R, giai_a),
                   (hoi_b, r"%s" % _pt_duong_tron(xi, yi, R), giai_b),
                   (hoi_c, r"O \text{ %s the circle}" % vt, giai_c)]
        cauTN += TL_answer_text(debai, ds_abcd, 0, 0, dong)
    return cauTN


def L10_C7_B21_VD117_SA_A_01(socau):
    r"""Bài toán thực tiễn về đường tròn - trả lời ngắn (đáp số NGUYÊN).

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        a = random.randint(-6, 6)
        b = random.randint(-6, 6)
        R = random.choice([3, 4, 5, 6, 7, 8, 10])
        if (a, b, R) not in gt:
            gt.append((a, b, R))

    cau = ""
    for a, b, R in gt:
        c = a * a + b * b - R * R
        debai = ("A transmitter station at $I%s$ (unit: km) covers a radius of $%d$ km. The boundary of the coverage area is the circle with equation $x^2 + y^2 - 2ax - 2by + c = 0$. Find $c$."
                 % (_toado7(a, b), R))
        giai = ("The boundary of the coverage area is the circle with center $I%s$ and radius $R = %d$." % (_toado7(a, b), R) +
                "\\\\\nExpanded form of the equation: $x^2 + y^2 - 2ax - 2by + c = 0$ with $c = a^2 + b^2 - R^2$." +
                "\\\\\n"
                r"$c = %s + %s - %d^2 = %d$."
                % (_tich7(a, a), _tich7(b, b), R, c) +
                "\\\\\nCheck: $\\sqrt{a^2 + b^2 - c} = \\sqrt{%d} = %d = R$."
                % (R * R, R))
        nhieu = _ba_nhieu7(str(c), [_ml(80, str(-c)), _ml(14, str(a * a + b * b)), _ml(14, str(R * R))],
                           buoc=lambda t: str(c + t))
        cau += MC_SA_answer_const(debai, str(c), nhieu, giai, 0, 0, 2)
    return cau


@sa_bon_ki_tu
def L10_C7_B22_VD123_SA_A_01(socau):
    r"""Bài toán thực tiễn về elip - trả lời ngắn (đáp số THẬP PHÂN HỮU HẠN).

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.

    Chọn $\left(a, x_0, k\right)$ là bộ ba Pytago với $a \in \{5, 10, 20,
    25\}$ để $\dfrac{bk}{a}$ luôn viết được thành số thập phân hữu hạn.
    """
    BO = [(5, 3, 4), (5, 4, 3), (10, 6, 8), (10, 8, 6),
          (20, 12, 16), (20, 16, 12), (25, 7, 24), (25, 24, 7),
          (25, 15, 20), (25, 20, 15)]
    gt = []
    while len(gt) < socau:
        a, x0, k = random.choice(BO)
        b = random.randint(2, a - 1)
        if (a, x0, k, b) not in gt:
            gt.append((a, x0, k, b))

    cau = ""
    for a, x0, k, b in gt:
        h = Fraction(b * k, a)
        dapso = _xx7(float(h), 6)
        debai = ("An arched gate is shaped like a half ellipse with a base width of $%d$ m and a height of $%d$ m at the middle. Find the height of the gate at a point $%d$ m from the center of the base (unit: m)."
                 % (2 * a, b, x0))
        giai = ("Choose the coordinate system $Oxy$ with $O$ at the center of the base of the gate and the $Ox$ axis along the base." +
                "\\\\\nThe half ellipse has equation $\\dfrac{x^2}{%d^2} + \\dfrac{y^2}{%d^2} = 1$ with $y \\geq 0$." % (a, b) +
                "\\\\\n"
                r"Thay $x = %d$: $\dfrac{%d}{%d} + \dfrac{y^2}{%d} = 1$."
                % (x0, x0 * x0, a * a, b * b) +
                "\\\\\n"
                r"$\dfrac{y^2}{%d} = \dfrac{%d}{%d} \Rightarrow "
                r"y^2 = \dfrac{%d}{%d}$."
                % (b * b, a * a - x0 * x0, a * a,
                   b * b * (a * a - x0 * x0), a * a) +
                "\\\\\n"
                r"$y = \dfrac{%d\cdot %d}{%d} = %s$ (m)."
                % (b, k, a, dapso))
        nhieu = _ba_nhieu7(dapso, [_ml(7, str(b)), _ml(7, str(x0)), _ml(4, _xx7(float(h) / 2, 6))],
                           buoc=lambda t: _xx7(float(h) + t, 6))
        cau += MC_SA_answer_const(debai, dapso, nhieu, giai, 0, 0, 2)
    return cau


def L10_C7_B22_VD124_SA_A_01(socau):
    r"""Bài toán thực tiễn tổng hợp về toạ độ - trả lời ngắn.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.

    Pháp tuyến lấy từ bộ ba Pytago có cạnh huyền $5$ hoặc $10$ nên
    khoảng cách luôn là số thập phân hữu hạn.
    """
    gt = []
    while len(gt) < socau:
        a, b, n = random.choice([(3, 4, 5), (4, 3, 5), (6, 8, 10),
                                 (8, 6, 10)])
        c = random.randint(-10, 10)
        x0 = random.randint(-8, 8)
        y0 = random.randint(-8, 8)
        if a * x0 + b * y0 + c == 0:
            continue
        if (a, b, c, x0, y0) not in gt:
            gt.append((a, b, c, x0, y0))

    cau = ""
    for a, b, c, x0, y0 in gt:
        n = int(round(math.sqrt(a * a + b * b)))
        tu = abs(a * x0 + b * y0 + c)
        kc = Fraction(tu, n)
        dapso = _xx7(float(kc), 6)
        debai = ("A ship sails straight along the line with equation $%s$ in the coordinate system $Oxy$ (unit: km). An island is at the point $M%s$. Find the shortest distance from the island to the ship's path (unit: km)."
                 % (_pt_duong_thang(a, b, c), _toado7(x0, y0)))
        giai = ("The shortest distance from $M$ to the ship's path is the distance from the point $M$ to that line." +
                "\\\\\n"
                r"$d = \dfrac{\left|%s %s %s\right|}{\sqrt{%d^2 + %d^2}}$."
                % (_tich7(a, x0), _cong_tich7(b, y0),
                   ("+ %d" % c) if c >= 0 else ("- %d" % (-c)), a, b) +
                "\\\\\n"
                r"$= \dfrac{%d}{\sqrt{%d}} = \dfrac{%d}{%d} = %s$ (km)."
                % (tu, a * a + b * b, tu, n, dapso))
        nhieu = _ba_nhieu7(dapso, [_ml(1, str(tu)), _ml(7, str(n)), _xx7(float(kc) * 2, 6)],
                           buoc=lambda t: _xx7(float(kc) + t, 6))
        cau += MC_SA_answer_const(debai, dapso, nhieu, giai, 0, 0, 2)
    return cau


# =====================================================================
# BÀI 19, 20, 21, 22 - BỔ SUNG 29/12/2026 (cô Lan: tăng dạng, tăng biến thể) - CLAUDE THEM, cô Lan duyệt lại.
# Mỗi _de_...7() trả một câu dưới dạng dict; _ra7 dựng thành câu trắc nghiệm hoặc trả lời ngắn.
# =====================================================================
XD7 = "\\\\\n"


def _ra7(socau, ham_de, loai):
    """Sinh socau câu khác nhau. ham_de() -> dict: dan, mc / sa (đuôi câu hỏi), kq, nh (nhiễu), giai;
    tho=True khi kq, nh là LaTeX viết sẵn; dv là đơn vị sau số. Đáp số trả lời ngắn tối đa 4 kí tự."""
    cau, da_co, thu = "", set(), 0
    while len(da_co) < socau:
        thu += 1
        if thu > 400 * max(1, socau):
            raise CauHongError("%s: khong sinh du %d cau khac nhau" % (ham_de.__name__, socau))
        d = ham_de()
        de = d["dan"] + d.get("mc" if loai == "MC" else "sa", "")
        if (loai == "SA" and len(str(d["kq"])) > 4) or (de, str(d["kq"])) in da_co:
            continue
        da_co.add((de, str(d["kq"])))
        if loai == "SA":
            cau += MC_SA_answer_const(de, str(d["kq"]), [str(v) for v in d["nh"]], d["giai"], 0, 0, 2)
        else:
            viet = (lambda v: v) if d.get("tho") else (lambda v, dv=d.get("dv", ""): "$%s$%s" % (v, dv))
            cau += MC_SA_answer_text(de, viet(d["kq"]), [viet(v) for v in d["nh"]], d["giai"], 0, 0, 1)
    return cau


def _k0(m, n):
    """Số nguyên khác 0 trong [m; n]."""
    return random.choice([i for i in range(m, n + 1) if i])


def _so_nh7(kq, ds, buoc=1):
    """Ba nhiễu số khác nhau, khác đáp số (kq, ds là số; trả về chuỗi viết kiểu Việt Nam)."""
    return _ba_nhieu7(_xx7(kq), [_xx7(v) for v in ds], buoc=lambda t: _xx7(kq + buoc * t))


def _dt7(a, b, c):
    return "$%s$" % _pt_duong_thang(*_rut_gon7(a, b, c))


def _nhieu_dt7(kq, ds):
    """Ba phương trình đường thẳng nhiễu: không trùng đường thẳng đáp án, không trùng nhau (so sau khi rút gọn)."""
    co, ra, k = {_rut_gon7(*kq)}, [], 0
    ds = [d for d in ds if d[0] or d[1]]
    while len(ra) < 3:
        if ds:
            t = ds.pop(0)
        else:
            k += 1
            t = (kq[0], kq[1], kq[2] + k)
        if _rut_gon7(*t) not in co:
            co.add(_rut_gon7(*t))
            ra.append(gan_ma.noi(t, _dt7(*t)))
    return ra


def _tron7(a, b, r2):
    """Phương trình đường tròn tâm (a; b), vế phải r2 (là bình phương bán kính)."""
    return r"%s^2 + %s^2 = %d" % (_ngoac7("x", a), _ngoac7("y", b), r2)


def _nhieu_tron7(kq, ds):
    co, ra, k = {kq}, [], 0
    while len(ra) < 3:
        if ds:
            t = ds.pop(0)
        else:
            k += 1
            t = (kq[0], kq[1], kq[2] + k)
        if t not in co and t[2] > 0:
            co.add(t)
            ra.append(gan_ma.noi(t, "$%s$" % _tron7(*t)))
    return ra


def _nguyen_to7(m=5, khac_nhau=True):
    """Cặp (a, b) khác 0, nguyên tố cùng nhau; khac_nhau: |a| khác |b|."""
    while True:
        a, b = _k0(-m, m), _k0(-m, m)
        if math.gcd(abs(a), abs(b)) == 1 and not (khac_nhau and abs(a) == abs(b)):
            return a, b



# ---------------------------------------------------------------------- Bài 19
def _de_vtpt7(mc):
    a, b = _nguyen_to7()
    c = random.randint(-9, 9)
    pt = _pt_duong_thang(a, b, c)
    giai = ("The line $ax + by + c = 0$ has a normal vector $\\left(a;\\ b\\right)$." + XD7 +
            "Here $a = %d$, $b = %d$, so $\\overrightarrow{n} = %s$ is a normal vector of $\\Delta$."
            % (a, b, _toado7(a, b)))
    if mc:
        v = lambda x, y: r"$\overrightarrow{n} = %s$" % _toado7(x, y)
        return dict(dan="Which of the following vectors is a normal vector of the line $\\Delta: %s$?" % pt, tho=True,
                    kq=v(a, b), nh=[_ml(80, v(a, -b)), _ml(1, v(-b, a)), _ml(2, v(b, a))], giai=giai)
    k = random.choice([-3, -2, 2, 3, 4])
    return dict(dan="The line $\\Delta: %s$ has a normal vector $\\overrightarrow{n} = \\left(%d;\\ m\\right)$. Find $m$." % (pt, k * a), kq=k * b, nh=_so_nh7(k * b, [_ml(81, b), _ml(80, -k * b), b * (k - 1)]),
                giai=giai + XD7 + "The vector $\\left(%d;\\ m\\right)$ is parallel to $%s$, so it is $%d$ times that vector: $m = %s = %d$." % (k * a, _toado7(a, b), k, _tich7(k, b), k * b))


def L10_C7_B19_NB106_MC_C_01(socau, dang=1):
    r"""Đọc vectơ pháp tuyến từ phương trình tổng quát."""
    return _ra7(socau, lambda: _de_vtpt7(True), "MC")


def L10_C7_B19_NB106_SA_C_01(socau):
    r"""Trả lời ngắn: toạ độ còn thiếu của vectơ pháp tuyến (cặp với MC_C)."""
    return _ra7(socau, lambda: _de_vtpt7(False), "SA")


def _thang_hang7(p, u, q):
    """Điểm q có nằm trên đường thẳng qua p, chỉ phương u không."""
    return (q[0] - p[0]) * u[1] == (q[1] - p[1]) * u[0]


def _de_vtcp7(mc):
    u1, u2 = _nguyen_to7()
    x0, y0 = _k0(-6, 6), _k0(-6, 6)
    if x0 * u2 == y0 * u1 or (x0, y0) in ((-u2, u1), (u1, -u2)):
        return _de_vtcp7(mc)
    pt = _pt_tham_so(x0, y0, u1, u2)
    giai = ("In the parametric equations $\\begin{cases} x = x_0 + u_1t \\\\ y = y_0 + u_2t \\end{cases}$, the coefficients of $t$ are the coordinates of a direction vector." + XD7 + "Hence $\\overrightarrow{u} = %s$ is a direction vector of $d$."
            % _toado7(u1, u2))
    if mc:
        v = lambda x, y: r"$\overrightarrow{u} = %s$" % _toado7(x, y)
        return dict(dan="Which of the following vectors is a direction vector of the line $d$: %s?" % pt, tho=True,
                    kq=v(u1, u2), nh=[_ml(3, v(x0, y0)), _ml(1, v(-u2, u1)), _ml(80, v(u1, -u2))], giai=giai)
    k = random.choice([-3, -2, 2, 3, 4])
    return dict(dan="The line $d$: %s has a direction vector $\\overrightarrow{u} = \\left(%d;\\ m\\right)$. Find $m$."
                    % (pt, k * u1), kq=k * u2, nh=_so_nh7(k * u2, [_ml(81, u2), _ml(80, -k * u2), _ml(3, y0)]),
                giai=giai + XD7 + "The vector $\\left(%d;\\ m\\right)$ is parallel to $%s$, so it is $%d$ times that vector: $m = %s = %d$." % (k * u1, _toado7(u1, u2), k, _tich7(k, u2), k * u2))


def L10_C7_B19_NB106_MC_C_02(socau, dang=1):
    r"""Đọc vectơ chỉ phương từ phương trình tham số."""
    return _ra7(socau, lambda: _de_vtcp7(True), "MC")


def L10_C7_B19_NB106_SA_C_02(socau):
    r"""Trả lời ngắn: toạ độ còn thiếu của vectơ chỉ phương (cặp với MC_D)."""
    return _ra7(socau, lambda: _de_vtcp7(False), "SA")


def _de_diem_thuoc7(mc):
    u1, u2 = _nguyen_to7()
    x0, y0 = _k0(-6, 6), _k0(-6, 6)
    t = random.choice([-3, -2, -1, 1, 2, 3])
    M = (x0 + u1 * t, y0 + u2 * t)
    pt = _pt_tham_so(x0, y0, u1, u2)
    if mc:
        nh = [q for q in (_ml(3, (u1, u2)), _ml(80, (-x0, -y0)), (M[0], y0 - u2 * t), _ml(2, (M[1], M[0])), (M[0] + 1, M[1]))
              if not _thang_hang7((x0, y0), (u1, u2), q)]
        nh = list(dict.fromkeys(nh))
        if len(nh) < 3:
            return _de_diem_thuoc7(mc)
        v = lambda q: r"$%s$" % _toado7(*q)
        return dict(dan="Which of the following points lies on the line $d$: %s?" % pt, tho=True, kq=v(M), nh=[v(q) for q in nh[:3]],
                    giai="A point lies on $d$ when one value of $t$ satisfies both equations." + XD7 +
                    "Taking $t = %d$ gives $x = %d$, $y = %d$, so the point $%s$ lies on $d$." % (t, M[0], M[1], _toado7(*M)) + XD7 +
                    "For the other three points, the two values of $t$ found from $x$ and from $y$ are not equal.")
    return dict(dan="The point $M\\left(m;\\ %d\\right)$ lies on the line $d$: %s. Find $m$." % (M[1], pt), kq=M[0],
                nh=_so_nh7(M[0], [_ml(80, x0 - u1 * t), _ml(3, x0), _ml(3, u1)]),
                giai="Substitute $y = %d$ into the second equation: $%d %s = %d \\Leftrightarrow t = %d$."
                % (M[1], y0, _don_thuc7(u2, "t", False), M[1], t) + XD7 +
                "Then $m = x = %d %s = %d$." % (x0, _cong_tich7(u1, t), M[0]))


def L10_C7_B19_NB106_MC_D_01(socau, dang=1):
    r"""Điểm thuộc đường thẳng cho bởi phương trình tham số."""
    return _ra7(socau, lambda: _de_diem_thuoc7(True), "MC")


def L10_C7_B19_NB106_SA_D_01(socau):
    r"""Trả lời ngắn: tìm m để điểm thuộc đường thẳng cho bởi phương trình tham số (cặp với MC_E)."""
    return _ra7(socau, lambda: _de_diem_thuoc7(False), "SA")


def _de_dt_vtcp7():
    u1, u2 = _nguyen_to7()
    x0, y0 = random.randint(-5, 5), random.randint(-5, 5)
    a, b = u2, -u1
    c = -(a * x0 + b * y0)
    return dict(dan="The general equation of the line $d$ passing through the point $M%s$ with direction vector $\\overrightarrow{u} = %s$ is" % (_toado7(x0, y0), _toado7(u1, u2)), tho=True, kq=_dt7(a, b, c),
                nh=_nhieu_dt7((a, b, c), [_ml(1, (u1, u2, -(u1 * x0 + u2 * y0))), _ml(80, (a, b, -c)), _ml(2, (u2, u1, -(u2 * x0 + u1 * y0)))]),
                giai="The direction vector is $\\overrightarrow{u} = %s$, so a normal vector is $\\overrightarrow{n} = %s$."
                % (_toado7(u1, u2), _toado7(a, b)) + XD7 +
                "Equation: $%s \\Leftrightarrow %s$." % (_khai_trien7(a, b, x0, y0),
                                                            _pt_duong_thang(*_rut_gon7(a, b, c))))


def L10_C7_B19_TH107_MC_A_02(socau, dang=1):
    r"""Phương trình tổng quát khi biết một điểm và vectơ chỉ phương."""
    return _ra7(socau, _de_dt_vtcp7, "MC")


def _de_ts_hai_diem7():
    xa, ya, xb, yb = [random.randint(-6, 6) for _ in range(4)]
    u1, u2 = xb - xa, yb - ya
    if not u1 or not u2 or 0 in (xa, ya) or abs(u1) == abs(u2):
        return _de_ts_hai_diem7()
    ung = [_ml(9, (u1, u2, xa, ya)), (xa, ya, xa + xb, ya + yb), _ml(1, (xa, ya, -u2, u1)), _ml(2, (xa, ya, u2, u1)), _ml(9, (xa, ya, xb, yb)), _ml(80, (xa, ya, u1, -u2)), _ml(2, (xb, yb, u2, u1))]
    nh = []
    for p, q, v1, v2 in ung:
        cung = v1 * u2 == v2 * u1 and _thang_hang7((xa, ya), (u1, u2), (p, q))
        s = gan_ma.noi((p, q, v1, v2), _pt_tham_so(p, q, v1, v2))
        if (v1 or v2) and not cung and s not in nh:
            nh.append(s)
    return dict(dan="The parametric equations of the line passing through the two points $A%s$ and $B%s$ are"
                    % (_toado7(xa, ya), _toado7(xb, yb)), tho=True, kq=_pt_tham_so(xa, ya, u1, u2), nh=nh[:3],
                giai="The line $AB$ has direction vector $\\overrightarrow{AB} = %s$." % _toado7(u1, u2) + XD7 +
                "The line passes through $A%s$, so it has parametric equations %s." % (_toado7(xa, ya), _pt_tham_so(xa, ya, u1, u2)))


def L10_C7_B19_TH107_MC_B_02(socau, dang=1):
    r"""Phương trình tham số của đường thẳng đi qua hai điểm."""
    return _ra7(socau, _de_ts_hai_diem7, "MC")


def _de_doan_chan7():
    p, q = _k0(-6, 6), _k0(-6, 6)
    if abs(p) == abs(q):
        return _de_doan_chan7()
    kq = (q, p, -p * q)
    return dict(dan="The general equation of the line passing through the two points $A%s$ and $B%s$ is" % (_toado7(p, 0), _toado7(0, q)),
                tho=True, kq=_dt7(*kq), nh=_nhieu_dt7(kq, [_ml(8, (p, q, -p * q)), _ml(80, (q, p, p * q)), _ml(80, (q, -p, -p * q))]),
                giai="$A$ lies on the axis $Ox$ and $B$ lies on the axis $Oy$, so the intercept form is $\\dfrac{x}{%d} + \\dfrac{y}{%d} = 1$." % (p, q) + XD7 +
                "Clearing denominators and moving terms gives $%s$." % _pt_duong_thang(*_rut_gon7(*kq)))


def L10_C7_B19_TH107_MC_B_03(socau, dang=1):
    r"""Đường thẳng đi qua hai điểm nằm trên hai trục toạ độ."""
    return _ra7(socau, _de_doan_chan7, "MC")


def _de_cat_oy7():
    k, m = _k0(-4, 4), _k0(-9, 9)
    xa, xb = random.sample([-4, -3, -2, -1, 1, 2, 3, 4], 2)
    ya, yb = k * xa + m, k * xb + m
    return dict(dan="At which y-coordinate does the line passing through the two points $A%s$ and $B%s$ meet the y-axis?"
                    % (_toado7(xa, ya), _toado7(xb, yb)), kq=m, nh=_so_nh7(m, [_ml(80, -m), _ml(7, k), _ml(4, ya)]),
                giai="$\\overrightarrow{AB} = %s$, so a normal vector is $%s$."
                % (_toado7(xb - xa, yb - ya), _toado7(k, -1)) + XD7 +
                "Equation of the line $AB$: $%s$." % _pt_duong_thang(k, -1, m) + XD7 +
                "Setting $x = 0$ gives $y = %d$." % m)


def L10_C7_B19_TH107_SA_B_01(socau):
    r"""Trả lời ngắn: đường thẳng qua hai điểm cắt trục tung (cặp với MC_B)."""
    return _ra7(socau, _de_cat_oy7, "SA")


def _de_tq_ra_ham7(mc):
    k, m, h = _k0(-5, 5), _k0(-7, 7), random.choice([-3, -2, -1, 1, 2, 3])
    pt = _pt_duong_thang(k * h, -h, m * h)
    f = lambda u, v: "$y = %s %s %d$" % (_don_thuc7(u, "x"), "+" if v > 0 else "-", abs(v))
    giai = r"$%s \Leftrightarrow %s = %s %s %d \Leftrightarrow y = %s %s %d$." % (
        pt, _don_thuc7(h, "y"), _don_thuc7(k * h, "x"), "+" if m * h > 0 else "-", abs(m * h),
        _don_thuc7(k, "x"), "+" if m > 0 else "-", abs(m))
    if mc:
        return dict(dan="The line $d: %s$ is the graph of which of the following functions?" % pt, tho=True, kq=f(k, m),
                    nh=[_ml(1, f(-k, m)), _ml(2, f(k, -m)), _ml(1, f(-k, -m))], giai=giai)
    return dict(dan="What is the slope of the line $d: %s$?" % pt, kq=k, nh=_so_nh7(k, [_ml(1, -k), _ml(3, m), _ml(4, k * h)]),
                giai=giai + XD7 + "Hence the slope of $d$ is $%d$." % k)


def L10_C7_B19_TH108_MC_A_02(socau, dang=1):
    r"""Từ phương trình tổng quát đưa về hàm số bậc nhất."""
    return _ra7(socau, lambda: _de_tq_ra_ham7(True), "MC")


def L10_C7_B19_TH108_SA_A_01(socau):
    r"""Trả lời ngắn: hệ số góc của đường thẳng cho bởi phương trình tổng quát (cặp với MC_A)."""
    return _ra7(socau, lambda: _de_tq_ra_ham7(False), "SA")


def _tam_giac7():
    while True:
        P = [(random.randint(-6, 6), random.randint(-6, 6)) for _ in range(3)]
        (xa, ya), (xb, yb), (xc, yc) = P
        # tam giác cân tại A thì đường cao trùng đường trung tuyến -> bỏ
        if (xb - xa) ** 2 + (yb - ya) ** 2 == (xc - xa) ** 2 + (yc - ya) ** 2:
            continue
        if abs((xb - xa) * (yc - ya) - (xc - xa) * (yb - ya)) >= 4:
            return P


def _de_duong_tam_giac7(kieu, mc):
    (xa, ya), (xb, yb), (xc, yc) = _tam_giac7()
    if kieu == "cao":
        n = (xc - xb, yc - yb)
        ten = "the altitude from vertex $A$"
        dan2 = ("The altitude from $A$ is perpendicular to $BC$, so it has $\\overrightarrow{BC} = %s$ as a normal vector."
                % _toado7(*n))
        sai = [(yc - yb, xb - xc), (n[0], -n[1])]
    else:
        if (xb + xc) % 2 or (yb + yc) % 2 or ((xb + xc) // 2, (yb + yc) // 2) == (xa, ya):
            return _de_duong_tam_giac7(kieu, mc)
        xm, ym = (xb + xc) // 2, (yb + yc) // 2
        n = (ym - ya, xa - xm)
        ten = "the median from vertex $A$"
        dan2 = ("The midpoint of $BC$ is $M%s$. The median $AM$ has direction vector $\\overrightarrow{AM} = %s$, so it has normal vector $%s$." % (_toado7(xm, ym), _toado7(xm - xa, ym - ya), _toado7(*n)))
        sai = [(xm - xa, ym - ya), (xc - xb, yc - yb)]
    if not n[0] or not n[1]:
        return _de_duong_tam_giac7(kieu, mc)
    kq = _rut_gon7(n[0], n[1], 0)[:2]
    c = -(kq[0] * xa + kq[1] * ya)
    dan = "Given triangle $ABC$ with $A%s$, $B%s$, $C%s$. " % (_toado7(xa, ya), _toado7(xb, yb), _toado7(xc, yc))
    giai = (dan2 + XD7 + "The line passes through $A%s$, so its equation is $%s \\Leftrightarrow %s$."
            % (_toado7(xa, ya), _khai_trien7(kq[0], kq[1], xa, ya), _pt_duong_thang(kq[0], kq[1], c)))
    if mc:
        nh = [_ml(1 if (p, q) == sai[0] else (80 if kieu == "cao" else 5), (p, q, -(p * xa + q * ya)), True) for p, q in sai] + [_ml(80, (kq[0], kq[1], -c)), _ml(4, (kq[0], kq[1], -(kq[0] * xb + kq[1] * yb)))]
        return dict(dan=dan + "The equation of %s is" % ten, tho=True, kq=_dt7(kq[0], kq[1], c),
                    nh=_nhieu_dt7((kq[0], kq[1], c), nh), giai=giai)
    return dict(dan=dan + "The equation of %s has the form $%s + c = 0$. Find $c$."
                % (ten, _pt_duong_thang(kq[0], kq[1], 0)[:-4]), kq=c,
                nh=_so_nh7(c, [_ml(80, -c), _ml(4, -(kq[0] * xb + kq[1] * yb)), _ml(7, kq[0] + kq[1])]), giai=giai + XD7 + "Hence $c = %d$." % c)


def L10_C7_B19_VD107_MC_B_01(socau, dang=1):
    r"""Phương trình đường cao của tam giác (VD)."""
    return _ra7(socau, lambda: _de_duong_tam_giac7("cao", True), "MC")


def L10_C7_B19_VD107_SA_B_01(socau):
    r"""Trả lời ngắn: hệ số tự do trong phương trình đường cao (cặp với MC_B)."""
    return _ra7(socau, lambda: _de_duong_tam_giac7("cao", False), "SA")


def L10_C7_B19_VD107_MC_B_02(socau, dang=1):
    r"""Phương trình đường trung tuyến của tam giác (VD)."""
    return _ra7(socau, lambda: _de_duong_tam_giac7("tt", True), "MC")


def L10_C7_B19_VD107_SA_B_02(socau):
    r"""Trả lời ngắn: hệ số tự do trong phương trình đường trung tuyến (cặp với MC_B)."""
    return _ra7(socau, lambda: _de_duong_tam_giac7("tt", False), "SA")


def _de_dien_tich_truc7():
    p, q = _k0(-8, 8), _k0(-8, 8)
    if abs(p) == abs(q):
        return _de_dien_tich_truc7()
    S = abs(p * q) / 2.0
    pt = _pt_duong_thang(*_rut_gon7(q, p, -p * q))
    return dict(dan="The line $\\Delta: %s$ meets the two coordinate axes at $A$ and $B$. " % pt, mc="The area of triangle $OAB$ is",
                sa="Find the area of triangle $OAB$.", kq=_xx7(S), nh=_so_nh7(S, [_ml(6, 2 * S), _ml(10, abs(p) + abs(q)), _ml(6, S / 2)]),
                giai="Setting $y = 0$ gives $x = %d$; setting $x = 0$ gives $y = %d$. So $\\Delta$ meets the two axes at $%s$ and $%s$."
                % (p, q, _toado7(p, 0), _toado7(0, q)) + XD7 +
                "Triangle $OAB$ is right-angled at $O$ with legs $%d$ and $%d$." % (abs(p), abs(q)) + XD7 +
                r"$S = \dfrac{1}{2}\cdot %d\cdot %d = %s$." % (abs(p), abs(q), _xx7(S)))


def L10_C7_B19_VD107_MC_C_01(socau, dang=1):
    r"""Diện tích tam giác tạo bởi đường thẳng và hai trục toạ độ (VD)."""
    return _ra7(socau, _de_dien_tich_truc7, "MC")


def L10_C7_B19_VD107_SA_C_01(socau):
    r"""Trả lời ngắn: diện tích tam giác tạo bởi đường thẳng và hai trục toạ độ (cặp với MC_C)."""
    return _ra7(socau, _de_dien_tich_truc7, "SA")


# ---------------------------------------------------------------------- Bài 20
def _de_chon_song_vuong7():
    a, b = _nguyen_to7(4)
    c = _k0(-7, 7)
    c1, c2, c3, c4 = random.sample([i for i in range(-9, 10) if i and i not in (c, -c)], 4)
    k = random.choice([1, 2, 3])
    song = random.random() < 0.5
    if song and k * c == c1:
        c1 += 1
    f = lambda x, y, z: "$%s$" % _pt_duong_thang(x, y, z)
    if song:
        kq, nh = f(k * a, k * b, c1), [_ml(1, f(b, -a, c2)), _ml(80, f(a, -b, c3)), _ml(3, f(b, a, c4))]
        giai = ("$\\Delta$ has normal vector $%s$. The line $%s$ has normal vector $%s$, parallel to that vector, and the two equations are not proportional, so the two lines are parallel."
                % (_toado7(a, b), _pt_duong_thang(k * a, k * b, c1), _toado7(k * a, k * b)))
    else:
        kq, nh = f(b, -a, c1), [_ml(1, f(a, b, c2)), _ml(80, f(a, -b, c3)), _ml(3, f(b, a, c4))]
        giai = ("$\\Delta$ has normal vector $%s$. The line $%s$ has normal vector $%s$." %
                (_toado7(a, b), _pt_duong_thang(b, -a, c1), _toado7(b, -a)) + XD7 +
                "Dot product: $%s %s = 0$, so the two lines are perpendicular." % (_tich7(a, b), _cong_tich7(b, -a)))
    return dict(dan=("Which of the following lines is parallel to the line $\\Delta: %s$?" if song else
                     "Which of the following lines is perpendicular to the line $\\Delta: %s$?") % _pt_duong_thang(a, b, c),
                tho=True, kq=kq, nh=nh, giai=giai)


def L10_C7_B20_TH109_MC_A_02(socau, dang=1):
    r"""Chọn đường thẳng song song (vuông góc) với đường thẳng cho trước."""
    return _ra7(socau, _de_chon_song_vuong7, "MC")


def _hai_dt_cat7():
    """Hai đường thẳng cắt nhau tại điểm nguyên: (a1, b1, c1), (a2, b2, c2), (x0, y0)."""
    while True:
        x0, y0 = random.randint(-5, 5), random.randint(-5, 5)
        (a1, b1), (a2, b2) = _nguyen_to7(4, False), _nguyen_to7(4, False)
        if a1 < 0:
            a1, b1 = -a1, -b1
        if a2 < 0:
            a2, b2 = -a2, -b2
        c1, c2 = -(a1 * x0 + b1 * y0), -(a2 * x0 + b2 * y0)
        if a1 * b2 != a2 * b1 and c1 and c2 and x0 != y0 and x0 != -y0:
            return (a1, b1, c1), (a2, b2, c2), (x0, y0)


def _de_giao_diem7(mc):
    d1, d2, (x0, y0) = _hai_dt_cat7()
    p1, p2 = _pt_duong_thang(*d1), _pt_duong_thang(*d2)
    giai = ("The coordinates of the intersection are the solution of the system $\\begin{cases} %s \\\\ %s \\end{cases} \\Leftrightarrow \\begin{cases} x = %d \\\\ y = %d \\end{cases}$." % (p1, p2, x0, y0))
    if mc:
        v = lambda x, y: "$%s$" % _toado7(x, y)
        nh = [_ml(4, v(y0, x0)), _ml(80, v(-x0, -y0)), _ml(80, v(x0, -y0)), _ml(80, v(-x0, y0)), _ml(4, v(-y0, -x0)), v(x0 + 1, y0)]
        return dict(dan="The coordinates of the intersection of the two lines $d_1: %s$ and $d_2: %s$ are" % (p1, p2), tho=True,
                    kq=v(x0, y0), nh=[x for x in dict.fromkeys(nh) if x != v(x0, y0)][:3], giai=giai)
    hoanh = random.random() < 0.5
    kq, khac = (x0, y0) if hoanh else (y0, x0)
    return dict(dan=("At which x-coordinate do the two lines $d_1: %s$ and $d_2: %s$ intersect?" if hoanh else
                     "At which y-coordinate do the two lines $d_1: %s$ and $d_2: %s$ intersect?") % (p1, p2),
                kq=kq, nh=_so_nh7(kq, [_ml(4, khac), _ml(80, -kq), _ml(80, -khac)]), giai=giai)


def L10_C7_B20_TH109_MC_B_01(socau, dang=1):
    r"""Toạ độ giao điểm của hai đường thẳng."""
    return _ra7(socau, lambda: _de_giao_diem7(True), "MC")


def L10_C7_B20_TH109_SA_B_01(socau):
    r"""Trả lời ngắn: hoành độ hoặc tung độ giao điểm của hai đường thẳng (cặp với MC_B)."""
    return _ra7(socau, lambda: _de_giao_diem7(False), "SA")


PYTAGO5_7 = [(3, 4, 5), (4, 3, 5), (6, 8, 10), (8, 6, 10)]


def _de_kc_tham_so7():
    a, b, n = random.choice(PYTAGO5_7[:2])
    b *= random.choice([1, -1])
    x1, y1, x0, y0 = [random.randint(-6, 6) for _ in range(4)]
    tu = abs(a * (x0 - x1) + b * (y0 - y1))
    if not tu or not x1 or not y1:
        return _de_kc_tham_so7()
    c = -(a * x1 + b * y1)
    d = tu / float(n)
    return dict(dan="The distance from the point $M%s$ to the line $\\Delta$: %s is equal to" % (_toado7(x0, y0), _pt_tham_so(x1, y1, -b, a)),
                sa=" what number?", kq=_xx7(d), nh=_so_nh7(d, [_ml(1, tu), d + 1, d / 2], 0.5),
                giai="$\\Delta$ passes through $N%s$ and has direction vector $%s$, so it has normal vector $%s$; its general equation is $%s$." % (_toado7(x1, y1), _toado7(-b, a), _toado7(a, b), _pt_duong_thang(a, b, c)) + XD7 +
                r"$d\left(M;\ \Delta\right) = \dfrac{\left|%s %s %s %d\right|}{\sqrt{%s^2 + %s^2}} = \dfrac{%d}{%d} = %s$."
                % (_tich7(a, x0), _cong_tich7(b, y0), "+" if c >= 0 else "-", abs(c), _so7(a), _so7(b), tu, n, _xx7(d)))


def L10_C7_B20_TH110_MC_A_02(socau, dang=1):
    r"""Khoảng cách từ một điểm đến đường thẳng cho bởi phương trình tham số."""
    return _ra7(socau, _de_kc_tham_so7, "MC")


def L10_C7_B20_TH110_SA_A_02(socau):
    r"""Trả lời ngắn: khoảng cách đến đường thẳng cho bởi phương trình tham số (cặp với MC_A_02)."""
    return _ra7(socau, _de_kc_tham_so7, "SA")


def _de_kc_song_song7():
    a, b, n = random.choice(PYTAGO5_7)
    b *= random.choice([1, -1])
    c1, c2 = _k0(-15, 15), _k0(-15, 15)
    k = random.choice([1, 1, 2]) if n == 5 else 1
    if c1 == c2:
        return _de_kc_song_song7()
    d = abs(c1 - c2) / float(n)
    x0 = y0 = None
    for x in range(-15, 16):
        for y in range(-15, 16):
            if a * x + b * y + c1 == 0 and (x0 is None or abs(x) + abs(y) < abs(x0) + abs(y0)):
                x0, y0 = x, y
    if x0 is None:
        return _de_kc_song_song7()
    a2, b2, cc = a * k, b * k, c2 * k
    tu = abs(a2 * x0 + b2 * y0 + cc)
    return dict(dan="The distance between the two parallel lines $d_1: %s$ and $d_2: %s$ is equal to"
                    % (_pt_duong_thang(a, b, c1), _pt_duong_thang(a2, b2, cc)), sa=" what number?", kq=_xx7(d),
                nh=_so_nh7(d, [_ml(1, abs(c1 - c2)), _ml(5, abs(c1 + c2) / float(n)), d / 2 if n == 5 else 2 * d], 0.5),
                giai="Take the point $M%s$ on $d_1$. The distance between two parallel lines equals the distance from $M$ to $d_2$:"
                % _toado7(x0, y0) + XD7 +
                r"$d\left(M;\ d_2\right) = \dfrac{\left|%s %s %s %d\right|}{\sqrt{%s^2 + %s^2}} = \dfrac{%d}{%d} = %s$."
                % (_tich7(a2, x0), _cong_tich7(b2, y0), "+" if cc >= 0 else "-", abs(cc), _so7(a2), _so7(b2), tu, n * k,
                   _xx7(d)))


def L10_C7_B20_TH110_MC_A_03(socau, dang=1):
    r"""Khoảng cách giữa hai đường thẳng song song."""
    return _ra7(socau, _de_kc_song_song7, "MC")


def L10_C7_B20_TH110_SA_A_03(socau):
    r"""Trả lời ngắn: khoảng cách giữa hai đường thẳng song song (cặp với MC_B)."""
    return _ra7(socau, _de_kc_song_song7, "SA")


def _de_goc_tong_quat7():
    a, b = _nguyen_to7(4)
    goc = random.choice([45, 45, 90])
    a2, b2 = random.choice([(a - b, a + b), (a + b, b - a)]) if goc == 45 else (-b, a)
    a2, b2, _ = _rut_gon7(a2, b2, 0)
    if not a2 or not b2:
        return _de_goc_tong_quat7()
    c1, c2 = _k0(-7, 7), _k0(-7, 7)
    tich, m1, m2 = abs(a * a2 + b * b2), a * a + b * b, a2 * a2 + b2 * b2
    return dict(dan="The angle between the two lines $d_1: %s$ and $d_2: %s$ is equal to" % (_pt_duong_thang(a, b, c1), _pt_duong_thang(a2, b2, c2)),
                sa=" how many degrees?", kq=goc, dv="", nh=[_ml(89, g, True) for g in (30, 45, 60, 90) if g != goc],
                giai=r"$\overrightarrow{n_1} = %s$, $\overrightarrow{n_2} = %s$." % (_toado7(a, b), _toado7(a2, b2)) + XD7 +
                "$\\cos\\left(d_1,\\ d_2\\right) = \\dfrac{\\left|%s %s\\right|}{\\sqrt{%d}\\cdot\\sqrt{%d}} = %s$, so the angle between the two lines is $%d^{\\circ}$." % (_tich7(a, a2), _cong_tich7(b, b2), m1, m2,
                                        r"\dfrac{%d}{%s} = \dfrac{\sqrt{2}}{2}" % (tich, r"\sqrt{%d}" % (m1 * m2)) if goc == 45 else "0", goc))


def L10_C7_B20_TH111_MC_A_02(socau, dang=1):
    r"""Góc giữa hai đường thẳng với hệ số bất kì (45 hoặc 90 độ)."""
    def de():
        d = _de_goc_tong_quat7()
        d.update(tho=True, kq=r"$%d^{\circ}$" % d["kq"], nh=[r"$%d^{\circ}$" % v for v in d["nh"]])
        return d
    return _ra7(socau, de, "MC")


def L10_C7_B20_TH111_SA_A_02(socau):
    r"""Trả lời ngắn: số đo góc giữa hai đường thẳng (cặp với MC_A_02)."""
    return _ra7(socau, _de_goc_tong_quat7, "SA")


def _de_cos7():
    V = [(3, 4), (4, 3), (3, -4), (4, -3), (1, 0), (0, 1)]
    (a, b), (a2, b2) = random.sample(V, 2)
    n1, n2 = int(math.hypot(a, b)), int(math.hypot(a2, b2))
    tich = abs(a * a2 + b * b2)
    if not tich:
        return _de_cos7()
    d = tich / float(n1 * n2)
    c1, c2 = _k0(-9, 9), _k0(-9, 9)
    return dict(dan="Let $\\varphi$ be the angle between the two lines $d_1: %s$ and $d_2: %s$. "
                    % (_pt_duong_thang(a, b, c1), _pt_duong_thang(a2, b2, c2)), mc="The value of $\\cos\\varphi$ is",
                sa="Find $\\cos\\varphi$.", kq=_xx7(d),
                nh=_so_nh7(d, [_ml(2, math.sqrt(1 - d * d)), _ml(3, 1 - d), d / 2], -0.1),
                giai=r"$\overrightarrow{n_1} = %s$, $\overrightarrow{n_2} = %s$." % (_toado7(a, b), _toado7(a2, b2)) + XD7 +
                r"$\cos\varphi = \dfrac{\left|%s %s\right|}{\sqrt{%s^2 + %s^2}\cdot\sqrt{%s^2 + %s^2}} = \dfrac{%d}{%d\cdot %d} = %s$."
                % (_tich7(a, a2), _cong_tich7(b, b2), _so7(a), _so7(b), _so7(a2), _so7(b2), tich, n1, n2, _xx7(d)))


def L10_C7_B20_TH111_MC_A_03(socau, dang=1):
    r"""Côsin của góc giữa hai đường thẳng."""
    return _ra7(socau, _de_cos7, "MC")


def L10_C7_B20_TH111_SA_A_03(socau):
    r"""Trả lời ngắn: côsin của góc giữa hai đường thẳng (cặp với MC_B)."""
    return _ra7(socau, _de_cos7, "SA")


def _de_dong_quy7():
    d1, d2, (x0, y0) = _hai_dt_cat7()
    m = _k0(-6, 6)
    if not x0:
        return _de_dong_quy7()
    c = -(m * x0 + y0)
    if not c or m * d1[1] == d1[0] or m * d2[1] == d2[0]:
        return _de_dong_quy7()
    return dict(dan="Given the three lines $d_1: %s$, $d_2: %s$ and $d_3: mx + y %s %d = 0$. "
                    % (_pt_duong_thang(*d1), _pt_duong_thang(*d2), "+" if c > 0 else "-", abs(c)),
                mc="The value of $m$ for which the three lines pass through a common point is",
                sa="Find $m$ such that the three lines pass through a common point.", kq=m, nh=_so_nh7(m, [_ml(80, -m), _ml(5, x0), _ml(5, y0)]),
                giai="Solving the system of the equations of $d_1$ and $d_2$ gives the intersection $I%s$." % _toado7(x0, y0) + XD7 +
                "The three lines pass through a common point when $I \\in d_3$: $m\\cdot %s %s %s %d = 0 \\Leftrightarrow m = %d$."
                % (_so7(x0), "+ %d" % y0 if y0 >= 0 else "- %d" % -y0, "+" if c > 0 else "-", abs(c), m))


def L10_C7_B20_VD109_MC_B_01(socau, dang=1):
    r"""Tìm tham số để ba đường thẳng đồng quy (VD)."""
    return _ra7(socau, _de_dong_quy7, "MC")


def L10_C7_B20_VD109_SA_B_01(socau):
    r"""Trả lời ngắn: tham số để ba đường thẳng đồng quy (cặp với MC_B)."""
    return _ra7(socau, _de_dong_quy7, "SA")


# ---------------------------------------------------------------------- Bài 21
def _de_tam_bk7():
    a, b, R = random.randint(-6, 6), random.randint(-6, 6), random.randint(2, 12)
    return dict(dan="The circle with center $I%s$ and radius $R = %d$ has an equation of the form $%s = m$. Find $m$."
                    % (_toado7(a, b), R, _tron7(a, b, 0)[:-4]), kq=R * R, nh=_so_nh7(R * R, [_ml(2, R), _ml(8, 2 * R), a * a + b * b]),
                giai="The circle with center $I\\left(a;\\ b\\right)$ and radius $R$ has equation $\\left(x - a\\right)^2 + \\left(y - b\\right)^2 = R^2$." + XD7 + "Hence $m = R^2 = %d^2 = %d$." % (R, R * R))


def L10_C7_B21_TH112_SA_A_01(socau):
    r"""Trả lời ngắn: vế phải của phương trình đường tròn khi biết tâm và bán kính (cặp với MC_A)."""
    return _ra7(socau, _de_tam_bk7, "SA")


def _de_tam_diem7(mc):
    a, b, u, v = random.randint(-5, 5), random.randint(-5, 5), _k0(-6, 6), _k0(-6, 6)
    r2 = u * u + v * v
    xm, ym = a + u, b + v
    giai = ("$\\overrightarrow{IM} = %s$, so $R^2 = IM^2 = %s^2 + %s^2 = %d$." % (_toado7(u, v), _so7(u), _so7(v), r2) + XD7 +
            "Equation of the circle: $%s$." % _tron7(a, b, r2))
    dan = "The circle with center $I%s$ passing through the point $M%s$ has an equation " % (_toado7(a, b), _toado7(xm, ym))
    if mc:
        return dict(dan=dan + "which is", tho=True, kq="$%s$" % _tron7(a, b, r2),
                    nh=_nhieu_tron7((a, b, r2), [_ml(1, (-a, -b, r2)), _ml(6, (xm, ym, r2)), _ml(5, (a, b, abs(u) + abs(v)))]), giai=giai)
    return dict(dan=dan + "of the form $%s = m$. Find $m$." % _tron7(a, b, 0)[:-4], kq=r2,
                nh=_so_nh7(r2, [_ml(5, abs(u) + abs(v)), _ml(6, xm * xm + ym * ym), _ml(80, abs(u * u - v * v))]), giai=giai + XD7 + "Hence $m = %d$." % r2)


def L10_C7_B21_TH112_MC_A_02(socau, dang=1):
    r"""Đường tròn biết tâm và một điểm đi qua."""
    return _ra7(socau, lambda: _de_tam_diem7(True), "MC")


def L10_C7_B21_TH112_SA_A_02(socau):
    r"""Trả lời ngắn: vế phải của phương trình đường tròn biết tâm và một điểm (cặp với MC_B)."""
    return _ra7(socau, lambda: _de_tam_diem7(False), "SA")


def _de_duong_kinh7(mc):
    a, b, u, v = random.randint(-5, 5), random.randint(-5, 5), _k0(-6, 6), random.randint(-6, 6)
    r2 = u * u + v * v
    A, B = (a - u, b - v), (a + u, b + v)
    giai = ("The center is the midpoint of $AB$: $I%s$." % _toado7(a, b) + XD7 +
            r"$R^2 = IA^2 = %s^2 + %s^2 = %d$." % (_so7(-u), _so7(-v), r2) + XD7 +
            "Equation of the circle: $%s$." % _tron7(a, b, r2))
    dan = "Given two points $A%s$ and $B%s$. The circle with diameter $AB$ has an equation " % (_toado7(*A), _toado7(*B))
    if mc:
        return dict(dan=dan + "which is", tho=True, kq="$%s$" % _tron7(a, b, r2),
                    nh=_nhieu_tron7((a, b, r2), [_ml(4, (a, b, 4 * r2)), _ml(1, (-a, -b, r2)), _ml(7, (2 * a, 2 * b, r2))]), giai=giai)
    return dict(dan=dan + "of the form $%s = m$. Find $m$." % _tron7(a, b, 0)[:-4], kq=r2,
                nh=_so_nh7(r2, [_ml(4, 4 * r2), _ml(4, 2 * r2), _ml(5, abs(u) + abs(v))]), giai=giai + XD7 + "Hence $m = %d$." % r2)


def L10_C7_B21_TH112_MC_A_03(socau, dang=1):
    r"""Đường tròn biết đường kính AB."""
    return _ra7(socau, lambda: _de_duong_kinh7(True), "MC")


def L10_C7_B21_TH112_SA_A_03(socau):
    r"""Trả lời ngắn: vế phải của phương trình đường tròn đường kính AB (cặp với MC_C)."""
    return _ra7(socau, lambda: _de_duong_kinh7(False), "SA")


def _de_doc_chinh_tac7():
    a, b, R = _k0(-7, 7), _k0(-7, 7), random.randint(2, 9)
    v = lambda x, y, r: r"$I%s$, $R = %d$" % (_toado7(x, y), r)
    return dict(dan="The circle $\\left(C\\right): %s$ has center $I$ and radius $R$ given by" % _tron7(a, b, R * R), tho=True, kq=v(a, b, R),
                nh=[_ml(1, v(-a, -b, R)), _ml(2, v(a, b, R * R)), _ml(1, v(-a, -b, R * R))],
                giai="Comparing with $\\left(x - a\\right)^2 + \\left(y - b\\right)^2 = R^2$ gives $a = %d$, $b = %d$, $R^2 = %d$."
                % (a, b, R * R) + XD7 + "Hence the center is $I%s$ and the radius is $R = %d$." % (_toado7(a, b), R))


def L10_C7_B21_TH115_MC_A_02(socau, dang=1):
    r"""Đọc tâm và bán kính từ phương trình dạng bình phương."""
    return _ra7(socau, _de_doc_chinh_tac7, "MC")


def _de_tong_abr7():
    a, b, R = _k0(-6, 6), _k0(-6, 6), random.randint(2, 9)
    c = a * a + b * b - R * R
    kq = a + b + R
    return dict(dan="The circle $\\left(C\\right): %s$ has center $I\\left(a;\\ b\\right)$ and radius $R$. Find $a + b + R$."
                    % _tron_khai_trien(a, b, c), kq=kq, nh=_so_nh7(kq, [_ml(1, R - a - b), _ml(2, a + b + R * R), _ml(9, a + b)]),
                giai="$-2a = %d$, $-2b = %d$, so $a = %d$, $b = %d$." % (-2 * a, -2 * b, a, b) + XD7 +
                r"$R = \sqrt{a^2 + b^2 - c} = \sqrt{%d + %d - %s} = %d$." % (a * a, b * b, _so7(c), R) + XD7 +
                "Hence $a + b + R = %d %s %d + %d = %d$." % (a, "+" if b > 0 else "-", abs(b), R, kq))


def L10_C7_B21_TH115_SA_A_02(socau):
    r"""Trả lời ngắn: tổng toạ độ tâm và bán kính (cặp với MC_A)."""
    return _ra7(socau, _de_tong_abr7, "SA")


def _de_la_duong_tron7():
    a, b = _k0(-5, 5), _k0(-5, 5)
    s = a * a + b * b
    c, c2 = s - random.randint(1, s + 8), s + random.randint(1, 9)
    a2, b2 = _k0(-4, 4), _k0(-4, 4)
    if a2 * a2 + b2 * b2 >= c2 or not c:
        return _de_la_duong_tron7()
    sg = lambda t: "+ %d" % t if t > 0 else "- %d" % -t
    nh = [_ml(4, r"$%s$" % _tron_khai_trien(a2, b2, c2)),
          _ml(5, r"$x^2 - y^2 %s %s %s = 0$" % (_don_thuc7(-2 * a, "x", False), _don_thuc7(-2 * b, "y", False), sg(c))),
          _ml(5, r"$x^2 + 2y^2 %s %s %s = 0$" % (_don_thuc7(-2 * a, "x", False), _don_thuc7(-2 * b, "y", False), sg(c)))]
    return dict(dan=r"Which of the following equations is the equation of a circle?", tho=True,
                kq=r"$%s$" % _tron_khai_trien(a, b, c), nh=nh,
                giai="$x^2 + y^2 - 2ax - 2by + c = 0$ is the equation of a circle if and only if $a^2 + b^2 - c > 0$." + XD7 +
                "For $%s$: $a = %d$, $b = %d$, $c = %d$, so $a^2 + b^2 - c = %d > 0$: this is a circle."
                % (_tron_khai_trien(a, b, c), a, b, c, s - c) + XD7 +
                "For $%s$: $a^2 + b^2 - c = %d < 0$, so it is not a circle."
                % (_tron_khai_trien(a2, b2, c2), a2 * a2 + b2 * b2 - c2) + XD7 +
                "In the other two equations the coefficients of $x^2$ and $y^2$ are different, so they are not circles.")


def L10_C7_B21_TH115_MC_B_01(socau, dang=1):
    r"""Nhận ra phương trình nào là phương trình đường tròn."""
    return _ra7(socau, _de_la_duong_tron7, "MC")


def _de_dem_m_tron7():
    a, b = _k0(-5, 5), random.randint(-5, 5)
    s = a * a + b * b
    if s < 3:
        return _de_dem_m_tron7()
    return dict(dan="Count the positive integers $m$ for which $%s + m = 0$ is the equation of a circle."
                    % _tron_khai_trien(a, b, 0)[:-4], kq=s - 1, nh=_so_nh7(s - 1, [_ml(6, s), _ml(6, s + 1), _ml(3, 4 * s - 1)]),
                giai="The equation has $a = %d$, $b = %d$, $c = m$; the condition is $a^2 + b^2 - c > 0$." % (a, b) + XD7 +
                r"$%d + %d - m > 0 \Leftrightarrow m < %d$." % (a * a, b * b, s) + XD7 +
                "The positive integers that satisfy it are $1;\\ 2;\\ \\ldots;\\ %d$: there are $%d$ of them." % (s - 1, s - 1))


def L10_C7_B21_TH115_SA_B_01(socau):
    r"""Trả lời ngắn: đếm m để phương trình là phương trình đường tròn (cặp với MC_B)."""
    return _ra7(socau, _de_dem_m_tron7, "SA")


def _de_tiep_tuyen7(mc):
    a, b, u, v = _k0(-5, 5), _k0(-5, 5), _k0(-5, 5), _k0(-5, 5)
    r2 = u * u + v * v
    xm, ym = a + u, b + v
    p, q, c = _rut_gon7(u, v, 0)[:2] + (0,)
    c = -(p * xm + q * ym)
    pt = _tron_khai_trien(a, b, a * a + b * b - r2)
    giai = ("The circle has center $I%s$. The tangent at $M$ is perpendicular to $IM$, so it has $\\overrightarrow{IM} = %s$ as a normal vector%s."
            % (_toado7(a, b), _toado7(u, v), "" if (p, q) == (u, v) else "; simplify to $%s$" % _toado7(p, q)) + XD7 +
            "Equation of the tangent: $%s \\Leftrightarrow %s$." % (_khai_trien7(p, q, xm, ym), _pt_duong_thang(p, q, c)))
    dan = "Given the circle $\\left(C\\right): %s$ and the point $M%s$ on $\\left(C\\right)$. " % (pt, _toado7(xm, ym))
    if mc:
        return dict(dan=dan + "The equation of the tangent to $\\left(C\\right)$ at $M$ is", tho=True, kq=_dt7(p, q, c),
                    nh=_nhieu_dt7((p, q, c), [_ml(2, (p, q, -(p * a + q * b))), _ml(1, (q, -p, -(q * xm - p * ym))), _ml(80, (p, q, -c))]), giai=giai)
    return dict(dan=dan + "The tangent to $\\left(C\\right)$ at $M$ has an equation of the form $%s + c = 0$. Find $c$."
                % _pt_duong_thang(p, q, 0)[:-4], kq=c, nh=_so_nh7(c, [_ml(80, -c), _ml(2, -(p * a + q * b)), _ml(4, p + q)]),
                giai=giai + XD7 + "Hence $c = %d$." % c)


def L10_C7_B21_TH116_MC_A_02(socau, dang=1):
    r"""Tiếp tuyến tại một điểm của đường tròn cho ở dạng khai triển."""
    return _ra7(socau, lambda: _de_tiep_tuyen7(True), "MC")


def L10_C7_B21_TH116_SA_A_01(socau):
    r"""Trả lời ngắn: hệ số tự do trong phương trình tiếp tuyến (cặp với MC_A)."""
    return _ra7(socau, lambda: _de_tiep_tuyen7(False), "SA")


def _de_vuong_tai_o7(mc):
    if mc:
        p, q = _k0(-6, 6), _k0(-6, 6)
        r2 = p * p + q * q
    else:
        p, q, R = random.choice(PYTAGO7)
        p, q = p * random.choice([1, -1]), q * random.choice([1, -1])
        r2 = R * R
    dan = "In the coordinate plane $Oxy$, given two points $A%s$ and $B%s$. " % (_toado7(2 * p, 0), _toado7(0, 2 * q))
    giai = ("$A$ lies on $Ox$ and $B$ lies on $Oy$, so triangle $OAB$ is right-angled at $O$; the circle passing through the three points $O$, $A$, $B$ has diameter $AB$." + XD7 + "The center is the midpoint of $AB$: $I%s$; $R^2 = IO^2 = %s^2 + %s^2 = %d$." % (_toado7(p, q), _so7(p), _so7(q), r2))
    if mc:
        return dict(dan=dan + "The equation of the circle passing through the three points $O$, $A$, $B$ is", tho=True, kq="$%s$" % _tron7(p, q, r2),
                    nh=_nhieu_tron7((p, q, r2), [_ml(2, (2 * p, 2 * q, r2)), _ml(3, (p, q, 4 * r2)), _ml(1, (-p, -q, r2))]),
                    giai=giai + XD7 + "Equation: $%s$." % _tron7(p, q, r2))
    return dict(dan=dan + "Find the radius of the circle passing through the three points $O$, $A$, $B$.", kq=R,
                nh=_so_nh7(R, [_ml(3, 2 * R), _ml(5, abs(p) + abs(q)), _ml(6, R * R)]), giai=giai + XD7 + "Hence $R = %d$." % R)


def L10_C7_B21_VD113_MC_A_02(socau, dang=1):
    r"""Đường tròn đi qua gốc toạ độ và hai điểm trên hai trục (VD)."""
    return _ra7(socau, lambda: _de_vuong_tai_o7(True), "MC")


def L10_C7_B21_VD113_SA_A_02(socau):
    r"""Trả lời ngắn: bán kính đường tròn qua gốc toạ độ và hai điểm trên hai trục (cặp với MC_A_02)."""
    return _ra7(socau, lambda: _de_vuong_tai_o7(False), "SA")


def _de_tam_tren_dt7(mc):
    a, b = random.randint(-4, 4), random.randint(-4, 4)
    x, y = random.choice([(1, 2), (1, 3), (2, 3), (1, 4), (3, 4), (2, 5)])
    cac = [(s * i, t * j) for i, j in ((x, y), (y, x)) for s in (1, -1) for t in (1, -1)]
    (u1, v1), (u2, v2) = random.sample(cac, 2)
    r2 = x * x + y * y
    A, B = (a + u1, b + v1), (a + u2, b + v2)
    # đường thẳng qua I, khác trung trực của AB
    p, q = random.choice([(1, 1), (1, -1), (1, 2), (2, 1), (1, -2), (2, -1), (3, 1), (1, 3)])
    c = -(p * a + q * b)
    m, n = B[0] - A[0], B[1] - A[1]
    if m * q == n * p or not c or (u1, v1) == (-u2, -v2):
        return _de_tam_tren_dt7(mc)
    tt = _rut_gon7(m, n, -(m * a + n * b))
    giai = ("The center $I$ is equidistant from $A$ and $B$, so it lies on the perpendicular bisector of $AB$: $%s$." % _pt_duong_thang(*tt) + XD7 +
            "The coordinates of $I$ are the solution of the system $\\begin{cases} %s \\\\ %s \\end{cases} \\Leftrightarrow I%s$."
            % (_pt_duong_thang(*tt), _pt_duong_thang(p, q, c), _toado7(a, b)) + XD7 +
            r"$R^2 = IA^2 = %s^2 + %s^2 = %d$." % (_so7(u1), _so7(v1), r2))
    dan = ("The circle $\\left(C\\right)$ passes through the two points $A%s$, $B%s$ and its center lies on the line $\\Delta: %s$. "
           % (_toado7(*A), _toado7(*B), _pt_duong_thang(p, q, c)))
    if mc:
        return dict(dan=dan + "The equation of $\\left(C\\right)$ is", tho=True, kq="$%s$" % _tron7(a, b, r2),
                    nh=_nhieu_tron7((a, b, r2), [_ml(1, (-a, -b, r2)), _ml(4, (b, a, r2)), (a, b, r2 + 1), _ml(6, A + (r2,))]),
                    giai=giai + XD7 + "Hence $\\left(C\\right): %s$." % _tron7(a, b, r2))
    return dict(dan=dan + "Let $I\\left(a;\\ b\\right)$ be the center and $R$ the radius of $\\left(C\\right)$. Find $a + b + R^2$.", kq=a + b + r2,
                nh=_so_nh7(a + b + r2, [_ml(8, a + b), _ml(8, r2), _ml(1, r2 - a - b)]),
                giai=giai + XD7 + "Hence $a + b + R^2 = %s = %d$." % (_tong7(a, b) + " + %d" % r2, a + b + r2))


def L10_C7_B21_VD114_MC_B_01(socau, dang=1):
    r"""Đường tròn qua hai điểm, có tâm thuộc một đường thẳng (VD)."""
    return _ra7(socau, lambda: _de_tam_tren_dt7(True), "MC")


def L10_C7_B21_VD114_SA_B_01(socau):
    r"""Trả lời ngắn: tâm và bán kính đường tròn có tâm thuộc một đường thẳng (cặp với MC_B)."""
    return _ra7(socau, lambda: _de_tam_tren_dt7(False), "SA")


def _de_du_quay7():
    h = random.choice([1, 2, 3, 4])
    R = random.choice([20, 25, 30, 40, 45, 50])
    b = R + h
    return dict(dan="A Ferris wheel has radius $%d$ m, and the lowest point of the wheel is $%d$ m above the ground. Choose the coordinate system $Oxy$ (unit: meters) with the axis $Ox$ on the ground and the axis $Oy$ passing through the center of the wheel. The equation of the circle representing the Ferris wheel is" % (R, h),
                tho=True, kq="$%s$" % _tron7(0, b, R * R), nh=[_ml(2, "$%s$" % _tron7(0, R, R * R)), _ml(1, "$%s$" % _tron7(b, 0, R * R)),
                                                              _ml(3, "$%s$" % _tron7(0, b, b * b))],
                giai="The center of the wheel lies on $Oy$ and is $%d + %d = %d$ (m) above the ground, so the center is $I%s$." % (R, h, b, _toado7(0, b)) + XD7 +
                "The radius is $R = %d$, so the equation is $%s$." % (R, _tron7(0, b, R * R)))


def L10_C7_B21_VD117_MC_A_02(socau, dang=1):
    r"""Vòng đu quay: lập phương trình đường tròn (VD)."""
    return _ra7(socau, _de_du_quay7, "MC")


def _de_day_cung7():
    d, h, R = random.choice([t for t in PYTAGO7 if t[2] in (5, 10, 13)])
    a, b, n = random.choice(PYTAGO5_7[:2])
    b *= random.choice([1, -1])
    xi, yi = random.randint(-6, 6), random.randint(-6, 6)
    c = random.choice([1, -1]) * d * n - (a * xi + b * yi)
    pt = _pt_duong_thang(a, b, c)
    return dict(dan="On a map with coordinate system $Oxy$ (the unit on each axis is the kilometer), a transmitter station at $I%s$ has a coverage radius of $%d$ km. A straight road has equation $%s$. " % (_toado7(xi, yi), R, pt),
                mc=r"The length of the part of the road inside the coverage area is", sa=r"Find the length of the part of the road inside the coverage area (in km).",
                kq=2 * h, dv=" km", nh=_so_nh7(2 * h, [_ml(4, h), _ml(5, d), _ml(5, 2 * R)]),
                giai="Distance from the station to the road: $d = \\dfrac{\\left|%s %s %s %d\\right|}{\\sqrt{%s^2 + %s^2}} = %d$ (km)."
                % (_tich7(a, xi), _cong_tich7(b, yi), "+" if c >= 0 else "-", abs(c), _so7(a), _so7(b), d) + XD7 +
                "The part of the road inside the coverage area is a chord of the circle with center $I$ and radius $%d$; half of the chord has length $\\sqrt{%d^2 - %d^2} = %d$ (km)." % (R, R, d, h) + XD7 + "Hence that part of the road has length $2\\cdot %d = %d$ (km)." % (h, 2 * h))


def L10_C7_B21_VD117_MC_B_01(socau, dang=1):
    r"""Độ dài đoạn đường nằm trong vùng phủ sóng (VD)."""
    return _ra7(socau, _de_day_cung7, "MC")


def L10_C7_B21_VD117_SA_B_01(socau):
    r"""Trả lời ngắn: độ dài đoạn đường nằm trong vùng phủ sóng (cặp với MC_B)."""
    return _ra7(socau, _de_day_cung7, "SA")


# ---------------------------------------------------------------------- Bài 22
ELIP7 = [(5, 4, 3), (5, 3, 4), (13, 12, 5), (13, 5, 12), (10, 8, 6), (10, 6, 8), (17, 15, 8), (17, 8, 15), (15, 12, 9), (15, 9, 12)]


def _pt_elip7(m, n, dau="+"):
    return r"\dfrac{x^2}{%d} %s \dfrac{y^2}{%d} = 1" % (m, dau, n)


def _de_tap_hop7():
    c, a = random.randint(2, 8), 0
    while a in (0, c):
        a = random.randint(1, 12)
    tong = a > c
    ten = "Ellipse" if tong else "Hyperbola"
    de = r"MF_1 + MF_2 = %d" % (2 * a) if tong else r"\left|MF_1 - MF_2\right| = %d" % (2 * a)
    return dict(dan="In the plane, given two fixed points $F_1$, $F_2$ with $F_1F_2 = %d$. The set of points $M$ satisfying $%s$ is which of the following curves?"
                    % (2 * c, de), tho=True, kq=ten, nh=[_ml(1, t, True) for t in ("Ellipse", "Hyperbola", "Parabola", "Circle") if t != ten],
                giai=("The sum of the distances from $M$ to two fixed points is $%d$ (constant) and $%d > F_1F_2 = %d$, so the set of points $M$ is an ellipse."
                      if tong else
                      "The difference of the distances from $M$ to two fixed points has absolute value $%d$ (constant) and $%d < F_1F_2 = %d$, so the set of points $M$ is a hyperbola.") % (2 * a, 2 * a, 2 * c))


def L10_C7_B22_NB118_MC_A_02(socau, dang=1):
    r"""Nhận ra elip, hypebol từ điều kiện về tổng, hiệu khoảng cách với số liệu cụ thể."""
    return _ra7(socau, _de_tap_hop7, "MC")


def _de_tong_hieu7():
    el = random.random() < 0.5
    a, b = random.randint(3, 12), random.randint(2, 11)
    if el and a <= b or a == b:
        return _de_tong_hieu7()
    if el:
        dan = "Given the ellipse $\\left(E\\right): %s$ with foci $F_1$, $F_2$, and let $M$ be a point on $\\left(E\\right)$. " % _pt_elip7(a * a, b * b)
        bt, giai = r"MF_1 + MF_2", "For every point $M$ on the ellipse, $MF_1 + MF_2 = 2a$."
    else:
        dan = "Given the hyperbola $\\left(H\\right): %s$ with foci $F_1$, $F_2$, and let $M$ be a point on $\\left(H\\right)$. " % _pt_elip7(a * a, b * b, "-")
        bt, giai = r"\left|MF_1 - MF_2\right|", "For every point $M$ on the hyperbola, $\\left|MF_1 - MF_2\\right| = 2a$."
    return dict(dan=dan, mc="The value of $%s$ is" % bt, sa="Find $%s$." % bt, kq=2 * a, nh=_so_nh7(2 * a, [_ml(3, a), _ml(4, a * a), _ml(5, 2 * b)]),
                giai=giai + XD7 + "We have $a^2 = %d$, so $a = %d$ and $2a = %d$." % (a * a, a, 2 * a))


def L10_C7_B22_NB118_MC_B_01(socau, dang=1):
    r"""Tổng (hiệu) khoảng cách từ một điểm của elip (hypebol) đến hai tiêu điểm."""
    return _ra7(socau, _de_tong_hieu7, "MC")


def L10_C7_B22_NB118_SA_B_01(socau):
    r"""Trả lời ngắn: tổng (hiệu) khoảng cách đến hai tiêu điểm (cặp với MC_B)."""
    return _ra7(socau, _de_tong_hieu7, "SA")


def _de_elip_nao7():
    a, b = sorted(random.sample(range(2, 11), 2), reverse=True)
    A, B = a * a, b * b
    return dict(dan=r"Which of the following equations is the standard equation of an ellipse?", tho=True, kq="$%s$" % _pt_elip7(A, B),
                nh=[_ml(2, "$%s$" % _pt_elip7(B, A)), _ml(1, "$%s$" % _pt_elip7(A, B, "-")), _ml(3, r"$\dfrac{x^2}{%d} + \dfrac{y^2}{%d} = -1$" % (A, B))],
                giai="The standard equation of an ellipse has the form $\\dfrac{x^2}{a^2} + \\dfrac{y^2}{b^2} = 1$ with $a > b > 0$." + XD7 +
                "The equation $%s$ has $a = %d > b = %d > 0$, so it is the standard equation of an ellipse." % (_pt_elip7(A, B), a, b) + XD7 +
                "In the equation $%s$ the denominator of $x^2$ is smaller than the denominator of $y^2$, so it is not a standard equation." % _pt_elip7(B, A))


def L10_C7_B22_NB119_MC_A_02(socau, dang=1):
    r"""Chọn phương trình chính tắc của elip giữa các phương trình gần giống nhau."""
    return _ra7(socau, _de_elip_nao7, "MC")


def _de_parabol_yeu_to7(mc):
    p = random.randint(1, 20)
    if mc:
        f = random.random() < 0.5
        v = (lambda t: r"$F\left(%s;\ 0\right)$" % _xx7(t)) if f else (lambda t: r"$x = %s$" % _xx7(t))
        h = p / 2.0 if f else -p / 2.0
        return dict(dan=("The parabola $y^2 = %dx$ has focus" if f else "The parabola $y^2 = %dx$ has directrix") % (2 * p), tho=True, kq=v(h),
                    nh=[_ml(8, v(-h)), _ml(4, v(2 * h)), _ml(4, v(4 * h))],
                    giai="Comparing with $y^2 = 2px$ gives $2p = %d$, $p = %d$." % (2 * p, p) + XD7 +
                    "The focus is $F\\left(\\dfrac{p}{2};\\ 0\\right) = F\\left(%s;\\ 0\\right)$ and the directrix is $x = -\\dfrac{p}{2} = %s$."
                    % (_xx7(p / 2.0), _xx7(-p / 2.0)))
    return dict(dan="Find the distance from the focus to the directrix of the parabola $y^2 = %dx$." % (2 * p), kq=p, nh=_so_nh7(p, [_ml(4, 2 * p), _ml(4, p / 2.0), _ml(4, 4 * p)]),
                giai="The parabola $y^2 = 2px$ has focus $F\\left(\\dfrac{p}{2};\\ 0\\right)$ and directrix $x = -\\dfrac{p}{2}$, so the distance between them is $p$." + XD7 + "We have $2p = %d$, so $p = %d$." % (2 * p, p))


def L10_C7_B22_NB119_MC_B_01(socau, dang=1):
    r"""Tiêu điểm, đường chuẩn của parabol từ phương trình chính tắc."""
    return _ra7(socau, lambda: _de_parabol_yeu_to7(True), "MC")


def L10_C7_B22_NB119_SA_B_01(socau):
    r"""Trả lời ngắn: khoảng cách từ tiêu điểm đến đường chuẩn (cặp với MC_B)."""
    return _ra7(socau, lambda: _de_parabol_yeu_to7(False), "SA")


def _de_tieu_diem7(mc):
    el = random.random() < 0.5
    a, b, c = random.choice(ELIP7)
    if not el:
        a, b, c = random.choice([(b, c, a), (c, b, a)])
    pt = _pt_elip7(a * a, b * b, "+" if el else "-")
    giai = (("The ellipse has $c^2 = a^2 - b^2 = %d - %d = %d$, so $c = %d$." if el else "The hyperbola has $c^2 = a^2 + b^2 = %d + %d = %d$, so $c = %d$.")
            % (a * a, b * b, c * c, c))
    if mc:
        v = lambda t: r"$F_1\left(-%s;\ 0\right)$, $F_2\left(%s;\ 0\right)$" % (t, t)
        khac = a * a + b * b if el else abs(a * a - b * b)
        return dict(dan=("The two foci of the ellipse $\\left(E\\right): %s$ are" if el else "The two foci of the hyperbola $\\left(H\\right): %s$ are") % pt, tho=True,
                    kq=v(c), nh=[_ml(5, v(a)), _ml(10, v(b)), _ml(6, v(_can7(khac) if khac not in (a * a, b * b, c * c, 0) else 2 * c))],
                    giai=giai + XD7 + "The two foci are %s." % v(c))
    return dict(dan=("Find the focal length of the ellipse $\\left(E\\right): %s$." if el else "Find the focal length of the hyperbola $\\left(H\\right): %s$.") % pt, kq=2 * c,
                nh=_so_nh7(2 * c, [_ml(7, c), _ml(5, 2 * a), _ml(10, 2 * b)]), giai=giai + XD7 + "The focal length is $2c = %d$." % (2 * c))


def L10_C7_B22_NB119_MC_B_02(socau, dang=1):
    r"""Tiêu điểm của elip, hypebol từ phương trình chính tắc."""
    return _ra7(socau, lambda: _de_tieu_diem7(True), "MC")


def L10_C7_B22_NB119_SA_B_02(socau):
    r"""Trả lời ngắn: tiêu cự của elip, hypebol (cặp với MC_C)."""
    return _ra7(socau, lambda: _de_tieu_diem7(False), "SA")


def _de_lap_elip7(kieu):
    a, b, c = random.choice(ELIP7)
    s = random.choice([1, -1])
    if kieu == 2:
        dan = "The standard equation of the ellipse with a vertex at $A%s$ and a focus at $F%s$ is" % (_toado7(s * a, 0), _toado7(s * c, 0))
        giai = "From the vertex $A$ we get $a = %d$, from the focus $F$ we get $c = %d$." % (a, c)
    else:
        dan = "The standard equation of the ellipse with a major axis of length $%d$ and focal length $%d$ is" % (2 * a, 2 * c)
        giai = "$2a = %d$, so $a = %d$; $2c = %d$, so $c = %d$." % (2 * a, a, 2 * c, c)
    return dict(dan=dan, tho=True, kq="$%s$" % _pt_elip7(a * a, b * b),
                nh=[_ml(4, "$%s$" % _pt_elip7(a * a, c * c)), _ml(2, "$%s$" % _pt_elip7(a * a, b * b, "-")), _ml(5, "$%s$" % _pt_elip7(a * a, a * a + c * c))],
                giai=giai + XD7 + r"$b^2 = a^2 - c^2 = %d - %d = %d$." % (a * a, c * c, b * b) + XD7 +
                "Hence the standard equation of the ellipse is $%s$." % _pt_elip7(a * a, b * b))


def L10_C7_B22_TH120_MC_A_02(socau, dang=1):
    r"""Phương trình elip biết một đỉnh trên trục lớn và một tiêu điểm."""
    return _ra7(socau, lambda: _de_lap_elip7(2), "MC")


def L10_C7_B22_TH120_MC_A_03(socau, dang=1):
    r"""Phương trình elip biết độ dài trục lớn và tiêu cự."""
    return _ra7(socau, lambda: _de_lap_elip7(3), "MC")


def _de_truc_nho7():
    a, b, c = random.choice(ELIP7)
    kieu = random.randrange(3)
    ds = [("the length of the major axis", a), ("the length of the minor axis", b), ("the focal length", c)]
    hoi = ds.pop(kieu)
    ct = [r"a^2 = b^2 + c^2 = %d + %d" % (b * b, c * c), r"b^2 = a^2 - c^2 = %d - %d" % (a * a, c * c),
          r"c^2 = a^2 - b^2 = %d - %d" % (a * a, b * b)][kieu]
    kq = 2 * hoi[1]
    return dict(dan="For an ellipse, %s is $%d$ and %s is $%d$. Find %s of the ellipse." % (ds[0][0], 2 * ds[0][1], ds[1][0], 2 * ds[1][1], hoi[0]), kq=kq,
                nh=_so_nh7(kq, [_ml(6, hoi[1]), _ml(7, abs(ds[0][1] - ds[1][1]) * 2), _ml(7, ds[0][1] + ds[1][1])]),
                giai="Let $2a$, $2b$, $2c$ be the length of the major axis, the length of the minor axis and the focal length of the ellipse, respectively." + XD7 +
                "$%s = %d$, so %s is $2\\cdot %d = %d$." % (ct, hoi[1] ** 2, hoi[0], hoi[1], kq))


def L10_C7_B22_TH120_SA_A_02(socau):
    r"""Trả lời ngắn: tìm yếu tố còn lại của elip khi biết hai yếu tố (cặp với MC_A)."""
    return _ra7(socau, _de_truc_nho7, "SA")


HYP7 = [(3, 4, 5), (4, 3, 5), (6, 8, 10), (8, 6, 10), (5, 12, 13), (12, 5, 13), (8, 15, 17), (15, 8, 17), (9, 12, 15), (12, 9, 15)]


def _de_lap_hyp7():
    a, b, c = random.choice(HYP7)
    s = random.choice([1, -1])
    return dict(dan="The standard equation of the hyperbola with a vertex at $A%s$ and a focus at $F%s$ is" % (_toado7(s * a, 0), _toado7(s * c, 0)), tho=True,
                kq="$%s$" % _pt_elip7(a * a, b * b, "-"),
                nh=[_ml(4, "$%s$" % _pt_elip7(a * a, c * c, "-")), _ml(2, "$%s$" % _pt_elip7(b * b, a * a, "-")), _ml(4, "$%s$" % _pt_elip7(c * c, b * b))],
                giai="From the vertex $A$ we get $a = %d$, from the focus $F$ we get $c = %d$." % (a, c) + XD7 +
                r"$b^2 = c^2 - a^2 = %d - %d = %d$." % (c * c, a * a, b * b) + XD7 +
                "Hence the standard equation of the hyperbola is $%s$." % _pt_elip7(a * a, b * b, "-"))


def L10_C7_B22_TH121_MC_A_02(socau, dang=1):
    r"""Phương trình hypebol biết một đỉnh và một tiêu điểm."""
    return _ra7(socau, _de_lap_hyp7, "MC")


def _de_yeu_to_hyp7():
    a, b, c = random.choice(HYP7)
    kieu = random.randrange(3)
    ds = [("the length of the transverse axis", a), ("the length of the conjugate axis", b), ("the focal length", c)]
    hoi = ds.pop(kieu)
    ct = [r"a^2 = c^2 - b^2 = %d - %d" % (c * c, b * b), r"b^2 = c^2 - a^2 = %d - %d" % (c * c, a * a),
          r"c^2 = a^2 + b^2 = %d + %d" % (a * a, b * b)][kieu]
    kq = 2 * hoi[1]
    return dict(dan="For a hyperbola, %s is $%d$ and %s is $%d$. Find %s of the hyperbola." % (ds[0][0], 2 * ds[0][1], ds[1][0], 2 * ds[1][1], hoi[0]), kq=kq,
                nh=_so_nh7(kq, [_ml(6, hoi[1]), _ml(7, abs(ds[0][1] - ds[1][1]) * 2), _ml(7, ds[0][1] + ds[1][1])]),
                giai="Let $2a$, $2b$, $2c$ be the length of the transverse axis, the length of the conjugate axis and the focal length of the hyperbola, respectively." + XD7 +
                "$%s = %d$, so %s is $2\\cdot %d = %d$." % (ct, hoi[1] ** 2, hoi[0], hoi[1], kq))


def L10_C7_B22_TH121_SA_A_01(socau):
    r"""Trả lời ngắn: tìm yếu tố còn lại của hypebol khi biết hai yếu tố (cặp với MC_A)."""
    return _ra7(socau, _de_yeu_to_hyp7, "SA")


def _de_par_chuan7():
    p = random.randint(1, 16)
    v = lambda t: r"$y^2 = %s$" % _don_thuc7(t, "x")
    return dict(dan="The standard equation of the parabola with directrix $x = %s$ is" % _xx7(-p / 2.0), tho=True, kq=v(2 * p),
                nh=[_ml(1, v(p)), _ml(1, v(4 * p)), _ml(3, r"$x^2 = %dy$" % (2 * p))],
                giai="The directrix of the parabola $y^2 = 2px$ is $x = -\\dfrac{p}{2}$, so $\\dfrac{p}{2} = %s$, $p = %d$." % (_xx7(p / 2.0), p) + XD7 +
                "Hence the standard equation of the parabola is $y^2 = %dx$." % (2 * p))


def L10_C7_B22_TH122_MC_A_02(socau, dang=1):
    r"""Phương trình parabol biết đường chuẩn."""
    return _ra7(socau, _de_par_chuan7, "MC")


def _de_par_qua_diem7(mc):
    x0, k = random.randint(1, 9), random.randint(1, 5)
    y0 = random.choice([1, -1]) * k * x0
    he = k * k * x0
    if he % 2 or he > 98 or x0 == abs(y0):
        return _de_par_qua_diem7(mc)
    v = lambda t: r"$y^2 = %s$" % _don_thuc7(t, "x")
    giai = ("The parabola has standard equation $y^2 = 2px$ and passes through $M%s$, so $%s^2 = 2p\\cdot %d$." % (_toado7(x0, y0), _so7(y0), x0) + XD7 +
            r"Hence $2p = \dfrac{%d}{%d} = %d$." % (y0 * y0, x0, he))
    if mc:
        nh = [_ml(1 if t in (he // 2, 2 * he) else 0, v(t), True) for t in dict.fromkeys((he // 2, 2 * he, k * x0, he + 2)) if t != he]
        return dict(dan="The standard equation of the parabola with vertex at the origin, focus on the ray $Ox$, passing through the point $M%s$ is" % _toado7(x0, y0),
                    tho=True, kq=v(he), nh=nh[:3], giai=giai + XD7 + "Hence the parabola has equation $y^2 = %dx$." % he)
    return dict(dan="The parabola with standard equation $y^2 = 2px$ passes through the point $M%s$. Find $p$." % _toado7(x0, y0), kq=he // 2,
                nh=_so_nh7(he // 2, [_ml(1, he), _ml(1, he / 4.0), _ml(1, 2 * he)]), giai=giai + XD7 + "Hence $p = %d$." % (he // 2))


def L10_C7_B22_TH122_MC_A_03(socau, dang=1):
    r"""Phương trình parabol đi qua một điểm."""
    return _ra7(socau, lambda: _de_par_qua_diem7(True), "MC")


def L10_C7_B22_TH122_SA_A_01(socau):
    r"""Trả lời ngắn: tham số tiêu của parabol đi qua một điểm (cặp với MC_A)."""
    return _ra7(socau, lambda: _de_par_qua_diem7(False), "SA")


def _de_chao7():
    p = random.choice([20, 24, 30, 32, 36, 40, 45, 48, 50, 60])
    h = random.choice([i for i in range(20, 101, 5) if i * i % (2 * p) == 0 and 4 <= i * i // (2 * p) < i] or [0])
    if not h:
        return _de_chao7()
    s = h * h // (2 * p)
    return dict(dan="A satellite dish has a cross-section through its axis that is part of a parabola. The opening of the dish is $%d$ cm wide and the dish is $%d$ cm deep. The receiver is placed at the focus of the parabola. " % (2 * h, s), mc=r"The distance from the receiver to the vertex of the dish is",
                sa=r"Find the distance from the receiver to the vertex of the dish (in cm).", kq=_xx7(p / 2.0), dv=" cm",
                nh=_so_nh7(p / 2.0, [_ml(1, p), _ml(2, 2 * p), _ml(3, h / 2.0)]),
                giai="Choose the coordinate system $Oxy$ with origin $O$ at the vertex of the dish and the axis $Ox$ along its axis of symmetry. The parabola has equation $y^2 = 2px$." + XD7 +
                "The edge of the dish is the point $%s$, so $%d^2 = 2p\\cdot %d \\Leftrightarrow p = %d$." % (_toado7(s, h), h, s, p) + XD7 +
                "The distance from the focus to the vertex is $\\dfrac{p}{2} = %s$ (cm)." % _xx7(p / 2.0))


def L10_C7_B22_VD123_MC_B_01(socau, dang=1):
    r"""Chảo ăng-ten parabol: từ độ rộng và độ sâu tìm vị trí tiêu điểm (VD)."""
    return _ra7(socau, _de_chao7, "MC")


def L10_C7_B22_VD123_SA_B_01(socau):
    r"""Trả lời ngắn: vị trí tiêu điểm của chảo ăng-ten parabol (cặp với MC_B)."""
    return _ra7(socau, _de_chao7, "SA")


def _de_thap7():
    b, y, k = random.choice([(3, 4, 5), (4, 3, 5), (5, 12, 13), (12, 5, 13), (8, 15, 17), (15, 8, 17)])
    t, s = random.choice([(1, 1), (2, 1), (2, 2), (3, 1), (4, 1), (5, 1), (1, 2), (3, 2)])
    a = b * s
    b, y = b * t, y * t
    if not 12 <= b <= 60 or not 8 <= a <= 40:
        return _de_thap7()
    kq = 2 * k * s
    return dict(dan="A cooling tower has a cross-section through its axis that is a hyperbola with equation $%s$, where the origin is the center of the narrowest part, the axis $Oy$ is the axis of the tower and the unit on each axis is the meter. " % _pt_elip7(a * a, b * b, "-"),
                mc="The diameter of the tower at a position $%d$ m above the narrowest part is" % y,
                sa="Find the diameter of the tower at a position $%d$ m above the narrowest part (in meters)." % y, kq=kq, dv=" m",
                nh=_so_nh7(kq, [_ml(4, k * s), _ml(5, 2 * a), 2 * a + y]),
                giai="Substitute $y = %d$ into the equation: $\\dfrac{x^2}{%d} = 1 + \\dfrac{%d}{%d} = \\dfrac{%d}{%d}$."
                % (y, a * a, y * y, b * b, b * b + y * y, b * b) + XD7 +
                r"Hence $x^2 = %d$, $\left|x\right| = %d$." % ((k * s) ** 2, k * s) + XD7 + "The diameter of the tower is $2\\cdot %d = %d$ (m)." % (k * s, kq))


def L10_C7_B22_VD123_MC_C_01(socau, dang=1):
    r"""Tháp làm mát dạng hypebol: đường kính tại một độ cao (VD)."""
    return _ra7(socau, _de_thap7, "MC")


def L10_C7_B22_VD123_SA_C_01(socau):
    r"""Trả lời ngắn: đường kính của tháp làm mát dạng hypebol (cặp với MC_C)."""
    return _ra7(socau, _de_thap7, "SA")


def _de_tau_gan7():
    u, v, n = random.choice([(3, 4, 5), (4, 3, 5), (4, -3, 5), (3, -4, 5), (-3, 4, 5), (-4, 3, 5)])
    k = random.choice([2, 3, 4, 5])
    t0 = random.randint(2, 6)
    x0, y0 = random.randint(-12, 12), random.randint(-12, 12)
    s = random.choice([-2, -1, 1, 2])
    U, V = u * k, v * k
    M = (x0 + U * t0 - v * s, y0 + V * t0 + u * s)
    if not x0 or not y0 or abs(M[0]) > 90:
        return _de_tau_gan7()
    A = U * U + V * V
    p, q = x0 - M[0], y0 - M[1]
    lin = p * U + q * V
    return dict(dan="On a radar screen with coordinate system $Oxy$ (the unit on each axis is the kilometer), $t$ hours after tracking begins, a ship is at the position with coordinates $\\begin{cases} x = %d %s \\\\ y = %d %s \\end{cases}$. An island is at the position $M%s$. "
                    % (x0, _don_thuc7(U, "t", False), y0, _don_thuc7(V, "t", False), _toado7(*M)),
                mc=r"The ship is nearest to the island after", sa=r"After how many hours is the ship nearest to the island?", kq=t0, dv=" hours",
                nh=_so_nh7(t0, [t0 + 1, t0 - 1, 2 * t0]),
                giai="At time $t$, the ship is at the position $A$ with $\\overrightarrow{MA} = \\left(%d %s;\\ %d %s\\right)$."
                % (p, _don_thuc7(U, "t", False), q, _don_thuc7(V, "t", False)) + XD7 +
                "The ship is nearest to the island when $MA$ is perpendicular to the path of the ship, that is, $\\overrightarrow{MA}\\cdot\\overrightarrow{u} = 0$ with $\\overrightarrow{u} = %s$."
                % _toado7(U, V) + XD7 +
                r"$%d %s = 0 \Leftrightarrow t = %d$." % (lin, _don_thuc7(A, "t", False), t0))


def L10_C7_B22_VD124_MC_B_01(socau, dang=1):
    r"""Thời điểm tàu gần đảo nhất (VDC)."""
    return _ra7(socau, _de_tau_gan7, "MC")


def L10_C7_B22_VD124_SA_B_01(socau):
    r"""Trả lời ngắn: thời điểm tàu gần đảo nhất (VDC, cặp với MC_B)."""
    return _ra7(socau, _de_tau_gan7, "SA")


# ---------------------------------------------------------------------- Tự luận
def _tl7(socau, ham_de, dong):
    cau, da_co = "", set()
    while len(da_co) < socau:
        debai, ys = ham_de()
        if (debai, ys[0][0], ys[1][0]) not in da_co:
            da_co.add((debai, ys[0][0], ys[1][0]))
            cau += TL_answer_text(debai, ys, 0, 0, dong)
    return cau


def _de_tl_tam_giac7():
    while True:
        A, B, C = _tam_giac7()
        n = (C[0] - B[0], C[1] - B[1])
        g = math.gcd(abs(n[0]), abs(n[1]))
        S2 = abs((B[0] - A[0]) * (C[1] - A[1]) - (C[0] - A[0]) * (B[1] - A[1]))
        if n[0] and n[1] and (B[0] + C[0]) % 2 == 0 and (B[1] + C[1]) % 2 == 0 and S2 % 2 == 0:
            break
    M = ((B[0] + C[0]) // 2, (B[1] + C[1]) // 2)
    if M[0] == A[0] or M[1] == A[1] or n[0] * (M[1] - A[1]) == n[1] * (M[0] - A[0]):
        return _de_tl_tam_giac7()
    cao = _rut_gon7(n[0] // g, n[1] // g, -(n[0] // g * A[0] + n[1] // g * A[1]))
    u = (M[0] - A[0], M[1] - A[1])
    tt = _rut_gon7(u[1], -u[0], -(u[1] * A[0] - u[0] * A[1]))
    return ("In the coordinate plane $Oxy$, given triangle $ABC$ with $A%s$, $B%s$, $C%s$." % (_toado7(*A), _toado7(*B), _toado7(*C)),
            [("Write the equation of the altitude from vertex $A$.", _pt_duong_thang(*cao),
              "The altitude from $A$ has $\\overrightarrow{BC} = %s$ as a normal vector." % _toado7(*n) + XD7 +
              "Equation: $%s$." % _pt_duong_thang(*cao)),
             ("Write the equation of the median from vertex $A$.", _pt_duong_thang(*tt),
              "The midpoint of $BC$ is $M%s$; $\\overrightarrow{AM} = %s$ is a direction vector of the median." % (_toado7(*M), _toado7(*u)) + XD7 +
              "Equation: $%s$." % _pt_duong_thang(*tt))])


def L10_C7_B19_VD107_TL_B_01(socau, dong=1):
    r"""Tự luận: đường cao và đường trung tuyến của tam giác (VD)."""
    return _tl7(socau, _de_tl_tam_giac7, dong)


def _de_tl_bc_kc7():
    a, b, n = random.choice(PYTAGO5_7[:2])
    b *= random.choice([1, -1])
    xb, yb = random.randint(-5, 5), random.randint(-5, 5)
    k = random.choice([-2, -1, 1, 2])
    B, C = (xb, yb), (xb + k * b, yb - k * a)
    xa, ya = random.randint(-6, 6), random.randint(-6, 6)
    c = -(a * xb + b * yb)
    tu = abs(a * xa + b * ya + c)
    if not tu:
        return _de_tl_bc_kc7()
    S = _xx7(tu / float(n) * abs(k) * n / 2)
    return ("In the coordinate plane $Oxy$, given triangle $ABC$ with $A%s$, $B%s$, $C%s$." % (_toado7(xa, ya), _toado7(*B), _toado7(*C)),
            [(r"Write the general equation of the line $BC$.", _pt_duong_thang(a, b, c),
              "$\\overrightarrow{BC} = %s$, so a normal vector of $BC$ is $%s$." % (_toado7(k * b, -k * a), _toado7(a, b)) + XD7 +
              "Equation of $BC$: $%s$." % _pt_duong_thang(a, b, c)),
             ("Find the length of the altitude from $A$ and the area of triangle $ABC$.", r"h = %s;\ S = %s" % (_xx7(tu / float(n)), S),
              "The length of the altitude from $A$ is the distance from $A$ to $BC$:" + XD7 +
              r"$h = \dfrac{\left|%s %s %s %d\right|}{\sqrt{%s^2 + %s^2}} = \dfrac{%d}{%d} = %s$."
              % (_tich7(a, xa), _cong_tich7(b, ya), "+" if c >= 0 else "-", abs(c), _so7(a), _so7(b), tu, n, _xx7(tu / float(n))) + XD7 +
              "$BC = \\sqrt{%s^2 + %s^2} = %d$, so $S = \\dfrac{1}{2}\\cdot BC\\cdot h = %s$." % (_so7(k * b), _so7(-k * a), abs(k) * n, S))])


def L10_C7_TH107_TH110_TL_A_01(socau, dong=1):
    r"""Tự luận hai đơn vị kiến thức: phương trình cạnh BC; độ dài đường cao và diện tích tam giác."""
    return _tl7(socau, _de_tl_bc_kc7, dong)


def _de_tl_tron_tt7():
    a, b, u, v = _k0(-5, 5), _k0(-5, 5), _k0(-5, 5), _k0(-5, 5)
    r2 = u * u + v * v
    M = (a + u, b + v)
    p, q, _ = _rut_gon7(u, v, 0)
    c = -(p * M[0] + q * M[1])
    return ("In the coordinate plane $Oxy$, given the circle $\\left(C\\right)$ with center $I%s$ passing through the point $M%s$." % (_toado7(a, b), _toado7(*M)),
            [("Write the equation of the circle $\\left(C\\right)$.", _tron7(a, b, r2),
              r"$R^2 = IM^2 = %s^2 + %s^2 = %d$." % (_so7(u), _so7(v), r2) + XD7 + "Equation: $%s$." % _tron7(a, b, r2)),
             ("Write the equation of the tangent to $\\left(C\\right)$ at $M$.", _pt_duong_thang(p, q, c),
              "The tangent at $M$ has $\\overrightarrow{IM} = %s$ as a normal vector." % _toado7(u, v) + XD7 +
              "Equation: $%s$." % _pt_duong_thang(p, q, c))])


def L10_C7_TH112_TH116_TL_A_01(socau, dong=1):
    r"""Tự luận hai đơn vị kiến thức: lập phương trình đường tròn; tiếp tuyến tại một điểm."""
    return _tl7(socau, _de_tl_tron_tt7, dong)


def _de_tl_elip_par7():
    a, b, c = random.choice(ELIP7)
    return ("In the coordinate plane $Oxy$, do the following tasks.",
            [("Write the standard equation of the ellipse $\\left(E\\right)$ with a major axis of length $%d$ and focal length $%d$." % (2 * a, 2 * c),
              _pt_elip7(a * a, b * b), "$a = %d$, $c = %d$, so $b^2 = a^2 - c^2 = %d$." % (a, c, b * b) + XD7 +
              "Equation: $%s$." % _pt_elip7(a * a, b * b)),
             ("Write the standard equation of the parabola $\\left(P\\right)$ whose focus is the focus of $\\left(E\\right)$ with positive x-coordinate.",
              r"y^2 = %dx" % (4 * c), "The focus of $\\left(E\\right)$ with positive x-coordinate is $F%s$, so $\\dfrac{p}{2} = %d$, $p = %d$." % (_toado7(c, 0), c, 2 * c)
              + XD7 + "Equation: $y^2 = %dx$." % (4 * c))])


def L10_C7_TH120_TH122_TL_A_01(socau, dong=1):
    r"""Tự luận hai đơn vị kiến thức: phương trình elip; phương trình parabol có cùng tiêu điểm."""
    return _tl7(socau, _de_tl_elip_par7, dong)


def _de_tl_ham7():
    a, x0, k = random.choice([(10, 6, 8), (10, 8, 6), (15, 9, 12), (15, 12, 9)])
    b = 5 if a == 10 else random.choice([5, 10])
    y0 = b * k // a
    cao = y0 + random.choice([-1, 1, 2])
    duoc = cao < y0
    return ("A tunnel has a cross-section in the shape of a half ellipse; the road is $%d$ m wide and the highest point of the tunnel is $%d$ m above the road. Choose the coordinate system $Oxy$ (unit: meters) with origin $O$ at the middle of the road and the axis $Ox$ along the road surface." % (2 * a, b),
            [(r"Write the equation of the ellipse containing the cross-section of the tunnel.", _pt_elip7(a * a, b * b),
              "The ellipse meets the axis $Ox$ at the points with x-coordinates $\\pm %d$ and the axis $Oy$ at the points with y-coordinates $\\pm %d$." % (a, b) + XD7 +
              "Equation: $%s$." % _pt_elip7(a * a, b * b)),
             ("A vertical lamp post $%d$ m high is to be placed on the road, $%d$ m from the middle of the road. Does the lamp post fit inside the tunnel? Explain." % (cao, x0), r"\text{%s}" % ("Yes" if duoc else "No"),
              "At $x = %d$: $\\dfrac{y^2}{%d} = 1 - \\dfrac{%d}{%d} = \\dfrac{%d}{%d}$, so $y = %d$ (m)."
              % (x0, b * b, x0 * x0, a * a, k * k, a * a, y0) + XD7 +
              ("Since $%d < %d$, the lamp post fits inside the tunnel." if duoc else "Since $%d > %d$, the lamp post does not fit inside the tunnel.") % (cao, y0))])


def L10_C7_B22_VD123_TL_B_01(socau, dong=1):
    r"""Tự luận: đường hầm nửa elip và cột đèn (VD)."""
    return _tl7(socau, _de_tl_ham7, dong)


# ----------------------------------------------------------------------
# LÀM SẠCH LATEX (29/12/2026): bỏ "1x", "x + 0", "0x", "+ -3", đóng ngoặc số âm sau dấu nhân.
# ----------------------------------------------------------------------
def _lam_sach_latex(s):
    s = re.sub(r"(?<![\d.,^{])1([xym])(?![0-9])", r"\1", s)
    s = re.sub(r"(?:(?<=[xyt}])|(?<=[^\d]\)))(?<!\{,\}) [+-] 0(?![\d.,A-Za-z])", "", s)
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
    if re.match(r"^L10_C7_.*_\d\d$", _ten) and callable(_ham):
        globals()[_ten] = _boc_lam_sach(_ham)


# ======================================================================
# CÁCH HỎI (cô Lan 29/12/2026): cùng số liệu, cùng đáp án, khác lời văn. Xem cach_hoi.py.
# Mỗi dòng: [câu gốc, các cách nói tương đương]. Muốn thêm cách hỏi: thêm một chuỗi vào dòng tương ứng.
# ======================================================================
CACH_HOI = [
    [r"A vertical lamp post @1 m high is to be placed on the road, @2 m from the middle of the road. Does the lamp post fit inside the tunnel? Explain.",
     r"Can a vertical lamp post @1 m high be put up inside the tunnel at a position @2 m from the middle of the road? Why?",
     r"At the position @2 m from the middle of the road, can a vertical lamp post @1 m high be put up inside the tunnel? Explain."],
    [r"On a radar screen with coordinate system @1 (the unit on each axis is the kilometer), @2 hours after tracking begins, a ship is at the position with coordinates @3.",
     r"A ship is tracked on a radar screen with coordinate system @1 (the unit on each axis is the kilometer). After @2 hours from the start of tracking, the ship is at the position with coordinates @3.",
     r"A ship is tracked by radar in the coordinate system @1 (the unit on each axis is the kilometer). The coordinates of the ship after @2 hours of tracking are @3."],
    [r"On a map placed in the coordinate plane @1 (unit: kilometers), a straight road has equation @2 and a rescue station is at the point @3.",
     r"In the coordinate plane @1 (unit: kilometers), a rescue station is placed at @3 near the straight road with equation @2.",
     r"A rescue station at @3 serves a straight road. On a map with coordinate system @1 (unit: kilometers), the road has equation @2."],
    [r"On a map placed in the coordinate plane @1 (unit: kilometers), a straight road has equation @2 and a transmitter station is at @3.",
     r"In the coordinate plane @1 (unit: kilometers), a transmitter station is at @3 near the straight road with equation @2.",
     r"On a map with coordinate system @1 (unit: kilometers), the straight road @2 passes near a transmitter station at @3."],
    [r"A transmitter station at @1 has a coverage radius @2 (in kilometers). The point @3 lies exactly on the boundary of the coverage area.",
     r"The coverage area of a transmitter station at @1 is a disk of radius @2 (in kilometers); the farthest position still covered in one direction is @3.",
     r"A transmitter station is placed at @1. The point @3 is on the boundary of the coverage area, which has radius @2 (in kilometers)."],
    [r"A ship sails straight along the line with equation @1 in the coordinate system @2 (unit: km). An island is at the point @3.",
     r"On a sea chart with coordinate system @2 (unit: km), a ship follows the line @1, while an island is at @3.",
     r"An island is at @3 in the coordinate system @2 (unit: km). A ship passes through these waters along the line with equation @1."],
    [r"The cross-section of a satellite dish has the shape of a parabola with equation @1 (unit: centimeters) in the chosen coordinate system.",
     r"A satellite dish is made so that its cross-section through the axis is the parabola @1 in the chosen coordinate system (unit: centimeters).",
     r"In a coordinate system whose unit is the centimeter, the cross-section of a receiving dish is the parabola @1."],
    [r"A tunnel has a cross-section in the shape of a half ellipse; the road is @1 m wide and the highest point of the tunnel is @2 m above the road.",
     r"The cross-section of a tunnel through a mountain is a half ellipse; the road is @1 m wide and the tunnel is @2 m high at its highest point.",
     r"A tunnel is dug with a half-elliptical cross-section, @2 m high at the highest point and with a road @1 m wide."],
    [r"A model plane flies along a circle with center @1 in the coordinate plane @2 (the unit on each axis is the meter).",
     r"A model plane is controlled so that it flies around the position @1 along a circle in the coordinate plane @2 (the unit on each axis is the meter).",
     r"In the coordinate plane @2 (the unit on each axis is the meter), the flight path of a model plane is a circle with center @1."],
    [r"In the plane, given two fixed points @1, @2 with @3. The set of points @4 satisfying @5 is which of the following curves?",
     r"Given two fixed points @1, @2 with @3. The points @4 of the plane satisfying @5 form which of the following curves?",
     r"In the plane, the point @4 varies so that @5, where @1, @2 are fixed and @3. The point @4 always lies on which of the following curves?"],
    [r"A satellite dish has a cross-section through its axis that is part of a parabola. The opening of the dish is @1 cm wide and the dish is @2 cm deep.",
     r"The cross-section through the axis of a receiving dish is part of a parabola; the diameter of its opening is @1 cm and its depth is @2 cm.",
     r"A satellite dish is made @2 cm deep, with an opening @1 cm wide and a cross-section through its axis that is part of a parabola."],
    [r"If the coverage radius is reduced to @1 km, the road has no common point with the boundary of the coverage area",
     r"When the coverage radius is only @1 km, the road does not meet the boundary of the coverage area",
     r"With a coverage radius of @1 km, the boundary of the coverage area and the road have no common point"],
    [r"If the coverage radius is reduced to @1 km, the road has exactly one common point with the boundary of the coverage area",
     r"When the coverage radius is only @1 km, the road is tangent to the boundary of the coverage area",
     r"With a coverage radius of @1 km, the boundary of the coverage area and the road have exactly one common point"],
    [r"Which of the following equations is the \textbf{general equation} of a line?",
     r"Which equation below is the \textbf{general equation} of a line?",
     r"Choose the equation that has the form of the \textbf{general equation} of a line.",
     r"Among the following, which is the \textbf{general equation} of a line?"],
    [r"The standard equation of the parabola with vertex at the origin, focus on the ray @1, passing through the point @2 is",
     r"The standard equation of the parabola passing through the point @2, with vertex at the origin and focus on the ray @1, is",
     r"A parabola has its vertex at the origin and its focus on the ray @1. Given that it passes through @2, its standard equation is"],
    [r"Write the standard equation of the parabola @1 whose focus is the focus of @2 with positive x-coordinate.",
     r"The parabola @1 has as its focus the focus of @2 with positive x-coordinate. Write the standard equation of @1.",
     r"Find the standard equation of the parabola @1, given that the focus of @1 is the focus of @2 with positive x-coordinate."],
    [r"The line passing through the focus of @1 and perpendicular to @2 cuts @3 in a segment of length @4",
     r"The line perpendicular to @2 at the focus of @1 meets @3 at two points at a distance of @4 from each other",
     r"The chord of @3 through the focus of @1 perpendicular to @2 has length @4"],
    [r"a transmitter station at @1 has a coverage radius of @2 km. A straight road has equation @3.",
     r"a transmitter station with a coverage radius of @2 km is placed at @1. Nearby there is a straight road with equation @3.",
     r"the straight road with equation @3 passes through the coverage area of a transmitter station at @1, whose coverage radius is @2 km."],
    [r"For every point @1 on @2, the absolute value of the difference of the distances from @1 to the two foci is @3",
     r"The difference of the distances from any point @1 of @2 to the two foci has absolute value @3",
     r"If the point @1 lies on @2, then the two distances from @1 to the two foci differ by @3"],
    [r"The line $d$ passes through the point @1 and is parallel to the line @2; it has an equation of the form @3. Find @4.",
     r"The line $d$ has an equation of the form @3, passes through the point @1 and is parallel to the line @2. Calculate @4.",
     r"The line $d$ through the point @1 is parallel to the line @2 and has equation @3. What is the value of @4?"],
    [r"For a hyperbola, the length of the transverse axis is @1 and the length of the conjugate axis is @2. Find the focal length of the hyperbola.",
     r"Given a hyperbola with a transverse axis of length @1 and a conjugate axis of length @2. What is its focal length?",
     r"Calculate the distance between the two foci of the hyperbola with a transverse axis of length @1 and a conjugate axis of length @2."],
    [r"For a hyperbola, the length of the transverse axis is @1 and the focal length is @2. Find the length of the conjugate axis of the hyperbola.",
     r"Given a hyperbola with a transverse axis of length @1 and focal length @2. How long is its conjugate axis?",
     r"Calculate the length of the conjugate axis of the hyperbola, given that the transverse axis is @1 long and the distance between the two foci is @2."],
    [r"For a hyperbola, the length of the conjugate axis is @1 and the focal length is @2. Find the length of the transverse axis of the hyperbola.",
     r"Given a hyperbola with a conjugate axis of length @1 and focal length @2. How long is its transverse axis?",
     r"Calculate the length of the transverse axis of the hyperbola, given that the conjugate axis is @1 long and the distance between the two foci is @2."],
    [r"The graph of the linear function @1 is a line. The general equation of that line is",
     r"The line that is the graph of the function @1 has general equation",
     r"Write the general equation of the line @1.",
     r"Let the line $d$ be the graph of the function @1. The general equation of $d$ is"],
    [r"For the covered part of the road to be at least @1 km long, it is enough for the coverage radius to be @2 km or more",
     r"It is enough for the coverage radius to be @2 km or more for the covered part of the road to be at least @1 km long",
     r"To cover at least @1 km of the road, a coverage radius of not less than @2 km is enough"],
    [r"Let the circumscribed circle of the triangle have equation @1. Find the coordinates of its center @2.",
     r"The circumscribed circle of the triangle has an equation of the form @1. Determine the coordinates of the center @2 of the circle.",
     r"Write the equation of the circumscribed circle of the triangle in the form @1, then find the coordinates of the center @2."],
    [r"For the covered part of the road to be at least @1 km long, the coverage radius must be @2 km or more",
     r"The covered part of the road is at least @1 km long when the coverage radius is not less than @2 km",
     r"To cover at least @1 km of the road, the coverage radius must be not less than @2 km"],
    [r"Write the standard equation of the ellipse whose major axis has length @1 and whose minor axis has length @2.",
     r"The ellipse with a major axis of length @1 and a minor axis of length @2 has standard equation",
     r"The standard equation of the ellipse whose major and minor axes have lengths @1 and @2, respectively, is",
     r"An ellipse has a minor axis of length @2 and a major axis of length @1. The standard equation of this ellipse is"],
    [r"The line $d$ passes through the point @1 and has direction vector @2. The parametric equations of $d$ are",
     r"The parametric equations of the line $d$ through the point @1 with direction vector @2 are",
     r"Write the parametric equations of the line $d$ that passes through @1 and has @2 as a direction vector.",
     r"The line $d$ has direction vector @2 and passes through the point @1. Then $d$ has parametric equations"],
    [r"An arched gate is shaped like a half ellipse with a base width of @1 m and a height of @2 m at the middle.",
     r"An arched gate in the shape of a half ellipse is built with a base @1 m wide; its highest point, at the middle, is @2 m above the ground.",
     r"The entrance of a castle is a half-elliptical arch with a base @1 m wide and @2 m high at the middle."],
    [r"For an ellipse, the length of the major axis is @1 and the length of the minor axis is @2. Find the focal length of the ellipse.",
     r"Given an ellipse with a major axis of length @1 and a minor axis of length @2. What is its focal length?",
     r"Calculate the distance between the two foci of the ellipse with a major axis of length @1 and a minor axis of length @2."],
    [r"For an ellipse, the length of the major axis is @1 and the focal length is @2. Find the length of the minor axis of the ellipse.",
     r"Given an ellipse with a major axis of length @1 and focal length @2. How long is its minor axis?",
     r"Calculate the length of the minor axis of the ellipse, given that the major axis is @1 long and the distance between the two foci is @2."],
    [r"For an ellipse, the length of the minor axis is @1 and the focal length is @2. Find the length of the major axis of the ellipse.",
     r"Given an ellipse with a minor axis of length @1 and focal length @2. How long is its major axis?",
     r"Calculate the length of the major axis of the ellipse, given that the minor axis is @1 long and the distance between the two foci is @2."],
    [r"Write the general equation of the line $d$ passing through the point @1 with normal vector @2.",
     r"The general equation of the line $d$ through @1 with normal vector @2 is",
     r"The line $d$ that passes through the point @1 and has @2 as a normal vector has general equation",
     r"The line $d$ has normal vector @2 and passes through the point @1. Find the general equation of $d$."],
    [r"The receiver is placed at the focus of the parabola. How far is the receiver from the vertex of the dish?",
     r"The receiver must be placed at the focus of the parabola. The distance from the receiver to the vertex of the dish is",
     r"Calculate the distance from the vertex of the dish to the receiver, given that the receiver is at the focus of the parabola."],
    [r"A car driving along the road at a constant speed of @1 km/h is covered for @2 hours",
     r"A vehicle moving along the road at a constant speed of @1 km/h is in the coverage area for @2 hours",
     r"The time for which a car driving along the road at a constant speed of @1 km/h is covered is @2 hours"],
    [r"Write the standard equation of the hyperbola whose transverse axis has length @1 and whose focal length is @2.",
     r"The hyperbola with a transverse axis of length @1 and focal length @2 has standard equation",
     r"A hyperbola has focal length @2 and a transverse axis of length @1. The standard equation of this hyperbola is",
     r"The standard equation of the hyperbola with a transverse axis of length @1 and distance @2 between its foci is"],
    [r"The general equation of the line $d$ passing through the point @1 with direction vector @2 is",
     r"The line $d$ that passes through @1 and has @2 as a direction vector has general equation",
     r"Write the general equation of the line $d$ through the point @1 with direction vector @2.",
     r"The line $d$ has direction vector @2 and passes through the point @1. Then $d$ has general equation"],
    [r"At which y-coordinate does the line passing through the two points @1 and @2 meet the y-axis?",
     r"Find the y-coordinate of the intersection of the y-axis with the line passing through the two points @1 and @2.",
     r"Given two points @1 and @2. What is the y-coordinate of the point where the line $AB$ meets the axis $Oy$?"],
    [r"Write the standard equation of the ellipse @1 with a major axis of length @2 and focal length @3.",
     r"The ellipse @1 has a major axis of length @2 and focal length @3. Write the standard equation of @1.",
     r"Find the standard equation of the ellipse @1, given that its focal length is @3 and its major axis has length @2."],
    [r"a transmitter station at @1 has a coverage radius of @2 km, and there is a straight road @3.",
     r"there is a transmitter station at @1 with a coverage radius of @2 km and a straight road @3.",
     r"the position @1 of a transmitter station with a coverage radius of @2 km is marked, and a straight road @3 is drawn.",
     r"there is a straight road @3 and a transmitter station at @1 with a coverage radius of @2 km.",
     r"a straight road @3 and a transmitter station at @1 are shown; the station has a coverage radius of @2 km.",
     r"the position of a transmitter station is @1 and its coverage radius is @2 km; a straight road nearby is @3.",
     r"a transmitter station at the position @1 has a coverage radius of @2 km, and nearby there is a straight road @3."],
    [r"Given the circle @1 and the point @2 on @3. Write the equation of the tangent line to @3 at $M$.",
     r"The tangent to the circle @1 at the point @2 of $\left(C\right)$ has equation",
     r"The point @2 lies on the circle @1. The line tangent to $\left(C\right)$ at $M$ has equation",
     r"Find the equation of the tangent to the circle @1 at the point @2 on $\left(C\right)$."],
    [r"A circle has center @1 and is tangent to the line @2. Find the radius of the circle.",
     r"The line @2 is a tangent of the circle with center @1. What is the radius of the circle?",
     r"Calculate the radius of the circle with center @1 that is tangent to the line @2.",
     r"What radius must the circle with center @1 have in order to be tangent to the line @2?"],
    [r"A garden is elliptical, with a major axis of length @1 m and a minor axis of length @2 m.",
     r"An elliptical garden is made with a major axis @1 m long and a minor axis @2 m long.",
     r"Mr. Tu's garden has the shape of an ellipse with a major axis of @1 m and a minor axis of @2 m."],
    [r"Find the diameter of the tower at a position @1 m above the narrowest part (in meters).",
     r"At a position @1 m above the narrowest part, how many meters is the diameter of the tower?",
     r"At a height of @1 m measured upward from the narrowest part, how many meters in diameter is the tower?"],
    [r"A cooling tower has a cross-section through its axis that is a hyperbola with equation @1, where",
     r"The cross-section through the axis of the cooling tower of a factory is the hyperbola @1, where",
     r"A cooling tower is designed whose cross-section through the axis is the hyperbola with equation @1, where"],
    [r"The line through the two points @1 and @2 has a general equation of the form @3. Find $b$.",
     r"The line $AB$ with @1 and @2 has an equation of the form @3. What is the coefficient $b$?",
     r"Given @1 and @2. The equation of the line $AB$ is written in the form @3; calculate $b$."],
    [r"A transmitter station at @1 (unit: km) covers a radius of @2 km.",
     r"A transmitter station is placed at @1, and its signal reaches every point no more than @2 km away (unit on each axis: km).",
     r"The transmitter station at @1 has a coverage radius of @2 km (unit on each axis: km)."],
    [r"Given two points @1 and @2. The circle with diameter @3 has an equation of the form @4. Find @5.",
     r"Given that @4 is the equation of the circle with diameter @3, where @1 and @2. Calculate @5.",
     r"The circle that has the segment @3 as a diameter, with @1 and @2, has an equation of the form @4. What is the value of @5?"],
    [r"There are exactly @1 integers @2 for which the line @3 meets @4 at two distinct points",
     r"The line @3 meets @4 at two distinct points for exactly @1 integers @2",
     r"The number of integers @2 for which the line @3 and @4 have two distinct common points is @1"],
    [r"The standard equation of the ellipse with a major axis of length @1 and focal length @2 is",
     r"The standard equation of the ellipse whose major axis is @1 long and whose focal length is @2 is",
     r"An ellipse has focal length @2 and a major axis of length @1. The standard equation of this ellipse is",
     r"Write the standard equation of the ellipse, given that the major axis has length @1 and the distance between the two foci is @2."],
    [r"The line passing through the transmitter station and parallel to the road has equation @1",
     r"The equation of the line through the transmitter station parallel to the road is @1",
     r"The line @1 passes through the transmitter station and is parallel to the road"],
    [r"A Ferris wheel has radius @1 m, and the lowest point of the wheel is @2 m above the ground.",
     r"The Ferris wheel in a park has radius @1 m; the lowest point of the wheel is at a height of @2 m above the ground.",
     r"A Ferris wheel of radius @1 m is installed so that the lowest point of the wheel is @2 m higher than the ground."],
    [r"The standard equation of the hyperbola with a vertex at @1 and a focus at @2 is",
     r"The standard equation of the hyperbola that has @1 as a vertex and @2 as a focus is",
     r"A hyperbola has focus @2 and vertex @1. The standard equation of this hyperbola is",
     r"Write the standard equation of the hyperbola, given that a vertex is @1 and a focus is @2."],
    [r"The standard equation of the ellipse with a vertex at @1 and a focus at @2 is",
     r"The standard equation of the ellipse that has @1 as a vertex and @2 as a focus is",
     r"An ellipse has focus @2 and vertex @1. The standard equation of this ellipse is",
     r"Write the standard equation of the ellipse, given that a vertex is @1 and a focus is @2."],
    [r"For every point @1 on @2, the sum of the distances from @1 to the two foci is @3",
     r"The sum of the distances from any point @1 of @2 to the two foci is @3",
     r"If the point @1 lies on @2, then the sum of the distances from @1 to the two foci of @2 is @3"],
    [r"Count the positive integers @1 for which @2 is the equation of a circle.",
     r"Find the number of positive integers @1 such that the equation @2 represents a circle.",
     r"The equation @2 is the equation of a circle for how many positive integer values of @1?"],
    [r"In the coordinate plane @1, given the circle @2 with center @3 passing through the point @4.",
     r"Given the circle @2 with center @3 through the point @4 in the coordinate plane @1.",
     r"In the coordinate plane @1, the point @4 lies on the circle @2 with center @3."],
    [r"Which of the following equations is the standard equation of the \textbf{hyperbola}?",
     r"Which equation below is the standard equation of the \textbf{hyperbola}?",
     r"Among the following equations, which is the standard equation of the \textbf{hyperbola}?"],
    [r"Which of the following equations is the standard equation of the \textbf{parabola}?",
     r"Which equation below is the standard equation of the \textbf{parabola}?",
     r"Among the following equations, which is the standard equation of the \textbf{parabola}?"],
    [r"In the coordinate plane @1, given the line @2, the line @3, and the point @4.",
     r"Given two lines @2, @3 and the point @4 in the coordinate plane @1.",
     r"In the plane with coordinate system @1, consider two lines @2, @3 and the point @4."],
    [r"Find the shortest distance from the island to the ship's path (unit: km).",
     r"How many kilometers is the smallest distance from the island to the ship's path?",
     r"How many kilometers is the ship's path from the island?"],
    [r"The circle passing through the three points @1, @2, @3 has center @4 and radius @5. Find @6.",
     r"Let @4 be the center and @5 the radius of the circle passing through the three points @1, @2, @3. What is the value of @6?",
     r"The triangle with vertices @1, @2, @3 is inscribed in the circle with center @4 and radius @5. Calculate @6."],
    [r"The circle with center @1 passing through the point @2 has an equation of the form @3. Find @4.",
     r"The circle with center @1 passes through the point @2 and has equation @3. Calculate @4.",
     r"Given two points @1 and @2. The circle with center $I$ and radius $IM$ has an equation of the form @3. What is the value of @4?"],
    [r"Find the measure of the angle between the two lines @1 and @2 (in degrees, write only the number).",
     r"How many degrees is the angle between the two lines @1 and @2?",
     r"The two lines @1 and @2 make an angle of how many degrees?"],
    [r"At which x-coordinate do the two lines @1 and @2 intersect?",
     r"Calculate the x-coordinate of the intersection of the two lines @1 and @2.",
     r"What is the x-coordinate of the intersection of the two lines @1 and @2?"],
    [r"There are exactly @1 positive integers @2 for which @3 is the equation of a circle",
     r"The equation @3 is the equation of a circle for exactly @1 positive integer values of @2",
     r"The number of positive integers @2 for which the equation @3 represents a circle is @1"],
    [r"The parabola with equation @1 has its focus at one of the foci of @2",
     r"The focus of the parabola @1 is also a focus of @2",
     r"The parabola @1 and the curve @2 have a common focus"],
    [r"Write the equation of the circle with center @1 that is tangent to the line @2.",
     r"The circle centered at @1 and tangent to the line @2 has equation",
     r"Find the equation of the circle with center @1 such that the line @2 is one of its tangents.",
     r"The line @2 is tangent to the circle with center @1. The equation of this circle is"],
    [r"Which of the following equations is the standard equation of the \textbf{ellipse}?",
     r"Which equation below is the standard equation of the \textbf{ellipse}?",
     r"Among the following equations, which is the standard equation of the \textbf{ellipse}?"],
    [r"At which y-coordinate do the two lines @1 and @2 intersect?",
     r"Calculate the y-coordinate of the intersection of the two lines @1 and @2.",
     r"What is the y-coordinate of the intersection of the two lines @1 and @2?"],
    [r"Write the general equation of the line passing through the two points @1 and @2.",
     r"The line $AB$ with @1 and @2 has general equation",
     r"In the coordinate plane, given @1 and @2. The general equation of the line $AB$ is",
     r"Find the general equation of the line containing the two points @1 and @2."],
    [r"The circle @1 passes through the two points @2, @3 and its center lies on the line @4.",
     r"Given the circle @1 whose center is on the line @4 and which passes through the two points @2, @3.",
     r"The two points @2, @3 lie on the circle @1 and the center of the circle is on the line @4."],
    [r"Write the equation of the perpendicular bisector of the segment $AB$ with @1 and @2.",
     r"Given two points @1 and @2. The perpendicular bisector of the segment $AB$ has equation",
     r"The set of points equidistant from the two points @1 and @2 is the line with equation",
     r"Find the equation of the perpendicular bisector of the segment joining the two points @1 and @2."],
    [r"The distance between the two parallel lines @1 and @2 is equal to what number?",
     r"Calculate the distance between the two parallel lines @1 and @2.",
     r"How far apart are the two parallel lines @1 and @2?"],
    [r"The boundary of the coverage area is the circle with equation @1. Find @2.",
     r"The boundary circle of the coverage area has an equation of the form @1. What is the coefficient @2?",
     r"Write the equation of the circle that is the boundary of the coverage area in the form @1. Determine @2."],
    [r"The general equation of the line passing through the two points @1 and @2 is",
     r"The line meeting the two coordinate axes at @1 and @2 has general equation",
     r"Given two points @1 and @2 on the two coordinate axes. The general equation of the line $AB$ is",
     r"Find the general equation of the line $AB$ with @1 and @2."],
    [r"Given two points @1 and @2. The circle with diameter @3 has an equation which is",
     r"The circle that has the segment @3 as a diameter, with @1 and @2, has equation",
     r"The equation of the circle with diameter @3, where @1 and @2, is",
     r"Write the equation of the circle with diameter @3, given @1 and @2."],
    [r"Given the hyperbola @1 with foci @2, @3, and let @4 be a point on @5.",
     r"Given a point @4 on the hyperbola @1; the two foci of @5 are @2, @3.",
     r"Let @2, @3 be the two foci of the hyperbola @1 and @4 any point on @5."],
    [r"Find the height of the gate at a point @1 m from the center of the base (unit: m).",
     r"At the point @1 m from the center of the base, how many meters high is the gate?",
     r"At the position @1 m from the middle of the base, how many meters high is the gate?"],
    [r"Which of the following vectors is a direction vector of the line @1: @2?",
     r"The line @1: @2 has which vector below as a direction vector?",
     r"A direction vector of the line @1: @2 is"],
    [r"The diameter of the tower at a position @1 m above the narrowest part is",
     r"At a position @1 m above the narrowest part, the tower has a diameter of",
     r"At a height of @1 m measured upward from the narrowest part, how many meters is the diameter of the tower?"],
    [r"The parametric equations of the line passing through the two points @1 and @2 are",
     r"The line $AB$ with @1 and @2 has parametric equations",
     r"Write the parametric equations of the line $AB$, given @1 and @2.",
     r"Given two points @1 and @2. The line passing through these two points has parametric equations"],
    [r"The equation of the median from vertex @1 has the form @2. Find @3.",
     r"The median through vertex @1 of the triangle has an equation of the form @2. Calculate @3.",
     r"Given that @2 is the equation of the median from @1. What is the value of @3?"],
    [r"Which of the following equations is the standard equation of an ellipse?",
     r"Among the equations below, which is the standard equation of an ellipse?",
     r"Choose the standard equation of an ellipse."],
    [r"The x-axis cuts the circle @1 in a chord of length @2",
     r"The length of the chord that @1 cuts off on the x-axis is @2",
     r"The circle @1 meets the x-axis at two points at a distance of @2 from each other"],
    [r"The circle with center @1 passing through the two foci of @2 has equation @3",
     r"The equation of the circle with center @1 through the two foci of @2 is @3",
     r"The two foci of @2 lie on the circle with center @1 whose equation is @3"],
    [r"The circle $\left(C\right)$ meets the axis $Ox$ at two distinct points",
     r"The axis $Ox$ and the circle $\left(C\right)$ have exactly two common points",
     r"Exactly two points of the circle $\left(C\right)$ lie on the axis $Ox$"],
    [r"Write the equation of the circle with center @1 that is tangent to the road @2.",
     r"Set up the equation of the circle with center @1 having @2 as a tangent.",
     r"Find the equation of the circle with center @1 such that @2 is tangent to it."],
    [r"Write the equation of the line @1 through @2 parallel to @3.",
     r"Set up the equation of the line @1 passing through @2, parallel to @3.",
     r"Find the equation of the line @1, given that @1 is parallel to @3 and passes through @2."],
    [r"The circle with center @1 and radius @2 has an equation of the form @3. Find @4.",
     r"Given that @3 is the equation of the circle with center @1 and radius @2. Calculate @4.",
     r"The equation of the circle with center @1 and radius @2 is written in the form @3. What is the value of @4?"],
    [r"Given the ellipse @1 with foci @2, @3, and let @4 be a point on @5.",
     r"Given a point @4 on the ellipse @1; the two foci of @5 are @2, @3.",
     r"Let @2, @3 be the two foci of the ellipse @1 and @4 any point on @5."],
    [r"Write the equation of the circle @1 with center @2 that is tangent to @3.",
     r"Set up the equation of the circle @1 with center @2 having @3 as a tangent.",
     r"The circle @1 has center @2 and is tangent to @3. Find the equation of @1."],
    [r"Which of the following vectors is a normal vector of the line @1?",
     r"The line @1 has which vector below as a normal vector?",
     r"Given the line @1. Which of the following vectors is a normal vector of this line?",
     r"A normal vector of the line @1 is"],
    [r"The distance from the point @1 to the line @2: @3 is equal to what number?",
     r"Calculate the distance from the point @1 to the line @2: @3.",
     r"How far is the point @1 from the line @2: @3?"],
    [r"Find the distance from the focus to the directrix of the parabola @1.",
     r"How far is the focus of the parabola @1 from its directrix?",
     r"What is the distance between the focus and the directrix of the parabola @1?"],
    [r"The median from @1 of triangle @2 has equation @3",
     r"The equation of the median through vertex @1 of triangle @2 is @3",
     r"In triangle @2, the median starting from @1 lies on the line @3"],
    [r"The circle $\left(C\right)$ has no common point with the axis $Ox$",
     r"The circle $\left(C\right)$ neither meets nor touches the axis $Ox$",
     r"The axis $Ox$ and the circle $\left(C\right)$ have no common point"],
    [r"Which of the following equations is the equation of a circle?",
     r"Among the equations below, which one represents a circle?",
     r"Choose the equation of a circle.",
     r"Which equation below defines a circle in the coordinate plane?"],
    [r"Find the length of the part of the road inside the coverage area (in km).",
     r"How many kilometers long is the covered part of the road?",
     r"How many kilometers of the road are inside the coverage area?"],
    [r"The parabola with standard equation @1 passes through the point @2. Find @3.",
     r"The point @2 lies on the parabola @1. Calculate @3.",
     r"Find @3 such that the parabola @1 passes through the point @2."],
    [r"The line passing through @1 and parallel to @2 has equation @3",
     r"The equation of the line through @1 parallel to @2 is @3",
     r"The line @3 passes through @1 and is parallel to @2"],
    [r"The line passing through @1 and perpendicular to @2 has equation @3",
     r"The equation of the line through @1 perpendicular to @2 is @3",
     r"The line @3 passes through @1 and is perpendicular to @2"],
    [r"The point @1 lies on @2 and its distance from the focus of @3 is @4",
     r"The point @1 is on @2 and the distance from it to the focus of @3 is @4",
     r"The point @1 is a point of @2 at a distance of @4 from the focus of @3"],
    [r"The road meets the boundary of the coverage area at two distinct points",
     r"The road and the boundary of the coverage area have two common points",
     r"The boundary of the coverage area cuts the road at two different points"],
    [r"Write the equation of the line through @1 perpendicular to @2.",
     r"Set up the equation of the line through @1, perpendicular to @2.",
     r"Find the equation of the line that passes through @1 and is perpendicular in direction to @2."],
    [r"The greatest distance from the point @1 to a point of @2 is @3",
     r"The point of @2 farthest from @1 is at a distance of @3 from it",
     r"As a point moves along @2, the distance from @1 to that point is at most @3"],
    [r"The least distance from the point @1 to a point of @2 is @3",
     r"The point of @2 nearest to @1 is at a distance of @3 from it",
     r"As a point moves along @2, the smallest distance from @1 to that point is @3"],
    [r"In the coordinate plane @1, given triangle @2 with @3, @4, @5.",
     r"Given triangle @2 whose vertices are @3, @4, @5 in the plane @1.",
     r"In the plane with coordinate system @1, consider triangle @2 with vertices @3, @4, @5.",
     r"The points @3, @4, @5 are the three vertices of triangle @2 in the coordinate plane @1.",
     r"In the coordinate plane @1, triangle @2 has the three vertices @3, @4, @5.",
     r"In the coordinate plane @1, the three points @3, @4, @5 are taken as the vertices of triangle @2.",
     r"Triangle @2 is drawn in the coordinate plane @1 with the three vertices @3, @4, @5."],
    [r"Find the distance from the receiver to the vertex of the dish (in cm).",
     r"How many centimeters is the receiver from the vertex of the dish?",
     r"How many centimeters from the vertex of the dish must the receiver be placed?"],
    [r"In the coordinate plane @1, given triangle @2 with @3, @4, @5.",
     r"Given triangle @2 whose vertices are @3, @4, @5 in the plane @1.",
     r"In the plane with coordinate system @1, consider triangle @2 with vertices @3, @4, @5.",
     r"The points @3, @4, @5 are the three vertices of triangle @2 in the coordinate plane @1.",
     r"In the coordinate plane @1, triangle @2 has the three vertices @3, @4, @5.",
     r"In the coordinate plane @1, the three points @3, @4, @5 are taken as the vertices of triangle @2.",
     r"Triangle @2 is drawn in the coordinate plane @1 with the three vertices @3, @4, @5."],
    [r"The line @1: @2 has a direction vector @3. Find @4.",
     r"Given that @3 is a direction vector of the line @1: @2. Calculate @4.",
     r"Find @4 such that the vector @3 is a direction vector of the line @1: @2."],
    [r"The circle with center @1 passing through the point @2 has an equation which is",
     r"The equation of the circle with center @1 through the point @2 is",
     r"Given two points @1 and @2. The circle with center $I$ and radius $IM$ has equation",
     r"Write the equation of the circle with center @1, given that the point @2 lies on the circle."],
    [r"The tangent to @1 at @2 has an equation of the form @3. Find @4.",
     r"Given that @3 is the equation of the tangent to @1 at @2. Calculate @4.",
     r"The line @3 is tangent to @1 at @2. What is the value of @4?"],
    [r"In the coordinate plane @1, given the line @2 and the point @3.",
     r"Given the line @2 and the point @3 in the coordinate plane @1.",
     r"In the plane with coordinate system @1, consider the point @3 and the line @2.",
     r"In the coordinate plane @1, given the point @3 and the line @2.",
     r"Consider the coordinate plane @1 with the line @2 and the point @3.",
     r"Given the point @3 together with the line @2 in the coordinate plane @1.",
     r"In the coordinate plane @1, the line @2 is drawn and the point @3 is taken."],
    [r"There are exactly two points on the axis @1 at a distance of @3 from @2",
     r"On the axis @1 there are exactly two points whose distance to @2 is @3",
     r"The number of points on the axis @1 at a distance of @3 from @2 is two"],
    [r"There is exactly one point on the axis @1 at a distance of @3 from @2",
     r"On the axis @1 there is exactly one point whose distance to @2 is @3",
     r"The number of points on the axis @1 at a distance of @3 from @2 is one"],
    [r"The boundary of the coverage area is the circle with equation @1}",
     r"The boundary circle of the coverage area has equation @1}",
     r"The equation of the circle bounding the coverage area is @1}"],
    [r"Find the shortest distance from the rescue station to the road.",
     r"The shortest distance from the rescue station to the road is",
     r"How many kilometers is the rescue station from the road?"],
    [r"In the coordinate plane @1, given the point @2 and the line @3.",
     r"Given the point @2 and the line @3 in the coordinate plane @1.",
     r"In the plane with coordinate system @1, consider the point @2 and the line @3."],
    [r"Does the point @1 lie inside, on, or outside the circle @2?",
     r"Determine the position of the point @1 relative to the circle @2 (inside, on, or outside).",
     r"Is the origin @1 inside, on, or outside the circle @2?"],
    [r"The equation of the altitude from vertex @1 has the form @2. Find @3.",
     r"The altitude through vertex @1 of the triangle has an equation of the form @2. Calculate @3.",
     r"Given that @2 is the equation of the altitude from @1. What is the value of @3?"],
    [r"The distance between the two parallel lines @1 and @2 is equal to",
     r"The two parallel lines @1 and @2 are at a distance from each other equal to",
     r"Calculate the distance between the two parallel lines @1 and @2."],
    [r"The value of @1 for which the three lines pass through a common point is",
     r"These three lines are concurrent when @1 equals",
     r"For which value of @1 are the three given lines concurrent?"],
    [r"Find the length of the altitude from @1 and the area of triangle @2.",
     r"How long is the altitude from @1? Calculate the area of triangle @2.",
     r"Determine the length of the altitude from vertex @1, then deduce the area of triangle @2."],
    [r"In the coordinate plane @1, given the circle @2 and the ellipse @3.",
     r"Given the circle @2 and the ellipse @3 in the coordinate plane @1.",
     r"In the plane with coordinate system @1, consider the circle @2 and the ellipse @3.",
     r"In the coordinate plane @1, given the ellipse @3 and the circle @2.",
     r"Consider the coordinate plane @1 with the circle @2 and the ellipse @3.",
     r"Given the ellipse @3 together with the circle @2 in the coordinate plane @1.",
     r"In the coordinate plane @1, the circle @2 and the ellipse @3 are drawn."],
    [r"Write the standard equation of the parabola with focus @1.",
     r"The parabola with focus @1 has standard equation",
     r"The standard equation of the parabola that has @1 as its focus is",
     r"The point @1 is the focus of the parabola with which of the following standard equations?"],
    [r"The equation of the circle passing through the three points @1, @2, @3 is",
     r"The equation of the circle containing all three points @1, @2, @3 is",
     r"Write the equation of the circle passing through the origin @1 and the two points @2, @3."],
    [r"Find the radius of the circle passing through the three points @1, @2, @3.",
     r"What is the radius of the circle containing all three points @1, @2, @3?",
     r"Determine the radius of the circle passing through the origin @1 and the two points @2, @3."],
    [r"The distance from the focus to the directrix of @1 is @2",
     r"The focus of @1 is at a distance of @2 from its directrix",
     r"The focal parameter of @1 is @2"],
    [r"Find @1 such that the line @2 is parallel to the line @3.",
     r"The line @2 is parallel to the line @3 when",
     r"For which value of @1 are the two lines @2 and @3 parallel?",
     r"The value of @1 for which the line @2 is parallel to the line @3 is"],
    [r"Find @1 such that the line @2 is perpendicular to the line @3.",
     r"For what value of @1 is the line @2 perpendicular to the line @3?",
     r"For which value of @1 are the two lines @2 and @3 perpendicular?",
     r"Calculate the value of @1 for which the line @2 is perpendicular to the line @3."],
    [r"Write the equation of the circle passing through the three points @1, @2, @3.",
     r"The equation of the circle passing through the three points @1, @2, @3 is",
     r"The circumscribed circle of the triangle with vertices @1, @2, @3 has equation",
     r"Find the equation of the circle containing all three points @1, @2, @3."],
    [r"The standard equation of the parabola with directrix @1 is",
     r"The standard equation of the parabola that has the line @1 as its directrix is",
     r"The line @1 is the directrix of the parabola with which of the following standard equations?",
     r"Write the standard equation of the parabola, given that its directrix is @1."],
    [r"The distance from the transmitter station to the road is @1 km",
     r"The transmitter station is @1 km from the road",
     r"The road is at a distance of @1 km from the transmitter station"],
    [r"Write the equation of the circle with center @1 and radius @2.",
     r"The circle with center @1 and radius @2 has equation",
     r"The equation of the circle centered at @1 with radius @2 is",
     r"Find the equation of the circle that has @1 as its center and radius @2."],
    [r"Write the equation of the circle that forms the boundary of the coverage area.",
     r"Set up the equation of the circle that is the boundary of the coverage area.",
     r"The boundary of the coverage area is a circle. Find the equation of this circle."],
    [r"Does the point @1 lie within the coverage area? Explain.",
     r"Can a person standing at @1 receive the signal of the station? Why?",
     r"Does the position @1 belong to the coverage area? Explain."],
    [r"The line @1 has a normal vector @2. Find @3.",
     r"Given that @2 is a normal vector of the line @1. Calculate @3.",
     r"Find @3 such that the vector @2 is a normal vector of the line @1.",
     r"The vector @2 is a normal vector of the line @1. What is the value of @3?"],
    [r"Which of the following lines is parallel to the line @1?",
     r"Among the lines below, which one is parallel to @1?",
     r"The line @1 is parallel to which of the following lines?",
     r"Choose the line that is parallel to the line @1."],
    [r"Which of the following lines is perpendicular to the line @1?",
     r"Among the lines below, which one is perpendicular to @1?",
     r"The line @1 is perpendicular to which of the following lines?",
     r"Choose the line that is perpendicular to the line @1."],
    [r"After how many hours is the ship nearest to the island?",
     r"After how many hours is the distance from the ship to the island smallest?",
     r"Find the time (in hours) from the start of tracking until the ship is nearest to the island."],
    [r"In the coordinate plane @1, do the following tasks.",
     r"Solve the following problems in the coordinate plane @1.",
     r"Consider the coordinate plane @1. Work through the following parts."],
    [r"The circle with center @1 tangent to @2 has radius @3",
     r"The radius of the circle with center @1 tangent to @2 is @3",
     r"If a circle with center @1 is tangent to @2, then its radius is @3"],
    [r"The altitude from @1 of triangle @2 has equation @3",
     r"The equation of the altitude through vertex @1 of triangle @2 is @3",
     r"In triangle @2, the altitude starting from @1 lies on the line @3"],
    [r"The perpendicular bisector of the segment @1 has equation @2",
     r"The equation of the perpendicular bisector of @1 is @2",
     r"The set of points equidistant from the endpoints of the segment @1 is the line @2"],
    [r"Write the equation of the perpendicular bisector of the segment @1.",
     r"Set up the equation of the perpendicular bisector of the segment @1.",
     r"Find the equation of the line perpendicular to @1 at the midpoint of @1."],
    [r"Find the radius @1 of the circumscribed circle of the triangle.",
     r"What is the radius @1 of the circumscribed circle of the triangle?",
     r"Determine the radius @1 of the circle passing through the three vertices of the triangle."],
    [r"Write the equation of the circumscribed circle of triangle @1.",
     r"Set up the equation of the circle passing through the three vertices of triangle @1.",
     r"Find the equation of the circumscribed circle of triangle @1."],
    [r"The angle between the two lines @1 and @2 is equal to how many degrees?",
     r"Calculate the measure (in degrees) of the angle between the two lines @1 and @2.",
     r"The two lines @1 and @2 make an angle of how many degrees?"],
    [r"The receiver is placed at the focus of the parabola.",
     r"People put the receiver at the focus of the parabola.",
     r"The position of the receiver is the focus of the parabola."],
    [r"The circle @1 meets the x-axis at two distinct points",
     r"The x-axis and the circle @1 have two distinct common points",
     r"Two distinct points lie both on @1 and on the x-axis"],
    [r"Determine the relative position of the two lines @1 and @2.",
     r"Which of the following is the relative position of the two lines @1 and @2?",
     r"Given two lines @1 and @2. Identify their relative position.",
     r"The relative position of the two lines @1 and @2 is"],
    [r"The distance from the point @1 to the line @2: @3 is equal to",
     r"The point @1 is at a distance from the line @2: @3 equal to",
     r"Calculate the distance from the point @1 to the line @2: @3."],
    [r"Write the equation of the median from vertex @1.",
     r"Set up the equation of the median through vertex @1 of the triangle.",
     r"Find the equation of the median of the triangle starting from @1."],
    [r"Write the equation of the ellipse containing the cross-section of the tunnel.",
     r"Set up the equation of the ellipse that contains the cross-section of the tunnel.",
     r"The cross-section of the tunnel is half of which ellipse? Write the equation of that ellipse."],
    [r"In the coordinate plane @1, given the two curves @2 and @3.",
     r"Given the two curves @2 and @3 in the coordinate plane @1.",
     r"In the plane with coordinate system @1, consider the two curves @2 and @3.",
     r"Consider the two curves @2 and @3 in the coordinate plane @1.",
     r"In the coordinate plane @1, the two curves @2 and @3 are drawn.",
     r"In the coordinate plane @1 there are two curves @2 and @3.",
     r"Consider the coordinate plane @1 together with the two curves @2 and @3."],
    [r"In the coordinate plane @1, given two points @2 and @3.",
     r"Given two points @2 and @3 in the coordinate plane @1.",
     r"In the plane with coordinate system @1, consider two points @2 and @3."],
    [r"Write the general equation of the line $BC$.",
     r"Set up the general equation of the side $BC$.",
     r"Find the general equation of the line containing the side $BC$."],
    [r"Find the center @1 and the radius @2 of the circle @3.",
     r"The circle @3 has center @1 and radius @2 given by",
     r"Determine the coordinates of the center @1 and the radius @2 of the circle @3.",
     r"Given the circle @3. The center @1 and the radius @2 of this circle are"],
    [r"The equation of the circle representing the Ferris wheel is",
     r"The circle representing the Ferris wheel has equation",
     r"Write the equation of the circle describing the Ferris wheel."],
    [r"The line @1 is the graph of which of the following functions?",
     r"Which function below has the line @1 as its graph?",
     r"Rewriting the equation of the line @1 in the form $y = kx + m$ gives",
     r"The line @1 coincides with the graph of which of the following functions?"],
    [r"The line @1 meets the two coordinate axes at @2 and @3.",
     r"Let @2 and @3 be the intersections of the line @1 with the two coordinate axes.",
     r"Given the line @1. This line meets the two coordinate axes at two points @2, @3."],
    [r"The coordinates of the intersection of the two lines @1 and @2 are",
     r"The two lines @1 and @2 intersect at the point with coordinates",
     r"Find the coordinates of the intersection of the two lines @1 and @2.",
     r"Given two lines @1 and @2. Their intersection has coordinates"],
    [r"The circle @1 has center @2 and radius @3. Find @4.",
     r"Let @2 be the center and @3 the radius of the circle @1. What is the value of @4?",
     r"Given the circle @1. Its center is @2 and its radius is @3; calculate @4."],
    [r"Let @1 be the center and @2 the radius of @3. Find @4.",
     r"The circle @3 has center @1 and radius @2. What is the value of @4?",
     r"Given that @3 has center @1 and radius @2. Calculate the value of @4."],
    [r"The tangent to @1 at the point @2 has equation @3",
     r"The equation of the tangent to @1 at @2 is @3",
     r"The line @3 is the tangent to @1 at the point @2"],
    [r"The circle @1 has no common point with the x-axis",
     r"The x-axis does not meet the circle @1",
     r"No point of @1 lies on the x-axis"],
    [r"Find the distance from the point @1 to the line @2.",
     r"What is the distance from the point @1 to the line @2?",
     r"Given the point @1 and the line @2. Calculate the distance from this point to the given line.",
     r"How far is the line @2 from the point @1?"],
    [r"The equation of the median from vertex @1 is",
     r"The median through vertex @1 of the triangle has equation",
     r"The line through @1 and the midpoint of the opposite side has equation"],
    [r"Write the general equation of the line @1.",
     r"Set up the general equation of the line @1.",
     r"Find the general equation of the line @1."],
    [r"Find @1 such that the three lines pass through a common point.",
     r"For what value of @1 are these three lines concurrent?",
     r"Calculate the value of @1 for which the three given lines are concurrent."],
    [r"The road is tangent to the boundary of the coverage area",
     r"The road and the boundary of the coverage area have exactly one common point",
     r"The road is a tangent of the boundary circle of the coverage area"],
    [r"Find the distance from the station @1 to the road @2.",
     r"How many kilometers is the station @1 from the road @2?",
     r"Determine the distance from @1 to @2."],
    [r"In the coordinate plane @1, given the circle @2.",
     r"Given the circle @2 in the coordinate plane @1.",
     r"In the plane with coordinate system @1, consider the circle @2.",
     r"Consider the circle @2 in the coordinate plane @1.",
     r"In the coordinate plane @1, the circle @2 is drawn.",
     r"Consider the coordinate plane @1 and the circle @2.",
     r"In the coordinate plane @1 there is the circle @2."],
    [r"The distance between @1 and the line @2 is @3",
     r"The two parallel lines @1 and @2 are at a distance of @3 from each other",
     r"The line @2 is at a distance of @3 from @1"],
    [r"The distance from the center of @1 to the axis @2 is @3",
     r"The center of @1 is at a distance of @3 from the axis @2",
     r"The axis @2 is at a distance of @3 from the center of the circle @1"],
    [r"Part of the road lies inside the coverage area",
     r"A portion of the road is covered",
     r"A portion of the road belongs to the coverage area of the station"],
    [r"Let @1 be the angle between the two lines @2 and @3.",
     r"The two lines @2 and @3 make an angle @1.",
     r"Denote by @1 the angle formed by the two lines @2 and @3."],
    [r"The length of the part of the road inside the coverage area is",
     r"The covered part of the road has length",
     r"How many kilometers long is the covered part of the road?"],
    [r"The line @1 has a normal vector @2",
     r"The vector @2 is a normal vector of the line @1",
     r"The line @1 has @2 as one of its normal vectors"],
    [r"The line @1 has a direction vector @2",
     r"The vector @2 is a direction vector of the line @1",
     r"The line @1 has @2 as one of its direction vectors"],
    [r"The part of the road inside the coverage area is @1 km long",
     r"The length of the covered part of the road is @1 km",
     r"The portion of the road inside the coverage area has a length of @1 km"],
    [r"Find the coordinates of the midpoint @1 of the segment @2.",
     r"Let @1 be the midpoint of the segment @2. Calculate the coordinates of @1.",
     r"Determine the coordinates of the point @1, the midpoint of @2."],
    [r"What is the slope of the line @1?",
     r"Calculate the slope of the line @1.",
     r"Write the equation of the line @1 in the form $y = kx + m$. What is the coefficient $k$?"],
    [r"The equation of the tangent to @1 at @2 is",
     r"The tangent to @1 at the point @2 has equation",
     r"The line tangent to @1 at @2 has equation"],
    [r"Write the equation of the tangent to @1 at @2.",
     r"Set up the equation of the tangent to @1 at the point @2.",
     r"Find the equation of the line tangent to @1 at @2."],
    [r"Which of the following points lies on the line @1: @2?",
     r"The line @1: @2 passes through which point below?",
     r"Among the following points, which one is on the line @1: @2?"],
    [r"The distance from the receiver to the vertex of the dish is",
     r"The receiver is at a distance from the vertex of the dish equal to",
     r"How many centimeters is the receiver from the vertex of the dish?"],
    [r"Write the equation of the altitude from vertex @1.",
     r"Set up the equation of the altitude through vertex @1 of the triangle.",
     r"Find the equation of the altitude of the triangle starting from @1."],
    [r"The equation of @1 can be written in the form @2",
     r"The circle @1 has equation @2",
     r"Rewriting the equation of @1 as a sum of two squares gives @2"],
    [r"The curve @1 meets the axis @2 at the two points @3 and @4",
     r"The two intersections of @1 with the axis @2 are @3 and @4",
     r"The axis @2 meets the curve @1 at @3 and @4"],
    [r"The position @1 lies on the boundary of the coverage area",
     r"The point @1 is on the boundary circle of the coverage area",
     r"The boundary of the coverage area passes through the position @1"],
    [r"The point @1 lies on the line @2: @3. Find @4.",
     r"Given that the line @2: @3 passes through the point @1. Calculate @4.",
     r"Find @4 such that the point @1 is on the line @2: @3."],
    [r"The circle @1 has center @2 and radius @3 given by",
     r"The center @2 and the radius @3 of the circle @1 are",
     r"Determine the center @2 and the radius @3 of the circle @1.",
     r"Given the circle @1. The coordinates of its center @2 and its radius @3 are"],
    [r"The orthogonal projection of @1 onto @2 is @3",
     r"The point @3 is the orthogonal projection of @1 onto @2",
     r"The line through @1 perpendicular to @2 meets @2 at @3"],
    [r"The line @1 is tangent to the circle @2",
     r"The line @1 is a tangent of the circle @2",
     r"The line @1 and the circle @2 have exactly one common point"],
    [r"The origin @1 lies inside the circle @2",
     r"The point @1 is in the interior of the circle @2",
     r"The distance from the origin @1 to the center of @2 is less than the radius"],
    [r"The origin @1 lies outside the circle @2",
     r"The point @1 is in the exterior of the circle @2",
     r"The distance from the origin @1 to the center of @2 is greater than the radius"],
    [r"The whole road lies outside the coverage area",
     r"No part of the road is covered",
     r"The road does not pass through the coverage area"],
    [r"The equation of the flight path of the plane is",
     r"The equation of this circle is",
     r"The circle representing the flight path has equation"],
    [r"Find the angle between the two lines @1 and @2.",
     r"What is the angle between the two lines @1 and @2?",
     r"Given two lines @1 and @2. The measure of the angle between them is",
     r"The two lines @1 and @2 make an angle equal to"],
    [r"At a certain moment, the plane is at the point @1.",
     r"At one time the plane is exactly at the position @1.",
     r"The plane passes through the position @1."],
    [r"The equation of the altitude from vertex @1 is",
     r"The altitude through vertex @1 of the triangle has equation",
     r"The line through @1 perpendicular to the opposite side has equation"],
    [r"The circle @1 has center @2 and radius @3}",
     r"The center and the radius of the circle @1 are @2 and @3, respectively}",
     r"The circle @1 has radius @3 and its center is the point @2}"],
    [r"The angle $A$ of triangle $ABC$ is right",
     r"Triangle $ABC$ is right-angled at $A$",
     r"Angle $\widehat{BAC}$ is a right angle"],
    [r"The angle between the two lines @1 and @2 is equal to",
     r"The two lines @1 and @2 make an angle equal to",
     r"Find the angle between the two lines @1 and @2."],
    [r"Given the circle @1 and the point @2 on @3.",
     r"Consider the circle @1 and a point @2 lying on @3.",
     r"The point @2 is a point of the circle @1."],
    [r"The angle $A$ of triangle $ABC$ is acute",
     r"Angle $\widehat{BAC}$ is an acute angle",
     r"In triangle $ABC$, the angle at vertex $A$ is acute"],
    [r"Write the standard equation of the ellipse.",
     r"Set up the standard equation of that ellipse.",
     r"Find the standard equation of this ellipse."],
    [r"The ellipse @1 has the same two foci as @2",
     r"The two foci of the ellipse @1 coincide with the two foci of @2",
     r"The ellipse @1 and the curve @2 share both foci"],
    [r"The angle $A$ of triangle $ABC$ is obtuse",
     r"Angle $\widehat{BAC}$ is an obtuse angle",
     r"In triangle $ABC$, the angle at vertex $A$ is obtuse"],
    [r"The circle @1 has diameter @2",
     r"The diameter of the circle @1 is @2",
     r"The length of a diameter of @1 is @2"],
    [r"The quadrilateral @1 is a parallelogram when @2",
     r"For the quadrilateral @1 to be a parallelogram, we need @2",
     r"With @2, the quadrilateral @1 is a parallelogram"],
    [r"Determine the relative position of @1 and @2.",
     r"What is the relative position of the two lines @1 and @2?",
     r"Identify the relative position of the two lines @1 and @2."],
    [r"The point @1 does not lie on the line @2",
     r"The line @2 does not pass through the point @1",
     r"The point @1 is off the line @2"],
    [r"The ellipse @1 has a major axis of length @2",
     r"The major axis of the ellipse @1 is @2 long",
     r"The length of the major axis of the ellipse @1 is @2"],
    [r"The midpoint of the segment @1 is @2",
     r"The segment @1 has midpoint @2",
     r"The point @2 is the midpoint of @1"],
    [r"The reflection of @1 across @2 is @3",
     r"The point @3 is symmetric to @1 about the line @2",
     r"The two points @1 and @3 are symmetric about @2"],
    [r"The circle @1 has radius @2",
     r"The radius of the circle @1 is @2",
     r"Every point of @1 is at a distance of @2 from the center"],
    [r"The line @1 has equation @2",
     r"The equation of the line @1 is @2",
     r"An equation of the line containing the segment @1 is @2"],
    [r"The position @1 lies inside the coverage area",
     r"The point @1 is inside the coverage area",
     r"The point @1 belongs to the coverage area"],
    [r"The position @1 lies outside the coverage area",
     r"The point @1 is outside the coverage area",
     r"The point @1 does not belong to the coverage area"],
    [r"Given the three lines @1, @2 and @3.",
     r"In the coordinate plane, given the three lines @1, @2 and @3.",
     r"Consider the three lines @1, @2 and @3."],
    [r"Write the equation of the circle @1.",
     r"Set up the equation of @1.",
     r"Find the equation of the circle @1."],
    [r"The line @1 is parallel to @2}",
     r"The two lines @1 and @2 are parallel}",
     r"The line @2 and the line @1 are two parallel lines}"],
    [r"The line @1 is perpendicular to @2}",
     r"The two lines @1 and @2 are perpendicular}",
     r"The line @2 and the line @1 are two perpendicular lines}"],
    [r"The distance from @1 to @2 is @3",
     r"The point @1 is at a distance of @3 from the line @2",
     r"The distance from the point @1 to the line @2 equals @3"],
    [r"Find the radius of the circle @1.",
     r"What is the radius of the circle @1?",
     r"Calculate the radius of the circle with equation @1.",
     r"Given the circle @1. What is the radius of this circle?"],
    [r"Find the distance from @1 to @2.",
     r"What is the distance from @1 to @2?",
     r"Determine the distance from the point @1 to the line @2."],
    [r"Given triangle @1 with @2, @3, @4.",
     r"In the coordinate plane, given triangle @1 with vertices @2, @3, @4.",
     r"Consider triangle @1 with the three vertices @2, @3, @4."],
    [r"The two foci of the hyperbola @1 are",
     r"The hyperbola @1 has as its two foci",
     r"Find the coordinates of the two foci of the hyperbola @1."],
    [r"The ship is nearest to the island after",
     r"The distance from the ship to the island is smallest after",
     r"How long does it take until the ship is nearest to the island?"],
    [r"The ellipse @1 has a focus at @2",
     r"The point @2 is a focus of the ellipse @1",
     r"One of the two foci of the ellipse @1 is @2"],
    [r"The area of triangle @1 is @2",
     r"Triangle @1 has area @2",
     r"The area of triangle @1 equals @2"],
    [r"The curve @1 passes through the origin @2",
     r"The origin @2 lies on @1",
     r"The point @2 is on the curve @1"],
    [r"The curve @1 has directrix @2",
     r"The directrix of @1 has equation @2",
     r"The line @2 is the directrix of @1"],
    [r"Find the length of the loop of string.",
     r"How many meters long must the loop of string be?",
     r"How many meters of string are needed for the loop?"],
    [r"The parabola @1 has directrix",
     r"The directrix of the parabola @1 is",
     r"Find the equation of the directrix of the parabola @1."],
    [r"Find the focal length of the hyperbola @1.",
     r"What is the focal length of the hyperbola @1?",
     r"Calculate the distance between the two foci of the hyperbola @1."],
    [r"The point @1 lies on the line @2",
     r"The line @2 passes through the point @1",
     r"The point @1 is on the line @2"],
    [r"The length of the segment @1 is @2",
     r"The segment @1 is @2 long",
     r"The distance between the endpoints of the segment @1 is @2"],
    [r"is which of the following conic sections?",
     r"is which of the curves below?",
     r"has which of the following names?"],
    [r"Find the area of triangle @1.",
     r"What is the area of triangle @1?",
     r"Determine the area of triangle @1."],
    [r"The two foci of the ellipse @1 are",
     r"The ellipse @1 has as its two foci",
     r"Find the coordinates of the two foci of the ellipse @1."],
    [r"The point @1 lies on the circle @2",
     r"The circle @2 passes through the point @1",
     r"The point @1 is on the circle @2"],
    [r"The curve @1 has focal length @2",
     r"The distance between the two foci of @1 is @2",
     r"The focal length of @1 is @2"],
    [r"The curve @1 has focus @2",
     r"The focus of @1 is @2",
     r"The point @2 is the focus of the curve @1"],
    [r"Find the coverage radius @1.",
     r"What is the coverage radius @1 of the station?",
     r"Determine the radius @1 of the coverage area."],
    [r"The area of triangle @1 is",
     r"Triangle @1 has area",
     r"Then the area of triangle @1 equals"],
    [r"The parabola @1 has focus",
     r"The focus of the parabola @1 is",
     r"Find the coordinates of the focus of the parabola @1."],
    [r"The ellipse @1 has focal length @2",
     r"The focal length of the ellipse @1 is @2",
     r"The distance between the two foci of the ellipse @1 is @2"],
    [r"Find the focal length of the ellipse @1.",
     r"What is the focal length of the ellipse @1?",
     r"Calculate the distance between the two foci of the ellipse @1."],
    [r"The circle @1 has center @2}",
     r"The center of the circle @1 is @2}",
     r"The point @2 is the center of the circle @1}"],
    [r"The curve @1 is a hyperbola",
     r"Among the three types of conic, @1 is a hyperbola",
     r"The curve @1 is of the hyperbola type"],
    [r"The curve @1 is a parabola",
     r"Among the three types of conic, @1 is a parabola",
     r"The curve @1 is of the parabola type"],
    [r"Find the focal length of the ellipse.",
     r"What is the focal length of the ellipse?",
     r"Calculate the distance between the two foci of the ellipse."],
    [r"The equation of @1 is",
     r"The circle @1 has equation",
     r"Write the equation of the circle @1."],
    [r"Find the length of the major axis.",
     r"What is the length of the major axis of the ellipse?",
     r"How long is the major axis of the ellipse?"],
    [r"Find the length of the minor axis.",
     r"What is the length of the minor axis of the ellipse?",
     r"How long is the minor axis of the ellipse?"],
    [r"The curve @1 is an ellipse",
     r"Among the three types of conic, @1 is an ellipse",
     r"The curve @1 is of the ellipse type"],
    [r"The value of @1 is",
     r"Then @1 equals",
     r"Find @1."],
    [r"Find the focal length @1.",
     r"What is the focal length @1 of the ellipse?",
     r"Calculate the distance @1 between the two foci of the ellipse."],
    [r"Given the ellipse @1.",
     r"In the coordinate plane, given the ellipse @1.",
     r"Consider the ellipse @1."],
    [r"Find @1.",
     r"What is the value of @1?",
     r"Calculate the value of @1."],
]

BOI_CANH = [
    (r"_VD123_TL_A_", [[("garden", "garden")], [("garden", "flower bed")], [("garden", "playground")]]),
    (r"_TF_F_", [[("transmitter station", "transmitter station")],
                 [("transmitter station", "radar station"), ("covered", "observed"), ("coverage", "observation")],
                 [("transmitter station", "radio station")]]),
]

# ----- MÃ LỖI (cô Lan 29/12/2026): xem gan_ma.py, bảng data/ma_loi/L10_C7.json -----
gan_ma.ap_dung(globals(), r"^L10_C7_.*_\d\d$")


ap_dung(globals(), r"^L10_C7_.*_\d\d$", CACH_HOI, BOI_CANH)
