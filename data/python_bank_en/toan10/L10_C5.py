# ==========================================================
# CHƯƠNG 5 (lớp 10): CÁC SỐ ĐẶC TRƯNG CỦA MẪU SỐ LIỆU KHÔNG GHÉP NHÓM
#   Bài 12. Số gần đúng và sai số
#   Bài 13. Các số đặc trưng đo xu thế trung tâm
#   Bài 14. Các số đặc trưng đo độ phân tán
#
# Nguồn: tệp LopXChuong5.py của cô Lan. Tệp ấy ở FORM CŨ (tự mở tệp
# de.tex rồi de.write) và chỉ có 3 hàm, nên viết lại cho đúng khuôn
# math_type - math_type.py GIỮ NGUYÊN, không sửa một dòng nào.
#
# BA LỖI trong tệp của cô đã tránh khi viết lại (xem 16_CHANGELOG):
#   1. K10_5_13_2_1_TH có input() -> treo khi sinh đề tự động; đề hỏi
#      TRUNG VỊ nhưng lại tính numpy.mean; lời giải dùng biến "median"
#      chưa hề được gán -> NameError.
#   2. K10_5_14_1_1_TH ghi cân nặng trẻ sơ sinh "đơn vị kg" nhưng số
#      liệu là 2700-4200 (gam).
#   3. K10_5_14_1_3_VD gọi numpy.delete(X, i) với i là GIÁ TRỊ chứ không
#      phải chỉ số.
#
# QUY ƯỚC SGK KNTT LỚP 10 - bám đúng, không dùng công thức lớp trên:
#   - Tứ phân vị: sắp xếp tăng dần; Q2 là trung vị; Q1 là trung vị nửa
#     số liệu bên trái Q2, Q3 là trung vị nửa bên phải (nếu n lẻ thì
#     KHÔNG tính Q2 vào hai nửa).
#   - Phương sai: s^2 = (1/n) * tổng (x_i - x_tb)^2  - chia cho n,
#     KHÔNG phải n-1.
#   - Giá trị bất thường: x < Q1 - 1,5*(Q3-Q1) hoặc x > Q3 + 1,5*(Q3-Q1).
# ==========================================================
import math
import random

from math_type import *
import gan_ma
from gan_ma import ml as _ml  # mã lỗi của phương án nhiễu
from sa_bon_ki_tu import sa_bon_ki_tu  # trả lời ngắn: đáp số tối đa 4 kí tự (cô Lan 28/10/2026)

DAU_THAP_PHAN = "."


def _xx5(x, n=2):
    """Làm tròn n chữ số thập phân rồi viết theo cách viết Việt Nam."""
    s = ("%%.%df" % n) % float(x)
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    if s in ("-0", ""):
        s = "0"
    return s.replace(".", DAU_THAP_PHAN)


def _ba_nhieu5(dapso, ung_vien, buoc=None):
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


def _bang(X):
    """Viết mẫu số liệu thành một dòng, cách nhau bằng \\quad."""
    return r"\quad ".join("$%s$" % _xx5(x) for x in X)


def _trung_vi(X):
    """Trung vị của mẫu ĐÃ SẮP XẾP tăng dần."""
    n = len(X)
    giua = n // 2
    if n % 2 == 1:
        return float(X[giua])
    return (X[giua - 1] + X[giua]) / 2.0


