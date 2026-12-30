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
import math
import random

from num2words import num2words
from sympy import Symbol, expand, latex

from math_type import *
from sa_bon_ki_tu import sa_bon_ki_tu  # trả lời ngắn: đáp số tối đa 4 kí tự (cô Lan 28/10/2026)
from DefChung import calculate_coefficient, calculate_permutations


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
