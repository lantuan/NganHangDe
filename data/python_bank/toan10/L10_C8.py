# ==========================================================
# CHƯƠNG 8 (lớp 10): ĐẠI SỐ TỔ HỢP
#   Bài 23. Quy tắc đếm
#   Bài 24. Hoán vị, chỉnh hợp, tổ hợp
#   Bài 25. Nhị thức Newton
#
# Nguồn: tệp LopXChuong8.py của cô Lan, chuyển sang chuẩn ngân hàng
# (đổi tên hàm theo ID, bỏ lệnh gọi ở mức mô-đun, sửa lỗi LaTeX).
# Những dạng tệp của cô chưa có thì viết mới, đều ghi rõ CLAUDE THEM.
#
# RÀNG BUỘC: nhị thức Newton lớp 10 CHỈ tới n = 4 và n = 5 (SGK KNTT).
# ==========================================================
import itertools
import math
import random
from fractions import Fraction

from num2words import num2words
from sympy import Symbol, expand, latex

from math_type import *
from sa_bon_ki_tu import sa_bon_ki_tu  # trả lời ngắn: đáp số tối đa 4 kí tự (cô Lan 28/10/2026)
from DefChung import calculate_coefficient, calculate_permutations
from cach_hoi import mot_cach as mot_cach8      # chọn ngẫu nhiên một cách viết câu dẫn


def _hv(n):
    """Số hoán vị của n phần tử."""
    return math.factorial(n)


def _ba_nhieu8(dapso, ung_vien, buoc=None):
    """Ba phương án nhiễu đôi một khác nhau và khác đáp số."""
    ds = []
    for v in ung_vien:
        if v != dapso and v not in ds:
            ds.append(v)
        if len(ds) == 3:
            return ds
    k = 1
    while len(ds) < 3:
        v = buoc(k) if buoc else k
        if v != dapso and v not in ds:
            ds.append(v)
        k += 1
    return ds


def _ma8(dapso, nhieu, uu_tien=False):
    """MÃ LỖI (29/12/2026, bảng data/ma_loi/L10_C8.json, cô Lan duyệt lại). nhieu: giá trị hoặc cặp (giá trị, mã NN).
    Trả (danh sách giá trị, {giá trị: mã}). Một giá trị ứng với hai lỗi khác nhau thì KHÔNG gắn mã (chỉ gắn khi chắc chắn).
    uu_tien: đưa giá trị có mã lên trước (câu trả lời ngắn chỉ giữ ba giá trị)."""
    gt, ma = [], {}
    for x in nhieu:
        v, k = x if isinstance(x, tuple) else (x, None)
        if v == dapso:
            continue
        if v not in gt:
            gt.append(v)
            ma[v] = k
        elif k is not None and ma[v] is None:
            ma[v] = k
        elif k is not None and ma[v] != k:
            ma[v] = 0
    if uu_tien:
        gt.sort(key=lambda v: not ma[v])
    return gt, {v: k for v, k in ma.items() if k}


def _gan8(v, ma, khuon="%s"):
    """Chuỗi phương án nhiễu, kèm mã lỗi nếu có."""
    return loi(ma[v], khuon % v) if v in ma else (khuon % v if khuon != "%s" else v)


def _cach(n):
    """Viết số cách kèm đơn vị, dùng chung cho phần đếm."""
    return "$%d$ cách" % n


# =====================================================================
# BÀI 23. QUY TẮC ĐẾM
# =====================================================================

# Hiểu quy tắc CỘNG (các phương án loại trừ nhau, "hoặc") và quy tắc NHÂN (làm lần lượt đủ các công đoạn, "và").
# Cô Lan 29/12/2026: không hỏi "tình huống nào dùng quy tắc cộng"; cho số cụ thể, phương án để nguyên 5 + 7, 5 . 7.
TINH_HUONG_CONG2 = [
    r"Trên giá có $%d$ quyển sách Toán và $%d$ quyển sách Ngữ văn, các quyển sách đôi một khác nhau. Bạn Lan chọn một quyển để đọc.",
    r"Từ nhà đến trường, bạn Nam có thể đi bằng một trong $%d$ tuyến xe buýt hoặc một trong $%d$ con đường dành cho xe đạp. Bạn Nam chọn một cách đi.",
    r"Tổ 1 có $%d$ bạn, tổ 2 có $%d$ bạn. Cô giáo chọn một bạn thuộc một trong hai tổ đi dự đại hội.",
    r"Một quán có $%d$ loại trà và $%d$ loại nước ép. Một khách gọi đúng một loại đồ uống.",
]
TINH_HUONG_CONG3 = [
    r"Một thư viện có $%d$ cuốn truyện, $%d$ cuốn sách tham khảo và $%d$ cuốn tạp chí, các cuốn đôi một khác nhau. Bạn Hà mượn đúng một cuốn.",
    r"Câu lạc bộ có $%d$ bạn khối 10, $%d$ bạn khối 11 và $%d$ bạn khối 12. Cần chọn một bạn làm chủ nhiệm câu lạc bộ.",
    r"Có $%d$ chuyến máy bay, $%d$ chuyến tàu hoả và $%d$ chuyến xe khách từ tỉnh này đến tỉnh kia trong ngày. Bác An chọn một chuyến để đi.",
]
TINH_HUONG_NHAN2 = [
    r"Bạn Lan có $%d$ chiếc áo và $%d$ chiếc quần, các chiếc đôi một khác nhau. Bạn chọn một bộ gồm một áo và một quần.",
    r"Từ nhà bạn Nam đến thư viện có $%d$ con đường, từ thư viện đến trường có $%d$ con đường. Bạn Nam đi từ nhà đến trường, bắt buộc qua thư viện.",
    r"Đội cầu lông của lớp 10A có $%d$ bạn, của lớp 10B có $%d$ bạn. Cần chọn một đôi thi cầu lông gồm một bạn lớp 10A và một bạn lớp 10B.",
    r"Một mã số gồm một chữ cái chọn từ $%d$ chữ cái, tiếp theo là một chữ số chọn từ $%d$ chữ số. Bạn Hà lập một mã số như thế.",
]
TINH_HUONG_NHAN3 = [
    r"Thực đơn có $%d$ món khai vị, $%d$ món chính và $%d$ món tráng miệng. Một khách chọn một bữa ăn gồm đủ ba món, mỗi loại một món.",
    r"Một cửa hàng có $%d$ kiểu mặt đồng hồ, $%d$ kiểu dây và $%d$ màu kim. Một khách chọn một chiếc đồng hồ gồm một kiểu mặt, một kiểu dây và một màu kim.",
    r"Một đề kiểm tra gồm một câu dễ, một câu trung bình và một câu khó, lần lượt chọn từ $%d$ câu dễ, $%d$ câu trung bình và $%d$ câu khó.",
]
HOI_DEM = [r"Biểu thức nào sau đây cho biết số cách chọn?", r"Số cách thực hiện là", r"Có bao nhiêu cách thực hiện?"]


def _quy_tac_dem(socau, dang, cong, ly_do):
    """Chọn biểu thức đếm đúng (chưa tính) theo quy tắc cộng hoặc quy tắc nhân, hai hoặc ba nhóm."""
    da_co, cauTN = [], ""
    while len(da_co) < socau:
        ba = random.randint(0, 1)
        a, b, c = random.sample(range(3, 10), 3)
        if ba:
            tinh_huong = random.choice(TINH_HUONG_CONG3 if cong else TINH_HUONG_NHAN3) % (a, b, c)
            tong, tich = r"$%d + %d + %d$" % (a, b, c), r"$%d\cdot %d\cdot %d$" % (a, b, c)
            khac = [(r"$%d\cdot %d + %d$" % (a, b, c), a * b + c), (r"$%d + %d\cdot %d$" % (a, b, c), a + b * c),
                    (r"$(%d + %d)\cdot %d$" % (a, b, c), (a + b) * c)]
            gia_tri = {"tong": a + b + c, "tich": a * b * c}
        else:
            tinh_huong = random.choice(TINH_HUONG_CONG2 if cong else TINH_HUONG_NHAN2) % (a, b)
            tong, tich = r"$%d + %d$" % (a, b), r"$%d\cdot %d$" % (a, b)
            khac = [(r"$%d^{%d}$" % (a, b), a ** b), (r"$%d^{%d}$" % (b, a), b ** a),
                    (r"$%d! + %d!$" % (a, b), math.factorial(a) + math.factorial(b)),
                    (r"$%d!\cdot %d!$" % (a, b), math.factorial(a) * math.factorial(b))]
            gia_tri = {"tong": a + b, "tich": a * b}
        dung, sai = (tong, tich) if cong else (tich, tong)
        nhieu, da_dung = [loi(1, sai)], list(gia_tri.values())
        for x, v in random.sample(khac, len(khac)):
            if v not in da_dung and len(nhieu) < 3:
                nhieu.append(loi(2 if ba else 3, x))
                da_dung.append(v)
        debai = tinh_huong + " " + random.choice(HOI_DEM)
        if len(nhieu) < 3 or tinh_huong in da_co:
            continue
        da_co.append(tinh_huong)
        cauTN += MC_SA_answer_text(debai, dung, nhieu, ly_do % dung, 0, 0, dang)
    return cauTN


def L10_C8_B23_TH125_MC_A_01(socau, dang=1):
    """Hiểu quy tắc cộng: chọn biểu thức đếm đúng, không tính ra."""
    return _quy_tac_dem(
        socau, dang, True,
        r"Chỉ chọn \textbf{một} trong các nhóm, chọn xong là hoàn thành công việc, các nhóm không có phần chung "
        r"nên dùng quy tắc cộng. Số cách là %s.")


def L10_C8_B23_TH126_MC_A_01(socau, dang=1):
    """Hiểu quy tắc nhân: chọn biểu thức đếm đúng, không tính ra."""
    return _quy_tac_dem(
        socau, dang, False,
        r"Phải làm \textbf{lần lượt đủ} các công đoạn mới hoàn thành công việc nên dùng quy tắc nhân. Số cách là %s.")


# ---------------------------------------------------------------------
# KHUNG CHUNG NHIỀU TÌNH HUỐNG (CLAUDE 29/12/2026, cô Lan cho tự nghĩ thêm; cô duyệt lại). Mỗi ID có một danh sách
# KIỂU CÂU; một lần ra nhiều mã đề thì xoay vòng hết các kiểu rồi mới lặp, số liệu trong mỗi kiểu ngẫu nhiên.
# Mỗi kiểu là một hàm không tham số, trả về (đề, đáp số, các giá trị nhiễu, lời giải) hoặc thêm hình ở cuối.
# ---------------------------------------------------------------------
XD8 = "\\\\\n"                      # xuống dòng trong lời giải
DAU8 = "{,}"                        # dấu thập phân


def _xoay8(n):
    """Dãy chỉ mục 0..n-1 xáo ngẫu nhiên, hết một vòng mới lặp lại."""
    while True:
        yield from random.sample(range(n), n)


def _cau8(socau, cac_kieu, dang):
    """Sinh socau câu trắc nghiệm (dang=1) hoặc trả lời ngắn (dang=2), đề đôi một khác nhau."""
    xoay, da_co, cau, thu = _xoay8(len(cac_kieu)), set(), "", 0
    while len(da_co) < socau:
        thu += 1
        if thu > 300 * socau:
            raise CauHongError("Chuong 8: khong sinh du %d cau khac nhau" % socau)
        de, kq, nhieu, giai, hinh = (tuple(cac_kieu[next(xoay)]()) + (0,))[:5]
        if de in da_co or (dang == 2 and len(str(kq)) > 4):       # trả lời ngắn: tối đa 4 kí tự
            continue
        da_co.add(de)
        gia_tri, ma = _ma8(kq, nhieu, uu_tien=dang == 2)
        nhieu = _ba_nhieu8(kq, [x for x in gia_tri if x != 0], buoc=lambda t: kq + 3 * t)
        if dang == 2:
            cau += MC_SA_answer_const(de, kq, [_gan8(x, ma) for x in nhieu], giai, hinh, 0, 2)
        else:
            cau += MC_SA_answer_text(de, "$%d$" % kq, [_gan8(x, ma, "$%d$") for x in nhieu], giai, hinh, 0, dang)
    return cau


def _cong_chuoi(ds):
    return " + ".join(str(x) for x in ds)


def _nhan_chuoi(ds):
    return r"\cdot ".join(str(x) for x in ds)


# (đề, tên từng phương án, khoảng số liệu)
TH127_CHON_MOT = [
    (r"Một lớp có $%d$ học sinh nam và $%d$ học sinh nữ. Giáo viên cần chọn $1$ học sinh của lớp đi dự đại hội đoàn trường. Hỏi có bao nhiêu cách chọn?",
     [r"chọn một bạn nam", r"chọn một bạn nữ"], (12, 25)),
    (r"Một kệ sách có $%d$ quyển tiểu thuyết và $%d$ quyển truyện tranh, các quyển đôi một khác nhau. Bạn Mai mượn đúng một quyển. Hỏi có bao nhiêu cách chọn?",
     [r"mượn một quyển tiểu thuyết", r"mượn một quyển truyện tranh"], (11, 30)),
    (r"Một quán có $%d$ loại trà sữa, $%d$ loại sinh tố và $%d$ loại nước ép. Bạn Huy gọi đúng một loại đồ uống. Hỏi có bao nhiêu cách chọn?",
     [r"gọi một loại trà sữa", r"gọi một loại sinh tố", r"gọi một loại nước ép"], (4, 12)),
    (r"Một cửa hàng có $%d$ mẫu xe đạp địa hình, $%d$ mẫu xe đạp đường phố và $%d$ mẫu xe đạp gấp. Bác Tâm mua một chiếc xe. Hỏi có bao nhiêu cách chọn?",
     [r"mua một xe đạp địa hình", r"mua một xe đạp đường phố", r"mua một xe đạp gấp"], (3, 12)),
    (r"Danh sách đề tài của một cuộc thi khoa học kĩ thuật gồm $%d$ đề tài Toán học, $%d$ đề tài Tin học và $%d$ đề tài Sinh học. Mỗi thí sinh đăng kí đúng một đề tài. Hỏi một thí sinh có bao nhiêu cách đăng kí?",
     [r"đăng kí một đề tài Toán học", r"đăng kí một đề tài Tin học", r"đăng kí một đề tài Sinh học"], (5, 15)),
    (r"Một vườn hoa có $%d$ giống hoa hồng và $%d$ giống hoa lan. Cô Hoa chọn một giống hoa trong vườn để nhân giống. Hỏi có bao nhiêu cách chọn?",
     [r"chọn một giống hoa hồng", r"chọn một giống hoa lan"], (8, 25)),
]
TH127_NGUOC = [
    r"Một lớp có $%d$ học sinh nam và một số học sinh nữ. Biết rằng có $%d$ cách chọn một học sinh của lớp làm lớp trưởng. Số học sinh nữ của lớp là bao nhiêu?",
    r"Một quán ăn chỉ bán cơm và phở, trong đó có $%d$ món cơm. Biết rằng một khách có $%d$ cách gọi đúng một món. Quán có bao nhiêu món phở?",
]


def _kieu_cong(mau):
    de, ten, (lo, hi) = mau
    ds = random.sample(range(lo, hi + 1), len(ten))
    kq = sum(ds)
    giai = (r"Mỗi cách chọn thuộc đúng một trong các phương án sau, các phương án không có phần chung nên dùng quy tắc cộng."
            + "".join(XD8 + r"$\bullet$ Phương án %s: $%d$ cách." % c for c in zip(ten, ds))
            + XD8 + r"Vậy số cách là $%s = %d$." % (_cong_chuoi(ds), kq))
    return de % tuple(ds), kq, [(math.prod(ds), 1), (kq - ds[0], 2), (abs(ds[0] - ds[1]), 3), kq + 2], giai


def _kieu_cong_nguoc(de):
    a = random.randint(12, 24)
    b = random.choice([x for x in range(11, 25) if x != a])
    giai = (r"Gọi số cần tìm là $x$. Theo quy tắc cộng, tổng số cách chọn là $%d + x$." % a
            + XD8 + r"Ta có $%d + x = %d$, suy ra $x = %d - %d = %d$." % (a, a + b, a + b, a, b))
    return de % (a, a + b), b, [(2 * a + b, 4), (a, 5), b + 1, b - 1], giai


def L10_C8_B23_TH127_MC_A_01(socau, dang=1):
    """Đếm số cách chọn bằng quy tắc cộng: sáu tình huống hai hoặc ba phương án, hai tình huống hỏi ngược.

    CLAUDE 29/12/2026: thêm tình huống (trước chỉ có một) - co Lan duyet lai.
    """
    return _cau8(socau, [lambda m=m: _kieu_cong(m) for m in TH127_CHON_MOT]
                 + [lambda m=m: _kieu_cong_nguoc(m) for m in TH127_NGUOC], dang)


# Chọn hai phần tử CÙNG LOẠI (đề, loại thứ nhất, loại thứ hai). Mẫu đầu là bài gốc của cô Lan.
TH127_CUNG_LOAI = [
    (r"Bạn %s có $%d$ viên bi xanh và $%d$ viên bi đỏ, các viên bi đôi một khác nhau. Có bao nhiêu cách chọn ra đúng hai viên bi \textbf{cùng màu}?",
     r"hai viên bi xanh", r"hai viên bi đỏ"),
    (r"Trên kệ của bạn %s có $%d$ quyển sách Toán và $%d$ quyển sách Ngữ văn, các quyển sách đôi một khác nhau. Có bao nhiêu cách lấy ra hai quyển sách \textbf{cùng môn}?",
     r"hai quyển sách Toán", r"hai quyển sách Ngữ văn"),
    (r"Đội văn nghệ do bạn %s làm đội trưởng có $%d$ bạn nam và $%d$ bạn nữ. Có bao nhiêu cách chọn hai bạn \textbf{cùng giới tính} của đội để cùng dẫn chương trình?",
     r"hai bạn nam", r"hai bạn nữ"),
    (r"Bạn %s cắm hoa từ $%d$ bông hồng và $%d$ bông cúc, các bông hoa đôi một khác nhau. Có bao nhiêu cách chọn ra hai bông hoa \textbf{cùng loại}?",
     r"hai bông hồng", r"hai bông cúc"),
    (r"Bạn %s có một hộp gồm $%d$ tấm thẻ ghi số chẵn và $%d$ tấm thẻ ghi số lẻ, các số trên thẻ đôi một khác nhau. Có bao nhiêu cách rút ra hai tấm thẻ mà \textbf{tổng hai số trên thẻ là số chẵn}?",
     r"hai thẻ ghi số chẵn", r"hai thẻ ghi số lẻ"),
    (r"Câu lạc bộ cờ vua của bạn %s có $%d$ thành viên khối $10$ và $%d$ thành viên khối $11$. Có bao nhiêu cách chọn hai thành viên \textbf{cùng khối} để đấu một ván cờ giao hữu?",
     r"hai thành viên khối $10$", r"hai thành viên khối $11$"),
]


def _kieu_cung_loai(mau):
    de, l1, l2 = mau
    ten = random.choice(["Hùng", "Hà", "Tuấn", "Lan", "Minh"])
    a, b = random.randint(5, 12), random.randint(5, 12)
    ca, cb = math.comb(a, 2), math.comb(b, 2)
    giai = (r"Có hai phương án không có phần chung nên dùng quy tắc cộng."
            + XD8 + r"$\bullet$ Chọn %s: $C_{%d}^{2} = %d$ cách." % (l1, a, ca)
            + XD8 + r"$\bullet$ Chọn %s: $C_{%d}^{2} = %d$ cách." % (l2, b, cb)
            + XD8 + r"Vậy số cách chọn là $%d + %d = %d$." % (ca, cb, ca + cb))
    return de % (ten, a, b), ca + cb, [(ca * cb, 1), (a * b, 6), (math.comb(a + b, 2), 7), 2 * (ca + cb)], giai


def L10_C8_B23_TH127_SA_A_01(socau):
    r"""Số cách chọn theo quy tắc cộng - chọn hai phần tử cùng loại.

    Bài gốc của cô Lan (K10_8_23_2_Ngan_1_NB, hai viên bi cùng màu) là mẫu đầu tiên;
    CLAUDE 29/12/2026 thêm năm tình huống cùng cách giải - co Lan duyet lai.
    """
    return _cau8(socau, [lambda m=m: _kieu_cung_loai(m) for m in TH127_CUNG_LOAI], 2)


# (đề, tên từng công đoạn, khoảng số liệu)
TH128_CONG_DOAN = [
    (r"Một cửa hàng có $%d$ loại áo và $%d$ loại quần. Một khách muốn mua một bộ gồm \textbf{một áo và một quần}. Hỏi khách đó có bao nhiêu cách chọn?",
     [r"chọn áo", r"chọn quần"], (4, 12)),
    (r"Một phòng chiếu phim có $%d$ dãy ghế, mỗi dãy có $%d$ ghế. Mỗi ghế được dán một nhãn gồm tên dãy và số thứ tự của ghế trong dãy. Cần làm bao nhiêu nhãn khác nhau?",
     [r"chọn tên dãy", r"chọn số thứ tự của ghế"], (8, 16)),
    (r"Một quầy kem có $%d$ vị kem, $%d$ loại ốc quế và $%d$ loại hạt rắc. Một cây kem gồm một vị, một loại ốc quế và một loại hạt rắc. Quầy có thể làm bao nhiêu cây kem khác nhau?",
     [r"chọn vị kem", r"chọn ốc quế", r"chọn hạt rắc"], (3, 9)),
    (r"Khi đặt mua một mẫu máy tính, khách chọn một trong $%d$ loại bộ xử lí, một trong $%d$ mức bộ nhớ và một trong $%d$ loại ổ cứng. Hỏi có bao nhiêu cách chọn cấu hình máy?",
     [r"chọn bộ xử lí", r"chọn bộ nhớ", r"chọn ổ cứng"], (2, 6)),
    (r"Đội bóng bàn của trường có $%d$ bạn nam và $%d$ bạn nữ. Hỏi có bao nhiêu cách chọn một đôi nam nữ đi thi đấu?",
     [r"chọn một bạn nam", r"chọn một bạn nữ"], (5, 14)),
    (r"Trong chuyến tham quan, mỗi nhóm chọn một trong $%d$ điểm đến cho buổi sáng, một trong $%d$ điểm đến cho buổi chiều và một trong $%d$ hoạt động cho buổi tối. Hỏi mỗi nhóm có bao nhiêu cách lập lịch trình?",
     [r"chọn điểm đến buổi sáng", r"chọn điểm đến buổi chiều", r"chọn hoạt động buổi tối"], (2, 7)),
]
TH128_NGUOC = [
    r"Một cửa hàng có $%d$ loại áo và một số loại quần. Biết rằng có $%d$ cách chọn một bộ gồm một áo và một quần. Cửa hàng có bao nhiêu loại quần?",
    r"Đi từ xã $A$ đến xã $B$ có $%d$ con đường, từ xã $B$ đến xã $C$ có một số con đường. Biết rằng có $%d$ cách đi từ $A$ qua $B$ rồi đến $C$. Từ $B$ đến $C$ có bao nhiêu con đường?",
]


def _kieu_nhan(mau):
    de, ten, (lo, hi) = mau
    ds = random.sample(range(lo, hi + 1), len(ten))
    kq = math.prod(ds)
    giai = (r"Phải làm lần lượt đủ các công đoạn sau nên dùng quy tắc nhân."
            + "".join(XD8 + r"$\bullet$ Công đoạn %s: $%d$ cách." % c for c in zip(ten, ds))
            + XD8 + r"Vậy kết quả là $%s = %d$." % (_nhan_chuoi(ds), kq))
    nhieu = [(sum(ds), 1), kq - ds[0], kq + ds[1]] if len(ds) == 2 else [(sum(ds), 1), (ds[0] * ds[1] + ds[2], 2), (ds[0] + ds[1] * ds[2], 2), kq + ds[0]]
    return de % tuple(ds), kq, nhieu, giai


def _kieu_nhan_nguoc(de):
    a, b = random.sample(range(4, 13), 2)
    giai = (r"Gọi số cần tìm là $x$. Theo quy tắc nhân, tổng số cách là $%d\cdot x$." % a
            + XD8 + r"Ta có $%d\cdot x = %d$, suy ra $x = %d : %d = %d$." % (a, a * b, a * b, a, b))
    return de % (a, a * b), b, [(a * b - a, 3), (a, 4), b + 1, b - 1], giai


def L10_C8_B23_TH128_MC_A_01(socau, dang=1):
    """Đếm số cách chọn bằng quy tắc nhân: sáu tình huống hai hoặc ba công đoạn, hai tình huống hỏi ngược.

    CLAUDE 29/12/2026: thêm tình huống (trước chỉ có một) - co Lan duyet lai.
    """
    return _cau8(socau, [lambda m=m: _kieu_nhan(m) for m in TH128_CONG_DOAN]
                 + [lambda m=m: _kieu_nhan_nguoc(m) for m in TH128_NGUOC], dang)


# d công đoạn, công đoạn nào cũng có k cách: (đề nhận %(k)d, %(d)d; các giá trị k; các giá trị d; công đoạn)
TH128_LAP = [
    (r"Cho tập $A = \{1;\ 2;\ \ldots;\ %(k)d\}$. Có bao nhiêu số tự nhiên gồm $%(d)d$ chữ số, các chữ số đều thuộc $A$ và \textbf{được phép lặp lại}?",
     range(5, 9), (3, 4), r"Mỗi chữ số"),
    (r"Một bài kiểm tra trắc nghiệm mỗi câu có $%(k)d$ phương án trả lời. Bài có $%(d)d$ câu, học sinh chọn cho mỗi câu đúng một phương án. Có bao nhiêu cách trả lời hết bài kiểm tra?",
     (4,), (3, 4, 5, 6), r"Mỗi câu"),
    (r"Một bảng tín hiệu có $%(d)d$ bóng đèn khác nhau, mỗi bóng có $%(k)d$ trạng thái là bật hoặc tắt. Bảng có thể hiện bao nhiêu tín hiệu khác nhau (kể cả khi tất cả các bóng đều tắt)?",
     (2,), (5, 6, 7, 8, 9, 10), r"Mỗi bóng đèn"),
    (r"Có $%(d)d$ khách hàng, mỗi người chọn một trong $%(k)d$ quầy để thanh toán, nhiều người có thể chọn cùng một quầy. Có bao nhiêu cách chọn quầy của $%(d)d$ khách hàng đó?",
     range(3, 9), (3, 4), r"Mỗi khách hàng"),
    (r"Có $%(d)d$ ô vuông xếp thành một hàng ngang. Tô mỗi ô bằng một trong $%(k)d$ màu cho trước, các ô có thể cùng màu. Có bao nhiêu cách tô màu?",
     range(3, 6), (4, 5), r"Mỗi ô vuông"),
    (r"Mật mã của một chiếc hộp là dãy gồm $%(d)d$ kí hiệu, mỗi kí hiệu lấy từ $%(k)d$ kí hiệu cho trước và được phép lặp lại. Có thể đặt được bao nhiêu mật mã khác nhau?",
     range(4, 10), (3, 4), r"Mỗi kí hiệu"),
]


def _kieu_lap(mau):
    de, ds_k, ds_d, ten = mau
    k, d = random.choice(list(ds_k)), random.choice(ds_d)
    kq = k ** d
    giai = (r"%s là một công đoạn, có tất cả $%d$ công đoạn phải làm lần lượt nên dùng quy tắc nhân." % (ten, d)
            + XD8 + r"Công đoạn nào cũng có $%d$ cách." % k
            + XD8 + r"Vậy kết quả là $%d^{%d} = %d$." % (k, d, kq))
    return de % {"k": k, "d": d}, kq, [(d ** k, 5), (k * d, 6), (calculate_permutations(k, d), 7), kq + k], giai


def L10_C8_B23_TH128_SA_A_01(socau):
    """Số cách chọn theo quy tắc nhân - các công đoạn có số cách như nhau (được lặp lại), sáu tình huống.

    CLAUDE 29/12/2026: thêm tình huống (trước chỉ có một) - co Lan duyet lai.
    """
    return _cau8(socau, [lambda m=m: _kieu_lap(m) for m in TH128_LAP], 2)


# (đề, tên ba tầng)
TH129_BA_TANG = [
    (r"Một nhà hàng có $%d$ món khai vị, $%d$ món chính và $%d$ món tráng miệng. Một thực khách vẽ sơ đồ hình cây để chọn một bữa ăn gồm đủ ba món, mỗi loại một món, theo thứ tự khai vị, món chính, tráng miệng.",
     [r"món khai vị", r"món chính", r"món tráng miệng"]),
    (r"Bạn Vy có $%d$ chiếc mũ, $%d$ chiếc áo và $%d$ đôi giày. Vy vẽ sơ đồ hình cây để tìm các cách phối một bộ đồ, lần lượt chọn mũ, áo rồi giày.",
     [r"mũ", r"áo", r"giày"]),
    (r"Có $%d$ con đường từ $A$ đến $B$, $%d$ con đường từ $B$ đến $C$ và $%d$ con đường từ $C$ đến $D$. Bạn Nam vẽ sơ đồ hình cây để tìm các cách đi từ $A$ lần lượt qua $B$, $C$ rồi đến $D$.",
     [r"đường từ $A$ đến $B$", r"đường từ $B$ đến $C$", r"đường từ $C$ đến $D$"]),
    (r"Một mẫu điện thoại có $%d$ màu, $%d$ mức dung lượng và $%d$ loại ốp lưng tặng kèm. Nhân viên vẽ sơ đồ hình cây để liệt kê các lựa chọn, lần lượt theo màu, dung lượng rồi ốp lưng.",
     [r"màu", r"dung lượng", r"ốp lưng"]),
    (r"Lớp 10A tổ chức trại hè, lần lượt chọn một trong $%d$ trò chơi buổi sáng, một trong $%d$ trò chơi buổi chiều và một trong $%d$ tiết mục lửa trại. Lớp trưởng vẽ sơ đồ hình cây để liệt kê các cách chọn.",
     [r"trò chơi buổi sáng", r"trò chơi buổi chiều", r"tiết mục lửa trại"]),
]


def _kieu_cay_ba_tang(mau):
    de, ten = mau
    a, b, c = random.randint(2, 4), random.randint(2, 4), random.randint(2, 3)
    giai = (r"Sơ đồ hình cây có ba tầng ứng với ba lần chọn: tầng thứ nhất có $%d$ nhánh (%s); mỗi nhánh ấy toả ra $%d$ nhánh (%s); mỗi nhánh mới lại toả ra $%d$ nhánh (%s)."
            % (a, ten[0], b, ten[1], c, ten[2]) + XD8)
    if random.random() < 0.7:
        kq, hoi = a * b * c, r" Sơ đồ hình cây đó có bao nhiêu nhánh ở tầng cuối cùng?"
        giai += r"Vậy số nhánh ở tầng cuối cùng là $%d\cdot %d\cdot %d = %d$." % (a, b, c, kq)
        nhieu = [(a + b + c, 1), (a * b + c, 2), (a + b * c, 2), kq + a]
    else:
        kq, hoi = a * b, r" Sơ đồ hình cây đó có bao nhiêu nhánh ở tầng thứ hai?"
        giai += r"Vậy số nhánh ở tầng thứ hai là $%d\cdot %d = %d$." % (a, b, kq)
        nhieu = [(a + b, 1), (b, 3), (a * b * c, 4), kq + 1]
    return de % (a, b, c) + hoi, kq, nhieu, giai


def _kieu_cay_dung_som():
    """Tung đồng xu tới khi được mặt ngửa hoặc đủ n lần: sơ đồ hình cây không đều."""
    n = random.randint(3, 6)
    de = random.choice([
        r"Bạn An tung một đồng xu nhiều lần, dừng lại ngay khi xuất hiện mặt ngửa hoặc khi đã tung đủ $%d$ lần. Dùng sơ đồ hình cây, hãy cho biết dãy kết quả nhận được có bao nhiêu khả năng?",
        r"Một trò chơi cho người chơi tung đồng xu tối đa $%d$ lần và dừng ngay khi xuất hiện mặt ngửa. Dùng sơ đồ hình cây, hãy đếm số khả năng của dãy kết quả nhận được."]) % n
    giai = (r"Trên sơ đồ hình cây, nhánh $N$ (ngửa) thì dừng, chỉ nhánh $S$ (sấp) mới toả ra tiếp hai nhánh."
            + XD8 + r"Dừng ở lần thứ nhất, thứ hai, \ldots, thứ $%d$ do xuất hiện mặt ngửa: $%d$ khả năng." % (n, n)
            + XD8 + r"Cả $%d$ lần đều sấp: $1$ khả năng." % n
            + XD8 + r"Vậy có $%d + 1 = %d$ khả năng." % (n, n + 1))
    return de, n + 1, [(2 ** n, 5), (n, 6), 2 * n], giai


def _kieu_cay_thang_hai_van():
    """Thắng trước hai ván: sơ đồ hình cây có 6 nhánh kết thúc."""
    x, y = random.sample(["Hùng", "Hà", "Tuấn", "Minh", "Dũng", "Linh"], 2)
    mon = random.choice([r"cờ vua", r"cầu lông", r"bóng bàn"])
    de = (r"Hai bạn %s và %s thi đấu %s, ván nào cũng có người thắng, ai thắng trước $2$ ván thì thắng cả trận và trận đấu dừng lại. Dùng sơ đồ hình cây, hãy cho biết có bao nhiêu diễn biến khác nhau của trận đấu (diễn biến là dãy người thắng từng ván)."
          % (x, y, mon))
    giai = (r"Kí hiệu $a$ là ván %s thắng, $b$ là ván %s thắng. Đi theo các nhánh của sơ đồ hình cây, dừng khi có hai chữ giống nhau, ta được các diễn biến: $aa$; $aba$; $abb$; $baa$; $bab$; $bb$."
            % (x, y) + XD8 + r"Vậy có $6$ diễn biến.")
    return de, 6, [(8, 5), (4, 6), (3, 6), (5, 6)], giai


def _kieu_cay_hinh():
    """Đọc sơ đồ hình cây cho sẵn, các nhánh tầng hai không đều."""
    br = random.choice([[1, 2, 3], [2, 1, 3], [3, 1, 2], [3, 2, 1], [2, 3, 2], [3, 2, 3], [2, 2, 1], [1, 3, 3], [3, 1, 3], [2, 4], [4, 3], [3, 4], [4, 2]])
    kq, y, la, giua = sum(br), 0.0, [], []
    for i, m in enumerate(br):
        ds = [y - 0.5 * j for j in range(m)]
        y = ds[-1] - 0.8
        giua.append((ds[0] + ds[-1]) / 2)
        la += [(i, v) for v in ds]
    y0 = (giua[0] + giua[-1]) / 2
    hinh = [r"\begin{tikzpicture}[>=stealth, scale=1]"]
    for i, v in enumerate(giua):
        hinh.append(r"\draw (0,%.2f) -- (1.6,%.2f);" % (y0, v))
    for i, v in la:
        hinh.append(r"\draw (1.6,%.2f) -- (3.2,%.2f);" % (giua[i], v))
        hinh.append(r"\fill (3.2,%.2f) circle (1.3pt) node[right] {$T$};" % v)
    for i, v in enumerate(giua):
        hinh.append(r"\fill (1.6,%.2f) circle (1.5pt) node[above] {$B_{%d}$};" % (v, i + 1))
    hinh.append(r"\fill (0,%.2f) circle (1.5pt) node[left] {$N$};" % y0)
    hinh.append(r"\end{tikzpicture}")
    so = len(br)
    de = random.choice([
        r"Bạn An đi từ nhà $N$ đến trường $T$, phải qua đúng một trong $%d$ trạm xe buýt. Sơ đồ hình cây ở hình bên mô tả tất cả các cách đi, mỗi nhánh là một con đường. Hỏi bạn An có bao nhiêu cách đi từ nhà đến trường?",
        r"Một người giao hàng đi từ kho $N$ đến cửa hàng $T$ và phải dừng ở đúng một trong $%d$ điểm trung chuyển. Sơ đồ hình cây ở hình bên mô tả tất cả các cách đi, mỗi nhánh là một con đường. Hỏi có bao nhiêu cách đi từ $N$ đến $T$?"]) % so
    giai = (r"Mỗi cách đi từ $N$ đến $T$ ứng với một nhánh cuối của sơ đồ hình cây."
            + XD8 + r"Số nhánh cuối toả ra từ các điểm $%s$ lần lượt là $%s$." % ("$, $".join("B_{%d}" % (i + 1) for i in range(so)), "$, $".join(str(m) for m in br))
            + XD8 + r"Vậy số cách đi là $%s = %d$." % (_cong_chuoi(br), kq))
    return de, kq, [(kq + so, 7), (so * max(br), 8), (math.prod(br), 9), (so, 4), kq + 1], giai, "\n".join(hinh)


