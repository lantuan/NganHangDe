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

DAU_THAP_PHAN = ","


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
        "Dân số của một tỉnh là $1\\,850\\,000$ người",
        "Chu vi của một đường tròn bán kính $2$ cm là $12{,}57$ cm",
        "Chiều cao của một ngọn núi là $3143$ m",
        "Khoảng cách từ Trái Đất đến Mặt Trời là $150$ triệu ki-lô-mét",
    ]
    DUNG_HAN = [
        "Số học sinh của lớp 10A là $42$",
        "Một tuần có $7$ ngày",
        "Số cạnh của một hình lập phương là $12$",
        "Một giờ có $60$ phút",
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
        debai = (r"Trong các số liệu sau, số liệu nào là \textbf{số gần "
                 r"đúng}?")
        giai = (r"Số gần đúng là số có được từ \textbf{đo đạc, tính toán hay "
                r"ước lượng}, nên không biểu thị chính xác giá trị thật."
                "\\\\\n"
                r"Số đúng là số đếm được hoặc do quy ước, không có sai số."
                "\\\\\n"
                r"``%s'' có được từ đo đạc/ước lượng nên là số gần đúng; còn "
                r"số học sinh, số ngày trong tuần, số cạnh hình lập phương, "
                r"số phút trong một giờ đều là số đúng." % GAN_DUNG[i])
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
        debai = (r"Cho số đúng $\overline{a} = %s$ và số gần đúng của nó là "
                 r"$a = %s$. Sai số tuyệt đối $\Delta_a$ bằng bao nhiêu?"
                 % (_xx5(a), _xx5(gd)))
        giai = (r"Sai số tuyệt đối của số gần đúng $a$ so với số đúng "
                r"$\overline{a}$ là"
                "\\\\\n"
                r"$\Delta_a = \left|\overline{a} - a\right|$."
                "\\\\\n"
                r"$\Delta_a = \left|%s - %s\right| = %s$."
                % (_xx5(a), _xx5(gd), _xx5(sai_so)) +
                "\\\\\n"
                r"Chú ý sai số tuyệt đối luôn là số \textbf{không âm} vì có "
                r"dấu giá trị tuyệt đối.")
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C5_B12_NB064_MC_A_01(socau, dang=1):
    r"""Nhận ra độ chính xác của một số gần đúng.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    a = r"a"
    dung = (r"$\Delta_a \le d$, tức là "
            r"$a - d \le \overline{a} \le a + d$")
    nhieu = [_ml(1, r"$\Delta_a \ge d$, tức là $\overline{a} \ge a + d$"),
             _ml(2, r"$\Delta_a = d$, tức là $\overline{a} = a + d$"),
             _ml(3, r"$\delta_a \le d$, tức là sai số tương đối không vượt quá $d$"),
             _ml(4, r"$\Delta_a \le d$, tức là $\overline{a} \le a - d$")]

    cauTN = ""
    for _ in range(socau):
        debai = (r"Cho số gần đúng $a$ của số đúng $\overline{a}$ với độ "
                 r"chính xác $d$. Khẳng định nào sau đây \textbf{đúng}?")
        giai = (r"Nói ``$a$ là số gần đúng của $\overline{a}$ với độ chính "
                r"xác $d$'' nghĩa là sai số tuyệt đối không vượt quá $d$:"
                "\\\\\n"
                r"$\Delta_a = \left|\overline{a} - a\right| \le d$."
                "\\\\\n"
                r"Bỏ dấu giá trị tuyệt đối được "
                r"$-d \le \overline{a} - a \le d$, tức là "
                r"$a - d \le \overline{a} \le a + d$."
                "\\\\\n"
                r"Ta viết gọn $\overline{a} = a \pm d$.")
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
        debai = (r"Số đúng $\overline{a}$ có số gần đúng là $a$, và độ chính xác của $a$ là $d$. "
                 r"Trong các khẳng định sau, khẳng định nào đúng?")
        giai = (r"$a$ là số gần đúng của $\overline{a}$ với độ chính xác $d$ nên "
                r"$\Delta_a = \left|\overline{a} - a\right| \le d$, tức là "
                r"$-d \le \overline{a} - a \le d$, hay $a - d \le \overline{a} \le a + d$."
                "\\\\\n"
                r"Vậy $\overline{a} \in [a - d ; a + d]$."
                "\\\\\n"
                r"Hai khoảng mở loại được trường hợp $\Delta_a = d$; khoảng $[a ; a + d]$ bỏ mất phần $\overline{a} < a$.")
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
        debai = (r"Cho số gần đúng $a$ có sai số tuyệt đối $\Delta_a$. Công "
                 r"thức nào sau đây là công thức tính \textbf{sai số tương "
                 r"đối} $\delta_a$?")
        giai = (r"Sai số tương đối của số gần đúng $a$ là tỉ số giữa sai số "
                r"tuyệt đối và $\left|a\right|$:"
                "\\\\\n"
                r"$\delta_a = \dfrac{\Delta_a}{\left|a\right|}$."
                "\\\\\n"
                r"Sai số tương đối thường viết dưới dạng phần trăm và cho "
                r"biết phép đo \textbf{chính xác tới mức nào} so với độ lớn "
                r"của đại lượng - $\delta_a$ càng nhỏ thì phép đo càng chính "
                r"xác.")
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
        debai = (r"Một phép đo cho kết quả $\overline{a} = %s \pm %s$. Giá "
                 r"trị đúng $\overline{a}$ nằm trong khoảng nào?"
                 % (_xx5(a, 3), _xx5(d, 3)))
        giai = (r"Viết $\overline{a} = a \pm d$ nghĩa là sai số tuyệt đối "
                r"không vượt quá $d$: $\left|\overline{a} - a\right| \le d$."
                "\\\\\n"
                r"Bỏ dấu giá trị tuyệt đối: "
                r"$a - d \le \overline{a} \le a + d$."
                "\\\\\n"
                r"Thay số: $%s - %s \le \overline{a} \le %s + %s$, tức là "
                r"$%s \le \overline{a} \le %s$."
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
        debai = (r"Một phép đo cho kết quả $\overline{a} = %s \pm %s$. Tìm "
                 r"giá trị \textbf{lớn nhất} có thể của $\overline{a}$."
                 % (_xx5(a), _xx5(d)))
        giai = (r"$\overline{a} = a \pm d$ nghĩa là "
                r"$a - d \le \overline{a} \le a + d$."
                "\\\\\n"
                r"Giá trị lớn nhất là $a + d = %s + %s = %s$."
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
        debai = (r"Viết số $%s$ dưới dạng chuẩn "
                 r"$\alpha \times 10^{n}$ với $1 \le \alpha < 10$."
                 % viet_tex)
        giai = (r"Dạng chuẩn của một số là $\alpha \times 10^{n}$ với "
                r"$1 \le \alpha < 10$ và $n$ nguyên."
                "\\\\\n"
                r"Dịch dấu phẩy về sau chữ số khác $0$ đầu tiên, được "
                r"$\alpha = %s$; số lần dịch cho ta $n = %d$."
                % (_xx5(alpha), n) +
                "\\\\\n"
                r"Vậy $%s = %s \times 10^{%d}$."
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
        debai = (r"Cho số gần đúng $a = %s$ với độ chính xác $d = %s$. Sai "
                 r"số tương đối $\delta_a$ không vượt quá bao nhiêu phần "
                 r"trăm?" % (_xx5(a), _xx5(d)))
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
        debai = (r"Cho số gần đúng $a = %s$ với độ chính xác $d = %s$. Tính "
                 r"sai số tương đối $\delta_a$ lớn nhất, viết kết quả theo "
                 r"\textbf{phần trăm} (chỉ ghi số, không ghi dấu $\%%$)."
                 % (_xx5(a), _xx5(d)))
        giai = (r"$\delta_a \le \dfrac{d}{\left|a\right|} = "
                r"\dfrac{%s}{%s} = %s$."
                % (_xx5(d), _xx5(a), _xx5(d / a, 5)) +
                "\\\\\n"
                r"Đổi ra phần trăm: $%s \times 100 = %s\%%$."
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
        ten_hang = {0: "hàng đơn vị", 1: "hàng phần mười",
                    2: "hàng phần trăm", 3: "hàng phần nghìn"}[k]
        debai = (r"Cho số gần đúng $a = %s$ với độ chính xác $d = %s$. Hãy "
                 r"quy tròn số $a$." % (_xx5(a, 4), _xx5(d, 4)))
        giai = (r"Quy tắc: quy tròn đến hàng thấp nhất mà $d$ nhỏ hơn "
                r"\textbf{một đơn vị} của hàng đó."
                "\\\\\n"
                r"Với $d = %s$, một đơn vị của %s là $%s > d$, nên quy tròn "
                r"đến %s."
                % (_xx5(d, 4), ten_hang, _xx5(10.0 ** (-k), 4), ten_hang) +
                "\\\\\n"
                r"Vậy số quy tròn của $a$ là $%s$." % _xx5(kq, k))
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
        debai = (r"Cho số gần đúng $a = %s$ với độ chính xác $d = %s$. Viết "
                 r"số quy tròn của $a$." % (_xx5(a, 4), _xx5(d, 4)))
        giai = (r"Quy tròn đến hàng thấp nhất mà $d$ nhỏ hơn một đơn vị của "
                r"hàng đó. Với $d = %s$ thì quy tròn đến %d chữ số thập phân."
                % (_xx5(d, 4), k) +
                "\\\\\n"
                r"Vậy số quy tròn của $a$ là $%s$." % _xx5(kq, k))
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
        debai = (r"Dùng máy tính cầm tay, tính $%s$ và làm tròn kết quả đến "
                 r"\textbf{hàng phần nghìn}." % (mau % n))
        giai = (r"Bấm máy được $%s \approx %s\ldots$"
                % (mau % n, sau_so) +
                "\\\\\n"
                r"Làm tròn đến hàng phần nghìn (ba chữ số thập phân): "
                r"nhìn chữ số hàng phần chục nghìn để quyết định làm tròn "
                r"lên hay xuống."
                "\\\\\n"
                r"Kết quả: $%s \approx %s$." % (mau % n, ba_so(kq)))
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
        ("chiều cao (cm) của $6$ học sinh lớp 10", 150, 180, 15,
         "chiều cao $15$ cm là không thể có ở học sinh lớp 10"),
        ("cân nặng (kg) của $6$ học sinh lớp 10", 42, 60, 420,
         "cân nặng $420$ kg là không thể có ở học sinh lớp 10"),
        ("điểm kiểm tra môn Toán của $6$ học sinh", 5, 10, 15,
         "thang điểm chỉ tới $10$ nên điểm $15$ là không hợp lí"),
        ("số con trong $6$ gia đình", 1, 4, -2,
         "số con không thể là số âm"),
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
        debai = (r"Bảng sau ghi %s:" % mo_ta +
                 "\\\\\n" + r"\begin{center}" + _bang(X) + r"\end{center}" +
                 "\n" +
                 r"Số liệu nào trong bảng là \textbf{không hợp lí}?")
        giai = (r"Muốn biết một số liệu có hợp lí hay không, ta đối chiếu "
                r"với khoảng giá trị mà đại lượng ấy có thể nhận trong thực "
                r"tế."
                "\\\\\n"
                r"Ở đây %s." % ly_do +
                "\\\\\n"
                r"Các số liệu còn lại đều nằm trong khoảng hợp lí. Vậy số "
                r"liệu không hợp lí là $%s$." % _xx5(la))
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
        debai = (r"Cho mẫu số liệu sau:"
                 "\\\\\n" + r"\begin{center}" + _bang(X) + r"\end{center}" +
                 "\n" + r"Số trung bình của mẫu số liệu trên bằng bao nhiêu?")
        giai = (r"Số trung bình bằng tổng các số liệu chia cho số số liệu:"
                "\\\\\n"
                r"$\overline{x} = \dfrac{%s}{%d} = \dfrac{%s}{%d} = %s$."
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
        debai = (r"Cho mẫu số liệu sau:"
                 "\\\\\n" + r"\begin{center}" + _bang(X) + r"\end{center}" +
                 "\n" + r"Tính số trung bình của mẫu số liệu.")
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
        debai = (r"Cho mẫu số liệu sau:"
                 "\\\\\n" + r"\begin{center}" + _bang(Y) + r"\end{center}" +
                 "\n" + r"Trung vị của mẫu số liệu trên bằng bao nhiêu?")
        Z = sorted(Y)
        n = len(Z)
        if n % 2 == 1:
            cach = (r"Mẫu có $%d$ số liệu ($%d$ là số lẻ) nên trung vị là số "
                    r"liệu đứng \textbf{chính giữa}, tức số thứ $%d$: $%s$."
                    % (n, n, n // 2 + 1, _xx5(tv)))
        else:
            cach = (r"Mẫu có $%d$ số liệu ($%d$ là số chẵn) nên trung vị là "
                    r"số trung bình của hai số liệu đứng giữa, tức số thứ "
                    r"$%d$ và thứ $%d$:"
                    "\\\\\n"
                    r"$M_e = \dfrac{%s + %s}{2} = %s$."
                    % (n, n, n // 2, n // 2 + 1,
                       _xx5(Z[n // 2 - 1]), _xx5(Z[n // 2]), _xx5(tv)))
        giai = (r"\textbf{Bước 1.} Sắp xếp mẫu số liệu theo thứ tự không "
                r"giảm:"
                "\\\\\n" + _bang(Z) +
                "\\\\\n"
                r"\textbf{Bước 2.} " + cach)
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
        debai = (r"Cho mẫu số liệu sau:"
                 "\\\\\n" + r"\begin{center}" + _bang(Y) + r"\end{center}" +
                 "\n" + r"Tìm trung vị của mẫu số liệu.")
        giai = (r"Sắp xếp theo thứ tự không giảm:"
                "\\\\\n" + _bang(Z) +
                "\\\\\n"
                r"Mẫu có $%d$ số liệu nên trung vị $M_e = %s$."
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
            chia = (r"Mẫu có $%d$ số liệu (lẻ) nên $Q_2 = %s$ là số đứng "
                    r"giữa; nửa bên trái gồm $%d$ số liệu đầu, nửa bên phải "
                    r"gồm $%d$ số liệu cuối - \textbf{không} tính $Q_2$ vào "
                    r"hai nửa." % (n, _xx5(q2), n // 2, n // 2))
        else:
            chia = (r"Mẫu có $%d$ số liệu (chẵn) nên $Q_2$ là số trung bình "
                    r"của hai số giữa: $Q_2 = %s$; nửa bên trái gồm $%d$ số "
                    r"liệu đầu, nửa bên phải gồm $%d$ số liệu cuối."
                    % (n, _xx5(q2), n // 2, n // 2))
        debai = (r"Cho mẫu số liệu đã sắp xếp theo thứ tự không giảm:"
                 "\\\\\n" + r"\begin{center}" + _bang(Z) + r"\end{center}" +
                 "\n" + r"Ba tứ phân vị của mẫu số liệu trên là")
        giai = (chia +
                "\\\\\n"
                r"$Q_1$ là trung vị của nửa bên trái: $Q_1 = %s$."
                % _xx5(q1) +
                "\\\\\n"
                r"$Q_3$ là trung vị của nửa bên phải: $Q_3 = %s$."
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
        nua = "bên trái" if thu == 1 else "bên phải"
        debai = (r"Cho mẫu số liệu đã sắp xếp theo thứ tự không giảm:"
                 "\\\\\n" + r"\begin{center}" + _bang(Z) + r"\end{center}" +
                 "\n" + r"Tìm tứ phân vị thứ %s $Q_{%d}$ của mẫu số liệu."
                 % ("nhất" if thu == 1 else "ba", thu))
        giai = (r"Trước hết $Q_2$ là trung vị của cả mẫu: $Q_2 = %s$."
                % _xx5(q2) +
                "\\\\\n"
                r"$Q_{%d}$ là trung vị của nửa %s (mẫu có $%d$ số liệu%s)."
                % (thu, nua, len(Z),
                   ", số đứng giữa không thuộc nửa nào" if len(Z) % 2 else "") +
                "\\\\\n"
                r"Vậy $Q_{%d} = %s$." % (thu, _xx5(kq)))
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
        debai = (r"Cho mẫu số liệu sau:"
                 "\\\\\n" + r"\begin{center}" + _bang(Z) + r"\end{center}" +
                 "\n" + r"Mốt của mẫu số liệu trên bằng bao nhiêu?")
        giai = (r"Mốt là giá trị \textbf{xuất hiện nhiều lần nhất} trong mẫu "
                r"số liệu."
                "\\\\\n"
                r"Đếm số lần xuất hiện: giá trị $%s$ xuất hiện $%d$ lần, các "
                r"giá trị khác đều chỉ xuất hiện $1$ lần."
                % (_xx5(mot), dem) +
                "\\\\\n"
                r"Vậy mốt của mẫu là $M_o = %s$. Chú ý mốt là \textbf{giá "
                r"trị}, không phải số lần xuất hiện." % _xx5(mot))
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
        debai = (r"Cho mẫu số liệu sau:"
                 "\\\\\n" + r"\begin{center}" + _bang(Z) + r"\end{center}" +
                 "\n" + r"Tìm mốt của mẫu số liệu.")
        giai = (r"Giá trị $%s$ xuất hiện $%d$ lần, nhiều hơn mọi giá trị "
                r"khác. Vậy $M_o = %s$." % (_xx5(mot), dem, _xx5(mot)))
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
        (r"Thu nhập của $10$ nhân viên trong một công ty, trong đó có một "
         r"người là giám đốc với thu nhập cao vượt trội",
         r"Trung vị",
         r"Số trung bình bị một giá trị quá lớn kéo lên rất cao nên không "
         r"còn đại diện cho mức thu nhập chung; trung vị thì không bị ảnh "
         r"hưởng bởi giá trị bất thường."),
        (r"Cỡ giày mà một cửa hàng bán được nhiều nhất trong tháng",
         r"Mốt",
         r"Cửa hàng cần biết cỡ giày nào bán chạy nhất để nhập hàng, tức là "
         r"giá trị xuất hiện nhiều lần nhất - đó chính là mốt."),
        (r"Điểm trung bình môn Toán của một lớp mà điểm các bạn khá đồng đều",
         r"Số trung bình",
         r"Khi số liệu không có giá trị bất thường và khá đồng đều thì số "
         r"trung bình đại diện tốt nhất, lại dùng hết mọi số liệu."),
    ]
    LUA_CHON = ["Số trung bình", "Trung vị", "Mốt", "Khoảng biến thiên"]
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
        debai = (r"%s. Số đặc trưng nào sau đây \textbf{đại diện tốt nhất} "
                 r"cho mẫu số liệu trong tình huống này?" % mo_ta)
        giai = (ly_do +
                "\\\\\n"
                r"Khoảng biến thiên đo \textbf{độ phân tán}, không phải xu "
                r"thế trung tâm, nên không dùng để đại diện cho mẫu.")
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
        dung = r"Trung vị, vì không bị ảnh hưởng bởi giá trị quá lớn"
        nhieu = [_ml(1, r"Số trung bình, vì dùng hết mọi số liệu của mẫu"),
                 _ml(2, r"Mốt, vì là giá trị xuất hiện nhiều lần nhất trong mẫu"),
                 _ml(3, r"Khoảng biến thiên, vì cho biết mẫu trải rộng bao nhiêu")]
        debai = (r"Số tiền (đơn vị: triệu đồng) mà $9$ hộ gia đình trong một "
                 r"khu phố đóng góp cho quỹ từ thiện được ghi lại:"
                 "\\\\\n" + r"\begin{center}" + _bang(Z) + r"\end{center}" +
                 "\n" +
                 r"Nên dùng số đặc trưng nào để đại diện cho mức đóng góp "
                 r"của khu phố này, và vì sao?")
        giai = (r"Số trung bình: $\overline{x} = \dfrac{%s}{9} = %s$ (triệu "
                r"đồng)." % (_xx5(sum(Z)), _xx5(tb)) +
                "\\\\\n"
                r"Trung vị: sắp xếp rồi lấy số đứng giữa, được $M_e = %s$ "
                r"(triệu đồng)." % _xx5(tv) +
                "\\\\\n"
                r"Có tới $8$ trên $9$ hộ đóng góp không quá $%s$ triệu, "
                r"nhưng một hộ đóng $%s$ triệu đã kéo số trung bình lên "
                r"$%s$ - cao hơn hẳn mức đóng góp của đa số."
                % (_xx5(max(Z[:-1])), _xx5(max(Z)), _xx5(tb)) +
                "\\\\\n"
                r"Vậy \textbf{trung vị} đại diện tốt hơn, vì trung vị không "
                r"bị giá trị bất thường làm lệch.")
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
        hon = "An" if tbA > tbB else "Bình"

        debai = (r"Điểm kiểm tra môn Toán trong $6$ lần của hai bạn An và "
                 r"Bình được ghi lại:"
                 "\\\\\n"
                 r"An: \quad " + _bang(A) +
                 "\\\\\n"
                 r"Bình: \quad " + _bang(B))

        hoi_a = r"Tính số trung bình điểm của mỗi bạn."
        giai_a = (r"An: $\overline{x}_A = \dfrac{%s}{6} = %s$."
                  % (_xx5(sum(A)), _xx5(tbA)) +
                  "\\\\\n"
                  r"Bình: $\overline{x}_B = \dfrac{%s}{6} = %s$."
                  % (_xx5(sum(B)), _xx5(tbB)))

        hoi_b = r"Tìm trung vị điểm của mỗi bạn."
        giai_b = (r"An (đã sắp xếp): " + _bang(sorted(A)) +
                  r" nên $M_e = %s$." % _xx5(tvA) +
                  "\\\\\n"
                  r"Bình (đã sắp xếp): " + _bang(sorted(B)) +
                  r" nên $M_e = %s$." % _xx5(tvB))

        hoi_c = r"Theo em, bạn nào học tốt hơn? Giải thích."
        giai_c = (r"Bạn %s có cả số trung bình lẫn trung vị cao hơn nên "
                  r"nhìn chung học tốt hơn." % hon +
                  "\\\\\n"
                  r"Lưu ý: chỉ so số trung bình thôi thì chưa đủ chắc, vì "
                  r"số trung bình dễ bị một điểm quá cao hoặc quá thấp làm "
                  r"lệch. Khi cả hai số đặc trưng cùng nghiêng về một bạn "
                  r"thì kết luận mới vững.")

        ds_abcd = [(hoi_a, r"\overline{x}_A = %s,\ \overline{x}_B = %s"
                    % (_xx5(tbA), _xx5(tbB)), giai_a),
                   (hoi_b, r"M_e(A) = %s,\ M_e(B) = %s"
                    % (_xx5(tvA), _xx5(tvB)), giai_b),
                   (hoi_c, r"\text{Bạn %s}" % hon, giai_c)]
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
    Trên hộp luôn ghi kí hiệu Q_1, Q_2, Q_3 (cô Lan 24/12/2026); hai vạch sát nhau thì Q_2 đặt cao hơn một nấc.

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
    sat = 12.0 * min(q2 - q1, q3 - q2) / (hi - lo) < 0.55
    for i, v in enumerate((q1, q2, q3), 1):
        ra.append(r"\node[above] at (%s,%s) {\footnotesize $Q_%d$};" % (X(v), "1.85" if i == 2 and sat else "1.5", i))
    for v in Z if cham else ():
        ra.append(r"\fill (%s,0) circle[radius=2.2pt];" % X(v))
    ra.append(r"\end{tikzpicture}")
    return "\n".join(ra)


def _c5_giai_bat_thuong(mo, doi, q1, q3, duoi, tren, ngoai):
    """Lời giải: tính hai ngưỡng rồi liệt kê, đếm giá trị bất thường."""
    ben = [r"$%d < %s$" % (x, _xx5(duoi)) for x in ngoai if x < duoi]
    ben += [r"$%d > %s$" % (x, _xx5(tren)) for x in ngoai if x > tren]
    return (mo + r" $Q_1 = %d$, $Q_3 = %d$ nên $\Delta_Q = %d - %d = %d$." % (q1, q3, q3, q1, q3 - q1) +
            "\\\\\n" +
            r"Giá trị bất thường là giá trị nhỏ hơn $Q_1 - 1{,}5\Delta_Q = %s$ hoặc lớn hơn $Q_3 + 1{,}5\Delta_Q = %s$." % (_xx5(duoi), _xx5(tren)) +
            "\\\\\n" + doi + r", các giá trị thoả mãn là: %s." % "; ".join(ben) +
            "\\\\\n" +
            r"Vậy mẫu số liệu có $%d$ giá trị bất thường." % len(ngoai))


def _c5_dem_bat_thuong(socau, dang):
    """Khung chung của VD078_MC_A_01 và VD078_SA_A_01: đếm giá trị bất thường trên biểu đồ hộp."""
    cau, gt = "", []
    while len(gt) < socau:
        bo = _c5_mau_hop()
        if bo[0] in gt:
            continue
        gt.append(bo[0])
        Z, q1, q2, q3, duoi, tren, ngoai = bo
        debai = (r"Hình dưới đây vẽ phần hộp (chưa vẽ hai râu) của biểu đồ hộp cho một mẫu gồm $%d$ số liệu, mỗi chấm tròn trên trục số biểu diễn một số liệu của mẫu." % len(Z) +
                 "\n" + r"\begin{center}" + "\n" + _c5_hinh_hop_diem(Z, q1, q2, q3) + "\n" + r"\end{center}" + "\n" +
                 r"Mẫu số liệu trên có bao nhiêu giá trị bất thường (giá trị ngoại lệ)?")
        giai = _c5_giai_bat_thuong(r"Hai cạnh của hộp cho", r"Đối chiếu với các chấm tròn trên trục số", q1, q3, duoi, tren, ngoai)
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
        (r"Trong môn Địa lí, người ta dùng số trung bình để mô tả lượng mưa "
         r"trung bình năm của một vùng",
         r"lượng mưa mỗi năm một khác, số trung bình cho biết mức chung của "
         r"cả giai đoạn"),
        (r"Trong môn Sinh học, người ta dùng độ lệch chuẩn để so sánh mức độ "
         r"đồng đều về chiều cao của hai giống cây",
         r"độ lệch chuẩn đo độ phân tán: giống nào có độ lệch chuẩn nhỏ hơn "
         r"thì chiều cao đồng đều hơn"),
        (r"Trong sản xuất, người ta theo dõi độ lệch chuẩn khối lượng sản "
         r"phẩm để đánh giá độ ổn định của dây chuyền",
         r"dây chuyền ổn định thì khối lượng các sản phẩm ít chênh lệch, tức "
         r"độ lệch chuẩn nhỏ"),
    ]
    # SUA 29/09/2026 (co Lan bao loi): cau dan hoi ve UNG DUNG thong ke
    # trong mon hoc khac va thuc tien, nhung 4 phuong an nhieu cu lai la
    # cau LI THUYET thuan ("Phuong sai co the am"...) -> chi mot phuong an
    # noi ve ung dung, hoc sinh loai tru la ra dap an. Nay moi phuong an
    # nhieu cung la mot tinh huong ung dung, nhung dung SAI so dac trung
    # hoac hieu SAI y nghia cua no. Moi cau sai kem ly do de loi giai giai
    # thich dung ba phuong an nhieu xuat hien trong cau.
    SAI = [
        (_ml(1, r"Trong sản xuất, dây chuyền có độ lệch chuẩn khối lượng sản phẩm "
         r"càng lớn thì hoạt động càng ổn định"),
         r"độ lệch chuẩn lớn nghĩa là khối lượng các sản phẩm chênh lệch "
         r"nhiều, dây chuyền kém ổn định"),
        (_ml(2, r"Trong môn Sinh học, muốn biết giống cây nào có chiều cao đồng đều "
         r"hơn thì chỉ cần so sánh chiều cao trung bình của hai giống"),
         r"số trung bình chỉ cho biết mức chung; muốn so sánh độ đồng đều "
         r"phải dùng số đo độ phân tán như phương sai, độ lệch chuẩn"),
        (_ml(3, r"Trong môn Địa lí, khoảng biến thiên của nhiệt độ các tháng trong "
         r"năm cho biết nhiệt độ trung bình năm của một địa phương"),
         r"khoảng biến thiên $R = x_{\max} - x_{\min}$ chỉ đo độ chênh lệch "
         r"giữa tháng nóng nhất và tháng lạnh nhất, không phải mức trung bình"),
        (_ml(1, r"Khi so sánh hai vận động viên bắn súng có cùng điểm trung bình, "
         r"người có phương sai điểm số lớn hơn là người bắn ổn định hơn"),
         r"phương sai lớn nghĩa là điểm số phân tán nhiều, người đó bắn "
         r"kém ổn định hơn"),
        (_ml(4, r"Khi khảo sát thu nhập ở một khu phố có vài hộ thu nhập rất cao, "
         r"số trung bình luôn phản ánh mức thu nhập phổ biến tốt hơn trung vị"),
         r"số trung bình bị kéo lên bởi các giá trị ngoại lệ, lúc này trung "
         r"vị phản ánh mức phổ biến tốt hơn"),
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
        debai = (r"Khẳng định nào sau đây về ứng dụng của thống kê trong "
                 r"thực tiễn và trong các môn học khác là \textbf{đúng}?")
        giai = (r"``%s'' là đúng, vì %s." % (mo_ta, ly_do) +
                "\\\\\n"
                r"Các khẳng định còn lại đều sai:" +
                "".join("\\\\\n" + r"- ``%s'': sai, vì %s." % (t, ld)
                        for t, ld in ba_sai))
        cauTN += _MC_khong_cham(debai, "%s." % mo_ta,
                                   ["%s." % t for t, _ in ba_sai],
                                   giai, 0, 0, dang)
    return cauTN



# CLAUDE THEM 29/09/2026 - kho cau cho cac bien the 02, 03 cua NB085.
_UD_DUNG = [
    (_ml(98, r"Trong môn Địa lí, người ta dùng số trung bình để mô tả lượng mưa "
     r"trung bình năm của một vùng"),
     r"lượng mưa mỗi năm một khác, số trung bình cho biết mức chung"),
    (_ml(98, r"Trong môn Sinh học, người ta dùng độ lệch chuẩn để so sánh mức độ "
     r"đồng đều về chiều cao của hai giống cây"),
     r"độ lệch chuẩn đo độ phân tán của số liệu"),
    (_ml(98, r"Trong sản xuất, người ta theo dõi độ lệch chuẩn khối lượng sản phẩm "
     r"để đánh giá độ ổn định của dây chuyền"),
     r"khối lượng càng ít chênh lệch thì dây chuyền càng ổn định"),
    (_ml(98, r"Trong môn Vật lí, người ta đo một đại lượng nhiều lần rồi lấy giá trị "
     r"trung bình để giảm sai số của phép đo"),
     r"các lần đo lệch lên, lệch xuống bù trừ cho nhau"),
    (_ml(98, r"Trong y tế, người ta thống kê số ca bệnh theo từng tuần để kịp thời "
     r"phát hiện dấu hiệu bùng phát dịch"),
     r"số liệu theo thời gian cho thấy xu hướng tăng bất thường"),
    (_ml(98, r"Một cửa hàng thống kê số áo bán được theo từng cỡ và dựa vào mốt để "
     r"quyết định nhập thêm cỡ nào"),
     r"mốt là cỡ áo bán được nhiều nhất"),
    (_ml(98, r"Để so sánh kết quả học tập của hai lớp, người ta dùng cả điểm trung "
     r"bình và độ lệch chuẩn của điểm số"),
     r"điểm trung bình cho mức chung, độ lệch chuẩn cho độ đồng đều"),
]
_UD_SAI = [
    (r"Trong sản xuất, dây chuyền có độ lệch chuẩn khối lượng sản phẩm "
     r"càng lớn thì hoạt động càng ổn định",
     r"độ lệch chuẩn lớn nghĩa là khối lượng chênh lệch nhiều, dây chuyền "
     r"kém ổn định"),
    (r"Trong môn Sinh học, muốn biết giống cây nào có chiều cao đồng đều "
     r"hơn thì chỉ cần so sánh chiều cao trung bình của hai giống",
     r"số trung bình chỉ cho mức chung; độ đồng đều phải xét phương sai, độ "
     r"lệch chuẩn"),
    (r"Trong môn Địa lí, khoảng biến thiên của nhiệt độ các tháng trong năm "
     r"cho biết nhiệt độ trung bình năm của một địa phương",
     r"khoảng biến thiên chỉ đo độ chênh lệch giữa tháng nóng nhất và tháng "
     r"lạnh nhất"),
    (r"Trong môn Vật lí, đo một đại lượng càng nhiều lần thì giá trị trung "
     r"bình của các lần đo càng kém tin cậy",
     r"đo nhiều lần rồi lấy trung bình giúp giảm sai số ngẫu nhiên"),
    (r"Khi so sánh hai vận động viên bắn súng có cùng điểm trung bình, người "
     r"có phương sai điểm số lớn hơn là người bắn ổn định hơn",
     r"phương sai lớn nghĩa là điểm số phân tán nhiều, bắn kém ổn định hơn"),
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
        debai = (r"Khẳng định nào sau đây về ứng dụng của thống kê trong thực "
                 r"tiễn và trong các môn học khác là \textbf{sai}?")
        giai = (r"``%s'' là sai, vì %s." % (sai, ly_do) +
                "".join("\\\\\n" + r"- ``%s'': đúng, vì %s." % (t, ld)
                        for t, ld in ba_dung))
        cauTN += _MC_khong_cham(debai, "%s." % sai,
                                   ["%s." % t for t, _ in ba_dung], giai, 0, 0, dang)
    return cauTN


_TH_CO_THONG_KE = [
    (r"Một trạm khí tượng ghi nhiệt độ lúc 12 giờ trưa của cả 30 ngày trong "
     r"tháng để biết nhiệt độ trung bình của tháng đó",
     r"phải thu thập 30 số liệu rồi tính số trung bình"),
    (r"Lớp trưởng hỏi thời gian tự học mỗi ngày của từng bạn trong lớp rồi "
     r"lập bảng tần số",
     r"thu thập số liệu của nhiều bạn và trình bày thành bảng tần số"),
    (r"Một cửa hàng ghi lại số đôi giày bán được theo từng cỡ trong tháng "
     r"để quyết định nhập thêm cỡ nào",
     r"thu thập số liệu bán hàng rồi tìm cỡ bán chạy nhất (mốt)"),
    (r"Trong giờ Vật lí, một nhóm học sinh đo chu kì dao động của con lắc 5 "
     r"lần rồi lấy giá trị trung bình",
     r"xử lí 5 số liệu đo được bằng số trung bình"),
    (r"Một bác sĩ ghi huyết áp của bệnh nhân mỗi sáng trong hai tuần để xem "
     r"huyết áp dao động nhiều hay ít",
     r"thu thập nhiều số liệu rồi xét độ phân tán của chúng"),
]
_TH_KHONG_THONG_KE = [
    # Viet dai tuong duong phuong an dung de hoc sinh khong doan theo do dai
    _ml(6, r"Một bác nông dân tính diện tích mảnh vườn hình chữ nhật dài $20$ m, "
    r"rộng $12$ m để biết cần mua bao nhiêu phân bón"),
    _ml(6, r"Một tài xế tính quãng đường ô tô đi được trong $2$ giờ khi chạy với "
    r"vận tốc không đổi $50$ km/h"),
    _ml(6, r"Trong giờ Toán, một học sinh giải phương trình $2x - 6 = 0$ để tìm "
    r"chiều dài còn thiếu của một đoạn dây"),
    _ml(6, r"Một kĩ sư tính số đo góc còn lại của một khung tam giác khi đã biết "
    r"số đo của hai góc kia"),
    _ml(6, r"Một người thợ tính chu vi của một nắp bể hình tròn bán kính $3$ dm để "
    r"cắt gioăng cao su vừa khít"),
    _ml(6, r"Trong giờ Hoá học, một học sinh tính khối lượng mol của phân tử nước "
    r"từ khối lượng mol của hiđro và oxi"),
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
        debai = (r"Tình huống nào sau đây cần dùng đến kiến thức thống kê (thu "
                 r"thập, xử lí số liệu)?")
        giai = (r"``%s'': cần dùng thống kê, vì %s." % (co, ly_do) +
                "\\\\\n"
                r"Ba tình huống còn lại chỉ là một phép tính theo công thức "
                r"(hoặc giải phương trình) với số liệu cho sẵn, không cần thu "
                r"thập hay xử lí một mẫu số liệu.")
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
        debai = (r"Cho mẫu số liệu sau:"
                 "\\\\\n" + r"\begin{center}" + _bang(Z) + r"\end{center}" +
                 "\n" + r"Khoảng biến thiên của mẫu số liệu bằng bao nhiêu?")
        giai = (r"Khoảng biến thiên bằng giá trị lớn nhất trừ giá trị nhỏ "
                r"nhất:"
                "\\\\\n"
                r"$R = x_{\max} - x_{\min} = %s - %s = %s$."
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
        debai = (r"Cho mẫu số liệu sau:"
                 "\\\\\n" + r"\begin{center}" + _bang(Z) + r"\end{center}" +
                 "\n" + r"Tính khoảng biến thiên của mẫu số liệu.")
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
        debai = (r"Cho mẫu số liệu đã sắp xếp theo thứ tự không giảm:"
                 "\\\\\n" + r"\begin{center}" + _bang(Z) + r"\end{center}" +
                 "\n" + r"Khoảng tứ phân vị của mẫu bằng bao nhiêu?")
        giai = (r"Trước hết tìm ba tứ phân vị: $Q_1 = %s$, $Q_2 = %s$, "
                r"$Q_3 = %s$." % (_xx5(q1), _xx5(q2), _xx5(q3)) +
                "\\\\\n"
                r"Khoảng tứ phân vị "
                r"$\Delta_Q = Q_3 - Q_1 = %s - %s = %s$."
                % (_xx5(q3), _xx5(q1), _xx5(delta)) +
                "\\\\\n"
                r"Khác với khoảng biến thiên, $\Delta_Q$ chỉ đo độ trải của "
                r"$50\%$ số liệu ở giữa nên \textbf{không} bị giá trị ngoại "
                r"lệ làm lệch.")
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
        debai = (r"Cho mẫu số liệu đã sắp xếp theo thứ tự không giảm:"
                 "\\\\\n" + r"\begin{center}" + _bang(Z) + r"\end{center}" +
                 "\n" + r"Tính khoảng tứ phân vị của mẫu số liệu.")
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
        debai = (r"Cho mẫu số liệu sau:"
                 "\\\\\n" + r"\begin{center}" + _bang(Z) + r"\end{center}" +
                 "\n" + r"Phương sai của mẫu số liệu bằng bao nhiêu?")
        giai = (r"\textbf{Bước 1.} Số trung bình: "
                r"$\overline{x} = \dfrac{%s}{%d} = %s$."
                % (_xx5(sum(Z)), n, _xx5(tb)) +
                "\\\\\n"
                r"\textbf{Bước 2.} Tổng các bình phương độ lệch:"
                "\\\\\n"
                r"$%s = %s$." % (_bang_tinh_phuong_sai(Z), _xx5(tong_bp)) +
                "\\\\\n"
                r"\textbf{Bước 3.} Phương sai "
                r"$s^2 = \dfrac{%s}{%d} = %s$."
                % (_xx5(tong_bp), n, _xx5(ps)) +
                "\\\\\n"
                r"Chú ý chương trình lớp 10 chia cho $n$ (số số liệu), "
                r"không chia cho $n-1$.")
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
        debai = (r"Cho mẫu số liệu sau:"
                 "\\\\\n" + r"\begin{center}" + _bang(Z) + r"\end{center}" +
                 "\n" + r"Tính phương sai của mẫu số liệu.")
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
        debai = (r"Cho mẫu số liệu sau:"
                 "\\\\\n" + r"\begin{center}" + _bang(Z) + r"\end{center}" +
                 "\n" + r"Độ lệch chuẩn của mẫu số liệu bằng bao nhiêu?")
        giai = (r"Phương sai: $s^2 = \dfrac{1}{%d}\left[%s\right] = %s$."
                % (n, _bang_tinh_phuong_sai(Z), _xx5(ps)) +
                "\\\\\n"
                r"Độ lệch chuẩn là căn bậc hai của phương sai:"
                "\\\\\n"
                r"$s = \sqrt{%s} = %s$." % (_xx5(ps), _xx5(s)) +
                "\\\\\n"
                r"Độ lệch chuẩn có \textbf{cùng đơn vị} với số liệu nên dễ "
                r"so sánh hơn phương sai.")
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
        debai = (r"Cho mẫu số liệu sau:"
                 "\\\\\n" + r"\begin{center}" + _bang(Z) + r"\end{center}" +
                 "\n" + r"Tính độ lệch chuẩn của mẫu số liệu.")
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
        (r"Hai xạ thủ có điểm trung bình bằng nhau; xạ thủ nào có độ lệch "
         r"chuẩn nhỏ hơn thì bắn \textbf{ổn định} hơn",
         r"độ lệch chuẩn nhỏ nghĩa là các điểm số ít chênh lệch quanh giá "
         r"trị trung bình"),
        (r"Khoảng tứ phân vị \textbf{ít bị ảnh hưởng} bởi giá trị ngoại lệ "
         r"hơn khoảng biến thiên",
         r"khoảng biến thiên chỉ dùng giá trị lớn nhất và nhỏ nhất nên một "
         r"giá trị bất thường là làm nó đổi hẳn, còn khoảng tứ phân vị chỉ "
         r"đo độ trải của $50\%$ số liệu ở giữa"),
        (r"Phương sai và độ lệch chuẩn \textbf{luôn không âm}",
         r"cả hai đều được tính từ tổng các bình phương nên không thể âm"),
    ]
    SAI = [
        _ml(1, r"Độ lệch chuẩn càng lớn thì mẫu số liệu càng đồng đều"),
        _ml(9, r"Khoảng biến thiên luôn nhỏ hơn khoảng tứ phân vị"),
        _ml(10, r"Phương sai có cùng đơn vị đo với số liệu ban đầu"),
        _ml(7, r"Hai mẫu có cùng số trung bình thì chắc chắn có cùng độ lệch chuẩn"),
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
        debai = (r"Khẳng định nào sau đây về các số đặc trưng đo độ phân tán "
                 r"là \textbf{đúng}?")
        giai = (r"``%s'' đúng, vì %s." % (mo_ta, ly_do) +
                "\\\\\n"
                r"Các khẳng định còn lại đều sai. Chú ý: phương sai có đơn "
                r"vị là \textbf{bình phương} đơn vị số liệu, chỉ có độ lệch "
                r"chuẩn mới cùng đơn vị với số liệu; và hai mẫu cùng số "
                r"trung bình vẫn có thể phân tán rất khác nhau.")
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
        on_dinh = "An" if sa < sb else "Bình"
        # Co Lan 22/12/2026: 4 phuong an cung mot khuon, dai nhu nhau (2 ban x
        # nho/lon), khong nhac diem trung binh - tranh lo dap an vi cau dai.
        kia = "Bình" if on_dinh == "An" else "An"
        vi_nho = r"Bạn %s bắn ổn định hơn, vì có độ lệch chuẩn nhỏ hơn"
        vi_lon = r"Bạn %s bắn ổn định hơn, vì có độ lệch chuẩn lớn hơn"
        dung = vi_nho % on_dinh
        nhieu = [_ml(1, vi_lon % kia), _ml(2, vi_nho % kia), _ml(3, vi_lon % on_dinh)]
        debai = (r"Điểm bắn trong $%d$ lần của hai xạ thủ An và Bình được "
                 r"ghi lại:" % len(A) +
                 "\\\\\n" + r"An: \quad " + _bang(A) +
                 "\\\\\n" + r"Bình: \quad " + _bang(B) +
                 "\\\\\n" +
                 r"Ai bắn \textbf{ổn định} hơn và vì sao?")
        giai = (r"Số trung bình: An $= %s$, Bình $= %s$ - \textbf{bằng "
                r"nhau}, nên chưa phân biệt được."
                % (_xx5(tb), _xx5(_so_trung_binh(B))) +
                "\\\\\n"
                r"Độ lệch chuẩn: An $s_A = %s$, Bình $s_B = %s$."
                % (_xx5(sa), _xx5(sb)) +
                "\\\\\n"
                r"Độ lệch chuẩn đo mức chênh lệch của các số liệu quanh số "
                r"trung bình, nên độ lệch chuẩn càng \textbf{nhỏ} thì càng "
                r"ổn định."
                "\\\\\n"
                r"Vậy bạn %s bắn ổn định hơn." % on_dinh)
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
        on_dinh = "dây chuyền I" if sa < sb else "dây chuyền II"

        debai = (r"Khối lượng (đơn vị: gam) của $%d$ sản phẩm lấy ngẫu "
                 r"nhiên từ mỗi dây chuyền được ghi lại:" % n +
                 "\\\\\n" + r"Dây chuyền I: \quad " + _bang(A) +
                 "\\\\\n" + r"Dây chuyền II: \quad " + _bang(B))

        hoi_a = r"Tính số trung bình khối lượng sản phẩm của mỗi dây chuyền."
        giai_a = (r"Dây chuyền I: $\overline{x}_1 = \dfrac{%s}{%d} = %s$ (g)."
                  % (_xx5(sum(A)), n, _xx5(tb)) +
                  "\\\\\n"
                  r"Dây chuyền II: $\overline{x}_2 = \dfrac{%s}{%d} = %s$ (g)."
                  % (_xx5(sum(B)), n, _xx5(_so_trung_binh(B))) +
                  "\\\\\n"
                  r"Hai dây chuyền có khối lượng trung bình \textbf{bằng "
                  r"nhau}.")

        hoi_b = r"Tính phương sai và độ lệch chuẩn của mỗi dây chuyền."
        giai_b = (r"Dây chuyền I: $s_1^2 = \dfrac{1}{%d}\left[%s\right] "
                  r"= %s$, nên $s_1 = \sqrt{%s} = %s$ (g)."
                  % (n, _bang_tinh_phuong_sai(A), _xx5(psA), _xx5(psA),
                     _xx5(sa)) +
                  "\\\\\n"
                  r"Dây chuyền II: $s_2^2 = \dfrac{1}{%d}\left[%s\right] "
                  r"= %s$, nên $s_2 = \sqrt{%s} = %s$ (g)."
                  % (n, _bang_tinh_phuong_sai(B), _xx5(psB), _xx5(psB),
                     _xx5(sb)))

        hoi_c = (r"Dây chuyền nào sản xuất \textbf{ổn định} hơn? Giải thích.")
        giai_c = (r"Hai dây chuyền có cùng khối lượng trung bình nên phải "
                  r"nhìn vào độ phân tán."
                  "\\\\\n"
                  r"$s_1 = %s$ và $s_2 = %s$, mà độ lệch chuẩn càng nhỏ thì "
                  r"khối lượng các sản phẩm càng ít chênh lệch quanh giá "
                  r"trị trung bình." % (_xx5(sa), _xx5(sb)) +
                  "\\\\\n"
                  r"Vậy %s sản xuất ổn định hơn." % on_dinh)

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
    (r"Thời gian tự học mỗi ngày (đơn vị: giờ) của $%d$ học sinh được cho trong bảng tần số sau:",
     r"Thời gian (giờ)", (1, 2), (20, 25, 30, 40)),
    (r"Quãng đường đi bộ mỗi ngày (đơn vị: km) của $%d$ người được cho trong bảng tần số sau:",
     r"Quãng đường (km)", (2, 3), (20, 25, 30, 40)),
    (r"Thời gian chờ xe buýt (đơn vị: phút) của $%d$ hành khách được cho trong bảng tần số sau:",
     r"Thời gian (phút)", (3, 4, 5, 6), (20, 25, 40, 50)),
]
_TF5_BOI_CANH_B = [
    (r"Khối lượng (đơn vị: kg) của $%d$ quả dưa hấu được cho trong bảng tần số sau:",
     r"Khối lượng (kg)", (2, 3), (20, 25, 30, 40)),
    (r"Chiều dài (đơn vị: cm) của $%d$ con cá giống được cho trong bảng tần số sau:",
     r"Chiều dài (cm)", (5, 6, 7, 8), (20, 25, 40, 50)),
    (r"Thời gian giải một bài toán (đơn vị: phút) của $%d$ học sinh được cho trong bảng tần số sau:",
     r"Thời gian (phút)", (4, 5, 6, 7), (20, 25, 30, 40)),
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
            r"Tần số" + " & " + " & ".join("$%d$" % m for m in d["ms"]) +
            r" \\ \hline\end{tabular}\end{center}")


def _tf5_y(dung, sai):
    """Trộn số phát biểu đúng BẰNG số phát biểu sai để ý ấy đúng/sai ngang nhau."""
    co = {t for t, _ in dung}
    sai = list({t: (t, g) for t, g in sai if t not in co}.values())  # bỏ phát biểu trùng
    m = min(len(dung), len(sai))
    return ([(r"{\True %s}" % t, r"Đúng. " + g[:1].upper() + g[1:]) for t, g in random.sample(dung, m)] +
            [("{%s}" % t, r"Sai. Lời giải đúng: " + g) for t, g in random.sample(sai, m)])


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
    mot = r"Mốt của mẫu số liệu là $%d$"
    vt1 = r"Trung vị của mẫu số liệu là số liệu thứ $%d$ khi sắp xếp mẫu theo thứ tự không giảm"
    vt2 = r"Trung vị của mẫu số liệu là số trung bình của số liệu thứ $%d$ và thứ $%d$ khi sắp xếp mẫu theo thứ tự không giảm"
    ct = r"Số trung bình của mẫu số liệu được tính bởi $\overline{x} = \dfrac{%s}{%d}$"
    tu = r"%s của mẫu số liệu chính là trung vị của mẫu số liệu"
    co_ts = " + ".join(r"%d \cdot %d" % (m, x) for x, m in zip(d["xs"], d["ms"]))
    khong_ts = " + ".join("%d" % x for x in d["xs"])
    g_mot = r"giá trị $%d$ có tần số lớn nhất (bằng $%d$) nên mốt là $%d$." % (d["mot"], max(d["ms"]), d["mot"])
    g_ct = r"mỗi giá trị phải nhân với tần số của nó, rồi chia tổng cho cỡ mẫu $n = %d$." % n
    g_tu = r"tứ phân vị thứ hai $Q_2$ chính là trung vị; $Q_1$, $Q_3$ là trung vị của nửa dưới và nửa trên của mẫu."
    if n % 2 == 1:
        g_vt = r"$n = %d$ là số lẻ nên trung vị là số liệu đứng chính giữa, tức số liệu thứ $%d$." % (n, giua + 1)
        vt_dung, vt_sai = vt1 % (giua + 1), [vt1 % giua, vt2 % (giua, giua + 1)]
    else:
        g_vt = (r"$n = %d$ là số chẵn nên trung vị là số trung bình của hai số liệu đứng giữa, thứ $%d$ và thứ $%d$."
                % (n, giua, giua + 1))
        vt_dung, vt_sai = vt2 % (giua, giua + 1), [vt1 % giua, vt1 % (giua + 1)]
    dung = [(mot % d["mot"], g_mot), (vt_dung, g_vt), (ct % (co_ts, n), g_ct),
            (tu % r"Tứ phân vị thứ hai", g_tu)]
    sai = [(_ml(1, mot % max(d["ms"])), g_mot),
           (_ml(3, mot % (d["xs"][-1] if d["xs"][-1] != d["mot"] else d["xs"][0])), g_mot),
           (_ml(2, random.choice(vt_sai)), g_vt),
           (_ml(3, ct % (khong_ts, k)), g_ct), (_ml(5, ct % (co_ts, k)), g_ct),
           (_ml(5, tu % random.choice([r"Tứ phân vị thứ nhất", r"Tứ phân vị thứ ba"])), g_tu)]
    return _tf5_y(dung, sai)


def _tf5_b(d, g):
    """b) TH - bài 14: khoảng biến thiên, khoảng tứ phân vị; ghi nhầm giá trị lớn nhất thì số nào đổi."""
    R, dq = d["R"], d["dq"]
    bt = r"Khoảng biến thiên của mẫu số liệu là $%s$"
    tpv = r"Khoảng tứ phân vị của mẫu số liệu là $%s$"
    hon = r"Khoảng biến thiên lớn hơn khoảng tứ phân vị $%s$ đơn vị"
    g_bt = r"khoảng biến thiên là hiệu giữa giá trị lớn nhất và giá trị nhỏ nhất (không phải hiệu các tần số), " + g["R"] + "."
    g_tpv = r"sắp xếp mẫu theo thứ tự không giảm $x_1; x_2; \ldots; x_{%d}$, ta có " % d["n"] + g["dq"] + "."
    g_hon = g["R"] + "; " + g["dq"] + r". Vậy hiệu của chúng là $%s$." % _xx5(R - dq)
    dung = [(bt % _xx5(R), g_bt), (tpv % _xx5(dq), g_tpv), (hon % _xx5(R - dq), g_hon)]
    sai = [(_ml(5 if v != d["xs"][-1] else 2, bt % _xx5(v), True), g_bt) for v in sorted({max(d["ms"]) - min(d["ms"]), d["xs"][-1]}) if v != R]
    sai += [(_ml(3 if v in (d["q2"], d["q3"]) else 4, tpv % _xx5(v), True), g_tpv) for v in sorted({d["q2"], d["q3"], d["q2"] - d["q1"]}) if v > 0 and v != dq]
    sai += [(hon % _xx5(R - dq + 1), g_hon)]
    dn, sn = _tf5_ghi_nham(d, g)      # ý nghĩa: ghi nhầm giá trị lớn nhất (thêm 22/12/2026)
    return _tf5_y(dung + dn, sai + sn)


def _tf5_c13(d, g):
    """c) VD - bài 13: phải tính số trung bình, trung vị rồi mới so sánh, đếm."""
    tb, tv, n = d["tb"], d["q2"], d["n"]
    ss = r"Số trung bình của mẫu số liệu %s trung vị của mẫu số liệu"
    lon, nho, bang = r"lớn hơn", r"nhỏ hơn", r"bằng"
    lech = r"Số trung bình và trung vị của mẫu số liệu chênh lệch nhau $%s$ đơn vị"
    dem = r"Có đúng $%d$ số liệu trong mẫu lớn hơn số trung bình"
    c = sum(m for x, m in zip(d["xs"], d["ms"]) if x > tb)
    c0 = sum(1 for x in d["xs"] if x > tb)
    kt = _so_trung_binh(d["xs"])  # quên nhân tần số
    chung = g["tb"] + "; " + g["q2"]
    g_ss = chung + r". So sánh hai kết quả, số trung bình %s trung vị." % (lon if tb > tv else nho)
    g_lech = chung + r". Hai số chênh lệch nhau $%s$ đơn vị." % _xx5(abs(tb - tv))
    g_dem = g["tb"] + r". Cộng tần số của các giá trị lớn hơn $%s$ được $%d$ số liệu." % (_xx5(tb), c)
    dung = [(ss % (lon if tb > tv else nho), g_ss), (lech % _xx5(abs(tb - tv)), g_lech), (dem % c, g_dem)]
    sai = [(ss % (nho if tb > tv else lon), g_ss), (ss % bang, g_ss),
           (_ml(6, dem % (n - c)), g_dem), (_ml(3, dem % c0), g_dem)]
    sai += [(_ml(3, lech % _xx5(v), True), g_lech) for v in sorted({abs(kt - tv), abs(kt - tb)}) if v > 1e-9]
    return _tf5_y(dung, sai)


def _tf5_c14(d, g):
    """c) VD - bài 14: phương sai, độ lệch chuẩn, giá trị ngoại lệ, đếm quanh số trung bình."""
    xs, ms, tb, ps, s, n = d["xs"], d["ms"], d["tb"], d["ps"], d["s"], d["n"]
    tps = r"Phương sai của mẫu số liệu là $%s$"
    tdl = r"Độ lệch chuẩn của mẫu số liệu (làm tròn đến hàng phần trăm) là $%s$"
    tnl = r"Mẫu số liệu %s giá trị ngoại lệ"
    co, khong = r"có", r"không có"
    tdem = r"Có đúng $%d$ số liệu trong mẫu lớn hơn $\overline{x} - s$ và nhỏ hơn $\overline{x} + s$"
    c = sum(m for x, m in zip(xs, ms) if abs(x - tb) < s)
    c0 = sum(1 for x in xs if abs(x - tb) < s)
    duoi, tren = d["q1"] - 1.5 * d["dq"], d["q3"] + 1.5 * d["dq"]
    nl = [x for x in xs if x < duoi or x > tren]
    ps0 = _phuong_sai(xs)  # quên nhân tần số
    g_ps = g["tb"] + "; " + g["ps"] + "."
    g_dl = g["tb"] + "; " + g["ps"] + r" nên độ lệch chuẩn $s = \sqrt{%s} \approx %s$." % (_xx5(ps), _xx5(s))
    g_nl = (g["dq"] + r". Giá trị ngoại lệ là giá trị nhỏ hơn $Q_1 - 1{,}5\Delta_Q = %s$ hoặc lớn hơn $Q_3 + 1{,}5\Delta_Q = %s$, "
            % (_xx5(duoi, 3), _xx5(tren, 3)) +
            (r"ở đây có giá trị $%s$ thoả mãn." % "; ".join(str(x) for x in nl) if nl
             else r"ở đây không có giá trị nào thoả mãn."))
    g_dem = (g["tb"] + "; " + g["ps"] + r"; $s \approx %s$. Cộng tần số của các giá trị nằm giữa $%s$ và $%s$ được $%d$ số liệu."
             % (_xx5(s), _xx5(tb - s), _xx5(tb + s), c))
    dung = [(tps % _xx5(ps), g_ps), (tdl % _xx5(s), g_dl), (tnl % (co if nl else khong), g_nl), (tdem % c, g_dem)]
    sai = [(_ml(3, tps % _xx5(s)), g_ps), (_ml(5, tps % _xx5(ps0)), g_ps), (_ml(1, tdl % _xx5(ps)), g_dl), (_ml(5, tdl % _xx5(math.sqrt(ps0))), g_dl),
           (_ml(1, tnl % (khong if nl else co)), g_nl), (tdem % (n - c), g_dem), (_ml(5, tdem % c0), g_dem)]
    return _tf5_y(dung, sai)


def _tf5_d(d, g):
    """d) VDC - cộng, trừ, nhân, chia mọi giá trị: các số đặc trưng thay đổi thế nào."""
    tam = [(r"số trung bình", d["tb"]), (r"trung vị", d["q2"]), (r"mốt", d["mot"]),
           (r"tứ phân vị thứ nhất", d["q1"]), (r"tứ phân vị thứ ba", d["q3"])]
    tan = [(r"khoảng biến thiên", d["R"]), (r"khoảng tứ phân vị", d["dq"]), (r"độ lệch chuẩn", None)]
    ten_ps, ps = r"phương sai", d["ps"]
    tang, giam = r"%s tăng thêm $%s$ đơn vị", r"%s giảm đi $%s$ đơn vị"
    gap, chia, moi = r"%s tăng lên gấp $%s$ lần", r"%s giảm đi $%s$ lần", r"%s mới bằng $%s$"
    y_nguyen = r"%s không thay đổi"
    g_doi = r"mọi giá trị cùng %s $%d$ nên %s cũng %s $%d$ đơn vị, từ $%s$ thành $%s$."
    g_yen = r"cộng hay trừ cùng một số thì chênh lệch giữa các giá trị và các hiệu $x_i - \overline{x}$ giữ nguyên, nên %s không thay đổi."
    dung, sai = [], []

    kieu = random.choice(["cong", "tru", "nhan", "chia", "kep"])
    if kieu in ("cong", "tru"):
        c = random.randint(2, 9) if kieu == "cong" else random.randint(1, max(1, d["xs"][0] - 1))
        dau = 1 if kieu == "cong" else -1
        mo = (r"Nếu cộng thêm $%d$ vào mỗi giá trị của mẫu số liệu thì " if dau == 1
              else r"Nếu bớt đi $%d$ ở mỗi giá trị của mẫu số liệu thì ") % c
        doi = tang if dau == 1 else giam
        chu = r"tăng thêm" if dau == 1 else r"giảm đi"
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
        mo = (r"Nếu nhân mỗi giá trị của mẫu số liệu với $%d$ thì " if nhan
              else r"Nếu chia mỗi giá trị của mẫu số liệu cho $%d$ thì ") % k
        lan, dv = (gap, tang) if nhan else (chia, giam)
        for ten, v in tam + tan:
            if v is None:
                gi = (r"mỗi hiệu $x_i - \overline{x}$ được nhân với $%d$ nên phương sai được nhân với $%d^2$, do đó %s được nhân với $%d$."
                      if nhan else
                      r"mỗi hiệu $x_i - \overline{x}$ được chia cho $%d$ nên phương sai được chia cho $%d^2$, do đó %s được chia cho $%d$."
                      ) % (k, k, ten, k)
                sai.append((_ml(12, mo + lan % (ten, k * k)), gi))
            else:
                sau = v * k if nhan else v / float(k)
                gi = (r"%s được nhân với $%d$, từ $%s$ thành $%s$, tức là tăng thêm $%s$ đơn vị." if nhan else
                      r"%s được chia cho $%d$, từ $%s$ thành $%s$, tức là giảm đi $%s$ đơn vị."
                      ) % (ten, k, _xx5(v), _xx5(sau), _xx5(abs(sau - v)))
                dung.append((mo + dv % (ten, _xx5(abs(sau - v))), gi))
                if abs(abs(sau - v) - k) > 1e-9:
                    sai.append((_ml(8, mo + dv % (ten, k)), gi))
            dung.append((mo + lan % (ten, k), gi))
            sai.append((_ml(7, mo + y_nguyen % ten), gi))
        gi = (r"mỗi hiệu $x_i - \overline{x}$ được nhân với $%d$ nên bình phương của nó được nhân với $%d^2 = %d$, do đó phương sai tăng lên gấp $%d$ lần."
              if nhan else
              r"mỗi hiệu $x_i - \overline{x}$ được chia cho $%d$ nên bình phương của nó được chia cho $%d^2 = %d$, do đó phương sai giảm đi $%d$ lần."
              ) % (k, k, k * k, k * k)
        dung += [(mo + lan % (ten_ps, k * k), gi)]
        sai += [(_ml(4, mo + lan % (ten_ps, k)), gi)]
    else:
        k, c = random.choice([2, 3]), random.randint(1, 5)
        mo = r"Nếu nhân mỗi giá trị của mẫu số liệu với $%d$ rồi cộng thêm $%d$ thì " % (k, c)
        for ten, v in tam:
            gi = r"%s cũng được nhân với $%d$ rồi cộng thêm $%d$: $%d \cdot %s + %d = %s$." % (
                ten, k, c, k, _xx5(v), c, _xx5(k * v + c))
            dung.append((mo + moi % (ten, _xx5(k * v + c)), gi))
            sai.append((_ml(5, mo + moi % (ten, _xx5(k * (v + c)))), gi))
            sai.append((_ml(5, mo + moi % (ten, _xx5(k * v))), gi))
        for ten, v in tan[:2]:
            gi = r"phép cộng không làm thay đổi %s, chỉ phép nhân làm nó tăng lên gấp $%d$ lần: $%d \cdot %s = %s$." % (
                ten, k, k, _xx5(v), _xx5(k * v))
            dung.append((mo + moi % (ten, _xx5(k * v)), gi))
            sai.append((_ml(3, mo + moi % (ten, _xx5(k * v + c))), gi))
        gi = r"phép cộng không làm thay đổi phương sai, phép nhân với $%d$ làm phương sai tăng lên gấp $%d^2$ lần: $%d \cdot %s = %s$." % (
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
# ĐÚNG/SAI CHƯƠNG 5 - HAI MẪU SỐ LIỆU CHO BẰNG HAI BẢNG TẦN SỐ (cô Lan 22/12/2026)
# Hai mẫu đo CÙNG một đại lượng, cùng cỡ mẫu, cùng số trung bình, cùng khoảng biến thiên, khác tứ phân vị;
# đúng MỘT mẫu có giá trị bất thường, nhưng mẫu ấy tập trung hơn (khoảng tứ phân vị, độ lệch chuẩn nhỏ hơn).
#   a) NB  bài 13, một mẫu       b) TH  bài 14, mẫu còn lại
#   c) VD  bài 13, cả hai mẫu    d) VDC bài 14, cả hai mẫu: nên chọn bên nào
# ---------------------------------------------------------------------

# (câu dẫn, tên hai mẫu, đơn vị, tên hàng tần số, giá trị nhỏ nhất - lớn nhất của phần giữa, đại lượng, mục đích chọn)
_TF5_BOI_CANH_2 = [
    (r"Bạn Minh ghi lại thời gian (đơn vị: phút) đi từ nhà đến trường theo hai con đường, mỗi con đường đi $%d$ lần:",
     (r"đường I", r"đường II"), r"phút", r"Số lần", (18, 30), r"thời gian đi", r"để đi học"),
    (r"Người ta đo thời gian sử dụng (đơn vị: giờ) của hai loại pin, mỗi loại đo $%d$ viên:",
     (r"pin loại A", r"pin loại B"), r"giờ", r"Số viên", (24, 40), r"thời gian sử dụng", r"để mua"),
    (r"Thời gian giao hàng (đơn vị: phút) của hai cửa hàng được ghi lại, mỗi cửa hàng $%d$ đơn hàng:",
     (r"cửa hàng A", r"cửa hàng B"), r"phút", r"Số đơn", (25, 45), r"thời gian giao hàng", r"để đặt hàng"),
    (r"Người ta cân (đơn vị: gam) quả của hai giống cà chua, mỗi giống $%d$ quả:",
     (r"giống cà chua A", r"giống cà chua B"), r"gam", r"Số quả", (80, 110), r"khối lượng quả", r"để trồng"),
    (r"Thời gian chờ (đơn vị: phút) của hành khách ở hai tuyến xe buýt được ghi lại, mỗi tuyến $%d$ hành khách:",
     (r"tuyến xe buýt A", r"tuyến xe buýt B"), r"phút", r"Số hành khách", (12, 20), r"thời gian chờ", r"để đi lại"),
    (r"Người ta đo thể tích nước (đơn vị: ml) trong các chai do hai máy rót, mỗi máy đo $%d$ chai:",
     (r"máy rót A", r"máy rót B"), r"ml", r"Số chai", (495, 505), r"thể tích nước", r"để sử dụng"),
]


def _tf5_mot_mau(xs, ms):
    """Các số đặc trưng của một mẫu cho bằng bảng tần số."""
    Z = [x for x, m in zip(xs, ms) for _ in range(m)]
    q1, q2, q3 = _tu_phan_vi(Z)
    duoi, tren = q1 - 1.5 * (q3 - q1), q3 + 1.5 * (q3 - q1)
    return {"xs": xs, "ms": ms, "n": len(Z), "tb": _so_trung_binh(Z), "ps": _phuong_sai(Z), "q1": q1, "q2": q2, "q3": q3,
            "dq": q3 - q1, "R": xs[-1] - xs[0], "duoi": duoi, "tren": tren, "bt": [x for x in xs if x < duoi or x > tren]}


def _tf5_tan_so(n, k):
    """k tần số dương có tổng n, đúng một tần số lớn nhất."""
    while True:
        cat = sorted(random.sample(range(1, n), k - 1))
        ms = [b - a for a, b in zip([0] + cat, cat + [n])]
        if ms.count(max(ms)) == 1:
            return ms


def _tf5_hai_mau(c0, lan_thu=400000):
    """(mẫu có giá trị bất thường, mẫu không có): cùng cỡ mẫu, số trung bình, khoảng biến thiên; khác Q1, Q3."""
    n = random.choice([20, 50])        # với hai cỡ mẫu này phương sai luôn gọn 2 chữ số thập phân
    for _ in range(lan_thu):
        # mẫu thứ nhất: 4 giá trị liên tiếp và 1 giá trị ở xa
        xa = random.choice([5, 6, 7])
        m = _tf5_tan_so(n, 4)
        t = random.choice([1, 2])
        if m[0] > m[1] or m[3] > m[2] or max(m) - t < 1:
            continue
        m[m.index(max(m))] -= t
        if random.random() < 0.5:
            xs, ms = [c0, c0 + 1, c0 + 2, c0 + 3, c0 + 3 + xa], m + [t]
        else:
            xs, ms = [c0 - xa, c0, c0 + 1, c0 + 2, c0 + 3], [t] + m
        if ms.count(max(ms)) != 1:
            continue
        u = _tf5_mot_mau(xs, ms)
        if len(u["bt"]) != 1 or not _dep(u["tb"], 1) or not _dep(u["ps"], 2) or u["dq"] < 1:
            continue
        for _ in range(60):
            # mẫu thứ hai: 5-6 giá trị trải đều trên một đoạn dài bằng mẫu thứ nhất
            dau = int(round(u["tb"] - u["R"] / 2.0)) + random.choice([-1, 0, 1])
            giua = sorted(random.sample(range(dau + 1, dau + u["R"]), random.choice([3, 4])))
            xs2 = [dau] + giua + [dau + u["R"]]
            ms2 = _tf5_tan_so(n, len(xs2))
            dinh = ms2.index(max(ms2))    # tần số tăng dần tới mốt rồi giảm dần
            if (max(ms2) > n // 3 + 1 or min(ms2) < 2 or ms2[:dinh] != sorted(ms2[:dinh])
                    or ms2[dinh:] != sorted(ms2[dinh:], reverse=True)):
                continue
            v = _tf5_mot_mau(xs2, ms2)
            if (not v["bt"] and abs(v["tb"] - u["tb"]) < 1e-9 and v["q1"] != u["q1"] and v["q3"] != u["q3"]
                    and v["dq"] >= u["dq"] + 2 and v["ps"] > u["ps"] + 1 and _dep(v["ps"], 2) and v["q2"] != u["q2"]):
                return u, v
    raise CauHongError("L10_C5_TF_C: khong sinh duoc hai mau")


def _tf5_bang2(ten, don_vi, hang, u):
    """Một bảng tần số có tên mẫu ở ô đầu."""
    return (r"\begin{tabular}{|c|" + "c|" * len(u["xs"]) + r"}\hline " + ten[:1].upper() + ten[1:] + " (" + don_vi + ") & " +
            " & ".join("$%d$" % x for x in u["xs"]) + r" \\ \hline " + hang + " & " +
            " & ".join("$%d$" % m for m in u["ms"]) + r" \\ \hline\end{tabular}")


def _tf5_giai2(ten, u):
    """Lời giải: số trung bình, tứ phân vị, độ lệch chuẩn của một mẫu."""
    n, nua = u["n"], u["n"] // 2
    tong = " + ".join(r"%d \cdot %d" % (m, x) for x, m in zip(u["xs"], u["ms"]))
    return {
        "tb": r"%s: $\overline{x} = \dfrac{%s}{%d} = %s$" % (ten, tong, n, _xx5(u["tb"])),
        "me": r"%s: $M_e = %s = %s$" % (ten, _tf5_giua(1, n), _xx5(u["q2"])),
        "R": r"%s: $R = %d - %d = %d$" % (ten, u["xs"][-1], u["xs"][0], u["R"]),
        "dq": r"%s: $Q_1 = %s = %s$, $Q_3 = %s = %s$, $\Delta_Q = %s$"
              % (ten, _tf5_giua(1, nua), _xx5(u["q1"]), _tf5_giua(n - nua + 1, nua), _xx5(u["q3"]), _xx5(u["dq"])),
        "s": r"%s: $s = \sqrt{%s} \approx %s$" % (ten, _xx5(u["ps"]), _xx5(math.sqrt(u["ps"]))),
    }


def _tf5c_a(ten, u):
    """a) NB - bài 13, một mẫu: mốt, vị trí trung vị, công thức số trung bình."""
    n, giua, k, ms = u["n"], u["n"] // 2, len(u["xs"]), u["ms"]
    mo = u["xs"][ms.index(max(ms))]
    mot = r"Mốt của mẫu số liệu về %s là $%d$"
    vt2 = r"Trung vị của mẫu số liệu về %s là số trung bình của số liệu thứ $%d$ và thứ $%d$ khi sắp xếp mẫu theo thứ tự không giảm"
    vt1 = r"Trung vị của mẫu số liệu về %s là số liệu thứ $%d$ khi sắp xếp mẫu theo thứ tự không giảm"
    ct = r"Số trung bình của mẫu số liệu về %s được tính bởi $\overline{x} = \dfrac{%s}{%d}$"
    tu = " + ".join(r"%d \cdot %d" % (m, x) for x, m in zip(u["xs"], ms))
    g_mot = r"giá trị $%d$ có tần số lớn nhất (bằng $%d$) nên mốt là $%d$." % (mo, max(ms), mo)
    g_vt = (r"$n = %d$ là số chẵn nên trung vị là số trung bình của hai số liệu đứng giữa, thứ $%d$ và thứ $%d$." % (n, giua, giua + 1))
    g_ct = r"mỗi giá trị phải nhân với tần số của nó, rồi chia tổng cho cỡ mẫu $n = %d$." % n
    # sai: nhầm tần số lớn nhất với mốt, hoặc lấy giá trị khác (tránh trùng nhau, tránh trùng mốt thật)
    nham = [x for x in [max(ms), u["xs"][-1], u["xs"][0], u["xs"][1]] if x != mo]
    nham = list(dict.fromkeys(nham))[:2]
    return _tf5_y([(mot % (ten, mo), g_mot), (vt2 % (ten, giua, giua + 1), g_vt), (ct % (ten, tu, n), g_ct)],
                  [(_ml(1 if x == max(ms) else 3, mot % (ten, x), True), g_mot) for x in nham] + [(_ml(2, vt1 % (ten, giua)), g_vt), (_ml(5, ct % (ten, tu, k)), g_ct)])


def _tf5c_b(ten, u, g, ten_kia, g_kia):
    """b) TH - bài 14, mẫu còn lại: khoảng biến thiên, khoảng tứ phân vị."""
    bt = r"Khoảng biến thiên của mẫu số liệu về %s là $%s$"
    tpv = r"Khoảng tứ phân vị của mẫu số liệu về %s là $%s$"
    bang = r"Mẫu số liệu về %s có khoảng biến thiên %s mẫu số liệu về %s"
    g_bt = r"khoảng biến thiên là hiệu giữa giá trị lớn nhất và giá trị nhỏ nhất. " + g["R"] + "."
    g_dq = r"sắp xếp mẫu theo thứ tự không giảm $x_1; x_2; \ldots; x_{%d}$. " % u["n"] + g["dq"] + "."
    g_hai = r"khoảng biến thiên của mỗi mẫu là hiệu giữa giá trị lớn nhất và giá trị nhỏ nhất. " + g["R"] + "; " + g_kia["R"] + "."
    dung = [(bt % (ten, _xx5(u["R"])), g_bt), (tpv % (ten, _xx5(u["dq"])), g_dq), (bang % (ten, r"bằng", ten_kia), g_hai)]
    sai = [(_ml(5 if v != u["xs"][-1] else 2, bt % (ten, _xx5(v)), True), g_bt) for v in sorted({max(u["ms"]) - min(u["ms"]), u["xs"][-1]}) if v != u["R"]]
    sai += [(_ml(4 if v != u["dq"] + 1 else 0, tpv % (ten, _xx5(v)), True), g_dq) for v in sorted({u["q2"] - u["q1"], u["q3"] - u["q2"], u["dq"] + 1}) if v > 0 and v != u["dq"]]
    sai += [(bang % (ten, random.choice([r"lớn hơn", r"nhỏ hơn"]), ten_kia), g_hai)]
    return _tf5_y(dung, sai)


def _tf5c_c(ten, hai, g, dai_luong, don_vi):
    """c) VD - bài 13, cả hai mẫu: tính rồi so sánh số trung bình, trung vị."""
    u, v = hai
    kt = _so_trung_binh(u["xs"])    # quên nhân tần số
    g_tb = g[0]["tb"] + ";\\\\\n" + g[1]["tb"] + r".\\ Hai số trung bình bằng nhau."
    g_me = g[0]["me"] + "; " + g[1]["me"] + "."
    bang = r"Hai mẫu số liệu có số trung bình bằng nhau"
    cung = r"Số trung bình của mỗi mẫu số liệu đều bằng $%s$"
    hon = r"Số trung bình của mẫu số liệu về %s lớn hơn số trung bình của mẫu số liệu về %s"
    me = r"Trung vị của mẫu số liệu về %s %s trung vị của mẫu số liệu về %s"
    lon, nho = r"lớn hơn", r"nhỏ hơn"
    dung = [(bang, g_tb), (cung % _xx5(u["tb"]), g_tb), (me % (ten[0], lon if u["q2"] > v["q2"] else nho, ten[1]), g_me)]
    sai = [(hon % (ten[0], ten[1]), g_tb), (hon % (ten[1], ten[0]), g_tb), (me % (ten[0], nho if u["q2"] > v["q2"] else lon, ten[1]), g_me)]
    if abs(kt - u["tb"]) > 0.05:
        sai.append((_ml(3, cung % _xx5(kt)), g_tb))
    return _tf5_y(dung, sai)


def _tf5c_d(ten, hai, g, dai_luong, de_lam):
    """d) VDC - bài 14, cả hai mẫu: phát hiện giá trị bất thường, so độ phân tán rồi chọn."""
    i = 0 if hai[0]["bt"] else 1      # mẫu có giá trị bất thường, tập trung hơn
    t, k, u, v = ten[i], ten[1 - i], hai[i], hai[1 - i]
    nhung = r"Mẫu số liệu về %s có giá trị bất thường, nhưng xét theo khoảng tứ phân vị thì %s vẫn ổn định hơn nên chọn %s " + de_lam
    nen = r"Mẫu số liệu về %s có giá trị bất thường nên xét theo khoảng tứ phân vị thì %s kém ổn định hơn, do đó nên chọn %s " + de_lam
    theo = r"Xét theo %s, " + dai_luong + r" của %s ổn định hơn nên chọn %s " + de_lam
    nhu = r"Xét theo %s, hai bên ổn định như nhau nên chọn %s hay %s " + de_lam + r" đều được"
    tpv, dl = r"khoảng tứ phân vị", r"độ lệch chuẩn"
    g_bt = (g[i]["dq"] + r"; giá trị $%d$ nằm ngoài đoạn $\left[%s; %s\right]$ nên là giá trị bất thường.\\ " % (u["bt"][0], _xx5(u["duoi"]), _xx5(u["tren"])) +
            g[1 - i]["dq"] + r"; mọi giá trị đều thuộc đoạn $\left[%s; %s\right]$ nên không có giá trị bất thường.\\ " % (_xx5(v["duoi"]), _xx5(v["tren"])) +
            r"Hai mẫu có cùng số trung bình, cùng khoảng biến thiên, nhưng $%s < %s$ nên %s có khoảng tứ phân vị nhỏ hơn, ổn định hơn: nên chọn %s."
            % (_xx5(u["dq"]), _xx5(v["dq"]), t, t))
    g_s = (g[i]["s"] + "; " + g[1 - i]["s"] + r".\\ Hai mẫu có cùng số trung bình, %s có độ lệch chuẩn nhỏ hơn nên ổn định hơn: nên chọn %s." % (t, t))
    dung = [(nhung % (t, t, t), g_bt), (theo % (tpv, t, t), g_bt), (theo % (dl, t, t), g_s)]
    sai = [(_ml(6, nen % (t, t, k)), g_bt), (_ml(2, nhung % (k, k, k)), g_bt), (_ml(2, theo % (tpv, k, k)), g_bt), (_ml(2, theo % (dl, k, k)), g_s),
           (_ml(7, nhu % (tpv, t, k)), g_bt)]
    return _tf5_y(dung, sai)


def _tf5c_kho(boi_canh):
    """Đề bài và bốn kho phát biểu của một câu."""
    dan, ten, don_vi, hang, (lo, hi), dai_luong, de_lam = boi_canh
    hai = list(_tf5_hai_mau(random.randint(lo, hi)))
    random.shuffle(hai)               # mẫu có giá trị bất thường đứng trước hoặc sau
    g = [_tf5_giai2(t[:1].upper() + t[1:], u) for t, u in zip(ten, hai)]
    i = random.randrange(2)           # ý a) hỏi mẫu i, ý b) hỏi mẫu còn lại
    de = (dan % hai[0]["n"] + "\n" + r"\begin{center}" + _tf5_bang2(ten[0], don_vi, hang, hai[0]) + r"\quad " +
          _tf5_bang2(ten[1], don_vi, hang, hai[1]) + r"\end{center}")
    return de, (_tf5c_a(ten[i], hai[i]), _tf5c_b(ten[1 - i], hai[1 - i], g[1 - i], ten[i], g[i]),
                _tf5c_c(ten, hai, g, dai_luong, don_vi), _tf5c_d(ten, hai, g, dai_luong, de_lam))


def L10_C5_TF_C_01(socau, socot=1):
    r"""Đúng/Sai - so sánh HAI mẫu số liệu cho bằng bảng tần số, rồi quyết định nên chọn bên nào.

    CLAUDE THEM 22/12/2026 theo yêu cầu cô Lan - co Lan duyet lai."""
    cauTF, bo = '', []
    for _ in range(socau):
        bo = bo or random.sample(_TF5_BOI_CANH_2, len(_TF5_BOI_CANH_2))   # hết bối cảnh mới dùng lại
        debai, (y_a, y_b, y_c, y_d) = _tf5c_kho(bo.pop())
        ds_abcd = (y_a,   # a) NB - bài 13, một mẫu
                   y_b,   # b) TH - bài 14, mẫu còn lại
                   y_c,   # c) VD - bài 13, cả hai mẫu
                   y_d)   # d) VDC - bài 14, cả hai mẫu: nên chọn bên nào
        cauTF += TF_baitoan_du(debai, ds_abcd, 0, 0, socot)
    return cauTF


# ---------------------------------------------------------------------
# MẪU SỐ LIỆU BAN ĐẦU khoảng 20 giá trị CHƯA SẮP XẾP (cô Lan 22/12/2026)
# Học sinh tự sắp xếp rồi tìm số đặc trưng. Ngữ cảnh thực tế nên xếp mức VD.
#   VD077_B: trung vị, tứ phân vị thứ nhất, thứ ba     VD084_B: khoảng tứ phân vị
# ---------------------------------------------------------------------

# (câu dẫn, giá trị nhỏ nhất, giá trị lớn nhất)
_C5_BC_THO_77 = [
    (r"Cân nặng (đơn vị: kg) của $%d$ học sinh lớp 10 được ghi lại như sau:", 42, 68),
    (r"Số khách đến một quán ăn trong $%d$ ngày liên tiếp được ghi lại như sau:", 35, 80),
    (r"Số trang sách đọc được trong một tuần của $%d$ học sinh được ghi lại như sau:", 20, 75),
]
_C5_BC_THO_84 = [
    (r"Thời gian sử dụng mạng Internet trong một ngày (đơn vị: phút) của $%d$ học sinh được ghi lại như sau:", 30, 95),
    (r"Số sản phẩm làm được trong một ngày của $%d$ công nhân được ghi lại như sau:", 40, 75),
    (r"Tốc độ (đơn vị: km/h) của $%d$ ô tô đi qua một trạm đo được ghi lại như sau:", 45, 80),
]


def _c5_bang_tho(X, so_hang):
    """Bảng số liệu ban đầu, chia đều thành so_hang dòng."""
    c = len(X) // so_hang
    return (r"\begin{center}\begin{tabular}{|" + "c|" * c + r"}\hline " +
            " ".join(" & ".join("$%d$" % x for x in X[i:i + c]) + r" \\ \hline" for i in range(0, len(X), c)) +
            r"\end{tabular}\end{center}")


def _c5_so_lieu_tho(socau, dang, boi_canh, dai_luong):
    """Khung chung: cho mẫu chưa sắp xếp, hỏi một trong các đại lượng "q1", "q2", "q3", "dq"."""
    ten = {"q1": r"tứ phân vị thứ nhất $Q_1$", "q2": r"trung vị $M_e$", "q3": r"tứ phân vị thứ ba $Q_3$",
           "dq": r"khoảng tứ phân vị $\Delta_Q$"}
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
        giai = (r"Sắp xếp mẫu số liệu theo thứ tự không giảm:" + dong + "$" + "; ".join("%d" % z for z in Z) + "$." + dong)
        if hoi == "q2":
            giai += r"Mẫu có $%d$ số liệu nên trung vị là %s." % (n, g2)
        elif hoi == "q1":
            giai += r"Nửa số liệu bên trái trung vị gồm $%d$ số liệu, trung vị của nửa này là %s." % (nua, g1)
        elif hoi == "q3":
            giai += r"Nửa số liệu bên phải trung vị gồm $%d$ số liệu, trung vị của nửa này là %s." % (nua, g3)
        else:
            giai += (r"Mỗi nửa số liệu bên trái, bên phải trung vị gồm $%d$ số liệu nên %s; %s." % (nua, g1, g3) + dong +
                     r"Khoảng tứ phân vị là $\Delta_Q = Q_3 - Q_1 = %s - %s = %s$." % (_xx5(q["q3"]), _xx5(q["q1"]), _xx5(q["dq"])))
        kq = _xx5(q[hoi])
        if hoi == "dq":
            uv = [_ml(9, abs(tho["dq"])), _ml(10, q["q2"] - q["q1"]), _ml(10, q["q3"] - q["q2"]), _ml(11, float(Z[-1] - Z[0]))]
        else:
            uv = [_ml(9, tho[hoi])] + [_ml(10, q[k], True) for k in ("q1", "q2", "q3") if k != hoi]
        nhieu = _ba_nhieu5(kq, [_xx5(v) for v in uv if v > 0], buoc=lambda t: _xx5(q[hoi] + t))
        if dang == 1:
            kq, nhieu = "$%s$" % kq, ["$%s$" % x for x in nhieu]
        debai = dan % n + "\n" + _c5_bang_tho(X, so_hang) + "\n" + r"Tìm %s của mẫu số liệu trên." % ten[hoi]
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
        debai = (r"Số tiền (triệu đồng) mà $9$ hộ gia đình đóng góp cho quỹ "
                 r"từ thiện được ghi lại:"
                 "\\\\\n" + r"\begin{center}" + _bang(Z) + r"\end{center}" +
                 "\n" +
                 r"Mẫu có một giá trị bất thường nên số trung bình không "
                 r"còn đại diện tốt. Hãy tính số đặc trưng \textbf{thay "
                 r"thế} phù hợp nhất cho mẫu này.")
        giai = (r"Mẫu có giá trị $%s$ lớn vượt trội, kéo số trung bình lên "
                r"$%s$ - cao hơn mức đóng góp của hầu hết các hộ."
                % (_xx5(max(Z)), _xx5(tb)) +
                "\\\\\n"
                r"Số đặc trưng không bị giá trị bất thường làm lệch là "
                r"\textbf{trung vị}."
                "\\\\\n"
                r"Mẫu có $9$ số liệu (lẻ) nên trung vị là số thứ $5$: "
                r"$M_e = %s$." % _xx5(tv))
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
            debai = (r"Một mẫu gồm $%d$ số liệu được ghi trong bảng; hình dưới đây vẽ phần hộp (chưa vẽ hai râu) của biểu đồ hộp cho mẫu đó." % len(Z) +
                     "\n" + _c5_bang_tho(X, 2) + "\n" + r"\begin{center}" + "\n" +
                     _c5_hinh_hop_diem(Z, q1, q2, q3, cham=False) + "\n" + r"\end{center}" + "\n")
            giai = _c5_giai_bat_thuong(r"Hai cạnh của hộp cho", r"Đối chiếu với bảng số liệu", q1, q3, duoi, tren, ngoai)
        else:
            debai = r"Cho mẫu số liệu gồm $%d$ giá trị sau:" % len(Z) + "\n" + _c5_bang_tho(X, 2) + "\n"
            giai = (r"Sắp xếp mẫu số liệu theo thứ tự không giảm:" + "\\\\\n" + "$" + "; ".join("%d" % z for z in Z) + "$." + "\\\\\n" +
                    _c5_giai_bat_thuong(r"Trung vị của hai nửa số liệu cho", r"Đối chiếu với mẫu số liệu", q1, q3, duoi, tren, ngoai))
        debai += r"Mẫu số liệu trên có bao nhiêu giá trị bất thường (giá trị ngoại lệ)?"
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
        debai = (r"Hình dưới đây vẽ phần hộp (chưa vẽ hai râu) của biểu đồ hộp về thời gian (đơn vị: phút) đi từ nhà đến trường của $%d$ học sinh, mỗi chấm tròn trên trục số biểu diễn thời gian của một học sinh." % len(Z) +
                 "\n" + r"\begin{center}" + "\n" + _c5_hinh_hop_diem(Z, q1, q2, q3) + "\n" + r"\end{center}")
        hoi_a = r"Đọc ba tứ phân vị $Q_1$, $Q_2$, $Q_3$ từ biểu đồ."
        giai_a = r"Hai cạnh của hộp cho $Q_1 = %d$ và $Q_3 = %d$; vạch đứng trong hộp cho $Q_2 = %d$." % (q1, q3, q2)
        hoi_b = r"Tính khoảng tứ phân vị $\Delta_Q$ của mẫu số liệu."
        giai_b = r"Khoảng tứ phân vị là $\Delta_Q = Q_3 - Q_1 = %d - %d = %d$ (phút)." % (q3, q1, q3 - q1)
        hoi_c = r"Mẫu số liệu có bao nhiêu giá trị bất thường (giá trị ngoại lệ)? Đó là những giá trị nào?"
        giai_c = _c5_giai_bat_thuong(r"Theo câu a) và câu b),", r"Đối chiếu với các chấm tròn trên trục số", q1, q3, duoi, tren, ngoai)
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
        debai = (r"Cho mẫu số liệu:" + "\\\\\n" + r"\begin{center}" + _bang(tron) +
                 r"\end{center}" + "\n" +
                 (r"Giá trị nào sau đây là \textbf{giá trị bất thường} của mẫu số liệu?" if dang == 1
                  else r"Tìm giá trị bất thường của mẫu số liệu trên."))
        giai = (r"Sắp xếp theo thứ tự không giảm: " + ", ".join("$%s$" % _xx5(x) for x in Z) + "." +
                "\\\\\n" +
                r"$Q_1 = %s$, $Q_2 = %s$, $Q_3 = %s$ nên $\Delta_Q = %s - %s = %s$."
                % (_xx5(q1), _xx5(q2), _xx5(q3), _xx5(q3), _xx5(q1), _xx5(d)) +
                "\\\\\n" +
                r"$Q_1 - 1{,}5\Delta_Q = %s$ và $Q_3 + 1{,}5\Delta_Q = %s$."
                % (_xx5(duoi), _xx5(tren)) +
                "\\\\\n" +
                r"Giá trị bất thường là giá trị nhỏ hơn $%s$ hoặc lớn hơn $%s$: chỉ có $%s$."
                % (_xx5(duoi), _xx5(tren), _xx5(la)) +
                "\\\\\n" +
                r"Chú ý $%s$ tuy gần ngưỡng nhưng vẫn nằm trong đoạn "
                r"$\left[%s;\ %s\right]$ nên không phải giá trị bất thường."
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
        ten = "An" if sa < sb else "Bình"
        debai = (r"Điểm bắn trong $%d$ lần của hai xạ thủ được ghi lại:"
                 % len(A) +
                 "\\\\\n" + r"An: \quad " + _bang(A) +
                 "\\\\\n" + r"Bình: \quad " + _bang(B) +
                 "\n" +
                 r"Hai bạn có cùng điểm trung bình. Tính độ lệch chuẩn của "
                 r"bạn bắn \textbf{ổn định hơn}.")
        giai = (r"Số trung bình của hai bạn bằng nhau nên phải so độ phân "
                r"tán."
                "\\\\\n"
                r"$s_{\text{An}} = %s$; $s_{\text{Bình}} = %s$."
                % (_xx5(sa), _xx5(sb)) +
                "\\\\\n"
                r"Độ lệch chuẩn càng nhỏ thì càng ổn định, nên bạn %s ổn "
                r"định hơn với độ lệch chuẩn $%s$." % (ten, _xx5(nho)))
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
        ten = "An" if sa < sb else "Bình"

        debai = (r"Điểm bắn trong $%d$ lần của hai xạ thủ An và Bình được "
                 r"ghi lại:" % n +
                 "\\\\\n" + r"An: \quad " + _bang(A) +
                 "\\\\\n" + r"Bình: \quad " + _bang(B))

        hoi_a = r"Tính số trung bình điểm bắn của mỗi bạn và nhận xét."
        giai_a = (r"An: $\overline{x}_A = \dfrac{%s}{%d} = %s$; "
                  r"Bình: $\overline{x}_B = \dfrac{%s}{%d} = %s$."
                  % (_xx5(sum(A)), n, _xx5(tb), _xx5(sum(B)), n,
                     _xx5(_so_trung_binh(B))) +
                  "\\\\\n"
                  r"Hai bạn có điểm trung bình \textbf{bằng nhau} nên chưa "
                  r"kết luận được ai bắn tốt hơn.")

        hoi_b = r"Tính độ lệch chuẩn điểm bắn của mỗi bạn."
        giai_b = (r"An: $s_A^2 = \dfrac{1}{%d}\left[%s\right] = %s$ nên "
                  r"$s_A = %s$."
                  % (n, _bang_tinh_phuong_sai(A), _xx5(_phuong_sai(A)),
                     _xx5(sa)) +
                  "\\\\\n"
                  r"Bình: $s_B^2 = \dfrac{1}{%d}\left[%s\right] = %s$ nên "
                  r"$s_B = %s$."
                  % (n, _bang_tinh_phuong_sai(B), _xx5(_phuong_sai(B)),
                     _xx5(sb)))

        hoi_c = r"Bạn nào bắn ổn định hơn? Giải thích."
        giai_c = (r"Độ lệch chuẩn đo mức chênh lệch của các điểm số quanh "
                  r"điểm trung bình; độ lệch chuẩn càng \textbf{nhỏ} thì "
                  r"điểm càng ít dao động, tức là bắn càng ổn định."
                  "\\\\\n"
                  r"Vì $s_{\text{An}} = %s$ và $s_{\text{Bình}} = %s$ nên "
                  r"bạn %s bắn ổn định hơn."
                  % (_xx5(sa), _xx5(sb), ten))

        ds_abcd = [(hoi_a, r"\overline{x}_A = \overline{x}_B = %s" % _xx5(tb),
                    giai_a),
                   (hoi_b, r"s_A = %s,\ s_B = %s" % (_xx5(sa), _xx5(sb)),
                    giai_b),
                   (hoi_c, r"\text{Bạn %s}" % ten, giai_c)]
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


def _cd10_dec(f, nd=2, dau="{,}"):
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
            s = _cd10_dec(f, nd, ",")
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
    (r"Công thức tính sai số tuyệt đối $\Delta_a$ của số gần đúng $a$ so với số đúng $\bar{a}$ là", r"\Delta_a=|a-\bar{a}|",
     [_ml(1, r"\Delta_a=a-\bar{a}"), _ml(1, r"\Delta_a=\bar{a}-a"), _ml(2, r"\Delta_a=a+\bar{a}"), _ml(3, r"\Delta_a=\dfrac{|a-\bar{a}|}{|a|}")],
     r"Theo định nghĩa, sai số tuyệt đối của số gần đúng $a$ là $\Delta_a=|a-\bar{a}|$, phản ánh mức độ sai lệch giữa số đúng và số gần đúng."),
    (r"Sai số tương đối $\delta_a$ của số gần đúng $a$ (có sai số tuyệt đối $\Delta_a$) được tính bằng công thức", r"\delta_a=\dfrac{\Delta_a}{|a|}",
     [_ml(4, r"\delta_a=\dfrac{|a|}{\Delta_a}"), _ml(4, r"\delta_a=\Delta_a\cdot|a|"), _ml(4, r"\delta_a=\Delta_a-|a|"), _ml(4, r"\delta_a=\dfrac{\Delta_a}{|a|+1}")],
     r"Theo định nghĩa, sai số tương đối của số gần đúng $a$ là tỉ số giữa sai số tuyệt đối và $|a|$: $\delta_a=\dfrac{\Delta_a}{|a|}$."),
    (r"Số gần đúng $a$ của số đúng $\bar{a}$ có độ chính xác $d$ nghĩa là", r"\Delta_a\le d",
     [_ml(5, r"\Delta_a\ge d"), _ml(5, r"\Delta_a=d"), _ml(5, r"\delta_a\le d"), _ml(5, r"\Delta_a>2d")],
     r"Nếu sai số tuyệt đối $\Delta_a=|a-\bar{a}|\le d$ thì $a-d\le\bar{a}\le a+d$, ta nói $a$ là số gần đúng của $\bar{a}$ với độ chính xác $d$ và viết $\bar{a}=a\pm d$."),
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
    p, ten = random.choice([(10, "chục"), (100, "trăm")])
    ni = int(n)
    ans = int((n / p).quantize(_CdDec(1), rounding=_CdHU)) * p
    sai = {_ml(4, int(n // p) * p), _ml(4, (int(n // p) + 1) * p), _ml(1, int(n.quantize(_CdDec(1), rounding=_CdHU))),
           _ml(2, int((n / (p * 10)).quantize(_CdDec(1), rounding=_CdHU)) * p * 10), _ml(1, ni)}
    nhieu = [str(x) for x in sorted(sai) if x != ans] + [str(ans + p), str(ans - p), str(ans + 2 * p)]
    chu = (ni // p) % 10
    ben_phai = (ni // (p // 10)) % 10
    dh = "hàng chục" if p == 10 else "hàng trăm"
    if ben_phai >= 5:
        qd = "$%d\\ge 5$ nên ta tăng chữ số hàng làm tròn thêm $1$ đơn vị" % ben_phai
    else:
        qd = "$%d<5$ nên ta giữ nguyên chữ số hàng làm tròn" % ben_phai
    so = str(n).replace(".", "{,}")
    debai = r"Làm tròn số $%s$ đến %s ta được số quy tròn là" % (so, dh)
    giai = (r"Chữ số hàng làm tròn là $%d$ (%s). Chữ số ngay bên phải nó là %s, rồi thay các chữ số bên phải bằng $0$. Ta được $%d$."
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
    debai = (r"Độ dài các cạnh của một đám vườn hình chữ nhật là $x=%s$ m $\pm %d$ cm và $y=%s$ m $\pm %d$ cm. "
             r"Cách viết chuẩn của diện tích (sau khi quy tròn) là" % (_cd10_dec(X, 1), a, _cd10_dec(Y, 1), b))
    xl, xh, yl, yh = X - _CdFr(a, 100), X + _CdFr(a, 100), Y - _CdFr(b, 100), Y + _CdFr(b, 100)
    giai = (r"Ta có" "\n" r"\begin{eqnarray*}" "\n"
            r"x=%s \text{ m} \pm %d \text{ cm} &\Rightarrow& %s \text{ m}\leq x\leq %s \text{ m}.\\" "\n"
            r"y=%s \text{ m} \pm %d \text{ cm} &\Rightarrow& %s \text{ m} \leq y\leq %s \text{ m}." "\n" r"\end{eqnarray*}" "\n"
            r"Do đó diện tích của hình chữ nhật thỏa mãn $%s\mathrm{~m}^2\leq xy\leq %s\mathrm{~m}^2$.\\" "\n"
            r"Số gần đúng của diện tích là $%s\mathrm{~m}^2$, sai số tuyệt đối không vượt quá $%s\mathrm{~m}^2$, tức là nhỏ hơn $1\mathrm{~m}^2$.\\" "\n"
            r"Vậy cách viết chuẩn của diện tích sau khi quy tròn là $%d\mathrm{~m}^2\pm 1\mathrm{~m}^2$."
            % (_cd10_dec(X, 1), a, _cd10_dec(xl, 2), _cd10_dec(xh, 2), _cd10_dec(Y, 1), b, _cd10_dec(yl, 2), _cd10_dec(yh, 2),
               _cd10_dec(smin, 4), _cd10_dec(smax, 4), _cd10_dec(S0, 4), _cd10_dec(D, 4), ans))
    fm = lambda s, d: r"%d\mathrm{~m}^2\pm %s\mathrm{~m}^2" % (s, d)
    nhieu = [fm(ans, "0{,}9"), fm(ans - 1, "0{,}8"), fm(ans - 1, "1"), fm(ans + 1, "1"), fm(ans, "2")]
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
    debai = (r"Ba nhóm học sinh gồm $%d$ người, $%d$ người, $%d$ người. Cân nặng trung bình của mỗi nhóm lần lượt là $%d$ kg, $%d$ kg, $%d$ kg. "
             r"Khối lượng trung bình của ba nhóm học sinh đó là" % (bo + tuple(m)))
    giai = (r"Khối lượng trung bình của ba nhóm học sinh là\\" "\n"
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
    debai = ("Theo dõi thời gian làm một bài toán (tính bằng phút) của $40$ học sinh, giáo viên lập được bảng sau\n"
             "\\begin{center}\n\\begin{tabular}{%s}\n\\hline Thời gian $(x)$& %s & \\\\\n\\hline Tần số $(n)$& %s & $N=40$\\\\\n\\hline\n\\end{tabular}\n\\end{center}\n"
             "Phương sai của mẫu số liệu trên gần với số nào nhất?"
             % (c[:-1] if False else "|c" * 11 + "|", " & ".join("$%d$" % x_ for x_ in xs), " & ".join("$%d$" % f for f in fr)))
    giai = (r"Ta có giá trị trung bình của mẫu số liệu là $\overline{x}=\dfrac{1}{N}\left(n_1x_1+n_2x_2+\cdots+n_9x_9\right)=\dfrac{%d}{40}$." "\n"
            r"Suy ra phương sai của mẫu số liệu là" "\n"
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


_CD10_MON = ["Toán", "Văn", "Tiếng Anh", "Vật lý", "Lịch sử", "Quốc phòng", "Sinh học", "Tin học", "Hóa học"]
_CD10_TEN = ["Nga", "Mai", "Lan", "Hoa", "Minh", "Nam", "An", "Bình", "Hà", "Linh", "Thảo", "Dũng"]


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
    fm = lambda t: "%s" % _cd10_dec(_CdFr(t, 10), 1, ",")
    hang = ["Môn&" + "&".join(_CD10_MON) + r"\\", ten[0] + "&" + "&".join(fm(t) for t in d[0]) + r"\\", ten[1] + "&" + "&".join(fm(t) for t in d[1]) + r"\\"]
    debai = ("Điểm trung bình môn 9 môn học năm học vừa qua của bạn %s và bạn %s được thống kê như sau.\n\\begin{center}\n\\begin{tabular}{%s}\n\\hline\n%s\n\\hline\n\\end{tabular}\n\\end{center}\n"
             "Dựa vào khoảng tứ phân vị, hãy cho biết bạn nào học đồng đều các môn học hơn. Hãy xác định khoảng chênh lệch giữa hai tứ phân vị của hai mẫu số liệu?"
             % (ten[0], ten[1], "|c" * 10 + "|", "\n\\hline\n".join(hang)))
    dd = lambda f: _cd10_dec(f, 2, ",")
    giai = ""
    for i in range(2):
        giai += ("Mẫu số liệu %s (đã sắp xếp): %s.\\\\\n$\\Rightarrow Q_1=%s$, $Q_3=%s\\Rightarrow\\Delta_{Q%d}=%s$.\\\\\n"
                 % (ten[i], "; ".join(fm(t) for t in s[i]), dd(q[i][0]), dd(q[i][1]), i + 1, dd(q[i][2])))
    tot = ten[0] if q[0][2] < q[1][2] else ten[1]
    giai += ("Khoảng tứ phân vị càng nhỏ thì số liệu càng đồng đều, nên bạn %s học đồng đều hơn.\\\\\nKhoảng chênh lệch: $%s-%s=%s$."
             % (tot, dd(max(q[0][2], q[1][2])), dd(min(q[0][2], q[1][2])), dd(diff)))
    cand = [_ml(10, q[0][2]), _ml(10, q[1][2]), _ml(80, q[0][2] + q[1][2]), diff * 2, diff + _CdFr(1, 20), diff / 2]
    nhieu = [t for t in (_cd10_sa4(c) for c in cand) if t and t != dap] + ["0,1", "0,2", "0,3", "0,25"]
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
        debai = (r"Số bàn thắng một đội bóng ghi được trong $%d$ trận liên tiếp là:" % n +
                 "\\\\\n" + r"\begin{center}" + _bang(random_mix) + r"\end{center}")
        hoi_a = r"Tìm khoảng biến thiên và khoảng tứ phân vị của mẫu số liệu."
        if n % 2 == 1:
            quy = (r"Vì $n = %d$ là số lẻ nên $Q_2 = %s$ không thuộc nửa nào; nửa dưới là $%s$, nửa trên là $%s$."
                   % (n, _xx5(q2), r";\ ".join(_xx5(v) for v in X[:n // 2]), r";\ ".join(_xx5(v) for v in X[n // 2 + 1:])))
        else:
            quy = (r"Vì $n = %d$ là số chẵn nên chia đôi mẫu: nửa dưới là $%s$, nửa trên là $%s$."
                   % (n, r";\ ".join(_xx5(v) for v in X[:n // 2]), r";\ ".join(_xx5(v) for v in X[n // 2:])))
        giai_a = (r"Sắp xếp: $%s$." % r";\ ".join(_xx5(v) for v in X) + "\\\\\n"
                  r"Khoảng biến thiên $R = %s - %s = %s$." % (_xx5(X[-1]), _xx5(X[0]), _xx5(X[-1] - X[0])) + "\\\\\n"
                  + quy + "\\\\\n"
                  r"$Q_1 = %s$, $Q_3 = %s$ nên $\Delta_Q = Q_3 - Q_1 = %s$." % (_xx5(q1), _xx5(q3), _xx5(q3 - q1)))
        hoi_b = r"Tính phương sai và độ lệch chuẩn của mẫu số liệu (làm tròn độ lệch chuẩn đến hàng phần trăm)."
        giai_b = (r"Số trung bình $\overline{x} = \dfrac{%s}{%d} = %s$." % (_xx5(sum(X)), n, _xx5(tb)) + "\\\\\n"
                  r"Phương sai $s^2 = \dfrac{1}{%d}\sum (x_i - \overline{x})^2 = \dfrac{%s}{%d} = %s$." % (
                      n, _xx5(sum((x - tb) ** 2 for x in X)), n, _xx5(ps)) + "\\\\\n"
                  r"Độ lệch chuẩn $s = \sqrt{%s} \approx %s$." % (_xx5(ps), _xx5(sd)))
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
        debai = (r"Dùng máy tính cầm tay, tính $%s$ và làm tròn kết quả đến \textbf{hàng phần trăm}." % (mau % n))
        giai = (r"Bấm máy được $%s \approx %s\ldots$" % (mau % n, _xx5(gia_tri, 6)) +
                "\\\\\n"
                r"Làm tròn đến hàng phần trăm (hai chữ số thập phân): nhìn chữ số hàng phần nghìn để quyết định làm tròn lên hay xuống."
                "\\\\\n"
                r"Kết quả: $%s \approx %s$." % (mau % n, _xx5(kq, 2)))
        nhieu = _ba_nhieu5(_xx5(kq, 2), [_ml(1, _xx5(round(gia_tri, 1), 1)), _ml(2, _xx5(round(gia_tri + 0.01, 2), 2)),
                                         _ml(2, _xx5(round(gia_tri - 0.01, 2), 2))],
                           buoc=lambda t: _xx5(round(gia_tri + t / 10.0, 2), 2))
        cau += MC_SA_answer_text(debai, _xx5(kq, 2), nhieu, giai, 0, 0, 2)
    return cau


# =====================================================================
# 22/12/2026 - hai dang lay tu de CK1 Toan 10 (ma tran 1.1): TF_D, TH076 dang B
# CLAUDE THEM 22/12/2026 - co Lan duyet lai.
# =====================================================================
_TF5_BOI_CANH_D = [
    (r"Số quyển sách mà mỗi thành viên của một câu lạc bộ đọc sách đã đọc trong học kì 1 được cho trong bảng tần số sau (câu lạc bộ có $%d$ thành viên):",
     r"Số quyển sách", (2, 3), (20, 25, 40)),
    (r"Số bàn thắng ghi được trong mỗi trận của $%d$ trận đấu bóng đá được cho trong bảng tần số sau:",
     r"Số bàn thắng", (1, 2), (20, 25, 40)),
    (r"Số lần đến thư viện trong tháng của $%d$ học sinh được cho trong bảng tần số sau:",
     r"Số lần", (2, 3, 4), (20, 25, 40)),
]


def _tf5d_a(d, g):
    """a) NB - bài 13: mốt, công thức số trung bình."""
    n, k = d["n"], d["k"]
    mot = r"Mốt của mẫu số liệu là $%d$"
    ct = r"Số trung bình của mẫu số liệu được tính bởi $\overline{x} = \dfrac{%s}{%d}$"
    nghia = r"Mốt của mẫu số liệu là giá trị %s trong bảng tần số"
    co_ts = " + ".join(r"%d \cdot %d" % (m, x) for x, m in zip(d["xs"], d["ms"]))
    khong_ts = " + ".join("%d" % x for x in d["xs"])
    g_mot = r"giá trị $%d$ có tần số lớn nhất (bằng $%d$) nên mốt là $%d$." % (d["mot"], max(d["ms"]), d["mot"])
    g_ct = r"mỗi giá trị phải nhân với tần số của nó, rồi chia tổng cho cỡ mẫu $n = %d$." % n
    dung = [(mot % d["mot"], g_mot), (ct % (co_ts, n), g_ct), (nghia % r"có tần số lớn nhất", g_mot)]
    sai = [(_ml(1, mot % max(d["ms"])), g_mot), (_ml(3, mot % (d["xs"][-1] if d["xs"][-1] != d["mot"] else d["xs"][0])), g_mot),
           (_ml(3, ct % (khong_ts, k)), g_ct), (_ml(5, ct % (co_ts, k)), g_ct), (_ml(3, nghia % r"lớn nhất"), g_mot)]
    return _tf5_y(dung, sai)


def _tf5d_b(d, g):
    """a) NB - bài 13 (tiếp): vị trí của trung vị, ý nghĩa của các tứ phân vị."""
    n, giua = d["n"], d["n"] // 2
    vt1 = r"Khi sắp xếp mẫu số liệu theo thứ tự không giảm, trung vị là số liệu ở vị trí thứ $%d$"
    vt2 = r"Khi sắp xếp mẫu số liệu theo thứ tự không giảm, trung vị là số trung bình của hai số liệu ở vị trí thứ $%d$ và thứ $%d$"
    tu = r"%s của mẫu số liệu chính là trung vị của mẫu số liệu"
    nua = r"Tứ phân vị thứ nhất $Q_1$ là trung vị của nửa số liệu bên %s $Q_2$"
    if n % 2 == 1:
        g_vt = r"$n = %d$ là số lẻ nên trung vị là số liệu đứng chính giữa, ở vị trí thứ $%d$." % (n, giua + 1)
        dg, sa = vt1 % (giua + 1), [vt1 % giua, vt2 % (giua, giua + 1)]
    else:
        g_vt = r"$n = %d$ là số chẵn nên trung vị là số trung bình của hai số liệu đứng giữa, ở vị trí thứ $%d$ và thứ $%d$." % (n, giua, giua + 1)
        dg, sa = vt2 % (giua, giua + 1), [vt1 % giua, vt1 % (giua + 1)]
    g_tu = r"tứ phân vị thứ hai $Q_2$ chính là trung vị; $Q_1$, $Q_3$ lần lượt là trung vị của nửa số liệu bên trái và bên phải $Q_2$."
    return _tf5_y([(dg, g_vt), (tu % r"Tứ phân vị thứ hai", g_tu), (nua % r"trái", g_tu)],
                  [(_ml(2, random.choice(sa)), g_vt), (_ml(5, tu % random.choice([r"Tứ phân vị thứ nhất", r"Tứ phân vị thứ ba"])), g_tu), (_ml(1, nua % r"phải"), g_tu)])


def _tf5_ghi_nham(d, g):
    r"""TH - bài 14, ý nghĩa: giá trị lớn nhất bị ghi nhầm thành một số rất lớn thì $R$ đổi, $\Delta_Q$ không đổi. Trả về (đúng, sai)."""
    x, moi = d["xs"][-1], d["xs"][-1] + random.choice([10, 12, 15, 20])
    mo = r"Nếu một số liệu bằng $%d$ bị ghi nhầm thành $%d$ thì " % (x, moi)
    gi = (r"khoảng biến thiên phụ thuộc vào giá trị lớn nhất nên thay đổi, từ $%d$ thành $%d$. Khoảng tứ phân vị chỉ phụ thuộc vào $Q_1$, $Q_3$; "
          r"hai giá trị này không thay đổi nên khoảng tứ phân vị vẫn bằng $%s$." % (d["R"], moi - d["xs"][0], _xx5(d["dq"])))
    dung = [(mo + r"khoảng biến thiên thay đổi nhưng khoảng tứ phân vị không thay đổi", gi)]
    sai = [(_ml(4, mo + r"khoảng tứ phân vị thay đổi nhưng khoảng biến thiên không thay đổi"), gi),
           (_ml(4, mo + r"cả khoảng biến thiên và khoảng tứ phân vị đều thay đổi"), gi),
           (_ml(5, mo + r"cả khoảng biến thiên và khoảng tứ phân vị đều không thay đổi"), gi)]
    return dung, sai


def _tf5d_c(d, g):
    """b) TH - bài 14: ý nghĩa, vai trò của các số đặc trưng đo mức độ phân tán (giải thích, không tính)."""
    dung, sai = _tf5_ghi_nham(d, g)
    nua = r"%s cho biết mức độ phân tán của nửa giữa mẫu số liệu"
    g_nua = r"khoảng tứ phân vị $\Delta_Q = Q_3 - Q_1$ đo mức độ phân tán của nửa giữa mẫu số liệu; khoảng biến thiên đo mức độ phân tán của toàn bộ mẫu."
    ps = r"Nếu phương sai của một mẫu số liệu càng %s thì các số liệu càng %s số trung bình"
    g_ps = r"phương sai là số trung bình của các bình phương độ lệch so với số trung bình, nên phương sai càng lớn thì số liệu càng phân tán, càng nhỏ thì càng tập trung quanh số trung bình."
    dung += [(nua % r"Khoảng tứ phân vị", g_nua), (ps % (r"nhỏ", r"tập trung quanh"), g_ps)]
    sai += [(_ml(8, nua % r"Khoảng biến thiên"), g_nua), (_ml(1, ps % (r"lớn", r"tập trung quanh")), g_ps)]
    return _tf5_y(dung, sai)


def _tf5d_d(d, g):
    """d) VDC - bài 13, 14: gộp hai mẫu, nhân rồi cộng; phải suy luận từ công thức."""
    ps, n, tb = d["ps"], d["n"], d["tb"]
    dung, sai = [], []
    goc = r"từ bảng tần số tính được $\overline{x} = %s$, $s^2 = %s$" % (_xx5(tb), _xx5(ps))
    # 1) gộp với mẫu cùng cỡ, cùng số trung bình, phương sai v
    v = round(ps + random.choice([0.4, 0.8, 1.2, 1.6, 2]), 2)
    mo = r"Nếu gộp mẫu số liệu này với một mẫu số liệu khác có cùng cỡ mẫu, cùng số trung bình và có phương sai bằng $%s$ thì phương sai của mẫu gộp bằng $%%s$" % _xx5(v)
    gi = (goc + r". Hai mẫu có cùng số trung bình nên mẫu gộp cũng có số trung bình $%s$; tổng bình phương độ lệch của mẫu gộp là $%d \cdot %s + %d \cdot %s$. "
          r"Chia cho cỡ mẫu $%d$ được $\dfrac{%s + %s}{2} = %s$." % (_xx5(tb), n, _xx5(ps), n, _xx5(v), 2 * n, _xx5(ps), _xx5(v), _xx5((ps + v) / 2, 3)))
    dung.append((mo % _xx5((ps + v) / 2, 3), gi))
    sai.append((_ml(5, mo % _xx5(ps + v)), gi))
    # 2) gộp với mẫu cùng cỡ, cùng phương sai, số trung bình lớn hơn c
    c = random.choice([2, 4])
    mo = r"Nếu gộp mẫu số liệu này với một mẫu số liệu khác có cùng cỡ mẫu, cùng phương sai và có số trung bình lớn hơn $%d$ đơn vị thì phương sai của mẫu gộp %%s" % c
    gi = (goc + r". Số trung bình của mẫu gộp cách số trung bình của mỗi mẫu $%d$ đơn vị. Với mỗi mẫu, số trung bình của các bình phương độ lệch so với số trung bình của mẫu gộp "
          r"bằng $s^2 + %d^2$ (vì tổng các độ lệch so với số trung bình của chính mẫu đó bằng $0$). Vậy phương sai của mẫu gộp bằng $%s + %d = %s$."
          % (c // 2, c // 2, _xx5(ps), c * c // 4, _xx5(ps + c * c // 4)))
    dung.append((mo % (r"bằng $%s$" % _xx5(ps + c * c // 4)), gi))
    sai += [(_ml(6, mo % (r"bằng $%s$" % _xx5(ps))), gi), (mo % (r"bằng $%s$" % _xx5(ps + c * c)), gi)]
    # 3) gộp với mẫu có cỡ mẫu gấp ba, số trung bình lớn hơn 4 đơn vị
    mo = r"Nếu gộp mẫu số liệu này với một mẫu số liệu khác có cỡ mẫu gấp ba lần và có số trung bình lớn hơn $4$ đơn vị thì số trung bình của mẫu gộp bằng $%s$"
    gi = (goc + r". Mẫu kia có $%d$ số liệu, số trung bình bằng $%s$. Số trung bình của mẫu gộp là $\dfrac{%d \cdot %s + %d \cdot %s}{%d} = %s$."
          % (3 * n, _xx5(tb + 4), n, _xx5(tb), 3 * n, _xx5(tb + 4), 4 * n, _xx5(tb + 3)))
    dung.append((mo % _xx5(tb + 3), gi))
    sai += [(_ml(6, mo % _xx5(tb + 2)), gi), (_ml(6, mo % _xx5(tb + 1)), gi)]
    # 4) nhân rồi cộng
    k, e = random.choice([2, 3]), random.randint(1, 5)
    mo = r"Nếu nhân mỗi giá trị của mẫu số liệu với $%d$ rồi cộng thêm $%d$ thì phương sai mới bằng $%%s$" % (k, e)
    gi = goc + r". Phép cộng không làm thay đổi phương sai, phép nhân với $%d$ làm phương sai gấp lên $%d^2$ lần: $%d \cdot %s = %s$." % (k, k, k * k, _xx5(ps), _xx5(k * k * ps))
    dung.append((mo % _xx5(k * k * ps), gi))
    sai += [(_ml(4, mo % _xx5(k * ps)), gi), (_ml(3, mo % _xx5(k * k * ps + e)), gi)]
    that = {t for t, _ in dung}
    return _tf5_y(dung, [y for y in sai if y[0] not in that])


def L10_C5_TF_D_01(socau, socot=1):
    r"""Đúng/Sai - bảng tần số: a) NB bài 13; b) TH ý nghĩa của độ phân tán; c) VD phương sai, độ lệch chuẩn, giá trị ngoại lệ;
    d) VDC gộp hai mẫu, nhân rồi cộng.

    CLAUDE THEM 22/12/2026 - theo cau 2 Phan II de CK1 Toan 10 (co Lan chot: luyen tap kho hon thi, giu bac NB, TH, VD, VDC); co Lan duyet lai."""
    gt, cauTF = [], ''
    while len(gt) < socau:
        d = _tf5_mau(_TF5_BOI_CANH_D)
        if (d["xs"], d["ms"]) in gt or abs(d["ps"] - 1) < 1e-9:
            continue
        gt.append((d["xs"], d["ms"]))
        g = _tf5_giai(d)
        ds_abcd = (
            _tf5d_a(d, g) + _tf5d_b(d, g),   # a) NB - bài 13: mốt, số trung bình, trung vị, tứ phân vị
            _tf5d_c(d, g),    # b) TH - bài 14: ý nghĩa của độ phân tán
            _tf5_c14(d, g),   # c) VD - bài 14: phương sai, độ lệch chuẩn, giá trị ngoại lệ
            _tf5d_d(d, g))    # d) VDC - gộp mẫu, biến đổi mẫu
        cauTF += TF_baitoan_du(_tf5_de(d), ds_abcd, 0, 0, socot)
    return cauTF


def _c5_dai_dien(socau, dang):
    r"""Mẫu 9 số liệu có một giá trị rất lớn (hoặc rất nhỏ): chọn số đại diện tốt hơn rồi tính (TH076, dạng B)."""
    gt, cau = [], ""
    lan = 0
    while len(gt) < socau:
        lan += 1
        if lan > 200000:
            raise CauHongError("L10_C5_TH076_B: khong sinh duoc mau")
        lon = random.random() < 0.6
        c0 = random.randint(9, 20) if lon else random.randint(40, 60)
        Y = [c0 + random.randint(0, 6) for _ in range(8)]
        xa = c0 + random.randint(35, 50) if lon else random.randint(2, 8)
        X = Y + [xa]
        random.shuffle(X)
        S = sorted(X)
        me, tb = S[4], sum(X) / 9.0
        if sum(X) % 9 or max(Y) - min(Y) < 4 or max(Y.count(v) for v in Y) > 2 or X[4] in (me, xa) or me == 9:
            continue                      # X[4] khác trung vị: quên sắp xếp thì ra kết quả sai
        if (lon and tb <= max(Y)) or (not lon and tb >= min(Y)) or S in gt:
            continue                      # số trung bình phải nằm ngoài tám giá trị kia
        gt.append(S)
        tb = int(round(tb))
        ss = r"lớn" if lon else r"nhỏ"
        debai = (r"Cho mẫu số liệu sau, trong đó có một giá trị %s hơn hẳn các giá trị còn lại:"
                 r"\begin{center}$%s.$\end{center}" % (ss, r";\quad ".join("%d" % x for x in X)))
        giai = (r"Số trung bình $\overline{x} = \dfrac{%s}{9} = \dfrac{%d}{9} = %d$, %s hơn $8$ trong $9$ giá trị của mẫu do bị ảnh hưởng bởi giá trị bất thường $%d$. "
                r"Trung vị không bị ảnh hưởng bởi giá trị này nên đại diện tốt hơn.\\ "
                r"Sắp xếp mẫu theo thứ tự không giảm: $%s$. Cỡ mẫu $n = 9$ nên trung vị là số liệu thứ $5$, bằng $%d$."
                % (" + ".join("%d" % x for x in X), sum(X), tb, ss, xa, r";\ ".join("%d" % x for x in S), me))
        hoi = r"Trong hai số đặc trưng là số trung bình và trung vị, số nào đại diện tốt hơn cho mẫu số liệu trên"
        if dang == 1:
            tv, bq = r"Trung vị, bằng $%d$", r"Số trung bình, bằng $%d$"
            cau += _MC_khong_cham(debai + hoi + "?", tv % me, [_ml(2, bq % tb), _ml(3, tv % X[4]), _ml(1, bq % me)], giai, 0, 0, 1)
        else:
            cau += MC_SA_answer_const(debai + hoi + r"? Ghi giá trị của số đặc trưng đó.", "%d" % me,
                                      [_ml(2, "%d" % tb), _ml(3, "%d" % X[4]), "%d" % (me + 1), "%d" % (me - 1)], giai, 0, 0, 2)
    return cau


def L10_C5_B13_TH076_MC_B_01(socau, dang=1):
    r"""Mẫu có một giá trị bất thường: số trung bình hay trung vị đại diện tốt hơn, bằng bao nhiêu - trắc nghiệm.

    CLAUDE THEM 22/12/2026 - ban trac nghiem cung dang voi TH076_SA_B; co Lan duyet lai."""
    return _c5_dai_dien(socau, 1)


@sa_bon_ki_tu
def L10_C5_B13_TH076_SA_B_01(socau):
    r"""Mẫu có một giá trị bất thường: số trung bình hay trung vị đại diện tốt hơn, ghi giá trị - trả lời ngắn.

    CLAUDE THEM 22/12/2026 - theo cau 4 Phan III de CK1 Toan 10; co Lan duyet lai."""
    return _c5_dai_dien(socau, 2)


# =====================================================================
# CLAUDE THEM 24/12/2026 - co Lan duyet lai.
# Đưa bộ đề kiểm tra chương 5 (mã 1009-1012, cô Lan đã duyệt đề) vào ngân hàng: cùng đơn vị kiến thức, KHÁC CÁCH HỎI.
#   NB063_MC_A_03, NB085_MC_A_04, TH074_MC_A_02, TH082_MC_A_02, TH082_SA_A_02, VD083_MC_A_02, VD078_MC_A_02,
#   VD078_SA_A_03, TF_A_02 là biến thể; VD077_MC_C / SA_C, VD084_MC_C / SA_C là dạng mới.
# =====================================================================
def _c5n_khac(kq, ung_vien):
    """Ba phương án nhiễu viết trong $...$, đôi một khác nhau và khác đáp số."""
    return ["$%s$" % x for x in _ba_nhieu5(_xx5(kq), [_xx5(v) for v in ung_vien], buoc=lambda t: _xx5(kq + t))]


def L10_C5_B12_NB063_MC_A_03(socau, dang=1):
    r"""Hỏi ngược: cho sai số tuyệt đối, chọn số gần đúng thoả mãn. CLAUDE THEM 24/12/2026 - co Lan duyet lai."""
    cau, gt = "", []
    while len(gt) < socau:
        a, d = random.randint(20, 95), random.randint(2, 8)          # d tính theo phần mười
        if (a, d) in gt:
            continue
        gt.append((a, d))
        dau = random.choice([1, -1])
        dung = round(a + dau * d / 10.0, 2)
        nhieu = [round(a - dau * d / 100.0, 2), round(a - dau * 2 * d / 10.0, 2), round(a + dau * (1 - d / 100.0), 2)]
        debai = (r"Cho số đúng $\overline{a} = %d$. Trong các số gần đúng của $\overline{a}$ sau đây, số nào có sai số tuyệt đối bằng $%s$?"
                 % (a, _xx5(d / 10.0)))
        giai = (r"Sai số tuyệt đối của số gần đúng $a$ là $\Delta_a = \left|\overline{a} - a\right|$." + "\\\\\n" +
                "\\\\\n".join(r"Với $a = %s$: $\Delta_a = \left|%d - %s\right| = %s$." % (_xx5(x), a, _xx5(x), _xx5(abs(a - x)))
                              for x in sorted([dung] + nhieu)) +
                "\\\\\n" + r"Vậy số cần tìm là $%s$." % _xx5(dung))
        cau += MC_SA_answer_text(debai, "$%s$" % _xx5(dung), ["$%s$" % _xx5(x) for x in nhieu], giai, 0, 0, dang)
    return cau


# (câu dẫn, mục đích đúng, ba mục đích sai, lời giải)
_C5N_MUC_DICH = [
    (r"Trong môn Sinh học, học sinh đo chiều cao các cây của một giống rồi tính \textbf{độ lệch chuẩn} của mẫu số liệu thu được. Việc tính độ lệch chuẩn nhằm mục đích gì?",
     r"Đánh giá độ đồng đều về chiều cao của cây",
     [_ml(5, r"Tìm chiều cao của cây cao nhất trong mẫu"), _ml(5, r"Tìm chiều cao xuất hiện ở nhiều cây nhất"), _ml(5, r"Ước lượng chiều cao trung bình của giống cây")],
     r"Độ lệch chuẩn đo mức độ phân tán của số liệu quanh số trung bình: độ lệch chuẩn càng nhỏ thì chiều cao các cây càng đồng đều.\\ "
     r"Chiều cao của cây cao nhất là giá trị lớn nhất; chiều cao xuất hiện ở nhiều cây nhất là mốt; để ước lượng chiều cao trung bình thì dùng số trung bình."),
    (r"Trong môn Địa lí, học sinh ghi lại nhiệt độ trung bình của $12$ tháng ở một địa phương rồi tính \textbf{khoảng biến thiên} của mẫu số liệu thu được. Việc tính khoảng biến thiên nhằm mục đích gì?",
     r"Tìm độ chênh lệch nhiệt độ lớn nhất giữa các tháng",
     [_ml(5, r"Tìm nhiệt độ trung bình trong năm của địa phương đó"), _ml(5, r"Tìm mức nhiệt độ xuất hiện ở nhiều tháng nhất trong năm"), _ml(5, r"Tìm mức nhiệt độ đứng giữa khi xếp theo thứ tự tăng dần")],
     r"Khoảng biến thiên $R = x_{\max} - x_{\min}$ là hiệu giữa nhiệt độ của tháng nóng nhất và tháng lạnh nhất, tức là độ chênh lệch nhiệt độ lớn nhất giữa các tháng.\\ "
     r"Nhiệt độ trung bình trong năm là số trung bình; mức nhiệt độ xuất hiện ở nhiều tháng nhất là mốt; mức nhiệt độ đứng giữa là trung vị."),
    (r"Một cửa hàng ghi lại cỡ của tất cả các đôi giày đã bán trong tháng rồi tìm \textbf{mốt} của mẫu số liệu thu được. Việc tìm mốt nhằm mục đích gì?",
     r"Biết cỡ giày nào bán được nhiều đôi nhất",
     [_ml(5, r"Biết cỡ giày trung bình của khách mua hàng"), _ml(5, r"Biết cỡ giày lớn nhất mà cửa hàng đã bán"), _ml(5, r"Biết các cỡ giày đã bán chênh lệch ra sao")],
     r"Mốt là giá trị xuất hiện nhiều lần nhất trong mẫu số liệu, tức là cỡ giày bán được nhiều đôi nhất.\\ "
     r"Cỡ giày trung bình là số trung bình; cỡ giày lớn nhất là giá trị lớn nhất; mức độ chênh lệch được đo bằng các số đặc trưng đo độ phân tán."),
    (r"Trong giờ thực hành môn Vật lí, học sinh đo chiều dài của một vật nhiều lần rồi lấy \textbf{số trung bình} của các kết quả đo. Việc lấy số trung bình nhằm mục đích gì?",
     r"Giảm sai số của kết quả đo chiều dài",
     [_ml(5, r"Tìm kết quả đo xuất hiện nhiều lần nhất"), _ml(5, r"Tìm độ chênh lệch giữa các lần đo"), _ml(5, r"Tìm kết quả lớn nhất trong các lần đo")],
     r"Các lần đo có thể lệch lên hoặc lệch xuống so với giá trị đúng, khi lấy số trung bình các sai lệch này bù trừ cho nhau nên sai số của kết quả đo giảm.\\ "
     r"Kết quả đo xuất hiện nhiều lần nhất là mốt; độ chênh lệch giữa các lần đo được đo bằng khoảng biến thiên; kết quả lớn nhất là giá trị lớn nhất."),
]


def L10_C5_B14_NB085_MC_A_04(socau, dang=1):
    r"""Hỏi ngược: cho số đặc trưng đã tính trong một tình huống, hỏi tính để làm gì. CLAUDE THEM 24/12/2026 - co Lan duyet lai."""
    cau = ""
    for i in _cd10_chon(len(_C5N_MUC_DICH), socau):
        debai, dung, nhieu, giai = _C5N_MUC_DICH[i]
        cau += _MC_khong_cham(debai, dung, nhieu, giai, 0, 0, dang)
    return cau


def L10_C5_B13_TH074_MC_A_02(socau, dang=1):
    r"""Hỏi ngược: biết Q1 (hoặc Q3), tìm số liệu x còn thiếu trong mẫu đã sắp xếp. CLAUDE THEM 24/12/2026 - co Lan duyet lai."""
    cau, gt = "", []
    while len(gt) < socau:
        n = random.choice([8, 12])
        nua, m = n // 2, n // 4
        X = sorted(random.sample(range(2, 20 + 2 * n), n))
        thu = random.choice([1, 3])
        g = m if thu == 1 else nua + m                                # số liệu thứ g và g + 1 (đếm từ 1) đứng giữa nửa đó
        i = random.choice([g - 1, g])                                 # chỉ số (đếm từ 0) của x
        kia = X[g] if i == g - 1 else X[g - 1]
        duoi, tren = X[i - 1], X[i + 1]
        q = (X[i] + kia) / 2.0
        uv = [v for v in [_ml(6, q), X[i] - 1, X[i] + 1, X[i] - 2, X[i] + 2, X[i] - 3, X[i] + 3] if duoi <= v <= tren and v != X[i]]
        if tuple(X) in gt or len(set(uv)) < 3:                        # nhiễu phải hợp thứ tự của mẫu
            continue
        gt.append(tuple(X))
        khac = sorted(set(uv) - {q})
        uv = [q] * (q in uv) + random.sample(khac, len(khac))
        ten = "Q_%d" % thu
        day = ["$x$" if j == i else "$%d$" % v for j, v in enumerate(X)]
        bon = "; ".join("x" if j == i else "%d" % v for j, v in enumerate(X) if (j < nua) == (thu == 1))
        ps = r"\dfrac{%s}{2}" % ("x + %d" % kia if i == g - 1 else "%d + x" % kia)
        debai = (r"Cho mẫu số liệu đã sắp xếp theo thứ tự không giảm:" + "\n" + r"\begin{center}" + r"\quad ".join(day) + r"\end{center}" + "\n" +
                 r"Biết tứ phân vị $%s = %s$. Giá trị của $x$ là" % (ten, _xx5(q)))
        giai = (r"Mẫu có $%d$ số liệu nên nửa số liệu bên %s gồm $%d$ số liệu: $%s$." % (n, "trái" if thu == 1 else "phải", nua, bon) + "\\\\\n" +
                r"$%s$ là trung vị của nửa này nên $%s = %s$." % (ten, ten, ps) + "\\\\\n" +
                r"Theo giả thiết $%s = %s$, suy ra $x = %s - %d = %d$." % (ps, _xx5(q), _xx5(2 * q), kia, X[i]))
        cau += MC_SA_answer_text(debai, "$%d$" % X[i], _c5n_khac(X[i], uv), giai, 0, 0, dang)
    return cau


def _c5n_do_lech(socau, dang):
    """Khung chung TH082_MC_A_02, SA_A_02: tổng bình phương độ lệch <-> độ lệch chuẩn (không bấm máy trực tiếp được)."""
    cau, gt = "", []
    while len(gt) < socau:
        n, s, xuoi = random.randint(5, 25), random.randint(2, 6), random.choice([True, False])
        T = n * s * s
        if (n, s) in gt or T in (n * s, s) or (dang == 2 and T > 999):
            continue
        gt.append((n, s))
        tong = (r"\left(x_1 - \overline{x}\right)^2 + \left(x_2 - \overline{x}\right)^2 + \cdots + \left(x_{%d} - \overline{x}\right)^2" % n)
        if xuoi:
            debai = (r"Mẫu số liệu $x_1; x_2; \ldots; x_{%d}$ có số trung bình $\overline{x}$ và thoả mãn" % n + "\n" +
                     r"\begin{center}$%s = %d$.\end{center}" % (tong, T) + "\n" + r"Độ lệch chuẩn của mẫu số liệu bằng bao nhiêu?")
            giai = (r"Mẫu có $%d$ số liệu nên phương sai là $s^2 = \dfrac{%d}{%d} = %d$." % (n, T, n, s * s) + "\\\\\n" +
                    r"Độ lệch chuẩn là $s = \sqrt{%d} = %d$." % (s * s, s) + "\\\\\n" + r"Chú ý chia cho $n = %d$, không chia cho $n - 1$." % n)
            kq = s
            nhieu = [_ml(1, "$%d$" % (s * s)), r"$\sqrt{%d}$" % n if math.isqrt(n) ** 2 != n else "$%d$" % (s + n), "$%d$" % (s * n)]
        else:
            debai = (r"Mẫu số liệu $x_1; x_2; \ldots; x_{%d}$ có số trung bình $\overline{x}$ và độ lệch chuẩn $s = %d$. Giá trị của biểu thức" % (n, s) + "\n" +
                     r"\begin{center}$T = %s$\end{center}" % tong + "\n" + r"bằng bao nhiêu?")
            giai = (r"Phương sai của mẫu số liệu là $s^2 = %d^2 = %d$." % (s, s * s) + "\\\\\n" +
                    r"Mẫu có $%d$ số liệu nên $s^2 = \dfrac{T}{%d}$, suy ra $T = %d \cdot %d = %d$." % (n, n, n, s * s, T))
            kq = T
            nhieu = ["$%d$" % v for v in (_ml(1, n * s), _ml(7, (n - 1) * s * s), (n * s) ** 2)]
        if len(set(nhieu + ["$%d$" % kq])) < 4:
            gt.pop()
            continue
        if dang == 2:
            cau += MC_SA_answer_text(debai, "%d" % kq, [x.strip("$") for x in nhieu], giai, 0, 0, 2)
        else:
            cau += MC_SA_answer_text(debai, "$%d$" % kq, nhieu, giai, 0, 0, dang)
    return cau


def L10_C5_B14_TH082_MC_A_02(socau, dang=1):
    r"""Từ tổng bình phương độ lệch tìm độ lệch chuẩn, hoặc ngược lại. CLAUDE THEM 24/12/2026 - co Lan duyet lai."""
    return _c5n_do_lech(socau, dang)


@sa_bon_ki_tu
def L10_C5_B14_TH082_SA_A_02(socau):
    r"""Trả lời ngắn, cùng câu hỏi TH082_MC_A_02. CLAUDE THEM 24/12/2026 - co Lan duyet lai."""
    return _c5n_do_lech(socau, 2)


# (câu dẫn, giá trị nhỏ nhất, giá trị lớn nhất)
_C5N_BC_NHAP = [
    (r"Số cuốn sách mà $9$ lớp quyên góp cho thư viện được ghi lại theo thứ tự không giảm:", 21, 48),
    (r"Số cây mà $9$ chi đoàn trồng được trong một buổi lao động được ghi lại theo thứ tự không giảm:", 12, 38),
    (r"Số bài viết mà $9$ lớp gửi tham gia một cuộc thi được ghi lại theo thứ tự không giảm:", 12, 38),
]


def _c5n_nhap_sai(muc_tieu, hoi, lan_thu=200000):
    """(X, chỉ số, giá trị gõ nhầm, bảng trước/sau). hoi: các số đặc trưng được hỏi; muc_tieu(bộ các số đổi) -> bool."""
    for _ in range(lan_thu):
        dan, lo, hi = random.choice(_C5N_BC_NHAP)
        X = sorted(random.randint(lo, hi) for _ in range(9))
        if len(_mot(X)) != 1 or X.count(_mot(X)[0]) != 2:
            continue
        i = random.randrange(9)
        c, v = divmod(X[i], 10)
        moi = random.choice([10 * v + c, 10 * c + random.randint(0, 9), 10 * random.randint(1, 9) + v])  # đảo hoặc sai một chữ số
        if moi == X[i] or moi < 10:
            continue
        Y = sorted(X[:i] + [moi] + X[i + 1:])
        if len(_mot(Y)) != 1:
            continue
        bang = {}
        for ten, Z in (("truoc", X), ("sau", Y)):
            q1, q2, q3 = _tu_phan_vi(Z)
            bang[ten] = {"tb": _so_trung_binh(Z), "q2": q2, "mot": _mot(Z)[0], "q1": q1, "q3": q3}
        doi = tuple(k for k in hoi if bang["truoc"][k] != bang["sau"][k])
        if muc_tieu(doi):
            return dan, X, X[i], moi, Y, bang, doi
    raise CauHongError("L10_C5_VD077_C: khong sinh duoc mau")


def _c5n_nhap_sai_cau(dang):
    TEN = {"tb": r"số trung bình", "q2": r"trung vị", "mot": r"mốt", "q1": r"tứ phân vị thứ nhất $Q_1$", "q3": r"tứ phân vị thứ ba $Q_3$"}
    PA = {("tb",): r"Chỉ số trung bình", ("tb", "q2"): r"Số trung bình và trung vị",
          ("tb", "mot"): r"Số trung bình và mốt", ("tb", "q2", "mot"): r"Số trung bình, trung vị và mốt"}
    if dang == 2:
        hoi, dem = ("tb", "q2", "mot", "q1", "q3"), random.randint(1, 5)
        bo = _c5n_nhap_sai(lambda d: len(d) == dem, hoi)
    else:
        hoi, dich = ("tb", "q2", "mot"), random.choice(list(PA))
        bo = _c5n_nhap_sai(lambda d: d == dich, hoi)
    dan, X, cu, moi, Y, bang, doi = bo
    debai = (dan + "\n" + r"\begin{center}" + _bang(X) + r"\end{center}" + "\n" +
             r"Khi nhập vào máy tính, một bạn gõ nhầm %s $%d$ thành $%d$, các số còn lại nhập đúng. " % (r"một số" if X.count(cu) > 1 else r"số", cu, moi))
    giai = (r"Mẫu số liệu sau khi nhập nhầm, sắp xếp theo thứ tự không giảm:" + "\\\\\n" + "$" + "; ".join("%d" % y for y in Y) + "$." + "\\\\\n" +
            r"Số trung bình: tổng các số liệu %s $%d$, số các số liệu vẫn là $9$ nên số trung bình thay đổi." % (r"tăng" if moi > cu else r"giảm", abs(moi - cu)))
    for k in hoi[1:]:
        t, s = bang["truoc"][k], bang["sau"][k]
        giai += "\\\\\n" + r"%s: trước là $%s$, sau là $%s$, %s." % (TEN[k][:1].upper() + TEN[k][1:], _xx5(t), _xx5(s), r"thay đổi" if t != s else r"không thay đổi")
    if dang == 2:
        debai += (r"Trong năm số đặc trưng là số trung bình, trung vị, mốt, tứ phân vị thứ nhất và tứ phân vị thứ ba, "
                  r"có bao nhiêu số bị \textbf{thay đổi} do lỗi này?")
        giai += "\\\\\n" + r"Vậy có $%d$ số đặc trưng bị thay đổi." % len(doi)
        return tuple(X), MC_SA_answer_text(debai, "%d" % len(doi), ["%d" % v for v in range(1, 6) if v != len(doi)][:3], giai, 0, 0, 2)
    debai += r"Trong ba số đặc trưng là số trung bình, trung vị, mốt, những số nào bị \textbf{thay đổi} do lỗi này?"
    return tuple(X), MC_SA_answer_text(debai, PA[doi], [v for k, v in PA.items() if k != doi], giai, 0, 0, dang)


def _c5n_lap(socau, ham):
    """Gọi ham() -> (khoá, câu) tới khi đủ socau câu có số liệu khác nhau."""
    gt, cau = set(), ""
    while len(gt) < socau:
        khoa, c = ham()
        if khoa not in gt:
            gt.add(khoa)
            cau += c
    return cau


def L10_C5_B13_VD077_MC_C_01(socau, dang=1):
    r"""Nhập sai một số liệu: số trung bình, trung vị, mốt - những số nào thay đổi. CLAUDE THEM 24/12/2026 - co Lan duyet lai."""
    return _c5n_lap(socau, lambda: _c5n_nhap_sai_cau(dang))


def L10_C5_B13_VD077_SA_C_01(socau):
    r"""Nhập sai một số liệu: trong năm số đặc trưng có bao nhiêu số thay đổi. CLAUDE THEM 24/12/2026 - co Lan duyet lai."""
    return _c5n_lap(socau, lambda: _c5n_nhap_sai_cau(2))


# (câu dẫn, danh từ chung, đơn vị, nhãn trục đứng, đại lượng, giá trị đầu, các bước nhảy)
_C5N_BC_COT = [
    (r"Biểu đồ dưới đây cho biết thời gian giao hàng (đơn vị: phút) của $10$ đơn hàng ở mỗi cửa hàng A, B.", r"Cửa hàng", r"phút", r"Số đơn",
     r"Thời gian giao hàng", (20, 28), (2, 3)),
    (r"Biểu đồ dưới đây cho biết thời gian chạy một chuyến (đơn vị: phút) của $10$ chuyến xe ở mỗi tuyến xe buýt A, B.", r"Tuyến", r"phút", r"Số chuyến",
     r"Thời gian chạy một chuyến", (35, 45), (2, 3)),
    (r"Biểu đồ dưới đây cho biết khối lượng (đơn vị: gam) của $10$ gói kẹo do mỗi máy đóng gói A, B đóng.", r"Máy", r"gam", r"Số gói",
     r"Khối lượng các gói kẹo", (195, 205), (1, 2)),
]


def _c5n_bieu_do_cot(v, f, don_vi, nhan, ten, x0):
    """Một biểu đồ cột đặt lệch phải x0 (cm)."""
    ra = [r"\begin{scope}[shift={(%s,0)}]" % _toa(x0),
          r"\draw[->] (0,0) -- (6.2,0) node[below]{\footnotesize %s};" % don_vi,
          r"\draw[->] (0,0) -- (0,3.6) node[above]{\footnotesize %s};" % nhan]
    for k in range(1, 7):
        ra.append(r"\draw[gray!50,thin] (0,%s) -- (5.6,%s); \node[left] at (0,%s) {\footnotesize $%d$};" % (_toa(k * 0.5), _toa(k * 0.5), _toa(k * 0.5), k))
    for j, (x, c) in enumerate(zip(v, f)):
        ra.append(r"\draw[fill=gray!35] (%s,0) rectangle (%s,%s); \node[below] at (%s,0) {\footnotesize $%d$};"
                  % (_toa(j + 0.45), _toa(j + 1.05), _toa(c * 0.5), _toa(j + 0.75), x))
    ra += [r"\node at (2.9,-0.95) {\small %s};" % ten, r"\end{scope}"]
    return "\n".join(ra)


def _c5n_hai_cot(dang):
    dan, danh_tu, don_vi, nhan, dai_luong, (lo, hi), buoc = random.choice(_C5N_BC_COT)
    dau, b = random.randint(lo, hi), random.choice(buoc)
    v = [dau + b * j for j in range(5)]
    f = {}
    f["A"], f["B"] = random.sample([random.choice([[1, 1, 6, 1, 1], [1, 2, 4, 2, 1]]), random.choice([[2, 2, 2, 2, 2], [3, 1, 2, 1, 3]])], 2)
    ps = {k: _phuong_sai([x for x, c in zip(v, f[k]) for _ in range(c)]) for k in "AB"}
    nho = "A" if ps["A"] < ps["B"] else "B"
    lon = "B" if nho == "A" else "A"
    on_dinh = random.choice([True, False])
    chon = nho if on_dinh else lon
    pa = {(k, d): r"%s %s, vì $s_A %s s_B$" % (danh_tu, k, d) for k in "AB" for d in "<>"}
    that = (chon, "<" if nho == "A" else ">")
    dt = danh_tu[:1].lower() + danh_tu[1:]
    debai = (dan + "\n" + r"\begin{center}" + "\n" + r"\begin{tikzpicture}[>=stealth,x=1cm,y=1cm,scale=1]" + "\n" +
             _c5n_bieu_do_cot(v, f["A"], don_vi, nhan, danh_tu + " A", 0) + "\n" + _c5n_bieu_do_cot(v, f["B"], don_vi, nhan, danh_tu + " B", 8.5) + "\n" +
             r"\end{tikzpicture}" + "\n" + r"\end{center}" + "\n" +
             r"Gọi $s_A$, $s_B$ lần lượt là độ lệch chuẩn của mẫu số liệu về %s A, %s B. %s của %s nào \textbf{%s}, vì sao?"
             % (dt, dt, dai_luong, dt, r"ổn định hơn" if on_dinh else r"biến động nhiều hơn"))
    dong = []
    for k in "AB":
        s = math.sqrt(ps[k])
        tu = " + ".join(r"%d \cdot \left(%d - %d\right)^2" % (c, x, v[2]) for x, c in zip(v, f[k]))
        dong.append(r"$s_%s^2 = \dfrac{%s}{10} = %s$, $s_%s %s %s$." % (k, tu, _xx5(ps[k]), k, "=" if _dep(s) else r"\approx", _xx5(s)))
    giai = (r"Hai mẫu có cùng số trung bình $\overline{x}_A = \overline{x}_B = %d$ và cùng khoảng biến thiên $R = %d$ nên cần so sánh độ lệch chuẩn." % (v[2], 4 * b) +
            "\\\\\n" + "\\\\\n".join(dong) + "\\\\\n" +
            r"Vì $s_A %s s_B$ nên %s %s ổn định hơn, %s %s biến động nhiều hơn." % (that[1], dt, nho, dt, lon) + "\\\\\n" +
            r"Có thể nhận ra từ biểu đồ: số liệu càng tập trung gần số trung bình thì độ lệch chuẩn càng nhỏ.")
    return (dan, dau, b, on_dinh), MC_SA_answer_text(debai, pa[that], [_ml((1 if k[1] == that[1] else 3 if k[0] == that[0] else 2), x, True) for k, x in pa.items() if k != that], giai, 0, 0, dang)


def L10_C5_B14_VD083_MC_A_02(socau, dang=1):
    r"""Đọc hai biểu đồ cột (cùng số trung bình, cùng khoảng biến thiên), so sánh độ lệch chuẩn. CLAUDE THEM 24/12/2026 - co Lan duyet lai."""
    return _c5n_lap(socau, lambda: _c5n_hai_cot(dang))


def _c5n_dem_so_nguyen(dang):
    """Cho phần hộp, đếm số nguyên trong đoạn [a; b] nếu xuất hiện thì là giá trị bất thường."""
    while True:
        a = 5 * random.randint(1, 6)
        b = a + random.choice([45, 50])
        q1 = random.randint(a + 12, a + 30)
        d = random.randint(7, 12)
        q3 = q1 + d
        q2 = random.randint(q1 + 3, q3 - 3)                           # cách nhau đủ rộng để kí hiệu Q_1, Q_2, Q_3 không dính nhau
        duoi, tren = q1 - 1.5 * d, q3 + 1.5 * d
        T = [x for x in range(a, b + 1) if x < duoi]
        P = [x for x in range(a, b + 1) if x > tren]
        if len(T) >= 2 and len(P) >= 2:
            break
    k = len(T) + len(P)

    def ke(S, o):
        ds = "; ".join("%d" % x for x in S) if len(S) <= 3 else r"%d; %d; \ldots; %d" % (S[0], S[1], S[-1])
        return r"Các số nguyên thuộc đoạn $\left[%d; %d\right]$ và %s là $%s$, có $%d$ số." % (a, b, o, ds, len(S))

    debai = (r"Một mẫu số liệu gồm các số nguyên thuộc đoạn $\left[%d; %d\right]$ và có phần hộp của biểu đồ hộp như hình vẽ dưới đây." % (a, b) + "\n" +
             r"\begin{center}" + "\n" + _c5_hinh_hop_diem([a, b], q1, q2, q3, cham=False) + "\n" + r"\end{center}" + "\n" +
             r"Có bao nhiêu số nguyên thuộc đoạn $\left[%d; %d\right]$ mà nếu xuất hiện trong mẫu số liệu này thì số đó là giá trị bất thường (giá trị ngoại lệ)?" % (a, b))
    giai = (r"Hai cạnh của hộp cho $Q_1 = %d$, $Q_3 = %d$ nên $\Delta_Q = %d - %d = %d$." % (q1, q3, q3, q1, d) + "\\\\\n" +
            r"Giá trị bất thường là giá trị nhỏ hơn $Q_1 - 1{,}5\Delta_Q = %s$ hoặc lớn hơn $Q_3 + 1{,}5\Delta_Q = %s$." % (_xx5(duoi), _xx5(tren)) + "\\\\\n" +
            ke(T, r"nhỏ hơn $%s$" % _xx5(duoi)) + "\\\\\n" + ke(P, r"lớn hơn $%s$" % _xx5(tren)) + "\\\\\n" + r"Vậy có $%d + %d = %d$ số thoả mãn." % (len(T), len(P), k))
    # nhiễu: tính cả hai mốc, chỉ đếm một phía, đếm mọi số ngoài hộp
    uv = [k + 2, _ml(2, len(P)), _ml(2, len(T)), _ml(3, (q1 - a) + (b - q3))]
    nhieu = _c5n_khac(k, uv)
    kq = "$%d$" % k
    if dang == 2:
        kq, nhieu = "%d" % k, [x.strip("$") for x in nhieu]
    return (a, b, q1, q3), MC_SA_answer_text(debai, kq, nhieu, giai, 0, 0, dang)


def L10_C5_B13_VD078_MC_A_02(socau, dang=1):
    r"""Từ phần hộp, đếm số nguyên trong đoạn cho trước sẽ là giá trị bất thường. CLAUDE THEM 24/12/2026 - co Lan duyet lai."""
    return _c5n_lap(socau, lambda: _c5n_dem_so_nguyen(dang))


def L10_C5_B13_VD078_SA_A_03(socau):
    r"""Trả lời ngắn, cùng câu hỏi VD078_MC_A_02. CLAUDE THEM 24/12/2026 - co Lan duyet lai."""
    return _c5n_lap(socau, lambda: _c5n_dem_so_nguyen(2))


# (câu dẫn, tên gọi ngày/đối tượng được coi là bình thường, câu quy ước, số trung bình thử, độ lệch chuẩn thử)
_C5N_BC_KHOANG = [
    (r"Số khách đến một quán phở trong $20$ ngày được ghi lại như sau:", r"Chủ quán coi", r"số khách", (55, 65), (9, 14)),
    (r"Số lượt mượn sách ở thư viện trường trong $20$ ngày được ghi lại như sau:", r"Cô thủ thư coi", r"số lượt mượn", (40, 60), (8, 12)),
    (r"Số ổ bánh mì một tiệm bánh bán được trong $20$ ngày được ghi lại như sau:", r"Chủ tiệm coi", r"số ổ bánh bán được", (60, 75), (9, 14)),
]


def _c5n_quanh_tb(dang, lan_thu=200000):
    """20 số liệu chưa sắp xếp, số trung bình và độ lệch chuẩn nguyên: đếm số liệu thuộc đoạn [tb - s; tb + s]."""
    for _ in range(lan_thu):
        dan, ai, dai_luong, tbs, ss = random.choice(_C5N_BC_KHOANG)
        mu, sig = random.randint(*tbs), random.randint(*ss)
        X = [int(round(random.gauss(mu, sig))) for _ in range(19)]
        X.append(20 * mu - sum(X))                                    # để số trung bình nguyên
        tong2 = sum((x - mu) ** 2 for x in X)
        s = math.isqrt(tong2 // 20)
        if tong2 != 20 * s * s or s < 7 or min(X) < 15 or max(X) > 99 or len(set(X)) < 14:
            continue
        lo, hi = mu - s, mu + s
        if lo in X or hi in X:
            continue
        Z = sorted(X)
        trong = [x for x in Z if lo < x < hi]
        c = len(trong)
        if 10 <= c <= 16:
            break
    else:
        raise CauHongError("L10_C5_VD084_C: khong sinh duoc mau")
    random.shuffle(X)
    debai = (dan + "\n" + _c5_bang_tho(X, 2) + "\n" +
             r"Gọi $\overline{x}$ và $s$ lần lượt là số trung bình và độ lệch chuẩn của mẫu số liệu trên. %s một ngày là ``ngày bình thường'' nếu %s của ngày đó "
             r"thuộc đoạn $\left[\overline{x} - s; \overline{x} + s\right]$. Có bao nhiêu ngày bình thường trong $20$ ngày trên?" % (ai, dai_luong))
    giai = (r"Sắp xếp mẫu số liệu theo thứ tự không giảm:" + "\\\\\n" + "$" + "; ".join("%d" % z for z in Z) + "$." + "\\\\\n" +
            r"Số trung bình: $\overline{x} = \dfrac{%d}{20} = %d$." % (sum(X), mu) + "\\\\\n" +
            r"Phương sai: $s^2 = \dfrac{1}{20}\left(x_1^2 + x_2^2 + \cdots + x_{20}^2\right) - \overline{x}^2 = \dfrac{%d}{20} - %d^2 = %d$, suy ra độ lệch chuẩn $s = %d$."
            % (sum(x * x for x in X), mu, s * s, s) + "\\\\\n" +
            r"Đoạn $\left[\overline{x} - s; \overline{x} + s\right] = \left[%d; %d\right]$." % (lo, hi) + "\\\\\n" +
            r"Các số liệu thuộc đoạn này là: $%s$." % "; ".join("%d" % x for x in trong) + "\\\\\n" + r"Vậy có $%d$ ngày bình thường." % c)
    nhieu = random.sample([v for v in (c - 2, c - 1, c + 1, c + 2) if v != c], 3)
    if dang == 2:
        return tuple(Z), MC_SA_answer_text(debai, "%d" % c, ["%d" % v for v in nhieu], giai, 0, 0, 2)
    return tuple(Z), MC_SA_answer_text(debai, "$%d$" % c, ["$%d$" % v for v in nhieu], giai, 0, 0, dang)


def L10_C5_B14_VD084_MC_C_01(socau, dang=1):
    r"""20 số liệu chưa sắp xếp: đếm số liệu thuộc đoạn [tb - s; tb + s]. CLAUDE THEM 24/12/2026 - co Lan duyet lai."""
    return _c5n_lap(socau, lambda: _c5n_quanh_tb(dang))


def L10_C5_B14_VD084_SA_C_01(socau):
    r"""Trả lời ngắn, cùng dạng VD084_MC_C_01. CLAUDE THEM 24/12/2026 - co Lan duyet lai."""
    return _c5n_lap(socau, lambda: _c5n_quanh_tb(2))


_TF5_BOI_CANH_THI = [
    (r"Số câu trả lời đúng của $%d$ học sinh trong một cuộc thi đố vui được cho trong bảng tần số sau:",
     r"Số câu trả lời đúng", (2, 3, 4, 5), (20, 25, 40)),
]


def _tf5_d_diem(d):
    """d) VDC - đổi số câu trả lời đúng x thành số điểm y = kx + c: các số đặc trưng của mẫu số điểm."""
    k, c = random.choice([2, 3, 4]), random.choice([5, 10, 15, 20])
    mo = (r"Ban tổ chức tính điểm như sau: mỗi học sinh được tặng $%d$ điểm khi bắt đầu thi, sau đó mỗi câu trả lời đúng được cộng $%d$ điểm. "
          r"Khi đó, " % (c, k))
    cuoi = r"%s của mẫu số liệu về \textbf{số điểm} của " + "$%d$" % d["n"] + r" học sinh bằng $%s$"
    goc = r"học sinh trả lời đúng $x$ câu được $y = %dx + %d$ điểm" % (k, c)
    dung, sai = [], []
    for ten, v in ((r"số trung bình", d["tb"]), (r"trung vị", d["q2"]), (r"mốt", d["mot"])):
        gi = goc + r" nên %s cũng được nhân với $%d$ rồi cộng thêm $%d$: $%d \cdot %s + %d = %s$." % (ten, k, c, k, _xx5(v), c, _xx5(k * v + c))
        dung.append((mo + cuoi % (ten, _xx5(k * v + c)), gi))
        sai.append((_ml(5, mo + cuoi % (ten, _xx5(k * v))), gi))
    for ten, v in ((r"khoảng biến thiên", d["R"]), (r"khoảng tứ phân vị", d["dq"])):
        gi = goc + r"; cộng thêm $%d$ không làm thay đổi %s, chỉ phép nhân làm nó gấp $%d$ lần: $%d \cdot %s = %s$." % (c, ten, k, k, _xx5(v), _xx5(k * v))
        dung.append((mo + cuoi % (ten, _xx5(k * v)), gi))
        sai.append((_ml(3, mo + cuoi % (ten, _xx5(k * v + c))), gi))
    ps = d["ps"]
    gi = (goc + r" nên $\overline{y} = %d\overline{x} + %d$ và $y - \overline{y} = %d\left(x - \overline{x}\right)$. "
          r"Do đó cộng thêm $%d$ không làm thay đổi phương sai, còn nhân với $%d$ làm phương sai gấp $%d^2$ lần: $%d \cdot %s = %s$."
          % (k, c, k, c, k, k, k * k, _xx5(ps), _xx5(k * k * ps)))
    dung.append((mo + cuoi % (r"phương sai", _xx5(k * k * ps)), gi))
    sai += [(_ml(4, mo + cuoi % (r"phương sai", _xx5(k * ps))), gi), (_ml(3, mo + cuoi % (r"phương sai", _xx5(k * k * ps + c))), gi)]
    return _tf5_y(dung, sai)


def L10_C5_TF_A_02(socau, socot=1):
    r"""Đúng/Sai - bảng tần số số câu trả lời đúng; ý d) đổi số câu đúng thành số điểm. CLAUDE THEM 24/12/2026 - co Lan duyet lai."""
    def mot_cau():
        d = _tf5_mau(_TF5_BOI_CANH_THI)
        g = _tf5_giai(d)
        ds_abcd = (
            _tf5_a(d, g),      # a) NB - bài 13
            _tf5_b(d, g),      # b) TH - bài 14
            _tf5_c13(d, g),    # c) VD - bài 13
            _tf5_d_diem(d))    # d) VDC - đổi sang số điểm, cả hai bài
        return (tuple(d["xs"]), tuple(d["ms"])), TF_baitoan_du(_tf5_de(d), ds_abcd, 0, 0, socot)
    return _c5n_lap(socau, mot_cau)


# ----- MÃ LỖI (cô Lan 29/12/2026): xem gan_ma.py, bảng data/ma_loi/L10_C5.json -----
gan_ma.ap_dung(globals(), r"^L10_C5_.*_\d\d$")


# ----- CLAUDE 29/12/2026 (co Lan): doi cau dan ngau nhien ngay trong ID, xem cach_hoi_chung.py -----
from cach_hoi_chung import ap_dung_chung

ap_dung_chung(globals(), r"^L10_C5_.*_\d\d$")
