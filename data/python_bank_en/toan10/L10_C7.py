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
import math
import random
from fractions import Fraction

from math_type import *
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
        nhieu = [r"$x^2 %s %dy %s %d = 0$"
                 % ("+" if b >= 0 else "-", abs(b),
                    "+" if c >= 0 else "-", abs(c)),
                 r"$\dfrac{%d}{x} %s %dy %s %d = 0$"
                 % (a if a else 1, "+" if b >= 0 else "-", abs(b),
                    "+" if c >= 0 else "-", abs(c)),
                 r"$%dxy %s %d = 0$" % (a if a else 1,
                                        "+" if c >= 0 else "-", abs(c)),
                 r"$%dx^2 %s %dy^2 = %d$" % (a if a else 1,
                                             "+" if b >= 0 else "-", abs(b),
                                             abs(c) + 1)]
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
        if u1 == u2 or (x0, y0) == (0, 0) or (x0, y0) == (u1, u2):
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
            [_pt_tham_so(u1, u2, x0, y0), _pt_tham_so(x0, y0, u2, u1),
             _pt_tham_so(-x0, -y0, u1, u2), _pt_tham_so(x0, y0, -u1, -u2)],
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
        nhieu = _ba_nhieu7(
            dung,
            [r"$%s$" % _pt_duong_thang(a, b, -c),
             r"$%s$" % _pt_duong_thang(b, a, c),
             r"$%s$" % _pt_duong_thang(-b, a, c),
             r"$%s$" % _pt_duong_thang(a, b, c + 1)],
            buoc=lambda t: r"$%s$" % _pt_duong_thang(a, b, c + 1 + t))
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
        if (xa, ya) == (xb, yb):
            continue
        if (xa, ya, xb, yb) not in gt:
            gt.append((xa, ya, xb, yb))

    cauTN = ""
    for xa, ya, xb, yb in gt:
        u1, u2 = xb - xa, yb - ya      # vectơ chỉ phương
        a, b = u2, -u1                  # vectơ pháp tuyến
        g = math.gcd(math.gcd(abs(a), abs(b)),
                     abs(a * xa + b * ya)) or 1
        c = -(a * xa + b * ya)
        dung = r"$%s$" % _pt_duong_thang(a, b, c)
        nhieu = _ba_nhieu7(
            dung,
            [r"$%s$" % _pt_duong_thang(u1, u2, -(u1 * xa + u2 * ya)),
             r"$%s$" % _pt_duong_thang(a, b, -c),
             r"$%s$" % _pt_duong_thang(-a, b, c),
             r"$%s$" % _pt_duong_thang(a, b, c + 2)],
            buoc=lambda t: r"$%s$" % _pt_duong_thang(a, b, c + 2 + t))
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
                   _pt_duong_thang(a, b, c)) +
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
        nhieu = _ba_nhieu7(b, [a, -b, c, u2], buoc=lambda t: b + 2 * t)
        cau += MC_SA_answer_const(debai, b, nhieu, giai, 0, 0, 2)
    return cau