def L10_C8_B23_TH129_MC_A_01(socau, dang=1):
    """Dùng sơ đồ hình cây đếm số kết quả: năm tình huống ba tầng, hai tình huống dừng sớm, một sơ đồ cho bằng hình.

    CLAUDE 29/12/2026: thêm tình huống (trước chỉ có một) - co Lan duyet lai.
    """
    return _cau8(socau, [lambda m=m: _kieu_cay_ba_tang(m) for m in TH129_BA_TANG]
                 + [_kieu_cay_dung_som, _kieu_cay_thang_hai_van, _kieu_cay_hinh, _kieu_cay_hinh], dang)


# (m + n).p : (đề, công việc của hai phương án đầu, công đoạn sau)
VD130_CONG_NHAN = [
    (r"Từ thành phố $A$ đến thành phố $C$ bắt buộc phải đi qua thành phố $B$. Từ $A$ đến $B$ có $%d$ tuyến xe khách và $%d$ tuyến tàu hoả; từ $B$ đến $C$ có $%d$ tuyến xe khách. Hỏi có bao nhiêu cách đi từ $A$ đến $C$?",
     r"đi từ $A$ đến $B$ bằng xe khách hoặc tàu hoả", r"đi từ $B$ đến $C$"),
    (r"Thực đơn của một quán có $%d$ món cơm, $%d$ món mì và $%d$ loại nước. Mỗi suất ăn gồm một món chính (cơm hoặc mì) và một loại nước. Hỏi có bao nhiêu cách chọn một suất ăn?",
     r"chọn một món cơm hoặc một món mì", r"chọn một loại nước"),
    (r"Bạn Lan có $%d$ áo sơ mi, $%d$ áo phông và $%d$ chiếc quần, các chiếc đôi một khác nhau. Mỗi bộ đồ gồm một áo và một quần. Hỏi Lan có bao nhiêu cách chọn một bộ đồ?",
     r"chọn một áo sơ mi hoặc một áo phông", r"chọn một chiếc quần"),
    (r"Mỗi phần quà gồm một quyển sách hoặc một món đồ chơi, kèm theo một tấm thiệp. Cửa hàng có $%d$ quyển sách, $%d$ món đồ chơi và $%d$ mẫu thiệp, đôi một khác nhau. Hỏi có bao nhiêu cách chọn một phần quà?",
     r"chọn một quyển sách hoặc một món đồ chơi", r"chọn một mẫu thiệp"),
    (r"Đội tuyển có $%d$ bạn lớp 10A, $%d$ bạn lớp 10B và $%d$ bạn lớp 10C. Cần chọn hai bạn đi thi, trong đó có đúng một bạn lớp 10C. Hỏi có bao nhiêu cách chọn?",
     r"chọn một bạn lớp 10A hoặc lớp 10B", r"chọn một bạn lớp 10C"),
]
# m.n + p.q
VD130_NHAN_CONG = [
    (r"Một khách mua trang phục có thể chọn một bộ gồm một áo và một quần, hoặc một bộ gồm một váy và một thắt lưng. Cửa hàng có $%d$ mẫu áo, $%d$ mẫu quần, $%d$ mẫu váy và $%d$ mẫu thắt lưng. Hỏi có bao nhiêu cách chọn một bộ trang phục?",
     r"bộ áo và quần", r"bộ váy và thắt lưng"),
    (r"Bạn Vy đi từ nhà đến trường, hoặc đi qua hiệu sách, hoặc đi qua công viên. Từ nhà đến hiệu sách có $%d$ con đường, từ hiệu sách đến trường có $%d$ con đường; từ nhà đến công viên có $%d$ con đường, từ công viên đến trường có $%d$ con đường. Hỏi Vy có bao nhiêu cách đi từ nhà đến trường?",
     r"đi qua hiệu sách", r"đi qua công viên"),
]
# ab + bc + ca
VD130_KHAC_LOAI = [
    r"Trên giá có $%d$ quyển sách Toán, $%d$ quyển sách Ngữ văn và $%d$ quyển sách Tiếng Anh, các quyển sách đôi một khác nhau. Hỏi có bao nhiêu cách chọn hai quyển sách khác môn?",
    r"Câu lạc bộ tranh biện có $%d$ học sinh khối 10, $%d$ học sinh khối 11 và $%d$ học sinh khối 12. Hỏi có bao nhiêu cách chọn hai học sinh khác khối để lập một nhóm?",
]


def _kieu_cong_nhan(mau):
    de, viec1, viec2 = mau
    (m, n), p = random.sample(range(2, 8), 2), random.randint(3, 8)
    kq = (m + n) * p
    giai = (r"Công đoạn thứ nhất, %s: theo quy tắc cộng có $%d + %d = %d$ cách." % (viec1, m, n, m + n)
            + XD8 + r"Công đoạn thứ hai, %s: $%d$ cách." % (viec2, p)
            + XD8 + r"Theo quy tắc nhân, số cách là $%d\cdot %d = %d$." % (m + n, p, kq))
    return de % (m, n, p), kq, [(m + n + p, 1), (m * n * p, 2), (m * p + n, 3), (m + n * p, 3)], giai


def _kieu_nhan_cong(mau):
    de, t1, t2 = mau
    m, n, p, q = [random.randint(2, 7) for _ in range(4)]
    kq = m * n + p * q
    giai = (r"Có hai phương án không có phần chung."
            + XD8 + r"$\bullet$ Phương án %s: theo quy tắc nhân có $%d\cdot %d = %d$ cách." % (t1, m, n, m * n)
            + XD8 + r"$\bullet$ Phương án %s: theo quy tắc nhân có $%d\cdot %d = %d$ cách." % (t2, p, q, p * q)
            + XD8 + r"Theo quy tắc cộng, số cách là $%d + %d = %d$." % (m * n, p * q, kq))
    return de % (m, n, p, q), kq, [(m + n + p + q, 1), (m * n * p * q, 2), ((m + p) * (n + q), 3), kq + 2], giai


def _kieu_khac_loai(de):
    a, b, c = random.sample(range(3, 11), 3)
    kq = a * b + b * c + c * a
    giai = (r"Hai phần tử khác loại thì thuộc loại thứ nhất và thứ hai, hoặc thứ hai và thứ ba, hoặc thứ ba và thứ nhất."
            + XD8 + r"Theo quy tắc nhân, số cách của mỗi trường hợp lần lượt là $%d\cdot %d = %d$; $%d\cdot %d = %d$; $%d\cdot %d = %d$."
            % (a, b, a * b, b, c, b * c, c, a, c * a)
            + XD8 + r"Theo quy tắc cộng, số cách chọn là $%d + %d + %d = %d$." % (a * b, b * c, c * a, kq))
    return de % (a, b, c), kq, [(a * b * c, 2), (a + b + c, 1), (math.comb(a + b + c, 2), 4), (2 * kq, 5)], giai


def _kieu_dong_xu():
    """Ví dụ trong yêu cầu cần đạt: đếm khả năng xuất hiện mặt sấp, ngửa khi tung một số đồng xu."""
    n = random.randint(3, 8)
    if random.random() < 0.5:
        de = r"Tung đồng thời $%d$ đồng xu khác nhau. Hỏi có bao nhiêu khả năng xuất hiện ít nhất một mặt ngửa?" % n
        kq, tru = 2 ** n - 1, 1
        noi = r"Có đúng $1$ khả năng không xuất hiện mặt ngửa nào là tất cả đều sấp."
    else:
        de = r"Tung đồng thời $%d$ đồng xu khác nhau. Hỏi có bao nhiêu khả năng xuất hiện cả mặt sấp và mặt ngửa?" % n
        kq, tru = 2 ** n - 2, 2
        noi = r"Có đúng $2$ khả năng chỉ xuất hiện một loại mặt là tất cả đều sấp hoặc tất cả đều ngửa."
    giai = (r"Mỗi đồng xu có $2$ khả năng (sấp hoặc ngửa) nên theo quy tắc nhân có tất cả $2^{%d} = %d$ khả năng." % (n, 2 ** n)
            + XD8 + noi + XD8 + r"Vậy số khả năng cần tìm là $%d - %d = %d$." % (2 ** n, tru, kq))
    return de, kq, [(2 ** n, 6), (2 * n, 7), (2 * n - tru, 7), 2 ** (n - 1)], giai


def _kieu_di_ve():
    m, n = random.sample(range(2, 8), 2)
    t = m + n
    de = (r"Giữa đất liền và một hòn đảo có $%d$ chuyến tàu cao tốc và $%d$ chuyến phà, chuyến nào cũng chạy cả hai chiều. Bác Hải đi ra đảo rồi trở về, lúc về không dùng lại chuyến đã đi. Hỏi bác Hải có bao nhiêu cách chọn chuyến đi và chuyến về?"
          % (m, n))
    giai = (r"Lượt đi: theo quy tắc cộng có $%d + %d = %d$ cách chọn chuyến." % (m, n, t)
            + XD8 + r"Lượt về: không dùng lại chuyến đã đi nên còn $%d - 1 = %d$ cách." % (t, t - 1)
            + XD8 + r"Theo quy tắc nhân, số cách là $%d\cdot %d = %d$." % (t, t - 1, t * (t - 1)))
    return de, t * (t - 1), [(t * t, 8), (m * n, 9), (2 * m * n, 9), (2 * t - 1, 1)], giai


def _kieu_ma_hai_do_dai():
    k = random.randint(4, 9)
    de = (r"Tên của một loại linh kiện là một dãy gồm hai hoặc ba kí tự, mỗi kí tự lấy từ $%d$ kí tự cho trước và được phép lặp lại. Hỏi có thể đặt được bao nhiêu tên khác nhau?" % k)
    a, b = k ** 2, k ** 3
    giai = (r"$\bullet$ Tên gồm hai kí tự: theo quy tắc nhân có $%d^{2} = %d$ tên." % (k, a)
            + XD8 + r"$\bullet$ Tên gồm ba kí tự: theo quy tắc nhân có $%d^{3} = %d$ tên." % (k, b)
            + XD8 + r"Theo quy tắc cộng, có $%d + %d = %d$ tên." % (a, b, a + b))
    return de, a + b, [(k ** 5, 2), (5 * k, 7), (b, 9), k * (k - 1) + k * (k - 1) * (k - 2)], giai


def _kieu_to_mau_ke():
    k, d = random.randint(3, 6), random.randint(3, 5)
    kq = k * (k - 1) ** (d - 1)
    de = random.choice([
        r"Một dải cờ trang trí gồm $%d$ ô nối tiếp nhau. Tô mỗi ô bằng một trong $%d$ màu sao cho hai ô kề nhau khác màu. Hỏi có bao nhiêu cách tô?",
        r"Dọc lối vào trường có $%d$ bồn hoa xếp thành một hàng. Trồng mỗi bồn một trong $%d$ loại hoa sao cho hai bồn kề nhau trồng hai loại hoa khác nhau. Hỏi có bao nhiêu cách trồng?"]) % (d, k)
    giai = (r"Vị trí đầu tiên có $%d$ cách chọn." % k
            + XD8 + r"Mỗi vị trí tiếp theo phải khác vị trí ngay trước nó nên có $%d - 1 = %d$ cách; có $%d$ vị trí như vậy." % (k, k - 1, d - 1)
            + XD8 + r"Theo quy tắc nhân, số cách là $%d\cdot %d^{%d} = %d$." % (k, k - 1, d - 1, kq))
    return de, kq, [(k ** d, 4), k * (k - 1), (calculate_permutations(k, d), 11), ((k - 1) ** d, 12)], giai


def _cac_kieu_vd130():
    """Mười hai kiểu bài đếm thực tiễn phải phối hợp quy tắc cộng và quy tắc nhân; dùng chung cho MC_A và SA_A."""
    return ([lambda m=m: _kieu_cong_nhan(m) for m in VD130_CONG_NHAN] + [lambda m=m: _kieu_nhan_cong(m) for m in VD130_NHAN_CONG]
            + [lambda m=m: _kieu_khac_loai(m) for m in VD130_KHAC_LOAI]
            + [_kieu_dong_xu, _kieu_di_ve, _kieu_ma_hai_do_dai, _kieu_to_mau_ke])


def L10_C8_B23_VD130_MC_A_01(socau, dang=1):
    """Bài toán đếm thực tiễn dùng CẢ quy tắc cộng và quy tắc nhân (xem _cac_kieu_vd130).

    CLAUDE 29/12/2026: từ một tình huống thành mười ba kiểu - co Lan duyet lai.
    """
    return _cau8(socau, _cac_kieu_vd130(), dang)


# (đề, hỏi a, hỏi b, hỏi c, loại thứ nhất, loại thứ hai)
VD130_TL = [
    (r"Một câu lạc bộ có $%d$ học sinh nam và $%d$ học sinh nữ, các học sinh đôi một khác nhau.",
     r"Chọn $1$ học sinh của câu lạc bộ đi dự hội nghị. Hỏi có bao nhiêu cách chọn?",
     r"Chọn $2$ học sinh gồm $1$ nam và $1$ nữ đi dự hội nghị. Hỏi có bao nhiêu cách chọn?",
     r"Chọn $2$ học sinh \textbf{cùng giới tính}. Hỏi có bao nhiêu cách chọn?", r"học sinh nam", r"học sinh nữ"),
    (r"Một thư viện vừa nhập $%d$ quyển sách khoa học và $%d$ quyển sách văn học, các quyển sách đôi một khác nhau.",
     r"Bạn Mai mượn $1$ quyển trong số sách mới nhập. Hỏi có bao nhiêu cách chọn?",
     r"Bạn Mai mượn $2$ quyển gồm $1$ quyển khoa học và $1$ quyển văn học. Hỏi có bao nhiêu cách chọn?",
     r"Bạn Mai mượn $2$ quyển \textbf{cùng thể loại}. Hỏi có bao nhiêu cách chọn?", r"quyển sách khoa học", r"quyển sách văn học"),
    (r"Một cửa hàng trưng bày $%d$ mẫu ghế gỗ và $%d$ mẫu ghế nhựa, các mẫu đôi một khác nhau.",
     r"Cô Hạnh đặt mua $1$ mẫu ghế. Hỏi có bao nhiêu cách chọn?",
     r"Cô Hạnh đặt mua $2$ mẫu ghế gồm $1$ mẫu ghế gỗ và $1$ mẫu ghế nhựa. Hỏi có bao nhiêu cách chọn?",
     r"Cô Hạnh đặt mua $2$ mẫu ghế khác nhau \textbf{cùng chất liệu}. Hỏi có bao nhiêu cách chọn?", r"mẫu ghế gỗ", r"mẫu ghế nhựa"),
    (r"Kho đề của một cuộc thi có $%d$ câu hỏi về lịch sử và $%d$ câu hỏi về địa lí, các câu hỏi đôi một khác nhau.",
     r"Ban tổ chức lấy $1$ câu hỏi trong kho. Hỏi có bao nhiêu cách chọn?",
     r"Ban tổ chức lấy $2$ câu hỏi gồm $1$ câu lịch sử và $1$ câu địa lí. Hỏi có bao nhiêu cách chọn?",
     r"Ban tổ chức lấy $2$ câu hỏi \textbf{cùng lĩnh vực}. Hỏi có bao nhiêu cách chọn?", r"câu hỏi về lịch sử", r"câu hỏi về địa lí"),
    (r"Một đội tình nguyện có $%d$ thành viên khối 10 và $%d$ thành viên khối 11.",
     r"Chọn $1$ thành viên làm đội trưởng. Hỏi có bao nhiêu cách chọn?",
     r"Chọn $2$ thành viên gồm $1$ thành viên khối 10 và $1$ thành viên khối 11 đi khảo sát. Hỏi có bao nhiêu cách chọn?",
     r"Chọn $2$ thành viên \textbf{cùng khối} đi khảo sát. Hỏi có bao nhiêu cách chọn?", r"thành viên khối 10", r"thành viên khối 11"),
]


def L10_C8_B23_VD130_TL_A_01(socau, dong=1):
    """Tự luận: bài toán đếm có nội dung thực tiễn, năm bối cảnh.

    CLAUDE 29/12/2026: thêm bối cảnh (trước chỉ có một) - co Lan duyet lai.
    """
    xoay, da_co, cauTN = _xoay8(len(VD130_TL)), set(), ""
    while len(da_co) < socau:
        mau, hoi_a, hoi_b, hoi_c, l1, l2 = VD130_TL[next(xoay)]
        a, b = random.sample(range(8, 19), 2)
        debai = mau % (a, b)
        if debai in da_co:
            continue
        da_co.add(debai)
        t, ca, cb = a + b, math.comb(a, 2), math.comb(b, 2)
        giai_a = (r"Có hai phương án không có phần chung: chọn một %s hoặc chọn một %s. Theo quy tắc cộng, số cách là $%d + %d = %d$."
                  % (l1, l2, a, b, t))
        giai_b = (r"Phải làm đủ hai công đoạn: chọn một %s rồi chọn một %s. Theo quy tắc nhân, số cách là $%d\cdot %d = %d$."
                  % (l1, l2, a, b, a * b))
        giai_c = (r"Có hai trường hợp: cùng chọn hai %s, hoặc cùng chọn hai %s." % (l1, l2)
                  + XD8 + r"Số cách là $C_{%d}^{2} + C_{%d}^{2} = %d + %d = %d$." % (a, b, ca, cb, ca + cb)
                  + XD8 + r"Cách khác: lấy số cách chọn $2$ phần tử bất kì trừ đi số cách chọn mỗi loại một phần tử, được $C_{%d}^{2} - %d = %d - %d = %d$."
                  % (t, a * b, math.comb(t, 2), a * b, ca + cb))
        # Đúng hai ý: ý đầu là quy tắc cộng hoặc quy tắc nhân, ý sau phối hợp với tổ hợp
        y_dau = random.choice([(hoi_a, "%d" % t, giai_a), (hoi_b, "%d" % (a * b), giai_b)])
        cauTN += TL_answer_text(debai, [y_dau, (hoi_c, "%d" % (ca + cb), giai_c)], 0, 0, dong)
    return cauTN


# =====================================================================
# BÀI 24. HOÁN VỊ, CHỈNH HỢP, TỔ HỢP
# =====================================================================

# Ba dạng NHẬN BIẾT hoán vị / chỉnh hợp / tổ hợp (NB131/132/133).
# Cô Lan 29/12/2026: KHÔNG hỏi "bài toán nào là bài toán hoán vị"; phải hỏi CÔNG THỨC, hoặc cho số cụ thể mà phương án
# để nguyên 5!, A_5^3, C_5^3, KHÔNG tính ra. Mỗi ID có ba kiểu, chọn ngẫu nhiên: công thức với n, k;
# khái niệm với số cụ thể; tình huống đếm với số cụ thể.
CONG_THUC_PAC = {
    "P": [r"Với $n$ là số nguyên dương, số các hoán vị của $n$ phần tử là",
          r"Công thức nào sau đây dùng để tính số các hoán vị của $n$ phần tử ($n \ge 1$)?",
          r"Một tập hợp có $n$ phần tử ($n \ge 1$). Số các hoán vị của $n$ phần tử đó được tính bằng công thức nào sau đây?",
          r"Số cách sắp xếp $n$ phần tử khác nhau ($n \ge 1$) theo một thứ tự là"],
    "A": [r"Với $1 \le k \le n$, số các chỉnh hợp chập $k$ của $n$ phần tử là",
          r"Công thức nào sau đây dùng để tính số các chỉnh hợp chập $k$ của $n$ phần tử ($1 \le k \le n$)?",
          r"Cho các số nguyên dương $k$, $n$ với $k \le n$. Số $A_n^k$ được tính bằng công thức nào sau đây?",
          r"Số cách chọn $k$ phần tử từ $n$ phần tử khác nhau ($1 \le k \le n$) rồi sắp xếp chúng theo một thứ tự là"],
    "C": [r"Với $0 \le k \le n$, số các tổ hợp chập $k$ của $n$ phần tử là",
          r"Công thức nào sau đây dùng để tính số các tổ hợp chập $k$ của $n$ phần tử ($0 \le k \le n$)?",
          r"Cho các số tự nhiên $k$, $n$ với $k \le n$. Số $C_n^k$ được tính bằng công thức nào sau đây?",
          r"Số các tập con gồm $k$ phần tử của một tập hợp có $n$ phần tử ($0 \le k \le n$) là"],
}
KHAI_NIEM_PAC = {
    "P": [r"Số các hoán vị của $%(n)d$ phần tử là",
          r"Có bao nhiêu hoán vị của một tập hợp gồm $%(n)d$ phần tử?",
          r"Biểu thức nào sau đây là số các hoán vị của $%(n)d$ phần tử?"],
    "A": [r"Số các chỉnh hợp chập $%(k)d$ của $%(n)d$ phần tử là",
          r"Có bao nhiêu chỉnh hợp chập $%(k)d$ của $%(n)d$ phần tử?",
          r"Biểu thức nào sau đây là số các chỉnh hợp chập $%(k)d$ của $%(n)d$ phần tử?"],
    "C": [r"Số các tổ hợp chập $%(k)d$ của $%(n)d$ phần tử là",
          r"Một tập hợp có $%(n)d$ phần tử thì có bao nhiêu tập con gồm $%(k)d$ phần tử?",
          r"Biểu thức nào sau đây là số các tổ hợp chập $%(k)d$ của $%(n)d$ phần tử?"],
}
# (tình huống, k cố định hoặc None)
TINH_HUONG_PAC = {
    "P": [(r"xếp $%(n)d$ học sinh thành một hàng dọc", None),
          (r"xếp $%(n)d$ quyển sách khác nhau thành một hàng ngang trên giá sách", None),
          (r"sắp thứ tự trình bày cho $%(n)d$ nhóm học sinh", None),
          (r"xếp $%(n)d$ người vào $%(n)d$ chiếc ghế kê thành một hàng ngang, mỗi người ngồi một ghế", None),
          (r"sắp thứ tự biểu diễn cho $%(n)d$ tiết mục văn nghệ", None)],
    "A": [(r"chọn $%(k)d$ bạn từ $%(n)d$ bạn rồi xếp thành một hàng ngang", None),
          (r"chọn $%(k)d$ bạn từ $%(n)d$ bạn để làm lớp trưởng, lớp phó và thủ quỹ, mỗi bạn giữ một chức vụ", 3),
          (r"trao một huy chương vàng và một huy chương bạc cho $%(k)d$ trong $%(n)d$ vận động viên, mỗi người một huy chương", 2),
          (r"lập một số gồm $%(k)d$ chữ số đôi một khác nhau từ $%(n)d$ chữ số khác nhau và khác $0$", None),
          (r"cắm $%(k)d$ bông hoa khác nhau vào $%(n)d$ lọ hoa khác nhau, mỗi lọ cắm nhiều nhất một bông", None)],
    "C": [(r"chọn $%(k)d$ bạn từ $%(n)d$ bạn để cùng đi trực nhật", None),
          (r"chọn $%(k)d$ quyển sách từ $%(n)d$ quyển sách khác nhau để mang về đọc", None),
          (r"lấy đồng thời $%(k)d$ viên bi từ một hộp có $%(n)d$ viên bi đôi một khác nhau", None),
          (r"chọn $%(k)d$ đoàn viên từ $%(n)d$ đoàn viên để cùng tham gia một đội tình nguyện", None),
          (r"chọn $%(k)d$ món từ thực đơn có $%(n)d$ món ăn khác nhau", None)],
}
HOI_PAC = [r"Số cách %s là", r"Có bao nhiêu cách %s?", r"Biểu thức nào sau đây cho biết số cách %s?"]


