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

DAU_THAP_PHAN = ","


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
        debai = (r"Trong các phương trình sau, phương trình nào là "
                 r"\textbf{phương trình tổng quát} của một đường thẳng?")
        giai = (r"Phương trình tổng quát của đường thẳng có dạng "
                r"$ax + by + c = 0$ với $a^2 + b^2 \ne 0$ - nghĩa là $x$ và "
                r"$y$ đều ở \textbf{bậc nhất}, không có $x^2$, $y^2$, $xy$ "
                r"hay $x$ ở mẫu."
                "\\\\\n"
                r"Chỉ $%s$ có đúng dạng ấy, với $a = %d$, $b = %d$, "
                r"$c = %d$." % (_pt_duong_thang(a, b, c), a, b, c))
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
        debai = (r"Đường thẳng $d$ đi qua điểm $M%s$ và có vectơ chỉ phương "
                 r"$\overrightarrow{u} = %s$. Phương trình tham số của $d$ là"
                 % (_toado7(x0, y0), _toado7(u1, u2)))
        giai = (r"Đường thẳng đi qua $M\left(x_0;\ y_0\right)$ với vectơ chỉ "
                r"phương $\overrightarrow{u} = \left(u_1;\ u_2\right)$ có "
                r"phương trình tham số"
                "\\\\\n"
                r"$\begin{cases} x = x_0 + u_1t \\ y = y_0 + u_2t "
                r"\end{cases}$"
                "\\\\\n"
                r"Thay $x_0 = %d$, $y_0 = %d$, $u_1 = %d$, $u_2 = %d$ được "
                r"kết quả." % (x0, y0, u1, u2) +
                "\\\\\n"
                r"Chú ý \textbf{toạ độ điểm} đứng ở phần hằng số, còn "
                r"\textbf{toạ độ vectơ} đi kèm tham số $t$ - đổi chỗ hai thứ "
                r"này là sai.")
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
        debai = (r"Lập phương trình tổng quát của đường thẳng $d$ đi qua "
                 r"điểm $M%s$ và có vectơ pháp tuyến "
                 r"$\overrightarrow{n} = %s$."
                 % (_toado7(x0, y0), _toado7(a, b)))
        giai = (r"Đường thẳng qua $M\left(x_0;\ y_0\right)$ với vectơ pháp "
                r"tuyến $\overrightarrow{n} = \left(a;\ b\right)$ có phương "
                r"trình"
                "\\\\\n"
                r"$a\left(x - x_0\right) + b\left(y - y_0\right) = 0$."
                "\\\\\n"
                r"$%s$" % _khai_trien7(a, b, x0, y0) +
                "\\\\\n"
                r"Khai triển và thu gọn: $%s$." % _pt_duong_thang(a, b, c) +
                "\\\\\n"
                r"Kiểm lại: thay $M%s$ vào vế trái được "
                r"$%s + %s %s %d = 0$."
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
        debai = (r"Lập phương trình tổng quát của đường thẳng đi qua hai "
                 r"điểm $A%s$ và $B%s$."
                 % (_toado7(xa, ya), _toado7(xb, yb)))
        giai = (r"Vectơ chỉ phương: $\overrightarrow{AB} = %s$."
                % _toado7(u1, u2) +
                "\\\\\n"
                r"Vectơ pháp tuyến vuông góc với $\overrightarrow{AB}$ nên "
                r"lấy $\overrightarrow{n} = %s$ (đổi chỗ hai toạ độ rồi đổi "
                r"dấu một toạ độ)." % _toado7(a, b) +
                "\\\\\n"
                r"Đường thẳng qua $A%s$ với pháp tuyến $%s$:"
                % (_toado7(xa, ya), _toado7(a, b)) +
                "\\\\\n"
                r"$%s \Leftrightarrow %s$."
                % (_khai_trien7(a, b, xa, ya),
                   _pt_duong_thang(*_rut_gon7(a, b, c))) +
                "\\\\\n"
                r"Kiểm lại: cả $A$ và $B$ đều thoả mãn phương trình này.")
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
        debai = (r"Đường thẳng đi qua hai điểm $A%s$ và $B%s$ có phương "
                 r"trình tổng quát dạng $%dx + by + c = 0$. Tìm $b$."
                 % (_toado7(xa, ya), _toado7(xb, yb), a))
        giai = (r"$\overrightarrow{AB} = %s$ nên vectơ pháp tuyến là "
                r"$\overrightarrow{n} = %s$." % (_toado7(u1, u2),
                                                 _toado7(a, b)) +
                "\\\\\n"
                r"Phương trình tổng quát: $%s$." % _pt_duong_thang(a, b, c) +
                "\\\\\n"
                r"So với dạng $%dx + by + c = 0$ thì $b = %d$." % (a, b))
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
        debai = (r"Đồ thị của hàm số bậc nhất $y = %dx %s %d$ là một đường "
                 r"thẳng. Phương trình tổng quát của đường thẳng đó là"
                 % (k, "+" if m >= 0 else "-", abs(m)))
        giai = (r"Chuyển tất cả về một vế:"
                "\\\\\n"
                r"$y = %dx %s %d \Leftrightarrow %dx - y %s %d = 0$."
                % (k, "+" if m >= 0 else "-", abs(m),
                   k, "+" if m >= 0 else "-", abs(m)) +
                "\\\\\n"
                r"Vậy phương trình tổng quát là $%s$, với vectơ pháp tuyến "
                r"$\overrightarrow{n} = %s$."
                % (_pt_duong_thang(k, -1, m), _toado7(k, -1)) +
                "\\\\\n"
                r"Chú ý hệ số góc $k = %d$ chính là hệ số của $x$ trong dạng "
                r"$y = kx + m$, không phải hệ số của $y$." % k)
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
        debai = (r"Lập phương trình đường trung trực của đoạn thẳng $AB$ với "
                 r"$A%s$ và $B%s$." % (_toado7(xa, ya), _toado7(xb, yb)))
        giai = (r"Đường trung trực của $AB$ đi qua \textbf{trung điểm} $M$ "
                r"của $AB$ và \textbf{vuông góc} với $AB$."
                "\\\\\n"
                r"Trung điểm: $M\left(\dfrac{%s}{2};\ "
                r"\dfrac{%s}{2}\right) = M%s$."
                % (_tong7(xa, xb), _tong7(ya, yb), _toado7(xm, ym)) +
                "\\\\\n"
                r"Vì trung trực vuông góc với $AB$ nên nhận "
                r"$\overrightarrow{AB} = %s$ làm \textbf{vectơ pháp "
                r"tuyến}; rút gọn lấy $\overrightarrow{n} = %s$ cùng phương."
                % (_toado7(ux, uy), _toado7(a, b)) +
                "\\\\\n"
                r"Phương trình: $%s \Leftrightarrow %s$."
                % (_khai_trien7(a, b, xm, ym),
                   _pt_duong_thang(a, b, c)) +
                "\\\\\n"
                r"Kiểm lại: $M$ thoả mãn phương trình, và $A$, $B$ cách đều "
                r"đường thẳng này.")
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

        debai = (r"Trong mặt phẳng toạ độ $Oxy$, cho hai điểm $A%s$ và $B%s$."
                 % (_toado7(xa, ya), _toado7(xb, yb)))

        hoi_a = r"Lập phương trình tổng quát của đường thẳng $AB$."
        giai_a = (r"$\overrightarrow{AB} = %s$ là vectơ chỉ phương, nên một "
                  r"vectơ pháp tuyến là $%s$; rút gọn lấy "
                  r"$\overrightarrow{n} = %s$."
                  % (_toado7(u1, u2), _toado7(u2, -u1), _toado7(a, b)) +
                  "\\\\\n"
                  r"Đường thẳng qua $A%s$: $%s$."
                  % (_toado7(xa, ya), _pt_duong_thang(a, b, c)))

        hoi_b = r"Tìm toạ độ trung điểm $M$ của đoạn thẳng $AB$."
        giai_b = (r"$M\left(\dfrac{x_A + x_B}{2};\ "
                  r"\dfrac{y_A + y_B}{2}\right) = M%s$." % _toado7(xm, ym))

        hoi_c = r"Lập phương trình đường trung trực của đoạn thẳng $AB$."
        giai_c = (r"Đường trung trực đi qua $M%s$ và vuông góc với $AB$, nên "
                  r"nhận $\overrightarrow{AB} = %s$ làm vectơ pháp tuyến; "
                  r"rút gọn lấy $\overrightarrow{n} = %s$."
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
        ten = {"cat": "Cắt nhau", "song_song": "Song song",
               "trung": "Trùng nhau"}[kieu]
        dung = ten
        nhieu = [_ml(1 if t in ("Vuông góc với nhau", "Perpendicular") else (9 if kieu == "cat" else 2), t, True) for t in ("Cắt nhau", "Song song", "Trùng nhau",
                             "Vuông góc với nhau") if t != ten]
        dinh_thuc = a1 * b2 - a2 * b1
        debai = (r"Xét vị trí tương đối của hai đường thẳng "
                 r"$d_1: %s$ và $d_2: %s$."
                 % (_pt_duong_thang(a1, b1, c1), _pt_duong_thang(a2, b2, c2)))
        if kieu == "cat":
            ly_do = (r"$a_1b_2 - a_2b_1 = %s - %s = %d "
                     r"\ne 0$ nên hai vectơ pháp tuyến \textbf{không cùng "
                     r"phương}: hai đường thẳng cắt nhau."
                     % (_tich7(a1, b2), _tich7(a2, b1), dinh_thuc))
        elif kieu == "song_song":
            ly_do = (r"$\dfrac{%d}{%d} = \dfrac{%d}{%d}$ nhưng "
                     r"$\dfrac{%d}{%d}$ khác tỉ số đó, nên hai đường thẳng "
                     r"\textbf{song song}." % (a2, a1, b2, b1, c2, c1))
        else:
            ly_do = (r"$\dfrac{%d}{%d} = \dfrac{%d}{%d} = \dfrac{%d}{%d}$ "
                     r"nên hai phương trình \textbf{tỉ lệ} với nhau: đó là "
                     r"cùng một đường thẳng." % (a2, a1, b2, b1, c2, c1))
        giai = (r"So sánh hai bộ hệ số $\left(a_1;\ b_1;\ c_1\right)$ và "
                r"$\left(a_2;\ b_2;\ c_2\right)$."
                "\\\\\n" + ly_do)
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
        debai = (r"Tính khoảng cách từ điểm $M%s$ đến đường thẳng "
                 r"$\Delta: %s$." % (_toado7(x0, y0),
                                     _pt_duong_thang(a, b, c)))
        giai = (r"Công thức khoảng cách từ $M\left(x_0;\ y_0\right)$ đến "
                r"$\Delta: ax + by + c = 0$:"
                "\\\\\n"
                r"$d\left(M;\ \Delta\right) = "
                r"\dfrac{\left|ax_0 + by_0 + c\right|}{\sqrt{a^2 + b^2}}$."
                "\\\\\n"
                r"Tử số: $\left|%s + %s %s %d\right| "
                r"= \left|%d\right| = %d$."
                % (_tich7(a, x0), _tich7(b, y0),
                   "+" if c >= 0 else "-", abs(c),
                   a * x0 + b * y0 + c, tu) +
                "\\\\\n"
                r"Mẫu số: $\sqrt{%s^2 + %s^2} = \sqrt{%d} = %d$."
                % (_so7(a), _so7(b), a * a + b * b, n) +
                "\\\\\n"
                r"Vậy $d = \dfrac{%d}{%d} = %s$." % (tu, n, _xx7(d)) +
                "\\\\\n"
                r"Chú ý tử số có \textbf{dấu giá trị tuyệt đối} nên khoảng "
                r"cách luôn không âm.")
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
        debai = (r"Tính khoảng cách từ điểm $M%s$ đến đường thẳng "
                 r"$\Delta: %s$." % (_toado7(x0, y0),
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
        debai = (r"Tính góc giữa hai đường thẳng $d_1: %s$ và $d_2: %s$."
                 % (_pt_duong_thang(a1, b1, c1),
                    _pt_duong_thang(a2, b2, c2)))
        giai = (r"Góc giữa hai đường thẳng tính qua hai vectơ pháp tuyến "
                r"$\overrightarrow{n_1} = %s$, $\overrightarrow{n_2} = %s$:"
                % (_toado7(a1, b1), _toado7(a2, b2)) +
                "\\\\\n"
                r"$\cos\varphi = \dfrac{\left|\overrightarrow{n_1}\cdot"
                r"\overrightarrow{n_2}\right|}"
                r"{\left|\overrightarrow{n_1}\right|\cdot"
                r"\left|\overrightarrow{n_2}\right|}$."
                "\\\\\n"
                r"Tử số: $\left|%s + %s\right| = %d$."
                % (_tich7(a1, a2), _tich7(b1, b2), abs(tich)) +
                "\\\\\n"
                r"Mẫu số: $\sqrt{%d}\cdot\sqrt{%d} = %s$."
                % (a1 * a1 + b1 * b1, a2 * a2 + b2 * b2,
                   _can7((a1 * a1 + b1 * b1) * (a2 * a2 + b2 * b2))) +
                "\\\\\n"
                r"$\cos\varphi = %s$ nên $\varphi = %d^{\circ}$."
                % (COS_GOC7[goc], goc) +
                "\\\\\n"
                r"Chú ý có \textbf{dấu giá trị tuyệt đối} ở tử nên góc giữa "
                r"hai đường thẳng luôn thuộc $\left[0^{\circ};\ "
                r"90^{\circ}\right]$.")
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
        debai = (r"Tính số đo góc giữa hai đường thẳng $d_1: %s$ và "
                 r"$d_2: %s$ (đơn vị: độ, chỉ ghi số)."
                 % (_pt_duong_thang(a1, b1, c1),
                    _pt_duong_thang(a2, b2, c2)))
        giai = (r"$\cos\varphi = \dfrac{\left|%s + %s\right|}"
                r"{\sqrt{%d}\cdot\sqrt{%d}} = %s$."
                % (_tich7(a1, a2), _tich7(b1, b2),
                   a1 * a1 + b1 * b1, a2 * a2 + b2 * b2, COS_GOC7[goc]) +
                "\\\\\n"
                r"Vậy $\varphi = %d^{\circ}$." % goc)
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
            dk = (r"Hai đường thẳng song song khi hai vectơ pháp tuyến "
                  r"\textbf{cùng phương}: "
                  r"$\dfrac{a_2}{a_1} = \dfrac{b_2}{b_1}$.")
            tinh = (r"$\dfrac{a_2}{a_1} = \dfrac{%d}{%d} = 1$ nên "
                    r"$\dfrac{m}{%d} = 1$, suy ra $m = %d$."
                    % (a1, a1, b1, m) +
                    "\\\\\n"
                    r"Kiểm lại hằng số: $%d \ne %d$ nên hai đường thẳng "
                    r"\textbf{song song} chứ không trùng nhau." % (c2, c1))
            mo_ta = "song song với"
        else:
            # d2: m x + b1' y + c2 = 0 vuong goc d1: a1 x + b1 y + c1 = 0
            # n1 . n2 = 0  =>  a1*m + b1*b1 = 0  =>  m = -b1^2/a1
            m = -(b1 * b1) // a1
            dk = (r"Hai đường thẳng vuông góc khi hai vectơ pháp tuyến "
                  r"\textbf{vuông góc}: $\overrightarrow{n_1}\cdot"
                  r"\overrightarrow{n_2} = 0$.")
            tinh = (r"$%s + %s = 0 \Rightarrow %s = %d \Rightarrow m = %d$."
                    % (_don_thuc7(a1, "m"), _tich7(b1, b1),
                       _don_thuc7(a1, "m"), -(b1 * b1), m))
            mo_ta = "vuông góc với"

        dung = r"$m = %d$" % m
        nhieu = [r"$m = %d$" % x for x in _ba_nhieu7(
            m, [_ml(80, -m), m + 1, m - 1, _ml(6, a1)], buoc=lambda t: m + 2 * t)]
        if kieu == "song_song":
            d2 = r"%s + my %s %d = 0" % (_don_thuc7(a1, "x"),
                                         "+" if c2 >= 0 else "-", abs(c2))
        else:
            d2 = r"mx %s %s %d = 0" % (_don_thuc7(b1, "y", False),
                                       "+" if c2 >= 0 else "-", abs(c2))
        debai = (r"Tìm $m$ để đường thẳng $d_2: %s$ %s đường thẳng "
                 r"$d_1: %s$." % (d2, mo_ta, _pt_duong_thang(a1, b1, c1)))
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
        debai = (r"Tìm $m$ để đường thẳng $d_2: mx %s %s %d = 0$ vuông "
                 r"góc với đường thẳng $d_1: %s$."
                 % (_don_thuc7(b1, "y", False),
                    "+" if c2 >= 0 else "-", abs(c2),
                    _pt_duong_thang(a1, b1, c1)))
        giai = (r"$\overrightarrow{n_1} = %s$, $\overrightarrow{n_2} = "
                r"\left(m;\ %d\right)$." % (_toado7(a1, b1), b1) +
                "\\\\\n"
                r"Hai đường thẳng vuông góc khi "
                r"$\overrightarrow{n_1}\cdot\overrightarrow{n_2} = 0$:"
                "\\\\\n"
                r"$%s + %s = 0 \Rightarrow m = %d$."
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
        debai = (r"Lập phương trình đường tròn có tâm $I%s$ và bán kính "
                 r"$R = %d$." % (_toado7(a, b), R))
        giai = (r"Đường tròn tâm $I\left(a;\ b\right)$ bán kính $R$ có "
                r"phương trình"
                "\\\\\n"
                r"$\left(x - a\right)^2 + \left(y - b\right)^2 = R^2$."
                "\\\\\n"
                r"Thay $a = %d$, $b = %d$, $R = %d$:" % (a, b, R) +
                "\\\\\n"
                r"$%s$." % _pt_duong_tron(a, b, R) +
                "\\\\\n"
                r"Chú ý vế phải là $R^2 = %d$ chứ không phải $R = %d$; và "
                r"trong ngoặc là $x - a$ nên dấu \textbf{ngược} với dấu của "
                r"toạ độ tâm." % (R * R, R))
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
        debai = (r"Xác định tâm $I$ và bán kính $R$ của đường tròn "
                 r"$%s$." % ve_trai)
        giai = (r"Phương trình dạng $x^2 + y^2 - 2ax - 2by + c = 0$ là "
                r"đường tròn tâm $I\left(a;\ b\right)$ bán kính "
                r"$R = \sqrt{a^2 + b^2 - c}$ (khi biểu thức dưới căn dương)."
                "\\\\\n"
                r"So sánh hệ số: $-2a = %d \Rightarrow a = %d$; "
                r"$-2b = %d \Rightarrow b = %d$; $c = %d$."
                % (-2 * a, a, -2 * b, b, c) +
                "\\\\\n"
                r"$R = \sqrt{%s^2 + %s^2 - %s} = \sqrt{%d} = %d$."
                % (_so7(a), _so7(b), _so7(c), R * R, R) +
                "\\\\\n"
                r"Vậy $I%s$ và $R = %d$." % (_toado7(a, b), R))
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
        debai = (r"Tìm bán kính của đường tròn $%s$." % ve_trai)
        giai = (r"So sánh với $x^2 + y^2 - 2ax - 2by + c = 0$ được "
                r"$a = %d$, $b = %d$, $c = %d$." % (a, b, c) +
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
        debai = (r"Cho đường tròn $\left(C\right): %s$ và điểm $M%s$ thuộc "
                 r"$\left(C\right)$. Lập phương trình tiếp tuyến của "
                 r"$\left(C\right)$ tại $M$."
                 % (_pt_duong_tron(a, b, R), _toado7(xm, ym)))
        giai = (r"Tâm đường tròn là $I%s$." % _toado7(a, b) +
                "\\\\\n"
                r"Tiếp tuyến tại $M$ \textbf{vuông góc} với bán kính $IM$, "
                r"nên nhận $\overrightarrow{IM} = %s$ (hoặc một vectơ cùng "
                r"phương) làm vectơ pháp tuyến; chọn $%s$ cho gọn."
                % (_toado7(u, v), _toado7(pn, qn)) +
                "\\\\\n"
                r"Tiếp tuyến đi qua $M%s$ với pháp tuyến $%s$:"
                % (_toado7(xm, ym), _toado7(pn, qn)) +
                "\\\\\n"
                r"$%s \Leftrightarrow %s$."
                % (_khai_trien7(pn, qn, xm, ym),
                   _pt_duong_thang(pn, qn, cn)) +
                "\\\\\n"
                r"Kiểm lại: khoảng cách từ $I%s$ tới đường thẳng này bằng "
                r"$\dfrac{\left|%d\right|}{%s} = %d = R$."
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
        debai = (r"Lập phương trình đường tròn đi qua ba điểm %s." % mo_ta)
        giai = (r"Gọi đường tròn là $x^2 + y^2 - 2ax - 2by + c = 0$. Thay "
                r"toạ độ ba điểm vào ta được hệ ba phương trình bậc nhất ẩn "
                r"$a$, $b$, $c$."
                "\\\\\n"
                r"Giải hệ được $a = %d$, $b = %d$, $c = %d$."
                % (a, b, a * a + b * b - R * R) +
                "\\\\\n"
                r"Tâm $I%s$, bán kính $R = \sqrt{a^2 + b^2 - c} = %d$."
                % (_toado7(a, b), R) +
                "\\\\\n"
                r"Kiểm lại từng điểm: khoảng cách từ $I$ tới mỗi điểm đều "
                r"bằng $%d$." % R +
                "\\\\\n"
                r"Vậy đường tròn là $%s$." % _pt_duong_tron(a, b, R))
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

        debai = (r"Trong mặt phẳng toạ độ $Oxy$, cho tam giác $ABC$ với "
                 r"$A%s$, $B%s$, $C%s$."
                 % (_toado7(x1, y1), _toado7(x2, y2), _toado7(x3, y3)))

        hoi_a = (r"Gọi đường tròn ngoại tiếp tam giác có phương trình "
                 r"$x^2 + y^2 - 2ax - 2by + c = 0$. Tìm toạ độ tâm $I$ "
                 r"của đường tròn đó.")
        giai_a = (r"Thay lần lượt toạ độ ba điểm vào phương trình:"
                  "\\\\\n"
                  r"$%d - 2a\cdot %s - 2b\cdot %s + c = 0$;"
                  % (x1 * x1 + y1 * y1, _so7(x1), _so7(y1)) +
                  "\\\\\n"
                  r"$%d - 2a\cdot %s - 2b\cdot %s + c = 0$;"
                  % (x2 * x2 + y2 * y2, _so7(x2), _so7(y2)) +
                  "\\\\\n"
                  r"$%d - 2a\cdot %s - 2b\cdot %s + c = 0$."
                  % (x3 * x3 + y3 * y3, _so7(x3), _so7(y3)) +
                  "\\\\\n"
                  r"Trừ từng đôi một để khử $c$ rồi giải hệ hai phương "
                  r"trình bậc nhất còn lại: $a = %d$, $b = %d$, $c = %d$."
                  % (a, b, c) +
                  "\\\\\n"
                  r"Vậy tâm là $I%s$." % _toado7(a, b))

        hoi_b = r"Tính bán kính $R$ của đường tròn ngoại tiếp tam giác."
        giai_b = (r"$R = \sqrt{a^2 + b^2 - c} = \sqrt{%d + %d - %s} = "
                  r"\sqrt{%d} = %d$."
                  % (a * a, b * b, _so7(c), R * R, R) +
                  "\\\\\n"
                  r"Cách khác: $R = IA = \sqrt{%d + %d} = %d$."
                  % ((x1 - a) ** 2, (y1 - b) ** 2, R))

        hoi_c = r"Viết phương trình đường tròn ngoại tiếp tam giác $ABC$."
        giai_c = (r"$%s$." % _pt_duong_tron(a, b, R) +
                  "\\\\\n"
                  r"Kiểm lại: $IA = IB = IC = %d$ nên $I$ đúng là tâm đường "
                  r"tròn ngoại tiếp." % R)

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
        debai = (r"Lập phương trình đường tròn có tâm $I%s$ và tiếp xúc với "
                 r"đường thẳng $\Delta: %s$."
                 % (_toado7(a, b), _pt_duong_thang(u, v, c)))
        giai = (r"Đường tròn tiếp xúc với $\Delta$ nghĩa là khoảng cách từ "
                r"tâm tới $\Delta$ \textbf{đúng bằng} bán kính."
                "\\\\\n"
                r"$R = d\left(I;\ \Delta\right) = "
                r"\dfrac{\left|%s + %s %s %d\right|}"
                r"{\sqrt{%s^2 + %s^2}}$"
                % (_tich7(u, a), _tich7(v, b),
                   "+" if c >= 0 else "-", abs(c), _so7(u), _so7(v)) +
                "\\\\\n"
                r"$= \dfrac{%d}{%d} = %d$."
                % (abs(u * a + v * b + c), n, R) +
                "\\\\\n"
                r"Vậy đường tròn là $%s$." % _pt_duong_tron(a, b, R))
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
        debai = (r"Đường tròn có tâm $I%s$ và tiếp xúc với đường thẳng "
                 r"$\Delta: %s$. Tính bán kính của đường tròn."
                 % (_toado7(a, b), _pt_duong_thang(u, v, c)))
        giai = (r"Tiếp xúc nghĩa là $R = d\left(I;\ \Delta\right)$:"
                "\\\\\n"
                r"$R = \dfrac{\left|%s + %s %s %d\right|}"
                r"{\sqrt{%s^2 + %s^2}} = \dfrac{%d}{%d} = %d$."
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
        debai = (r"Một máy bay mô hình bay theo một đường tròn tâm $I%s$ trong "
                 r"mặt phẳng toạ độ $Oxy$ (đơn vị trên mỗi trục là mét). "
                 r"Tại một thời điểm, máy bay ở vị trí $M%s$. "
                 r"Đường bay của máy bay có phương trình là"
                 % (_toado7(a, b), _toado7(xm, ym)))
        giai = (r"Đường bay là đường tròn tâm $I$, bán kính $R = IM$."
                "\\\\\n"
                r"$\overrightarrow{IM} = %s$ nên "
                r"$R = \sqrt{%d^2 + %d^2} = \sqrt{%d} = %d$."
                % (_toado7(u, v), u, v, u * u + v * v, R) +
                "\\\\\n"
                r"Vậy đường bay có phương trình $%s$." % _pt_duong_tron(a, b, R) +
                "\\\\\n"
                r"Chú ý tâm của đường tròn là $I$ chứ không phải vị trí $M$ của máy bay.")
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

        debai = (r"Một trạm phát sóng đặt tại $I%s$ có bán kính phủ sóng "
                 r"$R$ (đơn vị: ki-lô-mét). Biết điểm $M%s$ nằm đúng trên "
                 r"ranh giới vùng phủ sóng."
                 % (_toado7(a, b), _toado7(xm, ym)))

        hoi_a = r"Tính bán kính phủ sóng $R$."
        giai_a = (r"$M$ nằm trên ranh giới nên $R = IM$."
                  "\\\\\n"
                  r"$\overrightarrow{IM} = %s$ nên "
                  r"$R = \sqrt{%d^2 + %d^2} = %d$ (km)."
                  % (_toado7(u, v), u, v, R))

        hoi_b = r"Viết phương trình đường tròn ranh giới vùng phủ sóng."
        giai_b = (r"Đường tròn tâm $I%s$ bán kính $R = %d$:"
                  % (_toado7(a, b), R) +
                  "\\\\\n"
                  r"$%s$." % _pt_duong_tron(a, b, R))

        # điểm N ở trong vùng phủ sóng
        xn, yn = a + u // 2, b + v // 2
        p_in, q_in = xn - a, yn - b
        s_in = p_in * p_in + q_in * q_in
        hoi_c = (r"Điểm $N%s$ có nằm trong vùng phủ sóng không? Giải thích."
                 % _toado7(xn, yn))
        giai_c = (r"So sánh $IN$ với $R$ bằng cách so sánh BÌNH PHƯƠNG, "
                  r"khỏi phải tính căn:"
                  "\\\\\n"
                  r"$IN^2 = %s^2 + %s^2 = %d$ và $R^2 = %d$."
                  % (_so7(p_in), _so7(q_in), s_in, R * R) +
                  "\\\\\n"
                  r"Vì $%d < %d$ nên $IN < R$: điểm $N$ \textbf{nằm trong} "
                  r"vùng phủ sóng." % (s_in, R * R))

        ds_abcd = [(hoi_a, r"R = %d\ \text{km}" % R, giai_a),
                   (hoi_b, _pt_duong_tron(a, b, R), giai_b),
                   (hoi_c, r"\text{Có}", giai_c)]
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
        ("elip", r"Tập hợp các điểm $M$ có \textbf{tổng} khoảng cách tới hai "
                 r"điểm cố định $F_1$, $F_2$ bằng một hằng số lớn hơn "
                 r"$F_1F_2$",
         r"Tổng $MF_1 + MF_2$ không đổi là đặc trưng của elip."),
        ("hypebol", r"Tập hợp các điểm $M$ có \textbf{trị tuyệt đối của hiệu} "
                    r"khoảng cách tới hai điểm cố định $F_1$, $F_2$ bằng một "
                    r"hằng số nhỏ hơn $F_1F_2$",
         r"Hiệu $\left|MF_1 - MF_2\right|$ không đổi là đặc trưng của "
         r"hypebol."),
        ("parabol", r"Tập hợp các điểm $M$ \textbf{cách đều} một điểm cố "
                    r"định $F$ và một đường thẳng cố định không đi qua $F$",
         r"Cách đều một điểm và một đường thẳng là đặc trưng của parabol."),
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
        nhieu.append("Đường tròn")
        debai = r"%s là đường conic nào sau đây?" % mo_ta
        giai = (ly_do +
                "\\\\\n"
                r"Nhắc lại: elip dùng \textbf{tổng} khoảng cách, hypebol "
                r"dùng \textbf{hiệu} khoảng cách tới hai tiêu điểm, còn "
                r"parabol dùng khoảng cách tới \textbf{một} tiêu điểm và "
                r"\textbf{một} đường chuẩn."
                "\\\\\n"
                r"Đường tròn là tập hợp các điểm cách đều \textbf{một} điểm "
                r"cố định, không thuộc ba đường conic kể trên.")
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
        loai = random.choice(["elip", "hypebol", "parabol"])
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
        bang = {"elip": pt_elip, "hypebol": pt_hyp, "parabol": pt_par}
        dung = r"$%s$" % bang[loai]
        nhieu = [_ml(1, r"$%s$" % v, True) for k, v in bang.items() if k != loai]
        nhieu.append(r"$%s$" % pt_tron)
        debai = (r"Phương trình nào sau đây là phương trình chính tắc của "
                 r"\textbf{%s}?" % loai)
        giai = (r"Phương trình chính tắc của ba đường conic:"
                "\\\\\n"
                r"$\bullet$ Elip: $\dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} = 1$ "
                r"- hai số hạng \textbf{cộng} nhau."
                "\\\\\n"
                r"$\bullet$ Hypebol: $\dfrac{x^2}{a^2} - \dfrac{y^2}{b^2} "
                r"= 1$ - hai số hạng \textbf{trừ} nhau."
                "\\\\\n"
                r"$\bullet$ Parabol: $y^2 = 2px$ với $p > 0$ - chỉ có "
                r"\textbf{một} biến bình phương."
                "\\\\\n"
                r"Vậy phương trình của %s là $%s$." % (loai, bang[loai]))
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
        debai = (r"Lập phương trình chính tắc của elip có độ dài trục lớn "
                 r"bằng $%d$ và độ dài trục nhỏ bằng $%d$."
                 % (2 * a, 2 * b))
        giai = (r"Elip chính tắc $\dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} = 1$ "
                r"có trục lớn dài $2a$ và trục nhỏ dài $2b$ (với $a > b > 0$)."
                "\\\\\n"
                r"$2a = %d \Rightarrow a = %d$; $2b = %d \Rightarrow b = %d$."
                % (2 * a, a, 2 * b, b) +
                "\\\\\n"
                r"Vậy phương trình là "
                r"$\dfrac{x^2}{%d} + \dfrac{y^2}{%d} = 1$."
                % (a * a, b * b) +
                "\\\\\n"
                r"Chú ý mẫu số là $a^2$ và $b^2$ chứ không phải $a$ và $b$.")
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
            ten = "tiêu cự $F_1F_2$"
            tinh = (r"$c^2 = a^2 - b^2 = %d - %d = %d \Rightarrow c = %d$."
                    % (a * a, b * b, c * c, c) +
                    "\\\\\n"
                    r"Tiêu cự $F_1F_2 = 2c = %d$." % (2 * c))
        elif hoi == "truc_lon":
            kq = 2 * a
            ten = "độ dài trục lớn"
            tinh = (r"$a^2 = %d \Rightarrow a = %d$, nên trục lớn dài "
                    r"$2a = %d$." % (a * a, a, 2 * a))
        else:
            kq = 2 * b
            ten = "độ dài trục nhỏ"
            tinh = (r"$b^2 = %d \Rightarrow b = %d$, nên trục nhỏ dài "
                    r"$2b = %d$." % (b * b, b, 2 * b))
        debai = (r"Cho elip $\left(E\right): "
                 r"\dfrac{x^2}{%d} + \dfrac{y^2}{%d} = 1$. Tính %s."
                 % (a * a, b * b, ten))
        giai = (r"Elip chính tắc có $a^2 = %d$, $b^2 = %d$ với $a > b > 0$."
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
        debai = (r"Lập phương trình chính tắc của hypebol có độ dài trục "
                 r"thực bằng $%d$ và tiêu cự bằng $%d$." % (2 * a, 2 * c))
        giai = (r"Hypebol chính tắc $\dfrac{x^2}{a^2} - \dfrac{y^2}{b^2} = 1$ "
                r"có trục thực dài $2a$, tiêu cự $2c$ và $c^2 = a^2 + b^2$."
                "\\\\\n"
                r"$2a = %d \Rightarrow a = %d$; $2c = %d \Rightarrow c = %d$."
                % (2 * a, a, 2 * c, c) +
                "\\\\\n"
                r"$b^2 = c^2 - a^2 = %d - %d = %d$."
                % (c * c, a * a, b * b) +
                "\\\\\n"
                r"Vậy phương trình là "
                r"$\dfrac{x^2}{%d} - \dfrac{y^2}{%d} = 1$."
                % (a * a, b * b) +
                "\\\\\n"
                r"Chú ý với hypebol thì $c^2 = a^2 + b^2$ (khác elip, nơi "
                r"$c^2 = a^2 - b^2$).")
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
        debai = (r"Lập phương trình chính tắc của parabol có tiêu điểm "
                 r"$F\left(%s;\ 0\right)$." % _xx7(p / 2.0))
        giai = (r"Parabol chính tắc $y^2 = 2px$ (với $p > 0$) có tiêu điểm "
                r"$F\left(\dfrac{p}{2};\ 0\right)$ và đường chuẩn "
                r"$x = -\dfrac{p}{2}$."
                "\\\\\n"
                r"$\dfrac{p}{2} = %s \Rightarrow p = %d$."
                % (_xx7(p / 2.0), p) +
                "\\\\\n"
                r"Vậy phương trình là $y^2 = 2\cdot %d\cdot x = %s$."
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
        debai = (r"Mặt cắt của một chảo ăng-ten có dạng "
                 r"parabol với phương trình $y^2 = %dx$ (đơn vị: xăng-ti-mét) "
                 r"trong hệ trục đã chọn. Bộ thu tín hiệu được đặt tại tiêu "
                 r"điểm của parabol. Hỏi bộ thu cách đỉnh chảo bao nhiêu?"
                 % (2 * p))
        giai = (r"Parabol chính tắc $y^2 = 2px$ có đỉnh tại gốc toạ độ $O$ "
                r"và tiêu điểm $F\left(\dfrac{p}{2};\ 0\right)$."
                "\\\\\n"
                r"So sánh $y^2 = %dx$ với $y^2 = 2px$ được $2p = %d$, nên "
                r"$p = %d$." % (2 * p, 2 * p, p) +
                "\\\\\n"
                r"Khoảng cách từ tiêu điểm tới đỉnh là "
                r"$\dfrac{p}{2} = %s$ (cm)." % _xx7(tieu) +
                "\\\\\n"
                r"Đây chính là lí do chảo ăng-ten có dạng parabol: mọi tia "
                r"song song với trục sau khi phản xạ đều đi qua tiêu điểm, "
                r"nên tín hiệu tụ hết về bộ thu.")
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
        debai = (r"Một mảnh vườn hình elip có độ dài trục lớn bằng $%d$ m và "
                 r"độ dài trục nhỏ bằng $%d$ m. Chọn hệ trục toạ độ $Oxy$ "
                 r"với gốc tại tâm mảnh vườn, trục $Ox$ dọc theo trục lớn."
                 % (2 * a, 2 * b))

        hoi_a = r"Viết phương trình chính tắc của elip."
        giai_a = (r"Trục lớn $2a = %d \Rightarrow a = %d$; trục nhỏ "
                  r"$2b = %d \Rightarrow b = %d$." % (2 * a, a, 2 * b, b) +
                  "\\\\\n"
                  r"$\left(E\right): \dfrac{x^2}{%d} + \dfrac{y^2}{%d} = 1$."
                  % (a * a, b * b))

        hoi_b = r"Tính tiêu cự của elip."
        giai_b = (r"$c^2 = a^2 - b^2 = %d - %d = %d \Rightarrow c = %d$."
                  % (a * a, b * b, c * c, c) +
                  "\\\\\n"
                  r"Tiêu cự $F_1F_2 = 2c = %d$ (m)." % (2 * c))

        hoi_c = (r"Để vạch đường biên của mảnh vườn, người ta đóng hai cọc tại hai tiêu điểm, "
                 r"quàng một vòng dây kín qua hai cọc rồi dùng một que nhọn kéo căng dây và "
                 r"vạch trên mặt đất. Tính chiều dài của vòng dây.")
        giai_c = (r"Với mọi điểm $M$ trên elip, tổng khoảng cách tới hai "
                  r"tiêu điểm luôn bằng $2a$:"
                  "\\\\\n"
                  r"$MF_1 + MF_2 = 2a = %d$ (m)." % (2 * a) +
                  "\\\\\n"
                  r"Sợi dây gồm hai đoạn $MF_1$, $MF_2$ và đoạn nối hai cọc "
                  r"$F_1F_2 = %d$ m, nên dài" % (2 * c) +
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
        debai = (r"Trên bản đồ đặt trong mặt phẳng toạ độ $Oxy$ (đơn vị: "
                 r"ki-lô-mét), một con đường thẳng có phương trình $%s$ và "
                 r"một trạm cứu hộ đặt tại điểm $A%s$. Tính khoảng cách "
                 r"ngắn nhất từ trạm cứu hộ tới con đường."
                 % (_pt_duong_thang(a, b, c), _toado7(x0, y0)))
        giai = (r"Khoảng cách ngắn nhất từ một điểm tới một đường thẳng "
                r"chính là khoảng cách theo phương vuông góc:"
                "\\\\\n"
                r"$d\left(A;\ \Delta\right) = "
                r"\dfrac{\left|ax_0 + by_0 + c\right|}{\sqrt{a^2 + b^2}}$."
                "\\\\\n"
                r"$= \dfrac{\left|%s + %s %s %d\right|}"
                r"{\sqrt{%s^2 + %s^2}} = \dfrac{%d}{%d} = %s$ (km)."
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

        debai = (r"Trên bản đồ đặt trong mặt phẳng toạ độ $Oxy$ (đơn vị: "
                 r"ki-lô-mét), một con đường thẳng có phương trình "
                 r"$\Delta: %s$ và một trạm phát sóng đặt tại $A%s$."
                 % (_pt_duong_thang(a, b, c), _toado7(x0, y0)))

        hoi_a = r"Tính khoảng cách từ trạm $A$ tới con đường $\Delta$."
        giai_a = (r"$d\left(A;\ \Delta\right) = "
                  r"\dfrac{\left|%s + %s %s %d\right|}"
                  r"{\sqrt{%s^2 + %s^2}} = \dfrac{%d}{%d} = %s$ (km)."
                  % (_tich7(a, x0), _tich7(b, y0),
                     "+" if c >= 0 else "-", abs(c), _so7(a), _so7(b),
                     tu, n, _xx7(d)))

        hoi_b = (r"Lập phương trình đường thẳng đi qua $A$ và vuông góc với "
                 r"$\Delta$.")
        giai_b = (r"$\Delta$ có vectơ pháp tuyến $%s$, nên đường thẳng "
                  r"vuông góc với $\Delta$ nhận $%s$ làm \textbf{vectơ pháp "
                  r"tuyến} (quay vectơ kia đi $90^{\circ}$)."
                  % (_toado7(a, b), _toado7(a2, b2)) +
                  "\\\\\n"
                  r"Đường thẳng qua $A%s$: $%s$."
                  % (_toado7(x0, y0), _pt_duong_thang(a2, b2, c2)))

        hoi_c = (r"Viết phương trình đường tròn tâm $A$, tiếp xúc với con "
                 r"đường $\Delta$.")
        giai_c = (r"Đường tròn tiếp xúc với $\Delta$ nên bán kính bằng đúng "
                  r"khoảng cách từ tâm tới $\Delta$: $R = %s$ km." % _xx7(R) +
                  "\\\\\n"
                  r"Phương trình: $%s$." % pt_tron)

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
    return "{\\True " + phat_bieu + "}", "Đúng. " + giai


def _sg7(phat_bieu, giai):
    return "{" + phat_bieu + "}", "Sai. " + giai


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
    ket = mot_cach(r" || Xét tính đúng, sai của mỗi phát biểu sau. || Mỗi phát biểu sau đây đúng hay sai? || Hãy cho biết mỗi phát biểu sau đúng hay sai. || Trong các phát biểu sau, phát biểu nào đúng, phát biểu nào sai?")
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
    ya = ([_dg7(r"Đường thẳng $\Delta$ có một vectơ pháp tuyến là $\overrightarrow{n} = %s$" % _toado7(a, b),
                r"Hệ số của $x$, $y$ là toạ độ của một vectơ pháp tuyến."),
           _dg7(r"Đường thẳng $\Delta$ có một vectơ chỉ phương là $\overrightarrow{u} = %s$" % _toado7(-b, a),
                r"$\overrightarrow{u}$ vuông góc với vectơ pháp tuyến $%s$." % _toado7(a, b)),
           _dg7(r"Điểm $P%s$ thuộc đường thẳng $\Delta$" % _toado7(*P), r"$%s = 0$." % _the7(a, b, c, *P)),
           _dg7(r"Điểm $A$ không thuộc đường thẳng $\Delta$", r"$%s = %d \ne 0$." % (_the7(a, b, c, x0, y0), tu))],
          [_sg7(_ml(1, r"Đường thẳng $\Delta$ có một vectơ pháp tuyến là $\overrightarrow{n} = %s$" % _toado7(-b, a)),
                r"Đó là một vectơ chỉ phương; một vectơ pháp tuyến là $%s$." % _toado7(a, b)),
           _sg7(_ml(1, r"Đường thẳng $\Delta$ có một vectơ chỉ phương là $\overrightarrow{u} = %s$" % _toado7(a, b)),
                r"Đó là một vectơ pháp tuyến; một vectơ chỉ phương là $%s$." % _toado7(-b, a)),
           _sg7(_ml(5, r"Điểm $P%s$ thuộc đường thẳng $\Delta$" % _toado7(*Q)), r"$%s = %d \ne 0$." % (_the7(a, b, c, *Q), a)),
           _sg7(_ml(5, r"Điểm $A$ thuộc đường thẳng $\Delta$"), r"$%s = %d \ne 0$." % (_the7(a, b, c, x0, y0), tu))])
    k = random.choice([-3, -2, 2, 3])
    yb = ([_dg7(r"Đường thẳng đi qua $A$ và song song với $\Delta$ có phương trình $%s$" % _pt_duong_thang(a, b, m),
                r"Đường thẳng cần tìm có dạng $%s + m = 0$; thay toạ độ $A$ được $m = %d$." % (_pt_duong_thang(a, b, 0)[:-4], m)),
           _dg7(r"Đường thẳng đi qua $A$ và vuông góc với $\Delta$ có phương trình $%s$" % _pt_duong_thang(*vg),
                r"Đường thẳng này nhận $%s$ làm vectơ pháp tuyến và đi qua $A$." % _toado7(vg[0], vg[1])),
           _dg7(r"Đường thẳng $%s$ song song với $\Delta$" % _pt_duong_thang(k * a, k * b, k * c + 1),
                r"Hai vectơ pháp tuyến cùng phương và hai phương trình không tỉ lệ."),
           _dg7(r"Đường thẳng $%s$ vuông góc với $\Delta$" % _pt_duong_thang(b, -a, k),
                r"Tích vô hướng của hai vectơ pháp tuyến: $%s %s = 0$." % (_tich7(a, b), _cong_tich7(b, -a)))],
          [_sg7(_ml(7, r"Đường thẳng đi qua $A$ và song song với $\Delta$ có phương trình $%s$" % _pt_duong_thang(a, b, m + 1)),
                r"Thay toạ độ $A$ vào vế trái được $1 \ne 0$; phương trình đúng là $%s$." % _pt_duong_thang(a, b, m)),
           _sg7(_ml(1, r"Đường thẳng đi qua $A$ và vuông góc với $\Delta$ có phương trình $%s$" % _pt_duong_thang(a, b, m)),
                r"Đường thẳng đó song song với $\Delta$; đường thẳng vuông góc là $%s$." % _pt_duong_thang(*vg)),
           _sg7(_ml(2, r"Đường thẳng $%s$ song song với $\Delta$" % _pt_duong_thang(k * a, k * b, k * c)),
                r"Hai phương trình tỉ lệ với nhau nên hai đường thẳng trùng nhau."),
           _sg7(_ml(3, r"Đường thẳng $%s$ vuông góc với $\Delta$" % _pt_duong_thang(b, a, k)),
                r"Tích vô hướng của hai vectơ pháp tuyến bằng $%d \ne 0$." % (2 * a * b))])
    ds2 = _xx7(2 * d)
    c5 = c - tu                                  # đường thẳng song song qua A
    yc = ([_dg7(r"Khoảng cách từ $A$ đến $\Delta$ bằng $%s$" % ds, r"$d\left(A;\ \Delta\right) = \dfrac{\left|%d\right|}{%d} = %s$." % (tu, n, ds)),
           _dg7(r"Đường tròn tâm $A$ tiếp xúc với $\Delta$ có bán kính bằng $%s$" % ds,
                r"Bán kính bằng khoảng cách từ $A$ đến $\Delta$: $\dfrac{\left|%d\right|}{%d} = %s$." % (tu, n, ds)),
           _dg7(r"Khoảng cách giữa $\Delta$ và đường thẳng $%s$ bằng $%s$" % (_pt_duong_thang(a, b, c5), ds),
                r"Hai đường thẳng song song, đường thẳng thứ hai đi qua $A$ nên khoảng cách bằng $d\left(A;\ \Delta\right) = %s$." % ds)],
          [_sg7(_ml(1, r"Khoảng cách từ $A$ đến $\Delta$ bằng $%d$" % abs(tu)), r"Còn phải chia cho $\sqrt{a^2 + b^2} = %d$: khoảng cách bằng $%s$." % (n, ds)),
           _sg7(_ml(7, r"Đường tròn tâm $A$ tiếp xúc với $\Delta$ có bán kính bằng $%s$" % ds2), r"Bán kính bằng khoảng cách từ $A$ đến $\Delta$, tức là $%s$." % ds),
           _sg7(_ml(1, r"Khoảng cách giữa $\Delta$ và đường thẳng $%s$ bằng $%d$" % (_pt_duong_thang(a, b, c5), abs(tu))),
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
    giai_h = r"Hình chiếu $H$ là giao điểm của $\Delta$ và đường thẳng qua $A$ vuông góc với $\Delta$: $H%s$." % H
    yd = ([_dg7(r"Hình chiếu vuông góc của $A$ trên $\Delta$ là $H%s$" % H, giai_h),
           _dg7(r"Điểm đối xứng với $A$ qua $\Delta$ là $A'%s$" % A2, giai_h + r" $H$ là trung điểm của $AA'$ nên $A'%s$." % A2),
           _dg7(r"Có đúng hai điểm thuộc trục $Ox$ cách $\Delta$ một khoảng bằng $%d$" % r,
                r"Điểm $\left(x;\ 0\right)$ thoả mãn $\dfrac{\left|%s %s %d\right|}{%d} = %d$; phương trình này có đúng hai nghiệm."
                % (_don_thuc7(a, "x"), "+" if c > 0 else "-", abs(c), n, r))],
          [_sg7(_ml(80, r"Hình chiếu vuông góc của $A$ trên $\Delta$ là $H%s$" % Hs), r"Điểm đó không thuộc $\Delta$. " + giai_h),
           _sg7(_ml(8, r"Điểm đối xứng với $A$ qua $\Delta$ là $A'%s$" % H), r"Đó là hình chiếu của $A$ trên $\Delta$; điểm đối xứng là $A'%s$." % A2),
           _sg7(_ml(9, r"Có đúng một điểm thuộc trục $Ox$ cách $\Delta$ một khoảng bằng $%d$" % r),
                r"Phương trình $\dfrac{\left|%s %s %d\right|}{%d} = %d$ có hai nghiệm nên có hai điểm."
                % (_don_thuc7(a, "x"), "+" if c > 0 else "-", abs(c), n, r))])
    # THÊM 29/12/2026 (cô Lan: mỗi ý nên có nhiều hơn 3 phát biểu đúng, 3 phát biểu sai)
    kd = random.choice([q for q in range(1, 6) if q * n != abs(tu)])
    _nd7(ya,
          mot_cach(r"Vectơ $%s$ cùng phương với một vectơ pháp tuyến của $\Delta$ || Một vectơ pháp tuyến khác của $\Delta$ là $%s$") % (_toado7(2 * a, 2 * b),),
          [_ml(2, mot_cach(r"Vectơ $%s$ cùng phương với một vectơ pháp tuyến của $\Delta$ || Một vectơ pháp tuyến khác của $\Delta$ là $%s$") % (_toado7(2 * b, 2 * a),))] if list(map(str, (_toado7(2 * b, 2 * a),))) != list(map(str, (_toado7(2 * a, 2 * b),))) else [],
          r"Mọi vectơ pháp tuyến của $\Delta$ đều cùng phương với $%s$." % (_toado7(a, b),))
    _nd7(ya,
          mot_cach(r"Đường thẳng $\Delta$ không đi qua gốc toạ độ $O$ || Gốc toạ độ $O$ nằm ngoài đường thẳng $\Delta$"),
          [_ml(5, mot_cach(r"Đường thẳng $\Delta$ đi qua gốc toạ độ $O$ || Gốc toạ độ $O$ nằm trên đường thẳng $\Delta$"))],
          r"Thay $x = 0$, $y = 0$ vào vế trái được $%d \ne 0$." % (c,))
    _nd7(ya,
          mot_cach(r"Phương trình đã cho của $\Delta$ là phương trình tổng quát || Đường thẳng $\Delta$ được cho bởi phương trình tổng quát"),
          [_ml(4, mot_cach(r"Phương trình đã cho của $\Delta$ là phương trình tham số || Đường thẳng $\Delta$ được cho bởi phương trình tham số"))],
          r"Phương trình có dạng $ax + by + c = 0$ với $a = %d$, $b = %d$." % (a, b,))
    _nd7(yb,
          mot_cach(r"Đường thẳng $\Delta$ có hệ số góc bằng $%s$ || Hệ số góc của đường thẳng $\Delta$ là $%s$") % (_ps7x(-a, b),),
          [_ml(1, mot_cach(r"Đường thẳng $\Delta$ có hệ số góc bằng $%s$ || Hệ số góc của đường thẳng $\Delta$ là $%s$") % (_ps7x(a, b),))] if list(map(str, (_ps7x(a, b),))) != list(map(str, (_ps7x(-a, b),))) else [],
          r"Đưa phương trình về dạng $y = kx + m$ được $k = -\dfrac{a}{b} = %s$." % (_ps7x(-a, b),))
    _nd7(yb,
          mot_cach(r"Đường thẳng $%s$ cắt $\Delta$ || Hai đường thẳng $%s$ và $\Delta$ có đúng một điểm chung") % (_pt_duong_thang(a, -b, k),),
          [_ml(2, mot_cach(r"Đường thẳng $%s$ cắt $\Delta$ || Hai đường thẳng $%s$ và $\Delta$ có đúng một điểm chung") % (_pt_duong_thang(k * a, k * b, k * c + 1),))] if list(map(str, (_pt_duong_thang(k * a, k * b, k * c + 1),))) != list(map(str, (_pt_duong_thang(a, -b, k),))) else [],
          r"Hai đường thẳng cắt nhau khi hai vectơ pháp tuyến không cùng phương; $\Delta$ có vectơ pháp tuyến $%s$." % (_toado7(a, b),))
    _nd7(yc,
          mot_cach(r"Khoảng cách từ gốc toạ độ $O$ đến $\Delta$ bằng $%s$ || Đường thẳng $\Delta$ cách gốc toạ độ $O$ một khoảng bằng $%s$") % (_xx7(abs(c) / float(n)),),
          [_ml(1, mot_cach(r"Khoảng cách từ gốc toạ độ $O$ đến $\Delta$ bằng $%s$ || Đường thẳng $\Delta$ cách gốc toạ độ $O$ một khoảng bằng $%s$") % (_xx7(abs(c)),))] if list(map(str, (_xx7(abs(c)),))) != list(map(str, (_xx7(abs(c) / float(n)),))) else [],
          r"$d\left(O;\ \Delta\right) = \dfrac{\left|%d\right|}{%d} = %s$." % (c, n, _xx7(abs(c) / float(n)),))
    _nd7(yc,
          mot_cach(r"Tam giác tạo bởi $\Delta$ và hai trục toạ độ có diện tích bằng $%s$ || Đường thẳng $\Delta$ cùng hai trục toạ độ tạo thành một tam giác có diện tích $%s$") % (_ps7x(c * c, 2 * abs(a * b)),),
          [_ml(6, mot_cach(r"Tam giác tạo bởi $\Delta$ và hai trục toạ độ có diện tích bằng $%s$ || Đường thẳng $\Delta$ cùng hai trục toạ độ tạo thành một tam giác có diện tích $%s$") % (_ps7x(c * c, abs(a * b)),))] if list(map(str, (_ps7x(c * c, abs(a * b)),))) != list(map(str, (_ps7x(c * c, 2 * abs(a * b)),))) else [],
          r"$\Delta$ cắt hai trục tại các điểm cách $O$ lần lượt $%s$ và $%s$ nên diện tích bằng $\dfrac{1}{2}\cdot %s\cdot %s = %s$." % ((_ps7x(abs(c), a), _ps7x(abs(c), abs(b))) * 2 + (_ps7x(c * c, 2 * abs(a * b)),)))
    _nd7(yc,
          mot_cach(r"Côsin của góc giữa $\Delta$ và trục $Ox$ bằng $%s$ || Góc giữa $\Delta$ và trục $Ox$ có côsin bằng $%s$") % (_xx7(abs(b) / float(n)),),
          [_ml(2, mot_cach(r"Côsin của góc giữa $\Delta$ và trục $Ox$ bằng $%s$ || Góc giữa $\Delta$ và trục $Ox$ có côsin bằng $%s$") % (_xx7(abs(a) / float(n)),))] if list(map(str, (_xx7(abs(a) / float(n)),))) != list(map(str, (_xx7(abs(b) / float(n)),))) else [],
          r"$\Delta$ có vectơ chỉ phương $%s$, trục $Ox$ có vectơ chỉ phương $\left(1;\ 0\right)$ nên côsin bằng $\dfrac{%d}{%d} = %s$." % (_toado7(-b, a), abs(b), n, _xx7(abs(b) / float(n)),))
    _nd7(yd,
          mot_cach(r"Đường thẳng đối xứng với $\Delta$ qua điểm $A$ có phương trình $%s$ || Phép lấy đối xứng qua $A$ biến $\Delta$ thành đường thẳng $%s$") % (_pt_duong_thang(a, b, c - 2 * tu),),
          [_ml(8, mot_cach(r"Đường thẳng đối xứng với $\Delta$ qua điểm $A$ có phương trình $%s$ || Phép lấy đối xứng qua $A$ biến $\Delta$ thành đường thẳng $%s$") % (_pt_duong_thang(a, b, c - tu),))] if list(map(str, (_pt_duong_thang(a, b, c - tu),))) != list(map(str, (_pt_duong_thang(a, b, c - 2 * tu),))) else [],
          r"Đường thẳng cần tìm song song với $\Delta$, cách $A$ một khoảng bằng $d\left(A;\ \Delta\right)$ và khác $\Delta$: $%s$." % (_pt_duong_thang(a, b, c - 2 * tu),))
    _nd7(yd,
          mot_cach(r"Có đúng hai đường thẳng song song với $\Delta$ và cách $A$ một khoảng bằng $%d$ || Số đường thẳng song song với $\Delta$ và cách $A$ một khoảng bằng $%d$ là hai") % (kd,),
          [_ml(9, mot_cach(r"Có đúng một đường thẳng song song với $\Delta$ và cách $A$ một khoảng bằng $%d$ || Chỉ có một đường thẳng song song với $\Delta$ và cách $A$ một khoảng bằng $%d$") % (kd,))],
          r"Đường thẳng $%s + m = 0$ cách $A$ một khoảng bằng $%d$ khi $\left|%s m\right| = %d$; có hai giá trị $m$ và không giá trị nào cho $\Delta$." % (_pt_duong_thang(a, b, 0)[:-4], kd, '' if tu == c else '%d +' % (tu - c), kd * n,))
    _nd7(yd,
          mot_cach(r"Điểm $M$ thuộc $\Delta$ sao cho $AM$ ngắn nhất có hoành độ bằng $%s$ || Khi $M$ di chuyển trên $\Delta$, độ dài $AM$ nhỏ nhất nếu hoành độ của $M$ bằng $%s$") % (f(hx),),
          [_ml(80, mot_cach(r"Điểm $M$ thuộc $\Delta$ sao cho $AM$ ngắn nhất có hoành độ bằng $%s$ || Khi $M$ di chuyển trên $\Delta$, độ dài $AM$ nhỏ nhất nếu hoành độ của $M$ bằng $%s$") % (f(x0 - a * t),))] if list(map(str, (f(x0 - a * t),))) != list(map(str, (f(hx),))) else [],
          r"$AM$ ngắn nhất khi $M$ trùng với hình chiếu $H%s$ của $A$ trên $\Delta$." % (H,))
    return r"Trong mặt phẳng toạ độ $Oxy$, cho đường thẳng $\Delta: %s$ và điểm $A%s$." % (D, _toado7(x0, y0)), [ya, yb, yc, yd]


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
    vt = "trong" if gt > 0 else "ngoài"
    if gt == 0:
        return None
    ya = ([_dg7(r"Đường tròn $\left(C\right)$ có tâm $I%s$ và bán kính $R = %d$" % (I, R), r"$R^2 = %d$ nên $R = %d$." % (R * R, R)),
           _dg7(r"Điểm $M%s$ thuộc đường tròn $\left(C\right)$" % _toado7(*M), r"$%s^2 + %s^2 = %d = R^2$." % (_so7(u), _so7(v), R * R)),
           _dg7(r"Đường tròn $\left(C\right)$ có đường kính bằng $%d$" % (2 * R), r"$R = %d$ nên đường kính bằng $2R = %d$." % (R, 2 * R))],
          [_sg7(_ml(1, r"Đường tròn $\left(C\right)$ có tâm $I%s$ và bán kính $R = %d$" % (_toado7(-p, -q), R)), r"Tâm là $I%s$." % I),
           _sg7(_ml(2, r"Đường tròn $\left(C\right)$ có tâm $I%s$ và bán kính $R = %d$" % (I, R * R)), r"$R^2 = %d$ nên $R = %d$." % (R * R, R)),
           _sg7(_ml(9, r"Điểm $M%s$ thuộc đường tròn $\left(C\right)$" % _toado7(M[0] + 1, M[1])), r"$IM^2 = %d \ne %d = R^2$." % ((u + 1) ** 2 + v * v, R * R)),
           _sg7(_ml(7, r"Đường tròn $\left(C\right)$ có đường kính bằng $%d$" % R), r"$%d$ là bán kính; đường kính bằng $%d$." % (R, 2 * R))])
    dt = _dt7
    yb = ([_dg7(r"Elip $\left(E\right)$ có tiêu cự bằng $%d$" % (2 * c), r"$c^2 = %d - %d = %d$ nên $c = %d$ và $2c = %d$." % (A * A, B * B, c * c, c, 2 * c)),
           _dg7(r"Elip $\left(E\right)$ có độ dài trục lớn bằng $%d$" % (2 * A), r"$a = %d$ nên $2a = %d$." % (A, 2 * A)),
           _dg7(r"Với mọi điểm $N$ thuộc $\left(E\right)$, tổng khoảng cách từ $N$ đến hai tiêu điểm bằng $%d$" % (2 * A), r"Tổng đó bằng $2a = %d$." % (2 * A)),
           _dg7(r"Elip $\left(E\right)$ có một tiêu điểm là $F%s$" % _toado7(c, 0), r"$c^2 = %d - %d = %d$ nên $c = %d$." % (A * A, B * B, c * c, c))],
          [_sg7(_ml(7, r"Elip $\left(E\right)$ có tiêu cự bằng $%d$" % c), r"$c = %d$ nên tiêu cự bằng $2c = %d$." % (c, 2 * c)),
           _sg7(_ml(7, r"Elip $\left(E\right)$ có độ dài trục lớn bằng $%d$" % A), r"$a = %d$ nên độ dài trục lớn bằng $2a = %d$." % (A, 2 * A)),
           _sg7(_ml(5, r"Với mọi điểm $N$ thuộc $\left(E\right)$, tổng khoảng cách từ $N$ đến hai tiêu điểm bằng $%d$" % (2 * B)), r"Tổng đó bằng $2a = %d$." % (2 * A)),
           _sg7(_ml(9, r"Elip $\left(E\right)$ có một tiêu điểm là $F%s$" % _toado7(0, c)), r"Hai tiêu điểm của $\left(E\right)$ thuộc trục $Ox$: $F%s$ và $F%s$."
                % (_toado7(-c, 0), _toado7(c, 0)))])
    yc = ([_dg7(r"Tiếp tuyến của $\left(C\right)$ tại điểm $M%s$ có phương trình %s" % (_toado7(*M), dt(*tt)),
                r"Tiếp tuyến nhận $\overrightarrow{IM} = %s$ làm vectơ pháp tuyến và đi qua $M$." % _toado7(u, v)),
           _dg7(r"Đường thẳng %s tiếp xúc với đường tròn $\left(C\right)$" % dt(*tt),
                r"Khoảng cách từ $I$ đến đường thẳng đó bằng $\dfrac{%d}{%s} = %d = R$." % (abs(tt[0] * p + tt[1] * q + tt[2]), _can7(tt[0] ** 2 + tt[1] ** 2), R)),
           _dg7(r"Gốc toạ độ $O$ nằm bên %s đường tròn $\left(C\right)$" % vt, r"$IO^2 = %d$ và $R^2 = %d$." % (p * p + q * q, R * R))],
          [_sg7(_ml(1, r"Tiếp tuyến của $\left(C\right)$ tại điểm $M%s$ có phương trình %s" % (_toado7(*M), dt(*im))),
                r"Đó là phương trình của đường thẳng $IM$; tiếp tuyến là %s." % dt(*tt)),
           _sg7(_ml(1, r"Đường thẳng %s tiếp xúc với đường tròn $\left(C\right)$" % dt(*im)), r"Đường thẳng đó đi qua tâm $I$ nên cắt đường tròn tại hai điểm."),
           _sg7(_ml(5, r"Gốc toạ độ $O$ nằm bên %s đường tròn $\left(C\right)$" % ("ngoài" if gt > 0 else "trong")),
                r"$IO^2 = %d$ và $R^2 = %d$ nên $O$ nằm bên %s đường tròn." % (p * p + q * q, R * R, vt))])
    k2 = R * R - q * q
    ngang = [t for t in range(-40, 41) if abs(t - q) < R]
    yd = ([_dg7(r"Đường tròn $\left(C\right)$ cắt trục hoành tại hai điểm phân biệt", r"$d\left(I;\ Ox\right) = %d < R = %d$." % (abs(q), R)),
           _dg7(r"Trục hoành cắt đường tròn $\left(C\right)$ theo một dây cung có độ dài bằng $%s$" % _can7(4 * k2),
                r"$d\left(I;\ Ox\right) = %d$, dây cung dài $2\sqrt{%d - %d} = %s$." % (abs(q), R * R, q * q, _can7(4 * k2))),
           _dg7(r"Có đúng $%d$ giá trị nguyên của $m$ để đường thẳng $y = m$ cắt $\left(C\right)$ tại hai điểm phân biệt" % len(ngang),
                r"Điều kiện: $\left|m %s %d\right| < %d \Leftrightarrow %d < m < %d$." % ("-" if q > 0 else "+", abs(q), R, q - R, q + R))],
          [_sg7(_ml(6, r"Đường tròn $\left(C\right)$ không có điểm chung với trục hoành"), r"$d\left(I;\ Ox\right) = %d < R = %d$ nên có hai điểm chung." % (abs(q), R)),
           _sg7(_ml(4, r"Trục hoành cắt đường tròn $\left(C\right)$ theo một dây cung có độ dài bằng $%s$" % _can7(k2)),
                r"Đó là độ dài nửa dây cung; dây cung dài $%s$." % _can7(4 * k2)),
           _sg7(_ml(8, r"Có đúng $%d$ giá trị nguyên của $m$ để đường thẳng $y = m$ cắt $\left(C\right)$ tại hai điểm phân biệt" % (len(ngang) + 2)),
                r"Hai giá trị $m = %d$ và $m = %d$ ứng với tiếp tuyến nên phải loại; còn $%d$ giá trị." % (q - R, q + R, len(ngang)))])
    # THÊM 29/12/2026 (cô Lan: mỗi ý nên có nhiều hơn 3 phát biểu đúng, 3 phát biểu sai)
    oi = p * p + q * q
    oxa = "%d" % (math.isqrt(oi) + R) if math.isqrt(oi) ** 2 == oi else r"\sqrt{%d} + %d" % (oi, R)
    _nd7(ya,
          mot_cach(r"Khoảng cách từ điểm $M%s$ đến tâm của $\left(C\right)$ bằng $%d$ || Điểm $M%s$ cách tâm của $\left(C\right)$ một khoảng bằng $%d$") % (_toado7(*M), R,),
          [_ml(2, mot_cach(r"Khoảng cách từ điểm $M%s$ đến tâm của $\left(C\right)$ bằng $%d$ || Điểm $M%s$ cách tâm của $\left(C\right)$ một khoảng bằng $%d$") % (_toado7(*M), R * R,))] if list(map(str, (_toado7(*M), R * R,))) != list(map(str, (_toado7(*M), R,))) else [],
          r"$IM = \sqrt{%s^2 + %s^2} = %d$." % (_so7(u), _so7(v), R,))
    _nd7(ya,
          mot_cach(r"Dạng khai triển của phương trình đường tròn $\left(C\right)$ là $%s$ || Khai triển phương trình của $\left(C\right)$ ta được $%s$") % (_tron_khai_trien(p, q, -gt),),
          [_ml(1, mot_cach(r"Dạng khai triển của phương trình đường tròn $\left(C\right)$ là $%s$ || Khai triển phương trình của $\left(C\right)$ ta được $%s$") % (_tron_khai_trien(-p, -q, -gt),))] if list(map(str, (_tron_khai_trien(-p, -q, -gt),))) != list(map(str, (_tron_khai_trien(p, q, -gt),))) else [],
          r"Khai triển các bình phương rồi chuyển $%d$ sang vế trái được $%s$." % (R * R, _tron_khai_trien(p, q, -gt),))
    _nd7(ya,
          mot_cach(r"Tâm của đường tròn $\left(C\right)$ có tung độ bằng $%d$ || Tung độ của tâm đường tròn $\left(C\right)$ là $%d$") % (q,),
          [_ml(1, mot_cach(r"Tâm của đường tròn $\left(C\right)$ có tung độ bằng $%d$ || Tung độ của tâm đường tròn $\left(C\right)$ là $%d$") % (-q,))] if list(map(str, (-q,))) != list(map(str, (q,))) else [],
          r"Tâm là $I%s$." % (I,))
    _nd7(yb,
          mot_cach(r"Độ dài trục nhỏ của elip $\left(E\right)$ bằng $%d$ || Elip $\left(E\right)$ có trục nhỏ dài $%d$") % (2 * B,),
          [_ml(7, mot_cach(r"Độ dài trục nhỏ của elip $\left(E\right)$ bằng $%d$ || Elip $\left(E\right)$ có trục nhỏ dài $%d$") % (B,))] if list(map(str, (B,))) != list(map(str, (2 * B,))) else [],
          r"$b = %d$ nên độ dài trục nhỏ bằng $2b = %d$." % (B, 2 * B,))
    _nd7(yb,
          mot_cach(r"Elip $\left(E\right)$ đi qua điểm $%s$ || Điểm $%s$ nằm trên elip $\left(E\right)$") % (_toado7(-A, 0),),
          [_ml(10, mot_cach(r"Elip $\left(E\right)$ đi qua điểm $%s$ || Điểm $%s$ nằm trên elip $\left(E\right)$") % (_toado7(-B, 0),))] if list(map(str, (_toado7(-B, 0),))) != list(map(str, (_toado7(-A, 0),))) else [],
          r"$\left(E\right)$ cắt trục $Ox$ tại $%s$ và $%s$." % (_toado7(-A, 0), _toado7(A, 0),))
    _nd7(yc,
          mot_cach(r"Nếu $MN$ là đường kính của $\left(C\right)$ với $M%s$ thì $N%s$ || Đường kính của $\left(C\right)$ đi qua $M%s$ có đầu mút còn lại là $N%s$") % (_toado7(*M), _toado7(p - u, q - v),),
          [_ml(7, mot_cach(r"Nếu $MN$ là đường kính của $\left(C\right)$ với $M%s$ thì $N%s$ || Đường kính của $\left(C\right)$ đi qua $M%s$ có đầu mút còn lại là $N%s$") % (_toado7(*M), _toado7(p + 2 * u, q + 2 * v),))] if list(map(str, (_toado7(*M), _toado7(p + 2 * u, q + 2 * v),))) != list(map(str, (_toado7(*M), _toado7(p - u, q - v),))) else [],
          r"Tâm $I%s$ là trung điểm của $MN$ nên $N%s$." % (I, _toado7(p - u, q - v),))
    _nd7(yc,
          mot_cach(r"Đường thẳng $y = %d$ là một tiếp tuyến của đường tròn $\left(C\right)$ || Đường tròn $\left(C\right)$ và đường thẳng $y = %d$ có đúng một điểm chung") % (q + R,),
          [_ml(5, mot_cach(r"Đường thẳng $y = %d$ là một tiếp tuyến của đường tròn $\left(C\right)$ || Đường tròn $\left(C\right)$ và đường thẳng $y = %d$ có đúng một điểm chung") % (q,))] if list(map(str, (q,))) != list(map(str, (q + R,))) else [],
          r"Đường thẳng $y = k$ tiếp xúc với $\left(C\right)$ khi khoảng cách từ $I%s$ đến nó bằng $%d$, tức là $k = %d$ hoặc $k = %d$." % (I, R, q + R, q - R,))
    _nd7(yc,
          mot_cach(r"Điểm $K%s$ nằm bên trong đường tròn $\left(C\right)$ || Đường tròn $\left(C\right)$ chứa điểm $K%s$ ở bên trong") % (_toado7(p + 1, q + 2),),
          [_ml(5, mot_cach(r"Điểm $K%s$ nằm bên ngoài đường tròn $\left(C\right)$ || Đường tròn $\left(C\right)$ không chứa điểm $K%s$ ở bên trong") % (_toado7(p + 1, q + 2),))],
          r"$IK^2 = 5 < %d = R^2$." % (R * R,))
    _nd7(yd,
          mot_cach(r"Đường tròn $\left(C\right)$ cắt trục tung tại hai điểm phân biệt || Trục tung và đường tròn $\left(C\right)$ có hai điểm chung phân biệt"),
          [_ml(6, mot_cach(r"Đường tròn $\left(C\right)$ không có điểm chung với trục tung || Trục tung không cắt và không tiếp xúc với đường tròn $\left(C\right)$"))],
          r"$d\left(I;\ Oy\right) = %d < R = %d$." % (abs(p), R,))
    _nd7(yd,
          mot_cach(r"Với mọi điểm $N$ thuộc $\left(E\right)$ và không thuộc $Ox$, tam giác $NF_1F_2$ ($F_1$, $F_2$ là hai tiêu điểm) có chu vi bằng $%d$ || Gọi $F_1$, $F_2$ là hai tiêu điểm của $\left(E\right)$. Nếu $N$ thuộc $\left(E\right)$ và không nằm trên $Ox$ thì chu vi tam giác $NF_1F_2$ bằng $%d$") % (2 * A + 2 * c,),
          [_ml(3, mot_cach(r"Với mọi điểm $N$ thuộc $\left(E\right)$ và không thuộc $Ox$, tam giác $NF_1F_2$ ($F_1$, $F_2$ là hai tiêu điểm) có chu vi bằng $%d$ || Gọi $F_1$, $F_2$ là hai tiêu điểm của $\left(E\right)$. Nếu $N$ thuộc $\left(E\right)$ và không nằm trên $Ox$ thì chu vi tam giác $NF_1F_2$ bằng $%d$") % (2 * A + c,))] if list(map(str, (2 * A + c,))) != list(map(str, (2 * A + 2 * c,))) else [],
          r"Chu vi bằng $\left(NF_1 + NF_2\right) + F_1F_2 = 2a + 2c = %d + %d = %d$." % (2 * A, 2 * c, 2 * A + 2 * c,))
    _nd7(yd,
          mot_cach(r"Khi điểm $N$ di chuyển trên $\left(C\right)$, khoảng cách lớn nhất từ $O$ đến $N$ bằng $%s$ || Khoảng cách từ $O$ đến điểm xa $O$ nhất của $\left(C\right)$ bằng $%s$") % (oxa,),
          [mot_cach(r"Khi điểm $N$ di chuyển trên $\left(C\right)$, khoảng cách lớn nhất từ $O$ đến $N$ bằng $%s$ || Khoảng cách từ $O$ đến điểm xa $O$ nhất của $\left(C\right)$ bằng $%s$") % (_can7(oi),)] if list(map(str, (_can7(oi),))) != list(map(str, (oxa,))) else [],
          r"$ON \le OI + IN$, trong đó $OI = %s$, $IN = %d$; dấu bằng xảy ra khi $I$ nằm giữa $O$ và $N$." % (_can7(oi), R,))
    return (r"Trong mặt phẳng toạ độ $Oxy$, cho đường tròn $\left(C\right): %s$ và elip $\left(E\right): %s$." % (_tron7(p, q, R * R), _pt_elip7(A * A, B * B)),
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
    ya = ([_dg7(r"Đường thẳng $BC$ có một vectơ chỉ phương là $\overrightarrow{u} = %s$" % _toado7(*n), r"$\overrightarrow{BC} = %s$." % _toado7(*n)),
           _dg7(r"Đường thẳng $BC$ có một vectơ pháp tuyến là $\overrightarrow{n} = %s$" % _toado7(n[1], -n[0]),
                r"$\overrightarrow{BC} = %s$ vuông góc với $\overrightarrow{n}$." % _toado7(*n)),
           _dg7(r"Trung điểm của đoạn thẳng $BC$ là $M%s$" % _toado7(*M), r"$\dfrac{%s}{2} = %d$; $\dfrac{%s}{2} = %d$."
                % (_tong7(B[0], C[0]), M[0], _tong7(B[1], C[1]), M[1]))],
          [_sg7(_ml(1, r"Đường thẳng $BC$ có một vectơ chỉ phương là $\overrightarrow{u} = %s$" % _toado7(n[1], -n[0])),
                r"Đó là một vectơ pháp tuyến; $\overrightarrow{BC} = %s$." % _toado7(*n)),
           _sg7(_ml(1, r"Đường thẳng $BC$ có một vectơ pháp tuyến là $\overrightarrow{n} = %s$" % _toado7(*n)), r"Đó là $\overrightarrow{BC}$, một vectơ chỉ phương."),
           _sg7(_ml(7, r"Trung điểm của đoạn thẳng $BC$ là $M%s$" % _toado7(B[0] + C[0], B[1] + C[1])), r"Còn phải chia cho $2$: $M%s$." % _toado7(*M))])
    yb = ([_dg7(r"Đường thẳng $BC$ có phương trình %s" % _dt7(*bc), r"Toạ độ của $B$ và $C$ đều thoả mãn phương trình này."),
           _dg7(r"Đường thẳng đi qua $A$ và song song với $BC$ có phương trình %s" % _dt7(*ss), r"Đường thẳng này có cùng vectơ pháp tuyến với $BC$ và đi qua $A$."),
           _dg7(r"Độ dài đoạn thẳng $BC$ bằng $%s$" % _can7(BC2), r"$BC = \sqrt{%s^2 + %s^2} = %s$." % (_so7(n[0]), _so7(n[1]), _can7(BC2)))],
          [_sg7(_ml(4, r"Đường thẳng $BC$ có phương trình %s" % _dt7(*ss)), r"Đường thẳng đó đi qua $A$ và song song với $BC$; $BC$ có phương trình %s." % _dt7(*bc)),
           _sg7(_ml(1, r"Đường thẳng đi qua $A$ và song song với $BC$ có phương trình %s" % _dt7(*cao)), r"Đường thẳng đó vuông góc với $BC$; phương trình đúng là %s." % _dt7(*ss)),
           _sg7(_ml(10, r"Độ dài đoạn thẳng $BC$ bằng $%d$" % (abs(n[0]) + abs(n[1]))), r"$BC = \sqrt{%s^2 + %s^2} = %s$." % (_so7(n[0]), _so7(n[1]), _can7(BC2)))])
    yc = ([_dg7(r"Đường cao kẻ từ $A$ của tam giác $ABC$ có phương trình %s" % _dt7(*cao), r"Đường cao đi qua $A$ và nhận $\overrightarrow{BC} = %s$ làm vectơ pháp tuyến." % _toado7(*n)),
           _dg7(r"Đường trung tuyến kẻ từ $A$ của tam giác $ABC$ có phương trình %s" % _dt7(*tty), r"Đường trung tuyến đi qua $A$ và trung điểm $M%s$ của $BC$." % _toado7(*M)),
           _dg7(r"Đường trung trực của đoạn thẳng $BC$ có phương trình %s" % _dt7(*ttr), r"Đường trung trực đi qua $M%s$ và nhận $\overrightarrow{BC} = %s$ làm vectơ pháp tuyến."
                % (_toado7(*M), _toado7(*n)))],
          [_sg7(_ml(5, r"Đường cao kẻ từ $A$ của tam giác $ABC$ có phương trình %s" % _dt7(*tty)), r"Đó là đường trung tuyến kẻ từ $A$; đường cao là %s." % _dt7(*cao)),
           _sg7(_ml(5, r"Đường trung tuyến kẻ từ $A$ của tam giác $ABC$ có phương trình %s" % _dt7(*cao)), r"Đó là đường cao kẻ từ $A$; đường trung tuyến là %s." % _dt7(*tty)),
           _sg7(_ml(5, r"Đường trung trực của đoạn thẳng $BC$ có phương trình %s" % _dt7(*cao)), r"Đường thẳng đó đi qua $A$, không đi qua trung điểm của $BC$; đường trung trực là %s." % _dt7(*ttr))])
    tich = (B[0] - A[0]) * (C[0] - A[0]) + (B[1] - A[1]) * (C[1] - A[1])
    D = (A[0] + C[0] - B[0], A[1] + C[1] - B[1])
    goc = "vuông" if tich == 0 else ("nhọn" if tich > 0 else "tù")
    giai_s = r"$S = \dfrac{1}{2}\cdot BC\cdot d\left(A;\ BC\right) = %s$." % _xx7(S2 / 2.0)
    yd = ([_dg7(r"Diện tích tam giác $ABC$ bằng $%s$" % _xx7(S2 / 2.0), giai_s),
           _dg7(r"Góc $A$ của tam giác $ABC$ là góc %s" % goc, r"$\overrightarrow{AB}\cdot\overrightarrow{AC} = %d$." % tich),
           _dg7(r"Tứ giác $ABCD$ là hình bình hành khi $D%s$" % _toado7(*D), r"$\overrightarrow{AD} = \overrightarrow{BC} = %s$." % _toado7(*n))],
          [_sg7(_ml(6, r"Diện tích tam giác $ABC$ bằng $%d$" % S2), giai_s),
           _sg7(_ml(11, r"Góc $A$ của tam giác $ABC$ là góc %s" % ("tù" if goc != "tù" else "nhọn")), r"$\overrightarrow{AB}\cdot\overrightarrow{AC} = %d$ nên góc $A$ %s." % (tich, goc)),
           _sg7(_ml(12, r"Tứ giác $ABCD$ là hình bình hành khi $D%s$" % _toado7(A[0] + B[0] - C[0], A[1] + B[1] - C[1])),
                r"Cần $\overrightarrow{AD} = \overrightarrow{BC}$, suy ra $D%s$." % _toado7(*D))])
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
    vta = "nằm bên ngoài" if tich0 > 0 else ("thuộc" if tich0 == 0 else "nằm bên trong")
    vts = "nằm bên trong" if tich0 > 0 else "nằm bên ngoài"
    _nd7(ya,
          mot_cach(r"Vectơ $\overrightarrow{AB}$ có toạ độ là $%s$ || Ta có $\overrightarrow{AB} = %s$") % (_toado7(*v1),),
          [_ml(80, mot_cach(r"Vectơ $\overrightarrow{AB}$ có toạ độ là $%s$ || Ta có $\overrightarrow{AB} = %s$") % (_toado7(-v1[0], -v1[1]),))] if list(map(str, (_toado7(-v1[0], -v1[1]),))) != list(map(str, (_toado7(*v1),))) else [],
          r"Lấy toạ độ của $B$ trừ toạ độ tương ứng của $A$ được $%s$." % (_toado7(*v1),))
    _nd7(ya,
          mot_cach(r"Đường thẳng $BC$ đi qua điểm $K%s$ || Ba điểm $B$, $C$, $K%s$ thẳng hàng") % (_toado7(C[0] + n[0], C[1] + n[1]),),
          [_ml(5, mot_cach(r"Đường thẳng $BC$ đi qua điểm $K%s$ || Ba điểm $B$, $C$, $K%s$ thẳng hàng") % (_toado7(A[0] + n[0], A[1] + n[1]),))] if list(map(str, (_toado7(A[0] + n[0], A[1] + n[1]),))) != list(map(str, (_toado7(C[0] + n[0], C[1] + n[1]),))) else [],
          r"$K$ thuộc $BC$ khi và chỉ khi $\overrightarrow{BK}$ cùng phương với $\overrightarrow{BC} = %s$." % (_toado7(*n),))
    _nd7(ya,
          mot_cach(r"Trọng tâm của tam giác $ABC$ là $G\left(%s;\ %s\right)$ || Tam giác $ABC$ có trọng tâm $G\left(%s;\ %s\right)$") % (_ps7x(G3[0], 3), _ps7x(G3[1], 3),),
          [_ml(7, mot_cach(r"Trọng tâm của tam giác $ABC$ là $G\left(%s;\ %s\right)$ || Tam giác $ABC$ có trọng tâm $G\left(%s;\ %s\right)$") % (_ps7x(G3[0], 1), _ps7x(G3[1], 1),))] if list(map(str, (_ps7x(G3[0], 1), _ps7x(G3[1], 1),))) != list(map(str, (_ps7x(G3[0], 3), _ps7x(G3[1], 3),))) else [],
          r"Toạ độ trọng tâm bằng trung bình cộng toạ độ ba đỉnh: $\dfrac{%d}{3}$ và $\dfrac{%d}{3}$." % (G3[0], G3[1],))
    _nd7(yb,
          mot_cach(r"Khoảng cách từ $A$ đến đường thẳng $BC$ bằng $%s$ || Điểm $A$ cách đường thẳng $BC$ một khoảng bằng $%s$") % (kca,),
          [mot_cach(r"Khoảng cách từ $A$ đến đường thẳng $BC$ bằng $%s$ || Điểm $A$ cách đường thẳng $BC$ một khoảng bằng $%s$") % (kcs,)] if list(map(str, (kcs,))) != list(map(str, (kca,))) else [],
          r"Đường thẳng $BC$ có phương trình %s; áp dụng công thức khoảng cách được $%s$." % (_dt7(*bc), kca,))
    _nd7(yb,
          mot_cach(r"Phương trình tham số của đường thẳng $BC$ là %s || Đường thẳng $BC$ có phương trình tham số %s") % (_pt_tham_so(B[0], B[1], n[0], n[1]),),
          [_ml(9, mot_cach(r"Phương trình tham số của đường thẳng $BC$ là %s || Đường thẳng $BC$ có phương trình tham số %s") % (_pt_tham_so(n[0], n[1], B[0], B[1]),))] if bc[2] and list(map(str, (_pt_tham_so(n[0], n[1], B[0], B[1]),))) != list(map(str, (_pt_tham_so(B[0], B[1], n[0], n[1]),))) else [],
          r"Đường thẳng $BC$ đi qua $B%s$ và nhận $\overrightarrow{BC} = %s$ làm vectơ chỉ phương." % (_toado7(*B), _toado7(*n),))
    _nd7(yb,
          mot_cach(r"Cạnh $AB$ có độ dài bằng $%s$ || Khoảng cách giữa hai điểm $A$ và $B$ bằng $%s$") % (_can7(v1[0] ** 2 + v1[1] ** 2),),
          [mot_cach(r"Cạnh $AB$ có độ dài bằng $%s$ || Khoảng cách giữa hai điểm $A$ và $B$ bằng $%s$") % (_can7(w[0] ** 2 + w[1] ** 2),)] if list(map(str, (_can7(w[0] ** 2 + w[1] ** 2),))) != list(map(str, (_can7(v1[0] ** 2 + v1[1] ** 2),))) else [],
          r"$AB = \sqrt{%s^2 + %s^2} = %s$." % (_so7(v1[0]), _so7(v1[1]), _can7(v1[0] ** 2 + v1[1] ** 2),))
    _nd7(yc,
          mot_cach(r"Đường thẳng đi qua trung điểm của $AB$ và trung điểm của $AC$ có phương trình %s || Đường trung bình ứng với cạnh $BC$ của tam giác $ABC$ nằm trên đường thẳng %s") % (_dt7(*tb),),
          [_ml(4, mot_cach(r"Đường thẳng đi qua trung điểm của $AB$ và trung điểm của $AC$ có phương trình %s || Đường trung bình ứng với cạnh $BC$ của tam giác $ABC$ nằm trên đường thẳng %s") % (_dt7(*ss),))] if list(map(str, (_dt7(*ss),))) != list(map(str, (_dt7(*tb),))) else [],
          r"Đường thẳng này song song với $BC$ và đi qua trung điểm của $AB$: %s." % (_dt7(*tb),))
    _nd7(yc,
          mot_cach(r"Đường cao kẻ từ $B$ của tam giác $ABC$ có phương trình %s || Đường thẳng %s chứa đường cao xuất phát từ đỉnh $B$ của tam giác $ABC$") % (_dt7(*hb),),
          [_ml(1, mot_cach(r"Đường cao kẻ từ $B$ của tam giác $ABC$ có phương trình %s || Đường thẳng %s chứa đường cao xuất phát từ đỉnh $B$ của tam giác $ABC$") % (_dt7(*hbs),))] if list(map(str, (_dt7(*hbs),))) != list(map(str, (_dt7(*hb),))) else [],
          r"Đường cao kẻ từ $B$ nhận $\overrightarrow{AC} = %s$ làm vectơ pháp tuyến: %s." % (_toado7(*w), _dt7(*hb),))
    _nd7(yc,
          mot_cach(r"Đường tròn đường kính $BC$ có phương trình $%s$ || Phương trình đường tròn nhận $BC$ làm đường kính là $%s$") % (_tron7(M[0], M[1], BC2 // 4),),
          [_ml(4, mot_cach(r"Đường tròn đường kính $BC$ có phương trình $%s$ || Phương trình đường tròn nhận $BC$ làm đường kính là $%s$") % (_tron7(M[0], M[1], BC2),))] if list(map(str, (_tron7(M[0], M[1], BC2),))) != list(map(str, (_tron7(M[0], M[1], BC2 // 4),))) else [],
          r"Tâm là trung điểm $M%s$ của $BC$, $R^2 = \dfrac{BC^2}{4} = %d$." % (_toado7(*M), BC2 // 4,))
    _nd7(yd,
          mot_cach(r"Điểm $A$ %s đường tròn đường kính $BC$ || So với đường tròn đường kính $BC$, điểm $A$ %s đường tròn đó") % (vta,),
          [_ml(11, mot_cach(r"Điểm $A$ %s đường tròn đường kính $BC$ || So với đường tròn đường kính $BC$, điểm $A$ %s đường tròn đó") % (vts,))] if list(map(str, (vts,))) != list(map(str, (vta,))) else [],
          r"$\overrightarrow{AB}\cdot\overrightarrow{AC} = %d$ nên góc $\widehat{BAC}$ bằng, nhỏ hơn hay lớn hơn $90^\circ$ tuỳ theo tích này bằng $0$, dương hay âm; từ đó suy ra vị trí của $A$." % (tich0,))
    _nd7(yd,
          mot_cach(r"Điểm thuộc trục $Ox$ và cách đều hai điểm $B$, $C$ có hoành độ bằng $%s$ || Trên trục $Ox$, điểm cách đều $B$ và $C$ có hoành độ $%s$") % (_ps7x(-ttr[2], ttr[0]),),
          [_ml(80, mot_cach(r"Điểm thuộc trục $Ox$ và cách đều hai điểm $B$, $C$ có hoành độ bằng $%s$ || Trên trục $Ox$, điểm cách đều $B$ và $C$ có hoành độ $%s$") % (_ps7x(ttr[2], ttr[0]),))] if list(map(str, (_ps7x(ttr[2], ttr[0]),))) != list(map(str, (_ps7x(-ttr[2], ttr[0]),))) else [],
          r"Điểm đó là giao điểm của $Ox$ và đường trung trực %s của $BC$; cho $y = 0$ được $x = %s$." % (_dt7(*ttr), _ps7x(-ttr[2], ttr[0]),))
    _nd7(yd,
          mot_cach(r"Gọi $G$ là trọng tâm tam giác $ABC$ thì tam giác $GBC$ có diện tích bằng $%s$ || Tam giác $GBC$, với $G$ là trọng tâm tam giác $ABC$, có diện tích $%s$") % (_ps7x(S2, 6),),
          [mot_cach(r"Gọi $G$ là trọng tâm tam giác $ABC$ thì tam giác $GBC$ có diện tích bằng $%s$ || Tam giác $GBC$, với $G$ là trọng tâm tam giác $ABC$, có diện tích $%s$") % (_ps7x(S2, 4),)] if list(map(str, (_ps7x(S2, 4),))) != list(map(str, (_ps7x(S2, 6),))) else [],
          r"Khoảng cách từ $G$ đến $BC$ bằng $\dfrac{1}{3}$ khoảng cách từ $A$ đến $BC$ nên $S_{GBC} = \dfrac{1}{3}S_{ABC} = %s$." % (_ps7x(S2, 6),))
    return r"Trong mặt phẳng toạ độ $Oxy$, cho tam giác $ABC$ có $A%s$, $B%s$, $C%s$." % (_toado7(*A), _toado7(*B), _toado7(*C)), [ya, yb, yc, yd]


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
    O = "trong" if s < R * R else "ngoài"
    ya = ([_dg7(r"Đường tròn $\left(C\right)$ có tâm $I%s$" % I, r"$-2a = %d$, $-2b = %d$ nên $a = %d$, $b = %d$." % (-2 * a, -2 * b, a, b)),
           _dg7(r"Đường tròn $\left(C\right)$ có bán kính bằng $%d$" % R, r"$R = \sqrt{%d + %d - %s} = %d$." % (a * a, b * b, _so7(c), R)),
           _dg7(r"Phương trình của $\left(C\right)$ viết được dưới dạng $%s$" % _tron7(a, b, R * R), r"Tâm $I%s$, bán kính $R = %d$." % (I, R))],
          [_sg7(_ml(1, r"Đường tròn $\left(C\right)$ có tâm $I%s$" % _toado7(-a, -b)), r"$-2a = %d$, $-2b = %d$ nên tâm là $I%s$." % (-2 * a, -2 * b, I)),
           _sg7(_ml(2, r"Đường tròn $\left(C\right)$ có bán kính bằng $%d$" % (R * R)), r"$R^2 = %d$ nên $R = %d$." % (R * R, R)),
           _sg7(_ml(1, r"Phương trình của $\left(C\right)$ viết được dưới dạng $%s$" % _tron7(-a, -b, R * R)), r"Phương trình đúng là $%s$." % _tron7(a, b, R * R))])
    yb = ([_dg7(r"Gốc toạ độ $O$ nằm bên %s đường tròn $\left(C\right)$" % O, r"$IO^2 = %d$, $R^2 = %d$." % (s, R * R)),
           _dg7(r"Khoảng cách từ tâm của $\left(C\right)$ đến trục $Ox$ bằng $%d$" % dx, r"Khoảng cách đó bằng giá trị tuyệt đối của tung độ tâm $I%s$." % I),
           _dg7(r"Điểm $M%s$ thuộc đường tròn $\left(C\right)$" % _toado7(a + R, b), r"$IM = %d = R$." % R)],
          [_sg7(_ml(10, r"Gốc toạ độ $O$ nằm bên %s đường tròn $\left(C\right)$" % ("ngoài" if O == "trong" else "trong")), r"$IO^2 = %d$, $R^2 = %d$ nên $O$ nằm bên %s đường tròn." % (s, R * R, O)),
           _sg7(_ml(11, r"Khoảng cách từ tâm của $\left(C\right)$ đến trục $Ox$ bằng $%d$" % dy), r"Đó là khoảng cách đến trục $Oy$; khoảng cách đến trục $Ox$ bằng $%d$." % dx),
           _sg7(_ml(9, r"Điểm $M%s$ thuộc đường tròn $\left(C\right)$" % _toado7(a + R, b + 1)), r"$IM^2 = %d + 1 = %d \ne %d$." % (R * R, R * R + 1, R * R))])
    vx = "cắt trục $Ox$ tại hai điểm phân biệt" if dx < R else "không có điểm chung với trục $Ox$"
    vx_s = "không có điểm chung với trục $Ox$" if dx < R else "cắt trục $Ox$ tại hai điểm phân biệt"
    yc = ([_dg7(r"Đường thẳng $x = %d$ tiếp xúc với đường tròn $\left(C\right)$" % (a + R), r"Khoảng cách từ $I$ đến đường thẳng đó bằng $%d = R$." % R),
           _dg7(r"Đường tròn $\left(C\right)$ %s" % vx, r"$d\left(I;\ Ox\right) = %d$, $R = %d$." % (dx, R)),
           _dg7(r"Tiếp tuyến của $\left(C\right)$ tại điểm $N%s$ có phương trình $y = %d$" % (_toado7(a, b + R), b + R),
                r"$\overrightarrow{IN} = %s$ là vectơ pháp tuyến của tiếp tuyến." % _toado7(0, R))],
          [_sg7(_ml(5, r"Đường thẳng $x = %d$ tiếp xúc với đường tròn $\left(C\right)$" % a), r"Đường thẳng đó đi qua tâm $I$ nên cắt đường tròn tại hai điểm."),
           _sg7(_ml(5, r"Đường tròn $\left(C\right)$ %s" % vx_s), r"$d\left(I;\ Ox\right) = %d$, $R = %d$." % (dx, R)),
           _sg7(_ml(1, r"Tiếp tuyến của $\left(C\right)$ tại điểm $N%s$ có phương trình $x = %d$" % (_toado7(a, b + R), a)),
                r"$\overrightarrow{IN} = %s$ là vectơ pháp tuyến nên tiếp tuyến là $y = %d$." % (_toado7(0, R), b + R))])
    # d) VDC: m trong x^2 + y^2 - 2ax - 2by + m = 0 ; điểm xa nhất, gần nhất
    g = s - 1
    P = random.choice(PYTAGO5_7[:2])
    N = (a + 2 * P[0], b + 2 * P[1])             # IN = 10 > R
    yd = ([_dg7(r"Có đúng $%d$ số nguyên dương $m$ để $%s + m = 0$ là phương trình của một đường tròn" % (g, _tron_khai_trien(a, b, 0)[:-4]),
                r"Điều kiện: $%d + %d - m > 0 \Leftrightarrow m < %d$." % (a * a, b * b, s)),
           _dg7(r"Khoảng cách lớn nhất từ điểm $N%s$ đến một điểm của $\left(C\right)$ bằng $%d$" % (_toado7(*N), 10 + R), r"$IN = 10$ nên khoảng cách lớn nhất bằng $IN + R = %d$." % (10 + R)),
           _dg7(r"Khoảng cách nhỏ nhất từ điểm $N%s$ đến một điểm của $\left(C\right)$ bằng $%d$" % (_toado7(*N), 10 - R),
                r"$IN = 10 > R$ nên khoảng cách nhỏ nhất bằng $IN - R = %d$." % (10 - R))],
          [_sg7(_ml(6, r"Có đúng $%d$ số nguyên dương $m$ để $%s + m = 0$ là phương trình của một đường tròn" % (s, _tron_khai_trien(a, b, 0)[:-4])),
                r"Điều kiện $m < %d$ nên có $%d$ số." % (s, g)),
           _sg7(_ml(13, r"Khoảng cách lớn nhất từ điểm $N%s$ đến một điểm của $\left(C\right)$ bằng $10$" % _toado7(*N)), r"$IN = 10$; khoảng cách lớn nhất bằng $IN + R = %d$." % (10 + R)),
           _sg7(_ml(13, r"Khoảng cách nhỏ nhất từ điểm $N%s$ đến một điểm của $\left(C\right)$ bằng $%d$" % (_toado7(*N), R)), r"$IN = 10$; khoảng cách nhỏ nhất bằng $IN - R = %d$." % (10 - R))]
          if R != 5 else
          [_sg7(_ml(6, r"Có đúng $%d$ số nguyên dương $m$ để $%s + m = 0$ là phương trình của một đường tròn" % (s, _tron_khai_trien(a, b, 0)[:-4])),
                r"Điều kiện $m < %d$ nên có $%d$ số." % (s, g)),
           _sg7(_ml(13, r"Khoảng cách lớn nhất từ điểm $N%s$ đến một điểm của $\left(C\right)$ bằng $10$" % _toado7(*N)), r"$IN = 10$; khoảng cách lớn nhất bằng $IN + R = %d$." % (10 + R)),
           _sg7(_ml(13, r"Khoảng cách nhỏ nhất từ điểm $N%s$ đến một điểm của $\left(C\right)$ bằng $10$" % _toado7(*N)), r"$IN = 10$; khoảng cách nhỏ nhất bằng $IN - R = %d$." % (10 - R))])
    # THÊM 29/12/2026 (cô Lan: mỗi ý nên có nhiều hơn 3 phát biểu đúng, 3 phát biểu sai)
    vy = "cắt trục $Oy$ tại hai điểm phân biệt" if dy < R else "không có điểm chung với trục $Oy$"
    vy_s = "không có điểm chung với trục $Oy$" if dy < R else "cắt trục $Oy$ tại hai điểm phân biệt"
    _nd7(ya,
          mot_cach(r"Viết phương trình của $\left(C\right)$ dưới dạng $x^2 + y^2 - 2ax - 2by + c = 0$ thì $c = %d$ || Trong dạng $x^2 + y^2 - 2ax - 2by + c = 0$ của phương trình $\left(C\right)$, hệ số $c$ bằng $%d$") % (c,),
          [_ml(80, mot_cach(r"Viết phương trình của $\left(C\right)$ dưới dạng $x^2 + y^2 - 2ax - 2by + c = 0$ thì $c = %d$ || Trong dạng $x^2 + y^2 - 2ax - 2by + c = 0$ của phương trình $\left(C\right)$, hệ số $c$ bằng $%d$") % (-c,))] if list(map(str, (-c,))) != list(map(str, (c,))) else [],
          r"Hệ số tự do ở vế trái là $%d$." % (c,))
    _nd7(ya,
          mot_cach(r"Đường kính của đường tròn $\left(C\right)$ bằng $%d$ || Đường tròn $\left(C\right)$ có đường kính dài $%d$") % (2 * R,),
          [_ml(7, mot_cach(r"Đường kính của đường tròn $\left(C\right)$ bằng $%d$ || Đường tròn $\left(C\right)$ có đường kính dài $%d$") % (R,))] if list(map(str, (R,))) != list(map(str, (2 * R,))) else [],
          r"$R = %d$ nên đường kính bằng $%d$." % (R, 2 * R,))
    _nd7(ya,
          mot_cach(r"Hoành độ của tâm đường tròn $\left(C\right)$ bằng $%d$ || Tâm của $\left(C\right)$ có hoành độ là $%d$") % (a,),
          [_ml(3, mot_cach(r"Hoành độ của tâm đường tròn $\left(C\right)$ bằng $%d$ || Tâm của $\left(C\right)$ có hoành độ là $%d$") % (-2 * a,))] if list(map(str, (-2 * a,))) != list(map(str, (a,))) else [],
          r"Hệ số của $x$ là $-2a = %d$ nên $a = %d$." % (-2 * a, a,))
    _nd7(yb,
          mot_cach(r"Khoảng cách từ tâm của $\left(C\right)$ đến trục $Oy$ bằng $%d$ || Tâm của $\left(C\right)$ cách trục $Oy$ một khoảng bằng $%d$") % (dy,),
          [_ml(11, mot_cach(r"Khoảng cách từ tâm của $\left(C\right)$ đến trục $Oy$ bằng $%d$ || Tâm của $\left(C\right)$ cách trục $Oy$ một khoảng bằng $%d$") % (dx,))] if list(map(str, (dx,))) != list(map(str, (dy,))) else [],
          r"Khoảng cách đó bằng giá trị tuyệt đối của hoành độ tâm $I%s$." % (I,))
    _nd7(yb,
          mot_cach(r"Khoảng cách từ gốc toạ độ $O$ đến tâm của $\left(C\right)$ bằng $%s$ || Tâm của $\left(C\right)$ cách gốc toạ độ $O$ một khoảng bằng $%s$") % (_can7(s),),
          [_ml(2, mot_cach(r"Khoảng cách từ gốc toạ độ $O$ đến tâm của $\left(C\right)$ bằng $%s$ || Tâm của $\left(C\right)$ cách gốc toạ độ $O$ một khoảng bằng $%s$") % (s,))] if list(map(str, (s,))) != list(map(str, (_can7(s),))) else [],
          r"$OI = \sqrt{%s^2 + %s^2} = %s$." % (_so7(a), _so7(b), _can7(s),))
    _nd7(yb,
          mot_cach(r"Điểm $K%s$ nằm bên trong đường tròn $\left(C\right)$ || Đường tròn $\left(C\right)$ chứa điểm $K%s$ ở bên trong") % (_toado7(a, b + 1),),
          [_ml(10, mot_cach(r"Điểm $K%s$ nằm bên ngoài đường tròn $\left(C\right)$ || Đường tròn $\left(C\right)$ không chứa điểm $K%s$ ở bên trong") % (_toado7(a, b + 1),))],
          r"$IK = 1 < R = %d$." % (R,))
    _nd7(yc,
          mot_cach(r"Đường thẳng $y = %d$ cắt $\left(C\right)$ theo một dây cung có độ dài bằng $%d$ || Dây cung mà $\left(C\right)$ chắn trên đường thẳng $y = %d$ dài $%d$") % (b, 2 * R,),
          [_ml(6, mot_cach(r"Đường thẳng $y = %d$ cắt $\left(C\right)$ theo một dây cung có độ dài bằng $%d$ || Dây cung mà $\left(C\right)$ chắn trên đường thẳng $y = %d$ dài $%d$") % (b, R,))] if list(map(str, (b, R,))) != list(map(str, (b, 2 * R,))) else [],
          r"Đường thẳng đi qua tâm $I%s$ nên dây cung là đường kính, dài $%d$." % (I, 2 * R,))
    _nd7(yc,
          mot_cach(r"Đường tròn cùng tâm với $\left(C\right)$ và đi qua $O$ có phương trình $%s$ || Phương trình đường tròn đi qua gốc toạ độ $O$ và có cùng tâm với $\left(C\right)$ là $%s$") % (_tron7(a, b, s),),
          [mot_cach(r"Đường tròn cùng tâm với $\left(C\right)$ và đi qua $O$ có phương trình $%s$ || Phương trình đường tròn đi qua gốc toạ độ $O$ và có cùng tâm với $\left(C\right)$ là $%s$") % (_tron7(a, b, R * R),)] if list(map(str, (_tron7(a, b, R * R),))) != list(map(str, (_tron7(a, b, s),))) else [],
          r"Bán kính bằng $OI$ với $OI^2 = %d$." % (s,))
    _nd7(yc,
          mot_cach(r"Đường tròn $\left(C\right)$ %s || Xét vị trí tương đối, đường tròn $\left(C\right)$ %s") % (vy,),
          [_ml(5, mot_cach(r"Đường tròn $\left(C\right)$ %s || Xét vị trí tương đối, đường tròn $\left(C\right)$ %s") % (vy_s,))] if list(map(str, (vy_s,))) != list(map(str, (vy,))) else [],
          r"$d\left(I;\ Oy\right) = %d$, $R = %d$." % (dy, R,))
    _nd7(yd,
          mot_cach(r"Có đúng $%d$ số nguyên $m$ để đường thẳng $y = m$ cắt $\left(C\right)$ tại hai điểm phân biệt || Đường thẳng $y = m$ cắt $\left(C\right)$ tại hai điểm phân biệt với đúng $%d$ giá trị nguyên của $m$") % (2 * R - 1,),
          [_ml(6, mot_cach(r"Có đúng $%d$ số nguyên $m$ để đường thẳng $y = m$ cắt $\left(C\right)$ tại hai điểm phân biệt || Đường thẳng $y = m$ cắt $\left(C\right)$ tại hai điểm phân biệt với đúng $%d$ giá trị nguyên của $m$") % (2 * R + 1,))] if list(map(str, (2 * R + 1,))) != list(map(str, (2 * R - 1,))) else [],
          r"Điều kiện: khoảng cách từ $I$ đến đường thẳng nhỏ hơn $R$, tức là $%d < m < %d$; có $%d$ số nguyên." % (b - R, b + R, 2 * R - 1,))
    _nd7(yd,
          mot_cach(r"Hình vuông nội tiếp đường tròn $\left(C\right)$ có diện tích bằng $%d$ || Diện tích hình vuông có bốn đỉnh thuộc $\left(C\right)$ bằng $%d$") % (2 * R * R,),
          [mot_cach(r"Hình vuông nội tiếp đường tròn $\left(C\right)$ có diện tích bằng $%d$ || Diện tích hình vuông có bốn đỉnh thuộc $\left(C\right)$ bằng $%d$") % (4 * R * R,)] if list(map(str, (4 * R * R,))) != list(map(str, (2 * R * R,))) else [],
          r"Hình vuông có đường chéo bằng $2R = %d$ nên diện tích bằng $\dfrac{%d^2}{2} = %d$." % (2 * R, 2 * R, 2 * R * R,))
    _nd7(yd,
          mot_cach(r"Điểm thuộc $\left(C\right)$ có tung độ lớn nhất là $%s$ || Trong các điểm thuộc $\left(C\right)$, điểm $%s$ có tung độ lớn nhất") % (_toado7(a, b + R),),
          [_ml(11, mot_cach(r"Điểm thuộc $\left(C\right)$ có tung độ lớn nhất là $%s$ || Trong các điểm thuộc $\left(C\right)$, điểm $%s$ có tung độ lớn nhất") % (_toado7(a + R, b),))] if list(map(str, (_toado7(a + R, b),))) != list(map(str, (_toado7(a, b + R),))) else [],
          r"Với mọi điểm $\left(x;\ y\right)$ thuộc $\left(C\right)$ ta có $y \le %d$, dấu bằng xảy ra khi $x = %d$." % (b + R, a,))
    return r"Trong mặt phẳng toạ độ $Oxy$, cho đường tròn $\left(C\right): %s$." % _tron_khai_trien(a, b, c), [ya, yb, yc, yd]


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
    ya = ([_dg7(r"Đường $%s$ là một hypebol" % E, r"Phương trình có dạng $\dfrac{x^2}{a^2} - \dfrac{y^2}{b^2} = 1$."),
           _dg7(r"Đường $%s$ là một parabol" % F, r"Phương trình có dạng $y^2 = 2px$ với $p > 0$."),
           _dg7(r"Đường $%s$ đi qua gốc toạ độ $O$" % F, r"Toạ độ $\left(0;\ 0\right)$ thoả mãn phương trình $%s$." % P)],
          [_sg7(_ml(1, r"Đường $%s$ là một elip" % E), r"Hai số hạng ở vế trái trừ nhau nên $%s$ là một hypebol." % E),
           _sg7(_ml(1, r"Đường $%s$ là một hypebol" % F), r"Phương trình có dạng $y^2 = 2px$ nên $%s$ là một parabol." % F),
           _sg7(_ml(11, r"Đường $%s$ đi qua gốc toạ độ $O$" % E), r"Thay $x = 0$, $y = 0$ vào phương trình của $%s$ được $0 = 1$, vô lí." % E)])
    yb = ([_dg7(r"Đường $%s$ có tiêu cự bằng $%d$" % (E, 2 * c), r"$c^2 = %d + %d = %d$ nên $2c = %d$." % (a * a, b * b, c * c, 2 * c)),
           _dg7(r"Đường $%s$ có tiêu điểm là $F%s$" % (F, _toado7(p // 2, 0)), r"$2p = %d$ nên $\dfrac{p}{2} = %d$." % (2 * p, p // 2)),
           _dg7(r"Đường $%s$ có đường chuẩn là $x = -%d$" % (F, p // 2), r"$2p = %d$ nên đường chuẩn là $x = -\dfrac{p}{2} = -%d$." % (2 * p, p // 2)),
           _dg7(r"Đường $%s$ cắt trục $Ox$ tại hai điểm $%s$ và $%s$" % (E, _toado7(-a, 0), _toado7(a, 0)), r"Cho $y = 0$ được $x^2 = %d$." % (a * a))],
          [_sg7(_ml(7, r"Đường $%s$ có tiêu cự bằng $%d$" % (E, c)), r"$c = %d$ nên tiêu cự bằng $2c = %d$." % (c, 2 * c)),
           _sg7(_ml(4, r"Đường $%s$ có tiêu điểm là $F%s$" % (F, _toado7(p, 0))), r"$2p = %d$ nên tiêu điểm là $F%s$." % (2 * p, _toado7(p // 2, 0))),
           _sg7(_ml(8, r"Đường $%s$ có đường chuẩn là $x = %d$" % (F, p // 2)), r"Đường chuẩn là $x = -\dfrac{p}{2} = -%d$." % (p // 2)),
           _sg7(_ml(9, r"Đường $%s$ cắt trục $Oy$ tại hai điểm $%s$ và $%s$" % (E, _toado7(0, -b), _toado7(0, b))), r"Cho $x = 0$ được $y^2 = -%d$, vô nghiệm." % (b * b))])
    # M thuộc (P): x = 2p k^2... lấy x = p/2 * k^2 => y = p k
    k = random.choice([2, 3, 4])
    xm, ym = p // 2 * k * k, p * k
    yc = ([_dg7(r"Với mọi điểm $M$ thuộc $%s$, giá trị tuyệt đối của hiệu khoảng cách từ $M$ đến hai tiêu điểm bằng $%d$" % (E, 2 * a), r"Giá trị đó bằng $2a = %d$." % (2 * a)),
           _dg7(r"Điểm $N%s$ thuộc $%s$ và cách tiêu điểm của $%s$ một khoảng bằng $%d$" % (_toado7(xm, ym), F, F, xm + p // 2),
                r"$%d^2 = %d\cdot %d$; khoảng cách từ $N$ đến tiêu điểm bằng khoảng cách đến đường chuẩn: $%d + %d = %d$." % (ym, 2 * p, xm, xm, p // 2, xm + p // 2)),
           _dg7(r"Khoảng cách từ tiêu điểm đến đường chuẩn của $%s$ bằng $%d$" % (F, p), r"Khoảng cách đó bằng $p = %d$." % p)],
          [_sg7(_ml(5, r"Với mọi điểm $M$ thuộc $%s$, giá trị tuyệt đối của hiệu khoảng cách từ $M$ đến hai tiêu điểm bằng $%d$" % (E, 2 * b)), r"Giá trị đó bằng $2a = %d$." % (2 * a)),
           _sg7(_ml(6, r"Điểm $N%s$ thuộc $%s$ và cách tiêu điểm của $%s$ một khoảng bằng $%d$" % (_toado7(xm, ym), F, F, xm)),
                r"Khoảng cách từ $N$ đến tiêu điểm bằng khoảng cách đến đường chuẩn: $%d + %d = %d$." % (xm, p // 2, xm + p // 2)),
           _sg7(_ml(7, r"Khoảng cách từ tiêu điểm đến đường chuẩn của $%s$ bằng $%d$" % (F, 2 * p)), r"Khoảng cách đó bằng $p = %d$." % p)])
    a2 = random.choice([t for t in ELIP7 if t[2] == c] or [None])
    yd = [[_dg7(r"Parabol có phương trình $y^2 = %dx$ có tiêu điểm trùng với một tiêu điểm của $%s$" % (4 * c, E),
                r"$2p = %d$ nên tiêu điểm của parabol là $%s$, trùng với một tiêu điểm của $%s$." % (4 * c, _toado7(c, 0), E)),
           _dg7(r"Đường tròn tâm $O$ đi qua hai tiêu điểm của $%s$ có phương trình $x^2 + y^2 = %d$" % (E, c * c), r"Bán kính bằng $c = %d$." % c),
           _dg7(r"Đường thẳng đi qua tiêu điểm của $%s$ và vuông góc với $Ox$ cắt $%s$ theo một đoạn thẳng có độ dài bằng $%d$" % (F, F, 2 * p),
                r"Thay $x = %d$ được $y^2 = %d$, $y = \pm %d$ nên đoạn thẳng dài $%d$." % (p // 2, p * p, p, 2 * p))],
          [_sg7(_ml(1, r"Parabol có phương trình $y^2 = %dx$ có tiêu điểm trùng với một tiêu điểm của $%s$" % (2 * c, E)),
                r"Tiêu điểm của parabol là $%s$, còn hai tiêu điểm của $%s$ là $%s$ và $%s$." % (_toado7(c / 2.0, 0), E, _toado7(-c, 0), _toado7(c, 0))),
           _sg7(_ml(6, r"Đường tròn tâm $O$ đi qua hai tiêu điểm của $%s$ có phương trình $x^2 + y^2 = %d$" % (E, a * a)), r"Bán kính bằng $c = %d$ nên phương trình là $x^2 + y^2 = %d$." % (c, c * c)),
           _sg7(_ml(4, r"Đường thẳng đi qua tiêu điểm của $%s$ và vuông góc với $Ox$ cắt $%s$ theo một đoạn thẳng có độ dài bằng $%d$" % (F, F, p)),
                r"Thay $x = %d$ được $y = \pm %d$ nên đoạn thẳng dài $%d$." % (p // 2, p, 2 * p))]]
    if a2:
        A, B, _ = a2
        yd[0].append(_dg7(r"Elip $%s$ có cùng hai tiêu điểm với $%s$" % (_pt_elip7(A * A, B * B), E), r"Elip có $c^2 = %d - %d = %d$, hypebol có $c^2 = %d + %d = %d$."
                          % (A * A, B * B, c * c, a * a, b * b, c * c)))
    # THÊM 29/12/2026 (cô Lan: mỗi ý nên có nhiều hơn 3 phát biểu đúng, 3 phát biểu sai)
    _nd7(ya,
          mot_cach(r"Phương trình của $\left(H\right)$ là phương trình chính tắc của một hypebol || Đường $\left(H\right)$ được cho bởi phương trình chính tắc của hypebol"),
          [_ml(1, mot_cach(r"Phương trình của $\left(H\right)$ là phương trình chính tắc của một parabol || Đường $\left(H\right)$ được cho bởi phương trình chính tắc của parabol"))],
          r"Phương trình có dạng $\dfrac{x^2}{a^2} - \dfrac{y^2}{b^2} = 1$ với $a = %d$, $b = %d$." % (a, b,))
    _nd7(ya,
          mot_cach(r"Toạ độ điểm $%s$ thoả mãn phương trình của $\left(H\right)$ || Đường $\left(H\right)$ đi qua điểm $%s$") % (_toado7(a, 0),),
          [_ml(11, mot_cach(r"Toạ độ điểm $%s$ thoả mãn phương trình của $\left(H\right)$ || Đường $\left(H\right)$ đi qua điểm $%s$") % (_toado7(0, b),))] if list(map(str, (_toado7(0, b),))) != list(map(str, (_toado7(a, 0),))) else [],
          r"Thay toạ độ $%s$ vào vế trái được $1$, thay toạ độ $%s$ vào vế trái được $-1$." % (_toado7(a, 0), _toado7(0, b),))
    _nd7(ya,
          mot_cach(r"Mọi điểm thuộc $\left(P\right)$ đều có hoành độ không âm || Đường $\left(P\right)$ không có điểm nào nằm bên trái trục $Oy$"),
          [_ml(1, mot_cach(r"Mọi điểm thuộc $\left(H\right)$ đều có hoành độ không âm || Đường $\left(H\right)$ không có điểm nào nằm bên trái trục $Oy$"))],
          r"Từ $y^2 = %dx$ suy ra $x \ge 0$ với mọi điểm thuộc $\left(P\right)$; còn điểm $%s$ thuộc $\left(H\right)$." % (2 * p, _toado7(-a, 0),))
    _nd7(yb,
          mot_cach(r"Điểm $%s$ là một tiêu điểm của $\left(H\right)$ || Đường $\left(H\right)$ có một tiêu điểm là $%s$") % (_toado7(-c, 0),),
          [_ml(9, mot_cach(r"Điểm $%s$ là một tiêu điểm của $\left(H\right)$ || Đường $\left(H\right)$ có một tiêu điểm là $%s$") % (_toado7(0, -c),))] if list(map(str, (_toado7(0, -c),))) != list(map(str, (_toado7(-c, 0),))) else [],
          r"Hai tiêu điểm của $\left(H\right)$ nằm trên trục $Ox$: $%s$ và $%s$." % (_toado7(-c, 0), _toado7(c, 0),))
    _nd7(yb,
          mot_cach(r"Điểm $%s$ thuộc $\left(P\right)$ || Đường $\left(P\right)$ đi qua điểm $%s$") % (_toado7(p // 2, p),),
          [_ml(4, mot_cach(r"Điểm $%s$ thuộc $\left(P\right)$ || Đường $\left(P\right)$ đi qua điểm $%s$") % (_toado7(p, p),))] if list(map(str, (_toado7(p, p),))) != list(map(str, (_toado7(p // 2, p),))) else [],
          r"Với $y = %d$ thì $x = \dfrac{%d^2}{%d} = %d$." % (p, p, 2 * p, p // 2,))
    _nd7(yc,
          mot_cach(r"Điểm thuộc $\left(P\right)$ và cách tiêu điểm của $\left(P\right)$ một khoảng bằng $%d$ có hoành độ bằng $%d$ || Nếu một điểm của $\left(P\right)$ cách tiêu điểm một khoảng bằng $%d$ thì hoành độ của điểm đó là $%d$") % (5 * (p // 2), 4 * (p // 2),),
          [_ml(6, mot_cach(r"Điểm thuộc $\left(P\right)$ và cách tiêu điểm của $\left(P\right)$ một khoảng bằng $%d$ có hoành độ bằng $%d$ || Nếu một điểm của $\left(P\right)$ cách tiêu điểm một khoảng bằng $%d$ thì hoành độ của điểm đó là $%d$") % (5 * (p // 2), 5 * (p // 2),))] if list(map(str, (5 * (p // 2), 5 * (p // 2),))) != list(map(str, (5 * (p // 2), 4 * (p // 2),))) else [],
          r"Khoảng cách từ điểm có hoành độ $x$ đến tiêu điểm bằng $x + \dfrac{p}{2} = x + %d$; từ đó $x = %d$." % (p // 2, 4 * (p // 2),))
    _nd7(yc,
          mot_cach(r"Đường thẳng $x = %d$ cắt $\left(P\right)$ tại hai điểm cách nhau một khoảng bằng $%d$ || Dây cung mà $\left(P\right)$ chắn trên đường thẳng $x = %d$ dài $%d$") % (xm, 2 * ym,),
          [_ml(8, mot_cach(r"Đường thẳng $x = %d$ cắt $\left(P\right)$ tại hai điểm cách nhau một khoảng bằng $%d$ || Dây cung mà $\left(P\right)$ chắn trên đường thẳng $x = %d$ dài $%d$") % (xm, ym,))] if list(map(str, (xm, ym,))) != list(map(str, (xm, 2 * ym,))) else [],
          r"Thay $x = %d$ được $y = \pm %d$ nên hai điểm cách nhau $%d$." % (xm, ym, 2 * ym,))
    _nd7(yc,
          mot_cach(r"Đường thẳng $x = %d$ không có điểm chung với $\left(H\right)$ || Không có điểm nào của $\left(H\right)$ nằm trên đường thẳng $x = %d$") % (a - 1,),
          [_ml(9, mot_cach(r"Đường thẳng $x = %d$ không có điểm chung với $\left(H\right)$ || Không có điểm nào của $\left(H\right)$ nằm trên đường thẳng $x = %d$") % (a + 1,))] if list(map(str, (a + 1,))) != list(map(str, (a - 1,))) else [],
          r"Mọi điểm $\left(x;\ y\right)$ thuộc $\left(H\right)$ thoả mãn $x^2 \ge %d$; đường thẳng $x = m$ có điểm chung với $\left(H\right)$ khi $\left|m\right| \ge %d$." % (a * a, a,))
    _nd7(yd,
          mot_cach(r"Đường thẳng đi qua một tiêu điểm của $\left(H\right)$ và vuông góc với $Ox$ cắt $\left(H\right)$ tại hai điểm cách nhau một khoảng bằng $%s$ || Dây cung của $\left(H\right)$ đi qua một tiêu điểm của $\left(H\right)$ và vuông góc với $Ox$ dài $%s$") % (_ps7x(2 * b * b, a),),
          [_ml(4, mot_cach(r"Đường thẳng đi qua một tiêu điểm của $\left(H\right)$ và vuông góc với $Ox$ cắt $\left(H\right)$ tại hai điểm cách nhau một khoảng bằng $%s$ || Dây cung của $\left(H\right)$ đi qua một tiêu điểm của $\left(H\right)$ và vuông góc với $Ox$ dài $%s$") % (_ps7x(b * b, a),))] if list(map(str, (_ps7x(b * b, a),))) != list(map(str, (_ps7x(2 * b * b, a),))) else [],
          r"Thay $x = %d$ được $\left|y\right| = \dfrac{b^2}{a} = %s$ nên khoảng cách bằng $%s$." % (c, _ps7x(b * b, a), _ps7x(2 * b * b, a),))
    _nd7(yd,
          mot_cach(r"Tiêu điểm của parabol $y^2 = %dx$ trùng với một đỉnh của $\left(H\right)$ || Một đỉnh của $\left(H\right)$ là tiêu điểm của parabol $y^2 = %dx$") % (4 * a,),
          [_ml(1, mot_cach(r"Tiêu điểm của parabol $y^2 = %dx$ trùng với một đỉnh của $\left(H\right)$ || Một đỉnh của $\left(H\right)$ là tiêu điểm của parabol $y^2 = %dx$") % (2 * a,))] if list(map(str, (2 * a,))) != list(map(str, (4 * a,))) else [],
          r"Đỉnh của $\left(H\right)$ có hoành độ dương là $%s$; parabol có tiêu điểm ấy khi $\dfrac{p}{2} = %d$, tức là $2p = %d$." % (_toado7(a, 0), a, 4 * a,))
    _nd7(yd,
          mot_cach(r"Đường tròn có đường kính là đoạn thẳng nối hai đỉnh của $\left(H\right)$ có phương trình $x^2 + y^2 = %d$ || Phương trình đường tròn tâm $O$ đi qua hai đỉnh của $\left(H\right)$ là $x^2 + y^2 = %d$") % (a * a,),
          [mot_cach(r"Đường tròn có đường kính là đoạn thẳng nối hai đỉnh của $\left(H\right)$ có phương trình $x^2 + y^2 = %d$ || Phương trình đường tròn tâm $O$ đi qua hai đỉnh của $\left(H\right)$ là $x^2 + y^2 = %d$") % (4 * a * a,)] if list(map(str, (4 * a * a,))) != list(map(str, (a * a,))) else [],
          r"Hai đỉnh là $%s$ và $%s$ nên tâm là $O$, bán kính bằng $%d$." % (_toado7(-a, 0), _toado7(a, 0), a,))
    return r"Trong mặt phẳng toạ độ $Oxy$, cho hai đường $%s: %s$ và $%s: %s$." % (E, H, F, P), [ya, yb, yc, yd]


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
    ya = ([_dg7(r"Ranh giới vùng phủ sóng là đường tròn có phương trình $%s$" % _tron7(xi, yi, R * R), r"Đường tròn tâm $I%s$, bán kính $%d$." % (I, R)),
           _dg7(r"Vị trí $M%s$ nằm trên ranh giới vùng phủ sóng" % _toado7(*M), r"$IM = %d$ (km), bằng bán kính phủ sóng." % R),
           _dg7(r"Đường thẳng $\Delta$ có một vectơ pháp tuyến là $\overrightarrow{n} = %s$" % _toado7(a, b), r"Hệ số của $x$, $y$ trong phương trình của $\Delta$ là $%d$ và $%d$." % (a, b))],
          [_sg7(_ml(3, r"Ranh giới vùng phủ sóng là đường tròn có phương trình $%s$" % _tron7(xi, yi, R)), r"Vế phải phải là $R^2 = %d$." % (R * R)),
           _sg7(_ml(6, r"Vị trí $M%s$ nằm trên ranh giới vùng phủ sóng" % _toado7(*X)), r"$IM = %d$ (km), khác bán kính phủ sóng $%d$ km." % (R + 1, R)),
           _sg7(_ml(9, r"Đường thẳng $\Delta$ có một vectơ pháp tuyến là $\overrightarrow{n} = %s$" % _toado7(-b, a)), r"Đó là một vectơ chỉ phương của $\Delta$.")])
    yb = ([_dg7(r"Khoảng cách từ trạm phát sóng đến con đường bằng $%d$ km" % d, ktc),
           _dg7(r"Vị trí $T%s$ nằm trong vùng phủ sóng" % _toado7(*T), r"$IT^2 = %d < %d = R^2$." % (IT, R * R)),
           _dg7(r"Đường thẳng đi qua trạm phát sóng và song song với con đường có phương trình $%s$" % _pt_duong_thang(*song), r"Đường thẳng này có cùng vectơ pháp tuyến với $\Delta$ và đi qua $I$.")],
          [_sg7(_ml(1, r"Khoảng cách từ trạm phát sóng đến con đường bằng $%d$ km" % (d * n)), ktc),
           _sg7(_ml(4, r"Vị trí $T%s$ nằm ngoài vùng phủ sóng" % _toado7(*T)), r"$IT^2 = %d < %d = R^2$ nên $T$ nằm trong vùng phủ sóng." % (IT, R * R)),
           _sg7(_ml(5, r"Đường thẳng đi qua trạm phát sóng và song song với con đường có phương trình $%s$" % _pt_duong_thang(*vuong)), r"Đường thẳng đó vuông góc với $\Delta$; phương trình đúng là $%s$." % _pt_duong_thang(*song))])
    yc = ([_dg7(r"Đoạn đường nằm trong vùng phủ sóng dài $%d$ km" % (2 * h), r"Khoảng cách từ $I$ đến $\Delta$ bằng $%d$ km nên đoạn đường dài $2\sqrt{%d^2 - %d^2} = %d$ (km)." % (d, R, d, 2 * h)),
           _dg7(r"Con đường có một đoạn nằm trong vùng phủ sóng", r"Khoảng cách từ $I$ đến $\Delta$ bằng $%d$ km, nhỏ hơn bán kính $%d$ km." % (d, R)),
           _dg7(r"Con đường cắt ranh giới vùng phủ sóng tại hai điểm phân biệt", r"Khoảng cách từ $I$ đến $\Delta$ bằng $%d$ km, nhỏ hơn bán kính $%d$ km." % (d, R))],
          [_sg7(_ml(4, r"Đoạn đường nằm trong vùng phủ sóng dài $%d$ km" % h), r"$\sqrt{%d^2 - %d^2} = %d$ (km) là một nửa; đoạn đường dài $%d$ km." % (R, d, h, 2 * h)),
           _sg7(_ml(6, r"Toàn bộ con đường nằm ngoài vùng phủ sóng"), r"Khoảng cách từ $I$ đến $\Delta$ bằng $%d$ km, nhỏ hơn bán kính $%d$ km." % (d, R)),
           _sg7(_ml(6, r"Con đường tiếp xúc với ranh giới vùng phủ sóng"), r"Khoảng cách từ $I$ đến $\Delta$ bằng $%d$ km, khác bán kính $%d$ km." % (d, R))])
    yd = ([_dg7(r"Nếu giảm bán kính phủ sóng còn $%d$ km thì con đường có đúng một điểm chung với ranh giới vùng phủ sóng" % d, r"Khi đó khoảng cách từ $I$ đến $\Delta$ bằng bán kính nên $\Delta$ tiếp xúc với đường tròn ranh giới."),
           _dg7(r"Muốn đoạn đường được phủ sóng dài ít nhất $%d$ km thì bán kính phủ sóng phải từ $%s$ km trở lên" % (4 * d, _can7(5 * d * d)),
                r"Bán kính $r$ phải thoả mãn $2\sqrt{r^2 - %d} \ge %d \Leftrightarrow r^2 \ge %d$." % (d * d, 4 * d, 5 * d * d)),
           _dg7(r"Một ô tô chạy trên con đường với tốc độ không đổi $%d$ km/h thì được phủ sóng trong $%s$ giờ" % (8 * h, _xx7(0.25)), r"Đoạn đường được phủ sóng dài $%d$ km nên thời gian là $\dfrac{%d}{%d} = %s$ (giờ)." % (2 * h, 2 * h, 8 * h, _xx7(0.25)))],
          [_sg7(_ml(6, r"Nếu giảm bán kính phủ sóng còn $%d$ km thì con đường không có điểm chung nào với ranh giới vùng phủ sóng" % d), r"Khi đó khoảng cách từ $I$ đến $\Delta$ bằng bán kính nên vẫn có đúng một điểm chung."),
           _sg7(_ml(12, r"Muốn đoạn đường được phủ sóng dài ít nhất $%d$ km thì chỉ cần bán kính phủ sóng từ $%d$ km trở lên" % (4 * d, 2 * d)),
                r"Bán kính $r$ phải thoả mãn $2\sqrt{r^2 - %d} \ge %d \Leftrightarrow r^2 \ge %d$, trong khi $%d^2 = %d$." % (d * d, 4 * d, 5 * d * d, 2 * d, 4 * d * d)),
           _sg7(r"Một ô tô chạy trên con đường với tốc độ không đổi $%d$ km/h thì được phủ sóng trong $%s$ giờ" % (8 * h, _xx7(0.5)), r"Đoạn đường được phủ sóng dài $%d$ km nên thời gian là $\dfrac{%d}{%d} = %s$ (giờ)." % (2 * h, 2 * h, 8 * h, _xx7(0.25)))])
    # THÊM 29/12/2026 (cô Lan: mỗi ý nên có nhiều hơn 3 phát biểu đúng, 3 phát biểu sai)
    if (xi, yi) == (0, 0):
        return None
    _nd7(ya,
          mot_cach(r"Vùng phủ sóng có đường kính bằng $%d$ km || Đường kính của vùng phủ sóng là $%d$ km") % (2 * R,),
          [_ml(10, mot_cach(r"Vùng phủ sóng có đường kính bằng $%d$ km || Đường kính của vùng phủ sóng là $%d$ km") % (R,))] if list(map(str, (R,))) != list(map(str, (2 * R,))) else [],
          r"Bán kính phủ sóng là $%d$ km nên đường kính là $%d$ km." % (R, 2 * R,))
    _nd7(ya,
          mot_cach(r"Trạm phát sóng không nằm trên con đường || Con đường không đi qua vị trí đặt trạm phát sóng"),
          [_ml(6, mot_cach(r"Trạm phát sóng nằm trên con đường || Con đường đi qua vị trí đặt trạm phát sóng"))],
          r"Thay toạ độ $I$ vào vế trái phương trình của $\Delta$ được $%d \ne 0$." % (a * xi + b * yi + c,))
    _nd7(ya,
          mot_cach(r"Đường thẳng $\Delta$ có một vectơ chỉ phương là $\overrightarrow{u} = %s$ || Một vectơ chỉ phương của $\Delta$ là $\overrightarrow{u} = %s$") % (_toado7(b, -a),),
          [_ml(9, mot_cach(r"Đường thẳng $\Delta$ có một vectơ chỉ phương là $\overrightarrow{u} = %s$ || Một vectơ chỉ phương của $\Delta$ là $\overrightarrow{u} = %s$") % (_toado7(a, b),))] if list(map(str, (_toado7(a, b),))) != list(map(str, (_toado7(b, -a),))) else [],
          r"$\Delta$ có vectơ pháp tuyến $%s$ nên có vectơ chỉ phương $%s$." % (_toado7(a, b), _toado7(b, -a),))
    _nd7(yb,
          mot_cach(r"Đường thẳng đi qua trạm phát sóng và vuông góc với con đường có phương trình $%s$ || Phương trình đường thẳng qua trạm phát sóng, vuông góc với con đường là $%s$") % (_pt_duong_thang(*vuong),),
          [_ml(5, mot_cach(r"Đường thẳng đi qua trạm phát sóng và vuông góc với con đường có phương trình $%s$ || Phương trình đường thẳng qua trạm phát sóng, vuông góc với con đường là $%s$") % (_pt_duong_thang(*song),))] if list(map(str, (_pt_duong_thang(*song),))) != list(map(str, (_pt_duong_thang(*vuong),))) else [],
          r"Đường thẳng này nhận vectơ chỉ phương $%s$ của $\Delta$ làm vectơ pháp tuyến và đi qua $I%s$." % (_toado7(b, -a), I,))
    _nd7(yb,
          mot_cach(r"Trạm phát sóng cách gốc toạ độ $O$ một khoảng bằng $%s$ km || Khoảng cách từ gốc toạ độ $O$ đến trạm phát sóng là $%s$ km") % (_can7(xi * xi + yi * yi),),
          [_ml(6, mot_cach(r"Trạm phát sóng cách gốc toạ độ $O$ một khoảng bằng $%s$ km || Khoảng cách từ gốc toạ độ $O$ đến trạm phát sóng là $%s$ km") % (xi * xi + yi * yi,))] if list(map(str, (xi * xi + yi * yi,))) != list(map(str, (_can7(xi * xi + yi * yi),))) else [],
          r"$OI = \sqrt{%s^2 + %s^2} = %s$ (km)." % (_so7(xi), _so7(yi), _can7(xi * xi + yi * yi),))
    _nd7(yb,
          mot_cach(r"Vị trí $W%s$ nằm ngoài vùng phủ sóng || Vị trí $W%s$ ở bên ngoài vùng phủ sóng") % (_toado7(xi, yi + R + 1),),
          [_ml(4, mot_cach(r"Vị trí $W%s$ nằm trong vùng phủ sóng || Vị trí $W%s$ ở bên trong vùng phủ sóng") % (_toado7(xi, yi + R + 1),))],
          r"$IW = %d$ (km), lớn hơn bán kính $%d$ km." % (R + 1, R,))
    _nd7(yc,
          mot_cach(r"Trên con đường, vị trí gần trạm phát sóng nhất cách trạm $%d$ km || Vị trí của con đường gần trạm phát sóng nhất cách trạm một khoảng bằng $%d$ km") % (d,),
          [mot_cach(r"Trên con đường, vị trí gần trạm phát sóng nhất cách trạm $%d$ km || Vị trí của con đường gần trạm phát sóng nhất cách trạm một khoảng bằng $%d$ km") % (R,)] if list(map(str, (R,))) != list(map(str, (d,))) else [],
          r"Vị trí gần nhất là hình chiếu của $I$ trên $\Delta$, cách $I$ một khoảng $d\left(I;\ \Delta\right) = %d$ (km)." % (d,))
    _nd7(yc,
          mot_cach(r"Trạm phát sóng và hai giao điểm của con đường với ranh giới vùng phủ sóng là ba đỉnh của một tam giác có diện tích $%d$ km$^2$ || Gọi $B$, $C$ là hai giao điểm của con đường với ranh giới vùng phủ sóng thì diện tích tam giác $IBC$ bằng $%d$ km$^2$") % (d * h,),
          [_ml(11, mot_cach(r"Trạm phát sóng và hai giao điểm của con đường với ranh giới vùng phủ sóng là ba đỉnh của một tam giác có diện tích $%d$ km$^2$ || Gọi $B$, $C$ là hai giao điểm của con đường với ranh giới vùng phủ sóng thì diện tích tam giác $IBC$ bằng $%d$ km$^2$") % (2 * d * h,))] if list(map(str, (2 * d * h,))) != list(map(str, (d * h,))) else [],
          r"Đáy là đoạn đường dài $%d$ km, chiều cao là $%d$ km nên diện tích bằng $\dfrac{1}{2}\cdot %d\cdot %d = %d$ (km$^2$)." % (2 * h, d, 2 * h, d, d * h,))
    _nd7(yc,
          mot_cach(r"Một con đường thẳng khác cách trạm phát sóng $%d$ km thì không đi qua vùng phủ sóng || Nếu có con đường thẳng thứ hai cách trạm phát sóng $%d$ km thì con đường đó không đi qua vùng phủ sóng") % (R + 1,),
          [_ml(6, mot_cach(r"Một con đường thẳng khác cách trạm phát sóng $%d$ km thì không đi qua vùng phủ sóng || Nếu có con đường thẳng thứ hai cách trạm phát sóng $%d$ km thì con đường đó không đi qua vùng phủ sóng") % (R - 1,))] if list(map(str, (R - 1,))) != list(map(str, (R + 1,))) else [],
          r"Con đường đi qua vùng phủ sóng khi khoảng cách từ trạm đến nó nhỏ hơn bán kính $%d$ km." % (R,))
    _nd7(yd,
          mot_cach(r"Nếu bán kính phủ sóng tăng gấp đôi thì đoạn đường được phủ sóng dài hơn gấp đôi lúc đầu || Khi tăng bán kính phủ sóng lên gấp đôi, đoạn đường được phủ sóng dài hơn hai lần đoạn đường ban đầu"),
          [_ml(13, mot_cach(r"Nếu bán kính phủ sóng tăng gấp đôi thì đoạn đường được phủ sóng dài đúng gấp đôi lúc đầu || Khi tăng bán kính phủ sóng lên gấp đôi, đoạn đường được phủ sóng dài đúng bằng hai lần đoạn đường ban đầu"))],
          r"Lúc đầu đoạn đường dài $%d$ km; khi bán kính là $%d$ km, đoạn đường dài $2\sqrt{%d^2 - %d^2} = 2\sqrt{%d}$ (km), lớn hơn $%d$ km." % (2 * h, 2 * R, 2 * R, d, 4 * R * R - d * d, 4 * h,))
    _nd7(yd,
          mot_cach(r"Để đoạn đường được phủ sóng dài gấp đôi hiện tại thì bán kính phủ sóng phải bằng $%s$ km || Đoạn đường được phủ sóng dài gấp đôi hiện tại khi bán kính phủ sóng là $%s$ km") % (_can7(d * d + 4 * h * h),),
          [_ml(13, mot_cach(r"Để đoạn đường được phủ sóng dài gấp đôi hiện tại thì bán kính phủ sóng phải bằng $%s$ km || Đoạn đường được phủ sóng dài gấp đôi hiện tại khi bán kính phủ sóng là $%s$ km") % (2 * R,))] if list(map(str, (2 * R,))) != list(map(str, (_can7(d * d + 4 * h * h),))) else [],
          r"Nửa đoạn đường khi đó dài $%d$ km nên bán kính bằng $\sqrt{%d^2 + %d^2} = %s$ (km)." % (2 * h, d, 2 * h, _can7(d * d + 4 * h * h),))
    _nd7(yd,
          mot_cach(r"Nếu dời trạm phát sóng ra xa con đường thêm $%d$ km theo phương vuông góc với con đường (giữ nguyên bán kính) thì con đường tiếp xúc với ranh giới vùng phủ sóng || Giữ nguyên bán kính và dời trạm phát sóng theo phương vuông góc với con đường, ra xa con đường thêm $%d$ km, thì ranh giới vùng phủ sóng tiếp xúc với con đường") % (R - d,),
          [mot_cach(r"Nếu dời trạm phát sóng ra xa con đường thêm $%d$ km theo phương vuông góc với con đường (giữ nguyên bán kính) thì con đường tiếp xúc với ranh giới vùng phủ sóng || Giữ nguyên bán kính và dời trạm phát sóng theo phương vuông góc với con đường, ra xa con đường thêm $%d$ km, thì ranh giới vùng phủ sóng tiếp xúc với con đường") % (R,)] if list(map(str, (R,))) != list(map(str, (R - d,))) else [],
          r"Con đường tiếp xúc với ranh giới khi trạm cách con đường $%d$ km; hiện tại trạm cách $%d$ km nên phải dời thêm $%d$ km." % (R, d, R - d,))
    return (r"Trên bản đồ có hệ trục toạ độ $Oxy$ (đơn vị trên mỗi trục là ki-lô-mét), một trạm phát sóng đặt tại $I%s$ có bán kính phủ sóng $%d$ km và một con đường thẳng "
            r"$\Delta: %s$." % (I, R, dt), [ya, yb, yc, yd])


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
        debai = (r"Đường thẳng $d$ đi qua điểm $M%s$ và song song với đường "
                 r"thẳng $\Delta: %s$ có phương trình dạng $%s + m = 0$. "
                 r"Tìm $m$."
                 % (_toado7(x0, y0), _pt_duong_thang(a, b, c),
                    _pt_duong_thang(a, b, 0)[:-4].strip()))
        giai = (r"Vì $d \parallel \Delta$ nên $d$ nhận cùng vectơ pháp "
                r"tuyến $\overrightarrow{n} = %s$ với $\Delta$."
                % _toado7(a, b) +
                "\\\\\n"
                r"Do đó $d$ có dạng $%s + m = 0$."
                % _pt_duong_thang(a, b, 0)[:-4].strip() +
                "\\\\\n"
                r"Thay toạ độ $M%s$ vào: $%s %s + m = 0$."
                % (_toado7(x0, y0), _tich7(a, x0), _cong_tich7(b, y0)) +
                "\\\\\n"
                r"$%s + m = 0 \Rightarrow m = %d$."
                % (a * x0 + b * y0, m) +
                "\\\\\n"
                r"Kiểm lại $m = %d \neq %d$ nên $d$ thật sự song song với "
                r"$\Delta$ (không trùng)." % (m, c))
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
        debai = (r"Trong mặt phẳng toạ độ $Oxy$ cho đường thẳng "
                 r"$d_1: %s$, đường thẳng $d_2: %s$ và điểm $M%s$."
                 % (_pt_duong_thang(a, b, c), _pt_duong_thang(a2, b2, 0),
                    _toado7(x0, y0)))

        hoi_a = r"Xét vị trí tương đối của $d_1$ và $d_2$."
        giai_a = (r"$d_1$ có vectơ pháp tuyến $\overrightarrow{n_1} = %s$, "
                  r"$d_2$ có $\overrightarrow{n_2} = %s$."
                  % (_toado7(a, b), _toado7(a2, b2)) +
                  "\\\\\n"
                  r"$\overrightarrow{n_1}\cdot\overrightarrow{n_2} = "
                  r"%s + %s = 0$."
                  % (_tich7(a, a2), _tich7(b, b2)) +
                  "\\\\\n"
                  r"Tích vô hướng bằng $0$ nên $d_1 \perp d_2$; hai đường "
                  r"thẳng cắt nhau và vuông góc với nhau.")

        hoi_b = (r"Viết phương trình đường thẳng $d_3$ đi qua $M$ và song "
                 r"song với $d_1$.")
        giai_b = (r"$d_3 \parallel d_1$ nên $d_3: %s + m = 0$."
                  % _pt_duong_thang(a, b, 0)[:-4].strip() +
                  "\\\\\n"
                  r"Thay $M%s$: $%s %s + m = 0 \Rightarrow m = %d$."
                  % (_toado7(x0, y0), _tich7(a, x0), _cong_tich7(b, y0), m) +
                  "\\\\\n"
                  r"Vậy $d_3: %s$." % _pt_duong_thang(a, b, m))

        hoi_c = r"Tính khoảng cách từ $M$ đến $d_1$."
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
        debai = (r"Đường tròn đi qua ba điểm $A%s$, $B%s$, $C%s$ có tâm "
                 r"$I\left(a;\ b\right)$ và bán kính $R$. Tính $a + b + R$."
                 % (_toado7(x1, y1), _toado7(x2, y2), _toado7(x3, y3)))
        giai = (r"Gọi phương trình đường tròn là "
                r"$x^2 + y^2 - 2ax - 2by + c = 0$." +
                "\\\\\n"
                r"Thay lần lượt toạ độ $A$, $B$, $C$ vào ta được hệ ba "
                r"phương trình bậc nhất ba ẩn $a$, $b$, $c$." +
                "\\\\\n"
                r"Giải hệ được $a = %d$, $b = %d$, $c = %d$."
                % (a, b, a * a + b * b - R * R) +
                "\\\\\n"
                r"Bán kính $R = \sqrt{a^2 + b^2 - c} = "
                r"\sqrt{%d} = %d$." % (R * R, R) +
                "\\\\\n"
                r"Vậy $a + b + R = %d %s %s = %d$."
                % (a, ("+ %d" % b) if b >= 0 else ("- %d" % (-b)),
                   "+ %d" % R, kq) +
                "\\\\\n"
                r"Kiểm lại: $IA = IB = IC = %d$." % R)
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
        debai = (r"Trong mặt phẳng toạ độ $Oxy$ cho điểm $I%s$ và đường "
                 r"thẳng $\Delta: %s$."
                 % (_toado7(xi, yi), _pt_duong_thang(a, b, c)))

        hoi_a = r"Tính khoảng cách từ $I$ đến $\Delta$."
        giai_a = (r"$d\left(I, \Delta\right) = \dfrac{\left|%s %s %s"
                  r"\right|}{\sqrt{%d^2 + %d^2}} = \dfrac{%d}{%d} = %d$."
                  % (_tich7(a, xi), _cong_tich7(b, yi),
                     ("+ %d" % c) if c >= 0 else ("- %d" % (-c)),
                     a, b, tu, n, R))

        hoi_b = (r"Viết phương trình đường tròn $\left(C\right)$ có tâm $I$ "
                 r"và tiếp xúc với $\Delta$.")
        giai_b = (r"Đường tròn tiếp xúc với $\Delta$ nên bán kính bằng "
                  r"đúng khoảng cách từ tâm đến $\Delta$: $R = %d$." % R +
                  "\\\\\n"
                  r"Vậy $\left(C\right): %s$." % _pt_duong_tron(xi, yi, R))

        hoi_c = (r"Điểm $O\left(0;\ 0\right)$ nằm trong, nằm trên hay nằm "
                 r"ngoài đường tròn $\left(C\right)$?")
        d2 = xi * xi + yi * yi
        vt = ("nằm trong" if d2 < R * R else
              ("nằm trên" if d2 == R * R else "nằm ngoài"))
        giai_c = (r"$IO^2 = %s + %s = %d$ còn $R^2 = %d$."
                  % (_tich7(xi, xi), _tich7(yi, yi), d2, R * R) +
                  "\\\\\n"
                  r"Vì $%d %s %d$ nên $O$ %s đường tròn."
                  % (d2, "<" if d2 < R * R else ("=" if d2 == R * R else ">"),
                     R * R, vt))

        ds_abcd = [(hoi_a, r"d\left(I, \Delta\right) = %d" % R, giai_a),
                   (hoi_b, r"%s" % _pt_duong_tron(xi, yi, R), giai_b),
                   (hoi_c, r"O \text{ %s đường tròn}" % vt, giai_c)]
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
        debai = (r"Một trạm phát sóng đặt tại vị trí $I%s$ (đơn vị: km) "
                 r"phủ sóng trong bán kính $%d$ km. Ranh giới vùng phủ "
                 r"sóng là đường tròn có phương trình "
                 r"$x^2 + y^2 - 2ax - 2by + c = 0$. Tính $c$."
                 % (_toado7(a, b), R))
        giai = (r"Ranh giới vùng phủ sóng là đường tròn tâm $I%s$, bán "
                r"kính $R = %d$." % (_toado7(a, b), R) +
                "\\\\\n"
                r"Phương trình dạng khai triển: $x^2 + y^2 - 2ax - 2by "
                r"+ c = 0$ với $c = a^2 + b^2 - R^2$." +
                "\\\\\n"
                r"$c = %s + %s - %d^2 = %d$."
                % (_tich7(a, a), _tich7(b, b), R, c) +
                "\\\\\n"
                r"Kiểm lại: $\sqrt{a^2 + b^2 - c} = \sqrt{%d} = %d = R$."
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
        debai = (r"Một cổng vòm có dạng nửa elip với chiều rộng đáy bằng "
                 r"$%d$ m và chiều cao ở giữa bằng $%d$ m. Tính chiều cao "
                 r"của cổng tại vị trí cách tâm đáy $%d$ m (đơn vị: m)."
                 % (2 * a, b, x0))
        giai = (r"Chọn hệ trục $Oxy$ với $O$ là tâm đáy cổng, trục $Ox$ "
                r"nằm trên đáy." +
                "\\\\\n"
                r"Nửa elip có phương trình $\dfrac{x^2}{%d^2} + "
                r"\dfrac{y^2}{%d^2} = 1$ với $y \geq 0$." % (a, b) +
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
        debai = (r"Một con tàu chạy thẳng theo đường có phương trình "
                 r"$%s$ trong hệ toạ độ $Oxy$ (đơn vị: km). Một hòn đảo "
                 r"nằm ở vị trí $M%s$. Tính khoảng cách ngắn nhất từ hòn "
                 r"đảo đến đường đi của tàu (đơn vị: km)."
                 % (_pt_duong_thang(a, b, c), _toado7(x0, y0)))
        giai = (r"Khoảng cách ngắn nhất từ $M$ đến đường đi của tàu chính "
                r"là khoảng cách từ điểm $M$ đến đường thẳng đó." +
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
    giai = (r"Đường thẳng $ax + by + c = 0$ có một vectơ pháp tuyến là $\left(a;\ b\right)$." + XD7 +
            r"Ở đây $a = %d$, $b = %d$ nên $\overrightarrow{n} = %s$ là một vectơ pháp tuyến của $\Delta$."
            % (a, b, _toado7(a, b)))
    if mc:
        v = lambda x, y: r"$\overrightarrow{n} = %s$" % _toado7(x, y)
        return dict(dan=r"Vectơ nào sau đây là một vectơ pháp tuyến của đường thẳng $\Delta: %s$?" % pt, tho=True,
                    kq=v(a, b), nh=[_ml(80, v(a, -b)), _ml(1, v(-b, a)), _ml(2, v(b, a))], giai=giai)
    k = random.choice([-3, -2, 2, 3, 4])
    return dict(dan=r"Đường thẳng $\Delta: %s$ có một vectơ pháp tuyến là $\overrightarrow{n} = \left(%d;\ m\right)$. "
                    r"Tìm $m$." % (pt, k * a), kq=k * b, nh=_so_nh7(k * b, [_ml(81, b), _ml(80, -k * b), b * (k - 1)]),
                giai=giai + XD7 + r"Vectơ $\left(%d;\ m\right)$ cùng phương với $%s$ nên gấp $%d$ lần vectơ đó: "
                r"$m = %s = %d$." % (k * a, _toado7(a, b), k, _tich7(k, b), k * b))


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
    giai = (r"Trong phương trình tham số $\begin{cases} x = x_0 + u_1t \\ y = y_0 + u_2t \end{cases}$, hệ số của $t$ "
            r"là toạ độ của một vectơ chỉ phương." + XD7 + r"Vậy $\overrightarrow{u} = %s$ là một vectơ chỉ phương của $d$."
            % _toado7(u1, u2))
    if mc:
        v = lambda x, y: r"$\overrightarrow{u} = %s$" % _toado7(x, y)
        return dict(dan=r"Vectơ nào sau đây là một vectơ chỉ phương của đường thẳng $d$: %s?" % pt, tho=True,
                    kq=v(u1, u2), nh=[_ml(3, v(x0, y0)), _ml(1, v(-u2, u1)), _ml(80, v(u1, -u2))], giai=giai)
    k = random.choice([-3, -2, 2, 3, 4])
    return dict(dan=r"Đường thẳng $d$: %s có một vectơ chỉ phương là $\overrightarrow{u} = \left(%d;\ m\right)$. Tìm $m$."
                    % (pt, k * u1), kq=k * u2, nh=_so_nh7(k * u2, [_ml(81, u2), _ml(80, -k * u2), _ml(3, y0)]),
                giai=giai + XD7 + r"Vectơ $\left(%d;\ m\right)$ cùng phương với $%s$ nên gấp $%d$ lần vectơ đó: "
                r"$m = %s = %d$." % (k * u1, _toado7(u1, u2), k, _tich7(k, u2), k * u2))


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
        return dict(dan=r"Điểm nào sau đây thuộc đường thẳng $d$: %s?" % pt, tho=True, kq=v(M), nh=[v(q) for q in nh[:3]],
                    giai=r"Điểm thuộc $d$ khi có một giá trị $t$ thoả mãn cả hai phương trình." + XD7 +
                    r"Cho $t = %d$ được $x = %d$, $y = %d$ nên điểm $%s$ thuộc $d$." % (t, M[0], M[1], _toado7(*M)) + XD7 +
                    r"Với ba điểm còn lại, hai giá trị $t$ tìm từ $x$ và từ $y$ không bằng nhau.")
    return dict(dan=r"Điểm $M\left(m;\ %d\right)$ thuộc đường thẳng $d$: %s. Tìm $m$." % (M[1], pt), kq=M[0],
                nh=_so_nh7(M[0], [_ml(80, x0 - u1 * t), _ml(3, x0), _ml(3, u1)]),
                giai=r"Thay $y = %d$ vào phương trình thứ hai: $%d %s = %d \Leftrightarrow t = %d$."
                % (M[1], y0, _don_thuc7(u2, "t", False), M[1], t) + XD7 +
                r"Khi đó $m = x = %d %s = %d$." % (x0, _cong_tich7(u1, t), M[0]))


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
    return dict(dan=r"Phương trình tổng quát của đường thẳng $d$ đi qua điểm $M%s$ và có vectơ chỉ phương "
                    r"$\overrightarrow{u} = %s$ là" % (_toado7(x0, y0), _toado7(u1, u2)), tho=True, kq=_dt7(a, b, c),
                nh=_nhieu_dt7((a, b, c), [_ml(1, (u1, u2, -(u1 * x0 + u2 * y0))), _ml(80, (a, b, -c)), _ml(2, (u2, u1, -(u2 * x0 + u1 * y0)))]),
                giai=r"Vectơ chỉ phương $\overrightarrow{u} = %s$ nên một vectơ pháp tuyến là $\overrightarrow{n} = %s$."
                % (_toado7(u1, u2), _toado7(a, b)) + XD7 +
                r"Phương trình: $%s \Leftrightarrow %s$." % (_khai_trien7(a, b, x0, y0),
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
    return dict(dan=r"Phương trình tham số của đường thẳng đi qua hai điểm $A%s$ và $B%s$ là"
                    % (_toado7(xa, ya), _toado7(xb, yb)), tho=True, kq=_pt_tham_so(xa, ya, u1, u2), nh=nh[:3],
                giai=r"Đường thẳng $AB$ có vectơ chỉ phương $\overrightarrow{AB} = %s$." % _toado7(u1, u2) + XD7 +
                r"Đường thẳng đi qua $A%s$ nên có phương trình tham số %s." % (_toado7(xa, ya), _pt_tham_so(xa, ya, u1, u2)))


def L10_C7_B19_TH107_MC_B_02(socau, dang=1):
    r"""Phương trình tham số của đường thẳng đi qua hai điểm."""
    return _ra7(socau, _de_ts_hai_diem7, "MC")


def _de_doan_chan7():
    p, q = _k0(-6, 6), _k0(-6, 6)
    if abs(p) == abs(q):
        return _de_doan_chan7()
    kq = (q, p, -p * q)
    return dict(dan=r"Phương trình tổng quát của đường thẳng đi qua hai điểm $A%s$ và $B%s$ là" % (_toado7(p, 0), _toado7(0, q)),
                tho=True, kq=_dt7(*kq), nh=_nhieu_dt7(kq, [_ml(8, (p, q, -p * q)), _ml(80, (q, p, p * q)), _ml(80, (q, -p, -p * q))]),
                giai=r"$A$ thuộc trục $Ox$, $B$ thuộc trục $Oy$ nên phương trình theo đoạn chắn là "
                r"$\dfrac{x}{%d} + \dfrac{y}{%d} = 1$." % (p, q) + XD7 +
                r"Quy đồng và chuyển vế ta được $%s$." % _pt_duong_thang(*_rut_gon7(*kq)))


def L10_C7_B19_TH107_MC_B_03(socau, dang=1):
    r"""Đường thẳng đi qua hai điểm nằm trên hai trục toạ độ."""
    return _ra7(socau, _de_doan_chan7, "MC")


def _de_cat_oy7():
    k, m = _k0(-4, 4), _k0(-9, 9)
    xa, xb = random.sample([-4, -3, -2, -1, 1, 2, 3, 4], 2)
    ya, yb = k * xa + m, k * xb + m
    return dict(dan=r"Đường thẳng đi qua hai điểm $A%s$ và $B%s$ cắt trục tung tại điểm có tung độ bằng bao nhiêu?"
                    % (_toado7(xa, ya), _toado7(xb, yb)), kq=m, nh=_so_nh7(m, [_ml(80, -m), _ml(7, k), _ml(4, ya)]),
                giai=r"$\overrightarrow{AB} = %s$ nên một vectơ pháp tuyến là $%s$."
                % (_toado7(xb - xa, yb - ya), _toado7(k, -1)) + XD7 +
                r"Phương trình đường thẳng $AB$: $%s$." % _pt_duong_thang(k, -1, m) + XD7 +
                r"Cho $x = 0$ được $y = %d$." % m)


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
        return dict(dan=r"Đường thẳng $d: %s$ là đồ thị của hàm số nào sau đây?" % pt, tho=True, kq=f(k, m),
                    nh=[_ml(1, f(-k, m)), _ml(2, f(k, -m)), _ml(1, f(-k, -m))], giai=giai)
    return dict(dan=r"Đường thẳng $d: %s$ có hệ số góc bằng bao nhiêu?" % pt, kq=k, nh=_so_nh7(k, [_ml(1, -k), _ml(3, m), _ml(4, k * h)]),
                giai=giai + XD7 + r"Vậy hệ số góc của $d$ là $%d$." % k)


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
        ten = "đường cao kẻ từ đỉnh $A$"
        dan2 = (r"Đường cao kẻ từ $A$ vuông góc với $BC$ nên nhận $\overrightarrow{BC} = %s$ làm vectơ pháp tuyến."
                % _toado7(*n))
        sai = [(yc - yb, xb - xc), (n[0], -n[1])]
    else:
        if (xb + xc) % 2 or (yb + yc) % 2 or ((xb + xc) // 2, (yb + yc) // 2) == (xa, ya):
            return _de_duong_tam_giac7(kieu, mc)
        xm, ym = (xb + xc) // 2, (yb + yc) // 2
        n = (ym - ya, xa - xm)
        ten = "đường trung tuyến kẻ từ đỉnh $A$"
        dan2 = (r"Trung điểm của $BC$ là $M%s$. Đường trung tuyến $AM$ có vectơ chỉ phương $\overrightarrow{AM} = %s$ nên có "
                r"vectơ pháp tuyến $%s$." % (_toado7(xm, ym), _toado7(xm - xa, ym - ya), _toado7(*n)))
        sai = [(xm - xa, ym - ya), (xc - xb, yc - yb)]
    if not n[0] or not n[1]:
        return _de_duong_tam_giac7(kieu, mc)
    kq = _rut_gon7(n[0], n[1], 0)[:2]
    c = -(kq[0] * xa + kq[1] * ya)
    dan = r"Cho tam giác $ABC$ có $A%s$, $B%s$, $C%s$. " % (_toado7(xa, ya), _toado7(xb, yb), _toado7(xc, yc))
    giai = (dan2 + XD7 + r"Đường thẳng đi qua $A%s$ nên có phương trình $%s \Leftrightarrow %s$."
            % (_toado7(xa, ya), _khai_trien7(kq[0], kq[1], xa, ya), _pt_duong_thang(kq[0], kq[1], c)))
    if mc:
        nh = [_ml(1 if (p, q) == sai[0] else (80 if kieu == "cao" else 5), (p, q, -(p * xa + q * ya)), True) for p, q in sai] + [_ml(80, (kq[0], kq[1], -c)), _ml(4, (kq[0], kq[1], -(kq[0] * xb + kq[1] * yb)))]
        return dict(dan=dan + r"Phương trình %s là" % ten, tho=True, kq=_dt7(kq[0], kq[1], c),
                    nh=_nhieu_dt7((kq[0], kq[1], c), nh), giai=giai)
    return dict(dan=dan + r"Phương trình %s có dạng $%s + c = 0$. Tìm $c$."
                % (ten, _pt_duong_thang(kq[0], kq[1], 0)[:-4]), kq=c,
                nh=_so_nh7(c, [_ml(80, -c), _ml(4, -(kq[0] * xb + kq[1] * yb)), _ml(7, kq[0] + kq[1])]), giai=giai + XD7 + r"Vậy $c = %d$." % c)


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
    return dict(dan=r"Đường thẳng $\Delta: %s$ cắt hai trục toạ độ tại $A$ và $B$. " % pt, mc=r"Diện tích tam giác $OAB$ bằng",
                sa=r"Tính diện tích tam giác $OAB$.", kq=_xx7(S), nh=_so_nh7(S, [_ml(6, 2 * S), _ml(10, abs(p) + abs(q)), _ml(6, S / 2)]),
                giai=r"Cho $y = 0$ được $x = %d$; cho $x = 0$ được $y = %d$. Vậy $\Delta$ cắt hai trục tại $%s$ và $%s$."
                % (p, q, _toado7(p, 0), _toado7(0, q)) + XD7 +
                r"Tam giác $OAB$ vuông tại $O$ có hai cạnh góc vuông bằng $%d$ và $%d$." % (abs(p), abs(q)) + XD7 +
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
        giai = (r"$\Delta$ có vectơ pháp tuyến $%s$. Đường thẳng $%s$ có vectơ pháp tuyến $%s$ cùng phương với vectơ đó, "
                r"và hai phương trình không tỉ lệ nên hai đường thẳng song song."
                % (_toado7(a, b), _pt_duong_thang(k * a, k * b, c1), _toado7(k * a, k * b)))
    else:
        kq, nh = f(b, -a, c1), [_ml(1, f(a, b, c2)), _ml(80, f(a, -b, c3)), _ml(3, f(b, a, c4))]
        giai = (r"$\Delta$ có vectơ pháp tuyến $%s$. Đường thẳng $%s$ có vectơ pháp tuyến $%s$." %
                (_toado7(a, b), _pt_duong_thang(b, -a, c1), _toado7(b, -a)) + XD7 +
                r"Tích vô hướng: $%s %s = 0$ nên hai đường thẳng vuông góc." % (_tich7(a, b), _cong_tich7(b, -a)))
    return dict(dan=(r"Đường thẳng nào sau đây song song với đường thẳng $\Delta: %s$?" if song else
                     r"Đường thẳng nào sau đây vuông góc với đường thẳng $\Delta: %s$?") % _pt_duong_thang(a, b, c),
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
    giai = (r"Toạ độ giao điểm là nghiệm của hệ $\begin{cases} %s \\ %s \end{cases} \Leftrightarrow "
            r"\begin{cases} x = %d \\ y = %d \end{cases}$." % (p1, p2, x0, y0))
    if mc:
        v = lambda x, y: "$%s$" % _toado7(x, y)
        nh = [_ml(4, v(y0, x0)), _ml(80, v(-x0, -y0)), _ml(80, v(x0, -y0)), _ml(80, v(-x0, y0)), _ml(4, v(-y0, -x0)), v(x0 + 1, y0)]
        return dict(dan=r"Toạ độ giao điểm của hai đường thẳng $d_1: %s$ và $d_2: %s$ là" % (p1, p2), tho=True,
                    kq=v(x0, y0), nh=[x for x in dict.fromkeys(nh) if x != v(x0, y0)][:3], giai=giai)
    hoanh = random.random() < 0.5
    kq, khac = (x0, y0) if hoanh else (y0, x0)
    return dict(dan=(r"Hai đường thẳng $d_1: %s$ và $d_2: %s$ cắt nhau tại điểm có hoành độ bằng bao nhiêu?" if hoanh else
                     r"Hai đường thẳng $d_1: %s$ và $d_2: %s$ cắt nhau tại điểm có tung độ bằng bao nhiêu?") % (p1, p2),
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
    return dict(dan=r"Khoảng cách từ điểm $M%s$ đến đường thẳng $\Delta$: %s bằng" % (_toado7(x0, y0), _pt_tham_so(x1, y1, -b, a)),
                sa=" bao nhiêu?", kq=_xx7(d), nh=_so_nh7(d, [_ml(1, tu), d + 1, d / 2], 0.5),
                giai=r"$\Delta$ đi qua $N%s$ và có vectơ chỉ phương $%s$ nên có vectơ pháp tuyến $%s$; phương trình tổng quát "
                r"là $%s$." % (_toado7(x1, y1), _toado7(-b, a), _toado7(a, b), _pt_duong_thang(a, b, c)) + XD7 +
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
    return dict(dan=r"Khoảng cách giữa hai đường thẳng song song $d_1: %s$ và $d_2: %s$ bằng"
                    % (_pt_duong_thang(a, b, c1), _pt_duong_thang(a2, b2, cc)), sa=" bao nhiêu?", kq=_xx7(d),
                nh=_so_nh7(d, [_ml(1, abs(c1 - c2)), _ml(5, abs(c1 + c2) / float(n)), d / 2 if n == 5 else 2 * d], 0.5),
                giai=r"Lấy điểm $M%s$ thuộc $d_1$. Khoảng cách giữa hai đường thẳng song song bằng khoảng cách từ $M$ đến $d_2$:"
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
    return dict(dan=r"Góc giữa hai đường thẳng $d_1: %s$ và $d_2: %s$ bằng" % (_pt_duong_thang(a, b, c1), _pt_duong_thang(a2, b2, c2)),
                sa=" bao nhiêu độ?", kq=goc, dv="", nh=[_ml(89, g, True) for g in (30, 45, 60, 90) if g != goc],
                giai=r"$\overrightarrow{n_1} = %s$, $\overrightarrow{n_2} = %s$." % (_toado7(a, b), _toado7(a2, b2)) + XD7 +
                r"$\cos\left(d_1,\ d_2\right) = \dfrac{\left|%s %s\right|}{\sqrt{%d}\cdot\sqrt{%d}} = %s$ nên góc giữa hai đường thẳng "
                r"bằng $%d^{\circ}$." % (_tich7(a, a2), _cong_tich7(b, b2), m1, m2,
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
    return dict(dan=r"Gọi $\varphi$ là góc giữa hai đường thẳng $d_1: %s$ và $d_2: %s$. "
                    % (_pt_duong_thang(a, b, c1), _pt_duong_thang(a2, b2, c2)), mc=r"Giá trị của $\cos\varphi$ bằng",
                sa=r"Tính $\cos\varphi$.", kq=_xx7(d),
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
    return dict(dan=r"Cho ba đường thẳng $d_1: %s$, $d_2: %s$ và $d_3: mx + y %s %d = 0$. "
                    % (_pt_duong_thang(*d1), _pt_duong_thang(*d2), "+" if c > 0 else "-", abs(c)),
                mc=r"Giá trị của $m$ để ba đường thẳng cùng đi qua một điểm là",
                sa=r"Tìm $m$ để ba đường thẳng cùng đi qua một điểm.", kq=m, nh=_so_nh7(m, [_ml(80, -m), _ml(5, x0), _ml(5, y0)]),
                giai=r"Giải hệ gồm phương trình của $d_1$ và $d_2$ được giao điểm $I%s$." % _toado7(x0, y0) + XD7 +
                r"Ba đường thẳng cùng đi qua một điểm khi $I \in d_3$: $m\cdot %s %s %s %d = 0 \Leftrightarrow m = %d$."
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
    return dict(dan=r"Đường tròn tâm $I%s$, bán kính $R = %d$ có phương trình dạng $%s = m$. Tìm $m$."
                    % (_toado7(a, b), R, _tron7(a, b, 0)[:-4]), kq=R * R, nh=_so_nh7(R * R, [_ml(2, R), _ml(8, 2 * R), a * a + b * b]),
                giai=r"Đường tròn tâm $I\left(a;\ b\right)$, bán kính $R$ có phương trình "
                r"$\left(x - a\right)^2 + \left(y - b\right)^2 = R^2$." + XD7 + r"Vậy $m = R^2 = %d^2 = %d$." % (R, R * R))


def L10_C7_B21_TH112_SA_A_01(socau):
    r"""Trả lời ngắn: vế phải của phương trình đường tròn khi biết tâm và bán kính (cặp với MC_A)."""
    return _ra7(socau, _de_tam_bk7, "SA")


def _de_tam_diem7(mc):
    a, b, u, v = random.randint(-5, 5), random.randint(-5, 5), _k0(-6, 6), _k0(-6, 6)
    r2 = u * u + v * v
    xm, ym = a + u, b + v
    giai = (r"$\overrightarrow{IM} = %s$ nên $R^2 = IM^2 = %s^2 + %s^2 = %d$." % (_toado7(u, v), _so7(u), _so7(v), r2) + XD7 +
            r"Phương trình đường tròn: $%s$." % _tron7(a, b, r2))
    dan = r"Đường tròn có tâm $I%s$ và đi qua điểm $M%s$ có phương trình " % (_toado7(a, b), _toado7(xm, ym))
    if mc:
        return dict(dan=dan + r"là", tho=True, kq="$%s$" % _tron7(a, b, r2),
                    nh=_nhieu_tron7((a, b, r2), [_ml(1, (-a, -b, r2)), _ml(6, (xm, ym, r2)), _ml(5, (a, b, abs(u) + abs(v)))]), giai=giai)
    return dict(dan=dan + r"dạng $%s = m$. Tìm $m$." % _tron7(a, b, 0)[:-4], kq=r2,
                nh=_so_nh7(r2, [_ml(5, abs(u) + abs(v)), _ml(6, xm * xm + ym * ym), _ml(80, abs(u * u - v * v))]), giai=giai + XD7 + r"Vậy $m = %d$." % r2)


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
    giai = (r"Tâm là trung điểm của $AB$: $I%s$." % _toado7(a, b) + XD7 +
            r"$R^2 = IA^2 = %s^2 + %s^2 = %d$." % (_so7(-u), _so7(-v), r2) + XD7 +
            r"Phương trình đường tròn: $%s$." % _tron7(a, b, r2))
    dan = r"Cho hai điểm $A%s$ và $B%s$. Đường tròn đường kính $AB$ có phương trình " % (_toado7(*A), _toado7(*B))
    if mc:
        return dict(dan=dan + r"là", tho=True, kq="$%s$" % _tron7(a, b, r2),
                    nh=_nhieu_tron7((a, b, r2), [_ml(4, (a, b, 4 * r2)), _ml(1, (-a, -b, r2)), _ml(7, (2 * a, 2 * b, r2))]), giai=giai)
    return dict(dan=dan + r"dạng $%s = m$. Tìm $m$." % _tron7(a, b, 0)[:-4], kq=r2,
                nh=_so_nh7(r2, [_ml(4, 4 * r2), _ml(4, 2 * r2), _ml(5, abs(u) + abs(v))]), giai=giai + XD7 + r"Vậy $m = %d$." % r2)


def L10_C7_B21_TH112_MC_A_03(socau, dang=1):
    r"""Đường tròn biết đường kính AB."""
    return _ra7(socau, lambda: _de_duong_kinh7(True), "MC")


def L10_C7_B21_TH112_SA_A_03(socau):
    r"""Trả lời ngắn: vế phải của phương trình đường tròn đường kính AB (cặp với MC_C)."""
    return _ra7(socau, lambda: _de_duong_kinh7(False), "SA")


def _de_doc_chinh_tac7():
    a, b, R = _k0(-7, 7), _k0(-7, 7), random.randint(2, 9)
    v = lambda x, y, r: r"$I%s$, $R = %d$" % (_toado7(x, y), r)
    return dict(dan=r"Đường tròn $\left(C\right): %s$ có tâm $I$ và bán kính $R$ là" % _tron7(a, b, R * R), tho=True, kq=v(a, b, R),
                nh=[_ml(1, v(-a, -b, R)), _ml(2, v(a, b, R * R)), _ml(1, v(-a, -b, R * R))],
                giai=r"So sánh với $\left(x - a\right)^2 + \left(y - b\right)^2 = R^2$ được $a = %d$, $b = %d$, $R^2 = %d$."
                % (a, b, R * R) + XD7 + r"Vậy tâm $I%s$ và bán kính $R = %d$." % (_toado7(a, b), R))


def L10_C7_B21_TH115_MC_A_02(socau, dang=1):
    r"""Đọc tâm và bán kính từ phương trình dạng bình phương."""
    return _ra7(socau, _de_doc_chinh_tac7, "MC")


def _de_tong_abr7():
    a, b, R = _k0(-6, 6), _k0(-6, 6), random.randint(2, 9)
    c = a * a + b * b - R * R
    kq = a + b + R
    return dict(dan=r"Đường tròn $\left(C\right): %s$ có tâm $I\left(a;\ b\right)$ và bán kính $R$. Tính $a + b + R$."
                    % _tron_khai_trien(a, b, c), kq=kq, nh=_so_nh7(kq, [_ml(1, R - a - b), _ml(2, a + b + R * R), _ml(9, a + b)]),
                giai=r"$-2a = %d$, $-2b = %d$ nên $a = %d$, $b = %d$." % (-2 * a, -2 * b, a, b) + XD7 +
                r"$R = \sqrt{a^2 + b^2 - c} = \sqrt{%d + %d - %s} = %d$." % (a * a, b * b, _so7(c), R) + XD7 +
                r"Vậy $a + b + R = %d %s %d + %d = %d$." % (a, "+" if b > 0 else "-", abs(b), R, kq))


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
    return dict(dan=r"Phương trình nào sau đây là phương trình của một đường tròn?", tho=True,
                kq=r"$%s$" % _tron_khai_trien(a, b, c), nh=nh,
                giai=r"$x^2 + y^2 - 2ax - 2by + c = 0$ là phương trình đường tròn khi và chỉ khi $a^2 + b^2 - c > 0$." + XD7 +
                r"Với $%s$: $a = %d$, $b = %d$, $c = %d$ nên $a^2 + b^2 - c = %d > 0$: đây là đường tròn."
                % (_tron_khai_trien(a, b, c), a, b, c, s - c) + XD7 +
                r"Với $%s$: $a^2 + b^2 - c = %d < 0$ nên không phải đường tròn."
                % (_tron_khai_trien(a2, b2, c2), a2 * a2 + b2 * b2 - c2) + XD7 +
                r"Hai phương trình còn lại có hệ số của $x^2$ và $y^2$ khác nhau nên không phải đường tròn.")


def L10_C7_B21_TH115_MC_B_01(socau, dang=1):
    r"""Nhận ra phương trình nào là phương trình đường tròn."""
    return _ra7(socau, _de_la_duong_tron7, "MC")


def _de_dem_m_tron7():
    a, b = _k0(-5, 5), random.randint(-5, 5)
    s = a * a + b * b
    if s < 3:
        return _de_dem_m_tron7()
    return dict(dan=r"Có bao nhiêu số nguyên dương $m$ để $%s + m = 0$ là phương trình của một đường tròn?"
                    % _tron_khai_trien(a, b, 0)[:-4], kq=s - 1, nh=_so_nh7(s - 1, [_ml(6, s), _ml(6, s + 1), _ml(3, 4 * s - 1)]),
                giai=r"Phương trình có $a = %d$, $b = %d$, $c = m$; điều kiện là $a^2 + b^2 - c > 0$." % (a, b) + XD7 +
                r"$%d + %d - m > 0 \Leftrightarrow m < %d$." % (a * a, b * b, s) + XD7 +
                r"Các số nguyên dương thoả mãn là $1;\ 2;\ \ldots;\ %d$: có $%d$ số." % (s - 1, s - 1))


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
    giai = (r"Đường tròn có tâm $I%s$. Tiếp tuyến tại $M$ vuông góc với $IM$ nên nhận $\overrightarrow{IM} = %s$ làm vectơ pháp tuyến%s."
            % (_toado7(a, b), _toado7(u, v), "" if (p, q) == (u, v) else r"; rút gọn lấy $%s$" % _toado7(p, q)) + XD7 +
            r"Phương trình tiếp tuyến: $%s \Leftrightarrow %s$." % (_khai_trien7(p, q, xm, ym), _pt_duong_thang(p, q, c)))
    dan = r"Cho đường tròn $\left(C\right): %s$ và điểm $M%s$ thuộc $\left(C\right)$. " % (pt, _toado7(xm, ym))
    if mc:
        return dict(dan=dan + r"Tiếp tuyến của $\left(C\right)$ tại $M$ có phương trình là", tho=True, kq=_dt7(p, q, c),
                    nh=_nhieu_dt7((p, q, c), [_ml(2, (p, q, -(p * a + q * b))), _ml(1, (q, -p, -(q * xm - p * ym))), _ml(80, (p, q, -c))]), giai=giai)
    return dict(dan=dan + r"Tiếp tuyến của $\left(C\right)$ tại $M$ có phương trình dạng $%s + c = 0$. Tìm $c$."
                % _pt_duong_thang(p, q, 0)[:-4], kq=c, nh=_so_nh7(c, [_ml(80, -c), _ml(2, -(p * a + q * b)), _ml(4, p + q)]),
                giai=giai + XD7 + r"Vậy $c = %d$." % c)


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
    dan = r"Trong mặt phẳng toạ độ $Oxy$, cho hai điểm $A%s$ và $B%s$. " % (_toado7(2 * p, 0), _toado7(0, 2 * q))
    giai = (r"$A$ thuộc $Ox$, $B$ thuộc $Oy$ nên tam giác $OAB$ vuông tại $O$; đường tròn đi qua ba điểm $O$, $A$, $B$ có đường kính "
            r"$AB$." + XD7 + r"Tâm là trung điểm của $AB$: $I%s$; $R^2 = IO^2 = %s^2 + %s^2 = %d$." % (_toado7(p, q), _so7(p), _so7(q), r2))
    if mc:
        return dict(dan=dan + r"Đường tròn đi qua ba điểm $O$, $A$, $B$ có phương trình là", tho=True, kq="$%s$" % _tron7(p, q, r2),
                    nh=_nhieu_tron7((p, q, r2), [_ml(2, (2 * p, 2 * q, r2)), _ml(3, (p, q, 4 * r2)), _ml(1, (-p, -q, r2))]),
                    giai=giai + XD7 + r"Phương trình: $%s$." % _tron7(p, q, r2))
    return dict(dan=dan + r"Tính bán kính của đường tròn đi qua ba điểm $O$, $A$, $B$.", kq=R,
                nh=_so_nh7(R, [_ml(3, 2 * R), _ml(5, abs(p) + abs(q)), _ml(6, R * R)]), giai=giai + XD7 + r"Vậy $R = %d$." % R)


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
    giai = (r"Tâm $I$ cách đều $A$, $B$ nên thuộc đường trung trực của $AB$: $%s$." % _pt_duong_thang(*tt) + XD7 +
            r"Toạ độ $I$ là nghiệm của hệ $\begin{cases} %s \\ %s \end{cases} \Leftrightarrow I%s$."
            % (_pt_duong_thang(*tt), _pt_duong_thang(p, q, c), _toado7(a, b)) + XD7 +
            r"$R^2 = IA^2 = %s^2 + %s^2 = %d$." % (_so7(u1), _so7(v1), r2))
    dan = (r"Đường tròn $\left(C\right)$ đi qua hai điểm $A%s$, $B%s$ và có tâm thuộc đường thẳng $\Delta: %s$. "
           % (_toado7(*A), _toado7(*B), _pt_duong_thang(p, q, c)))
    if mc:
        return dict(dan=dan + r"Phương trình của $\left(C\right)$ là", tho=True, kq="$%s$" % _tron7(a, b, r2),
                    nh=_nhieu_tron7((a, b, r2), [_ml(1, (-a, -b, r2)), _ml(4, (b, a, r2)), (a, b, r2 + 1), _ml(6, A + (r2,))]),
                    giai=giai + XD7 + r"Vậy $\left(C\right): %s$." % _tron7(a, b, r2))
    return dict(dan=dan + r"Gọi $I\left(a;\ b\right)$ là tâm và $R$ là bán kính của $\left(C\right)$. Tính $a + b + R^2$.", kq=a + b + r2,
                nh=_so_nh7(a + b + r2, [_ml(8, a + b), _ml(8, r2), _ml(1, r2 - a - b)]),
                giai=giai + XD7 + r"Vậy $a + b + R^2 = %s = %d$." % (_tong7(a, b) + " + %d" % r2, a + b + r2))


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
    return dict(dan=r"Một vòng đu quay có bán kính $%d$ m, điểm thấp nhất của vòng cách mặt đất $%d$ m. Chọn hệ trục $Oxy$ (đơn vị: mét) có trục "
                    r"$Ox$ nằm trên mặt đất, trục $Oy$ đi qua tâm của vòng đu quay. Phương trình đường tròn biểu diễn vòng đu quay là" % (R, h),
                tho=True, kq="$%s$" % _tron7(0, b, R * R), nh=[_ml(2, "$%s$" % _tron7(0, R, R * R)), _ml(1, "$%s$" % _tron7(b, 0, R * R)),
                                                              _ml(3, "$%s$" % _tron7(0, b, b * b))],
                giai=r"Tâm của vòng đu quay nằm trên $Oy$ và cách mặt đất $%d + %d = %d$ (m) nên tâm là $I%s$." % (R, h, b, _toado7(0, b)) + XD7 +
                r"Bán kính $R = %d$ nên phương trình là $%s$." % (R, _tron7(0, b, R * R)))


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
    return dict(dan=r"Trên bản đồ có hệ trục toạ độ $Oxy$ (đơn vị trên mỗi trục là ki-lô-mét), một trạm phát sóng đặt tại $I%s$ có bán kính phủ "
                    r"sóng $%d$ km. Một con đường thẳng có phương trình $%s$. " % (_toado7(xi, yi), R, pt),
                mc=r"Độ dài đoạn đường nằm trong vùng phủ sóng là", sa=r"Tính độ dài đoạn đường nằm trong vùng phủ sóng (đơn vị: km).",
                kq=2 * h, dv=" km", nh=_so_nh7(2 * h, [_ml(4, h), _ml(5, d), _ml(5, 2 * R)]),
                giai=r"Khoảng cách từ trạm đến con đường: $d = \dfrac{\left|%s %s %s %d\right|}{\sqrt{%s^2 + %s^2}} = %d$ (km)."
                % (_tich7(a, xi), _cong_tich7(b, yi), "+" if c >= 0 else "-", abs(c), _so7(a), _so7(b), d) + XD7 +
                r"Đoạn đường nằm trong vùng phủ sóng là một dây cung của đường tròn tâm $I$, bán kính $%d$; nửa dây cung dài "
                r"$\sqrt{%d^2 - %d^2} = %d$ (km)." % (R, R, d, h) + XD7 + r"Vậy đoạn đường dài $2\cdot %d = %d$ (km)." % (h, 2 * h))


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
    ten = "Elip" if tong else "Hypebol"
    de = r"MF_1 + MF_2 = %d" % (2 * a) if tong else r"\left|MF_1 - MF_2\right| = %d" % (2 * a)
    return dict(dan=r"Trong mặt phẳng, cho hai điểm cố định $F_1$, $F_2$ với $F_1F_2 = %d$. Tập hợp các điểm $M$ thoả mãn $%s$ là đường nào sau đây?"
                    % (2 * c, de), tho=True, kq=ten, nh=[_ml(1, t, True) for t in ("Elip", "Hypebol", "Parabol", "Đường tròn") if t != ten],
                giai=(r"Tổng khoảng cách từ $M$ đến hai điểm cố định bằng $%d$ (không đổi) và $%d > F_1F_2 = %d$ nên tập hợp các điểm $M$ là một elip."
                      if tong else
                      r"Hiệu khoảng cách từ $M$ đến hai điểm cố định có giá trị tuyệt đối bằng $%d$ (không đổi) và $%d < F_1F_2 = %d$ nên tập hợp "
                      r"các điểm $M$ là một hypebol.") % (2 * a, 2 * a, 2 * c))


def L10_C7_B22_NB118_MC_A_02(socau, dang=1):
    r"""Nhận ra elip, hypebol từ điều kiện về tổng, hiệu khoảng cách với số liệu cụ thể."""
    return _ra7(socau, _de_tap_hop7, "MC")


def _de_tong_hieu7():
    el = random.random() < 0.5
    a, b = random.randint(3, 12), random.randint(2, 11)
    if el and a <= b or a == b:
        return _de_tong_hieu7()
    if el:
        dan = r"Cho elip $\left(E\right): %s$ có hai tiêu điểm $F_1$, $F_2$ và $M$ là một điểm thuộc $\left(E\right)$. " % _pt_elip7(a * a, b * b)
        bt, giai = r"MF_1 + MF_2", r"Với mọi điểm $M$ thuộc elip, $MF_1 + MF_2 = 2a$."
    else:
        dan = r"Cho hypebol $\left(H\right): %s$ có hai tiêu điểm $F_1$, $F_2$ và $M$ là một điểm thuộc $\left(H\right)$. " % _pt_elip7(a * a, b * b, "-")
        bt, giai = r"\left|MF_1 - MF_2\right|", r"Với mọi điểm $M$ thuộc hypebol, $\left|MF_1 - MF_2\right| = 2a$."
    return dict(dan=dan, mc=r"Giá trị của $%s$ bằng" % bt, sa=r"Tính $%s$." % bt, kq=2 * a, nh=_so_nh7(2 * a, [_ml(3, a), _ml(4, a * a), _ml(5, 2 * b)]),
                giai=giai + XD7 + r"Ta có $a^2 = %d$ nên $a = %d$ và $2a = %d$." % (a * a, a, 2 * a))


def L10_C7_B22_NB118_MC_B_01(socau, dang=1):
    r"""Tổng (hiệu) khoảng cách từ một điểm của elip (hypebol) đến hai tiêu điểm."""
    return _ra7(socau, _de_tong_hieu7, "MC")


def L10_C7_B22_NB118_SA_B_01(socau):
    r"""Trả lời ngắn: tổng (hiệu) khoảng cách đến hai tiêu điểm (cặp với MC_B)."""
    return _ra7(socau, _de_tong_hieu7, "SA")


def _de_elip_nao7():
    a, b = sorted(random.sample(range(2, 11), 2), reverse=True)
    A, B = a * a, b * b
    return dict(dan=r"Phương trình nào sau đây là phương trình chính tắc của một elip?", tho=True, kq="$%s$" % _pt_elip7(A, B),
                nh=[_ml(2, "$%s$" % _pt_elip7(B, A)), _ml(1, "$%s$" % _pt_elip7(A, B, "-")), _ml(3, r"$\dfrac{x^2}{%d} + \dfrac{y^2}{%d} = -1$" % (A, B))],
                giai=r"Phương trình chính tắc của elip có dạng $\dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} = 1$ với $a > b > 0$." + XD7 +
                r"Phương trình $%s$ có $a = %d > b = %d > 0$ nên là phương trình chính tắc của elip." % (_pt_elip7(A, B), a, b) + XD7 +
                r"Phương trình $%s$ có mẫu số của $x^2$ nhỏ hơn mẫu số của $y^2$ nên không phải phương trình chính tắc." % _pt_elip7(B, A))


def L10_C7_B22_NB119_MC_A_02(socau, dang=1):
    r"""Chọn phương trình chính tắc của elip giữa các phương trình gần giống nhau."""
    return _ra7(socau, _de_elip_nao7, "MC")


def _de_parabol_yeu_to7(mc):
    p = random.randint(1, 20)
    if mc:
        f = random.random() < 0.5
        v = (lambda t: r"$F\left(%s;\ 0\right)$" % _xx7(t)) if f else (lambda t: r"$x = %s$" % _xx7(t))
        h = p / 2.0 if f else -p / 2.0
        return dict(dan=(r"Parabol $y^2 = %dx$ có tiêu điểm là" if f else r"Parabol $y^2 = %dx$ có đường chuẩn là") % (2 * p), tho=True, kq=v(h),
                    nh=[_ml(8, v(-h)), _ml(4, v(2 * h)), _ml(4, v(4 * h))],
                    giai=r"So sánh với $y^2 = 2px$ được $2p = %d$, $p = %d$." % (2 * p, p) + XD7 +
                    r"Tiêu điểm là $F\left(\dfrac{p}{2};\ 0\right) = F\left(%s;\ 0\right)$, đường chuẩn là $x = -\dfrac{p}{2} = %s$."
                    % (_xx7(p / 2.0), _xx7(-p / 2.0)))
    return dict(dan=r"Tính khoảng cách từ tiêu điểm đến đường chuẩn của parabol $y^2 = %dx$." % (2 * p), kq=p, nh=_so_nh7(p, [_ml(4, 2 * p), _ml(4, p / 2.0), _ml(4, 4 * p)]),
                giai=r"Parabol $y^2 = 2px$ có tiêu điểm $F\left(\dfrac{p}{2};\ 0\right)$ và đường chuẩn $x = -\dfrac{p}{2}$ nên khoảng cách giữa chúng "
                r"bằng $p$." + XD7 + r"Ta có $2p = %d$ nên $p = %d$." % (2 * p, p))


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
    giai = ((r"Elip có $c^2 = a^2 - b^2 = %d - %d = %d$ nên $c = %d$." if el else r"Hypebol có $c^2 = a^2 + b^2 = %d + %d = %d$ nên $c = %d$.")
            % (a * a, b * b, c * c, c))
    if mc:
        v = lambda t: r"$F_1\left(-%s;\ 0\right)$, $F_2\left(%s;\ 0\right)$" % (t, t)
        khac = a * a + b * b if el else abs(a * a - b * b)
        return dict(dan=(r"Elip $\left(E\right): %s$ có hai tiêu điểm là" if el else r"Hypebol $\left(H\right): %s$ có hai tiêu điểm là") % pt, tho=True,
                    kq=v(c), nh=[_ml(5, v(a)), _ml(10, v(b)), _ml(6, v(_can7(khac) if khac not in (a * a, b * b, c * c, 0) else 2 * c))],
                    giai=giai + XD7 + r"Hai tiêu điểm là %s." % v(c))
    return dict(dan=(r"Tính tiêu cự của elip $\left(E\right): %s$." if el else r"Tính tiêu cự của hypebol $\left(H\right): %s$.") % pt, kq=2 * c,
                nh=_so_nh7(2 * c, [_ml(7, c), _ml(5, 2 * a), _ml(10, 2 * b)]), giai=giai + XD7 + r"Tiêu cự bằng $2c = %d$." % (2 * c))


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
        dan = r"Elip có một đỉnh là $A%s$ và một tiêu điểm là $F%s$ có phương trình chính tắc là" % (_toado7(s * a, 0), _toado7(s * c, 0))
        giai = r"Từ đỉnh $A$ có $a = %d$, từ tiêu điểm $F$ có $c = %d$." % (a, c)
    else:
        dan = r"Elip có độ dài trục lớn bằng $%d$ và tiêu cự bằng $%d$ có phương trình chính tắc là" % (2 * a, 2 * c)
        giai = r"$2a = %d$ nên $a = %d$; $2c = %d$ nên $c = %d$." % (2 * a, a, 2 * c, c)
    return dict(dan=dan, tho=True, kq="$%s$" % _pt_elip7(a * a, b * b),
                nh=[_ml(4, "$%s$" % _pt_elip7(a * a, c * c)), _ml(2, "$%s$" % _pt_elip7(a * a, b * b, "-")), _ml(5, "$%s$" % _pt_elip7(a * a, a * a + c * c))],
                giai=giai + XD7 + r"$b^2 = a^2 - c^2 = %d - %d = %d$." % (a * a, c * c, b * b) + XD7 +
                r"Vậy phương trình chính tắc của elip là $%s$." % _pt_elip7(a * a, b * b))


def L10_C7_B22_TH120_MC_A_02(socau, dang=1):
    r"""Phương trình elip biết một đỉnh trên trục lớn và một tiêu điểm."""
    return _ra7(socau, lambda: _de_lap_elip7(2), "MC")


def L10_C7_B22_TH120_MC_A_03(socau, dang=1):
    r"""Phương trình elip biết độ dài trục lớn và tiêu cự."""
    return _ra7(socau, lambda: _de_lap_elip7(3), "MC")


def _de_truc_nho7():
    a, b, c = random.choice(ELIP7)
    kieu = random.randrange(3)
    ds = [("độ dài trục lớn", a), ("độ dài trục nhỏ", b), ("tiêu cự", c)]
    hoi = ds.pop(kieu)
    ct = [r"a^2 = b^2 + c^2 = %d + %d" % (b * b, c * c), r"b^2 = a^2 - c^2 = %d - %d" % (a * a, c * c),
          r"c^2 = a^2 - b^2 = %d - %d" % (a * a, b * b)][kieu]
    kq = 2 * hoi[1]
    return dict(dan=r"Một elip có %s bằng $%d$ và %s bằng $%d$. Tính %s của elip đó." % (ds[0][0], 2 * ds[0][1], ds[1][0], 2 * ds[1][1], hoi[0]), kq=kq,
                nh=_so_nh7(kq, [_ml(6, hoi[1]), _ml(7, abs(ds[0][1] - ds[1][1]) * 2), _ml(7, ds[0][1] + ds[1][1])]),
                giai=r"Gọi $2a$, $2b$, $2c$ lần lượt là độ dài trục lớn, độ dài trục nhỏ và tiêu cự của elip." + XD7 +
                r"$%s = %d$, suy ra %s bằng $2\cdot %d = %d$." % (ct, hoi[1] ** 2, hoi[0], hoi[1], kq))


def L10_C7_B22_TH120_SA_A_02(socau):
    r"""Trả lời ngắn: tìm yếu tố còn lại của elip khi biết hai yếu tố (cặp với MC_A)."""
    return _ra7(socau, _de_truc_nho7, "SA")


HYP7 = [(3, 4, 5), (4, 3, 5), (6, 8, 10), (8, 6, 10), (5, 12, 13), (12, 5, 13), (8, 15, 17), (15, 8, 17), (9, 12, 15), (12, 9, 15)]


def _de_lap_hyp7():
    a, b, c = random.choice(HYP7)
    s = random.choice([1, -1])
    return dict(dan=r"Hypebol có một đỉnh là $A%s$ và một tiêu điểm là $F%s$ có phương trình chính tắc là" % (_toado7(s * a, 0), _toado7(s * c, 0)), tho=True,
                kq="$%s$" % _pt_elip7(a * a, b * b, "-"),
                nh=[_ml(4, "$%s$" % _pt_elip7(a * a, c * c, "-")), _ml(2, "$%s$" % _pt_elip7(b * b, a * a, "-")), _ml(4, "$%s$" % _pt_elip7(c * c, b * b))],
                giai=r"Từ đỉnh $A$ có $a = %d$, từ tiêu điểm $F$ có $c = %d$." % (a, c) + XD7 +
                r"$b^2 = c^2 - a^2 = %d - %d = %d$." % (c * c, a * a, b * b) + XD7 +
                r"Vậy phương trình chính tắc của hypebol là $%s$." % _pt_elip7(a * a, b * b, "-"))


def L10_C7_B22_TH121_MC_A_02(socau, dang=1):
    r"""Phương trình hypebol biết một đỉnh và một tiêu điểm."""
    return _ra7(socau, _de_lap_hyp7, "MC")


def _de_yeu_to_hyp7():
    a, b, c = random.choice(HYP7)
    kieu = random.randrange(3)
    ds = [("độ dài trục thực", a), ("độ dài trục ảo", b), ("tiêu cự", c)]
    hoi = ds.pop(kieu)
    ct = [r"a^2 = c^2 - b^2 = %d - %d" % (c * c, b * b), r"b^2 = c^2 - a^2 = %d - %d" % (c * c, a * a),
          r"c^2 = a^2 + b^2 = %d + %d" % (a * a, b * b)][kieu]
    kq = 2 * hoi[1]
    return dict(dan=r"Một hypebol có %s bằng $%d$ và %s bằng $%d$. Tính %s của hypebol đó." % (ds[0][0], 2 * ds[0][1], ds[1][0], 2 * ds[1][1], hoi[0]), kq=kq,
                nh=_so_nh7(kq, [_ml(6, hoi[1]), _ml(7, abs(ds[0][1] - ds[1][1]) * 2), _ml(7, ds[0][1] + ds[1][1])]),
                giai=r"Gọi $2a$, $2b$, $2c$ lần lượt là độ dài trục thực, độ dài trục ảo và tiêu cự của hypebol." + XD7 +
                r"$%s = %d$, suy ra %s bằng $2\cdot %d = %d$." % (ct, hoi[1] ** 2, hoi[0], hoi[1], kq))


def L10_C7_B22_TH121_SA_A_01(socau):
    r"""Trả lời ngắn: tìm yếu tố còn lại của hypebol khi biết hai yếu tố (cặp với MC_A)."""
    return _ra7(socau, _de_yeu_to_hyp7, "SA")


def _de_par_chuan7():
    p = random.randint(1, 16)
    v = lambda t: r"$y^2 = %s$" % _don_thuc7(t, "x")
    return dict(dan=r"Parabol có đường chuẩn $x = %s$ có phương trình chính tắc là" % _xx7(-p / 2.0), tho=True, kq=v(2 * p),
                nh=[_ml(1, v(p)), _ml(1, v(4 * p)), _ml(3, r"$x^2 = %dy$" % (2 * p))],
                giai=r"Đường chuẩn của parabol $y^2 = 2px$ là $x = -\dfrac{p}{2}$ nên $\dfrac{p}{2} = %s$, $p = %d$." % (_xx7(p / 2.0), p) + XD7 +
                r"Vậy phương trình chính tắc của parabol là $y^2 = %dx$." % (2 * p))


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
    giai = (r"Parabol có phương trình chính tắc $y^2 = 2px$ và đi qua $M%s$ nên $%s^2 = 2p\cdot %d$." % (_toado7(x0, y0), _so7(y0), x0) + XD7 +
            r"Suy ra $2p = \dfrac{%d}{%d} = %d$." % (y0 * y0, x0, he))
    if mc:
        nh = [_ml(1 if t in (he // 2, 2 * he) else 0, v(t), True) for t in dict.fromkeys((he // 2, 2 * he, k * x0, he + 2)) if t != he]
        return dict(dan=r"Parabol có đỉnh là gốc toạ độ, tiêu điểm thuộc tia $Ox$ và đi qua điểm $M%s$ có phương trình chính tắc là" % _toado7(x0, y0),
                    tho=True, kq=v(he), nh=nh[:3], giai=giai + XD7 + r"Vậy parabol có phương trình $y^2 = %dx$." % he)
    return dict(dan=r"Parabol có phương trình chính tắc $y^2 = 2px$ đi qua điểm $M%s$. Tìm $p$." % _toado7(x0, y0), kq=he // 2,
                nh=_so_nh7(he // 2, [_ml(1, he), _ml(1, he / 4.0), _ml(1, 2 * he)]), giai=giai + XD7 + r"Vậy $p = %d$." % (he // 2))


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
    return dict(dan=r"Một chảo ăng-ten có mặt cắt qua trục là một phần của parabol. Miệng chảo rộng $%d$ cm và chảo sâu $%d$ cm. Bộ thu tín hiệu được đặt "
                    r"tại tiêu điểm của parabol. " % (2 * h, s), mc=r"Khoảng cách từ bộ thu đến đỉnh của chảo là",
                sa=r"Tính khoảng cách từ bộ thu đến đỉnh của chảo (đơn vị: cm).", kq=_xx7(p / 2.0), dv=" cm",
                nh=_so_nh7(p / 2.0, [_ml(1, p), _ml(2, 2 * p), _ml(3, h / 2.0)]),
                giai=r"Chọn hệ trục $Oxy$ có gốc $O$ là đỉnh của chảo, trục $Ox$ là trục đối xứng. Parabol có phương trình $y^2 = 2px$." + XD7 +
                r"Mép chảo là điểm $%s$ nên $%d^2 = 2p\cdot %d \Leftrightarrow p = %d$." % (_toado7(s, h), h, s, p) + XD7 +
                r"Khoảng cách từ tiêu điểm đến đỉnh là $\dfrac{p}{2} = %s$ (cm)." % _xx7(p / 2.0))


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
    return dict(dan=r"Một tháp làm mát có mặt cắt qua trục là một hypebol với phương trình $%s$, trong đó gốc toạ độ là tâm của phần thắt hẹp nhất, trục $Oy$ "
                    r"là trục của tháp và đơn vị trên mỗi trục là mét. " % _pt_elip7(a * a, b * b, "-"),
                mc=r"Đường kính của tháp tại vị trí cao hơn phần thắt hẹp nhất $%d$ m là" % y,
                sa=r"Tính đường kính của tháp tại vị trí cao hơn phần thắt hẹp nhất $%d$ m (đơn vị: mét)." % y, kq=kq, dv=" m",
                nh=_so_nh7(kq, [_ml(4, k * s), _ml(5, 2 * a), 2 * a + y]),
                giai=r"Thay $y = %d$ vào phương trình: $\dfrac{x^2}{%d} = 1 + \dfrac{%d}{%d} = \dfrac{%d}{%d}$."
                % (y, a * a, y * y, b * b, b * b + y * y, b * b) + XD7 +
                r"Suy ra $x^2 = %d$, $\left|x\right| = %d$." % ((k * s) ** 2, k * s) + XD7 + r"Đường kính của tháp là $2\cdot %d = %d$ (m)." % (k * s, kq))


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
    return dict(dan=r"Trên màn hình ra-đa có hệ trục toạ độ $Oxy$ (đơn vị trên mỗi trục là ki-lô-mét), sau $t$ giờ kể từ khi bắt đầu theo dõi, một con tàu ở vị "
                    r"trí có toạ độ $\begin{cases} x = %d %s \\ y = %d %s \end{cases}$. Một hòn đảo ở vị trí $M%s$. "
                    % (x0, _don_thuc7(U, "t", False), y0, _don_thuc7(V, "t", False), _toado7(*M)),
                mc=r"Con tàu ở gần hòn đảo nhất sau", sa=r"Hỏi sau bao nhiêu giờ thì con tàu ở gần hòn đảo nhất?", kq=t0, dv=" giờ",
                nh=_so_nh7(t0, [t0 + 1, t0 - 1, 2 * t0]),
                giai=r"Tại thời điểm $t$, tàu ở vị trí $A$ với $\overrightarrow{MA} = \left(%d %s;\ %d %s\right)$."
                % (p, _don_thuc7(U, "t", False), q, _don_thuc7(V, "t", False)) + XD7 +
                r"Tàu gần đảo nhất khi $MA$ vuông góc với đường đi của tàu, tức là $\overrightarrow{MA}\cdot\overrightarrow{u} = 0$ với $\overrightarrow{u} = %s$."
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
    return (r"Trong mặt phẳng toạ độ $Oxy$, cho tam giác $ABC$ có $A%s$, $B%s$, $C%s$." % (_toado7(*A), _toado7(*B), _toado7(*C)),
            [(r"Viết phương trình đường cao kẻ từ đỉnh $A$.", _pt_duong_thang(*cao),
              r"Đường cao kẻ từ $A$ nhận $\overrightarrow{BC} = %s$ làm vectơ pháp tuyến." % _toado7(*n) + XD7 +
              r"Phương trình: $%s$." % _pt_duong_thang(*cao)),
             (r"Viết phương trình đường trung tuyến kẻ từ đỉnh $A$.", _pt_duong_thang(*tt),
              r"Trung điểm của $BC$ là $M%s$; $\overrightarrow{AM} = %s$ là vectơ chỉ phương của đường trung tuyến." % (_toado7(*M), _toado7(*u)) + XD7 +
              r"Phương trình: $%s$." % _pt_duong_thang(*tt))])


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
    return (r"Trong mặt phẳng toạ độ $Oxy$, cho tam giác $ABC$ có $A%s$, $B%s$, $C%s$." % (_toado7(xa, ya), _toado7(*B), _toado7(*C)),
            [(r"Viết phương trình tổng quát của đường thẳng $BC$.", _pt_duong_thang(a, b, c),
              r"$\overrightarrow{BC} = %s$ nên một vectơ pháp tuyến của $BC$ là $%s$." % (_toado7(k * b, -k * a), _toado7(a, b)) + XD7 +
              r"Phương trình $BC$: $%s$." % _pt_duong_thang(a, b, c)),
             (r"Tính độ dài đường cao kẻ từ $A$ và diện tích tam giác $ABC$.", r"h = %s;\ S = %s" % (_xx7(tu / float(n)), S),
              r"Độ dài đường cao kẻ từ $A$ bằng khoảng cách từ $A$ đến $BC$:" + XD7 +
              r"$h = \dfrac{\left|%s %s %s %d\right|}{\sqrt{%s^2 + %s^2}} = \dfrac{%d}{%d} = %s$."
              % (_tich7(a, xa), _cong_tich7(b, ya), "+" if c >= 0 else "-", abs(c), _so7(a), _so7(b), tu, n, _xx7(tu / float(n))) + XD7 +
              r"$BC = \sqrt{%s^2 + %s^2} = %d$ nên $S = \dfrac{1}{2}\cdot BC\cdot h = %s$." % (_so7(k * b), _so7(-k * a), abs(k) * n, S))])


def L10_C7_TH107_TH110_TL_A_01(socau, dong=1):
    r"""Tự luận hai đơn vị kiến thức: phương trình cạnh BC; độ dài đường cao và diện tích tam giác."""
    return _tl7(socau, _de_tl_bc_kc7, dong)


def _de_tl_tron_tt7():
    a, b, u, v = _k0(-5, 5), _k0(-5, 5), _k0(-5, 5), _k0(-5, 5)
    r2 = u * u + v * v
    M = (a + u, b + v)
    p, q, _ = _rut_gon7(u, v, 0)
    c = -(p * M[0] + q * M[1])
    return (r"Trong mặt phẳng toạ độ $Oxy$, cho đường tròn $\left(C\right)$ có tâm $I%s$ và đi qua điểm $M%s$." % (_toado7(a, b), _toado7(*M)),
            [(r"Viết phương trình đường tròn $\left(C\right)$.", _tron7(a, b, r2),
              r"$R^2 = IM^2 = %s^2 + %s^2 = %d$." % (_so7(u), _so7(v), r2) + XD7 + r"Phương trình: $%s$." % _tron7(a, b, r2)),
             (r"Viết phương trình tiếp tuyến của $\left(C\right)$ tại $M$.", _pt_duong_thang(p, q, c),
              r"Tiếp tuyến tại $M$ nhận $\overrightarrow{IM} = %s$ làm vectơ pháp tuyến." % _toado7(u, v) + XD7 +
              r"Phương trình: $%s$." % _pt_duong_thang(p, q, c))])


def L10_C7_TH112_TH116_TL_A_01(socau, dong=1):
    r"""Tự luận hai đơn vị kiến thức: lập phương trình đường tròn; tiếp tuyến tại một điểm."""
    return _tl7(socau, _de_tl_tron_tt7, dong)


def _de_tl_elip_par7():
    a, b, c = random.choice(ELIP7)
    return (r"Trong mặt phẳng toạ độ $Oxy$, thực hiện các yêu cầu sau.",
            [(r"Lập phương trình chính tắc của elip $\left(E\right)$ có độ dài trục lớn bằng $%d$ và tiêu cự bằng $%d$." % (2 * a, 2 * c),
              _pt_elip7(a * a, b * b), r"$a = %d$, $c = %d$ nên $b^2 = a^2 - c^2 = %d$." % (a, c, b * b) + XD7 +
              r"Phương trình: $%s$." % _pt_elip7(a * a, b * b)),
             (r"Lập phương trình chính tắc của parabol $\left(P\right)$ có tiêu điểm trùng với tiêu điểm có hoành độ dương của $\left(E\right)$.",
              r"y^2 = %dx" % (4 * c), r"Tiêu điểm có hoành độ dương của $\left(E\right)$ là $F%s$ nên $\dfrac{p}{2} = %d$, $p = %d$." % (_toado7(c, 0), c, 2 * c)
              + XD7 + r"Phương trình: $y^2 = %dx$." % (4 * c))])


def L10_C7_TH120_TH122_TL_A_01(socau, dong=1):
    r"""Tự luận hai đơn vị kiến thức: phương trình elip; phương trình parabol có cùng tiêu điểm."""
    return _tl7(socau, _de_tl_elip_par7, dong)


def _de_tl_ham7():
    a, x0, k = random.choice([(10, 6, 8), (10, 8, 6), (15, 9, 12), (15, 12, 9)])
    b = 5 if a == 10 else random.choice([5, 10])
    y0 = b * k // a
    cao = y0 + random.choice([-1, 1, 2])
    duoc = cao < y0
    return (r"Một đường hầm có mặt cắt là nửa hình elip, mặt đường rộng $%d$ m và điểm cao nhất của hầm cách mặt đường $%d$ m. Chọn hệ trục $Oxy$ (đơn vị: mét) "
            r"có gốc $O$ là điểm chính giữa mặt đường, trục $Ox$ nằm trên mặt đường." % (2 * a, b),
            [(r"Viết phương trình của elip chứa mặt cắt đường hầm.", _pt_elip7(a * a, b * b),
              r"Elip cắt trục $Ox$ tại các điểm có hoành độ $\pm %d$ và cắt trục $Oy$ tại các điểm có tung độ $\pm %d$." % (a, b) + XD7 +
              r"Phương trình: $%s$." % _pt_elip7(a * a, b * b)),
             (r"Người ta muốn dựng một cột đèn thẳng đứng cao $%d$ m trên mặt đường, cách điểm chính giữa mặt đường $%d$ m. Cột đèn có nằm gọn trong đường hầm "
              r"không? Giải thích." % (cao, x0), r"\text{%s}" % ("Có" if duoc else "Không"),
              r"Tại $x = %d$: $\dfrac{y^2}{%d} = 1 - \dfrac{%d}{%d} = \dfrac{%d}{%d}$ nên $y = %d$ (m)."
              % (x0, b * b, x0 * x0, a * a, k * k, a * a, y0) + XD7 +
              (r"Vì $%d < %d$ nên cột đèn nằm gọn trong đường hầm." if duoc else r"Vì $%d > %d$ nên cột đèn không nằm gọn trong đường hầm.") % (cao, y0))])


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
    [r"Người ta muốn dựng một cột đèn thẳng đứng cao @1 m trên mặt đường, cách điểm chính giữa mặt đường @2 m. Cột đèn có nằm gọn trong đường hầm không? Giải thích.",
     r"Có thể dựng trong hầm một cột đèn thẳng đứng cao @1 m tại vị trí cách điểm chính giữa mặt đường @2 m được không? Vì sao?",
     r"Tại vị trí cách điểm chính giữa mặt đường @2 m, có dựng được một cột đèn thẳng đứng cao @1 m trong hầm không? Giải thích."],
    [r"Trên màn hình ra-đa có hệ trục toạ độ @1 (đơn vị trên mỗi trục là ki-lô-mét), sau @2 giờ kể từ khi bắt đầu theo dõi, một con tàu ở vị trí có toạ độ @3.",
     r"Một con tàu được theo dõi trên màn hình ra-đa có hệ trục toạ độ @1 (đơn vị trên mỗi trục là ki-lô-mét). Sau @2 giờ kể từ khi bắt đầu theo dõi, tàu ở vị trí có toạ độ @3.",
     r"Người ta theo dõi một con tàu bằng ra-đa trong hệ trục toạ độ @1 (đơn vị trên mỗi trục là ki-lô-mét). Toạ độ của tàu sau @2 giờ theo dõi là @3."],
    [r"Trên bản đồ đặt trong mặt phẳng toạ độ @1 (đơn vị: ki-lô-mét), một con đường thẳng có phương trình @2 và một trạm cứu hộ đặt tại điểm @3.",
     r"Trong mặt phẳng toạ độ @1 (đơn vị: ki-lô-mét), người ta đặt một trạm cứu hộ tại @3 gần con đường thẳng có phương trình @2.",
     r"Một trạm cứu hộ ở vị trí @3 phục vụ một con đường thẳng. Trên bản đồ có hệ trục @1 (đơn vị: ki-lô-mét), con đường có phương trình @2."],
    [r"Trên bản đồ đặt trong mặt phẳng toạ độ @1 (đơn vị: ki-lô-mét), một con đường thẳng có phương trình @2 và một trạm phát sóng đặt tại @3.",
     r"Trong mặt phẳng toạ độ @1 (đơn vị: ki-lô-mét), một trạm phát sóng đặt tại @3 gần con đường thẳng có phương trình @2.",
     r"Trên bản đồ có hệ trục @1 (đơn vị: ki-lô-mét), con đường thẳng @2 đi qua gần một trạm phát sóng đặt tại @3."],
    [r"Một trạm phát sóng đặt tại @1 có bán kính phủ sóng @2 (đơn vị: ki-lô-mét). Biết điểm @3 nằm đúng trên ranh giới vùng phủ sóng.",
     r"Vùng phủ sóng của một trạm phát sóng đặt tại @1 là hình tròn bán kính @2 (đơn vị: ki-lô-mét); vị trí xa nhất còn bắt được sóng theo một hướng là @3.",
     r"Người ta đặt một trạm phát sóng tại @1. Điểm @3 thuộc ranh giới vùng phủ sóng, vùng này có bán kính @2 (đơn vị: ki-lô-mét)."],
    [r"Một con tàu chạy thẳng theo đường có phương trình @1 trong hệ toạ độ @2 (đơn vị: km). Một hòn đảo nằm ở vị trí @3.",
     r"Trên hải đồ có hệ toạ độ @2 (đơn vị: km), một con tàu đi theo đường thẳng @1, còn một hòn đảo ở vị trí @3.",
     r"Một hòn đảo ở vị trí @3 trong hệ toạ độ @2 (đơn vị: km). Một con tàu đi qua vùng biển này theo đường thẳng có phương trình @1."],
    [r"Mặt cắt của một chảo ăng-ten có dạng parabol với phương trình @1 (đơn vị: xăng-ti-mét) trong hệ trục đã chọn.",
     r"Người ta chế tạo một chảo ăng-ten mà mặt cắt qua trục là parabol @1 trong hệ trục đã chọn (đơn vị: xăng-ti-mét).",
     r"Trong một hệ trục toạ độ có đơn vị là xăng-ti-mét, mặt cắt của một chảo thu sóng là parabol @1."],
    [r"Một đường hầm có mặt cắt là nửa hình elip, mặt đường rộng @1 m và điểm cao nhất của hầm cách mặt đường @2 m.",
     r"Mặt cắt của một đường hầm xuyên núi là nửa hình elip; mặt đường rộng @1 m, chỗ cao nhất của hầm cao @2 m.",
     r"Người ta đào một đường hầm có mặt cắt dạng nửa elip, cao nhất @2 m và mặt đường rộng @1 m."],
    [r"Một máy bay mô hình bay theo một đường tròn tâm @1 trong mặt phẳng toạ độ @2 (đơn vị trên mỗi trục là mét).",
     r"Người ta điều khiển một máy bay mô hình bay vòng quanh vị trí @1 theo một đường tròn trong mặt phẳng toạ độ @2 (đơn vị trên mỗi trục là mét).",
     r"Trong mặt phẳng toạ độ @2 (đơn vị trên mỗi trục là mét), đường bay của một máy bay mô hình là một đường tròn có tâm @1."],
    [r"Trong mặt phẳng, cho hai điểm cố định @1, @2 với @3. Tập hợp các điểm @4 thoả mãn @5 là đường nào sau đây?",
     r"Cho hai điểm cố định @1, @2 với @3. Các điểm @4 trong mặt phẳng thoả mãn @5 tạo thành đường nào sau đây?",
     r"Trong mặt phẳng, điểm @4 thay đổi sao cho @5, trong đó @1, @2 cố định và @3. Điểm @4 luôn thuộc đường nào sau đây?"],
    [r"Một chảo ăng-ten có mặt cắt qua trục là một phần của parabol. Miệng chảo rộng @1 cm và chảo sâu @2 cm.",
     r"Mặt cắt qua trục của một chảo thu sóng là một phần của parabol; đường kính miệng chảo là @1 cm, độ sâu của chảo là @2 cm.",
     r"Người ta làm một chảo ăng-ten sâu @2 cm, miệng rộng @1 cm và có mặt cắt qua trục là một phần của parabol."],
    [r"Nếu giảm bán kính phủ sóng còn @1 km thì con đường không có điểm chung nào với ranh giới vùng phủ sóng",
     r"Khi bán kính phủ sóng chỉ còn @1 km, con đường không gặp ranh giới vùng phủ sóng",
     r"Với bán kính phủ sóng @1 km, ranh giới vùng phủ sóng và con đường không có điểm chung"],
    [r"Nếu giảm bán kính phủ sóng còn @1 km thì con đường có đúng một điểm chung với ranh giới vùng phủ sóng",
     r"Khi bán kính phủ sóng chỉ còn @1 km, con đường tiếp xúc với ranh giới vùng phủ sóng",
     r"Với bán kính phủ sóng @1 km, ranh giới vùng phủ sóng và con đường có đúng một điểm chung"],
    [r"Trong các phương trình sau, phương trình nào là \textbf{phương trình tổng quát} của một đường thẳng?",
     r"Phương trình nào dưới đây là \textbf{phương trình tổng quát} của một đường thẳng?",
     r"Hãy chọn phương trình có dạng \textbf{phương trình tổng quát} của đường thẳng.",
     r"Đâu là \textbf{phương trình tổng quát} của một đường thẳng?"],
    [r"Parabol có đỉnh là gốc toạ độ, tiêu điểm thuộc tia @1 và đi qua điểm @2 có phương trình chính tắc là",
     r"Phương trình chính tắc của parabol đi qua điểm @2, có đỉnh là gốc toạ độ và tiêu điểm nằm trên tia @1 là",
     r"Một parabol có đỉnh là gốc toạ độ, tiêu điểm nằm trên tia @1. Biết parabol đi qua @2, phương trình chính tắc của nó là"],
    [r"Lập phương trình chính tắc của parabol @1 có tiêu điểm trùng với tiêu điểm có hoành độ dương của @2.",
     r"Parabol @1 có tiêu điểm là tiêu điểm có hoành độ dương của @2. Viết phương trình chính tắc của @1.",
     r"Tìm phương trình chính tắc của parabol @1, biết tiêu điểm của @1 là tiêu điểm có hoành độ dương của @2."],
    [r"Đường thẳng đi qua tiêu điểm của @1 và vuông góc với @2 cắt @3 theo một đoạn thẳng có độ dài bằng @4",
     r"Đường thẳng vuông góc với @2 tại tiêu điểm của @1 cắt @3 tại hai điểm cách nhau @4",
     r"Dây cung của @3 đi qua tiêu điểm của @1 và vuông góc với @2 có độ dài bằng @4"],
    [r"một trạm phát sóng đặt tại @1 có bán kính phủ sóng @2 km. Một con đường thẳng có phương trình @3.",
     r"người ta đặt tại @1 một trạm phát sóng có bán kính phủ sóng @2 km. Gần đó có một con đường thẳng với phương trình @3.",
     r"con đường thẳng có phương trình @3 đi qua vùng phủ sóng của một trạm phát sóng đặt tại @1, bán kính phủ sóng là @2 km."],
    [r"Với mọi điểm @1 thuộc @2, giá trị tuyệt đối của hiệu khoảng cách từ @1 đến hai tiêu điểm bằng @3",
     r"Hiệu khoảng cách từ một điểm @1 bất kì của @2 đến hai tiêu điểm có giá trị tuyệt đối bằng @3",
     r"Nếu điểm @1 nằm trên @2 thì hai khoảng cách từ @1 đến hai tiêu điểm hơn kém nhau @3"],
    [r"Đường thẳng $d$ đi qua điểm @1 và song song với đường thẳng @2 có phương trình dạng @3. Tìm @4.",
     r"Đường thẳng $d$ có phương trình dạng @3, đi qua điểm @1 và song song với đường thẳng @2. Tính @4.",
     r"Biết đường thẳng $d$ qua điểm @1, song song với đường thẳng @2 và có phương trình @3. Giá trị của @4 bằng bao nhiêu?"],
    [r"Một hypebol có độ dài trục thực bằng @1 và độ dài trục ảo bằng @2. Tính tiêu cự của hypebol đó.",
     r"Cho hypebol có trục thực dài @1, trục ảo dài @2. Tiêu cự của hypebol bằng bao nhiêu?",
     r"Tính khoảng cách giữa hai tiêu điểm của hypebol có độ dài trục thực @1 và độ dài trục ảo @2."],
    [r"Một hypebol có độ dài trục thực bằng @1 và tiêu cự bằng @2. Tính độ dài trục ảo của hypebol đó.",
     r"Cho hypebol có trục thực dài @1 và tiêu cự @2. Trục ảo của hypebol dài bao nhiêu?",
     r"Tính độ dài trục ảo của hypebol, biết trục thực dài @1 và khoảng cách giữa hai tiêu điểm bằng @2."],
    [r"Một hypebol có độ dài trục ảo bằng @1 và tiêu cự bằng @2. Tính độ dài trục thực của hypebol đó.",
     r"Cho hypebol có trục ảo dài @1 và tiêu cự @2. Trục thực của hypebol dài bao nhiêu?",
     r"Tính độ dài trục thực của hypebol, biết trục ảo dài @1 và khoảng cách giữa hai tiêu điểm bằng @2."],
    [r"Đồ thị của hàm số bậc nhất @1 là một đường thẳng. Phương trình tổng quát của đường thẳng đó là",
     r"Đường thẳng là đồ thị của hàm số @1 có phương trình tổng quát là",
     r"Viết phương trình tổng quát của đường thẳng @1.",
     r"Cho đường thẳng $d$ là đồ thị của hàm số @1. Phương trình tổng quát của $d$ là"],
    [r"Muốn đoạn đường được phủ sóng dài ít nhất @1 km thì chỉ cần bán kính phủ sóng từ @2 km trở lên",
     r"Chỉ cần bán kính phủ sóng từ @2 km trở lên thì đoạn đường được phủ sóng dài ít nhất @1 km",
     r"Để ít nhất @1 km đường được phủ sóng, chỉ cần bán kính phủ sóng không nhỏ hơn @2 km"],
    [r"Gọi đường tròn ngoại tiếp tam giác có phương trình @1. Tìm toạ độ tâm @2 của đường tròn đó.",
     r"Biết đường tròn ngoại tiếp tam giác có phương trình dạng @1. Xác định toạ độ tâm @2 của đường tròn.",
     r"Viết phương trình đường tròn ngoại tiếp tam giác dưới dạng @1 rồi tìm toạ độ tâm @2."],
    [r"Muốn đoạn đường được phủ sóng dài ít nhất @1 km thì bán kính phủ sóng phải từ @2 km trở lên",
     r"Đoạn đường được phủ sóng dài ít nhất @1 km khi bán kính phủ sóng không nhỏ hơn @2 km",
     r"Để ít nhất @1 km đường được phủ sóng, bán kính phủ sóng phải không nhỏ hơn @2 km"],
    [r"Lập phương trình chính tắc của elip có độ dài trục lớn bằng @1 và độ dài trục nhỏ bằng @2.",
     r"Elip có trục lớn dài @1 và trục nhỏ dài @2 có phương trình chính tắc là",
     r"Phương trình chính tắc của elip có độ dài trục lớn, trục nhỏ lần lượt là @1 và @2 là",
     r"Một elip có độ dài trục nhỏ bằng @2, độ dài trục lớn bằng @1. Phương trình chính tắc của elip đó là"],
    [r"Đường thẳng $d$ đi qua điểm @1 và có vectơ chỉ phương @2. Phương trình tham số của $d$ là",
     r"Phương trình tham số của đường thẳng $d$ đi qua điểm @1 với vectơ chỉ phương @2 là",
     r"Viết phương trình tham số của đường thẳng $d$ đi qua @1 và nhận @2 làm vectơ chỉ phương.",
     r"Đường thẳng $d$ có vectơ chỉ phương @2 và đi qua điểm @1. Khi đó $d$ có phương trình tham số là"],
    [r"Một cổng vòm có dạng nửa elip với chiều rộng đáy bằng @1 m và chiều cao ở giữa bằng @2 m.",
     r"Người ta xây một cổng vòm hình nửa elip, đáy rộng @1 m, điểm cao nhất ở chính giữa cách mặt đất @2 m.",
     r"Cổng vào một toà lâu đài là một vòm nửa elip có bề rộng đáy @1 m và cao @2 m ở chính giữa."],
    [r"Một elip có độ dài trục lớn bằng @1 và độ dài trục nhỏ bằng @2. Tính tiêu cự của elip đó.",
     r"Cho elip có trục lớn dài @1, trục nhỏ dài @2. Tiêu cự của elip bằng bao nhiêu?",
     r"Tính khoảng cách giữa hai tiêu điểm của elip có độ dài trục lớn @1 và độ dài trục nhỏ @2."],
    [r"Một elip có độ dài trục lớn bằng @1 và tiêu cự bằng @2. Tính độ dài trục nhỏ của elip đó.",
     r"Cho elip có trục lớn dài @1 và tiêu cự @2. Trục nhỏ của elip dài bao nhiêu?",
     r"Tính độ dài trục nhỏ của elip, biết trục lớn dài @1 và khoảng cách giữa hai tiêu điểm bằng @2."],
    [r"Một elip có độ dài trục nhỏ bằng @1 và tiêu cự bằng @2. Tính độ dài trục lớn của elip đó.",
     r"Cho elip có trục nhỏ dài @1 và tiêu cự @2. Trục lớn của elip dài bao nhiêu?",
     r"Tính độ dài trục lớn của elip, biết trục nhỏ dài @1 và khoảng cách giữa hai tiêu điểm bằng @2."],
    [r"Lập phương trình tổng quát của đường thẳng $d$ đi qua điểm @1 và có vectơ pháp tuyến @2.",
     r"Phương trình tổng quát của đường thẳng $d$ đi qua @1 với vectơ pháp tuyến @2 là",
     r"Đường thẳng $d$ đi qua điểm @1 và nhận @2 làm vectơ pháp tuyến có phương trình tổng quát là",
     r"Đường thẳng $d$ có vectơ pháp tuyến @2 và đi qua điểm @1. Tìm phương trình tổng quát của $d$."],
    [r"Bộ thu tín hiệu được đặt tại tiêu điểm của parabol. Hỏi bộ thu cách đỉnh chảo bao nhiêu?",
     r"Bộ thu tín hiệu phải đặt ở tiêu điểm của parabol. Khoảng cách từ bộ thu đến đỉnh của chảo là",
     r"Tính khoảng cách từ đỉnh chảo đến bộ thu, biết bộ thu đặt tại tiêu điểm của parabol."],
    [r"Một ô tô chạy trên con đường với tốc độ không đổi @1 km/h thì được phủ sóng trong @2 giờ",
     r"Một xe chạy trên con đường với tốc độ không đổi @1 km/h ở trong vùng phủ sóng trong @2 giờ",
     r"Thời gian được phủ sóng của một ô tô chạy trên con đường với tốc độ không đổi @1 km/h là @2 giờ"],
    [r"Lập phương trình chính tắc của hypebol có độ dài trục thực bằng @1 và tiêu cự bằng @2.",
     r"Hypebol có trục thực dài @1 và tiêu cự bằng @2 có phương trình chính tắc là",
     r"Một hypebol có tiêu cự bằng @2, độ dài trục thực bằng @1. Phương trình chính tắc của hypebol đó là",
     r"Phương trình chính tắc của hypebol với độ dài trục thực @1 và khoảng cách giữa hai tiêu điểm bằng @2 là"],
    [r"Phương trình tổng quát của đường thẳng $d$ đi qua điểm @1 và có vectơ chỉ phương @2 là",
     r"Đường thẳng $d$ đi qua @1 và nhận @2 làm vectơ chỉ phương có phương trình tổng quát là",
     r"Viết phương trình tổng quát của đường thẳng $d$ đi qua điểm @1 và có vectơ chỉ phương @2.",
     r"Đường thẳng $d$ có vectơ chỉ phương @2 và đi qua điểm @1. Khi đó $d$ có phương trình tổng quát là"],
    [r"Đường thẳng đi qua hai điểm @1 và @2 cắt trục tung tại điểm có tung độ bằng bao nhiêu?",
     r"Tính tung độ giao điểm của trục tung với đường thẳng đi qua hai điểm @1 và @2.",
     r"Cho hai điểm @1 và @2. Đường thẳng $AB$ cắt trục $Oy$ tại điểm có tung độ bằng bao nhiêu?"],
    [r"Lập phương trình chính tắc của elip @1 có độ dài trục lớn bằng @2 và tiêu cự bằng @3.",
     r"Elip @1 có trục lớn dài @2, tiêu cự @3. Viết phương trình chính tắc của @1.",
     r"Tìm phương trình chính tắc của elip @1, biết tiêu cự bằng @3 và độ dài trục lớn bằng @2."],
    [r"một trạm phát sóng đặt tại @1 có bán kính phủ sóng @2 km và một con đường thẳng @3.",
     r"có một trạm phát sóng tại @1 với bán kính phủ sóng @2 km và một con đường thẳng @3.",
     r"người ta đánh dấu vị trí @1 của một trạm phát sóng có bán kính phủ sóng @2 km và vẽ một con đường thẳng @3.",
     r"có một con đường thẳng @3 và một trạm phát sóng tại @1 với bán kính phủ sóng @2 km.",
     r"người ta biểu diễn một con đường thẳng @3 và một trạm phát sóng tại @1, bán kính phủ sóng của trạm là @2 km.",
     r"vị trí của một trạm phát sóng là @1, bán kính phủ sóng của trạm là @2 km; một con đường thẳng ở gần đó là @3.",
     r"một trạm phát sóng ở vị trí @1 phủ sóng trong bán kính @2 km, gần đó có con đường thẳng @3."],
    [r"Cho đường tròn @1 và điểm @2 thuộc @3. Lập phương trình tiếp tuyến của @3 tại $M$.",
     r"Tiếp tuyến của đường tròn @1 tại điểm @2 của $\left(C\right)$ có phương trình là",
     r"Điểm @2 thuộc đường tròn @1. Đường thẳng tiếp xúc với $\left(C\right)$ tại $M$ có phương trình là",
     r"Tìm phương trình tiếp tuyến của đường tròn @1 tại điểm @2 nằm trên $\left(C\right)$."],
    [r"Đường tròn có tâm @1 và tiếp xúc với đường thẳng @2. Tính bán kính của đường tròn.",
     r"Biết đường thẳng @2 là tiếp tuyến của đường tròn tâm @1. Bán kính của đường tròn bằng bao nhiêu?",
     r"Tính bán kính của đường tròn tâm @1 tiếp xúc với đường thẳng @2.",
     r"Đường tròn tâm @1 phải có bán kính bằng bao nhiêu để tiếp xúc với đường thẳng @2?"],
    [r"Một mảnh vườn hình elip có độ dài trục lớn bằng @1 m và độ dài trục nhỏ bằng @2 m.",
     r"Người ta làm một mảnh vườn hình elip, trục lớn dài @1 m và trục nhỏ dài @2 m.",
     r"Mảnh vườn của bác Tư có dạng hình elip với trục lớn dài @1 m, trục nhỏ dài @2 m."],
    [r"Tính đường kính của tháp tại vị trí cao hơn phần thắt hẹp nhất @1 m (đơn vị: mét).",
     r"Tại vị trí cao hơn phần thắt hẹp nhất @1 m, đường kính của tháp là bao nhiêu mét?",
     r"Hỏi ở độ cao @1 m tính từ phần thắt hẹp nhất trở lên, tháp có đường kính bao nhiêu mét?"],
    [r"Một tháp làm mát có mặt cắt qua trục là một hypebol với phương trình @1, trong đó",
     r"Mặt cắt qua trục của tháp làm mát tại một nhà máy là hypebol @1, trong đó",
     r"Người ta thiết kế một tháp làm mát với mặt cắt qua trục là hypebol có phương trình @1, trong đó"],
    [r"Đường thẳng đi qua hai điểm @1 và @2 có phương trình tổng quát dạng @3. Tìm $b$.",
     r"Biết đường thẳng $AB$ với @1 và @2 có phương trình dạng @3. Hệ số $b$ bằng bao nhiêu?",
     r"Cho @1 và @2. Phương trình đường thẳng $AB$ viết dưới dạng @3; tính $b$."],
    [r"Một trạm phát sóng đặt tại vị trí @1 (đơn vị: km) phủ sóng trong bán kính @2 km.",
     r"Người ta đặt một trạm phát sóng tại @1, sóng phủ đến mọi điểm cách trạm không quá @2 km (đơn vị trên mỗi trục: km).",
     r"Trạm phát sóng ở vị trí @1 có bán kính phủ sóng @2 km (đơn vị trên mỗi trục: km)."],
    [r"Cho hai điểm @1 và @2. Đường tròn đường kính @3 có phương trình dạng @4. Tìm @5.",
     r"Biết @4 là phương trình đường tròn đường kính @3 với @1 và @2. Tính @5.",
     r"Đường tròn nhận đoạn thẳng @3 làm đường kính, với @1 và @2, có phương trình dạng @4. Giá trị của @5 bằng bao nhiêu?"],
    [r"Có đúng @1 giá trị nguyên của @2 để đường thẳng @3 cắt @4 tại hai điểm phân biệt",
     r"Đường thẳng @3 cắt @4 tại hai điểm phân biệt với đúng @1 số nguyên @2",
     r"Số giá trị nguyên của @2 để đường thẳng @3 và @4 có hai điểm chung phân biệt là @1"],
    [r"Elip có độ dài trục lớn bằng @1 và tiêu cự bằng @2 có phương trình chính tắc là",
     r"Phương trình chính tắc của elip có trục lớn dài @1 và tiêu cự @2 là",
     r"Một elip có tiêu cự bằng @2, độ dài trục lớn bằng @1. Phương trình chính tắc của elip đó là",
     r"Viết phương trình chính tắc của elip, biết độ dài trục lớn bằng @1 và khoảng cách giữa hai tiêu điểm bằng @2."],
    [r"Đường thẳng đi qua trạm phát sóng và song song với con đường có phương trình @1",
     r"Phương trình đường thẳng qua trạm phát sóng, song song với con đường là @1",
     r"Đường thẳng @1 đi qua trạm phát sóng và song song với con đường"],
    [r"Một vòng đu quay có bán kính @1 m, điểm thấp nhất của vòng cách mặt đất @2 m.",
     r"Vòng đu quay trong một công viên có bán kính @1 m; điểm thấp nhất của vòng ở độ cao @2 m so với mặt đất.",
     r"Người ta lắp một vòng đu quay bán kính @1 m sao cho điểm thấp nhất của vòng cao hơn mặt đất @2 m."],
    [r"Hypebol có một đỉnh là @1 và một tiêu điểm là @2 có phương trình chính tắc là",
     r"Phương trình chính tắc của hypebol nhận @1 làm một đỉnh và @2 làm một tiêu điểm là",
     r"Một hypebol có tiêu điểm @2 và đỉnh @1. Phương trình chính tắc của hypebol đó là",
     r"Viết phương trình chính tắc của hypebol, biết một đỉnh là @1 và một tiêu điểm là @2."],
    [r"Elip có một đỉnh là @1 và một tiêu điểm là @2 có phương trình chính tắc là",
     r"Phương trình chính tắc của elip nhận @1 làm một đỉnh và @2 làm một tiêu điểm là",
     r"Một elip có tiêu điểm @2 và đỉnh @1. Phương trình chính tắc của elip đó là",
     r"Viết phương trình chính tắc của elip, biết một đỉnh là @1 và một tiêu điểm là @2."],
    [r"Với mọi điểm @1 thuộc @2, tổng khoảng cách từ @1 đến hai tiêu điểm bằng @3",
     r"Tổng khoảng cách từ một điểm @1 bất kì của @2 đến hai tiêu điểm bằng @3",
     r"Nếu điểm @1 nằm trên @2 thì tổng khoảng cách từ @1 đến hai tiêu điểm của @2 là @3"],
    [r"Có bao nhiêu số nguyên dương @1 để @2 là phương trình của một đường tròn?",
     r"Đếm số các số nguyên dương @1 sao cho phương trình @2 biểu diễn một đường tròn.",
     r"Phương trình @2 là phương trình đường tròn với bao nhiêu giá trị nguyên dương của @1?"],
    [r"Trong mặt phẳng toạ độ @1, cho đường tròn @2 có tâm @3 và đi qua điểm @4.",
     r"Cho đường tròn @2 tâm @3 đi qua điểm @4 trong mặt phẳng toạ độ @1.",
     r"Trong mặt phẳng toạ độ @1, điểm @4 nằm trên đường tròn @2 có tâm @3."],
    [r"Phương trình nào sau đây là phương trình chính tắc của \textbf{hypebol}?",
     r"Phương trình chính tắc của \textbf{hypebol} là phương trình nào dưới đây?",
     r"Trong các phương trình sau, đâu là phương trình chính tắc của \textbf{hypebol}?"],
    [r"Phương trình nào sau đây là phương trình chính tắc của \textbf{parabol}?",
     r"Phương trình chính tắc của \textbf{parabol} là phương trình nào dưới đây?",
     r"Trong các phương trình sau, đâu là phương trình chính tắc của \textbf{parabol}?"],
    [r"Trong mặt phẳng toạ độ @1 cho đường thẳng @2, đường thẳng @3 và điểm @4.",
     r"Cho hai đường thẳng @2, @3 và điểm @4 trong mặt phẳng toạ độ @1.",
     r"Trong mặt phẳng với hệ toạ độ @1, xét hai đường thẳng @2, @3 và điểm @4."],
    [r"Tính khoảng cách ngắn nhất từ hòn đảo đến đường đi của tàu (đơn vị: km).",
     r"Khoảng cách nhỏ nhất từ đảo đến đường đi của tàu là bao nhiêu ki-lô-mét?",
     r"Hỏi đường đi của tàu cách đảo bao nhiêu ki-lô-mét?"],
    [r"Đường tròn đi qua ba điểm @1, @2, @3 có tâm @4 và bán kính @5. Tính @6.",
     r"Gọi @4 là tâm và @5 là bán kính của đường tròn đi qua ba điểm @1, @2, @3. Giá trị của @6 bằng bao nhiêu?",
     r"Tam giác có ba đỉnh @1, @2, @3 nội tiếp đường tròn tâm @4, bán kính @5. Tính @6."],
    [r"Đường tròn có tâm @1 và đi qua điểm @2 có phương trình dạng @3. Tìm @4.",
     r"Biết đường tròn tâm @1 đi qua điểm @2 và có phương trình @3. Tính @4.",
     r"Cho hai điểm @1 và @2. Đường tròn tâm $I$, bán kính $IM$ có phương trình dạng @3. Giá trị của @4 bằng bao nhiêu?"],
    [r"Tính số đo góc giữa hai đường thẳng @1 và @2 (đơn vị: độ, chỉ ghi số).",
     r"Góc giữa hai đường thẳng @1 và @2 có số đo bằng bao nhiêu độ?",
     r"Hai đường thẳng @1 và @2 tạo với nhau một góc bao nhiêu độ?"],
    [r"Hai đường thẳng @1 và @2 cắt nhau tại điểm có hoành độ bằng bao nhiêu?",
     r"Tính hoành độ giao điểm của hai đường thẳng @1 và @2.",
     r"Giao điểm của hai đường thẳng @1 và @2 có hoành độ bằng bao nhiêu?"],
    [r"Có đúng @1 số nguyên dương @2 để @3 là phương trình của một đường tròn",
     r"Phương trình @3 là phương trình đường tròn với đúng @1 giá trị nguyên dương của @2",
     r"Số các số nguyên dương @2 để phương trình @3 biểu diễn một đường tròn là @1"],
    [r"Parabol có phương trình @1 có tiêu điểm trùng với một tiêu điểm của @2",
     r"Tiêu điểm của parabol @1 cũng là một tiêu điểm của @2",
     r"Parabol @1 và đường @2 có chung một tiêu điểm"],
    [r"Lập phương trình đường tròn có tâm @1 và tiếp xúc với đường thẳng @2.",
     r"Đường tròn tâm @1 tiếp xúc với đường thẳng @2 có phương trình là",
     r"Tìm phương trình đường tròn tâm @1 sao cho đường thẳng @2 là một tiếp tuyến của nó.",
     r"Đường thẳng @2 tiếp xúc với đường tròn tâm @1. Phương trình của đường tròn đó là"],
    [r"Phương trình nào sau đây là phương trình chính tắc của \textbf{elip}?",
     r"Phương trình chính tắc của \textbf{elip} là phương trình nào dưới đây?",
     r"Trong các phương trình sau, đâu là phương trình chính tắc của \textbf{elip}?"],
    [r"Hai đường thẳng @1 và @2 cắt nhau tại điểm có tung độ bằng bao nhiêu?",
     r"Tính tung độ giao điểm của hai đường thẳng @1 và @2.",
     r"Giao điểm của hai đường thẳng @1 và @2 có tung độ bằng bao nhiêu?"],
    [r"Lập phương trình tổng quát của đường thẳng đi qua hai điểm @1 và @2.",
     r"Đường thẳng $AB$ với @1 và @2 có phương trình tổng quát là",
     r"Trong mặt phẳng toạ độ, cho @1 và @2. Phương trình tổng quát của đường thẳng $AB$ là",
     r"Tìm phương trình tổng quát của đường thẳng chứa hai điểm @1 và @2."],
    [r"Đường tròn @1 đi qua hai điểm @2, @3 và có tâm thuộc đường thẳng @4.",
     r"Cho đường tròn @1 có tâm nằm trên đường thẳng @4 và đi qua hai điểm @2, @3.",
     r"Biết hai điểm @2, @3 thuộc đường tròn @1 và tâm của đường tròn nằm trên đường thẳng @4."],
    [r"Lập phương trình đường trung trực của đoạn thẳng $AB$ với @1 và @2.",
     r"Cho hai điểm @1 và @2. Đường trung trực của đoạn thẳng $AB$ có phương trình là",
     r"Tập hợp các điểm cách đều hai điểm @1 và @2 là đường thẳng có phương trình",
     r"Tìm phương trình đường trung trực của đoạn thẳng nối hai điểm @1 và @2."],
    [r"Khoảng cách giữa hai đường thẳng song song @1 và @2 bằng bao nhiêu?",
     r"Tính khoảng cách giữa hai đường thẳng song song @1 và @2.",
     r"Hai đường thẳng song song @1 và @2 cách nhau một khoảng bằng bao nhiêu?"],
    [r"Ranh giới vùng phủ sóng là đường tròn có phương trình @1. Tính @2.",
     r"Biết đường tròn ranh giới vùng phủ sóng có phương trình dạng @1. Hệ số @2 bằng bao nhiêu?",
     r"Viết phương trình đường tròn là ranh giới vùng phủ sóng dưới dạng @1. Tìm @2."],
    [r"Phương trình tổng quát của đường thẳng đi qua hai điểm @1 và @2 là",
     r"Đường thẳng cắt hai trục toạ độ tại @1 và @2 có phương trình tổng quát là",
     r"Cho hai điểm @1 và @2 nằm trên hai trục toạ độ. Phương trình tổng quát của đường thẳng $AB$ là",
     r"Tìm phương trình tổng quát của đường thẳng $AB$ với @1 và @2."],
    [r"Cho hai điểm @1 và @2. Đường tròn đường kính @3 có phương trình là",
     r"Đường tròn nhận đoạn thẳng @3 làm đường kính, với @1 và @2, có phương trình là",
     r"Phương trình đường tròn đường kính @3 với @1 và @2 là",
     r"Viết phương trình đường tròn đường kính @3, biết @1 và @2."],
    [r"Cho hypebol @1 có hai tiêu điểm @2, @3 và @4 là một điểm thuộc @5.",
     r"Cho điểm @4 nằm trên hypebol @1; hai tiêu điểm của @5 là @2, @3.",
     r"Gọi @2, @3 là hai tiêu điểm của hypebol @1 và @4 là một điểm bất kì trên @5."],
    [r"Tính chiều cao của cổng tại vị trí cách tâm đáy @1 m (đơn vị: m).",
     r"Tại điểm cách tâm của đáy @1 m, cổng cao bao nhiêu mét?",
     r"Hỏi ở vị trí cách điểm chính giữa đáy @1 m thì cổng cao bao nhiêu mét?"],
    [r"Vectơ nào sau đây là một vectơ chỉ phương của đường thẳng @1: @2?",
     r"Đường thẳng @1: @2 nhận vectơ nào dưới đây làm một vectơ chỉ phương?",
     r"Một vectơ chỉ phương của đường thẳng @1: @2 là"],
    [r"Đường kính của tháp tại vị trí cao hơn phần thắt hẹp nhất @1 m là",
     r"Tại vị trí cao hơn phần thắt hẹp nhất @1 m, tháp có đường kính bằng",
     r"Hỏi ở độ cao @1 m tính từ phần thắt hẹp nhất trở lên, đường kính của tháp là bao nhiêu mét?"],
    [r"Phương trình tham số của đường thẳng đi qua hai điểm @1 và @2 là",
     r"Đường thẳng $AB$ với @1 và @2 có phương trình tham số là",
     r"Viết phương trình tham số của đường thẳng $AB$, biết @1 và @2.",
     r"Cho hai điểm @1 và @2. Đường thẳng đi qua hai điểm đó có phương trình tham số là"],
    [r"Phương trình đường trung tuyến kẻ từ đỉnh @1 có dạng @2. Tìm @3.",
     r"Đường trung tuyến đi qua đỉnh @1 của tam giác có phương trình dạng @2. Tính @3.",
     r"Biết @2 là phương trình đường trung tuyến kẻ từ @1. Giá trị của @3 bằng bao nhiêu?"],
    [r"Phương trình nào sau đây là phương trình chính tắc của một elip?",
     r"Trong các phương trình dưới đây, đâu là phương trình chính tắc của elip?",
     r"Hãy chọn phương trình chính tắc của một elip."],
    [r"Trục hoành cắt đường tròn @1 theo một dây cung có độ dài bằng @2",
     r"Độ dài dây cung mà @1 chắn trên trục hoành bằng @2",
     r"Đường tròn @1 cắt trục hoành tại hai điểm cách nhau một khoảng bằng @2"],
    [r"Đường tròn tâm @1 đi qua hai tiêu điểm của @2 có phương trình @3",
     r"Phương trình đường tròn tâm @1 đi qua hai tiêu điểm của @2 là @3",
     r"Hai tiêu điểm của @2 nằm trên đường tròn tâm @1 có phương trình @3"],
    [r"Đường tròn $\left(C\right)$ cắt trục $Ox$ tại hai điểm phân biệt",
     r"Trục $Ox$ và đường tròn $\left(C\right)$ có đúng hai điểm chung",
     r"Có đúng hai điểm của đường tròn $\left(C\right)$ nằm trên trục $Ox$"],
    [r"Viết phương trình đường tròn tâm @1, tiếp xúc với con đường @2.",
     r"Lập phương trình đường tròn có tâm @1 và nhận @2 làm tiếp tuyến.",
     r"Tìm phương trình đường tròn tâm @1 sao cho @2 tiếp xúc với đường tròn đó."],
    [r"Viết phương trình đường thẳng @1 đi qua @2 và song song với @3.",
     r"Lập phương trình đường thẳng @1 qua @2, song song với @3.",
     r"Tìm phương trình của đường thẳng @1, biết @1 song song với @3 và đi qua @2."],
    [r"Đường tròn tâm @1, bán kính @2 có phương trình dạng @3. Tìm @4.",
     r"Biết @3 là phương trình đường tròn có tâm @1 và bán kính @2. Tính @4.",
     r"Phương trình đường tròn tâm @1, bán kính @2 viết dưới dạng @3. Giá trị của @4 bằng bao nhiêu?"],
    [r"Cho elip @1 có hai tiêu điểm @2, @3 và @4 là một điểm thuộc @5.",
     r"Cho điểm @4 nằm trên elip @1; hai tiêu điểm của @5 là @2, @3.",
     r"Gọi @2, @3 là hai tiêu điểm của elip @1 và @4 là một điểm bất kì trên @5."],
    [r"Viết phương trình đường tròn @1 có tâm @2 và tiếp xúc với @3.",
     r"Lập phương trình đường tròn @1 tâm @2, nhận @3 làm tiếp tuyến.",
     r"Đường tròn @1 có tâm @2 và tiếp xúc với @3. Tìm phương trình của @1."],
    [r"Vectơ nào sau đây là một vectơ pháp tuyến của đường thẳng @1?",
     r"Đường thẳng @1 nhận vectơ nào dưới đây làm một vectơ pháp tuyến?",
     r"Cho đường thẳng @1. Vectơ nào sau đây là vectơ pháp tuyến của đường thẳng đó?",
     r"Một vectơ pháp tuyến của đường thẳng @1 là"],
    [r"Khoảng cách từ điểm @1 đến đường thẳng @2: @3 bằng bao nhiêu?",
     r"Tính khoảng cách từ điểm @1 đến đường thẳng @2: @3.",
     r"Điểm @1 cách đường thẳng @2: @3 một khoảng bằng bao nhiêu?"],
    [r"Tính khoảng cách từ tiêu điểm đến đường chuẩn của parabol @1.",
     r"Tiêu điểm của parabol @1 cách đường chuẩn một khoảng bằng bao nhiêu?",
     r"Khoảng cách giữa tiêu điểm và đường chuẩn của parabol @1 bằng bao nhiêu?"],
    [r"Đường trung tuyến kẻ từ @1 của tam giác @2 có phương trình @3",
     r"Phương trình đường trung tuyến đi qua đỉnh @1 của tam giác @2 là @3",
     r"Trong tam giác @2, đường trung tuyến xuất phát từ @1 nằm trên đường thẳng @3"],
    [r"Đường tròn $\left(C\right)$ không có điểm chung với trục $Ox$",
     r"Đường tròn $\left(C\right)$ không cắt và không tiếp xúc với trục $Ox$",
     r"Trục $Ox$ và đường tròn $\left(C\right)$ không có điểm chung nào"],
    [r"Phương trình nào sau đây là phương trình của một đường tròn?",
     r"Trong các phương trình dưới đây, phương trình nào biểu diễn một đường tròn?",
     r"Hãy chọn phương trình của một đường tròn.",
     r"Phương trình nào dưới đây xác định một đường tròn trong mặt phẳng toạ độ?"],
    [r"Tính độ dài đoạn đường nằm trong vùng phủ sóng (đơn vị: km).",
     r"Đoạn đường được phủ sóng dài bao nhiêu ki-lô-mét?",
     r"Hỏi có bao nhiêu ki-lô-mét của con đường nằm trong vùng phủ sóng?"],
    [r"Parabol có phương trình chính tắc @1 đi qua điểm @2. Tìm @3.",
     r"Biết điểm @2 thuộc parabol @1. Tính @3.",
     r"Tìm @3 để parabol @1 đi qua điểm @2."],
    [r"Đường thẳng đi qua @1 và song song với @2 có phương trình @3",
     r"Phương trình đường thẳng qua @1, song song với @2 là @3",
     r"Đường thẳng @3 đi qua @1 và song song với @2"],
    [r"Đường thẳng đi qua @1 và vuông góc với @2 có phương trình @3",
     r"Phương trình đường thẳng qua @1, vuông góc với @2 là @3",
     r"Đường thẳng @3 đi qua @1 và vuông góc với @2"],
    [r"Điểm @1 thuộc @2 và cách tiêu điểm của @3 một khoảng bằng @4",
     r"Điểm @1 nằm trên @2 và khoảng cách từ điểm đó đến tiêu điểm của @3 là @4",
     r"Điểm @1 là một điểm của @2, cách tiêu điểm của @3 một khoảng @4"],
    [r"Con đường cắt ranh giới vùng phủ sóng tại hai điểm phân biệt",
     r"Con đường và ranh giới vùng phủ sóng có hai điểm chung",
     r"Ranh giới vùng phủ sóng cắt con đường tại hai điểm khác nhau"],
    [r"Lập phương trình đường thẳng đi qua @1 và vuông góc với @2.",
     r"Viết phương trình đường thẳng qua @1, vuông góc với @2.",
     r"Tìm phương trình của đường thẳng đi qua @1 và có phương vuông góc với @2."],
    [r"Khoảng cách lớn nhất từ điểm @1 đến một điểm của @2 bằng @3",
     r"Điểm của @2 xa @1 nhất cách điểm đó một khoảng bằng @3",
     r"Khi một điểm di chuyển trên @2, khoảng cách từ @1 đến điểm đó lớn nhất bằng @3"],
    [r"Khoảng cách nhỏ nhất từ điểm @1 đến một điểm của @2 bằng @3",
     r"Điểm của @2 gần @1 nhất cách điểm đó một khoảng bằng @3",
     r"Khi một điểm di chuyển trên @2, khoảng cách từ @1 đến điểm đó nhỏ nhất bằng @3"],
    [r"Trong mặt phẳng toạ độ @1, cho tam giác @2 với @3, @4, @5.",
     r"Cho tam giác @2 có toạ độ các đỉnh là @3, @4, @5 trong mặt phẳng @1.",
     r"Trong mặt phẳng với hệ toạ độ @1, xét tam giác @2 có @3, @4, @5.",
     r"Các điểm @3, @4, @5 là ba đỉnh của tam giác @2 trong mặt phẳng toạ độ @1.",
     r"Trong mặt phẳng toạ độ @1, tam giác @2 có ba đỉnh là @3, @4, @5.",
     r"Trong mặt phẳng toạ độ @1, lấy ba điểm @3, @4, @5 làm ba đỉnh của tam giác @2.",
     r"Tam giác @2 được vẽ trong mặt phẳng toạ độ @1 với ba đỉnh @3, @4, @5."],
    [r"Tính khoảng cách từ bộ thu đến đỉnh của chảo (đơn vị: cm).",
     r"Bộ thu cách đỉnh của chảo bao nhiêu xăng-ti-mét?",
     r"Hỏi phải đặt bộ thu cách đỉnh của chảo bao nhiêu xăng-ti-mét?"],
    [r"Trong mặt phẳng toạ độ @1, cho tam giác @2 có @3, @4, @5.",
     r"Cho tam giác @2 có toạ độ các đỉnh là @3, @4, @5 trong mặt phẳng @1.",
     r"Trong mặt phẳng với hệ toạ độ @1, xét tam giác @2 với @3, @4, @5.",
     r"Các điểm @3, @4, @5 là ba đỉnh của tam giác @2 trong mặt phẳng toạ độ @1.",
     r"Trong mặt phẳng toạ độ @1, tam giác @2 có ba đỉnh là @3, @4, @5.",
     r"Trong mặt phẳng toạ độ @1, lấy ba điểm @3, @4, @5 làm ba đỉnh của tam giác @2.",
     r"Tam giác @2 được vẽ trong mặt phẳng toạ độ @1 với ba đỉnh @3, @4, @5."],
    [r"Đường thẳng @1: @2 có một vectơ chỉ phương là @3. Tìm @4.",
     r"Biết @3 là một vectơ chỉ phương của đường thẳng @1: @2. Tính @4.",
     r"Tìm @4 để vectơ @3 là một vectơ chỉ phương của đường thẳng @1: @2."],
    [r"Đường tròn có tâm @1 và đi qua điểm @2 có phương trình là",
     r"Phương trình đường tròn tâm @1 đi qua điểm @2 là",
     r"Cho hai điểm @1 và @2. Đường tròn tâm $I$, bán kính $IM$ có phương trình là",
     r"Viết phương trình đường tròn tâm @1, biết điểm @2 thuộc đường tròn."],
    [r"Tiếp tuyến của @1 tại @2 có phương trình dạng @3. Tìm @4.",
     r"Biết @3 là phương trình tiếp tuyến của @1 tại @2. Tính @4.",
     r"Đường thẳng @3 tiếp xúc với @1 tại @2. Giá trị của @4 bằng bao nhiêu?"],
    [r"Trong mặt phẳng toạ độ @1, cho đường thẳng @2 và điểm @3.",
     r"Cho đường thẳng @2 và điểm @3 trong mặt phẳng toạ độ @1.",
     r"Trong mặt phẳng với hệ toạ độ @1, xét điểm @3 và đường thẳng @2.",
     r"Trong mặt phẳng toạ độ @1, cho điểm @3 và đường thẳng @2.",
     r"Xét mặt phẳng toạ độ @1 có đường thẳng @2 và điểm @3.",
     r"Cho điểm @3 cùng với đường thẳng @2 trong mặt phẳng toạ độ @1.",
     r"Trong mặt phẳng toạ độ @1, người ta vẽ đường thẳng @2 và lấy điểm @3."],
    [r"Có đúng hai điểm thuộc trục @1 cách @2 một khoảng bằng @3",
     r"Trên trục @1 có đúng hai điểm mà khoảng cách đến @2 bằng @3",
     r"Số điểm thuộc trục @1 và cách @2 một khoảng bằng @3 là hai"],
    [r"Có đúng một điểm thuộc trục @1 cách @2 một khoảng bằng @3",
     r"Trên trục @1 có đúng một điểm mà khoảng cách đến @2 bằng @3",
     r"Số điểm thuộc trục @1 và cách @2 một khoảng bằng @3 là một"],
    [r"Ranh giới vùng phủ sóng là đường tròn có phương trình @1}",
     r"Đường tròn ranh giới của vùng phủ sóng có phương trình @1}",
     r"Phương trình của đường tròn giới hạn vùng phủ sóng là @1}"],
    [r"Tính khoảng cách ngắn nhất từ trạm cứu hộ tới con đường.",
     r"Khoảng cách ngắn nhất từ trạm cứu hộ đến con đường là",
     r"Hỏi trạm cứu hộ cách con đường bao nhiêu ki-lô-mét?"],
    [r"Trong mặt phẳng toạ độ @1 cho điểm @2 và đường thẳng @3.",
     r"Cho điểm @2 và đường thẳng @3 trong mặt phẳng toạ độ @1.",
     r"Trong mặt phẳng với hệ toạ độ @1, xét điểm @2 và đường thẳng @3."],
    [r"Điểm @1 nằm trong, nằm trên hay nằm ngoài đường tròn @2?",
     r"Xét vị trí của điểm @1 đối với đường tròn @2 (nằm trong, nằm trên hay nằm ngoài).",
     r"Hỏi gốc toạ độ @1 ở bên trong, ở trên hay ở bên ngoài đường tròn @2?"],
    [r"Phương trình đường cao kẻ từ đỉnh @1 có dạng @2. Tìm @3.",
     r"Đường cao đi qua đỉnh @1 của tam giác có phương trình dạng @2. Tính @3.",
     r"Biết @2 là phương trình đường cao kẻ từ @1. Giá trị của @3 bằng bao nhiêu?"],
    [r"Khoảng cách giữa hai đường thẳng song song @1 và @2 bằng",
     r"Hai đường thẳng song song @1 và @2 cách nhau một khoảng bằng",
     r"Tính khoảng cách giữa hai đường thẳng song song @1 và @2."],
    [r"Giá trị của @1 để ba đường thẳng cùng đi qua một điểm là",
     r"Ba đường thẳng đó đồng quy khi @1 bằng",
     r"Với giá trị nào của @1 thì ba đường thẳng đã cho đồng quy?"],
    [r"Tính độ dài đường cao kẻ từ @1 và diện tích tam giác @2.",
     r"Đường cao kẻ từ @1 dài bao nhiêu? Tính diện tích tam giác @2.",
     r"Tìm độ dài đường cao kẻ từ đỉnh @1, từ đó suy ra diện tích tam giác @2."],
    [r"Trong mặt phẳng toạ độ @1, cho đường tròn @2 và elip @3.",
     r"Cho đường tròn @2 và elip @3 trong mặt phẳng toạ độ @1.",
     r"Trong mặt phẳng với hệ toạ độ @1, xét đường tròn @2 và elip @3.",
     r"Trong mặt phẳng toạ độ @1, cho elip @3 và đường tròn @2.",
     r"Xét mặt phẳng toạ độ @1 có đường tròn @2 và elip @3.",
     r"Cho elip @3 cùng với đường tròn @2 trong mặt phẳng toạ độ @1.",
     r"Trong mặt phẳng toạ độ @1, người ta vẽ đường tròn @2 và elip @3."],
    [r"Lập phương trình chính tắc của parabol có tiêu điểm @1.",
     r"Parabol có tiêu điểm @1 có phương trình chính tắc là",
     r"Phương trình chính tắc của parabol nhận @1 làm tiêu điểm là",
     r"Điểm @1 là tiêu điểm của parabol có phương trình chính tắc nào sau đây?"],
    [r"Đường tròn đi qua ba điểm @1, @2, @3 có phương trình là",
     r"Phương trình đường tròn chứa cả ba điểm @1, @2, @3 là",
     r"Viết phương trình đường tròn đi qua gốc toạ độ @1 và hai điểm @2, @3."],
    [r"Tính bán kính của đường tròn đi qua ba điểm @1, @2, @3.",
     r"Đường tròn chứa cả ba điểm @1, @2, @3 có bán kính bằng bao nhiêu?",
     r"Tìm bán kính đường tròn đi qua gốc toạ độ @1 và hai điểm @2, @3."],
    [r"Khoảng cách từ tiêu điểm đến đường chuẩn của @1 bằng @2",
     r"Tiêu điểm của @1 cách đường chuẩn một khoảng bằng @2",
     r"Tham số tiêu của @1 bằng @2"],
    [r"Tìm @1 để đường thẳng @2 song song với đường thẳng @3.",
     r"Đường thẳng @2 song song với đường thẳng @3 khi",
     r"Với giá trị nào của @1 thì hai đường thẳng @2 và @3 song song với nhau?",
     r"Giá trị của @1 để đường thẳng @2 song song với đường thẳng @3 là"],
    [r"Tìm @1 để đường thẳng @2 vuông góc với đường thẳng @3.",
     r"Đường thẳng @2 vuông góc với đường thẳng @3 khi @1 bằng bao nhiêu?",
     r"Với giá trị nào của @1 thì hai đường thẳng @2 và @3 vuông góc với nhau?",
     r"Tính giá trị của @1 để đường thẳng @2 vuông góc với đường thẳng @3."],
    [r"Lập phương trình đường tròn đi qua ba điểm @1, @2, @3.",
     r"Đường tròn đi qua ba điểm @1, @2, @3 có phương trình là",
     r"Đường tròn ngoại tiếp tam giác có ba đỉnh @1, @2, @3 có phương trình là",
     r"Tìm phương trình đường tròn chứa cả ba điểm @1, @2, @3."],
    [r"Parabol có đường chuẩn @1 có phương trình chính tắc là",
     r"Phương trình chính tắc của parabol nhận đường thẳng @1 làm đường chuẩn là",
     r"Đường thẳng @1 là đường chuẩn của parabol có phương trình chính tắc nào sau đây?",
     r"Viết phương trình chính tắc của parabol, biết đường chuẩn là @1."],
    [r"Khoảng cách từ trạm phát sóng đến con đường bằng @1 km",
     r"Trạm phát sóng cách con đường @1 km",
     r"Con đường cách trạm phát sóng một khoảng bằng @1 km"],
    [r"Lập phương trình đường tròn có tâm @1 và bán kính @2.",
     r"Đường tròn tâm @1, bán kính @2 có phương trình là",
     r"Phương trình của đường tròn có tâm @1 và có bán kính @2 là",
     r"Tìm phương trình đường tròn nhận @1 làm tâm và có bán kính @2."],
    [r"Viết phương trình đường tròn ranh giới vùng phủ sóng.",
     r"Lập phương trình đường tròn là ranh giới của vùng phủ sóng.",
     r"Ranh giới vùng phủ sóng là một đường tròn. Tìm phương trình của đường tròn đó."],
    [r"Điểm @1 có nằm trong vùng phủ sóng không? Giải thích.",
     r"Một người đứng ở vị trí @1 có bắt được sóng của trạm không? Vì sao?",
     r"Hỏi vị trí @1 có thuộc vùng phủ sóng không? Giải thích."],
    [r"Đường thẳng @1 có một vectơ pháp tuyến là @2. Tìm @3.",
     r"Biết @2 là một vectơ pháp tuyến của đường thẳng @1. Tính @3.",
     r"Tìm @3 để vectơ @2 là một vectơ pháp tuyến của đường thẳng @1.",
     r"Vectơ @2 là một vectơ pháp tuyến của đường thẳng @1. Giá trị của @3 bằng bao nhiêu?"],
    [r"Đường thẳng nào sau đây song song với đường thẳng @1?",
     r"Trong các đường thẳng dưới đây, đường thẳng nào song song với @1?",
     r"Đường thẳng @1 song song với đường thẳng nào sau đây?",
     r"Hãy chọn đường thẳng song song với đường thẳng @1."],
    [r"Đường thẳng nào sau đây vuông góc với đường thẳng @1?",
     r"Trong các đường thẳng dưới đây, đường thẳng nào vuông góc với @1?",
     r"Đường thẳng @1 vuông góc với đường thẳng nào sau đây?",
     r"Hãy chọn đường thẳng vuông góc với đường thẳng @1."],
    [r"Hỏi sau bao nhiêu giờ thì con tàu ở gần hòn đảo nhất?",
     r"Khoảng cách từ tàu đến đảo nhỏ nhất sau bao nhiêu giờ?",
     r"Tính thời gian (giờ) kể từ khi bắt đầu theo dõi đến lúc tàu ở gần đảo nhất."],
    [r"Trong mặt phẳng toạ độ @1, thực hiện các yêu cầu sau.",
     r"Giải các bài toán sau trong mặt phẳng toạ độ @1.",
     r"Xét mặt phẳng toạ độ @1. Em hãy làm các ý sau."],
    [r"Đường tròn tâm @1 tiếp xúc với @2 có bán kính bằng @3",
     r"Bán kính của đường tròn tâm @1 tiếp xúc với @2 là @3",
     r"Nếu đường tròn tâm @1 tiếp xúc với @2 thì bán kính của nó bằng @3"],
    [r"Đường cao kẻ từ @1 của tam giác @2 có phương trình @3",
     r"Phương trình đường cao đi qua đỉnh @1 của tam giác @2 là @3",
     r"Trong tam giác @2, đường cao xuất phát từ @1 nằm trên đường thẳng @3"],
    [r"Đường trung trực của đoạn thẳng @1 có phương trình @2",
     r"Phương trình đường trung trực của @1 là @2",
     r"Tập hợp các điểm cách đều hai đầu mút của đoạn thẳng @1 là đường thẳng @2"],
    [r"Lập phương trình đường trung trực của đoạn thẳng @1.",
     r"Viết phương trình đường trung trực của đoạn thẳng @1.",
     r"Tìm phương trình của đường thẳng vuông góc với @1 tại trung điểm của @1."],
    [r"Tính bán kính @1 của đường tròn ngoại tiếp tam giác.",
     r"Đường tròn ngoại tiếp tam giác có bán kính @1 bằng bao nhiêu?",
     r"Tìm bán kính @1 của đường tròn đi qua ba đỉnh của tam giác."],
    [r"Viết phương trình đường tròn ngoại tiếp tam giác @1.",
     r"Lập phương trình đường tròn đi qua ba đỉnh của tam giác @1.",
     r"Tìm phương trình của đường tròn ngoại tiếp tam giác @1."],
    [r"Góc giữa hai đường thẳng @1 và @2 bằng bao nhiêu độ?",
     r"Tính số đo (độ) của góc giữa hai đường thẳng @1 và @2.",
     r"Hai đường thẳng @1 và @2 tạo với nhau một góc bao nhiêu độ?"],
    [r"Bộ thu tín hiệu được đặt tại tiêu điểm của parabol.",
     r"Người ta đặt bộ thu tín hiệu ở tiêu điểm của parabol.",
     r"Vị trí đặt bộ thu tín hiệu là tiêu điểm của parabol."],
    [r"Đường tròn @1 cắt trục hoành tại hai điểm phân biệt",
     r"Trục hoành và đường tròn @1 có hai điểm chung phân biệt",
     r"Có hai điểm phân biệt vừa thuộc @1 vừa thuộc trục hoành"],
    [r"Xét vị trí tương đối của hai đường thẳng @1 và @2.",
     r"Hai đường thẳng @1 và @2 có vị trí tương đối nào sau đây?",
     r"Cho hai đường thẳng @1 và @2. Xác định vị trí tương đối của chúng.",
     r"Vị trí tương đối của hai đường thẳng @1 và @2 là"],
    [r"Khoảng cách từ điểm @1 đến đường thẳng @2: @3 bằng",
     r"Điểm @1 cách đường thẳng @2: @3 một khoảng bằng",
     r"Tính khoảng cách từ điểm @1 đến đường thẳng @2: @3."],
    [r"Viết phương trình đường trung tuyến kẻ từ đỉnh @1.",
     r"Lập phương trình đường trung tuyến đi qua đỉnh @1 của tam giác.",
     r"Tìm phương trình đường trung tuyến của tam giác xuất phát từ @1."],
    [r"Viết phương trình của elip chứa mặt cắt đường hầm.",
     r"Lập phương trình đường elip chứa mặt cắt của hầm.",
     r"Mặt cắt đường hầm là một nửa của elip nào? Viết phương trình của elip đó."],
    [r"Trong mặt phẳng toạ độ @1, cho hai đường @2 và @3.",
     r"Cho hai đường @2 và @3 trong mặt phẳng toạ độ @1.",
     r"Trong mặt phẳng với hệ toạ độ @1, xét hai đường @2 và @3.",
     r"Xét hai đường @2 và @3 trong mặt phẳng toạ độ @1.",
     r"Trong mặt phẳng toạ độ @1, người ta vẽ hai đường @2 và @3.",
     r"Trong mặt phẳng toạ độ @1 có hai đường cong @2 và @3.",
     r"Xét mặt phẳng toạ độ @1 cùng với hai đường cong @2 và @3."],
    [r"Trong mặt phẳng toạ độ @1, cho hai điểm @2 và @3.",
     r"Cho hai điểm @2 và @3 trong mặt phẳng toạ độ @1.",
     r"Trong mặt phẳng với hệ toạ độ @1, xét hai điểm @2 và @3."],
    [r"Viết phương trình tổng quát của đường thẳng $BC$.",
     r"Lập phương trình tổng quát của cạnh $BC$.",
     r"Tìm phương trình tổng quát của đường thẳng chứa cạnh $BC$."],
    [r"Xác định tâm @1 và bán kính @2 của đường tròn @3.",
     r"Đường tròn @3 có tâm @1 và bán kính @2 là",
     r"Tìm toạ độ tâm @1 và bán kính @2 của đường tròn @3.",
     r"Cho đường tròn @3. Tâm @1 và bán kính @2 của đường tròn đó là"],
    [r"Phương trình đường tròn biểu diễn vòng đu quay là",
     r"Đường tròn biểu diễn vòng đu quay có phương trình là",
     r"Viết phương trình đường tròn mô tả vòng đu quay."],
    [r"Đường thẳng @1 là đồ thị của hàm số nào sau đây?",
     r"Hàm số nào dưới đây có đồ thị là đường thẳng @1?",
     r"Đưa phương trình đường thẳng @1 về dạng $y = kx + m$ ta được",
     r"Đường thẳng @1 trùng với đồ thị của hàm số nào sau đây?"],
    [r"Đường thẳng @1 cắt hai trục toạ độ tại @2 và @3.",
     r"Gọi @2 và @3 là các giao điểm của đường thẳng @1 với hai trục toạ độ.",
     r"Cho đường thẳng @1. Đường thẳng này cắt hai trục toạ độ tại hai điểm @2, @3."],
    [r"Toạ độ giao điểm của hai đường thẳng @1 và @2 là",
     r"Hai đường thẳng @1 và @2 cắt nhau tại điểm có toạ độ là",
     r"Tìm toạ độ giao điểm của hai đường thẳng @1 và @2.",
     r"Cho hai đường thẳng @1 và @2. Giao điểm của chúng có toạ độ là"],
    [r"Đường tròn @1 có tâm @2 và bán kính @3. Tính @4.",
     r"Gọi @2 là tâm và @3 là bán kính của đường tròn @1. Giá trị của @4 bằng bao nhiêu?",
     r"Cho đường tròn @1. Biết tâm của đường tròn là @2 và bán kính là @3, tính @4."],
    [r"Gọi @1 là tâm và @2 là bán kính của @3. Tính @4.",
     r"Đường tròn @3 có tâm @1 và bán kính @2. Giá trị của @4 bằng bao nhiêu?",
     r"Biết @3 có tâm @1, bán kính @2. Tính giá trị của @4."],
    [r"Tiếp tuyến của @1 tại điểm @2 có phương trình @3",
     r"Phương trình tiếp tuyến của @1 tại @2 là @3",
     r"Đường thẳng @3 là tiếp tuyến của @1 tại điểm @2"],
    [r"Đường tròn @1 không có điểm chung với trục hoành",
     r"Trục hoành không cắt đường tròn @1",
     r"Không có điểm nào của @1 nằm trên trục hoành"],
    [r"Tính khoảng cách từ điểm @1 đến đường thẳng @2.",
     r"Khoảng cách từ điểm @1 đến đường thẳng @2 bằng bao nhiêu?",
     r"Cho điểm @1 và đường thẳng @2. Tính khoảng cách từ điểm đó đến đường thẳng đã cho.",
     r"Đường thẳng @2 cách điểm @1 một khoảng bằng bao nhiêu?"],
    [r"Phương trình đường trung tuyến kẻ từ đỉnh @1 là",
     r"Đường trung tuyến đi qua đỉnh @1 của tam giác có phương trình là",
     r"Đường thẳng đi qua @1 và trung điểm của cạnh đối diện có phương trình là"],
    [r"Lập phương trình tổng quát của đường thẳng @1.",
     r"Hãy viết phương trình tổng quát của đường thẳng @1.",
     r"Tìm phương trình tổng quát của đường thẳng @1."],
    [r"Tìm @1 để ba đường thẳng cùng đi qua một điểm.",
     r"Ba đường thẳng đó đồng quy khi @1 bằng bao nhiêu?",
     r"Tính giá trị của @1 để ba đường thẳng đã cho đồng quy."],
    [r"Con đường tiếp xúc với ranh giới vùng phủ sóng",
     r"Con đường và ranh giới vùng phủ sóng có đúng một điểm chung",
     r"Con đường là một tiếp tuyến của đường tròn ranh giới vùng phủ sóng"],
    [r"Tính khoảng cách từ trạm @1 tới con đường @2.",
     r"Trạm @1 cách con đường @2 bao nhiêu ki-lô-mét?",
     r"Tìm khoảng cách từ @1 đến @2."],
    [r"Trong mặt phẳng toạ độ @1, cho đường tròn @2.",
     r"Cho đường tròn @2 trong mặt phẳng toạ độ @1.",
     r"Trong mặt phẳng với hệ toạ độ @1, xét đường tròn @2.",
     r"Xét đường tròn @2 trong mặt phẳng toạ độ @1.",
     r"Trong mặt phẳng toạ độ @1, người ta vẽ đường tròn @2.",
     r"Xét mặt phẳng toạ độ @1 và đường tròn @2.",
     r"Trong mặt phẳng toạ độ @1 có đường tròn @2."],
    [r"Khoảng cách giữa @1 và đường thẳng @2 bằng @3",
     r"Hai đường thẳng song song @1 và @2 cách nhau một khoảng bằng @3",
     r"Đường thẳng @2 cách @1 một khoảng bằng @3"],
    [r"Khoảng cách từ tâm của @1 đến trục @2 bằng @3",
     r"Tâm của @1 cách trục @2 một khoảng bằng @3",
     r"Trục @2 cách tâm đường tròn @1 một khoảng bằng @3"],
    [r"Con đường có một đoạn nằm trong vùng phủ sóng",
     r"Một phần của con đường được phủ sóng",
     r"Có một đoạn của con đường thuộc vùng phủ sóng của trạm"],
    [r"Gọi @1 là góc giữa hai đường thẳng @2 và @3.",
     r"Hai đường thẳng @2 và @3 tạo với nhau một góc @1.",
     r"Kí hiệu @1 là góc tạo bởi hai đường thẳng @2 và @3."],
    [r"Độ dài đoạn đường nằm trong vùng phủ sóng là",
     r"Đoạn đường được phủ sóng dài",
     r"Hỏi đoạn đường được phủ sóng dài bao nhiêu ki-lô-mét?"],
    [r"Đường thẳng @1 có một vectơ pháp tuyến là @2",
     r"Vectơ @2 là một vectơ pháp tuyến của đường thẳng @1",
     r"Đường thẳng @1 nhận @2 làm một vectơ pháp tuyến"],
    [r"Đường thẳng @1 có một vectơ chỉ phương là @2",
     r"Vectơ @2 là một vectơ chỉ phương của đường thẳng @1",
     r"Đường thẳng @1 nhận @2 làm một vectơ chỉ phương"],
    [r"Đoạn đường nằm trong vùng phủ sóng dài @1 km",
     r"Độ dài đoạn đường được phủ sóng là @1 km",
     r"Phần con đường nằm trong vùng phủ sóng có chiều dài @1 km"],
    [r"Tìm toạ độ trung điểm @1 của đoạn thẳng @2.",
     r"Gọi @1 là trung điểm của đoạn thẳng @2. Tính toạ độ của @1.",
     r"Xác định toạ độ của điểm @1 là trung điểm của @2."],
    [r"Đường thẳng @1 có hệ số góc bằng bao nhiêu?",
     r"Tính hệ số góc của đường thẳng @1.",
     r"Viết phương trình đường thẳng @1 dưới dạng $y = kx + m$. Hệ số $k$ bằng bao nhiêu?"],
    [r"Tiếp tuyến của @1 tại @2 có phương trình là",
     r"Phương trình tiếp tuyến của @1 tại điểm @2 là",
     r"Đường thẳng tiếp xúc với @1 tại @2 có phương trình là"],
    [r"Viết phương trình tiếp tuyến của @1 tại @2.",
     r"Lập phương trình tiếp tuyến của @1 tại điểm @2.",
     r"Tìm phương trình đường thẳng tiếp xúc với @1 tại @2."],
    [r"Điểm nào sau đây thuộc đường thẳng @1: @2?",
     r"Đường thẳng @1: @2 đi qua điểm nào dưới đây?",
     r"Trong các điểm sau, điểm nào nằm trên đường thẳng @1: @2?"],
    [r"Khoảng cách từ bộ thu đến đỉnh của chảo là",
     r"Bộ thu cách đỉnh của chảo một khoảng bằng",
     r"Hỏi bộ thu cách đỉnh của chảo bao nhiêu xăng-ti-mét?"],
    [r"Viết phương trình đường cao kẻ từ đỉnh @1.",
     r"Lập phương trình đường cao đi qua đỉnh @1 của tam giác.",
     r"Tìm phương trình đường cao của tam giác xuất phát từ @1."],
    [r"Phương trình của @1 viết được dưới dạng @2",
     r"Đường tròn @1 có phương trình @2",
     r"Đưa phương trình của @1 về dạng tổng hai bình phương ta được @2"],
    [r"Đường @1 cắt trục @2 tại hai điểm @3 và @4",
     r"Hai giao điểm của @1 với trục @2 là @3 và @4",
     r"Trục @2 cắt đường @1 tại @3 và @4"],
    [r"Vị trí @1 nằm trên ranh giới vùng phủ sóng",
     r"Điểm @1 thuộc đường tròn ranh giới vùng phủ sóng",
     r"Ranh giới vùng phủ sóng đi qua vị trí @1"],
    [r"Điểm @1 thuộc đường thẳng @2: @3. Tìm @4.",
     r"Biết đường thẳng @2: @3 đi qua điểm @1. Tính @4.",
     r"Tìm @4 để điểm @1 nằm trên đường thẳng @2: @3."],
    [r"Đường tròn @1 có tâm @2 và bán kính @3 là",
     r"Tâm @2 và bán kính @3 của đường tròn @1 là",
     r"Xác định tâm @2 và bán kính @3 của đường tròn @1.",
     r"Cho đường tròn @1. Toạ độ tâm @2 và bán kính @3 của đường tròn đó là"],
    [r"Hình chiếu vuông góc của @1 trên @2 là @3",
     r"Điểm @3 là hình chiếu vuông góc của @1 trên @2",
     r"Đường thẳng qua @1 và vuông góc với @2 cắt @2 tại @3"],
    [r"Đường thẳng @1 tiếp xúc với đường tròn @2",
     r"Đường thẳng @1 là một tiếp tuyến của đường tròn @2",
     r"Đường thẳng @1 và đường tròn @2 có đúng một điểm chung"],
    [r"Gốc toạ độ @1 nằm bên trong đường tròn @2",
     r"Điểm @1 ở bên trong đường tròn @2",
     r"Khoảng cách từ gốc toạ độ @1 đến tâm của @2 nhỏ hơn bán kính"],
    [r"Gốc toạ độ @1 nằm bên ngoài đường tròn @2",
     r"Điểm @1 ở bên ngoài đường tròn @2",
     r"Khoảng cách từ gốc toạ độ @1 đến tâm của @2 lớn hơn bán kính"],
    [r"Toàn bộ con đường nằm ngoài vùng phủ sóng",
     r"Không có đoạn nào của con đường được phủ sóng",
     r"Con đường không đi qua vùng phủ sóng"],
    [r"Đường bay của máy bay có phương trình là",
     r"Phương trình của đường tròn đó là",
     r"Đường tròn biểu diễn đường bay có phương trình là"],
    [r"Tính góc giữa hai đường thẳng @1 và @2.",
     r"Góc giữa hai đường thẳng @1 và @2 bằng bao nhiêu?",
     r"Cho hai đường thẳng @1 và @2. Số đo góc giữa hai đường thẳng đó là",
     r"Hai đường thẳng @1 và @2 tạo với nhau một góc bằng"],
    [r"Tại một thời điểm, máy bay ở vị trí @1.",
     r"Có lúc máy bay ở đúng vị trí @1.",
     r"Máy bay đi qua vị trí @1."],
    [r"Phương trình đường cao kẻ từ đỉnh @1 là",
     r"Đường cao đi qua đỉnh @1 của tam giác có phương trình là",
     r"Đường thẳng đi qua @1 và vuông góc với cạnh đối diện có phương trình là"],
    [r"Đường tròn @1 có tâm @2 và bán kính @3}",
     r"Tâm và bán kính của đường tròn @1 lần lượt là @2 và @3}",
     r"Đường tròn @1 có bán kính @3 và tâm là điểm @2}"],
    [r"Góc $A$ của tam giác $ABC$ là góc vuông",
     r"Tam giác $ABC$ vuông tại $A$",
     r"Góc $\widehat{BAC}$ là góc vuông"],
    [r"Góc giữa hai đường thẳng @1 và @2 bằng",
     r"Hai đường thẳng @1 và @2 tạo với nhau một góc bằng",
     r"Tính góc giữa hai đường thẳng @1 và @2."],
    [r"Cho đường tròn @1 và điểm @2 thuộc @3.",
     r"Xét đường tròn @1 và một điểm @2 nằm trên @3.",
     r"Biết điểm @2 là một điểm của đường tròn @1."],
    [r"Góc $A$ của tam giác $ABC$ là góc nhọn",
     r"Góc $\widehat{BAC}$ là góc nhọn",
     r"Tam giác $ABC$ có góc ở đỉnh $A$ là góc nhọn"],
    [r"Viết phương trình chính tắc của elip.",
     r"Lập phương trình chính tắc của elip đó.",
     r"Tìm phương trình chính tắc của đường elip này."],
    [r"Elip @1 có cùng hai tiêu điểm với @2",
     r"Hai tiêu điểm của elip @1 trùng với hai tiêu điểm của @2",
     r"Elip @1 và đường @2 có chung hai tiêu điểm"],
    [r"Góc $A$ của tam giác $ABC$ là góc tù",
     r"Góc $\widehat{BAC}$ là góc tù",
     r"Tam giác $ABC$ có góc ở đỉnh $A$ là góc tù"],
    [r"Đường tròn @1 có đường kính bằng @2",
     r"Đường kính của đường tròn @1 là @2",
     r"Độ dài đường kính của @1 bằng @2"],
    [r"Tứ giác @1 là hình bình hành khi @2",
     r"Để tứ giác @1 là hình bình hành thì @2",
     r"Với @2 thì tứ giác @1 là hình bình hành"],
    [r"Xét vị trí tương đối của @1 và @2.",
     r"Hai đường thẳng @1 và @2 có vị trí tương đối như thế nào?",
     r"Xác định vị trí tương đối của hai đường thẳng @1 và @2."],
    [r"Điểm @1 không thuộc đường thẳng @2",
     r"Đường thẳng @2 không đi qua điểm @1",
     r"Điểm @1 nằm ngoài đường thẳng @2"],
    [r"Elip @1 có độ dài trục lớn bằng @2",
     r"Trục lớn của elip @1 dài @2",
     r"Độ dài trục lớn của elip @1 là @2"],
    [r"Trung điểm của đoạn thẳng @1 là @2",
     r"Đoạn thẳng @1 có trung điểm là @2",
     r"Điểm @2 là trung điểm của @1"],
    [r"Điểm đối xứng với @1 qua @2 là @3",
     r"Điểm @3 đối xứng với @1 qua đường thẳng @2",
     r"Hai điểm @1 và @3 đối xứng nhau qua @2"],
    [r"Đường tròn @1 có bán kính bằng @2",
     r"Bán kính của đường tròn @1 là @2",
     r"Mọi điểm của @1 cách tâm một khoảng bằng @2"],
    [r"Đường thẳng @1 có phương trình @2",
     r"Phương trình của đường thẳng @1 là @2",
     r"Một phương trình của đường thẳng chứa đoạn thẳng @1 là @2"],
    [r"Vị trí @1 nằm trong vùng phủ sóng",
     r"Điểm @1 ở bên trong vùng phủ sóng",
     r"Điểm @1 thuộc vùng phủ sóng"],
    [r"Vị trí @1 nằm ngoài vùng phủ sóng",
     r"Điểm @1 ở bên ngoài vùng phủ sóng",
     r"Điểm @1 không thuộc vùng phủ sóng"],
    [r"Cho ba đường thẳng @1, @2 và @3.",
     r"Trong mặt phẳng toạ độ, cho ba đường thẳng @1, @2 và @3.",
     r"Xét ba đường thẳng @1, @2 và @3."],
    [r"Viết phương trình đường tròn @1.",
     r"Lập phương trình của @1.",
     r"Tìm phương trình đường tròn @1."],
    [r"Đường thẳng @1 song song với @2}",
     r"Hai đường thẳng @1 và @2 song song với nhau}",
     r"Đường thẳng @2 và đường thẳng @1 là hai đường thẳng song song}"],
    [r"Đường thẳng @1 vuông góc với @2}",
     r"Hai đường thẳng @1 và @2 vuông góc với nhau}",
     r"Đường thẳng @2 và đường thẳng @1 là hai đường thẳng vuông góc}"],
    [r"Khoảng cách từ @1 đến @2 bằng @3",
     r"Điểm @1 cách đường thẳng @2 một khoảng bằng @3",
     r"Ta có khoảng cách từ điểm @1 đến đường thẳng @2 là @3"],
    [r"Tìm bán kính của đường tròn @1.",
     r"Đường tròn @1 có bán kính bằng bao nhiêu?",
     r"Tính bán kính của đường tròn có phương trình @1.",
     r"Cho đường tròn @1. Bán kính của đường tròn đó bằng bao nhiêu?"],
    [r"Tính khoảng cách từ @1 đến @2.",
     r"Khoảng cách từ @1 đến @2 bằng bao nhiêu?",
     r"Tìm khoảng cách từ điểm @1 đến đường thẳng @2."],
    [r"Cho tam giác @1 có @2, @3, @4.",
     r"Trong mặt phẳng toạ độ, cho tam giác @1 với @2, @3, @4.",
     r"Xét tam giác @1 có ba đỉnh @2, @3, @4."],
    [r"Hypebol @1 có hai tiêu điểm là",
     r"Hai tiêu điểm của hypebol @1 là",
     r"Tìm toạ độ hai tiêu điểm của hypebol @1."],
    [r"Con tàu ở gần hòn đảo nhất sau",
     r"Khoảng cách từ tàu đến đảo nhỏ nhất sau",
     r"Hỏi sau bao lâu thì tàu ở gần đảo nhất?"],
    [r"Elip @1 có một tiêu điểm là @2",
     r"Điểm @2 là một tiêu điểm của elip @1",
     r"Một trong hai tiêu điểm của elip @1 là @2"],
    [r"Diện tích tam giác @1 bằng @2",
     r"Tam giác @1 có diện tích bằng @2",
     r"Diện tích của tam giác @1 là @2"],
    [r"Đường @1 đi qua gốc toạ độ @2",
     r"Gốc toạ độ @2 nằm trên @1",
     r"Điểm @2 thuộc đường @1"],
    [r"Đường @1 có đường chuẩn là @2",
     r"Đường chuẩn của @1 có phương trình @2",
     r"Đường thẳng @2 là đường chuẩn của @1"],
    [r"Tính chiều dài của vòng dây.",
     r"Vòng dây phải dài bao nhiêu mét?",
     r"Hỏi cần dùng vòng dây dài bao nhiêu mét?"],
    [r"Parabol @1 có đường chuẩn là",
     r"Đường chuẩn của parabol @1 là",
     r"Tìm phương trình đường chuẩn của parabol @1."],
    [r"Tính tiêu cự của hypebol @1.",
     r"Hypebol @1 có tiêu cự bằng bao nhiêu?",
     r"Tính khoảng cách giữa hai tiêu điểm của hypebol @1."],
    [r"Điểm @1 thuộc đường thẳng @2",
     r"Đường thẳng @2 đi qua điểm @1",
     r"Điểm @1 nằm trên đường thẳng @2"],
    [r"Độ dài đoạn thẳng @1 bằng @2",
     r"Đoạn thẳng @1 dài @2",
     r"Khoảng cách giữa hai đầu mút của đoạn thẳng @1 bằng @2"],
    [r"là đường conic nào sau đây?",
     r"là đường nào trong các đường dưới đây?",
     r"có tên gọi là gì?"],
    [r"Tính diện tích tam giác @1.",
     r"Diện tích của tam giác @1 bằng bao nhiêu?",
     r"Tìm diện tích tam giác @1."],
    [r"Elip @1 có hai tiêu điểm là",
     r"Hai tiêu điểm của elip @1 là",
     r"Tìm toạ độ hai tiêu điểm của elip @1."],
    [r"Điểm @1 thuộc đường tròn @2",
     r"Đường tròn @2 đi qua điểm @1",
     r"Điểm @1 nằm trên đường tròn @2"],
    [r"Đường @1 có tiêu cự bằng @2",
     r"Khoảng cách giữa hai tiêu điểm của @1 bằng @2",
     r"Tiêu cự của @1 là @2"],
    [r"Đường @1 có tiêu điểm là @2",
     r"Tiêu điểm của @1 là @2",
     r"Điểm @2 là tiêu điểm của đường @1"],
    [r"Tính bán kính phủ sóng @1.",
     r"Bán kính phủ sóng @1 của trạm bằng bao nhiêu?",
     r"Tìm bán kính @1 của vùng phủ sóng."],
    [r"Diện tích tam giác @1 bằng",
     r"Tam giác @1 có diện tích bằng",
     r"Khi đó diện tích của tam giác @1 là"],
    [r"Parabol @1 có tiêu điểm là",
     r"Tiêu điểm của parabol @1 là",
     r"Tìm toạ độ tiêu điểm của parabol @1."],
    [r"Elip @1 có tiêu cự bằng @2",
     r"Tiêu cự của elip @1 là @2",
     r"Khoảng cách giữa hai tiêu điểm của elip @1 bằng @2"],
    [r"Tính tiêu cự của elip @1.",
     r"Elip @1 có tiêu cự bằng bao nhiêu?",
     r"Tính khoảng cách giữa hai tiêu điểm của elip @1."],
    [r"Đường tròn @1 có tâm @2}",
     r"Tâm của đường tròn @1 là @2}",
     r"Điểm @2 là tâm của đường tròn @1}"],
    [r"Đường @1 là một hypebol",
     r"Trong ba loại đường conic, @1 là một hypebol",
     r"Đường cong @1 thuộc loại hypebol"],
    [r"Đường @1 là một parabol",
     r"Trong ba loại đường conic, @1 là một parabol",
     r"Đường cong @1 thuộc loại parabol"],
    [r"Tính tiêu cự của elip.",
     r"Tiêu cự của elip bằng bao nhiêu?",
     r"Tính khoảng cách giữa hai tiêu điểm của elip."],
    [r"Phương trình của @1 là",
     r"Đường tròn @1 có phương trình là",
     r"Viết phương trình đường tròn @1."],
    [r"Tính độ dài trục lớn.",
     r"Độ dài trục lớn của elip bằng bao nhiêu?",
     r"Trục lớn của elip dài bao nhiêu?"],
    [r"Tính độ dài trục nhỏ.",
     r"Độ dài trục nhỏ của elip bằng bao nhiêu?",
     r"Trục nhỏ của elip dài bao nhiêu?"],
    [r"Đường @1 là một elip",
     r"Trong ba loại đường conic, @1 là một elip",
     r"Đường cong @1 thuộc loại elip"],
    [r"Giá trị của @1 bằng",
     r"Khi đó @1 bằng",
     r"Tính @1."],
    [r"Tính tiêu cự @1.",
     r"Tiêu cự @1 của elip bằng bao nhiêu?",
     r"Tính khoảng cách @1 giữa hai tiêu điểm của elip."],
    [r"Cho elip @1.",
     r"Trong mặt phẳng toạ độ, cho elip @1.",
     r"Xét elip @1."],
    [r"Tính @1.",
     r"Giá trị của @1 bằng bao nhiêu?",
     r"Hãy tính giá trị của @1."],
]

BOI_CANH = [
    (r"_VD123_TL_A_", [[("mảnh vườn", "mảnh vườn")], [("mảnh vườn", "bồn hoa")], [("mảnh vườn", "sân chơi")]]),
    (r"_TF_F_", [[("trạm phát sóng", "trạm phát sóng")],
                 [("trạm phát sóng", "trạm ra-đa"), ("được phủ sóng", "được quan sát"), ("phủ sóng", "quan sát")],
                 [("trạm phát sóng", "trạm phát thanh")]]),
]

# ----- MÃ LỖI (cô Lan 29/12/2026): xem gan_ma.py, bảng data/ma_loi/L10_C7.json -----
gan_ma.ap_dung(globals(), r"^L10_C7_.*_\d\d$")


ap_dung(globals(), r"^L10_C7_.*_\d\d$", CACH_HOI, BOI_CANH)