def L10_C7_B19_TH108_MC_A_01(socau, dang=1):
    r"""Liên hệ giữa đồ thị hàm số bậc nhất và đường thẳng.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        k = random.choice([-3, -2, -1, 1, 2, 3])
        m = random.randint(-6, 6)
        if (k, m) not in gt:
            gt.append((k, m))

    cauTN = ""
    for k, m in gt:
        # y = kx + m  <=>  kx - y + m = 0
        dung = r"$%s$" % _pt_duong_thang(k, -1, m)
        nhieu = _ba_nhieu7(
            dung,
            [r"$%s$" % _pt_duong_thang(k, 1, m),
             r"$%s$" % _pt_duong_thang(k, -1, -m),
             r"$%s$" % _pt_duong_thang(1, -k, m),
             r"$%s$" % _pt_duong_thang(-k, -1, m)],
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
            [r"$%s$" % _pt_duong_thang(a, b, -(a * xa + b * ya)),
             r"$%s$" % _pt_duong_thang(-b, a, -(-b * xm + a * ym)),
             r"$%s$" % _pt_duong_thang(a, b, -c),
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
        nhieu = [t for t in ("Intersecting", "Parallel", "Coincident",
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
        if tu == 0:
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
            _xx7(d), [_xx7(tu), _xx7(tu / (n * n)), _xx7(d * n),
                      _xx7(a * x0 + b * y0 + c)],
            buoc=lambda t: _xx7(d + t / 2.0))]
        debai = (r"Find the distance from the point $M%s$ to the line $\Delta: %s$." % (_toado7(x0, y0),
                                     _pt_duong_thang(a, b, c)))
        giai = ("The distance formula from $M\\left(x_0;\\ y_0\\right)$ to $\\Delta: ax + by + c = 0$:\\\\\n$d\\left(M;\\ \\Delta\\right) = \\dfrac{\\left|ax_0 + by_0 + c\\right|}{\\sqrt{a^2 + b^2}}$.\\\\\nNumerator: $\\left|%s + %s %s %d\\right| = \\left|%d\\right| = %d$."
                % (_tich7(a, x0), _tich7(b, y0),
                   "+" if c >= 0 else "-", abs(c),
                   a * x0 + b * y0 + c, tu) +
                "\\\\\nDenominator: $\\sqrt{%d^2 + %d^2} = \\sqrt{%d} = %d$."
                % (a, b, a * a + b * b, n) +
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
        nhieu = _ba_nhieu7(_xx7(d), [_xx7(tu), _xx7(tu / (n * n)),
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
        nhieu = [r"$%d^{\circ}$" % g for g in (0, 30, 45, 60, 90)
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
        nhieu = _ba_nhieu7(goc, [g for g in (0, 30, 45, 60, 90) if g != goc],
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
            m, [-m, m + 1, m - 1, a1], buoc=lambda t: m + 2 * t)]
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
        nhieu = _ba_nhieu7(m, [-m, a1, b1], buoc=lambda t: m + 2 * t)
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
            [r"$%s$" % _pt_duong_tron(-a, -b, R),
             r"$%s$" % _pt_duong_tron(a, b, R + 1),
             r"$%s$" % _pt_duong_tron(b, a, R),
             r"$\left(x %s %d\right)^2 + \left(y %s %d\right)^2 = %d$"
             % ("-" if a > 0 else "+", abs(a),
                "-" if b > 0 else "+", abs(b), R)],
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
            [r"$I%s$, $R = %d$" % (_toado7(-a, -b), R),
             r"$I%s$, $R = %d$" % (_toado7(a, b), R * R),
             r"$I%s$, $R = %d$" % (_toado7(2 * a, 2 * b), R),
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
        nhieu = _ba_nhieu7(R, [R * R, abs(a), abs(b), R + 1],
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
            [r"$%s$" % _pt_duong_thang(pn, qn, -cn),
             r"$%s$" % _pt_duong_thang(-qn, pn, -(-qn * xm + pn * ym)),
             r"$%s$" % _pt_duong_thang(pn, qn, -(pn * a + qn * b)),
             r"$%s$" % _pt_duong_thang(qn, pn, cn)],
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
            [r"$%s$" % _pt_duong_tron(-a, -b, R),
             r"$%s$" % _pt_duong_tron(a, b, R + 1),
             r"$%s$" % _pt_duong_tron(b, a, R),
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
        nhieu = [r"$%s$" % _pt_duong_tron(a, b, R + 1),
                 r"$%s$" % _pt_duong_tron(a, b, R * R),
                 r"$%s$" % _pt_duong_tron(-a, -b, R),
                 r"$%s$" % _pt_duong_tron(a, b, max(R - 1, 1))]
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
        nhieu = _ba_nhieu7(R, [R * R, n, abs(u * a + v * b + c)],
                           buoc=lambda t: R + 2 * t)
        cau += MC_SA_answer_const(debai, R, nhieu, giai, 0, 0, 2)
    return cau


def L10_C7_B21_VD117_MC_A_01(socau, dang=1):
    r"""Bài toán chuyển động tròn trong Vật lí.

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
            [r"$%s$" % _pt_duong_tron(xm, ym, R),
             r"$%s$" % _pt_duong_tron(a, b, R + 1),
             r"$%s$" % _pt_duong_tron(-a, -b, R),
             r"$%s$" % _pt_duong_tron(a, b, R * 2)],
            buoc=lambda t: r"$%s$" % _pt_duong_tron(a, b, R + 1 + t))
        debai = ("A satellite moves in uniform circular motion about the center $I%s$ in the coordinate plane $Oxy$ (the unit on each axis is one thousand kilometers). At one moment the satellite is at $M%s$. Write the equation of the satellite's orbit."
                 % (_toado7(a, b), _toado7(xm, ym)))
        giai = ("The motion is uniform circular motion about the center $I$, so the orbit is the circle with center $I$ and radius $R = IM$.\\\\\n$\\overrightarrow{IM} = %s$, so $R = \\sqrt{%d^2 + %d^2} = \\sqrt{%d} = %d$."
                % (_toado7(u, v), u, v, u * u + v * v, R) +
                "\\\\\nHence the orbit is $%s$." % _pt_duong_tron(a, b, R) +
                "\\\\\nNote that the center of the orbit is $I$, not the satellite's position $M$.")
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

        hoi_b = "Write the equation of the circle that forms the boundary of the coverage area."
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
        nhieu = [t.capitalize() for t, _m, _l in MO_TA if t != ten]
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
        nhieu = [r"$%s$" % v for k, v in bang.items() if k != loai]
        nhieu.append(r"$%s$" % pt_tron)
        debai = (r"Which of the following equations is the standard equation of the \textbf{%s}?" % loai)
        giai = ("The standard equations of the three conic sections:\\\\\n$\\bullet$ Ellipse: $\\dfrac{x^2}{a^2} + \\dfrac{y^2}{b^2} = 1$ - the two terms are \\textbf{added}.\\\\\n$\\bullet$ Hyperbola: $\\dfrac{x^2}{a^2} - \\dfrac{y^2}{b^2} = 1$ - the two terms are \\textbf{subtracted}.\\\\\n$\\bullet$ Parabola: $y^2 = 2px$ with $p > 0$ - only \\textbf{one} variable is squared.\\\\\nHence the equation of the %s is $%s$." % (loai, bang[loai]))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def _bo_elip():
    """Bộ (a, b, c) cho elip có tiêu cự NGUYÊN: a^2 - b^2 là chính phương."""
    BO = [(5, 4, 3), (5, 3, 4), (13, 12, 5), (13, 5, 12),
          (10, 8, 6), (10, 6, 8), (17, 15, 8), (25, 24, 7)]
    return random.choice(BO)