def _phuong_an_PAC(loai, n, k, kieu):
    """(đáp án, ứng viên nhiễu): các cặp (chuỗi LaTeX, giá trị). kieu 0: dùng kí hiệu; kieu 1: dùng giai thừa."""
    def gt(m):
        return math.factorial(m)
    c, a = calculate_coefficient(n, k), calculate_permutations(n, k)
    if loai == "P":
        return ((r"$%d!$" % n, gt(n)),
                [(loi(1, r"$%d!$" % (n - 1)), gt(n - 1)), (loi(2, r"$%d^{%d}$" % (n, n)), n ** n), (loi(2, r"$%d^{2}$" % n), n ** 2),
                 (loi(3, r"$2^{%d}$" % n), 2 ** n), (loi(4, r"$C_{%d}^{2}$" % n), calculate_coefficient(n, 2)),
                 (loi(4, r"$A_{%d}^{2}$" % n), calculate_permutations(n, 2)), (loi(4, r"$C_{%d}^{1}$" % n), n)])
    if kieu == 0:
        kh = {"A": (r"$A_{%d}^{%d}$" % (n, k), a), "C": (r"$C_{%d}^{%d}$" % (n, k), c)}
        khac = "C" if loai == "A" else "A"
        return kh[loai], [(loi(1, kh[khac][0]), kh[khac][1]), (loi(2, r"$%d!$" % n), gt(n)), (loi(2, r"$%d!$" % k), gt(k)),
                          (loi(3, r"$%d^{%d}$" % (n, k)), n ** k), (loi(3, r"$%d^{%d}$" % (k, n)), k ** n)]
    ps_a = (r"$\dfrac{%d!}{%d!}$" % (n, n - k), a)
    ps_c = (r"$\dfrac{%d!}{%d!\cdot %d!}$" % (n, k, n - k), c)
    dung, sai = (ps_a, ps_c) if loai == "A" else (ps_c, ps_a)
    return dung, [(loi(1, sai[0]), sai[1]), (loi(4, r"$\dfrac{%d!}{%d!}$" % (n, k)), gt(n) // gt(k)), (loi(5, r"$%d!$" % (n - k)), gt(n - k)),
                  (loi(5, r"$%d!\cdot %d!$" % (k, n - k)), gt(k) * gt(n - k)), (loi(2, r"$%d!$" % n), gt(n))]


CHU_PAC = {
    "P": (r"$n!$", [loi(1, r"$(n-1)!$"), loi(2, r"$n^{n}$"), loi(2, r"$n^{2}$"), loi(3, r"$2^{n}$"), loi(4, r"$n(n-1)$")]),
    "A": (r"$\dfrac{n!}{(n-k)!}$",
          [loi(1, r"$\dfrac{n!}{k!(n-k)!}$"), loi(4, r"$\dfrac{n!}{k!}$"), loi(5, r"$(n-k)!$"), loi(5, r"$k!(n-k)!$"), loi(3, r"$n^{k}$")]),
    "C": (r"$\dfrac{n!}{k!(n-k)!}$",
          [loi(1, r"$\dfrac{n!}{(n-k)!}$"), loi(4, r"$\dfrac{n!}{k!}$"), loi(5, r"$k!(n-k)!$"), loi(5, r"$\dfrac{(n-k)!}{k!}$"), loi(3, r"$n^{k}$")]),
}


def _nhan_biet_PAC(socau, dang, loai, ly_do, ket_luan):
    """Khung chung cho ba dạng nhận biết số hoán vị / chỉnh hợp / tổ hợp (không tính ra kết quả)."""
    da_co, cauTN = [], ""
    while len(da_co) < socau:
        kieu = random.choice(["cong_thuc", "khai_niem", "tinh_huong", "tinh_huong"])
        if kieu == "cong_thuc":
            debai = random.choice(CONG_THUC_PAC[loai])
            dung, nhieu = CHU_PAC[loai]
            nhieu = nhieu[:1] + random.sample(nhieu[1:], 2)
            giai = ly_do
        else:
            n = random.randint(4, 9) if loai == "P" else random.randint(5, 9)
            k = random.randint(2, n - 2)
            if kieu == "khai_niem":
                debai = random.choice(KHAI_NIEM_PAC[loai]) % {"n": n, "k": k}
            else:
                th, k_co_dinh = random.choice(TINH_HUONG_PAC[loai])
                k = k_co_dinh or k
                debai = random.choice(HOI_PAC) % (th % {"n": n, "k": k})
            (dung, gia_tri), ung_vien = _phuong_an_PAC(loai, n, k, random.randint(0, 1))
            nhieu, da_dung = [], [gia_tri]
            for x, v in ung_vien[:1] + random.sample(ung_vien[1:], len(ung_vien) - 1):
                if v not in da_dung and len(nhieu) < 3:        # khác giá trị thì mới chắc chắn là phương án sai
                    nhieu.append(x)
                    da_dung.append(v)
            giai = ly_do + "\\\\\n" + ket_luan % {"n": n, "k": k, "dung": dung}
        if debai in da_co:
            continue
        da_co.append(debai)
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C8_B24_NB131_MC_A_01(socau, dang=1):
    """Nhận biết số hoán vị: công thức hoặc biểu thức n! với số cụ thể, không tính ra."""
    return _nhan_biet_PAC(
        socau, dang, "P",
        r"Mỗi cách sắp xếp \textbf{tất cả} $n$ phần tử theo một thứ tự là một hoán vị, số các hoán vị là $P_n = n!$.",
        r"Ở đây $n = %(n)d$ nên kết quả là %(dung)s.")


def L10_C8_B24_NB132_MC_A_01(socau, dang=1):
    """Nhận biết số chỉnh hợp: công thức hoặc biểu thức với số cụ thể, không tính ra."""
    return _nhan_biet_PAC(
        socau, dang, "A",
        r"Mỗi cách lấy $k$ phần tử từ $n$ phần tử rồi \textbf{sắp thứ tự} là một chỉnh hợp chập $k$ của $n$ phần tử, "
        r"số các chỉnh hợp là $A_n^k = \dfrac{n!}{(n-k)!}$.",
        r"Ở đây có kể thứ tự, $n = %(n)d$, $k = %(k)d$ nên kết quả là %(dung)s.")


def L10_C8_B24_NB133_MC_A_01(socau, dang=1):
    """Nhận biết số tổ hợp: công thức hoặc biểu thức với số cụ thể, không tính ra."""
    return _nhan_biet_PAC(
        socau, dang, "C",
        r"Mỗi cách lấy $k$ phần tử từ $n$ phần tử, \textbf{không} kể thứ tự, là một tổ hợp chập $k$ của $n$ phần tử, "
        r"số các tổ hợp là $C_n^k = \dfrac{n!}{k!(n-k)!}$.",
        r"Ở đây không kể thứ tự, $n = %(n)d$, $k = %(k)d$ nên kết quả là %(dung)s.")


def _ky_hieu_PAC(loai, n, k):
    if loai == "P":
        return "$P_{%d}$" % n
    if loai == "A":
        return "$A_{%d}^{%d}$" % (n, k)
    return "$C_{%d}^{%d}$" % (n, k)


def _tinh_PAC(loai, n, k):
    if loai == "P":
        return _hv(n)
    if loai == "A":
        return calculate_permutations(n, k)
    return calculate_coefficient(n, k)


def L10_C8_B24_TH134_MC_A_01(socau, dang=1):
    """Tính số hoán vị, chỉnh hợp, tổ hợp bằng công thức.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        loai = random.choice(["P", "A", "C"])
        n = random.randint(5, 8)
        k = random.randint(2, n - 2)
        v = (loai, n, k)
        if v not in gt:
            gt.append(v)

    cauTN = ""
    for loai, n, k in gt:
        kq = _tinh_PAC(loai, n, k)
        # nhiễu: các giá trị LÁNG GIỀNG mà học sinh hay nhầm sang
        ung_vien = [(_tinh_PAC("A", n, k), {"C": 1, "P": 3}.get(loai)), (_tinh_PAC("C", n, k), {"A": 2, "P": 3}.get(loai)),
                    (_tinh_PAC("P", k, k), 5 if loai == "P" else 3), (_tinh_PAC("A", n, n - k), {"A": 4, "P": 3}.get(loai)),
                    _tinh_PAC("C", n, n - k) + 1]
        gia_tri, ma = _ma8(kq, ung_vien)
        nhieu = [_gan8(x, ma, "$%d$") for x in _ba_nhieu8(
            kq, gia_tri, buoc=lambda t: kq + 3 * t)]
        if loai == "P":
            ct = r"$P_{%d} = %d! = %d$" % (n, n, kq)
            nhac = r"$P_n = n!$"
        elif loai == "A":
            ct = (r"$A_{%d}^{%d} = \dfrac{%d!}{\left(%d - %d\right)!} "
                  r"= \dfrac{%d!}{%d!} = %d$" % (n, k, n, n, k, n, n - k, kq))
            nhac = r"$A_n^k = \dfrac{n!}{(n-k)!}$"
        else:
            ct = (r"$C_{%d}^{%d} = \dfrac{%d!}{%d!\left(%d - %d\right)!} = %d$"
                  % (n, k, n, k, n, k, kq))
            nhac = r"$C_n^k = \dfrac{n!}{k!(n-k)!}$"

        debai = r"Giá trị của %s bằng bao nhiêu?" % _ky_hieu_PAC(loai, n, k)
        giai = r"Áp dụng công thức %s:" % nhac + "\\\\\n" + ct + "."
        cauTN += MC_SA_answer_text(debai, "$%d$" % kq, nhieu, giai, 0, 0, dang)
    return cauTN


@sa_bon_ki_tu
def L10_C8_B24_TH134_SA_A_01(socau):
    """Giá trị của biểu thức chứa hoán vị, chỉnh hợp, tổ hợp.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        n = random.randint(5, 9)
        k = random.randint(2, n - 2)
        if (n, k) not in gt:
            gt.append((n, k))

    cau = ""
    for n, k in gt:
        a = calculate_permutations(n, k)
        c = calculate_coefficient(n, k)
        kq = a + c
        debai = (r"Tính giá trị của biểu thức $M = A_{%d}^{%d} + C_{%d}^{%d}$."
                 % (n, k, n, k))
        giai = (r"$A_{%d}^{%d} = \dfrac{%d!}{%d!} = %d$." % (n, k, n, n - k, a) +
                "\\\\\n"
                r"$C_{%d}^{%d} = \dfrac{%d!}{%d!\cdot %d!} = %d$."
                % (n, k, n, k, n - k, c) +
                "\\\\\n"
                r"Vậy $M = %d + %d = %d$." % (a, c, kq))
        gia_tri, ma = _ma8(kq, [(a - c, 80), (a * c, 6), (a, 7), (c, 7)])
        nhieu = [_gan8(x, ma) for x in _ba_nhieu8(kq, gia_tri, buoc=lambda t: kq + 11 * t)]
        cau += MC_SA_answer_const(debai, kq, nhieu, giai, 0, 0, 2)
    return cau


def _mtct(socau, dang, loai, ten, nhac):
    """Khung chung cho ba dạng tính bằng máy tính cầm tay.

    Số liệu cố ý lấy lớn để bấm tay không xuể - đúng tinh thần
    "tính bằng máy tính cầm tay" của Mapping.
    """
    gt = []
    while len(gt) < socau:
        if loai == "P":
            n, k = random.randint(7, 13), 0
        else:
            n = random.randint(11, 16)
            k = random.randint(3, 6)
        if (n, k) not in gt or len(gt) >= 7:          # hoán vị chỉ có 7 bộ số, hết thì cho lặp (tránh treo)
            gt.append((n, k))

    cauTN = ""
    for n, k in gt:
        kq = _tinh_PAC(loai, n, k)
        if loai == "P":
            ung_vien = [(_hv(n - 1), 1), (n * n, 2), kq // 2]
        else:
            ung_vien = [(_tinh_PAC("C" if loai == "A" else "A", n, k), 1), (_hv(n), 2), kq // 2]
        gia_tri, ma = _ma8(kq, ung_vien)
        nhieu = [_gan8(x, ma, "$%d$") for x in _ba_nhieu8(
            kq, gia_tri, buoc=lambda t: kq + 13 * t)]
        debai = (r"Dùng máy tính cầm tay, tính %s. Kết quả bằng bao nhiêu?"
                 % _ky_hieu_PAC(loai, n, k))
        giai = (r"Trên máy tính cầm tay, %s" % nhac + "\\\\\n" +
                r"Kết quả: %s $= %d$." % (_ky_hieu_PAC(loai, n, k), kq))
        cauTN += MC_SA_answer_text(debai, "$%d$" % kq, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C8_B24_TH135_MC_A_01(socau, dang=1):
    """Tính số hoán vị bằng máy tính cầm tay.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    return _mtct(socau, dang, "P", "hoán vị",
                 r"nhập số $n$ rồi bấm phím $x!$ (có thể phải bấm "
                 r"\texttt{SHIFT} trước), vì $P_n = n!$.")


def L10_C8_B24_TH136_MC_A_01(socau, dang=1):
    """Tính số chỉnh hợp bằng máy tính cầm tay.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    return _mtct(socau, dang, "A", "chỉnh hợp",
                 r"nhập $n$, bấm phím $nPr$, rồi nhập $k$.")


def L10_C8_B24_TH137_MC_A_01(socau, dang=1):
    """Tính số tổ hợp bằng máy tính cầm tay.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    return _mtct(socau, dang, "C", "tổ hợp",
                 r"nhập $n$, bấm phím $nCr$, rồi nhập $k$.")


# (loại, đề nhận %(n)d, %(k)d; k cố định hoặc None; lí do)
VD138_PAC = [
    ("A", r"Một câu lạc bộ có $%(n)d$ thành viên. Cần chọn ra $%(k)d$ bạn giữ $%(k)d$ chức vụ \textbf{khác nhau} của câu lạc bộ. Hỏi có bao nhiêu cách?", None,
     r"Các chức vụ khác nhau nên có kể thứ tự."),
    ("A", r"Có $%(n)d$ vận động viên dự một cuộc thi chạy, không có hai người nào về đích cùng lúc. Hỏi có bao nhiêu khả năng trao ba huy chương vàng, bạc, đồng cho ba người về đích đầu tiên?", 3,
     r"Ba huy chương khác nhau nên có kể thứ tự."),
    ("A", r"Trường có $%(n)d$ giáo viên có thể coi thi. Cần phân công $%(k)d$ giáo viên coi thi ở $%(k)d$ phòng khác nhau, mỗi phòng một người. Hỏi có bao nhiêu cách phân công?", None,
     r"Các phòng thi khác nhau nên có kể thứ tự."),
    ("A", r"Có $%(n)d$ bạn đủ điều kiện nhận quà. Ban tổ chức trao $%(k)d$ phần quà \textbf{khác nhau} cho $%(k)d$ bạn, mỗi bạn một phần. Hỏi có bao nhiêu cách trao quà?", None,
     r"Các phần quà khác nhau nên có kể thứ tự."),
    ("A", r"Huấn luyện viên chọn $%(k)d$ trong $%(n)d$ vận động viên và xếp thứ tự chạy cho đội chạy tiếp sức. Hỏi có bao nhiêu cách?", 4,
     r"Thứ tự chạy khác nhau cho hai cách khác nhau nên có kể thứ tự."),
    ("C", r"Một câu lạc bộ có $%(n)d$ thành viên. Cần chọn ra $%(k)d$ bạn cùng tham gia một đội tình nguyện. Hỏi có bao nhiêu cách?", None,
     r"Các bạn trong đội có vai trò như nhau nên không kể thứ tự."),
    ("C", r"Có $%(n)d$ bạn đủ điều kiện nhận quà. Ban tổ chức trao $%(k)d$ phần quà \textbf{giống nhau} cho $%(k)d$ bạn, mỗi bạn một phần. Hỏi có bao nhiêu cách trao quà?", None,
     r"Các phần quà giống nhau nên chỉ cần chọn ra các bạn được nhận, không kể thứ tự."),
    ("C", r"Trong giờ kiểm tra vấn đáp, mỗi học sinh bốc cùng lúc $%(k)d$ câu hỏi từ hộp có $%(n)d$ câu hỏi khác nhau. Hỏi có bao nhiêu khả năng xảy ra?", None,
     r"Các câu hỏi được bốc cùng lúc nên không kể thứ tự."),
    ("C", r"Một cửa hàng có $%(n)d$ loại trái cây. Cô Thu chọn $%(k)d$ loại khác nhau để xếp vào một giỏ quà. Hỏi có bao nhiêu cách chọn?", None,
     r"Các loại trái cây được chọn có vai trò như nhau nên không kể thứ tự."),
    ("P", r"Xếp $%(n)d$ vận động viên vào $%(n)d$ đường chạy khác nhau, mỗi đường một người. Hỏi có bao nhiêu cách xếp?", None,
     r"Mỗi cách xếp là một cách sắp thứ tự tất cả các vận động viên."),
    ("P", r"Công ty lần lượt phỏng vấn $%(n)d$ ứng viên trong một buổi sáng, mỗi lượt một người. Hỏi có bao nhiêu cách sắp thứ tự phỏng vấn?", None,
     r"Mỗi cách xếp là một cách sắp thứ tự tất cả các ứng viên."),
]


def _kieu_PAC(mau):
    loai, de, k, ly_do = mau
    n = random.randint(5, 8) if loai == "P" else random.randint(8, 15)
    k = k or random.choice([3, 4])
    a, c = calculate_permutations(n, k), calculate_coefficient(n, k)
    if loai == "P":
        kq, ket = _hv(n), r"Số cách là số hoán vị của $%d$ phần tử: $P_{%d} = %d! = %d$." % (n, n, n, _hv(n))
        nhieu = [(_hv(n - 1), 6), (n * n, 3), (2 ** n, 3), n * (n + 1) // 2]
    elif loai == "A":
        kq, ket = a, r"Số cách là số chỉnh hợp chập $%d$ của $%d$ phần tử: $A_{%d}^{%d} = %d$." % (k, n, n, k, a)
        nhieu = [(c, 1), (n ** k, 3), (n * k, 4), _hv(k)]
    else:
        kq, ket = c, r"Số cách là số tổ hợp chập $%d$ của $%d$ phần tử: $C_{%d}^{%d} = %d$." % (k, n, n, k, c)
        nhieu = [(a, 2), (n ** k, 3), (n * k, 4), _hv(k)]
    return de % {"n": n, "k": k}, kq, nhieu, ly_do + XD8 + ket


def L10_C8_B24_VD138_MC_A_01(socau, dang=1):
    """Bài toán đếm thực tiễn dùng hoán vị, chỉnh hợp, tổ hợp: mười một tình huống.

    CLAUDE 29/12/2026: thêm tình huống (trước chỉ có hai) - co Lan duyet lai.
    """
    return _cau8(socau, [lambda m=m: _kieu_PAC(m) for m in VD138_PAC], dang)


# (đề; tên hai phần tử đặc biệt; hỏi b; hỏi c kiểu 1; hỏi c kiểu 2)
VD138_XEP = [
    (r"Xếp $%d$ học sinh, trong đó có hai bạn An và Bình, thành một hàng ngang. Các học sinh đôi một khác nhau.", r"An và Bình",
     r"Hỏi có bao nhiêu cách xếp sao cho An và Bình \textbf{đứng cạnh nhau}?",
     r"Hỏi có bao nhiêu cách xếp sao cho An và Bình \textbf{không đứng cạnh nhau}?",
     r"Hỏi có bao nhiêu cách xếp sao cho An và Bình đứng ở \textbf{hai đầu hàng}?"),
    (r"Gia đình bạn Lan có $%d$ người, trong đó có ông và bà, đứng thành một hàng ngang để chụp ảnh.", r"ông và bà",
     r"Hỏi có bao nhiêu cách xếp sao cho ông và bà \textbf{đứng cạnh nhau}?",
     r"Hỏi có bao nhiêu cách xếp sao cho ông và bà \textbf{không đứng cạnh nhau}?",
     r"Hỏi có bao nhiêu cách xếp sao cho ông và bà đứng ở \textbf{hai đầu hàng}?"),
    (r"Xếp $%d$ quyển sách khác nhau, trong đó có một quyển sách Toán và một quyển sách Tin học, thành một hàng trên giá.", r"quyển sách Toán và quyển sách Tin học",
     r"Hỏi có bao nhiêu cách xếp sao cho quyển sách Toán và quyển sách Tin học \textbf{nằm cạnh nhau}?",
     r"Hỏi có bao nhiêu cách xếp sao cho quyển sách Toán và quyển sách Tin học \textbf{không nằm cạnh nhau}?",
     r"Hỏi có bao nhiêu cách xếp sao cho quyển sách Toán và quyển sách Tin học nằm ở \textbf{hai đầu hàng}?"),
    (r"Một chương trình văn nghệ có $%d$ tiết mục khác nhau, trong đó có đúng hai tiết mục múa. Ban tổ chức sắp thứ tự biểu diễn cho các tiết mục.", r"hai tiết mục múa",
     r"Hỏi có bao nhiêu cách xếp sao cho hai tiết mục múa \textbf{diễn liền nhau}?",
     r"Hỏi có bao nhiêu cách xếp sao cho hai tiết mục múa \textbf{không diễn liền nhau}?",
     r"Hỏi có bao nhiêu cách xếp sao cho \textbf{mở đầu và kết thúc} chương trình đều là tiết mục múa?"),
    (r"Một bãi có $%d$ ô đỗ liền nhau thành một hàng. Xếp $%d$ ô tô khác nhau, trong đó có đúng hai xe màu đỏ, vào các ô đó, mỗi ô một xe.", r"hai xe màu đỏ",
     r"Hỏi có bao nhiêu cách xếp sao cho hai xe màu đỏ \textbf{đỗ cạnh nhau}?",
     r"Hỏi có bao nhiêu cách xếp sao cho hai xe màu đỏ \textbf{không đỗ cạnh nhau}?",
     r"Hỏi có bao nhiêu cách xếp sao cho hai xe màu đỏ đỗ ở \textbf{hai ô ngoài cùng}?"),
]


def L10_C8_B24_VD138_TL_A_01(socau, dong=1):
    """Tự luận: bài toán xếp thứ tự có điều kiện ràng buộc, năm bối cảnh.

    Hai phần tử phải đứng cạnh nhau - cách làm "buộc thành một khối" là cách chuẩn của SGK lớp 10, chỉ dùng hoán vị.
    CLAUDE 29/12/2026: thêm bối cảnh và câu hỏi "ở hai đầu" - co Lan duyet lai.
    """
    xoay, da_co, cauTN, thu = _xoay8(len(VD138_XEP)), set(), "", 0
    while len(da_co) < socau:
        mau, hai, hoi_b, hoi_c1, hoi_c2 = VD138_XEP[next(xoay)]
        n, thu = random.randint(5, 8), thu + 1
        debai = mau % ((n,) * mau.count("%d"))
        if debai in da_co and thu < 200:                 # hết đề khác nhau thì mới cho lặp
            continue
        da_co.add(debai if debai not in da_co else debai + str(thu))
        tong, ke = _hv(n), 2 * _hv(n - 1)
        giai_a = (r"Mỗi cách xếp là một hoán vị của $%d$ phần tử." % n
                  + XD8 + r"Số cách xếp là $P_{%d} = %d! = %d$." % (n, n, tong))
        giai_b = (r"Coi %s là một khối. Khi đó cần xếp thứ tự $%d$ đối tượng (khối đó và $%d$ đối tượng còn lại), có $%d! = %d$ cách."
                  % (hai, n - 1, n - 2, n - 1, _hv(n - 1))
                  + XD8 + r"Trong khối, hai vị trí đổi chỗ cho nhau được $2$ cách."
                  + XD8 + r"Vậy số cách xếp là $%d\cdot 2 = %d$." % (_hv(n - 1), ke))
        giai_c1 = (r"Lấy tổng số cách xếp trừ đi số cách xếp ở trường hợp ngược lại (cạnh nhau, có $2\cdot %d! = %d$ cách):" % (n - 1, ke)
                   + XD8 + r"$%d - %d = %d$ cách." % (tong, ke, tong - ke))
        kq_c2 = 2 * _hv(n - 2)
        giai_c2 = (r"Xếp %s vào hai vị trí ngoài cùng: $2$ cách." % hai
                   + XD8 + r"Xếp $%d$ đối tượng còn lại vào các vị trí ở giữa: $%d! = %d$ cách." % (n - 2, n - 2, _hv(n - 2))
                   + XD8 + r"Theo quy tắc nhân, số cách xếp là $2\cdot %d = %d$." % (_hv(n - 2), kq_c2))
        # Đúng hai ý mỗi câu; ý sau không cần lời giải của ý đã bỏ
        y_a, y_b = (r"Hỏi có bao nhiêu cách xếp?", "%d" % tong, giai_a), (hoi_b, "%d" % ke, giai_b)
        hai_y = random.choice([[y_a, y_b], [y_a, (hoi_c2, "%d" % kq_c2, giai_c2)],
                               [y_b, (hoi_c1, "%d" % (tong - ke), r"Tổng số cách xếp là $%d! = %d$." % (n, tong) + XD8 + giai_c1)]])
        cauTN += TL_answer_text(debai, hai_y, 0, 0, dong)
    return cauTN


# =====================================================================
# BÀI 25. NHỊ THỨC NEWTON
# Lớp 10 CHỈ học n = 4 và n = 5 (SGK KNTT), không dùng n tổng quát.
# =====================================================================

def _da_thuc(hs):
    r"""Viết đa thức $\sum hs[k]\,x^{n-k}$ thành LaTeX, n = len(hs) - 1."""
    n = len(hs) - 1
    cac_hang = []
    for k, c in enumerate(hs):
        mu = n - k
        if c == 0:
            continue
        if mu == 0:
            bien = ""
        elif mu == 1:
            bien = "x"
        else:
            bien = "x^{%d}" % mu
        if bien and abs(c) == 1:
            he_so = "" if c > 0 else "-"
        else:
            he_so = "%d" % c
        hang = he_so + bien
        if not cac_hang:
            cac_hang.append(hang)
        elif c > 0:
            cac_hang.append("+ " + hang)
        else:
            cac_hang.append("- " + hang.lstrip("-"))
    return "$" + " ".join(cac_hang) + "$"


def _khai_trien(socau, dang, n):
    """Khung chung cho hai dạng khai triển nhị thức, n = 4 hoặc n = 5."""
    gt = []
    while len(gt) < socau:
        a = random.choice([2, 3, 4, 5, -2, -3, -4, -5])
        if a not in gt or len(gt) >= 8:               # có 8 giá trị, hết thì cho lặp
            gt.append(a)

    cauTN = ""
    for a in gt:
        dung_hs = [calculate_coefficient(n, k) * a ** k for k in range(n + 1)]
        sai1 = [calculate_coefficient(n, k) * a for k in range(n + 1)]
        sai2 = [a ** k for k in range(n + 1)]
        sai3 = [(-1) ** k * calculate_coefficient(n, k) * a ** k
                for k in range(n + 1)]
        dung = _da_thuc(dung_hs)
        nhieu = _ba_nhieu8(dung, [loi(1, _da_thuc(sai1)), loi(2, _da_thuc(sai2)),
                                  loi(3, _da_thuc(sai3))],
                           buoc=lambda t: _da_thuc(
                               [calculate_coefficient(n, k) * a ** k + t
                                for k in range(n + 1)]))

        dau = "+" if a > 0 else "-"
        debai = (r"Khai triển nhị thức Newton $\left(x %s %d\right)^{%d}$ ta "
                 r"được kết quả nào sau đây?" % (dau, abs(a), n))

        cac_dong = []
        for k in range(n + 1):
            cac_dong.append(
                r"$C_{%d}^{%d}\,x^{%d}\cdot\left(%d\right)^{%d} = %d x^{%d}$"
                % (n, k, n - k, a, k, dung_hs[k], n - k))
        giai = (r"Công thức nhị thức Newton:"
                "\\\\\n"
                r"$\left(x + a\right)^{%d} = C_{%d}^{0}x^{%d} + "
                r"C_{%d}^{1}x^{%d}a + \ldots + C_{%d}^{%d}a^{%d}$, "
                r"với $a = %d$." % (n, n, n, n, n - 1, n, n, n, a) +
                "\\\\\n" + ";\\\\\n".join(cac_dong) + "." +
                "\\\\\n"
                r"Cộng lại được %s." % dung)
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C8_B25_TH139_MC_A_01(socau, dang=1):
    """Khai triển nhị thức Newton với n = 4.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    return _khai_trien(socau, dang, 4)


def L10_C8_B25_TH140_MC_A_01(socau, dang=1):
    """Khai triển nhị thức Newton với n = 5.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    return _khai_trien(socau, dang, 5)


def _he_so_mot_nhi_thuc(socau, n):
    """Khung chung: hệ số của x^k trong khai triển (a + bx)^n."""
    gt = []
    while len(gt) < socau:
        a = random.randint(1, 3)
        b = random.choice([2, 3, -2, -3])
        k = random.randint(1, n - 1)
        v = (a, b, k)
        if v not in gt:
            gt.append(v)

    cau = ""
    for a, b, k in gt:
        kq = calculate_coefficient(n, k) * a ** (n - k) * b ** k
        dau = "+" if b > 0 else "-"
        debai = (r"Tìm hệ số của $x^{%d}$ trong khai triển "
                 r"$\left(%d %s %dx\right)^{%d}$."
                 % (k, a, dau, abs(b), n))
        giai = (r"Số hạng tổng quát của khai triển "
                r"$\left(a + bx\right)^{%d}$ là $C_{%d}^{k}\,a^{%d-k}\,"
                r"\left(bx\right)^{k}$, với $a = %d$, $b = %d$."
                % (n, n, n, a, b) +
                "\\\\\n"
                r"Số hạng chứa $x^{%d}$ ứng với $k = %d$:" % (k, k) +
                "\\\\\n"
                r"$C_{%d}^{%d}\cdot %d^{%d}\cdot\left(%d\right)^{%d} = %d$."
                % (n, k, a, n - k, b, k, kq) +
                "\\\\\n"
                r"Vậy hệ số cần tìm là $%d$." % kq)
        gia_tri, ma = _ma8(kq, [(calculate_coefficient(n, k) * a ** k * b ** (n - k), 4),
                                (calculate_coefficient(n, k) * b ** k, 5),
                                (a ** (n - k) * b ** k, 2),
                                (-kq, 3)])
        nhieu = [_gan8(x, ma) for x in _ba_nhieu8(kq, gia_tri, buoc=lambda t: kq + 7 * t)]
        cau += MC_SA_answer_const(debai, kq, nhieu, giai, 0, 0, 2)
    return cau


def L10_C8_B25_TH139_SA_A_01(socau):
    """Hệ số trong khai triển với n = 4.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    return _he_so_mot_nhi_thuc(socau, 4)


@sa_bon_ki_tu
def L10_C8_B25_TH140_SA_A_01(socau):
    """Hệ số trong khai triển với n = 5.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    return _he_so_mot_nhi_thuc(socau, 5)


def _ng8(x):
    """Số nguyên, có ngoặc khi âm (để viết luỹ thừa, tích)."""
    return "%d" % x if x >= 0 else r"\left(%d\right)" % x


def _nt8(c, d, bien="x"):
    """Nhị thức c + d.x viết gọn: 1 - 2x, 3 + x."""
    return "%d %s %s%s" % (c, "+" if d > 0 else "-", "" if abs(d) == 1 else abs(d), bien)


def _hs8(c, d, n):
    """Hệ số của x^0, x^1, ..., x^n trong khai triển (c + dx)^n."""
    return [math.comb(n, k) * c ** (n - k) * d ** k for k in range(n + 1)]


def _cong_dau(ds):
    """Tổng các số nguyên, số âm có ngoặc: 1 + (-8) + 24."""
    return " + ".join("%d" % x if x >= 0 or i == 0 else r"\left(%d\right)" % x for i, x in enumerate(ds))


def _luy8(k, bien="x"):
    return bien if k == 1 else "%s^{%d}" % (bien, k)


def _kieu_tong_hai_nhi_thuc():
    a, b, k = random.choice([1, 2, 3, -1, -2]), random.choice([1, 2, 3, -1, -2]), random.choice([2, 3])
    dau = random.choice(["+", "-"])
    p, q = math.comb(4, k) * a ** k, math.comb(5, k) * b ** k
    kq = p + q if dau == "+" else p - q
    de = (r"Tìm hệ số của $x^{%d}$ trong khai triển của biểu thức $P(x) = \left(%s\right)^{4} %s \left(%s\right)^{5}$."
          % (k, _nt8(1, a), dau, _nt8(1, b)))
    giai = (r"Hệ số của $x^{%d}$ trong $\left(%s\right)^{4}$ là $C_{4}^{%d}\cdot %s^{%d} = %d$." % (k, _nt8(1, a), k, _ng8(a), k, p)
            + XD8 + r"Hệ số của $x^{%d}$ trong $\left(%s\right)^{5}$ là $C_{5}^{%d}\cdot %s^{%d} = %d$." % (k, _nt8(1, b), k, _ng8(b), k, q)
            + XD8 + r"Vậy hệ số cần tìm là $%d %s %s = %d$." % (p, dau, _ng8(q), kq))
    return de, kq, [(p - q if dau == "+" else p + q, 80), (p, 2), (q, 2), p * q], giai


def _kieu_nhan_nhi_thuc():
    c, d = random.choice([1, 2, 3, 4]), random.choice([1, 2, -1, 3, -2])
    a, n = random.choice([1, 2, -1, -2, 3]), random.choice([4, 5])
    k = random.randint(2, 3)
    h = _hs8(1, a, n)
    kq = c * h[k] + d * h[k - 1]
    de = (r"Tìm hệ số của $x^{%d}$ trong khai triển của biểu thức $P(x) = \left(%s\right)\left(%s\right)^{%d}$." % (k, _nt8(c, d), _nt8(1, a), n))
    giai = (r"Trong khai triển $\left(%s\right)^{%d}$, hệ số của $x^{%d}$ là $C_{%d}^{%d}\cdot %s^{%d} = %d$, hệ số của $%s$ là $C_{%d}^{%d}\cdot %s^{%d} = %d$."
            % (_nt8(1, a), n, k, n, k, _ng8(a), k, h[k], _luy8(k - 1), n, k - 1, _ng8(a), k - 1, h[k - 1])
            + XD8 + r"Số hạng chứa $x^{%d}$ của $P(x)$ có được khi nhân $%d$ với số hạng chứa $x^{%d}$ và nhân $%s$ với số hạng chứa $%s$."
            % (k, c, k, _nt8(0, d)[2:].replace(" ", "").lstrip("+"), _luy8(k - 1))
            + XD8 + r"Vậy hệ số cần tìm là $%d\cdot %s + %s\cdot %s = %d$." % (c, _ng8(h[k]), _ng8(d), _ng8(h[k - 1]), kq))
    return de, kq, [(c * h[k], 4), (c * h[k] - d * h[k - 1], 80), (d * h[k] + c * h[k - 1], 5), h[k]], giai


def _kieu_tim_a():
    n, k, a = random.choice([4, 5]), random.choice([2, 3]), random.randint(2, 6)
    c = math.comb(n, k)
    N = c * a ** k
    de = (r"Biết hệ số của $x^{%d}$ trong khai triển của $\left(1 + ax\right)^{%d}$ bằng $%d$, với $a$ là số thực dương. Tìm $a$." % (k, n, N))
    giai = (r"Hệ số của $x^{%d}$ trong khai triển là $C_{%d}^{%d}\cdot a^{%d} = %da^{%d}$." % (k, n, k, k, c, k)
            + XD8 + r"Ta có $%da^{%d} = %d$, suy ra $a^{%d} = %d$. Vì $a > 0$ nên $a = %d$." % (c, k, N, k, a ** k, a))
    return de, a, [(a ** k, 6), a + 1, a - 1, c], giai


def _kieu_x_binh():
    n, a, b = random.choice([4, 5]), random.choice([1, 2, 3]), random.choice([2, 3, -1, -2])
    j = random.randint(1, n - 1)
    kq = math.comb(n, j) * a ** j * b ** (n - j)
    trong = "%sx^{2} %s %d" % ("" if a == 1 else a, "+" if b > 0 else "-", abs(b))
    de = r"Tìm hệ số của $x^{%d}$ trong khai triển của $\left(%s\right)^{%d}$." % (2 * j, trong, n)
    giai = (r"Số hạng chứa $x^{%d}$ là số hạng chứa $\left(x^{2}\right)^{%d}$, bằng $C_{%d}^{%d}\left(%sx^{2}\right)^{%d}\cdot %s^{%d}$."
            % (2 * j, j, n, j, "" if a == 1 else a, j, _ng8(b), n - j)
            + XD8 + r"Vậy hệ số cần tìm là $%d\cdot %d\cdot %s = %d$." % (math.comb(n, j), a ** j, _ng8(b ** (n - j)), kq))
    return de, kq, [(math.comb(n, j), 7), (math.comb(n, j) * a ** (n - j) * b ** j, 8), (a ** j * b ** (n - j), 1), (-kq, 80)], giai


def _kieu_tong_he_so():
    n, c, d = random.choice([4, 5]), random.choice([1, 2, 3]), random.choice([1, 2, 3, -2, -4, -5])
    if c + d in (0, 1):
        c += 2
    if c == d == 1:
        d = 2
    kq = (c + d) ** n
    de = r"Tính tổng tất cả các hệ số trong khai triển của $\left(%s\right)^{%d}$." % (_nt8(c, d), n)
    giai = (r"Khai triển có dạng $a_0 + a_1x + \cdots + a_{%d}x^{%d}$ nên tổng các hệ số $a_0 + a_1 + \cdots + a_{%d}$ là giá trị của biểu thức tại $x = 1$." % (n, n, n)
            + XD8 + r"Thay $x = 1$, tổng cần tìm là $\left(%s\right)^{%d} = %s^{%d} = %d$." % (_nt8(c, d, "").rstrip() if abs(d) != 1 else "%d %s 1" % (c, "+" if d > 0 else "-"), n, _ng8(c + d), n, kq))
    return de, kq, [((c - d) ** n, 9), (2 ** n, 10), (c ** n + d ** n, 11), ((c + d) * n, 12)], giai


VD141_KIEU = [_kieu_tong_hai_nhi_thuc, _kieu_nhan_nhi_thuc, _kieu_tim_a, _kieu_x_binh, _kieu_tong_he_so]


def L10_C8_B25_VD141_MC_A_01(socau, dang=1):
    """Tìm hệ số, tổng các hệ số trong khai triển nhị thức Newton (n = 4, n = 5): năm kiểu bài VD141_KIEU.

    CLAUDE 29/12/2026: thêm kiểu bài (trước chỉ có tổng hai nhị thức) - co Lan duyet lai.
    """
    return _cau8(socau, VD141_KIEU, dang)


def L10_C8_B25_VD141_SA_A_01(socau):
    """Trả lời ngắn, cùng năm kiểu bài VD141_KIEU với VD141_MC_A.

    CLAUDE 29/12/2026: thêm kiểu bài (trước chỉ có tổng các hệ số) - co Lan duyet lai.
    """
    return _cau8(socau, VD141_KIEU, 2)


# =====================================================================
# CÂU ĐÚNG/SAI - bốn ý phải TĂNG DẦN mức độ NB, TH, VD, VDC
# =====================================================================

class _Lai8(Exception):                    # bộ số không cho đủ phát biểu khác nhau: chọn bộ số khác
    pass


def _y8(cac_menh_de):
    """Một ý Đúng/Sai. Mỗi phần tử: (khuôn có %s, giá trị đúng, các giá trị sai, giải thích, mã năng lực của phát biểu).
    Giá trị sai viết (giá trị, mã lỗi NN) thì HS cho là đúng sẽ được ghi mã đó; không có mã thì ghi .00.
    Trả về ít nhất 4 phát biểu đúng và 4 phát biểu sai, đôi một khác nhau, giá trị sai khác giá trị đúng."""
    dung, sai, da = [], [], set()
    for khuon, gt, ds_sai, ly_do, mnl in cac_menh_de:
        gia_tri, ma = _ma8(gt, ds_sai)
        for v in [gt] + gia_tri:
            p = khuon % v if "%s" in khuon else khuon.replace("%%", "%")
            if p in da:
                continue
            da.add(p)
            if v == gt:
                dung.append((y_dung(mnl, r"{\True %s}" % p), r"Đúng. " + ly_do))
            else:
                sai.append((y_sai(mnl, ma.get(v, 0), r"{%s}" % p), r"Sai. " + ly_do))
    if len(dung) < 4 or len(sai) < 4:
        raise _Lai8()
    return dung + sai


# Mỗi bối cảnh: câu dẫn và các việc cần đếm (hai nhóm: a phần tử loại một, b phần tử loại hai)
TF8_BOI_CANH = [
    {"de": r"Một tổ có $%d$ học sinh nam và $%d$ học sinh nữ, các học sinh đôi một khác nhau.",
     "xep": r"xếp tất cả học sinh của tổ thành một hàng dọc", "chon2": r"chọn $2$ học sinh bất kì của tổ",
     "thutu": r"chọn $2$ học sinh, một bạn làm tổ trưởng và một bạn làm tổ phó", "chon3": r"chọn $3$ học sinh bất kì của tổ",
     "mot": r"chọn $1$ học sinh của tổ", "hai1": r"chọn $2$ học sinh nam", "hai2": r"chọn $2$ học sinh nữ",
     "moi": r"chọn $2$ học sinh gồm $1$ nam và $1$ nữ", "d21": r"chọn $3$ học sinh gồm $2$ nam và $1$ nữ",
     "d12": r"chọn $3$ học sinh gồm $1$ nam và $2$ nữ", "khac": r"chọn $2$ học sinh khác giới tính, một bạn làm tổ trưởng và một bạn làm tổ phó",
     "cung": r"chọn $2$ học sinh cùng giới tính", "it1": r"chọn $3$ học sinh trong đó có ít nhất $1$ nữ",
     "ca2": r"chọn $3$ học sinh có cả nam và nữ", "lien": r"xếp tất cả học sinh của tổ thành một hàng dọc sao cho các bạn nữ đứng liền nhau"},
    {"de": r"Bạn Mai có $%d$ quyển sách Toán và $%d$ quyển sách Ngữ văn, các quyển sách đôi một khác nhau.",
     "xep": r"xếp tất cả các quyển sách thành một hàng ngang trên giá", "chon2": r"chọn $2$ quyển sách bất kì để mang đi",
     "thutu": r"chọn $2$ quyển sách, một quyển tặng bạn An và một quyển tặng bạn Bình", "chon3": r"chọn $3$ quyển sách bất kì để mang đi",
     "mot": r"chọn $1$ quyển sách để đọc", "hai1": r"chọn $2$ quyển sách Toán", "hai2": r"chọn $2$ quyển sách Ngữ văn",
     "moi": r"chọn $2$ quyển sách gồm $1$ quyển Toán và $1$ quyển Ngữ văn", "d21": r"chọn $3$ quyển sách gồm $2$ quyển Toán và $1$ quyển Ngữ văn",
     "d12": r"chọn $3$ quyển sách gồm $1$ quyển Toán và $2$ quyển Ngữ văn", "khac": r"chọn $2$ quyển sách khác môn, một quyển tặng bạn An và một quyển tặng bạn Bình",
     "cung": r"chọn $2$ quyển sách cùng môn", "it1": r"chọn $3$ quyển sách trong đó có ít nhất $1$ quyển Ngữ văn",
     "ca2": r"chọn $3$ quyển sách có cả Toán và Ngữ văn", "lien": r"xếp tất cả các quyển sách thành một hàng ngang trên giá sao cho các quyển Ngữ văn nằm liền nhau"},
    {"de": r"Đội công tác xã hội của một cơ quan có $%d$ nhân viên phòng kĩ thuật và $%d$ nhân viên phòng kinh doanh.",
     "xep": r"xếp tất cả thành viên của đội thành một hàng ngang", "chon2": r"cử $2$ thành viên bất kì của đội cùng đi khảo sát",
     "thutu": r"cử $2$ thành viên, một người đến xã $A$ và một người đến xã $B$", "chon3": r"cử $3$ thành viên bất kì của đội cùng đi khảo sát",
     "mot": r"cử $1$ thành viên của đội đi khảo sát", "hai1": r"cử $2$ nhân viên phòng kĩ thuật cùng đi khảo sát", "hai2": r"cử $2$ nhân viên phòng kinh doanh cùng đi khảo sát",
     "moi": r"cử $2$ thành viên gồm $1$ người phòng kĩ thuật và $1$ người phòng kinh doanh cùng đi khảo sát",
     "d21": r"cử $3$ thành viên gồm $2$ người phòng kĩ thuật và $1$ người phòng kinh doanh cùng đi khảo sát",
     "d12": r"cử $3$ thành viên gồm $1$ người phòng kĩ thuật và $2$ người phòng kinh doanh cùng đi khảo sát",
     "khac": r"cử $2$ thành viên khác phòng, một người đến xã $A$ và một người đến xã $B$",
     "cung": r"cử $2$ thành viên cùng phòng đi khảo sát", "it1": r"cử $3$ thành viên đi khảo sát trong đó có ít nhất $1$ người phòng kinh doanh",
     "ca2": r"cử $3$ thành viên có đủ người của cả hai phòng đi khảo sát", "lien": r"xếp tất cả thành viên của đội thành một hàng ngang sao cho những người phòng kinh doanh đứng liền nhau"},
    {"de": r"Một bể có $%d$ con cá vàng và $%d$ con cá bảy màu, các con cá đôi một khác nhau. Người bán vớt cá từ bể.",
     "xep": r"vớt lần lượt từng con cho đến khi hết cá trong bể", "chon2": r"vớt cùng lúc $2$ con cá bất kì",
     "thutu": r"vớt $2$ con cá, một con thả vào chậu sứ và một con thả vào chậu thuỷ tinh", "chon3": r"vớt cùng lúc $3$ con cá bất kì",
     "mot": r"vớt $1$ con cá", "hai1": r"vớt cùng lúc $2$ con cá vàng", "hai2": r"vớt cùng lúc $2$ con cá bảy màu",
     "moi": r"vớt cùng lúc $2$ con cá gồm $1$ cá vàng và $1$ cá bảy màu", "d21": r"vớt cùng lúc $3$ con cá gồm $2$ cá vàng và $1$ cá bảy màu",
     "d12": r"vớt cùng lúc $3$ con cá gồm $1$ cá vàng và $2$ cá bảy màu", "khac": r"vớt $2$ con cá khác loại, một con thả vào chậu sứ và một con thả vào chậu thuỷ tinh",
     "cung": r"vớt cùng lúc $2$ con cá cùng loại", "it1": r"vớt cùng lúc $3$ con cá trong đó có ít nhất $1$ con cá bảy màu",
     "ca2": r"vớt cùng lúc $3$ con cá có đủ cả hai loại", "lien": r"vớt lần lượt từng con cho đến khi hết cá trong bể sao cho các con cá bảy màu được vớt liên tiếp nhau"},
]


def L10_C8_TF_A_01(socau, socot=1):
    """Đúng/Sai - quy tắc đếm; hoán vị, chỉnh hợp, tổ hợp. Bốn bối cảnh; mỗi ý ít nhất 4 phát biểu đúng, 4 phát biểu sai.

    CLAUDE 29/12/2026: thêm bối cảnh và phát biểu (trước mỗi ý chỉ có 1 đúng, 1 sai) - co Lan duyet lai.
    """
    C, A = calculate_coefficient, calculate_permutations
    xoay, da_co, cauTF = _xoay8(len(TF8_BOI_CANH)), set(), ""
    while len(da_co) < socau:
        bc = TF8_BOI_CANH[next(xoay)]
        a, b = random.sample(range(4, 10), 2)
        n = a + b
        debai = bc["de"] % (a, b)
        if debai in da_co:
            continue

        def cau(viec):                                   # khuôn phát biểu "Số cách ... là $...$"
            return r"Số cách " + bc[viec] + r" là $%s$"
        try:
            ds_abcd = [
                # a) NB - nhận ra công thức, biểu thức chưa tính
                _y8([
                    (cau("xep"), "%d!" % n, [("%d^{2}" % n, 2), ("%d! + %d!" % (a, b), 5), (r"%d!\cdot %d!" % (a, b), 5)],
                     r"Mỗi cách làm là một cách sắp thứ tự tất cả $%d$ phần tử nên số cách là $%d!$." % (n, n), "L10_C8_B24_NB131"),
                    (cau("chon2"), "C_{%d}^{2}" % n, [("A_{%d}^{2}" % n, 1), ("2!", 2)],
                     r"Không kể thứ tự nên mỗi cách là một tổ hợp chập $2$ của $%d$ phần tử, số cách là $C_{%d}^{2}$." % (n, n), "L10_C8_B24_NB133"),
                    (cau("thutu"), "A_{%d}^{2}" % n, [("C_{%d}^{2}" % n, 1), ("%d!" % n, 2)],
                     r"Hai vai trò khác nhau nên có kể thứ tự, mỗi cách là một chỉnh hợp chập $2$ của $%d$ phần tử, số cách là $A_{%d}^{2}$." % (n, n), "L10_C8_B24_NB132"),
                    (cau("chon3"), "C_{%d}^{3}" % n, [("A_{%d}^{3}" % n, 1), ("3!", 2)],
                     r"Không kể thứ tự nên mỗi cách là một tổ hợp chập $3$ của $%d$ phần tử, số cách là $C_{%d}^{3}$." % (n, n), "L10_C8_B24_NB133"),
                    (cau("mot"), "%d + %d" % (a, b), [(r"%d\cdot %d" % (a, b), 1)],
                     r"Chọn trong loại thứ nhất hoặc trong loại thứ hai nên dùng quy tắc cộng, số cách là $%d + %d$." % (a, b), "L10_C8_B23_NB125"),
                ]),
                # b) TH - thay số vào đúng một công thức
                _y8([
                    (cau("chon2"), C(n, 2), [(A(n, 2), 2), (2 * n, 4)], r"Số cách là $C_{%d}^{2} = %d$ (không kể thứ tự)." % (n, C(n, 2)), "L10_C8_B24_TH138"),
                    (cau("thutu"), A(n, 2), [(C(n, 2), 1), (n * n, 3)], r"Số cách là $A_{%d}^{2} = %d\cdot %d = %d$ (có kể thứ tự)." % (n, n, n - 1, A(n, 2)), "L10_C8_B24_TH138"),
                    (cau("chon3"), C(n, 3), [(A(n, 3), 2), (3 * n, 4)], r"Số cách là $C_{%d}^{3} = %d$ (không kể thứ tự)." % (n, C(n, 3)), "L10_C8_B24_TH138"),
                    (cau("hai1"), C(a, 2), [(A(a, 2), 2), (2 * a, 4)], r"Số cách là $C_{%d}^{2} = %d$ (không kể thứ tự)." % (a, C(a, 2)), "L10_C8_B24_TH138"),
                    (cau("hai2"), C(b, 2), [(A(b, 2), 2), (2 * b, 4)], r"Số cách là $C_{%d}^{2} = %d$ (không kể thứ tự)." % (b, C(b, 2)), "L10_C8_B24_TH138"),
                ]),
                # c) VD - phối hợp quy tắc nhân với tổ hợp
                _y8([
                    (cau("moi"), a * b, [(a + b, 7), (C(n, 2), 8)], r"Theo quy tắc nhân, số cách là $%d\cdot %d = %d$." % (a, b, a * b), "L10_C8_B24_VD138"),
                    (cau("d21"), C(a, 2) * b, [(C(a, 2) + b, 7), (A(a, 2) * b, 2)],
                     r"Theo quy tắc nhân, số cách là $C_{%d}^{2}\cdot %d = %d\cdot %d = %d$." % (a, b, C(a, 2), b, C(a, 2) * b), "L10_C8_B24_VD138"),
                    (cau("d12"), a * C(b, 2), [(a + C(b, 2), 7), (a * A(b, 2), 2)],
                     r"Theo quy tắc nhân, số cách là $%d\cdot C_{%d}^{2} = %d\cdot %d = %d$." % (a, b, a, C(b, 2), a * C(b, 2)), "L10_C8_B24_VD138"),
                    (cau("khac"), 2 * a * b, [(a * b, 21), (A(n, 2), 8)],
                     r"Chọn mỗi loại một phần tử có $%d\cdot %d = %d$ cách, rồi phân hai vai trò có $2$ cách, nên số cách là $%d\cdot 2 = %d$." % (a, b, a * b, a * b, 2 * a * b), "L10_C8_B24_VD138"),
                ]),
                # d) VDC - chia trường hợp, dùng phần bù, ghép khối
                _y8([
                    (cau("cung"), C(a, 2) + C(b, 2), [(C(n, 2), 8), (C(a, 2) * C(b, 2), 22), (a * b, 23)],
                     r"Cùng thuộc loại thứ nhất hoặc cùng thuộc loại thứ hai: $C_{%d}^{2} + C_{%d}^{2} = %d + %d = %d$ cách." % (a, b, C(a, 2), C(b, 2), C(a, 2) + C(b, 2)), "L10_C8_B24_VDC138"),
                    (cau("it1"), C(n, 3) - C(a, 3), [(C(n, 3), 8), (b * C(n - 1, 2), 9), (C(a, 3), 11)],
                     r"Lấy tất cả các cách trừ đi các cách không có phần tử nào thuộc loại thứ hai: $C_{%d}^{3} - C_{%d}^{3} = %d - %d = %d$ cách." % (n, a, C(n, 3), C(a, 3), C(n, 3) - C(a, 3)), "L10_C8_B24_VDC138"),
                    (cau("ca2"), C(n, 3) - C(a, 3) - C(b, 3), [(C(n, 3) - C(a, 3), 12), a * b, (a * b * (n - 2), 9)],
                     r"Lấy tất cả các cách trừ đi các cách chỉ có một loại: $C_{%d}^{3} - C_{%d}^{3} - C_{%d}^{3} = %d - %d - %d = %d$ cách."
                     % (n, a, b, C(n, 3), C(a, 3), C(b, 3), C(n, 3) - C(a, 3) - C(b, 3)), "L10_C8_B24_VDC138"),
                    (cau("lien"), r"%d!\cdot %d!" % (a + 1, b), [(r"%d!\cdot %d!" % (a, b), 24), (r"%d!" % (a + 1), 5)],
                     r"Coi $%d$ phần tử loại thứ hai là một khối. Sắp thứ tự khối đó cùng $%d$ phần tử còn lại có $%d!$ cách, sắp thứ tự trong khối có $%d!$ cách, nên số cách là $%d!\cdot %d!$."
                     % (b, a, a + 1, b, a + 1, b), "L10_C8_B24_VDC138"),
                ]),
            ]
        except _Lai8:
            continue
        da_co.add(debai)
        cauTF += TF_baitoan_du(debai, ds_abcd, 0, 0, socot)
    return cauTF


def L10_C8_TF_B_01(socau, socot=1):
    """Đúng/Sai - nhị thức Newton (c + dx)^n với n = 4, n = 5. Mỗi ý ít nhất 4 phát biểu đúng, 4 phát biểu sai.

    Dựa trên bài K10_8_DS_1_TH của cô Lan. CLAUDE 28/09/2026 xếp lại bốn ý theo thang NB - TH - VD - VDC;
    29/12/2026 mở rộng nhị thức và thêm phát biểu (trước mỗi ý chỉ có 1 đúng, 1 sai) - co Lan duyet lai.
    """
    da_co, cauTF = set(), ""
    while len(da_co) < socau:
        n, c, d = random.choice([4, 5]), random.choice([1, 2, 3]), random.choice([1, 2, 3, -1, -2, -3])
        k = random.randint(2, n - 1)
        if (n, c, d) in da_co or (c == 1 and abs(d) == 1) or c + d == 0:
            continue
        h, dv = _hs8(c, d, n), {1: "", -1: "-"}.get(d, "%d" % d)
        i, j = sorted(random.sample(range(2, n + 1), 2))
        S, S2 = sum(h), sum((-1) ** t * h[t] for t in range(n + 1))
        chan, le = sum(h[0::2]), sum(h[1::2])
        m = random.choice([1, 2])
        nhan = h[k - 1] + m * h[k]
        khai = r"$a_0 + a_1x + \cdots + a_{%d}x^{%d}$" % (n, n)
        debai = r"Xét khai triển nhị thức Newton của $\left(%s\right)^{%d}$." % (_nt8(c, d), n)
        lon, be = (i, j) if h[i] > h[j] else (j, i)
        if h[i] == h[j]:
            continue
        try:
            ds_abcd = [
                # a) NB - số số hạng, bậc, dạng của số hạng tổng quát
                _y8([
                    (r"Khai triển này có $%s$ số hạng", n + 1, [(n, 6), n - 1, 2 * n], r"Khai triển có mũ $%d$ thì có $%d + 1 = %d$ số hạng." % (n, n, n + 1), "L10_C8_B25_NB%d" % (135 + n)),
                    (r"Số mũ lớn nhất của $x$ trong khai triển là $%s$", n, [(n + 1, 6), n - 1], r"Luỹ thừa của $x$ trong khai triển chạy từ $x^{0}$ đến $x^{%d}$." % n, "L10_C8_B25_NB%d" % (135 + n)),
                    (r"Số hạng chứa $x^{%d}$ trong khai triển là $%%s$" % k, r"C_{%d}^{%d}\cdot %d^{%d}\cdot \left(%sx\right)^{%d}" % (n, k, c, n - k, dv, k),
                     [(r"C_{%d}^{%d}\cdot %d^{%d}\cdot \left(%sx\right)^{%d}" % (n, k, c, k, dv, k), 4)] if n != 2 * k and c > 1 else [(r"A_{%d}^{%d}\cdot %d^{%d}\cdot \left(%sx\right)^{%d}" % (n, k, c, n - k, dv, k), 10)],
                     r"Số hạng chứa $x^{%d}$ là $C_{%d}^{%d}\cdot %d^{%d}\cdot \left(%sx\right)^{%d}$." % (k, n, k, c, n - k, dv, k), "L10_C8_B25_NB%d" % (135 + n)),
                    (r"Số hạng không chứa $x$ trong khai triển là $%s$", "%d^{%d}" % (c, n), [(r"%d\cdot %d" % (n, c), 11), "0"],
                     r"Số hạng không chứa $x$ là $C_{%d}^{0}\cdot %d^{%d} = %d^{%d}$." % (n, c, n, c, n), "L10_C8_B25_NB%d" % (135 + n)),
                ]),
                # b) TH - thay số vào công thức, tính một hệ số
                _y8([
                    (r"Hệ số của $x^{%d}$ trong khai triển bằng $%%s$" % k, h[k], [(math.comb(n, k), 5), (-h[k], 3), (c ** (n - k) * d ** k, 2)],
                     r"Hệ số của $x^{%d}$ là $C_{%d}^{%d}\cdot %d^{%d}\cdot %s^{%d} = %d$." % (k, n, k, c, n - k, _ng8(d), k, h[k]), "L10_C8_B25_TH%d" % (135 + n)),
                    (r"Hệ số của $x$ trong khai triển bằng $%s$", h[1], [(n, 5), (-h[1], 3), c * d], r"Hệ số của $x$ là $C_{%d}^{1}\cdot %d^{%d}\cdot %s = %d$." % (n, c, n - 1, _ng8(d), h[1]), "L10_C8_B25_TH%d" % (135 + n)),
                    (r"Hệ số của $x^{%d}$ trong khai triển bằng $%%s$" % n, h[n], [(d, 1), (-h[n], 3), (n * d, 11)], r"Hệ số của $x^{%d}$ là $C_{%d}^{%d}\cdot %s^{%d} = %d$." % (n, n, n, _ng8(d), n, h[n]), "L10_C8_B25_TH%d" % (135 + n)),
                    (r"Hệ số tự do của khai triển bằng $%s$", h[0], [(n * c, 11), 0, h[0] + 1], r"Hệ số tự do là $C_{%d}^{0}\cdot %d^{%d} = %d$." % (n, c, n, h[0]), "L10_C8_B25_TH%d" % (135 + n)),
                ]),
                # c) VD - tính hai hệ số trở lên rồi so sánh, cộng, trừ
                _y8([
                    (r"Tổng của hệ số tự do và hệ số của $x$ bằng $%s$", h[0] + h[1], [(h[0] - h[1], 80), (c + n * d, 11)], r"Hệ số tự do là $%d$, hệ số của $x$ là $%d$, tổng bằng $%d$." % (h[0], h[1], h[0] + h[1]), "L10_C8_B25_VD%d" % (135 + n)),
                    (r"Hiệu của hệ số của $x^{%d}$ và hệ số của $x$ bằng $%%s$" % k, h[k] - h[1], [(h[k] + h[1], 80), (h[1] - h[k], 80)],
                     r"Hệ số của $x^{%d}$ là $%d$, hệ số của $x$ là $%d$, hiệu bằng $%d$." % (k, h[k], h[1], h[k] - h[1]), "L10_C8_B25_VD%d" % (135 + n)),
                    (r"Trong khai triển, hệ số của $x^{%s}$", "%d}$ lớn hơn hệ số của $x^{%d" % (lon, be), [("%d}$ lớn hơn hệ số của $x^{%d" % (be, lon), 12), ("%d}$ bằng hệ số của $x^{%d" % (lon, be), 12)],
                     r"Hệ số của $x^{%d}$ là $%d$, hệ số của $x^{%d}$ là $%d$." % (lon, h[lon], be, h[be]), "L10_C8_B25_VD%d" % (135 + n)),
                    (r"Tổng của hệ số tự do và hệ số của $x^{%d}$ bằng $%%s$" % n, h[0] + h[n], [(S, 13), (h[0] - h[n], 80)], r"Hệ số tự do là $%d$, hệ số của $x^{%d}$ là $%d$, tổng bằng $%d$." % (h[0], n, h[n], h[0] + h[n]), "L10_C8_B25_VD%d" % (135 + n)),
                ] + ([
                    (r"Trong khai triển có đúng $%s$ hệ số là số âm", sum(x < 0 for x in h), [(0, 14), 1, (n, 14)], r"Các hệ số lần lượt là $%s$." % "$; $".join("%d" % x for x in h), "L10_C8_B25_VD%d" % (135 + n)),
                ] if d < 0 else [])),
                # d) VDC - thay giá trị đặc biệt của x, nhân thêm đa thức
                _y8([
                    (r"Tổng tất cả các hệ số của khai triển bằng $%s$", S, [(c ** n + d ** n, 11), (S2, 9), (2 ** n, 10)], r"Viết khai triển là " + khai + r". Thay $x = 1$ được tổng các hệ số bằng $%s^{%d} = %d$." % (_ng8(c + d), n, S), "L10_C8_B25_VDC141"),
                    (r"Tổng các hệ số của các luỹ thừa bậc chẵn của $x$ (kể cả hệ số tự do) bằng $%s$", chan, [(le, 13), (S, 3)],
                     r"Viết khai triển là " + khai + r". Thay $x = 1$ và $x = -1$ rồi cộng lại, tổng cần tìm bằng $\dfrac{%d + %s}{2} = %d$." % (S, _ng8(S2), chan), "L10_C8_B25_VDC141"),
                    (r"Tổng các hệ số của các luỹ thừa bậc lẻ của $x$ bằng $%s$", le, [(chan, 13), (S, 3)],
                     r"Viết khai triển là " + khai + r". Thay $x = 1$ và $x = -1$ rồi trừ đi, tổng cần tìm bằng $\dfrac{%d - %s}{2} = %d$." % (S, _ng8(S2), le), "L10_C8_B25_VDC141"),
                    (r"Hệ số của $x^{%d}$ trong khai triển của $(x + %d)\left(%s\right)^{%d}$ bằng $%%s$" % (k, m, _nt8(c, d), n), nhan, [(m * h[k], 4), (h[k] + m * h[k - 1], 5)],
                     r"Nhân $x$ với số hạng chứa $%s$ và nhân $%d$ với số hạng chứa $x^{%d}$, hệ số cần tìm là $%d + %d\cdot %s = %d$." % (_luy8(k - 1), m, k, h[k - 1], m, _ng8(h[k]), nhan), "L10_C8_B25_VDC141"),
                ]),
            ]
        except _Lai8:
            continue
        da_co.add((n, c, d))
        cauTF += TF_baitoan_du(debai, ds_abcd, 0, 0, socot)
    return cauTF


# ---------------------------------------------------------------------
# Ba dạng bổ sung: bộ chọn câu cần TRẢ LỜI NGẮN cho VD130, VD138 và
# TỰ LUẬN cho VD141, nhưng Mapping chưa khai nên đề hệ số 1 bị thiếu câu.
# CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
# ---------------------------------------------------------------------

def L10_C8_B23_VD130_SA_A_01(socau):
    """Trả lời ngắn, cùng các kiểu bài với VD130_MC_A (xem _cac_kieu_vd130).

    CLAUDE 29/12/2026: từ một tình huống thành mười ba kiểu - co Lan duyet lai.
    """
    return _cau8(socau, _cac_kieu_vd130(), 2)


# (hỏi "đúng %(i)d loại một và %(j)d loại hai", hỏi "ít nhất một loại hai", hỏi "có cả hai loại", loại một, loại hai); nhóm có %(s)d phần tử
VD138_NHOM = [
    (r"Một tổ có $%(a)d$ học sinh nam và $%(b)d$ học sinh nữ. Cần chọn một nhóm $%(s)d$ học sinh gồm \textbf{$%(i)d$ nam và $%(j)d$ nữ}. Hỏi có bao nhiêu cách chọn?",
     r"Một tổ có $%(a)d$ học sinh nam và $%(b)d$ học sinh nữ. Cần chọn một nhóm $%(s)d$ học sinh trong đó có \textbf{ít nhất một nữ}. Hỏi có bao nhiêu cách chọn?",
     r"Một tổ có $%(a)d$ học sinh nam và $%(b)d$ học sinh nữ. Cần chọn một nhóm $%(s)d$ học sinh trong đó có \textbf{cả nam và nữ}. Hỏi có bao nhiêu cách chọn?",
     r"học sinh nam", r"học sinh nữ"),
    (r"Một hộp có $%(a)d$ viên bi xanh và $%(b)d$ viên bi vàng đôi một khác nhau. Có bao nhiêu cách lấy ra cùng lúc $%(s)d$ viên bi gồm \textbf{$%(i)d$ viên xanh và $%(j)d$ viên vàng}?",
     r"Một hộp có $%(a)d$ viên bi xanh và $%(b)d$ viên bi vàng đôi một khác nhau. Có bao nhiêu cách lấy ra cùng lúc $%(s)d$ viên bi trong đó có \textbf{ít nhất một viên vàng}?",
     r"Một hộp có $%(a)d$ viên bi xanh và $%(b)d$ viên bi vàng đôi một khác nhau. Có bao nhiêu cách lấy ra cùng lúc $%(s)d$ viên bi có \textbf{đủ cả hai màu}?",
     r"viên bi xanh", r"viên bi vàng"),
    (r"Một khoa của bệnh viện có $%(a)d$ bác sĩ và $%(b)d$ điều dưỡng. Có bao nhiêu cách lập một đội công tác $%(s)d$ người gồm \textbf{$%(i)d$ bác sĩ và $%(j)d$ điều dưỡng}?",
     r"Một khoa của bệnh viện có $%(a)d$ bác sĩ và $%(b)d$ điều dưỡng. Có bao nhiêu cách lập một đội công tác $%(s)d$ người trong đó có \textbf{ít nhất một điều dưỡng}?",
     r"Một khoa của bệnh viện có $%(a)d$ bác sĩ và $%(b)d$ điều dưỡng. Có bao nhiêu cách lập một đội công tác $%(s)d$ người có \textbf{cả bác sĩ và điều dưỡng}?",
     r"bác sĩ", r"điều dưỡng"),
    (r"Ngân hàng đề có $%(a)d$ câu lí thuyết và $%(b)d$ câu bài tập. Có bao nhiêu cách chọn $%(s)d$ câu để lập một đề kiểm tra gồm \textbf{$%(i)d$ câu lí thuyết và $%(j)d$ câu bài tập}, không kể thứ tự các câu?",
     r"Ngân hàng đề có $%(a)d$ câu lí thuyết và $%(b)d$ câu bài tập. Có bao nhiêu cách chọn $%(s)d$ câu để lập một đề kiểm tra có \textbf{ít nhất một câu bài tập}, không kể thứ tự các câu?",
     r"Ngân hàng đề có $%(a)d$ câu lí thuyết và $%(b)d$ câu bài tập. Có bao nhiêu cách chọn $%(s)d$ câu để lập một đề kiểm tra có \textbf{cả câu lí thuyết và câu bài tập}, không kể thứ tự các câu?",
     r"câu lí thuyết", r"câu bài tập"),
    (r"Cửa hàng hoa còn $%(a)d$ bông hồng và $%(b)d$ bông ly, các bông hoa đôi một khác nhau. Có bao nhiêu cách chọn một bó $%(s)d$ bông gồm \textbf{$%(i)d$ bông hồng và $%(j)d$ bông ly}?",
     r"Cửa hàng hoa còn $%(a)d$ bông hồng và $%(b)d$ bông ly, các bông hoa đôi một khác nhau. Có bao nhiêu cách chọn một bó $%(s)d$ bông trong đó có \textbf{ít nhất một bông ly}?",
     r"Cửa hàng hoa còn $%(a)d$ bông hồng và $%(b)d$ bông ly, các bông hoa đôi một khác nhau. Có bao nhiêu cách chọn một bó $%(s)d$ bông có \textbf{cả hai loại hoa}?",
     r"bông hồng", r"bông ly"),
]


def _kieu_nhom(mau, hoi):
    l1, l2 = mau[3], mau[4]
    a, b, s = random.randint(5, 10), random.randint(4, 9), random.choice([3, 4])
    i = random.randint(1, s - 1)
    j = s - i
    C = calculate_coefficient
    tat = C(a + b, s)
    if hoi == 0:
        kq = C(a, i) * C(b, j)
        giai = (r"Các phần tử được chọn có vai trò như nhau nên dùng tổ hợp."
                + XD8 + r"Chọn $%d$ %s: $C_{%d}^{%d} = %d$ cách. Chọn $%d$ %s: $C_{%d}^{%d} = %d$ cách."
                % (i, l1, a, i, C(a, i), j, l2, b, j, C(b, j))
                + XD8 + r"Theo quy tắc nhân, số cách chọn là $%d\cdot %d = %d$." % (C(a, i), C(b, j), kq))
        nhieu = [(C(a, i) + C(b, j), 7), (tat, 8), (calculate_permutations(a, i) * calculate_permutations(b, j), 2)]
    elif hoi == 1:
        kq = tat - C(a, s)
        giai = (r"Chọn $%d$ phần tử tuỳ ý: $C_{%d}^{%d} = %d$ cách." % (s, a + b, s, tat)
                + XD8 + r"Chọn $%d$ phần tử đều là %s: $C_{%d}^{%d} = %d$ cách." % (s, l1, a, s, C(a, s))
                + XD8 + r"Vậy số cách chọn có ít nhất một %s là $%d - %d = %d$." % (l2, tat, C(a, s), kq))
        nhieu = [(b * C(a + b - 1, s - 1), 9), (b * C(a, s - 1), 10), (tat, 8), (C(a, s), 11)]
    else:
        kq = tat - C(a, s) - C(b, s)
        giai = (r"Chọn $%d$ phần tử tuỳ ý: $C_{%d}^{%d} = %d$ cách." % (s, a + b, s, tat)
                + XD8 + r"Chỉ chọn %s: $C_{%d}^{%d} = %d$ cách. Chỉ chọn %s: $C_{%d}^{%d} = %d$ cách."
                % (l1, a, s, C(a, s), l2, b, s, C(b, s))
                + XD8 + r"Vậy số cách chọn có đủ cả hai loại là $%d - %d - %d = %d$." % (tat, C(a, s), C(b, s), kq))
        nhieu = [a * b, (tat - C(a, s), 12), (tat, 8), a * b * (a + b - 2)]
    return mau[hoi] % {"a": a, "b": b, "s": s, "i": i, "j": j}, kq, nhieu, giai


def L10_C8_B24_VD138_SA_A_01(socau):
    """Trả lời ngắn: chọn nhóm có điều kiện về thành phần; năm bối cảnh, ba kiểu điều kiện
    (đúng số lượng, ít nhất một, có đủ hai loại).

    CLAUDE 29/12/2026: thêm bối cảnh và điều kiện (trước chỉ có một) - co Lan duyet lai.
    """
    return _cau8(socau, [lambda m=m, h=h: _kieu_nhom(m, h) for m in VD138_NHOM for h in (0, 1, 2)], 2)


def L10_C8_B25_VD141_TL_A_01(socau, dong=1):
    """Tự luận: khai triển nhị thức Newton và các hệ số; ý c) chọn ngẫu nhiên một trong bốn câu hỏi.

    CLAUDE THEM 28/09/2026; 29/12/2026 thêm nhị thức có số hạng đầu khác 1 và ba câu hỏi ý c) - co Lan duyet lai.
    """
    da_co, cauTN = set(), ""
    while len(da_co) < socau:
        n, c, d = random.choice([4, 5]), random.choice([1, 1, 2, 3]), random.choice([1, 2, 3, -1, -2])
        k = random.randint(2, n - 1)
        if (n, c, d, k) in da_co or (c, d) in ((1, 1), (1, -1)):
            continue
        da_co.add((n, c, d, k))
        h = _hs8(c, d, n)
        P = _da_thuc(list(reversed(h))).strip("$")
        debai = r"Cho biểu thức $P(x) = \left(%s\right)^{%d}$." % (_nt8(c, d), n)
        giai_a = (r"Số hạng chứa $x^{j}$ trong khai triển là $C_{%d}^{j}\cdot %d^{%d-j}\cdot \left(%sx\right)^{j}$ với $j = 0; 1; \ldots; %d$."
                  % (n, c, n, {1: "", -1: "-"}.get(d, d), n)
                  + XD8 + r"Do đó $P(x) = %s$." % P)
        giai_b = (r"Hệ số của $x^{%d}$ là $C_{%d}^{%d}\cdot %d^{%d}\cdot %s^{%d} = %d$." % (k, n, k, c, n - k, _ng8(d), k, h[k]))
        kieu = random.choice(["tong", "chan", "nhan", "gan_dung"])
        if kieu == "gan_dung" and (c, d) not in ((1, 2), (1, 3), (1, -2)):
            kieu = "tong"
        if kieu == "tong":
            hoi_c, dap_c = r"Tính tổng tất cả các hệ số trong khai triển của $P(x)$.", "%d" % (c + d) ** n
            giai_c = (r"Tổng các hệ số bằng giá trị của $P(x)$ tại $x = 1$:"
                      + XD8 + r"$P(1) = %s^{%d} = %d$." % (_ng8(c + d), n, (c + d) ** n))
        elif kieu == "chan":
            t = sum(h[0::2])
            hoi_c, dap_c = r"Tính tổng các hệ số của các luỹ thừa bậc chẵn của $x$ (kể cả hệ số tự do) trong khai triển của $P(x)$.", "%d" % t
            giai_c = (r"Dựa vào khai triển ở câu a), tổng cần tìm là $%s = %d$." % (_cong_dau(h[0::2]), t)
                      + XD8 + r"Cách khác: tổng đó bằng $\dfrac{P(1) + P(-1)}{2} = \dfrac{%d + %s}{2} = %d$." % ((c + d) ** n, _ng8((c - d) ** n), t))
        elif kieu == "nhan":
            m = random.choice([1, 2, 3])
            t = h[k - 1] + m * h[k]
            hoi_c, dap_c = r"Tìm hệ số của $x^{%d}$ trong khai triển của $Q(x) = (x + %d)\cdot P(x)$." % (k, m), "%d" % t
            giai_c = (r"Số hạng chứa $x^{%d}$ của $Q(x)$ có được khi nhân $x$ với số hạng chứa $%s$ và nhân $%d$ với số hạng chứa $x^{%d}$ của $P(x)$."
                      % (k, _luy8(k - 1), m, k)
                      + XD8 + r"Hệ số cần tìm là $%d + %d\cdot %s = %d$." % (h[k - 1], m, _ng8(h[k]), t))
        else:
            tp = lambda v: ("%.2f" % v).rstrip("0").rstrip(".").replace(".", DAU8)
            t = 1 + n * d * 0.01
            hoi_c = (r"Dùng hai số hạng đầu tiên trong khai triển của $P(x)$ theo luỹ thừa tăng dần của $x$, tính giá trị gần đúng của $%s^{%d}$." % (tp(1 + d * 0.01), n))
            dap_c = tp(t)
            giai_c = (r"Ta có $%s^{%d} = P\left(%s\right)$." % (tp(1 + d * 0.01), n, tp(0.01))
                      + XD8 + r"Hai số hạng đầu tiên là $%d$ và $%dx$, nên giá trị gần đúng là $%d + %s\cdot %s = %s$." % (h[0], h[1], h[0], _ng8(h[1]), tp(0.01), tp(t)))
        cauTN += TL_answer_text(debai, [(r"Viết khai triển nhị thức Newton của $P(x)$.", r"P(x) = %s" % P, giai_a),
                                        random.choice([(hoi_c, dap_c, giai_c)] * 3 + [
                                            (r"Tìm hệ số của $x^{%d}$ trong khai triển của $P(x)$." % k, "%d" % h[k], giai_b)])], 0, 0, dong)
    return cauTN


# =====================================================================
# BỔ SUNG 29/09/2026 - các dạng rút từ tệp D12.py (SGK cũ) của cô Lan.
# Chỉ lấy những dạng NẰM TRONG yêu cầu cần đạt đã có; dạng nào trùng với
# dạng sẵn có thì bỏ qua. Nhị thức Newton vẫn CHỈ tới n = 4, n = 5.
# CLAUDE THEM 29/09/2026 - co Lan duyet lai noi dung toan.
# =====================================================================

def _to_hop8(n, k):
    if k < 0 or k > n:
        return 0
    return math.factorial(n) // (math.factorial(k) * math.factorial(n - k))


def _chon_chi_muc8(n, socau):
    r"""Chọn socau chỉ mục trong 0..n-1, không trùng chừng nào còn đủ."""
    ds = []
    while len(ds) < socau:
        ds += random.sample(range(n), min(n, socau - len(ds)))
    return ds


def L10_C8_B23_TH128_MC_B_01(socau, dang=1):
    r"""Đếm số tự nhiên có n chữ số bằng quy tắc nhân (các chữ số được lặp lại).

    CLAUDE THEM 29/09/2026 (ý tưởng D12B1_6, D12B1_6_1); 29/12/2026 thêm bốn điều kiện - co Lan duyet lai.
    """
    # (đề, số cách chữ số đầu, mỗi chữ số ở giữa, chữ số cuối, giải thích)
    MAU = [
        (r"Có bao nhiêu số tự nhiên có $%d$ chữ số?", 9, 10, 10, r"Chữ số đầu tiên khác $0$, các chữ số còn lại tuỳ ý."),
        (r"Có bao nhiêu số tự nhiên chẵn có $%d$ chữ số?", 9, 10, 5, r"Chữ số đầu tiên khác $0$, chữ số cuối thuộc $\{0; 2; 4; 6; 8\}$."),
        (r"Có bao nhiêu số tự nhiên lẻ có $%d$ chữ số?", 9, 10, 5, r"Chữ số đầu tiên khác $0$, chữ số cuối thuộc $\{1; 3; 5; 7; 9\}$."),
        (r"Có bao nhiêu số tự nhiên có $%d$ chữ số và chia hết cho $5$?", 9, 10, 2, r"Chữ số đầu tiên khác $0$, chữ số cuối thuộc $\{0; 5\}$."),
        (r"Có bao nhiêu số tự nhiên có $%d$ chữ số mà tất cả các chữ số đều lẻ?", 5, 5, 5, r"Chữ số nào cũng thuộc $\{1; 3; 5; 7; 9\}$."),
        (r"Có bao nhiêu số tự nhiên có $%d$ chữ số mà tất cả các chữ số đều chẵn?", 4, 5, 5, r"Chữ số đầu tiên thuộc $\{2; 4; 6; 8\}$, các chữ số còn lại thuộc $\{0; 2; 4; 6; 8\}$."),
        (r"Có bao nhiêu số tự nhiên có $%d$ chữ số mà không có chữ số $0$?", 9, 9, 9, r"Chữ số nào cũng thuộc $\{1; 2; \ldots; 9\}$."),
    ]

    def kieu(mau):
        de, dau, giua, cuoi, ly_do = mau
        n = random.choice([3, 4, 5])
        so = dau * giua ** (n - 2) * cuoi
        giai = (r"Gọi số cần tìm là $\overline{a_1a_2\ldots a_{%d}}$ với $a_1 \neq 0$. " % n + ly_do
                + XD8 + r"Chữ số đầu tiên có $%d$ cách, mỗi chữ số ở giữa có $%d$ cách (có $%d$ chữ số như vậy), chữ số cuối có $%d$ cách."
                % (dau, giua, n - 2, cuoi)
                + XD8 + r"Theo quy tắc nhân, có $%d\cdot %d^{%d}\cdot %d = %d$ số." % (dau, giua, n - 2, cuoi, so))
        nhieu = [((dau + 1) * giua ** (n - 2) * cuoi, 8 if giua == dau + 1 else None), 10 * so,
                 (dau * giua ** (n - 1) * cuoi, 9), (dau * giua ** (n - 3) * cuoi, 10)]
        return de % n, so, nhieu, giai

    return _cau8(socau, [lambda m=m: kieu(m) for m in MAU], dang)


def L10_C8_B23_TH128_SA_B_01(socau):
    r"""Lập số tự nhiên từ một tập chữ số (có hoặc không có chữ số 0) - trả lời ngắn.

    CLAUDE THEM 29/09/2026 (ý tưởng D12Y1_5, D12K1_10); 29/12/2026 thêm tập có chữ số 0, chữ số bất kì - co Lan duyet lai.
    """
    def kieu(co_0, khac):
        m, k = random.choice([4, 5, 6]), random.choice([2, 3, 4])
        ds = sorted(random.sample(range(1, 10), m - co_0) + [0] * co_0)
        dau = m - co_0
        if khac:
            so, mo_ta = dau * calculate_permutations(m - 1, k - 1), r"đôi một khác nhau"
            sau = r"Các chữ số tiếp theo lần lượt có $%s$ cách (khác các chữ số đã chọn)." % "$, $".join(str(m - 1 - i) for i in range(k - 1))
            tich = _nhan_chuoi([dau] + [m - 1 - i for i in range(k - 1)])
        else:
            so, mo_ta = dau * m ** (k - 1), r"không nhất thiết khác nhau"
            sau = r"Mỗi chữ số tiếp theo có $%d$ cách (được lặp lại)." % m
            tich = _nhan_chuoi([dau] + [m] * (k - 1))
        dau_so = r"Chữ số đầu tiên phải khác $0$ nên có $%d$ cách." if co_0 else r"Chữ số đầu tiên có $%d$ cách."
        de = (r"Từ các chữ số %s có thể lập được bao nhiêu số tự nhiên gồm $%d$ chữ số %s?"
              % (", ".join("$%d$" % x for x in ds), k, mo_ta))
        giai = dau_so % dau + XD8 + sau + XD8 + r"Theo quy tắc nhân, có $%s = %d$ số." % (tich, so)
        return de, so, [(m ** k, (None if co_0 else 11) if khac else 8), (m * k, 6),
                        (calculate_permutations(m, k), 8 if khac else None if co_0 else 7), (math.factorial(m), 12)], giai

    return _cau8(socau, [lambda c=c, h=h: kieu(c, h) for c in (0, 1) for h in (True, False)], 2)


def L10_C8_B23_VD130_MC_B_01(socau, dang=1):
    r"""Đếm số có ba chữ số khác nhau thoả mãn điều kiện về chữ số tận cùng (chia hết cho 5, chẵn, lẻ).

    CLAUDE THEM 29/09/2026 (ý tưởng D12K1_13); 29/12/2026 thêm điều kiện chẵn, lẻ và tập chữ số bất kì - co Lan duyet lai.
    """
    DIEU_KIEN = [
        (r"chia hết cho $5$", {0, 5}, r"Số chia hết cho $5$ thì chữ số hàng đơn vị là $0$ hoặc $5$."),
        (r"là số chẵn", {0, 2, 4, 6, 8}, r"Số chẵn thì chữ số hàng đơn vị là chữ số chẵn."),
        (r"là số lẻ", {1, 3, 5, 7, 9}, r"Số lẻ thì chữ số hàng đơn vị là chữ số lẻ."),
    ]

    def kieu(dk, co_0):
        mo_ta, cuoi, ly_do = dk
        while True:
            m = random.choice([5, 6, 7])
            ds = sorted(random.sample(range(1, 10), m - co_0) + [0] * co_0)
            t0, t1 = int(0 in cuoi and co_0), len([x for x in ds if x in cuoi and x != 0])
            if t1 > 0 and t0 + t1 < m:
                break
        moi = (m - 2) * (m - 2) if co_0 else (m - 1) * (m - 2)      # số các số có một chữ số tận cùng khác 0 cho trước
        so = t0 * (m - 1) * (m - 2) + t1 * moi
        giai = ly_do
        if t0:
            giai += XD8 + (r"$\bullet$ Tận cùng là $0$: hàng trăm có $%d$ cách, hàng chục có $%d$ cách, được $%d\cdot %d = %d$ số."
                           % (m - 1, m - 2, m - 1, m - 2, (m - 1) * (m - 2)))
        if co_0:
            giai += XD8 + (r"$\bullet$ Tận cùng là chữ số khác $0$: hàng đơn vị có $%d$ cách, hàng trăm có $%d$ cách (khác $0$ và khác chữ số hàng đơn vị), hàng chục có $%d$ cách, được $%d\cdot %d\cdot %d = %d$ số."
                           % (t1, m - 2, m - 2, t1, m - 2, m - 2, t1 * moi))
        else:
            giai += XD8 + (r"Hàng đơn vị có $%d$ cách, hàng trăm có $%d$ cách, hàng chục có $%d$ cách, được $%d\cdot %d\cdot %d = %d$ số."
                           % (t1, m - 1, m - 2, t1, m - 1, m - 2, t1 * moi))
        giai += XD8 + r"Vậy có $%d$ số thoả mãn." % so
        de = (r"Từ các chữ số %s, lập được bao nhiêu số tự nhiên có ba chữ số đôi một khác nhau và %s?"
              % ("; ".join("$%d$" % i for i in ds), mo_ta))
        return de, so, [((t0 + t1) * (m - 1) * (m - 2), 13), ((t0 + t1) * (m - 2) * (m - 2), 14 if t0 else None),
                        (calculate_permutations(m, 3), 4), ((t0 + t1) * m * m, 15)], giai

    return _cau8(socau, [lambda d=d, c=c: kieu(d, c) for d in DIEU_KIEN for c in (0, 1)], dang)


def L10_C8_B23_VD130_SA_B_01(socau):
    r"""Đếm số tự nhiên có ràng buộc về quan hệ giữa các chữ số - trả lời ngắn.

    CLAUDE THEM 29/09/2026 (ý tưởng D12B1_8, D12K1_9); 29/12/2026 thêm sáu kiểu ràng buộc - co Lan duyet lai.
    """
    def doi_xung():
        n = random.choice([3, 4, 5, 6])
        nua = (n + 1) // 2
        so = 9 * 10 ** (nua - 1)
        de = (r"Một số tự nhiên được gọi là số đối xứng nếu viết các chữ số của nó theo thứ tự ngược lại vẫn được chính số đó, chẳng hạn $121$ và $4554$. Có bao nhiêu số đối xứng có $%d$ chữ số?" % n)
        giai = (r"Khi đã chọn $%d$ chữ số đầu thì các chữ số còn lại được xác định theo tính đối xứng." % nua
                + XD8 + r"Chữ số đầu tiên khác $0$ nên có $9$ cách. Còn $%d$ chữ số được chọn tuỳ ý, mỗi chữ số có $10$ cách." % (nua - 1)
                + XD8 + r"Theo quy tắc nhân, có $9\cdot 10^{%d} = %d$ số." % (nua - 1, so))
        return de, so, [10 * so, (10 ** nua, 13), so // 9, 9 * so], giai

    def lon_hon():
        de = r"Có bao nhiêu số tự nhiên có hai chữ số mà chữ số hàng chục lớn hơn chữ số hàng đơn vị?"
        giai = (r"Gọi số đó là $\overline{ab}$ với $a > b$ và $a \neq 0$."
                + XD8 + r"Ứng với mỗi $a$ từ $1$ đến $9$, chữ số $b$ thuộc $\{0; 1; \ldots; a-1\}$ nên có $a$ cách."
                + XD8 + r"Theo quy tắc cộng, có $1 + 2 + \cdots + 9 = 45$ số.")
        return de, 45, [(36, 16), (90, 4), 55], giai

    def nho_hon():
        de = r"Có bao nhiêu số tự nhiên có hai chữ số mà chữ số hàng chục nhỏ hơn chữ số hàng đơn vị?"
        giai = (r"Gọi số đó là $\overline{ab}$ với $a < b$ và $a \neq 0$."
                + XD8 + r"Ứng với mỗi $a$ từ $1$ đến $8$, chữ số $b$ thuộc $\{a+1; \ldots; 9\}$ nên có $9 - a$ cách."
                + XD8 + r"Theo quy tắc cộng, có $8 + 7 + \cdots + 1 = 36$ số.")
        return de, 36, [(45, 16), (90, 4), 44], giai

    def tong_bang():
        s = random.randint(5, 15)
        ds = [a for a in range(1, 10) if 0 <= s - a <= 9]
        de = r"Có bao nhiêu số tự nhiên có hai chữ số mà tổng hai chữ số bằng $%d$?" % s
        giai = (r"Gọi số đó là $\overline{ab}$ với $a \neq 0$ và $b = %d - a$." % s
                + XD8 + r"Vì $0 \le b \le 9$ và $1 \le a \le 9$ nên $%d \le a \le %d$." % (ds[0], ds[-1])
                + XD8 + r"Mỗi giá trị của $a$ cho đúng một giá trị của $b$, vậy có $%d$ số." % len(ds))
        return de, len(ds), [s, (s + 1, 13 if s <= 9 else None), len(ds) + 1, len(ds) - 1], giai

    def dung_mot_chu_so():
        d = random.randint(0, 9)
        de = r"Có bao nhiêu số tự nhiên có ba chữ số, trong đó chữ số $%d$ xuất hiện đúng một lần?" % d
        if d == 0:
            so = 162
            giai = (r"Chữ số $0$ không đứng đầu nên có $2$ vị trí (hàng chục hoặc hàng đơn vị)."
                    + XD8 + r"Mỗi vị trí còn lại là một chữ số khác $0$ nên có $9$ cách."
                    + XD8 + r"Theo quy tắc nhân, có $2\cdot 9\cdot 9 = 162$ số.")
        else:
            so = 225
            giai = (r"$\bullet$ Chữ số $%d$ ở hàng trăm: mỗi chữ số còn lại khác $%d$ nên có $9$ cách, được $9\cdot 9 = 81$ số." % (d, d)
                    + XD8 + r"$\bullet$ Chữ số $%d$ ở hàng chục hoặc hàng đơn vị ($2$ cách): hàng trăm khác $0$ và khác $%d$ nên có $8$ cách, chữ số còn lại có $9$ cách, được $2\cdot 8\cdot 9 = 144$ số." % (d, d)
                    + XD8 + r"Theo quy tắc cộng, có $81 + 144 = 225$ số.")
        return de, so, [(243, 13), (81, 9), 252, 300], giai

    def it_nhat_hai_giong():
        n = random.choice([3, 4])
        tat_ca, khac = 9 * 10 ** (n - 1), 9 * calculate_permutations(9, n - 1)
        de = r"Có bao nhiêu số tự nhiên có $%d$ chữ số mà trong đó có ít nhất hai chữ số giống nhau?" % n
        giai = (r"Số các số tự nhiên có $%d$ chữ số là $9\cdot 10^{%d} = %d$." % (n, n - 1, tat_ca)
                + XD8 + r"Số các số có $%d$ chữ số đôi một khác nhau là $9\cdot %s = %d$." % (n, _nhan_chuoi(range(9, 10 - n, -1)), khac)
                + XD8 + r"Vậy số các số cần tìm là $%d - %d = %d$." % (tat_ca, khac, tat_ca - khac))
        return de, tat_ca - khac, [(khac, 10), (tat_ca, 6), (10 ** n - khac, 13)], giai

    def ke_nhau_khac():
        n = random.choice([2, 3, 4])
        de = r"Có bao nhiêu số tự nhiên có $%d$ chữ số mà hai chữ số đứng cạnh nhau luôn khác nhau?" % n
        giai = (r"Chữ số đầu tiên khác $0$ nên có $9$ cách."
                + XD8 + r"Mỗi chữ số tiếp theo chỉ cần khác chữ số đứng ngay trước nên có $9$ cách; có $%d$ chữ số như vậy." % (n - 1)
                + XD8 + r"Theo quy tắc nhân, có $9^{%d} = %d$ số." % (n, 9 ** n))
        return de, 9 ** n, [(9 * calculate_permutations(9, n - 1), 11), (9 * 10 ** (n - 1), 4), (10 * 9 ** (n - 1), 13), 90], giai

    return _cau8(socau, [doi_xung, lon_hon, nho_hon, tong_bang, dung_mot_chu_so, it_nhat_hai_giong, ke_nhau_khac], 2)


def L10_C8_B24_TH134_MC_B_01(socau, dang=1):
    r"""Tính chất $C_n^k = C_n^{\,n-k}$ trong tính toán.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    Ý tưởng lấy từ tệp D12.py cũ của cô (D12B2_9).
    """
    gt = []
    while len(gt) < socau:
        n = random.choice([8, 9, 10, 11, 12])
        a = random.randint(2, n // 2 - 1)
        b = n - a
        c = random.randint(2, n - 2)
        if a == b or (n, a, b, c) in gt:
            continue
        gt.append((n, a, b, c))

    cauTN = ""
    for n, a, b, c in gt:
        kq = _to_hop8(n, c)
        dung = "$%d$" % kq
        gia_tri, ma = _ma8(kq, [(_to_hop8(n, a), 8), (_to_hop8(n + 1, c), 9), (n * c, 10)])
        nhieu = [_gan8(x, ma, "$%d$") for x in _ba_nhieu8(kq, gia_tri, buoc=lambda t: kq + t)]
        debai = (r"Biết $C_{n}^{%d} = C_{n}^{%d}$. Tính $C_{n}^{%d}$."
                 % (a, b, c))
        giai = (r"Tính chất $C_{n}^{k} = C_{n}^{\,n-k}$ cho biết: "
                r"$C_{n}^{%d} = C_{n}^{%d}$ khi $%d = %d$ hoặc "
                r"$%d = n - %d$." % (a, b, a, b, a, b) +
                "\\\\\n"
                r"Vì $%d \neq %d$ nên $%d = n - %d$, suy ra "
                r"$n = %d + %d = %d$." % (a, b, a, b, a, b, n) +
                "\\\\\n"
                r"$C_{%d}^{%d} = \dfrac{%d!}{%d!\left(%d - %d\right)!} "
                r"= %d$." % (n, c, n, c, n, c, kq))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C8_B24_VD138_MC_B_01(socau, dang=1):
    r"""Số đường chéo của đa giác lồi và các bài toán cùng cách đếm.

    CLAUDE THEM 29/09/2026 (ý tưởng D12K2_4); 29/12/2026 thêm bốn cách hỏi - co Lan duyet lai.
    """
    def xuoi(de, ly_do):
        n = random.randint(6, 20)
        c, so = _to_hop8(n, 2), _to_hop8(n, 2) - n
        giai = ly_do % {"n": n, "c": c} + XD8 + r"Vậy kết quả là $%d - %d = %d$." % (c, n, so)
        return de % n, so, [(c, 13), (n * (n - 3), 14), n, so + n - 1], giai

    def nguoc():
        n = random.randint(6, 16)
        so = n * (n - 3) // 2
        de = random.choice([r"Một đa giác lồi có $%d$ đường chéo. Đa giác đó có bao nhiêu cạnh?",
                            r"Biết một đa giác lồi có đúng $%d$ đường chéo. Số đỉnh của đa giác đó là bao nhiêu?"]) % so
        giai = (r"Đa giác lồi $n$ cạnh ($n \ge 4$) có số đường chéo là $C_n^2 - n = \dfrac{n(n-3)}{2}$."
                + XD8 + r"Ta có $\dfrac{n(n-3)}{2} = %d$, hay $n^2 - 3n - %d = 0$, suy ra $n = %d$ (loại $n = %d$)." % (so, 2 * so, n, 3 - n))
        return de, n, [(n - 3, 15), n + 1, n - 1, n + 3], giai

    NOI = [
        (r"Một đa giác lồi có $%d$ cạnh thì có bao nhiêu đường chéo?",
         r"Số đoạn thẳng nối hai trong $%(n)d$ đỉnh là $C_{%(n)d}^{2} = %(c)d$, trong đó có $%(n)d$ đoạn là cạnh, còn lại là đường chéo."),
        (r"Có $%d$ người ngồi quanh một bàn tròn. Mỗi người bắt tay đúng một lần với từng người \textbf{không ngồi cạnh} mình. Hỏi có tất cả bao nhiêu cái bắt tay?",
         r"Số cặp hai người trong $%(n)d$ người là $C_{%(n)d}^{2} = %(c)d$, trong đó có $%(n)d$ cặp ngồi cạnh nhau không bắt tay."),
        (r"Trên một đường tròn có $%d$ cây cột cách đều nhau. Người ta căng dây đèn giữa mọi cặp cột \textbf{không kề nhau}, mỗi cặp một dây. Hỏi cần bao nhiêu dây đèn?",
         r"Số cặp hai cây cột trong $%(n)d$ cây cột là $C_{%(n)d}^{2} = %(c)d$, trong đó có $%(n)d$ cặp cột kề nhau không căng dây."),
    ]
    return _cau8(socau, [lambda m=m: xuoi(*m) for m in NOI] + [nguoc], dang)


def L10_C8_B24_VD138_SA_B_01(socau):
    r"""Đếm tam giác, hình bình hành từ một tập điểm, tập đường thẳng cho trước - trả lời ngắn.

    CLAUDE THEM 29/09/2026 (ý tưởng D12K2_10, D12K2_16); 29/12/2026 thêm bốn cấu hình - co Lan duyet lai.
    """
    C = _to_hop8

    def hai_duong():
        p, q = random.randint(3, 8), random.randint(3, 8)
        n, so = p + q, C(p + q, 3) - C(p, 3) - C(q, 3)
        de = (r"Cho hai đường thẳng song song $a$ và $b$. Trên đường thẳng $a$ lấy $%d$ điểm phân biệt, trên đường thẳng $b$ lấy $%d$ điểm phân biệt. Hỏi có bao nhiêu tam giác mà ba đỉnh là ba trong các điểm đó?" % (p, q))
        giai = (r"Mỗi tam giác có $2$ đỉnh trên $a$ và $1$ đỉnh trên $b$, hoặc $1$ đỉnh trên $a$ và $2$ đỉnh trên $b$."
                + XD8 + r"Số tam giác là $C_{%d}^{2}\cdot %d + %d\cdot C_{%d}^{2} = %d + %d = %d$." % (p, q, p, q, C(p, 2) * q, p * C(q, 2), so))
        return de, so, [(C(n, 3), 16), p * q, (C(p, 3) + C(q, 3), 11)], giai

    def co_thang_hang():
        n, m = random.randint(8, 14), random.randint(4, 6)
        so = C(n, 3) - C(m, 3)
        de = (r"Trong mặt phẳng cho $%d$ điểm phân biệt, trong đó có đúng $%d$ điểm cùng nằm trên một đường thẳng, ngoài ra không có ba điểm nào khác thẳng hàng. Hỏi có bao nhiêu tam giác có ba đỉnh lấy từ các điểm đó?" % (n, m))
        giai = (r"Số cách chọn $3$ điểm bất kì là $C_{%d}^{3} = %d$." % (n, C(n, 3))
                + XD8 + r"Số cách chọn $3$ điểm thẳng hàng là $C_{%d}^{3} = %d$, các cách này không cho tam giác." % (m, C(m, 3))
                + XD8 + r"Vậy số tam giác là $%d - %d = %d$." % (C(n, 3), C(m, 3), so))
        return de, so, [(C(n, 3), 16), (C(n - m, 3), 17), C(n - m, 3) + C(m, 3)], giai

    def tren_ba_canh():
        p, q, r = [random.randint(2, 6) for _ in range(3)]
        n = p + q + r
        bo = C(p, 3) + C(q, 3) + C(r, 3)
        de = (r"Trên ba cạnh $AB$, $BC$, $CA$ của tam giác $ABC$ lần lượt lấy $%d$ điểm, $%d$ điểm và $%d$ điểm phân biệt, không điểm nào trùng với đỉnh của tam giác. Biết rằng ba điểm được lấy trên ba cạnh khác nhau thì không thẳng hàng. Hỏi có bao nhiêu tam giác có ba đỉnh lấy từ các điểm đó?" % (p, q, r))
        giai = (r"Số cách chọn $3$ trong $%d$ điểm là $C_{%d}^{3} = %d$." % (n, n, C(n, 3))
                + XD8 + r"Ba điểm thẳng hàng khi cùng thuộc một cạnh, số cách chọn là $%d + %d + %d = %d$." % (C(p, 3), C(q, 3), C(r, 3), bo)
                + XD8 + r"Vậy số tam giác là $%d - %d = %d$." % (C(n, 3), bo, C(n, 3) - bo))
        return de, C(n, 3) - bo, [(C(n, 3), 16), (p * q * r, 17), (bo, 11)], giai

    def luoi():
        p, q = random.randint(3, 9), random.randint(3, 9)
        so = C(p, 2) * C(q, 2)
        de = (r"Cho $%d$ đường thẳng đôi một song song, cắt $%d$ đường thẳng khác cũng đôi một song song. Hỏi các đường thẳng đó tạo thành bao nhiêu hình bình hành?" % (p, q))
        giai = (r"Mỗi hình bình hành ứng với một cách chọn $2$ đường thẳng của họ thứ nhất và $2$ đường thẳng của họ thứ hai."
                + XD8 + r"Số hình bình hành là $C_{%d}^{2}\cdot C_{%d}^{2} = %d\cdot %d = %d$." % (p, q, C(p, 2), C(q, 2), so))
        return de, so, [((p - 1) * (q - 1), 18), (p * q, 19), (C(p + q, 4), 8)], giai

    def chu_nhat():
        p, q = random.randint(2, 7), random.randint(3, 8)
        so = C(p + 1, 2) * C(q + 1, 2)
        de = (r"Một tờ giấy kẻ ô vuông có $%d$ hàng và $%d$ cột ô vuông. Hỏi có bao nhiêu hình chữ nhật (kể cả hình vuông) có các cạnh nằm trên các đường kẻ của tờ giấy?" % (p, q))
        giai = (r"Tờ giấy có $%d$ đường kẻ ngang và $%d$ đường kẻ dọc. Mỗi hình chữ nhật ứng với một cách chọn $2$ đường ngang và $2$ đường dọc." % (p + 1, q + 1)
                + XD8 + r"Số hình chữ nhật là $C_{%d}^{2}\cdot C_{%d}^{2} = %d\cdot %d = %d$." % (p + 1, q + 1, C(p + 1, 2), C(q + 1, 2), so))
        return de, so, [(p * q, 18), (C(p, 2) * C(q, 2), 20), ((p + 1) * (q + 1), 19)], giai

    return _cau8(socau, [hai_duong, co_thang_hang, tren_ba_canh, luoi, chu_nhat], 2)


# Thi đấu vòng tròn hai lượt: (đề, tên người/đội thi đấu, tên một trận)
VD138_VONG_TRON = [
    (r"Một giải bóng đá có $%d$ câu lạc bộ tham gia. Các đội thi đấu vòng tròn hai lượt: lượt đi và lượt về, hai đội bất kì gặp nhau đúng một lần ở mỗi lượt.", r"đội", r"trận"),
    (r"Một giải cờ vua có $%d$ kì thủ tham gia. Các kì thủ thi đấu vòng tròn hai lượt: lượt đi và lượt về đổi màu quân, hai kì thủ bất kì gặp nhau đúng một ván ở mỗi lượt.", r"kì thủ", r"ván"),
    (r"Giải bóng chuyền của một tỉnh có $%d$ đội tham gia. Các đội thi đấu vòng tròn hai lượt: lượt đi và lượt về đổi sân, hai đội bất kì gặp nhau đúng một lần ở mỗi lượt.", r"đội", r"trận"),
    (r"Hội thao của trường có $%d$ lớp đăng kí đội kéo co. Các đội thi đấu vòng tròn hai lượt: lượt đi và lượt về, hai đội bất kì gặp nhau đúng một lần ở mỗi lượt.", r"đội", r"trận"),
]


def L10_C8_B24_VD138_TL_B_01(socau, dong=1):
    r"""Tự luận: giải đấu vòng tròn hai lượt, bốn bối cảnh, ba kiểu câu hỏi c.

    CLAUDE THEM 29/09/2026 (ý tưởng D12K2_2, D12B2_14); 29/12/2026 thêm bối cảnh, câu hỏi - co Lan duyet lai.
    """
    xoay, da_co, cauTN = _xoay8(len(VD138_VONG_TRON)), set(), ""
    while len(da_co) < socau:
        mau, doi, tran = VD138_VONG_TRON[next(xoay)]
        n = random.randint(6, 16)
        debai = mau % n
        if debai in da_co:
            continue
        da_co.add(debai)
        di, ca_giai = _to_hop8(n, 2), n * (n - 1)
        giai_a = (r"Mỗi %s của lượt đi ứng với một cách chọn $2$ %s trong $%d$ %s, không kể thứ tự." % (tran, doi, n, doi)
                  + XD8 + r"Vậy lượt đi có $C_{%d}^{2} = \dfrac{%d\cdot %d}{2} = %d$ %s." % (n, n, n - 1, di, tran))
        giai_b = r"Lượt về có số %s bằng lượt đi nên cả giải có $2\cdot %d = %d$ %s." % (tran, di, ca_giai, tran)
        kieu = random.randint(0, 2)
        if kieu == 0:
            hoi_c = r"Giải thích vì sao ở câu a) phải dùng tổ hợp chứ không dùng chỉnh hợp."
            dap_c = r"\text{Vì không kể thứ tự}"
            giai_c = (r"Ở lượt đi, chọn $X$ rồi $Y$ hay chọn $Y$ rồi $X$ đều cho cùng một %s, thứ tự không quan trọng nên dùng tổ hợp." % tran
                      + XD8 + r"Nếu dùng chỉnh hợp $A_{%d}^{2} = %d$ thì mỗi %s bị đếm hai lần." % (n, ca_giai, tran))
        elif kieu == 1:
            them = random.randint(2, 4)
            moi = (n + them) * (n + them - 1)
            hoi_c = r"Nếu có thêm $%d$ %s tham gia và vẫn thi đấu theo thể thức trên thì cả giải tăng thêm bao nhiêu %s?" % (them, doi, tran)
            dap_c = "%d" % (moi - ca_giai)
            giai_c = (r"Khi đó có $%d$ %s, cả giải có $2\cdot C_{%d}^{2} = %d$ %s." % (n + them, doi, n + them, moi, tran)
                      + XD8 + r"Số %s tăng thêm là $%d - %d = %d$." % (tran, moi, ca_giai, moi - ca_giai))
        else:
            m = random.randint(2, 4)
            nua = n // 2 + m
            hoi_c = r"Ở một giải khác có $%d$ %s chia đều thành $2$ bảng, mỗi bảng thi đấu vòng tròn một lượt. Hỏi giải đó có tất cả bao nhiêu %s?" % (2 * nua, doi, tran)
            dap_c = "%d" % (2 * _to_hop8(nua, 2))
            giai_c = (r"Mỗi bảng có $%d$ %s nên có $C_{%d}^{2} = %d$ %s." % (nua, doi, nua, _to_hop8(nua, 2), tran)
                      + XD8 + r"Cả hai bảng có $2\cdot %d = %d$ %s." % (_to_hop8(nua, 2), 2 * _to_hop8(nua, 2), tran))
        # Đúng hai ý; kiểu 1 cần số trận của cả giải nên ý đầu hỏi cả giải
        y_dau = ((r"Tính tổng số %s của \textbf{cả giải}." % tran, "%d" % ca_giai, giai_a + XD8 + giai_b) if kieu == 1 else
                 (r"Tính số %s của \textbf{lượt đi}." % tran, "%d" % di, giai_a))
        cauTN += TL_answer_text(debai, [y_dau, (hoi_c, dap_c, giai_c)], 0, 0, dong)
    return cauTN


def L10_C8_B25_TH139_MC_B_01(socau, dang=1):
    r"""Số số hạng và số hạng đứng giữa trong khai triển nhị thức Newton.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    Ý tưởng lấy từ tệp D12.py cũ của cô (D12B3_15, D12B3_18).
    RÀNG BUỘC: lớp 10 chỉ khai triển tới n = 4 và n = 5.
    """
    gt = []
    while len(gt) < socau:
        n = random.choice([4, 5])
        hoi = random.choice(["so_hang", "dung_giua"])
        if (n, hoi) not in gt or len(gt) >= 4:         # có 4 bộ, hết thì cho lặp (tránh treo)
            gt.append((n, hoi))

    cauTN = ""
    for n, hoi in gt:
        if hoi == "so_hang":
            so = n + 1
            dung = "$%d$" % so
            nhieu = _ba_nhieu8(dung, [loi(6, "$%d$" % n), "$%d$" % (n - 1),
                                      "$%d$" % (2 * n)],
                               buoc=lambda t: "$%d$" % (so + t + 1))
            debai = (r"Khai triển $\left(a + b\right)^{%d}$ có tất cả "
                     r"bao nhiêu số hạng?" % n)
            giai = (r"Khai triển nhị thức Newton "
                    r"$\left(a + b\right)^{n}$ có các số hạng ứng với "
                    r"$k = 0, 1, \ldots, n$." +
                    "\\\\\n"
                    r"Vậy số số hạng là $n + 1 = %d + 1 = %d$."
                    % (n, so) +
                    "\\\\\n"
                    r"Đây là chỗ hay nhầm: số số hạng nhiều hơn số mũ "
                    r"đúng MỘT đơn vị.")
        else:
            if n == 4:
                dung = r"$C_{4}^{2}a^{2}b^{2}$"
                nhieu = [loi(7, r"$C_{4}^{2}a^{3}b$"), loi(8, r"$C_{4}^{1}a^{3}b$"),
                         loi(8, r"$C_{4}^{3}ab^{3}$")]
                giai = (r"Khai triển $\left(a + b\right)^{4}$ có $5$ số "
                        r"hạng nên số hạng ĐỨNG GIỮA là số hạng thứ "
                        r"$3$." +
                        "\\\\\n"
                        r"Số hạng thứ $3$ ứng với $k = 2$: "
                        r"$C_{4}^{2}a^{4-2}b^{2} = C_{4}^{2}a^{2}b^{2} "
                        r"= 6a^{2}b^{2}$.")
                debai = (r"Trong khai triển $\left(a + b\right)^{4}$ "
                         r"theo luỹ thừa giảm dần của $a$, số hạng "
                         r"đứng giữa là")
            else:
                dung = (r"$C_{5}^{2}a^{3}b^{2}$ và $C_{5}^{3}a^{2}b^{3}$")
                nhieu = [loi(9, r"chỉ có $C_{5}^{2}a^{3}b^{2}$"),
                         loi(9, r"chỉ có $C_{5}^{3}a^{2}b^{3}$"),
                         loi(8, r"$C_{5}^{1}a^{4}b$ và $C_{5}^{4}ab^{4}$")]
                giai = (r"Khai triển $\left(a + b\right)^{5}$ có $6$ số "
                        r"hạng - là số CHẴN nên KHÔNG có một số hạng "
                        r"đứng giữa duy nhất." +
                        "\\\\\n"
                        r"Hai số hạng ở giữa là số hạng thứ $3$ và thứ "
                        r"$4$, ứng với $k = 2$ và $k = 3$:" +
                        "\\\\\n"
                        r"$C_{5}^{2}a^{3}b^{2} = 10a^{3}b^{2}$ và "
                        r"$C_{5}^{3}a^{2}b^{3} = 10a^{2}b^{3}$.")
                debai = (r"Trong khai triển $\left(a + b\right)^{5}$ "
                         r"theo luỹ thừa giảm dần của $a$, số hạng "
                         r"đứng giữa là")
        cauTN += MC_SA_answer_text(debai, dung, list(nhieu), giai, 0, 0,
                                   dang)
    return cauTN


# =====================================================================
# BỔ SUNG 01/01/2027 - các dạng còn thiếu khi đối chiếu SGK, SBT (Kết nối tri thức), cô Lan duyệt bảng dạng 01/01/2027.
# Chỉ lấy ý tưởng dạng bài; lời, số liệu, bối cảnh viết mới. Mã lỗi dùng lại mã sẵn có của đơn vị.
# =====================================================================
_C8 = math.comb
_A8 = math.perm


def _cau8t(socau, cac_kieu, dang):
    """Như _cau8 nhưng đáp số, phương án nhiễu là chuỗi LaTeX (số thập phân 1{,}08)."""
    xoay, da_co, cau, thu = _xoay8(len(cac_kieu)), set(), "", 0
    while len(da_co) < socau:
        thu += 1
        if thu > 300 * socau:
            raise CauHongError("Chuong 8: khong sinh du %d cau khac nhau" % socau)
        de, kq, nhieu, giai = cac_kieu[next(xoay)]()
        gia_tri, ma = _ma8(kq, nhieu, uu_tien=dang == 2)
        if de in da_co or len(gia_tri) < 3 or (dang == 2 and len(kq.replace(DAU8, ",")) > 4):
            continue
        da_co.add(de)
        cau += MC_SA_answer_text(de, "$%s$" % kq, [_gan8(x, ma, "$%s$") for x in gia_tri[:3]], giai, 0, 0, dang)
    return cau


def _tp8(x, so=6):
    """Số thập phân viết kiểu Việt Nam trong công thức: 1.05 -> 1{,}05."""
    return ("%.*f" % (so, x)).rstrip("0").rstrip(".").replace(".", DAU8)


# ---------- VD130_C: hai phương án có phần chung ----------
def _kieu_chung_chia_het():
    p, q = random.choice([(2, 3), (2, 5), (3, 5), (2, 7), (3, 7), (5, 7)])
    n = random.randint(6, 20) * 10
    a, b, c = n // p, n // q, n // (p * q)
    de = r"Có bao nhiêu số tự nhiên từ $1$ đến $%d$ chia hết cho $%d$ hoặc chia hết cho $%d$?" % (n, p, q)
    giai = (r"Từ $1$ đến $%d$ có $%d$ số chia hết cho $%d$ và $%d$ số chia hết cho $%d$." % (n, a, p, b, q)
            + XD8 + r"Các số chia hết cho cả $%d$ và $%d$ là các số chia hết cho $%d$, có $%d$ số; những số này đã được đếm hai lần." % (p, q, p * q, c)
            + XD8 + r"Vậy số các số cần tìm là $%d + %d - %d = %d$." % (a, b, c, a + b - c))
    return de, a + b - c, [(a + b, 5), (a + b - 2 * c, 5), c, (a * b, 1)], giai


def _kieu_khong_nguyen_to():
    p, q = random.choice([(2, 3), (2, 5), (3, 5), (2, 7), (3, 7), (5, 7)])
    n = random.randint(3, 9) * 10
    a, b, c = n // p, n // q, n // (p * q)
    de = (r"Hai số tự nhiên gọi là nguyên tố cùng nhau nếu ước chung lớn nhất của chúng bằng $1$. Có bao nhiêu số tự nhiên từ $1$ đến $%d$ mà \textbf{không} nguyên tố cùng nhau với $%d$?" % (n, p * q))
    giai = (r"Vì $%d = %d\cdot %d$ nên một số không nguyên tố cùng nhau với $%d$ khi nó chia hết cho $%d$ hoặc chia hết cho $%d$." % (p * q, p, q, p * q, p, q)
            + XD8 + r"Từ $1$ đến $%d$ có $%d$ số chia hết cho $%d$, $%d$ số chia hết cho $%d$, trong đó $%d$ số chia hết cho cả hai." % (n, a, p, b, q, c)
            + XD8 + r"Vậy số các số cần tìm là $%d + %d - %d = %d$." % (a, b, c, a + b - c))
    return de, a + b - c, [(a + b, 5), (n - (a + b - c), 84), c, (a + b - 2 * c, 5)], giai


CHUNG8_DANG_KI = [
    (r"Lớp 10A có $%d$ bạn đăng kí học bơi, $%d$ bạn đăng kí học võ, trong đó $%d$ bạn đăng kí cả hai môn. Thầy giáo chọn một bạn trong số các bạn đã đăng kí ít nhất một môn. Hỏi có bao nhiêu cách chọn?",
     r"học bơi", r"học võ"),
    (r"Trong một câu lạc bộ có $%d$ bạn biết chơi cờ vua, $%d$ bạn biết chơi cờ tướng, trong đó $%d$ bạn biết chơi cả hai loại cờ. Cần chọn một bạn biết chơi ít nhất một trong hai loại cờ đó. Hỏi có bao nhiêu cách chọn?",
     r"cờ vua", r"cờ tướng"),
    (r"Một thư viện có $%d$ quyển sách viết về lịch sử, $%d$ quyển sách viết về Hà Nội, trong đó $%d$ quyển viết về lịch sử Hà Nội (thuộc cả hai loại). Bạn Mai mượn một quyển thuộc ít nhất một trong hai loại. Hỏi có bao nhiêu cách chọn?",
     r"sách lịch sử", r"sách về Hà Nội"),
]


def _kieu_chung_dang_ki(mau):
    de, x, y = mau
    a, b = random.sample(range(12, 31), 2)
    c = random.randint(3, min(a, b) - 4)
    giai = (r"Nếu cộng $%d + %d = %d$ thì các phần tử thuộc cả hai nhóm (%s và %s) được đếm hai lần." % (a, b, a + b, x, y)
            + XD8 + r"Có $%d$ phần tử thuộc cả hai nhóm nên phải bớt đi $%d$." % (c, c)
            + XD8 + r"Vậy số cách chọn là $%d + %d - %d = %d$." % (a, b, c, a + b - c))
    return de % (a, b, c), a + b - c, [(a + b, 5), (a + b - 2 * c, 5), (a * b, 1), (a + b + c, 5)], giai


def _kieu_chung_the():
    m, n = random.randint(3, 5), random.randint(7, 12)
    ch = n // 2
    kq = n + m * ch - ch
    de = (r"Một bộ thẻ gồm $%d$ màu, trong đó có màu đỏ; mỗi màu có $%d$ thẻ đánh số từ $1$ đến $%d$. Bạn Nam lấy ra tất cả các thẻ màu đỏ và tất cả các thẻ ghi số chẵn. Hỏi bạn Nam lấy ra bao nhiêu thẻ?" % (m, n, n))
    giai = (r"Có $%d$ thẻ màu đỏ. Mỗi màu có $%d$ thẻ ghi số chẵn nên có $%d\cdot %d = %d$ thẻ ghi số chẵn." % (n, ch, m, ch, m * ch)
            + XD8 + r"Trong đó $%d$ thẻ vừa màu đỏ vừa ghi số chẵn đã được đếm hai lần." % ch
            + XD8 + r"Vậy số thẻ lấy ra là $%d + %d - %d = %d$." % (n, m * ch, ch, kq))
    return de, kq, [(n + m * ch, 5), (n + ch, 5), (m * n, 4), (kq - ch, 5)], giai


def _cac_kieu_vd130_c():
    return [_kieu_chung_chia_het, _kieu_khong_nguyen_to, _kieu_chung_the] + [lambda m=m: _kieu_chung_dang_ki(m) for m in CHUNG8_DANG_KI]


def L10_C8_B23_VD130_MC_C_01(socau, dang=1):
    """Đếm khi hai phương án có phần chung: cộng rồi bớt phần được đếm hai lần; sáu kiểu bài.

    CLAUDE THEM 01/01/2027 - đối chiếu SGK Bài 23 (Ví dụ 2, Luyện tập 1), co Lan duyet bang dang.
    """
    return _cau8(socau, _cac_kieu_vd130_c(), dang)


def L10_C8_B23_VD130_SA_C_01(socau):
    """Trả lời ngắn, cùng các kiểu bài với VD130_MC_C.

    CLAUDE THEM 01/01/2027 - co Lan duyet bang dang.
    """
    return _cau8(socau, _cac_kieu_vd130_c(), 2)


# ---------- VD130_A_02: mật khẩu, mã số, số điện thoại ----------
def _kieu_mk_so_sanh():
    m, d = random.randint(12, 26), random.choice([2, 3])
    cu, moi = 10 ** d, m * 10 ** (d - 1)
    de = (r"Theo quy định cũ, mật khẩu của một phần mềm gồm $%d$ kí tự, mỗi kí tự là một chữ số (từ $0$ đến $9$). Theo quy định mới, mật khẩu vẫn gồm $%d$ kí tự nhưng kí tự đầu tiên là một trong $%d$ chữ cái cho trước, các kí tự còn lại là chữ số. Hỏi quy định mới tạo được nhiều hơn quy định cũ bao nhiêu mật khẩu?"
          % (d, d, m))
    giai = (r"Quy định cũ: mỗi kí tự có $10$ cách chọn nên có $10^{%d} = %d$ mật khẩu." % (d, cu)
            + XD8 + r"Quy định mới: kí tự đầu có $%d$ cách, mỗi kí tự sau có $10$ cách nên có $%d\cdot 10%s = %d$ mật khẩu." % (m, m, "^{2}" if d == 3 else "", moi)
            + XD8 + r"Quy định mới tạo được nhiều hơn $%d - %d = %d$ mật khẩu." % (moi, cu, moi - cu))
    return de, moi - cu, [(moi, 84), (moi + cu, 84), (m + 10 * (d - 1), 1), (cu, 84)], giai


def _kieu_mk_hai_do_dai():
    m = random.randint(4, 26)
    a, b = m * 10, m * 100
    de = (r"Mật khẩu mở cửa một phòng họp gồm hai hoặc ba kí tự: kí tự đầu tiên là một trong $%d$ chữ cái cho trước, mỗi kí tự còn lại là một chữ số (từ $0$ đến $9$). Hỏi có thể đặt được bao nhiêu mật khẩu khác nhau?" % m)
    giai = (r"$\bullet$ Mật khẩu có hai kí tự: $%d\cdot 10 = %d$ cách." % (m, a)
            + XD8 + r"$\bullet$ Mật khẩu có ba kí tự: $%d\cdot 10\cdot 10 = %d$ cách." % (m, b)
            + XD8 + r"Theo quy tắc cộng, số mật khẩu là $%d + %d = %d$." % (a, b, a + b))
    return de, a + b, [(b, 5), (a * b, 1), ((m + 10) + (m + 20), 1), (m * 10 + m * 90, 4)], giai


def _kieu_ma_ve():
    m = random.randint(4, 12)
    de = (r"Mã số của mỗi vé xem phim gồm hai chữ cái \textbf{khác nhau} lấy từ $%d$ chữ cái cho trước, tiếp theo là một chữ số (từ $0$ đến $9$). Hỏi có thể in được nhiều nhất bao nhiêu vé có mã số khác nhau?" % m)
    kq = m * (m - 1) * 10
    giai = (r"Chữ cái thứ nhất có $%d$ cách chọn, chữ cái thứ hai khác chữ cái thứ nhất nên có $%d$ cách chọn, chữ số có $10$ cách chọn." % (m, m - 1)
            + XD8 + r"Theo quy tắc nhân, số vé là $%d\cdot %d\cdot 10 = %d$." % (m, m - 1, kq))
    return de, kq, [(m * m * 10, 4), (m + (m - 1) + 10, 1), m * (m - 1) * 9, (m * (m - 1) * 5, 5)], giai


def _kieu_thue_bao():
    p = random.randint(4, 9)
    x = random.randint(12, 10 * p - 5)
    de = (r"Mỗi số điện thoại của một nhà mạng gồm $10$ chữ số, trong đó ba chữ số đầu là một trong $%d$ đầu số của nhà mạng, các chữ số sau tuỳ ý. Nhà mạng đã cấp $%d$ triệu số. Hỏi nhà mạng đó còn có thể cấp thêm bao nhiêu triệu số nữa?" % (p, x))
    giai = (r"Mỗi đầu số ghép với $7$ chữ số tuỳ ý, được $10^{7}$ số, tức là $10$ triệu số."
            + XD8 + r"Với $%d$ đầu số có $%d\cdot 10 = %d$ triệu số." % (p, p, 10 * p)
            + XD8 + r"Nhà mạng còn có thể cấp thêm $%d - %d = %d$ triệu số." % (10 * p, x, 10 * p - x))
    return de, 10 * p - x, [(10 * p, 84), 10 * p + x, (100 * p - x, 1), x], giai


def _kieu_nhan_ghe():
    m, n = random.randint(5, 20), random.randint(6, 20)
    s = random.randint(10, m * n // 2)
    de = (r"Các ghế trong một nhà hát được dán nhãn gồm một chữ cái (lấy từ $%d$ chữ cái cho trước) đứng trước một số nguyên từ $1$ đến $%d$. Người ta đã dán nhãn $%d$ ghế. Hỏi còn có thể dán nhãn khác nhau cho nhiều nhất bao nhiêu ghế nữa?" % (m, n, s))
    giai = (r"Chữ cái có $%d$ cách chọn, số có $%d$ cách chọn nên có $%d\cdot %d = %d$ nhãn khác nhau." % (m, n, m, n, m * n)
            + XD8 + r"Số ghế còn có thể dán nhãn là $%d - %d = %d$." % (m * n, s, m * n - s))
    return de, m * n - s, [(m * n, 84), (m + n, 1), m * n + s, (m * (n - 1), 4)], giai


MK8_KIEU = [_kieu_mk_so_sanh, _kieu_mk_hai_do_dai, _kieu_ma_ve, _kieu_thue_bao, _kieu_nhan_ghe]


def L10_C8_B23_VD130_MC_A_02(socau, dang=1):
    """Đếm mật khẩu, mã số, số điện thoại, nhãn ghế; so sánh hai quy định; năm kiểu bài MK8_KIEU.

    CLAUDE THEM 01/01/2027 - đối chiếu SGK 8.5, Ví dụ 5 Bài 23; SBT 8.4, co Lan duyet bang dang.
    """
    return _cau8(socau, MK8_KIEU, dang)


def L10_C8_B23_VD130_SA_A_02(socau):
    """Trả lời ngắn, cùng năm kiểu bài MK8_KIEU với VD130_MC_A_02.

    CLAUDE THEM 01/01/2027 - co Lan duyet bang dang.
    """
    return _cau8(socau, MK8_KIEU, 2)


# ---------- VD130_MC_B_02, _03: lập số có điều kiện ----------
def L10_C8_B23_VD130_MC_B_02(socau, dang=1):
    """Từ các chữ số khác 0 cho trước, đếm số có ba chữ số khác nhau chia hết cho 3 (hoặc cho 9), hoặc không chia hết cho 3.

    CLAUDE THEM 01/01/2027 - đối chiếu SGK 8.23, co Lan duyet bang dang.
    """
    def chia_het(m, phu):
        while True:
            tap = sorted(random.sample(range(1, 10), random.choice([5, 6])))
            bo = [t for t in itertools.combinations(tap, 3) if sum(t) % m == 0]
            if 2 <= len(bo) <= 8:
                break
        k, tat = len(bo), _A8(len(tap), 3)
        kq = tat - 6 * k if phu else 6 * k
        cs = "; ".join("$%d$" % x for x in tap)
        de = (r"Từ các chữ số %s, lập được bao nhiêu số tự nhiên có ba chữ số đôi một khác nhau và %s $%d$?"
              % (cs, r"\textbf{không} chia hết cho" if phu else r"chia hết cho", m))
        giai = (r"Một số chia hết cho $%d$ khi tổng các chữ số chia hết cho $%d$." % (m, m)
                + XD8 + r"Các bộ ba chữ số có tổng chia hết cho $%d$ là: %s, có $%d$ bộ." % (m, "; ".join(r"$\{%d; %d; %d\}$" % t for t in bo), k)
                + XD8 + r"Mỗi bộ cho $3! = 6$ số nên có $%d\cdot 6 = %d$ số chia hết cho $%d$." % (k, 6 * k, m))
        if phu:
            giai += XD8 + r"Có tất cả $A_{%d}^{3} = %d$ số có ba chữ số đôi một khác nhau, vậy số các số cần tìm là $%d - %d = %d$." % (len(tap), tat, tat, 6 * k, kq)
        return de, kq, [(tat, 4), (k, 5), (6 * k, 84) if phu else (tat - 6 * k, 84), (3 * k, 5), 6 * (k + 1)], giai
    return _cau8(socau, [lambda: chia_het(3, False), lambda: chia_het(3, True), lambda: chia_het(9, False)], dang)


def L10_C8_B23_VD130_MC_B_03(socau, dang=1):
    """Số có các chữ số khác nhau nằm trong một khoảng, hoặc có bốn chữ số khác nhau chia hết cho 5, là số chẵn.

    CLAUDE THEM 01/01/2027 - đối chiếu SGK 8.11, SBT 8.20, co Lan duyet bang dang.
    """
    def trong_khoang_chia5():
        n = random.randint(6, 9)
        h = random.choice([x for x in range(1, n + 1) if x != 5])
        kq = _A8(n - 2, 2)
        de = (r"Từ các chữ số $1$; $2$; $\ldots$; $%d$, lập được bao nhiêu số tự nhiên lớn hơn $%d$, nhỏ hơn $%d$, chia hết cho $5$ và có các chữ số đôi một khác nhau?" % (n, 1000 * h, 1000 * (h + 1)))
        giai = (r"Số cần lập có bốn chữ số, chữ số hàng nghìn là $%d$. Số chia hết cho $5$ và không có chữ số $0$ nên chữ số hàng đơn vị là $5$." % h
                + XD8 + r"Hai chữ số còn lại lấy từ $%d$ chữ số khác $%d$ và $5$, có kể thứ tự: $%d\cdot %d = %d$ cách." % (n - 2, h, n - 2, n - 3, kq))
        return de, kq, [(_C8(n - 2, 2), 5), (_A8(n, 2), 4), ((n - 2) ** 2, 4), (n * n, 4)], giai

    def trong_khoang_chan():
        n = random.randint(5, 9)
        h = random.randint(1, n)
        ch = [x for x in range(2, n + 1, 2) if x != h]
        kq = len(ch) * (n - 2)
        de = (r"Từ các chữ số $1$; $2$; $\ldots$; $%d$, lập được bao nhiêu số tự nhiên chẵn lớn hơn $%d$, nhỏ hơn $%d$ và có các chữ số đôi một khác nhau?" % (n, 100 * h, 100 * (h + 1)))
        giai = (r"Số cần lập có ba chữ số, chữ số hàng trăm là $%d$." % h
                + XD8 + r"Chữ số hàng đơn vị là chữ số chẵn khác $%d$: có $%d$ cách chọn." % (h, len(ch))
                + XD8 + r"Chữ số hàng chục khác hai chữ số đã chọn: có $%d$ cách chọn." % (n - 2)
                + XD8 + r"Vậy có $%d\cdot %d = %d$ số." % (len(ch), n - 2, kq))
        return de, kq, [((n // 2) * n, 4), (len(ch) + n - 2, 1), (_A8(n - 1, 2), 4), (len(ch) * (n - 1), 4)], giai

    def bon_chu_so():
        loai = random.choice([0, 1])
        d = random.choice([3, 4])
        c0 = _A8(9, d - 1)
        if loai == 0:                                     # chia hết cho 5: tận cùng 0 hoặc 5
            c1, ten, cuoi, k = 8 * _A8(8, d - 2), r"chia hết cho $5$", r"$5$", 1
        else:                                             # số chẵn: tận cùng 0 hoặc 2; 4; 6; 8
            c1, ten, cuoi, k = 4 * 8 * _A8(8, d - 2), r"là số chẵn", r"$2$; $4$; $6$ hoặc $8$", 4
        de = r"Có bao nhiêu số tự nhiên có $%d$ chữ số đôi một khác nhau và %s?" % (d, ten)
        sau = r"\cdot 8" if d == 3 else r"\cdot 8\cdot 7"
        giai = (r"$\bullet$ Chữ số tận cùng là $0$: các chữ số còn lại khác nhau và khác $0$, có $A_{9}^{%d} = %d$ số." % (d - 1, c0)
                + XD8 + r"$\bullet$ Chữ số tận cùng là %s: chữ số đầu tiên khác $0$ và khác chữ số tận cùng nên có $8$ cách, rồi chọn các chữ số ở giữa; có $%s8%s = %d$ số."
                % (cuoi, r"4\cdot " if k == 4 else "", sau, c1)
                + XD8 + r"Vậy có $%d + %d = %d$ số." % (c0, c1, c0 + c1))
        return de, c0 + c1, [((k + 1) * c0, 4), (c1, 5), (c0, 5), (9 * 10 ** (d - 2) * (k + 1), 4)], giai
    return _cau8(socau, [trong_khoang_chia5, trong_khoang_chan, bon_chu_so], dang)


# ---------- VD138_C: chọn nhóm có đủ đại diện ba loại, có ít nhất hai, nhiều nhất hai ----------
NHOM8_BA = [
    (r"Đội văn nghệ của trường có $%d$ học sinh khối 10, $%d$ học sinh khối 11 và $%d$ học sinh khối 12. Cần chọn $4$ học sinh đi biểu diễn sao cho \textbf{khối nào cũng có học sinh được chọn}. Hỏi có bao nhiêu cách chọn?",
     r"khối 10", r"khối 11", r"khối 12"),
    (r"Một hộp có $%d$ viên bi đỏ, $%d$ viên bi xanh và $%d$ viên bi vàng đôi một khác nhau. Lấy ra cùng lúc $4$ viên bi sao cho có \textbf{đủ cả ba màu}. Hỏi có bao nhiêu cách lấy?",
     r"màu đỏ", r"màu xanh", r"màu vàng"),
    (r"Ba lớp 10A, 10B, 10C lần lượt có $%d$, $%d$ và $%d$ bạn đăng kí vào đội cờ đỏ. Nhà trường chọn $4$ bạn sao cho \textbf{lớp nào cũng có bạn được chọn}. Hỏi có bao nhiêu cách chọn?",
     r"lớp 10A", r"lớp 10B", r"lớp 10C"),
]


def _kieu_du_ba(mau):
    a, b, c = [random.randint(3, 7) for _ in range(3)]
    x, y, z = _C8(a, 2) * b * c, a * _C8(b, 2) * c, a * b * _C8(c, 2)
    kq, n = x + y + z, a + b + c
    giai = (r"Chọn $4$ phần tử từ ba nhóm mà nhóm nào cũng có thì một nhóm có $2$ phần tử, hai nhóm còn lại mỗi nhóm $1$ phần tử."
            + XD8 + r"$\bullet$ Hai phần tử thuộc %s: $C_{%d}^{2}\cdot %d\cdot %d = %d$ cách." % (mau[1], a, b, c, x)
            + XD8 + r"$\bullet$ Hai phần tử thuộc %s: $%d\cdot C_{%d}^{2}\cdot %d = %d$ cách." % (mau[2], a, b, c, y)
            + XD8 + r"$\bullet$ Hai phần tử thuộc %s: $%d\cdot %d\cdot C_{%d}^{2} = %d$ cách." % (mau[3], a, b, c, z)
            + XD8 + r"Vậy số cách chọn là $%d + %d + %d = %d$." % (x, y, z, kq))
    return mau[0] % (a, b, c), kq, [(a * b * c * (n - 3), 9), (_C8(n, 4), 8), (x, 9), (_C8(n, 4) - _C8(a, 4) - _C8(b, 4) - _C8(c, 4), 8)], giai


NHOM8_HAI = [
    (r"Một đội tình nguyện có $%d$ nam và $%d$ nữ. Cần chọn một nhóm $%d$ người trong đó có", r"nam", r"nữ"),
    (r"Tủ sách có $%d$ quyển truyện và $%d$ quyển sách khoa học, các quyển đôi một khác nhau. Bạn Lan chọn $%d$ quyển để mang đi, trong đó có", r"quyển truyện", r"quyển sách khoa học"),
    (r"Một tổ bộ môn có $%d$ giáo viên dạy Toán và $%d$ giáo viên dạy Tin học. Cần lập một ban ra đề gồm $%d$ giáo viên, trong đó có", r"giáo viên Toán", r"giáo viên Tin học"),
]


def _kieu_it_nhieu_hai(mau, it):
    a, b, s = random.randint(4, 8), random.randint(4, 7), random.choice([4, 5])
    ds = [j for j in range(s + 1) if (j >= 2 if it else j <= 2) and s - j <= a and j <= b]
    so = [_C8(b, j) * _C8(a, s - j) for j in ds]
    kq, n = sum(so), a + b
    de = mau[0] % (a, b, s) + " " + (r"\textbf{ít nhất $2$ %s}. Hỏi có bao nhiêu cách chọn?" if it else r"\textbf{nhiều nhất $2$ %s}. Hỏi có bao nhiêu cách chọn?") % mau[2]
    dong = []
    for j, v in zip(ds, so):
        dong.append(r"$\bullet$ Có $%d$ %s và $%d$ %s: $C_{%d}^{%d}\cdot C_{%d}^{%d} = %d$ cách." % (j, mau[2], s - j, mau[1], b, j, a, s - j, v))
    giai = XD8.join(dong) + XD8 + r"Vậy số cách chọn là $%s = %d$." % (" + ".join("%d" % v for v in so), kq)
    dung2 = _C8(b, 2) * _C8(a, s - 2)
    if it:
        nhieu = [(dung2, 8), (_C8(b, 2) * _C8(n - 2, s - 2), 9), (_C8(n, s) - _C8(a, s), 8), (_C8(n, s), 8)]
    else:
        nhieu = [(dung2, 8), (kq - so[0], 9), (_C8(n, s) - kq, 84), (_C8(n, s), 8)]
    return de, kq, nhieu, giai


def _cac_kieu_vd138_c():
    return [lambda m=m: _kieu_du_ba(m) for m in NHOM8_BA] + [lambda m=m, i=i: _kieu_it_nhieu_hai(m, i) for m in NHOM8_HAI for i in (True, False)]


def L10_C8_B24_VD138_MC_C_01(socau, dang=1):
    """Chọn nhóm có đủ đại diện ba loại, có ít nhất hai hoặc nhiều nhất hai người của một loại; sáu bối cảnh.

    CLAUDE THEM 01/01/2027 - đối chiếu SGK Bài 23 (Vận dụng), SBT 8.24, co Lan duyet bang dang.
    """
    return _cau8(socau, _cac_kieu_vd138_c(), dang)


def L10_C8_B24_VD138_SA_C_01(socau):
    """Trả lời ngắn, cùng các kiểu bài với VD138_MC_C.

    CLAUDE THEM 01/01/2027 - co Lan duyet bang dang.
    """
    return _cau8(socau, _cac_kieu_vd138_c(), 2)


# ---------- VD138_D: công việc gồm nhiều công đoạn, mỗi công đoạn dùng tổ hợp hoặc chỉnh hợp ----------
def _kieu_doi_hinh():
    a, b, c = random.randint(4, 8), random.randint(4, 8), random.randint(3, 5)
    x, y, z = random.choice([(2, 3, 1), (3, 2, 1), (2, 2, 2), (3, 4, 3), (4, 3, 3)])
    p, q, r = _C8(a, x), _C8(b, y), _C8(c, z)
    de = (r"Một đội bóng đá có $%d$ hậu vệ, $%d$ tiền vệ và $%d$ tiền đạo. Huấn luyện viên đã chọn xong thủ môn và cần chọn thêm $%d$ hậu vệ, $%d$ tiền vệ, $%d$ tiền đạo cho đội hình ra sân. Hỏi có bao nhiêu cách chọn?" % (a, b, c, x, y, z))
    giai = (r"Chọn hậu vệ: $C_{%d}^{%d} = %d$ cách. Chọn tiền vệ: $C_{%d}^{%d} = %d$ cách. Chọn tiền đạo: $C_{%d}^{%d} = %d$ cách." % (a, x, p, b, y, q, c, z, r)
            + XD8 + r"Theo quy tắc nhân, số cách chọn là $%d\cdot %d\cdot %d = %d$." % (p, q, r, p * q * r))
    return de, p * q * r, [(p + q + r, 7), (_A8(a, x) * _A8(b, y) * _A8(c, z), 1), (_C8(a + b + c, x + y + z), 8)], giai


BAN8 = [(r"Một câu lạc bộ có $%d$ thành viên. Câu lạc bộ cần bầu một ban quản lí gồm $1$ trưởng ban, $1$ phó ban và $%d$ uỷ viên. Hỏi có bao nhiêu cách bầu?"),
        (r"Lớp 10A có $%d$ bạn được đề cử vào ban cán sự gồm $1$ lớp trưởng, $1$ bí thư và $%d$ lớp phó có vai trò như nhau. Hỏi có bao nhiêu cách chọn ban cán sự?")]


def _kieu_ban_quan_li(mau):
    n, k = random.randint(6, 12), random.choice([2, 3])
    x, y = _A8(n, 2), _C8(n - 2, k)
    giai = (r"Hai chức vụ đầu khác nhau nên có kể thứ tự: $A_{%d}^{2} = %d$ cách." % (n, x)
            + XD8 + r"Chọn $%d$ người còn lại, vai trò như nhau, từ $%d$ người: $C_{%d}^{%d} = %d$ cách." % (k, n - 2, n - 2, k, y)
            + XD8 + r"Theo quy tắc nhân, số cách là $%d\cdot %d = %d$." % (x, y, x * y))
    return mau % (n, k), x * y, [(_C8(n, k + 2), 1), (x * _C8(n, k), 8), (x + y, 7), (_A8(n, k + 2), 1)], giai


def _kieu_trang_phuc():
    p = random.choice([2, 3])
    h, w = random.randint(p + 1, 7), random.randint(p + 1, 6)
    x, y = _A8(h, p), _A8(w, p)
    de = (r"Đội kịch có $%d$ diễn viên hài khác nhau, $%d$ chiếc mũ khác nhau và $%d$ bộ tóc giả khác nhau. Mỗi diễn viên chọn cho mình một chiếc mũ và một bộ tóc giả. Hỏi có bao nhiêu cách chọn?" % (p, h, w))
    giai = (r"Phát mũ cho $%d$ diễn viên: $A_{%d}^{%d} = %d$ cách." % (p, h, p, x)
            + XD8 + r"Phát tóc giả cho $%d$ diễn viên: $A_{%d}^{%d} = %d$ cách." % (p, w, p, y)
            + XD8 + r"Theo quy tắc nhân, số cách là $%d\cdot %d = %d$." % (x, y, x * y))
    return de, x * y, [(_C8(h, p) * _C8(w, p), 1), (x + y, 7), ((h * w) ** p, 8), h * w * p], giai


def _kieu_chon_roi_phan_cong():
    a, b = random.randint(3, 6), random.randint(3, 6)
    i, j = random.choice([(2, 1), (1, 2), (2, 2)])
    s = i + j
    x, y, g = _C8(a, i), _C8(b, j), _hv(s)
    de = (r"Một nhóm có $%d$ bạn nam và $%d$ bạn nữ. Cô giáo chọn $%d$ bạn nam và $%d$ bạn nữ rồi phân công $%d$ bạn đó làm $%d$ việc khác nhau, mỗi bạn một việc. Hỏi có bao nhiêu cách thực hiện?" % (a, b, i, j, s, s))
    giai = (r"Chọn bạn nam: $C_{%d}^{%d} = %d$ cách. Chọn bạn nữ: $C_{%d}^{%d} = %d$ cách." % (a, i, x, b, j, y)
            + XD8 + r"Phân công $%d$ bạn làm $%d$ việc khác nhau: $%d! = %d$ cách." % (s, s, s, g)
            + XD8 + r"Theo quy tắc nhân, số cách là $%d\cdot %d\cdot %d = %d$." % (x, y, g, x * y * g))
    return de, x * y * g, [(x * y, 7), (_A8(a, i) * _A8(b, j), 7), (x * y + g, 7), (_A8(a + b, s), 8)], giai


def _cac_kieu_vd138_d():
    return [_kieu_doi_hinh, _kieu_trang_phuc, _kieu_chon_roi_phan_cong] + [lambda m=m: _kieu_ban_quan_li(m) for m in BAN8]


def L10_C8_B24_VD138_MC_D_01(socau, dang=1):
    """Công việc gồm nhiều công đoạn, mỗi công đoạn dùng tổ hợp, chỉnh hợp hoặc hoán vị; năm kiểu bài.

    CLAUDE THEM 01/01/2027 - đối chiếu SGK Bài 24 (Ví dụ 5, Vận dụng), SBT 8.10, co Lan duyet bang dang.
    """
    return _cau8(socau, _cac_kieu_vd138_d(), dang)


def L10_C8_B24_VD138_SA_D_01(socau):
    """Trả lời ngắn, cùng các kiểu bài với VD138_MC_D.

    CLAUDE THEM 01/01/2027 - co Lan duyet bang dang.
    """
    return _cau8(socau, _cac_kieu_vd138_d(), 2)


# ---------- VD138_E: xếp thành hàng theo nhóm ----------
def _kieu_xen_ke():
    k = random.choice([2, 3, 4])
    bang = random.choice([True, False])
    m = k if bang else k + 1
    nam, nu = (m, k) if random.random() < 0.5 else (k, m)
    kq = 2 * _hv(k) ** 2 if bang else _hv(m) * _hv(k)
    de = (r"Có $%d$ bạn nam và $%d$ bạn nữ đứng thành một hàng ngang để chụp ảnh sao cho nam và nữ đứng \textbf{xen kẽ nhau} (hai bạn đứng cạnh nhau luôn khác giới tính). Hỏi có bao nhiêu cách xếp?" % (nam, nu))
    if bang:
        giai = (r"Số nam bằng số nữ nên bạn đứng đầu hàng bên trái có thể là nam hoặc nữ: $2$ cách chọn vị trí cho hai nhóm."
                + XD8 + r"Xếp các bạn nam vào các vị trí của nam: $%d!$ cách; xếp các bạn nữ vào các vị trí của nữ: $%d!$ cách." % (k, k)
                + XD8 + r"Vậy số cách xếp là $2\cdot %d!\cdot %d! = %d$." % (k, k, kq))
    else:
        giai = (r"Nhóm đông hơn có $%d$ bạn, nhóm kia có $%d$ bạn nên hai đầu hàng phải là các bạn của nhóm đông hơn; vị trí của mỗi nhóm đã xác định." % (m, k)
                + XD8 + r"Xếp nhóm $%d$ bạn: $%d!$ cách; xếp nhóm $%d$ bạn: $%d!$ cách." % (m, m, k, k)
                + XD8 + r"Vậy số cách xếp là $%d!\cdot %d! = %d$." % (m, k, kq))
    return de, kq, [(_hv(k) ** 2, 9) if bang else (2 * kq, 9), (_hv(k + m), 8), (_hv(k) + _hv(m), 7), 2 * _hv(m)], giai


def _kieu_nhom_lien():
    a, b = random.randint(2, 4), random.randint(2, 4)
    ca_hai = random.choice([True, False])
    mau = random.choice([
        (r"Một nhóm gồm $%d$ bạn nam và $%d$ bạn nữ ngồi vào $%d$ ghế liền nhau trong rạp chiếu phim sao cho ", r"các bạn nữ ngồi liền nhau", r"các bạn nam ngồi liền nhau và các bạn nữ cũng ngồi liền nhau"),
        (r"Xếp $%d$ quyển sách Toán khác nhau và $%d$ quyển sách Ngữ văn khác nhau thành một hàng gồm $%d$ quyển trên giá sao cho ", r"các quyển sách Ngữ văn nằm liền nhau", r"các quyển sách cùng môn nằm liền nhau")])
    kq = 2 * _hv(a) * _hv(b) if ca_hai else _hv(a + 1) * _hv(b)
    de = mau[0] % (a, b, a + b) + r"\textbf{%s}. Hỏi có bao nhiêu cách xếp?" % mau[2 if ca_hai else 1]
    if ca_hai:
        giai = (r"Coi mỗi nhóm là một khối, xếp thứ tự hai khối có $2$ cách."
                + XD8 + r"Trong khối thứ nhất có $%d!$ cách xếp, trong khối thứ hai có $%d!$ cách xếp." % (a, b)
                + XD8 + r"Vậy số cách xếp là $2\cdot %d!\cdot %d! = %d$." % (a, b, kq))
        nhieu = [(_hv(a) * _hv(b), 5), (_hv(a) + _hv(b), 7), (_hv(a + b), 8), (2, 5)]
    else:
        giai = (r"Coi $%d$ phần tử phải liền nhau là một khối. Xếp khối đó cùng $%d$ phần tử còn lại: $%d! = %d$ cách." % (b, a, a + 1, _hv(a + 1))
                + XD8 + r"Xếp thứ tự trong khối: $%d! = %d$ cách." % (b, _hv(b))
                + XD8 + r"Vậy số cách xếp là $%d\cdot %d = %d$." % (_hv(a + 1), _hv(b), kq))
        nhieu = [(_hv(a) * _hv(b), 5), (_hv(a + 1), 5), (_hv(a + b), 8), (2 * _hv(a + 1), 5)]
    return de, kq, nhieu, giai


def _kieu_cap():
    p = random.choice([3, 4])
    de = random.choice([
        r"Có $%d$ cặp anh em cùng đi xem phim, mua $%d$ vé có chỗ ngồi liền nhau trên một hàng ghế. Hỏi có bao nhiêu cách xếp chỗ sao cho hai anh em của mỗi cặp luôn \textbf{ngồi cạnh nhau}?",
        r"Có $%d$ đôi song ca gồm $%d$ người khác nhau đứng thành một hàng ngang chào khán giả. Hỏi có bao nhiêu cách xếp sao cho hai người của mỗi đôi luôn \textbf{đứng cạnh nhau}?"]) % (p, 2 * p)
    kq = _hv(p) * 2 ** p
    giai = (r"Coi mỗi cặp là một khối. Xếp thứ tự $%d$ khối: $%d! = %d$ cách." % (p, p, _hv(p))
            + XD8 + r"Trong mỗi khối, hai người đổi chỗ cho nhau được $2$ cách; có $%d$ khối nên có $2^{%d} = %d$ cách." % (p, p, 2 ** p)
            + XD8 + r"Vậy số cách xếp là $%d\cdot %d = %d$." % (_hv(p), 2 ** p, kq))
    return de, kq, [(_hv(p), 5), (2 * _hv(p), 5), (_hv(2 * p), 8), (_hv(p) * 2 * p, 7)], giai


def _kieu_ngay_truoc():
    n = random.randint(4, 7)
    de = random.choice([
        r"Trong một buổi báo cáo có đại diện của $%d$ nhóm, mỗi nhóm trình bày một lần. Nhóm A phải trình bày \textbf{ngay trước} nhóm B. Hỏi có bao nhiêu cách xếp thứ tự trình bày?",
        r"Bác Hùng cần làm $%d$ việc khác nhau trong ngày, lần lượt từng việc, trong đó việc tưới cây phải làm \textbf{ngay sau} việc bón phân. Hỏi có bao nhiêu cách xếp thứ tự các việc?"]) % n
    kq = _hv(n - 1)
    giai = (r"Hai phần tử phải đi liền nhau theo đúng một thứ tự nên coi là một khối, trong khối chỉ có $1$ cách xếp."
            + XD8 + r"Xếp thứ tự khối đó cùng $%d$ phần tử còn lại: $%d! = %d$ cách." % (n - 2, n - 1, kq))
    return de, kq, [(2 * kq, 8), (_hv(n), 8), (_hv(n - 2), 5), (_hv(n) // 2, 8)], giai


def _kieu_hai_dau_nam():
    a, b = random.randint(3, 5), random.randint(2, 3)
    n = a + b
    de = (r"Xếp $%d$ bạn nam và $%d$ bạn nữ thành một hàng ngang sao cho hai bạn đứng ở hai đầu hàng \textbf{đều là nam}. Hỏi có bao nhiêu cách xếp?" % (a, b))
    x, y = _A8(a, 2), _hv(n - 2)
    giai = (r"Chọn hai bạn nam và xếp vào hai đầu hàng: $A_{%d}^{2} = %d$ cách." % (a, x)
            + XD8 + r"Xếp $%d$ bạn còn lại vào các vị trí ở giữa: $%d! = %d$ cách." % (n - 2, n - 2, y)
            + XD8 + r"Vậy số cách xếp là $%d\cdot %d = %d$." % (x, y, x * y))
    return de, x * y, [(_C8(a, 2) * y, 1), (_hv(n), 8), (x + y, 7), (2 * y, 8)], giai


XEP8_KIEU = [_kieu_xen_ke, _kieu_nhom_lien, _kieu_cap, _kieu_ngay_truoc, _kieu_hai_dau_nam]


def L10_C8_B24_VD138_MC_E_01(socau, dang=1):
    """Xếp thành hàng theo nhóm: xen kẽ, cả nhóm liền nhau, từng cặp cạnh nhau, ngay trước, hai đầu cùng nhóm.

    CLAUDE THEM 01/01/2027 - đối chiếu SBT 8.12, 8.23, 8.25, 8.28, 8.31, co Lan duyet bang dang.
    """
    return _cau8(socau, XEP8_KIEU, dang)


def L10_C8_B24_VD138_SA_E_01(socau):
    """Trả lời ngắn, cùng năm kiểu bài XEP8_KIEU với VD138_MC_E.

    CLAUDE THEM 01/01/2027 - co Lan duyet bang dang.
    """
    return _cau8(socau, XEP8_KIEU, 2)


TL8_XEP = [
    (r"Có $%d$ bạn nam và $%d$ bạn nữ đứng thành một hàng ngang để chụp ảnh.", r"bạn nam", r"bạn nữ", r"đứng"),
    (r"Xếp $%d$ quyển sách Toán khác nhau và $%d$ quyển sách Vật lí khác nhau thành một hàng trên giá.", r"quyển sách Toán", r"quyển sách Vật lí", r"nằm"),
    (r"Một rạp xiếc xếp thứ tự biểu diễn cho $%d$ tiết mục thú và $%d$ tiết mục nhào lộn, các tiết mục đôi một khác nhau.", r"tiết mục thú", r"tiết mục nhào lộn", r"diễn"),
]


def L10_C8_B24_VD138_TL_A_02(socau, dong=1):
    """Tự luận: xếp thứ tự hai nhóm; hai trong bốn câu hỏi (cả nhóm liền nhau, xen kẽ, hai đầu cùng nhóm, không có hai phần tử liền nhau).

    CLAUDE THEM 01/01/2027 - đối chiếu SBT 8.28, 8.31, co Lan duyet bang dang.
    """
    xoay, da_co, cauTN = _xoay8(len(TL8_XEP)), set(), ""
    while len(da_co) < socau:
        mau, x, y, v = TL8_XEP[next(xoay)]
        b = random.choice([2, 3])
        a = random.choice([b + 1, b + 2])
        debai = mau % (a, b)
        if debai in da_co and len(da_co) < 15:
            continue
        da_co.add(debai if debai not in da_co else debai + str(len(da_co)))
        n = a + b
        lien = _hv(a + 1) * _hv(b)
        y_lien = (r"Hỏi có bao nhiêu cách xếp sao cho các %s %s liền nhau?" % (y, v), "%d" % lien,
                  r"Coi $%d$ %s là một khối. Xếp khối đó cùng $%d$ %s: $%d! = %d$ cách." % (b, y, a, x, a + 1, _hv(a + 1))
                  + XD8 + r"Xếp thứ tự trong khối: $%d! = %d$ cách." % (b, _hv(b))
                  + XD8 + r"Vậy số cách xếp là $%d\cdot %d = %d$." % (_hv(a + 1), _hv(b), lien))
        dau = _A8(a, 2) * _hv(n - 2)
        y_dau = (r"Hỏi có bao nhiêu cách xếp sao cho ở vị trí đầu tiên và vị trí cuối cùng đều là %s?" % x, "%d" % dau,
                 r"Chọn hai %s xếp vào vị trí đầu tiên và vị trí cuối cùng: $A_{%d}^{2} = %d$ cách." % (x, a, _A8(a, 2))
                 + XD8 + r"Xếp $%d$ phần tử còn lại vào giữa: $%d! = %d$ cách." % (n - 2, n - 2, _hv(n - 2))
                 + XD8 + r"Vậy số cách xếp là $%d\cdot %d = %d$." % (_A8(a, 2), _hv(n - 2), dau))
        tach = _hv(a) * _A8(a + 1, b)
        y_tach = (r"Hỏi có bao nhiêu cách xếp sao cho không có hai %s nào %s cạnh nhau?" % (y, v), "%d" % tach,
                  r"Xếp $%d$ %s trước: $%d! = %d$ cách. Khi đó có $%d$ khoảng trống (kể cả hai đầu)." % (a, x, a, _hv(a), a + 1)
                  + XD8 + r"Xếp $%d$ %s vào $%d$ trong $%d$ khoảng trống, mỗi khoảng nhiều nhất một: $A_{%d}^{%d} = %d$ cách." % (b, y, b, a + 1, a + 1, b, _A8(a + 1, b))
                  + XD8 + r"Vậy số cách xếp là $%d\cdot %d = %d$." % (_hv(a), _A8(a + 1, b), tach))
        y_tat = (r"Hỏi có bao nhiêu cách xếp?", "%d" % _hv(n),
                 r"Mỗi cách xếp là một hoán vị của $%d$ phần tử nên số cách là $%d! = %d$." % (n, n, _hv(n)))
        cauTN += TL_answer_text(debai, random.choice([[y_tat, y_lien], [y_tat, y_dau], [y_lien, y_tach], [y_dau, y_tach], [y_lien, y_dau]]), 0, 0, dong)
    return cauTN


# ---------- VD138_F: xếp vào chỗ có điều kiện ----------
def _kieu_ghe_cua_so():
    w, t = random.randint(3, 5), random.randint(3, 5)
    k, m = random.randint(1, min(w, 3)), random.randint(1, 2)
    n = w + t
    de = (r"Trên một chiếc xe khách còn $%d$ ghế trống, trong đó có $%d$ ghế cạnh cửa sổ. Một đoàn khách gồm $%d$ người lên xe, trong đó có $%d$ người bị say xe muốn \textbf{ngồi cạnh cửa sổ}, những người khác ngồi ghế nào cũng được. Hỏi có bao nhiêu cách xếp chỗ cho đoàn khách?" % (n, w, k + m, k))
    x, y = _A8(w, k), _A8(n - k, m)
    giai = (r"Xếp $%d$ người bị say xe vào $%d$ ghế cạnh cửa sổ: $A_{%d}^{%d} = %d$ cách." % (k, w, w, k, x)
            + XD8 + r"Còn $%d$ ghế trống, xếp $%d$ người còn lại: $A_{%d}^{%d} = %d$ cách." % (n - k, m, n - k, m, y)
            + XD8 + r"Theo quy tắc nhân, số cách xếp là $%d\cdot %d = %d$." % (x, y, x * y))
    return de, x * y, [(_A8(n, k + m), 8), (_C8(w, k) * _C8(n - k, m), 1), (x * _A8(t, m) if t >= m else 0, 8), (x + y, 7)], giai


def _kieu_o_do_xe():
    n = random.randint(5, 7)
    s = random.randint(1, 3)
    l = random.randint(2, min(3, n - s))
    de = (r"Một bãi xe có $%d$ ô đỗ, trong đó có $%d$ ô hẹp. Cần xếp $%d$ ô tô khác nhau vào $%d$ ô đó, mỗi ô một xe, biết rằng có $%d$ xe lớn \textbf{không đỗ được vào ô hẹp}. Hỏi có bao nhiêu cách xếp?" % (n, s, n, n, l))
    x, y = _A8(n - s, l), _hv(n - l)
    giai = (r"Xếp $%d$ xe lớn vào $%d$ ô không hẹp: $A_{%d}^{%d} = %d$ cách." % (l, n - s, n - s, l, x)
            + XD8 + r"Xếp $%d$ xe còn lại vào $%d$ ô còn lại: $%d! = %d$ cách." % (n - l, n - l, n - l, y)
            + XD8 + r"Theo quy tắc nhân, số cách xếp là $%d\cdot %d = %d$." % (x, y, x * y))
    return de, x * y, [(_hv(n), 8), (_C8(n - s, l) * y, 1), (x + y, 7), (_hv(l) * y, 8)], giai


def _kieu_viec_can_nghe():
    n, v = random.randint(5, 7), 2
    f = random.randint(3, n - 1)
    de = (r"Một cửa hàng có $%d$ nhân viên, trong đó có $%d$ người biết tiếng Anh. Cửa hàng phân công $%d$ nhân viên làm $%d$ việc khác nhau, mỗi người một việc, trong đó có $%d$ việc \textbf{phải giao cho người biết tiếng Anh}. Hỏi có bao nhiêu cách phân công?" % (n, f, n, n, v))
    x, y = _A8(f, v), _hv(n - v)
    giai = (r"Chọn người biết tiếng Anh cho $%d$ việc đó, có kể thứ tự: $A_{%d}^{%d} = %d$ cách." % (v, f, v, x)
            + XD8 + r"Phân $%d$ việc còn lại cho $%d$ người còn lại: $%d! = %d$ cách." % (n - v, n - v, n - v, y)
            + XD8 + r"Theo quy tắc nhân, số cách phân công là $%d\cdot %d = %d$." % (x, y, x * y))
    return de, x * y, [(_hv(n), 8), (_C8(f, v) * y, 1), (x + y, 7), (v * y, 8)], giai


def _kieu_khong_dung_dau():
    n = random.randint(5, 7)
    k = random.randint(1, 2)
    ten = r"bạn An" if k == 1 else r"bạn An và bạn Bình"
    de = (r"Xếp $%d$ bạn, trong đó có %s, thành một hàng dọc sao cho %s \textbf{%s}. Hỏi có bao nhiêu cách xếp?" % (n, ten, ten, r"đều không đứng đầu hàng" if k == 2 else r"không đứng đầu hàng"))
    x, y = n - k, _hv(n - 1)
    giai = (r"Vị trí đầu hàng: chọn một trong $%d$ bạn còn lại, có $%d$ cách." % (x, x)
            + XD8 + r"Xếp $%d$ bạn còn lại vào $%d$ vị trí sau: $%d! = %d$ cách." % (n - 1, n - 1, n - 1, y)
            + XD8 + r"Theo quy tắc nhân, số cách xếp là $%d\cdot %d = %d$." % (x, y, x * y))
    return de, x * y, [(_hv(n), 8), (k * y, 84), (y, 8), (x + y, 7)], giai


CHO8_KIEU = [_kieu_ghe_cua_so, _kieu_o_do_xe, _kieu_viec_can_nghe, _kieu_khong_dung_dau]


def L10_C8_B24_VD138_MC_F_01(socau, dang=1):
    """Xếp vào chỗ, giao việc có điều kiện cho một số phần tử (xếp các phần tử có điều kiện trước); bốn kiểu bài CHO8_KIEU.

    CLAUDE THEM 01/01/2027 - đối chiếu SBT 8.9, 8.30, co Lan duyet bang dang.
    """
    return _cau8(socau, CHO8_KIEU, dang)


def L10_C8_B24_VD138_SA_F_01(socau):
    """Trả lời ngắn, cùng bốn kiểu bài CHO8_KIEU với VD138_MC_F.

    CLAUDE THEM 01/01/2027 - co Lan duyet bang dang.
    """
    return _cau8(socau, CHO8_KIEU, 2)


# ---------- VD138_G: chọn xong chỉ còn một cách xếp ----------
def _kieu_son_nha():
    m, t = random.randint(7, 12), random.randint(3, 5)
    de = (r"Chú Nam sơn một ngôi nhà $%d$ tầng, mỗi tầng một màu. Cửa hàng có $%d$ màu xanh với độ đậm nhạt khác nhau. Chú muốn các tầng có màu \textbf{nhạt dần từ dưới lên trên}. Hỏi có bao nhiêu cách chọn màu cho ngôi nhà?" % (t, m))
    kq = _C8(m, t)
    giai = (r"Với mỗi cách chọn $%d$ màu khác nhau, chỉ có đúng $1$ cách xếp màu nhạt dần từ dưới lên trên." % t
            + XD8 + r"Vậy số cách là số cách chọn $%d$ trong $%d$ màu: $C_{%d}^{%d} = %d$." % (t, m, m, t, kq))
    return de, kq, [(_A8(m, t), 1), (m ** t, 8), (m * t, 7), (_hv(t), 84)], giai


def _kieu_chu_so_tang():
    k, tang = random.randint(2, 6), random.choice([True, False])
    n = 9 if tang else 10
    kq = _C8(n, k)
    de = (r"Có bao nhiêu số tự nhiên có $%d$ chữ số mà các chữ số \textbf{%s} từ trái sang phải?" % (k, r"tăng dần" if tang else r"giảm dần"))
    if tang:
        ly = r"Chữ số đầu tiên khác $0$ và các chữ số tăng dần nên không có chữ số $0$; các chữ số lấy từ $9$ chữ số $1$; $2$; $\ldots$; $9$."
    else:
        ly = r"Các chữ số lấy từ $10$ chữ số $0$; $1$; $\ldots$; $9$; vì các chữ số giảm dần nên chữ số đầu tiên luôn khác $0$."
    giai = (ly + XD8 + r"Với mỗi cách chọn $%d$ chữ số khác nhau, chỉ có đúng $1$ cách xếp thoả mãn." % k
            + XD8 + r"Vậy có $C_{%d}^{%d} = %d$ số." % (n, k, kq))
    return de, kq, [(_A8(n, k), 1), (_C8(19 - n, k), 8), (9 * _A8(9, k - 1), 8)], giai


def _kieu_xep_chieu_cao():
    n, k = random.randint(7, 14), random.randint(3, 5)
    de = (r"Một đội có $%d$ bạn với chiều cao đôi một khác nhau. Chọn ra $%d$ bạn rồi xếp thành một hàng dọc theo thứ tự \textbf{từ thấp đến cao}. Hỏi có bao nhiêu hàng khác nhau có thể tạo thành?" % (n, k))
    kq = _C8(n, k)
    giai = (r"Khi đã chọn $%d$ bạn thì chỉ có $1$ cách xếp từ thấp đến cao." % k
            + XD8 + r"Vậy số hàng là số cách chọn $%d$ trong $%d$ bạn: $C_{%d}^{%d} = %d$." % (k, n, n, k, kq))
    return de, kq, [(_A8(n, k), 1), (n * k, 7), (_hv(k), 84), (_C8(n, k) * k, 8)], giai


def _kieu_phat_the():
    n, k = random.randint(8, 15), random.randint(2, 4)
    de = (r"Một hộp có $%d$ thẻ đánh số từ $1$ đến $%d$. Lấy cùng lúc $%d$ thẻ rồi đặt thành một hàng ngang sao cho số trên thẻ \textbf{giảm dần} từ trái sang phải. Hỏi có thể nhận được bao nhiêu hàng khác nhau?" % (n, n, k))
    kq = _C8(n, k)
    giai = (r"Mỗi cách lấy $%d$ thẻ chỉ có đúng $1$ cách đặt để các số giảm dần." % k
            + XD8 + r"Vậy số hàng nhận được là $C_{%d}^{%d} = %d$." % (n, k, kq))
    return de, kq, [(_A8(n, k), 1), (n * k, 7), (n ** k, 8), (_hv(k), 84)], giai


MOT_CACH8 = [_kieu_son_nha, _kieu_chu_so_tang, _kieu_xep_chieu_cao, _kieu_phat_the]


def L10_C8_B24_VD138_MC_G_01(socau, dang=1):
    """Chọn xong chỉ có một cách xếp (màu nhạt dần, chữ số tăng dần, từ thấp đến cao) nên dùng tổ hợp; bốn kiểu bài MOT_CACH8.

    CLAUDE THEM 01/01/2027 - đối chiếu SBT 8.8, co Lan duyet bang dang.
    """
    return _cau8(socau, MOT_CACH8, dang)


def L10_C8_B24_VD138_SA_G_01(socau):
    """Trả lời ngắn, cùng bốn kiểu bài MOT_CACH8 với VD138_MC_G.

    CLAUDE THEM 01/01/2027 - co Lan duyet bang dang.
    """
    return _cau8(socau, MOT_CACH8, 2)


# ---------- VD138_H: biết kết quả đếm, tìm số phần tử ----------
NGUOC8 = [
    (r"Trong một buổi gặp mặt, hai người bất kì bắt tay nhau đúng một lần. Có tất cả $%d$ cái bắt tay. Hỏi buổi gặp mặt có bao nhiêu người?", 1, r"cái bắt tay"),
    (r"Một giải cờ vua thi đấu vòng tròn một lượt, hai kì thủ bất kì gặp nhau đúng một ván. Giải có tất cả $%d$ ván đấu. Hỏi có bao nhiêu kì thủ tham gia?", 1, r"ván đấu"),
    (r"Sau khi tốt nghiệp, mỗi bạn trong một nhóm gửi cho mỗi bạn còn lại một tấm bưu thiếp. Cả nhóm đã gửi $%d$ tấm bưu thiếp. Hỏi nhóm có bao nhiêu bạn?", 2, r"tấm bưu thiếp"),
    (r"Một giải bóng đá thi đấu vòng tròn hai lượt: lượt đi và lượt về, hai đội bất kì gặp nhau đúng một trận ở mỗi lượt. Cả giải có $%d$ trận đấu. Hỏi có bao nhiêu đội tham gia?", 2, r"trận đấu"),
]


def _kieu_nguoc_cap(mau):
    de, lan, dv = mau
    n = random.randint(6, 20)
    so = n * (n - 1) * lan // 2
    tich = n * (n - 1)
    giai = (r"Gọi số cần tìm là $n$ ($n \ge 2$)."
            + XD8 + (r"Mỗi %s ứng với một cách chọn $2$ phần tử, không kể thứ tự, nên $C_n^2 = \dfrac{n(n-1)}{2} = %d$." % (dv, so) if lan == 1
                     else r"Số %s là số cách chọn $2$ phần tử có kể thứ tự, nên $A_n^2 = n(n-1) = %d$." % (dv, so))
            + XD8 + r"Suy ra $n(n-1) = %d = %d\cdot %d$, do đó $n = %d$." % (tich, n, n - 1, n))
    return de % so, n, [n - 1, n + 1, (so // 2, 84), n + 2], giai


def _kieu_song_ca():
    n, p = random.randint(4, 9), random.choice([2, 3, 4])
    T = _C8(n, 2) * p
    de = (r"Trong một buổi liên hoan, hai người bất kì hát song ca với nhau đúng một lần, mỗi lần $%d$ phút, các tiết mục nối tiếp nhau liên tục. Phần hát song ca kéo dài $%d$ phút. Hỏi buổi liên hoan có bao nhiêu người?" % (p, T))
    giai = (r"Số tiết mục song ca là $%d : %d = %d$." % (T, p, T // p)
            + XD8 + r"Gọi số người là $n$ ($n \ge 2$), ta có $C_n^2 = \dfrac{n(n-1)}{2} = %d$, hay $n(n-1) = %d = %d\cdot %d$." % (T // p, 2 * (T // p), n, n - 1)
            + XD8 + r"Vậy có $%d$ người." % n)
    return de, n, [(T // p, 84), n - 1, n + 1, n + 2], giai


def _kieu_diem_tren_duong_tron():
    if random.random() < 0.5:
        t = random.randint(1, 4)
        n = 3 * t + 2
        ten, a, b = (r"số đoạn thẳng có hai đầu mút là các điểm đó", 3, 2)
        ty = r"\dfrac{n-2}{3}"
        de_lon = r"số tam giác có ba đỉnh là các điểm đó"
    else:
        t = random.randint(1, 3)
        n = 4 * t + 3
        ten, a, b = (r"số tam giác có ba đỉnh là các điểm đó", 4, 3)
        ty = r"\dfrac{n-3}{4}"
        de_lon = r"số tứ giác có bốn đỉnh là các điểm đó"
    so_sanh = r"bằng" if t == 1 else r"gấp $%d$ lần" % t
    de = (r"Trên một đường tròn lấy $n$ điểm phân biệt ($n \ge 4$). Biết rằng %s %s %s. Tìm $n$." % (de_lon, so_sanh, ten))
    giai = (r"Ba điểm bất kì trên đường tròn không thẳng hàng nên mỗi cách chọn các điểm cho đúng một hình."
            + XD8 + r"Theo đề bài, $C_n^{%d} = %sC_n^{%d}$." % (a, "" if t == 1 else r"%d\cdot " % t, b)
            + XD8 + r"Vì $C_n^{%d} = C_n^{%d}\cdot %s$ nên $%s = %d$, suy ra $n = %d$." % (a, b, ty, ty, t, n))
    return de, n, [n - 1, n + 1, n + 2, n - 2], giai


def _cac_kieu_vd138_h():
    return [lambda m=m: _kieu_nguoc_cap(m) for m in NGUOC8] + [_kieu_song_ca, _kieu_diem_tren_duong_tron]


def L10_C8_B24_VD138_MC_H_01(socau, dang=1):
    """Biết số cái bắt tay, số trận đấu, số tam giác, ... tìm số người, số đội, số điểm; sáu kiểu bài.

    CLAUDE THEM 01/01/2027 - đối chiếu SBT 8.21, 8.32, co Lan duyet bang dang.
    """
    return _cau8(socau, _cac_kieu_vd138_h(), dang)


def L10_C8_B24_VD138_SA_H_01(socau):
    """Trả lời ngắn, cùng các kiểu bài với VD138_MC_H.

    CLAUDE THEM 01/01/2027 - co Lan duyet bang dang.
    """
    return _cau8(socau, _cac_kieu_vd138_h(), 2)


# ---------- VD138_I: sắp thứ tự có phần tử giống nhau (LUYỆN TẬP THÊM, ngoài YCCĐ) ----------
CHU8_LAP = ["THANH", "NHANH", "NGANG", "HANH", "TOANHOC", "KHOAHOC", "NGHIENG", "THANHCONG", "LOPHOC", "CHUCHOA", "TRANGTRI"]


def _dem_chu8(tu):
    return [(c, tu.count(c)) for c in dict.fromkeys(tu)]


def _kieu_chu_cai():
    tu = random.choice(CHU8_LAP)
    n, lap = len(tu), [(c, k) for c, k in _dem_chu8(tu) if k > 1]
    mau = 1
    for _, k in lap:
        mau *= _hv(k)
    kq = _hv(n) // mau
    de = (r"Bạn Mai có $%d$ thẻ, mỗi thẻ ghi một chữ cái, ghép lại thành dòng chữ %s. Bạn Mai xếp $%d$ thẻ đó thành một hàng ngang theo thứ tự khác nhau (dòng chữ nhận được có thể không có nghĩa). Hỏi có thể nhận được bao nhiêu dòng chữ khác nhau, kể cả dòng chữ %s?" % (n, tu, n, tu))
    con, buoc, tich = n, [], []
    for c, k in lap:
        buoc.append(r"Chọn $%d$ vị trí cho $%d$ chữ %s trong $%d$ vị trí: $C_{%d}^{%d} = %d$ cách." % (k, k, c, con, con, k, _C8(con, k)))
        tich.append("%d" % _C8(con, k))
        con -= k
    if con:
        buoc.append(r"Xếp $%d$ chữ cái còn lại (đôi một khác nhau) vào $%d$ vị trí còn lại: $%d! = %d$ cách." % (con, con, con, _hv(con)) if con > 1
                    else r"Chữ cái còn lại đặt vào vị trí còn lại: $1$ cách.")
        tich.append("%d" % _hv(con))
    giai = XD8.join(buoc) + XD8 + r"Theo quy tắc nhân, số dòng chữ là $%s = %d$." % (r"\cdot ".join(tich), kq)
    return de, kq, [(_hv(n), 9), (_hv(n) // 2 if mau != 2 else _hv(n - 1), 9), (_hv(len(_dem_chu8(tu))), 8), kq // 2], giai


def _kieu_chu_so_lap():
    m, r = random.randint(2, 4), random.randint(2, 3)
    n = m + r
    cs = random.sample(range(1, 10), m + 1)
    lap, khac = cs[0], sorted(cs[1:])
    kq = _C8(n, r) * _hv(m)
    de = (r"Có bao nhiêu số tự nhiên có $%d$ chữ số, trong đó chữ số $%d$ có mặt đúng $%d$ lần, mỗi chữ số %s có mặt đúng một lần?"
          % (n, lap, r, "; ".join("$%d$" % x for x in khac)))
    giai = (r"Chọn $%d$ trong $%d$ vị trí để đặt chữ số $%d$: $C_{%d}^{%d} = %d$ cách." % (r, n, lap, n, r, _C8(n, r))
            + XD8 + r"Xếp $%d$ chữ số còn lại vào $%d$ vị trí còn lại: $%d! = %d$ cách." % (m, m, m, _hv(m))
            + XD8 + r"Theo quy tắc nhân, có $%d\cdot %d = %d$ số." % (_C8(n, r), _hv(m), kq))
    return de, kq, [(_hv(n), 9), (_A8(n, r) * _hv(m), 1), (_C8(n, r) + _hv(m), 7), (_hv(m + 1), 8)], giai


def _kieu_bi_giong():
    a, b = random.randint(2, 6), random.randint(2, 5)
    n = a + b
    kq = _C8(n, a)
    de = (r"Có $%d$ viên bi đỏ giống hệt nhau và $%d$ viên bi xanh giống hệt nhau. Xếp tất cả các viên bi đó thành một hàng ngang. Hỏi có bao nhiêu cách xếp khác nhau?" % (a, b))
    giai = (r"Các viên bi cùng màu giống hệt nhau nên một cách xếp được xác định khi biết $%d$ vị trí của các viên bi đỏ." % a
            + XD8 + r"Số cách chọn $%d$ trong $%d$ vị trí là $C_{%d}^{%d} = %d$." % (a, n, n, a, kq))
    return de, kq, [(_hv(n), 9), (_A8(n, a), 1), (_hv(a) * _hv(b), 9), (a * b, 7)], giai


LAP8_KIEU = [_kieu_chu_cai, _kieu_chu_so_lap, _kieu_bi_giong]


def L10_C8_B24_VD138_MC_I_01(socau, dang=1):
    """LUYỆN TẬP THÊM (vượt YCCĐ): sắp thứ tự có phần tử giống nhau, giải bằng cách chọn vị trí; ba kiểu bài LAP8_KIEU.

    CLAUDE THEM 01/01/2027 - đối chiếu SBT 8.35, co Lan duyet bang dang.
    """
    return _cau8(socau, LAP8_KIEU, dang)


def L10_C8_B24_VD138_SA_I_01(socau):
    """LUYỆN TẬP THÊM (vượt YCCĐ): trả lời ngắn, cùng ba kiểu bài LAP8_KIEU với VD138_MC_I.

    CLAUDE THEM 01/01/2027 - co Lan duyet bang dang.
    """
    return _cau8(socau, LAP8_KIEU, 2)


# ---------- TH134_C: tìm n từ đẳng thức có chỉnh hợp, tổ hợp (LUYỆN TẬP THÊM, ngoài YCCĐ) ----------
def _kieu_tim_n(loai):
    n = random.randint(4, 15)
    if loai == 0:                                         # A_n^2 = k
        N = n * (n - 1)
        vt, pt = r"A_n^2 = %d" % N, r"n(n-1) = %d" % N
    elif loai == 1:                                       # C_n^2 = k
        N = _C8(n, 2)
        vt, pt = r"C_n^2 = %d" % N, r"\dfrac{n(n-1)}{2} = %d" % N
    elif loai == 2:                                       # A_n^2 + m C_n^2 = N
        m = random.choice([2, 4, 6])
        N = n * (n - 1) * (1 + m // 2)
        vt, pt = r"A_n^2 + %dC_n^2 = %d" % (m, N), r"n(n-1) + %s = %d" % (r"n(n-1)" if m == 2 else r"%dn(n-1)" % (m // 2), N)
    elif loai == 3:                                       # C_n^1 + C_n^2 = N
        N = n + _C8(n, 2)
        vt, pt = r"C_n^1 + C_n^2 = %d" % N, r"n + \dfrac{n(n-1)}{2} = %d" % N
    else:                                                 # A_n^2 - C_n^1 = N
        N = n * (n - 1) - n
        vt, pt = r"A_n^2 - C_n^1 = %d" % N, r"n(n-1) - n = %d" % N
    b, c = {0: (-1, -n * (n - 1)), 1: (-1, -n * (n - 1)), 2: (-1, -n * (n - 1)), 3: (1, -n * (n + 1)), 4: (-2, -n * (n - 2))}[loai]
    kia = -b - n
    bac1 = {-1: "- n", 1: "+ n", -2: "- 2n"}[b]
    de = random.choice([r"Tìm số tự nhiên $n$ thoả mãn $%s$.", r"Biết $n$ là số tự nhiên thoả mãn $%s$. Giá trị của $n$ bằng bao nhiêu?"]) % vt
    giai = (r"Điều kiện: $n \ge 2$, $n \in \mathbb{N}$."
            + XD8 + r"Ta có $%s$, hay $n^2 %s - %d = 0$." % (pt, bac1, -c)
            + XD8 + r"Phương trình có hai nghiệm $n = %d$ và $n = %d$; chỉ $n = %d$ thoả mãn điều kiện." % (n, kia, n))
    return de, n, [(-kia, 9) if -kia != n else n + 3, (n + 1, 9), (n - 1, 9), n + 2], giai


def L10_C8_B24_TH134_MC_C_01(socau, dang=1):
    """LUYỆN TẬP THÊM (vượt YCCĐ): tìm n từ đẳng thức chứa chỉnh hợp, tổ hợp; năm dạng đẳng thức đưa về phương trình bậc hai.

    CLAUDE THEM 01/01/2027 - đối chiếu SBT, bài tập ôn tập cuối năm 10, co Lan duyet bang dang.
    """
    return _cau8(socau, [lambda k=k: _kieu_tim_n(k) for k in range(5)], dang)


def L10_C8_B24_TH134_SA_C_01(socau):
    """LUYỆN TẬP THÊM (vượt YCCĐ): trả lời ngắn, cùng năm dạng đẳng thức với TH134_MC_C.

    CLAUDE THEM 01/01/2027 - co Lan duyet bang dang.
    """
    return _cau8(socau, [lambda k=k: _kieu_tim_n(k) for k in range(5)], 2)


# ---------- TH139_A_02, TH140_A_02: khai triển nhị thức có hai biến ----------
def _hang8(c, i, j):
    """Đơn thức c.x^i.y^j (không dấu ngoài)."""
    bien = ("" if i == 0 else _luy8(i)) + ("" if j == 0 else _luy8(j, "y"))
    return ("" if c == 1 and bien else "-" if c == -1 and bien else "%d" % c) + bien


def _da_thuc2(hs):
    """Đa thức hai biến: tổng hs[k].x^(n-k).y^k."""
    n = len(hs) - 1
    s = ""
    for k, c in enumerate(hs):
        h = _hang8(abs(c), n - k, k)
        s += (("-" if c < 0 else "") if not s else " - " if c < 0 else " + ") + h
    return "$" + s + "$"


def _lt8(c, x, e):
    """(c.x)^e viết gọn: x^3, (2x)^3, 2x khi e = 1, rỗng khi e = 0."""
    if e == 0:
        return ""
    goc = _hang8(c, 1, 0) if x == "x" else _hang8(c, 0, 1)
    if e == 1 and c > 0:
        return goc if c == 1 else r"\cdot %s" % goc
    return (goc if c == 1 else r"\left(%s\right)" % goc) + ("" if e == 1 else "^{%d}" % e)


def _nhi_thuc2(a, b):
    return r"%sx %s %sy" % ("" if a == 1 else a, "+" if b > 0 else "-", "" if abs(b) == 1 else abs(b))


def _bo_ab8(socau):
    """Các cặp hệ số (a, b) khác nhau, không lấy a = 1, |b| = 1."""
    tat = [(a, b) for a in (1, 2, 3) for b in (1, 2, 3, -1, -2, -3) if not (a == 1 and abs(b) == 1) and abs(a) != abs(b)]
    i = _xoay8(len(tat))
    return [tat[next(i)] for _ in range(socau)]


def _khai_trien2(socau, dang, n):
    cau = ""
    for a, b in _bo_ab8(socau):
        C = [_C8(n, k) for k in range(n + 1)]
        hs = [C[k] * a ** (n - k) * b ** k for k in range(n + 1)]
        quen = [C[k] * (a if k < n else 1) * (b if k > 0 else 1) for k in range(n + 1)]
        dung = _da_thuc2(hs)
        nhieu = [loi(1, _da_thuc2(quen)), loi(2, _da_thuc2([a ** (n - k) * b ** k for k in range(n + 1)])),
                 loi(3, _da_thuc2([abs(v) if b < 0 else v * (-1) ** k for k, v in enumerate(hs)]))]
        ax, by = _hang8(a, 1, 0), _hang8(b, 0, 1)
        dong = [r"$C_{%d}^{%d}%s%s = %s$" % (n, k, _lt8(a, "x", n - k), _lt8(b, "y", k), _hang8(hs[k], n - k, k)) for k in range(n + 1)]
        giai = (r"Áp dụng công thức khai triển $\left(u + v\right)^{%d}$ với $u = %s$, $v = %s$. Các số hạng lần lượt là:" % (n, ax, by)
                + XD8 + (";" + XD8).join(dong) + "." + XD8 + r"Cộng lại được %s." % dung)
        cau += MC_SA_answer_text(r"Khai triển nhị thức Newton $\left(%s\right)^{%d}$ ta được kết quả nào sau đây?" % (_nhi_thuc2(a, b), n), dung, nhieu, giai, 0, 0, dang)
    return cau


def _he_so2(n):
    a, b = _bo_ab8(1)[0]
    k = random.randint(1, n - 1)
    c, kq = _C8(n, k), _C8(n, k) * a ** (n - k) * b ** k
    de = r"Tìm hệ số của $%s$ trong khai triển $\left(%s\right)^{%d}$." % (_hang8(1, n - k, k), _nhi_thuc2(a, b), n)
    giai = (r"Số hạng chứa $%s$ là $C_{%d}^{%d}%s%s$." % (_hang8(1, n - k, k), n, k, _lt8(a, "x", n - k), _lt8(b, "y", k))
            + XD8 + r"Hệ số cần tìm là $%d\cdot %d\cdot %s = %d$." % (c, a ** (n - k), _ng8(b ** k), kq))
    return de, kq, [(-kq, 3), (a ** (n - k) * b ** k, 2), (c * a * b, 1), (c * a ** k * b ** (n - k), 6)], giai


def L10_C8_B25_TH139_MC_A_02(socau, dang=1):
    """Khai triển nhị thức (ax + by)^4 có hai biến.

    CLAUDE THEM 01/01/2027 - đối chiếu SGK 8.12, SBT 8.13, co Lan duyet bang dang.
    """
    return _khai_trien2(socau, dang, 4)


def L10_C8_B25_TH140_MC_A_02(socau, dang=1):
    """Khai triển nhị thức (ax + by)^5 có hai biến.

    CLAUDE THEM 01/01/2027 - đối chiếu SGK 8.12, co Lan duyet bang dang.
    """
    return _khai_trien2(socau, dang, 5)


def L10_C8_B25_TH139_SA_A_02(socau):
    """Trả lời ngắn: hệ số của một đơn thức trong khai triển (ax + by)^4.

    CLAUDE THEM 01/01/2027 - co Lan duyet bang dang.
    """
    return _cau8(socau, [lambda: _he_so2(4)], 2)


def L10_C8_B25_TH140_SA_A_02(socau):
    """Trả lời ngắn: hệ số của một đơn thức trong khai triển (ax + by)^5.

    CLAUDE THEM 01/01/2027 - co Lan duyet bang dang.
    """
    return _cau8(socau, [lambda: _he_so2(5)], 2)


# ---------- VD141_B: tổng, hiệu hai khai triển; biểu thức chứa căn bậc hai ----------
def _kieu_tong_hieu():
    n, a, dau = random.choice([4, 5]), random.randint(1, 5), random.choice([1, -1])
    con = [k for k in range(n + 1) if (k % 2 == 0) == (dau == 1)]          # các k (số mũ của a) không bị triệt tiêu
    k = random.choice([x for x in con if 0 < x])
    m = n - k                                                                # số mũ của x
    c = _C8(n, k) * a ** k
    d = "+" if dau == 1 else "-"
    P = r"\left(x + %d\right)^{%d} %s \left(x - %d\right)^{%d}" % (a, n, d, a, n)
    ten = r"hệ số của $%s$" % _luy8(m) if m else r"số hạng không chứa $x$"
    de = r"Thu gọn biểu thức $P = %s$ thành đa thức. Tìm %s trong đa thức đó." % (P, ten)
    sau = r"của $%s$" % _luy8(m) if m else r"tự do"
    giai = (r"Trong khai triển $\left(x + %d\right)^{%d}$, hệ số %s là $C_{%d}^{%d}\cdot %d^{%d} = %d$." % (a, n, sau, n, k, a, k, c)
            + XD8 + r"Trong khai triển $\left(x - %d\right)^{%d}$, hệ số %s là $C_{%d}^{%d}\cdot \left(-%d\right)^{%d} = %d$." % (a, n, sau, n, k, a, k, c * (-1) ** k)
            + XD8 + r"Vậy kết quả cần tìm là $%d %s %s = %d$." % (c, d, _ng8(c * (-1) ** k), 2 * c))
    return de, 2 * c, [(c, 84), (0, 80), (2 * a ** k, 1), (2 * _C8(n, k) * a, 8), (-2 * c, 80)], giai


def _can8(n, p, q):
    """(p + căn q)^n = u + v.căn q."""
    u = sum(_C8(n, k) * p ** (n - k) * q ** (k // 2) for k in range(0, n + 1, 2))
    v = sum(_C8(n, k) * p ** (n - k) * q ** (k // 2) for k in range(1, n + 1, 2))
    return u, v


def _dong_can8(n, p, q):
    """Khai triển (p + căn q)^n viết từng số hạng."""
    ra = []
    for k in range(n + 1):
        c, m = _C8(n, k) * p ** (n - k), q ** (k // 2)
        so = "%d" % (c * m) if 1 in (c, m) else r"%d\cdot %d" % (c, m)
        ra.append(so if k % 2 == 0 else ("" if so == "1" else so) + r"\sqrt{%d}" % q)
    return " + ".join(ra)


def _kieu_can_a_b():
    n, p, q = random.choice([4, 5]), random.randint(1, 3), random.choice([2, 3, 5])
    u, v = _can8(n, p, q)
    hoi = random.choice(["a", "b", "a + b", "a - b"])
    kq = {"a": u, "b": v, "a + b": u + v, "a - b": u - v}[hoi]
    de = (r"Biết $\left(%d + \sqrt{%d}\right)^{%d} = a + b\sqrt{%d}$ với $a$, $b$ là các số nguyên. Tính $%s$." % (p, q, n, q, hoi))
    giai = (r"Khai triển theo công thức nhị thức Newton:"
            + XD8 + r"$\left(%d + \sqrt{%d}\right)^{%d} = %s$." % (p, q, n, _dong_can8(n, p, q))
            + XD8 + r"Gộp các số hạng không chứa căn và các số hạng chứa $\sqrt{%d}$, ta được $%d + %d\sqrt{%d}$, nên $a = %d$, $b = %d$." % (q, u, v, q, u, v)
            + (XD8 + r"Vậy $%s = %d$." % (hoi, kq) if len(hoi) > 1 else ""))
    nh = {"a": [(v, 84), (p ** n, 8)], "b": [(u, 84), _C8(n, 1) * p ** (n - 1)], "a + b": [(u - v, 80), (u, 84), (v, 84)], "a - b": [(u + v, 80), (v - u, 80)]}[hoi]
    return de, kq, nh + [(p ** n + q * q, 8), kq + 2, kq - 2], giai


def _kieu_can_tong_hieu():
    n, p, q = random.choice([4, 5]), random.randint(1, 4), random.choice([2, 3, 5, 7])
    u, v = _can8(n, p, q)
    tong = random.choice([True, False])
    if tong:
        de = r"Giá trị của biểu thức $\left(%d + \sqrt{%d}\right)^{%d} + \left(%d - \sqrt{%d}\right)^{%d}$ bằng bao nhiêu?" % (p, q, n, p, q, n)
        kq = 2 * u
        cuoi = r"Khi cộng, các số hạng chứa $\sqrt{%d}$ triệt tiêu, kết quả là $2\cdot %d = %d$." % (q, u, kq)
        nhieu = [(u, 84), (2 * p ** n, 8), (0, 80), (2 * v, 84)]
    else:
        de = r"Biết $\left(%d + \sqrt{%d}\right)^{%d} - \left(%d - \sqrt{%d}\right)^{%d} = m\sqrt{%d}$ với $m$ là số nguyên. Tìm $m$." % (p, q, n, p, q, n, q)
        kq = 2 * v
        cuoi = r"Khi trừ, các số hạng không chứa căn triệt tiêu, hiệu bằng $2\cdot %d\sqrt{%d} = %d\sqrt{%d}$. Vậy $m = %d$." % (v, q, kq, q, kq)
        nhieu = [(v, 84), 2 * n * p ** (n - 1), (2 * u, 84), 2 * v + 2 * q]
    giai = (r"$\left(%d + \sqrt{%d}\right)^{%d} = %s = %d + %d\sqrt{%d}$." % (p, q, n, _dong_can8(n, p, q), u, v, q)
            + XD8 + r"Thay $\sqrt{%d}$ bởi $-\sqrt{%d}$, các số hạng chứa luỹ thừa lẻ của $\sqrt{%d}$ đổi dấu: $\left(%d - \sqrt{%d}\right)^{%d} = %d - %d\sqrt{%d}$." % (q, q, q, p, q, n, u, v, q)
            + XD8 + cuoi)
    return de, kq, nhieu, giai


TONG8_KIEU = [_kieu_tong_hieu, _kieu_can_a_b, _kieu_can_tong_hieu]


def L10_C8_B25_VD141_MC_B_01(socau, dang=1):
    """Tổng, hiệu hai khai triển (x + a)^n và (x - a)^n; biểu thức (p + căn q)^n viết dạng a + b.căn q; ba kiểu bài TONG8_KIEU.

    CLAUDE THEM 01/01/2027 - đối chiếu SGK 8.12, 8.14; SBT 8.27, 8.36, co Lan duyet bang dang.
    """
    return _cau8(socau, TONG8_KIEU, dang)


def L10_C8_B25_VD141_SA_B_01(socau):
    """Trả lời ngắn, cùng ba kiểu bài TONG8_KIEU với VD141_MC_B.

    CLAUDE THEM 01/01/2027 - co Lan duyet bang dang.
    """
    return _cau8(socau, TONG8_KIEU, 2)


# ---------- VD141_C: tính gần đúng bằng các số hạng đầu của khai triển ----------
def _kieu_gan_dung():
    n, d, so = random.choice([4, 5]), random.choice([1, 2, 3, 4, 5, -1, -2, -3]), random.choice([2, 3])
    x = Fraction(d, 100)
    gt = 1 + n * x + (_C8(n, 2) * x * x if so == 3 else 0)
    nh = "%s %s" % ("1", ("+ " if d > 0 else "- ") + _tp8(abs(d) / 100))
    de = (r"Dùng %s đầu tiên trong khai triển của $\left(%s\right)^{%d}$, ta được giá trị gần đúng của $%s^{%d}$ là" % (r"hai số hạng" if so == 2 else r"ba số hạng", nh, n, _tp8(1 + d / 100), n))
    ba = r"; $C_{%d}^{2}\cdot %s^{2} = %s$" % (n, _ngt8(x), _tp8(float(_C8(n, 2) * x * x))) if so == 3 else ""
    giai = (r"Các số hạng đầu tiên của khai triển là $1$; $C_{%d}^{1}\cdot %s = %s$" % (n, _ngt8(x), _tp8(float(n * x))) + ba + "."
            + XD8 + r"Vậy $%s^{%d} \approx %s$." % (_tp8(1 + d / 100), n, r"1 %s %s%s = %s" % ("+" if d > 0 else "-", _tp8(abs(float(n * x))), r" + %s" % _tp8(float(_C8(n, 2) * x * x)) if so == 3 else "", _tp8(float(gt)))))
    sai = [(_tp8(float(1 + x)), 1), (_tp8(float(1 - n * x)), 80), (_tp8(float(1 + n * x + (n * x * x if so == 3 else 0))) if so == 3 else _tp8(float(1 + n * x + x * x)), 1 if so == 3 else 8),
           (_tp8(float(1 + n * x)), 8) if so == 3 else _tp8(float(1 + (n + 1) * x))]
    return de, _tp8(float(gt)), sai, giai


def _ngt8(x):
    s = _tp8(float(x))
    return s if x >= 0 else r"\left(%s\right)" % s


def _kieu_sai_so():
    n, d = random.choice([4, 5]), random.choice([5, 6, 7, 8, 9, 10, 15])
    x = d / 100
    gan, dung = 1 + n * x, (1 + x) ** n
    kq = round(dung - gan + 1e-12, 2)
    de = (r"Bạn Nam dùng hai số hạng đầu tiên trong khai triển của $\left(1 + %s\right)^{%d}$ để tính giá trị gần đúng của $%s^{%d}$. Dùng máy tính cầm tay, hãy tìm sai số tuyệt đối của giá trị gần đúng đó (làm tròn đến hàng phần trăm)." % (_tp8(x), n, _tp8(1 + x), n))
    giai = (r"Giá trị gần đúng là $1 + %d\cdot %s = %s$." % (n, _tp8(x), _tp8(gan))
            + XD8 + r"Dùng máy tính cầm tay, $%s^{%d} \approx %s$." % (_tp8(1 + x), n, _tp8(dung, 4))
            + XD8 + r"Sai số tuyệt đối là $\left|%s - %s\right| \approx %s$." % (_tp8(dung, 4), _tp8(gan), _tp8(kq, 2)))
    return de, _tp8(kq, 2), [(_tp8(dung, 2), 84), (_tp8(gan, 2), 84), (_tp8(n * x, 2), 84), _tp8(kq + 0.01, 2), _tp8(kq + 0.02, 2)], giai


TANG8 = [
    (r"Dân số của một tỉnh hiện nay là $%d$ nghìn người, giả sử mỗi năm dân số tăng $%s\%%$ so với năm trước. Dùng hai số hạng đầu tiên trong khai triển của $\left(1 + %s\right)^{%d}$, hãy ước tính dân số của tỉnh đó sau $%d$ năm nữa (đơn vị: nghìn người).", r"nghìn người", 1, 5),
    (r"Bác Hoà gửi ngân hàng $%d$ triệu đồng với lãi suất $%s\%%$ một năm, tiền lãi của mỗi năm được nhập vào vốn. Dùng hai số hạng đầu tiên trong khai triển của $\left(1 + %s\right)^{%d}$, hãy ước tính số tiền bác Hoà có được sau $%d$ năm (đơn vị: triệu đồng).", r"triệu đồng", 8, 14),
    (r"Một khu rừng trồng hiện có $%d$ nghìn cây, giả sử mỗi năm số cây tăng $%s\%%$ so với năm trước. Dùng hai số hạng đầu tiên trong khai triển của $\left(1 + %s\right)^{%d}$, hãy ước tính số cây của khu rừng sau $%d$ năm nữa (đơn vị: nghìn cây).", r"nghìn cây", 4, 12),
]


def _so_tang8(tu, den):
    """(số ban đầu, phần trăm tăng, số năm) để kết quả ước tính là số nguyên; mức tăng từ tu/2 đến den/2 (%)."""
    while True:
        P, r2, n = random.randint(2, 18) * 50, random.randint(tu, den), random.choice([4, 5])      # r = r2 / 2 (%)
        if P * n * r2 % 200 == 0:
            return P, r2, n


def _kieu_tang_truong(mau):
    de, dv, tu, den = mau
    P, r2, n = _so_tang8(tu, den)
    r, tang = r2 / 2, P * n * r2 // 200
    x = _tp8(r / 100)
    mot = P * (200 + r2) / 200
    giai = (r"Sau mỗi năm, số lượng được nhân với $1 + %s$ nên sau $%d$ năm là $%d\cdot \left(1 + %s\right)^{%d}$ (%s)." % (x, n, P, x, n, dv)
            + XD8 + r"Dùng hai số hạng đầu tiên: $\left(1 + %s\right)^{%d} \approx 1 + %d\cdot %s = %s$." % (x, n, n, x, _tp8(1 + n * r / 100))
            + XD8 + r"Ước tính được $%d\cdot %s = %d$ (%s)." % (P, _tp8(1 + n * r / 100), P + tang, dv))
    return (de % (P, _tp8(r), x, n, n), "%d" % (P + tang),
            [(_tp8(mot), 1), ("%d" % tang, 84), ("%d" % (P - tang), 80), "%d" % (P + 2 * tang), "%d" % (P + tang + 5)], giai)


def _cac_kieu_vd141_c():
    return [_kieu_gan_dung, _kieu_sai_so] + [lambda m=m: _kieu_tang_truong(m) for m in TANG8]


def L10_C8_B25_VD141_MC_C_01(socau, dang=1):
    """Dùng các số hạng đầu của khai triển để tính gần đúng, tìm sai số tuyệt đối, ước tính dân số, tiền gửi; năm kiểu bài.

    CLAUDE THEM 01/01/2027 - đối chiếu SGK Bài 25 (Vận dụng), 8.15, 8.16; SBT 8.15, co Lan duyet bang dang.
    """
    return _cau8t(socau, _cac_kieu_vd141_c(), dang)


def L10_C8_B25_VD141_SA_C_01(socau):
    """Trả lời ngắn, cùng các kiểu bài với VD141_MC_C.

    CLAUDE THEM 01/01/2027 - co Lan duyet bang dang.
    """
    return _cau8t(socau, _cac_kieu_vd141_c(), 2)


def L10_C8_B25_VD141_TL_A_02(socau, dong=1):
    """Tự luận: tính gần đúng bằng hai số hạng đầu rồi tìm sai số tuyệt đối; hoặc lập công thức sau n năm rồi ước tính.

    CLAUDE THEM 01/01/2027 - đối chiếu SGK 8.15, 8.16, co Lan duyet bang dang.
    """
    xoay, da_co, cauTN = _xoay8(4), set(), ""
    while len(da_co) < socau:
        k = next(xoay)
        if k == 3:
            n, d = random.choice([4, 5]), random.randint(2, 9)
            x = d / 100
            gan, dung = 1 + n * x, (1 + x) ** n
            debai = r"Xét khai triển nhị thức Newton của $\left(1 + %s\right)^{%d}$." % (_tp8(x), n)
            y1 = (r"Dùng hai số hạng đầu tiên của khai triển để tính giá trị gần đúng của $%s^{%d}$." % (_tp8(1 + x), n), _tp8(gan),
                  r"Hai số hạng đầu tiên là $C_{%d}^{0} = 1$ và $C_{%d}^{1}\cdot %s = %s$." % (n, n, _tp8(x), _tp8(n * x))
                  + XD8 + r"Vậy $%s^{%d} \approx 1 + %s = %s$." % (_tp8(1 + x), n, _tp8(n * x), _tp8(gan)))
            y2 = (r"Dùng máy tính cầm tay tính $%s^{%d}$ rồi tìm sai số tuyệt đối của giá trị gần đúng ở câu a) (làm tròn đến hàng phần nghìn)." % (_tp8(1 + x), n),
                  _tp8(dung - gan, 3),
                  r"Ta có $%s^{%d} \approx %s$." % (_tp8(1 + x), n, _tp8(dung, 5))
                  + XD8 + r"Sai số tuyệt đối là $\left|%s - %s\right| \approx %s$." % (_tp8(dung, 5), _tp8(gan), _tp8(dung - gan, 3)))
        else:
            dan, dv, dl, tu, den = [
                (r"Dân số của một thành phố hiện nay là $%d$ nghìn người, giả sử mỗi năm dân số tăng $%s\%%$ so với năm trước.", r"nghìn người", r"dân số của thành phố", 1, 5),
                (r"Cô Hoa gửi tiết kiệm $%d$ triệu đồng với lãi suất $%s\%%$ một năm, tiền lãi của mỗi năm được nhập vào vốn.", r"triệu đồng", r"số tiền cô Hoa có được", 8, 14),
                (r"Một trang trại hiện có $%d$ nghìn con cá, giả sử mỗi năm số cá tăng $%s\%%$ so với năm trước.", r"nghìn con", r"số cá của trang trại", 4, 12)][k]
            P, r2, n = _so_tang8(tu, den)
            r, kq = r2 / 2, P + P * n * r2 // 200
            x = _tp8(r / 100)
            debai = dan % (P, _tp8(r))
            y1 = (r"Viết biểu thức tính %s sau $%d$ năm (đơn vị: %s)." % (dl, n, dv), r"%d\cdot \left(1 + %s\right)^{%d}" % (P, x, n),
                  r"Sau $1$ năm, số lượng là $%d + %d\cdot %s = %d\cdot \left(1 + %s\right)$." % (P, P, x, P, x)
                  + XD8 + r"Cứ sau mỗi năm, số lượng lại được nhân với $1 + %s$ nên sau $%d$ năm là $%d\cdot \left(1 + %s\right)^{%d}$." % (x, n, P, x, n))
            y2 = (r"Dùng hai số hạng đầu tiên trong khai triển của $\left(1 + %s\right)^{%d}$, ước tính %s sau $%d$ năm (đơn vị: %s)." % (x, n, dl, n, dv), "%d" % kq,
                  r"$\left(1 + %s\right)^{%d} \approx 1 + %d\cdot %s = %s$." % (x, n, n, x, _tp8(1 + n * r / 100))
                  + XD8 + r"Số lượng ước tính là $%d\cdot %s = %d$ (%s)." % (P, _tp8(1 + n * r / 100), kq, dv))
        if debai in da_co:
            continue
        da_co.add(debai)
        cauTN += TL_answer_text(debai, [y1, y2], 0, 0, dong)
    return cauTN


# ---------- VD141_A_02, _03 ----------
def _mu8(c, k):
    """Nhân tử c^k trong công thức hệ số; bỏ hẳn khi c = 1."""
    return "" if c == 1 else r"\cdot %s" % _ng8(c) + ("" if k == 1 else "^{%s}" % k)


def _kieu_khong_chua_x():
    # (x^p + c/x^q)^n: số hạng thứ k có số mũ p(n-k) - qk = 0
    p, q, n, k = random.choice([(1, 1, 4, 2), (2, 2, 4, 2), (3, 1, 4, 3), (1, 3, 4, 1), (4, 1, 5, 4), (1, 4, 5, 1), (2, 3, 5, 2), (3, 2, 5, 3)])
    c = random.choice([1, 2, 3, 4, -1, -2, -3])
    kq = _C8(n, k) * c ** k
    nh = r"\left(%s %s \dfrac{%d}{%s}\right)^{%d}" % (_luy8(p), "+" if c > 0 else "-", abs(c), _luy8(q), n)
    de = r"Tìm số hạng không chứa $x$ trong khai triển của $%s$ ($x \neq 0$)." % nh
    giai = (r"Các số hạng của khai triển có dạng $C_{%d}^{k}\left(%s\right)^{%d-k}\left(\dfrac{%d}{%s}\right)^{k}$; số mũ của $x$ là $%s(%d-k) - %sk$." % (n, _luy8(p), n, c, _luy8(q), "" if p == 1 else p, n, "" if q == 1 else q)
            + XD8 + r"Số hạng không chứa $x$ ứng với $%s(%d-k) - %sk = 0$, tức là $k = %d$." % ("" if p == 1 else p, n, "" if q == 1 else q, k)
            + XD8 + r"Số hạng cần tìm là $C_{%d}^{%d}%s = %d$." % (n, k, _mu8(c, k), kq))
    return de, kq, [(_C8(n, k), 1), (c ** k, 1), (-kq, 80), (_C8(n, k) * c, 8), (c ** n, 8)], giai


def _kieu_he_so_phan_thuc():
    n = random.choice([4, 5])
    c, k = random.choice([1, 2, 3, -1, -2, -3]), random.randint(1, (n - 1) // 2)
    m = n - 2 * k
    kq = _C8(n, k) * c ** k
    de = r"Tìm hệ số của $%s$ trong khai triển của $\left(x %s \dfrac{%d}{x}\right)^{%d}$ ($x \neq 0$)." % (_luy8(m), "+" if c > 0 else "-", abs(c), n)
    giai = (r"Các số hạng của khai triển có dạng $C_{%d}^{k}\,x^{%d-k}\left(\dfrac{%d}{x}\right)^{k} = C_{%d}^{k}%s\cdot x^{%d-2k}$." % (n, n, c, n, _mu8(c, "k"), n)
            + XD8 + r"Số hạng chứa $%s$ ứng với $%d - 2k = %d$, tức là $k = %d$." % (_luy8(m), n, m, k)
            + XD8 + r"Hệ số cần tìm là $C_{%d}^{%d}%s = %d$." % (n, k, _mu8(c, k), kq))
    return de, kq, [(_C8(n, k), 1), (-kq, 80), (_C8(n, m) * c ** m, 8), (c ** k, 1)], giai


def _kieu_tim_t():
    p, q, n, k = random.choice([(3, 1, 4, 3), (1, 3, 4, 1), (4, 1, 5, 4), (2, 3, 5, 2), (3, 2, 5, 3), (1, 1, 4, 2)])
    t = random.randint(2, 5)
    c = _C8(n, k)
    de = (r"Cho $t$ là số thực dương. Biết số hạng không chứa $x$ trong khai triển của $\left(%s + \dfrac{t}{%s}\right)^{%d}$ ($x \neq 0$) bằng $%d$. Tìm $t$." % (_luy8(p), _luy8(q), n, c * t ** k))
    giai = (r"Số hạng thứ $k + 1$ của khai triển có số mũ của $x$ là $%s(%d-k) - %sk$, bằng $0$ khi $k = %d$." % ("" if p == 1 else p, n, "" if q == 1 else q, k)
            + XD8 + r"Số hạng không chứa $x$ là $C_{%d}^{%d}%s = %d%s$." % (n, k, _luy8(k, "t"), c, _luy8(k, "t"))
            + XD8 + r"Ta có $%d%s = %d$, suy ra $%s = %d$" % (c, _luy8(k, "t"), c * t ** k, _luy8(k, "t"), t ** k) + (r". Vì $t > 0$ nên $t = %d$." % t if k > 1 else "."))
    return de, t, [(t ** k, 8), (c, 1), t + 1, t - 1, t + 2], giai


PHAN8_KIEU = [_kieu_khong_chua_x, _kieu_he_so_phan_thuc, _kieu_tim_t]


def L10_C8_B25_VD141_MC_A_02(socau, dang=1):
    """Số hạng không chứa x, hệ số của x^m trong khai triển (x^p + c/x^q)^n; tìm tham số; ba kiểu bài PHAN8_KIEU.

    CLAUDE THEM 01/01/2027 - đối chiếu SBT 8.16, 8.17, 8.37, co Lan duyet bang dang.
    """
    return _cau8(socau, PHAN8_KIEU, dang)


def L10_C8_B25_VD141_SA_A_02(socau):
    """Trả lời ngắn, cùng ba kiểu bài PHAN8_KIEU với VD141_MC_A_02.

    CLAUDE THEM 01/01/2027 - co Lan duyet bang dang.
    """
    return _cau8(socau, PHAN8_KIEU, 2)


THU8 = {2: r"thứ hai", 3: r"thứ ba", 4: r"thứ tư"}


def _bo_cd8():
    while True:
        c, d, n = random.choice([1, 2, 3, 4, 5, -1, -2, -3]), random.choice([1, 2, 3, 4, 5]), random.choice([4, 5])
        if abs(c) != d:
            return c, d, n


def _kieu_so_hang_thu():
    c, d, n = _bo_cd8()                                        # (dx + c)^n
    t, tang = random.choice([2, 3, 4]), random.choice([True, False])
    h = _hs8(c, d, n)
    k = t - 1 if tang else n - t + 1                            # số mũ của x
    kq = h[k]
    nh = r"\left(%sx %s %d\right)^{%d}" % ("" if d == 1 else d, "+" if c > 0 else "-", abs(c), n)
    de = (r"Sắp xếp các số hạng trong khai triển của $%s$ theo luỹ thừa \textbf{%s} của $x$. Hệ số của số hạng %s là" % (nh, r"tăng dần" if tang else r"giảm dần", THU8[t]))
    giai = (r"Theo luỹ thừa %s của $x$, số hạng %s là số hạng chứa $%s$." % (r"tăng dần" if tang else r"giảm dần", THU8[t], _luy8(k))
            + XD8 + r"Hệ số của số hạng đó là $C_{%d}^{%d}\cdot %d^{%d}\cdot %s^{%d} = %d$." % (n, k, d, k, _ng8(c), n - k, kq))
    return de, kq, [(h[n - k], 8), (h[min(k + 1, n)], 8), (_C8(n, k), 1), (-kq, 80), h[max(k - 1, 0)]], giai


def _kieu_so_sanh_he_so():
    c, d, n = _bo_cd8()
    c = abs(c)
    h = _hs8(c, d, n)
    while True:
        i, j = random.sample(range(1, n + 1), 2)
        if h[i] != h[j]:
            break
    if h[i] < h[j]:
        i, j = j, i
    de = (r"Trong khai triển nhị thức Newton của $\left(%sx + %d\right)^{%d}$, hệ số của $%s$ lớn hơn hệ số của $%s$ bao nhiêu đơn vị?" % ("" if d == 1 else d, c, n, _luy8(i), _luy8(j)))
    giai = (r"Hệ số của $%s$ là $C_{%d}^{%d}\cdot %d^{%d}\cdot %d^{%d} = %d$." % (_luy8(i), n, i, d, i, c, n - i, h[i])
            + XD8 + r"Hệ số của $%s$ là $C_{%d}^{%d}\cdot %d^{%d}\cdot %d^{%d} = %d$." % (_luy8(j), n, j, d, j, c, n - j, h[j])
            + XD8 + r"Hiệu của hai hệ số là $%d - %d = %d$." % (h[i], h[j], h[i] - h[j]))
    return de, h[i] - h[j], [(h[i] + h[j], 80), (h[i], 84), (h[j], 84), (abs(_C8(n, i) - _C8(n, j)), 1)], giai


def _kieu_he_so_lon_nhat():
    c, d, n = _bo_cd8()
    c = abs(c)
    h = _hs8(c, d, n)
    kq = max(h)
    de = r"Trong khai triển nhị thức Newton của $\left(%sx + %d\right)^{%d}$, hệ số lớn nhất bằng bao nhiêu?" % ("" if d == 1 else d, c, n)
    giai = (r"Các hệ số của khai triển, theo luỹ thừa tăng dần của $x$, lần lượt là $%s$." % "$; $".join("%d" % v for v in h)
            + XD8 + r"Hệ số lớn nhất là $%d$." % kq)
    con = sorted(set(h) - {kq}, reverse=True)
    return de, kq, [(con[0], 8), (max(_C8(n, t) for t in range(n + 1)), 1), (max(c, d) ** n, 1), con[1]], giai


THU8_KIEU = [_kieu_so_hang_thu, _kieu_so_sanh_he_so, _kieu_he_so_lon_nhat]


def L10_C8_B25_VD141_MC_A_03(socau, dang=1):
    """Hệ số của số hạng thứ k, so sánh hai hệ số, hệ số lớn nhất trong khai triển; ba kiểu bài THU8_KIEU.

    CLAUDE THEM 01/01/2027 - đối chiếu SGK 8.26, SBT 8.14, co Lan duyet bang dang.
    """
    return _cau8(socau, THU8_KIEU, dang)


def L10_C8_B25_VD141_SA_A_03(socau):
    """Trả lời ngắn, cùng ba kiểu bài THU8_KIEU với VD141_MC_A_03.

    CLAUDE THEM 01/01/2027 - co Lan duyet bang dang.
    """
    return _cau8(socau, THU8_KIEU, 2)


# ---------- Tự luận hai đơn vị kiến thức: VD130 và VD138 ----------
TL8_LOP = [
    (r"Đội tuyển học sinh giỏi của trường có $%d$ học sinh nam và $%d$ học sinh nữ.", r"học sinh nam", r"học sinh nữ", r"học sinh", r"cùng giới tính"),
    (r"Một cửa hàng có $%d$ chậu hoa lan và $%d$ chậu hoa cúc, các chậu đôi một khác nhau.", r"chậu hoa lan", r"chậu hoa cúc", r"chậu hoa", r"cùng loại hoa"),
    (r"Một kho đề có $%d$ câu hỏi về đại số và $%d$ câu hỏi về hình học, các câu đôi một khác nhau.", r"câu đại số", r"câu hình học", r"câu hỏi", r"cùng một phần kiến thức"),
]


def L10_C8_VD130_VD138_TL_A_01(socau, dong=1):
    """Tự luận hai đơn vị: a) quy tắc cộng, quy tắc nhân (chọn hai phần tử cùng loại, khác loại); b) tổ hợp có điều kiện.

    CLAUDE THEM 01/01/2027 - co Lan duyet bang dang.
    """
    xoay, da_co, cauTN = _xoay8(len(TL8_LOP)), set(), ""
    while len(da_co) < socau:
        mau, x, y, ten, cung = TL8_LOP[next(xoay)]
        a, b = random.sample(range(5, 11), 2)
        debai = mau % (a, b)
        if debai in da_co:
            continue
        da_co.add(debai)
        if random.random() < 0.5:
            v = a * b
            y1 = (r"Dùng quy tắc nhân, tính số cách chọn $2$ %s gồm $1$ %s và $1$ %s." % (ten, x, y), "%d" % v,
                  r"Chọn $1$ %s có $%d$ cách, chọn $1$ %s có $%d$ cách." % (x, a, y, b) + XD8 + r"Theo quy tắc nhân, số cách chọn là $%d\cdot %d = %d$." % (a, b, v))
        else:
            p, q = a * (a - 1), b * (b - 1)
            v = p + q
            y1 = (r"Chọn lần lượt $2$ %s %s (có kể thứ tự chọn). Dùng quy tắc cộng và quy tắc nhân, tính số cách chọn." % (ten, cung), "%d" % v,
                  r"$\bullet$ Cả hai lần đều chọn %s: $%d\cdot %d = %d$ cách." % (x, a, a - 1, p)
                  + XD8 + r"$\bullet$ Cả hai lần đều chọn %s: $%d\cdot %d = %d$ cách." % (y, b, b - 1, q)
                  + XD8 + r"Theo quy tắc cộng, số cách chọn là $%d + %d = %d$." % (p, q, v))
        if random.random() < 0.5:
            s2, s3 = _C8(b, 2) * _C8(a, 1), _C8(b, 3)
            w = s2 + s3
            y2 = (r"Chọn cùng lúc $3$ %s. Hỏi có bao nhiêu cách chọn được ít nhất $2$ %s?" % (ten, y), "%d" % w,
                  r"$\bullet$ Có $2$ %s và $1$ %s: $C_{%d}^{2}\cdot %d = %d$ cách." % (y, x, b, a, s2)
                  + XD8 + r"$\bullet$ Có $3$ %s: $C_{%d}^{3} = %d$ cách." % (y, b, s3)
                  + XD8 + r"Vậy số cách chọn là $%d + %d = %d$." % (s2, s3, w))
        else:
            t, u, z = _C8(a + b, 4), _C8(a, 4), _C8(b, 4)
            w = t - u - z
            y2 = (r"Chọn cùng lúc $4$ %s. Hỏi có bao nhiêu cách chọn có đủ cả hai loại?" % ten, "%d" % w,
                  r"Chọn $4$ %s bất kì: $C_{%d}^{4} = %d$ cách." % (ten, a + b, t)
                  + XD8 + r"Chỉ có %s: $C_{%d}^{4} = %d$ cách; chỉ có %s: $C_{%d}^{4} = %d$ cách." % (x, a, u, y, b, z)
                  + XD8 + r"Vậy số cách chọn là $%d - %d - %d = %d$." % (t, u, z, w))
        cauTN += TL_answer_text(debai, [y1, y2], 0, 0, dong)
    return cauTN


def L10_C8_VD130_VD138_TL_A_02(socau, dong=1):
    """Tự luận hai đơn vị: a) lập số có điều kiện bằng quy tắc nhân, quy tắc cộng; b) lập số dùng chỉnh hợp, tổ hợp.

    CLAUDE THEM 01/01/2027 - co Lan duyet bang dang.
    """
    da_co, cauTN = set(), ""
    while len(da_co) < socau:
        tap = [0] + sorted(random.sample(range(1, 10), random.randint(4, 6)))
        ch, le = [x for x in tap if x % 2 == 0 and x], [x for x in tap if x % 2]
        debai = r"Cho tập hợp $X = \{%s\}$." % "; ".join("%d" % x for x in tap)
        if debai in da_co or not ch or not le:
            continue
        da_co.add(debai)
        m = len(tap)                                            # kể cả chữ số 0
        if random.random() < 0.5:
            p, q = (m - 1) * (m - 2), len(ch) * (m - 2) ** 2
            v = p + q
            y1 = (r"Từ các chữ số thuộc $X$, lập được bao nhiêu số tự nhiên chẵn có ba chữ số đôi một khác nhau?", "%d" % v,
                  r"$\bullet$ Chữ số hàng đơn vị là $0$: hàng trăm có $%d$ cách, hàng chục có $%d$ cách, được $%d\cdot %d = %d$ số." % (m - 1, m - 2, m - 1, m - 2, p)
                  + XD8 + r"$\bullet$ Chữ số hàng đơn vị chẵn và khác $0$: có $%d$ cách; hàng trăm khác $0$ và khác chữ số hàng đơn vị: $%d$ cách; hàng chục: $%d$ cách, được $%d\cdot %d\cdot %d = %d$ số."
                  % (len(ch), m - 2, m - 2, len(ch), m - 2, m - 2, q)
                  + XD8 + r"Theo quy tắc cộng, có $%d + %d = %d$ số." % (p, q, v))
        else:
            v = len(le) * (m - 2) ** 2
            y1 = (r"Từ các chữ số thuộc $X$, lập được bao nhiêu số tự nhiên lẻ có ba chữ số đôi một khác nhau?", "%d" % v,
                  r"Chữ số hàng đơn vị là chữ số lẻ: $%d$ cách." % len(le)
                  + XD8 + r"Chữ số hàng trăm khác $0$ và khác chữ số hàng đơn vị: $%d$ cách. Chữ số hàng chục khác hai chữ số đã chọn: $%d$ cách." % (m - 2, m - 2)
                  + XD8 + r"Theo quy tắc nhân, có $%d\cdot %d\cdot %d = %d$ số." % (len(le), m - 2, m - 2, v))
        if random.random() < 0.5:
            w = _C8(m - 1, 3)
            y2 = (r"Từ các chữ số thuộc $X$, lập được bao nhiêu số tự nhiên có ba chữ số mà các chữ số tăng dần từ trái sang phải?", "%d" % w,
                  r"Chữ số đầu tiên khác $0$ và các chữ số tăng dần nên không có chữ số $0$."
                  + XD8 + r"Mỗi cách chọn $3$ trong $%d$ chữ số khác $0$ chỉ cho đúng một số thoả mãn." % (m - 1)
                  + XD8 + r"Vậy có $C_{%d}^{3} = %d$ số." % (m - 1, w))
        else:
            t, u = _A8(m, 4), _A8(m - 1, 3)
            w = t - u
            y2 = (r"Từ các chữ số thuộc $X$, lập được bao nhiêu số tự nhiên có bốn chữ số đôi một khác nhau?", "%d" % w,
                  r"Số cách xếp $4$ trong $%d$ chữ số thành một dãy là $A_{%d}^{4} = %d$." % (m, m, t)
                  + XD8 + r"Các dãy có chữ số $0$ đứng đầu: xếp $3$ trong $%d$ chữ số khác $0$ vào ba vị trí sau, có $A_{%d}^{3} = %d$ dãy." % (m - 1, m - 1, u)
                  + XD8 + r"Vậy có $%d - %d = %d$ số." % (t, u, w))
        cauTN += TL_answer_text(debai, [y1, y2], 0, 0, dong)
    return cauTN


# ---------- Câu Đúng/Sai: lập số tự nhiên từ các chữ số 1; 2; ...; n ----------
def L10_C8_TF_C_01(socau, socot=1):
    """Đúng/Sai - lập số tự nhiên từ các chữ số 1; 2; ...; n. Mỗi ý ít nhất 4 phát biểu đúng, 4 phát biểu sai, mức độ tăng dần.

    CLAUDE THEM 01/01/2027 - co Lan duyet bang dang.
    """
    C, A = _C8, _A8
    da_co, cauTF = set(), ""
    while len(da_co) < socau:
        n = random.randint(5, 9)
        debai = mot_cach8(r"Cho tập hợp $X = \{1; 2; \ldots; %d\}$. Xét các số tự nhiên lập được từ các chữ số thuộc $X$. || "
                          r"Từ các chữ số $1$; $2$; $\ldots$; $%d$, người ta lập các số tự nhiên. || "
                          r"Bạn Hà lập các số tự nhiên, mỗi chữ số đều lấy từ tập hợp $X = \{1; 2; \ldots; %d\}$.") % n
        if debai in da_co and len(da_co) < 15:
            continue
        ch, le = n // 2, n - n // 2
        ba = A(n, 3)
        c3 = 6 * sum(1 for t in itertools.combinations(range(1, n + 1), 3) if sum(t) % 3 == 0)
        bo3, tat3 = c3 // 6, n ** 3
        k = random.choice([x for x in range(1, n + 1) if x != 5])
        try:
            ds_abcd = [
                _y8([
                    (r"Số các số có $%d$ chữ số đôi một khác nhau là $%%s$" % n, "%d!" % n, [("%d^{2}" % n, 2), (r"%d^{%d}" % (n, n), 2)],
                     r"Mỗi số là một cách sắp thứ tự cả $%d$ chữ số nên có $%d!$ số." % (n, n), "L10_C8_B24_NB131"),
                    (r"Số các số có ba chữ số đôi một khác nhau là $%s$", "A_{%d}^{3}" % n, [("C_{%d}^{3}" % n, 1), ("3!", 2)],
                     r"Mỗi số là một cách chọn $3$ trong $%d$ chữ số và có kể thứ tự nên có $A_{%d}^{3}$ số." % (n, n), "L10_C8_B24_NB132"),
                    (r"Số các số có hai chữ số khác nhau là $%s$", "A_{%d}^{2}" % n, [("C_{%d}^{2}" % n, 1), ("2!", 2)],
                     r"Mỗi số là một cách chọn $2$ trong $%d$ chữ số và có kể thứ tự nên có $A_{%d}^{2}$ số." % (n, n), "L10_C8_B24_NB132"),
                    (r"Số các tập con gồm $3$ chữ số của tập hợp các chữ số đã cho là $%s$", "C_{%d}^{3}" % n, [("A_{%d}^{3}" % n, 1), ("3!", 2)],
                     r"Tập con không kể thứ tự nên số tập con gồm $3$ phần tử là $C_{%d}^{3}$." % n, "L10_C8_B24_NB133"),
                    (r"Số các số có ba chữ số (các chữ số có thể giống nhau) là $%s$", "%d^{3}" % n, [(r"3\cdot %d" % n, 1), (r"3^{%d}" % n, 1)],
                     r"Mỗi chữ số có $%d$ cách chọn nên theo quy tắc nhân có $%d^{3}$ số." % (n, n), "L10_C8_B23_NB126"),
                ]),
                _y8([
                    (r"Có $%s$ số có ba chữ số đôi một khác nhau", ba, [(C(n, 3), 1), (tat3, 3)], r"Số các số là $A_{%d}^{3} = %d\cdot %d\cdot %d = %d$." % (n, n, n - 1, n - 2, ba), "L10_C8_B24_TH138"),
                    (r"Có $%s$ số có hai chữ số khác nhau", A(n, 2), [(C(n, 2), 1), (n * n, 3)], r"Số các số là $A_{%d}^{2} = %d\cdot %d = %d$." % (n, n, n - 1, A(n, 2)), "L10_C8_B24_TH138"),
                    (r"Có $%s$ số có ba chữ số (các chữ số có thể giống nhau)", tat3, [(ba, 8), (3 * n, 4)], r"Theo quy tắc nhân có $%d^{3} = %d$ số." % (n, tat3), "L10_C8_B24_TH138"),
                    (r"Có $%s$ cách chọn ra $3$ chữ số khác nhau (không kể thứ tự) từ các chữ số đã cho", C(n, 3), [(ba, 2), (3 * n, 4)], r"Số cách chọn là $C_{%d}^{3} = %d$." % (n, C(n, 3)), "L10_C8_B24_TH138"),
                ]),
                _y8([
                    (r"Có $%s$ số chẵn có ba chữ số đôi một khác nhau", ch * A(n - 1, 2), [(ch * n * n, 3), (ba, 8), (ch + A(n - 1, 2), 7)],
                     r"Chữ số hàng đơn vị chẵn: $%d$ cách; hai chữ số còn lại: $A_{%d}^{2} = %d$ cách. Có $%d\cdot %d = %d$ số." % (ch, n - 1, A(n - 1, 2), ch, A(n - 1, 2), ch * A(n - 1, 2)), "L10_C8_B24_VD138"),
                    (r"Có $%s$ số lẻ có ba chữ số đôi một khác nhau", le * A(n - 1, 2), [(le * n * n, 3), (ba, 8), (le + A(n - 1, 2), 7)],
                     r"Chữ số hàng đơn vị lẻ: $%d$ cách; hai chữ số còn lại: $A_{%d}^{2} = %d$ cách. Có $%d\cdot %d = %d$ số." % (le, n - 1, A(n - 1, 2), le, A(n - 1, 2), le * A(n - 1, 2)), "L10_C8_B24_VD138"),
                    (r"Có $%s$ số chia hết cho $5$ và có ba chữ số đôi một khác nhau", A(n - 1, 2), [(C(n - 1, 2), 1), (n * n, 3), (2 * A(n - 1, 2), 9)],
                     r"Chữ số hàng đơn vị phải là $5$; hai chữ số còn lại: $A_{%d}^{2} = %d$ cách." % (n - 1, A(n - 1, 2)), "L10_C8_B24_VD138"),
                    (r"Có $%%s$ số có ba chữ số đôi một khác nhau và có mặt chữ số $%d$" % k, 3 * A(n - 1, 2), [(A(n - 1, 2), 9), (3 * C(n - 1, 2), 1), (ba, 8)],
                     r"Chữ số $%d$ có $3$ cách chọn vị trí; hai vị trí còn lại: $A_{%d}^{2} = %d$ cách. Có $3\cdot %d = %d$ số." % (k, n - 1, A(n - 1, 2), A(n - 1, 2), 3 * A(n - 1, 2)), "L10_C8_B24_VD138"),
                ]),
                _y8([
                    (r"Có $%s$ số có ba chữ số mà trong đó có ít nhất hai chữ số giống nhau", tat3 - ba, [(ba, 11), (3 * n * (n - 1), 9), (tat3, 8)],
                     r"Lấy tất cả $%d^{3} = %d$ số có ba chữ số trừ đi $A_{%d}^{3} = %d$ số có các chữ số đôi một khác nhau, còn $%d$ số." % (n, tat3, n, ba, tat3 - ba), "L10_C8_B24_VDC138"),
                    (r"Có $%s$ số có ba chữ số đôi một khác nhau và chia hết cho $3$", c3, [(bo3, 21), (ba, 8), (ba - c3, 11)],
                     r"Có $%d$ bộ ba chữ số khác nhau có tổng chia hết cho $3$, mỗi bộ cho $3! = 6$ số nên có $%d\cdot 6 = %d$ số." % (bo3, bo3, c3), "L10_C8_B24_VDC138"),
                    (r"Có $%s$ số có ba chữ số mà các chữ số tăng dần từ trái sang phải", C(n, 3), [(ba, 2), (tat3, 3), (6 * C(n, 3) // 2, 9)],
                     r"Mỗi cách chọn $3$ chữ số chỉ có đúng một cách xếp tăng dần nên có $C_{%d}^{3} = %d$ số." % (n, C(n, 3)), "L10_C8_B24_VDC138"),
                    (r"Có $%%s$ số có $%d$ chữ số đôi một khác nhau mà hai chữ số $1$ và $2$ đứng cạnh nhau" % n, 2 * _hv(n - 1), [(_hv(n - 1), 5), (_hv(n), 8), (2 * _hv(n - 2), 24)],
                     r"Coi hai chữ số $1$ và $2$ là một khối, xếp $%d$ đối tượng có $%d!$ cách, trong khối có $2$ cách nên có $2\cdot %d! = %d$ số." % (n - 1, n - 1, n - 1, 2 * _hv(n - 1)), "L10_C8_B24_VDC138"),
                ]),
            ]
        except _Lai8:
            continue
        da_co.add(debai if debai not in da_co else debai + str(len(da_co)))
        cauTF += TF_baitoan_du(debai, ds_abcd, 0, 0, socot)
    return cauTF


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


# ----- CLAUDE 29/12/2026 (co Lan): doi cau dan ngau nhien ngay trong ID, xem cach_hoi_chung.py -----
from cach_hoi_chung import ap_dung_chung

ap_dung_chung(globals(), r"^L10_C8_.*_\d\d$")
