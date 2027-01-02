# ==========================================
# CHƯƠNG 9 (lớp 10): TÍNH XÁC SUẤT THEO ĐỊNH NGHĨA CỔ ĐIỂN
#   Bài 26. Biến cố và định nghĩa cổ điển của xác suất
#   Bài 27. Thực hành tính xác suất theo định nghĩa cổ điển
#
# Nguồn: tệp LopXChuong9.py của cô Lan, chuyển sang chuẩn ngân hàng
# (đổi tên hàm theo ID, bỏ lệnh gọi ở mức mô-đun, vá ký tự thoát).
# Nội dung toán và lời giải giữ NGUYÊN như cô viết.
# ==========================================
import math
import re
import random
import numpy.random as np
from sympy import *

from num2words import num2words   # viet so bang chu tieng Viet

from math_type import *
from DefChung import calculate_coefficient, calculate_permutations
import DefChung as dc



# ---- Gieo dong xu n lan, tat ca cung mot mat (thi nghiem lap) ----
# (tên cũ của cô: K10_9_TN_1_H)
# ---------------------------------------------------------------------
# KHUNG CHUNG NHIỀU TÌNH HUỐNG (CLAUDE 29/12/2026, cô Lan cho tự nghĩ thêm; cô duyệt lại).
# Mỗi kiểu bài là một hàm không tham số trả về (đề, số kết quả thuận lợi, số kết quả có thể, các xác suất nhiễu, lời giải).
# Trắc nghiệm viết đáp số bằng phân số; trả lời ngắn (và khi mẫu số quá lớn) viết số thập phân, đề ghi rõ cách làm tròn.
# ---------------------------------------------------------------------
from fractions import Fraction as _Ps9

XD9 = "\\\\\n"


def _xoay9(n):
    """Dãy chỉ mục 0..n-1 xáo ngẫu nhiên, hết một vòng mới lặp lại."""
    while True:
        yield from random.sample(range(n), n)


def _tex9(x):
    x = _Ps9(x)
    return "%d" % x.numerator if x.denominator == 1 else r"\dfrac{%d}{%d}" % (x.numerator, x.denominator)