def _tu_phan_vi(X):
    """Ba tứ phân vị Q1, Q2, Q3 theo đúng quy ước SGK KNTT lớp 10.

    Sắp xếp tăng dần, Q2 là trung vị. Nếu n LẺ thì Q2 không thuộc nửa
    nào; nếu n CHẴN thì chia đôi đúng giữa.
    """
    Y = sorted(X)
    n = len(Y)
    q2 = _trung_vi(Y)
    if n % 2 == 1:
        duoi = Y[:n // 2]
        tren = Y[n // 2 + 1:]
    else:
        duoi = Y[:n // 2]
        tren = Y[n // 2:]
    return _trung_vi(duoi), q2, _trung_vi(tren)


def _so_trung_binh(X):
    return sum(X) / float(len(X))


def _phuong_sai(X):
    """s^2 = (1/n) * tổng (x_i - x_tb)^2 - đúng quy ước lớp 10 (chia n)."""
    tb = _so_trung_binh(X)
    return sum((x - tb) ** 2 for x in X) / float(len(X))


def _do_lech_chuan(X):
    return math.sqrt(_phuong_sai(X))


def _mot(X):
    """Mốt: giá trị có tần số lớn nhất. Trả về danh sách đã sắp xếp."""
    dem = {}
    for x in X:
        dem[x] = dem.get(x, 0) + 1
    lon_nhat = max(dem.values())
    return sorted(k for k, v in dem.items() if v == lon_nhat)


def _dep(x, n=2):
    """Số có viết gọn được bằng đúng n chữ số thập phân hay không.

    Câu trả lời ngắn chấm bằng SO KHỚP CHUỖI nên đáp số phải là số thập
    phân hữu hạn; nếu không, học sinh làm đúng vẫn có thể gõ ra số khác.
    """
    return abs(x * (10 ** n) - round(x * (10 ** n))) < 1e-9


# =====================================================================
# BÀI 12. SỐ GẦN ĐÚNG VÀ SAI SỐ
# =====================================================================

def L10_C5_B12_NB062_MC_A_01(socau, dang=1):
    """Nhận ra số gần đúng trong tình huống cho trước.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    GAN_DUNG = [
        r"The population of a province is $1\,850\,000$ people",
        "The circumference of a circle of radius $2$ cm is $12.57$ cm",
        "The height of a mountain is $3143$ m",
        "The distance from the Earth to the Sun is $150$ million kilometers",
    ]
    DUNG_HAN = [
        "The number of students in class 10A is $42$",
        "There are $7$ days in a week",
        "A cube has $12$ edges",
        "There are $60$ minutes in an hour",
    ]
    gt = []
    while len(gt) < socau:
        i = random.randrange(len(GAN_DUNG))
        if i not in gt:
            gt.append(i)
        if len(gt) >= len(GAN_DUNG):
            break

    cauTN = ""
    for i in gt:
        dung = "%s." % GAN_DUNG[i]
        nhieu = [_ml(1, "%s." % t, True) for t in DUNG_HAN]
        debai = (r"Which of the following data is an \textbf{approximate number}?")
        giai = ("An approximate number comes from \\textbf{measuring, calculating or estimating}, so it does not give the true value exactly.\\\\\nAn exact number is a counted number or one fixed by convention, with no error.\\\\\n``%s'' comes from measuring/estimating, so it is an approximate number; the number of students, the number of days in a week, the number of edges of a cube and the number of minutes in an hour are all exact numbers." % GAN_DUNG[i])
        cauTN += _MC_khong_cham(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C5_B12_NB063_MC_A_01(socau, dang=1):
    r"""Nhận ra sai số tuyệt đối của một số gần đúng.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        a = random.randint(20, 90) + random.choice([0.0, 0.5, 0.25])
        gd = a + random.choice([-0.3, -0.2, 0.2, 0.3, 0.4])
        v = (round(a, 2), round(gd, 2))
        if v not in gt:
            gt.append(v)

    cauTN = ""
    for a, gd in gt:
        sai_so = abs(a - gd)
        dung = r"$%s$" % _xx5(sai_so)
        nhieu = [r"$%s$" % x for x in _ba_nhieu5(
            _xx5(sai_so), [_ml(1, _xx5(a - gd)), _ml(2, _xx5(a + gd)), _ml(3, _xx5(sai_so / a)),
                           _xx5(sai_so * 2)],
            buoc=lambda t: _xx5(sai_so + t / 10.0))]
        debai = (r"Given an exact number $\overline{a} = %s$ and its approximation $a = %s$. What is the absolute error $\Delta_a$?"
                 % (_xx5(a), _xx5(gd)))
        giai = ("The absolute error of the approximation $a$ relative to the exact number $\\overline{a}$ is\\\\\n$\\Delta_a = \\left|\\overline{a} - a\\right|$.\\\\\n$\\Delta_a = \\left|%s - %s\\right| = %s$."
                % (_xx5(a), _xx5(gd), _xx5(sai_so)) +
                "\\\\\nNote that the absolute error is always \\textbf{nonnegative} because of the absolute value.")
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C5_B12_NB064_MC_A_01(socau, dang=1):
    r"""Nhận ra độ chính xác của một số gần đúng.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    a = r"a"
    dung = (r"$\Delta_a \le d$, that is, $a - d \le \overline{a} \le a + d$")
    nhieu = [_ml(1, r"$\Delta_a \ge d$, that is, $\overline{a} \ge a + d$"),
             _ml(2, r"$\Delta_a = d$, that is, $\overline{a} = a + d$"),
             _ml(3, r"$\delta_a \le d$, that is, the relative error does not exceed $d$"),
             _ml(4, r"$\Delta_a \le d$, that is, $\overline{a} \le a - d$")]

    cauTN = ""
    for _ in range(socau):
        debai = (r"Given an approximation $a$ of the exact number $\overline{a}$ with accuracy $d$. Which of the following statements is \textbf{true}?")
        giai = ("Saying ``$a$ is an approximation of $\\overline{a}$ with accuracy $d$'' means the absolute error does not exceed $d$:\\\\\n$\\Delta_a = \\left|\\overline{a} - a\\right| \\le d$.\\\\\nRemoving the absolute value gives $-d \\le \\overline{a} - a \\le d$, that is, $a - d \\le \\overline{a} \\le a + d$.\\\\\nWe write this briefly as $\\overline{a} = a \\pm d$.")
        cauTN += MC_SA_answer_text(debai, dung, list(nhieu), giai, 0, 0, dang)
    return cauTN


def L10_C5_B12_NB064_MC_A_02(socau, dang=1):
    r"""Nhận ra độ chính xác của số gần đúng - đảo vai: cho SỐ ĐÚNG $\overline{a}$ và số gần đúng $a$.

    Cùng ID với _01 nên một đề chỉ nhận MỘT trong hai (không bao giờ cả hai).
    Bẫy: nhầm $a$ (số gần đúng) với $\overline{a}$ (số đúng); khoảng mở/đóng; thiếu một phía.
    Chỉ có MỘT phương án đúng: $a\in[\overline{a}-d;\overline{a}+d]$ cũng đúng về toán học nên KHÔNG đưa vào phương án.

    CLAUDE THEM 22/12/2026 - theo mau co Lan gui; co Lan duyet lai.
    """
    dung = r"$\overline{a} \in [a - d ; a + d]$"
    nhieu = [_ml(4, r"$\overline{a} \in (a - d ; a + d)$"),
             _ml(4, r"$\overline{a} \in [a ; a + d]$"),
             _ml(4, r"$a \in (\overline{a} - d ; \overline{a} + d)$")]

    cauTN = ""
    for _ in range(socau):
        debai = (r"The exact number $\overline{a}$ has approximation $a$, and the accuracy of $a$ is $d$. "
                 r"Which of the following statements is true?")
        giai = (r"$a$ is an approximation of $\overline{a}$ with accuracy $d$, so "
                r"$\Delta_a = \left|\overline{a} - a\right| \le d$, that is, "
                r"$-d \le \overline{a} - a \le d$, or $a - d \le \overline{a} \le a + d$."
                "\\\\\n"
                r"Hence $\overline{a} \in [a - d ; a + d]$."
                "\\\\\n"
                r"The two open intervals rule out the case $\Delta_a = d$; the interval $[a ; a + d]$ misses the part $\overline{a} < a$.")
        cauTN += MC_SA_answer_text(debai, dung, list(nhieu), giai, 0, 0, dang)
    return cauTN


def L10_C5_B12_NB065_MC_A_01(socau, dang=1):
    r"""Nhận ra sai số tương đối của một số gần đúng.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    dung = r"$\delta_a = \dfrac{\Delta_a}{\left|a\right|}$"
    nhieu = [_ml(1, r"$\delta_a = \dfrac{\left|a\right|}{\Delta_a}$"),
             _ml(2, r"$\delta_a = \Delta_a \cdot \left|a\right|$"),
             _ml(2, r"$\delta_a = \Delta_a - \left|a\right|$"),
             _ml(3, r"$\delta_a = \dfrac{\Delta_a}{\left|\overline{a} - a\right|}$")]

    cauTN = ""
    for _ in range(socau):
        debai = (r"Given an approximation $a$ with absolute error $\Delta_a$. Which of the following is the formula for the \textbf{relative error} $\delta_a$?")
        giai = ("The relative error of an approximation $a$ is the ratio of the absolute error to $\\left|a\\right|$:\\\\\n$\\delta_a = \\dfrac{\\Delta_a}{\\left|a\\right|}$.\\\\\nThe relative error is usually written as a percentage and tells \\textbf{how accurate} a measurement is compared with the size of the quantity - the smaller $\\delta_a$ is, the more accurate the measurement.")
        cauTN += MC_SA_answer_text(debai, dung, list(nhieu), giai, 0, 0, dang)
    return cauTN


def _hang_quy_tron(d):
    """Số chữ số thập phân khi quy tròn theo độ chính xác d.

    SGK KNTT: quy tròn đến hàng thấp nhất mà d nhỏ hơn MỘT đơn vị của
    hàng đó. Ví dụ d = 0,01 thì một đơn vị hàng phần trăm là 0,01, không
    lớn hơn d; một đơn vị hàng phần mười là 0,1 > d, nên quy tròn đến
    hàng phần mười (một chữ số thập phân).
    """
    k = 0
    while 10.0 ** (-k) > d:
        k += 1
    return max(k - 1, 0)


def L10_C5_B12_TH066_MC_A_01(socau, dang=1):
    r"""Xác định số gần đúng với độ chính xác cho trước.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        a = random.randint(10, 99) + random.randint(1, 99) / 100.0
        d = random.choice([0.01, 0.05, 0.1, 0.5])
        v = (round(a, 2), d)
        if v not in gt:
            gt.append(v)

    cauTN = ""
    for a, d in gt:
        dung = (r"$%s \le \overline{a} \le %s$"
                % (_xx5(a - d, 3), _xx5(a + d, 3)))
        nhieu = [_ml(1, r"$%s \le \overline{a} \le %s$"
                 % (_xx5(a, 3), _xx5(a + d, 3))),
                 _ml(2, r"$%s \le \overline{a} \le %s$"
                 % (_xx5(a - 2 * d, 3), _xx5(a + 2 * d, 3))),
                 _ml(2, r"$%s \le \overline{a} \le %s$"
                 % (_xx5(a - d / 2, 3), _xx5(a + d / 2, 3))),
                 _ml(3, r"$\overline{a} = %s$" % _xx5(a, 3))]
        debai = (r"A measurement gives $\overline{a} = %s \pm %s$. In which interval does the true value $\overline{a}$ lie?"
                 % (_xx5(a, 3), _xx5(d, 3)))
        giai = ("Writing $\\overline{a} = a \\pm d$ means the absolute error does not exceed $d$: $\\left|\\overline{a} - a\\right| \\le d$.\\\\\nRemoving the absolute value: $a - d \\le \\overline{a} \\le a + d$.\\\\\nSubstituting: $%s - %s \\le \\overline{a} \\le %s + %s$, that is, $%s \\le \\overline{a} \\le %s$."
                % (_xx5(a, 3), _xx5(d, 3), _xx5(a, 3), _xx5(d, 3),
                   _xx5(a - d, 3), _xx5(a + d, 3)))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


@sa_bon_ki_tu
def L10_C5_B12_TH066_SA_A_01(socau):
    r"""Số gần đúng với độ chính xác cho trước - trả lời ngắn.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        # đáp số tối đa 4 kí tự (cô Lan 28/10/2026): a, d chỉ có phần thập phân 0 hoặc 0,5
        a = random.randint(20, 99) + random.choice([0.0, 0.5])
        d = random.choice([0.5, 1.0, 1.5, 2.0])
        v = (a, d)
        if v not in gt:
            gt.append(v)

    cau = ""
    for a, d in gt:
        kq = a + d
        debai = (r"A measurement gives $\overline{a} = %s \pm %s$. Find the \textbf{largest} possible value of $\overline{a}$."
                 % (_xx5(a), _xx5(d)))
        giai = ("$\\overline{a} = a \\pm d$ means $a - d \\le \\overline{a} \\le a + d$.\\\\\nThe largest value is $a + d = %s + %s = %s$."
                % (_xx5(a), _xx5(d), _xx5(kq)))
        nhieu = _ba_nhieu5(_xx5(kq), [_ml(5, _xx5(a - d)), _ml(3, _xx5(a)), _ml(2, _xx5(a + 2 * d)),
                                      _xx5(a * d)],
                           buoc=lambda t: _xx5(kq + t))
        cau += MC_SA_answer_text(debai, _xx5(kq), nhieu, giai, 0, 0, 2)
    return cau


def L10_C5_B12_TH067_MC_A_01(socau, dang=1):
    r"""Viết số gần đúng dưới dạng chuẩn (kí hiệu khoa học).

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.

    Dạng chuẩn ở đây hiểu là $\alpha \times 10^{n}$ với
    $1 \le \alpha < 10$ - cách viết dùng cho các số rất lớn hoặc rất bé,
    nằm trong chương trình lớp 10.
    """
    gt = []
    while len(gt) < socau:
        alpha = random.randint(11, 99) / 10.0
        n = random.choice([3, 4, 5, 6, -3, -4, -5])
        v = (alpha, n)
        if v not in gt:
            gt.append(v)

    cauTN = ""
    for alpha, n in gt:
        gia_tri = alpha * (10 ** n)
        if n > 0:
            viet = ("%d" % round(gia_tri))
        else:
            viet = ("%.*f" % (abs(n) + 1, gia_tri)).rstrip("0")
        viet_tex = viet.replace(".", DAU_THAP_PHAN)
        dung = r"$%s \times 10^{%d}$" % (_xx5(alpha), n)
        nhieu = [_ml(1, r"$%s \times 10^{%d}$" % (_xx5(alpha), -n)),
                 _ml(2, r"$%s \times 10^{%d}$" % (_xx5(alpha * 10), n - 1 + 2)),
                 _ml(2, r"$%s \times 10^{%d}$" % (_xx5(alpha / 10), n)),
                 _ml(3, r"$%s \times 10^{%d}$" % (_xx5(alpha), n + 1))]
        debai = (r"Write the number $%s$ in standard form $\alpha \times 10^{n}$ with $1 \le \alpha < 10$."
                 % viet_tex)
        giai = ("The standard form of a number is $\\alpha \\times 10^{n}$ with $1 \\le \\alpha < 10$ and $n$ an integer.\\\\\nMove the decimal point to just after the first digit other than $0$ to get $\\alpha = %s$; the number of places moved gives $n = %d$."
                % (_xx5(alpha), n) +
                "\\\\\nHence $%s = %s \\times 10^{%d}$."
                % (viet_tex, _xx5(alpha), n))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C5_B12_TH068_MC_A_01(socau, dang=1):
    r"""Tính sai số tương đối của số gần đúng.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        a = random.choice([20, 25, 40, 50, 80, 100, 125, 200])
        d = random.choice([0.1, 0.2, 0.25, 0.5, 1.0, 2.0])
        if not _dep(100.0 * d / a, 2):
            continue
        v = (a, d)
        if v not in gt:
            gt.append(v)

    cauTN = ""
    for a, d in gt:
        pt = 100.0 * d / a
        dung = r"$%s\%%$" % _xx5(pt)
        nhieu = [r"$%s\%%$" % x for x in _ba_nhieu5(
            _xx5(pt), [_ml(1, _xx5(100.0 * a / d)), _ml(2, _xx5(pt * 10)), _ml(2, _xx5(pt / 10)),
                       _ml(3, _xx5(d))],
            buoc=lambda t: _xx5(pt + t / 100.0))]
        debai = (r"Given an approximation $a = %s$ with accuracy $d = %s$. What is the largest possible percentage of the relative error $\delta_a$?" % (_xx5(a), _xx5(d)))
        giai = (r"$\delta_a = \dfrac{\Delta_a}{\left|a\right|} \le "
                r"\dfrac{d}{\left|a\right|}$."
                "\\\\\n"
                r"$\dfrac{%s}{%s} = %s = %s\%%$."
                % (_xx5(d), _xx5(a), _xx5(d / a, 5), _xx5(pt)))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C5_B12_TH068_SA_A_01(socau):
    r"""Sai số tương đối - trả lời ngắn, tính theo phần trăm.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        a = random.choice([20, 25, 40, 50, 80, 100, 125, 200, 250])
        d = random.choice([0.1, 0.2, 0.25, 0.5, 1.0, 2.0, 2.5])
        if not _dep(100.0 * d / a, 2):
            continue
        v = (a, d)
        if v not in gt:
            gt.append(v)

    cau = ""
    for a, d in gt:
        pt = 100.0 * d / a
        debai = (r"Given an approximation $a = %s$ with accuracy $d = %s$. Find the largest relative error $\delta_a$, written as a \textbf{percentage} (write only the number, without the symbol $\%%$)."
                 % (_xx5(a), _xx5(d)))
        giai = (r"$\delta_a \le \dfrac{d}{\left|a\right|} = "
                r"\dfrac{%s}{%s} = %s$."
                % (_xx5(d), _xx5(a), _xx5(d / a, 5)) +
                "\\\\\nConvert to a percentage: $%s \\times 100 = %s\\%%$."
                % (_xx5(d / a, 5), _xx5(pt)))
        nhieu = _ba_nhieu5(_xx5(pt), [_ml(2, _xx5(d / a, 5)), _ml(2, _xx5(pt * 10)),
                                      _ml(2, _xx5(pt / 10)), _ml(1, _xx5(a / d))],
                           buoc=lambda t: _xx5(pt + t / 4.0))
        cau += MC_SA_answer_text(debai, _xx5(pt), nhieu, giai, 0, 0, 2)
    return cau


def L10_C5_B12_TH069_MC_A_01(socau, dang=1):
    r"""Quy tròn số gần đúng theo độ chính xác.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        a = random.randint(1, 99) + random.randint(1000, 9999) / 10000.0
        d = random.choice([0.001, 0.01, 0.1])
        v = (round(a, 4), d)
        if v not in gt:
            gt.append(v)

    cauTN = ""
    for a, d in gt:
        k = _hang_quy_tron(d)
        kq = round(a, k)
        dung = r"$%s$" % _xx5(kq, k)
        nhieu = [r"$%s$" % x for x in _ba_nhieu5(
            _xx5(kq, k), [_ml(1, _xx5(round(a, k + 1), k + 1)),
                          _ml(2, _xx5(round(a, max(k - 1, 0)), max(k - 1, 0))),
                          _ml(3, _xx5(a, 4)), _ml(1, _xx5(round(a, k + 2), k + 2))],
            buoc=lambda t: _xx5(kq + t / 10.0 ** k, k))]
        ten_hang = {0: "ones place", 1: "tenths place",
                    2: "hundredths place", 3: "thousandths place"}[k]
        debai = ("Given an approximation $a = %s$ with accuracy $d = %s$. Round the number $a$." % (_xx5(a, 4), _xx5(d, 4)))
        giai = ("Rule: round to the smallest place for which $d$ is less than \\textbf{one unit} of that place.\\\\\nWith $d = %s$, one unit of the %s is $%s > d$, so round to the %s."
                % (_xx5(d, 4), ten_hang, _xx5(10.0 ** (-k), 4), ten_hang) +
                "\\\\\nHence the rounded value of $a$ is $%s$." % _xx5(kq, k))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


@sa_bon_ki_tu
def L10_C5_B12_TH069_SA_A_01(socau):
    r"""Số quy tròn - trả lời ngắn.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        a = random.randint(1, 99) + random.randint(1000, 9999) / 10000.0
        d = random.choice([0.001, 0.01, 0.1])
        v = (round(a, 4), d)
        if v not in gt:
            gt.append(v)

    cau = ""
    for a, d in gt:
        k = _hang_quy_tron(d)
        kq = round(a, k)
        debai = ("Given an approximation $a = %s$ with accuracy $d = %s$. Write the rounded value of $a$." % (_xx5(a, 4), _xx5(d, 4)))
        giai = ("Round to the smallest place for which $d$ is less than one unit of that place. With $d = %s$, round to %d decimal places."
                % (_xx5(d, 4), k) +
                "\\\\\nHence the rounded value of $a$ is $%s$." % _xx5(kq, k))
        nhieu = _ba_nhieu5(_xx5(kq, k),
                           [_ml(1, _xx5(round(a, k + 1), k + 1)),
                            _ml(2, _xx5(round(a, max(k - 1, 0)), max(k - 1, 0))),
                            _ml(3, _xx5(a, 4))],
                           buoc=lambda t: _xx5(kq + t / 10.0 ** k, k))
        cau += MC_SA_answer_text(debai, _xx5(kq, k), nhieu, giai, 0, 0, 2)
    return cau


def L10_C5_B12_TH071_MC_A_01(socau, dang=1):
    r"""Dùng máy tính cầm tay tính toán với số gần đúng.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    BIEU_THUC = [
        (r"\sqrt{%d}", lambda n: math.sqrt(n), [2, 3, 5, 7, 10, 11, 13]),
        (r"\sqrt[3]{%d}", lambda n: n ** (1.0 / 3), [2, 3, 5, 7, 9, 11]),
        (r"\dfrac{%d}{7}", lambda n: n / 7.0, [3, 5, 8, 9, 11, 12]),
    ]
    gt = []
    while len(gt) < socau:
        i = random.randrange(len(BIEU_THUC))
        n = random.choice(BIEU_THUC[i][2])
        if (i, n) not in gt:
            gt.append((i, n))

    cauTN = ""
    for i, n in gt:
        mau, tinh, _ds = BIEU_THUC[i]
        gia_tri = tinh(n)
        kq = round(gia_tri, 3)
        # Yêu cầu "hàng phần nghìn" nên mọi phương án viết đủ ba chữ số thập phân ($2,080$, không phải $2,08$).
        ba_so = lambda x: ("%.3f" % x).replace(".", DAU_THAP_PHAN)
        # Cắt ở chữ số thập phân thứ sáu (không làm tròn) vì sau đó là dấu ba chấm.
        sau_so = ("%.9f" % gia_tri)[:-3].replace(".", DAU_THAP_PHAN)
        dung = r"$%s$" % ba_so(kq)
        nhieu = [r"$%s$" % x for x in _ba_nhieu5(
            ba_so(kq), [_ml(1, ("%.2f" % gia_tri).replace(".", DAU_THAP_PHAN)),
                        _ml(2, ba_so(kq + 0.001)), _ml(2, ba_so(kq - 0.001)), _ml(3, ba_so(kq * 10))],
            buoc=lambda t: ba_so(kq + t / 100.0))]
        debai = (r"Using a handheld calculator, compute $%s$ and round the result to the \textbf{nearest thousandth}." % (mau % n))
        giai = (r"The calculator gives $%s \approx %s\ldots$"
                % (mau % n, sau_so) +
                "\\\\\nRound to the nearest thousandth (three decimal places): look at the ten-thousandths digit to decide whether to round up or down.\\\\\nResult: $%s \\approx %s$." % (mau % n, ba_so(kq)))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C5_B12_NB070_MC_A_01(socau, dang=1):
    r"""Phát hiện số liệu VÔ LÍ DỄ THẤY trong bảng dữ liệu (mức NB).

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    SUA 29/09/2026 (co Lan: "gia tri bat thuong qua ro, kiem tra lai muc
    do"): truoc la L10_C5_B12_VD070_MC_A_01. So lieu vo li nhin la thay
    (chieu cao 15 cm, diem 15/10...) nen chuyen ve muc NB.
    """
    BOI_CANH = [
        ("the heights (cm) of $6$ Grade 10 students", 150, 180, 15,
         "a height of $15$ cm is impossible for a Grade 10 student"),
        ("the weights (kg) of $6$ Grade 10 students", 42, 60, 420,
         "a weight of $420$ kg is impossible for a Grade 10 student"),
        ("the Math test scores of $6$ students", 5, 10, 15,
         "the scale only goes up to $10$, so a score of $15$ is unreasonable"),
        ("the number of children in $6$ families", 1, 4, -2,
         "the number of children cannot be negative"),
    ]
    gt = []
    while len(gt) < socau:
        i = random.randrange(len(BOI_CANH))
        if i not in gt:
            gt.append(i)
        if len(gt) >= len(BOI_CANH):
            break

    cauTN = ""
    for i in gt:
        mo_ta, lo, hi, la, ly_do = BOI_CANH[i]
        binh_thuong = [random.randint(lo, hi) for _ in range(5)]
        vi_tri = random.randrange(6)
        X = binh_thuong[:vi_tri] + [la] + binh_thuong[vi_tri:]
        dung = r"$%s$" % _xx5(la)
        nhieu = [r"$%s$" % x for x in _ba_nhieu5(
            _xx5(la), [_ml(1, _xx5(v), True) for v in binh_thuong],
            buoc=lambda t: _xx5(lo + t))]
        debai = ("The table below shows %s:" % mo_ta +
                 "\\\\\n" + r"\begin{center}" + _bang(X) + r"\end{center}" +
                 "\n" +
                 r"Which value in the table is \textbf{unreasonable}?")
        giai = ("To tell whether a value is reasonable, compare it with the range of values the quantity can actually take.\\\\\nHere, %s." % ly_do +
                "\\\\\nThe remaining values all lie in a reasonable range. Hence the unreasonable value is $%s$." % _xx5(la))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN



def _mau_so_lieu(n, lo, hi, dieu_kien=None, lan_thu=300):
    """Sinh một mẫu n số nguyên trong [lo; hi] thoả điều kiện cho trước.

    dieu_kien nhận danh sách ĐÃ SẮP XẾP và trả về True/False. Dùng để ép
    đáp số ra số thập phân hữu hạn - câu trả lời ngắn chấm bằng so khớp
    chuỗi nên không được để đáp số lẻ vô hạn.
    """
    for _ in range(lan_thu):
        X = sorted(random.randint(lo, hi) for _ in range(n))
        if dieu_kien is None or dieu_kien(X):
            return X
    return None


def L10_C5_B13_TH072_MC_A_01(socau, dang=1):
    r"""Tính số trung bình của mẫu số liệu.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        n = random.choice([5, 6, 8, 10])
        X = _mau_so_lieu(n, 10, 40, lambda Y: _dep(_so_trung_binh(Y), 2))
        if X is None or tuple(X) in gt:
            continue
        gt.append(tuple(X))

    cauTN = ""
    for X in gt:
        X = list(X)
        tb = _so_trung_binh(X)
        dung = r"$%s$" % _xx5(tb)
        nhieu = [r"$%s$" % x for x in _ba_nhieu5(
            _xx5(tb), [_ml(2, _xx5(_trung_vi(X))), _ml(1, _xx5(sum(X))),
                       _ml(4, _xx5(max(X) - min(X))), _xx5(tb + 1)],
            buoc=lambda t: _xx5(tb + t / 2.0))]
        debai = ("Consider the following data set:\\\\\n" + r"\begin{center}" + _bang(X) + r"\end{center}" +
                 "\n" + "What is the mean of the data set above?")
        giai = ("The mean equals the sum of the values divided by the number of values:\\\\\n$\\overline{x} = \\dfrac{%s}{%d} = \\dfrac{%s}{%d} = %s$."
                % (" + ".join(str(x) for x in X), len(X),
                   _xx5(sum(X)), len(X), _xx5(tb)))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


@sa_bon_ki_tu
def L10_C5_B13_TH072_SA_A_01(socau):
    r"""Số trung bình của mẫu - trả lời ngắn.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        n = random.choice([5, 6, 8, 10])
        X = _mau_so_lieu(n, 20, 60, lambda Y: _dep(_so_trung_binh(Y), 2))
        if X is None or tuple(X) in gt:
            continue
        gt.append(tuple(X))

    cau = ""
    for X in gt:
        X = list(X)
        tb = _so_trung_binh(X)
        debai = ("Consider the following data set:\\\\\n" + r"\begin{center}" + _bang(X) + r"\end{center}" +
                 "\n" + "Compute the mean of the data set.")
        giai = (r"$\overline{x} = \dfrac{%s}{%d} = %s$."
                % (_xx5(sum(X)), len(X), _xx5(tb)))
        nhieu = _ba_nhieu5(_xx5(tb), [_ml(2, _xx5(_trung_vi(X))), _ml(1, _xx5(sum(X))),
                                      _ml(4, _xx5(max(X) - min(X)))],
                           buoc=lambda t: _xx5(tb + t / 2.0))
        cau += MC_SA_answer_text(debai, _xx5(tb), nhieu, giai, 0, 0, 2)
    return cau


def L10_C5_B13_TH073_MC_A_01(socau, dang=1):
    r"""Tìm trung vị của mẫu số liệu.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.

    Đề cố ý cho mẫu CHƯA SẮP XẾP để học sinh buộc phải sắp xếp trước -
    đây là chỗ hay sai nhất khi tìm trung vị.
    """
    gt = []
    while len(gt) < socau:
        n = random.choice([5, 6, 7, 8])
        X = _mau_so_lieu(n, 10, 45, lambda Y: _dep(_trung_vi(Y), 2))
        if X is None or tuple(X) in gt:
            continue
        gt.append(tuple(X))

    cauTN = ""
    for X in gt:
        Y = list(X)
        random.shuffle(Y)
        tv = _trung_vi(sorted(Y))
        dung = r"$%s$" % _xx5(tv)
        nhieu = [r"$%s$" % x for x in _ba_nhieu5(
            _xx5(tv), [_ml(1, _xx5(_so_trung_binh(Y))), _ml(2, _xx5(Y[len(Y) // 2])),
                       _ml(3, _xx5(max(Y))), _ml(3, _xx5(min(Y)))],
            buoc=lambda t: _xx5(tv + t))]
        debai = ("Consider the following data set:\\\\\n" + r"\begin{center}" + _bang(Y) + r"\end{center}" +
                 "\n" + "What is the median of the data set above?")
        Z = sorted(Y)
        n = len(Z)
        if n % 2 == 1:
            cach = (r"The data set has $%d$ values ($%d$ is odd), so the median is the \textbf{middle} value, the value in position $%d$: $%s$."
                    % (n, n, n // 2 + 1, _xx5(tv)))
        else:
            cach = ("The data set has $%d$ values ($%d$ is even), so the median is the mean of the two middle values, in positions $%d$ and $%d$:\\\\\n$M_e = \\dfrac{%s + %s}{2} = %s$."
                    % (n, n, n // 2, n // 2 + 1,
                       _xx5(Z[n // 2 - 1]), _xx5(Z[n // 2]), _xx5(tv)))
        giai = ("\\textbf{Step 1.} Arrange the data set in nondecreasing order:\\\\\n" + _bang(Z) +
                "\\\\\n\\textbf{Step 2.} " + cach)
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C5_B13_TH073_SA_A_01(socau):
    r"""Trung vị của mẫu - trả lời ngắn.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        n = random.choice([5, 6, 7, 8, 9])
        X = _mau_so_lieu(n, 15, 55, lambda Y: _dep(_trung_vi(Y), 2))
        if X is None or tuple(X) in gt:
            continue
        gt.append(tuple(X))

    cau = ""
    for X in gt:
        Y = list(X)
        random.shuffle(Y)
        Z = sorted(Y)
        tv = _trung_vi(Z)
        debai = ("Consider the following data set:\\\\\n" + r"\begin{center}" + _bang(Y) + r"\end{center}" +
                 "\n" + "Find the median of the data set.")
        giai = ("Arrange in nondecreasing order:\\\\\n" + _bang(Z) +
                "\\\\\nThe data set has $%d$ values, so the median is $M_e = %s$."
                % (len(Z), _xx5(tv)))
        nhieu = _ba_nhieu5(_xx5(tv), [_ml(1, _xx5(_so_trung_binh(Z))), _ml(3, _xx5(max(Z))),
                                      _ml(3, _xx5(min(Z)))],
                           buoc=lambda t: _xx5(tv + t))
        cau += MC_SA_answer_text(debai, _xx5(tv), nhieu, giai, 0, 0, 2)
    return cau


def L10_C5_B13_TH074_MC_A_01(socau, dang=1):
    r"""Tìm tứ phân vị của mẫu số liệu.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        n = random.choice([8, 9, 10, 11])
        X = _mau_so_lieu(n, 10, 50,
                         lambda Y: all(_dep(q, 2) for q in _tu_phan_vi(Y)))
        if X is None or tuple(X) in gt:
            continue
        gt.append(tuple(X))

    cauTN = ""
    for X in gt:
        Z = list(X)
        q1, q2, q3 = _tu_phan_vi(Z)
        dung = (r"$Q_1 = %s$, $Q_2 = %s$, $Q_3 = %s$"
                % (_xx5(q1), _xx5(q2), _xx5(q3)))
        nhieu = [_ml(1, r"$Q_1 = %s$, $Q_2 = %s$, $Q_3 = %s$"
                 % (_xx5(q3), _xx5(q2), _xx5(q1))),
                 _ml(2, r"$Q_1 = %s$, $Q_2 = %s$, $Q_3 = %s$"
                 % (_xx5(min(Z)), _xx5(q2), _xx5(max(Z)))),
                 _ml(3, r"$Q_1 = %s$, $Q_2 = %s$, $Q_3 = %s$"
                 % (_xx5(q1), _xx5(_so_trung_binh(Z)), _xx5(q3))),
                 r"$Q_1 = %s$, $Q_2 = %s$, $Q_3 = %s$"
                 % (_xx5(q1 + 1), _xx5(q2), _xx5(q3 + 1))]
        n = len(Z)
        if n % 2 == 1:
            chia = (r"The data set has $%d$ values (odd), so $Q_2 = %s$ is the middle value; the left half consists of the first $%d$ values and the right half of the last $%d$ values - \textbf{do not} include $Q_2$ in either half." % (n, _xx5(q2), n // 2, n // 2))
        else:
            chia = ("The data set has $%d$ values (even), so $Q_2$ is the mean of the two middle values: $Q_2 = %s$; the left half consists of the first $%d$ values and the right half of the last $%d$ values."
                    % (n, _xx5(q2), n // 2, n // 2))
        debai = ("Given a data set arranged in nondecreasing order:\\\\\n" + r"\begin{center}" + _bang(Z) + r"\end{center}" +
                 "\n" + "The three quartiles of the data set above are")
        giai = (chia +
                "\\\\\n$Q_1$ is the median of the left half: $Q_1 = %s$."
                % _xx5(q1) +
                "\\\\\n$Q_3$ is the median of the right half: $Q_3 = %s$."
                % _xx5(q3))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C5_B13_TH074_SA_A_01(socau):
    r"""Tứ phân vị thứ nhất hoặc thứ ba - trả lời ngắn.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        n = random.choice([8, 9, 10, 11, 12])
        thu = random.choice([1, 3])
        X = _mau_so_lieu(n, 10, 50,
                         lambda Y: all(_dep(q, 2) for q in _tu_phan_vi(Y)))
        if X is None or (tuple(X), thu) in gt:
            continue
        gt.append((tuple(X), thu))

    cau = ""
    for X, thu in gt:
        Z = list(X)
        q1, q2, q3 = _tu_phan_vi(Z)
        kq = q1 if thu == 1 else q3
        nua = "left" if thu == 1 else "right"
        debai = ("Given a data set arranged in nondecreasing order:\\\\\n" + r"\begin{center}" + _bang(Z) + r"\end{center}" +
                 "\n" + "Find the %s quartile $Q_{%d}$ of the data set."
                 % ("first" if thu == 1 else "third", thu))
        giai = ("First, $Q_2$ is the median of the whole data set: $Q_2 = %s$."
                % _xx5(q2) +
                "\\\\\n$Q_{%d}$ is the median of the %s half (the data set has $%d$ values%s)."
                % (thu, nua, len(Z),
                   ", and the middle value belongs to neither half" if len(Z) % 2 else "") +
                "\\\\\nHence $Q_{%d} = %s$." % (thu, _xx5(kq)))
        nhieu = _ba_nhieu5(_xx5(kq), [_ml(4, _xx5(q2)), _ml(1, _xx5(q3 if thu == 1 else q1)),
                                      _ml(3, _xx5(_so_trung_binh(Z)))],
                           buoc=lambda t: _xx5(kq + t))
        cau += MC_SA_answer_text(debai, _xx5(kq), nhieu, giai, 0, 0, 2)
    return cau


def L10_C5_B13_TH075_MC_A_01(socau, dang=1):
    r"""Tìm mốt của mẫu số liệu.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        goc = random.sample(range(5, 20), 4)
        mot = random.choice(goc)
        X = sorted(goc + [mot, mot])
        if tuple(X) in gt or len(_mot(X)) != 1:
            continue
        gt.append(tuple(X))

    cauTN = ""
    for X in gt:
        Z = list(X)
        mot = _mot(Z)[0]
        dem = Z.count(mot)
        dung = r"$%s$" % _xx5(mot)
        nhieu = [r"$%s$" % x for x in _ba_nhieu5(
            _xx5(mot), [_ml(1, _xx5(dem)), _ml(2, _xx5(_trung_vi(Z))), _ml(3, _xx5(max(Z))),
                        _ml(3, _xx5(min(Z)))],
            buoc=lambda t: _xx5(mot + t))]
        debai = ("Consider the following data set:\\\\\n" + r"\begin{center}" + _bang(Z) + r"\end{center}" +
                 "\n" + "What is the mode of the data set above?")
        giai = ("The mode is the value that appears \\textbf{most often} in the data set.\\\\\nCount the occurrences: the value $%s$ appears $%d$ times, and every other value appears only $1$ time."
                % (_xx5(mot), dem) +
                "\\\\\nHence the mode of the data set is $M_o = %s$. Note that the mode is a \\textbf{value}, not the number of occurrences." % _xx5(mot))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C5_B13_TH075_SA_A_01(socau):
    r"""Mốt của mẫu - trả lời ngắn.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        goc = random.sample(range(10, 30), 5)
        mot = random.choice(goc)
        X = sorted(goc + [mot, mot])
        if tuple(X) in gt or len(_mot(X)) != 1:
            continue
        gt.append(tuple(X))

    cau = ""
    for X in gt:
        Z = list(X)
        mot = _mot(Z)[0]
        dem = Z.count(mot)
        debai = ("Consider the following data set:\\\\\n" + r"\begin{center}" + _bang(Z) + r"\end{center}" +
                 "\n" + "Find the mode of the data set.")
        giai = ("The value $%s$ appears $%d$ times, more than any other value. Hence $M_o = %s$." % (_xx5(mot), dem, _xx5(mot)))
        nhieu = _ba_nhieu5(_xx5(mot), [_ml(1, _xx5(dem)), _ml(2, _xx5(_trung_vi(Z))),
                                       _ml(3, _xx5(max(Z)))],
                           buoc=lambda t: _xx5(mot + t))
        cau += MC_SA_answer_text(debai, _xx5(mot), nhieu, giai, 0, 0, 2)
    return cau


def _toa(x):
    """Số dùng LÀM TOẠ ĐỘ TikZ - luôn dấu CHẤM.

    Không được dùng _xx5 ở đây: _xx5 đổi dấu chấm thành dấu phẩy theo
    cách viết số Việt Nam, TikZ sẽ đọc (4.4, 2.2) thành bốn số và hình
    vẽ méo hoàn toàn (đã vấp đúng lỗi này khi dựng hình chương 4).
    """
    s = "%.4f" % float(x)
    return s.rstrip("0").rstrip(".") or "0"


def L10_C5_B13_TH076_MC_A_01(socau, dang=1):
    r"""Ý nghĩa của số trung bình, trung vị, mốt trong tình huống thực tiễn.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    TINH_HUONG = [
        ("The incomes of $10$ employees of a company, one of whom is the director with a far higher income",
         "Median",
         "The mean is pulled very high by one extremely large value, so it no longer represents the typical income; the median is not affected by the unusual value."),
        ("The shoe size a store sold most often during the month",
         "Mode",
         "The store needs to know which shoe size sells best in order to restock, that is, the value that appears most often - which is exactly the mode."),
        ("The average Math score of a class whose students' scores are fairly uniform",
         "Mean",
         "When the data have no unusual values and are fairly uniform, the mean represents them best, and it also uses every value."),
    ]
    LUA_CHON = ["Mean", "Median", "Mode", "Range"]
    gt = []
    while len(gt) < socau:
        i = random.randrange(len(TINH_HUONG))
        if i not in gt:
            gt.append(i)
        if len(gt) >= len(TINH_HUONG):
            break

    cauTN = ""
    for i in gt:
        mo_ta, dap, ly_do = TINH_HUONG[i]
        dung = dap
        nhieu = [_ml(1, t, True) for t in LUA_CHON if t != dap]
        debai = (r"%s. Which of the following measures \textbf{best represents} the data set in this situation?" % mo_ta)
        giai = (ly_do +
                "\\\\\nThe range measures \\textbf{spread}, not central tendency, so it is not used to represent the data set.")
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C5_B13_VD077_MC_A_01(socau, dang=1):
    r"""Rút ra kết luận từ số đặc trưng đo xu thế trung tâm.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        n = 9
        nen = sorted(random.randint(6, 12) for _ in range(n - 1))
        la = random.choice([60, 80, 100])
        X = sorted(nen + [la])
        if tuple(X) in gt or not _dep(_so_trung_binh(X), 2):
            continue
        gt.append(tuple(X))

    cauTN = ""
    for X in gt:
        Z = list(X)
        tb = _so_trung_binh(Z)
        tv = _trung_vi(Z)
        # 22/12/2026: bon phuong an dai nhu nhau de khong lo dap an
        dung = r"The median, because it is not affected by a very large value"
        nhieu = [_ml(1, r"The mean, because it uses every value in the data set"),
                 _ml(2, r"The mode, because it is the value that appears most often"),
                 _ml(3, r"The range, because it shows how widely the data are spread")]
        debai = ("The amounts (in millions of VND) that $9$ households in a neighborhood contributed to a charity fund were recorded:\\\\\n" + r"\begin{center}" + _bang(Z) + r"\end{center}" +
                 "\n" +
                 "Which measure should be used to represent the contribution level of this neighborhood, and why?")
        giai = (r"Mean: $\overline{x} = \dfrac{%s}{9} = %s$ (million VND)." % (_xx5(sum(Z)), _xx5(tb)) +
                "\\\\\nMedian: arrange the values and take the middle one to get $M_e = %s$ (million VND)." % _xx5(tv) +
                "\\\\\nAs many as $8$ of the $9$ households contributed no more than $%s$ million, but one household that contributed $%s$ million pulled the mean up to $%s$ - far above what most households gave."
                % (_xx5(max(Z[:-1])), _xx5(max(Z)), _xx5(tb)) +
                "\\\\\nHence the \\textbf{median} represents the data better, because it is not distorted by the unusual value.")
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C5_B13_VD077_TL_A_01(socau, dong=1):
    r"""Tự luận: so sánh hai mẫu số liệu và kết luận.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        A = _mau_so_lieu(6, 5, 10, lambda Y: _dep(_so_trung_binh(Y), 2)
                         and _dep(_trung_vi(Y), 2))
        B = _mau_so_lieu(6, 4, 11, lambda Y: _dep(_so_trung_binh(Y), 2)
                         and _dep(_trung_vi(Y), 2))
        if A is None or B is None:
            continue
        if abs(_so_trung_binh(A) - _so_trung_binh(B)) < 0.3:
            continue
        # SUA 21/12/2026: lời giải câu c nói "cả số trung bình lẫn trung vị cao hơn" nên hai số đặc trưng phải cùng nghiêng về một bạn
        if (_so_trung_binh(A) - _so_trung_binh(B)) * (_trung_vi(A) - _trung_vi(B)) <= 0:
            continue
        v = (tuple(A), tuple(B))
        if v not in gt:
            gt.append(v)

    cauTN = ""
    for A, B in gt:
        A, B = list(A), list(B)
        tbA, tbB = _so_trung_binh(A), _so_trung_binh(B)
        tvA, tvB = _trung_vi(A), _trung_vi(B)
        hon = "An" if tbA > tbB else "Binh"

        debai = ("The Math test scores of An and Binh over $6$ tests were recorded:\\\\\nAn: \\quad " + _bang(A) +
                 "\\\\\nBinh: \\quad " + _bang(B))

        hoi_a = "Find the mean score of each student."
        giai_a = (r"An: $\overline{x}_A = \dfrac{%s}{6} = %s$."
                  % (_xx5(sum(A)), _xx5(tbA)) +
                  "\\\\\nBinh: $\\overline{x}_B = \\dfrac{%s}{6} = %s$."
                  % (_xx5(sum(B)), _xx5(tbB)))

        hoi_b = "Find the median score of each student."
        giai_b = ("An (arranged in order): " + _bang(sorted(A)) +
                  " so $M_e = %s$." % _xx5(tvA) +
                  "\\\\\nBinh (arranged in order): " + _bang(sorted(B)) +
                  " so $M_e = %s$." % _xx5(tvB))

        hoi_c = "Which student is performing better? Explain."
        giai_c = ("Student %s has both a higher mean and a higher median, so overall is performing better." % hon +
                  "\\\\\nNote: comparing the means alone is not conclusive, because the mean is easily distorted by one very high or very low score. The conclusion is solid when both measures favor the same student.")

        ds_abcd = [(hoi_a, r"\overline{x}_A = %s,\ \overline{x}_B = %s"
                    % (_xx5(tbA), _xx5(tbB)), giai_a),
                   (hoi_b, r"M_e(A) = %s,\ M_e(B) = %s"
                    % (_xx5(tvA), _xx5(tvB)), giai_b),
                   (hoi_c, r"\text{Student %s}" % hon, giai_c)]
        cauTN += TL_answer_text(debai, ds_abcd, 0, 0, dong)
    return cauTN


def _c5_mau_hop(lan_thu=20000):
    """Mẫu 14-16 số nguyên đôi một khác nhau, ba tứ phân vị nguyên, có 1-4 giá trị bất thường
    và có ít nhất một số liệu nằm xa hộp nhưng CHƯA vượt ngưỡng (để không nhìn hình mà đoán)."""
    muc_tieu = random.choice([1, 2, 3, 4])
    for _ in range(lan_thu):
        n = random.choice([14, 15, 16])
        a, rong = random.randint(25, 40), n - muc_tieu + random.choice([-1, 0, 1])
        loi_giua = random.sample(range(a, a + rong + 1), n - muc_tieu - random.choice([1, 2]))
        xa = [x for x in range(a - 17, a + rong + 18) if x < a or x > a + rong]
        Z = sorted(loi_giua + random.sample(xa, n - len(loi_giua)))
        if Z[-1] - Z[0] > 42:
            continue
        q1, q2, q3 = _tu_phan_vi(Z)
        if any(q != int(q) for q in (q1, q2, q3)) or q3 - q1 < 3:
            continue
        d = q3 - q1
        duoi, tren = q1 - 1.5 * d, q3 + 1.5 * d
        ngoai = [x for x in Z if x < duoi or x > tren]
        if len(ngoai) != muc_tieu or duoi in Z or tren in Z:
            continue
        if not any(x not in ngoai and (x < q1 - 0.8 * d or x > q3 + 0.8 * d) for x in Z):
            continue
        return Z, int(q1), int(q2), int(q3), duoi, tren, ngoai
    raise CauHongError("L10_C5_B13_VD078: khong sinh duoc mau cho bieu do hop")


def _c5_hinh_hop_diem(Z, q1, q2, q3, cham=True):
    """PHẦN HỘP của biểu đồ hộp trên trục số CÓ CHIA VẠCH; cham=True thì mỗi chấm tròn trên trục là một số liệu.

    KHÔNG vẽ râu (22/12/2026, cô Lan): SGK KNTT vẽ hai râu dừng ở Q1 - 1,5.Delta_Q và Q3 + 1,5.Delta_Q, giá trị bất
    thường là chấm ngoài râu - vẽ ra là lộ đáp án; kéo râu tới số nhỏ nhất, lớn nhất thì sai với SGK."""
    lo, hi = 5 * ((Z[0] - 1) // 5), 5 * ((Z[-1] + 5) // 5)

    def X(v):
        return _toa(12.0 * (v - lo) / (hi - lo))

    ra = [r"\begin{tikzpicture}[>=stealth,x=1cm,y=1cm,scale=1]",
          r"\draw[->] (-0.3,0) -- (12.6,0);"]
    for v in range(lo, hi + 1):
        if v % 5 == 0:
            ra.append(r"\draw (%s,0.12) -- (%s,-0.12) node[below]{\footnotesize $%d$};" % (X(v), X(v), v))
        else:
            ra.append(r"\draw (%s,0.06) -- (%s,-0.06);" % (X(v), X(v)))
    for v in (q1, q2, q3):
        ra.append(r"\draw[dashed,thin] (%s,0) -- (%s,0.7);" % (X(v), X(v)))
    ra.append(r"\draw[thick] (%s,0.7) rectangle (%s,1.5);" % (X(q1), X(q3)))
    ra.append(r"\draw[very thick] (%s,0.7) -- (%s,1.5);" % (X(q2), X(q2)))
    for v in Z if cham else ():
        ra.append(r"\fill (%s,0) circle[radius=2.2pt];" % X(v))
    ra.append(r"\end{tikzpicture}")
    return "\n".join(ra)


def _c5_giai_bat_thuong(mo, doi, q1, q3, duoi, tren, ngoai):
    """Lời giải: tính hai ngưỡng rồi liệt kê, đếm giá trị bất thường."""
    ben = [r"$%d < %s$" % (x, _xx5(duoi)) for x in ngoai if x < duoi]
    ben += [r"$%d > %s$" % (x, _xx5(tren)) for x in ngoai if x > tren]
    return (mo + r" $Q_1 = %d$, $Q_3 = %d$, so $\Delta_Q = %d - %d = %d$." % (q1, q3, q3, q1, q3 - q1) +
            "\\\\\n" +
            r"An outlier is a value less than $Q_1 - 1.5\Delta_Q = %s$ or greater than $Q_3 + 1.5\Delta_Q = %s$." % (_xx5(duoi), _xx5(tren)) +
            "\\\\\n" + doi + r", the values that satisfy this are: %s." % "; ".join(ben) +
            "\\\\\n" +
            r"Hence the number of outliers of the data set is $%d$." % len(ngoai))


def _c5_dem_bat_thuong(socau, dang):
    """Khung chung của VD078_MC_A_01 và VD078_SA_A_01: đếm giá trị bất thường trên biểu đồ hộp."""
    cau, gt = "", []
    while len(gt) < socau:
        bo = _c5_mau_hop()
        if bo[0] in gt:
            continue
        gt.append(bo[0])
        Z, q1, q2, q3, duoi, tren, ngoai = bo
        debai = (r"The figure below shows the box (without the two whiskers) of the box plot for a data set of $%d$ values; each dot on the number line represents one value of the data set." % len(Z) +
                 "\n" + r"\begin{center}" + "\n" + _c5_hinh_hop_diem(Z, q1, q2, q3) + "\n" + r"\end{center}" + "\n" +
                 r"How many outliers does the data set above have?")
        giai = _c5_giai_bat_thuong(r"The two sides of the box give", r"Checking the dots on the number line", q1, q3, duoi, tren, ngoai)
        m = "%d" if dang == 2 else "$%d$"
        nhieu = [m % x for x in random.sample([x for x in range(0, 6) if x != len(ngoai)], 3)]
        cau += MC_SA_answer_text(debai, m % len(ngoai), nhieu, giai, 0, 0, dang)
    return cau


def L10_C5_B13_VD078_MC_A_01(socau, dang=1):
    r"""Đếm số giá trị bất thường của mẫu số liệu cho bằng BIỂU ĐỒ HỘP trên trục số có chia vạch.

    Viết lại 22/12/2026 (cô Lan: hình cũ ghi sẵn giá trị ngoại lệ, học sinh đoán ra ngay)."""
    return _c5_dem_bat_thuong(socau, dang)


# =====================================================================
# BÀI 14. CÁC SỐ ĐẶC TRƯNG ĐO ĐỘ PHÂN TÁN
# =====================================================================

def _mau_phuong_sai_dep(n, lo, hi, can_do_lech=False, lan_thu=600):
    """Mẫu n số nguyên có phương sai (và nếu cần cả độ lệch chuẩn) đẹp.

    Câu trả lời ngắn chấm bằng so khớp chuỗi nên đáp số phải là số thập
    phân hữu hạn. Độ lệch chuẩn là CĂN của phương sai nên hầu hết bộ số
    cho kết quả vô tỉ - phải lọc lấy bộ có căn đúng.
    """
    for _ in range(lan_thu):
        X = sorted(random.randint(lo, hi) for _ in range(n))
        if len(set(X)) < 2:
            continue
        ps = _phuong_sai(X)
        if not _dep(ps, 2):
            continue
        if can_do_lech:
            s = math.sqrt(ps)
            if not _dep(s, 1) or s < 0.5:
                continue
        return X
    return None


def L10_C5_B14_NB085_MC_A_01(socau, dang=1):
    r"""Liên hệ giữa thống kê với môn học khác và thực tiễn.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    DUNG = [
        ("In Geography, the mean is used to describe the average annual rainfall of a region",
         "rainfall differs from year to year, and the mean gives the overall level for the whole period"),
        ("In Biology, the standard deviation is used to compare how uniform the heights of two plant varieties are",
         "the standard deviation measures spread: the variety with the smaller standard deviation has more uniform heights"),
        ("In manufacturing, the standard deviation of product weight is monitored to assess how stable the production line is",
         "a stable production line yields products whose weights differ little, that is, a small standard deviation"),
    ]
    # SUA 29/09/2026 (co Lan bao loi): cau dan hoi ve UNG DUNG thong ke
    # trong mon hoc khac va thuc tien, nhung 4 phuong an nhieu cu lai la
    # cau LI THUYET thuan ("Phuong sai co the am"...) -> chi mot phuong an
    # noi ve ung dung, hoc sinh loai tru la ra dap an. Nay moi phuong an
    # nhieu cung la mot tinh huong ung dung, nhung dung SAI so dac trung
    # hoac hieu SAI y nghia cua no. Moi cau sai kem ly do de loi giai giai
    # thich dung ba phuong an nhieu xuat hien trong cau.
    SAI = [
        (_ml(1, "In manufacturing, the larger the standard deviation of product weight, the more stable the production line"),
         "a large standard deviation means product weights differ a lot, so the production line is less stable"),
        (_ml(2, "In Biology, to find out which plant variety has more uniform heights, it suffices to compare the mean heights of the two varieties"),
         "the mean only gives the overall level; to compare uniformity one must use a measure of spread such as the variance or standard deviation"),
        (_ml(3, "In Geography, the range of the monthly temperatures in a year gives the average annual temperature of a locality"),
         r"the range $R = x_{\max} - x_{\min}$ only measures the difference between the hottest and the coldest month, not the average level"),
        (_ml(1, "When comparing two shooters with the same mean score, the one with the larger variance of scores shoots more consistently"),
         "a large variance means the scores are widely spread, so that shooter is less consistent"),
        (_ml(4, "When surveying incomes in a neighborhood where a few households have very high incomes, the mean always reflects the typical income better than the median"),
         "the mean is pulled up by outliers; in this case the median reflects the typical level better"),
    ]
    gt = []
    while len(gt) < socau:
        i = random.randrange(len(DUNG))
        if i not in gt:
            gt.append(i)
        if len(gt) >= len(DUNG):
            break

    cauTN = ""
    for i in gt:
        mo_ta, ly_do = DUNG[i]
        ba_sai = random.sample(SAI, 3)
        debai = (r"Which of the following statements about applications of statistics in real life and in other subjects is \textbf{true}?")
        giai = ("``%s'' is true, because %s." % (mo_ta, ly_do) +
                "\\\\\nThe other statements are all false:" +
                "".join("\\\\\n" + "- ``%s'': false, because %s." % (t, ld)
                        for t, ld in ba_sai))
        cauTN += _MC_khong_cham(debai, "%s." % mo_ta,
                                   ["%s." % t for t, _ in ba_sai],
                                   giai, 0, 0, dang)
    return cauTN



# CLAUDE THEM 29/09/2026 - kho cau cho cac bien the 02, 03 cua NB085.
_UD_DUNG = [
    (_ml(98, "In Geography, the mean is used to describe the average annual rainfall of a region"),
     "rainfall differs from year to year, and the mean gives the overall level"),
    (_ml(98, "In Biology, the standard deviation is used to compare how uniform the heights of two plant varieties are"),
     "the standard deviation measures the spread of the data"),
    (_ml(98, "In manufacturing, the standard deviation of product weight is monitored to assess how stable the production line is"),
     "the less the weights differ, the more stable the production line is"),
    (_ml(98, "In Physics, a quantity is measured many times and the average is taken to reduce the measurement error"),
     "the deviations above and below the true value cancel each other out"),
    (_ml(98, "In healthcare, the number of cases is recorded week by week to detect signs of an outbreak in time"),
     "data over time show an abnormal upward trend"),
    (_ml(98, "A store records the number of shirts sold in each size and uses the mode to decide which size to restock"),
     "the mode is the size that sells the most"),
    (_ml(98, "To compare the academic results of two classes, both the mean score and the standard deviation of the scores are used"),
     "the mean gives the overall level and the standard deviation gives the uniformity"),
]
_UD_SAI = [
    ("In manufacturing, the larger the standard deviation of product weight, the more stable the production line",
     "a large standard deviation means the weights differ a lot, so the production line is less stable"),
    ("In Biology, to find out which plant variety has more uniform heights, it suffices to compare the mean heights of the two varieties",
     "the mean only gives the overall level; uniformity must be judged by the variance or standard deviation"),
    ("In Geography, the range of the monthly temperatures in a year gives the average annual temperature of a locality",
     "the range only measures the difference between the hottest and the coldest month"),
    ("In Physics, the more times a quantity is measured, the less reliable the mean of the measurements is",
     "measuring many times and taking the average helps reduce random error"),
    ("When comparing two shooters with the same mean score, the one with the larger variance of scores shoots more consistently",
     "a large variance means the scores are widely spread, so the shooting is less consistent"),
]


def L10_C5_B14_NB085_MC_A_02(socau, dang=1):
    r"""Liên hệ giữa thống kê với môn học khác và thực tiễn - HỎI NGƯỢC:
    khẳng định nào SAI.

    CLAUDE THEM 29/09/2026 - bien the 02, cung dang voi _01 (mapping: "Lien
    he giua thong ke voi mon hoc khac va thuc tien"). _01 hoi khang dinh
    DUNG; _02 cho ba ung dung dung va mot ung dung sai. Co Lan duyet.
    """
    gt = []
    lan = 0
    while len(gt) < socau and lan < 200:
        lan += 1
        i = random.randrange(len(_UD_SAI))
        if i not in gt:
            gt.append(i)

    cauTN = ""
    for i in gt:
        sai, ly_do = _UD_SAI[i]
        ba_dung = random.sample(_UD_DUNG, 3)
        debai = (r"Which of the following statements about applications of statistics in real life and in other subjects is \textbf{false}?")
        giai = ("``%s'' is false, because %s." % (sai, ly_do) +
                "".join("\\\\\n" + "- ``%s'': true, because %s." % (t, ld)
                        for t, ld in ba_dung))
        cauTN += _MC_khong_cham(debai, "%s." % sai,
                                   ["%s." % t for t, _ in ba_dung], giai, 0, 0, dang)
    return cauTN


_TH_CO_THONG_KE = [
    ("A weather station records the temperature at noon on all 30 days of a month to find the mean temperature of that month",
     "one must collect 30 values and then compute the mean"),
    ("The class monitor asks each classmate how long they study on their own each day and makes a frequency table",
     "collecting data from many students and presenting them in a frequency table"),
    ("A store records the number of pairs of shoes sold in each size during the month to decide which size to restock",
     "collecting sales data and then finding the best-selling size (the mode)"),
    ("In a Physics class, a group of students measures the period of a pendulum 5 times and takes the mean",
     "processing the 5 measured values with the mean"),
    ("A doctor records a patient's blood pressure every morning for two weeks to see how much it fluctuates",
     "collecting many values and then examining their spread"),
]
_TH_KHONG_THONG_KE = [
    # Viet dai tuong duong phuong an dung de hoc sinh khong doan theo do dai
    _ml(6, "A farmer computes the area of a rectangular garden $20$ m long and $12$ m wide to know how much fertilizer to buy"),
    _ml(6, "A driver computes the distance a car travels in $2$ hours at a constant speed of $50$ km/h"),
    _ml(6, "In Math class, a student solves the equation $2x - 6 = 0$ to find the missing length of a piece of rope"),
    _ml(6, "An engineer computes the remaining angle of a triangular frame when the other two angles are known"),
    _ml(6, "A worker computes the circumference of a circular tank lid of radius $3$ dm in order to cut a rubber gasket that fits exactly"),
    _ml(6, "In Chemistry class, a student computes the molar mass of a water molecule from the molar masses of hydrogen and oxygen"),
]


def L10_C5_B14_NB085_MC_A_03(socau, dang=1):
    r"""Liên hệ giữa thống kê với thực tiễn - nhận ra tình huống nào CẦN
    dùng kiến thức thống kê (thu thập, xử lí số liệu).

    CLAUDE THEM 29/09/2026 - bien the 03, cung dang voi _01. Kieu cau khac:
    phan biet tinh huong thong ke (nhieu so lieu quan sat) voi tinh huong
    chi la mot phep tinh theo cong thuc. Co Lan duyet.
    """
    gt = []
    lan = 0
    while len(gt) < socau and lan < 200:
        lan += 1
        i = random.randrange(len(_TH_CO_THONG_KE))
        if i not in gt:
            gt.append(i)

    cauTN = ""
    for i in gt:
        co, ly_do = _TH_CO_THONG_KE[i]
        ba_khong = random.sample(_TH_KHONG_THONG_KE, 3)
        debai = ("Which of the following situations requires statistical knowledge (collecting and processing data)?")
        giai = ("``%s'': statistics is needed, because %s." % (co, ly_do) +
                "\\\\\nThe other three situations are just a calculation by a formula (or solving an equation) with given data, and need no collecting or processing of a data set.")
        cauTN += _MC_khong_cham(debai, "%s." % co,
                                   ["%s." % t for t in ba_khong], giai, 0, 0, dang)
    return cauTN

def L10_C5_B14_TH079_MC_A_01(socau, dang=1):
    r"""Tính khoảng biến thiên của mẫu số liệu.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        X = _mau_so_lieu(random.choice([6, 7, 8]), 10, 60)
        if X is None or len(set(X)) < 3 or tuple(X) in gt:
            continue
        gt.append(tuple(X))

    cauTN = ""
    for X in gt:
        Z = list(X)
        R = max(Z) - min(Z)
        dung = r"$%s$" % _xx5(R)
        nhieu = [r"$%s$" % x for x in _ba_nhieu5(
            _xx5(R), [_ml(1, _xx5(max(Z) + min(Z))), _ml(2, _xx5(max(Z))), _ml(2, _xx5(min(Z))),
                      _ml(3, _xx5(_so_trung_binh(Z)))],
            buoc=lambda t: _xx5(R + t))]
        debai = ("Consider the following data set:\\\\\n" + r"\begin{center}" + _bang(Z) + r"\end{center}" +
                 "\n" + "What is the range of the data set?")
        giai = ("The range equals the largest value minus the smallest value:\\\\\n$R = x_{\\max} - x_{\\min} = %s - %s = %s$."
                % (_xx5(max(Z)), _xx5(min(Z)), _xx5(R)))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C5_B14_TH079_SA_A_01(socau):
    r"""Khoảng biến thiên - trả lời ngắn.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        X = _mau_so_lieu(random.choice([7, 8, 9]), 15, 70)
        if X is None or len(set(X)) < 3 or tuple(X) in gt:
            continue
        gt.append(tuple(X))

    cau = ""
    for X in gt:
        Z = list(X)
        R = max(Z) - min(Z)
        debai = ("Consider the following data set:\\\\\n" + r"\begin{center}" + _bang(Z) + r"\end{center}" +
                 "\n" + "Compute the range of the data set.")
        giai = (r"$R = x_{\max} - x_{\min} = %s - %s = %s$."
                % (_xx5(max(Z)), _xx5(min(Z)), _xx5(R)))
        nhieu = _ba_nhieu5(_xx5(R), [_ml(1, _xx5(max(Z) + min(Z))), _ml(2, _xx5(max(Z))),
                                     _ml(2, _xx5(min(Z)))],
                           buoc=lambda t: _xx5(R + t))
        cau += MC_SA_answer_text(debai, _xx5(R), nhieu, giai, 0, 0, 2)
    return cau


def L10_C5_B14_TH080_MC_A_01(socau, dang=1):
    r"""Tính khoảng tứ phân vị của mẫu số liệu.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        n = random.choice([8, 9, 10, 11])
        X = _mau_so_lieu(n, 10, 50,
                         lambda Y: all(_dep(q, 2) for q in _tu_phan_vi(Y)))
        if X is None or tuple(X) in gt:
            continue
        gt.append(tuple(X))

    cauTN = ""
    for X in gt:
        Z = list(X)
        q1, q2, q3 = _tu_phan_vi(Z)
        delta = q3 - q1
        dung = r"$%s$" % _xx5(delta)
        nhieu = [r"$%s$" % x for x in _ba_nhieu5(
            _xx5(delta), [_ml(1, _xx5(q3 + q1)), _ml(2, _xx5(max(Z) - min(Z))), _ml(3, _xx5(q2)),
                          _ml(3, _xx5(q3))],
            buoc=lambda t: _xx5(delta + t))]
        debai = ("Given a data set arranged in nondecreasing order:\\\\\n" + r"\begin{center}" + _bang(Z) + r"\end{center}" +
                 "\n" + "What is the interquartile range of the data set?")
        giai = ("First find the three quartiles: $Q_1 = %s$, $Q_2 = %s$, $Q_3 = %s$." % (_xx5(q1), _xx5(q2), _xx5(q3)) +
                "\\\\\nThe interquartile range is $\\Delta_Q = Q_3 - Q_1 = %s - %s = %s$."
                % (_xx5(q3), _xx5(q1), _xx5(delta)) +
                "\\\\\nUnlike the range, $\\Delta_Q$ measures only the spread of the middle $50\\%$ of the data, so it is \\textbf{not} distorted by outliers.")
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C5_B14_TH080_SA_A_01(socau):
    r"""Khoảng tứ phân vị - trả lời ngắn.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        n = random.choice([8, 9, 10, 11, 12])
        X = _mau_so_lieu(n, 10, 60,
                         lambda Y: all(_dep(q, 2) for q in _tu_phan_vi(Y)))
        if X is None or tuple(X) in gt:
            continue
        gt.append(tuple(X))

    cau = ""
    for X in gt:
        Z = list(X)
        q1, q2, q3 = _tu_phan_vi(Z)
        delta = q3 - q1
        debai = ("Given a data set arranged in nondecreasing order:\\\\\n" + r"\begin{center}" + _bang(Z) + r"\end{center}" +
                 "\n" + "Compute the interquartile range of the data set.")
        giai = (r"$Q_1 = %s$, $Q_2 = %s$, $Q_3 = %s$."
                % (_xx5(q1), _xx5(q2), _xx5(q3)) +
                "\\\\\n"
                r"$\Delta_Q = Q_3 - Q_1 = %s - %s = %s$."
                % (_xx5(q3), _xx5(q1), _xx5(delta)))
        nhieu = _ba_nhieu5(_xx5(delta), [_ml(1, _xx5(q3 + q1)), _ml(2, _xx5(max(Z) - min(Z))),
                                         _ml(3, _xx5(q2))],
                           buoc=lambda t: _xx5(delta + t))
        cau += MC_SA_answer_text(debai, _xx5(delta), nhieu, giai, 0, 0, 2)
    return cau


def _bang_tinh_phuong_sai(X):
    """Dòng lời giải trình bày từng bình phương độ lệch."""
    tb = _so_trung_binh(X)
    cac = [r"\left(%s - %s\right)^2" % (_xx5(x), _xx5(tb)) for x in X]
    return " + ".join(cac)


def L10_C5_B14_TH081_MC_A_01(socau, dang=1):
    r"""Tính phương sai của mẫu số liệu.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.

    Dùng đúng công thức lớp 10: chia cho $n$, KHÔNG phải $n-1$.
    """
    gt = []
    while len(gt) < socau:
        X = _mau_phuong_sai_dep(random.choice([5, 6, 8]), 2, 15)
        if X is None or tuple(X) in gt:
            continue
        gt.append(tuple(X))

    cauTN = ""
    for X in gt:
        Z = list(X)
        n = len(Z)
        tb = _so_trung_binh(Z)
        ps = _phuong_sai(Z)
        tong_bp = ps * n
        dung = r"$%s$" % _xx5(ps)
        nhieu = [r"$%s$" % x for x in _ba_nhieu5(
            _xx5(ps), [_ml(1, _xx5(tong_bp / (n - 1))), _ml(2, _xx5(tong_bp)),
                       _ml(3, _xx5(math.sqrt(ps))), _ml(4, _xx5(tb))],
            buoc=lambda t: _xx5(ps + t / 2.0))]
        debai = ("Consider the following data set:\\\\\n" + r"\begin{center}" + _bang(Z) + r"\end{center}" +
                 "\n" + "What is the variance of the data set?")
        giai = (r"\textbf{Step 1.} The mean: $\overline{x} = \dfrac{%s}{%d} = %s$."
                % (_xx5(sum(Z)), n, _xx5(tb)) +
                "\\\\\n\\textbf{Step 2.} The sum of the squared deviations:\\\\\n$%s = %s$." % (_bang_tinh_phuong_sai(Z), _xx5(tong_bp)) +
                "\\\\\n\\textbf{Step 3.} The variance is $s^2 = \\dfrac{%s}{%d} = %s$."
                % (_xx5(tong_bp), n, _xx5(ps)) +
                "\\\\\nNote that the Grade 10 curriculum divides by $n$ (the number of values), not by $n-1$.")
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


@sa_bon_ki_tu
def L10_C5_B14_TH081_SA_A_01(socau):
    r"""Phương sai của mẫu - trả lời ngắn.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        X = _mau_phuong_sai_dep(random.choice([5, 6, 8, 10]), 2, 18)
        if X is None or tuple(X) in gt:
            continue
        gt.append(tuple(X))

    cau = ""
    for X in gt:
        Z = list(X)
        n = len(Z)
        tb = _so_trung_binh(Z)
        ps = _phuong_sai(Z)
        debai = ("Consider the following data set:\\\\\n" + r"\begin{center}" + _bang(Z) + r"\end{center}" +
                 "\n" + "Compute the variance of the data set.")
        giai = (r"$\overline{x} = \dfrac{%s}{%d} = %s$."
                % (_xx5(sum(Z)), n, _xx5(tb)) +
                "\\\\\n"
                r"$s^2 = \dfrac{1}{%d}\left[%s\right] = %s$."
                % (n, _bang_tinh_phuong_sai(Z), _xx5(ps)))
        nhieu = _ba_nhieu5(_xx5(ps), [_ml(1, _xx5(ps * n / (n - 1))), _ml(2, _xx5(ps * n)),
                                      _ml(3, _xx5(math.sqrt(ps)))],
                           buoc=lambda t: _xx5(ps + t / 2.0))
        cau += MC_SA_answer_text(debai, _xx5(ps), nhieu, giai, 0, 0, 2)
    return cau


def L10_C5_B14_TH082_MC_A_01(socau, dang=1):
    r"""Tính độ lệch chuẩn của mẫu số liệu.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.

    Số liệu được lọc sao cho căn bậc hai của phương sai ra SỐ THẬP PHÂN
    HỮU HẠN - nếu không, đáp số là số vô tỉ, không so khớp được.
    """
    gt = []
    while len(gt) < socau:
        X = _mau_phuong_sai_dep(random.choice([5, 6, 8]), 2, 16,
                                can_do_lech=True)
        if X is None or tuple(X) in gt:
            continue
        gt.append(tuple(X))

    cauTN = ""
    for X in gt:
        Z = list(X)
        n = len(Z)
        ps = _phuong_sai(Z)
        s = math.sqrt(ps)
        dung = r"$%s$" % _xx5(s)
        nhieu = [r"$%s$" % x for x in _ba_nhieu5(
            _xx5(s), [_ml(1, _xx5(ps)), _ml(2, _xx5(s * s * n)), _ml(3, _xx5(_so_trung_binh(Z))),
                      _xx5(s * 2)],
            buoc=lambda t: _xx5(s + t / 2.0))]
        debai = ("Consider the following data set:\\\\\n" + r"\begin{center}" + _bang(Z) + r"\end{center}" +
                 "\n" + "What is the standard deviation of the data set?")
        giai = (r"The variance: $s^2 = \dfrac{1}{%d}\left[%s\right] = %s$."
                % (n, _bang_tinh_phuong_sai(Z), _xx5(ps)) +
                "\\\\\nThe standard deviation is the square root of the variance:\\\\\n$s = \\sqrt{%s} = %s$." % (_xx5(ps), _xx5(s)) +
                "\\\\\nThe standard deviation has the \\textbf{same unit} as the data, so it is easier to interpret than the variance.")
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C5_B14_TH082_SA_A_01(socau):
    r"""Độ lệch chuẩn - trả lời ngắn.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        X = _mau_phuong_sai_dep(random.choice([5, 6, 8, 10]), 2, 18,
                                can_do_lech=True)
        if X is None or tuple(X) in gt:
            continue
        gt.append(tuple(X))

    cau = ""
    for X in gt:
        Z = list(X)
        n = len(Z)
        ps = _phuong_sai(Z)
        s = math.sqrt(ps)
        debai = ("Consider the following data set:\\\\\n" + r"\begin{center}" + _bang(Z) + r"\end{center}" +
                 "\n" + "Compute the standard deviation of the data set.")
        giai = (r"$s^2 = \dfrac{1}{%d}\left[%s\right] = %s$."
                % (n, _bang_tinh_phuong_sai(Z), _xx5(ps)) +
                "\\\\\n"
                r"$s = \sqrt{%s} = %s$." % (_xx5(ps), _xx5(s)))
        nhieu = _ba_nhieu5(_xx5(s), [_ml(1, _xx5(ps)), _ml(2, _xx5(ps * n)),
                                     _ml(3, _xx5(_so_trung_binh(Z)))],
                           buoc=lambda t: _xx5(s + t / 2.0))
        cau += MC_SA_answer_text(debai, _xx5(s), nhieu, giai, 0, 0, 2)
    return cau


def L10_C5_B14_TH083_MC_A_01(socau, dang=1):
    r"""Ý nghĩa của độ phân tán trong tình huống thực tiễn.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    DUNG = [
        (r"Two shooters have the same mean score; the one with the smaller standard deviation shoots more \textbf{consistently}",
         "a small standard deviation means the scores differ little around the mean"),
        (r"The interquartile range is \textbf{less affected} by outliers than the range",
         r"the range uses only the largest and smallest values, so one unusual value changes it completely, whereas the interquartile range measures only the spread of the middle $50\%$ of the data"),
        (r"The variance and the standard deviation are \textbf{always nonnegative}",
         "both are computed from a sum of squares, so they cannot be negative"),
    ]
    SAI = [
        _ml(1, "The larger the standard deviation, the more uniform the data set"),
        _ml(9, "The range is always less than the interquartile range"),
        _ml(10, "The variance has the same unit of measurement as the original data"),
        _ml(7, "Two data sets with the same mean must have the same standard deviation"),
    ]
    gt = []
    while len(gt) < socau:
        i = random.randrange(len(DUNG))
        if i not in gt:
            gt.append(i)
        if len(gt) >= len(DUNG):
            break

    cauTN = ""
    for i in gt:
        mo_ta, ly_do = DUNG[i]
        debai = (r"Which of the following statements about measures of spread is \textbf{true}?")
        giai = ("``%s'' is true, because %s." % (mo_ta, ly_do) +
                "\\\\\nThe other statements are all false. Note: the variance has the \\textbf{square} of the data's unit, only the standard deviation has the same unit as the data; and two data sets with the same mean can still have very different spreads.")
        cauTN += _MC_khong_cham(debai, "%s." % mo_ta,
                                   ["%s." % t for t in SAI], giai, 0, 0, dang)
    return cauTN


def _cap_mau_khac_do_on_dinh(n, lo, hi, lan_thu=800):
    """Hai mẫu CÙNG số trung bình nhưng khác độ lệch chuẩn rõ rệt.

    Đây là tình huống kinh điển: chỉ nhìn số trung bình thì không phân
    biệt được, phải dùng độ lệch chuẩn.
    """
    for _ in range(lan_thu):
        A = _mau_phuong_sai_dep(n, lo, hi, can_do_lech=True, lan_thu=60)
        if A is None:
            continue
        tb = _so_trung_binh(A)
        if not float(tb).is_integer():
            continue
        B = _mau_phuong_sai_dep(n, lo, hi, can_do_lech=True, lan_thu=60)
        if B is None or _so_trung_binh(B) != tb:
            continue
        sa, sb = math.sqrt(_phuong_sai(A)), math.sqrt(_phuong_sai(B))
        if abs(sa - sb) < 0.5:
            continue
        return A, B
    return None, None


def L10_C5_B14_VD083_MC_A_01(socau, dang=1):
    r"""So sánh độ ổn định của hai mẫu số liệu thực tiễn.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    thu = 0
    while len(gt) < socau and thu < 30:
        thu += 1
        A, B = _cap_mau_khac_do_on_dinh(random.choice([5, 6]), 5, 14)
        if A is None:
            continue
        v = (tuple(A), tuple(B))
        if v not in gt:
            gt.append(v)

    cauTN = ""
    for A, B in gt:
        A, B = list(A), list(B)
        tb = _so_trung_binh(A)
        sa, sb = math.sqrt(_phuong_sai(A)), math.sqrt(_phuong_sai(B))
        on_dinh = "An" if sa < sb else "Binh"
        # Co Lan 22/12/2026: 4 phuong an cung mot khuon, dai nhu nhau (2 ban x
        # nho/lon), khong nhac diem trung binh - tranh lo dap an vi cau dai.
        kia = "Binh" if on_dinh == "An" else "An"
        vi_nho = "Student %s shoots more consistently, because of the smaller standard deviation"
        vi_lon = "Student %s shoots more consistently, because of the larger standard deviation"
        dung = vi_nho % on_dinh
        nhieu = [_ml(1, vi_lon % kia), _ml(2, vi_nho % kia), _ml(3, vi_lon % on_dinh)]
        debai = ("The shooting scores over $%d$ rounds of two shooters, An and Binh, were recorded:" % len(A) +
                 "\\\\\n" + r"An: \quad " + _bang(A) +
                 "\\\\\n" + r"Binh: \quad " + _bang(B) +
                 "\\\\\n" +
                 r"Who shoots more \textbf{consistently}, and why?")
        giai = (r"Mean: An $= %s$, Binh $= %s$ - \textbf{equal}, so the two cannot be told apart yet."
                % (_xx5(tb), _xx5(_so_trung_binh(B))) +
                "\\\\\nStandard deviation: An $s_A = %s$, Binh $s_B = %s$."
                % (_xx5(sa), _xx5(sb)) +
                "\\\\\nThe standard deviation measures how much the values differ around the mean, so the \\textbf{smaller} the standard deviation, the more consistent.\\\\\nHence student %s shoots more consistently." % on_dinh)
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C5_B14_VD084_MC_A_01(socau, dang=1):
    r"""Đếm số giá trị bất thường của mẫu số liệu chưa sắp xếp nhờ khoảng tứ phân vị.

    Viết lại 22/12/2026 (cô Lan: hỏi "giá trị nào" thì nhìn là đoán ra)."""
    return _c5_dem_bat_thuong_day_so(socau, dang, False)


def L10_C5_B14_VD084_TL_A_01(socau, dong=1):
    r"""Tự luận: đánh giá mức độ ổn định và kết luận.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    thu = 0
    while len(gt) < socau and thu < 30:
        thu += 1
        A, B = _cap_mau_khac_do_on_dinh(random.choice([5, 6]), 5, 14)
        if A is None:
            continue
        v = (tuple(A), tuple(B))
        if v not in gt:
            gt.append(v)

    cauTN = ""
    for A, B in gt:
        A, B = list(A), list(B)
        n = len(A)
        tb = _so_trung_binh(A)
        psA, psB = _phuong_sai(A), _phuong_sai(B)
        sa, sb = math.sqrt(psA), math.sqrt(psB)
        on_dinh = "production line I" if sa < sb else "production line II"

        debai = ("The weights (in grams) of $%d$ products chosen at random from each production line were recorded:" % n +
                 "\\\\\n" + r"Production line I: \quad " + _bang(A) +
                 "\\\\\n" + r"Production line II: \quad " + _bang(B))

        hoi_a = "Find the mean weight of the products of each production line."
        giai_a = (r"Production line I: $\overline{x}_1 = \dfrac{%s}{%d} = %s$ (g)."
                  % (_xx5(sum(A)), n, _xx5(tb)) +
                  "\\\\\nProduction line II: $\\overline{x}_2 = \\dfrac{%s}{%d} = %s$ (g)."
                  % (_xx5(sum(B)), n, _xx5(_so_trung_binh(B))) +
                  "\\\\\nThe two production lines have \\textbf{equal} mean weights.")

        hoi_b = "Find the variance and the standard deviation for each production line."
        giai_b = (r"Production line I: $s_1^2 = \dfrac{1}{%d}\left[%s\right] = %s$, so $s_1 = \sqrt{%s} = %s$ (g)."
                  % (n, _bang_tinh_phuong_sai(A), _xx5(psA), _xx5(psA),
                     _xx5(sa)) +
                  "\\\\\nProduction line II: $s_2^2 = \\dfrac{1}{%d}\\left[%s\\right] = %s$, so $s_2 = \\sqrt{%s} = %s$ (g)."
                  % (n, _bang_tinh_phuong_sai(B), _xx5(psB), _xx5(psB),
                     _xx5(sb)))

        hoi_c = (r"Which production line is more \textbf{stable}? Explain.")
        giai_c = ("The two production lines have the same mean weight, so we must look at the spread.\\\\\n$s_1 = %s$ and $s_2 = %s$, and the smaller the standard deviation, the less the weights of the products differ around the mean." % (_xx5(sa), _xx5(sb)) +
                  "\\\\\nHence %s produces more stably." % on_dinh)

        ds_abcd = [(hoi_a, r"\overline{x}_1 = \overline{x}_2 = %s" % _xx5(tb),
                    giai_a),
                   (hoi_b, r"s_1 = %s,\ s_2 = %s" % (_xx5(sa), _xx5(sb)),
                    giai_b),
                   (hoi_c, r"\text{%s}" % on_dinh, giai_c)]
        cauTN += TL_answer_text(debai, ds_abcd, 0, 0, dong)
    return cauTN


# =====================================================================
# CÂU ĐÚNG/SAI - bốn ý phải TĂNG DẦN mức độ NB, TH, VD, VDC
# =====================================================================

# ---------------------------------------------------------------------
# ĐÚNG/SAI CHƯƠNG 5 - MẪU SỐ LIỆU CHO BẰNG BẢNG TẦN SỐ (cô Lan 22/12/2026)
#   a) NB  bài 13: số đặc trưng đo xu thế trung tâm
#   b) TH  bài 14: khoảng biến thiên, khoảng tứ phân vị
#   c) VD  TF_A hỏi bài 13, TF_B hỏi bài 14
#   d) VDC cộng, trừ, nhân, chia mọi giá trị -> số đặc trưng thay đổi ra sao
# Mỗi ý có nhiều phát biểu đúng, nhiều phát biểu sai, số lượng bằng nhau.
# ---------------------------------------------------------------------

# (câu dẫn, tên hàng giá trị, giá trị nhỏ nhất có thể chọn, các cỡ mẫu)
_TF5_BOI_CANH_A = [
    (r"The daily self-study times (in hours) of $%d$ students are given in the following frequency table:",
     r"Time (hours)", (1, 2), (20, 25, 30, 40)),
    (r"The daily walking distances (in km) of $%d$ people are given in the following frequency table:",
     r"Distance (km)", (2, 3), (20, 25, 30, 40)),
    (r"The bus waiting times (in minutes) of $%d$ passengers are given in the following frequency table:",
     r"Time (minutes)", (3, 4, 5, 6), (20, 25, 40, 50)),
]
_TF5_BOI_CANH_B = [
    (r"The masses (in kg) of $%d$ watermelons are given in the following frequency table:",
     r"Mass (kg)", (2, 3), (20, 25, 30, 40)),
    (r"The lengths (in cm) of $%d$ young fish are given in the following frequency table:",
     r"Length (cm)", (5, 6, 7, 8), (20, 25, 40, 50)),
    (r"The times (in minutes) that $%d$ students took to solve a math problem are given in the following frequency table:",
     r"Time (minutes)", (4, 5, 6, 7), (20, 25, 30, 40)),
]


def _tf5_mau(boi_canh, lan_thu=20000):
    """Sinh mẫu cho bằng bảng tần số: một mốt, số trung bình gọn 1 chữ số,
    phương sai gọn 2 chữ số thập phân, số trung bình khác trung vị."""
    for _ in range(lan_thu):
        dan, hang, dau, co_mau = random.choice(boi_canh)
        n = random.choice(co_mau)
        k = random.choice([5, 6])
        x0 = random.choice(dau)
        xs = list(range(x0, x0 + k))
        cat = sorted(random.sample(range(1, n), k - 1))
        ms = [b - a for a, b in zip([0] + cat, cat + [n])]
        if ms.count(max(ms)) != 1 or max(ms) > n // 2 or max(ms) in xs:
            continue
        # tần số tăng dần tới mốt rồi giảm dần - số liệu giống thực tế
        dinh = ms.index(max(ms))
        if ms[:dinh] != sorted(ms[:dinh]) or ms[dinh:] != sorted(ms[dinh:], reverse=True):
            continue
        Z = [x for x, m in zip(xs, ms) for _ in range(m)]
        tb, ps = _so_trung_binh(Z), _phuong_sai(Z)
        q1, q2, q3 = _tu_phan_vi(Z)
        if not _dep(tb, 1) or not _dep(ps, 2) or abs(tb - q2) < 1e-9 or q3 - q1 < 1:
            continue
        s = math.sqrt(ps)
        if any(abs(abs(x - tb) - s) < 1e-6 for x in xs):
            continue
        return {"dan": dan % n, "hang": hang, "n": n, "k": k, "xs": xs, "ms": ms,
                "Z": Z, "tb": tb, "ps": ps, "s": s, "q1": q1, "q2": q2, "q3": q3,
                "R": xs[-1] - xs[0], "dq": q3 - q1, "mot": xs[ms.index(max(ms))]}
    raise CauHongError("L10_C5_TF: khong sinh duoc bang tan so dep")


def _tf5_de(d):
    """Câu dẫn kèm bảng tần số."""
    return (d["dan"] + "\n" + r"\begin{center}\begin{tabular}{|c|" + "c|" * d["k"] + r"}\hline " +
            d["hang"] + " & " + " & ".join("$%d$" % x for x in d["xs"]) + r" \\ \hline " +
            r"Frequency" + " & " + " & ".join("$%d$" % m for m in d["ms"]) +
            r" \\ \hline\end{tabular}\end{center}")


def _tf5_y(dung, sai):
    """Trộn số phát biểu đúng BẰNG số phát biểu sai để ý ấy đúng/sai ngang nhau."""
    co = {t for t, _ in dung}
    sai = list({t: (t, g) for t, g in sai if t not in co}.values())  # bỏ phát biểu trùng
    m = min(len(dung), len(sai))
    return ([(r"{\True %s}" % t, r"True. " + g[:1].upper() + g[1:]) for t, g in random.sample(dung, m)] +
            [("{%s}" % t, r"False. Correct solution: " + g) for t, g in random.sample(sai, m)])


def _tf5_giua(dau, m):
    """Trung vị của m số liệu liên tiếp bắt đầu từ số liệu thứ dau (viết bằng x_i)."""
    if m % 2 == 1:
        return "x_{%d}" % (dau + m // 2)
    return r"\dfrac{x_{%d} + x_{%d}}{2}" % (dau + m // 2 - 1, dau + m // 2)


def _tf5_giai(d):
    """Các đoạn lời giải dùng chung."""
    n, nua = d["n"], d["n"] // 2
    tong = " + ".join(r"%d \cdot %d" % (m, x) for x, m in zip(d["xs"], d["ms"]))
    lech = " + ".join(r"%d \cdot \left(%d - %s\right)^2" % (m, x, _xx5(d["tb"]))
                      for x, m in zip(d["xs"], d["ms"]))
    return {
        "tb": r"$\overline{x} = \dfrac{%s}{%d} = %s$" % (tong, n, _xx5(d["tb"])),
        "q2": r"$M_e = %s = %s$" % (_tf5_giua(1, n), _xx5(d["q2"])),
        "dq": r"$Q_1 = %s = %s$, $Q_3 = %s = %s$, $\Delta_Q = Q_3 - Q_1 = %s$"
              % (_tf5_giua(1, nua), _xx5(d["q1"]), _tf5_giua(n - nua + 1, nua), _xx5(d["q3"]), _xx5(d["dq"])),
        "R": r"$R = %d - %d = %d$" % (d["xs"][-1], d["xs"][0], d["R"]),
        "ps": r"$s^2 = \dfrac{%s}{%d} = %s$" % (lech, n, _xx5(d["ps"])),
    }


def _tf5_a(d, g):
    """a) NB - bài 13: mốt, vị trí của trung vị, công thức số trung bình, Q2."""
    n, k, giua = d["n"], d["k"], d["n"] // 2
    mot = r"The mode of the data set is $%d$"
    vt1 = r"When the data are arranged in non-decreasing order, the median is the data value in position $%d$"
    vt2 = r"When the data are arranged in non-decreasing order, the median is the mean of the data values in positions $%d$ and $%d$"
    ct = r"The mean of the data set is computed by $\overline{x} = \dfrac{%s}{%d}$"
    tu = r"%s of the data set is the same as the median of the data set"
    co_ts = " + ".join(r"%d \cdot %d" % (m, x) for x, m in zip(d["xs"], d["ms"]))
    khong_ts = " + ".join("%d" % x for x in d["xs"])
    g_mot = r"the value $%d$ has the greatest frequency (equal to $%d$), so the mode is $%d$." % (d["mot"], max(d["ms"]), d["mot"])
    g_ct = r"each value must be multiplied by its frequency, and the total is then divided by the sample size $n = %d$." % n
    g_tu = r"the second quartile $Q_2$ is the median; $Q_1$ and $Q_3$ are the medians of the lower half and the upper half of the data."
    if n % 2 == 1:
        g_vt = r"$n = %d$ is odd, so the median is the middle data value, in position $%d$." % (n, giua + 1)
        vt_dung, vt_sai = vt1 % (giua + 1), [vt1 % giua, vt2 % (giua, giua + 1)]
    else:
        g_vt = (r"$n = %d$ is even, so the median is the mean of the two middle data values, in positions $%d$ and $%d$."
                % (n, giua, giua + 1))
        vt_dung, vt_sai = vt2 % (giua, giua + 1), [vt1 % giua, vt1 % (giua + 1)]
    dung = [(mot % d["mot"], g_mot), (vt_dung, g_vt), (ct % (co_ts, n), g_ct),
            (tu % r"The second quartile", g_tu)]
    sai = [(_ml(1, mot % max(d["ms"])), g_mot),
           (_ml(3, mot % (d["xs"][-1] if d["xs"][-1] != d["mot"] else d["xs"][0])), g_mot),
           (_ml(2, random.choice(vt_sai)), g_vt),
           (_ml(3, ct % (khong_ts, k)), g_ct), (_ml(5, ct % (co_ts, k)), g_ct),
           (_ml(5, tu % random.choice([r"The first quartile", r"The third quartile"])), g_tu)]
    return _tf5_y(dung, sai)


def _tf5_b(d, g):
    """b) TH - bài 14: khoảng biến thiên, khoảng tứ phân vị."""
    R, dq = d["R"], d["dq"]
    bt = r"The range of the data set is $%s$"
    tpv = r"The interquartile range of the data set is $%s$"
    hon = r"The range is greater than the interquartile range by $%s$ units"
    g_bt = r"the range is the difference between the greatest value and the least value (not between the frequencies), " + g["R"] + "."
    g_tpv = r"arranging the data in non-decreasing order $x_1; x_2; \ldots; x_{%d}$, we have " % d["n"] + g["dq"] + "."
    g_hon = g["R"] + "; " + g["dq"] + r". Hence their difference is $%s$." % _xx5(R - dq)
    dung = [(bt % _xx5(R), g_bt), (tpv % _xx5(dq), g_tpv), (hon % _xx5(R - dq), g_hon)]
    sai = [(_ml(5 if v != d["xs"][-1] else 2, bt % _xx5(v), True), g_bt) for v in sorted({max(d["ms"]) - min(d["ms"]), d["xs"][-1]}) if v != R]
    sai += [(_ml(3 if v in (d["q2"], d["q3"]) else 4, tpv % _xx5(v), True), g_tpv) for v in sorted({d["q2"], d["q3"], d["q2"] - d["q1"]}) if v > 0 and v != dq]
    sai += [(hon % _xx5(R - dq + 1), g_hon)]
    return _tf5_y(dung, sai)


def _tf5_c13(d, g):
    """c) VD - bài 13: phải tính số trung bình, trung vị rồi mới so sánh, đếm."""
    tb, tv, n = d["tb"], d["q2"], d["n"]
    ss = r"The mean of the data set is %s the median of the data set"
    lon, nho, bang = r"greater than", r"less than", r"equal to"
    lech = r"The mean and the median of the data set differ by $%s$ units"
    dem = r"Exactly $%d$ data values in the data set are greater than the mean"
    c = sum(m for x, m in zip(d["xs"], d["ms"]) if x > tb)
    c0 = sum(1 for x in d["xs"] if x > tb)
    kt = _so_trung_binh(d["xs"])  # quên nhân tần số
    chung = g["tb"] + "; " + g["q2"]
    g_ss = chung + r". Comparing the two results, the mean is %s the median." % (lon if tb > tv else nho)
    g_lech = chung + r". The two numbers differ by $%s$ units." % _xx5(abs(tb - tv))
    g_dem = g["tb"] + r". Adding the frequencies of the values greater than $%s$ gives $%d$ data values." % (_xx5(tb), c)
    dung = [(ss % (lon if tb > tv else nho), g_ss), (lech % _xx5(abs(tb - tv)), g_lech), (dem % c, g_dem)]
    sai = [(ss % (nho if tb > tv else lon), g_ss), (ss % bang, g_ss),
           (_ml(6, dem % (n - c)), g_dem), (_ml(3, dem % c0), g_dem)]
    sai += [(_ml(3, lech % _xx5(v), True), g_lech) for v in sorted({abs(kt - tv), abs(kt - tb)}) if v > 1e-9]
    return _tf5_y(dung, sai)


def _tf5_c14(d, g):
    """c) VD - bài 14: phương sai, độ lệch chuẩn, giá trị ngoại lệ, đếm quanh số trung bình."""
    xs, ms, tb, ps, s, n = d["xs"], d["ms"], d["tb"], d["ps"], d["s"], d["n"]
    tps = r"The variance of the data set is $%s$"
    tdl = r"The standard deviation of the data set (rounded to the nearest hundredth) is $%s$"
    tnl = r"The data set %s outliers"
    co, khong = r"has", r"has no"
    tdem = r"Exactly $%d$ data values in the data set are greater than $\overline{x} - s$ and less than $\overline{x} + s$"
    c = sum(m for x, m in zip(xs, ms) if abs(x - tb) < s)
    c0 = sum(1 for x in xs if abs(x - tb) < s)
    duoi, tren = d["q1"] - 1.5 * d["dq"], d["q3"] + 1.5 * d["dq"]
    nl = [x for x in xs if x < duoi or x > tren]
    ps0 = _phuong_sai(xs)  # quên nhân tần số
    g_ps = g["tb"] + "; " + g["ps"] + "."
    g_dl = g["tb"] + "; " + g["ps"] + r", so the standard deviation is $s = \sqrt{%s} \approx %s$." % (_xx5(ps), _xx5(s))
    g_nl = (g["dq"] + r". An outlier is a value less than $Q_1 - 1.5\Delta_Q = %s$ or greater than $Q_3 + 1.5\Delta_Q = %s$; "
            % (_xx5(duoi, 3), _xx5(tren, 3)) +
            (r"here the outlying value(s): $%s$." % "; ".join(str(x) for x in nl) if nl
             else r"here no value satisfies this."))
    g_dem = (g["tb"] + "; " + g["ps"] + r"; $s \approx %s$. Adding the frequencies of the values between $%s$ and $%s$ gives $%d$ data values."
             % (_xx5(s), _xx5(tb - s), _xx5(tb + s), c))
    dung = [(tps % _xx5(ps), g_ps), (tdl % _xx5(s), g_dl), (tnl % (co if nl else khong), g_nl), (tdem % c, g_dem)]
    sai = [(_ml(3, tps % _xx5(s)), g_ps), (_ml(5, tps % _xx5(ps0)), g_ps), (_ml(1, tdl % _xx5(ps)), g_dl), (_ml(5, tdl % _xx5(math.sqrt(ps0))), g_dl),
           (_ml(1, tnl % (khong if nl else co)), g_nl), (tdem % (n - c), g_dem), (_ml(5, tdem % c0), g_dem)]
    return _tf5_y(dung, sai)


def _tf5_d(d, g):
    """d) VDC - cộng, trừ, nhân, chia mọi giá trị: các số đặc trưng thay đổi thế nào."""
    tam = [(r"the mean", d["tb"]), (r"the median", d["q2"]), (r"the mode", d["mot"]),
           (r"the first quartile", d["q1"]), (r"the third quartile", d["q3"])]
    tan = [(r"the range", d["R"]), (r"the interquartile range", d["dq"]), (r"the standard deviation", None)]
    ten_ps, ps = r"the variance", d["ps"]
    tang, giam = r"%s increases by $%s$ units", r"%s decreases by $%s$ units"
    gap, chia, moi = r"%s is multiplied by $%s$", r"%s is divided by $%s$", r"the new value of %s is $%s$"
    y_nguyen = r"%s does not change"
    g_doi = r"every value %s by $%d$, so %s also %s by $%d$ units, from $%s$ to $%s$."
    g_yen = r"adding or subtracting the same number leaves the differences between the values and all $x_i - \overline{x}$ unchanged, so %s does not change."
    dung, sai = [], []

    kieu = random.choice(["cong", "tru", "nhan", "chia", "kep"])
    if kieu in ("cong", "tru"):
        c = random.randint(2, 9) if kieu == "cong" else random.randint(1, max(1, d["xs"][0] - 1))
        dau = 1 if kieu == "cong" else -1
        mo = (r"If $%d$ is added to every value of the data set, then " if dau == 1
              else r"If $%d$ is subtracted from every value of the data set, then ") % c
        doi = tang if dau == 1 else giam
        chu = r"increases" if dau == 1 else r"decreases"
        for ten, v in tam:
            gi = g_doi % (chu, c, ten, chu, c, _xx5(v), _xx5(v + dau * c))
            dung.append((mo + doi % (ten, c), gi))
            sai.append((_ml(4, mo + y_nguyen % ten), gi))
        for ten, _ in tan + [(ten_ps, ps)]:
            dung.append((mo + y_nguyen % ten, g_yen % ten))
            sai.append((_ml(3, mo + doi % (ten, c)), g_yen % ten))
    elif kieu in ("nhan", "chia"):
        k = random.choice([2, 3, 4, 5]) if kieu == "nhan" else random.choice([2, 5])
        nhan = kieu == "nhan"
        mo = (r"If every value of the data set is multiplied by $%d$, then " if nhan
              else r"If every value of the data set is divided by $%d$, then ") % k
        lan, dv = (gap, tang) if nhan else (chia, giam)
        for ten, v in tam + tan:
            if v is None:
                gi = (r"each $x_i - \overline{x}$ is multiplied by $%d$, so the variance is multiplied by $%d^2$; hence %s is multiplied by $%d$."
                      if nhan else
                      r"each $x_i - \overline{x}$ is divided by $%d$, so the variance is divided by $%d^2$; hence %s is divided by $%d$."
                      ) % (k, k, ten, k)
                sai.append((_ml(12, mo + lan % (ten, k * k)), gi))
            else:
                sau = v * k if nhan else v / float(k)
                gi = (r"%s is multiplied by $%d$, from $%s$ to $%s$, that is, it increases by $%s$ units." if nhan else
                      r"%s is divided by $%d$, from $%s$ to $%s$, that is, it decreases by $%s$ units."
                      ) % (ten, k, _xx5(v), _xx5(sau), _xx5(abs(sau - v)))
                dung.append((mo + dv % (ten, _xx5(abs(sau - v))), gi))
                if abs(abs(sau - v) - k) > 1e-9:
                    sai.append((_ml(8, mo + dv % (ten, k)), gi))
            dung.append((mo + lan % (ten, k), gi))
            sai.append((_ml(7, mo + y_nguyen % ten), gi))
        gi = (r"each $x_i - \overline{x}$ is multiplied by $%d$, so its square is multiplied by $%d^2 = %d$; hence the variance is multiplied by $%d$."
              if nhan else
              r"each $x_i - \overline{x}$ is divided by $%d$, so its square is divided by $%d^2 = %d$; hence the variance is divided by $%d$."
              ) % (k, k, k * k, k * k)
        dung += [(mo + lan % (ten_ps, k * k), gi)]
        sai += [(_ml(4, mo + lan % (ten_ps, k)), gi)]
    else:
        k, c = random.choice([2, 3]), random.randint(1, 5)
        mo = r"If every value of the data set is multiplied by $%d$ and then increased by $%d$, then " % (k, c)
        for ten, v in tam:
            gi = r"%s is also multiplied by $%d$ and then increased by $%d$: $%d \cdot %s + %d = %s$." % (
                ten, k, c, k, _xx5(v), c, _xx5(k * v + c))
            dung.append((mo + moi % (ten, _xx5(k * v + c)), gi))
            sai.append((_ml(5, mo + moi % (ten, _xx5(k * (v + c)))), gi))
            sai.append((_ml(5, mo + moi % (ten, _xx5(k * v))), gi))
        for ten, v in tan[:2]:
            gi = r"the addition does not change %s; only the multiplication makes it $%d$ times as large: $%d \cdot %s = %s$." % (
                ten, k, k, _xx5(v), _xx5(k * v))
            dung.append((mo + moi % (ten, _xx5(k * v)), gi))
            sai.append((_ml(3, mo + moi % (ten, _xx5(k * v + c))), gi))
        gi = r"the addition does not change the variance; multiplying by $%d$ makes the variance $%d^2$ times as large: $%d \cdot %s = %s$." % (
            k, k, k * k, _xx5(ps), _xx5(k * k * ps))
        dung.append((mo + moi % (ten_ps, _xx5(k * k * ps)), gi))
        sai += [(_ml(3, mo + moi % (ten_ps, _xx5(k * k * ps + c))), gi), (_ml(4, mo + moi % (ten_ps, _xx5(k * ps))), gi)]
    return _tf5_y(dung, sai)


def L10_C5_TF_A_01(socau, socot=1):
    r"""Đúng/Sai - bảng tần số; ý c) hỏi bài 13 (xu thế trung tâm).

    Viết lại 22/12/2026 theo yêu cầu cô Lan (bản cũ cho mẫu dạng dãy số).
    """
    gt, cauTF = [], ''
    while len(gt) < socau:
        d = _tf5_mau(_TF5_BOI_CANH_A)
        if (d["xs"], d["ms"]) in gt:
            continue
        gt.append((d["xs"], d["ms"]))
        g = _tf5_giai(d)
        ds_abcd = (
            _tf5_a(d, g),    # a) NB - bài 13
            _tf5_b(d, g),    # b) TH - bài 14
            _tf5_c13(d, g),  # c) VD - bài 13
            _tf5_d(d, g))    # d) VDC - biến đổi mẫu, cả hai bài
        cauTF += TF_baitoan_du(_tf5_de(d), ds_abcd, 0, 0, socot)
    return cauTF


def L10_C5_TF_B_01(socau, socot=1):
    r"""Đúng/Sai - bảng tần số; ý c) hỏi bài 14 (độ phân tán).

    Viết lại 22/12/2026 theo yêu cầu cô Lan (bản cũ cho mẫu dạng dãy số).
    """
    gt, cauTF = [], ''
    while len(gt) < socau:
        d = _tf5_mau(_TF5_BOI_CANH_B)
        if (d["xs"], d["ms"]) in gt:
            continue
        gt.append((d["xs"], d["ms"]))
        g = _tf5_giai(d)
        ds_abcd = (
            _tf5_a(d, g),    # a) NB - bài 13
            _tf5_b(d, g),    # b) TH - bài 14
            _tf5_c14(d, g),  # c) VD - bài 14
            _tf5_d(d, g))    # d) VDC - biến đổi mẫu, cả hai bài
        cauTF += TF_baitoan_du(_tf5_de(d), ds_abcd, 0, 0, socot)
    return cauTF


# ---------------------------------------------------------------------
# MẪU SỐ LIỆU BAN ĐẦU khoảng 20 giá trị CHƯA SẮP XẾP (cô Lan 22/12/2026)
# Học sinh tự sắp xếp rồi tìm số đặc trưng. Ngữ cảnh thực tế nên xếp mức VD.
#   VD077_B: trung vị, tứ phân vị thứ nhất, thứ ba     VD084_B: khoảng tứ phân vị
# ---------------------------------------------------------------------

# (câu dẫn, giá trị nhỏ nhất, giá trị lớn nhất)
_C5_BC_THO_77 = [
    (r"The masses (in kg) of $%d$ Grade 10 students were recorded as follows:", 42, 68),
    (r"The numbers of customers of a restaurant on $%d$ consecutive days were recorded as follows:", 35, 80),
    (r"The numbers of book pages read in one week by $%d$ students were recorded as follows:", 20, 75),
]
_C5_BC_THO_84 = [
    (r"The times (in minutes) that $%d$ students spent on the Internet in one day were recorded as follows:", 30, 95),
    (r"The numbers of products made in one day by $%d$ workers were recorded as follows:", 40, 75),
    (r"The speeds (in km/h) of $%d$ cars passing a checkpoint were recorded as follows:", 45, 80),
]


def _c5_bang_tho(X, so_hang):
    """Bảng số liệu ban đầu, chia đều thành so_hang dòng."""
    c = len(X) // so_hang
    return (r"\begin{center}\begin{tabular}{|" + "c|" * c + r"}\hline " +
            " ".join(" & ".join("$%d$" % x for x in X[i:i + c]) + r" \\ \hline" for i in range(0, len(X), c)) +
            r"\end{tabular}\end{center}")


def _c5_so_lieu_tho(socau, dang, boi_canh, dai_luong):
    """Khung chung: cho mẫu chưa sắp xếp, hỏi một trong các đại lượng "q1", "q2", "q3", "dq"."""
    ten = {"q1": r"the first quartile $Q_1$", "q2": r"the median $M_e$", "q3": r"the third quartile $Q_3$",
           "dq": r"the interquartile range $\Delta_Q$"}
    cau, gt = "", []
    while len(gt) < socau:
        dan, lo, hi = random.choice(boi_canh)
        n, so_hang = random.choice([(18, 2), (20, 2), (21, 3), (22, 2)])
        X = [int(round(random.triangular(lo, hi))) for _ in range(n)]
        Z = sorted(X)
        hoi = random.choice(dai_luong)

        def tinh(Y):
            nua = n // 2
            q = {"q1": _trung_vi(Y[:nua]), "q2": _trung_vi(Y), "q3": _trung_vi(Y[n - nua:])}
            q["dq"] = q["q3"] - q["q1"]
            return q

        q, tho = tinh(Z), tinh(X)     # tho: quên sắp xếp
        if tuple(X) in gt or q["dq"] < 4 or tho[hoi] == q[hoi]:
            continue
        gt.append(tuple(X))
        nua = n // 2
        g1 = r"$Q_1 = %s = %s$" % (_tf5_giua(1, nua), _xx5(q["q1"]))
        g2 = r"$M_e = %s = %s$" % (_tf5_giua(1, n), _xx5(q["q2"]))
        g3 = r"$Q_3 = %s = %s$" % (_tf5_giua(n - nua + 1, nua), _xx5(q["q3"]))
        dong = "\\\\\n"
        giai = (r"Arranging the data in non-decreasing order:" + dong + "$" + "; ".join("%d" % z for z in Z) + "$." + dong)
        if hoi == "q2":
            giai += r"The data set has $%d$ values, so the median is %s." % (n, g2)
        elif hoi == "q1":
            giai += r"The half of the data to the left of the median has $%d$ values, and the median of this half is %s." % (nua, g1)
        elif hoi == "q3":
            giai += r"The half of the data to the right of the median has $%d$ values, and the median of this half is %s." % (nua, g3)
        else:
            giai += (r"Each half of the data, to the left and to the right of the median, has $%d$ values, so %s; %s." % (nua, g1, g3) + dong +
                     r"The interquartile range is $\Delta_Q = Q_3 - Q_1 = %s - %s = %s$." % (_xx5(q["q3"]), _xx5(q["q1"]), _xx5(q["dq"])))
        kq = _xx5(q[hoi])
        if hoi == "dq":
            uv = [_ml(9, abs(tho["dq"])), _ml(10, q["q2"] - q["q1"]), _ml(10, q["q3"] - q["q2"]), _ml(11, float(Z[-1] - Z[0]))]
        else:
            uv = [_ml(9, tho[hoi])] + [_ml(10, q[k], True) for k in ("q1", "q2", "q3") if k != hoi]
        nhieu = _ba_nhieu5(kq, [_xx5(v) for v in uv if v > 0], buoc=lambda t: _xx5(q[hoi] + t))
        if dang == 1:
            kq, nhieu = "$%s$" % kq, ["$%s$" % x for x in nhieu]
        debai = dan % n + "\n" + _c5_bang_tho(X, so_hang) + "\n" + r"Find %s of the data set above." % ten[hoi]
        cau += MC_SA_answer_text(debai, kq, nhieu, giai, 0, 0, dang)
    return cau


def L10_C5_B13_VD077_MC_B_01(socau, dang=1):
    r"""Mẫu ban đầu khoảng 20 giá trị chưa sắp xếp: tìm trung vị, tứ phân vị.

    CLAUDE THEM 22/12/2026 - co Lan duyet lai."""
    return _c5_so_lieu_tho(socau, dang, _C5_BC_THO_77, ["q1", "q2", "q3"])


def L10_C5_B13_VD077_SA_B_01(socau):
    r"""Trả lời ngắn, cùng dạng VD077_MC_B_01. CLAUDE THEM 22/12/2026 - co Lan duyet lai."""
    return _c5_so_lieu_tho(socau, 2, _C5_BC_THO_77, ["q1", "q2", "q3"])


def L10_C5_B14_VD084_MC_B_01(socau, dang=1):
    r"""Mẫu ban đầu khoảng 20 giá trị chưa sắp xếp: tìm khoảng tứ phân vị.

    CLAUDE THEM 22/12/2026 - co Lan duyet lai."""
    return _c5_so_lieu_tho(socau, dang, _C5_BC_THO_84, ["dq"])


def L10_C5_B14_VD084_SA_B_01(socau):
    r"""Trả lời ngắn, cùng dạng VD084_MC_B_01. CLAUDE THEM 22/12/2026 - co Lan duyet lai."""
    return _c5_so_lieu_tho(socau, 2, _C5_BC_THO_84, ["dq"])


# ---------------------------------------------------------------------
# Bảy dạng bổ sung: bộ chọn câu cần TRẢ LỜI NGẮN cho VD070, VD077, VD078,
# VD083, VD084 và TỰ LUẬN cho VD078, VD083, mà Mapping chưa khai - đề hệ
# số 1 chương 5 vì thế mất 26/96 câu.
# CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
# ---------------------------------------------------------------------

def L10_C5_B13_VD077_SA_A_01(socau):
    """Trả lời ngắn: dùng trung vị làm đại diện khi mẫu có giá trị bất thường."""
    gt = []
    while len(gt) < socau:
        nen = sorted(random.randint(6, 12) for _ in range(8))
        la = random.choice([60, 80, 100])
        Z = sorted(nen + [la])
        if tuple(Z) in gt or not _dep(_trung_vi(Z), 2):
            continue
        gt.append(tuple(Z))

    cau = ""
    for Z in gt:
        Z = list(Z)
        tv = _trung_vi(Z)
        tb = _so_trung_binh(Z)
        debai = ("The amounts (in millions of VND) that $9$ households contributed to a charity fund were recorded:\\\\\n" + r"\begin{center}" + _bang(Z) + r"\end{center}" +
                 "\n" +
                 r"The data set has one unusual value, so the mean no longer represents it well. Compute the most suitable \textbf{replacement} measure for this data set.")
        giai = ("The data set has a far larger value $%s$, which pulls the mean up to $%s$ - higher than what most households contributed."
                % (_xx5(max(Z)), _xx5(tb)) +
                "\\\\\nThe measure that is not distorted by the unusual value is the \\textbf{median}.\\\\\nThe data set has $9$ values (odd), so the median is the value in position $5$: $M_e = %s$." % _xx5(tv))
        nhieu = _ba_nhieu5(_xx5(tv), [_ml(1, _xx5(tb)), _ml(3, _xx5(max(Z))), _ml(3, _xx5(min(Z)))],
                           buoc=lambda t: _xx5(tv + t))
        cau += MC_SA_answer_text(debai, _xx5(tv), nhieu, giai, 0, 0, 2)
    return cau


def L10_C5_B13_VD078_SA_A_01(socau):
    r"""Trả lời ngắn: đếm số giá trị bất thường trên biểu đồ hộp - cùng dạng VD078_MC_A_01.

    Viết lại 22/12/2026 (cô Lan)."""
    return _c5_dem_bat_thuong(socau, 2)


def _c5_dem_bat_thuong_day_so(socau, dang, co_hinh):
    """Mẫu cho bằng bảng CHƯA sắp xếp, hỏi có bao nhiêu giá trị bất thường.

    co_hinh=True: kèm biểu đồ hộp (không vẽ chấm), học sinh đọc Q1, Q3 từ hình rồi đếm trong bảng.
    co_hinh=False: học sinh tự sắp xếp, tự tìm Q1, Q3."""
    cau, gt = "", []
    while len(gt) < socau:
        bo = _c5_mau_hop()
        if len(bo[0]) % 2 or bo[0] in gt:     # chia đều hai dòng
            continue
        gt.append(bo[0])
        Z, q1, q2, q3, duoi, tren, ngoai = bo
        X = random.sample(Z, len(Z))
        if co_hinh:
            debai = (r"A data set of $%d$ values is listed in the table; the figure below shows the box (without the two whiskers) of its box plot." % len(Z) +
                     "\n" + _c5_bang_tho(X, 2) + "\n" + r"\begin{center}" + "\n" +
                     _c5_hinh_hop_diem(Z, q1, q2, q3, cham=False) + "\n" + r"\end{center}" + "\n")
            giai = _c5_giai_bat_thuong(r"The two sides of the box give", r"Checking the values in the table", q1, q3, duoi, tren, ngoai)
        else:
            debai = r"Consider the following data set of $%d$ values:" % len(Z) + "\n" + _c5_bang_tho(X, 2) + "\n"
            giai = (r"Arranging the data in non-decreasing order:" + "\\\\\n" + "$" + "; ".join("%d" % z for z in Z) + "$." + "\\\\\n" +
                    _c5_giai_bat_thuong(r"The medians of the two halves of the data give", r"Checking the values in the data set", q1, q3, duoi, tren, ngoai))
        debai += r"How many outliers does the data set above have?"
        m = "%d" if dang == 2 else "$%d$"
        nhieu = [m % x for x in random.sample([x for x in range(0, 6) if x != len(ngoai)], 3)]
        cau += MC_SA_answer_text(debai, m % len(ngoai), nhieu, giai, 0, 0, dang)
    return cau


def L10_C5_B13_VD078_SA_A_02(socau):
    r"""Trả lời ngắn: bảng số liệu kèm biểu đồ hộp, đếm số giá trị bất thường.

    Viết lại 22/12/2026 (cô Lan)."""
    return _c5_dem_bat_thuong_day_so(socau, 2, True)


def L10_C5_B13_VD078_TL_A_01(socau, dong=1):
    r"""Tự luận: đọc biểu đồ hộp, tính khoảng tứ phân vị, đếm giá trị bất thường - CÓ HÌNH VẼ.

    Viết lại 22/12/2026 (cô Lan): hình không ghi sẵn giá trị ngoại lệ."""
    cau, gt = "", []
    while len(gt) < socau:
        bo = _c5_mau_hop()
        if bo[0] in gt:
            continue
        gt.append(bo[0])
        Z, q1, q2, q3, duoi, tren, ngoai = bo
        debai = (r"The figure below shows the box (without the two whiskers) of the box plot for the times (in minutes) that $%d$ students take to travel from home to school; each dot on the number line represents the time of one student." % len(Z) +
                 "\n" + r"\begin{center}" + "\n" + _c5_hinh_hop_diem(Z, q1, q2, q3) + "\n" + r"\end{center}")
        hoi_a = "Read the three quartiles $Q_1$, $Q_2$, $Q_3$ from the plot."
        giai_a = r"The two sides of the box give $Q_1 = %d$ and $Q_3 = %d$; the vertical line inside the box gives $Q_2 = %d$." % (q1, q3, q2)
        hoi_b = r"Find the interquartile range $\Delta_Q$ of the data set."
        giai_b = r"The interquartile range is $\Delta_Q = Q_3 - Q_1 = %d - %d = %d$ (minutes)." % (q3, q1, q3 - q1)
        hoi_c = r"How many outliers does the data set have? What are they?"
        giai_c = _c5_giai_bat_thuong(r"From parts a) and b),", r"Checking the dots on the number line", q1, q3, duoi, tren, ngoai)
        ds_abcd = [(hoi_a, r"Q_1 = %d,\ Q_2 = %d,\ Q_3 = %d" % (q1, q2, q3), giai_a),
                   (hoi_b, r"\Delta_Q = %d" % (q3 - q1), giai_b),
                   (hoi_c, r"%d" % len(ngoai), giai_c)]
        cau += TL_answer_text(debai, ds_abcd, 0, 0, dong)
    return cau


def _mau_ngoai_le_sat_nguong(lan_thu=2000):
    """Mẫu có ĐÚNG MỘT giá trị bất thường nằm SÁT ngưỡng (vượt 1-2 đơn vị)
    và một giá trị KHÔNG bất thường cũng sát ngưỡng ấy (bẫy): nhìn qua
    thấy hai số "lạ" như nhau, buộc phải tính ngưỡng mới phân biệt được.

    Cách dựng: mẫu n = 10 hoặc 11 số (mỗi nửa có 5 số) nên đổi giá trị của
    HAI số lớn nhất (hay nhỏ nhất) mà vẫn giữ thứ tự thì Q1, Q2, Q3 KHÔNG
    đổi - ngưỡng tính trên mẫu gốc vẫn đúng. Vẫn kiểm tra lại cho chắc.

    CLAUDE THEM 29/09/2026 cho L10_C5_B14_TH080_MC_B_01.
    """
    for _ in range(lan_thu):
        n = random.choice([10, 11])
        Z = _mau_so_lieu(n, 20, 40, lambda Y: all(_dep(q, 2) for q in _tu_phan_vi(Y)))
        if Z is None:
            continue
        Z = list(Z)
        q1, q2, q3 = _tu_phan_vi(Z)
        d = q3 - q1
        if not 3 <= d <= 10:
            continue
        if random.random() < 0.5:
            tren = q3 + 1.5 * d
            la = math.floor(tren) + random.choice([1, 2])
            bay = math.floor(tren) - random.choice([0, 1])
            if bay <= Z[-3]:
                continue
            Z[-1], Z[-2] = la, bay
        else:
            duoi = q1 - 1.5 * d
            la = math.ceil(duoi) - random.choice([1, 2])
            bay = math.ceil(duoi) + random.choice([0, 1])
            if la <= 0 or bay >= Z[2]:
                continue
            Z[0], Z[1] = la, bay
        Z.sort()
        q1, q2, q3 = _tu_phan_vi(Z)
        d = q3 - q1
        tren, duoi = q3 + 1.5 * d, q1 - 1.5 * d
        ngoai = [x for x in Z if x < duoi or x > tren]
        if ngoai != [la] or Z.count(la) != 1 or Z.count(bay) != 1:
            continue
        return Z, la, bay
    return None, None, None


def L10_C5_B14_TH080_MC_B_01(socau, dang=1):
    r"""Tìm giá trị bất thường của mẫu số liệu nhờ khoảng tứ phân vị - giá
    trị bất thường nằm SÁT ngưỡng $Q_3 + 1{,}5\Delta_Q$ (hoặc
    $Q_1 - 1{,}5\Delta_Q$), không nhìn qua mà thấy được, buộc phải tính.

    CLAUDE THEM 29/09/2026 (co Lan: muc TH "lay nhung gia tri bat thuong
    hoi sat voi 2 dau mut +- 1,5 Delta_Q de hoc sinh kho nhan ra, buoc phai
    tinh"). Phuong an nhieu co mot gia tri cung sat nguong nhung KHONG bat
    thuong. Co Lan duyet.
    """
    gt = []
    lan = 0
    while len(gt) < socau and lan < 50:
        lan += 1
        Z, la, bay = _mau_ngoai_le_sat_nguong()
        if Z is None or tuple(Z) in [g[0] for g in gt]:
            continue
        gt.append((tuple(Z), la, bay))

    cauTN = ""
    for Z, la, bay in gt:
        Z = list(Z)
        q1, q2, q3 = _tu_phan_vi(Z)
        d = q3 - q1
        tren, duoi = q3 + 1.5 * d, q1 - 1.5 * d
        dung = r"$%s$" % _xx5(la)
        khac = [x for x in (bay, max(Z), min(Z), Z[len(Z) // 2]) if x != la]
        nhieu = [r"$%s$" % t for t in _ba_nhieu5(_xx5(la), [_ml(5, _xx5(x), True) for x in khac],
                                                 buoc=lambda t: _xx5(Z[t % len(Z)]))]
        tron = list(Z)
        random.shuffle(tron)
        debai = ("Given the data set:" + "\\\\\n" + r"\begin{center}" + _bang(tron) +
                 r"\end{center}" + "\n" +
                 (r"Which of the following is an \textbf{outlier} of the data set?" if dang == 1
                  else r"Find the outlier of the data set above."))
        giai = ("Arrange in nondecreasing order: " + ", ".join("$%s$" % _xx5(x) for x in Z) + "." +
                "\\\\\n" +
                r"$Q_1 = %s$, $Q_2 = %s$, $Q_3 = %s$, so $\Delta_Q = %s - %s = %s$."
                % (_xx5(q1), _xx5(q2), _xx5(q3), _xx5(q3), _xx5(q1), _xx5(d)) +
                "\\\\\n" +
                r"$Q_1 - 1.5\Delta_Q = %s$ and $Q_3 + 1.5\Delta_Q = %s$."
                % (_xx5(duoi), _xx5(tren)) +
                "\\\\\n" +
                "An outlier is a value less than $%s$ or greater than $%s$: only $%s$."
                % (_xx5(duoi), _xx5(tren), _xx5(la)) +
                "\\\\\n" +
                r"Note that $%s$, although close to the fence, still lies in the interval $\left[%s;\ %s\right]$, so it is not an outlier."
                % (_xx5(bay), _xx5(duoi), _xx5(tren)))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C5_B14_VD083_SA_A_01(socau):
    """Trả lời ngắn: độ lệch chuẩn của mẫu ổn định hơn."""
    gt = []
    thu = 0
    while len(gt) < socau and thu < 30:
        thu += 1
        A, B = _cap_mau_khac_do_on_dinh(random.choice([5, 6]), 5, 14)
        if A is None:
            continue
        v = (tuple(A), tuple(B))
        if v not in gt:
            gt.append(v)

    cau = ""
    for A, B in gt:
        A, B = list(A), list(B)
        sa, sb = math.sqrt(_phuong_sai(A)), math.sqrt(_phuong_sai(B))
        nho = min(sa, sb)
        ten = "An" if sa < sb else "Binh"
        debai = ("The shooting scores over $%d$ rounds of two shooters were recorded:"
                 % len(A) +
                 "\\\\\n" + r"An: \quad " + _bang(A) +
                 "\\\\\n" + r"Binh: \quad " + _bang(B) +
                 "\n" +
                 r"The two students have the same mean score. Find the standard deviation of the \textbf{more consistent} shooter.")
        giai = ("The two students have equal means, so we must compare the spread.\\\\\n$s_{\\text{An}} = %s$; $s_{\\text{Binh}} = %s$."
                % (_xx5(sa), _xx5(sb)) +
                "\\\\\nThe smaller the standard deviation, the more consistent, so student %s is more consistent, with standard deviation $%s$." % (ten, _xx5(nho)))
        nhieu = _ba_nhieu5(_xx5(nho), [_ml(2, _xx5(max(sa, sb))), _ml(4, _xx5(nho * nho)),
                                       _xx5(_so_trung_binh(A))],
                           buoc=lambda t: _xx5(nho + t / 2.0))
        cau += MC_SA_answer_text(debai, _xx5(nho), nhieu, giai, 0, 0, 2)
    return cau


def L10_C5_B14_VD083_TL_A_01(socau, dong=1):
    """Tự luận: so sánh độ ổn định của hai mẫu số liệu thực tiễn."""
    gt = []
    thu = 0
    while len(gt) < socau and thu < 30:
        thu += 1
        A, B = _cap_mau_khac_do_on_dinh(random.choice([5, 6]), 5, 14)
        if A is None:
            continue
        v = (tuple(A), tuple(B))
        if v not in gt:
            gt.append(v)

    cauTN = ""
    for A, B in gt:
        A, B = list(A), list(B)
        n = len(A)
        tb = _so_trung_binh(A)
        sa, sb = math.sqrt(_phuong_sai(A)), math.sqrt(_phuong_sai(B))
        ten = "An" if sa < sb else "Binh"

        debai = ("The shooting scores over $%d$ rounds of two shooters, An and Binh, were recorded:" % n +
                 "\\\\\n" + r"An: \quad " + _bang(A) +
                 "\\\\\n" + r"Binh: \quad " + _bang(B))

        hoi_a = "Find the mean shooting score of each student and comment."
        giai_a = (r"An: $\overline{x}_A = \dfrac{%s}{%d} = %s$; Binh: $\overline{x}_B = \dfrac{%s}{%d} = %s$."
                  % (_xx5(sum(A)), n, _xx5(tb), _xx5(sum(B)), n,
                     _xx5(_so_trung_binh(B))) +
                  "\\\\\nThe two students have \\textbf{equal} mean scores, so we cannot yet conclude who shoots better.")

        hoi_b = "Find the standard deviation of the shooting scores of each student."
        giai_b = (r"An: $s_A^2 = \dfrac{1}{%d}\left[%s\right] = %s$, so $s_A = %s$."
                  % (n, _bang_tinh_phuong_sai(A), _xx5(_phuong_sai(A)),
                     _xx5(sa)) +
                  "\\\\\nBinh: $s_B^2 = \\dfrac{1}{%d}\\left[%s\\right] = %s$, so $s_B = %s$."
                  % (n, _bang_tinh_phuong_sai(B), _xx5(_phuong_sai(B)),
                     _xx5(sb)))

        hoi_c = "Which student shoots more consistently? Explain."
        giai_c = ("The standard deviation measures how much the scores differ around the mean score; the \\textbf{smaller} the standard deviation, the less the scores fluctuate, that is, the more consistent the shooting.\\\\\nSince $s_{\\text{An}} = %s$ and $s_{\\text{Binh}} = %s$, student %s shoots more consistently."
                  % (_xx5(sa), _xx5(sb), ten))

        ds_abcd = [(hoi_a, r"\overline{x}_A = \overline{x}_B = %s" % _xx5(tb),
                    giai_a),
                   (hoi_b, r"s_A = %s,\ s_B = %s" % (_xx5(sa), _xx5(sb)),
                    giai_b),
                   (hoi_c, r"\text{Student %s}" % ten, giai_c)]
        cauTN += TL_answer_text(debai, ds_abcd, 0, 0, dong)
    return cauTN


def L10_C5_B14_VD084_SA_A_01(socau):
    r"""Trả lời ngắn, cùng dạng VD084_MC_A_01. Viết lại 22/12/2026 (cô Lan)."""
    return _c5_dem_bat_thuong_day_so(socau, 2, False)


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


# -*- coding: utf-8 -*-
# L10_C5: bien the _02 tham so hoa tu NGAN HANG DE CO DINH (CLAUDE THEM 09/12/2026 - co Lan duyet lai).
# Dung chung khong gian ten math_type; helper rieng co tien to _cd10_.

# -------- helper dung chung cho cac ham _02 sinh tu Ngan hang de co dinh (CLAUDE THEM 09/12/2026) --------
import math as _cdmath
from fractions import Fraction as _CdFr
from decimal import Decimal as _CdDec, ROUND_HALF_UP as _CdHU


def _cd10_ph(f):
    """Fraction -> LaTeX: so nguyen hoac \\dfrac{p}{q} (dau tru dung truoc)."""
    f = _CdFr(f)
    if f.denominator == 1:
        return str(f.numerator)
    return "%s\\dfrac{%d}{%d}" % ("-" if f < 0 else "", abs(f.numerator), f.denominator)


def _cd10_dec(f, nd=2, dau="."):
    """So thap phan kieu Viet Nam, bo 0 thua."""
    s = ("%%.%df" % nd) % float(_CdFr(f))
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    if s in ("-0", ""):
        s = "0"
    return s.replace(".", dau)


def _cd10_sa4(f):
    """Dap so tra loi ngan <= 4 ki tu (dau phay) hoac None."""
    f = _CdFr(f)
    for nd in (0, 1, 2):
        if (f * 10 ** nd).denominator == 1:
            s = _cd10_dec(f, nd, ".")
            return s if len(s) <= 4 else None
    return None


def _cd10_can(num, den=1):
    """sqrt(num/den) (num/den > 0) -> LaTeX dang toi gian."""
    f = _CdFr(num, den)
    n, d = f.numerator * f.denominator, f.denominator       # sqrt(f) = sqrt(n)/d
    k, m, i = 1, n, 2
    while i * i <= m:
        while m % (i * i) == 0:
            m //= i * i
            k *= i
        i += 1
    g = _cdmath.gcd(k, d)
    k //= g
    d //= g
    if m == 1:
        return _cd10_ph(_CdFr(k, d))
    top = ("" if k == 1 else str(k)) + "\\sqrt{%d}" % m
    return top if d == 1 else "\\dfrac{%s}{%d}" % (top, d)


def _cd10_pt(ten, x0, y0):
    x0, y0 = _CdFr(x0), _CdFr(y0)
    if x0.denominator == 1 and y0.denominator == 1:
        return "%s(%d;%d)" % (ten, x0.numerator, y0.numerator)
    return "%s\\left(%s;%s\\right)" % (ten, _cd10_ph(x0), _cd10_ph(y0))


def _cd10_a2(f):
    """Fraction * a^2 -> LaTeX (dung cho dap so theo a)."""
    f = _CdFr(f)
    if f == 0:
        return "0"
    dau = "-" if f < 0 else ""
    p, q = abs(f.numerator), f.denominator
    t = ("" if p == 1 else str(p)) + "a^2"
    return dau + (t if q == 1 else "\\dfrac{%s}{%d}" % (t, q))


def _cd10_ha(f):
    """Fraction * a -> LaTeX."""
    f = _CdFr(f)
    return "a" if f == 1 else _cd10_ph(f) + "a"


def _cd10_chon(n, k):
    """k chi so ngau nhien trong range(n), khong trung chung nao con du."""
    ds = []
    while len(ds) < k:
        pool = list(range(n))
        random.shuffle(pool)
        ds += pool
    return ds[:k]


# ====================== L10_C5: bien the _02 (tham so hoa tu Ngan hang de co dinh) ======================
# Moi ham la bien the _02 cua dang cung ten (da co _01). Moi lan goi doi so lieu/loai cau, cung do kho voi cau goc.
# CLAUDE THEM 09/12/2026 - co Lan duyet lai.

_CD10_NB063 = [
    (r"The formula for the absolute error $\Delta_a$ of the approximation $a$ of the exact number $\bar{a}$ is", r"\Delta_a=|a-\bar{a}|",
     [_ml(1, r"\Delta_a=a-\bar{a}"), _ml(1, r"\Delta_a=\bar{a}-a"), _ml(2, r"\Delta_a=a+\bar{a}"), _ml(3, r"\Delta_a=\dfrac{|a-\bar{a}|}{|a|}")],
     r"By definition, the absolute error of the approximation $a$ is $\Delta_a=|a-\bar{a}|$; it shows how far the approximation is from the exact number."),
    (r"The relative error $\delta_a$ of the approximation $a$ (with absolute error $\Delta_a$) is computed by the formula", r"\delta_a=\dfrac{\Delta_a}{|a|}",
     [_ml(4, r"\delta_a=\dfrac{|a|}{\Delta_a}"), _ml(4, r"\delta_a=\Delta_a\cdot|a|"), _ml(4, r"\delta_a=\Delta_a-|a|"), _ml(4, r"\delta_a=\dfrac{\Delta_a}{|a|+1}")],
     r"By definition, the relative error of the approximation $a$ is the ratio of the absolute error to $|a|$: $\delta_a=\dfrac{\Delta_a}{|a|}$."),
    (r"Saying that the approximation $a$ of the exact number $\bar{a}$ has precision $d$ means that", r"\Delta_a\le d",
     [_ml(5, r"\Delta_a\ge d"), _ml(5, r"\Delta_a=d"), _ml(5, r"\delta_a\le d"), _ml(5, r"\Delta_a>2d")],
     r"If the absolute error satisfies $\Delta_a=|a-\bar{a}|\le d$, then $a-d\le\bar{a}\le a+d$; we say that $a$ is an approximation of $\bar{a}$ with precision $d$ and write $\bar{a}=a\pm d$."),
]


def L10_C5_B12_NB063_MC_A_02(socau, dang=1):
    r"""Công thức sai số tuyệt đối / sai số tương đối / độ chính xác (3 câu lí thuyết, thứ tự phương án ngẫu nhiên). Biến thể _02 từ
    câu cố định L10_C5_B12_NB063_MC_A_CD005. CLAUDE THEM 09/12/2026 - co Lan duyet lai."""
    cau = ""
    for i in _cd10_chon(len(_CD10_NB063), socau):
        debai, dap, nhieu, giai = _CD10_NB063[i]
        cau += MC_SA_answer_text(debai, "$%s$" % dap, ["$%s$" % n for n in nhieu], giai, 0, 0, dang)
    return cau


def _cd10_c5_th069_lam_tron():
    n = _CdDec(random.randint(1000, 9999)) + _CdDec(random.randint(1, 9)) / 10
    p, ten = random.choice([(10, "ten"), (100, "hundred")])
    ni = int(n)
    ans = int((n / p).quantize(_CdDec(1), rounding=_CdHU)) * p
    sai = {_ml(4, int(n // p) * p), _ml(4, (int(n // p) + 1) * p), _ml(1, int(n.quantize(_CdDec(1), rounding=_CdHU))),
           _ml(2, int((n / (p * 10)).quantize(_CdDec(1), rounding=_CdHU)) * p * 10), _ml(1, ni)}
    nhieu = [str(x) for x in sorted(sai) if x != ans] + [str(ans + p), str(ans - p), str(ans + 2 * p)]
    chu = (ni // p) % 10
    ben_phai = (ni // (p // 10)) % 10
    dh = "the nearest ten" if p == 10 else "the nearest hundred"
    if ben_phai >= 5:
        qd = "$%d\\ge 5$, so we increase the digit in the rounding place by $1$" % ben_phai
    else:
        qd = "$%d<5$, so we keep the digit in the rounding place" % ben_phai
    so = str(n)
    debai = r"Rounding $%s$ to %s gives" % (so, dh)
    giai = (r"The digit in the rounding place is $%d$ (rounding to %s). The digit just to its right is %s, and then the digits to the right are replaced by $0$. We get $%d$."
            % (chu, dh, qd, ans))
    return debai, str(ans), nhieu, giai, {"n": n, "p": p, "ans": ans}


def _cd10_c5_th069_vuon():
    while True:
        X = _CdFr(random.randint(50, 99), 10)
        Y = _CdFr(random.randint(200, 300), 10)
        a, b = random.choice([1, 2, 3, 4, 5]), random.choice([2, 3, 4, 5, 6])
        S0 = X * Y
        smin = (X - _CdFr(a, 100)) * (Y - _CdFr(b, 100))
        smax = (X + _CdFr(a, 100)) * (Y + _CdFr(b, 100))
        D = max(S0 - smin, smax - S0)
        if _CdFr(1, 2) < D <= 1:
            break
    ans = int((_CdDec(S0.numerator) / _CdDec(S0.denominator)).quantize(_CdDec(1), rounding=_CdHU))
    debai = (r"The side lengths of a rectangular garden are $x=%s$ m $\pm %d$ cm and $y=%s$ m $\pm %d$ cm. "
             r"The standard form of the area (after rounding) is" % (_cd10_dec(X, 1), a, _cd10_dec(Y, 1), b))
    xl, xh, yl, yh = X - _CdFr(a, 100), X + _CdFr(a, 100), Y - _CdFr(b, 100), Y + _CdFr(b, 100)
    giai = (r"We have" "\n" r"\begin{eqnarray*}" "\n"
            r"x=%s \text{ m} \pm %d \text{ cm} &\Rightarrow& %s \text{ m}\leq x\leq %s \text{ m}.\\" "\n"
            r"y=%s \text{ m} \pm %d \text{ cm} &\Rightarrow& %s \text{ m} \leq y\leq %s \text{ m}." "\n" r"\end{eqnarray*}" "\n"
            r"Hence the area of the rectangle satisfies $%s\mathrm{~m}^2\leq xy\leq %s\mathrm{~m}^2$.\\" "\n"
            r"The approximate area is $%s\mathrm{~m}^2$, with absolute error at most $%s\mathrm{~m}^2$, which is less than or equal to $1\mathrm{~m}^2$.\\" "\n"
            r"So the standard form of the area after rounding is $%d\mathrm{~m}^2\pm 1\mathrm{~m}^2$."
            % (_cd10_dec(X, 1), a, _cd10_dec(xl, 2), _cd10_dec(xh, 2), _cd10_dec(Y, 1), b, _cd10_dec(yl, 2), _cd10_dec(yh, 2),
               _cd10_dec(smin, 4), _cd10_dec(smax, 4), _cd10_dec(S0, 4), _cd10_dec(D, 4), ans))
    fm = lambda s, d: r"%d\mathrm{~m}^2\pm %s\mathrm{~m}^2" % (s, d)
    nhieu = [fm(ans, "0.9"), fm(ans - 1, "0.8"), fm(ans - 1, "1"), fm(ans + 1, "1"), fm(ans, "2")]
    return debai, fm(ans, "1"), nhieu, giai, {"X": X, "Y": Y, "a": a, "b": b, "D": D, "ans": ans}


def L10_C5_B12_TH069_MC_A_02(socau, dang=1):
    r"""Quy tròn số gần đúng: (a) làm tròn đến hàng chục/trăm; (b) diện tích hình chữ nhật từ hai cạnh có sai số (cm) viết dạng
    $S\pm 1$. Biến thể _02 từ câu cố định L10_C5_B12_TH069_MC_A_CD014, _CD018. CLAUDE THEM 09/12/2026 - co Lan duyet lai."""
    cau = ""
    for _ in range(socau):
        f = _cd10_c5_th069_lam_tron if random.random() < 0.5 else _cd10_c5_th069_vuon
        debai, dap, nhieu, giai, _p = f()
        cau += MC_SA_answer_text(debai, "$%s$" % dap, ["$%s$" % n for n in nhieu], giai, 0, 0, dang)
    return cau


def _cd10_c5_th072():
    bo = random.choice([(10, 15, 25), (20, 30, 50), (10, 20, 20), (5, 15, 30), (8, 12, 20), (10, 10, 30), (20, 20, 10)])
    while True:
        m = random.sample(range(30, 61), 3)
        N = sum(bo)
        T = sum(a * b for a, b in zip(bo, m))
        M = _CdFr(T, N)
        if (M * 100).denominator == 1 and M != _CdFr(sum(m), 3):
            break
    debai = (r"Three groups of students have $%d$, $%d$, and $%d$ members. The mean masses of the groups are $%d$ kg, $%d$ kg, and $%d$ kg, respectively. "
             r"The mean mass of all the students in the three groups is" % (bo + tuple(m)))
    giai = (r"The mean mass of all the students in the three groups is\\" "\n"
            r"\[\dfrac{1}{%d+%d+%d}\cdot\left(%d\cdot %d+%d\cdot %d+%d\cdot %d\right)=%s\ \text{kg}.\]"
            % (bo[0], bo[1], bo[2], bo[0], m[0], bo[1], m[1], bo[2], m[2], _cd10_dec(M, 2)))
    kg = lambda f: "%s$ kg" % _cd10_dec(f, 2)
    cand = [_ml(3, _CdFr(sum(m), 3)), M + 1, M - 1, M + 2, _CdFr(max(m)), _CdFr(sum(m)) - M]
    nhieu = [_cd10_dec(c, 1) for c in cand if c != M and c > 0]
    return debai, _cd10_dec(M, 2), nhieu, giai, {"bo": bo, "m": m, "M": M}


def L10_C5_B13_TH072_MC_A_02(socau, dang=1):
    r"""Số trung bình có trọng số của ba nhóm học sinh (kích thước và trung bình mỗi nhóm ngẫu nhiên). Biến thể _02 từ câu cố định
    L10_C5_B13_TH072_MC_A_CD006. CLAUDE THEM 09/12/2026 - co Lan duyet lai."""
    cau = ""
    for _ in range(socau):
        debai, dap, nhieu, giai, _p = _cd10_c5_th072()
        cau += MC_SA_answer_text(debai, "$%s$ kg" % dap, ["$%s$ kg" % n for n in nhieu], giai, 0, 0, dang)
    return cau


def _cd10_c5_th081():
    while True:
        x0 = random.randint(3, 6)
        xs = list(range(x0, x0 + 9))
        cuts = sorted(random.sample(range(1, 40), 8))
        fr = [b - a for a, b in zip([0] + cuts, cuts + [40])]
        if max(fr) > 10:
            continue
        N = 40
        S1 = sum(f * x_ for f, x_ in zip(fr, xs))
        S2 = sum(f * x_ * x_ for f, x_ in zip(fr, xs))
        var = _CdFr(S2, N) - _CdFr(S1, N) ** 2
        ans = int(float(var) + 0.5)
        if abs(float(var) - ans) < 0.35 and ans > 0:
            break
    sd = round(float(var) ** 0.5)
    c = "|c" * 11 + "|"
    debai = ("A teacher recorded the times (in minutes) that $40$ students took to solve a math problem in the following table\n"
             "\\begin{center}\n\\begin{tabular}{%s}\n\\hline Time $(x)$& %s & \\\\\n\\hline Frequency $(n)$& %s & $N=40$\\\\\n\\hline\n\\end{tabular}\n\\end{center}\n"
             "Which number is closest to the variance of the data set above?"
             % (c[:-1] if False else "|c" * 11 + "|", " & ".join("$%d$" % x_ for x_ in xs), " & ".join("$%d$" % f for f in fr)))
    giai = (r"The mean of the data set is $\overline{x}=\dfrac{1}{N}\left(n_1x_1+n_2x_2+\cdots+n_9x_9\right)=\dfrac{%d}{40}$." "\n"
            r"Hence the variance of the data set is" "\n"
            r"\[s^2=\dfrac{1}{N}\left(n_1x_1^2+\cdots+n_9x_9^2\right)-\overline{x}^2=\dfrac{%d}{40}-\left(\dfrac{%d}{40}\right)^2\approx %s\approx %d.\]"
            % (S1, S2, S1, _cd10_dec(var, 2), ans))
    nhieu = [str(v) for v in (_ml(3, sd), 40, ans + 3, ans * 2, _ml(4, round(S1 / 40)), ans + 6, ans - 3) if v != ans and v > 0]
    return debai, str(ans), nhieu, giai, {"xs": xs, "fr": fr, "var": var}


def L10_C5_B14_TH081_MC_A_02(socau, dang=1):
    r"""Phương sai của bảng tần số 9 giá trị liên tiếp, N=40 (tần số ngẫu nhiên), đáp số làm tròn đến hàng đơn vị. Biến thể _02 từ
    câu cố định L10_C5_B14_TH081_MC_A_CD006. CLAUDE THEM 09/12/2026 - co Lan duyet lai."""
    cau = ""
    for _ in range(socau):
        debai, dap, nhieu, giai, _p = _cd10_c5_th081()
        cau += MC_SA_answer_text(debai, "$%s$" % dap, ["$%s$" % n for n in nhieu], giai, 0, 0, dang)
    return cau


_CD10_MON = ["Math", "Literature", "English", "Physics", "History", "Defense Ed.", "Biology", "Computer Sci.", "Chemistry"]
_CD10_TEN = ["Nga", "Mai", "Lan", "Hoa", "Minh", "Nam", "An", "Binh", "Ha", "Linh", "Thao", "Dung"]


def _cd10_q9(v):
    """v: 9 so (don vi 0,1), da sap xep -> (Q1, Q3, Delta) theo quy uoc KNTT (bo trung vi)."""
    q1 = _CdFr(v[1] + v[2], 20)
    q3 = _CdFr(v[6] + v[7], 20)
    return q1, q3, q3 - q1


def _cd10_c5_th074():
    while True:
        ten = random.sample(_CD10_TEN, 2)
        d = [[random.randint(75, 100) for _ in range(9)] for _ in range(2)]
        s = [sorted(x_) for x_ in d]
        q = [_cd10_q9(x_) for x_ in s]
        diff = abs(q[0][2] - q[1][2])
        dap = _cd10_sa4(diff)
        if dap and diff > 0:
            break
    fm = lambda t: "%s" % _cd10_dec(_CdFr(t, 10), 1, ".")
    hang = ["Subject&" + "&".join(_CD10_MON) + r"\\", ten[0] + "&" + "&".join(fm(t) for t in d[0]) + r"\\", ten[1] + "&" + "&".join(fm(t) for t in d[1]) + r"\\"]
    debai = ("The average scores of %s and %s in 9 subjects last school year are given below.\n\\begin{center}\n\\begin{tabular}{%s}\n\\hline\n%s\n\\hline\n\\end{tabular}\n\\end{center}\n"
             "Use the interquartile ranges to decide which student performs more evenly across the subjects. What is the difference between the interquartile ranges of the two data sets?"
             % (ten[0], ten[1], "|c" * 10 + "|", "\n\\hline\n".join(hang)))
    dd = lambda f: _cd10_dec(f, 2, ".")
    giai = ""
    for i in range(2):
        giai += ("Data of %s (in non-decreasing order): %s.\\\\\n$\\Rightarrow Q_1=%s$, $Q_3=%s\\Rightarrow\\Delta_{Q%d}=%s$.\\\\\n"
                 % (ten[i], "; ".join(fm(t) for t in s[i]), dd(q[i][0]), dd(q[i][1]), i + 1, dd(q[i][2])))
    tot = ten[0] if q[0][2] < q[1][2] else ten[1]
    giai += ("The smaller the interquartile range, the more even the data, so %s performs more evenly.\\\\\nDifference: $%s-%s=%s$."
             % (tot, dd(max(q[0][2], q[1][2])), dd(min(q[0][2], q[1][2])), dd(diff)))
    cand = [_ml(10, q[0][2]), _ml(10, q[1][2]), _ml(80, q[0][2] + q[1][2]), diff * 2, diff + _CdFr(1, 20), diff / 2]
    nhieu = [t for t in (_cd10_sa4(c) for c in cand) if t and t != dap] + ["0.1", "0.2", "0.3", "0.25"]
    return debai, dap, nhieu, giai, {"q": q, "diff": diff}


def L10_C5_B13_TH074_SA_A_02(socau, dang=2):
    r"""Hai bạn, điểm 9 môn (ngẫu nhiên): khoảng chênh lệch giữa hai khoảng tứ phân vị (đáp số ≤ 4 ký tự). Biến thể _02 từ câu cố định
    L10_C5_B13_TH074_SA_A_CD007. CLAUDE THEM 09/12/2026 - co Lan duyet lai."""
    cau = ""
    for _ in range(socau):
        debai, dap, nhieu, giai, _p = _cd10_c5_th074()
        cau += MC_SA_answer_const(debai, dap, nhieu, giai, 0, 0, dang)
    return cau


# =====================================================================
# CLAUDE THEM 20/12/2026 - co Lan duyet lai (tu bo de on tap CKI Toan 10)
# Tu luan hai y, hai don vi cung chuong 5: TH080 (khoang tu phan vi) + TH081 (phuong sai, do lech chuan)
# =====================================================================
def L10_C5_TH080_TH081_TL_A_01(socau, dong=1):
    r"""Tự luận hai ý: a) khoảng biến thiên và khoảng tứ phân vị (TH079-TH080); b) phương sai và độ lệch chuẩn (TH081-TH082) của một mẫu số liệu.

    CLAUDE THEM 20/12/2026 - co Lan duyet lai. Mau 9 hoac 11 so (n le) hoac 10 so; dieu kien: trung binh va phuong sai
    viet gon duoc <= 2 chu so thap phan de de bai khong sinh so xau.
    """
    gt = []
    thu = 0
    while len(gt) < socau and thu < 3000:
        thu += 1
        n = random.choice([9, 10, 11])
        X = sorted(random.randint(0, 12) for _ in range(n))
        if len(set(X)) < 5 or sum(X) % n != 0:
            continue
        ps = _phuong_sai(X)
        if not _dep(ps, 2) or ps < 1:
            continue
        if tuple(X) not in gt:
            gt.append(tuple(X))
    if len(gt) < socau:
        raise CauHongError("Khong tao du mau so lieu cho L10_C5_TH080_TH081_TL_A_01")

    cau = ""
    for X in gt:
        X = list(X)
        n = len(X)
        random_mix = X[:]
        random.shuffle(random_mix)
        q1, q2, q3 = _tu_phan_vi(X)
        tb = _so_trung_binh(X)
        ps = _phuong_sai(X)
        sd = math.sqrt(ps)
        debai = (r"The numbers of goals scored by a football team in $%d$ consecutive matches are:" % n +
                 "\\\\\n" + r"\begin{center}" + _bang(random_mix) + r"\end{center}")
        hoi_a = r"Find the range and the interquartile range of the data set."
        if n % 2 == 1:
            quy = (r"Since $n = %d$ is odd, $Q_2 = %s$ belongs to neither half; the lower half is $%s$ and the upper half is $%s$."
                   % (n, _xx5(q2), r";\ ".join(_xx5(v) for v in X[:n // 2]), r";\ ".join(_xx5(v) for v in X[n // 2 + 1:])))
        else:
            quy = (r"Since $n = %d$ is even, we split the data into two halves: the lower half is $%s$ and the upper half is $%s$."
                   % (n, r";\ ".join(_xx5(v) for v in X[:n // 2]), r";\ ".join(_xx5(v) for v in X[n // 2:])))
        giai_a = (r"In order: $%s$." % r";\ ".join(_xx5(v) for v in X) + "\\\\\n"
                  r"The range is $R = %s - %s = %s$." % (_xx5(X[-1]), _xx5(X[0]), _xx5(X[-1] - X[0])) + "\\\\\n"
                  + quy + "\\\\\n"
                  r"$Q_1 = %s$, $Q_3 = %s$ so $\Delta_Q = Q_3 - Q_1 = %s$." % (_xx5(q1), _xx5(q3), _xx5(q3 - q1)))
        hoi_b = r"Compute the variance and the standard deviation of the data set (round the standard deviation to the nearest hundredth)."
        giai_b = (r"The mean is $\overline{x} = \dfrac{%s}{%d} = %s$." % (_xx5(sum(X)), n, _xx5(tb)) + "\\\\\n"
                  r"The variance is $s^2 = \dfrac{1}{%d}\sum (x_i - \overline{x})^2 = \dfrac{%s}{%d} = %s$." % (
                      n, _xx5(sum((x - tb) ** 2 for x in X)), n, _xx5(ps)) + "\\\\\n"
                  r"The standard deviation is $s = \sqrt{%s} \approx %s$." % (_xx5(ps), _xx5(sd)))
        ds_abcd = [(hoi_a, r"R = %s,\ \Delta_Q = %s" % (_xx5(X[-1] - X[0]), _xx5(q3 - q1)), giai_a),
                   (hoi_b, r"s^2 = %s,\ s \approx %s" % (_xx5(ps), _xx5(sd)), giai_b)]
        cau += TL_answer_text(debai, ds_abcd, 0, 0, dong)
    return cau


# =====================================================================
# CLAUDE THEM 21/12/2026 - co Lan duyet lai: ban SA cho cac dang chi co MC (cung chu cai, cung dang)
# =====================================================================
@sa_bon_ki_tu
def L10_C5_B12_NB063_SA_A_01(socau):
    r"""Sai số tuyệt đối $\Delta_a = |\overline{a} - a|$ từ số đúng và số gần đúng - trả lời ngắn (cùng dạng với NB063_MC_A_01).

    CLAUDE THEM 21/12/2026 - co Lan duyet lai.
    """
    return L10_C5_B12_NB063_MC_A_01(socau, 2)


@sa_bon_ki_tu
def L10_C5_B14_TH080_SA_B_01(socau):
    r"""Giá trị bất thường nằm sát ngưỡng $Q_3 + 1{,}5\Delta_Q$ hoặc $Q_1 - 1{,}5\Delta_Q$ - trả lời ngắn (cùng dạng với TH080_MC_B_01).

    CLAUDE THEM 21/12/2026 - co Lan duyet lai.
    """
    return L10_C5_B14_TH080_MC_B_01(socau, 2)


@sa_bon_ki_tu
def L10_C5_B12_TH071_SA_A_01(socau):
    r"""Dùng máy tính cầm tay tính $\sqrt{n}$, $\sqrt[3]{n}$ hoặc $n/7$ rồi làm tròn đến hàng phần trăm - trả lời ngắn (đáp số tối đa 4 kí tự).

    CLAUDE THEM 21/12/2026 - co Lan duyet lai. MC_A lam tron den hang phan nghin (5 ki tu) nen SA lam tron den hang phan tram.
    """
    BIEU_THUC = [
        (r"\sqrt{%d}", lambda n: math.sqrt(n), [2, 3, 5, 7, 10, 11, 13]),
        (r"\sqrt[3]{%d}", lambda n: n ** (1.0 / 3), [2, 3, 5, 7, 9, 11]),
        (r"\dfrac{%d}{7}", lambda n: n / 7.0, [3, 5, 8, 9, 11, 12]),
    ]
    gt = []
    while len(gt) < socau:
        i = random.randrange(len(BIEU_THUC))
        n = random.choice(BIEU_THUC[i][2])
        if (i, n) not in gt:
            gt.append((i, n))
    cau = ""
    for i, n in gt:
        mau, tinh, _ds = BIEU_THUC[i]
        gia_tri = tinh(n)
        kq = round(gia_tri + 1e-12, 2)
        debai = (r"Use a calculator to compute $%s$ and round the result to \textbf{the nearest hundredth}." % (mau % n))
        giai = (r"The calculator gives $%s \approx %s\ldots$" % (mau % n, _xx5(gia_tri, 6)) +
                "\\\\\n"
                r"To round to the nearest hundredth (two decimal places), look at the thousandths digit to decide whether to round up or down."
                "\\\\\n"
                r"Result: $%s \approx %s$." % (mau % n, _xx5(kq, 2)))
        nhieu = _ba_nhieu5(_xx5(kq, 2), [_ml(1, _xx5(round(gia_tri, 1), 1)), _ml(2, _xx5(round(gia_tri + 0.01, 2), 2)),
                                         _ml(2, _xx5(round(gia_tri - 0.01, 2), 2))],
                           buoc=lambda t: _xx5(round(gia_tri + t / 10.0, 2), 2))
        cau += MC_SA_answer_text(debai, _xx5(kq, 2), nhieu, giai, 0, 0, 2)
    return cau


# ----- MÃ LỖI (cô Lan 29/12/2026): xem gan_ma.py, bảng data/ma_loi/L10_C5.json -----
gan_ma.ap_dung(globals(), r"^L10_C5_.*_\d\d$")


# ----- CLAUDE 29/12/2026 (co Lan): doi cau dan ngau nhien ngay trong ID, xem cach_hoi_chung.py -----
from cach_hoi_chung import ap_dung_chung

ap_dung_chung(globals(), r"^L10_C5_.*_\d\d$")