def L10_C7_B22_TH120_MC_A_01(socau, dang=1):
    r"""Lập phương trình chính tắc của elip.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        v = _bo_elip()
        if v not in gt:
            gt.append(v)

    cauTN = ""
    for a, b, c in gt:
        dung = r"$\dfrac{x^2}{%d} + \dfrac{y^2}{%d} = 1$" % (a * a, b * b)
        nhieu = [r"$\dfrac{x^2}{%d} + \dfrac{y^2}{%d} = 1$" % (b * b, a * a),
                 r"$\dfrac{x^2}{%d} - \dfrac{y^2}{%d} = 1$" % (a * a, b * b),
                 r"$\dfrac{x^2}{%d} + \dfrac{y^2}{%d} = 1$" % (a, b),
                 r"$\dfrac{x^2}{%d} + \dfrac{y^2}{%d} = 1$"
                 % (a * a, c * c)]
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
        nhieu = _ba_nhieu7(kq, [a, b, c, 2 * a if kq != 2 * a else 2 * b],
                           buoc=lambda t: kq + 2 * t)
        cau += MC_SA_answer_const(debai, kq, nhieu, giai, 0, 0, 2)
    return cau


def L10_C7_B22_TH121_MC_A_01(socau, dang=1):
    r"""Lập phương trình chính tắc của hypebol.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    # (a, b, c) với c^2 = a^2 + b^2
    BO = [(3, 4, 5), (4, 3, 5), (6, 8, 10), (5, 12, 13),
          (12, 5, 13), (8, 15, 17), (15, 8, 17)]
    gt = [BO[i] for i in _chon_chi_muc7(len(BO), socau)]

    cauTN = ""
    for a, b, c in gt:
        dung = r"$\dfrac{x^2}{%d} - \dfrac{y^2}{%d} = 1$" % (a * a, b * b)
        nhieu = [r"$\dfrac{x^2}{%d} + \dfrac{y^2}{%d} = 1$" % (a * a, b * b),
                 r"$\dfrac{x^2}{%d} - \dfrac{y^2}{%d} = 1$" % (b * b, a * a),
                 r"$\dfrac{x^2}{%d} - \dfrac{y^2}{%d} = 1$" % (a, b),
                 r"$\dfrac{x^2}{%d} - \dfrac{y^2}{%d} = 1$" % (a * a, c * c)]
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
        p = random.choice([1, 2, 3, 4, 6, 8])
        if p not in gt:
            gt.append(p)
        if len(gt) >= 6:
            break

    cauTN = ""
    for p in gt:
        dung = r"$y^2 = %s$" % _don_thuc7(2 * p, "x")
        nhieu = _ba_nhieu7(
            dung,
            [r"$y^2 = %s$" % _don_thuc7(p, "x"),
             r"$y^2 = %s$" % _don_thuc7(4 * p, "x"),
             r"$x^2 = %s$" % _don_thuc7(2 * p, "y"),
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
    r"""Hiện tượng Quang học gắn với đường conic.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        p = random.choice([2, 4, 6, 8, 10])
        if p not in gt:
            gt.append(p)
        if len(gt) >= 5:
            break

    cauTN = ""
    for p in gt:
        tieu = p / 2.0
        dung = r"$%s$ cm" % _xx7(tieu)
        nhieu = [r"$%s$ cm" % x for x in _ba_nhieu7(
            _xx7(tieu), [_xx7(p), _xx7(2 * p), _xx7(tieu / 2), _xx7(p * p)],
            buoc=lambda t: _xx7(tieu + t))]
        debai = ("The cross-section of a satellite dish (or a car headlight) is a parabola with equation $y^2 = %dx$ (unit: centimeters) in the chosen coordinate system. The signal receiver is placed at the focus of the parabola. How far is the receiver from the vertex of the dish?"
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

        hoi_a = "Write the standard equation of the ellipse."
        giai_a = (r"Major axis $2a = %d \Rightarrow a = %d$; minor axis $2b = %d \Rightarrow b = %d$." % (2 * a, a, 2 * b, b) +
                  "\\\\\n"
                  r"$\left(E\right): \dfrac{x^2}{%d} + \dfrac{y^2}{%d} = 1$."
                  % (a * a, b * b))

        hoi_b = "Find the focal length of the ellipse."
        giai_b = (r"$c^2 = a^2 - b^2 = %d - %d = %d \Rightarrow c = %d$."
                  % (a * a, b * b, c * c, c) +
                  "\\\\\nThe focal length is $F_1F_2 = 2c = %d$ (m)." % (2 * c))

        hoi_c = ("Two stakes are placed at the two foci and a string is looped around both stakes. Find the length of the string so that the tip of a pencil always draws exactly on the boundary of the garden.")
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
            _xx7(d), [_xx7(tu), _xx7(d * n), _xx7(tu / (n * n))],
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
        pt_tron = (r"\left(x %s %d\right)^2 + \left(y %s %d\right)^2 = %s"
                   % ("-" if x0 >= 0 else "+", abs(x0),
                      "-" if y0 >= 0 else "+", abs(y0), _xx7(R * R, 4)))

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
# CÂU ĐÚNG/SAI CỦA CHƯƠNG 7
# Thang bậc: a) NB - b) TH - c) VD - d) VDC
# =====================================================================


def L10_C7_TF_A_01(socau, socot=1):
    r"""Đúng/Sai - phương trình đường thẳng; khoảng cách từ điểm đến
    đường thẳng.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        a, b, n = random.choice(PYTAGO7)
        c = random.randint(-9, 9)
        x0 = random.randint(-6, 6)
        y0 = random.randint(-6, 6)
        tu = a * x0 + b * y0 + c
        if tu == 0:
            continue
        d = abs(tu) / float(n)
        if abs(d * 100 - round(d * 100)) > 1e-9:
            continue
        v = (a, b, n, c, x0, y0)
        if v not in gt:
            gt.append(v)

    cauTF = ''
    for a, b, n, c, x0, y0 in gt:
        tu = a * x0 + b * y0 + c
        d = abs(tu) / float(n)
        dau_c = "+" if c >= 0 else "-"
        debai = (r"In the coordinate plane $Oxy$, given the line $\Delta: %s$ and the point $A%s$."
                 % (_pt_duong_thang(a, b, c), _toado7(x0, y0)))

        ds_abcd = (
            # a) NB - đọc thẳng hệ số của phương trình tổng quát
            [
                (r"{\True The line $\Delta$ has a normal vector $\overrightarrow{n} = %s$}" % _toado7(a, b),
                 r"True. The general equation $ax + by + c = 0$ always has $\overrightarrow{n} = \left(a;\ b\right)$ as a normal vector; here $a = %d$, $b = %d$." % (a, b)),
                (r"{The line $\Delta$ has a normal vector $\overrightarrow{n} = %s$}" % _toado7(-b, a),
                 r"False. $%s$ is a DIRECTION vector of $\Delta$ (perpendicular to $\overrightarrow{n} = %s$), not a normal vector."
                 % (_toado7(-b, a), _toado7(a, b))),
            ],
            # b) TH - thay toạ độ điểm vào vế trái
            [
                (r"{\True The point $A$ does not lie on the line $\Delta$}",
                 "True. Substitute $x = %d$, $y = %d$ into the left-hand side:" % (x0, y0) +
                 "\\\\\n"
                 r"$%s + %s %s %d = %d \ne 0$,"
                 % (_tich7(a, x0), _tich7(b, y0), dau_c, abs(c), tu) +
                 "\\\\\nso the coordinates of $A$ do not satisfy the equation of $\\Delta$."),
                (r"{The point $A$ lies on the line $\Delta$}",
                 r"False. Substituting the coordinates of $A$ into the left-hand side gives $%d \ne 0$, so $A \notin \Delta$." % tu),
            ],
            # c) VD - phải dùng công thức khoảng cách
            [
                (r"{\True The distance from $A$ to $\Delta$ equals $%s$}"
                 % _xx7(d),
                 "True. $d\\left(A;\\ \\Delta\\right) = \\dfrac{\\left|ax_0 + by_0 + c\\right|}{\\sqrt{a^2+b^2}}$.\\\\\n$= \\dfrac{\\left|%d\\right|}{\\sqrt{%d^2 + %d^2}} = \\dfrac{%d}{%d} = %s$." % (tu, a, b, abs(tu), n, _xx7(d))),
                (r"{The distance from $A$ to $\Delta$ equals $%s$}"
                 % _xx7(abs(tu)),
                 r"False. $%d$ is only the numerator $\left|ax_0+by_0+c\right|$; the step of dividing by $\sqrt{a^2+b^2} = %d$ is missing."
                 % (abs(tu), n)),
            ],
            # d) VDC - tự nhận ra bán kính chính là khoảng cách
            [
                (r"{\True The circle with center $A$ tangent to $\Delta$ has radius $%s$}" % _xx7(d),
                 "True. A circle is tangent to $\\Delta$ if and only if $\\Delta$ has exactly one point in common with the circle, that is, $d\\left(A;\\ \\Delta\\right) = R$.\\\\\nHence $R = %s$, and the equation of that circle is"
                 % _xx7(d) +
                 "\\\\\n"
                 r"$\left(x %s %d\right)^2 + \left(y %s %d\right)^2 = %s$."
                 % ("-" if x0 >= 0 else "+", abs(x0),
                    "-" if y0 >= 0 else "+", abs(y0), _xx7(d * d, 4))),
                (r"{The circle with center $A$ tangent to $\Delta$ has radius $%s$}" % _xx7(2 * d),
                 r"False. Tangent means the radius EQUALS the distance from the center to the line, that is, $R = %s$; taking $%s$ would make the circle intersect $\Delta$ at two points."
                 % (_xx7(d), _xx7(2 * d))),
            ])
        cauTF += TF_baitoan_du(debai, ds_abcd, 0, 0, socot)
    return cauTF


def L10_C7_TF_B_01(socau, socot=1):
    r"""Đúng/Sai - đường tròn trong mặt phẳng toạ độ; ba đường conic.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        u, v, R = random.choice(PYTAGO7)
        p = random.randint(-5, 5)
        # tâm phải GẦN trục hoành hơn bán kính để (C) cắt Ox tại 2 điểm
        q = random.randint(-(R - 1), R - 1)
        if q == 0:                     # tâm nằm ngay trên Ox thì ý d) nhạt
            continue
        A, B, c = _bo_elip()
        bo = (p, q, u, v, R, A, B, c)
        if bo not in gt:
            gt.append(bo)

    cauTF = ''
    for p, q, u, v, R, A, B, c in gt:
        xM, yM = p + u, q + v          # M thuộc (C) vì u^2 + v^2 = R^2
        # tiếp tuyến tại M: vectơ pháp tuyến IM = (u; v)
        tu7, tv7, ct = _rut_gon7(u, v, -(u * xM + v * yM))
        # đường thẳng IM kéo dài - dùng làm phương án SAI
        sa7, sb7, sc7 = _rut_gon7(-v, u, v * xM - u * yM)
        debai = (r"In the coordinate plane $Oxy$, given the circle $\left(C\right): %s$ and the ellipse $\left(E\right): \dfrac{x^2}{%d} + \dfrac{y^2}{%d} = 1$."
                 % (_pt_duong_tron(p, q, R), A * A, B * B))

        ds_abcd = (
            # a) NB - đọc tâm và bán kính từ dạng chính tắc
            [
                (r"{\True The circle $\left(C\right)$ has center $I%s$ and radius $R = %d$}" % (_toado7(p, q), R),
                 r"True. The form $\left(x-a\right)^2 + \left(y-b\right)^2 = R^2$ gives center $I\left(a;\ b\right)$ and radius $R$; here $R^2 = %d$, so $R = %d$." % (R * R, R)),
                (r"{The circle $\left(C\right)$ has center $I%s$ and radius $R = %d$}" % (_toado7(-p, -q), R * R),
                 r"False. Both parts are wrong in sign and in power: the center is $%s$ (change the sign of the numbers in the parentheses) and $R = \sqrt{%d} = %d$."
                 % (_toado7(p, q), R * R, R)),
            ],
            # b) TH - một phép tính c^2 = a^2 - b^2
            [
                (r"{\True The ellipse $\left(E\right)$ has focal length $%d$}"
                 % (2 * c),
                 r"True. For $\left(E\right): \dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} = 1$ we have $a = %d$, $b = %d$ and"
                 % (A, B) +
                 "\\\\\n"
                 r"$c^2 = a^2 - b^2 = %d - %d = %d \Rightarrow c = %d$."
                 % (A * A, B * B, c * c, c) +
                 "\\\\\nThe focal length is $F_1F_2 = 2c = %d$." % (2 * c)),
                (r"{The ellipse $\left(E\right)$ has focal length $%d$}" % c,
                 "False. $c = %d$ is only HALF the focal length; the focal length is $2c = %d$." % (c, 2 * c)),
            ],
            # c) VD - phải thấy IM là vectơ pháp tuyến của tiếp tuyến
            [
                (r"{\True The tangent line to $\left(C\right)$ at the point $M%s$ has equation $%s$}"
                 % (_toado7(xM, yM), _pt_duong_thang(tu7, tv7, ct)),
                 r"True. First, $M \in \left(C\right)$ because $\left(%d\right)^2 + \left(%d\right)^2 = %d = R^2$."
                 % (u, v, R * R) +
                 "\\\\\nThe tangent at $M$ is perpendicular to the radius $IM$, so it has $\\overrightarrow{IM} = %s$ (simplified to $%s$) as a normal vector:"
                 % (_toado7(u, v), _toado7(tu7, tv7)) +
                 "\\\\\n"
                 r"$%s \Leftrightarrow %s$."
                 % (_khai_trien7(tu7, tv7, xM, yM),
                    _pt_duong_thang(tu7, tv7, ct))),
                (r"{The tangent line to $\left(C\right)$ at the point $M%s$ has equation $%s$}"
                 % (_toado7(xM, yM), _pt_duong_thang(sa7, sb7, sc7)),
                 "False. That is the line $IM$ extended, not the tangent: it has $%s$ as a normal vector, so it is PERPENDICULAR to the required tangent."
                 % _toado7(sa7, sb7)),
            ],
            # d) VDC - phải tự so sánh khoảng cách tâm - trục với bán kính
            [
                (r"{\True The circle $\left(C\right)$ meets the x-axis at two distinct points}",
                 r"True. The x-axis is the line $y = 0$, and the distance from the center $I%s$ to it is $\left|%d\right| = %d$."
                 % (_toado7(p, q), q, abs(q)) +
                 "\\\\\nSince $%d < %d = R$, the line meets the circle at two distinct points." % (abs(q), R) +
                 "\\\\\nCheck algebraically: setting $y = 0$ gives $\\left(x %s %d\\right)^2 = %d - %d = %d > 0$, so the equation has two distinct solutions $x$."
                 % ("-" if p >= 0 else "+", abs(p), R * R, q * q,
                    R * R - q * q)),
                (r"{The circle $\left(C\right)$ has no point in common with the x-axis}",
                 r"False. For there to be no common point we would need $d\left(I;\ Ox\right) > R$, whereas here $\left|%d\right| = %d < %d = R$."
                 % (q, abs(q), R)),
            ])
        cauTF += TF_baitoan_du(debai, ds_abcd, 0, 0, socot)
    return cauTF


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
        nhieu = _ba_nhieu7(str(m), [str(-m), str(c), "0"],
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
        nhieu = _ba_nhieu7(str(kq), [str(a + b), str(R), str(a + b - R)],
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
        nhieu = _ba_nhieu7(str(c), [str(-c), str(a * a + b * b), str(R * R)],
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
        nhieu = _ba_nhieu7(dapso, [str(b), str(x0), _xx7(float(h) / 2, 6)],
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
        nhieu = _ba_nhieu7(dapso, [str(tu), str(n), _xx7(float(kc) * 2, 6)],
                           buoc=lambda t: _xx7(float(kc) + t, 6))
        cau += MC_SA_answer_const(debai, dapso, nhieu, giai, 0, 0, 2)
    return cau
