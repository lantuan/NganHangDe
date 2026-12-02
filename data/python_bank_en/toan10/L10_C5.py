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
        nhieu = ["%s." % t for t in DUNG_HAN]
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
            _xx5(sai_so), [_xx5(a - gd), _xx5(a + gd), _xx5(sai_so / a),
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
    nhieu = [r"$\Delta_a \ge d$, that is, $\overline{a} \ge a + d$",
             r"$\Delta_a = d$, that is, $\overline{a} = a + d$",
             r"$\delta_a \le d$, that is, the relative error does not exceed $d$",
             r"$\Delta_a \le d$, that is, $\overline{a} \le a - d$"]

    cauTN = ""
    for _ in range(socau):
        debai = (r"Given an approximation $a$ of the exact number $\overline{a}$ with accuracy $d$. Which of the following statements is \textbf{true}?")
        giai = ("Saying ``$a$ is an approximation of $\\overline{a}$ with accuracy $d$'' means the absolute error does not exceed $d$:\\\\\n$\\Delta_a = \\left|\\overline{a} - a\\right| \\le d$.\\\\\nRemoving the absolute value gives $-d \\le \\overline{a} - a \\le d$, that is, $a - d \\le \\overline{a} \\le a + d$.\\\\\nWe write this briefly as $\\overline{a} = a \\pm d$.")
        cauTN += MC_SA_answer_text(debai, dung, list(nhieu), giai, 0, 0, dang)
    return cauTN


def L10_C5_B12_NB065_MC_A_01(socau, dang=1):
    r"""Nhận ra sai số tương đối của một số gần đúng.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    dung = r"$\delta_a = \dfrac{\Delta_a}{\left|a\right|}$"
    nhieu = [r"$\delta_a = \dfrac{\left|a\right|}{\Delta_a}$",
             r"$\delta_a = \Delta_a \cdot \left|a\right|$",
             r"$\delta_a = \Delta_a - \left|a\right|$",
             r"$\delta_a = \dfrac{\Delta_a}{\left|\overline{a} - a\right|}$"]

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
        nhieu = [r"$%s \le \overline{a} \le %s$"
                 % (_xx5(a, 3), _xx5(a + d, 3)),
                 r"$%s \le \overline{a} \le %s$"
                 % (_xx5(a - 2 * d, 3), _xx5(a + 2 * d, 3)),
                 r"$%s \le \overline{a} \le %s$"
                 % (_xx5(a - d / 2, 3), _xx5(a + d / 2, 3)),
                 r"$\overline{a} = %s$" % _xx5(a, 3)]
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
        nhieu = _ba_nhieu5(_xx5(kq), [_xx5(a - d), _xx5(a), _xx5(a + 2 * d),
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
        nhieu = [r"$%s \times 10^{%d}$" % (_xx5(alpha), -n),
                 r"$%s \times 10^{%d}$" % (_xx5(alpha * 10), n - 1 + 2),
                 r"$%s \times 10^{%d}$" % (_xx5(alpha / 10), n),
                 r"$%s \times 10^{%d}$" % (_xx5(alpha), n + 1)]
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
            _xx5(pt), [_xx5(100.0 * a / d), _xx5(pt * 10), _xx5(pt / 10),
                       _xx5(d)],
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
        nhieu = _ba_nhieu5(_xx5(pt), [_xx5(d / a, 5), _xx5(pt * 10),
                                      _xx5(pt / 10), _xx5(a / d)],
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
            _xx5(kq, k), [_xx5(round(a, k + 1), k + 1),
                          _xx5(round(a, max(k - 1, 0)), max(k - 1, 0)),
                          _xx5(a, 4), _xx5(round(a, k + 2), k + 2)],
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
                           [_xx5(round(a, k + 1), k + 1),
                            _xx5(round(a, max(k - 1, 0)), max(k - 1, 0)),
                            _xx5(a, 4)],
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
        dung = r"$%s$" % _xx5(kq, 3)
        nhieu = [r"$%s$" % x for x in _ba_nhieu5(
            _xx5(kq, 3), [_xx5(round(gia_tri, 2), 2),
                          _xx5(round(gia_tri + 0.001, 3), 3),
                          _xx5(round(gia_tri - 0.001, 3), 3),
                          _xx5(round(gia_tri * 10, 3), 3)],
            buoc=lambda t: _xx5(round(gia_tri + t / 100.0, 3), 3))]
        debai = (r"Using a handheld calculator, compute $%s$ and round the result to the \textbf{nearest thousandth}." % (mau % n))
        giai = (r"The calculator gives $%s \approx %s\ldots$"
                % (mau % n, _xx5(gia_tri, 6)) +
                "\\\\\nRound to the nearest thousandth (three decimal places): look at the ten-thousandths digit to decide whether to round up or down.\\\\\nResult: $%s \\approx %s$." % (mau % n, _xx5(kq, 3)))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


# CLAUDE THEM 29/09/2026 - VD070 (co Lan: "la dang van dung. vay khong hoi
# kieu so nao, ma phai la co bao nhieu so"). Bang nhieu dong, moi dong co
# hai thanh phan va cot tong; MOT SO dong tong bi ghi sai - hoc sinh phai
# kiem tra tung dong moi dem duoc.
_BOI_CANH_TONG = [
    ("The table below shows the numbers of male and female students and the enrollment of each Grade 10 class:",
     ("Class", "Male", "Female", "Enrollment"), ["10A1", "10A2", "10A3", "10A4", "10A5", "10A6"],
     (14, 24), "classes", "enrollment"),
    ("The table below shows the number of products that pass, the number that fail and the total number of products of each team in one day:",
     ("Team", "Pass", "Fail", "Total"), ["Team 1", "Team 2", "Team 3", "Team 4", "Team 5", "Team 6"],
     (40, 70), "teams", "total number of products"),
    ("The table below shows the number of adult tickets, child tickets and the total number of tickets a movie theater sold on each day:",
     ("Day", "Adult", "Child", "Total"), ["Monday", "Tuesday", "Wednesday",
                                             "Thursday", "Friday", "Saturday"],
     (60, 150), "days", "total number of tickets"),
]


def _bang_tong_co_dong_sai(so_dong, so_sai):
    """Trả về (bối cảnh, các dòng (a, b, tổng ghi), chỉ số dòng sai)."""
    bc = random.choice(_BOI_CANH_TONG)
    lo, hi = bc[3]
    hang = [(random.randint(lo, hi), random.randint(lo // 2, hi)) for _ in range(so_dong)]
    sai = sorted(random.sample(range(so_dong), so_sai))
    dong = []
    for k, (a, b) in enumerate(hang):
        t = a + b
        if k in sai:
            t += random.choice([-10, -2, -1, 1, 2, 10])
        dong.append((a, b, t))
    return bc, dong, sai


def _tex_bang_tong(bc, dong):
    cot, ten = bc[1], bc[2]
    than = " ".join(r"%s & $%d$ & $%d$ & $%d$ \\ \hline" % (ten[k], a, b, t)
                    for k, (a, b, t) in enumerate(dong))
    return (r"\begin{center}\begin{tabular}{|c|c|c|c|}\hline " + " & ".join(cot) +
            r" \\ \hline " + than + r"\end{tabular}\end{center}")


def _giai_bang_tong(bc, dong, sai):
    cot, ten, don_vi = bc[1], bc[2], bc[4]
    kiem = "; ".join(r"%s: $%d + %d = %d$%s" % (ten[k], a, b, a + b,
                                                  (r" $\ne %d$" % t) if a + b != t else "")
                     for k, (a, b, t) in enumerate(dong))
    return ("For each of the %s, the column ``%s'' must equal the sum of the two columns ``%s'' and ``%s''."
            % (don_vi, cot[3], cot[1], cot[2]) +
            "\\\\\n" + "Check each row: " + kiem + "." +
            "\\\\\n" +
            "The %s recorded incorrectly are: %s. So $%d$ of the %s have inaccurate data."
            % (don_vi, ", ".join(ten[k] for k in sai), len(sai), don_vi))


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
            _xx5(la), [_xx5(v) for v in binh_thuong],
            buoc=lambda t: _xx5(lo + t))]
        debai = ("The table below shows %s:" % mo_ta +
                 "\\\\\n" + r"\begin{center}" + _bang(X) + r"\end{center}" +
                 "\n" +
                 r"Which value in the table is \textbf{unreasonable}?")
        giai = ("To tell whether a value is reasonable, compare it with the range of values the quantity can actually take.\\\\\nHere, %s." % ly_do +
                "\\\\\nThe remaining values all lie in a reasonable range. Hence the unreasonable value is $%s$." % _xx5(la))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN



def L10_C5_B12_VD070_MC_A_01(socau, dang=1):
    r"""Phát hiện số liệu KHÔNG CHÍNH XÁC dựa trên mối liên hệ toán học đơn
    giản (tổng các thành phần phải bằng số tổng) - hỏi CÓ BAO NHIÊU dòng sai.

    CLAUDE THEM 29/09/2026, sua cung ngay theo co Lan: muc van dung thi hoi
    "co bao nhieu", khong hoi "so nao". Ban de thay (so lieu vo li nhin la
    thay) o L10_C5_B12_NB070_MC_A_01.
    """
    cauTN = ""
    for _ in range(socau):
        so_dong = random.choice([5, 6])
        bc, dong, sai = _bang_tong_co_dong_sai(so_dong, random.choice([1, 2, 3]))
        dung = "$%d$" % len(sai)
        nhieu = ["$%d$" % x for x in random.sample([x for x in range(0, 5) if x != len(sai)], 3)]
        debai = (bc[0] + "\n" + _tex_bang_tong(bc, dong) + "\n" +
                 r"How many of the %s have \textbf{inaccurate} data?" % bc[4])
        cauTN += MC_SA_answer_text(debai, dung, nhieu, _giai_bang_tong(bc, dong, sai), 0, 0, dang)
    return cauTN


def L10_C5_B12_VD070_TL_A_01(socau, dong=1):
    r"""Tự luận: đếm số dòng có số liệu không chính xác và tính lại tổng đúng.

    SUA 29/09/2026 (co Lan: muc van dung thi hoi "co bao nhieu"): ban cu hoi
    "chi ra so lieu khong hop li" voi chieu cao 15 cm - nhin la thay.
    """
    cauTN = ""
    for _ in range(socau):
        bc, hang, sai = _bang_tong_co_dong_sai(6, random.choice([1, 2, 3]))
        cot, ten, don_vi, tong_ten = bc[1], bc[2], bc[4], bc[5]
        tong_ghi = sum(t for _a, _b, t in hang)
        tong_dung = sum(a + b for a, b, _t in hang)
        debai = (bc[0] + "\n" + _tex_bang_tong(bc, hang) +
                 "\n" + "Given that the two columns ``%s'' and ``%s'' are recorded correctly." % (cot[1], cot[2]))
        hoi_a = "How many of the %s have inaccurate data? Which %s are they?" % (don_vi, don_vi)
        giai_a = _giai_bang_tong(bc, hang, sai)
        hoi_b = ("If the column ``%s'' is added as shown in the table, what is the result? Recalculate the correct %s for the whole table." % (cot[3], tong_ten))
        giai_b = ("Adding the column ``%s'' as shown in the table: $%s = %d$." %
                  (cot[3], " + ".join(str(t) for _a, _b, t in hang), tong_ghi) +
                  "\\\\\n" +
                  "Since the two columns ``%s'' and ``%s'' are correct, the correct %s is $%d + %d = %d$." % (cot[1], cot[2], tong_ten,
                                        sum(a for a, _b, _t in hang),
                                        sum(b for _a, b, _t in hang), tong_dung) +
                  "\\\\\n" +
                  "The value in the table is off by $%d$ from the actual value." % abs(tong_ghi - tong_dung))
        ds_abcd = [(hoi_a, r"%d" % len(sai), giai_a),
                   (hoi_b, r"%d" % tong_dung, giai_b)]
        cauTN += TL_answer_text(debai, ds_abcd, 0, 0, dong)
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
            _xx5(tb), [_xx5(_trung_vi(X)), _xx5(sum(X)),
                       _xx5(max(X) - min(X)), _xx5(tb + 1)],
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
        nhieu = _ba_nhieu5(_xx5(tb), [_xx5(_trung_vi(X)), _xx5(sum(X)),
                                      _xx5(max(X) - min(X))],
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
            _xx5(tv), [_xx5(_so_trung_binh(Y)), _xx5(Y[len(Y) // 2]),
                       _xx5(max(Y)), _xx5(min(Y))],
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
        nhieu = _ba_nhieu5(_xx5(tv), [_xx5(_so_trung_binh(Z)), _xx5(max(Z)),
                                      _xx5(min(Z))],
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
        nhieu = [r"$Q_1 = %s$, $Q_2 = %s$, $Q_3 = %s$"
                 % (_xx5(q3), _xx5(q2), _xx5(q1)),
                 r"$Q_1 = %s$, $Q_2 = %s$, $Q_3 = %s$"
                 % (_xx5(min(Z)), _xx5(q2), _xx5(max(Z))),
                 r"$Q_1 = %s$, $Q_2 = %s$, $Q_3 = %s$"
                 % (_xx5(q1), _xx5(_so_trung_binh(Z)), _xx5(q3)),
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
        nhieu = _ba_nhieu5(_xx5(kq), [_xx5(q2), _xx5(q3 if thu == 1 else q1),
                                      _xx5(_so_trung_binh(Z))],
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
            _xx5(mot), [_xx5(dem), _xx5(_trung_vi(Z)), _xx5(max(Z)),
                        _xx5(min(Z))],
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
        nhieu = _ba_nhieu5(_xx5(mot), [_xx5(dem), _xx5(_trung_vi(Z)),
                                       _xx5(max(Z))],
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


def _hinh_bieu_do_hop(nho_nhat, q1, q2, q3, lon_nhat, ngoai_le=()):
    """Biểu đồ hộp (box plot) bằng TikZ thuần.

    Trục được co về bề ngang 10 cm để hình luôn vừa khổ, dù số liệu lớn.
    """
    cac_diem = [nho_nhat, lon_nhat] + list(ngoai_le)
    lo, hi = min(cac_diem), max(cac_diem)
    bien = (hi - lo) * 0.12 or 1.0
    lo, hi = lo - bien, hi + bien

    def X(v):
        return 10.0 * (v - lo) / (hi - lo)

    ra = ["\\begin{tikzpicture}[>=stealth,x=1cm,y=1cm,thick,scale=1]"]
    # trục
    ra.append("\\draw[->] (-0.3,0) -- (10.6,0) node[below right]"
              "{\\footnotesize $x$};")
    # hộp
    ra.append("\\draw (%s,0.45) rectangle (%s,1.45);" % (_toa(X(q1)),
                                                         _toa(X(q3))))
    ra.append("\\draw[very thick] (%s,0.45) -- (%s,1.45);"
              % (_toa(X(q2)), _toa(X(q2))))
    # râu
    ra.append("\\draw (%s,0.95) -- (%s,0.95);" % (_toa(X(nho_nhat)),
                                                  _toa(X(q1))))
    ra.append("\\draw (%s,0.95) -- (%s,0.95);" % (_toa(X(q3)),
                                                  _toa(X(lon_nhat))))
    ra.append("\\draw (%s,0.6) -- (%s,1.3);" % (_toa(X(nho_nhat)),
                                                _toa(X(nho_nhat))))
    ra.append("\\draw (%s,0.6) -- (%s,1.3);" % (_toa(X(lon_nhat)),
                                                _toa(X(lon_nhat))))
    # nhãn năm mốc
    for v, ten in ((nho_nhat, "\\footnotesize $%s$" % _xx5(nho_nhat)),
                   (q1, "\\footnotesize $%s$" % _xx5(q1)),
                   (q2, "\\footnotesize $%s$" % _xx5(q2)),
                   (q3, "\\footnotesize $%s$" % _xx5(q3)),
                   (lon_nhat, "\\footnotesize $%s$" % _xx5(lon_nhat))):
        ra.append("\\draw (%s,0) -- (%s,-0.12) node[below]{%s};"
                  % (_toa(X(v)), _toa(X(v)), ten))
    # giá trị ngoại lệ vẽ bằng dấu chấm tròn
    for v in ngoai_le:
        ra.append("\\fill[black] (%s,0.95) circle[radius=2pt];" % _toa(X(v)))
        ra.append("\\draw (%s,0) -- (%s,-0.12) node[below]"
                  "{\\footnotesize $%s$};" % (_toa(X(v)), _toa(X(v)),
                                              _xx5(v)))
    ra.append("\\end{tikzpicture}")
    return "\n".join(ra)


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
        nhieu = [t for t in LUA_CHON if t != dap]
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
        dung = ("The median, because one very large value means the mean no longer represents the data")
        nhieu = ["The mean, because it uses every value in the data set",
                 "The mode, because it is the value that appears most often",
                 "The mean and the median represent the data equally well",
                 "The range, because it shows how widely the data are spread"]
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


def L10_C5_B13_VD078_MC_A_01(socau, dang=1):
    r"""Tìm giá trị ngoại lệ của mẫu số liệu qua BIỂU ĐỒ HỘP.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.

    Có HÌNH VẼ (biểu đồ hộp) đúng yêu cầu cô Lan chốt: câu có hình phải
    hiện được hình cả trên web, không thì mức độ của câu bị lệch.
    """
    gt = []
    while len(gt) < socau:
        q1 = random.randint(20, 35)
        delta = random.choice([4, 6, 8, 10])
        q3 = q1 + delta
        q2 = random.randint(q1 + 1, q3 - 1)
        nho = q1 - random.randint(1, int(1.5 * delta) - 1)
        lon = q3 + random.randint(1, int(1.5 * delta) - 1)
        ngoai = q3 + int(1.5 * delta) + random.randint(1, 5)
        v = (q1, q2, q3, nho, lon, ngoai)
        if v not in gt:
            gt.append(v)

    cauTN = ""
    for q1, q2, q3, nho, lon, ngoai in gt:
        delta = q3 - q1
        tren = q3 + 1.5 * delta
        duoi = q1 - 1.5 * delta
        hinh = _hinh_bieu_do_hop(nho, q1, q2, q3, lon, (ngoai,))
        dung = r"$%s$" % _xx5(ngoai)
        nhieu = [r"$%s$" % x for x in _ba_nhieu5(
            _xx5(ngoai), [_xx5(lon), _xx5(nho), _xx5(q3), _xx5(q1)],
            buoc=lambda t: _xx5(ngoai + t))]
        debai = (r"The box plot below describes a data set. Which value is an \textbf{outlier} of the data set?")
        giai = ("Reading from the box plot: $Q_1 = %s$, $Q_2 = %s$, $Q_3 = %s$."
                % (_xx5(q1), _xx5(q2), _xx5(q3)) +
                "\\\\\nThe interquartile range is $\\Delta_Q = Q_3 - Q_1 = %s - %s = %s$."
                % (_xx5(q3), _xx5(q1), _xx5(delta)) +
                "\\\\\nA value $x$ is an outlier when $x < Q_1 - 1.5\\Delta_Q$ or $x > Q_3 + 1.5\\Delta_Q$.\\\\\n$Q_1 - 1.5\\Delta_Q = %s$; $Q_3 + 1.5\\Delta_Q = %s$."
                % (_xx5(duoi), _xx5(tren)) +
                "\\\\\nOnly $%s > %s$, so $%s$ is an outlier; $%s$ and $%s$ still lie within the allowed interval."
                % (_xx5(ngoai), _xx5(tren), _xx5(ngoai), _xx5(nho),
                   _xx5(lon)))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, hinh, 0, dang)
    return cauTN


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
        ("In manufacturing, the larger the standard deviation of product weight, the more stable the production line",
         "a large standard deviation means product weights differ a lot, so the production line is less stable"),
        ("In Biology, to find out which plant variety has more uniform heights, it suffices to compare the mean heights of the two varieties",
         "the mean only gives the overall level; to compare uniformity one must use a measure of spread such as the variance or standard deviation"),
        ("In Geography, the range of the monthly temperatures in a year gives the average annual temperature of a locality",
         r"the range $R = x_{\max} - x_{\min}$ only measures the difference between the hottest and the coldest month, not the average level"),
        ("When comparing two shooters with the same mean score, the one with the larger variance of scores shoots more consistently",
         "a large variance means the scores are widely spread, so that shooter is less consistent"),
        ("When surveying incomes in a neighborhood where a few households have very high incomes, the mean always reflects the typical income better than the median",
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
    ("In Geography, the mean is used to describe the average annual rainfall of a region",
     "rainfall differs from year to year, and the mean gives the overall level"),
    ("In Biology, the standard deviation is used to compare how uniform the heights of two plant varieties are",
     "the standard deviation measures the spread of the data"),
    ("In manufacturing, the standard deviation of product weight is monitored to assess how stable the production line is",
     "the less the weights differ, the more stable the production line is"),
    ("In Physics, a quantity is measured many times and the average is taken to reduce the measurement error",
     "the deviations above and below the true value cancel each other out"),
    ("In healthcare, the number of cases is recorded week by week to detect signs of an outbreak in time",
     "data over time show an abnormal upward trend"),
    ("A store records the number of shirts sold in each size and uses the mode to decide which size to restock",
     "the mode is the size that sells the most"),
    ("To compare the academic results of two classes, both the mean score and the standard deviation of the scores are used",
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
    "A farmer computes the area of a rectangular garden $20$ m long and $12$ m wide to know how much fertilizer to buy",
    "A driver computes the distance a car travels in $2$ hours at a constant speed of $50$ km/h",
    "In Math class, a student solves the equation $2x - 6 = 0$ to find the missing length of a piece of rope",
    "An engineer computes the remaining angle of a triangular frame when the other two angles are known",
    "A worker computes the circumference of a circular tank lid of radius $3$ dm in order to cut a rubber gasket that fits exactly",
    "In Chemistry class, a student computes the molar mass of a water molecule from the molar masses of hydrogen and oxygen",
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
            _xx5(R), [_xx5(max(Z) + min(Z)), _xx5(max(Z)), _xx5(min(Z)),
                      _xx5(_so_trung_binh(Z))],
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
        nhieu = _ba_nhieu5(_xx5(R), [_xx5(max(Z) + min(Z)), _xx5(max(Z)),
                                     _xx5(min(Z))],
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
            _xx5(delta), [_xx5(q3 + q1), _xx5(max(Z) - min(Z)), _xx5(q2),
                          _xx5(q3)],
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
        nhieu = _ba_nhieu5(_xx5(delta), [_xx5(q3 + q1), _xx5(max(Z) - min(Z)),
                                         _xx5(q2)],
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
            _xx5(ps), [_xx5(tong_bp / (n - 1)), _xx5(tong_bp),
                       _xx5(math.sqrt(ps)), _xx5(tb)],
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
        nhieu = _ba_nhieu5(_xx5(ps), [_xx5(ps * n / (n - 1)), _xx5(ps * n),
                                      _xx5(math.sqrt(ps))],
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
            _xx5(s), [_xx5(ps), _xx5(s * s * n), _xx5(_so_trung_binh(Z)),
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
        nhieu = _ba_nhieu5(_xx5(s), [_xx5(ps), _xx5(ps * n),
                                     _xx5(_so_trung_binh(Z))],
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
        "The larger the standard deviation, the more uniform the data set",
        "The range is always less than the interquartile range",
        "The variance has the same unit of measurement as the original data",
        "Two data sets with the same mean must have the same standard deviation",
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
        dung = ("Student %s shoots more consistently, because the two students have the same mean score but student %s has the smaller standard deviation"
                % (on_dinh, on_dinh))
        kia = "Binh" if on_dinh == "An" else "An"
        nhieu = ["Student %s shoots more consistently, because that student has the larger standard deviation" % kia,
                 "The two are equally consistent, because they have the same mean score",
                 "They cannot be compared, because the two data sets have the same number of values",
                 "Student %s shoots more consistently, because that student has the larger highest score" % kia]
        debai = ("The shooting scores over $%d$ rounds of two shooters, An and Binh, were recorded:" % len(A) +
                 "\\\\\n" + r"An: \quad " + _bang(A) +
                 "\\\\\n" + r"Binh: \quad " + _bang(B) +
                 "\n" +
                 r"Who shoots more \textbf{consistently}, and why?")
        giai = (r"Mean: An $= %s$, Binh $= %s$ - \textbf{equal}, so the two cannot be told apart yet."
                % (_xx5(tb), _xx5(_so_trung_binh(B))) +
                "\\\\\nStandard deviation: An $s_A = %s$, Binh $s_B = %s$."
                % (_xx5(sa), _xx5(sb)) +
                "\\\\\nThe standard deviation measures how much the values differ around the mean, so the \\textbf{smaller} the standard deviation, the more consistent.\\\\\nHence student %s shoots more consistently." % on_dinh)
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C5_B14_VD084_MC_A_01(socau, dang=1):
    r"""Rút ra kết luận từ số đặc trưng đo độ phân tán.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    thu = 0
    while len(gt) < socau and thu < 40:
        thu += 1
        Z, _kq = _mau_co_dung_mot_ngoai_le()
        if Z is None or tuple(Z) in gt:
            continue
        gt.append(tuple(Z))

    cauTN = ""
    for Z in gt:
        Z = list(Z)
        q1, q2, q3 = _tu_phan_vi(Z)
        delta = q3 - q1
        tren = q3 + 1.5 * delta
        duoi = q1 - 1.5 * delta
        ngoai = [x for x in Z if x < duoi or x > tren]
        dung = r"$%s$" % _xx5(ngoai[0]) if len(ngoai) == 1 else \
            r"$%s$" % ", ".join(_xx5(x) for x in ngoai)
        nhieu = [r"$%s$" % x for x in _ba_nhieu5(
            dung.strip("$"), [_xx5(max(x for x in Z if x not in ngoai)),
                              _xx5(min(Z)), _xx5(q3), _xx5(q1)],
            buoc=lambda t: _xx5(max(Z) + t))]
        debai = ("Given a data set arranged in nondecreasing order:\\\\\n" + r"\begin{center}" + _bang(Z) + r"\end{center}" +
                 "\n" + r"Which value of the data set is an \textbf{outlier}?")
        giai = (r"$Q_1 = %s$, $Q_3 = %s$, so $\Delta_Q = %s - %s = %s$."
                % (_xx5(q1), _xx5(q3), _xx5(q3), _xx5(q1), _xx5(delta)) +
                "\\\\\nLower fence: $Q_1 - 1.5\\Delta_Q = %s$; upper fence: $Q_3 + 1.5\\Delta_Q = %s$." % (_xx5(duoi), _xx5(tren)) +
                "\\\\\nA value outside these two fences is an outlier: $%s$." % ", ".join(_xx5(x) for x in ngoai) +
                "\\\\\nAll the remaining values lie in the interval $\\left[%s;\\ %s\\right]$." % (_xx5(duoi), _xx5(tren)))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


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

def L10_C5_TF_A_01(socau, socot=1):
    r"""Đúng/Sai - số gần đúng và sai số; số đặc trưng đo xu thế trung tâm.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        n = 9
        nen = sorted(random.randint(5, 12) for _ in range(n - 1))
        la = random.choice([50, 60, 70])
        Z = sorted(nen + [la])
        if not _dep(_so_trung_binh(Z), 2) or tuple(Z) in gt:
            continue
        gt.append(tuple(Z))

    cauTF = ''
    for Z in gt:
        Z = list(Z)
        n = len(Z)
        tb = _so_trung_binh(Z)
        tv = _trung_vi(Z)
        tb_bo = _so_trung_binh(Z[:-1])

        debai = ("Given a data set (arranged in nondecreasing order) of the weekly self-study hours of $%d$ students:" % n +
                 "\\\\\n" + r"\begin{center}" + _bang(Z) + r"\end{center}")

        ds_abcd = (
            # a) NB - nhắc lại một định nghĩa
            [
                (r"{\True The data set above has $%d$ values, so the median is the middle value}" % n,
                 "True. $%d$ is odd, so the median is the value in position $%d$, that is, $%s$." % (n, n // 2 + 1, _xx5(tv))),
                ("{The data set above has $%d$ values, so the median is the mean of the two middle values}" % n,
                 "False. Taking the mean of the two middle values is used only when the number of values is EVEN; here $%d$ is odd." % n),
            ],
            # b) TH - thay số vào đúng một công thức
            [
                (r"{\True The mean of the data set equals $%s$}" % _xx5(tb),
                 r"True. $\overline{x} = \dfrac{%s}{%d} = %s$."
                 % (_xx5(sum(Z)), n, _xx5(tb))),
                ("{The mean of the data set equals $%s$}" % _xx5(tv),
                 r"False. $%s$ is the MEDIAN; the mean is $\dfrac{%s}{%d} = %s$."
                 % (_xx5(tv), _xx5(sum(Z)), n, _xx5(tb))),
            ],
            # c) VD - phải so được hai số đặc trưng vừa tính
            [
                (r"{\True The mean of the data set is greater than the median of the data set}",
                 r"True. $\overline{x} = %s$ while $M_e = %s$."
                 % (_xx5(tb), _xx5(tv)) +
                 "\\\\\nThe data set has one very large value, $%s$, which pulls the mean up, while the median is not affected."
                 % _xx5(max(Z))),
                ("{The mean of the data set is exactly equal to the median of the data set}",
                 r"Sai. $\overline{x} = %s \ne %s = M_e$."
                 % (_xx5(tb), _xx5(tv))),
            ],
            # d) VDC - phải tự nghĩ ra cách, không có công thức sẵn
            [
                (r"{\True If the largest value is removed from the data set, the mean decreases by more than $1$ unit}",
                 r"True. Removing $%s$ leaves $%d$ values with sum $%s$, so $\overline{x} = %s$."
                 % (_xx5(max(Z)), n - 1, _xx5(sum(Z[:-1])), _xx5(tb_bo)) +
                 "\\\\\nThe mean decreases by $%s - %s = %s > 1$."
                 % (_xx5(tb), _xx5(tb_bo), _xx5(tb - tb_bo))),
                ("{If the largest value is removed from the data set, the mean does not change}",
                 "False. After removing $%s$ the mean becomes $%s$, a decrease of $%s$ from the original $%s$."
                 % (_xx5(max(Z)), _xx5(tb_bo), _xx5(tb - tb_bo), _xx5(tb))),
            ])
        cauTF += TF_baitoan_du(debai, ds_abcd, 0, 0, socot)
    return cauTF


def L10_C5_TF_B_01(socau, socot=1):
    r"""Đúng/Sai - các số đặc trưng đo độ phân tán.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        X = _mau_phuong_sai_dep(random.choice([6, 8]), 3, 16,
                                can_do_lech=True)
        if X is None:
            continue
        if not all(_dep(q, 2) for q in _tu_phan_vi(X)):
            continue
        if tuple(X) in gt:
            continue
        gt.append(tuple(X))

    cauTF = ''
    for X in gt:
        Z = list(X)
        n = len(Z)
        R = max(Z) - min(Z)
        q1, q2, q3 = _tu_phan_vi(Z)
        delta = q3 - q1
        ps = _phuong_sai(Z)
        s = math.sqrt(ps)

        debai = ("Given a data set (arranged in nondecreasing order):\\\\\n" + r"\begin{center}" + _bang(Z) + r"\end{center}")

        ds_abcd = (
            # a) NB - nhắc lại một công thức
            [
                (r"{\True The range of the data set equals $%s$}" % _xx5(R),
                 r"True. $R = x_{\max} - x_{\min} = %s - %s = %s$."
                 % (_xx5(max(Z)), _xx5(min(Z)), _xx5(R))),
                ("{The range of the data set equals $%s$}"
                 % _xx5(max(Z) + min(Z)),
                 "False. The range is a DIFFERENCE, not a sum: $R = %s - %s = %s$."
                 % (_xx5(max(Z)), _xx5(min(Z)), _xx5(R))),
            ],
            # b) TH - thay số vào đúng một công thức
            [
                (r"{\True The interquartile range of the data set equals $%s$}" % _xx5(delta),
                 r"True. $Q_1 = %s$, $Q_3 = %s$, so $\Delta_Q = %s - %s = %s$."
                 % (_xx5(q1), _xx5(q3), _xx5(q3), _xx5(q1), _xx5(delta))),
                ("{The interquartile range of the data set equals $%s$}" % _xx5(q2),
                 "False. $%s$ is $Q_2$ (the median); the interquartile range is $Q_3 - Q_1 = %s$." % (_xx5(q2), _xx5(delta))),
            ],
            # c) VD - phải tính qua hai bước mới ra
            [
                (r"{\True The variance of the data set equals $%s$}" % _xx5(ps),
                 r"True. $\overline{x} = %s$, then"
                 % _xx5(_so_trung_binh(Z)) +
                 "\\\\\n"
                 r"$s^2 = \dfrac{1}{%d}\left[%s\right] = %s$."
                 % (n, _bang_tinh_phuong_sai(Z), _xx5(ps))),
                ("{The variance of the data set equals $%s$}" % _xx5(ps * n),
                 "False. $%s$ is only the SUM of the squared deviations; the variance must still be divided by $n = %d$, giving $%s$."
                 % (_xx5(ps * n), n, _xx5(ps))),
            ],
            # d) VDC - phải hiểu quan hệ giữa hai đại lượng, không thay số
            [
                (r"{\True If $5$ is added to every value of the data set, the standard deviation does not change}",
                 "True. Adding the same number to every value also raises the mean by exactly that number, so each deviation $x_i - \\overline{x}$ stays the same.\\\\\nThe variance and the standard deviation are computed from these deviations, so they also stay the same: $s = %s$." % _xx5(s) +
                 "\\\\\nSpread measures how much the values DIFFER from one another, and does not depend on shifting the whole data set by a constant."),
                ("{If $5$ is added to every value of the data set, the standard deviation increases by $5$}",
                 r"False. The mean increases by $5$ but each deviation $x_i - \overline{x}$ is unchanged, so the standard deviation is still $%s$." % _xx5(s)),
            ])
        cauTF += TF_baitoan_du(debai, ds_abcd, 0, 0, socot)
    return cauTF


# ---------------------------------------------------------------------
# Bảy dạng bổ sung: bộ chọn câu cần TRẢ LỜI NGẮN cho VD070, VD077, VD078,
# VD083, VD084 và TỰ LUẬN cho VD078, VD083, mà Mapping chưa khai - đề hệ
# số 1 chương 5 vì thế mất 26/96 câu.
# CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
# ---------------------------------------------------------------------

def L10_C5_B12_VD070_SA_A_01(socau):
    r"""Trả lời ngắn: có bao nhiêu dòng của bảng có số liệu không chính xác
    (dựa vào quan hệ tổng).

    SUA 29/09/2026 (co Lan: muc van dung thi hoi "co bao nhieu"): ban cu hoi
    "so lieu nao khong hop li" voi chieu cao 15 cm / 1700 cm - nhin la thay.
    """
    cau = ""
    for _ in range(socau):
        bc, dong, sai = _bang_tong_co_dong_sai(6, random.choice([1, 2, 3, 4]))
        debai = (bc[0] + "\n" + _tex_bang_tong(bc, dong) + "\n" +
                 "How many of the %s have inaccurate data?" % bc[4])
        dap = str(len(sai))
        nhieu = [str(x) for x in range(0, 6) if x != len(sai)][:3]
        cau += MC_SA_answer_text(debai, dap, nhieu, _giai_bang_tong(bc, dong, sai), 0, 0, 2)
    return cau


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
        nhieu = _ba_nhieu5(_xx5(tv), [_xx5(tb), _xx5(max(Z)), _xx5(min(Z))],
                           buoc=lambda t: _xx5(tv + t))
        cau += MC_SA_answer_text(debai, _xx5(tv), nhieu, giai, 0, 0, 2)
    return cau


def _bo_so_hop(lan_thu=200):
    """Bộ (nho, q1, q2, q3, lon, ngoai_le) cho biểu đồ hộp, số đẹp."""
    for _ in range(lan_thu):
        q1 = random.randint(20, 35)
        delta = random.choice([4, 6, 8, 10])
        q3 = q1 + delta
        q2 = random.randint(q1 + 1, q3 - 1)
        nho = q1 - random.randint(1, int(1.5 * delta) - 1)
        lon = q3 + random.randint(1, int(1.5 * delta) - 1)
        ngoai = q3 + int(1.5 * delta) + random.randint(1, 5)
        return nho, q1, q2, q3, lon, ngoai
    return None


def L10_C5_B13_VD078_SA_A_01(socau):
    """Trả lời ngắn: giá trị ngoại lệ đọc từ biểu đồ hộp - CÓ HÌNH VẼ."""
    gt = []
    while len(gt) < socau:
        v = _bo_so_hop()
        if v not in gt:
            gt.append(v)

    cau = ""
    for nho, q1, q2, q3, lon, ngoai in gt:
        delta = q3 - q1
        hinh = _hinh_bieu_do_hop(nho, q1, q2, q3, lon, (ngoai,))
        debai = ("The box plot shown describes a data set. Find the outlier of the data set.")
        giai = (r"Reading from the plot: $Q_1 = %s$, $Q_3 = %s$, so $\Delta_Q = %s$." % (_xx5(q1), _xx5(q3), _xx5(delta)) +
                "\\\\\nUpper fence $Q_3 + 1.5\\Delta_Q = %s$; lower fence $Q_1 - 1.5\\Delta_Q = %s$."
                % (_xx5(q3 + 1.5 * delta), _xx5(q1 - 1.5 * delta)) +
                "\\\\\nOnly $%s$ exceeds the upper fence, so it is the outlier."
                % _xx5(ngoai))
        nhieu = _ba_nhieu5(_xx5(ngoai), [_xx5(lon), _xx5(nho), _xx5(q3)],
                           buoc=lambda t: _xx5(ngoai + t))
        cau += MC_SA_answer_text(debai, _xx5(ngoai), nhieu, giai, hinh, 0, 2)
    return cau


def L10_C5_B13_VD078_TL_A_01(socau, dong=1):
    """Tự luận: đọc biểu đồ hộp và tìm giá trị ngoại lệ - CÓ HÌNH VẼ."""
    gt = []
    while len(gt) < socau:
        v = _bo_so_hop()
        if v not in gt:
            gt.append(v)

    cauTN = ""
    for nho, q1, q2, q3, lon, ngoai in gt:
        delta = q3 - q1
        hinh = _hinh_bieu_do_hop(nho, q1, q2, q3, lon, (ngoai,))
        debai = ("The box plot shown describes the time (in minutes) a group of students take to travel from home to school.")

        hoi_a = "Read the three quartiles $Q_1$, $Q_2$, $Q_3$ from the plot."
        giai_a = ("The two edges of the box give $Q_1 = %s$ and $Q_3 = %s$; the vertical line inside the box gives $Q_2 = %s$."
                  % (_xx5(q1), _xx5(q3), _xx5(q2)))

        hoi_b = r"Find the interquartile range $\Delta_Q$."
        giai_b = (r"$\Delta_Q = Q_3 - Q_1 = %s - %s = %s$ (minutes)."
                  % (_xx5(q3), _xx5(q1), _xx5(delta)))

        hoi_c = "Find the outlier of the data set and explain."
        giai_c = ("A value $x$ is an outlier when $x < Q_1 - 1.5\\Delta_Q$ or $x > Q_3 + 1.5\\Delta_Q$.\\\\\n$Q_1 - 1.5\\Delta_Q = %s$; $Q_3 + 1.5\\Delta_Q = %s$."
                  % (_xx5(q1 - 1.5 * delta), _xx5(q3 + 1.5 * delta)) +
                  "\\\\\nThe point $%s$ lies beyond the upper fence, so it is an outlier - one student takes much longer than the others." % _xx5(ngoai))

        ds_abcd = [(hoi_a, r"Q_1 = %s,\ Q_2 = %s,\ Q_3 = %s"
                    % (_xx5(q1), _xx5(q2), _xx5(q3)), giai_a),
                   (hoi_b, r"\Delta_Q = %s" % _xx5(delta), giai_b),
                   (hoi_c, r"%s" % _xx5(ngoai), giai_c)]
        cauTN += TL_answer_text(debai, ds_abcd, hinh, 0, dong)
    return cauTN


def _mau_co_dung_mot_ngoai_le(lan_thu=400):
    """Mẫu có ĐÚNG MỘT giá trị ngoại lệ, đã kiểm tra SAU KHI thêm.

    Phải kiểm tra lại sau khi thêm giá trị lạ: thêm một số liệu làm ba tứ
    phân vị dịch đi, nên số vừa thêm có thể KHÔNG còn vượt ngưỡng nữa.
    Bản đầu chỉ tính ngưỡng trên mẫu gốc rồi lấy ngoai_le[0] - hỏng
    4/10 lần với IndexError vì danh sách ngoại lệ rỗng.
    """
    for _ in range(lan_thu):
        n = random.choice([9, 10, 11])
        X = _mau_so_lieu(n, 20, 40,
                         lambda Y: all(_dep(q, 2) for q in _tu_phan_vi(Y)))
        if X is None:
            continue
        q1, q2, q3 = _tu_phan_vi(X)
        delta = q3 - q1
        if delta <= 0:
            continue
        la = int(q3 + 1.5 * delta) + random.randint(2, 8)
        Z = sorted(list(X) + [la])
        q1, q2, q3 = _tu_phan_vi(Z)
        delta = q3 - q1
        if delta <= 0:
            continue
        tren, duoi = q3 + 1.5 * delta, q1 - 1.5 * delta
        ngoai = [x for x in Z if x < duoi or x > tren]
        if len(ngoai) == 1 and all(_dep(q, 2) for q in (q1, q2, q3)):
            return Z, ngoai[0]
    return None, None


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
        nhieu = [r"$%s$" % t for t in _ba_nhieu5(_xx5(la), [_xx5(x) for x in khac],
                                                 buoc=lambda t: _xx5(Z[t % len(Z)]))]
        tron = list(Z)
        random.shuffle(tron)
        debai = ("Given the data set:" + "\\\\\n" + r"\begin{center}" + _bang(tron) +
                 r"\end{center}" + "\n" +
                 r"Which of the following is an \textbf{outlier} of the data set?")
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
        nhieu = _ba_nhieu5(_xx5(nho), [_xx5(max(sa, sb)), _xx5(nho * nho),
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
    """Trả lời ngắn: giá trị ngoại lệ từ số đặc trưng đo độ phân tán."""
    gt = []
    thu = 0
    while len(gt) < socau and thu < 40:
        thu += 1
        Z, kq = _mau_co_dung_mot_ngoai_le()
        if Z is None or tuple(Z) in gt:
            continue
        gt.append(tuple(Z))

    cau = ""
    for Z in gt:
        Z = list(Z)
        q1, q2, q3 = _tu_phan_vi(Z)
        delta = q3 - q1
        tren = q3 + 1.5 * delta
        duoi = q1 - 1.5 * delta
        ngoai = [x for x in Z if x < duoi or x > tren]
        kq = ngoai[0]
        debai = ("Given a data set arranged in nondecreasing order:\\\\\n" + r"\begin{center}" + _bang(Z) + r"\end{center}" +
                 "\n" + "Find the outlier of the data set.")
        giai = (r"$Q_1 = %s$, $Q_3 = %s$, $\Delta_Q = %s$."
                % (_xx5(q1), _xx5(q3), _xx5(delta)) +
                "\\\\\nLower fence $%s$, upper fence $%s$."
                % (_xx5(duoi), _xx5(tren)) +
                "\\\\\nOnly $%s$ lies outside the two fences, so it is an outlier." % _xx5(kq))
        nhieu = _ba_nhieu5(_xx5(kq), [_xx5(max(x for x in Z if x != kq)),
                                      _xx5(min(Z)), _xx5(q3)],
                           buoc=lambda t: _xx5(kq + t))
        cau += MC_SA_answer_text(debai, _xx5(kq), nhieu, giai, 0, 0, 2)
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