def _tp9(x, n=2):
    """Số thập phân làm tròn đến n chữ số (nửa làm tròn lên), dấu phẩy, bỏ số 0 thừa."""
    k = math.floor(_Ps9(x) * 10 ** n + _Ps9(1, 2))
    s = ("%d.%0*d" % (k // 10 ** n, n, k % 10 ** n)).rstrip("0").rstrip(".")
    return s.replace(".", ",")


def _ma9(dapso, nhieu, uu_tien=False):
    """MÃ LỖI (29/12/2026, bảng data/ma_loi/L10_C9.json, cô Lan duyệt lại). nhieu: giá trị hoặc cặp (giá trị, mã NN).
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


def _gan9(v, ma, khuon="$%s$"):
    """Chuỗi phương án nhiễu, kèm mã lỗi nếu có."""
    return loi(ma[v], khuon % v) if v in ma else khuon % v


def _xs9(socau, cac_kieu, dang):
    """Sinh socau câu tính xác suất, đề đôi một khác nhau. dang 1: trắc nghiệm; dang 2: trả lời ngắn."""
    xoay, da_co, cau, thu = _xoay9(len(cac_kieu)), set(), "", 0
    while len(da_co) < socau:
        thu += 1
        if thu > 400 * socau:
            raise CauHongError("Chuong 9: khong sinh du %d cau khac nhau" % socau)
        de, tu, mau, nhieu, giai = cac_kieu[next(xoay)]()
        p = _Ps9(tu, mau)
        if de in da_co or not 0 < p < 1 or ((dang == 2 or p.denominator > 2000) and not _Ps9(1, 20) <= p <= _Ps9(19, 20)):
            continue
        da_co.add(de)
        nhieu, ma = _ma9(p, [(_Ps9(x[0]), x[1]) if isinstance(x, tuple) else _Ps9(x) for x in nhieu])
        nhieu = [x for x in nhieu if 0 < x < 1]
        giai += XD9 + r"Vậy xác suất cần tìm là $\dfrac{%d}{%d}" % (tu, mau)
        if dang != 2 and p.denominator <= 2000:
            if p.denominator != mau:
                giai += " = " + _tex9(p)
            ds = nhieu + [_Ps9(tu + j, mau) for j in (1, -1, 2, -2, 3, -3) if 0 < tu + j < mau] + [_Ps9(j, 2 * mau) for j in range(1, min(2 * mau, 16))]
            ds = [x for i, x in enumerate(ds) if x != p and x not in ds[:i]][:3]
            cau += MC_SA_answer_text(de, "$%s$" % _tex9(p), [loi(ma[x], "$%s$" % _tex9(x)) if x in ma else "$%s$" % _tex9(x) for x in ds], giai + "$.", 0, 0, dang)
            continue
        dap = _tp9(p)
        if _Ps9(p) * 100 == int(p * 100):
            giai += " = %s$." % dap
            de += " " + r"Viết kết quả dưới dạng số thập phân."
        else:
            giai += r" \approx %s$." % dap
            de += " " + r"Viết kết quả dưới dạng số thập phân, làm tròn đến hàng phần trăm."
        ds, ma = _ma9(dap, [(_tp9(x), ma.get(x)) for x in nhieu + [p + _Ps9(j, 25) for j in (1, -1, 2, -2, 3, -3, 4, -4)] if _Ps9(1, 100) <= x < 1],
                      uu_tien=dang == 2)
        ds = ds[:3]
        cau += MC_SA_answer_text(de, "$%s$" % dap, [_gan9(x, ma) for x in ds], giai, 0, 0, dang)
    return cau


def _hai_xuc_xac():
    return [(a, b) for a in range(1, 7) for b in range(1, 7)]


def _liet_ke9(cap):
    return "; ".join("$(%d;%d)$" % c for c in cap)


LY_36 = r"Mỗi con xúc xắc có $6$ kết quả nên $n(\Omega) = 6\cdot 6 = 36$."


# ----- TH151: định nghĩa cổ điển, phép thử đơn giản -----
def _k_tong():
    s = random.randint(3, 11)
    cap = [c for c in _hai_xuc_xac() if sum(c) == s]
    de = (r"Gieo đồng thời hai con xúc xắc cân đối và đồng chất. Tính xác suất của biến cố $A$: ``Tổng số chấm xuất hiện trên hai con xúc xắc bằng $%d$''." % s)
    giai = LY_36 + XD9 + r"Các kết quả thuận lợi cho $A$ là: %s. Do đó $n(A) = %d$." % (_liet_ke9(cap), len(cap))
    return de, len(cap), 36, [_Ps9(len(cap) + 1, 36), (_Ps9(len(cap), 6), 2), (_Ps9(1, 11), 3), (_Ps9(len(cap), 12), 2)], giai


def _k_hieu():
    d = random.randint(0, 4)
    cap = [c for c in _hai_xuc_xac() if abs(c[0] - c[1]) == d]
    de = (r"Gieo đồng thời hai con xúc xắc cân đối và đồng chất. Tính xác suất của biến cố $A$: ``Số chấm xuất hiện trên hai con xúc xắc bằng nhau''." if d == 0 else
          r"Gieo đồng thời hai con xúc xắc cân đối và đồng chất. Tính xác suất của biến cố $A$: ``Số chấm xuất hiện trên hai con xúc xắc hơn kém nhau $%d$ đơn vị''." % d)
    giai = LY_36 + XD9 + r"Các kết quả thuận lợi cho $A$ là: %s. Do đó $n(A) = %d$." % (_liet_ke9(cap), len(cap))
    return de, len(cap), 36, [(_Ps9(6 - d, 36), 4), (_Ps9(1, 6), 3), (_Ps9(len(cap), 12), 2), _Ps9(len(cap) + 2, 36)], giai


def _k_the():
    n, k = random.choice([15, 20, 24, 25, 30, 40, 50]), random.randint(3, 9)
    m = n // k
    de = (r"Một hộp có $%d$ tấm thẻ cùng loại được đánh số từ $1$ đến $%d$. Rút ngẫu nhiên một tấm thẻ. Tính xác suất để số ghi trên thẻ chia hết cho $%d$." % (n, n, k))
    giai = (r"Rút một trong $%d$ tấm thẻ nên $n(\Omega) = %d$." % (n, n)
            + XD9 + r"Các số từ $1$ đến $%d$ chia hết cho $%d$ là các bội của $%d$: từ $%d$ đến $%d$, có $%d$ số." % (n, k, k, k, m * k, m))
    return de, m, n, [_Ps9(m + 1, n), (_Ps9(1, k), 5), (_Ps9(k, n), 5), (1 - _Ps9(m, n), 6)], giai


TH151_HAI_LOAI = [
    (r"Chọn ngẫu nhiên $2$ học sinh từ một tổ có $%d$ nam và $%d$ nữ. Tính xác suất để chọn được $1$ nam và $1$ nữ.",
     r"Chọn ngẫu nhiên $2$ học sinh từ một tổ có $%d$ nam và $%d$ nữ. Tính xác suất để hai học sinh được chọn cùng giới tính."),
    (r"Một hộp bút có $%d$ bút xanh và $%d$ bút đen. Lấy ngẫu nhiên cùng lúc $2$ chiếc bút. Tính xác suất để lấy được $1$ bút xanh và $1$ bút đen.",
     r"Một hộp bút có $%d$ bút xanh và $%d$ bút đen. Lấy ngẫu nhiên cùng lúc $2$ chiếc bút. Tính xác suất để hai chiếc bút lấy ra cùng màu."),
    (r"Trong tủ có $%d$ quyển sách Toán và $%d$ quyển sách Vật lí, các quyển sách đôi một khác nhau. Lấy ngẫu nhiên $2$ quyển. Tính xác suất để lấy được $1$ quyển Toán và $1$ quyển Vật lí.",
     r"Trong tủ có $%d$ quyển sách Toán và $%d$ quyển sách Vật lí, các quyển sách đôi một khác nhau. Lấy ngẫu nhiên $2$ quyển. Tính xác suất để hai quyển sách lấy ra cùng môn."),
]


def _k_hai_loai(mau):
    a, b = random.randint(3, 9), random.randint(3, 9)
    n, C = a + b, math.comb
    om = C(n, 2)
    ly = r"Chọn $2$ trong $%d$ phần tử, không kể thứ tự: $n(\Omega) = C_{%d}^{2} = %d$." % (n, n, om)
    if random.random() < 0.5:
        return (mau[0] % (a, b), a * b, om, [(_Ps9(a + b, om), 7), (_Ps9(a * b, n * n), 2), (1 - _Ps9(a * b, om), 6)],
                ly + XD9 + r"Theo quy tắc nhân, số kết quả thuận lợi là $%d\cdot %d = %d$." % (a, b, a * b))
    t = C(a, 2) + C(b, 2)
    return (mau[1] % (a, b), t, om, [(_Ps9(C(a, 2), om), 8), (_Ps9(C(b, 2), om), 8), (_Ps9(a * b, om), 6)],
            ly + XD9 + r"Số kết quả thuận lợi là $C_{%d}^{2} + C_{%d}^{2} = %d + %d = %d$." % (a, b, C(a, 2), C(b, 2), t))


def _k_so_hai_chu_so():
    k = random.choice([4, 5, 6, 7, 8, 9, 0])
    if k == 0:
        de = r"Chọn ngẫu nhiên một số tự nhiên có hai chữ số. Tính xác suất để số được chọn có hai chữ số giống nhau."
        t, ly = 9, r"Các số có hai chữ số giống nhau là $11; 22; \ldots; 99$, có $9$ số."
    else:
        de = r"Chọn ngẫu nhiên một số tự nhiên có hai chữ số. Tính xác suất để số được chọn chia hết cho $%d$." % k
        ds = [x for x in range(10, 100) if x % k == 0]
        t = len(ds)
        ly = r"Các số có hai chữ số chia hết cho $%d$ là $%d; %d; \ldots; %d$, có $(%d - %d) : %d + 1 = %d$ số." % (k, ds[0], ds[1], ds[-1], ds[-1], ds[0], k, t)
    return de, t, 90, [(_Ps9(t, 100), 2), _Ps9(t + 1, 90), _Ps9(t - 1, 90), (_Ps9(t, 99), 2)], r"Có $90$ số tự nhiên có hai chữ số nên $n(\Omega) = 90$." + XD9 + ly


def _k_bi_doi():
    """Bài gốc của cô Lan (K10_9_Ngan_3_VD): chọn bi, biến cố đối của "toàn một màu" / "có cả hai màu"."""
    r = random.randint(3, 4)
    a, b = random.randint(r, 9), random.randint(r, 9)
    n, C = a + b, math.comb
    om, cung = C(n, r), C(a, r) + C(b, r)
    MOT, HAI = r"chỉ có toàn bi đỏ hoặc toàn bi xanh", r"có cả bi đỏ và bi xanh"
    toan = random.random() < 0.5
    dk, doi, t = (MOT, HAI, om - cung) if toan else (HAI, MOT, cung)
    de = (r"Chọn ngẫu nhiên $%d$ viên bi từ một túi đựng $%d$ viên bi đỏ và $%d$ viên bi xanh đôi một khác nhau. Gọi $A$ là biến cố: ``Trong $%d$ viên bi %s''. Tính $P\left(\overline{A}\right)$."
          % (r, a, b, r, dk))
    giai = (r"Không gian mẫu có $n(\Omega) = C_{%d}^{%d} = %d$ phần tử. Biến cố $\overline{A}$ là: ``Trong $%d$ viên bi %s''." % (n, r, om, r, doi)
            + XD9 + r"Số cách chọn toàn bi đỏ hoặc toàn bi xanh là $C_{%d}^{%d} + C_{%d}^{%d} = %d$." % (a, r, b, r, cung))
    if toan:
        giai += XD9 + r"Do đó $n\left(\overline{A}\right) = %d - %d = %d$." % (om, cung, t)
    return de, t, om, [(_Ps9(om - t, om), 6), (_Ps9(C(a, r), om), 8 if not toan else None), (_Ps9(C(b, r), om), 8 if not toan else None)], giai


def _k_cau_da_hoc():
    n, r = random.randint(10, 20), 2
    m = random.randint(n // 2, n - 3)
    om, t = math.comb(n, r), math.comb(m, r)
    de = (r"Đề cương ôn tập có $%d$ câu hỏi, bạn Dũng đã học thuộc $%d$ câu. Khi kiểm tra, cô giáo chọn ngẫu nhiên $2$ câu trong đề cương. Tính xác suất để Dũng đã học thuộc cả hai câu được chọn." % (n, m))
    giai = (r"Chọn $2$ trong $%d$ câu: $n(\Omega) = C_{%d}^{2} = %d$." % (n, n, om)
            + XD9 + r"Chọn $2$ trong $%d$ câu đã học thuộc: $C_{%d}^{2} = %d$ kết quả thuận lợi." % (m, m, t))
    return de, t, om, [(_Ps9(m, n), 9), (_Ps9(m * m, n * n), 10), _Ps9(2, m)], giai


def _kieu_th151():
    return ([_k_tong, _k_hieu, _k_the, _k_so_hai_chu_so, _k_bi_doi, _k_cau_da_hoc] + [lambda m=m: _k_hai_loai(m) for m in TH151_HAI_LOAI])


# ----- TH152: biến cố đối -----
def _k_it_nhat_mot_mat():
    n, m = random.randint(2, 9), random.randint(1, 6)
    de = r"Gieo một con xúc xắc cân đối liên tiếp $%d$ lần. Tính xác suất để có ít nhất một lần xuất hiện mặt $%d$ chấm." % (n, m)
    a, b = 6 ** n, 5 ** n
    giai = (r"Không gian mẫu có $n(\Omega) = 6^{%d} = %d$ phần tử." % (n, a)
            + XD9 + r"Biến cố đối là: ``Không lần nào xuất hiện mặt $%d$ chấm'', có $5^{%d} = %d$ kết quả thuận lợi." % (m, n, b)
            + XD9 + r"Do đó số kết quả thuận lợi cho biến cố đã cho là $%d - %d = %d$." % (a, b, a - b))
    return de, a - b, a, [(_Ps9(b, a), 1), (_Ps9(1, 6), 2), _Ps9(5, 6), _Ps9(n, 6 * n + 6)], giai


def _k_it_nhat_mot_ngua():
    n, mat, kia = random.randint(3, 6), *random.choice([(r"ngửa", r"sấp"), (r"sấp", r"ngửa")])
    de = random.choice([r"Tung một đồng xu cân đối liên tiếp $%d$ lần. Tính xác suất để có ít nhất một lần xuất hiện mặt %s.",
                        r"Tung đồng thời $%d$ đồng xu cân đối. Tính xác suất để có ít nhất một đồng xu xuất hiện mặt %s."]) % (n, mat)
    giai = (r"Không gian mẫu có $n(\Omega) = 2^{%d} = %d$ phần tử." % (n, 2 ** n)
            + XD9 + r"Biến cố đối là: ``Tất cả đều là mặt %s'', có $1$ kết quả thuận lợi." % kia
            + XD9 + r"Do đó số kết quả thuận lợi cho biến cố đã cho là $%d - 1 = %d$." % (2 ** n, 2 ** n - 1))
    return de, 2 ** n - 1, 2 ** n, [(_Ps9(1, 2 ** n), 1), (_Ps9(1, 2), 2), (_Ps9(n, 2 ** n), 3), _Ps9(2 * n - 1, 2 * n)], giai


TH152_IT_NHAT = [
    (r"Một tổ có $%d$ học sinh nam và $%d$ học sinh nữ. Chọn ngẫu nhiên $%d$ học sinh đi trực nhật. Tính xác suất để có ít nhất một học sinh nữ được chọn.", r"Tất cả học sinh được chọn đều là nam"),
    (r"Một hộp có $%d$ sản phẩm tốt và $%d$ sản phẩm lỗi. Lấy ngẫu nhiên cùng lúc $%d$ sản phẩm để kiểm tra. Tính xác suất để lấy được ít nhất một sản phẩm lỗi.", r"Tất cả sản phẩm được lấy đều tốt"),
    (r"Một túi có $%d$ viên kẹo dừa và $%d$ viên kẹo cam. Lấy ngẫu nhiên cùng lúc $%d$ viên kẹo. Tính xác suất để lấy được ít nhất một viên kẹo cam.", r"Tất cả viên kẹo được lấy đều là kẹo dừa"),
]


def _k_it_nhat_loai_hai(mau):
    de, doi = mau
    a, b, r = random.randint(5, 10), random.randint(2, 6), random.choice([2, 3])
    n, C = a + b, math.comb
    om, bu = C(n, r), C(a, r)
    giai = (r"Không gian mẫu có $n(\Omega) = C_{%d}^{%d} = %d$ phần tử." % (n, r, om)
            + XD9 + r"Biến cố đối là: ``%s'', có $C_{%d}^{%d} = %d$ kết quả thuận lợi." % (doi, a, r, bu)
            + XD9 + r"Do đó số kết quả thuận lợi cho biến cố đã cho là $%d - %d = %d$." % (om, bu, om - bu))
    return de % (a, b, r), om - bu, om, [(_Ps9(bu, om), 1), (_Ps9(b, n), 2), (_Ps9(C(b, r), om), 4), (_Ps9(b * C(a, r - 1), om), 3)], giai


def _k_khong_chia_het():
    N, k = random.choice([20, 25, 40, 50, 30, 60]), random.randint(3, 9)
    m = N // k
    de = (r"Chọn ngẫu nhiên một số nguyên dương không vượt quá $%d$. Gọi $A$ là biến cố ``Số được chọn chia hết cho $%d$''. Tính xác suất của biến cố đối $\overline{A}$." % (N, k))
    giai = (r"Không gian mẫu gồm các số $1; 2; \ldots; %d$ nên $n(\Omega) = %d$." % (N, N)
            + XD9 + r"Các số chia hết cho $%d$ là $%d; \ldots; %d$, gồm $%d$ số, nên $n(A) = %d$." % (k, k, m * k, m, m)
            + XD9 + r"Do đó $n\left(\overline{A}\right) = %d - %d = %d$." % (N, m, N - m))
    return de, N - m, N, [(_Ps9(m, N), 1), _Ps9(N - m - 1, N), (_Ps9(k - 1, k), 5), _Ps9(N - k, N)], giai


def _k_hai_mat_doi():
    if random.random() < 0.4:
        de, doi, cap = (r"Gieo đồng thời hai con xúc xắc cân đối và đồng chất. Tính xác suất để số chấm xuất hiện trên hai con xúc xắc khác nhau.",
                        r"Hai con xúc xắc có số chấm bằng nhau", [c for c in _hai_xuc_xac() if c[0] == c[1]])
    else:
        t = random.randint(4, 6)
        de = r"Gieo đồng thời hai con xúc xắc cân đối và đồng chất. Tính xác suất để tổng số chấm xuất hiện trên hai con xúc xắc không nhỏ hơn $%d$." % t
        doi, cap = r"Tổng số chấm nhỏ hơn $%d$" % t, [c for c in _hai_xuc_xac() if sum(c) < t]
    m = len(cap)
    giai = (LY_36 + XD9 + r"Biến cố đối là: ``%s'', có các kết quả thuận lợi: %s, gồm $%d$ kết quả." % (doi, _liet_ke9(cap), m)
            + XD9 + r"Do đó số kết quả thuận lợi cho biến cố đã cho là $36 - %d = %d$." % (m, 36 - m))
    return de, 36 - m, 36, [(_Ps9(m, 36), 1), _Ps9(35 - m, 36), (_Ps9(1, 2), 6)], giai


def _kieu_th152():
    return ([_k_it_nhat_mot_mat, _k_it_nhat_mot_ngua, _k_khong_chia_het, _k_hai_mat_doi] + [lambda m=m: _k_it_nhat_loai_hai(m) for m in TH152_IT_NHAT])


# ----- TH154: thí nghiệm lặp, sơ đồ hình cây -----
def _k_cung_mat():
    """Bài gốc của cô Lan (K10_9_TN_1_H): tất cả các mặt giống nhau."""
    n, mat = random.randint(3, 5), random.choice([r"sấp", r"ngửa"])
    de = random.choice([r"Gieo một đồng xu cân đối liên tiếp $%d$ lần. Gọi $E$ là biến cố: ``Tất cả các mặt xuất hiện đều là mặt %s''. Tính xác suất của biến cố $E$.",
                        r"Gieo đồng thời $%d$ đồng xu cân đối. Gọi $E$ là biến cố: ``Tất cả các mặt xuất hiện đều là mặt %s''. Tính xác suất của biến cố $E$."]) % (n, mat)
    giai = (r"Vẽ sơ đồ hình cây có $%d$ tầng, mỗi nhánh toả ra $2$ nhánh (sấp, ngửa) nên $n(\Omega) = 2^{%d} = %d$." % (n, n, 2 ** n)
            + XD9 + r"Chỉ có $1$ nhánh cho tất cả các mặt đều là mặt %s." % mat)
    return de, 1, 2 ** n, [(_Ps9(1, n), 1), (_Ps9(1, 2 * n), 1), (_Ps9(1, n * n), 1), (_Ps9(1, 2), 2)], giai


def _k_dung_j_ngua():
    n = random.choice([3, 4])
    j = random.randint(1, n - 1)
    t = math.comb(n, j)
    de = r"Tung một đồng xu cân đối liên tiếp $%d$ lần. Dùng sơ đồ hình cây, tính xác suất để mặt ngửa xuất hiện đúng $%d$ lần." % (n, j)
    ds = [x for x in ("".join(y) for y in _day_SN(n)) if x.count("N") == j]
    giai = (r"Sơ đồ hình cây có $%d$ tầng, mỗi nhánh toả ra $2$ nhánh $S$ (sấp), $N$ (ngửa) nên $n(\Omega) = 2^{%d} = %d$." % (n, n, 2 ** n)
            + XD9 + r"Các nhánh có đúng $%d$ chữ $N$ là: $%s$, gồm $%d$ kết quả." % (j, "$; $".join(ds), t))
    return de, t, 2 ** n, [(_Ps9(j, n), 3), (_Ps9(1, 2 ** n), 4), _Ps9(j, 2 ** n), (_Ps9(1, 2), 2)], giai


def _day_SN(n):
    return [[("S", "N")[(x >> (n - 1 - i)) & 1] for i in range(n)] for x in range(2 ** n)]


def _k_xuc_xac_hai_lan():
    s = random.randint(3, 11)
    cap = [c for c in _hai_xuc_xac() if sum(c) == s]
    de = r"Gieo một con xúc xắc cân đối hai lần liên tiếp. Tính xác suất để tổng số chấm trong hai lần gieo bằng $%d$." % s
    giai = (r"Sơ đồ hình cây có hai tầng, mỗi nhánh toả ra $6$ nhánh nên $n(\Omega) = 6\cdot 6 = 36$."
            + XD9 + r"Các nhánh cho tổng bằng $%d$ là: %s, gồm $%d$ kết quả." % (s, _liet_ke9(cap), len(cap)))
    return de, len(cap), 36, [(_Ps9(len(cap), 12), 1), (_Ps9(1, 11), 5), _Ps9(1, 6), _Ps9(len(cap) + 1, 36)], giai


def _k_bi_hoan_lai():
    a, b = random.sample(range(2, 8), 2)
    n = a + b
    kieu = random.randint(0, 1)
    de = (r"Một hộp có $%d$ viên bi đỏ và $%d$ viên bi vàng cùng kích thước. Lấy ngẫu nhiên một viên bi, ghi lại màu rồi trả lại hộp, sau đó lại lấy ngẫu nhiên một viên bi. " % (a, b)
          + (r"Tính xác suất để cả hai lần đều lấy được bi đỏ." if kieu == 0 else r"Tính xác suất để hai lần lấy được hai viên bi khác màu."))
    ly = r"Vì viên bi được trả lại nên lần nào cũng có $%d$ kết quả, $n(\Omega) = %d\cdot %d = %d$." % (n, n, n, n * n)
    if kieu == 0:
        return de, a * a, n * n, [(_Ps9(a, n), 2), (_Ps9(a * (a - 1), n * (n - 1)), 6), (_Ps9(2 * a, n * n), 7)], ly + XD9 + r"Lần nào cũng có $%d$ kết quả lấy được bi đỏ nên có $%d\cdot %d = %d$ kết quả thuận lợi." % (a, a, a, a * a)
    return (de, 2 * a * b, n * n, [(_Ps9(a * b, n * n), 4), (_Ps9(2 * a * b, n * (n - 1)), 6), (_Ps9(a * a + b * b, n * n), 8)],
            ly + XD9 + r"Đỏ rồi vàng có $%d\cdot %d = %d$ kết quả, vàng rồi đỏ cũng có $%d$ kết quả, tổng cộng $%d$ kết quả thuận lợi." % (a, b, a * b, a * b, 2 * a * b))


def _k_kim_quay():
    n = random.choice([5, 6, 8, 10])
    m = random.randint(1, n - 2)
    de = (r"Một đĩa tròn được chia thành $%d$ phần bằng nhau, trong đó có $%d$ phần sơn đỏ. Quay mũi tên gắn ở tâm đĩa hai lần, lần nào mũi tên cũng dừng ở một phần bất kì với khả năng như nhau. Tính xác suất để mũi tên dừng ở phần sơn đỏ đúng một lần." % (n, m))
    giai = (r"Mỗi lần quay có $%d$ kết quả nên $n(\Omega) = %d\cdot %d = %d$." % (n, n, n, n * n)
            + XD9 + r"Chỉ lần thứ nhất dừng ở phần sơn đỏ: $%d\cdot %d = %d$ kết quả; chỉ lần thứ hai: cũng có $%d$ kết quả. Tổng cộng có $%d$ kết quả thuận lợi."
            % (m, n - m, m * (n - m), m * (n - m), 2 * m * (n - m)))
    return de, 2 * m * (n - m), n * n, [(_Ps9(m * (n - m), n * n), 4), (_Ps9(m, n), 2), _Ps9(m * m, n * n)], giai


def _k_doan_trac_nghiem():
    n = random.choice([2, 3])
    j = random.randint(0, n - 1)
    t = math.comb(n, j) * 3 ** (n - j)
    de = (r"Một bạn chọn ngẫu nhiên phương án trả lời cho $%d$ câu trắc nghiệm, mỗi câu có $4$ phương án và chỉ có một phương án đúng. " % n
          + (r"Tính xác suất để bạn đó trả lời sai tất cả các câu." if j == 0 else r"Tính xác suất để có đúng $%d$ câu được trả lời đúng." % j))
    giai = r"Sơ đồ hình cây có $%d$ tầng, mỗi nhánh toả ra $4$ nhánh nên $n(\Omega) = 4^{%d} = %d$." % (n, n, 4 ** n) + XD9
    giai += (r"Mỗi câu có $3$ phương án sai nên có $3^{%d} = %d$ kết quả thuận lợi." % (n, t) if j == 0 else
             r"Có $C_{%d}^{%d} = %d$ cách chọn $%d$ câu trả lời đúng, mỗi câu còn lại có $3$ phương án sai, nên có $%d\cdot 3^{%d} = %d$ kết quả thuận lợi." % (n, j, math.comb(n, j), j, math.comb(n, j), n - j, t))
    return de, t, 4 ** n, [(_Ps9(3 ** (n - j), 4 ** n), 4 if j else None), (_Ps9(j, n), 3 if j else None), _Ps9(j, 4), _Ps9(1, 4 ** n), (1 - _Ps9(t, 4 ** n), 8)], giai


def _k_hai_mat_cho_truoc():
    """Bài gốc của cô Lan (K10_9_Ngan_4_VD): đúng một lần mặt m1 và đúng một lần mặt m2."""
    n = random.randint(3, 8)
    m1, m2 = random.sample(range(1, 7), 2)
    t = n * (n - 1) * 4 ** (n - 2)
    de = (r"Gieo một con xúc xắc cân đối liên tiếp $%d$ lần. Tính xác suất để mặt $%d$ chấm xuất hiện đúng một lần và mặt $%d$ chấm xuất hiện đúng một lần." % (n, m1, m2))
    giai = (r"Không gian mẫu có $n(\Omega) = 6^{%d} = %d$ phần tử." % (n, 6 ** n)
            + XD9 + r"Chọn lần xuất hiện mặt $%d$ chấm và lần xuất hiện mặt $%d$ chấm: $A_{%d}^{2} = %d$ cách; mỗi lần gieo còn lại có $4$ kết quả." % (m1, m2, n, n * (n - 1))
            + XD9 + r"Số kết quả thuận lợi là $%d\cdot 4^{%d} = %d$." % (n * (n - 1), n - 2, t))
    return de, t, 6 ** n, [(_Ps9(t, 2 * 6 ** n), 4), _Ps9(2, 6), (_Ps9(4 ** (n - 2), 6 ** n), 4), _Ps9(1, 36)], giai


def _kieu_th154():
    return [_k_cung_mat, _k_dung_j_ngua, _k_xuc_xac_hai_lan, _k_bi_hoan_lai, _k_kim_quay, _k_doan_trac_nghiem, _k_hai_mat_cho_truoc]


# ----- VD155 (vận dụng cao): bài toán thực tiễn dùng tổ hợp -----
def _k_tich_le():
    """Bài gốc của cô Lan (K10_9_TN_2_VD): lập số, chọn số, tích là số lẻ."""
    while True:
        ds = sorted(random.sample(range(1, 10), random.randint(5, 7)))
        le = len([x for x in ds if x % 2])
        if abs(2 * le - len(ds)) <= 1:
            break
    n, k, r = len(ds), random.choice([3, 4]), random.choice([2, 3])
    tat, sl = math.perm(n, k), le * math.perm(n - 1, k - 1)
    om, t = math.comb(tat, r), math.comb(sl, r)
    de = (r"Từ các chữ số $%s$, lập tất cả các số tự nhiên có $%d$ chữ số đôi một khác nhau. Chọn ngẫu nhiên $%d$ số trong các số lập được. Tính xác suất để tích của $%d$ số được chọn là một số lẻ."
          % ("$, $".join(str(x) for x in ds), k, r, r))
    giai = (r"Số các số lập được là $A_{%d}^{%d} = %d$, nên $n(\Omega) = C_{%d}^{%d} = %d$." % (n, k, tat, tat, r, om)
            + XD9 + r"Trong đó có $%d\cdot A_{%d}^{%d} = %d$ số lẻ (chữ số tận cùng là một trong $%d$ chữ số lẻ)." % (le, n - 1, k - 1, sl, le)
            + XD9 + r"Tích là số lẻ khi cả $%d$ số đều lẻ, có $C_{%d}^{%d} = %d$ kết quả thuận lợi." % (r, sl, r, t))
    return de, t, om, [(1 - _Ps9(t, om), 1), (_Ps9(le, n), 2), _Ps9(r * sl, r * tat + tat), _Ps9(1, 2 ** (r + 1))], giai


def _k_ngoi_canh():
    n = random.randint(6, 10)
    x, y = random.choice([(r"Hà", r"Minh"), (r"Lan", r"Tuấn"), (r"An", r"Bình")])
    kieu = random.randint(0, 1)
    de = (r"Xếp ngẫu nhiên $%d$ học sinh, trong đó có %s và %s, vào một hàng ghế gồm $%d$ ghế, mỗi người một ghế. " % (n, x, y, n)
          + (r"Tính xác suất để %s và %s ngồi cạnh nhau." if kieu == 0 else r"Tính xác suất để có đúng một người ngồi giữa %s và %s.") % (x, y))
    f = math.factorial
    cap = n - 1 if kieu == 0 else n - 2
    t = 2 * cap * f(n - 2)
    giai = (r"Mỗi cách xếp là một hoán vị nên $n(\Omega) = %d! = %d$." % (n, f(n))
            + XD9 + r"Số cách chọn hai ghế thoả mãn cho hai bạn là $%d$, đổi chỗ hai bạn có $2$ cách, xếp $%d$ học sinh còn lại có $%d!$ cách." % (cap, n - 2, n - 2)
            + XD9 + r"Số kết quả thuận lợi là $%d\cdot 2\cdot %d! = %d$." % (cap, n - 2, t))
    return de, t, f(n), [_Ps9(1, n), (_Ps9(cap, n * (n - 1)), 3), (1 - _Ps9(t, f(n)), 1), _Ps9(2, n - 1), _Ps9(2, n + 1)], giai


def _k_dat_yeu_cau():
    n, r = random.randint(10, 16), random.choice([3, 4])
    m = random.randint(n // 2, n - 3)
    can = r - 1
    C = math.comb
    t = C(m, can) * (n - m) + C(m, r)
    de = (r"Bộ đề vấn đáp có $%d$ câu hỏi, một thí sinh trả lời được $%d$ câu. Thí sinh bốc ngẫu nhiên $%d$ câu và đạt yêu cầu nếu trả lời được ít nhất $%d$ câu. Tính xác suất để thí sinh đó đạt yêu cầu." % (n, m, r, can))
    giai = (r"Không gian mẫu có $n(\Omega) = C_{%d}^{%d} = %d$ phần tử." % (n, r, C(n, r))
            + XD9 + r"Trả lời được đúng $%d$ câu: $C_{%d}^{%d}\cdot %d = %d$ kết quả. Trả lời được cả $%d$ câu: $C_{%d}^{%d} = %d$ kết quả."
            % (can, m, can, n - m, C(m, can) * (n - m), r, m, r, C(m, r))
            + XD9 + r"Số kết quả thuận lợi là $%d + %d = %d$." % (C(m, can) * (n - m), C(m, r), t))
    return de, t, C(n, r), [(_Ps9(C(m, can) * (n - m), C(n, r)), 4), (_Ps9(C(m, r), C(n, r)), 4), (1 - _Ps9(t, C(n, r)), 1), (_Ps9(m, n), 2)], giai


def _k_trung_ngay():
    k = random.choice([3, 4])
    n, mau = random.choice([
        (7, r"Có $%d$ bạn, mỗi bạn chọn ngẫu nhiên một ngày trong một tuần để đi tập bơi. Tính xác suất để có ít nhất hai bạn chọn cùng một ngày."),
        (5, r"Một toà nhà có $5$ tầng phía trên tầng trệt. Từ tầng trệt có $%d$ người vào thang máy, mỗi người ra ngẫu nhiên ở một trong $5$ tầng đó. Tính xác suất để có ít nhất hai người ra cùng một tầng."),
        (6, r"Có $%d$ khách hàng, mỗi người chọn ngẫu nhiên một trong $6$ quầy thanh toán của siêu thị. Tính xác suất để có ít nhất hai người chọn cùng một quầy.")])
    om, bu = n ** k, math.perm(n, k)
    giai = (r"Mỗi người có $%d$ cách chọn nên $n(\Omega) = %d^{%d} = %d$." % (n, n, k, om)
            + XD9 + r"Biến cố đối là các lựa chọn đôi một khác nhau, có $A_{%d}^{%d} = %d$ kết quả." % (n, k, bu)
            + XD9 + r"Số kết quả thuận lợi là $%d - %d = %d$." % (om, bu, om - bu))
    return mau % k, om - bu, om, [(_Ps9(bu, om), 1), _Ps9(1, n), _Ps9(math.comb(n, k), om), _Ps9(k, n)], giai


def _k_du_ba_khoi():
    a, b, c = [random.randint(3, 7) for _ in range(3)]
    n = a + b + c
    om, t = math.comb(n, 3), a * b * c
    de = (r"Đội tuyển của trường có $%d$ học sinh khối 10, $%d$ học sinh khối 11 và $%d$ học sinh khối 12. Chọn ngẫu nhiên $3$ học sinh đi dự trại hè. Tính xác suất để $3$ học sinh được chọn có đủ cả ba khối." % (a, b, c))
    giai = (r"Không gian mẫu có $n(\Omega) = C_{%d}^{3} = %d$ phần tử." % (n, om)
            + XD9 + r"Mỗi khối chọn một học sinh, theo quy tắc nhân có $%d\cdot %d\cdot %d = %d$ kết quả thuận lợi." % (a, b, c, t))
    return de, t, om, [(1 - _Ps9(t, om), 1), (_Ps9(n, om), 5), _Ps9(3, n), (_Ps9(1, 3), 6)], giai


def _k_cung_bang():
    n = random.randint(4, 8)
    de = (r"Chia ngẫu nhiên $%d$ đội bóng, trong đó có đúng hai đội của huyện nhà, thành hai bảng $A$ và $B$, mỗi bảng $%d$ đội. Tính xác suất để hai đội của huyện nhà nằm ở cùng một bảng." % (2 * n, n))
    om, t = math.comb(2 * n, n), 2 * math.comb(2 * n - 2, n - 2)
    giai = (r"Chọn $%d$ đội cho bảng $A$, các đội còn lại vào bảng $B$: $n(\Omega) = C_{%d}^{%d} = %d$." % (n, 2 * n, n, om)
            + XD9 + r"Hai đội của huyện nhà ở bảng $A$: chọn thêm $%d$ trong $%d$ đội còn lại, có $C_{%d}^{%d} = %d$ cách; ở bảng $B$ cũng có $%d$ cách." % (n - 2, 2 * n - 2, 2 * n - 2, n - 2, t // 2, t // 2)
            + XD9 + r"Số kết quả thuận lợi là $2\cdot %d = %d$." % (t // 2, t))
    return de, t, om, [(_Ps9(1, 2), 6), (_Ps9(t // 2, om), 4), (1 - _Ps9(t, om), 1), _Ps9(1, n)], giai


# ----- VD155_MC_B: lập số tự nhiên rồi tính xác suất -----
def _k_moi_so_khac_nhau():
    """Bài gốc của cô Lan (K10_9_TN_3_VD): các số được chọn đều có chữ số đôi một khác nhau."""
    ds = sorted(random.sample(range(1, 10), random.randint(5, 7)))
    n, k, r = len(ds), random.choice([3, 4]), random.choice([2, 3])
    tat, kh = n ** k, math.perm(n, k)
    om, t = math.comb(tat, r), math.comb(kh, r)
    de = (r"Từ các chữ số $%s$, lập tất cả các số tự nhiên có $%d$ chữ số (các chữ số có thể giống nhau). Chọn ngẫu nhiên $%d$ số trong các số lập được. Tính xác suất để số nào trong $%d$ số được chọn cũng có các chữ số đôi một khác nhau."
          % ("$, $".join(str(x) for x in ds), k, r, r))
    giai = (r"Số các số lập được là $%d^{%d} = %d$, nên $n(\Omega) = C_{%d}^{%d} = %d$." % (n, k, tat, tat, r, om)
            + XD9 + r"Trong đó có $A_{%d}^{%d} = %d$ số có các chữ số đôi một khác nhau." % (n, k, kh)
            + XD9 + r"Số kết quả thuận lợi là $C_{%d}^{%d} = %d$." % (kh, r, t))
    return de, t, om, [(_Ps9(kh, tat), 2), (1 - _Ps9(t, om), 1), _Ps9(1, n), _Ps9(r, n)], giai


def _k_lap_so_mot(dk):
    ds = sorted(random.sample(range(1, 10), random.randint(5, 7)))
    n, k = len(ds), random.choice([3, 4])
    om = math.perm(n, k)
    dau = r"Từ các chữ số $%s$, lập tất cả các số tự nhiên có $%d$ chữ số đôi một khác nhau. Chọn ngẫu nhiên một số trong các số lập được. " % ("$, $".join(str(x) for x in ds), k)
    ly = r"Không gian mẫu có $n(\Omega) = A_{%d}^{%d} = %d$ phần tử." % (n, k, om) + XD9
    if dk == "co_chu_so":
        d = random.choice(ds)
        t = k * math.perm(n - 1, k - 1)
        return (dau + r"Tính xác suất để số được chọn có mặt chữ số $%d$." % d, t, om, [_Ps9(1, n), (1 - _Ps9(t, om), 1), _Ps9(1, k)],
                ly + r"Chọn vị trí cho chữ số $%d$ có $%d$ cách, các vị trí còn lại có $A_{%d}^{%d} = %d$ cách, nên có $%d$ kết quả thuận lợi." % (d, k, n - 1, k - 1, t // k, t))
    if dk == "co_hai_chu_so":
        d, e = sorted(random.sample(ds, 2))
        t = k * (k - 1) * math.perm(n - 2, k - 2)
        return (dau + r"Tính xác suất để số được chọn có mặt cả hai chữ số $%d$ và $%d$." % (d, e), t, om, [(_Ps9(k * k, n * n), 7), _Ps9(2, n), (1 - _Ps9(t, om), 1)],
                ly + r"Xếp hai chữ số $%d$ và $%d$ vào $%d$ vị trí có $A_{%d}^{2} = %d$ cách, các vị trí còn lại có $A_{%d}^{%d} = %d$ cách, nên có $%d$ kết quả thuận lợi."
                % (d, e, k, k, k * (k - 1), n - 2, k - 2, math.perm(n - 2, k - 2), t))
    c = len([x for x in ds if x % 2 == 0])
    if c in (0, n):
        return dau, 1, 1, [], ""                                   # bộ chữ số không dùng được, khung tự chọn bộ khác
    if dk == "dau_cuoi":
        l = n - c
        t = c * (c - 1) * math.perm(n - 2, k - 2)
        return (dau + r"Tính xác suất để số được chọn có chữ số đầu tiên và chữ số cuối cùng đều là chữ số chẵn.", t, om, [(_Ps9(c * c, n * n), 7), (_Ps9(c, n), 2), _Ps9(l * (l - 1), n * (n - 1))],
                ly + r"Chọn hai chữ số chẵn cho vị trí đầu và vị trí cuối có $A_{%d}^{2} = %d$ cách, các vị trí ở giữa có $A_{%d}^{%d} = %d$ cách, nên có $%d$ kết quả thuận lợi."
                % (c, c * (c - 1), n - 2, k - 2, math.perm(n - 2, k - 2), t))
    t = om - math.perm(n - c, k)                                   # "có chữ số chẵn": dùng biến cố đối
    return (dau + r"Tính xác suất để số được chọn có ít nhất một chữ số chẵn.", t, om, [(1 - _Ps9(t, om), 1), (_Ps9(c, n), 2), _Ps9(k * c, k * n + 1)],
            ly + r"Biến cố đối là số được chọn gồm toàn chữ số lẻ, có $%d$ kết quả, nên có $%d - %d = %d$ kết quả thuận lợi." % (om - t, om, om - t, t))


# ----- VD155_SA_A: chọn ngẫu nhiên điểm có toạ độ nguyên -----
def _k_diem_nguyen(dk):
    """Bài gốc của cô Lan (K10_9_Ngan_1_VD) là điều kiện "chan": x và y đều chia hết cho 2."""
    a, c, d = random.randint(-5, -1), random.randint(2, 5), random.randint(2, 5)
    X, Y = list(range(a, c + 1)), list(range(0, d + 1))
    om = len(X) * len(Y)
    xc, yc = len([x for x in X if x % 2 == 0]), len([y for y in Y if y % 2 == 0])
    xl, yl = len(X) - xc, len(Y) - yc
    de = (r"Trong mặt phẳng toạ độ $Oxy$, cho hình chữ nhật $ABCD$ với $A(%d;0)$, $B(%d;%d)$, $C(%d;%d)$, $D(%d;0)$. Chọn ngẫu nhiên một điểm có toạ độ $(x;y)$, với $x$, $y$ là các số nguyên, nằm trong hình chữ nhật $ABCD$ (kể cả các điểm nằm trên cạnh). "
          % (a, a, d, c, d, c))
    ly = (r"Có $%d$ giá trị nguyên của $x$ từ $%d$ đến $%d$, có $%d$ giá trị nguyên của $y$ từ $0$ đến $%d$ nên $n(\Omega) = %d\cdot %d = %d$." % (len(X), a, c, len(Y), d, len(X), len(Y), om) + XD9)
    if dk == "chan":
        t = xc * yc
        return (de + r"Tính xác suất để $x$ và $y$ đều chia hết cho $2$.", t, om, [(_Ps9(1, 4), 6), (_Ps9(t, (len(X) - 1) * (len(Y) - 1)), 8), (_Ps9(xc, len(X)), 2)],
                ly + r"Có $%d$ giá trị chẵn của $x$ và $%d$ giá trị chẵn của $y$ nên có $%d\cdot %d = %d$ kết quả thuận lợi." % (xc, yc, xc, yc, t))
    if dk == "tong_chan":
        t = xc * yc + xl * yl
        return (de + r"Tính xác suất để $x + y$ là số chẵn.", t, om, [(_Ps9(xc * yc, om), 4), (1 - _Ps9(t, om), 1), (_Ps9(1, 2), 6)],
                ly + r"Tổng $x + y$ chẵn khi $x$, $y$ cùng chẵn ($%d\cdot %d = %d$ kết quả) hoặc cùng lẻ ($%d\cdot %d = %d$ kết quả), nên có $%d$ kết quả thuận lợi."
                % (xc, yc, xc * yc, xl, yl, xl * yl, t))
    if dk == "tren_canh":
        t = om - (len(X) - 2) * (len(Y) - 2)
        return (de + r"Tính xác suất để điểm được chọn nằm trên một cạnh của hình chữ nhật.", t, om, [(1 - _Ps9(t, om), 1), (_Ps9(4, om), 9), _Ps9(2 * (len(X) + len(Y)), om + 1)],
                ly + r"Số điểm nằm hẳn bên trong hình chữ nhật là $%d\cdot %d = %d$, nên số điểm nằm trên cạnh là $%d - %d = %d$."
                % (len(X) - 2, len(Y) - 2, om - t, om, om - t, t))
    t = len([1 for x in X for y in Y if x * y < 0])
    return (de + r"Tính xác suất để điểm được chọn có hoành độ và tung độ trái dấu.", t, om, [(_Ps9(-a, len(X)), 10), _Ps9(-a * len(Y), om), (_Ps9(c * d, om), 11)],
            ly + r"Vì $y \ge 0$ nên toạ độ trái dấu khi $x < 0$ ($%d$ giá trị) và $y > 0$ ($%d$ giá trị), có $%d\cdot %d = %d$ kết quả thuận lợi." % (-a, d, -a, d, t))


def L10_C9_B27_TH154_MC_A_01(socau, dang=1):
    """Xác suất trong thí nghiệm lặp (sơ đồ hình cây): bảy kiểu bài _kieu_th154, trong đó có bài gốc K10_9_TN_1_H của cô Lan.

    CLAUDE 29/12/2026 thêm kiểu bài - co Lan duyet lai.
    """
    return _xs9(socau, _kieu_th154(), dang)
# ###==== Cách dùng: socau=4, dang = 0 tự luận, dạng = 1 trắc nghiệm
# print(K10_9_TN_1_H(socau,dang))
# ##############################################


# ---- Lap so tu cac chu so, chon so, xac suat tich le ----
# (tên cũ của cô: K10_9_TN_2_VD)
def L10_C9_B27_VD155_MC_A_01(socau, dang=1):
    """Bài toán xác suất thực tiễn dùng tổ hợp (vận dụng cao): sáu kiểu bài, có bài gốc K10_9_TN_2_VD của cô Lan.

    CLAUDE 29/12/2026: sửa kí hiệu C_{60}^2 bị in thành C_6 0^2, thêm kiểu bài - co Lan duyet lai.
    """
    return _xs9(socau, [_k_tich_le, _k_ngoi_canh, _k_dat_yeu_cau, _k_trung_ngay, _k_du_ba_khoi, _k_cung_bang], dang)
# ###==== Cách dùng: socau=4
# print(K10_9_TN_1_H(socau,dang))
# ##############################################


# ---- Lap so tu nhien, chon so, xac suat ----
# (tên cũ của cô: K10_9_TN_3_VD)
def L10_C9_B27_VD155_MC_B_01(socau, dang=1):
    """Lập số tự nhiên từ các chữ số cho trước rồi tính xác suất: năm kiểu, có bài gốc K10_9_TN_3_VD của cô Lan.

    CLAUDE 29/12/2026 thêm kiểu bài - co Lan duyet lai.
    """
    return _xs9(socau, [_k_moi_so_khac_nhau] + [lambda d=d: _k_lap_so_mot(d) for d in ("co_chu_so", "co_hai_chu_so", "dau_cuoi", "co_chan")], dang)
# ###==== Cách dùng: socau=4
# print(K10_9_TN_1_H(socau,dang))
# ##############################################


# ---- Nhan biet quan he giua hai bien co (chon hai ban truc co do) ----
# (tên cũ của cô: K10_9_TN_4_B)
def L10_C9_B26_NB144_MC_A_01(socau, dang=1):
    """Nhận biết biến cố: quan hệ giữa hai biến cố (bài gốc K10_9_TN_4_B của cô Lan là mẫu đầu) và biến cố cho bằng tập hợp.

    CLAUDE 29/12/2026: thêm bốn bối cảnh và kiểu câu "tập hợp mô tả biến cố nào" - co Lan duyet lai.
    """
    HAI_BIEN_CO = [
        (r"Tổ 1 lớp 10C1A của trường THPT chuyên Hùng Vương có $%d$ bạn nam và $%d$ bạn nữ, cần chọn ngẫu nhiên hai bạn đi trực cờ đỏ trái buổi.",
         r"Hai bạn được chọn đều là nam", r"Hai bạn được chọn đều là nữ"),
        (r"Một hộp có $%d$ viên bi xanh và $%d$ viên bi đỏ. Lấy ngẫu nhiên cùng lúc hai viên bi.", r"Hai viên bi lấy ra đều màu xanh", r"Hai viên bi lấy ra đều màu đỏ"),
        (r"Trên kệ có $%d$ quyển sách Toán và $%d$ quyển sách Ngữ văn. Lấy ngẫu nhiên hai quyển sách.", r"Hai quyển sách lấy ra đều là sách Toán", r"Hai quyển sách lấy ra đều là sách Ngữ văn"),
        (r"Một đội tình nguyện có $%d$ thành viên khối 10 và $%d$ thành viên khối 11. Chọn ngẫu nhiên hai thành viên đi khảo sát.",
         r"Hai thành viên được chọn đều thuộc khối 10", r"Hai thành viên được chọn đều thuộc khối 11"),
        (r"Một túi có $%d$ viên kẹo dâu và $%d$ viên kẹo bạc hà. Lấy ngẫu nhiên cùng lúc hai viên kẹo.", r"Hai viên kẹo lấy ra đều là kẹo dâu", r"Hai viên kẹo lấy ra đều là kẹo bạc hà"),
    ]
    # biến cố khi gieo một con xúc xắc: (phát biểu, tập hợp)
    XUC_XAC = [(r"Số chấm xuất hiện là số chẵn", {2, 4, 6}), (r"Số chấm xuất hiện là số lẻ", {1, 3, 5}), (r"Số chấm xuất hiện lớn hơn $4$", {5, 6}),
               (r"Số chấm xuất hiện nhỏ hơn $3$", {1, 2}), (r"Số chấm xuất hiện chia hết cho $3$", {3, 6}), (r"Số chấm xuất hiện là số nguyên tố", {2, 3, 5}),
               (r"Số chấm xuất hiện là ước của $4$", {1, 2, 4}), (r"Số chấm xuất hiện không nhỏ hơn $4$", {4, 5, 6})]
    xoay, da_co, cauTN = _xoay9(8), set(), ""
    while len(da_co) < socau:
        i = next(xoay)
        if i < 5:
            mo, A, B = HAI_BIEN_CO[i]
            a, b = random.randint(3, 9), random.randint(3, 9)
            debai = (mo % (a, b) + r" Gọi $A$ là biến cố: ``%s'', $B$ là biến cố: ``%s''. Trong các khẳng định sau, khẳng định nào đúng?" % (A, B))
            dung, nhieu = r"$A \cap B = \varnothing$", [loi(1, r"$A = \Omega$"), loi(2, r"$A \cup B = \Omega$"), loi(3, r"$\overline{A} = B$")]
            giai = (r"$\bullet$ Hai biến cố $A$ và $B$ không thể cùng xảy ra nên $A \cap B = \varnothing$."
                    + XD9 + r"$\bullet$ Có thể chọn được hai phần tử khác loại, kết quả này không thuộc $A$ và cũng không thuộc $B$. Do đó $A \cup B \ne \Omega$, $A \ne \Omega$ và $B$ không phải là biến cố đối của $A$.")
        else:
            (dung, tap), *khac = random.sample(XUC_XAC, 4)
            debai = random.choice([
                r"Gieo một con xúc xắc cân đối. Tập hợp $E = \{%s\}$ gồm các kết quả thuận lợi cho biến cố nào sau đây?",
                r"Gieo một con xúc xắc cân đối và quan sát số chấm xuất hiện. Biến cố nào sau đây được mô tả bởi tập hợp $E = \{%s\}$?"]) % "; ".join(str(x) for x in sorted(tap))
            nhieu = [loi(4, r"``%s''" % x) for x, _ in khac]
            giai = (r"Trong các số $1; 2; 3; 4; 5; 6$, các kết quả thuận lợi cho biến cố ``%s'' là đúng các phần tử của tập hợp $E = \{%s\}$."
                    % (dung, "; ".join(str(x) for x in sorted(tap))))
            dung = r"``%s''" % dung
        if debai in da_co:
            continue
        da_co.add(debai)
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN
# ###==== Cách dùng: socau=4
# print(K10_9_TN_1_H(socau,dang))
# ##############################################


# ---- It nhat mot lan xuat hien mat m (bien co doi) ----
# (tên cũ của cô: K10_C9_B26_XacSuatBienCo_MC_VD)
# SUA 28/09/2026: ban goc goi np.random.randint(...) nhung o tep nay
# np CHINH LA numpy.random, nen np.random la ham random() - khong co
# .randint -> ham nem AttributeError, khong ra duoc cau nao. Doi thanh
# np.randint(...) cho dung.
def L10_C9_B27_TH152_MC_A_01(socau, dang=1):
    """Xác suất của biến cố đối: bảy kiểu bài _kieu_th152, có bài gốc K10_C9_B26_XacSuatBienCo_MC_VD của cô Lan.

    CLAUDE 29/12/2026: ghi rõ cách làm tròn, thêm kiểu bài - co Lan duyet lai.
    """
    return _xs9(socau, _kieu_th152(), dang)
# ###==== Cách dùng: socau=4 và socot=0

# ##############################################


# ---- Chon diem nguyen trong hinh, tinh xac suat ----
# (tên cũ của cô: K10_9_Ngan_1_VD)
def L10_C9_B27_VD155_SA_A_01(socau):
    """Chọn ngẫu nhiên điểm có toạ độ nguyên trong hình chữ nhật: bốn điều kiện, có bài gốc K10_9_Ngan_1_VD của cô Lan.

    CLAUDE 29/12/2026: ghi rõ cách làm tròn, thêm điều kiện - co Lan duyet lai.
    """
    return _xs9(socau, [lambda d=d: _k_diem_nguyen(d) for d in ("chan", "tong_chan", "tren_canh", "trai_dau")], 2)
# ###==== Cách dùng: socau=4 và socot=0
# print(K10_9_Ngan_1_VD(24))
# ##############################################


# ---- Chon bi tu tui bi do va bi xanh ----
# (tên cũ của cô: K10_9_Ngan_3_VD)
def L10_C9_B27_TH151_SA_A_01(socau):
    """Trả lời ngắn, cùng các kiểu bài với TH151_MC_A, trong đó có bài gốc K10_9_Ngan_3_VD của cô Lan.

    CLAUDE 29/12/2026: ghi rõ cách làm tròn, bỏ bộ số cho xác suất quá nhỏ, thêm kiểu bài - co Lan duyet lai.
    """
    return _xs9(socau, _kieu_th151(), 2)
# ###==== Cách dùng: socau=4 và socot=0
# print(K10_9_Ngan_3_VD(24))
# ##############################################


# ---- Gieo xuc xac, dung mot lan mat m1 va mot lan mat m2 ----
# (tên cũ của cô: K10_9_Ngan_4_VD)
def L10_C9_B27_TH154_SA_A_01(socau):
    """Trả lời ngắn, cùng các kiểu bài với TH154_MC_A, trong đó có bài gốc K10_9_Ngan_4_VD của cô Lan.

    CLAUDE 29/12/2026: sửa lời giải cũ (dùng nhầm A_6^2 thay cho A_n^2), ghi rõ cách làm tròn, thêm kiểu bài - co Lan duyet lai.
    """
    return _xs9(socau, _kieu_th154(), 2)
# ###==== Cách dùng: socau=4 và socot=0
# print(K10_9_Ngan_4_VD(24))
# ##############################################


# =====================================================================
# CÂU ĐÚNG/SAI CHƯƠNG 9 - VIẾT LẠI 28/10/2026 (cô Lan: "cần, bổ sung luôn cho tôi")
# ---------------------------------------------------------------------
# Bản cũ (cô nhập 28/09/2026 từ LopXChuong9.py) giữ nguyên bối cảnh nhưng: bốn ý chưa xếp bậc NB -> TH -> VD -> VDC,
# mỗi ý chỉ 1 phát biểu đúng + 1 sai (có ý chỉ có phát biểu đúng), vài lời giải chỉ ghi "Đúng." / "Sai.", và một
# lỗi mẫu số trong lời giải (bài lọ dung dịch). Bản cũ lưu ở data/luu_tru/L10_C9_luu_tru.py.
# Bản mới: cùng ID, cùng bối cảnh; mỗi ý >= 3 phát biểu đúng, >= 3 phát biểu sai (sai theo các lỗi khác nhau), lời
# giải đủ; xác suất tính bằng phân số chính xác (Fraction) theo định nghĩa cổ điển (Bài 26, 27 SGK KNTT 10).
# =====================================================================
from fractions import Fraction as _Fr9


def _tf9_ps(x):
    """Phân số tối giản dạng LaTeX (không có $)."""
    x = _Fr9(x)
    if x.denominator == 1:
        return "%d" % x.numerator
    return r"\dfrac{%d}{%d}" % (x.numerator, x.denominator)


def _tf9_C(n, k):
    return math.comb(n, k) if 0 <= k <= n else 0


class _Tf9Lai(Exception):
    """Bộ số này không tạo đủ phát biểu sai khác phát biểu đúng - chọn bộ số khác."""


def _tf9_y(dung, sai):
    """Một ý: dung/sai là danh sách (phát biểu, lời giải, mã năng lực) và (phát biểu, lời giải, (mã năng lực, mã lỗi)). Cần >= 4 mỗi loại, phát biểu không trùng nhau."""
    da, d2, s2 = set(), [], []
    for ds, ra in ((dung, d2), (sai, s2)):
        for p, g, m in ds:
            if p not in da:
                da.add(p)
                ra.append((p, g, m))
    if len(d2) < 4 or len(s2) < 4:                 # 29/12/2026: nâng từ 3 lên 4 (cô Lan muốn nhiều phát biểu hơn)
        raise _Tf9Lai()
    return ([(y_dung(m, r"{\True %s}" % p), "Đúng. " + g) for p, g, m in d2] +
            [(y_sai(*m, r"{%s}" % p), "Sai. " + g) for p, g, m in s2])


def _tf9_nhan(ds, muc, nhan):
    """Gắn đơn vị (phát biểu đúng) hoặc đơn vị + mã lỗi (phát biểu sai) cho từng phát biểu, theo thứ tự trong nhan.
    nhan: "145 147" hoặc "145.01 147.02 151.00"; muc: NB, TH, VD, VDC của ý."""
    nhan = nhan.split()
    if len(nhan) != len(ds):
        raise ValueError("_tf9_nhan: %d phat bieu, %d nhan" % (len(ds), len(nhan)))
    def dv(x):
        return "L10_C9_B%s_%s%s" % ("26" if int(x) <= 150 else "27", muc, x)
    return [(p, g, (dv(m[:3]), int(m[4:])) if "." in m else dv(m)) for (p, g), m in zip(ds, nhan)]


def _tf9_xs(mo_ta, dung, sai_ds, ly, mnl):
    """Phát biểu "Xác suất để <mo_ta> bằng X": một phát biểu đúng + các phát biểu sai có giá trị KHÁC giá trị đúng."""
    mau = r"Xác suất để %s bằng $%s$"
    d = [(mau % (mo_ta, _tf9_ps(dung)), ly, mnl)]
    gia_tri, ma = _ma9(_Fr9(dung), [(_Fr9(v[0]), v[1]) if isinstance(v, tuple) else _Fr9(v) for v in sai_ds])
    s = [(mau % (mo_ta, _tf9_ps(x)), ly, (mnl, ma.get(x, 0))) for x in gia_tri if 0 <= x <= 1]
    return d, s


def _tf9_gop(*cap):
    d, s = [], []
    for a, b in cap:
        d += a
        s += b
    return d, s


# ---- Gieo dong thoi hai con xuc xac ----
# (tên cũ của cô: K10_9_DS_1_VD)
def L10_C9_TF_A_01(socau, socot=1):
    """Đúng/Sai - gieo đồng thời hai con xúc xắc cân đối."""
    cau, da_co, lan = "", set(), 0
    while len(da_co) < socau:
        lan += 1
        if lan > 500:
            raise RuntimeError("L10_C9_TF_A_01: không sinh đủ %d câu khác nhau" % socau)
        k = random.choice([5, 6, 8, 9, 10])          # tổng cần xét
        m = random.randint(1, 6)                     # mặt chấm cần xét
        t = random.choice([4, 5, 6, 8, 9])           # tổng "nhỏ hơn t"
        if (k, m, t) in da_co:
            continue
        dem = {s: 6 - abs(s - 7) for s in range(2, 13)}
        try:
            debai = r"Gieo đồng thời hai con xúc xắc cân đối và đồng chất. Xét tính đúng sai của các khẳng định sau:"
            # a) NB - nhận biết khái niệm: biến cố không thể, chắc chắn, biến cố đối, tính chất của xác suất
            y_a = _tf9_y(
                _tf9_nhan([(r"Biến cố ``Tổng số chấm bằng $13$'' là biến cố không thể",
                  r"Tổng số chấm lớn nhất là $6 + 6 = 12$ nên biến cố không bao giờ xảy ra."),
                 (r"Biến cố ``Tổng số chấm không vượt quá $12$'' là biến cố chắc chắn",
                  r"Tổng số chấm luôn thuộc $\{2; 3; \ldots; 12\}$ nên biến cố luôn xảy ra."),
                 (r"Biến cố ``Tổng số chấm là số chẵn'' và biến cố ``Tổng số chấm là số lẻ'' là hai biến cố đối nhau",
                  r"Mỗi kết quả có tổng hoặc chẵn hoặc lẻ, không thể cả hai."),
                 (r"Với mọi biến cố $A$ của phép thử thì $0 \le P(A) \le 1$",
                  r"Đây là tính chất cơ bản của xác suất.")], "NB", "145 146 147 153"),
                _tf9_nhan([(r"Biến cố ``Tổng số chấm bằng $13$'' là biến cố chắc chắn",
                  r"Tổng số chấm lớn nhất là $12$ nên đây là biến cố không thể."),
                 (r"Biến cố ``Tổng số chấm lớn hơn $1$'' là biến cố không thể",
                  r"Tổng số chấm nhỏ nhất là $2 > 1$ nên đây là biến cố chắc chắn."),
                 (r"Biến cố ``Tổng số chấm bằng $7$'' và biến cố ``Tổng số chấm bằng $8$'' là hai biến cố đối nhau",
                  r"Hai biến cố này không cùng xảy ra nhưng có kết quả (ví dụ tổng bằng $2$) không thuộc biến cố "
                  r"nào, nên chúng không phải hai biến cố đối nhau."),
                 (r"Nếu $\overline{A}$ là biến cố đối của $A$ thì $P(\overline{A}) = P(A) - 1$",
                  r"Đúng phải là $P(\overline{A}) = 1 - P(A)$.")], "NB", "145.01 146.01 147.01 153.03"))
            # b) TH - một bước: đếm không gian mẫu, đếm kết quả thuận lợi đơn giản
            ly_om = r"Mỗi con có $6$ kết quả nên $n(\Omega) = 6\cdot 6 = 36$."
            y_b = _tf9_y(
                _tf9_nhan([(r"Không gian mẫu có $36$ phần tử", ly_om),
                 (r"Biến cố ``Hai mặt xuất hiện có số chấm bằng nhau'' có $6$ kết quả thuận lợi",
                  r"Các kết quả là $(1;1), (2;2), \ldots, (6;6)$."),
                 (r"Xác suất để con xúc xắc thứ nhất xuất hiện mặt $%d$ chấm bằng $\dfrac{1}{6}$" % m,
                  r"Có $6$ kết quả $(%d; j)$ với $j = 1, \ldots, 6$ nên xác suất bằng $\dfrac{6}{36} = \dfrac{1}{6}$." % m),
                 (r"Biến cố ``Cả hai con xúc xắc đều xuất hiện mặt $%d$ chấm'' có đúng $1$ kết quả thuận lợi" % m,
                  r"Chỉ có kết quả $(%d; %d)$." % (m, m))], "TH", "150 150 151 150"),
                _tf9_nhan([(r"Không gian mẫu có $12$ phần tử", ly_om),
                 (r"Không gian mẫu có $21$ phần tử", ly_om + r" Hai con xúc xắc là khác nhau nên $(1;2)$ và $(2;1)$ là hai kết quả khác nhau."),
                 (r"Biến cố ``Hai mặt xuất hiện có số chấm bằng nhau'' có $12$ kết quả thuận lợi",
                  r"Chỉ có $6$ kết quả $(1;1), (2;2), \ldots, (6;6)$."),
                 (r"Xác suất để con xúc xắc thứ nhất xuất hiện mặt $%d$ chấm bằng $\dfrac{1}{36}$" % m,
                  r"Có $6$ kết quả $(%d; j)$ nên xác suất bằng $\dfrac{6}{36} = \dfrac{1}{6}$." % m)], "TH", "150.01 150.02 150.03 151.00"))
            # c) VD - đếm kết quả thuận lợi của biến cố về tổng, tích rồi tính xác suất
            ly_k = (r"Tổng bằng $%d$ có $%d$ kết quả thuận lợi nên xác suất bằng $\dfrac{%d}{36} = %s$."
                    % (k, dem[k], dem[k], _tf9_ps(_Fr9(dem[k], 36))))
            ly_le = (r"Tích lẻ khi cả hai mặt đều lẻ: $3\cdot 3 = 9$ kết quả, xác suất $\dfrac{9}{36} = \dfrac{1}{4}$; "
                     r"tích chẵn có xác suất $1 - \dfrac{1}{4} = \dfrac{3}{4}$.")
            y_c = _tf9_y(*_tf9_gop(
                _tf9_xs(r"tổng số chấm bằng $%d$" % k, _Fr9(dem[k], 36),
                        [_Fr9(dem.get(k + 1, 0), 36), (_Fr9(dem[k], 21), 4), (_Fr9(1, 11), 3)], ly_k, "L10_C9_B27_VD151"),
                _tf9_xs(r"tích số chấm là một số lẻ", _Fr9(1, 4), [_Fr9(1, 2), (_Fr9(3, 4), 6)], ly_le, "L10_C9_B27_VD151"),
                _tf9_xs(r"tích số chấm là một số chẵn", _Fr9(3, 4), [_Fr9(1, 2), (_Fr9(1, 4), 6)], ly_le, "L10_C9_B27_VD151"),
                _tf9_xs(r"số chấm trên hai con xúc xắc hơn kém nhau $1$ đơn vị", _Fr9(5, 18), [(_Fr9(5, 36), 4), _Fr9(1, 6)],
                        r"Có $5$ kết quả $(1;2), (2;3), \ldots, (5;6)$ và $5$ kết quả đổi thứ tự, xác suất $\dfrac{10}{36} = \dfrac{5}{18}$.", "L10_C9_B27_VD151")))
            # d) VDC - nhiều bước: cộng nhiều trường hợp, dùng biến cố đối
            nho = sum(dem[s] for s in range(2, t))
            ly_t = (r"Tổng nhỏ hơn $%d$ gồm các tổng $2, \ldots, %d$ với $%s = %d$ kết quả, xác suất $%s$."
                    % (t, t - 1, " + ".join(str(dem[s]) for s in range(2, t)), nho, _tf9_ps(_Fr9(nho, 36))))
            ly_m = (r"Biến cố đối ``không con nào xuất hiện mặt $%d$ chấm'' có $5\cdot 5 = 25$ kết quả, nên xác suất "
                    r"cần tìm bằng $1 - \dfrac{25}{36} = \dfrac{11}{36}$." % m)
            ly_3 = (r"Tổng chia hết cho $3$ là $3, 6, 9, 12$ với $2 + 5 + 4 + 1 = 12$ kết quả, xác suất "
                    r"$\dfrac{12}{36} = \dfrac{1}{3}$.")
            y_d = _tf9_y(*_tf9_gop(
                _tf9_xs(r"tổng số chấm nhỏ hơn $%d$" % t, _Fr9(nho, 36),
                        [(_Fr9(nho + dem[t], 36), 7), _Fr9(t - 2, 36)], ly_t, "L10_C9_B27_VDC152"),
                _tf9_xs(r"có ít nhất một con xúc xắc xuất hiện mặt $%d$ chấm" % m, _Fr9(11, 36),
                        [(_Fr9(1, 3), 8), (_Fr9(1, 6), 2), (_Fr9(25, 36), 1)], ly_m, "L10_C9_B27_VDC152"),
                _tf9_xs(r"tổng số chấm chia hết cho $3$", _Fr9(1, 3), [_Fr9(1, 4), _Fr9(11, 36)], ly_3, "L10_C9_B27_VDC151"),
                _tf9_xs(r"tích số chấm chia hết cho $5$", _Fr9(11, 36), [_Fr9(1, 5), (_Fr9(1, 3), 8), (_Fr9(1, 6), 2)],
                        r"Tích chia hết cho $5$ khi có ít nhất một con xuất hiện mặt $5$ chấm. Biến cố đối có $5\cdot 5 = 25$ kết quả, nên xác suất bằng $1 - \dfrac{25}{36} = \dfrac{11}{36}$.", "L10_C9_B27_VDC152")))
        except _Tf9Lai:
            continue
        da_co.add((k, m, t))
        cau += TF_baitoan_du(debai, [y_a, y_b, y_c, y_d], 0, 0, socot)
    return cau


# ---- Day nhi phan n bit ----
# (tên cũ của cô: K10_9_DS_2_VD)
def L10_C9_TF_B_01(socau, socot=1):
    """Đúng/Sai - chọn ngẫu nhiên một dãy nhị phân n bit."""
    cau, da_co, lan = "", set(), 0
    while len(da_co) < socau:
        lan += 1
        if lan > 500:
            raise RuntimeError("L10_C9_TF_B_01: không sinh đủ %d câu khác nhau" % socau)
        n = random.choice([6, 8, 10])
        k = random.randint(2, n - 2)                 # "đúng k chữ số 1"
        j = random.randint(2, n - 2)                 # "j chữ số 1 đứng liền nhau"
        if (n, k, j) in da_co:
            continue
        N = 2 ** n
        try:
            debai = (r"Dãy $\left(x_1, x_2, \ldots, x_{%d}\right)$, trong đó mỗi $x_i$ $(i = 1, 2, \ldots, %d)$ chỉ nhận "
                     r"giá trị $0$ hoặc $1$, được gọi là dãy nhị phân $%d$ bit. Chọn ngẫu nhiên một dãy nhị phân $%d$ bit. "
                     r"Xét tính đúng sai của các khẳng định sau:" % (n, n, n, n))
            # a) NB - nhận biết biến cố không thể, chắc chắn, biến cố đối
            y_a = _tf9_y(
                _tf9_nhan([(r"Biến cố ``Dãy có đúng $%d$ chữ số $1$'' là biến cố không thể" % (n + 1),
                  r"Dãy chỉ có $%d$ chữ số nên không thể có $%d$ chữ số $1$." % (n, n + 1)),
                 (r"Biến cố ``Dãy có không quá $%d$ chữ số $1$'' là biến cố chắc chắn" % n,
                  r"Dãy có $%d$ chữ số nên số chữ số $1$ luôn không quá $%d$." % (n, n)),
                 (r"Biến cố ``Dãy có ít nhất một chữ số $0$'' là biến cố đối của biến cố ``Dãy gồm toàn chữ số $1$''",
                  r"Một dãy hoặc gồm toàn chữ số $1$, hoặc có ít nhất một chữ số $0$, không thể cả hai."),
                 (r"Việc chọn ngẫu nhiên một dãy nhị phân $%d$ bit là một phép thử ngẫu nhiên" % n, r"Không biết trước dãy nào sẽ được chọn.")], "NB", "145 146 147 142"),
                _tf9_nhan([(r"Biến cố ``Dãy có đúng $%d$ chữ số $1$'' là biến cố chắc chắn" % (n + 1),
                  r"Dãy chỉ có $%d$ chữ số nên đây là biến cố không thể." % n),
                 (r"Biến cố ``Dãy có không quá $%d$ chữ số $1$'' là biến cố không thể" % n,
                  r"Biến cố này luôn xảy ra, là biến cố chắc chắn."),
                 (r"Biến cố ``Dãy có ít nhất một chữ số $0$'' là biến cố đối của biến cố ``Dãy có ít nhất một chữ số $1$''",
                  r"Hai biến cố này cùng xảy ra với dãy $1\,0\,0\ldots 0$; biến cố đối của ``có ít nhất một chữ số $0$'' "
                  r"là ``gồm toàn chữ số $1$''."),
                 (r"Biến cố ``Dãy gồm toàn chữ số $0$'' là biến cố đối của biến cố ``Dãy gồm toàn chữ số $1$''",
                  r"Dãy $1\,0\,0\ldots 0$ không thuộc biến cố nào trong hai biến cố đó nên chúng không phải hai biến cố đối nhau.")], "NB", "145.01 146.01 147.02 147.01"))
            # b) TH - một bước: quy tắc nhân đếm số dãy
            ly_N = r"Mỗi vị trí có $2$ cách chọn nên có $2^{%d} = %d$ dãy." % (n, N)
            y_b = _tf9_y(
                _tf9_nhan([(r"Có $%d$ dãy nhị phân $%d$ bit" % (N, n), ly_N),
                 (r"Có đúng $1$ dãy gồm toàn chữ số $0$", r"Đó là dãy $0\,0\ldots 0$."),
                 (r"Có $%d$ dãy có $x_1 = 1$" % (N // 2), r"$x_1 = 1$, mỗi vị trí còn lại có $2$ cách nên có $2^{%d} = %d$ dãy."
                  % (n - 1, N // 2)),
                 (r"Có $%d$ dãy có $x_1 = 1$ và $x_2 = 0$" % (N // 4),
                  r"Hai vị trí đầu đã xác định, mỗi vị trí còn lại có $2$ cách nên có $2^{%d} = %d$ dãy." % (n - 2, N // 4))], "TH", "150 150 150 150"),
                _tf9_nhan([(r"Có $%d$ dãy nhị phân $%d$ bit" % (2 * n, n), ly_N),
                 (r"Có $%d$ dãy nhị phân $%d$ bit" % (n * n, n), ly_N),
                 (r"Có $%d$ dãy có $x_1 = 1$" % (n - 1),
                  r"$x_1 = 1$, mỗi vị trí còn lại có $2$ cách nên có $2^{%d} = %d$ dãy." % (n - 1, N // 2)),
                 (r"Có $%d$ dãy có $x_1 = 1$ và $x_2 = 0$" % (N // 2),
                  r"Hai vị trí đầu đã xác định, mỗi vị trí còn lại có $2$ cách nên có $2^{%d} = %d$ dãy." % (n - 2, N // 4))], "TH", "150.01 150.04 150.01 150.00"))
            # c) VD - xác suất theo định nghĩa cổ điển, đếm bằng tổ hợp
            ck = _tf9_C(n, k)
            ly_k = (r"Chọn $%d$ vị trí trong $%d$ vị trí để đặt chữ số $1$: $C_{%d}^{%d} = %d$ dãy, xác suất "
                    r"$\dfrac{%d}{%d} = %s$." % (k, n, n, k, ck, ck, N, _tf9_ps(_Fr9(ck, N))))
            ly_dx = (r"Chọn tuỳ ý $x_1, \ldots, x_{%d}$, các chữ số còn lại xác định theo đối xứng: $2^{%d}$ dãy, xác suất "
                     r"$%s$." % (n // 2, n // 2, _tf9_ps(_Fr9(2 ** (n // 2), N))))
            ly_dc = r"Chọn tuỳ ý $x_1, \ldots, x_{%d}$ rồi lấy $x_{%d} = x_1$: $2^{%d}$ dãy, xác suất $\dfrac{1}{2}$." % (n - 1, n, n - 1)
            y_c = _tf9_y(*_tf9_gop(
                _tf9_xs(r"dãy có đúng $%d$ chữ số $1$" % k, _Fr9(ck, N),
                        [(_Fr9(math.perm(n, k), N), 12), _Fr9(_tf9_C(n, k - 1), N), (_Fr9(k, n), 11)], ly_k, "L10_C9_B27_VD151"),
                _tf9_xs(r"đọc dãy từ trái sang phải hay từ phải sang trái đều như nhau", _Fr9(2 ** (n // 2), N),
                        [_Fr9(1, N), _Fr9(1, 2), _Fr9(n // 2, N)], ly_dx, "L10_C9_B27_VD151"),
                _tf9_xs(r"$x_1 = x_{%d}$" % n, _Fr9(1, 2), [_Fr9(1, 4), _Fr9(2, N)], ly_dc, "L10_C9_B27_VD151"),
                _tf9_xs(r"ba chữ số đầu tiên của dãy giống nhau", _Fr9(1, 4), [(_Fr9(1, 8), 8), (_Fr9(3, n), 11)],
                        r"Ba chữ số đầu là $000$ hoặc $111$, các chữ số còn lại tuỳ ý: $2\cdot 2^{%d} = %d$ dãy, xác suất $\dfrac{1}{4}$." % (n - 3, N // 4), "L10_C9_B27_VD151")))
            # d) VDC - đếm có điều kiện (liền nhau, không kề nhau), biến cố đối
            ly_j = (r"$%d$ chữ số $1$ đứng liền nhau tạo một khối, khối đó bắt đầu ở một trong $%d - %d + 1 = %d$ vị trí, "
                    r"xác suất $%s$." % (j, n, j, n - j + 1, _tf9_ps(_Fr9(n - j + 1, N))))
            kk = _tf9_C(n - 1, 2)
            ly_kk = (r"Có $C_{%d}^{2} = %d$ cách chọn hai vị trí cho hai chữ số $1$, trong đó $%d$ cách hai vị trí kề nhau, "
                     r"còn $%d$ cách, xác suất $%s$." % (n, _tf9_C(n, 2), n - 1, kk, _tf9_ps(_Fr9(kk, N))))
            ly_1 = r"Biến cố đối là ``dãy gồm toàn chữ số $0$'' (một dãy), nên xác suất bằng $1 - \dfrac{1}{%d} = %s$." % (
                N, _tf9_ps(_Fr9(N - 1, N)))
            y_d = _tf9_y(*_tf9_gop(
                _tf9_xs(r"dãy có đúng $%d$ chữ số $1$ và các chữ số $1$ đứng liền nhau" % j, _Fr9(n - j + 1, N),
                        [_Fr9(n - j, N), (_Fr9(_tf9_C(n, j), N), 1), _Fr9(n, N)], ly_j, "L10_C9_B27_VDC151"),
                _tf9_xs(r"dãy có đúng hai chữ số $1$ và hai chữ số $1$ này không đứng cạnh nhau", _Fr9(kk, N),
                        [(_Fr9(_tf9_C(n, 2), N), 1), (_Fr9(n - 1, N), 6)], ly_kk, "L10_C9_B27_VDC151"),
                _tf9_xs(r"dãy có ít nhất một chữ số $1$", _Fr9(N - 1, N), [(_Fr9(1, N), 1), (_Fr9(1, 2), 6)], ly_1, "L10_C9_B27_VDC152"),
                _tf9_xs(r"dãy có ít nhất hai chữ số $1$", _Fr9(N - 1 - n, N), [(_Fr9(N - 1, N), 9), (_Fr9(N - n, N), 9), (_Fr9(_tf9_C(n, 2), N), 3)],
                        r"Biến cố đối là ``dãy có không quá một chữ số $1$'', có $1 + %d = %d$ dãy, nên xác suất bằng $1 - \dfrac{%d}{%d} = %s$."
                        % (n, n + 1, n + 1, N, _tf9_ps(_Fr9(N - 1 - n, N))), "L10_C9_B27_VDC152")))
        except _Tf9Lai:
            continue
        da_co.add((n, k, j))
        cau += TF_baitoan_du(debai, [y_a, y_b, y_c, y_d], 0, 0, socot)
    return cau


def _tf9_banh_xe(socau, socot, k_lan):
    """Quay bánh xe k_lan lần (mỗi lần mũi tên dừng ngẫu nhiên ở một trong n vị trí như nhau, các lần độc lập)."""
    cau, da_co, lan = "", set(), 0
    CHU = {2: "hai", 3: "ba"}
    while len(da_co) < socau:
        lan += 1
        if lan > 500:
            raise RuntimeError("bánh xe: không sinh đủ %d câu khác nhau" % socau)
        n = random.choice([6, 8, 10, 12])
        m = random.randint(2, n - 2)
        if (n, m) in da_co:
            continue
        k, t = k_lan, n - m
        Om = n ** k
        try:
            debai = (r"Mũi tên của bánh xe trong một trò chơi có thể dừng lại ở một trong $%d$ vị trí với khả năng như "
                     r"nhau; trong đó $%d$ vị trí được cộng điểm, $%d$ vị trí bị trừ điểm. Một người chơi quay bánh xe "
                     r"%s lần. Xét tính đúng sai của các khẳng định sau:" % (n, m, t, CHU[k]))
            # a) NB - nhận biết phép thử ngẫu nhiên, biến cố đối, tính chất xác suất
            y_a = _tf9_y(
                _tf9_nhan([(r"Việc quay bánh xe %s lần là một phép thử ngẫu nhiên" % CHU[k],
                  r"Không biết trước mũi tên sẽ dừng ở đâu."),
                 (r"Biến cố ``Cả %s lần đều được cộng điểm'' và biến cố ``Có ít nhất một lần bị trừ điểm'' là hai biến cố "
                  r"đối nhau" % CHU[k], r"Mỗi kết quả thuộc đúng một trong hai biến cố đó."),
                 (r"Nếu $A$ là một biến cố thì $P(\overline{A}) = 1 - P(A)$", r"Đây là công thức xác suất của biến cố đối."),
                 (r"Biến cố ``Mũi tên luôn dừng ở vị trí được cộng điểm hoặc bị trừ điểm'' là biến cố chắc chắn",
                  r"Mỗi vị trí của bánh xe hoặc được cộng điểm, hoặc bị trừ điểm nên biến cố này luôn xảy ra.")], "NB", "142 147 153 146"),
                _tf9_nhan([(r"Việc quay bánh xe %s lần không phải là phép thử ngẫu nhiên vì đã biết bánh xe có $%d$ vị trí"
                  % (CHU[k], n), r"Biết các kết quả có thể nhưng không biết trước kết quả nào xảy ra."),
                 (r"Biến cố ``Cả %s lần đều được cộng điểm'' và biến cố ``Cả %s lần đều bị trừ điểm'' là hai biến cố đối "
                  r"nhau" % (CHU[k], CHU[k]), r"Còn các kết quả vừa có lần cộng vừa có lần trừ không thuộc biến cố nào."),
                 (r"Nếu $A$ là một biến cố thì $P(\overline{A}) = P(A) - 1$", r"Đúng phải là $P(\overline{A}) = 1 - P(A)$."),
                 (r"Biến cố ``Có ít nhất một lần được cộng điểm'' là biến cố chắc chắn", r"Có thể tất cả các lần quay đều bị trừ điểm nên biến cố này không phải lúc nào cũng xảy ra.")], "NB", "142.02 147.01 153.03 146.02"))
            # b) TH - một bước: quy tắc nhân đếm không gian mẫu và kết quả thuận lợi
            ly_om = r"Mỗi lần quay có $%d$ kết quả nên $n(\Omega) = %d^{%d} = %d$." % (n, n, k, Om)
            ly_c = r"Mỗi lần quay có $%d$ vị trí cộng điểm nên có $%d^{%d} = %d$ kết quả." % (m, m, k, m ** k)
            y_b = _tf9_y(
                _tf9_nhan([(r"Không gian mẫu có $%d$ phần tử" % Om, ly_om),
                 (r"Biến cố ``Cả %s lần đều được cộng điểm'' có $%d$ kết quả thuận lợi" % (CHU[k], m ** k), ly_c),
                 (r"Xác suất để lần quay đầu tiên được cộng điểm bằng $%s$" % _tf9_ps(_Fr9(m, n)),
                  r"Lần đầu có $%d$ vị trí cộng điểm trong $%d$ vị trí." % (m, n)),
                 (r"Biến cố ``Cả %s lần đều bị trừ điểm'' có $%d$ kết quả thuận lợi" % (CHU[k], t ** k),
                  r"Mỗi lần quay có $%d$ vị trí trừ điểm nên có $%d^{%d} = %d$ kết quả." % (t, t, k, t ** k))], "TH", "150 150 151 150"),
                [x for x in _tf9_nhan([(r"Không gian mẫu có $%d$ phần tử" % (k * n), ly_om),
                             (r"Không gian mẫu có $%d$ phần tử" % math.perm(n, k), ly_om + r" Các lần quay có thể dừng ở cùng một vị trí."),
                             (r"Biến cố ``Cả %s lần đều được cộng điểm'' có $%d$ kết quả thuận lợi" % (CHU[k], k * m), ly_c),
                             (r"Xác suất để lần quay đầu tiên được cộng điểm bằng $%s$" % _tf9_ps(_Fr9(m, Om)),
                              r"Lần đầu có $%d$ vị trí cộng điểm trong $%d$ vị trí, xác suất $%s$." % (m, n, _tf9_ps(_Fr9(m, n))))], "TH", "150.01 150.05 150.01 151.02")
                 if not (r"$%d$ phần tử" % Om in x[0]) and not (r"$%d$ kết quả thuận lợi" % m ** k in x[0])])
            # c) VD - xác suất các biến cố "đều cộng", "đều trừ", "các vị trí đôi một khác nhau"
            ly_cc = r"$P = \dfrac{%d^{%d}}{%d^{%d}} = %s$." % (m, k, n, k, _tf9_ps(_Fr9(m ** k, Om)))
            ly_tt = r"$P = \dfrac{%d^{%d}}{%d^{%d}} = %s$." % (t, k, n, k, _tf9_ps(_Fr9(t ** k, Om)))
            kn = math.perm(n, k)
            ly_kn = (r"Số kết quả các lần dừng ở các vị trí đôi một khác nhau là $A_{%d}^{%d} = %d$, nên "
                     r"$P = \dfrac{%d}{%d} = %s$." % (n, k, kn, kn, Om, _tf9_ps(_Fr9(kn, Om))))
            y_c = _tf9_y(*_tf9_gop(
                _tf9_xs(r"cả %s lần đều được cộng điểm" % CHU[k], _Fr9(m ** k, Om), [(_Fr9(m, n), 2), (_Fr9(k * m, Om), 7)], ly_cc, "L10_C9_B27_VD154"),
                _tf9_xs(r"cả %s lần đều bị trừ điểm" % CHU[k], _Fr9(t ** k, Om), [(_Fr9(t, n), 2), (_Fr9(k * t, Om), 7)], ly_tt, "L10_C9_B27_VD154"),
                _tf9_xs(r"%s lần quay dừng ở %s vị trí đôi một khác nhau" % (CHU[k], CHU[k]), _Fr9(kn, Om),
                        [_Fr9(_tf9_C(n, k), Om), _Fr9(1, n)], ly_kn, "L10_C9_B27_VD154"),
                _tf9_xs(r"lần quay đầu tiên được cộng điểm và lần quay thứ hai bị trừ điểm", _Fr9(m * t, n * n), [(_Fr9(m + t, n * n), 7), (_Fr9(2 * m * t, n * n), 9), (_Fr9(m, n), 2)],
                        r"Lần đầu có $%d$ vị trí cộng điểm, lần thứ hai có $%d$ vị trí trừ điểm nên $P = \dfrac{%d\cdot %d}{%d\cdot %d} = %s$."
                        % (m, t, m, t, n, n, _tf9_ps(_Fr9(m * t, n * n))), "L10_C9_B27_VD154")))
            # d) VDC - nhiều bước: biến cố đối, đếm theo vị trí của lần trừ điểm
            ly_it = (r"Biến cố đối là ``cả %s lần đều được cộng điểm'' nên $P = 1 - %s = %s$."
                     % (CHU[k], _tf9_ps(_Fr9(m ** k, Om)), _tf9_ps(1 - _Fr9(m ** k, Om))))
            mot = k * m ** (k - 1) * t
            ly_mot = (r"Chọn lần bị trừ điểm: $%d$ cách; lần đó có $%d$ vị trí, %s có $%d$ vị trí cộng điểm: "
                      r"$%d\cdot %d\cdot %d^{%d} = %d$ kết quả, $P = %s$."
                      % (k, t, "lần còn lại" if k == 2 else "mỗi lần trong hai lần còn lại", m, k, t, m, k - 1, mot,
                         _tf9_ps(_Fr9(mot, Om))))
            cung = m ** k + t ** k
            ly_cung = (r"Cùng loại là ``đều cộng'' hoặc ``đều trừ'': $%d^{%d} + %d^{%d} = %d$ kết quả, $P = %s$."
                       % (m, k, t, k, cung, _tf9_ps(_Fr9(cung, Om))))
            y_d = _tf9_y(*_tf9_gop(
                _tf9_xs(r"có ít nhất một lần bị trừ điểm", 1 - _Fr9(m ** k, Om),
                        [(_Fr9(t ** k, Om), 4), (_Fr9(t, n), 2), (1 - _Fr9(m, n), 2)], ly_it, "L10_C9_B27_VDC152"),
                _tf9_xs(r"có đúng một lần bị trừ điểm", _Fr9(mot, Om),
                        [(_Fr9(m ** (k - 1) * t, Om), 4), (_Fr9(t, n), 2), _Fr9(k * t, Om)], ly_mot, "L10_C9_B27_VDC154"),
                _tf9_xs(r"các lần quay đều cùng một loại (cùng được cộng điểm hoặc cùng bị trừ điểm)", _Fr9(cung, Om),
                        [(_Fr9(m ** k, Om), 10), _Fr9(cung, 2 * Om), _Fr9(2, n)], ly_cung, "L10_C9_B27_VDC154"),
                _tf9_xs(r"có ít nhất một lần được cộng điểm", 1 - _Fr9(t ** k, Om), [(_Fr9(m ** k, Om), 4), (_Fr9(m, n), 2), (1 - _Fr9(m ** k, Om), 9)],
                        r"Biến cố đối là ``cả %s lần đều bị trừ điểm'' nên $P = 1 - %s = %s$."
                        % (CHU[k], _tf9_ps(_Fr9(t ** k, Om)), _tf9_ps(1 - _Fr9(t ** k, Om))), "L10_C9_B27_VDC152")))
        except _Tf9Lai:
            continue
        da_co.add((n, m))
        cau += TF_baitoan_du(debai, [y_a, y_b, y_c, y_d], 0, 0, socot)
    return cau


# ---- Quay banh xe ba lan (van dung cao) ----
# (tên cũ của cô: K10_9_DS_3_VDC)
def L10_C9_TF_C_01(socau, socot=1):
    """Đúng/Sai - quay bánh xe ba lần (vận dụng cao). Các ý viết trong _tf9_banh_xe (dùng chung với TF_D)."""
    # a) NB - phép thử ngẫu nhiên, biến cố đối, P(A đối) = 1 - P(A)
    # b) TH - đếm không gian mẫu n^3 và số kết quả thuận lợi bằng quy tắc nhân
    # c) VD - xác suất "đều cộng", "đều trừ", "ba vị trí đôi một khác nhau"
    # d) VDC - "ít nhất một lần trừ" (biến cố đối), "đúng một lần trừ", "cùng một loại"
    return _tf9_banh_xe(socau, socot, 3)


# ---- Quay banh xe hai lan ----
# (tên cũ của cô: K10_9_DS_4_VD)
def L10_C9_TF_D_01(socau, socot=1):
    """Đúng/Sai - quay bánh xe hai lần."""
    # a) NB - phép thử ngẫu nhiên, biến cố đối, P(A đối) = 1 - P(A)
    # b) TH - đếm không gian mẫu n^2 và số kết quả thuận lợi bằng quy tắc nhân
    # c) VD - xác suất "đều cộng", "đều trừ", "hai vị trí khác nhau"
    # d) VDC - "ít nhất một lần trừ" (biến cố đối), "đúng một lần trừ", "cùng một loại"
    return _tf9_banh_xe(socau, socot, 2)


# ---- Cac lo dung dich axit / bazo ----
def L10_C9_TF_E_01(socau, socot=1):
    """Đúng/Sai - chọn hai lọ dung dịch, nhúng giấy quỳ tím."""
    cau, da_co, lan = "", set(), 0
    while len(da_co) < socau:
        lan += 1
        if lan > 500:
            raise RuntimeError("L10_C9_TF_E_01: không sinh đủ %d câu khác nhau" % socau)
        a, b, c = random.sample(range(3, 10), 3)
        if (a, b, c) in da_co:
            continue
        N = a + b + c
        Om = _tf9_C(N, 2)
        try:
            debai = (r"Có $%d$ lọ dung dịch có tính axit, $%d$ lọ dung dịch có tính bazơ và $%d$ lọ dung dịch trung tính. "
                     r"Chọn ngẫu nhiên đồng thời hai lọ rồi nhúng vào mỗi lọ một mảnh giấy quỳ tím (giấy quỳ tím hoá đỏ "
                     r"trong dung dịch axit, hoá xanh trong dung dịch bazơ, không đổi màu trong dung dịch trung tính). "
                     r"Xét tính đúng sai của các khẳng định sau:" % (a, b, c))
            # a) NB - nhận biết phép thử, không gian mẫu, biến cố chắc chắn / không thể
            y_a = _tf9_y(
                _tf9_nhan([(r"Không gian mẫu của phép thử là tập hợp tất cả các kết quả có thể xảy ra của phép thử",
                  r"Đó là định nghĩa không gian mẫu."),
                 (r"Phép thử ngẫu nhiên là phép thử mà ta không biết trước được kết quả của nó",
                  r"Đó là định nghĩa phép thử ngẫu nhiên."),
                 (r"Xác suất của biến cố chắc chắn bằng $1$", r"Đó là tính chất cơ bản của xác suất."),
                 (r"Biến cố ``Hai mảnh giấy quỳ khác màu nhau'' là biến cố đối của biến cố ``Hai mảnh giấy quỳ cùng màu nhau''",
                  r"Hai mảnh giấy quỳ hoặc cùng màu, hoặc khác màu, không thể cả hai.")], "NB", "143 142 153 147"),
                _tf9_nhan([(r"Phép thử ngẫu nhiên là phép thử mà ta biết trước được kết quả của nó",
                  r"Phép thử ngẫu nhiên là phép thử mà ta KHÔNG biết trước được kết quả."),
                 (r"Xác suất của biến cố không thể bằng $1$", r"Xác suất của biến cố không thể bằng $0$."),
                 (r"Biến cố ``Cả hai mảnh giấy quỳ đều hoá đỏ'' là biến cố chắc chắn",
                  r"Có thể chọn được lọ không phải axit, nên biến cố không phải lúc nào cũng xảy ra."),
                 (r"Biến cố ``Cả hai mảnh giấy quỳ đều hoá đỏ'' là biến cố đối của biến cố ``Cả hai mảnh giấy quỳ đều hoá xanh''",
                  r"Có thể chọn được một lọ axit và một lọ bazơ, khi đó cả hai biến cố đều không xảy ra.")], "NB", "142.01 153.02 146.02 147.01"))
            # b) TH - một bước: đếm bằng tổ hợp chập 2
            ly_om = r"Chọn $2$ lọ trong $%d$ lọ: $n(\Omega) = C_{%d}^{2} = %d$." % (N, N, Om)
            y_b = _tf9_y(
                _tf9_nhan([(r"Không gian mẫu có $%d$ phần tử" % Om, ly_om),
                 (r"Biến cố ``Cả hai mảnh giấy quỳ đều hoá đỏ'' có $%d$ kết quả thuận lợi" % _tf9_C(a, 2),
                  r"Chọn $2$ lọ trong $%d$ lọ axit: $C_{%d}^{2} = %d$." % (a, a, _tf9_C(a, 2))),
                 (r"Biến cố ``Cả hai mảnh giấy quỳ đều không đổi màu'' có $%d$ kết quả thuận lợi" % _tf9_C(c, 2),
                  r"Chọn $2$ lọ trong $%d$ lọ trung tính: $C_{%d}^{2} = %d$." % (c, c, _tf9_C(c, 2))),
                 (r"Có $%d$ kết quả thuận lợi để chọn được một lọ có tính bazơ và một lọ trung tính" % (b * c),
                  r"Theo quy tắc nhân có $%d\cdot %d = %d$ kết quả." % (b, c, b * c))], "TH", "150 150 150 150"),
                _tf9_nhan([(r"Không gian mẫu có $%d$ phần tử" % (N * N), ly_om),
                 (r"Không gian mẫu có $%d$ phần tử" % (2 * N), ly_om),
                 (r"Biến cố ``Cả hai mảnh giấy quỳ đều hoá đỏ'' có $%d$ kết quả thuận lợi" % (a * a),
                  r"Chọn $2$ lọ khác nhau trong $%d$ lọ axit: $C_{%d}^{2} = %d$." % (a, a, _tf9_C(a, 2))),
                 (r"Biến cố ``Cả hai mảnh giấy quỳ đều không đổi màu'' có $%d$ kết quả thuận lợi" % (2 * c),
                  r"Chọn $2$ lọ trong $%d$ lọ trung tính: $C_{%d}^{2} = %d$." % (c, c, _tf9_C(c, 2)))], "TH", "150.06 150.01 150.06 150.01"))
            # c) VD - xác suất theo định nghĩa cổ điển
            dd, xx, kk = _tf9_C(a, 2), _tf9_C(b, 2), _tf9_C(c, 2)
            ly = lambda so, ten: r"%s: $P = \dfrac{%d}{%d} = %s$." % (ten, so, Om, _tf9_ps(_Fr9(so, Om)))
            y_c = _tf9_y(*_tf9_gop(
                _tf9_xs(r"cả hai mảnh giấy quỳ đều hoá đỏ", _Fr9(dd, Om), [_Fr9(xx, Om), (_Fr9(a, N), 9), (_Fr9(dd, N * N), 2)],
                        ly(dd, r"Có $C_{%d}^{2} = %d$ cách chọn hai lọ axit" % (a, dd)), "L10_C9_B27_VD151"),
                _tf9_xs(r"cả hai mảnh giấy quỳ đều hoá xanh", _Fr9(xx, Om), [_Fr9(dd, Om), (_Fr9(b, N), 9), (_Fr9(xx, N * N), 2)],
                        ly(xx, r"Có $C_{%d}^{2} = %d$ cách chọn hai lọ bazơ" % (b, xx)), "L10_C9_B27_VD151"),
                _tf9_xs(r"hai mảnh giấy quỳ có cùng màu", _Fr9(dd + xx + kk, Om), [(_Fr9(dd + xx, Om), 8), _Fr9(3, N)],
                        ly(dd + xx + kk, r"Cùng màu khi hai lọ cùng loại: $%d + %d + %d = %d$ cách" % (dd, xx, kk, dd + xx + kk)), "L10_C9_B27_VD151"),
                _tf9_xs(r"một mảnh giấy quỳ hoá đỏ và một mảnh không đổi màu", _Fr9(a * c, Om), [(_Fr9(a + c, Om), 7), (_Fr9(a * c, N * N), 2), (_Fr9(2 * a * c, Om), 13)],
                        ly(a * c, r"Chọn một lọ axit và một lọ trung tính có $%d\cdot %d = %d$ cách" % (a, c, a * c)), "L10_C9_B27_VD151")))
            # d) VDC - nhiều bước: biến cố đối, đếm hai loại khác nhau
            kd = _tf9_C(N - a, 2)
            ly_it = (r"Biến cố đối ``không mảnh nào hoá đỏ'' (hai lọ đều không phải axit) có $C_{%d}^{2} = %d$ kết quả, "
                     r"nên $P = 1 - \dfrac{%d}{%d} = %s$." % (N - a, kd, kd, Om, _tf9_ps(1 - _Fr9(kd, Om))))
            ly_kh = (r"Biến cố đối là ``hai mảnh cùng màu'' có $%d$ kết quả, nên $P = 1 - \dfrac{%d}{%d} = %s$."
                     % (dd + xx + kk, dd + xx + kk, Om, _tf9_ps(1 - _Fr9(dd + xx + kk, Om))))
            ly_dx = r"Chọn một lọ axit và một lọ bazơ: $%d\cdot %d = %d$ cách, $P = %s$." % (a, b, a * b, _tf9_ps(_Fr9(a * b, Om)))
            y_d = _tf9_y(*_tf9_gop(
                _tf9_xs(r"có ít nhất một mảnh giấy quỳ hoá đỏ", 1 - _Fr9(kd, Om), [(_Fr9(dd, Om), 4), (_Fr9(kd, Om), 1), (_Fr9(a, N), 2)], ly_it, "L10_C9_B27_VDC152"),
                _tf9_xs(r"hai mảnh giấy quỳ có màu khác nhau", 1 - _Fr9(dd + xx + kk, Om),
                        [(_Fr9(a * b, Om), 3), (_Fr9(dd + xx + kk, Om), 1)], ly_kh, "L10_C9_B27_VDC152"),
                _tf9_xs(r"một mảnh hoá đỏ và một mảnh hoá xanh", _Fr9(a * b, Om), [(_Fr9(2 * a * b, Om), 13), (_Fr9(a * b, N * N), 2),
                                                                                 (_Fr9(a + b, Om), 7)], ly_dx, "L10_C9_B27_VDC151"),
                _tf9_xs(r"có đúng một mảnh giấy quỳ hoá đỏ", _Fr9(a * (N - a), Om), [(1 - _Fr9(kd, Om), 14), (_Fr9(a, N), 9), (_Fr9(a * b, Om), 8)],
                        r"Chọn một lọ axit và một lọ không phải axit: $%d\cdot %d = %d$ cách, $P = %s$." % (a, N - a, a * (N - a), _tf9_ps(_Fr9(a * (N - a), Om))), "L10_C9_B27_VDC151")))
        except _Tf9Lai:
            continue
        da_co.add((a, b, c))
        cau += TF_baitoan_du(debai, [y_a, y_b, y_c, y_d], 0, 0, socot)
    return cau


# =====================================================================
# BỔ SUNG CÁC DẠNG NHẬN BIẾT CHO CHƯƠNG 9 (29/09/2026)
# ---------------------------------------------------------------------
# Ma trận đề hệ số 1 đòi các câu nhận biết khái niệm xác suất, nhưng
# ngân hàng mới chỉ có các câu tính toán mức TH/VD. Khối này viết đủ
# các câu nhận biết còn thiếu, nhờ đó chương 9 ra được đề hệ số 1.
# =====================================================================
import random as _rd


def _ba_nhieu9(dapso, ung_vien, buoc=None):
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


def L10_C9_B26_NB142_MC_A_01(socau, dang=1):
    """Nhận biết phép thử ngẫu nhiên (hoặc hoạt động KHÔNG phải phép thử ngẫu nhiên).

    CLAUDE 29/12/2026: thêm hoạt động và cách hỏi ngược - co Lan duyet lai.
    """
    NGAU_NHIEN = [r"Gieo một con xúc xắc cân đối và quan sát số chấm xuất hiện",
                  r"Tung một đồng xu và quan sát mặt xuất hiện",
                  r"Rút ngẫu nhiên một tấm thẻ từ hộp có $10$ tấm thẻ đánh số khác nhau và xem số ghi trên thẻ",
                  r"Chọn ngẫu nhiên một học sinh trong lớp có cả nam và nữ rồi xem bạn đó là nam hay nữ",
                  r"Quay mũi tên trên một đĩa tròn chia thành nhiều phần khác màu và xem mũi tên dừng ở phần màu nào",
                  r"Lấy ngẫu nhiên một viên bi từ hộp có bi xanh và bi đỏ rồi xem màu của viên bi",
                  r"Hai bạn chơi oẳn tù tì một lượt và xem ai thắng",
                  r"Bốc thăm một trong $5$ câu hỏi thi khác nhau và xem bốc được câu nào",
                  r"Mở ngẫu nhiên một trang của quyển sách và xem số trang"]
    KHONG = [r"Đun nước ở điều kiện thường đến $100^{\circ}\mathrm{C}$ và quan sát nước có sôi hay không",
             r"Tính tổng hai số tự nhiên $3$ và $5$",
             r"Đếm số ngày của tháng Một",
             r"Thả một hòn đá từ trên cao và quan sát nó rơi xuống hay bay lên",
             r"Cộng hai số chẵn và xét xem kết quả có chẵn không",
             r"Lấy một viên bi từ hộp chỉ có bi đỏ và xem màu của viên bi",
             r"Đếm số cạnh của một hình lục giác",
             r"Vẽ một tam giác và tính tổng số đo ba góc của tam giác đó",
             r"Tìm nghiệm của phương trình $2x - 6 = 0$"]
    da_co, cauTN = [], ""
    while len(da_co) < socau:
        nguoc = random.random() < 0.4
        mot, ba = (KHONG, NGAU_NHIEN) if nguoc else (NGAU_NHIEN, KHONG)
        dung, bo = random.choice(mot), [loi(98 if nguoc else 1, x) for x in random.sample(ba, 3)]
        if (dung, set(bo)) in da_co:
            continue
        da_co.append((dung, set(bo)))
        giai = r"Phép thử ngẫu nhiên là phép thử mà ta \textbf{không đoán trước được} kết quả của nó, tuy vẫn biết tập hợp tất cả các kết quả có thể xảy ra." + XD9
        if nguoc:
            debai = r"Trong các hoạt động sau, hoạt động nào \textbf{không phải} là phép thử ngẫu nhiên?"
            giai += (r"$\bullet$ ``%s'': kết quả đã biết trước nên không phải là phép thử ngẫu nhiên." % dung
                     + XD9 + r"$\bullet$ Các hoạt động còn lại đều không biết trước kết quả nào xảy ra nên là phép thử ngẫu nhiên.")
        else:
            debai = r"Trong các hoạt động sau, hoạt động nào là một \textbf{phép thử ngẫu nhiên}?"
            giai += (r"$\bullet$ ``%s'': không biết trước kết quả nào sẽ xảy ra nên đây là phép thử ngẫu nhiên." % dung
                     + XD9 + r"$\bullet$ Các hoạt động còn lại đều có kết quả biết trước nên không phải là phép thử ngẫu nhiên.")
        cauTN += MC_SA_answer_text(debai, dung, bo, giai, 0, 0, dang)
    return cauTN


def L10_C9_B26_NB143_MC_A_01(socau, dang=1):
    """Nhận biết không gian mẫu của một phép thử đơn giản: tám phép thử.

    CLAUDE 29/12/2026: thêm phép thử (trước chỉ có xúc xắc, đồng xu, thẻ) - co Lan duyet lai.
    """
    def tap(ds):
        return r"$\Omega = \{%s\}$" % "; ".join(str(x) for x in ds)

    def xuc_xac():
        return (r"Gieo một con xúc xắc cân đối và quan sát số chấm xuất hiện. Không gian mẫu của phép thử là", tap(range(1, 7)),
                [loi(1, tap(range(1, 6))), loi(2, tap(range(7))), loi(3, tap([2, 4, 6])), loi(3, tap([6]))], r"Con xúc xắc có sáu mặt với số chấm từ $1$ đến $6$.")

    def dong_xu():
        return (r"Tung một đồng xu cân đối và quan sát mặt xuất hiện ($S$: mặt sấp, $N$: mặt ngửa). Không gian mẫu của phép thử là", tap("SN"),
                [loi(1, tap("S")), loi(1, tap("N")), loi(2, tap(["S", "N", "SN"]))], r"Tung một đồng xu chỉ có hai kết quả là sấp hoặc ngửa.")

    def hai_dong_xu():
        return (r"Tung một đồng xu cân đối hai lần liên tiếp ($S$: mặt sấp, $N$: mặt ngửa). Không gian mẫu của phép thử là", tap(["SS", "SN", "NS", "NN"]),
                [loi(1, tap(["SS", "NN"])), loi(4, tap(["SS", "SN", "NN"])), loi(5, tap("SN")), loi(1, tap(["SN", "NS"]))], r"Mỗi lần tung có hai kết quả, hai kết quả $SN$ và $NS$ là khác nhau.")

    def the():
        n = random.randint(5, 20)
        return (r"Một hộp có $%d$ tấm thẻ được đánh số từ $1$ đến $%d$. Rút ngẫu nhiên một tấm thẻ. Số phần tử của không gian mẫu là" % (n, n), "$%d$" % n,
                [loi(1, "$%d$" % (n - 1)), loi(2, "$%d$" % (n + 1)), "$%d$" % (2 * n)], r"Mỗi kết quả của phép thử là rút được một trong $%d$ tấm thẻ khác nhau." % n)

    def ba_ban():
        x, y, z = sorted(random.sample(["M", "N", "P", "Q", "R"], 3))
        cap = [x + y, y + z, x + z]
        return (r"Chọn ngẫu nhiên $2$ bạn trong ba bạn kí hiệu là $%s$, $%s$, $%s$ để đi trực nhật. Không gian mẫu của phép thử là" % (x, y, z), tap(cap),
                [loi(5, tap([x, y, z])), loi(1, tap(cap[:2])), loi(5, tap([x + y + z]))], r"Mỗi kết quả là một cách chọn $2$ bạn, không kể thứ tự.")

    def ngay_trong_tuan():
        return (r"Hỏi ngẫu nhiên một học sinh xem ngày sinh nhật năm nay của bạn đó rơi vào thứ mấy trong tuần. Số phần tử của không gian mẫu là", "$7$",
                [loi(1, "$6$"), "$12$", "$30$"], r"Mỗi kết quả là một trong bảy ngày trong tuần, từ thứ Hai đến Chủ nhật.")

    def so_chan():
        n = random.randint(4, 9)
        dung = [2 * i for i in range(1, n) if 2 * i < 2 * n]
        return (r"Chọn ngẫu nhiên một số nguyên dương chẵn nhỏ hơn $%d$. Không gian mẫu của phép thử là" % (2 * n), tap(dung),
                [loi(2, tap(dung + [2 * n])), loi(2, tap([0] + dung)), loi(2, tap([x - 1 for x in dung])), loi(2, tap(range(1, 2 * n)))], r"Các số nguyên dương chẵn nhỏ hơn $%d$ là các số từ $2$ đến $%d$." % (2 * n, 2 * n - 2))

    def tran_dau():
        return (r"Hai đội bóng thi đấu một trận vòng bảng, quan sát kết quả của đội chủ nhà ($T$: thắng, $H$: hoà, $B$: thua). Không gian mẫu của phép thử là", tap("THB"),
                [loi(1, tap("TB")), loi(1, tap("T")), loi(1, tap("TH"))], r"Đội chủ nhà có thể thắng, hoà hoặc thua.")

    kieu = [xuc_xac, dong_xu, hai_dong_xu, the, ba_ban, ngay_trong_tuan, so_chan, tran_dau]
    xoay, da_co, cauTN = _xoay9(len(kieu)), [], ""
    while len(da_co) < socau:
        debai, dung, nhieu, ly_do = kieu[next(xoay)]()
        if debai in da_co:
            continue
        da_co.append(debai)
        giai = r"Không gian mẫu là tập hợp \textbf{tất cả} các kết quả có thể xảy ra của phép thử." + XD9 + ly_do + XD9 + r"Vậy đáp án đúng là %s." % dung
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def _phep_thu9():
    """Phép thử kèm các biến cố không thể, chắc chắn và có thể xảy ra (dùng chung cho NB145, NB146)."""
    m, n = random.randint(7, 12), random.randint(8, 20)
    a, b = random.randint(3, 9), random.randint(3, 9)
    return random.choice([
        (r"Gieo một con xúc xắc cân đối.",
         [r"Số chấm xuất hiện bằng $%d$" % m, r"Số chấm xuất hiện lớn hơn $6$", r"Số chấm xuất hiện nhỏ hơn $1$"],
         [r"Số chấm xuất hiện nhỏ hơn $%d$" % m, r"Số chấm xuất hiện là số nguyên dương", r"Số chấm xuất hiện không vượt quá $6$"],
         [r"Số chấm xuất hiện là số chẵn", r"Số chấm xuất hiện lớn hơn $4$", r"Số chấm xuất hiện bằng $6$", r"Số chấm xuất hiện là số nguyên tố"]),
        (r"Gieo đồng thời hai con xúc xắc cân đối.",
         [r"Tổng số chấm xuất hiện bằng $1$", r"Tổng số chấm xuất hiện lớn hơn $12$", r"Tích số chấm xuất hiện bằng $7$"],
         [r"Tổng số chấm xuất hiện không nhỏ hơn $2$", r"Tổng số chấm xuất hiện nhỏ hơn $13$", r"Tích số chấm xuất hiện không vượt quá $36$"],
         [r"Tổng số chấm xuất hiện bằng $12$", r"Hai con xúc xắc có số chấm bằng nhau", r"Tích số chấm xuất hiện là số lẻ", r"Tổng số chấm xuất hiện lớn hơn $2$"]),
        (r"Một hộp có $%d$ tấm thẻ được đánh số từ $1$ đến $%d$. Rút ngẫu nhiên một tấm thẻ." % (n, n),
         [r"Số ghi trên thẻ bằng $0$", r"Số ghi trên thẻ lớn hơn $%d$" % n, r"Số ghi trên thẻ chia hết cho $%d$" % (n + 1)],
         [r"Số ghi trên thẻ là số tự nhiên khác $0$", r"Số ghi trên thẻ không vượt quá $%d$" % n, r"Số ghi trên thẻ nhỏ hơn $%d$" % (n + 1)],
         [r"Số ghi trên thẻ là số lẻ", r"Số ghi trên thẻ bằng $%d$" % n, r"Số ghi trên thẻ lớn hơn $1$", r"Số ghi trên thẻ chia hết cho $5$"]),
        (r"Một hộp chỉ có $%d$ viên bi xanh và $%d$ viên bi đỏ. Lấy ngẫu nhiên cùng lúc hai viên bi." % (a, b),
         [r"Lấy được một viên bi vàng", r"Hai viên bi lấy ra đều màu trắng", r"Lấy được ba viên bi xanh"],
         [r"Lấy được ít nhất một viên bi xanh hoặc bi đỏ", r"Không lấy được viên bi vàng nào", r"Lấy được không quá hai viên bi đỏ"],
         [r"Hai viên bi lấy ra cùng màu", r"Hai viên bi lấy ra khác màu", r"Lấy được ít nhất một viên bi đỏ", r"Hai viên bi lấy ra đều màu xanh"]),
        (r"Tung một đồng xu cân đối ba lần liên tiếp.",
         [r"Mặt ngửa xuất hiện đúng bốn lần", r"Không xuất hiện cả mặt sấp và mặt ngửa"],
         [r"Mặt ngửa xuất hiện không quá ba lần", r"Có ít nhất hai lần tung cho kết quả giống nhau"],
         [r"Cả ba lần đều xuất hiện mặt sấp", r"Mặt ngửa xuất hiện đúng một lần", r"Lần tung đầu tiên xuất hiện mặt ngửa", r"Có ít nhất một lần xuất hiện mặt sấp"]),
        (r"Chọn ngẫu nhiên một số tự nhiên có hai chữ số.",
         [r"Số được chọn nhỏ hơn $10$", r"Số được chọn chia hết cho $100$", r"Số được chọn lớn hơn $99$"],
         [r"Số được chọn lớn hơn $9$", r"Số được chọn không vượt quá $99$", r"Chữ số hàng chục của số được chọn khác $0$"],
         [r"Số được chọn chia hết cho $10$", r"Số được chọn lớn hơn $10$", r"Số được chọn có hai chữ số giống nhau", r"Số được chọn là số lẻ"]),
    ])


def _nhan_bien_co(socau, dang, chac_chan):
    da_co, cauTN = [], ""
    while len(da_co) < socau:
        phep_thu, khong, chac, thuong = _phep_thu9()
        dung, nguoc = (random.choice(chac), random.choice(khong)) if chac_chan else (random.choice(khong), random.choice(chac))
        hai = random.sample(thuong, 2)
        if (phep_thu, dung) in da_co and len(da_co) < 60:
            continue
        da_co.append((phep_thu, dung))
        if chac_chan:
            debai = phep_thu + r" Biến cố nào sau đây là \textbf{biến cố chắc chắn}?"
            giai = (r"Biến cố chắc chắn là biến cố \textbf{luôn xảy ra} khi thực hiện phép thử."
                    + XD9 + r"$\bullet$ ``%s'': luôn xảy ra, là biến cố chắc chắn." % dung
                    + XD9 + r"$\bullet$ ``%s'': không bao giờ xảy ra, là biến cố không thể." % nguoc)
        else:
            debai = phep_thu + r" Biến cố nào sau đây là \textbf{biến cố không thể}?"
            giai = (r"Biến cố không thể là biến cố \textbf{không bao giờ xảy ra} khi thực hiện phép thử."
                    + XD9 + r"$\bullet$ ``%s'': không bao giờ xảy ra, là biến cố không thể." % dung
                    + XD9 + r"$\bullet$ ``%s'': luôn xảy ra, là biến cố chắc chắn." % nguoc)
        giai += XD9 + r"$\bullet$ Hai biến cố còn lại có thể xảy ra hoặc không xảy ra."
        cauTN += MC_SA_answer_text(debai, r"``%s''" % dung, [loi(1, r"``%s''" % nguoc)] + [loi(2, r"``%s''" % x) for x in hai], giai, 0, 0, dang)
    return cauTN


def L10_C9_B26_NB145_MC_A_01(socau, dang=1):
    """Nhận biết biến cố không thể, sáu phép thử _phep_thu9.

    CLAUDE 29/12/2026: thêm phép thử (trước chỉ có xúc xắc) - co Lan duyet lai.
    """
    return _nhan_bien_co(socau, dang, False)


def L10_C9_B26_NB146_MC_A_01(socau, dang=1):
    """Nhận biết biến cố chắc chắn, sáu phép thử _phep_thu9.

    CLAUDE 29/12/2026: thêm phép thử (trước chỉ có xúc xắc) - co Lan duyet lai.
    """
    return _nhan_bien_co(socau, dang, True)


def L10_C9_B26_NB147_MC_A_01(socau, dang=1):
    """Nhận biết biến cố đối: năm phép thử, mười hai cặp biến cố đối.

    CLAUDE 29/12/2026: thêm phép thử (trước chỉ có xúc xắc) - co Lan duyet lai.
    """
    # (phép thử, A, biến cố đối của A, ba phương án sai kèm mã lỗi: 01 không cùng xảy ra với A nhưng chưa phải đối, 02 có thể cùng xảy ra với A)
    CAP = [
        (r"Gieo một con xúc xắc cân đối.", r"Số chấm xuất hiện là số chẵn", r"Số chấm xuất hiện là số lẻ",
         [(r"Số chấm xuất hiện là số nguyên tố", 2), (r"Số chấm xuất hiện bằng $1$", 1), (r"Số chấm xuất hiện lớn hơn $3$", 2)]),
        (r"Gieo một con xúc xắc cân đối.", r"Số chấm xuất hiện lớn hơn $4$", r"Số chấm xuất hiện nhỏ hơn hoặc bằng $4$",
         [(r"Số chấm xuất hiện nhỏ hơn $4$", 1), (r"Số chấm xuất hiện bằng $4$", 1), (r"Số chấm xuất hiện lớn hơn hoặc bằng $4$", 2)]),
        (r"Gieo một con xúc xắc cân đối.", r"Số chấm xuất hiện bằng $6$", r"Số chấm xuất hiện khác $6$",
         [(r"Số chấm xuất hiện bằng $1$", 1), (r"Số chấm xuất hiện nhỏ hơn $5$", 1), (r"Số chấm xuất hiện là số lẻ", 1)]),
        (r"Gieo một con xúc xắc cân đối.", r"Số chấm xuất hiện chia hết cho $3$", r"Số chấm xuất hiện không chia hết cho $3$",
         [(r"Số chấm xuất hiện chia hết cho $2$", 2), (r"Số chấm xuất hiện nhỏ hơn $3$", 1), (r"Số chấm xuất hiện là số chẵn", 2)]),
        (r"Tung một đồng xu cân đối ba lần liên tiếp.", r"Có ít nhất một lần xuất hiện mặt sấp", r"Cả ba lần đều xuất hiện mặt ngửa",
         [(r"Có ít nhất một lần xuất hiện mặt ngửa", 2), (r"Cả ba lần đều xuất hiện mặt sấp", 2), (r"Có đúng một lần xuất hiện mặt ngửa", 2)]),
        (r"Tung một đồng xu cân đối ba lần liên tiếp.", r"Cả ba lần đều xuất hiện mặt sấp", r"Có ít nhất một lần xuất hiện mặt ngửa",
         [(r"Cả ba lần đều xuất hiện mặt ngửa", 1), (r"Có ít nhất một lần xuất hiện mặt sấp", 2), (r"Có đúng một lần xuất hiện mặt ngửa", 1)]),
        (r"Một hộp có $5$ viên bi xanh và $4$ viên bi đỏ. Lấy ngẫu nhiên cùng lúc hai viên bi.", r"Hai viên bi lấy ra cùng màu", r"Hai viên bi lấy ra khác màu",
         [(r"Hai viên bi lấy ra đều màu xanh", 2), (r"Hai viên bi lấy ra đều màu đỏ", 2), (r"Có ít nhất một viên bi đỏ được lấy ra", 2)]),
        (r"Một hộp có $5$ viên bi xanh và $4$ viên bi đỏ. Lấy ngẫu nhiên cùng lúc hai viên bi.", r"Có ít nhất một viên bi đỏ được lấy ra", r"Hai viên bi lấy ra đều màu xanh",
         [(r"Hai viên bi lấy ra đều màu đỏ", 2), (r"Có ít nhất một viên bi xanh được lấy ra", 2), (r"Có đúng một viên bi đỏ được lấy ra", 2)]),
        (r"Chọn ngẫu nhiên ba học sinh từ một lớp có cả nam và nữ.", r"Cả ba học sinh được chọn đều là nam", r"Có ít nhất một học sinh nữ được chọn",
         [(r"Cả ba học sinh được chọn đều là nữ", 1), (r"Có đúng một học sinh nữ được chọn", 1), (r"Có ít nhất một học sinh nam được chọn", 2)]),
        (r"Chọn ngẫu nhiên ba học sinh từ một lớp có cả nam và nữ.", r"Có nhiều nhất một học sinh nữ được chọn", r"Có ít nhất hai học sinh nữ được chọn",
         [(r"Có ít nhất một học sinh nữ được chọn", 2), (r"Có đúng hai học sinh nữ được chọn", 1), (r"Có đúng một học sinh nữ được chọn", 2)]),
        (r"Gieo đồng thời hai con xúc xắc cân đối.", r"Tích số chấm xuất hiện là số lẻ", r"Có ít nhất một con xúc xắc xuất hiện mặt có số chấm chẵn",
         [(r"Cả hai con xúc xắc đều xuất hiện mặt có số chấm chẵn", 1), (r"Cả hai con xúc xắc đều xuất hiện mặt có số chấm lẻ", 2), (r"Có ít nhất một con xúc xắc xuất hiện mặt có số chấm lẻ", 2)]),
        (r"Gieo đồng thời hai con xúc xắc cân đối.", r"Tổng số chấm xuất hiện lớn hơn $9$", r"Tổng số chấm xuất hiện không vượt quá $9$",
         [(r"Tổng số chấm xuất hiện nhỏ hơn $9$", 1), (r"Tổng số chấm xuất hiện bằng $9$", 1), (r"Tổng số chấm xuất hiện không nhỏ hơn $9$", 2)]),
    ]

    xoay, cauTN = _xoay9(len(CAP)), ""
    for _ in range(socau):
        phep_thu, A, doi, sai = CAP[next(xoay)]
        debai = phep_thu + r" Gọi $A$ là biến cố ``%s''. Biến cố đối $\overline{A}$ của $A$ là" % A
        giai = (r"Biến cố đối $\overline{A}$ xảy ra khi và chỉ khi $A$ không xảy ra."
                + XD9 + r"``%s'' không xảy ra nghĩa là ``%s''." % (A, doi)
                + XD9 + r"Với mỗi biến cố còn lại, có kết quả của phép thử làm cho cả nó và $A$ cùng xảy ra hoặc cùng không xảy ra, nên không phải là biến cố đối của $A$.")
        cauTN += MC_SA_answer_text(debai, r"``%s''" % doi, [loi(k, r"``%s''" % x) for x, k in sai], giai, 0, 0, dang)
    return cauTN


def L10_C9_B26_NB148_MC_A_01(socau, dang=1):
    """Nhận biết nguyên lí xác suất bé: phát biểu nguyên lí hoặc áp dụng vào một tình huống (số liệu giả định).

    CLAUDE 29/12/2026: thêm sáu tình huống (trước chỉ hỏi phát biểu) - co Lan duyet lai.
    """
    # (tình huống có xác suất rất bé, điều "gần như không xảy ra", "không bao giờ", "chắc chắn")
    TINH_HUONG = [
        (r"Giả sử xác suất để một người mua một tờ vé số trúng giải đặc biệt là $%s$. Bác Tư mua một tờ vé số.", r"bác Tư trúng giải đặc biệt"),
        (r"Giả sử xác suất để một bóng đèn mới mua bị hỏng ngay ngày đầu là $%s$. Bạn Hoà mua một bóng đèn loại đó.", r"bóng đèn bạn Hoà mua bị hỏng ngay ngày đầu"),
        (r"Giả sử xác suất để một chuyến thang máy của toà nhà gặp sự cố là $%s$. Cô Mai đi một chuyến thang máy.", r"chuyến thang máy cô Mai đi gặp sự cố"),
        (r"Giả sử xác suất để một người đoán bừa đúng mật khẩu của một tài khoản trong một lần thử là $%s$. Một người đoán bừa một lần.", r"người đó đoán đúng mật khẩu"),
        (r"Giả sử xác suất để một bưu phẩm của một công ty bị thất lạc là $%s$. Chị Hạnh gửi một bưu phẩm qua công ty đó.", r"bưu phẩm của chị Hạnh bị thất lạc"),
        (r"Giả sử xác suất để một hộp sữa của nhà máy bị lỗi bao bì là $%s$. Anh Nam mua một hộp sữa của nhà máy đó.", r"hộp sữa anh Nam mua bị lỗi bao bì"),
    ]
    PHAT_BIEU = [r"Theo \textbf{nguyên lí xác suất bé}, khẳng định nào sau đây đúng?",
                 r"Khẳng định nào sau đây là nội dung của \textbf{nguyên lí xác suất bé}?"]
    xoay, da_co, cauTN = _xoay9(len(TINH_HUONG) + 1), [], ""
    while len(da_co) < socau:
        i = next(xoay)
        if i == len(TINH_HUONG):
            debai = random.choice(PHAT_BIEU)
            dung = r"Nếu một biến cố có xác suất rất bé thì trong một phép thử, biến cố đó \textbf{gần như không xảy ra}"
            nhieu = [loi(1, r"Nếu một biến cố có xác suất rất bé thì biến cố đó \textbf{không bao giờ} xảy ra"),
                     loi(2, r"Nếu một biến cố có xác suất rất bé thì biến cố đó \textbf{chắc chắn} xảy ra"),
                     loi(3, r"Nếu một biến cố có xác suất rất bé thì xác suất của biến cố đối của nó cũng rất bé")]
        else:
            tinh_huong, viec = TINH_HUONG[i]
            p = random.choice(["0.00001", "0.00002", "0.000001", "0.00005", "0.000003"])
            debai = tinh_huong % p.replace(".", ",") + r" Theo nguyên lí xác suất bé, kết luận nào sau đây hợp lí?"
            dung = r"Gần như không xảy ra việc %s" % viec
            nhieu = [loi(1, r"Không bao giờ xảy ra việc %s" % viec), loi(2, r"Chắc chắn xảy ra việc %s" % viec),
                     loi(4, r"Khả năng xảy ra và khả năng không xảy ra việc %s là như nhau" % viec)]
        if debai in da_co and len(da_co) < 30:
            continue
        da_co.append(debai)
        giai = (r"Nguyên lí xác suất bé: nếu một biến cố có xác suất \textbf{rất bé} thì trong một phép thử, biến cố đó \textbf{gần như không xảy ra}."
                + XD9 + r"$\bullet$ Không nói ``không bao giờ xảy ra'' vì xác suất bé vẫn khác $0$."
                + XD9 + r"$\bullet$ Nếu $P\left(A\right)$ rất bé thì $P\left(\overline{A}\right) = 1 - P\left(A\right)$ rất gần $1$.")
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C9_B26_NB149_MC_A_01(socau, dang=1):
    """Nhận biết định nghĩa cổ điển của xác suất: công thức, biểu thức với số cụ thể (chưa rút gọn), điều kiện áp dụng.

    CLAUDE 29/12/2026: thêm ba kiểu (trước chỉ hỏi công thức) - co Lan duyet lai.
    """
    xoay, da_co, cauTN = _xoay9(4), [], ""
    while len(da_co) < socau:
        kieu, E = next(xoay), random.choice(["E", "A", "B"])
        P = r"P\left(%s\right) = " % E
        giai = (r"Khi các kết quả của phép thử là đồng khả năng, xác suất của biến cố $%s$ là $%s\dfrac{n\left(%s\right)}{n\left(\Omega\right)}$, trong đó $n\left(%s\right)$ là số kết quả thuận lợi cho $%s$, $n\left(\Omega\right)$ là số kết quả có thể xảy ra." % (E, P, E, E, E))
        if kieu == 0:
            debai = (r"Cho phép thử có không gian mẫu $\Omega$ gồm hữu hạn kết quả \textbf{đồng khả năng} và $%s$ là một biến cố. Theo định nghĩa cổ điển, xác suất của biến cố $%s$ được tính bằng" % (E, E))
            dung = r"$%s\dfrac{n\left(%s\right)}{n\left(\Omega\right)}$" % (P, E)
            nhieu = [loi(1, r"$%s\dfrac{n\left(\Omega\right)}{n\left(%s\right)}$" % (P, E)), loi(2, r"$%sn\left(%s\right)\cdot n\left(\Omega\right)$" % (P, E)),
                     loi(2, r"$%sn\left(\Omega\right) - n\left(%s\right)$" % (P, E))]
        elif kieu == 3:
            debai = r"Định nghĩa cổ điển của xác suất áp dụng cho phép thử có hữu hạn kết quả và thoả mãn thêm điều kiện nào sau đây?"
            dung = r"Các kết quả có thể xảy ra của phép thử là đồng khả năng"
            nhieu = [loi(3, x) for x in (r"Các kết quả có thể xảy ra của phép thử là các số tự nhiên", r"Phép thử chỉ có hai kết quả có thể xảy ra", r"Phép thử phải được thực hiện nhiều lần")]
        else:
            om = random.choice([12, 15, 20, 24, 28, 36, 45, 50])
            t = random.randint(3, om // 2 - 1)
            if kieu == 1:
                debai = (r"Một phép thử có $%d$ kết quả đồng khả năng, trong đó có $%d$ kết quả thuận lợi cho biến cố $%s$. Xác suất của biến cố $%s$ là" % (om, t, E, E))
            else:
                debai = r"Cho phép thử có các kết quả đồng khả năng với $n\left(\Omega\right) = %d$ và biến cố $%s$ có $n\left(%s\right) = %d$. Khi đó" % (om, E, E, t)
            dung = r"$%s\dfrac{%d}{%d}$" % (P, t, om)
            nhieu = [loi(1, r"$%s\dfrac{%d}{%d}$" % (P, om, t)), loi(4, r"$%s\dfrac{%d}{%d}$" % (P, om - t, om)), loi(5, r"$%s\dfrac{1}{%d}$" % (P, om))]
            giai += XD9 + r"Ở đây số kết quả thuận lợi là $%d$, số kết quả có thể xảy ra là $%d$." % (t, om)
        if debai in da_co and kieu != 3 and len(da_co) < 40:
            continue
        da_co.append(debai)
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C9_B27_NB153_MC_A_01(socau, dang=1):
    """Mô tả các tính chất cơ bản của xác suất: chọn khẳng định đúng hoặc khẳng định sai.

    CLAUDE 29/12/2026: thêm khẳng định và cách hỏi ngược - co Lan duyet lai.
    """
    DUNG = [r"$0 \le P\left(E\right) \le 1$ với mọi biến cố $E$",
            r"$P\left(\Omega\right) = 1$",
            r"$P\left(\varnothing\right) = 0$",
            r"$P\left(\overline{E}\right) = 1 - P\left(E\right)$ với mọi biến cố $E$",
            r"$P\left(E\right) + P\left(\overline{E}\right) = 1$ với mọi biến cố $E$",
            r"Xác suất của biến cố chắc chắn bằng $1$",
            r"Xác suất của biến cố không thể bằng $0$"]
    SAI = [r"$P\left(E\right)$ có thể lớn hơn $1$",
           r"$P\left(\Omega\right) = 0$",
           r"$P\left(\varnothing\right) = 1$",
           r"$P\left(\overline{E}\right) = P\left(E\right) - 1$ với mọi biến cố $E$",
           r"$P\left(E\right)$ có thể là một số âm",
           r"$P\left(\overline{E}\right) = -P\left(E\right)$ với mọi biến cố $E$",
           r"Xác suất của mọi biến cố đều nhỏ hơn $1$",
           r"Xác suất của mọi biến cố đều lớn hơn $0$"]
    MA_SAI = dict(zip(SAI, (1, 2, 2, 3, 1, 3, 4, 4)))                 # mã lỗi của từng khẳng định sai
    da_co, cauTN = [], ""
    while len(da_co) < socau:
        nguoc = random.random() < 0.4
        dung, bo = (random.choice(SAI), random.sample(DUNG, 3)) if nguoc else (random.choice(DUNG), random.sample(SAI, 3))
        bo = [loi(98 if nguoc else MA_SAI[x], x) for x in bo]
        if (dung, set(bo)) in da_co:
            continue
        da_co.append((dung, set(bo)))
        giai = (r"Các tính chất cơ bản của xác suất:"
                + XD9 + r"$\bullet$ $0 \le P\left(E\right) \le 1$ với mọi biến cố $E$;"
                + XD9 + r"$\bullet$ $P\left(\Omega\right) = 1$ (biến cố chắc chắn) và $P\left(\varnothing\right) = 0$ (biến cố không thể);"
                + XD9 + r"$\bullet$ $P\left(\overline{E}\right) = 1 - P\left(E\right)$." + XD9)
        if nguoc:
            debai = r"Khẳng định nào sau đây về xác suất là \textbf{sai}?"
            giai += r"Đối chiếu, khẳng định sai là: %s." % dung
        else:
            debai = r"Khẳng định nào sau đây về xác suất là \textbf{đúng}?"
            giai += r"Đối chiếu, khẳng định đúng là: %s." % dung
        cauTN += MC_SA_answer_text(debai, dung, bo, giai, 0, 0, dang)
    return cauTN


def L10_C9_B27_VD155_TL_A_01(socau, dong=1):
    """Tự luận: mô tả không gian mẫu và tính xác suất, năm bối cảnh, mỗi câu hai ý.

    CLAUDE 29/12/2026: thêm bốn bối cảnh (trước chỉ có hai con xúc xắc) - co Lan duyet lai.
    """
    C = math.comb
    HOI_OM = r"Tính số phần tử của không gian mẫu."

    def ps(t, om):
        p = _Ps9(t, om)
        return r"\dfrac{%d}{%d}" % (t, om) + ("" if p.denominator == om else " = " + _tex9(p))

    def hai_xuc_xac():
        s, m = random.randint(4, 10), random.randint(1, 6)
        cap = [c for c in _hai_xuc_xac() if sum(c) == s]
        k = len(cap)
        return (r"Gieo đồng thời hai con xúc xắc cân đối.", 36, LY_36,
                r"Tính xác suất của biến cố $E$: ``Tổng số chấm xuất hiện trên hai con xúc xắc bằng $%d$''." % s, k,
                r"Các kết quả thuận lợi cho $E$ là: %s, có $n\left(E\right) = %d$." % (_liet_ke9(cap), k),
                r"Tính xác suất của biến cố $F$: ``Có ít nhất một con xúc xắc xuất hiện mặt $%d$ chấm''." % m, 11,
                r"Biến cố đối của $F$ là ``Không con xúc xắc nào xuất hiện mặt $%d$ chấm'', có $5\cdot 5 = 25$ kết quả. Do đó $n\left(F\right) = 36 - 25 = 11$." % m)

    def hai_loai(mau, hoi1, hoi2, doi):
        a, b = random.randint(5, 10), random.randint(3, 8)
        om, t1, t2 = C(a + b, 3), C(a, 2) * b, C(a + b, 3) - C(a, 3)
        return (mau % (a, b), om, r"Chọn $3$ trong $%d$ phần tử, không kể thứ tự, nên $n\left(\Omega\right) = C_{%d}^{3} = %d$." % (a + b, a + b, om),
                hoi1, t1, r"Theo quy tắc nhân, $n\left(E\right) = C_{%d}^{2}\cdot %d = %d$." % (a, b, t1),
                hoi2, t2, r"Biến cố đối của $F$ là ``%s'', có $C_{%d}^{3} = %d$ kết quả. Do đó $n\left(F\right) = %d - %d = %d$." % (doi, a, C(a, 3), om, C(a, 3), t2))

    def the():
        n = random.choice([10, 12, 14, 16, 18, 20])
        om, l = C(n, 2), n // 2
        return (r"Một hộp có $%d$ tấm thẻ được đánh số từ $1$ đến $%d$. Rút ngẫu nhiên cùng lúc hai tấm thẻ." % (n, n), om,
                r"Chọn $2$ trong $%d$ tấm thẻ, không kể thứ tự, nên $n\left(\Omega\right) = C_{%d}^{2} = %d$." % (n, n, om),
                r"Tính xác suất của biến cố $E$: ``Hai số ghi trên hai thẻ đều là số chẵn''.", C(l, 2),
                r"Có $%d$ tấm thẻ ghi số chẵn nên $n\left(E\right) = C_{%d}^{2} = %d$." % (l, l, C(l, 2)),
                r"Tính xác suất của biến cố $F$: ``Tổng hai số ghi trên hai thẻ là số lẻ''.", l * l,
                r"Tổng là số lẻ khi có một số chẵn và một số lẻ, nên $n\left(F\right) = %d\cdot %d = %d$." % (l, l, l * l))

    def xep_hang():
        n = random.randint(5, 8)
        f = math.factorial
        return (r"Xếp ngẫu nhiên $%d$ học sinh, trong đó có bạn An và bạn Bình, thành một hàng ngang." % n, f(n),
                r"Mỗi cách xếp là một hoán vị của $%d$ phần tử nên $n\left(\Omega\right) = %d! = %d$." % (n, n, f(n)),
                r"Tính xác suất của biến cố $E$: ``Bạn An đứng đầu hàng bên trái''.", f(n - 1),
                r"Xếp An đứng đầu hàng bên trái, $%d$ bạn còn lại xếp tuỳ ý, nên $n\left(E\right) = %d! = %d$." % (n - 1, n - 1, f(n - 1)),
                r"Tính xác suất của biến cố $F$: ``Bạn An và bạn Bình đứng cạnh nhau''.", 2 * f(n - 1),
                r"Coi An và Bình là một khối, có $%d!$ cách xếp khối đó và các bạn còn lại, đổi chỗ An và Bình có $2$ cách, nên $n\left(F\right) = 2\cdot %d! = %d$." % (n - 1, n - 1, 2 * f(n - 1)))

    kieu = [hai_xuc_xac, the, xep_hang,
            lambda: hai_loai(r"Một nhóm nghiên cứu có $%d$ kĩ sư và $%d$ bác sĩ. Chọn ngẫu nhiên $3$ người đi công tác.",
                             r"Tính xác suất của biến cố $E$: ``Chọn được $2$ kĩ sư và $1$ bác sĩ''.", r"Tính xác suất của biến cố $F$: ``Chọn được ít nhất một bác sĩ''.", r"Cả ba người được chọn đều là kĩ sư"),
            lambda: hai_loai(r"Một lô hàng có $%d$ sản phẩm loại I và $%d$ sản phẩm loại II. Lấy ngẫu nhiên cùng lúc $3$ sản phẩm để kiểm tra.",
                             r"Tính xác suất của biến cố $E$: ``Lấy được $2$ sản phẩm loại I và $1$ sản phẩm loại II''.", r"Tính xác suất của biến cố $F$: ``Lấy được ít nhất một sản phẩm loại II''.",
                             r"Cả ba sản phẩm được lấy đều là loại I")]
    xoay, da_co, cauTN, thu = _xoay9(len(kieu)), [], "", 0
    while len(da_co) < socau:
        debai, om, ly_om, hoi_e, e, ly_e, hoi_f, f, ly_f = kieu[next(xoay)]()
        thu += 1
        if (debai, hoi_e) in da_co and thu < 50 * socau:
            continue
        da_co.append((debai, hoi_e))
        # Đúng hai ý: ý đầu hỏi không gian mẫu hoặc biến cố E (kèm bước đếm không gian mẫu), ý sau hỏi biến cố F
        cauTN += TL_answer_text(debai, [random.choice([
            (HOI_OM, "%d" % om, ly_om),
            (hoi_e, _tex9(_Ps9(e, om)), ly_om + XD9 + ly_e + XD9 + r"Vậy $P\left(E\right) = \dfrac{n\left(E\right)}{n\left(\Omega\right)} = %s$." % ps(e, om))]),
            (hoi_f, _tex9(_Ps9(f, om)), ly_f + XD9 + r"Vậy $P\left(F\right) = \dfrac{n\left(F\right)}{n\left(\Omega\right)} = %s$." % ps(f, om))], 0, 0, dong)
    return cauTN


def L10_C9_B27_TH151_MC_A_01(socau, dang=1):
    """Tính xác suất bằng định nghĩa cổ điển trong phép thử đơn giản: chín kiểu bài _kieu_th151.

    CLAUDE 29/12/2026: thêm kiểu bài (trước chỉ có tổng hai con xúc xắc) - co Lan duyet lai.
    """
    return _xs9(socau, _kieu_th151(), dang)


# ==========================================================
# Bốn dạng còn thiếu hàm của chương 9 (Mapping đã khai từ trước).
# CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
# ==========================================================

def _so_tp(x, n=2):
    """Số thập phân theo cách viết Việt Nam (dấu phẩy), bỏ đuôi 0 thừa."""
    s = ("%%.%df" % n) % float(x)
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return s.replace(".", ",")


def L10_C9_B26_NB143_SA_A_01(socau):
    """Số phần tử của không gian mẫu: tám phép thử.

    CLAUDE 29/12/2026: thêm phép thử (trước chỉ có đồng xu, xúc xắc) - co Lan duyet lai.
    """
    HOI = r" Số phần tử của không gian mẫu $n(\Omega)$ bằng bao nhiêu?"

    def kieu(i):
        n = random.randint(2, 7)
        a, b = random.randint(3, 9), random.randint(3, 9)
        return [
            lambda: (r"Tung một đồng xu liên tiếp $%d$ lần và quan sát kết quả." % n, 2 ** n, r"Mỗi lần tung có $2$ kết quả nên $n(\Omega) = 2^{%d} = %d$." % (n, 2 ** n), [(2 * n, 6), (n * n, 7)]),
            lambda: (r"Gieo một con xúc xắc $%d$ lần liên tiếp và quan sát số chấm xuất hiện." % (n % 3 + 1), 6 ** (n % 3 + 1),
                     r"Mỗi lần gieo có $6$ kết quả nên $n(\Omega) = 6^{%d} = %d$." % (n % 3 + 1, 6 ** (n % 3 + 1)), [(6 * (n % 3 + 1), 6)]),
            lambda: (r"Tung một đồng xu và gieo một con xúc xắc, quan sát mặt đồng xu và số chấm xuất hiện.", 12, r"Đồng xu có $2$ kết quả, con xúc xắc có $6$ kết quả nên $n(\Omega) = 2\cdot 6 = 12$.", [(8, 6)]),
            lambda: (r"Một hộp có $%d$ tấm thẻ được đánh số từ $1$ đến $%d$. Rút ngẫu nhiên một tấm thẻ và xem số ghi trên thẻ." % (5 * a + b, 5 * a + b), 5 * a + b,
                     r"Có thể rút được một trong $%d$ tấm thẻ khác nhau nên $n(\Omega) = %d$." % (5 * a + b, 5 * a + b), [(5 * a + b - 1, 1), (5 * a + b + 1, 2)]),
            lambda: (r"Một đĩa tròn được chia thành $%d$ phần bằng nhau, đánh số từ $1$ đến $%d$. Quay mũi tên hai lần và ghi lại số ở phần mà mũi tên dừng lại trong từng lần." % (a, a), a * a,
                     r"Mỗi lần quay có $%d$ kết quả nên $n(\Omega) = %d\cdot %d = %d$." % (a, a, a, a * a), [(2 * a, 6), (a * (a - 1), 8)]),
            lambda: (r"Chọn ngẫu nhiên một bạn trong $%d$ bạn nam và một bạn trong $%d$ bạn nữ để ghép thành một đôi nhảy." % (a, b), a * b,
                     r"Có $%d$ cách chọn bạn nam và $%d$ cách chọn bạn nữ nên $n(\Omega) = %d\cdot %d = %d$." % (a, b, a, b, a * b), [(a + b, 6)]),
            lambda: (r"Chọn ngẫu nhiên một số tự nhiên có $%d$ chữ số." % (n % 3 + 1 if n % 3 else 2), 9 * 10 ** (n % 3 if n % 3 else 1),
                     r"Số các số tự nhiên có $%d$ chữ số là $9\cdot 10^{%d} = %d$ nên $n(\Omega) = %d$." % ((n % 3 + 1 if n % 3 else 2), (n % 3 if n % 3 else 1), *[9 * 10 ** (n % 3 if n % 3 else 1)] * 2), [(10 ** (n % 3 + 1 if n % 3 else 2), 9)]),
            lambda: (r"Chọn ngẫu nhiên cùng lúc hai học sinh từ một nhóm có $%d$ học sinh." % (a + 2), math.comb(a + 2, 2),
                     r"Mỗi kết quả là một cách chọn $2$ trong $%d$ học sinh nên $n(\Omega) = C_{%d}^{2} = %d$." % (a + 2, a + 2, math.comb(a + 2, 2)), [((a + 2) * (a + 1), 10), (2 * (a + 2), 6)]),
        ][i]()

    xoay, da_co, cau = _xoay9(8), set(), ""
    while len(da_co) < socau:
        de, kq, giai, sai = kieu(next(xoay))
        if de in da_co:
            continue
        da_co.add(de)
        gia_tri, ma = _ma9(kq, sai + [kq * 2, kq // 2, kq + 1, kq - 1])
        nhieu = [_gan9(x, ma, "%s") for x in _ba_nhieu9(kq, gia_tri, buoc=lambda t: kq + 10 * t)]
        cau += MC_SA_answer_const(de + HOI, kq, nhieu, giai, 0, 0, 2)
    return cau


def _phep_thu_liet_ke():
    """Các phép thử liệt kê được không gian mẫu: (đề, danh sách kết quả, {phát biểu: điều kiện}). Dùng cho TH150."""
    n, k = random.randint(8, 12), random.randint(2, 4)
    ten = random.sample(["M", "N", "P", "Q", "R"], 4)
    ten.sort()
    x = ten[0]
    return [
        (r"Tung một đồng xu liên tiếp hai lần, kí hiệu $S$ là mặt sấp và $N$ là mặt ngửa.", ["".join(y) for y in _day_SN(2)], {
            r"Kết quả hai lần tung giống nhau": lambda w: w[0] == w[1], r"Kết quả hai lần tung khác nhau": lambda w: w[0] != w[1],
            r"Có ít nhất một lần xuất hiện mặt ngửa": lambda w: "N" in w, r"Lần tung thứ nhất xuất hiện mặt sấp": lambda w: w[0] == "S",
            r"Lần tung thứ hai xuất hiện mặt sấp": lambda w: w[1] == "S"}),
        (r"Tung một đồng xu liên tiếp ba lần, kí hiệu $S$ là mặt sấp và $N$ là mặt ngửa.", ["".join(y) for y in _day_SN(3)], {
            r"Mặt ngửa xuất hiện đúng một lần": lambda w: w.count("N") == 1, r"Mặt ngửa xuất hiện đúng hai lần": lambda w: w.count("N") == 2,
            r"Cả ba lần xuất hiện cùng một mặt": lambda w: len(set(w)) == 1, r"Hai lần tung đầu tiên đều xuất hiện mặt sấp": lambda w: w[:2] == "SS",
            r"Lần tung đầu tiên và lần tung cuối cùng xuất hiện hai mặt khác nhau": lambda w: w[0] != w[2]}),
        (r"Gieo một con xúc xắc cân đối và đồng chất, quan sát số chấm xuất hiện.", list(range(1, 7)), {
            r"Số chấm xuất hiện là số nguyên tố": lambda v: v in (2, 3, 5), r"Số chấm xuất hiện là số chẵn": lambda v: v % 2 == 0,
            r"Số chấm xuất hiện lớn hơn $4$": lambda v: v > 4, r"Số chấm xuất hiện là ước của $6$": lambda v: 6 % v == 0,
            r"Số chấm xuất hiện không chia hết cho $3$": lambda v: v % 3 != 0}),
        (r"Một hộp có $%d$ tấm thẻ được đánh số từ $1$ đến $%d$. Rút ngẫu nhiên một tấm thẻ và xem số ghi trên thẻ." % (n, n), list(range(1, n + 1)), {
            r"Số ghi trên thẻ chia hết cho $%d$" % k: lambda v: v % k == 0, r"Số ghi trên thẻ là số lẻ": lambda v: v % 2 == 1,
            r"Số ghi trên thẻ là số nguyên tố": lambda v: v in (2, 3, 5, 7, 11), r"Số ghi trên thẻ nhỏ hơn $5$": lambda v: v < 5,
            r"Số ghi trên thẻ là số chính phương": lambda v: v in (1, 4, 9)}),
        (r"Chọn ngẫu nhiên hai bạn trong bốn bạn được kí hiệu là $%s$ để đi trực nhật." % "$, $".join(ten), [ten[i] + ten[j] for i in range(4) for j in range(i + 1, 4)], {
            r"Bạn $%s$ được chọn" % x: lambda w: x in w, r"Bạn $%s$ không được chọn" % x: lambda w: x not in w,
            r"Có đúng một trong hai bạn $%s$, $%s$ được chọn" % (ten[0], ten[1]): lambda w: (ten[0] in w) != (ten[1] in w),
            r"Có ít nhất một trong hai bạn $%s$, $%s$ được chọn" % (ten[0], ten[1]): lambda w: ten[0] in w or ten[1] in w}),
    ]


def L10_C9_B26_TH150_MC_A_01(socau, dang=1):
    r"""Mô tả biến cố bằng tập hợp trong các thí nghiệm đơn giản: năm phép thử _phep_thu_liet_ke.

    Phương án nhiễu là các tập hợp khác của cùng phép thử. CLAUDE 29/12/2026: thêm phép thử - co Lan duyet lai.
    """
    def tap(ds):
        return r"\{%s\}" % "; ".join(str(x) for x in ds)

    xoay, da_co, cauTN = _xoay9(5), set(), ""
    while len(da_co) < socau:
        mo, om, bc = _phep_thu_liet_ke()[next(xoay)]
        mo_ta = random.choice(list(bc))
        if (mo, mo_ta) in da_co:
            continue
        da_co.add((mo, mo_ta))
        dung = "$A = %s$" % tap([x for x in om if bc[mo_ta](x)])
        gia_tri, ma = _ma9(dung, [("$A = %s$" % tap([x for x in om if f(x)]), 7) for k, f in bc.items() if k != mo_ta])
        doi = "$A = %s$" % tap([x for x in om if not bc[mo_ta](x)])
        nhieu = [_gan9(x, ma, "%s") for x in gia_tri if x != doi] + [loi(8, doi)]        # tập các kết quả KHÔNG thuận lợi: mã 08
        debai = mo + r" Không gian mẫu là $\Omega = %s$. Gọi $A$ là biến cố ``%s''. Khẳng định nào sau đây \textbf{đúng}?" % (tap(om), mo_ta)
        giai = r"Xét từng phần tử của $\Omega = %s$, giữ lại các kết quả làm cho biến cố ``%s'' xảy ra, ta được" % (tap(om), mo_ta) + XD9 + dung + "."
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C9_B26_TH150_SA_A_01(socau):
    r"""Số phần tử của biến cố: hai con xúc xắc (sáu điều kiện) và các phép thử _phep_thu_liet_ke.

    CLAUDE 29/12/2026: thêm điều kiện và phép thử (trước chỉ có hai con xúc xắc) - co Lan duyet lai.
    """
    def xuc_xac():
        s, k, d = random.randint(4, 10), random.randint(3, 5), random.randint(1, 3)
        mo_ta, f = random.choice([
            (r"Tổng số chấm trên hai con xúc xắc bằng $%d$" % s, lambda a, b: a + b == s),
            (r"Tổng số chấm trên hai con xúc xắc là số chia hết cho $%d$" % k, lambda a, b: (a + b) % k == 0),
            (r"Số chấm trên hai con xúc xắc hơn kém nhau $%d$ đơn vị" % d, lambda a, b: abs(a - b) == d),
            (r"Tích số chấm trên hai con xúc xắc bằng $%d$" % (2 * s), lambda a, b: a * b == 2 * s),
            (r"Số chấm trên con xúc xắc thứ nhất gấp đôi số chấm trên con xúc xắc thứ hai", lambda a, b: a == 2 * b),
            (r"Tổng số chấm trên hai con xúc xắc không vượt quá $%d$" % k, lambda a, b: a + b <= k)])
        cap = [c for c in _hai_xuc_xac() if f(*c)]
        if not cap:
            return xuc_xac()
        # mã lỗi: 02 đếm (a; b) và (b; a) là một; 08 đếm các kết quả không thuận lợi
        khong_thu_tu = len({tuple(sorted(c)) for c in cap}) if set(cap) == {(b, a) for a, b in cap} else len(cap)
        return (r"Gieo đồng thời hai con xúc xắc cân đối và đồng chất.", mo_ta, len(cap),
                r"Mỗi kết quả là một cặp $(a; b)$ với $a$, $b$ lần lượt là số chấm trên con thứ nhất và con thứ hai." + XD9
                + r"Các kết quả thuận lợi cho $A$ là: %s." % _liet_ke9(cap), [(khong_thu_tu, 2), (36 - len(cap), 8)])

    def liet_ke(i):
        mo, om, bc = _phep_thu_liet_ke()[i]
        mo_ta = random.choice(list(bc))
        ds = [str(x) for x in om if bc[mo_ta](x)]
        return mo, mo_ta, len(ds), r"Các kết quả thuận lợi cho $A$ là: $%s$." % "$; $".join(ds), [(len(om) - len(ds), 8)]

    kieu = [xuc_xac, xuc_xac, xuc_xac, lambda: liet_ke(1), lambda: liet_ke(3), lambda: liet_ke(4)]
    xoay, da_co, cau = _xoay9(len(kieu)), set(), ""
    while len(da_co) < socau:
        mo, mo_ta, kq, giai, sai = kieu[next(xoay)]()
        if (mo, mo_ta) in da_co:
            continue
        da_co.add((mo, mo_ta))
        debai = mo + r" Gọi $A$ là biến cố ``%s''. Tính số phần tử $n(A)$ của biến cố $A$." % mo_ta
        giai += XD9 + r"Vậy $n(A) = %d$." % kq
        gia_tri, ma = _ma9(kq, sai + [2 * kq, kq + 1, kq - 1])
        nhieu = [_gan9(x, ma, "%s") for x in _ba_nhieu9(kq, gia_tri, buoc=lambda t: kq + 2 * t)]
        cau += MC_SA_answer_const(debai, kq, nhieu, giai, 0, 0, 2)
    return cau


def L10_C9_B27_TH152_SA_A_01(socau):
    """Trả lời ngắn, cùng các kiểu bài với TH152_MC_A.

    CLAUDE 29/12/2026: thêm kiểu bài (trước chỉ có số không chia hết cho k) - co Lan duyet lai.
    """
    return _xs9(socau, _kieu_th152(), 2)


# =====================================================================
# BỔ SUNG 02/01/2027 - các dạng còn thiếu khi đối chiếu SGK, SBT (Kết nối tri thức), cô Lan duyệt bảng dạng 01/01/2027.
# Chỉ lấy ý tưởng dạng bài; lời, số liệu, bối cảnh viết mới. Mã lỗi dùng lại mã sẵn có của đơn vị.
# =====================================================================
import itertools

from cach_hoi import mot_cach as mot_cach9      # chọn ngẫu nhiên một cách viết câu dẫn


def _so9(socau, cac_kieu, dang):
    """Sinh socau câu có đáp số là số nguyên. Mỗi kiểu trả (đề, đáp số, các giá trị nhiễu, lời giải). dang 1: trắc nghiệm; 2: trả lời ngắn."""
    xoay, da_co, cau, thu = _xoay9(len(cac_kieu)), set(), "", 0
    while len(da_co) < socau:
        thu += 1
        if thu > 400 * socau:
            raise CauHongError("Chuong 9: khong sinh du %d cau khac nhau" % socau)
        de, kq, nhieu, giai = cac_kieu[next(xoay)]()
        gt, ma = _ma9(kq, nhieu + [kq + 1, kq - 1, kq + 2, kq + 3], uu_tien=dang == 2)
        gt = [x for x in gt if x > 0]
        if de in da_co or kq <= 0 or (dang == 2 and len(str(kq)) > 4):
            continue
        da_co.add(de)
        cau += MC_SA_answer_text(de, "$%d$" % kq, [_gan9(x, ma) for x in gt[:3]], giai, 0, 0, dang)
    return cau


def _tap9(ds):
    """Tập hợp các kết quả viết kiểu {1; 2; 3}."""
    return r"\{%s\}" % "; ".join(str(x) for x in ds)


def _nguyen_to9(x):
    return x > 1 and all(x % k for k in range(2, x))


# ---------- TH150_A_02: biến cố của phép thử ghép, biến cố có chữ "hoặc" ----------
def _n_xu_xuc_xac():
    mat = random.choice([r"sấp", r"ngửa"])
    ten, f = random.choice([(r"chia hết cho $3$", lambda x: x % 3 == 0), (r"là số chẵn", lambda x: x % 2 == 0), (r"lớn hơn $4$", lambda x: x > 4),
                            (r"là số lẻ", lambda x: x % 2), (r"nhỏ hơn $3$", lambda x: x < 3), (r"bằng $6$", lambda x: x == 6)])
    hoac = random.random() < 0.7
    k = len([x for x in range(1, 7) if f(x)])
    de = (r"Tung một đồng xu và gieo một con xúc xắc. Gọi $A$ là biến cố: ``Đồng xu xuất hiện mặt %s %s số chấm trên con xúc xắc %s''. Tính số phần tử $n(A)$ của biến cố $A$."
          % (mat, r"hoặc" if hoac else r"và", ten))
    if hoac:
        giai = (r"Đồng xu xuất hiện mặt %s: có $6$ kết quả (ứng với $6$ mặt của con xúc xắc)." % mat
                + XD9 + r"Đồng xu xuất hiện mặt còn lại và số chấm %s: có $%d$ kết quả." % (ten, k)
                + XD9 + r"Vậy $n(A) = 6 + %d = %d$." % (k, 6 + k))
        return de, 6 + k, [(6 + 2 * k, 3), (k, 3), (6, 3), (12 - 6 - k, 3)], giai
    return (de, k, [(2 * k, 3), (6 + k, 3), (k + 1, 3)],
            r"Đồng xu chỉ có $1$ cách xuất hiện mặt %s; số chấm %s có $%d$ cách." % (mat, ten, k) + XD9 + r"Vậy $n(A) = 1\cdot %d = %d$." % (k, k))


def _n_the_mau():
    mau = random.sample([r"xanh dương", r"đỏ", r"vàng", r"trắng", r"tím"], random.randint(2, 4))
    n = random.randint(5, 10)
    m, ten, f = mau[0], *random.choice([(r"ghi số chẵn", lambda x: x % 2 == 0), (r"ghi số lẻ", lambda x: x % 2), (r"ghi số chia hết cho $3$", lambda x: x % 3 == 0)])
    k = len([x for x in range(1, n + 1) if f(x)])
    de = (r"Một hộp có $%d$ tấm thẻ gồm các màu: %s; mỗi màu có $%d$ thẻ đánh số từ $1$ đến $%d$. Rút ngẫu nhiên một tấm thẻ. Gọi $A$ là biến cố: ``Rút được thẻ màu %s hoặc thẻ %s''. Tính số phần tử $n(A)$ của biến cố $A$."
          % (n * len(mau), r", ".join(mau), n, n, m, ten))
    t = n + (len(mau) - 1) * k
    giai = (r"Có $%d$ thẻ màu %s." % (n, m) + XD9 + r"Trong $%d$ màu còn lại, mỗi màu có $%d$ thẻ %s nên có $%d\cdot %d = %d$ thẻ." % (len(mau) - 1, k, ten, len(mau) - 1, k, (len(mau) - 1) * k)
            + XD9 + r"Vậy $n(A) = %d + %d = %d$." % (n, (len(mau) - 1) * k, t))
    return de, t, [(n + len(mau) * k, 3), (k, 3), (len(mau) * k, 3), (n + k, 3)], giai


def _n_hai_xuc_xac_hoac():
    m = random.randint(1, 6)
    kieu = random.randint(0, 2)
    if kieu == 0:
        ten, f = r"Có ít nhất một con xúc xắc xuất hiện mặt $%d$ chấm" % m, lambda a, b: m in (a, b)
        sai = [(12, 3), (10, 3), (6, 2)]
    elif kieu == 1:
        s = random.randint(3, 5)
        ten, f = r"Tổng số chấm trên hai con xúc xắc bằng $%d$ hoặc bằng $%d$" % (s, s + 5), lambda a, b: a + b in (s, s + 5)
        sai = [(s - 1, 3), (7 - s + 1, 3), (2, 3)]
    else:
        ten, f = r"Số chấm trên hai con xúc xắc bằng nhau hoặc có tổng bằng $%d$" % (2 * m if 2 <= m <= 5 else 6), lambda a, b: a == b or a + b == (2 * m if 2 <= m <= 5 else 6)
        sai = [(6, 3), (6 + len([1 for c in _hai_xuc_xac() if sum(c) == (2 * m if 2 <= m <= 5 else 6)]), 3)]
    cap = [c for c in _hai_xuc_xac() if f(*c)]
    de = r"Gieo đồng thời hai con xúc xắc. Gọi $A$ là biến cố: ``%s''. Tính số phần tử $n(A)$ của biến cố $A$." % ten
    return de, len(cap), sai, r"Các kết quả thuận lợi cho $A$ là: %s." % _liet_ke9(cap) + XD9 + r"Vậy $n(A) = %d$." % len(cap)


def _n_hai_dia():
    a, b = random.randint(3, 6), random.randint(3, 6)
    s = random.randint(4, a + b - 1)
    kieu = random.random() < 0.5
    cap = [(x, y) for x in range(1, a + 1) for y in range(1, b + 1) if (x + y == s if kieu else x > y)]
    de = (r"Đĩa thứ nhất được chia thành $%d$ phần đánh số từ $1$ đến $%d$, đĩa thứ hai được chia thành $%d$ phần đánh số từ $1$ đến $%d$. Quay mũi tên trên mỗi đĩa một lần. Gọi $A$ là biến cố: ``%s''. Tính số phần tử $n(A)$ của biến cố $A$."
          % (a, a, b, b, r"Tổng hai số nhận được bằng $%d$" % s if kieu else r"Số nhận được ở đĩa thứ nhất lớn hơn số nhận được ở đĩa thứ hai"))
    return (de, len(cap), [(a * b - len(cap), 3), (a * b, 1), ((len(cap) + 1) // 2, 2) if kieu else (a * b // 2, 3)],
            r"Viết mỗi kết quả dưới dạng $(x;y)$, trong đó $x$ là số ở đĩa thứ nhất, $y$ là số ở đĩa thứ hai." + XD9 + r"Các kết quả thuận lợi cho $A$ là: %s." % _liet_ke9(cap)
            + XD9 + r"Vậy $n(A) = %d$." % len(cap))


GHEP9 = [_n_xu_xuc_xac, _n_the_mau, _n_hai_xuc_xac_hoac, _n_hai_dia]


def L10_C9_B26_TH150_MC_A_02(socau, dang=1):
    """Số phần tử của biến cố trong phép thử ghép hai dụng cụ, biến cố có chữ "hoặc"; bốn kiểu bài GHEP9.

    CLAUDE THEM 02/01/2027 - đối chiếu SGK 9.3, 9.17; SBT 9.2, 9.3, co Lan duyet bang dang.
    """
    return _so9(socau, GHEP9, dang)


def L10_C9_B26_TH150_SA_A_02(socau):
    """Trả lời ngắn, cùng bốn kiểu bài GHEP9 với TH150_MC_A_02.

    CLAUDE THEM 02/01/2027 - co Lan duyet bang dang.
    """
    return _so9(socau, GHEP9, 2)


# ---------- TH150_B: tập hợp mô tả biến cố đối ----------
def _phep_thu_so9():
    """(lời dẫn, không gian mẫu, [(phát biểu, tập hợp)])"""
    if random.random() < 0.4:
        n, mo = 6, r"Gieo một con xúc xắc và quan sát số chấm xuất hiện."
        ten = r"Số chấm xuất hiện"
    else:
        n = random.randint(8, 12)
        mo, ten = random.choice([(r"Một hộp có $%d$ tấm thẻ đánh số từ $1$ đến $%d$. Rút ngẫu nhiên một tấm thẻ và quan sát số ghi trên thẻ." % (n, n), r"Số ghi trên thẻ"),
                                 (r"Một đĩa tròn được chia thành $%d$ phần bằng nhau, đánh số từ $1$ đến $%d$. Quay mũi tên một lần và quan sát số ở phần mà mũi tên dừng lại." % (n, n), r"Số nhận được")])
    om = list(range(1, n + 1))
    k, c = random.randint(3, n - 1), random.randint(3, 4)
    dk = [(r"là số nguyên tố", _nguyen_to9), (r"là số chẵn", lambda x: x % 2 == 0), (r"chia hết cho $%d$" % c, lambda x: x % c == 0), (r"lớn hơn $%d$" % k, lambda x: x > k),
          (r"không lớn hơn $%d$" % k, lambda x: x <= k), (r"là ước của $%d$" % n, lambda x: n % x == 0), (r"là số lẻ lớn hơn $1$", lambda x: x % 2 and x > 1)]
    t, f = random.choice(dk)
    return mo, om, r"%s %s" % (ten, t), [x for x in om if f(x)]


def L10_C9_B26_TH150_MC_B_01(socau, dang=1):
    """Tìm tập hợp mô tả biến cố đối của một biến cố.

    CLAUDE THEM 02/01/2027 - đối chiếu SGK Luyện tập 2, 9.1, 9.2, co Lan duyet bang dang.
    """
    da_co, cau = set(), ""
    while len(da_co) < socau:
        mo, om, ten, A = _phep_thu_so9()
        doi = [x for x in om if x not in A]
        de = mo + r" Gọi $A$ là biến cố: ``%s''. " % ten + mot_cach9(
            r"Biến cố đối $\overline{A}$ được mô tả bởi tập hợp nào sau đây? || Tập hợp nào sau đây mô tả biến cố đối $\overline{A}$ của $A$? || Tập hợp các kết quả thuận lợi cho biến cố $\overline{A}$ là")
        bot = [x for x in doi if x != doi[-1]] if len(doi) > 1 else om
        them = sorted(doi + [A[0]])
        if de in da_co or len(A) < 2 or len(doi) < 2 or len({tuple(A), tuple(bot), tuple(them), tuple(doi)}) < 4:
            continue
        da_co.add(de)
        nhieu = [loi(3, r"$\overline{A} = %s$" % _tap9(A)), loi(3, r"$\overline{A} = %s$" % _tap9(bot)), loi(3, r"$\overline{A} = %s$" % _tap9(them))]
        giai = (r"Không gian mẫu là $\Omega = %s$." % _tap9(om) + XD9 + r"Biến cố $A$ được mô tả bởi tập hợp $%s$." % _tap9(A)
                + XD9 + r"Biến cố đối $\overline{A}$ gồm các phần tử của $\Omega$ không thuộc $A$, vậy $\overline{A} = %s$." % _tap9(doi))
        cau += MC_SA_answer_text(de, r"$\overline{A} = %s$" % _tap9(doi), nhieu, giai, 0, 0, dang)
    return cau


def L10_C9_B26_TH150_SA_B_01(socau):
    """Trả lời ngắn: số phần tử của biến cố đối.

    CLAUDE THEM 02/01/2027 - co Lan duyet bang dang.
    """
    def kieu():
        while True:
            mo, om, ten, A = _phep_thu_so9()
            d = len(om) - len(A)
            if len(A) >= 1 and d >= 1 and d != len(A):
                break
        de = mo + r" Gọi $A$ là biến cố: ``%s''. Biến cố đối $\overline{A}$ có bao nhiêu kết quả thuận lợi?" % ten
        giai = (r"Không gian mẫu có $%d$ phần tử. Biến cố $A$ được mô tả bởi tập hợp $%s$, có $%d$ phần tử." % (len(om), _tap9(A), len(A))
                + XD9 + r"Vậy số kết quả thuận lợi cho $\overline{A}$ là $%d - %d = %d$." % (len(om), len(A), d))
        return de, d, [(len(A), 3), (len(om), 1)], giai
    return _so9(socau, [kieu], 2)


# ---------- NB147_A_02: cặp biến cố đối khi phép thử có từ ba khả năng ----------
DOI9 = [
    (r"Hai đội bóng $X$ và $Y$ thi đấu một trận; trận đấu có thể kết thúc với tỉ số hoà.",
     [(r"Đội $X$ thắng", r"Đội $X$ không thắng"), (r"Trận đấu có tỉ số hoà", r"Có một đội thắng"), (r"Đội $Y$ thua", r"Đội $Y$ không thua")],
     [(r"Đội $X$ thắng", r"Đội $Y$ thắng"), (r"Đội $X$ thắng", r"Trận đấu có tỉ số hoà"), (r"Đội $Y$ thắng", r"Đội $Y$ thua"), (r"Đội $X$ thua", r"Trận đấu có tỉ số hoà")]),
    (r"Một hộp có các viên bi xanh, đỏ, vàng, mỗi màu có ít nhất một viên. Lấy ngẫu nhiên một viên bi.",
     [(r"Lấy được bi xanh", r"Lấy được bi đỏ hoặc bi vàng"), (r"Lấy được bi đỏ", r"Không lấy được bi đỏ"), (r"Lấy được bi vàng", r"Lấy được bi xanh hoặc bi đỏ")],
     [(r"Lấy được bi xanh", r"Lấy được bi đỏ"), (r"Lấy được bi đỏ", r"Lấy được bi vàng"), (r"Lấy được bi xanh", r"Lấy được bi vàng"), (r"Lấy được bi xanh hoặc bi đỏ", r"Lấy được bi đỏ hoặc bi vàng")]),
    (r"Gieo một con xúc xắc và quan sát số chấm xuất hiện.",
     [(r"Số chấm lớn hơn $4$", r"Số chấm không lớn hơn $4$"), (r"Số chấm là số chẵn", r"Số chấm là số lẻ"), (r"Số chấm nhỏ hơn $3$", r"Số chấm lớn hơn $2$")],
     [(r"Số chấm lớn hơn $4$", r"Số chấm nhỏ hơn $4$"), (r"Số chấm là số nguyên tố", r"Số chấm là số chẵn lớn hơn $2$"), (r"Số chấm là số nguyên tố", r"Số chấm là số lẻ"),
      (r"Số chấm bằng $1$", r"Số chấm bằng $6$")]),
    (r"Chọn ngẫu nhiên hai bạn từ một nhóm có $5$ bạn nam và $4$ bạn nữ.",
     [(r"Hai bạn được chọn cùng là nam", r"Có ít nhất một bạn nữ được chọn"), (r"Hai bạn được chọn cùng giới tính", r"Hai bạn được chọn khác giới tính"), (r"Hai bạn được chọn cùng là nữ", r"Có ít nhất một bạn nam được chọn")],
     [(r"Hai bạn được chọn cùng là nam", r"Hai bạn được chọn cùng là nữ"), (r"Hai bạn được chọn cùng là nam", r"Có đúng một bạn nữ được chọn"),
      (r"Hai bạn được chọn cùng là nữ", r"Có đúng một bạn nữ được chọn"), (r"Có ít nhất một bạn nam được chọn", r"Có ít nhất một bạn nữ được chọn")]),
    (r"Tung một đồng xu hai lần liên tiếp và quan sát các mặt xuất hiện.",
     [(r"Cả hai lần xuất hiện mặt ngửa", r"Có ít nhất một lần xuất hiện mặt sấp"), (r"Hai lần xuất hiện cùng một mặt", r"Hai lần xuất hiện hai mặt khác nhau"), (r"Cả hai lần xuất hiện mặt sấp", r"Có ít nhất một lần xuất hiện mặt ngửa")],
     [(r"Cả hai lần xuất hiện mặt ngửa", r"Cả hai lần xuất hiện mặt sấp"), (r"Cả hai lần xuất hiện mặt ngửa", r"Có đúng một lần xuất hiện mặt ngửa"),
      (r"Có ít nhất một lần xuất hiện mặt ngửa", r"Có ít nhất một lần xuất hiện mặt sấp"), (r"Lần thứ nhất xuất hiện mặt ngửa", r"Lần thứ hai xuất hiện mặt sấp")]),
]


def L10_C9_B26_NB147_MC_A_02(socau, dang=1):
    """Nhận ra cặp biến cố đối của nhau; các cặp sai là cặp không cùng xảy ra nhưng chưa phải biến cố đối, hoặc có thể cùng xảy ra.

    CLAUDE THEM 02/01/2027 - đối chiếu SGK 9.4, 9.13, co Lan duyet bang dang.
    """
    xoay, da_co, cau = _xoay9(len(DOI9)), set(), ""
    while len(da_co) < socau:
        mo, dung, sai = DOI9[next(xoay)]
        d, ss = random.choice(dung), random.sample(sai, 3)
        if (mo, d, tuple(ss)) in da_co:
            continue
        da_co.add((mo, d, tuple(ss)))
        viet = lambda c: r"``%s'' và ``%s''" % c
        de = mo + " " + mot_cach9(r"Cặp biến cố nào sau đây là hai biến cố đối của nhau? || Trong các cặp biến cố sau, cặp nào gồm hai biến cố đối của nhau? || Hai biến cố nào sau đây là hai biến cố đối?")
        giai = (r"Hai biến cố là đối của nhau khi chúng không thể cùng xảy ra và luôn có đúng một trong hai biến cố xảy ra."
                + XD9 + r"Với hai biến cố ``%s'' và ``%s'', mỗi kết quả của phép thử thuận lợi cho đúng một biến cố nên đây là hai biến cố đối." % d
                + XD9 + r"Ở mỗi cặp còn lại, có kết quả không thuận lợi cho biến cố nào, hoặc có kết quả thuận lợi cho cả hai biến cố.")
        cau += MC_SA_answer_text(de, viet(d), [loi(1, viet(x)) for x in ss], giai, 0, 0, dang)
    return cau


# ---------- TH151_B: lấy từ hai, ba hộp khác nhau ----------
def _b_hai_hop_the():
    a, b = random.randint(4, 8), random.randint(4, 8)
    kieu = random.randint(0, 3)
    s = random.randint(5, a + b - 2)
    ten, f = [(r"tổng hai số ghi trên hai thẻ bằng $%d$" % s, lambda x, y: x + y == s), (r"tích hai số ghi trên hai thẻ là số lẻ", lambda x, y: x * y % 2),
              (r"hai thẻ rút ra ghi hai số bằng nhau", lambda x, y: x == y), (r"số ghi trên thẻ lấy từ hộp $I$ lớn hơn số ghi trên thẻ lấy từ hộp $II$", lambda x, y: x > y)][kieu]
    cap = [(x, y) for x in range(1, a + 1) for y in range(1, b + 1) if f(x, y)]
    t, om = len(cap), a * b
    de = (r"Hộp $I$ có $%d$ thẻ đánh số từ $1$ đến $%d$, hộp $II$ có $%d$ thẻ đánh số từ $1$ đến $%d$. Rút ngẫu nhiên từ mỗi hộp một thẻ. Tính xác suất để %s." % (a, a, b, b, ten))
    giai = (r"Hộp $I$ có $%d$ cách rút, hộp $II$ có $%d$ cách rút nên $n(\Omega) = %d\cdot %d = %d$." % (a, b, a, b, om)
            + XD9 + r"Viết mỗi kết quả dưới dạng $(x;y)$, trong đó $x$ là số lấy từ hộp $I$, $y$ là số lấy từ hộp $II$. Các kết quả thuận lợi là: %s, có $%d$ kết quả." % (_liet_ke9(cap), t))
    return de, t, om, [(_Ps9(t, a + b) if t < a + b else _Ps9(1, 2), 2), (1 - _Ps9(t, om), 6), (_Ps9(t, math.comb(a + b, 2)), 2), (_Ps9(1, a + b - 1), 3) if kieu == 0 else _Ps9(1, 2)], giai


def _b_hai_hop_bi():
    a, b, c, d = [random.randint(2, 7) for _ in range(4)]
    cung = random.random() < 0.5
    om = (a + b) * (c + d)
    t = a * c + b * d if cung else a * d + b * c
    x, y = (a * c, b * d) if cung else (a * d, b * c)
    mau = random.choice([(r"Hộp thứ nhất có $%d$ viên bi xanh và $%d$ viên bi đỏ, hộp thứ hai có $%d$ viên bi xanh và $%d$ viên bi đỏ. Lấy ngẫu nhiên từ mỗi hộp một viên bi.", r"hai viên bi lấy ra", r"màu", r"viên bi xanh", r"viên bi đỏ"),
                         (r"Tổ 1 có $%d$ nam và $%d$ nữ, tổ 2 có $%d$ nam và $%d$ nữ. Chọn ngẫu nhiên mỗi tổ một bạn đi trực nhật.", r"hai bạn được chọn", r"giới tính", r"bạn nam", r"bạn nữ"),
                         (r"Giỏ thứ nhất có $%d$ quả táo và $%d$ quả cam, giỏ thứ hai có $%d$ quả táo và $%d$ quả cam. Lấy ngẫu nhiên từ mỗi giỏ một quả.", r"hai quả lấy ra", r"loại", r"quả táo", r"quả cam")])
    de = mau[0] % (a, b, c, d) + r" Tính xác suất để %s %s %s." % (mau[1], r"cùng" if cung else r"khác", mau[2])
    giai = (r"$n(\Omega) = (%d + %d)\cdot (%d + %d) = %d$." % (a, b, c, d, om)
            + XD9 + (r"Cả hai đều là %s: $%d\cdot %d = %d$ kết quả; cả hai đều là %s: $%d\cdot %d = %d$ kết quả." % (mau[3], a, c, x, mau[4], b, d, y) if cung else
                     r"Lần lượt là %s và %s: $%d\cdot %d = %d$ kết quả; lần lượt là %s và %s: $%d\cdot %d = %d$ kết quả." % (mau[3], mau[4], a, d, x, mau[4], mau[3], b, c, y))
            + XD9 + r"Số kết quả thuận lợi là $%d + %d = %d$." % (x, y, t))
    return de, t, om, [(1 - _Ps9(t, om), 6), (_Ps9(x, om), 1), (_Ps9(y, om), 1), (_Ps9(t, math.comb(a + b + c + d, 2)), 2)], giai


def _b_ba_hop():
    n = random.randint(3, 5)
    kieu = random.randint(0, 2)
    bo = list(itertools.product(range(1, n + 1), repeat=3))
    if kieu == 0:
        s = random.randint(4, 7)
        ten, ds = r"tổng ba số ghi trên ba thẻ bằng $%d$" % s, [x for x in bo if sum(x) == s]
        ly = r"Các kết quả thuận lợi là: %s." % "; ".join("$(%d;%d;%d)$" % x for x in ds)
    elif kieu == 1:
        ten, ds = r"ba thẻ rút ra ghi ba số giống nhau", [x for x in bo if len(set(x)) == 1]
        ly = r"Các kết quả thuận lợi là: %s." % "; ".join("$(%d;%d;%d)$" % x for x in ds)
    else:
        ten, ds = r"ba thẻ rút ra ghi ba số đôi một khác nhau", [x for x in bo if len(set(x)) == 3]
        ly = r"Hộp thứ nhất có $%d$ cách, hộp thứ hai còn $%d$ cách, hộp thứ ba còn $%d$ cách, được $%d\cdot %d\cdot %d = %d$ kết quả thuận lợi." % (n, n - 1, n - 2, n, n - 1, n - 2, len(ds))
    om, t = n ** 3, len(ds)
    de = r"Có ba hộp, mỗi hộp đựng $%d$ thẻ đánh số từ $1$ đến $%d$. Rút ngẫu nhiên từ mỗi hộp một thẻ. Tính xác suất để %s." % (n, n, ten)
    return de, t, om, [(_Ps9(t, 3 * n) if t < 3 * n else _Ps9(1, 2), 2), (1 - _Ps9(t, om), 6), (_Ps9(1, n), 2) if kieu else (_Ps9(1, 3 * n - 2), 3), _Ps9(1, om)], \
        r"Mỗi hộp có $%d$ cách rút nên $n(\Omega) = %d^{3} = %d$." % (n, n, om) + XD9 + ly + (r" Có $%d$ kết quả." % t if kieu < 2 else "")


HOP9 = [_b_hai_hop_the, _b_hai_hop_bi, _b_ba_hop]


def L10_C9_B27_TH151_MC_B_01(socau, dang=1):
    """Xác suất khi lấy ngẫu nhiên từ mỗi hộp (tổ, giỏ) một phần tử; ba kiểu bài HOP9.

    CLAUDE THEM 02/01/2027 - đối chiếu SGK Ví dụ 5 Bài 27, 9.18; SBT 9.5, 9.6, 9.10, co Lan duyet bang dang.
    """
    return _xs9(socau, HOP9, dang)


def L10_C9_B27_TH151_SA_B_01(socau):
    """Trả lời ngắn, cùng ba kiểu bài HOP9 với TH151_MC_B.

    CLAUDE THEM 02/01/2027 - co Lan duyet bang dang.
    """
    return _xs9(socau, HOP9, 2)


# ---------- TH151_A_02: đồng xu và xúc xắc, hai xúc xắc ----------
def _a_xu_xuc_xac():
    mat = random.choice([r"sấp", r"ngửa"])
    ten, f = random.choice([(r"là số chẵn", lambda x: x % 2 == 0), (r"chia hết cho $3$", lambda x: x % 3 == 0), (r"lớn hơn $2$", lambda x: x > 2), (r"là số nguyên tố", _nguyen_to9), (r"nhỏ hơn $5$", lambda x: x < 5)])
    k = len([x for x in range(1, 7) if f(x)])
    hoac = random.random() < 0.5
    t = 6 + k if hoac else k
    de = (r"Tung một đồng xu cân đối và gieo một con xúc xắc cân đối. Tính xác suất để đồng xu xuất hiện mặt %s %s số chấm trên con xúc xắc %s." % (mat, r"hoặc" if hoac else r"và", ten))
    giai = (r"Đồng xu có $2$ kết quả, con xúc xắc có $6$ kết quả nên $n(\Omega) = 2\cdot 6 = 12$." + XD9
            + (r"Đồng xu xuất hiện mặt %s: có $6$ kết quả. Đồng xu xuất hiện mặt kia và số chấm %s: có $%d$ kết quả. Có tất cả $6 + %d = %d$ kết quả thuận lợi." % (mat, ten, k, k, t) if hoac else
               r"Đồng xu xuất hiện mặt %s và số chấm %s: có $1\cdot %d = %d$ kết quả thuận lợi." % (mat, ten, k, k)))
    return de, t, 12, [(_Ps9(t, 8) if t < 8 else _Ps9(6 + 2 * k, 12) if 6 + 2 * k < 12 else _Ps9(k, 12), 2 if t < 8 else 1), (1 - _Ps9(t, 12), 6), (_Ps9(k, 6), 1)], giai


def _a_hai_xuc_xac():
    k = random.randint(3, 6)
    m = random.choice([4, 6, 12])
    ten, f = random.choice([
        (r"tích số chấm xuất hiện trên hai con xúc xắc bằng $%d$" % m, lambda a, b: a * b == m),
        (r"tích số chấm xuất hiện trên hai con xúc xắc là số lẻ", lambda a, b: a * b % 2),
        (r"số chấm xuất hiện trên cả hai con xúc xắc đều nhỏ hơn $%d$" % k, lambda a, b: a < k and b < k),
        (r"tổng số chấm xuất hiện trên hai con xúc xắc là số nguyên tố", lambda a, b: _nguyen_to9(a + b)),
        (r"tổng số chấm xuất hiện trên hai con xúc xắc chia hết cho $%d$" % min(k, 5), lambda a, b: (a + b) % min(k, 5) == 0),
        (r"số chấm xuất hiện trên một con xúc xắc gấp đôi số chấm xuất hiện trên con xúc xắc còn lại", lambda a, b: a == 2 * b or b == 2 * a)])
    cap = [c for c in _hai_xuc_xac() if f(*c)]
    t = len(cap)
    nua = len([c for c in cap if c[0] <= c[1]])
    return (r"Gieo đồng thời hai con xúc xắc cân đối và đồng chất. Tính xác suất để %s." % ten, t, 36,
            [(_Ps9(nua, 36), 4), (_Ps9(nua, 21), 4), (1 - _Ps9(t, 36), 6), (_Ps9(t, 12), 2) if t < 12 else _Ps9(t - 1, 36)],
            LY_36 + XD9 + r"Các kết quả thuận lợi là: %s, có $%d$ kết quả." % (_liet_ke9(cap), t))


XUC_XAC9 = [_a_xu_xuc_xac, _a_hai_xuc_xac, _a_hai_xuc_xac]


def L10_C9_B27_TH151_MC_A_02(socau, dang=1):
    """Xác suất khi tung đồng xu và gieo xúc xắc; gieo hai xúc xắc với điều kiện về tích, tổng, từng con.

    CLAUDE THEM 02/01/2027 - đối chiếu SGK 9.5, 9.9, 9.15; SBT 9.4, co Lan duyet bang dang.
    """
    return _xs9(socau, XUC_XAC9, dang)


def L10_C9_B27_TH151_SA_A_02(socau):
    """Trả lời ngắn, cùng các kiểu bài với TH151_MC_A_02.

    CLAUDE THEM 02/01/2027 - co Lan duyet bang dang.
    """
    return _xs9(socau, XUC_XAC9, 2)


# ---------- TH154_A_02: sơ đồ hình cây, tình huống đời sống ----------
CON9 = [  # (đúng một, đúng j, ít nhất một, nhánh gồm toàn giới còn lại, con đầu lòng)
    (r"gia đình đó có đúng một người con trai", r"gia đình đó có đúng $%d$ người con trai", r"gia đình đó có ít nhất một người con trai",
     r"Chỉ có $1$ nhánh gồm toàn con gái (không có con trai) nên có $%d - 1 = %d$ kết quả thuận lợi.", r"con đầu lòng của gia đình đó là con trai"),
    (r"gia đình đó có đúng một người con gái", r"gia đình đó có đúng $%d$ người con gái", r"gia đình đó có ít nhất một người con gái",
     r"Chỉ có $1$ nhánh gồm toàn con trai (không có con gái) nên có $%d - 1 = %d$ kết quả thuận lợi.", r"con đầu lòng của gia đình đó là con gái"),
]


def _c_con_trai_gai():
    n = random.choice([3, 4])
    mot, dung, it, toan, dau = random.choice(CON9)
    kieu = random.randint(0, 2)
    j = random.randint(1, n - 1)
    if kieu == 0:
        t, hoi, ly = math.comb(n, j), mot if j == 1 else dung % j, r"Số nhánh thoả mãn là $C_{%d}^{%d} = %d$." % (n, j, math.comb(n, j))
    elif kieu == 1:
        t, hoi, ly = 2 ** n - 1, it, toan % (2 ** n, 2 ** n - 1)
    else:
        t, hoi, ly = 2 ** (n - 1), dau, r"Ở tầng thứ nhất chỉ chọn $1$ nhánh, mỗi tầng sau có $2$ nhánh nên có $2^{%d} = %d$ kết quả thuận lợi." % (n - 1, 2 ** (n - 1))
    de = (r"Một gia đình có $%d$ người con. Giả sử mỗi lần sinh, khả năng sinh con trai và khả năng sinh con gái là như nhau. Tính xác suất để %s." % (n, hoi))
    return de, t, 2 ** n, [(_Ps9(j, n), 1) if kieu == 0 else _Ps9(1, n), (_Ps9(1, 2 ** n), 4), (_Ps9(t, 2 * n), 1) if t < 2 * n else _Ps9(1, 2), (1 - _Ps9(t, 2 ** n), 8)], \
        r"Sơ đồ hình cây có $%d$ tầng, mỗi nhánh toả ra $2$ nhánh (trai, gái) nên $n(\Omega) = 2^{%d} = %d$." % (n, n, 2 ** n) + XD9 + ly


def _c_troi_mua():
    n = random.choice([3, 4])
    j = random.randint(1, n - 1)
    kieu = random.randint(0, 2)
    if kieu == 0:
        t, hoi, ly = math.comb(n, j), r"có đúng một ngày mưa" if j == 1 else r"có đúng $%d$ ngày mưa" % j, r"Số nhánh có đúng $%d$ ngày mưa là $C_{%d}^{%d} = %d$." % (j, n, j, math.comb(n, j))
    elif kieu == 1:
        t, hoi, ly = 2 ** n - 1, r"có ít nhất một ngày không mưa", r"Chỉ có $1$ nhánh mà ngày nào cũng mưa nên có $%d - 1 = %d$ kết quả thuận lợi." % (2 ** n, 2 ** n - 1)
    else:
        t, hoi, ly = n + 1, r"có nhiều nhất một ngày mưa", r"Có $1$ nhánh không có ngày mưa nào và $%d$ nhánh có đúng một ngày mưa nên có $1 + %d = %d$ kết quả thuận lợi." % (n, n, n + 1)
    de = (r"Một đoàn khách đi du lịch trong $%d$ ngày. Giả sử mỗi ngày, khả năng có mưa và khả năng không có mưa là như nhau. Tính xác suất để trong $%d$ ngày đó %s." % (n, n, hoi))
    return de, t, 2 ** n, [(_Ps9(j, n), 1) if kieu == 0 else _Ps9(1, n), (_Ps9(1, 2 ** n), 4), (_Ps9(n, 2 ** n), 4) if kieu == 2 else _Ps9(1, 2), (1 - _Ps9(t, 2 ** n), 8)], \
        r"Sơ đồ hình cây có $%d$ tầng, mỗi nhánh toả ra $2$ nhánh (mưa, không mưa) nên $n(\Omega) = 2^{%d} = %d$." % (n, n, 2 ** n) + XD9 + ly


CHON9 = [(r"Có $%d$ quán ăn gần trường. Ba bạn Hà, Nam, Vy mỗi bạn chọn ngẫu nhiên một quán để ăn trưa.", r"quán", r"vào"),
         (r"Một rạp có $%d$ phòng chiếu $%d$ bộ phim khác nhau vào cùng một giờ. Ba bạn Hà, Nam, Vy mỗi bạn chọn ngẫu nhiên một phòng chiếu.", r"phòng chiếu", r"chọn"),
         (r"Nhà trường mở $%d$ câu lạc bộ. Ba bạn Hà, Nam, Vy mỗi bạn chọn ngẫu nhiên một câu lạc bộ để tham gia.", r"câu lạc bộ", r"chọn")]


def _c_chon_quan():
    mau, dv, dt = random.choice(CHON9)
    n = random.randint(2, 5)
    kieu = random.randint(0, 2) if n > 2 else random.choice([0, 2])
    om = n ** 3
    if kieu == 0:
        t, hoi, ly = n, r"cả ba bạn %s cùng một %s" % (dt, dv), r"Ba bạn cùng chọn một trong $%d$ %s nên có $%d$ kết quả thuận lợi." % (n, dv, n)
    elif kieu == 1:
        t, hoi = n * (n - 1) * (n - 2), r"ba bạn %s ba %s khác nhau" % (dt, dv)
        ly = r"Hà có $%d$ cách chọn, Nam còn $%d$ cách, Vy còn $%d$ cách nên có $%d\cdot %d\cdot %d = %d$ kết quả thuận lợi." % (n, n - 1, n - 2, n, n - 1, n - 2, t)
    else:
        t, hoi = n * (n - 1) ** 2, r"không bạn nào trong hai bạn Nam, Vy %s cùng %s với Hà" % (dt, dv)
        ly = r"Hà có $%d$ cách chọn, mỗi bạn Nam, Vy có $%d$ cách chọn khác với Hà nên có $%d\cdot %d\cdot %d = %d$ kết quả thuận lợi." % (n, n - 1, n, n - 1, n - 1, t)
    de = mau % ((n,) * mau.count("%d")) + r" Tính xác suất để %s." % hoi
    return de, t, om, [(_Ps9(1, n), 1) if kieu != 0 else (_Ps9(1, om), 4), (_Ps9(t, 3 * n), 1) if t < 3 * n else _Ps9(1, 2), (1 - _Ps9(t, om), 8), _Ps9(1, 3)], \
        r"Sơ đồ hình cây có $3$ tầng ứng với ba bạn, mỗi nhánh toả ra $%d$ nhánh nên $n(\Omega) = %d^{3} = %d$." % (n, n, om) + XD9 + ly


DOI_SONG9 = [_c_con_trai_gai, _c_troi_mua, _c_chon_quan]


def L10_C9_B27_TH154_MC_A_02(socau, dang=1):
    """Sơ đồ hình cây trong tình huống đời sống: các con trong gia đình, thời tiết, chọn quán; ba kiểu bài DOI_SONG9.

    CLAUDE THEM 02/01/2027 - đối chiếu SGK Luyện tập 3, 9.6, 9.10, 9.20; SBT 9.11, 9.12, co Lan duyet bang dang.
    """
    return _xs9(socau, DOI_SONG9, dang)


def L10_C9_B27_TH154_SA_A_02(socau):
    """Trả lời ngắn, cùng ba kiểu bài DOI_SONG9 với TH154_MC_A_02.

    CLAUDE THEM 02/01/2027 - co Lan duyet bang dang.
    """
    return _xs9(socau, DOI_SONG9, 2)


# ---------- TH154_B: sơ đồ hình cây, mỗi bước một dụng cụ khác nhau ----------
def _d_xu_dia_the():
    """Tung đồng xu, quay đĩa chữ cái, rút thẻ số."""
    m, n = random.randint(3, 4), random.randint(3, 6)
    chu = ["A", "B", "C", "D"][:m]
    mat, c = random.choice([r"sấp", r"ngửa"]), random.choice(chu)
    le = random.random() < 0.5
    k = (n + 1) // 2 if le else n // 2
    so = r"số lẻ" if le else r"số chẵn"
    om = 2 * m * n
    kieu = random.randint(0, 2)
    if kieu == 0:
        t, hoi, ly = k, r"đồng xu xuất hiện mặt %s, mũi tên dừng ở chữ $%s$ và thẻ rút được ghi %s" % (mat, c, so), r"Có $1\cdot 1\cdot %d = %d$ nhánh thoả mãn." % (k, k)
    elif kieu == 1:
        t, hoi, ly = (m - 1) * k, r"đồng xu xuất hiện mặt %s, mũi tên không dừng ở chữ $%s$ và thẻ rút được ghi %s" % (mat, c, so), r"Có $1\cdot %d\cdot %d = %d$ nhánh thoả mãn." % (m - 1, k, (m - 1) * k)
    else:
        t, hoi, ly = 2 * k, r"mũi tên dừng ở chữ $%s$ và thẻ rút được ghi %s" % (c, so), r"Có $2\cdot 1\cdot %d = %d$ nhánh thoả mãn." % (k, 2 * k)
    de = (r"Bạn Mai lần lượt tung một đồng xu cân đối, quay mũi tên trên một đĩa tròn chia thành $%d$ phần bằng nhau ghi các chữ %s rồi rút ngẫu nhiên một thẻ trong $%d$ thẻ đánh số từ $1$ đến $%d$. Tính xác suất để %s."
          % (m, ", ".join("$%s$" % x for x in chu), n, n, hoi))
    giai = r"Sơ đồ hình cây có ba tầng, lần lượt có $2$; $%d$; $%d$ nhánh toả ra từ mỗi nhánh nên $n(\Omega) = 2\cdot %d\cdot %d = %d$." % (m, n, m, n, om) + XD9 + ly
    return de, t, om, [(_Ps9(t, 2 + m + n), 1), (_Ps9(1, om), 4), (1 - _Ps9(t, om), 8), (_Ps9(k, n), 1)], giai


def _d_hai_dia_mau():
    """Hai đĩa màu có số phần khác nhau, hỏi cùng màu."""
    mau = [r"đỏ", r"xanh dương", r"vàng", r"trắng"]
    a, b = random.sample([2, 3, 4], 2)
    A, B = random.sample(mau, a), random.sample(mau, b)
    chung = [x for x in A if x in B]
    om, t = a * b, len(chung)
    khac = random.random() < 0.4
    if not 0 < t < om:
        return "", 1, 1, [], ""
    if khac:
        t = om - t
    de = (r"Đĩa thứ nhất chia thành $%d$ phần bằng nhau sơn các màu %s; đĩa thứ hai chia thành $%d$ phần bằng nhau sơn các màu %s. Quay mũi tên trên mỗi đĩa một lần. Tính xác suất để hai mũi tên dừng ở hai phần %s màu."
          % (a, ", ".join(A), b, ", ".join(B), r"khác" if khac else r"cùng"))
    giai = (r"Sơ đồ hình cây có hai tầng, lần lượt có $%d$ nhánh và $%d$ nhánh nên $n(\Omega) = %d\cdot %d = %d$." % (a, b, a, b, om)
            + XD9 + r"Các màu có ở cả hai đĩa là: %s, ứng với $%d$ nhánh cùng màu." % (", ".join(chung), len(chung))
            + (XD9 + r"Số nhánh khác màu là $%d - %d = %d$." % (om, len(chung), t) if khac else ""))
    return de, t, om, [(_Ps9(t, a + b) if t < a + b else _Ps9(1, 2), 1), (1 - _Ps9(t, om), 8), (_Ps9(1, max(a, b)), 1), _Ps9(1, om)], giai


def _d_ba_hop_bi():
    """Ba hộp, mỗi hộp vài viên bi khác màu, mỗi hộp lấy một viên."""
    hop = [[r"xanh dương", r"đỏ"], [r"xanh dương", r"đỏ", r"vàng"], [r"xanh dương", r"đỏ", r"vàng", r"trắng"]]
    random.shuffle(hop)
    bo = list(itertools.product(*hop))
    kieu = random.randint(0, 2)
    m = random.choice([r"xanh dương", r"đỏ"])
    if kieu == 0:
        ten, f = r"ba viên bi lấy ra cùng màu", lambda x: len(set(x)) == 1
    elif kieu == 1:
        ten, f = r"lấy được đúng một viên bi %s" % m, lambda x: x.count(m) == 1
    else:
        ten, f = r"không lấy được viên bi %s nào" % m, lambda x: m not in x
    t = len([x for x in bo if f(x)])
    de = (r"Có ba hộp: " + "; ".join(r"hộp %s đựng $%d$ viên bi có màu %s" % (i, len(h), ", ".join(h)) for i, h in zip(("$I$", "$II$", "$III$"), hop))
          + r" (mỗi màu một viên). Lấy ngẫu nhiên từ mỗi hộp một viên bi. Tính xác suất để %s." % ten)
    p = [len(h) for h in hop]
    if kieu == 0:
        ly = r"Chỉ có màu xanh dương và màu đỏ xuất hiện ở cả ba hộp nên có $2$ nhánh gồm ba viên bi cùng màu."
    elif kieu == 1:
        x = [(p[1] - 1) * (p[2] - 1), (p[0] - 1) * (p[2] - 1), (p[0] - 1) * (p[1] - 1)]
        ly = r"Viên bi %s lấy từ hộp $I$, hộp $II$, hộp $III$ lần lượt ứng với $%d$; $%d$; $%d$ nhánh nên có $%d + %d + %d = %d$ nhánh thoả mãn." % (m, *x, *x, t)
    else:
        ly = r"Số cách lấy viên bi không phải màu %s ở ba hộp lần lượt là $%d$; $%d$; $%d$ nên có $%d\cdot %d\cdot %d = %d$ nhánh thoả mãn." % (m, *[q - 1 for q in p], *[q - 1 for q in p], t)
    return de, t, 24, [(_Ps9(t, 9) if t < 9 else _Ps9(1, 3), 1), (1 - _Ps9(t, 24), 8), (_Ps9(1, 24), 4), _Ps9(1, 3)], \
        r"Sơ đồ hình cây có ba tầng nên $n(\Omega) = %d\cdot %d\cdot %d = 24$." % tuple(p) + XD9 + ly


NHIEU_BUOC9 = [_d_xu_dia_the, _d_hai_dia_mau, _d_ba_hop_bi]


def L10_C9_B27_TH154_MC_B_01(socau, dang=1):
    """Sơ đồ hình cây, mỗi bước dùng một dụng cụ (hộp, đĩa, đồng xu) khác nhau; ba kiểu bài NHIEU_BUOC9.

    CLAUDE THEM 02/01/2027 - đối chiếu SGK Ví dụ 2, Luyện tập 4 Bài 27; SBT 9.9, co Lan duyet bang dang.
    """
    return _xs9(socau, NHIEU_BUOC9, dang)


def L10_C9_B27_TH154_SA_B_01(socau):
    """Trả lời ngắn, cùng ba kiểu bài NHIEU_BUOC9 với TH154_MC_B.

    CLAUDE THEM 02/01/2027 - co Lan duyet bang dang.
    """
    return _xs9(socau, NHIEU_BUOC9, 2)


# ---------- VD155_C: chọn từ ba loại với số lượng cho trước, ít nhất k ----------
BA_LOAI9 = [
    (r"Một hộp có $%d$ viên bi đỏ, $%d$ viên bi xanh và $%d$ viên bi vàng đôi một khác nhau. Lấy ngẫu nhiên cùng lúc $%d$ viên bi.", r"viên bi đỏ",
     r" Tính xác suất để lấy được $%d$ viên bi đỏ, $%d$ viên bi xanh và $%d$ viên bi vàng.", r" Tính xác suất để có ít nhất $2$ viên bi đỏ được lấy ra."),
    (r"Một đội tình nguyện có $%d$ học sinh khối 10, $%d$ học sinh khối 11 và $%d$ học sinh khối 12. Chọn ngẫu nhiên $%d$ học sinh.", r"học sinh khối 10",
     r" Tính xác suất để chọn được $%d$ học sinh khối 10, $%d$ học sinh khối 11 và $%d$ học sinh khối 12.", r" Tính xác suất để có ít nhất $2$ học sinh khối 10 được chọn."),
    (r"Một giỏ hoa quả có $%d$ quả táo, $%d$ quả cam và $%d$ quả lê. Lấy ngẫu nhiên cùng lúc $%d$ quả.", r"quả táo",
     r" Tính xác suất để lấy được $%d$ quả táo, $%d$ quả cam và $%d$ quả lê.", r" Tính xác suất để có ít nhất $2$ quả táo được lấy ra."),
]


def _v_ba_loai(mau):
    C = math.comb
    a, b, c = [random.randint(3, 7) for _ in range(3)]
    i, j, k = random.choice([(2, 1, 1), (1, 2, 1), (1, 1, 2), (1, 2, 2), (2, 2, 1), (2, 1, 2)])
    r, n = i + j + k, a + b + c
    om, x, y, z = C(n, r), C(a, i), C(b, j), C(c, k)
    t = x * y * z
    de = mau[0] % (a, b, c, r) + mau[2] % (i, j, k)
    giai = (r"Không gian mẫu có $n(\Omega) = C_{%d}^{%d} = %d$ phần tử." % (n, r, om)
            + XD9 + r"Số kết quả thuận lợi là $C_{%d}^{%d}\cdot C_{%d}^{%d}\cdot C_{%d}^{%d} = %d\cdot %d\cdot %d = %d$." % (a, i, b, j, c, k, x, y, z, t))
    return de, t, om, [(_Ps9(x + y + z, om), 4), (1 - _Ps9(t, om), 1), (_Ps9(a * b * c, om), 4) if a * b * c < om else _Ps9(1, 3), (_Ps9(r, n), 2)], giai


def _v_it_nhat_k(mau):
    C = math.comb
    a, b, c = [random.randint(3, 6) for _ in range(3)]
    r, n = 4, a + b + c
    con = n - a
    om = C(n, r)
    so = [(j, C(a, j) * C(con, r - j)) for j in range(2, r + 1) if j <= a]
    t = sum(v for _, v in so)
    de = mau[0] % (a, b, c, r) + mau[3]
    giai = (r"Không gian mẫu có $n(\Omega) = C_{%d}^{%d} = %d$ phần tử. Có $%d$ %s và $%d$ phần tử thuộc hai loại còn lại." % (n, r, om, a, mau[1], con)
            + "".join(XD9 + r"$\bullet$ Có đúng $%d$ %s: $C_{%d}^{%d}\cdot C_{%d}^{%d} = %d$ kết quả." % (j, mau[1], a, j, con, r - j, v) for j, v in so)
            + XD9 + r"Số kết quả thuận lợi là $%s = %d$." % (" + ".join("%d" % v for _, v in so), t))
    return de, t, om, [(_Ps9(so[0][1], om), 4), (1 - _Ps9(t, om), 1), (_Ps9(2, r), 2), (_Ps9(a, n), 2)], giai


def _kieu_ba_loai9():
    return [lambda m=m: _v_ba_loai(m) for m in BA_LOAI9] + [lambda m=m: _v_it_nhat_k(m) for m in BA_LOAI9]


def L10_C9_B27_VD155_MC_C_01(socau, dang=1):
    """Chọn ngẫu nhiên từ ba loại: có số lượng mỗi loại cho trước, hoặc có ít nhất hai phần tử của một loại.

    CLAUDE THEM 02/01/2027 - đối chiếu SGK Luyện tập 1 Bài 27, 9.8; SBT 9.23, 9.28, co Lan duyet bang dang.
    """
    return _xs9(socau, _kieu_ba_loai9(), dang)


def L10_C9_B27_VD155_SA_C_01(socau):
    """Trả lời ngắn, cùng các kiểu bài với VD155_MC_C.

    CLAUDE THEM 02/01/2027 - co Lan duyet bang dang.
    """
    return _xs9(socau, _kieu_ba_loai9(), 2)


# ---------- VD155_D: ước tính số lần xuất hiện n.P(A) ----------
def _u_xuc_xac():
    ten, k = random.choice([(r"có số chấm chia hết cho $3$", 2), (r"$6$ chấm", 1), (r"có số chấm là số chẵn", 3), (r"có số chấm lớn hơn $2$", 4), (r"có số chấm nhỏ hơn $3$", 2)])
    n = random.randint(10, 100) * 6
    kq = n * k // 6
    de = r"Gieo một con xúc xắc cân đối $%d$ lần. Hãy ước tính số lần xuất hiện mặt %s." % (n, ten)
    giai = (r"Xác suất xuất hiện mặt %s trong mỗi lần gieo là $%s$." % (ten, _tex9(_Ps9(k, 6))) + XD9 + r"Trong $%d$ lần gieo, số lần xuất hiện khoảng $%d\cdot %s = %d$." % (n, n, _tex9(_Ps9(k, 6)), kq))
    return de, kq, [(n - kq, 1), (n // 6, 2) if k != 1 else (n // 2, 2), n // k if k > 1 else n // 3], giai


def _u_hai_xuc_xac():
    s = random.randint(4, 10)
    k = 6 - abs(s - 7)
    n = random.randint(3, 30) * 36
    kq = n * k // 36
    de = r"Gieo đồng thời hai con xúc xắc cân đối $%d$ lần. Hãy ước tính số lần mà tổng số chấm xuất hiện trên hai con xúc xắc bằng $%d$." % (n, s)
    giai = (r"Xác suất để tổng số chấm bằng $%d$ trong mỗi lần gieo là $%s$." % (s, r"\dfrac{%d}{36}" % k) + XD9 + r"Trong $%d$ lần gieo, số lần đó khoảng $%d\cdot \dfrac{%d}{36} = %d$." % (n, n, k, kq))
    return de, kq, [(n - kq, 1), (n // 6, 2), (n // 36, 4), (n // 12, 2)], giai


def _u_hop_bi():
    a, b = random.randint(2, 8), random.randint(2, 8)
    n = random.randint(5, 40) * (a + b)
    kq = n * a // (a + b)
    de = (r"Một hộp có $%d$ viên bi đỏ và $%d$ viên bi xanh. Mỗi lượt, bạn Nam lấy ngẫu nhiên một viên bi, ghi lại màu rồi trả viên bi vào hộp. Bạn Nam thực hiện $%d$ lượt. Hãy ước tính số lượt lấy được bi đỏ." % (a, b, n))
    giai = (r"Xác suất lấy được bi đỏ trong mỗi lượt là $\dfrac{%d}{%d}$." % (a, a + b) + XD9 + r"Trong $%d$ lượt, số lượt lấy được bi đỏ khoảng $%d\cdot \dfrac{%d}{%d} = %d$." % (n, n, a, a + b, kq))
    return de, kq, [(n - kq, 1), (n // 2, 2), n // (a + b)], giai


def _u_gian_hang():
    m, k = random.choice([(8, 1), (10, 1), (10, 2), (12, 3), (20, 3), (5, 1)])
    n = random.randint(4, 30) * m
    kq = n * k // m
    de = (r"Ở một gian hàng hội chợ, mỗi người chơi quay mũi tên một lần trên một đĩa chia thành $%d$ phần bằng nhau, trong đó có $%d$ phần trúng thưởng. Trong ngày có $%d$ lượt chơi. Hãy ước tính số lượt trúng thưởng." % (m, k, n))
    giai = (r"Xác suất trúng thưởng của mỗi lượt là $\dfrac{%d}{%d}$." % (k, m) + XD9 + r"Trong $%d$ lượt, số lượt trúng thưởng khoảng $%d\cdot \dfrac{%d}{%d} = %d$." % (n, n, k, m, kq))
    return de, kq, [(n - kq, 1), (n // 2, 2), (n // m, 4)], giai


UOC9 = [_u_xuc_xac, _u_hai_xuc_xac, _u_hop_bi, _u_gian_hang]


def L10_C9_B27_VD155_MC_D_01(socau, dang=1):
    """Ước tính số lần xuất hiện của một biến cố khi lặp lại phép thử nhiều lần; bốn kiểu bài UOC9.

    CLAUDE THEM 02/01/2027 - đối chiếu SGK Vận dụng Bài 27, co Lan duyet bang dang.
    """
    return _so9(socau, UOC9, dang)


def L10_C9_B27_VD155_SA_D_01(socau):
    """Trả lời ngắn, cùng bốn kiểu bài UOC9 với VD155_MC_D.

    CLAUDE THEM 02/01/2027 - co Lan duyet bang dang.
    """
    return _so9(socau, UOC9, 2)


# ---------- VD155_E: biết xác suất, tìm số phần tử ----------
def _e_mot_vien():
    while True:
        a, x = random.randint(3, 12), random.randint(3, 15)
        p = _Ps9(a, a + x)
        if p.denominator <= 9 and a != x:
            break
    mau = random.choice([r"Một hộp có $%d$ viên bi đỏ và một số viên bi xanh. Lấy ngẫu nhiên một viên bi, xác suất lấy được bi đỏ là $%s$. Hỏi trong hộp có bao nhiêu viên bi xanh?",
                         r"Trên giá có $%d$ quyển truyện và một số quyển sách khoa học. Lấy ngẫu nhiên một quyển, xác suất lấy được quyển truyện là $%s$. Hỏi trên giá có bao nhiêu quyển sách khoa học?"])
    giai = (r"Gọi $x$ là số cần tìm, ta có $\dfrac{%d}{%d + x} = %s$." % (a, a, _tex9(p)) + XD9 + r"Suy ra $%d + x = %d : %s = %d$, do đó $x = %d$." % (a, a, _tex9(p), a + x, x))
    return mau % (a, _tex9(p)), x, [(a + x, 4), x + 1, x - 1], giai


def _e_hai_phan_tu():
    while True:
        a, b = random.randint(3, 7), random.randint(3, 7)
        p = _Ps9(a * (a - 1), (a + b) * (a + b - 1))
        n = a + b
        if p.denominator <= 60:
            break
    mau = random.choice([r"Một nhóm có $%d$ bạn nam và một số bạn nữ. Chọn ngẫu nhiên hai bạn, xác suất để cả hai bạn được chọn đều là nam bằng $%s$. Hỏi nhóm có tất cả bao nhiêu bạn?",
                         r"Một túi có $%d$ viên kẹo dâu và một số viên kẹo bạc hà. Lấy ngẫu nhiên cùng lúc hai viên kẹo, xác suất để cả hai viên đều là kẹo dâu bằng $%s$. Hỏi trong túi có tất cả bao nhiêu viên kẹo?"])
    tich = n * (n - 1)
    giai = (r"Gọi $n$ là số cần tìm ($n > %d$). Ta có $\dfrac{C_{%d}^{2}}{C_{n}^{2}} = %s$, hay $\dfrac{%d\cdot %d}{n(n - 1)} = %s$." % (a, a, _tex9(p), a, a - 1, _tex9(p))
            + XD9 + r"Suy ra $n(n - 1) = %d = %d\cdot %d$, do đó $n = %d$." % (tich, n, n - 1, n))
    return mau % (a, _tex9(p)), n, [(b, 4), n + 1, n - 1, n + 2], giai


def _e_them_bi():
    while True:
        a, b, x = random.randint(2, 8), random.randint(3, 10), random.randint(1, 9)
        p = _Ps9(a + x, a + b + x)
        if p.denominator <= 6:
            break
    de = (r"Một hộp có $%d$ viên bi trắng và $%d$ viên bi đen. Cần bỏ thêm vào hộp bao nhiêu viên bi trắng để khi lấy ngẫu nhiên một viên bi, xác suất lấy được bi trắng bằng $%s$?" % (a, b, _tex9(p)))
    giai = (r"Gọi $x$ là số viên bi trắng bỏ thêm, ta có $\dfrac{%d + x}{%d + x} = %s$." % (a, a + b, _tex9(p))
            + XD9 + r"Số bi đen không đổi và chiếm $%s$ số bi lúc sau nên lúc sau có $%d : %s = %d$ viên bi." % (_tex9(1 - p), b, _tex9(1 - p), a + b + x)
            + XD9 + r"Vậy số viên bi trắng bỏ thêm là $%d - %d = %d$." % (a + b + x, a + b, x))
    return de, x, [(a + x, 4), x + 1, x - 1, x + 2], giai


NGUOC9 = [_e_mot_vien, _e_hai_phan_tu, _e_them_bi]


def L10_C9_B27_VD155_MC_E_01(socau, dang=1):
    """Biết xác suất của một biến cố, tìm số phần tử; ba kiểu bài NGUOC9.

    CLAUDE THEM 02/01/2027 - đối chiếu SBT 9.7, co Lan duyet bang dang.
    """
    return _so9(socau, NGUOC9, dang)


def L10_C9_B27_VD155_SA_E_01(socau):
    """Trả lời ngắn, cùng ba kiểu bài NGUOC9 với VD155_MC_E.

    CLAUDE THEM 02/01/2027 - co Lan duyet bang dang.
    """
    return _so9(socau, NGUOC9, 2)


# ---------- VD155_F: ba con xúc xắc, quay ba lần ----------
def _f_ba_xuc_xac():
    bo = list(itertools.product(range(1, 7), repeat=3))
    kieu = random.randint(0, 3)
    if kieu == 0:
        s = random.choice([4, 5, 6, 15, 16, 17])
        ds = [x for x in bo if sum(x) == s]
        bon = sorted({tuple(sorted(x)) for x in ds})
        ten, t = r"tổng số chấm xuất hiện bằng $%d$" % s, len(ds)
        ly = (r"Các bộ ba số có tổng bằng $%d$ (không kể thứ tự) là: %s. Kể cả thứ tự, số kết quả thuận lợi là $%s = %d$."
              % (s, "; ".join(r"$\{%d; %d; %d\}$" % x for x in bon), " + ".join("%d" % len(set(itertools.permutations(x))) for x in bon), t))
        ly = ly.replace("$%d = %d$" % (t, t), "$%d$" % t)
        sai = [(_Ps9(len(bon), 216), 4), (_Ps9(1, 16), 2), (_Ps9(t, 18), 2)]
    elif kieu == 1:
        ten, t = r"số chấm xuất hiện trên ba con xúc xắc đôi một khác nhau", 120
        ly = r"Số kết quả thuận lợi là $A_{6}^{3} = 6\cdot 5\cdot 4 = 120$."
        sai = [(_Ps9(20, 216), 4), (_Ps9(96, 216), 1), (_Ps9(1, 2), 2)]
    elif kieu == 2:
        ten, t = r"có ít nhất hai con xúc xắc xuất hiện cùng một số chấm", 96
        ly = r"Biến cố đối là số chấm trên ba con xúc xắc đôi một khác nhau, có $A_{6}^{3} = 120$ kết quả. Số kết quả thuận lợi là $216 - 120 = 96$."
        sai = [(_Ps9(120, 216), 1), (_Ps9(90, 216), 4), (_Ps9(6, 216), 4)]
    else:
        m = random.randint(1, 6)
        ten, t = r"có đúng một con xúc xắc xuất hiện mặt $%d$ chấm" % m, 75
        ly = r"Chọn con xúc xắc xuất hiện mặt $%d$ chấm có $3$ cách, mỗi con còn lại có $5$ kết quả nên có $3\cdot 5\cdot 5 = 75$ kết quả thuận lợi." % m
        sai = [(_Ps9(25, 216), 4), (_Ps9(1, 6), 2), (_Ps9(91, 216), 4)]
    return r"Gieo đồng thời ba con xúc xắc cân đối và đồng chất. Tính xác suất để %s." % ten, t, 216, sai, \
        r"Mỗi con xúc xắc có $6$ kết quả nên $n(\Omega) = 6^{3} = 216$." + XD9 + ly


def _f_quay_dia():
    n = random.choice([5, 6, 7, 8, 10])
    khac = random.random() < 0.6
    om = n ** 3
    a = n * (n - 1) * (n - 2)
    t = a if khac else om - a
    de = (r"Một đĩa tròn được chia thành $%d$ phần bằng nhau. Quay mũi tên gắn ở tâm đĩa ba lần, lần nào mũi tên cũng dừng ở một phần bất kì với khả năng như nhau. Tính xác suất để %s."
          % (n, r"ba lần quay mũi tên dừng ở ba phần khác nhau" if khac else r"có ít nhất hai lần quay mũi tên dừng ở cùng một phần"))
    giai = (r"Mỗi lần quay có $%d$ kết quả nên $n(\Omega) = %d^{3} = %d$." % (n, n, om) + XD9 + r"Ba lần dừng ở ba phần khác nhau có $%d\cdot %d\cdot %d = %d$ kết quả." % (n, n - 1, n - 2, a)
            + ("" if khac else XD9 + r"Số kết quả thuận lợi là $%d - %d = %d$." % (om, a, t)))
    return de, t, om, [(1 - _Ps9(t, om), 1), (_Ps9(math.comb(n, 3), om), 4), (_Ps9(3, n), 2), (_Ps9(1, n), 2)], giai


BA_LAN9 = [_f_ba_xuc_xac, _f_quay_dia]


def L10_C9_B27_VD155_MC_F_01(socau, dang=1):
    """Gieo ba con xúc xắc; quay mũi tên ba lần.

    CLAUDE THEM 02/01/2027 - đối chiếu SBT 9.19, 9.22, 9.24, co Lan duyet bang dang.
    """
    return _xs9(socau, BA_LAN9, dang)


def L10_C9_B27_VD155_SA_F_01(socau):
    """Trả lời ngắn, cùng các kiểu bài với VD155_MC_F.

    CLAUDE THEM 02/01/2027 - co Lan duyet bang dang.
    """
    return _xs9(socau, BA_LAN9, 2)


# ---------- VD155_A_02: xếp hàng ngẫu nhiên ----------
def _h_xep_hang():
    f = math.factorial
    kieu = random.randint(0, 4)
    n = random.choice([5, 7]) if kieu == 0 else 5 if kieu == 4 else random.randint(4, 7)
    x, y = random.choice([(r"Hà", r"Minh"), (r"Lan", r"Tuấn"), (r"An", r"Bình")])
    if kieu == 0:
        ten, t, ly = r"%s đứng ở chính giữa hàng" % x, f(n - 1), r"%s đứng ở chính giữa, xếp $%d$ bạn còn lại có $%d! = %d$ cách." % (x, n - 1, n - 1, f(n - 1))
        sai = [(1 - _Ps9(1, n), 1), (_Ps9(2, n), 4), (_Ps9(1, 2), 2)]
    elif kieu == 1:
        ten, t = r"%s và %s đứng ở hai đầu hàng" % (x, y), 2 * f(n - 2)
        ly = r"Xếp %s và %s vào hai đầu hàng có $2$ cách, xếp $%d$ bạn còn lại có $%d! = %d$ cách nên có $2\cdot %d = %d$ kết quả thuận lợi." % (x, y, n - 2, n - 2, f(n - 2), f(n - 2), t)
        sai = [(_Ps9(f(n - 2), f(n)), 4), (1 - _Ps9(t, f(n)), 1), (_Ps9(2, n), 2)]
    elif kieu == 2:
        ten, t = r"%s đứng ngay trước %s" % (x, y), f(n - 1)
        ly = r"Coi %s và %s (theo đúng thứ tự đó) là một khối, xếp khối này cùng $%d$ bạn còn lại có $%d! = %d$ cách." % (x, y, n - 2, n - 1, f(n - 1))
        sai = [(_Ps9(2, n), 4), (_Ps9(1, 2), 2), (1 - _Ps9(1, n), 1)]
    elif kieu == 3:
        ten, t = r"%s đứng ở phía trước %s (không nhất thiết đứng cạnh nhau)" % (x, y), f(n) // 2
        ly = r"Đổi chỗ %s và %s cho nhau, mỗi cách xếp %s đứng trước %s ứng với đúng một cách xếp %s đứng trước %s. Vậy có $%d! : 2 = %d$ kết quả thuận lợi." % (x, y, x, y, y, x, n, t)
        sai = [(_Ps9(1, n), 4), (_Ps9(2, n), 4), (_Ps9(1, n * (n - 1)), 4)]
    else:
        ten, t = r"%s không đứng ở đầu hàng và không đứng ở cuối hàng" % x, 3 * f(4)
        ly = r"Chọn một trong $3$ vị trí ở giữa cho %s có $3$ cách, xếp $4$ bạn còn lại có $4! = 24$ cách nên có $3\cdot 24 = 72$ kết quả thuận lợi." % x
        sai = [(_Ps9(2, 5), 1), (_Ps9(4, 5), 4), (_Ps9(1, 5), 2)]
    mau = random.choice([r"Xếp ngẫu nhiên $%d$ bạn, trong đó có %s và %s, thành một hàng dọc.", r"Có $%d$ bạn, trong đó có %s và %s, đứng ngẫu nhiên thành một hàng dọc để mua vé."])
    return mau % (n, x, y) + r" Tính xác suất để %s." % ten, t, f(n), sai, r"Mỗi cách xếp là một hoán vị của $%d$ bạn nên $n(\Omega) = %d! = %d$." % (n, n, f(n)) + XD9 + ly


def L10_C9_B27_VD155_MC_A_02(socau, dang=1):
    """Xếp ngẫu nhiên thành một hàng dọc: đứng chính giữa, hai đầu, ngay trước, phía trước, không ở hai đầu.

    CLAUDE THEM 02/01/2027 - đối chiếu SBT 9.13, co Lan duyet bang dang.
    """
    return _xs9(socau, [_h_xep_hang], dang)


# ---------- VD155_H: xếp quanh bàn tròn (LUYỆN TẬP THÊM, ngoài YCCĐ) ----------
def _t_ban_tron():
    f = math.factorial
    n = random.randint(5, 8)
    x, y = random.choice([(r"Hà", r"Minh"), (r"Lan", r"Tuấn"), (r"An", r"Bình")])
    kieu = random.randint(0, 2) if n % 2 == 0 else random.randint(0, 1)
    om = f(n)
    if kieu == 0:
        ten, t = r"%s và %s ngồi cạnh nhau" % (x, y), n * 2 * f(n - 2)
        ly = r"%s có $%d$ cách chọn ghế, %s có $2$ cách chọn ghế cạnh %s, xếp $%d$ bạn còn lại có $%d! = %d$ cách." % (x, n, y, x, n - 2, n - 2, f(n - 2))
        sai = [(_Ps9(1, n - 1), 4), (_Ps9(2, n), 2), (1 - _Ps9(2, n - 1), 1), (_Ps9(1, n), 2)]
        tc = r"%d\cdot 2\cdot %d" % (n, f(n - 2))
    elif kieu == 1:
        ten, t = r"%s và %s không ngồi cạnh nhau" % (x, y), n * (n - 3) * f(n - 2)
        ly = r"%s có $%d$ cách chọn ghế, %s có $%d$ cách chọn ghế không cạnh %s, xếp $%d$ bạn còn lại có $%d! = %d$ cách." % (x, n, y, n - 3, x, n - 2, n - 2, f(n - 2))
        sai = [(_Ps9(2, n - 1), 1), (_Ps9(n - 2, n), 2), (_Ps9(n - 2, n - 1), 4), _Ps9(n - 3, n)]
        tc = r"%d\cdot %d\cdot %d" % (n, n - 3, f(n - 2))
    else:
        ten, t = r"%s và %s ngồi đối diện nhau" % (x, y), n * f(n - 2)
        ly = r"%s có $%d$ cách chọn ghế, %s có $1$ cách chọn ghế đối diện, xếp $%d$ bạn còn lại có $%d! = %d$ cách." % (x, n, y, n - 2, n - 2, f(n - 2))
        sai = [(_Ps9(1, n), 2), (_Ps9(2, n - 1), 4), (1 - _Ps9(1, n - 1), 1)]
        tc = r"%d\cdot %d" % (n, f(n - 2))
    de = (r"Xếp ngẫu nhiên $%d$ bạn, trong đó có %s và %s, vào $%d$ ghế đánh số từ $1$ đến $%d$ đặt cách đều nhau quanh một bàn tròn, mỗi bạn một ghế. Tính xác suất để %s." % (n, x, y, n, n, ten))
    return de, t, om, sai, r"Các ghế được đánh số nên mỗi cách xếp là một hoán vị, $n(\Omega) = %d! = %d$." % (n, om) + XD9 + ly + XD9 + r"Số kết quả thuận lợi là $%s = %d$." % (tc, t)


def L10_C9_B27_VD155_MC_H_01(socau, dang=1):
    """LUYỆN TẬP THÊM (vượt YCCĐ): xếp ngẫu nhiên quanh bàn tròn có ghế đánh số.

    CLAUDE THEM 02/01/2027 - đối chiếu SBT 9.27, co Lan duyet bang dang.
    """
    return _xs9(socau, [_t_ban_tron], dang)


def L10_C9_B27_VD155_SA_H_01(socau):
    """LUYỆN TẬP THÊM (vượt YCCĐ): trả lời ngắn, cùng kiểu bài với VD155_MC_H.

    CLAUDE THEM 02/01/2027 - co Lan duyet bang dang.
    """
    return _xs9(socau, [_t_ban_tron], 2)


# ---------- VD155_G: bốc thăm trúng thưởng, trùng k số ----------
def _so_xo9():
    """(n số, chọn r số, trùng k số)"""
    r = random.choice([3, 4, 5])
    return random.randint(r + 5, 14), r, random.randint(1, r)


def _g_trung_k():
    C = math.comb
    n, r, k = _so_xo9()
    om, t = C(n, r), C(r, k) * C(n - r, r - k)
    de = (r"Trong một trò chơi, mỗi vé ghi $%d$ số khác nhau chọn từ các số $1; 2; \ldots; %d$ (không kể thứ tự). Ban tổ chức bốc thăm ngẫu nhiên $%d$ số trong $%d$ số đó. Bạn Nam mua một vé. Tính xác suất để vé của bạn Nam trùng đúng $%d$ số với kết quả bốc thăm."
          % (r, n, r, n, k))
    giai = (r"Số kết quả bốc thăm là $n(\Omega) = C_{%d}^{%d} = %d$." % (n, r, om) + XD9
            + r"Kết quả bốc thăm gồm $%d$ số trên vé của bạn Nam và $%d$ số ngoài vé nên có $C_{%d}^{%d}\cdot C_{%d}^{%d} = %d\cdot %d = %d$ kết quả thuận lợi."
            % (k, r - k, r, k, n - r, r - k, C(r, k), C(n - r, r - k), t))
    return de, t, om, [(_Ps9(k, r), 2), (_Ps9(C(r, k), om), 4), (1 - _Ps9(t, om), 1), (_Ps9(k, n), 2)], giai


def L10_C9_B27_VD155_MC_G_01(socau, dang=1):
    """Bốc thăm trúng thưởng: xác suất để vé trùng đúng k số.

    CLAUDE THEM 02/01/2027 - đối chiếu SGK tình huống mở đầu Bài 26, co Lan duyet bang dang.
    """
    return _xs9(socau, [_g_trung_k], dang)


def L10_C9_B27_VD155_SA_G_01(socau):
    """Trả lời ngắn, cùng kiểu bài với VD155_MC_G.

    CLAUDE THEM 02/01/2027 - co Lan duyet bang dang.
    """
    return _xs9(socau, [_g_trung_k], 2)


def _ps_dap9(t, om):
    """Phân số chưa rút gọn = phân số tối giản (khi khác nhau)."""
    p = _Ps9(t, om)
    return r"\dfrac{%d}{%d}" % (t, om) + ("" if p.denominator == om else " = " + _tex9(p))


def L10_C9_B27_VD155_TL_G_01(socau, dong=1):
    """Tự luận: bốc thăm trúng thưởng; a) trùng cả r số, b) trùng đúng r - 1 số (hoặc không trùng số nào).

    CLAUDE THEM 02/01/2027 - co Lan duyet bang dang.
    """
    C, da_co, cau = math.comb, set(), ""
    while len(da_co) < socau:
        n, r, _ = _so_xo9()
        k = random.choice([r - 1, 0])
        Ten, ten = random.choice([(r"Bạn Nam", r"bạn Nam"), (r"Cô Hoa", r"cô Hoa"), (r"Anh Tú", r"anh Tú")])
        if (n, r, k) in da_co:
            continue
        da_co.add((n, r, k))
        debai = (r"Một chương trình quay số có các số $1; 2; \ldots; %d$. Mỗi người chơi chọn $%d$ số khác nhau (không kể thứ tự), sau đó ban tổ chức bốc thăm ngẫu nhiên $%d$ số trong $%d$ số đó. %s tham gia chơi một lần."
                 % (n, r, r, n, Ten))
        om, t = C(n, r), C(r, k) * C(n - r, r - k)
        y1 = (r"Tính xác suất để %s chọn trùng cả $%d$ số được bốc thăm." % (ten, r), _tex9(_Ps9(1, om)),
              r"Số kết quả bốc thăm là $n(\Omega) = C_{%d}^{%d} = %d$." % (n, r, om) + XD9 + r"Chỉ có $1$ kết quả trùng cả $%d$ số nên xác suất là $\dfrac{1}{%d}$." % (r, om))
        y2 = (r"Tính xác suất để %s chọn trùng đúng $%d$ số được bốc thăm." % (ten, k) if k else r"Tính xác suất để %s không chọn trùng số nào." % ten,
              _tex9(_Ps9(t, om)),
              (r"Kết quả bốc thăm gồm $%d$ số đã chọn và $%d$ số không được chọn nên có $C_{%d}^{%d}\cdot C_{%d}^{%d} = %d$ kết quả thuận lợi." % (k, r - k, r, k, n - r, r - k, t) if k else
               r"Cả $%d$ số bốc thăm thuộc $%d$ số không được chọn nên có $C_{%d}^{%d} = %d$ kết quả thuận lợi." % (r, n - r, n - r, r, t))
              + XD9 + r"Xác suất cần tìm là $%s$." % _ps_dap9(t, om))
        cau += TL_answer_text(debai, [y1, y2], 0, 0, dong)
    return cau


# ---------- Tự luận hai đơn vị kiến thức ----------
def L10_C9_TH150_TH154_TL_A_01(socau, dong=1):
    """Tự luận hai đơn vị: a) mô tả biến cố bằng tập hợp các kết quả; b) xác suất bằng sơ đồ hình cây (tung đồng xu ba lần).

    CLAUDE THEM 02/01/2027 - đối chiếu SGK 9.10, 9.20, co Lan duyet bang dang.
    """
    DK = [(r"Mặt ngửa xuất hiện đúng hai lần", lambda s: s.count("N") == 2), (r"Mặt sấp xuất hiện đúng hai lần", lambda s: s.count("S") == 2),
          (r"Ba lần xuất hiện cùng một mặt", lambda s: len(set(s)) == 1), (r"Lần thứ nhất xuất hiện mặt ngửa", lambda s: s[0] == "N"),
          (r"Lần thứ hai và lần thứ ba xuất hiện cùng một mặt", lambda s: s[1] == s[2]), (r"Mặt ngửa xuất hiện đúng một lần", lambda s: s.count("N") == 1),
          (r"Lần thứ nhất và lần thứ ba xuất hiện hai mặt khác nhau", lambda s: s[0] != s[2])]
    DK2 = [(r"mặt ngửa xuất hiện ít nhất hai lần", lambda s: s.count("N") >= 2), (r"có ít nhất một lần xuất hiện mặt sấp", lambda s: "S" in s), (r"mặt ngửa xuất hiện nhiều nhất một lần", lambda s: s.count("N") <= 1),
           (r"có hai lần liên tiếp xuất hiện mặt ngửa", lambda s: "NN" in s), (r"ba lần không xuất hiện cùng một mặt", lambda s: len(set(s)) == 2)]
    om = ["".join(x) for x in _day_SN(3)]
    da_co, cau = set(), ""
    while len(da_co) < min(socau, 30) or cau.count(r"\begin{ex}") < socau:
        (a, f), (b, g) = random.choice(DK), random.choice(DK2)
        if (a, b) in da_co and len(da_co) < 30:
            continue
        da_co.add((a, b))
        A, B = [x for x in om if f(x)], [x for x in om if g(x)]
        debai = mot_cach9(r"Tung một đồng xu cân đối ba lần liên tiếp. Kí hiệu $S$ là mặt sấp, $N$ là mặt ngửa. || Một đồng xu cân đối được tung ba lần liên tiếp; kí hiệu $S$, $N$ lần lượt là mặt sấp, mặt ngửa. || Bạn Hà tung một đồng xu cân đối ba lần liên tiếp, dùng kí hiệu $S$ cho mặt sấp và $N$ cho mặt ngửa.")
        y1 = (r"Gọi $A$ là biến cố: ``%s''. Viết tập hợp mô tả biến cố $A$." % a, r"A = \{%s\}" % "; ".join(A),
              r"Mỗi kết quả viết thành một dãy ba chữ cái $S$, $N$ theo thứ tự các lần tung." + XD9 + r"Các kết quả thuận lợi cho $A$ cho ta $A = \{%s\}$." % "; ".join(A))
        y2 = (r"Dùng sơ đồ hình cây, tính xác suất để %s." % b, _tex9(_Ps9(len(B), 8)),
              r"Sơ đồ hình cây có ba tầng, mỗi nhánh toả ra hai nhánh $S$, $N$ nên $n(\Omega) = 2^{3} = 8$." + XD9 + r"Các nhánh thoả mãn là $%s$, có $%d$ nhánh." % ("$; $".join(B), len(B))
              + XD9 + r"Xác suất cần tìm là $%s$." % _ps_dap9(len(B), 8))
        cau += TL_answer_text(debai, [y1, y2], 0, 0, dong)
    return cau


def L10_C9_TH150_TH154_TL_A_02(socau, dong=1):
    """Tự luận hai đơn vị: a) mô tả không gian mẫu, biến cố; b) xác suất bằng sơ đồ hình cây (hai đĩa, hai hộp thẻ khác nhau).

    CLAUDE THEM 02/01/2027 - đối chiếu SGK 9.9, 9.22, co Lan duyet bang dang.
    """
    da_co, cau = set(), ""
    while len(da_co) < socau:
        m, n = random.sample([2, 3, 4, 5], 2)
        if m * n > 15:
            continue
        chu = ["a", "b", "c", "d", "e"][:m]
        c = random.choice(chu)
        le = random.random() < 0.5
        so = [x for x in range(1, n + 1) if x % 2 == le]
        debai = random.choice([r"Hộp thứ nhất có $%d$ thẻ ghi các chữ %s; hộp thứ hai có $%d$ thẻ ghi các số %s. Rút ngẫu nhiên từ mỗi hộp một thẻ.",
                               r"Đĩa thứ nhất chia thành $%d$ phần bằng nhau ghi các chữ %s; đĩa thứ hai chia thành $%d$ phần bằng nhau ghi các số %s. Quay mũi tên trên mỗi đĩa một lần."]) \
            % (m, ", ".join("$%s$" % x for x in chu), n, ", ".join("$%d$" % x for x in range(1, n + 1)))
        if (debai, c, le) in da_co:
            continue
        da_co.add((debai, c, le))
        A = ["%s%d" % (c, x) for x in range(1, n + 1)]
        t = len(chu[1:]) * len(so)
        y1 = (r"Gọi $A$ là biến cố: ``Nhận được chữ $%s$''. Viết tập hợp mô tả biến cố $A$ (mỗi kết quả viết chữ trước, số sau)." % c, r"A = \{%s\}" % "; ".join(A),
              r"Chữ nhận được là $%s$, số nhận được là một trong $%d$ số. Vậy $A = \{%s\}$." % (c, n, "; ".join(A)))
        y2 = (r"Dùng sơ đồ hình cây, tính xác suất để nhận được một chữ khác $%s$ và một số %s." % (c, r"lẻ" if le else r"chẵn"), _tex9(_Ps9(t, m * n)),
              r"Sơ đồ hình cây có hai tầng, tầng thứ nhất có $%d$ nhánh, mỗi nhánh toả ra $%d$ nhánh nên $n(\Omega) = %d\cdot %d = %d$." % (m, n, m, n, m * n)
              + XD9 + r"Có $%d$ chữ khác $%s$ và $%d$ số %s nên có $%d\cdot %d = %d$ nhánh thoả mãn." % (m - 1, c, len(so), r"lẻ" if le else r"chẵn", m - 1, len(so), t)
              + XD9 + r"Xác suất cần tìm là $%s$." % _ps_dap9(t, m * n))
        cau += TL_answer_text(debai, [y1, y2], 0, 0, dong)
    return cau


def L10_C9_TH151_TH152_TL_A_01(socau, dong=1):
    """Tự luận hai đơn vị: a) xác suất theo định nghĩa cổ điển; b) xác suất của biến cố đối (gieo hai con xúc xắc).

    CLAUDE THEM 02/01/2027 - đối chiếu SGK 9.9, 9.15, co Lan duyet bang dang.
    """
    da_co, cau = set(), ""
    while len(da_co) < socau:
        s, m, k = random.randint(4, 10), random.randint(1, 6), random.randint(3, 5)
        a, f = random.choice([(r"tổng số chấm xuất hiện bằng $%d$" % s, lambda x, y: x + y == s), (r"số chấm xuất hiện hơn kém nhau $%d$ đơn vị" % (k - 1), lambda x, y: abs(x - y) == k - 1),
                              (r"tích số chấm xuất hiện bằng $12$", lambda x, y: x * y == 12)])
        b, g, doi = random.choice([
            (r"có ít nhất một con xúc xắc xuất hiện mặt $%d$ chấm" % m, lambda x, y: m in (x, y), r"Không con xúc xắc nào xuất hiện mặt $%d$ chấm" % m),
            (r"tổng số chấm xuất hiện không nhỏ hơn $%d$" % k, lambda x, y: x + y >= k, r"Tổng số chấm xuất hiện nhỏ hơn $%d$" % k),
            (r"tích số chấm xuất hiện là số chẵn", lambda x, y: x * y % 2 == 0, r"Tích số chấm xuất hiện là số lẻ")])
        if (a, b) in da_co:
            continue
        da_co.add((a, b))
        A, B = [c for c in _hai_xuc_xac() if f(*c)], [c for c in _hai_xuc_xac() if not g(*c)]
        t = 36 - len(B)
        debai = mot_cach9(r"Gieo đồng thời hai con xúc xắc cân đối và đồng chất. || Bạn Minh gieo đồng thời hai con xúc xắc cân đối và đồng chất. || Hai con xúc xắc cân đối và đồng chất được gieo đồng thời.")
        y1 = (r"Tính xác suất để %s." % a, _tex9(_Ps9(len(A), 36)),
              LY_36 + XD9 + r"Các kết quả thuận lợi là: %s, có $%d$ kết quả." % (_liet_ke9(A), len(A)) + XD9 + r"Xác suất cần tìm là $%s$." % _ps_dap9(len(A), 36))
        ly = (r"có $5\cdot 5 = 25$ kết quả" if "ít nhất" in b else r"có $3\cdot 3 = 9$ kết quả" if "tích" in b else r"gồm các kết quả: %s, có $%d$ kết quả" % (_liet_ke9(B), len(B)))
        y2 = (r"Dùng biến cố đối, tính xác suất để %s." % b, _tex9(_Ps9(t, 36)),
              r"Biến cố đối là: ``%s'', %s." % (doi, ly) + XD9 + r"Xác suất của biến cố đối là $%s$." % _ps_dap9(len(B), 36)
              + XD9 + r"Xác suất cần tìm là $1 - %s = %s$." % (_tex9(_Ps9(len(B), 36)), _tex9(_Ps9(t, 36))))
        cau += TL_answer_text(debai, [y1, y2], 0, 0, dong)
    return cau


TL9_CHON = [
    (r"Một tổ có $%d$ học sinh nam và $%d$ học sinh nữ. Chọn ngẫu nhiên $%d$ học sinh đi trực nhật.", r"học sinh nam", r"học sinh nữ", r"được chọn"),
    (r"Một hộp có $%d$ viên bi xanh và $%d$ viên bi đỏ đôi một khác nhau. Lấy ngẫu nhiên cùng lúc $%d$ viên bi.", r"viên bi xanh", r"viên bi đỏ", r"được lấy ra"),
    (r"Một lô hàng có $%d$ sản phẩm loại I và $%d$ sản phẩm loại II. Lấy ngẫu nhiên cùng lúc $%d$ sản phẩm để kiểm tra.", r"sản phẩm loại I", r"sản phẩm loại II", r"được lấy ra"),
]


def L10_C9_TH151_TH152_TL_A_02(socau, dong=1):
    """Tự luận hai đơn vị: a) xác suất theo định nghĩa cổ điển; b) xác suất của biến cố đối "có ít nhất một" (chọn từ hai loại).

    CLAUDE THEM 02/01/2027 - co Lan duyet bang dang.
    """
    C, xoay, da_co, cau = math.comb, _xoay9(len(TL9_CHON)), set(), ""
    while len(da_co) < socau:
        mau, x, y, v = TL9_CHON[next(xoay)]
        a, b, r = random.randint(4, 9), random.randint(3, 7), random.choice([2, 3])
        debai = mau % (a, b, r)
        if debai in da_co:
            continue
        da_co.add(debai)
        n = a + b
        i = random.randint(1, r - 1)
        om, t1, bu = C(n, r), C(a, i) * C(b, r - i), C(a, r)
        y1 = (r"Tính xác suất để có $%d$ %s và $%d$ %s %s." % (i, x, r - i, y, v), _tex9(_Ps9(t1, om)),
              r"Không gian mẫu có $n(\Omega) = C_{%d}^{%d} = %d$ phần tử." % (n, r, om) + XD9 + r"Số kết quả thuận lợi là $C_{%d}^{%d}\cdot C_{%d}^{%d} = %d$." % (a, i, b, r - i, t1)
              + XD9 + r"Xác suất cần tìm là $%s$." % _ps_dap9(t1, om))
        y2 = (r"Dùng biến cố đối, tính xác suất để có ít nhất một %s %s." % (y, v), _tex9(_Ps9(om - bu, om)),
              r"Biến cố đối là: ``Không có %s nào %s'', có $C_{%d}^{%d} = %d$ kết quả thuận lợi." % (y, v, a, r, bu) + XD9 + r"Xác suất của biến cố đối là $%s$." % _ps_dap9(bu, om)
              + XD9 + r"Xác suất cần tìm là $1 - %s = %s$." % (_tex9(_Ps9(bu, om)), _tex9(_Ps9(om - bu, om))))
        cau += TL_answer_text(debai, [y1, y2], 0, 0, dong)
    return cau


# ----- CLAUDE 29/12/2026 (co Lan): doi cau dan ngau nhien ngay trong ID, xem cach_hoi_chung.py -----
from cach_hoi_chung import ap_dung_chung

ap_dung_chung(globals(), r"^L10_C9_.*_\d\d$")
