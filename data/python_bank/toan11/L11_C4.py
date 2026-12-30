# -*- coding: utf-8 -*-
r"""Lớp 11 - Chương 4. Quan hệ song song trong không gian
(bộ Kết nối tri thức với cuộc sống).

CLAUDE VIET MOI 29/09/2026 - co Lan kiem tra lai noi dung toan.

Kiến thức dùng trong tệp:

  * Ba cách xác định mặt phẳng: qua ba điểm không thẳng hàng; qua một
    đường thẳng và một điểm ngoài nó; qua hai đường thẳng cắt nhau.
  * Hai mặt phẳng phân biệt có một điểm chung thì có một đường thẳng
    chung duy nhất (giao tuyến) đi qua điểm đó.
  * Hai đường thẳng trong không gian: cắt nhau, song song, trùng nhau
    (đồng phẳng) hoặc CHÉO NHAU (không đồng phẳng).
  * $d \parallel \left(P\right)$ khi $d$ và $\left(P\right)$ không có
    điểm chung; điều kiện đủ: $d \parallel d'$ với
    $d' \subset \left(P\right)$ và $d \not\subset \left(P\right)$.
  * $\left(P\right) \parallel \left(Q\right)$ khi hai mặt phẳng cắt nhau
    trong $\left(P\right)$ cùng song song với $\left(Q\right)$.
  * Định lí Thalès trong không gian: ba mặt phẳng đôi một song song chắn
    trên hai cát tuyến những đoạn thẳng TƯƠNG ỨNG TỈ LỆ.
  * Phép chiếu song song bảo toàn: tính thẳng hàng, tính song song, tỉ
    số độ dài của hai đoạn thẳng cùng phương; KHÔNG bảo toàn độ dài và
    số đo góc.

Số liệu chọn để ĐÁP SỐ ĐẸP: các bài dùng định lí Thalès đều chọn tỉ số
là phân số tối giản có mẫu nhỏ; câu trả lời ngắn luôn có đáp số viết
được đúng hai chữ số thập phân.

Bài học lớp 10 đã áp dụng: chữ tiếng Việt không nằm trần trong $...$;
không dùng **đậm**; mọi chuỗi có dấu gạch chéo đều là r"..."; mọi danh
sách phương án nhiễu đều qua _ba_nhieu4; hình vẽ bằng TikZ THUẦN
(MathJax trên web không dựng được tabular).
"""
import math
import random
from fractions import Fraction

from math_type import *          # noqa: F401,F403

# CLAUDE THEM 12/12/2026 - cô Lan duyệt lại: bảng mã lỗi làm lại theo đề chẩn đoán (data/chan_doan). Mã cũ gắn qua loi(...) trong
# chương này không còn khớp bảng mới nên TẠM VÔ HIỆU: loi() trả nguyên phương án (HS sai chấm .00). Mã hoá lại rồi xoá 2 dòng này.
def loi(khoa, gia_tri):
	return gia_tri
from sa_bon_ki_tu import sa_bon_ki_tu  # trả lời ngắn: đáp số tối đa 4 kí tự (cô Lan 28/10/2026)

DAU_THAP_PHAN = ","


def _xx(x, n=2):
    s = ("%%.%df" % n) % float(x)
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    if s in ("-0", ""):
        s = "0"
    return s.replace(".", DAU_THAP_PHAN)


def _toa(x):
    """Toạ độ TikZ - luôn dùng dấu CHẤM thập phân."""
    s = "%.3f" % float(x)
    return s.rstrip("0").rstrip(".") or "0"


def _ba_nhieu4(dapso, ung_vien, buoc=None):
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


def _chon_chi_muc(n, socau):
    r"""Chọn socau chỉ mục trong 0..n-1, KHÔNG trùng nhau chừng nào còn
    đủ; hết mẫu thì quay vòng (tránh vòng lặp vô hạn khi socau > n)."""
    ds = []
    while len(ds) < socau:
        thieu = socau - len(ds)
        ds += random.sample(range(n), min(n, thieu))
    return ds


def _ps4(p, q=1):
    f = Fraction(p, q)
    if f.denominator == 1:
        return "%d" % f.numerator
    if f < 0:
        return r"-\dfrac{%d}{%d}" % (-f.numerator, f.denominator)
    return r"\dfrac{%d}{%d}" % (f.numerator, f.denominator)


# ---------------------------------------------------------------------
# HÌNH VẼ KHÔNG GIAN - TikZ THUẦN
# Quy ước nét đứt: cạnh bị khuất sau khối vẽ bằng nét đứt.
# ---------------------------------------------------------------------

def _khung(noi_dung, ti_le=1.0):
    return ("\\begin{tikzpicture}[scale=%s,>=stealth,line join=round,"
            "font=\\footnotesize]\n%s\n\\end{tikzpicture}"
            % (_toa(ti_le), "\n".join(noi_dung)))


def _diem(ra, ten, x, y, vi_tri="below"):
    ra.append("\\fill[black] (%s,%s) circle[radius=1.4pt] "
              "node[%s]{$%s$};" % (_toa(x), _toa(y), vi_tri, ten))


def _canh(ra, p, q, net="lien"):
    kieu = "" if net == "lien" else "[dashed]"
    ra.append("\\draw%s (%s,%s) -- (%s,%s);"
              % (kieu, _toa(p[0]), _toa(p[1]), _toa(q[0]), _toa(q[1])))


# Toạ độ chuẩn dùng lại cho mọi hình chóp tứ giác S.ABCD
TOA_CHOP4 = {"A": (0.0, 0.0), "B": (4.0, 0.0), "C": (5.3, 1.5),
             "D": (1.3, 1.5), "S": (2.4, 3.8)}

# Toạ độ chuẩn cho hình chóp tam giác (tứ diện) S.ABC hoặc ABCD
TOA_TUDIEN = {"A": (0.0, 0.0), "B": (4.2, 0.0), "C": (1.5, 1.4),
              "S": (2.0, 3.6), "D": (2.0, 3.6)}


def _hinh_chop_tu_giac(them=(), diem_them=()):
    r"""Hình chóp $S.ABCD$ có đáy là hình bình hành.

    Cạnh khuất: $AD$, $DC$ và $SD$ (đỉnh $D$ nằm phía sau).
    """
    T = TOA_CHOP4
    ra = []
    for p, q in (("A", "B"), ("B", "C"), ("S", "A"), ("S", "B"),
                 ("S", "C")):
        _canh(ra, T[p], T[q])
    for p, q in (("A", "D"), ("D", "C"), ("S", "D")):
        _canh(ra, T[p], T[q], "dut")
    for ten, vt in (("A", "below left"), ("B", "below right"),
                    ("C", "right"), ("D", "left"), ("S", "above")):
        _diem(ra, ten, T[ten][0], T[ten][1], vt)
    ra.extend(them)
    for ten, x, y, vt in diem_them:
        _diem(ra, ten, x, y, vt)
    return _khung(ra, 0.95)


def _hinh_tu_dien(ten_dinh="D", them=(), diem_them=()):
    r"""Tứ diện $ABC%s$ - cạnh khuất là các cạnh đi qua $C$ (đỉnh sau)."""
    T = TOA_TUDIEN
    ra = []
    for p, q in (("A", "B"), ("A", "S"), ("B", "S")):
        _canh(ra, T[p], T[q])
    for p, q in (("A", "C"), ("B", "C"), ("C", "S")):
        _canh(ra, T[p], T[q], "dut")
    for ten, vt in (("A", "below left"), ("B", "below right"),
                    ("C", "below")):
        _diem(ra, ten, T[ten][0], T[ten][1], vt)
    _diem(ra, ten_dinh, T["S"][0], T["S"][1], "above")
    ra.extend(them)
    for ten, x, y, vt in diem_them:
        _diem(ra, ten, x, y, vt)
    return _khung(ra, 0.95)


# Toạ độ chuẩn cho hình hộp ABCD.A'B'C'D'
def _toa_hop():
    dx, dy, h = 4.0, 1.5, 3.0
    lech = (1.3, dy)
    A = (0.0, 0.0)
    B = (dx, 0.0)
    C = (dx + lech[0], lech[1])
    D = (lech[0], lech[1])
    return {"A": A, "B": B, "C": C, "D": D,
            "A'": (A[0], A[1] + h), "B'": (B[0], B[1] + h),
            "C'": (C[0], C[1] + h), "D'": (D[0], D[1] + h)}


def _hinh_hop(them=(), diem_them=()):
    r"""Hình hộp $ABCD.A'B'C'D'$; cạnh khuất là các cạnh đi qua $D$."""
    T = _toa_hop()
    ra = []
    lien = [("A", "B"), ("B", "C"), ("A", "A'"), ("B", "B'"),
            ("C", "C'"), ("A'", "B'"), ("B'", "C'"), ("C'", "D'"),
            ("D'", "A'")]
    dut = [("A", "D"), ("D", "C"), ("D", "D'")]
    for p, q in lien:
        _canh(ra, T[p], T[q])
    for p, q in dut:
        _canh(ra, T[p], T[q], "dut")
    for ten, vt in (("A", "below left"), ("B", "below right"),
                    ("C", "right"), ("D", "left"),
                    ("A'", "left"), ("B'", "right"), ("C'", "right"),
                    ("D'", "above left")):
        _diem(ra, ten, T[ten][0], T[ten][1], vt)
    ra.extend(them)
    for ten, x, y, vt in diem_them:
        _diem(ra, ten, x, y, vt)
    return _khung(ra, 0.9)


# =====================================================================
# BÀI 10. ĐƯỜNG THẲNG VÀ MẶT PHẲNG TRONG KHÔNG GIAN
# =====================================================================

# ---------------------------------------------------------------------
# Mã lỗi (docs/31): khoá của từng phương án nhiễu trong các bảng MAU (03/12/2026).
# _KHOA_MAU[tên đơn vị][chỉ số mẫu] = danh sách khoá theo đúng thứ tự phương án nhiễu của mẫu đó.
# ---------------------------------------------------------------------
_KHOA_MAU = {'B10_NB048': [[1, 2, 2], [2, 2, 2], [3, 3, 3]], 'B10_NB053': [[1, 1, 1], [2, 2, 2], [1, 1, 1], [2, 2, 2]], 'B10_TH049': [[1, 2, 3], [1, 2, 3], [1, 2, 3], [1, 4, 2]], 'B10_TH050': [[1, 1, 2], [1, 1, 2], [1, 1, 2], [1, 1, 2]], 'B10_TH051': [[1, 2, 2], [1, 2, 2], [1, 1, 2]], 'B10_VD052': [[1, 2, 2], [2, 2, 2], [1, 2, 2]], 'B11_NB055': [[1, 1, 1], [2, 3, 4], [3, 2, 5]], 'B11_TH056': [[1, 1, 1], [2, 2, 2], [3, 3, 3]], 'B11_VD057': [[1, 1, 1], [2, 2, 2], [2, 2, 2]], 'B12_NB058': [[1, 1, 2], [3, 3, 3]], 'B12_TH059': [[1, 2, 3], [4, 4, 5]], 'B12_TH060': [[1, 2, 3], [1, 2, 3]], 'B12_VD061': [[1, 1, 1], [2, 2, 2], [2, 2, 2]], 'B13_NB062': [[1, 1, 2], [3, 3, 3]], 'B13_TH063': [[1, 2, 3], [4, 4, 4]], 'B13_TH064': [[1, 1, 1], [2, 2, 2], [3, 3, 3]], 'B13_TH066': [[1, 1, 1], [2, 2, 2], [1, 1, 1]], 'B13_VD067': [[1, 1, 1], [2, 2, 2], [3, 3, 3]], 'B14_NB068': [[1, 1, 1], [2, 2, 2], [3, 3, 3]], 'B14_TH069': [[1, 1, 1], [2, 2, 2], [3, 3, 3]], 'B14_TH070': [[1, 2, 2], [1, 1, 1], [3, 3, 3]]}


def _gan_khoa(ten, i, nhieu, dang=None):
    """Gắn khoá lỗi cho từng phương án nhiễu của mẫu thứ i; dang = hàm biến nhiễu thành LaTeX (nếu cần)."""
    ks = _KHOA_MAU[ten][i]
    ra = []
    for j, v in enumerate(list(nhieu)):
        x = dang(v) if dang else v
        ra.append(loi(ks[j], x) if j < len(ks) and ks[j] else x)
    return ra



def L11_C4_B10_NB048_MC_A_01(socau, dang=1):
    r"""Quan hệ liên thuộc giữa điểm, đường thẳng, mặt phẳng.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    MAU = [
        (r"Nếu một đường thẳng có HAI điểm phân biệt thuộc một mặt phẳng "
         r"thì mọi điểm của đường thẳng đó đều thuộc mặt phẳng ấy.",
         [r"Nếu một đường thẳng có một điểm thuộc một mặt phẳng thì đường "
          r"thẳng đó nằm trong mặt phẳng ấy.",
          r"Một đường thẳng và một mặt phẳng luôn có đúng một điểm chung.",
          r"Hai mặt phẳng phân biệt luôn không có điểm chung."],
         r"Đây là một tính chất thừa nhận của hình học không gian: hai "
         r"điểm đã xác định duy nhất một đường thẳng, nên nếu cả hai cùng "
         r"nằm trong mặt phẳng thì cả đường thẳng nằm trong mặt phẳng."),
        (r"Nếu hai mặt phẳng phân biệt có một điểm chung thì chúng có một "
         r"đường thẳng chung duy nhất đi qua điểm đó.",
         [r"Hai mặt phẳng phân biệt có một điểm chung thì có vô số đường "
          r"thẳng chung.",
          r"Hai mặt phẳng phân biệt luôn có đúng một điểm chung.",
          r"Hai mặt phẳng phân biệt không thể có điểm chung."],
         r"Đường thẳng chung duy nhất đó gọi là GIAO TUYẾN của hai mặt "
         r"phẳng. Nếu có hai đường thẳng chung phân biệt thì hai mặt "
         r"phẳng sẽ trùng nhau."),
        (r"Có duy nhất một mặt phẳng đi qua ba điểm KHÔNG THẲNG HÀNG cho "
         r"trước.",
         [r"Có duy nhất một mặt phẳng đi qua ba điểm bất kì.",
          r"Có duy nhất một mặt phẳng đi qua hai điểm phân biệt.",
          r"Qua ba điểm thẳng hàng có duy nhất một mặt phẳng."],
         r"Nếu ba điểm THẲNG HÀNG thì có VÔ SỐ mặt phẳng đi qua chúng, "
         r"nên điều kiện ``không thẳng hàng'' là bắt buộc."),
    ]
    gt = _chon_chi_muc(len(MAU), socau)

    cauTN = ""
    for i in gt:
        dung, nhieu, ly_do = MAU[i]
        debai = r"Khẳng định nào sau đây ĐÚNG?"
        giai = dung + "\\\\\n" + ly_do
        cauTN += _MC_khong_cham(debai, dung, _gan_khoa("B10_NB048", i, nhieu), giai, 0, 0,
                                   dang)
    return cauTN


def L11_C4_B10_NB053_MC_A_01(socau, dang=1):
    r"""Nhận biết hình chóp, hình tứ diện.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    MAU = [
        (r"Hình chóp $S.ABCD$ có bao nhiêu mặt?", "5",
         ["4", "6", "8"],
         r"Hình chóp $S.ABCD$ có $1$ mặt đáy $ABCD$ và $4$ mặt bên "
         r"$SAB$, $SBC$, $SCD$, $SDA$, tổng cộng $5$ mặt."),
        (r"Hình chóp $S.ABCD$ có bao nhiêu cạnh?", "8",
         ["4", "5", "6"],
         r"Có $4$ cạnh đáy $AB$, $BC$, $CD$, $DA$ và $4$ cạnh bên $SA$, "
         r"$SB$, $SC$, $SD$, tổng cộng $8$ cạnh."),
        (r"Hình tứ diện $ABCD$ có bao nhiêu mặt?", "4",
         ["3", "5", "6"],
         r"Bốn mặt của tứ diện là các tam giác $ABC$, $ABD$, $ACD$, "
         r"$BCD$."),
        (r"Hình tứ diện $ABCD$ có bao nhiêu cạnh?", "6",
         ["4", "5", "8"],
         r"Sáu cạnh là $AB$, $AC$, $AD$, $BC$, $BD$, $CD$; mỗi cặp trong "
         r"bốn đỉnh cho một cạnh."),
    ]
    gt = _chon_chi_muc(len(MAU), socau)

    cauTN = ""
    for i in gt:
        hoi, dap, nhieu, ly_do = MAU[i]
        hinh = (_hinh_chop_tu_giac() if "chóp" in hoi
                else _hinh_tu_dien())
        dung = "$%s$" % dap
        cauTN += MC_SA_answer_text(hoi, dung, _gan_khoa("B10_NB053", i, nhieu, lambda v: "$%s$" % v),
                                   ly_do, hinh, 0, dang)
    return cauTN


def L11_C4_B10_TH049_MC_A_01(socau, dang=1):
    r"""Ba cách xác định một mặt phẳng.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    MAU = [
        (r"Qua ba điểm không thẳng hàng xác định được bao nhiêu mặt "
         r"phẳng?", "1", ["0", "2", "vô số"],
         r"Đây là cách xác định mặt phẳng thứ nhất: ba điểm không thẳng "
         r"hàng xác định DUY NHẤT một mặt phẳng."),
        (r"Qua một đường thẳng và một điểm không thuộc đường thẳng đó xác "
         r"định được bao nhiêu mặt phẳng?", "1", ["0", "2", "vô số"],
         r"Đây là cách xác định mặt phẳng thứ hai. Lấy thêm hai điểm trên "
         r"đường thẳng, ta quay về ba điểm không thẳng hàng."),
        (r"Qua hai đường thẳng CẮT NHAU xác định được bao nhiêu mặt "
         r"phẳng?", "1", ["0", "2", "vô số"],
         r"Đây là cách xác định mặt phẳng thứ ba. Chú ý hai đường thẳng "
         r"CHÉO NHAU thì KHÔNG xác định được mặt phẳng nào."),
        (r"Qua hai điểm phân biệt xác định được bao nhiêu mặt phẳng?",
         "vô số", ["0", "1", "2"],
         r"Hai điểm chỉ xác định một ĐƯỜNG THẲNG; có vô số mặt phẳng chứa "
         r"đường thẳng đó."),
    ]
    gt = _chon_chi_muc(len(MAU), socau)

    cauTN = ""
    for i in gt:
        hoi, dap, nhieu, ly_do = MAU[i]
        dung = ("$%s$" % dap) if dap.isdigit() else dap
        ds = _gan_khoa("B10_TH049", i, nhieu, lambda v: ("$%s$" % v) if v.isdigit() else v)
        cauTN += MC_SA_answer_text(hoi, dung, ds, ly_do, 0, 0, dang)
    return cauTN


def L11_C4_B10_TH050_MC_A_01(socau, dang=1):
    r"""Tìm giao tuyến của hai mặt phẳng trong hình chóp.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    MAU = [
        (r"\left(SAC\right)", r"\left(SBD\right)", "SO",
         r"$O$ là giao điểm của hai đường chéo $AC$ và $BD$",
         ["SA", "SB", "AC"]),
        (r"\left(SAB\right)", r"\left(SCD\right)", "Sx",
         r"$Sx$ là đường thẳng qua $S$ và song song với $AB$, $CD$",
         ["SA", "SC", "AB"]),
        (r"\left(SAB\right)", r"\left(SBC\right)", "SB",
         r"$S$ và $B$ là hai điểm chung của hai mặt phẳng",
         ["SA", "SC", "AC"]),
        (r"\left(SAD\right)", r"\left(SCD\right)", "SD",
         r"$S$ và $D$ là hai điểm chung của hai mặt phẳng",
         ["SA", "SC", "AD"]),
    ]
    gt = _chon_chi_muc(len(MAU), socau)

    cauTN = ""
    for i in gt:
        mp1, mp2, dap, ly_do, nhieu = MAU[i]
        hinh = _hinh_chop_tu_giac()
        dung = "$%s$" % dap
        debai = (r"Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình "
                 r"hành. Giao tuyến của hai mặt phẳng $%s$ và $%s$ là"
                 % (mp1, mp2))
        if dap == "SO":
            giai = (r"$S$ là điểm chung thứ nhất của $%s$ và $%s$."
                    % (mp1, mp2) +
                    "\\\\\n"
                    r"Gọi $O = AC \cap BD$. Vì $O \in AC \subset %s$ và "
                    r"$O \in BD \subset %s$ nên $O$ là điểm chung thứ hai."
                    % (mp1, mp2) +
                    "\\\\\n"
                    r"Hai mặt phẳng phân biệt có hai điểm chung $S$ và "
                    r"$O$ nên giao tuyến là đường thẳng $SO$.")
        elif dap == "Sx":
            giai = (r"$S$ là điểm chung của $%s$ và $%s$." % (mp1, mp2) +
                    "\\\\\n"
                    r"Trong $%s$ có $AB$, trong $%s$ có $CD$, mà "
                    r"$AB \parallel CD$ (hai cạnh đối hình bình hành)."
                    % (mp1, mp2) +
                    "\\\\\n"
                    r"Theo định lí về giao tuyến của ba mặt phẳng, giao "
                    r"tuyến là đường thẳng $Sx$ đi qua $S$ và song song "
                    r"với $AB$ (và $CD$).")
        else:
            giai = (r"%s, nên giao tuyến của chúng là đường thẳng $%s$."
                    % (ly_do, dap) +
                    "\\\\\n"
                    r"Hai mặt phẳng phân biệt có hai điểm chung thì giao "
                    r"tuyến chính là đường thẳng đi qua hai điểm đó.")
        cauTN += MC_SA_answer_text(debai, dung,
                                   _gan_khoa("B10_TH050", i, nhieu, lambda v: "$%s$" % v), giai,
                                   hinh, 0, dang)
    return cauTN


def L11_C4_B10_TH050_TL_A_01(socau, dong=1):
    r"""Tự luận: xác định giao tuyến của hai mặt phẳng.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = _chon_chi_muc(2, socau)

    cauTN = ""
    for i in gt:
        hinh = _hinh_chop_tu_giac()
        debai = (r"Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành "
                 r"tâm $O$ (giao điểm hai đường chéo).")

        hoi_a = r"Tìm giao tuyến của $\left(SAC\right)$ và $\left(SBD\right)$."
        giai_a = (r"$S$ thuộc cả hai mặt phẳng nên là điểm chung thứ nhất." +
                  "\\\\\n"
                  r"$O = AC \cap BD$ mà $AC \subset \left(SAC\right)$ và "
                  r"$BD \subset \left(SBD\right)$, nên $O$ là điểm chung "
                  r"thứ hai." +
                  "\\\\\n"
                  r"Vậy $\left(SAC\right) \cap \left(SBD\right) = SO$.")

        hoi_b = r"Tìm giao tuyến của $\left(SAB\right)$ và $\left(SCD\right)$."
        giai_b = (r"$S$ là điểm chung của hai mặt phẳng." +
                  "\\\\\n"
                  r"$AB \subset \left(SAB\right)$, "
                  r"$CD \subset \left(SCD\right)$ và $AB \parallel CD$ "
                  r"(hai cạnh đối của hình bình hành)." +
                  "\\\\\n"
                  r"Theo định lí về giao tuyến của ba mặt phẳng, giao "
                  r"tuyến là đường thẳng $Sx$ qua $S$ và song song với "
                  r"$AB$.")

        hoi_c = (r"Gọi $M$ là trung điểm $SA$. Tìm giao tuyến của "
                 r"$\left(MBD\right)$ và $\left(SAC\right)$.")
        giai_c = (r"$M \in SA \subset \left(SAC\right)$ và "
                  r"$M \in \left(MBD\right)$ nên $M$ là điểm chung thứ "
                  r"nhất." +
                  "\\\\\n"
                  r"$O \in BD \subset \left(MBD\right)$ và "
                  r"$O \in AC \subset \left(SAC\right)$ nên $O$ là điểm "
                  r"chung thứ hai." +
                  "\\\\\n"
                  r"Vậy $\left(MBD\right) \cap \left(SAC\right) = MO$.")

        ds_abcd = [(hoi_a, r"SO", giai_a),
                   (hoi_b, r"Sx \parallel AB", giai_b),
                   (hoi_c, r"MO", giai_c)]
        cauTN += TL_answer_text(debai, ds_abcd, hinh, 0, dong)
    return cauTN


def L11_C4_B10_TH051_MC_A_01(socau, dang=1):
    r"""Tìm giao điểm của đường thẳng và mặt phẳng.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    MAU = [
        (r"đường thẳng $SO$ và mặt phẳng $\left(ABCD\right)$", "O",
         ["S", "A", "C"],
         r"$O \in AC \subset \left(ABCD\right)$ và $O \in SO$, mà $SO$ "
         r"không nằm trong $\left(ABCD\right)$ nên $O$ là giao điểm duy "
         r"nhất."),
        (r"đường thẳng $SA$ và mặt phẳng $\left(ABCD\right)$", "A",
         ["S", "O", "B"],
         r"$A$ vừa thuộc $SA$ vừa thuộc $\left(ABCD\right)$; $SA$ không "
         r"nằm trong $\left(ABCD\right)$ nên giao điểm duy nhất là $A$."),
        (r"đường thẳng $AC$ và mặt phẳng $\left(SBD\right)$", "O",
         ["A", "C", "S"],
         r"$O = AC \cap BD$ mà $BD \subset \left(SBD\right)$, nên "
         r"$O \in AC \cap \left(SBD\right)$; $AC$ không nằm trong "
         r"$\left(SBD\right)$ nên giao điểm duy nhất là $O$."),
    ]
    gt = _chon_chi_muc(len(MAU), socau)

    cauTN = ""
    for i in gt:
        mo_ta, dap, nhieu, ly_do = MAU[i]
        hinh = _hinh_chop_tu_giac()
        debai = (r"Cho hình chóp $S.ABCD$ có đáy là hình bình hành tâm "
                 r"$O$. Giao điểm của %s là điểm nào?" % mo_ta)
        giai = (r"Muốn tìm giao điểm của một đường thẳng với một mặt "
                r"phẳng, ta tìm một điểm vừa thuộc đường thẳng vừa thuộc "
                r"mặt phẳng." +
                "\\\\\n" + ly_do)
        cauTN += MC_SA_answer_text(debai, "$%s$" % dap,
                                   _gan_khoa("B10_TH051", i, nhieu, lambda v: "$%s$" % v), giai,
                                   hinh, 0, dang)
    return cauTN


def L11_C4_B10_TH051_TL_A_01(socau, dong=1):
    r"""Tự luận: xác định giao điểm của đường thẳng và mặt phẳng.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = _chon_chi_muc(2, socau)

    cauTN = ""
    for i in gt:
        hinh = _hinh_chop_tu_giac()
        debai = (r"Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành "
                 r"tâm $O$. Gọi $M$ là trung điểm của $SC$.")

        hoi_a = (r"Tìm giao điểm của đường thẳng $SO$ với mặt phẳng "
                 r"$\left(ABCD\right)$.")
        giai_a = (r"$O \in AC \subset \left(ABCD\right)$ và $O \in SO$." +
                  "\\\\\n"
                  r"Vì $SO \not\subset \left(ABCD\right)$ nên $O$ là giao "
                  r"điểm duy nhất.")

        hoi_b = (r"Tìm giao điểm của đường thẳng $AM$ với mặt phẳng "
                 r"$\left(SBD\right)$.")
        giai_b = (r"Xét mặt phẳng phụ $\left(SAC\right)$ chứa $AM$." +
                  "\\\\\n"
                  r"$\left(SAC\right) \cap \left(SBD\right) = SO$." +
                  "\\\\\n"
                  r"Trong mặt phẳng $\left(SAC\right)$, gọi "
                  r"$I = AM \cap SO$." +
                  "\\\\\n"
                  r"Khi đó $I \in AM$ và $I \in SO \subset "
                  r"\left(SBD\right)$, nên $I$ là giao điểm cần tìm.")

        hoi_c = (r"Nêu các bước chung để tìm giao điểm của một đường "
                 r"thẳng $d$ với một mặt phẳng $\left(P\right)$.")
        giai_c = (r"Bước 1: chọn một mặt phẳng phụ $\left(Q\right)$ chứa "
                  r"$d$ và cắt $\left(P\right)$." +
                  "\\\\\n"
                  r"Bước 2: tìm giao tuyến $a$ của $\left(P\right)$ và "
                  r"$\left(Q\right)$." +
                  "\\\\\n"
                  r"Bước 3: trong $\left(Q\right)$, tìm giao điểm của $d$ "
                  r"với $a$; đó chính là giao điểm của $d$ với "
                  r"$\left(P\right)$.")

        ds_abcd = [(hoi_a, r"O", giai_a),
                   (hoi_b, r"I = AM \cap SO", giai_b),
                   (hoi_c, r"\text{Dùng mặt phẳng phụ chứa } d", giai_c)]
        cauTN += TL_answer_text(debai, ds_abcd, hinh, 0, dong)
    return cauTN


def L11_C4_B10_VD052_MC_A_01(socau, dang=1):
    r"""Thiết diện của hình chóp - số cạnh của thiết diện.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    MAU = [
        (r"Cho hình chóp $S.ABCD$ có đáy là hình bình hành. Gọi $M$, $N$ "
         r"lần lượt là trung điểm của $SB$, $SD$. Thiết diện của hình "
         r"chóp cắt bởi mặt phẳng $\left(AMN\right)$ là đa giác có bao "
         r"nhiêu cạnh?", "4", ["3", "5", "6"],
         r"Mặt phẳng $\left(AMN\right)$ cắt các mặt $\left(SAB\right)$, "
         r"$\left(SBC\right)$, $\left(SCD\right)$, $\left(SAD\right)$." +
         "\\\\\n" +
         r"Nó cắt $SC$ tại một điểm $P$, nên thiết diện là tứ giác "
         r"$AMPN$ - đa giác có $4$ cạnh."),
        (r"Cho hình chóp $S.ABCD$. Thiết diện của hình chóp cắt bởi mặt "
         r"phẳng $\left(SAC\right)$ là đa giác có bao nhiêu cạnh?",
         "3", ["4", "5", "6"],
         r"$\left(SAC\right)$ cắt hình chóp theo tam giác $SAC$ (mặt "
         r"phẳng này chứa $S$, $A$, $C$ đều là đỉnh của hình chóp)." +
         "\\\\\n" +
         r"Vậy thiết diện là tam giác, có $3$ cạnh."),
        (r"Cho hình chóp $S.ABCD$ có đáy là hình bình hành. Gọi $M$ là "
         r"trung điểm $SA$. Thiết diện cắt bởi mặt phẳng $\left(MBC"
         r"\right)$ là đa giác có bao nhiêu cạnh?", "4", ["3", "5", "6"],
         r"$\left(MBC\right)$ chứa $BC$ mà $BC \parallel AD$, nên giao "
         r"tuyến với $\left(SAD\right)$ là đường thẳng qua $M$ song song "
         r"với $AD$, cắt $SD$ tại $N$." +
         "\\\\\n" +
         r"Thiết diện là tứ giác $MBCN$ - có $4$ cạnh."),
    ]
    gt = _chon_chi_muc(len(MAU), socau)

    cauTN = ""
    for i in gt:
        hoi, dap, nhieu, giai = MAU[i]
        hinh = _hinh_chop_tu_giac()
        cauTN += MC_SA_answer_text(hoi, "$%s$" % dap,
                                   _gan_khoa("B10_VD052", i, nhieu, lambda v: "$%s$" % v), giai,
                                   hinh, 0, dang)
    return cauTN


def L11_C4_B10_VD052_SA_A_01(socau):
    r"""Đếm giao tuyến, cặp cạnh chéo nhau - trả lời ngắn (NGUYÊN).

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    MAU = [
        (r"Cho hình tứ diện $ABCD$. Trong sáu cạnh của tứ diện, có bao "
         r"nhiêu cặp cạnh CHÉO NHAU?", 3, "tudien",
         r"Hai cạnh chéo nhau là hai cạnh không có đỉnh chung." +
         "\\\\\n" +
         r"Các cặp đó là $AB$ và $CD$; $AC$ và $BD$; $AD$ và $BC$." +
         "\\\\\n" +
         r"Vậy có $3$ cặp cạnh chéo nhau."),
        (r"Cho hình tứ diện $ABCD$. Có bao nhiêu mặt phẳng đi qua ba "
         r"trong bốn đỉnh của tứ diện?", 4, "tudien",
         r"Mỗi cách chọn $3$ đỉnh trong $4$ đỉnh cho một mặt phẳng, và "
         r"bốn đỉnh của tứ diện không đồng phẳng nên bốn mặt phẳng đó "
         r"phân biệt." + "\\\\\n" +
         r"Số mặt phẳng là $C_{4}^{3} = 4$."),
        (r"Cho hình chóp $S.ABCD$ có đáy là hình bình hành. Có bao nhiêu "
         r"cạnh của hình chóp chéo nhau với cạnh $AB$?", 2, "chop4",
         r"Cạnh chéo với $AB$ là cạnh không cắt $AB$ và không cùng nằm "
         r"trong một mặt phẳng với $AB$." + "\\\\\n" +
         r"Đó là $SC$ và $SD$. (Các cạnh $BC$, $AD$, $SA$, $SB$ đều cắt "
         r"$AB$; còn $CD \parallel AB$.)" + "\\\\\n" +
         r"Vậy có $2$ cạnh."),
        (r"Cho hình hộp $ABCD.A'B'C'D'$. Có bao nhiêu cạnh của hình hộp "
         r"song song với cạnh $AB$?", 3, "hop",
         r"Các cạnh song song với $AB$ là $CD$, $A'B'$ và $C'D'$." +
         "\\\\\n" +
         r"Vậy có $3$ cạnh (không kể chính $AB$)."),
    ]
    gt = _chon_chi_muc(len(MAU), socau)

    cau = ""
    for i in gt:
        hoi, dap, loai, giai = MAU[i]
        hinh = {"tudien": _hinh_tu_dien(), "chop4": _hinh_chop_tu_giac(),
                "hop": _hinh_hop()}[loai]
        nhieu = _ba_nhieu4(str(dap), [str(dap + 1), str(dap - 1),
                                      str(2 * dap)],
                           buoc=lambda t: str(dap + t + 1))
        cau += MC_SA_answer_const(hoi, str(dap), nhieu, giai, hinh, 0, 2)
    return cau


def L11_C4_B10_VD052_TL_A_01(socau, dong=1):
    r"""Tự luận: bài toán thiết diện của hình chóp.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = _chon_chi_muc(2, socau)

    cauTN = ""
    for i in gt:
        hinh = _hinh_chop_tu_giac()
        debai = (r"Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình "
                 r"hành. Gọi $M$ là trung điểm của cạnh $SA$.")

        hoi_a = (r"Tìm giao tuyến của $\left(MBC\right)$ và "
                 r"$\left(SAD\right)$.")
        giai_a = (r"$M \in SA \subset \left(SAD\right)$ và "
                  r"$M \in \left(MBC\right)$ nên $M$ là điểm chung." +
                  "\\\\\n"
                  r"$BC \subset \left(MBC\right)$, "
                  r"$AD \subset \left(SAD\right)$ và $BC \parallel AD$." +
                  "\\\\\n"
                  r"Vậy giao tuyến là đường thẳng qua $M$ và song song "
                  r"với $AD$; gọi $N$ là giao điểm của đường thẳng đó với "
                  r"$SD$ thì giao tuyến là $MN$.")

        hoi_b = (r"Xác định thiết diện của hình chóp khi cắt bởi mặt "
                 r"phẳng $\left(MBC\right)$.")
        giai_b = (r"$\left(MBC\right)$ cắt $\left(SAB\right)$ theo $MB$, "
                  r"cắt $\left(ABCD\right)$ theo $BC$," +
                  "\\\\\n"
                  r"cắt $\left(SCD\right)$ theo $CN$ và cắt "
                  r"$\left(SAD\right)$ theo $NM$." +
                  "\\\\\n"
                  r"Vậy thiết diện là tứ giác $MBCN$.")

        hoi_c = r"Chứng minh thiết diện $MBCN$ là một hình thang."
        giai_c = (r"Theo câu a, $MN \parallel AD$." +
                  "\\\\\n"
                  r"Mà $BC \parallel AD$ (hai cạnh đối của hình bình "
                  r"hành), nên $MN \parallel BC$." +
                  "\\\\\n"
                  r"Tứ giác $MBCN$ có $MN \parallel BC$ nên là hình "
                  r"thang." +
                  "\\\\\n"
                  r"(Thêm: $MN$ là đường trung bình của tam giác $SAD$ "
                  r"nên $MN = \dfrac{1}{2}AD = \dfrac{1}{2}BC$, do đó "
                  r"$MBCN$ không phải hình bình hành.)")

        ds_abcd = [(hoi_a, r"MN \parallel AD", giai_a),
                   (hoi_b, r"\text{Tứ giác } MBCN", giai_b),
                   (hoi_c, r"MN \parallel BC", giai_c)]
        cauTN += TL_answer_text(debai, ds_abcd, hinh, 0, dong)
    return cauTN


def L11_C4_B10_VD054_MC_A_01(socau, dang=1):
    r"""Vận dụng kiến thức về đường thẳng, mặt phẳng trong không gian.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        n = random.choice([4, 5, 6, 7])
        if n not in gt:
            gt.append(n)

    cauTN = ""
    for n in gt:
        so = math.comb(n, 3)
        dung = "$%d$" % so
        nhieu = _ba_nhieu4(dung,
                           ["$%d$" % math.comb(n, 2), "$%d$" % n,
                            "$%d$" % math.comb(n, 4)],
                           buoc=lambda t: "$%d$" % (so + t))
        debai = (r"Trong không gian cho $%d$ điểm phân biệt, trong đó "
                 r"không có bốn điểm nào đồng phẳng. Có bao nhiêu mặt "
                 r"phẳng đi qua ba trong $%d$ điểm đó?" % (n, n))
        giai = (r"Vì không có bốn điểm nào đồng phẳng nên cũng không có "
                r"ba điểm nào thẳng hàng." +
                "\\\\\n"
                r"Do đó mỗi cách chọn $3$ điểm cho đúng MỘT mặt phẳng, và "
                r"hai cách chọn khác nhau cho hai mặt phẳng khác nhau." +
                "\\\\\n"
                r"Số mặt phẳng là $C_{%d}^{3} = %d$." % (n, so) +
                "\\\\\n"
                r"Chú ý nếu có bốn điểm đồng phẳng thì phải trừ bớt, vì "
                r"bốn điểm đó chỉ cho MỘT mặt phẳng chứ không phải $4$.")
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L11_C4_B10_VD054_SA_A_01(socau):
    r"""Đếm mặt phẳng, giao tuyến - trả lời ngắn (đáp số NGUYÊN).

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        n = random.choice([4, 5, 6, 7, 8])
        if n not in gt:
            gt.append(n)

    cau = ""
    for n in gt:
        so = math.comb(n, 3)
        debai = (r"Trong không gian cho $%d$ điểm phân biệt, trong đó "
                 r"không có bốn điểm nào đồng phẳng. Hỏi có bao nhiêu mặt "
                 r"phẳng đi qua ba trong $%d$ điểm đó?" % (n, n))
        giai = (r"Không có bốn điểm nào đồng phẳng nên cũng không có ba "
                r"điểm nào thẳng hàng; mỗi bộ ba điểm cho đúng một mặt "
                r"phẳng." +
                "\\\\\n"
                r"Số mặt phẳng là $C_{%d}^{3} = "
                r"\dfrac{%d\cdot %d\cdot %d}{6} = %d$."
                % (n, n, n - 1, n - 2, so))
        nhieu = _ba_nhieu4(str(so), [str(math.comb(n, 2)), str(n),
                                     str(so + 1)],
                           buoc=lambda t: str(so + t + 1))
        cau += MC_SA_answer_const(debai, str(so), nhieu, giai, 0, 0, 2)
    return cau


def L11_C4_B10_VD054_TL_A_01(socau, dong=1):
    r"""Tự luận: tổng hợp về đường thẳng và mặt phẳng trong không gian.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = _chon_chi_muc(2, socau)

    cauTN = ""
    for i in gt:
        hinh = _hinh_tu_dien()
        debai = (r"Cho hình tứ diện $ABCD$. Gọi $M$, $N$ lần lượt là "
                 r"trung điểm của $AB$ và $CD$.")

        hoi_a = (r"Chứng minh rằng hai đường thẳng $AB$ và $CD$ chéo "
                 r"nhau.")
        giai_a = (r"Giả sử $AB$ và $CD$ đồng phẳng, tức cùng nằm trong "
                  r"một mặt phẳng $\left(P\right)$." +
                  "\\\\\n"
                  r"Khi đó bốn điểm $A$, $B$, $C$, $D$ đều thuộc "
                  r"$\left(P\right)$, tức là bốn đỉnh đồng phẳng." +
                  "\\\\\n"
                  r"Điều này trái với giả thiết $ABCD$ là tứ diện. Vậy "
                  r"$AB$ và $CD$ chéo nhau.")

        hoi_b = (r"Tìm giao tuyến của hai mặt phẳng $\left(ABN\right)$ "
                 r"và $\left(CDM\right)$.")
        giai_b = (r"$M$ là trung điểm $AB$ nên "
                  r"$M \in AB \subset \left(ABN\right)$; "
                  r"$M \in \left(CDM\right)$." +
                  "\\\\\n"
                  r"$N$ là trung điểm $CD$ nên "
                  r"$N \in CD \subset \left(CDM\right)$; "
                  r"$N \in \left(ABN\right)$." +
                  "\\\\\n"
                  r"Hai mặt phẳng phân biệt có hai điểm chung $M$, $N$ "
                  r"nên giao tuyến là đường thẳng $MN$.")

        hoi_c = (r"Gọi $G$ là trọng tâm tam giác $BCD$. Tìm giao điểm của "
                 r"đường thẳng $AG$ với mặt phẳng $\left(BCD\right)$.")
        giai_c = (r"$G$ là trọng tâm tam giác $BCD$ nên "
                  r"$G \in \left(BCD\right)$." +
                  "\\\\\n"
                  r"Mặt khác $G \in AG$." +
                  "\\\\\n"
                  r"Vì $A \notin \left(BCD\right)$ nên "
                  r"$AG \not\subset \left(BCD\right)$, do đó $G$ là giao "
                  r"điểm DUY NHẤT.")

        ds_abcd = [(hoi_a, r"AB \text{ và } CD \text{ chéo nhau}", giai_a),
                   (hoi_b, r"MN", giai_b), (hoi_c, r"G", giai_c)]
        cauTN += TL_answer_text(debai, ds_abcd, hinh, 0, dong)
    return cauTN


# =====================================================================
# BÀI 11. HAI ĐƯỜNG THẲNG SONG SONG
# =====================================================================

def L11_C4_B11_NB055_MC_A_01(socau, dang=1):
    r"""Vị trí tương đối của hai đường thẳng trong không gian.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    MAU = [
        (r"Hai đường thẳng phân biệt trong không gian có thể ở những vị "
         r"trí tương đối nào?",
         r"Cắt nhau, song song hoặc chéo nhau",
         [r"Chỉ cắt nhau hoặc song song",
          r"Chỉ song song hoặc chéo nhau",
          r"Luôn luôn chéo nhau"],
         r"Hai đường thẳng phân biệt hoặc ĐỒNG PHẲNG (khi đó cắt nhau "
         r"hoặc song song), hoặc KHÔNG đồng phẳng (khi đó chéo nhau)."),
        (r"Hai đường thẳng gọi là CHÉO NHAU khi nào?",
         r"Khi chúng không cùng nằm trong bất kì mặt phẳng nào",
         [r"Khi chúng không có điểm chung",
          r"Khi chúng cùng nằm trong một mặt phẳng và không cắt nhau",
          r"Khi chúng vuông góc với nhau"],
         r"Hai đường thẳng SONG SONG cũng không có điểm chung, nhưng "
         r"chúng ĐỒNG PHẲNG. Điểm khác biệt của hai đường chéo nhau là "
         r"không có mặt phẳng nào chứa cả hai."),
        (r"Hai đường thẳng gọi là SONG SONG khi nào?",
         r"Khi chúng đồng phẳng và không có điểm chung",
         [r"Khi chúng không có điểm chung",
          r"Khi chúng không cùng nằm trong một mặt phẳng nào",
          r"Khi chúng có đúng một điểm chung"],
         r"Điều kiện ``đồng phẳng'' là bắt buộc, nếu thiếu thì hai đường "
         r"chéo nhau cũng thoả mãn."),
    ]
    gt = _chon_chi_muc(len(MAU), socau)

    cauTN = ""
    for i in gt:
        hoi, dung, nhieu, ly_do = MAU[i]
        cauTN += MC_SA_answer_text(hoi, dung, _gan_khoa("B11_NB055", i, nhieu),
                                   dung + "." + "\\\\\n" + ly_do,
                                   0, 0, dang)
    return cauTN


def L11_C4_B11_TH056_MC_A_01(socau, dang=1):
    r"""Tính chất cơ bản về hai đường thẳng song song.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    MAU = [
        (r"Trong không gian, qua một điểm không thuộc đường thẳng $d$, có "
         r"bao nhiêu đường thẳng song song với $d$?",
         "1", ["0", "2", "vô số"],
         r"Đây là tính chất thừa nhận: qua một điểm ngoài một đường "
         r"thẳng có DUY NHẤT một đường thẳng song song với đường thẳng "
         r"đó."),
        (r"Trong không gian, hai đường thẳng phân biệt cùng song song với "
         r"đường thẳng thứ ba thì",
         r"song song với nhau",
         [r"cắt nhau", r"chéo nhau",
          r"có thể cắt nhau hoặc chéo nhau"],
         r"Tính chất bắc cầu vẫn đúng trong không gian: "
         r"$a \parallel c$ và $b \parallel c$ với $a \neq b$ thì "
         r"$a \parallel b$."),
        (r"Cho ba mặt phẳng đôi một cắt nhau theo ba giao tuyến phân "
         r"biệt. Khi đó ba giao tuyến ấy",
         r"hoặc đồng quy hoặc đôi một song song",
         [r"luôn đồng quy", r"luôn đôi một song song",
          r"luôn đôi một chéo nhau"],
         r"Đây là định lí về giao tuyến của ba mặt phẳng, dùng rất nhiều "
         r"khi tìm giao tuyến có chứa yếu tố song song."),
    ]
    gt = _chon_chi_muc(len(MAU), socau)

    cauTN = ""
    for i in gt:
        hoi, dap, nhieu, ly_do = MAU[i]
        dung = ("$%s$" % dap) if dap.isdigit() else dap
        ds = _gan_khoa("B11_TH056", i, nhieu, lambda v: ("$%s$" % v) if v.isdigit() else v)
        cauTN += MC_SA_answer_text(hoi, dung, ds, ly_do, 0, 0, dang)
    return cauTN


def L11_C4_B11_VD057_MC_A_01(socau, dang=1):
    r"""Vận dụng kiến thức về hai đường thẳng song song.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    MAU = [
        (r"Cho hình tứ diện $ABCD$. Gọi $M$, $N$, $P$, $Q$ lần lượt là "
         r"trung điểm của $AB$, $BC$, $CD$, $DA$. Tứ giác $MNPQ$ là hình "
         r"gì?", r"Hình bình hành",
         [r"Hình thang không phải hình bình hành", r"Hình thoi",
          r"Tứ giác không có cặp cạnh nào song song"],
         r"$MN$ là đường trung bình tam giác $ABC$ nên "
         r"$MN \parallel AC$ và $MN = \dfrac{1}{2}AC$." + "\\\\\n" +
         r"$QP$ là đường trung bình tam giác $ACD$ nên "
         r"$QP \parallel AC$ và $QP = \dfrac{1}{2}AC$." + "\\\\\n" +
         r"Vậy $MN \parallel QP$ và $MN = QP$, nên $MNPQ$ là hình bình "
         r"hành.", "tudien"),
        (r"Cho hình chóp $S.ABCD$ có đáy là hình bình hành. Gọi $M$, $N$ "
         r"lần lượt là trung điểm của $SA$, $SB$. Khi đó $MN$ và $CD$",
         r"song song với nhau",
         [r"cắt nhau", r"chéo nhau", r"trùng nhau"],
         r"$MN$ là đường trung bình tam giác $SAB$ nên "
         r"$MN \parallel AB$." + "\\\\\n" +
         r"Mà $AB \parallel CD$ (hai cạnh đối hình bình hành)." +
         "\\\\\n" +
         r"Theo tính chất bắc cầu, $MN \parallel CD$.", "chop4"),
        (r"Cho hình hộp $ABCD.A'B'C'D'$. Đường thẳng $AB$ và đường thẳng "
         r"$C'D'$ có vị trí tương đối nào?",
         r"Song song với nhau",
         [r"Cắt nhau", r"Chéo nhau", r"Trùng nhau"],
         r"$AB \parallel CD$ (đáy là hình bình hành) và "
         r"$CD \parallel C'D'$ (mặt bên $CDD'C'$ là hình bình hành)." +
         "\\\\\n" +
         r"Theo tính chất bắc cầu, $AB \parallel C'D'$.", "hop"),
    ]
    gt = _chon_chi_muc(len(MAU), socau)

    cauTN = ""
    for i in gt:
        hoi, dung, nhieu, giai, loai = MAU[i]
        hinh = {"tudien": _hinh_tu_dien(), "chop4": _hinh_chop_tu_giac(),
                "hop": _hinh_hop()}[loai]
        cauTN += MC_SA_answer_text(hoi, dung, _gan_khoa("B11_VD057", i, nhieu), giai, hinh, 0,
                                   dang)
    return cauTN


def L11_C4_B11_VD057_SA_A_01(socau):
    r"""Độ dài đoạn nối trung điểm - trả lời ngắn.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        a = random.choice([4, 6, 8, 10, 12, 14, 16])
        if a not in gt:
            gt.append(a)

    cau = ""
    for a in gt:
        kq = Fraction(a, 2)
        hinh = _hinh_tu_dien()
        debai = (r"Cho hình tứ diện $ABCD$ có $AC = %d$. Gọi $M$, $N$ lần "
                 r"lượt là trung điểm của $AB$ và $BC$. Tính độ dài đoạn "
                 r"thẳng $MN$." % a)
        giai = (r"$M$, $N$ lần lượt là trung điểm của $AB$, $BC$ nên $MN$ "
                r"là ĐƯỜNG TRUNG BÌNH của tam giác $ABC$." +
                "\\\\\n"
                r"Do đó $MN \parallel AC$ và $MN = \dfrac{1}{2}AC$." +
                "\\\\\n"
                r"$MN = \dfrac{1}{2}\cdot %d = %s$." % (a, _xx(kq)))
        nhieu = _ba_nhieu4(_xx(kq), [str(a), _xx(Fraction(a, 4)),
                                     str(2 * a)],
                           buoc=lambda t: _xx(float(kq) + t))
        cau += MC_SA_answer_const(debai, _xx(kq), nhieu, giai, hinh, 0, 2)
    return cau


def L11_C4_B11_VD057_TL_A_01(socau, dong=1):
    r"""Tự luận: chứng minh hai đường thẳng song song trong không gian.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = _chon_chi_muc(2, socau)

    cauTN = ""
    for i in gt:
        hinh = _hinh_tu_dien()
        debai = (r"Cho hình tứ diện $ABCD$. Gọi $M$, $N$, $P$, $Q$ lần "
                 r"lượt là trung điểm của các cạnh $AB$, $BC$, $CD$, "
                 r"$DA$.")

        hoi_a = r"Chứng minh $MN \parallel AC$ và $QP \parallel AC$."
        giai_a = (r"Trong tam giác $ABC$, $M$ và $N$ là trung điểm của "
                  r"$AB$ và $BC$ nên $MN$ là đường trung bình." +
                  "\\\\\n"
                  r"Do đó $MN \parallel AC$ và $MN = \dfrac{1}{2}AC$." +
                  "\\\\\n"
                  r"Tương tự, trong tam giác $ACD$, $Q$ và $P$ là trung "
                  r"điểm của $DA$ và $CD$ nên $QP \parallel AC$ và "
                  r"$QP = \dfrac{1}{2}AC$.")

        hoi_b = r"Chứng minh tứ giác $MNPQ$ là hình bình hành."
        giai_b = (r"Từ câu a: $MN \parallel AC$ và $QP \parallel AC$ nên "
                  r"$MN \parallel QP$ (tính chất bắc cầu)." +
                  "\\\\\n"
                  r"Lại có $MN = QP = \dfrac{1}{2}AC$." +
                  "\\\\\n"
                  r"Tứ giác $MNPQ$ có một cặp cạnh đối vừa song song vừa "
                  r"bằng nhau nên là hình bình hành.")

        hoi_c = (r"Suy ra rằng $MP$ và $NQ$ cắt nhau tại trung điểm của "
                 r"mỗi đường.")
        giai_c = (r"$MP$ và $NQ$ chính là hai đường chéo của hình bình "
                  r"hành $MNPQ$." +
                  "\\\\\n"
                  r"Hai đường chéo của hình bình hành cắt nhau tại trung "
                  r"điểm của mỗi đường." +
                  "\\\\\n"
                  r"Điểm đó được gọi là trọng tâm của tứ diện $ABCD$.")

        ds_abcd = [(hoi_a, r"MN \parallel AC \parallel QP", giai_a),
                   (hoi_b, r"MNPQ \text{ là hình bình hành}", giai_b),
                   (hoi_c, r"MP \cap NQ \text{ tại trung điểm mỗi đường}",
                    giai_c)]
        cauTN += TL_answer_text(debai, ds_abcd, hinh, 0, dong)
    return cauTN


# =====================================================================
# BÀI 12. ĐƯỜNG THẲNG SONG SONG VỚI MẶT PHẲNG
# =====================================================================

def L11_C4_B12_NB058_MC_A_01(socau, dang=1):
    r"""Nhận biết đường thẳng song song với mặt phẳng.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    MAU = [
        (r"Đường thẳng $d$ gọi là song song với mặt phẳng "
         r"$\left(P\right)$ khi nào?",
         r"Khi $d$ và $\left(P\right)$ không có điểm chung",
         [r"Khi $d$ nằm trong $\left(P\right)$",
          r"Khi $d$ và $\left(P\right)$ có đúng một điểm chung",
          r"Khi $d$ song song với mọi đường thẳng nằm trong "
          r"$\left(P\right)$"],
         r"Giữa $d$ và $\left(P\right)$ chỉ có ba khả năng: cắt nhau "
         r"(một điểm chung), $d$ nằm trong $\left(P\right)$ (vô số điểm "
         r"chung), hoặc song song (không có điểm chung)."),
        (r"Nếu đường thẳng $d$ song song với mặt phẳng $\left(P\right)$ "
         r"thì $d$ và một đường thẳng $a$ bất kì nằm trong "
         r"$\left(P\right)$",
         r"song song hoặc chéo nhau",
         [r"luôn song song", r"luôn chéo nhau", r"có thể cắt nhau"],
         r"$d$ và $a$ không có điểm chung (vì $d$ không cắt "
         r"$\left(P\right)$), nên chúng song song nếu đồng phẳng và chéo "
         r"nhau nếu không đồng phẳng." + "\\\\\n" +
         r"Chúng KHÔNG thể cắt nhau, vì điểm cắt sẽ là điểm chung của "
         r"$d$ và $\left(P\right)$."),
    ]
    gt = _chon_chi_muc(len(MAU), socau)

    cauTN = ""
    for i in gt:
        hoi, dung, nhieu, ly_do = MAU[i]
        cauTN += MC_SA_answer_text(hoi, dung, _gan_khoa("B12_NB058", i, nhieu), ly_do, 0, 0,
                                   dang)
    return cauTN


def L11_C4_B12_TH059_MC_A_01(socau, dang=1):
    r"""Điều kiện để đường thẳng song song với mặt phẳng.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    MAU = [
        (r"Điều kiện nào sau đây ĐỦ để kết luận đường thẳng $d$ song song "
         r"với mặt phẳng $\left(P\right)$?",
         r"$d \not\subset \left(P\right)$ và $d$ song song với một đường "
         r"thẳng nằm trong $\left(P\right)$",
         [r"$d$ song song với một đường thẳng nằm trong "
          r"$\left(P\right)$",
          r"$d$ không cắt một đường thẳng nào nằm trong "
          r"$\left(P\right)$",
          r"$d$ song song với một đường thẳng song song với "
          r"$\left(P\right)$"],
         r"Thiếu điều kiện $d \not\subset \left(P\right)$ thì $d$ có thể "
         r"NẰM TRONG $\left(P\right)$, khi đó $d$ không song song với "
         r"$\left(P\right)$."),
        (r"Cho hình chóp $S.ABCD$ có đáy là hình bình hành. Gọi $M$, $N$ "
         r"là trung điểm $SA$, $SB$. Khẳng định nào sau đây ĐÚNG?",
         r"$MN \parallel \left(ABCD\right)$",
         [r"$MN \subset \left(ABCD\right)$",
          r"$MN$ cắt $\left(ABCD\right)$",
          r"$MN \parallel SC$"],
         r"$MN$ là đường trung bình tam giác $SAB$ nên "
         r"$MN \parallel AB$." + "\\\\\n" +
         r"Mà $AB \subset \left(ABCD\right)$ và "
         r"$MN \not\subset \left(ABCD\right)$." + "\\\\\n" +
         r"Vậy $MN \parallel \left(ABCD\right)$."),
    ]
    gt = _chon_chi_muc(len(MAU), socau)

    cauTN = ""
    for i in gt:
        hoi, dung, nhieu, ly_do = MAU[i]
        hinh = _hinh_chop_tu_giac() if "hình chóp" in hoi else 0
        cauTN += MC_SA_answer_text(hoi, dung, _gan_khoa("B12_TH059", i, nhieu), ly_do, hinh, 0,
                                   dang)
    return cauTN


def L11_C4_B12_TH059_TL_A_01(socau, dong=1):
    r"""Tự luận: chứng minh đường thẳng song song với mặt phẳng.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = _chon_chi_muc(2, socau)

    cauTN = ""
    for i in gt:
        hinh = _hinh_chop_tu_giac()
        debai = (r"Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình "
                 r"hành. Gọi $M$, $N$ lần lượt là trung điểm của $SA$ và "
                 r"$SB$.")

        hoi_a = r"Chứng minh $MN \parallel \left(ABCD\right)$."
        giai_a = (r"Trong tam giác $SAB$, $M$ và $N$ là trung điểm của "
                  r"$SA$ và $SB$ nên $MN$ là đường trung bình." +
                  "\\\\\n"
                  r"Do đó $MN \parallel AB$." +
                  "\\\\\n"
                  r"Mà $AB \subset \left(ABCD\right)$ và "
                  r"$MN \not\subset \left(ABCD\right)$." +
                  "\\\\\n"
                  r"Vậy $MN \parallel \left(ABCD\right)$.")

        hoi_b = r"Chứng minh $MN \parallel \left(SCD\right)$."
        giai_b = (r"Theo câu a, $MN \parallel AB$." +
                  "\\\\\n"
                  r"Mà $AB \parallel CD$ (hai cạnh đối của hình bình "
                  r"hành) nên $MN \parallel CD$." +
                  "\\\\\n"
                  r"Vì $CD \subset \left(SCD\right)$ và "
                  r"$MN \not\subset \left(SCD\right)$," +
                  "\\\\\n"
                  r"nên $MN \parallel \left(SCD\right)$.")

        hoi_c = (r"Gọi $P$ là trung điểm của $SC$. Chứng minh "
                 r"$NP \parallel \left(ABCD\right)$.")
        giai_c = (r"Trong tam giác $SBC$, $N$ và $P$ là trung điểm của "
                  r"$SB$ và $SC$ nên $NP$ là đường trung bình." +
                  "\\\\\n"
                  r"Do đó $NP \parallel BC$." +
                  "\\\\\n"
                  r"Mà $BC \subset \left(ABCD\right)$ và "
                  r"$NP \not\subset \left(ABCD\right)$." +
                  "\\\\\n"
                  r"Vậy $NP \parallel \left(ABCD\right)$.")

        ds_abcd = [(hoi_a, r"MN \parallel \left(ABCD\right)", giai_a),
                   (hoi_b, r"MN \parallel \left(SCD\right)", giai_b),
                   (hoi_c, r"NP \parallel \left(ABCD\right)", giai_c)]
        cauTN += TL_answer_text(debai, ds_abcd, hinh, 0, dong)
    return cauTN


def L11_C4_B12_TH060_MC_A_01(socau, dang=1):
    r"""Tính chất cơ bản về đường thẳng song song với mặt phẳng.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    MAU = [
        (r"Cho $d \parallel \left(P\right)$. Mặt phẳng $\left(Q\right)$ "
         r"chứa $d$ và cắt $\left(P\right)$ theo giao tuyến $a$. Khi đó",
         r"$a \parallel d$",
         [r"$a$ cắt $d$", r"$a$ và $d$ chéo nhau", r"$a \equiv d$"],
         r"$a$ và $d$ cùng nằm trong $\left(Q\right)$ nên đồng phẳng." +
         "\\\\\n" +
         r"Nếu chúng cắt nhau thì điểm cắt thuộc $a \subset "
         r"\left(P\right)$, trái với $d \parallel \left(P\right)$." +
         "\\\\\n" +
         r"Vậy $a \parallel d$. Đây là tính chất dùng nhiều nhất khi tìm "
         r"giao tuyến và dựng thiết diện."),
        (r"Nếu hai mặt phẳng phân biệt cùng song song với một đường thẳng "
         r"$d$ và cắt nhau theo giao tuyến $a$ thì",
         r"$a \parallel d$",
         [r"$a$ cắt $d$", r"$a$ và $d$ chéo nhau",
          r"$a$ vuông góc với $d$"],
         r"Giao tuyến của hai mặt phẳng cùng song song với $d$ thì song "
         r"song với $d$." + "\\\\\n" +
         r"Tính chất này giúp xác định phương của giao tuyến mà không "
         r"cần dựng thêm điểm."),
    ]
    gt = _chon_chi_muc(len(MAU), socau)

    cauTN = ""
    for i in gt:
        hoi, dung, nhieu, ly_do = MAU[i]
        cauTN += MC_SA_answer_text(hoi, dung, _gan_khoa("B12_TH060", i, nhieu), ly_do, 0, 0,
                                   dang)
    return cauTN


def L11_C4_B12_VD061_MC_A_01(socau, dang=1):
    r"""Vận dụng kiến thức về đường thẳng song song với mặt phẳng.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    MAU = [
        (r"Cho hình chóp $S.ABCD$ có đáy là hình bình hành. Gọi $M$ là "
         r"trung điểm $SA$. Mặt phẳng $\left(MBC\right)$ cắt $SD$ tại "
         r"$N$. Khi đó $MN$ và $BC$",
         r"song song với nhau",
         [r"cắt nhau", r"chéo nhau", r"vuông góc với nhau"],
         r"$BC \parallel AD$ nên $BC \parallel \left(SAD\right)$." +
         "\\\\\n" +
         r"Mặt phẳng $\left(MBC\right)$ chứa $BC$ và cắt "
         r"$\left(SAD\right)$ theo giao tuyến $MN$." + "\\\\\n" +
         r"Theo tính chất, $MN \parallel BC$.", "chop4"),
        (r"Cho hình chóp $S.ABCD$ có đáy là hình bình hành tâm $O$. Gọi "
         r"$M$ là trung điểm $SA$. Khẳng định nào sau đây ĐÚNG?",
         r"$OM \parallel \left(SCD\right)$",
         [r"$OM \parallel \left(SAB\right)$",
          r"$OM \subset \left(SCD\right)$",
          r"$OM$ cắt $\left(SCD\right)$"],
         r"$O$ là trung điểm $AC$, $M$ là trung điểm $SA$ nên $OM$ là "
         r"đường trung bình tam giác $SAC$." + "\\\\\n" +
         r"Do đó $OM \parallel SC$." + "\\\\\n" +
         r"Mà $SC \subset \left(SCD\right)$ và "
         r"$OM \not\subset \left(SCD\right)$, nên "
         r"$OM \parallel \left(SCD\right)$.", "chop4"),
        (r"Cho hình hộp $ABCD.A'B'C'D'$. Khẳng định nào sau đây ĐÚNG?",
         r"$AB \parallel \left(A'B'C'D'\right)$",
         [r"$AB \subset \left(A'B'C'D'\right)$",
          r"$AB$ cắt $\left(A'B'C'D'\right)$",
          r"$AA' \parallel \left(A'B'C'D'\right)$"],
         r"$AB \parallel A'B'$ (mặt bên $ABB'A'$ là hình bình hành)." +
         "\\\\\n" +
         r"Mà $A'B' \subset \left(A'B'C'D'\right)$ và "
         r"$AB \not\subset \left(A'B'C'D'\right)$." + "\\\\\n" +
         r"Vậy $AB \parallel \left(A'B'C'D'\right)$. Còn $AA'$ CẮT "
         r"$\left(A'B'C'D'\right)$ tại $A'$.", "hop"),
    ]
    gt = _chon_chi_muc(len(MAU), socau)

    cauTN = ""
    for i in gt:
        hoi, dung, nhieu, giai, loai = MAU[i]
        hinh = {"chop4": _hinh_chop_tu_giac(), "hop": _hinh_hop()}[loai]
        cauTN += MC_SA_answer_text(hoi, dung, _gan_khoa("B12_VD061", i, nhieu), giai, hinh, 0,
                                   dang)
    return cauTN


def L11_C4_B12_VD061_SA_A_01(socau):
    r"""Tỉ số độ dài khi đường thẳng song song với mặt phẳng - SA.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        a = random.choice([6, 8, 10, 12, 14, 16, 18, 20])
        if a not in gt:
            gt.append(a)

    cau = ""
    for a in gt:
        kq = Fraction(a, 2)
        hinh = _hinh_chop_tu_giac()
        debai = (r"Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành "
                 r"với $BC = %d$. Gọi $M$ là trung điểm $SA$. Mặt phẳng "
                 r"$\left(MBC\right)$ cắt $SD$ tại $N$. Tính độ dài $MN$."
                 % a)
        giai = (r"$BC \parallel AD$ nên "
                r"$BC \parallel \left(SAD\right)$." +
                "\\\\\n"
                r"Mặt phẳng $\left(MBC\right)$ chứa $BC$ và cắt "
                r"$\left(SAD\right)$ theo $MN$, nên $MN \parallel BC$, "
                r"do đó $MN \parallel AD$." +
                "\\\\\n"
                r"Trong tam giác $SAD$, $M$ là trung điểm $SA$ và "
                r"$MN \parallel AD$ nên $N$ là trung điểm $SD$ và $MN$ "
                r"là đường trung bình." +
                "\\\\\n"
                r"$MN = \dfrac{1}{2}AD = \dfrac{1}{2}BC = "
                r"\dfrac{1}{2}\cdot %d = %s$." % (a, _xx(kq)))
        nhieu = _ba_nhieu4(_xx(kq), [str(a), _xx(Fraction(a, 4)),
                                     str(2 * a)],
                           buoc=lambda t: _xx(float(kq) + t))
        cau += MC_SA_answer_const(debai, _xx(kq), nhieu, giai, hinh, 0, 2)
    return cau


def L11_C4_B12_VD061_TL_A_01(socau, dong=1):
    r"""Tự luận: vận dụng đường thẳng song song với mặt phẳng.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        a = random.choice([6, 8, 10, 12, 16, 20])
        if a not in gt:
            gt.append(a)

    cauTN = ""
    for a in gt:
        hinh = _hinh_chop_tu_giac()
        debai = (r"Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành "
                 r"với $AD = %d$. Gọi $M$ là trung điểm của cạnh $SA$."
                 % a)

        hoi_a = r"Chứng minh $BC \parallel \left(SAD\right)$."
        giai_a = (r"$ABCD$ là hình bình hành nên $BC \parallel AD$." +
                  "\\\\\n"
                  r"Mà $AD \subset \left(SAD\right)$ và "
                  r"$BC \not\subset \left(SAD\right)$." +
                  "\\\\\n"
                  r"Vậy $BC \parallel \left(SAD\right)$.")

        hoi_b = (r"Xác định giao tuyến của $\left(MBC\right)$ và "
                 r"$\left(SAD\right)$.")
        giai_b = (r"$M$ là điểm chung của hai mặt phẳng." +
                  "\\\\\n"
                  r"$\left(MBC\right)$ chứa $BC$ mà "
                  r"$BC \parallel \left(SAD\right)$." +
                  "\\\\\n"
                  r"Vậy giao tuyến là đường thẳng qua $M$ song song với "
                  r"$BC$ (và $AD$); gọi $N$ là giao của đường thẳng đó "
                  r"với $SD$ thì giao tuyến là $MN$.")

        hoi_c = r"Tính độ dài $MN$."
        giai_c = (r"Trong tam giác $SAD$ có $MN \parallel AD$ và $M$ là "
                  r"trung điểm $SA$." +
                  "\\\\\n"
                  r"Suy ra $N$ là trung điểm $SD$, nên $MN$ là đường "
                  r"trung bình của tam giác $SAD$." +
                  "\\\\\n"
                  r"$MN = \dfrac{1}{2}AD = \dfrac{1}{2}\cdot %d = %s$."
                  % (a, _xx(Fraction(a, 2))))

        ds_abcd = [(hoi_a, r"BC \parallel \left(SAD\right)", giai_a),
                   (hoi_b, r"MN \parallel AD", giai_b),
                   (hoi_c, r"MN = %s" % _xx(Fraction(a, 2)), giai_c)]
        cauTN += TL_answer_text(debai, ds_abcd, hinh, 0, dong)
    return cauTN


# =====================================================================
# BÀI 13. HAI MẶT PHẲNG SONG SONG
# =====================================================================

def L11_C4_B13_NB062_MC_A_01(socau, dang=1):
    r"""Nhận biết hai mặt phẳng song song.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    MAU = [
        (r"Hai mặt phẳng gọi là song song với nhau khi nào?",
         r"Khi chúng không có điểm chung",
         [r"Khi chúng có đúng một điểm chung",
          r"Khi chúng có một đường thẳng chung",
          r"Khi mọi đường thẳng của mặt phẳng này đều song song với mặt "
          r"phẳng kia"],
         r"Hai mặt phẳng phân biệt hoặc CẮT NHAU (có một giao tuyến) "
         r"hoặc SONG SONG (không có điểm chung)."),
        (r"Cho hình hộp $ABCD.A'B'C'D'$. Mặt phẳng nào sau đây song song "
         r"với $\left(ABCD\right)$?",
         r"$\left(A'B'C'D'\right)$",
         [r"$\left(ABB'A'\right)$", r"$\left(BCC'B'\right)$",
          r"$\left(ACC'A'\right)$"],
         r"Hai mặt đáy của hình hộp song song với nhau." + "\\\\\n" +
         r"Các mặt còn lại đều CẮT $\left(ABCD\right)$ theo một cạnh "
         r"đáy."),
    ]
    gt = _chon_chi_muc(len(MAU), socau)

    cauTN = ""
    for i in gt:
        hoi, dung, nhieu, ly_do = MAU[i]
        hinh = _hinh_hop() if "hình hộp" in hoi else 0
        cauTN += MC_SA_answer_text(hoi, dung, _gan_khoa("B13_NB062", i, nhieu), ly_do, hinh, 0,
                                   dang)
    return cauTN


def L11_C4_B13_TH063_MC_A_01(socau, dang=1):
    r"""Điều kiện để hai mặt phẳng song song.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    MAU = [
        (r"Điều kiện nào sau đây ĐỦ để kết luận "
         r"$\left(P\right) \parallel \left(Q\right)$?",
         r"Trong $\left(P\right)$ có hai đường thẳng CẮT NHAU cùng song "
         r"song với $\left(Q\right)$",
         [r"Trong $\left(P\right)$ có một đường thẳng song song với "
          r"$\left(Q\right)$",
          r"Trong $\left(P\right)$ có hai đường thẳng song song với nhau "
          r"và cùng song song với $\left(Q\right)$",
          r"$\left(P\right)$ và $\left(Q\right)$ cùng song song với một "
          r"đường thẳng"],
         r"Điều kiện ``CẮT NHAU'' là bắt buộc." + "\\\\\n" +
         r"Nếu hai đường thẳng đó song song với nhau thì "
         r"$\left(P\right)$ vẫn có thể cắt $\left(Q\right)$."),
        (r"Cho hình chóp $S.ABCD$ có đáy là hình bình hành. Gọi $M$, $N$, "
         r"$P$ lần lượt là trung điểm của $SA$, $SB$, $SC$. Khẳng định "
         r"nào ĐÚNG?",
         r"$\left(MNP\right) \parallel \left(ABCD\right)$",
         [r"$\left(MNP\right)$ cắt $\left(ABCD\right)$",
          r"$\left(MNP\right) \equiv \left(ABCD\right)$",
          r"$\left(MNP\right) \parallel \left(SAB\right)$"],
         r"$MN$ là đường trung bình tam giác $SAB$ nên "
         r"$MN \parallel AB$, suy ra "
         r"$MN \parallel \left(ABCD\right)$." + "\\\\\n" +
         r"$NP$ là đường trung bình tam giác $SBC$ nên "
         r"$NP \parallel BC$, suy ra "
         r"$NP \parallel \left(ABCD\right)$." + "\\\\\n" +
         r"$MN$ và $NP$ CẮT NHAU tại $N$ và cùng nằm trong "
         r"$\left(MNP\right)$, nên "
         r"$\left(MNP\right) \parallel \left(ABCD\right)$."),
    ]
    gt = _chon_chi_muc(len(MAU), socau)

    cauTN = ""
    for i in gt:
        hoi, dung, nhieu, ly_do = MAU[i]
        hinh = _hinh_chop_tu_giac() if "hình chóp" in hoi else 0
        cauTN += MC_SA_answer_text(hoi, dung, _gan_khoa("B13_TH063", i, nhieu), ly_do, hinh, 0,
                                   dang)
    return cauTN


def L11_C4_B13_TH064_MC_A_01(socau, dang=1):
    r"""Tính chất cơ bản về hai mặt phẳng song song.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    MAU = [
        (r"Cho $\left(P\right) \parallel \left(Q\right)$. Mặt phẳng "
         r"$\left(R\right)$ cắt $\left(P\right)$ theo giao tuyến $a$ và "
         r"cắt $\left(Q\right)$ theo giao tuyến $b$. Khi đó",
         r"$a \parallel b$",
         [r"$a$ cắt $b$", r"$a$ và $b$ chéo nhau", r"$a \equiv b$"],
         r"$a$ và $b$ cùng nằm trong $\left(R\right)$ nên đồng phẳng." +
         "\\\\\n" +
         r"Nếu cắt nhau thì điểm cắt là điểm chung của "
         r"$\left(P\right)$ và $\left(Q\right)$, trái giả thiết." +
         "\\\\\n" +
         r"Vậy $a \parallel b$."),
        (r"Cho $\left(P\right) \parallel \left(Q\right)$ và đường thẳng "
         r"$d \subset \left(P\right)$. Khi đó",
         r"$d \parallel \left(Q\right)$",
         [r"$d \subset \left(Q\right)$", r"$d$ cắt $\left(Q\right)$",
          r"$d$ có thể cắt $\left(Q\right)$"],
         r"$d \subset \left(P\right)$ mà $\left(P\right)$ và "
         r"$\left(Q\right)$ không có điểm chung, nên $d$ cũng không có "
         r"điểm chung với $\left(Q\right)$." + "\\\\\n" +
         r"Vậy $d \parallel \left(Q\right)$."),
        (r"Qua một điểm nằm ngoài mặt phẳng $\left(Q\right)$ có bao "
         r"nhiêu mặt phẳng song song với $\left(Q\right)$?",
         r"$1$", [r"$0$", r"$2$", r"vô số"],
         r"Đây là tính chất: qua một điểm ngoài một mặt phẳng có DUY "
         r"NHẤT một mặt phẳng song song với mặt phẳng đó."),
    ]
    gt = _chon_chi_muc(len(MAU), socau)

    cauTN = ""
    for i in gt:
        hoi, dung, nhieu, ly_do = MAU[i]
        cauTN += MC_SA_answer_text(hoi, dung, _gan_khoa("B13_TH064", i, nhieu), ly_do, 0, 0,
                                   dang)
    return cauTN


def L11_C4_B13_TH064_TL_A_01(socau, dong=1):
    r"""Tự luận: chứng minh hai mặt phẳng song song.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = _chon_chi_muc(2, socau)

    cauTN = ""
    for i in gt:
        hinh = _hinh_chop_tu_giac()
        debai = (r"Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình "
                 r"hành. Gọi $M$, $N$, $P$ lần lượt là trung điểm của "
                 r"$SA$, $SB$, $SC$.")

        hoi_a = (r"Chứng minh $MN \parallel \left(ABCD\right)$ và "
                 r"$NP \parallel \left(ABCD\right)$.")
        giai_a = (r"$MN$ là đường trung bình tam giác $SAB$ nên "
                  r"$MN \parallel AB$." +
                  "\\\\\n"
                  r"Vì $AB \subset \left(ABCD\right)$ và "
                  r"$MN \not\subset \left(ABCD\right)$ nên "
                  r"$MN \parallel \left(ABCD\right)$." +
                  "\\\\\n"
                  r"Tương tự $NP$ là đường trung bình tam giác $SBC$ nên "
                  r"$NP \parallel BC$ và "
                  r"$NP \parallel \left(ABCD\right)$.")

        hoi_b = (r"Chứng minh "
                 r"$\left(MNP\right) \parallel \left(ABCD\right)$.")
        giai_b = (r"$MN$ và $NP$ là hai đường thẳng CẮT NHAU tại $N$ và "
                  r"cùng nằm trong $\left(MNP\right)$." +
                  "\\\\\n"
                  r"Theo câu a, cả hai cùng song song với "
                  r"$\left(ABCD\right)$." +
                  "\\\\\n"
                  r"Vậy $\left(MNP\right) \parallel \left(ABCD\right)$.")

        hoi_c = (r"Gọi $Q$ là trung điểm $SD$. Chứng minh $Q$ thuộc "
                 r"$\left(MNP\right)$ và tứ giác $MNPQ$ là hình bình "
                 r"hành.")
        giai_c = (r"$MQ$ là đường trung bình tam giác $SAD$ nên "
                  r"$MQ \parallel AD$; $NP \parallel BC \parallel AD$." +
                  "\\\\\n"
                  r"Suy ra $MQ \parallel NP$, nên bốn điểm $M$, $N$, "
                  r"$P$, $Q$ đồng phẳng, tức $Q$ thuộc "
                  r"$\left(MNP\right)$." +
                  "\\\\\n"
                  r"Lại có $MQ = \dfrac{1}{2}AD = \dfrac{1}{2}BC = NP$." +
                  "\\\\\n"
                  r"Tứ giác $MNPQ$ có $MQ \parallel NP$ và $MQ = NP$ nên "
                  r"là hình bình hành.")

        ds_abcd = [(hoi_a, r"MN,\ NP \parallel \left(ABCD\right)", giai_a),
                   (hoi_b, r"\left(MNP\right) \parallel \left(ABCD\right)",
                    giai_b),
                   (hoi_c, r"MNPQ \text{ là hình bình hành}", giai_c)]
        cauTN += TL_answer_text(debai, ds_abcd, hinh, 0, dong)
    return cauTN


def L11_C4_B13_TH065_MC_A_01(socau, dang=1):
    r"""Định lí Thalès trong không gian.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        p, q = random.choice([(2, 3), (3, 4), (2, 5), (3, 5), (4, 5),
                              (1, 2), (1, 3), (2, 7)])
        if (p, q) not in gt:
            gt.append((p, q))

    cauTN = ""
    for p, q in gt:
        dung = "$%s$" % _ps4(p, q)
        nhieu = _ba_nhieu4(dung,
                           ["$%s$" % _ps4(q, p), "$%s$" % _ps4(p, p + q),
                            "$%s$" % _ps4(p + q, q)],
                           buoc=lambda t: "$%s$" % _ps4(p + t, q))
        debai = (r"Cho ba mặt phẳng đôi một song song "
                 r"$\left(P\right)$, $\left(Q\right)$, $\left(R\right)$. "
                 r"Hai cát tuyến $d$ và $d'$ lần lượt cắt ba mặt phẳng "
                 r"tại $A$, $B$, $C$ và $A'$, $B'$, $C'$. Biết "
                 r"$\dfrac{AB}{BC} = %s$. Tính $\dfrac{A'B'}{B'C'}$."
                 % _ps4(p, q))
        giai = (r"Định lí Thalès trong không gian: ba mặt phẳng đôi một "
                r"song song chắn trên hai cát tuyến những đoạn thẳng "
                r"TƯƠNG ỨNG TỈ LỆ." +
                "\\\\\n"
                r"Nghĩa là $\dfrac{AB}{A'B'} = \dfrac{BC}{B'C'} = "
                r"\dfrac{AC}{A'C'}$." +
                "\\\\\n"
                r"Từ $\dfrac{AB}{A'B'} = \dfrac{BC}{B'C'}$ suy ra "
                r"$\dfrac{AB}{BC} = \dfrac{A'B'}{B'C'}$." +
                "\\\\\n"
                r"Vậy $\dfrac{A'B'}{B'C'} = %s$." % _ps4(p, q))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L11_C4_B13_TH065_SA_A_01(socau):
    r"""Tính độ dài theo định lí Thalès - trả lời ngắn.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        AB = random.choice([2, 3, 4, 5, 6])
        BC = random.choice([2, 4, 6, 8, 10])
        ApBp = random.choice([4, 6, 8, 10, 12])
        kq = Fraction(ApBp * BC, AB)
        if (kq * 100).denominator != 1:
            continue
        v = (AB, BC, ApBp)
        if v not in gt:
            gt.append(v)

    cau = ""
    for AB, BC, ApBp in gt:
        kq = Fraction(ApBp * BC, AB)
        debai = (r"Cho ba mặt phẳng đôi một song song. Hai cát tuyến $d$ "
                 r"và $d'$ lần lượt cắt ba mặt phẳng tại $A$, $B$, $C$ "
                 r"và $A'$, $B'$, $C'$. Biết $AB = %d$, $BC = %d$ và "
                 r"$A'B' = %d$. Tính $B'C'$." % (AB, BC, ApBp))
        giai = (r"Theo định lí Thalès trong không gian: "
                r"$\dfrac{AB}{A'B'} = \dfrac{BC}{B'C'}$." +
                "\\\\\n"
                r"Suy ra $B'C' = \dfrac{A'B'\cdot BC}{AB} = "
                r"\dfrac{%d\cdot %d}{%d} = %s$."
                % (ApBp, BC, AB, _xx(kq)))
        nhieu = _ba_nhieu4(_xx(kq), [str(BC), str(ApBp),
                                     _xx(Fraction(AB * BC, ApBp))],
                           buoc=lambda t: _xx(float(kq) + t))
        cau += MC_SA_answer_const(debai, _xx(kq), nhieu, giai, 0, 0, 2)
    return cau


def L11_C4_B13_TH066_MC_A_01(socau, dang=1):
    r"""Tính chất cơ bản của hình lăng trụ và hình hộp.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    MAU = [
        (r"Cho hình hộp $ABCD.A'B'C'D'$. Các mặt của hình hộp là",
         r"sáu hình bình hành",
         [r"sáu hình chữ nhật", r"sáu hình vuông",
          r"bốn hình bình hành và hai hình thang"],
         r"Theo định nghĩa, hình hộp là hình lăng trụ có đáy là hình "
         r"bình hành, nên cả sáu mặt đều là hình bình hành." +
         "\\\\\n" +
         r"Hình chữ nhật và hình vuông chỉ là TRƯỜNG HỢP RIÊNG."),
        (r"Cho hình hộp $ABCD.A'B'C'D'$. Bốn đường chéo $AC'$, $BD'$, "
         r"$CA'$, $DB'$ có tính chất gì?",
         r"Đồng quy tại trung điểm của mỗi đường",
         [r"Đôi một song song", r"Đôi một chéo nhau",
          r"Đồng quy nhưng không đi qua trung điểm"],
         r"Bốn đường chéo của hình hộp cắt nhau tại một điểm và điểm đó "
         r"là trung điểm của mỗi đường; điểm này gọi là TÂM của hình "
         r"hộp."),
        (r"Cho hình lăng trụ. Các mặt bên của hình lăng trụ là",
         r"các hình bình hành",
         [r"các hình chữ nhật", r"các tam giác", r"các hình thang"],
         r"Hai đáy của lăng trụ bằng nhau và nằm trong hai mặt phẳng "
         r"song song, các cạnh bên song song và bằng nhau, nên mỗi mặt "
         r"bên là một hình bình hành."),
    ]
    gt = _chon_chi_muc(len(MAU), socau)

    cauTN = ""
    for i in gt:
        hoi, dung, nhieu, ly_do = MAU[i]
        hinh = _hinh_hop() if "hình hộp" in hoi else 0
        cauTN += MC_SA_answer_text(hoi, dung, _gan_khoa("B13_TH066", i, nhieu), ly_do, hinh, 0,
                                   dang)
    return cauTN


def L11_C4_B13_VD067_MC_A_01(socau, dang=1):
    r"""Vận dụng kiến thức về quan hệ song song.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    MAU = [
        (r"Cho hình hộp $ABCD.A'B'C'D'$. Khẳng định nào sau đây ĐÚNG?",
         r"$\left(ABB'A'\right) \parallel \left(DCC'D'\right)$",
         [r"$\left(ABB'A'\right) \parallel \left(BCC'B'\right)$",
          r"$\left(ABB'A'\right) \parallel \left(ABCD\right)$",
          r"$\left(ABB'A'\right) \parallel \left(ACC'A'\right)$"],
         r"$AB \parallel DC$ và $AA' \parallel DD'$, hai cặp đường thẳng "
         r"cắt nhau này lần lượt nằm trong hai mặt phẳng." + "\\\\\n" +
         r"Vậy $\left(ABB'A'\right) \parallel \left(DCC'D'\right)$ (hai "
         r"mặt bên đối diện của hình hộp).", "hop"),
        (r"Cho hình chóp $S.ABCD$ có đáy là hình bình hành tâm $O$. Gọi "
         r"$M$, $N$ lần lượt là trung điểm của $SA$, $SC$. Khẳng định "
         r"nào ĐÚNG?",
         r"$MN \parallel \left(ABCD\right)$",
         [r"$MN \parallel SB$", r"$MN$ cắt $\left(ABCD\right)$",
          r"$MN \subset \left(ABCD\right)$"],
         r"$MN$ là đường trung bình tam giác $SAC$ nên "
         r"$MN \parallel AC$." + "\\\\\n" +
         r"Mà $AC \subset \left(ABCD\right)$ và "
         r"$MN \not\subset \left(ABCD\right)$." + "\\\\\n" +
         r"Vậy $MN \parallel \left(ABCD\right)$.", "chop4"),
        (r"Cho hình hộp $ABCD.A'B'C'D'$. Thiết diện của hình hộp cắt bởi "
         r"mặt phẳng đi qua $A$ và song song với "
         r"$\left(A'B'C'D'\right)$ là",
         r"tứ giác $ABCD$",
         [r"tam giác $ABD$", r"tứ giác $ABB'A'$",
          r"tứ giác $ACC'A'$"],
         r"Qua điểm $A$ có DUY NHẤT một mặt phẳng song song với "
         r"$\left(A'B'C'D'\right)$." + "\\\\\n" +
         r"Mặt phẳng $\left(ABCD\right)$ đi qua $A$ và song song với "
         r"$\left(A'B'C'D'\right)$ (hai đáy của hình hộp)." + "\\\\\n" +
         r"Vậy thiết diện chính là đáy $ABCD$.", "hop"),
    ]
    gt = _chon_chi_muc(len(MAU), socau)

    cauTN = ""
    for i in gt:
        hoi, dung, nhieu, giai, loai = MAU[i]
        hinh = {"hop": _hinh_hop(), "chop4": _hinh_chop_tu_giac()}[loai]
        cauTN += MC_SA_answer_text(hoi, dung, _gan_khoa("B13_VD067", i, nhieu), giai, hinh, 0,
                                   dang)
    return cauTN


@sa_bon_ki_tu
def L11_C4_B13_VD067_SA_A_01(socau):
    r"""Độ dài trong thiết diện song song với đáy - trả lời ngắn.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        a = random.choice([6, 8, 9, 10, 12, 15, 16, 18, 20])
        p, q = random.choice([(1, 2), (1, 3), (2, 3), (1, 4), (3, 4)])
        kq = Fraction(a * p, q)
        if (kq * 100).denominator != 1:
            continue
        v = (a, p, q)
        if v not in gt:
            gt.append(v)

    cau = ""
    for a, p, q in gt:
        kq = Fraction(a * p, q)
        hinh = _hinh_chop_tu_giac()
        debai = (r"Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành "
                 r"với $AB = %d$. Trên cạnh $SA$ lấy điểm $M$ sao cho "
                 r"$\dfrac{SM}{SA} = %s$. Mặt phẳng qua $M$ và song song "
                 r"với $\left(ABCD\right)$ cắt $SB$ tại $N$. Tính độ dài "
                 r"$MN$." % (a, _ps4(p, q)))
        giai = (r"Mặt phẳng qua $M$ song song với $\left(ABCD\right)$ cắt "
                r"$\left(SAB\right)$ theo giao tuyến $MN$." +
                "\\\\\n"
                r"Hai mặt phẳng song song bị cắt bởi $\left(SAB\right)$ "
                r"cho hai giao tuyến song song, nên $MN \parallel AB$." +
                "\\\\\n"
                r"Trong tam giác $SAB$ có $MN \parallel AB$ nên "
                r"$\dfrac{MN}{AB} = \dfrac{SM}{SA} = %s$." % _ps4(p, q) +
                "\\\\\n"
                r"$MN = %s\cdot %d = %s$." % (_ps4(p, q), a, _xx(kq)))
        nhieu = _ba_nhieu4(_xx(kq), [str(a), _xx(Fraction(a * q, p)),
                                     _xx(Fraction(a, 2))],
                           buoc=lambda t: _xx(float(kq) + t))
        cau += MC_SA_answer_const(debai, _xx(kq), nhieu, giai, hinh, 0, 2)
    return cau


def L11_C4_B13_VD067_TL_A_01(socau, dong=1):
    r"""Tự luận: vận dụng quan hệ song song, thiết diện song song đáy.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        a = random.choice([8, 10, 12, 16, 20])
        if a not in gt:
            gt.append(a)

    cauTN = ""
    for a in gt:
        hinh = _hinh_chop_tu_giac()
        debai = (r"Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành "
                 r"với $AB = %d$. Gọi $M$ là trung điểm của $SA$ và "
                 r"$\left(\alpha\right)$ là mặt phẳng đi qua $M$, song "
                 r"song với mặt phẳng $\left(ABCD\right)$." % a)

        hoi_a = (r"Xác định thiết diện của hình chóp cắt bởi "
                 r"$\left(\alpha\right)$.")
        giai_a = (r"$\left(\alpha\right)$ song song với "
                  r"$\left(ABCD\right)$ nên cắt các mặt bên theo các "
                  r"giao tuyến song song với các cạnh đáy tương ứng." +
                  "\\\\\n"
                  r"Gọi $N$, $P$, $Q$ lần lượt là giao điểm của "
                  r"$\left(\alpha\right)$ với $SB$, $SC$, $SD$." +
                  "\\\\\n"
                  r"Thiết diện là tứ giác $MNPQ$.")

        hoi_b = r"Chứng minh $MNPQ$ là hình bình hành."
        giai_b = (r"$\left(\alpha\right) \parallel \left(ABCD\right)$ và "
                  r"$\left(SAB\right)$ cắt cả hai nên "
                  r"$MN \parallel AB$." +
                  "\\\\\n"
                  r"Tương tự $QP \parallel DC$, mà $AB \parallel DC$ nên "
                  r"$MN \parallel QP$." +
                  "\\\\\n"
                  r"Vì $M$ là trung điểm $SA$ nên các điểm $N$, $P$, $Q$ "
                  r"cũng là trung điểm của $SB$, $SC$, $SD$; do đó "
                  r"$MN = QP = \dfrac{1}{2}AB$." +
                  "\\\\\n"
                  r"Vậy $MNPQ$ là hình bình hành.")

        hoi_c = r"Tính độ dài $MN$."
        giai_c = (r"$MN$ là đường trung bình của tam giác $SAB$." +
                  "\\\\\n"
                  r"$MN = \dfrac{1}{2}AB = \dfrac{1}{2}\cdot %d = %s$."
                  % (a, _xx(Fraction(a, 2))))

        ds_abcd = [(hoi_a, r"\text{Tứ giác } MNPQ", giai_a),
                   (hoi_b, r"MNPQ \text{ là hình bình hành}", giai_b),
                   (hoi_c, r"MN = %s" % _xx(Fraction(a, 2)), giai_c)]
        cauTN += TL_answer_text(debai, ds_abcd, hinh, 0, dong)
    return cauTN


# =====================================================================
# BÀI 14. PHÉP CHIẾU SONG SONG
# =====================================================================

def L11_C4_B14_NB068_MC_A_01(socau, dang=1):
    r"""Nhận biết phép chiếu song song và tính chất cơ bản.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    MAU = [
        (r"Phép chiếu song song BẢO TOÀN tính chất nào sau đây?",
         r"Tính thẳng hàng của ba điểm",
         [r"Độ dài của đoạn thẳng", r"Số đo của góc",
          r"Độ lớn của diện tích"],
         r"Phép chiếu song song bảo toàn: tính thẳng hàng, thứ tự các "
         r"điểm, tính song song và TỈ SỐ độ dài của hai đoạn thẳng cùng "
         r"phương." + "\\\\\n" +
         r"Nó KHÔNG bảo toàn độ dài, số đo góc và diện tích."),
        (r"Qua phép chiếu song song, ảnh của hai đường thẳng song song "
         r"(không song song với phương chiếu) là",
         r"hai đường thẳng song song hoặc trùng nhau",
         [r"hai đường thẳng cắt nhau", r"hai đường thẳng chéo nhau",
          r"hai điểm phân biệt"],
         r"Phép chiếu song song bảo toàn tính song song; hai đường thẳng "
         r"song song có ảnh song song, hoặc TRÙNG nhau khi mặt phẳng "
         r"chứa chúng song song với phương chiếu."),
        (r"Qua phép chiếu song song, ảnh của một đoạn thẳng (không song "
         r"song với phương chiếu) là",
         r"một đoạn thẳng",
         [r"một điểm", r"một đường thẳng", r"một tia"],
         r"Ảnh của đoạn thẳng $AB$ là đoạn thẳng $A'B'$ nối ảnh của hai "
         r"đầu mút." + "\\\\\n" +
         r"Ảnh chỉ suy biến thành một ĐIỂM khi đoạn thẳng song song với "
         r"phương chiếu."),
    ]
    gt = _chon_chi_muc(len(MAU), socau)

    cauTN = ""
    for i in gt:
        hoi, dung, nhieu, ly_do = MAU[i]
        cauTN += MC_SA_answer_text(hoi, dung, _gan_khoa("B14_NB068", i, nhieu), ly_do, 0, 0,
                                   dang)
    return cauTN


def L11_C4_B14_TH069_MC_A_01(socau, dang=1):
    r"""Ảnh của điểm, đoạn thẳng, tam giác qua phép chiếu song song.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    MAU = [
        (r"Qua phép chiếu song song, ảnh của trung điểm một đoạn thẳng "
         r"là",
         r"trung điểm của đoạn thẳng ảnh",
         [r"một điểm bất kì của đoạn thẳng ảnh",
          r"một đầu mút của đoạn thẳng ảnh",
          r"điểm nằm ngoài đoạn thẳng ảnh"],
         r"Phép chiếu song song bảo toàn TỈ SỐ độ dài của hai đoạn thẳng "
         r"cùng nằm trên một đường thẳng." + "\\\\\n" +
         r"Trung điểm ứng với tỉ số $\dfrac{1}{2}$, nên ảnh vẫn là trung "
         r"điểm."),
        (r"Qua phép chiếu song song, ảnh của một tam giác (nằm trong mặt "
         r"phẳng không song song với phương chiếu) là",
         r"một tam giác",
         [r"một đoạn thẳng", r"một điểm", r"một tứ giác"],
         r"Ba đỉnh không thẳng hàng có ảnh là ba điểm không thẳng hàng "
         r"(vì mặt phẳng chứa tam giác không song song với phương "
         r"chiếu)." + "\\\\\n" +
         r"Vậy ảnh là một tam giác, tuy nhiên hình dạng có thể thay đổi "
         r"vì độ dài và góc không được bảo toàn."),
        (r"Qua phép chiếu song song, ảnh của một hình bình hành (nằm "
         r"trong mặt phẳng không song song với phương chiếu) là",
         r"một hình bình hành",
         [r"một hình chữ nhật", r"một hình thang",
          r"một tứ giác bất kì"],
         r"Hai cặp cạnh đối song song và bằng nhau có ảnh là hai cặp "
         r"đoạn thẳng song song và bằng nhau (tỉ số $1$ được bảo toàn)." +
         "\\\\\n" +
         r"Vậy ảnh vẫn là hình bình hành; nhưng góc vuông thì KHÔNG được "
         r"bảo toàn nên chưa chắc là hình chữ nhật."),
    ]
    gt = _chon_chi_muc(len(MAU), socau)

    cauTN = ""
    for i in gt:
        hoi, dung, nhieu, ly_do = MAU[i]
        cauTN += MC_SA_answer_text(hoi, dung, _gan_khoa("B14_TH069", i, nhieu), ly_do, 0, 0,
                                   dang)
    return cauTN


def L11_C4_B14_TH070_MC_A_01(socau, dang=1):
    r"""Hình biểu diễn của một số hình khối đơn giản.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    MAU = [
        (r"Hình biểu diễn của một hình vuông trong không gian thường là",
         r"một hình bình hành",
         [r"một hình vuông", r"một hình thang", r"một tứ giác bất kì"],
         r"Hình biểu diễn được dựng bằng phép chiếu song song, mà phép "
         r"này bảo toàn tính song song và tỉ số độ dài nhưng không bảo "
         r"toàn góc." + "\\\\\n" +
         r"Vì vậy hình vuông (một hình bình hành đặc biệt) có hình biểu "
         r"diễn là hình bình hành."),
        (r"Hình biểu diễn của một tam giác đều thường là",
         r"một tam giác bất kì",
         [r"một tam giác đều", r"một tam giác vuông",
          r"một tam giác cân"],
         r"Phép chiếu song song không bảo toàn độ dài và góc, nên tam "
         r"giác đều có thể có hình biểu diễn là tam giác bất kì."),
        (r"Trong hình biểu diễn của hình hộp, các cạnh bị KHUẤT thường "
         r"được vẽ bằng",
         r"nét đứt",
         [r"nét liền đậm", r"nét liền mảnh", r"nét chấm chấm màu đỏ"],
         r"Quy ước vẽ hình không gian: cạnh nhìn thấy vẽ nét LIỀN, cạnh "
         r"bị khuất vẽ nét ĐỨT, giúp hình dễ hình dung hơn."),
    ]
    gt = _chon_chi_muc(len(MAU), socau)

    cauTN = ""
    for i in gt:
        hoi, dung, nhieu, ly_do = MAU[i]
        hinh = _hinh_hop() if "hình hộp" in hoi else 0
        cauTN += MC_SA_answer_text(hoi, dung, _gan_khoa("B14_TH070", i, nhieu), ly_do, hinh, 0,
                                   dang)
    return cauTN


def L11_C4_B14_VD071_MC_A_01(socau, dang=1):
    r"""Vận dụng kiến thức về phép chiếu song song.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        p, q = random.choice([(1, 2), (1, 3), (2, 3), (1, 4), (3, 4),
                              (2, 5)])
        if (p, q) not in gt:
            gt.append((p, q))

    cauTN = ""
    for p, q in gt:
        dung = "$%s$" % _ps4(p, q)
        nhieu = _ba_nhieu4(dung,
                           ["$%s$" % _ps4(q, p), "$1$",
                            "$%s$" % _ps4(p, p + q)],
                           buoc=lambda t: "$%s$" % _ps4(p + t, q))
        debai = (r"Cho ba điểm $A$, $B$, $C$ thẳng hàng với "
                 r"$\dfrac{AB}{AC} = %s$. Gọi $A'$, $B'$, $C'$ lần lượt "
                 r"là ảnh của $A$, $B$, $C$ qua một phép chiếu song song "
                 r"(phương chiếu không song song với đường thẳng "
                 r"$AC$). Tính $\dfrac{A'B'}{A'C'}$." % _ps4(p, q))
        giai = (r"Phép chiếu song song bảo toàn tính thẳng hàng, nên "
                r"$A'$, $B'$, $C'$ cũng thẳng hàng." +
                "\\\\\n"
                r"Phép chiếu song song còn bảo toàn TỈ SỐ độ dài của hai "
                r"đoạn thẳng cùng nằm trên một đường thẳng." +
                "\\\\\n"
                r"Do đó $\dfrac{A'B'}{A'C'} = \dfrac{AB}{AC} = %s$."
                % _ps4(p, q) +
                "\\\\\n"
                r"Chú ý bản thân độ dài $A'B'$ và $AB$ có thể khác nhau, "
                r"chỉ TỈ SỐ là không đổi.")
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L11_C4_B14_VD071_SA_A_01(socau):
    r"""Độ dài ảnh qua phép chiếu song song - trả lời ngắn.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        AC = random.choice([6, 8, 10, 12, 15, 16, 20])
        p, q = random.choice([(1, 2), (1, 4), (3, 4), (2, 5), (1, 5)])
        ApCp = random.choice([4, 6, 8, 10, 12, 20])
        kq = Fraction(ApCp * p, q)
        if (kq * 100).denominator != 1:
            continue
        v = (AC, p, q, ApCp)
        if v not in gt:
            gt.append(v)

    cau = ""
    for AC, p, q, ApCp in gt:
        kq = Fraction(ApCp * p, q)
        debai = (r"Cho ba điểm $A$, $B$, $C$ thẳng hàng với "
                 r"$\dfrac{AB}{AC} = %s$. Qua một phép chiếu song song, "
                 r"ba điểm đó có ảnh lần lượt là $A'$, $B'$, $C'$ và "
                 r"$A'C' = %d$. Tính $A'B'$." % (_ps4(p, q), ApCp))
        giai = (r"Phép chiếu song song bảo toàn tỉ số độ dài của hai đoạn "
                r"thẳng cùng nằm trên một đường thẳng." +
                "\\\\\n"
                r"$\dfrac{A'B'}{A'C'} = \dfrac{AB}{AC} = %s$."
                % _ps4(p, q) +
                "\\\\\n"
                r"$A'B' = %s\cdot %d = %s$."
                % (_ps4(p, q), ApCp, _xx(kq)))
        nhieu = _ba_nhieu4(_xx(kq), [str(ApCp), str(AC),
                                     _xx(Fraction(ApCp * q, p))],
                           buoc=lambda t: _xx(float(kq) + t))
        cau += MC_SA_answer_const(debai, _xx(kq), nhieu, giai, 0, 0, 2)
    return cau


def L11_C4_B14_VD071_TL_A_01(socau, dong=1):
    r"""Tự luận: vận dụng phép chiếu song song.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = _chon_chi_muc(2, socau)

    cauTN = ""
    for i in gt:
        debai = (r"Cho hai mặt phẳng phân biệt $\left(P\right)$ và "
                 r"$\left(Q\right)$, cùng một phương chiếu $\ell$ không "
                 r"song song với $\left(Q\right)$. Xét phép chiếu song "
                 r"song lên $\left(Q\right)$ theo phương $\ell$.")

        hoi_a = (r"Nêu ảnh của một đường thẳng $d \subset \left(P\right)$ "
                 r"không song song với $\ell$.")
        giai_a = (r"Mặt phẳng chứa $d$ và song song với $\ell$ cắt "
                  r"$\left(Q\right)$ theo một đường thẳng." +
                  "\\\\\n"
                  r"Vậy ảnh của $d$ là một ĐƯỜNG THẲNG nằm trong "
                  r"$\left(Q\right)$." +
                  "\\\\\n"
                  r"Nếu $d$ song song với $\ell$ thì ảnh của $d$ suy "
                  r"biến thành một ĐIỂM.")

        hoi_b = (r"Cho tam giác $ABC$ nằm trong $\left(P\right)$ và $M$ "
                 r"là trung điểm $BC$. Chứng minh ảnh $M'$ của $M$ là "
                 r"trung điểm của $B'C'$.")
        giai_b = (r"Phép chiếu song song bảo toàn tính thẳng hàng nên "
                  r"$B'$, $M'$, $C'$ thẳng hàng." +
                  "\\\\\n"
                  r"Phép chiếu song song bảo toàn tỉ số độ dài của hai "
                  r"đoạn thẳng cùng phương, nên "
                  r"$\dfrac{B'M'}{B'C'} = \dfrac{BM}{BC} = "
                  r"\dfrac{1}{2}$." +
                  "\\\\\n"
                  r"Vậy $M'$ là trung điểm của $B'C'$.")

        hoi_c = (r"Suy ra ảnh của trọng tâm $G$ của tam giác $ABC$ là "
                 r"trọng tâm $G'$ của tam giác $A'B'C'$.")
        giai_c = (r"$G$ thuộc trung tuyến $AM$ với "
                  r"$\dfrac{AG}{AM} = \dfrac{2}{3}$." +
                  "\\\\\n"
                  r"Qua phép chiếu, $A'$, $G'$, $M'$ thẳng hàng và "
                  r"$\dfrac{A'G'}{A'M'} = \dfrac{AG}{AM} = "
                  r"\dfrac{2}{3}$." +
                  "\\\\\n"
                  r"Theo câu b, $M'$ là trung điểm $B'C'$ nên $A'M'$ là "
                  r"trung tuyến của tam giác $A'B'C'$." +
                  "\\\\\n"
                  r"Vậy $G'$ là trọng tâm tam giác $A'B'C'$.")

        ds_abcd = [(hoi_a, r"\text{Ảnh là một đường thẳng}", giai_a),
                   (hoi_b, r"M' \text{ là trung điểm } B'C'", giai_b),
                   (hoi_c, r"G' \text{ là trọng tâm } A'B'C'", giai_c)]
        cauTN += TL_answer_text(debai, ds_abcd, 0, 0, dong)
    return cauTN


# =====================================================================
# CÂU ĐÚNG/SAI CỦA CHƯƠNG 4
# Thang bậc: a) NB - b) TH - c) VD - d) VDC
# =====================================================================

def _tf_pool(ma, ds):
    r"""Một ý Đúng/Sai gồm nhiều phương án (CLAUDE THEM 03/12/2026 - cô Lan duyệt lại).
    ds: [(dung, noi_dung_latex, loi_giai, nn)]. Bắt buộc >= 3 phương án ĐÚNG và >= 3 SAI mỗi ý (quy tắc cô Lan 01/12/2026);
    ý sai gắn mã lỗi NN của đơn vị kiến thức (ma)."""
    n_d = sum(1 for x in ds if x[0])
    if n_d < 3 or len(ds) - n_d < 3:
        raise CauHongError("_tf_pool: moi y can >= 3 dung va >= 3 sai (co %d dung, %d sai)" % (n_d, len(ds) - n_d))
    out = []
    for dung, nd, giai, nn in ds:
        if dung:
            out.append((y_dung(ma, r"{\True %s}" % nd), "Đúng. " + giai))
        else:
            out.append((y_sai(ma, nn, r"{%s}" % nd), "Sai. " + giai))
    return out


def L11_C4_TF_A_01(socau, socot=1):
    r"""Đúng/Sai - hình tứ diện: cạnh/mặt/đỉnh, đường trung bình, hai đường thẳng song song / chéo nhau.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    CLAUDE VIET LAI 03/12/2026 (cô Lan duyệt lại): mỗi ý >= 3 đúng + >= 3 sai; gắn đơn vị + mức từng ý theo mapping và mã lỗi
    cho ý sai. a) NB053 hình tứ diện; b) TH056 đường trung bình, bắc cầu song song; c) VD057 tứ giác MNPQ;
    d) VDC055 vị trí tương đối của hai đường thẳng. Mã 056.04 là MÃ MỚI do Claude đề xuất (CHỜ cô Lan duyệt).
    """
    MA_A, MA_B, MA_C, MA_D = ("L11_C4_B10_NB053", "L11_C4_B11_TH056", "L11_C4_B11_VD057", "L11_C4_B11_VDC055")
    gt = []
    while len(gt) < socau:
        a = random.choice([6, 8, 10, 12, 16, 20])
        if a not in gt:
            gt.append(a)

    cauTF = ""
    for a in gt:
        hinh = _hinh_tu_dien()
        debai = (r"Cho hình tứ diện $ABCD$ có $AC = %d$. Gọi $M$, $N$, "
                 r"$P$, $Q$ lần lượt là trung điểm của các cạnh $AB$, "
                 r"$BC$, $CD$, $DA$." % a)
        h = _xx(Fraction(a, 2))

        ds_a = [
            (True, r"Hình tứ diện $ABCD$ có $6$ cạnh",
             r"Sáu cạnh là $AB$, $AC$, $AD$, $BC$, $BD$, $CD$.", 0),
            (True, r"Hình tứ diện $ABCD$ có $4$ mặt",
             r"Bốn mặt là $ABC$, $ABD$, $ACD$, $BCD$.", 0),
            (True, r"Hình tứ diện $ABCD$ có $4$ đỉnh",
             r"Bốn đỉnh là $A$, $B$, $C$, $D$.", 0),
            (True, r"Từ mỗi đỉnh của hình tứ diện $ABCD$ xuất phát đúng $3$ cạnh",
             r"Mỗi đỉnh nối với ba đỉnh còn lại, nên có ba cạnh.", 0),
            (False, r"Hình tứ diện $ABCD$ có $4$ cạnh",
             r"Tứ diện có $4$ MẶT nhưng có $6$ CẠNH.", 2),
            (False, r"Hình tứ diện $ABCD$ có $6$ mặt",
             r"Tứ diện có $4$ mặt (mỗi mặt là một tam giác); $6$ là số cạnh.", 1),
            (False, r"Hình tứ diện $ABCD$ có $5$ cạnh",
             r"Số cạnh là $\mathrm{C}_4^2 = 6$ (mỗi cặp đỉnh một cạnh), không phải $5$.", 2),
            (False, r"Hình tứ diện $ABCD$ có $8$ mặt",
             r"Tứ diện chỉ có $4$ mặt tam giác; $8$ mặt là của hình khác.", 1),
        ]
        ds_b = [
            (True, r"$MN \parallel AC$ và $MN = %s$" % h,
             r"$MN$ là đường trung bình của tam giác $ABC$ nên $MN \parallel AC$ và $MN = \dfrac{1}{2}AC = %s$." % h, 0),
            (True, r"$PQ \parallel AC$ và $PQ = %s$" % h,
             r"$PQ$ là đường trung bình của tam giác $ACD$ nên $PQ \parallel AC$ và $PQ = \dfrac{1}{2}AC = %s$." % h, 0),
            (True, r"$MN \parallel PQ$",
             r"$MN \parallel AC$ và $PQ \parallel AC$ nên $MN \parallel PQ$ (tính chất bắc cầu của song song).", 0),
            (True, r"$MN = PQ$",
             r"Cả hai cùng bằng $\dfrac{1}{2}AC = %s$." % h, 0),
            (False, r"$MN \parallel AC$ và $MN = %d$" % a,
             r"Đường trung bình bằng NỬA cạnh đáy, nên $MN = %s$ chứ không phải $%d$." % (h, a), 4),
            (False, r"Hai đường thẳng $MN$ và $PQ$ cắt nhau",
             r"$MN \parallel AC$ và $PQ \parallel AC$ nên $MN \parallel PQ$; hai đường thẳng song song không cắt nhau.", 2),
            (False, r"Hai đường thẳng $MN$ và $PQ$ chéo nhau",
             r"$MN \parallel PQ$ (cùng song song với $AC$) nên chúng đồng phẳng, không chéo nhau.", 2),
            (False, r"Qua điểm $M$ có hai đường thẳng phân biệt cùng song song với $AC$",
             r"Qua một điểm nằm ngoài đường thẳng $AC$ chỉ có DUY NHẤT một đường thẳng song song với $AC$.", 1),
        ]
        ds_c = [
            (True, r"Tứ giác $MNPQ$ là hình bình hành",
             r"$MN \parallel AC$ và $QP \parallel AC$ nên $MN \parallel QP$, lại có $MN = QP = \dfrac{1}{2}AC$." , 0),
            (True, r"Bốn điểm $M$, $N$, $P$, $Q$ đồng phẳng",
             r"$MN \parallel QP$ nên hai đường thẳng này xác định một mặt phẳng chứa cả bốn điểm.", 0),
            (True, r"$MN \parallel QP$ và $MN = QP$",
             r"Cả hai song song với $AC$ và cùng bằng $\dfrac{1}{2}AC$.", 0),
            (True, r"$MQ \parallel NP$",
             r"$MQ$ và $NP$ cùng song song với $BD$ (đường trung bình của tam giác $ABD$ và $CBD$).", 0),
            (False, r"Hai đường thẳng $MN$ và $QP$ chéo nhau",
             r"$MN \parallel QP$ nên chúng đồng phẳng (hai đường thẳng song song xác định một mặt phẳng).", 2),
            (False, r"Bốn điểm $M$, $N$, $P$, $Q$ không đồng phẳng",
             r"Vì $MN \parallel QP$ nên bốn điểm ĐỒNG PHẲNG.", 2),
            (False, r"Hai đường thẳng $MN$ và $QP$ cắt nhau",
             r"$MN \parallel QP$ (cùng song song với $AC$), chúng không có điểm chung.", 2),
            (False, r"Tứ giác $MNPQ$ là hình thang có đúng một cặp cạnh đối song song",
             r"Ngoài $MN \parallel QP$ còn có $MQ \parallel NP$ (cùng song song $BD$), nên là hình bình hành, không phải chỉ một cặp.", 1),
        ]
        ds_d = [
            (True, r"Hai đường thẳng $AB$ và $CD$ chéo nhau",
             r"Nếu $AB$ và $CD$ đồng phẳng thì bốn điểm $A$, $B$, $C$, $D$ cùng thuộc một mặt phẳng, trái với giả thiết $ABCD$ là tứ diện.", 0),
            (True, r"Hai đường thẳng $AC$ và $BD$ chéo nhau",
             r"Nếu $AC$ và $BD$ đồng phẳng thì bốn đỉnh đồng phẳng, trái với giả thiết tứ diện.", 0),
            (True, r"Hai đường thẳng $AD$ và $BC$ chéo nhau",
             r"Nếu $AD$ và $BC$ đồng phẳng thì bốn đỉnh đồng phẳng, trái với giả thiết tứ diện.", 0),
            (True, r"Hai đường thẳng $AB$ và $AC$ cắt nhau",
             r"$AB$ và $AC$ có điểm chung duy nhất là $A$.", 0),
            (False, r"Hai đường thẳng $AB$ và $CD$ song song với nhau",
             r"Hai đường thẳng song song phải ĐỒNG PHẲNG; ở đây $AB$ và $CD$ không đồng phẳng nên chúng chéo nhau.", 3),
            (False, r"Hai đường thẳng $AB$ và $CD$ không có điểm chung nên song song",
             r"Không có điểm chung chưa đủ: hai đường thẳng còn phải đồng phẳng mới song song; $AB$ và $CD$ chéo nhau.", 3),
            (False, r"Hai đường thẳng $AC$ và $BD$ chéo nhau nên vuông góc với nhau",
             r"Chéo nhau chỉ nói hai đường không đồng phẳng, chưa suy ra vuông góc.", 4),
            (False, r"Hai đường thẳng $AC$ và $BD$ song song với nhau",
             r"$AC$ và $BD$ không đồng phẳng nên chéo nhau, không thể song song.", 3),
        ]
        ds_abcd = (_tf_pool(MA_A, ds_a), _tf_pool(MA_B, ds_b), _tf_pool(MA_C, ds_c), _tf_pool(MA_D, ds_d))
        cauTF += TF_baitoan_du(debai, ds_abcd, hinh, 0, socot)
    return cauTF


def L11_C4_TF_B_01(socau, socot=1):
    r"""Đúng/Sai - hình chóp đáy hình bình hành: hai mặt phẳng song song, đường thẳng song song mặt phẳng, thiết diện.

    CLAUDE THEM 29/09/2026 - co Lan kiem tra lai ID va mo ta.
    CLAUDE VIET LAI 03/12/2026 (cô Lan duyệt lại): mỗi ý >= 3 đúng + >= 3 sai; gắn đơn vị + mức theo mapping và mã lỗi.
    a) NB062 khái niệm; b) TH059 đường thẳng song song mặt phẳng; c) VD063 điều kiện hai mặt phẳng song song;
    d) VDC067 vận dụng (hình bình hành MNPQ). Mã 067.04 là MÃ MỚI do Claude đề xuất (CHỜ cô Lan duyệt).
    """
    MA_A, MA_B, MA_C, MA_D = ("L11_C4_B13_NB062", "L11_C4_B12_TH059", "L11_C4_B13_VD063", "L11_C4_B13_VDC067")
    gt = []
    while len(gt) < socau:
        a = random.choice([6, 8, 10, 12, 16, 20])
        if a not in gt:
            gt.append(a)

    cauTF = ""
    for a in gt:
        hinh = _hinh_chop_tu_giac()
        debai = (r"Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành "
                 r"với $AB = %d$. Gọi $M$, $N$, $P$, $Q$ lần lượt là "
                 r"trung điểm của $SA$, $SB$, $SC$, $SD$." % a)
        h = _xx(Fraction(a, 2))
        ABCD = r"\left(ABCD\right)"

        ds_a = [
            (True, r"Hai mặt phẳng song song thì không có điểm chung",
             r"Đó chính là định nghĩa hai mặt phẳng song song.", 0),
            (True, r"Nếu hai mặt phẳng có điểm chung thì chúng không song song",
             r"Hai mặt phẳng song song không có điểm chung; có điểm chung thì chúng trùng nhau hoặc cắt nhau.", 0),
            (True, r"Hai mặt phẳng phân biệt cùng song song với một mặt phẳng thứ ba thì song song với nhau",
             r"Đây là tính chất của hai mặt phẳng song song (tính chất bắc cầu).", 0),
            (True, r"Mặt phẳng $\left(SAB\right)$ cắt mặt phẳng $%s$" % ABCD,
             r"Hai mặt phẳng này có điểm chung $A$, $B$ (giao tuyến là $AB$).", 0),
            (False, r"Hai mặt phẳng song song thì có đúng một điểm chung",
             r"Hai mặt phẳng hoặc không có điểm chung, hoặc cắt nhau theo cả một đường thẳng; không thể có đúng một điểm chung.", 1),
            (False, r"Mọi đường thẳng của mặt phẳng này đều song song với mọi đường thẳng của mặt phẳng kia",
             r"Nói chung hai đường như vậy có thể chéo nhau; chỉ chắc chắn là chúng không có điểm chung.", 2),
            (False, r"Mặt phẳng $\left(SAB\right)$ song song với mặt phẳng $%s$" % ABCD,
             r"$\left(SAB\right)$ và $%s$ có chung đường thẳng $AB$ nên cắt nhau." % ABCD, 3),
            (False, r"Hai mặt phẳng song song thì có một đường thẳng chung",
             r"Hai mặt phẳng song song không có điểm chung, nên không có đường thẳng chung.", 1),
        ]
        ds_b = [
            (True, r"$MN \parallel %s$" % ABCD,
             r"$MN \parallel AB$ (đường trung bình tam giác $SAB$), $AB \subset %s$, $MN \not\subset %s$." % (ABCD, ABCD), 0),
            (True, r"$PQ \parallel %s$" % ABCD,
             r"$PQ \parallel CD$ (đường trung bình tam giác $SCD$), $CD \subset %s$, $PQ \not\subset %s$." % (ABCD, ABCD), 0),
            (True, r"$MN \parallel \left(SCD\right)$",
             r"$MN \parallel AB \parallel CD$, $CD \subset \left(SCD\right)$ và $MN \not\subset \left(SCD\right)$.", 0),
            (True, r"$MQ \parallel %s$" % ABCD,
             r"$MQ \parallel AD$ (đường trung bình tam giác $SAD$), $AD \subset %s$, $MQ \not\subset %s$." % (ABCD, ABCD), 0),
            (False, r"$MN \subset %s$" % ABCD,
             r"$M$, $N$ nằm trên hai cạnh bên nên không thuộc mặt đáy; $MN$ chỉ SONG SONG với $%s$." % ABCD, 4),
            (False, r"$MN \parallel \left(SBC\right)$",
             r"$MN$ cắt $SB$ tại $N$ mà $SB \subset \left(SBC\right)$ nên $MN$ có điểm chung với $\left(SBC\right)$, không song song.", 4),
            (False, r"$MN \parallel SC$",
             r"$MN \parallel AB$ mà $AB$ và $SC$ chéo nhau, nên $MN$ và $SC$ không song song.", 5),
            (False, r"Nếu đường thẳng $d$ song song với một đường thẳng $a$ nằm trong mặt phẳng $\left(P\right)$ thì $d \parallel \left(P\right)$",
             r"Còn thiếu điều kiện $d$ KHÔNG nằm trong $\left(P\right)$ ($d$ có thể nằm trong $\left(P\right)$).", 1),
        ]
        ds_c = [
            (True, r"$\left(MNP\right) \parallel %s$" % ABCD,
             r"$MN \parallel AB$ và $NP \parallel BC$ cùng song song với $%s$; $MN$, $NP$ CẮT NHAU tại $N$ và nằm trong $\left(MNP\right)$." % ABCD, 0),
            (True, r"$\left(MNQ\right) \parallel %s$" % ABCD,
             r"$MN \parallel AB$ và $MQ \parallel AD$ là hai đường thẳng cắt nhau tại $M$ cùng song song với $%s$." % ABCD, 0),
            (True, r"$\left(MNPQ\right) \parallel %s$" % ABCD,
             r"$MN$ và $NP$ cắt nhau tại $N$, nằm trong $\left(MNPQ\right)$ và cùng song song với $%s$." % ABCD, 0),
            (True, r"Hai mặt phẳng $\left(MNP\right)$ và $%s$ không có điểm chung" % ABCD,
             r"Do $\left(MNP\right) \parallel %s$ nên chúng không có điểm chung." % ABCD, 0),
            (False, r"Chỉ cần $MN \parallel %s$ là đủ để kết luận $\left(MNP\right) \parallel %s$" % (ABCD, ABCD),
             r"Phải có HAI đường thẳng CẮT NHAU trong $\left(MNP\right)$ cùng song song với $%s$; một đường là chưa đủ." % ABCD, 1),
            (False, r"Có hai đường thẳng song song $MN$ và $QP$ trong $\left(MNPQ\right)$ cùng song song với $%s$ nên $\left(MNPQ\right) \parallel %s$" % (ABCD, ABCD),
             r"Hai đường thẳng đó phải CẮT NHAU; hai đường song song thì chưa đủ để kết luận hai mặt phẳng song song.", 2),
            (False, r"$\left(MNP\right) \parallel \left(SAB\right)$",
             r"$\left(MNP\right)$ và $\left(SAB\right)$ có chung đường thẳng $MN$ nên cắt nhau, không song song.", 4),
            (False, r"Hai mặt phẳng cùng song song với một đường thẳng thì song song với nhau",
             r"Chưa đủ: hai mặt phẳng cắt nhau vẫn có thể cùng song song với một đường thẳng (đường thẳng song song giao tuyến).", 3),
        ]
        ds_d = [
            (True, r"Tứ giác $MNPQ$ là hình bình hành và $MN = %s$" % h,
             r"$MN \parallel AB$, $QP \parallel DC$ mà $AB \parallel DC$ nên $MN \parallel QP$; $MN = QP = \dfrac{1}{2}AB = %s$." % h, 0),
            (True, r"$MN \parallel QP$",
             r"$MN \parallel AB$, $QP \parallel DC$ và $AB \parallel DC$ (đáy là hình bình hành).", 0),
            (True, r"$NP \parallel BC$ và $MQ \parallel AD$",
             r"Đường trung bình của các tam giác $SBC$ và $SAD$.", 0),
            (True, r"$MN = QP$",
             r"Cả hai cùng bằng $\dfrac{1}{2}AB = \dfrac{1}{2}DC = %s$." % h, 0),
            (False, r"Tứ giác $MNPQ$ là hình bình hành và $MN = %d$" % a,
             r"$MN$ là đường trung bình tam giác $SAB$ nên $MN = \dfrac{1}{2}AB = %s$, không phải $%d$." % (h, a), 4),
            (False, r"Tứ giác $MNPQ$ là hình thang có đúng một cặp cạnh đối song song",
             r"Ngoài $MN \parallel QP$ còn $MQ \parallel NP$, nên $MNPQ$ là hình bình hành.", 3),
            (False, r"Đường thẳng $MN$ cắt mặt phẳng $%s$" % ABCD,
             r"$MN \parallel AB \subset %s$ và $MN \not\subset %s$ nên $MN \parallel %s$." % (ABCD, ABCD, ABCD), 2),
            (False, r"Mặt phẳng $\left(MNPQ\right)$ cắt mặt phẳng $%s$" % ABCD,
             r"$\left(MNPQ\right) \parallel %s$ nên hai mặt phẳng không có điểm chung." % ABCD, 1),
        ]
        ds_abcd = (_tf_pool(MA_A, ds_a), _tf_pool(MA_B, ds_b), _tf_pool(MA_C, ds_c), _tf_pool(MA_D, ds_d))
        cauTF += TF_baitoan_du(debai, ds_abcd, hinh, 0, socot)
    return cauTF


def _bo_cham_cuoi(s):
    """Bo dau "." o cuoi phuong an (giu "\\right." cua he/tuyen va "...")."""
    s = str(s).rstrip()
    while s.endswith(".") and not s.endswith(r"\right.") and not s.endswith("..."):
        s = s[:-1].rstrip()
    return s


def _MC_khong_cham(debai, dung, nhieu, *con_lai):
    """Nhu MC_SA_answer_text nhung bo dau "." cuoi cua 4 phuong an."""
    # giữ mã lỗi (khoá) của phương án nhiễu khi bỏ dấu chấm cuối (03/12/2026)
    return MC_SA_answer_text(debai, _bo_cham_cuoi(dung),
                             [(loi(x.khoa, _bo_cham_cuoi(x)) if getattr(x, "khoa", None) else _bo_cham_cuoi(x))
                              for x in nhieu], *con_lai)
# L11_C4: hàm lấy câu từ NGÂN HÀNG ĐỀ CỐ ĐỊNH (CLAUDE THEM 03/12/2026 - cô Lan duyệt lại). DÁN VÀO CUỐI L11_C4.py (dùng chung không gian tên:
# cần _chon_chi_muc, _ba_nhieu4 và Fraction đã có trong L11_C4.py). Mỗi hàm là biến thể _02 của dạng cùng tên (đã có _01).


def _cd_nhieu_so(dap):
    """Ba nhiễu số cho đáp số dạng chuỗi (dấu phẩy thập phân), mỗi nhiễu ≤ 4 ký tự và khác đáp số."""
    v = Fraction(dap.replace(",", "."))
    ds = []
    for u in (v + 1, v - 1, 2 * v, v / 2, -v, v + 2, v * 3):
        s = ("%d" % u) if u.denominator == 1 else ("%.2f" % float(u)).rstrip("0").rstrip(".").replace(".", ",")
        if s != dap and len(s) <= 4 and s not in ds:
            ds.append(s)
    k = 3
    while len(ds) < 3:
        s = str(int(v) + k)
        if s != dap and s not in ds:
            ds.append(s)
        k += 1
    return ds[:3]


def L11_C4_B10_NB048_MC_A_02(socau, dang=1):
    """Trắc nghiệm - 1 câu từ ngân hàng cố định (CD001)."""
    MAU = [
        ('Cho hình tứ diện $ ABCD$ có $M$ , $N$ lần lượt là trung điểm của $AB$ , $BD$ . Các điểm $G$ , $H$ lần lượt trên cạnh $AC$ , $CD$ sao cho $NH$ cắt $MG$ tại $I$ . Khẳng định nào sau đây là khẳng định đúng?', '$B$ , $ C$, $I$ thẳng hàng', ['$ A$, $C$ , $I$ thẳng hàng', '$ N$, $ G$, $H$ thẳng hàng', '$ B$, $G$ , $H$ thẳng hàng'],
         '\\begin{center}\n\\tikzset{every picture/.style={line width=0.75pt}}\n\\end{center}\nDo $ NH$ cắt $ MG$ tại $ I$ nên bốn điểm $ M,N,H,G$ cùng thuộc mặt phẳng $\\left(\\alpha\\right)$. Xét ba mặt phẳng $\\left(ABC\\right)$, $\\left(BCD\\right)$, $\\left(\\alpha\\right)$ phân biệt, đồng thời $\\heva{\n&\\left(\\alpha\\right)\\cap\\left(ABC\\right)=MG\\\\\n&\\left(\\alpha\\right)\\cap\\left(BCD\\right)=NH\\\\\n&\\left(ABC\\right)\\cap\\left(BCD\\right)=BC.}$\\\\\nSuy ra $ MG$, $ NH$, $\\,BC$ đồng quy tại $ I$ nên $ B$, $ C$, $ I$ thẳng hàng.',
         '\\begin{tikzpicture}[x=0.75pt,y=0.75pt,yscale=-1,xscale=1]\n\t\t\n\t\t\n\t\t\n\t\t\\draw  [dash pattern={on 4.5pt off 4.5pt}]  (378.21,169.61) -- (219.79,169.61) ;\n\t\t\n\t\t\\draw    (219.79,169.61) -- (275.7,223.79) ;\n\t\t\n\t\t\\draw    (261,45) -- (219.79,169.61) ;\n\t\t\n\t\t\\draw    (261,45) -- (275.7,223.79) ;\n\t\t\n\t\t\\draw    (261,45) -- (378.21,169.61) ;\n\t\t\n\t\t\\draw    (378.21,169.61) -- (275.7,223.79) ;\n\t\t\n\t\t\\draw  [dash pattern={on 4.5pt off 4.5pt}]  (240.4,107.31) -- (299,169.61) ;\n\t\t\n\t\t\\draw    (170.02,158.56) -- (240.4,107.31) -- (265.02,90.56) ;\n\t\t\n\t\t\\draw    (265.02,90.56) -- (360,180) ;\n\t\t\n\t\t\\draw  [dash pattern={on 4.5pt off 4.5pt}]  (225,155) -- (360,180) ;\n\t\t\n\t\t\\draw    (170,145) -- (225,155) ;\n\t\t\n\t\t\n\t\t\\draw (272,32.4) node [anchor=north west][inner sep=0.75pt]  [font=\\footnotesize]  {$A$};\n\t\t\n\t\t\\draw (223,92.4) node [anchor=north west][inner sep=0.75pt]  [font=\\footnotesize]  {$M$};\n\t\t\n\t\t\\draw (383,157.4) node [anchor=north west][inner sep=0.75pt]  [font=\\footnotesize]  {$D$};\n\t\t\n\t\t\\draw (359,182.4) node [anchor=north west][inner sep=0.75pt]  [font=\\footnotesize]  {$H$};\n\t\t\n\t\t\\draw (267,222.4) node [anchor=north west][inner sep=0.75pt]  [font=\\footnotesize]  {$C$};\n\t\t\n\t\t\\draw (289,172.4) node [anchor=north west][inner sep=0.75pt]  [font=\\footnotesize]  {$N$};\n\t\t\n\t\t\\draw (203,167.4) node [anchor=north west][inner sep=0.75pt]  [font=\\footnotesize]  {$B$};\n\t\t\n\t\t\\draw (181,131.4) node [anchor=north west][inner sep=0.75pt]  [font=\\footnotesize]  {$I$};\n\t\t\n\t\t\\draw (265,77.4) node [anchor=north west][inner sep=0.75pt]  [font=\\footnotesize]  {$G$};\n\t\t\n\t\t\n\t\\end{tikzpicture}'),
    ]
    cauTN = ""
    for i in _chon_chi_muc(len(MAU), socau):
        hoi, dung, nhieu, giai, hinh = MAU[i]
        cauTN += MC_SA_answer_text(hoi, dung, list(nhieu), giai, hinh or 0, 0, dang)
    return cauTN


def L11_C4_B10_NB053_MC_A_02(socau, dang=1):
    """Trắc nghiệm - 1 câu từ ngân hàng cố định (CD001)."""
    MAU = [
        ('Hình chóp lục giác có bao nhiêu mặt bên?', '$6$', ['$5$', '$3$', '$4$'],
         'Hình chóp lục giác có $6$ mặt bên.',
         ''),
    ]
    cauTN = ""
    for i in _chon_chi_muc(len(MAU), socau):
        hoi, dung, nhieu, giai, hinh = MAU[i]
        cauTN += MC_SA_answer_text(hoi, dung, list(nhieu), giai, hinh or 0, 0, dang)
    return cauTN


def L11_C4_B10_TH049_MC_A_02(socau, dang=1):
    """Trắc nghiệm - 1 câu từ ngân hàng cố định (CD001)."""
    MAU = [
        ('Trên mặt phẳng cho $4$ điểm $A$, $B$, $C$, $D$ như hình vẽ. Ba điểm nào dưới đây không xác định một mặt phẳng?', '$B$, $C$, $D$', ['$A$, $B$, $C$', '$A$, $B$, $D$', '$A$, $C$, $D$'],
         'Vì $B$, $C$, $D$ thẳng hàng nên không xác định $1$ mặt phẳng.',
         '\\begin{tikzpicture}[>=stealth,line join=round,line cap=round,font=\\footnotesize,scale=.61]\n\t\t\t\\path \n\t\t\t(0,0) coordinate (B)\n\t\t\t(3,0) coordinate (C)\n\t\t\t(4.5,0) coordinate (D)\n\t\t\t(2,3) coordinate (A);\n\t\t\t\\draw (A)--(B)--(D)--(A) (A)--(C);\n\t\t\t\\foreach \\p/\\g in {B/-90, C/-90, D/-90, A/135}\n\t\t\t\\draw[fill=black] (\\p) circle (1pt) node[shift=(\\g:3mm)] {$\\p$};\n\t\t\\end{tikzpicture}'),
    ]
    cauTN = ""
    for i in _chon_chi_muc(len(MAU), socau):
        hoi, dung, nhieu, giai, hinh = MAU[i]
        cauTN += MC_SA_answer_text(hoi, dung, list(nhieu), giai, hinh or 0, 0, dang)
    return cauTN


def L11_C4_B10_TH050_MC_A_02(socau, dang=1):
    """Trắc nghiệm - 2 câu từ ngân hàng cố định (CD001, CD002)."""
    MAU = [
        ('Trong mặt phẳng $\\left(\\alpha\\right)$, cho tứ giác $ ABCD$ có $ AB$ cắt $ CD$ tại $ E$, $ AC$ cắt $ BD$ tại $ F$, $ S$ là điểm không thuộc $\\left(\\alpha\\right)$. Giao tuyến của $\\left(SAB\\right)$và $\\left(SCD\\right)$ là', '$ SE$', ['$ SF$', '$SD$', '$ AC$'],
         '\\begin{center}\n\\tikzset{every picture/.style={line width=0.75pt}}\n\\end{center}\nta có $\\heva{&S\\in (SAB)\\\\&S\\in (SCD)}$\n$\\Rightarrow S$ là điểm chung thứ 1.\\\\\n$\\heva{&E\\in AB, AB\\subset (SAB)\\Rightarrow S\\in (SAB)\\\\&E\\in CD, CD\\subset (SCD)\\Rightarrow E\\in (SCD)}\\Rightarrow E$ là điểm chung thứ 2.\\\\\nDo đó $SE$ là giao tuyến của 2 mặt phẳng $SCD$ và $SAB$.\\\\',
         '\\begin{tikzpicture}[x=0.75pt,y=0.75pt,yscale=-1,xscale=1]\n\t\t\t\t\n\t\t\t\t\n\t\t\t\t\n\t\t\t\t\\draw    (143.51,234.26) -- (520,232) ;\n\t\t\t\t\n\t\t\t\t\\draw    (200,128) -- (143.51,234.26) ;\n\t\t\t\t\n\t\t\t\t\\draw    (152.38,215) .. controls (168.38,211) and (170.38,232) .. (170.38,233) ;\n\t\t\t\t\n\t\t\t\t\\draw  [dash pattern={on 4.5pt off 4.5pt}]  (352,152) -- (216,152) ;\n\t\t\t\t\n\t\t\t\t\\draw    (216,152) -- (264,200) ;\n\t\t\t\t\n\t\t\t\t\\draw    (328,184) -- (264,200) ;\n\t\t\t\t\n\t\t\t\t\\draw  [dash pattern={on 4.5pt off 4.5pt}]  (352,152) -- (328,184) ;\n\t\t\t\t\n\t\t\t\t\\draw    (456,152) -- (328,184) ;\n\t\t\t\t\n\t\t\t\t\\draw  [dash pattern={on 4.5pt off 4.5pt}]  (456,152) -- (352,152) ;\n\t\t\t\t\n\t\t\t\t\\draw    (256,40) -- (216,152) ;\n\t\t\t\t\n\t\t\t\t\\draw    (256,40) -- (264,200) ;\n\t\t\t\t\n\t\t\t\t\\draw    (256,40) -- (328,184) ;\n\t\t\t\t\n\t\t\t\t\\draw  [dash pattern={on 4.5pt off 4.5pt}]  (256,40) -- (352,152) ;\n\t\t\t\t\n\t\t\t\t\\draw    (256,40) -- (456,152) ;\n\t\t\t\t\n\t\t\t\t\\draw  [dash pattern={on 4.5pt off 4.5pt}]  (216,152) -- (328,184) ;\n\t\t\t\t\n\t\t\t\t\\draw  [dash pattern={on 4.5pt off 4.5pt}]  (264,200) -- (352,152) ;\n\t\t\t\t\n\t\t\t\t\n\t\t\t\t\\draw (147.38,220) node [anchor=north west][inner sep=0.75pt]  [font=\\scriptsize] [align=left] {$\\alpha$};\n\t\t\t\t\n\t\t\t\t\\draw (257,18) node [anchor=north west][inner sep=0.75pt]   [align=left] {$S$};\n\t\t\t\t\n\t\t\t\t\\draw (203,146) node [anchor=north west][inner sep=0.75pt]   [align=left] {$A$};\n\t\t\t\t\n\t\t\t\t\\draw (353,122) node [anchor=north west][inner sep=0.75pt]   [align=left] {$B$};\n\t\t\t\t\n\t\t\t\t\\draw (323,189) node [anchor=north west][inner sep=0.75pt]   [align=left] {$C$};\n\t\t\t\t\n\t\t\t\t\\draw (259,205) node [anchor=north west][inner sep=0.75pt]   [align=left] {$D$};\n\t\t\t\t\n\t\t\t\t\\draw (465,133) node [anchor=north west][inner sep=0.75pt]   [align=left] {$E$};\n\t\t\t\t\n\t\t\t\t\\draw (299,157) node [anchor=north west][inner sep=0.75pt]   [align=left] {$F$};\n\t\t\t\\end{tikzpicture}'),
        ('Cho hình chóp $ S.ABCD$, đáy $ ABCD$ là hình bình hành $ ABCD$ tâm $ O$. Giao tuyến của hai mặt phẳng $\\left(SAC\\right)$ và $\\left(SAD\\right)$ là', '$SA$', ['$SO$', '$SD$', '$SB$'],
         'Ta có $\\heva{&A\\in (SAC)\\\\&A\\in (SAD)}$ $\\Rightarrow A$ là điểm chung thứ nhất.\\\\\n$\\heva{&A\\in (SAC)\\\\&A\\in (SAD)}$ $\\Rightarrow A$ là điểm chung thứ 2.\\\\\nDo đó $SA$ là giao tuyển của 2 mặt phẳng $\\left(SAC\\right)$ và $\\left(SAD\\right)$.',
         ''),
    ]
    cauTN = ""
    for i in _chon_chi_muc(len(MAU), socau):
        hoi, dung, nhieu, giai, hinh = MAU[i]
        cauTN += MC_SA_answer_text(hoi, dung, list(nhieu), giai, hinh or 0, 0, dang)
    return cauTN


def L11_C4_B10_TH051_MC_A_02(socau, dang=1):
    """Trắc nghiệm - 3 câu từ ngân hàng cố định (CD001, CD002, CD003)."""
    MAU = [
        ('Cho hình chóp $ S.ABC$. Gọi $ M$ là trung điểm $ SA$; $N$ và $P$ lần lượt là điểm bất kì trên cạnh $ SB$, $ SC$ (không trùng với trung điểm và hai đầu mút). Giao điểm của $ MN$ với $\\left(ABC\\right)$ là', 'giao điểm của $ MN$ với $ AB$', ['giao điểm của $ MN$ với $ BC$', 'giao điểm của $ MP$ với $ BC$', 'giao điểm của $ MP$ với $ AC$'],
         '\\begin{center}\n\\tikzset{every picture/.style={line width=0.75pt}}\n\\end{center}\nTrong $\\left(SAB\\right)$,$ MN\\cap AB=\\left\\{ I\\right\\}\\Rightarrow\n\\heva{&I\\in MN\\\\&\nI\\in AB\\Rightarrow I\\in\\left(ABC\\right)}$\n$\\Rightarrow MN\\cap\\left(ABC\\right)=\\left\\{ I\\right\\}$.\\\\\nVậy giao điểm của $ MN$ với $\\left(ABC\\right)$ là giao điểm của $ MN$ với $ AB$.',
         '\\begin{tikzpicture}[x=0.75pt,y=0.75pt,yscale=-1,xscale=1]\n\t\t\t\n\t\t\t\n\t\t\t\n\t\t\t\\draw  [dash pattern={on 4.5pt off 4.5pt}]  (224,161) -- (376.51,160.26) ;\n\t\t\t\n\t\t\t\\draw    (156.86,108.14) -- (285.51,210.26) ;\n\t\t\t\n\t\t\t\\draw    (376.51,160.26) -- (285.51,210.26) ;\n\t\t\t\n\t\t\t\\draw    (292.51,45.26) -- (376.51,160.26) ;\n\t\t\t\n\t\t\t\\draw    (292.51,45.26) -- (285.51,210.26) ;\n\t\t\t\n\t\t\t\\draw    (292.51,45.26) -- (224,161) ;\n\t\t\t\n\t\t\t\\draw    (156.86,108.14) -- (289.86,109.14) ;\n\t\t\t\n\t\t\t\\draw    (262.86,85.14) -- (269.86,90.14) ;\n\t\t\t\n\t\t\t\\draw    (238.86,130.14) -- (245.86,135.14) ;\n\t\t\t\n\t\t\t\n\t\t\t\\draw (283,22.4) node [anchor=north west][inner sep=0.75pt]    {$S$};\n\t\t\t\n\t\t\t\\draw (287.51,213.66) node [anchor=north west][inner sep=0.75pt]    {$B$};\n\t\t\t\n\t\t\t\\draw (382,146.4) node [anchor=north west][inner sep=0.75pt]    {$C$};\n\t\t\t\n\t\t\t\\draw (203,166.4) node [anchor=north west][inner sep=0.75pt]    {$A$};\n\t\t\t\n\t\t\t\\draw (147,86) node [anchor=north west][inner sep=0.75pt]   [align=left] {$I$};\n\t\t\t\n\t\t\t\\draw (238,85) node [anchor=north west][inner sep=0.75pt]   [align=left] {$M$};\n\t\t\t\n\t\t\t\\draw (294,90) node [anchor=north west][inner sep=0.75pt]   [align=left] {$N$};\n\t\t\\end{tikzpicture}'),
        ('Cho tứ diện $ ABCD$. Lấy điểm $ M$ sao cho $ AM=2CM$ và $ N$ là trung điểm $ AD$. Gọi $ O$ là một điểm thuộc miền trong của $\\triangle BCD$. Giao điểm của $ BC$ với $\\left(OMN\\right)$ là giao điểm của $ BC$ với', '$OM,MN$ đều sai', ['$OM$', '$MN$', '$OM,MN$ đều đúng'],
         '\\begin{center}\n\\tikzset{every picture/.style={line width=0.75pt}}\n\\end{center}\nDễ thấy $ OM$ không đồng phẳng với $ BC$ và $ MN$ cũng không đồng phẳng với $ BC$. Vậy cả $OM$ và $MN$ đều sai.',
         '\\begin{tikzpicture}[x=0.75pt,y=0.75pt,yscale=-1,xscale=1]\n\t\t\n\t\t\n\t\t\n\t\t\\draw  [dash pattern={on 4.5pt off 4.5pt}]  (231.51,183.01) -- (435.21,182.15) ;\n\t\t\n\t\t\\draw    (231.51,183.01) -- (313.67,239.88) ;\n\t\t\n\t\t\\draw    (435.21,182.15) -- (313.67,239.88) ;\n\t\t\n\t\t\\draw    (323.02,49.37) -- (435.21,182.15) ;\n\t\t\n\t\t\\draw    (323.02,49.37) -- (313.67,239.88) ;\n\t\t\n\t\t\\draw    (323.02,49.37) -- (231.51,183.01) ;\n\t\t\n\t\t\\draw    (273.31,121.16) -- (317.92,169.97) ;\n\t\t\n\t\t\\draw  [dash pattern={on 4.5pt off 4.5pt}]  (273.31,121.16) -- (285.77,201.03) ;\n\t\t\n\t\t\\draw  [dash pattern={on 4.5pt off 4.5pt}]  (317.92,169.97) -- (285.77,201.03) ;\n\t\t\n\t\t\n\t\t\\draw (203.49,174.61) node [anchor=north west][inner sep=0.75pt]    {$D$};\n\t\t\n\t\t\\draw (446.93,165.39) node [anchor=north west][inner sep=0.75pt]    {$B$};\n\t\t\n\t\t\\draw (309.42,244.98) node [anchor=north west][inner sep=0.75pt]    {$C$};\n\t\t\n\t\t\\draw (317.34,29.29) node [anchor=north west][inner sep=0.75pt]    {$A$};\n\t\t\n\t\t\\draw (257.5,105.82) node [anchor=north west][inner sep=0.75pt]   [align=left] {N};\n\t\t\n\t\t\\draw (282.22,199.81) node [anchor=north west][inner sep=0.75pt]   [align=left] {O};\n\t\t\n\t\t\\draw (323.31,153.16) node [anchor=north west][inner sep=0.75pt]   [align=left] {M};\n\t\\end{tikzpicture}'),
        ('Cho hình chóp $S.ABCD$, gọi $O$ là giao điểm của $AC$ và $BD$. Lấy $M$, $N$ lần lượt thuộc các cạnh $SA$, $SC$. Đường thẳng nào sau đây \\textbf{không} thuộc mặt phẳng $(SAC)$.', '$BO$', ['$SA$', '$MN$', '$AC$'],
         'Ta có $S$, $A$, $C$, $M$, $N \\in (SAC)$ nên $SA$, $SC$, $MN\\subset (SAC)$.\\\\\nMặt khác $\\heva{&B \\not\\in (SAC)\\\\&O\\in (SAC)\\\\} \\Rightarrow BO \\not\\subset (SAC)$.',
         '\\begin{tikzpicture}[scale=0.7, font=\\footnotesize,line join=round, line cap=round, >=stealth]\n\t\t\t\\path \n\t\t\t(0,0) coordinate (A)\n\t\t\t++(-140:3) coordinate (B)\n\t\t\t++(0:5) coordinate (C)\n\t\t\t($(A)+(C)-(B)$) coordinate (D)\n\t\t\t($(A)+(1,4)$) coordinate (S)\n\t\t\t($(S)!0.5!(A)$) coordinate (M)\n\t\t\t($(S)!0.5!(C)$) coordinate (N)\n\t\t\t($(A)!0.5!(C)$) coordinate (O)\n\t\t\t;\n\t\t\t\\foreach \\i in{B,C,D}{\\draw (S)--(\\i);};\n\t\t\t\\draw (B)--(C)--(D);\n\t\t\t\\draw[dashed] (S)--(A)--(B)--(D)--(A)--(C) (M)--(N);\n\t\t\t\\foreach \\i/\\g in {A/-90,B/-90,C/-90,D/-60,S/90,M/30,N/30,O/-90}\n\t\t\t\\fill[black] (\\i) circle(1pt)+(\\g:5mm)node[scale=1]{$\\i$};\n\t\t\\end{tikzpicture}'),
    ]
    cauTN = ""
    for i in _chon_chi_muc(len(MAU), socau):
        hoi, dung, nhieu, giai, hinh = MAU[i]
        cauTN += MC_SA_answer_text(hoi, dung, list(nhieu), giai, hinh or 0, 0, dang)
    return cauTN


def L11_C4_B10_VD052_MC_A_02(socau, dang=1):
    """Trắc nghiệm - 3 câu từ ngân hàng cố định (CD001, CD002, CD003)."""
    MAU = [
        ('Cho hình chóp $ S.ABCD$ có đáy là hình thang $ ABCD\\,(AB\\parallel CD)$. Khẳng định nào sau đây {\\bf sai}?', 'Giao tuyến của hai mặt phẳng $\\left(SAB\\right)$ và $\\left(SAD\\right)$ là đường trung bình của $ ABCD$', ['Hình chóp $ S.ABCD$ có 4 mặt bên', 'Giao tuyến của hai mặt phẳng $\\left(SAC\\right)$ và $\\left(SBD\\right)$ là $SO$ ($O$ là giao điểm của $AC$ và $BD$)', 'Giao tuyến của hai mặt phẳng $\\left(SAD\\right)$ và $\\left(SBC\\right)$ là $SI$ ($I$ là giao điểm của $AD$ và $BC$)'],
         '\\begin{center}\n\\tikzset{every picture/.style={line width=0.75pt}}\n\\end{center}\nTa có $\\heva{&A\\in (SAB)\\\\&A\\in (SAD)}$ $\\Rightarrow A$ là điểm chung thứ nhất.\\\\\n$\\heva{&A\\in (SAB)\\\\&A\\in (SAD)}$ $\\Rightarrow A$ là điểm chung thứ 2.\\\\\nDo đó $SA$ là giao tuyển của 2 mặt phẳng $\\left(SAB\\right)$ và $\\left(SAD\\right)$.',
         '\\begin{tikzpicture}[x=0.75pt,y=0.75pt,yscale=-1,xscale=1]\n\t\t\t\n\t\t\t\n\t\t\t\n\t\t\t\\draw [color={rgb, 255:red, 208; green, 2; blue, 27 }  ,draw opacity=1 ] [dash pattern={on 4.5pt off 4.5pt}]  (152,176) -- (324,175) ;\n\t\t\t\n\t\t\t\\draw [color={rgb, 255:red, 208; green, 2; blue, 27 }  ,draw opacity=1 ]   (152,176) -- (192,256) ;\n\t\t\t\n\t\t\t\\draw    (324,175) -- (272,256) ;\n\t\t\t\n\t\t\t\\draw    (192,256) -- (272,256) ;\n\t\t\t\n\t\t\t\\draw [color={rgb, 255:red, 80; green, 227; blue, 194 }  ,draw opacity=1 ]   (231,44) -- (152,176) ;\n\t\t\t\n\t\t\t\\draw [color={rgb, 255:red, 208; green, 2; blue, 27 }  ,draw opacity=1 ]   (231,44) -- (192,256) ;\n\t\t\t\n\t\t\t\\draw    (231,44) -- (272,256) ;\n\t\t\t\n\t\t\t\\draw [color={rgb, 255:red, 208; green, 2; blue, 27 }  ,draw opacity=1 ]   (231,44) -- (324,175) ;\n\t\t\t\n\t\t\t\n\t\t\t\\draw (230,24) node [anchor=north west][inner sep=0.75pt]   [align=left] {$S$};\n\t\t\t\n\t\t\t\\draw (133,167) node [anchor=north west][inner sep=0.75pt]   [align=left] {$A$};\n\t\t\t\n\t\t\t\\draw (331,158) node [anchor=north west][inner sep=0.75pt]   [align=left] {$B$};\n\t\t\t\n\t\t\t\\draw (174,255) node [anchor=north west][inner sep=0.75pt]   [align=left] {$D$};\n\t\t\t\n\t\t\t\\draw (276,255) node [anchor=north west][inner sep=0.75pt]   [align=left] {$C$};\n\t\t\\end{tikzpicture}'),
        ('Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành. Gọi $M$, $N$, $P$ lần lượt là trung điểm của $SA$, $SB$, $SC$. Thiết diện của hình chóp $S.ABCD$ cắt bởi mặt phẳng $(MNP)$ là', 'Tứ giác', ['Tam giác', 'Ngũ giác', 'Lục giác'],
         '\\begin{center}\n\\tikzset{every picture/.style={line width=0.75pt}}\n\\end{center}\nGọi $ O=AC\\cap BD$ và $ K=SO\\cap MP$. Khi đó $NK$ cắt $SD$. Gọi $ Q=NK\\cap SD$.\\\\\nTa có $ (MNPQ)\\equiv (MNP)\\Rightarrow $ Thiết diện của hình chóp $S.ABCD$ cắt bởi mặt phẳng $(MNP)$ là tứ giác $MNPQ$.',
         '\\begin{tikzpicture}[x=0.75pt,y=0.75pt,yscale=-1,xscale=1]\n\t\t\t\n\t\t\t\n\t\t\t\n\t\t\t\\draw  [dash pattern={on 4.5pt off 4.5pt}]  (163.12,202.05) -- (405.44,202.05) ;\n\t\t\t\n\t\t\t\\draw    (92.44,274.5) -- (334.76,274.5) ;\n\t\t\t\n\t\t\t\\draw  [dash pattern={on 4.5pt off 4.5pt}]  (163.12,202.05) -- (92.44,274.5) ;\n\t\t\t\n\t\t\t\\draw    (405.44,202.05) -- (334.76,274.5) ;\n\t\t\t\n\t\t\t\\draw  [dash pattern={on 4.5pt off 4.5pt}]  (213.6,36.45) -- (163.12,202.05) ;\n\t\t\t\n\t\t\t\\draw    (213.6,36.45) -- (92.44,274.5) ;\n\t\t\t\n\t\t\t\\draw    (213.6,36.45) -- (405.44,202.05) ;\n\t\t\t\n\t\t\t\\draw    (213.6,36.45) -- (334.76,274.5) ;\n\t\t\t\n\t\t\t\\draw  [dash pattern={on 4.5pt off 4.5pt}]  (163.12,202.05) -- (334.76,274.5) ;\n\t\t\t\n\t\t\t\\draw  [dash pattern={on 4.5pt off 4.5pt}]  (92.44,274.5) -- (405.44,202.05) ;\n\t\t\t\n\t\t\t\\draw  [dash pattern={on 4.5pt off 4.5pt}]  (213.6,36.45) -- (248.94,238.27) ;\n\t\t\t\n\t\t\t\\draw  [line width=3] [line join = round][line cap = round] (249.5,237.7) .. controls (249.5,237.7) and (249.5,237.7) .. (249.5,237.7) ;\n\t\t\t\n\t\t\t\\draw  [dash pattern={on 4.5pt off 4.5pt}]  (188.36,119.25) -- (309.52,119.25) ;\n\t\t\t\n\t\t\t\\draw    (153.02,155.48) -- (274.18,155.48) ;\n\t\t\t\n\t\t\t\\draw  [dash pattern={on 4.5pt off 4.5pt}]  (188.36,119.25) -- (153.02,155.48) ;\n\t\t\t\n\t\t\t\\draw    (309.52,119.25) -- (274.18,155.48) ;\n\t\t\t\n\t\t\t\\draw  [dash pattern={on 4.5pt off 4.5pt}]  (188.36,119.25) -- (274.18,155.48) ;\n\t\t\t\n\t\t\t\\draw  [dash pattern={on 4.5pt off 4.5pt}]  (153.02,155.48) -- (309.52,119.25) ;\n\t\t\t\n\t\t\t\n\t\t\t\\draw (203.05,13.5) node [anchor=north west][inner sep=0.75pt]   [align=left] {$S$};\n\t\t\t\n\t\t\t\\draw (146.96,186) node [anchor=north west][inner sep=0.75pt]   [align=left] {$A$};\n\t\t\t\n\t\t\t\\draw (71.79,266.5) node [anchor=north west][inner sep=0.75pt]   [align=left] {$B$};\n\t\t\t\n\t\t\t\\draw (348.96,266.5) node [anchor=north west][inner sep=0.75pt]   [align=left] {$C$};\n\t\t\t\n\t\t\t\\draw (415.15,197.5) node [anchor=north west][inner sep=0.75pt]   [align=left] {$D$};\n\t\t\t\n\t\t\t\\draw (239.07,248.1) node [anchor=north west][inner sep=0.75pt]   [align=left] {$O$};\n\t\t\t\n\t\t\t\\draw (222,144) node [anchor=north west][inner sep=0.75pt]  [font=\\scriptsize] [align=left] {\\textbf{$K$}};\n\t\t\t\n\t\t\t\\draw (193,99) node [anchor=north west][inner sep=0.75pt]   [align=left] {$M$};\n\t\t\t\n\t\t\t\\draw (143,138) node [anchor=north west][inner sep=0.75pt]   [align=left] {$N$};\n\t\t\t\n\t\t\t\\draw (311,106) node [anchor=north west][inner sep=0.75pt]   [align=left] {$Q$};\n\t\t\t\n\t\t\t\\draw (287,151) node [anchor=north west][inner sep=0.75pt]   [align=left] {$P$};\n\t\t\\end{tikzpicture}'),
        ('Cho tứ diện $ ABCD$. Gọi $ H,K$ lần lượt là trung điểm các cạnh $AB,AC$. Trên đường thẳng $ CD$ lấy điểm $ M$ nằm ngoài đoạn $ CD$. Thiết diện của tứ diện với mặt phẳng $ (HKM)$ là', 'Tam giác $ HKL$ với $ L=KM\\cap AD$', ['Tứ giác $ HKMN$ với $ N\\in AD$', 'Hình thang $ HKMN$ với $ N\\in AD$ và $ HK//MN$', 'Tam giác $ HKL$ với $ L=HM\\cap AD$'],
         '\\begin{center}\n\\tikzset{every picture/.style={line width=0.75pt}}\n\\end{center}\nCó $KM$ và $AD$ đồng phẳng trong mp$(ACD)$ và $KM$ cắt $AD$. Tức là\\\\\n$ (HKM)$ cắt $(ACD)$ theo đoạn giao tuyến $KL$.\\\\\n$ (HKM)$ cắt $(ABD)$ theo đoạn giao tuyến $HL$.\\\\\nVậy thiết diện là tam giác $HKL$.',
         '\\begin{tikzpicture}[x=0.75pt,y=0.75pt,yscale=-1,xscale=1]\n\t\t\n\t\t\n\t\t\n\t\t\\draw  [dash pattern={on 4.5pt off 4.5pt}]  (231.6,157.55) -- (417.75,157.55) ;\n\t\t\n\t\t\\draw    (231.6,157.55) -- (290.11,220.07) ;\n\t\t\n\t\t\\draw    (559.02,90.76) -- (256.02,235.76) ;\n\t\t\n\t\t\\draw    (231.6,157.55) -- (268.83,51.54) ;\n\t\t\n\t\t\\draw    (268.83,51.54) -- (290.11,220.07) ;\n\t\t\n\t\t\\draw    (268.83,51.54) -- (417.75,157.55) ;\n\t\t\n\t\t\\draw [color={rgb, 255:red, 208; green, 2; blue, 27 }  ,draw opacity=1 ]   (250.22,104.55) -- (279.47,135.8) ;\n\t\t\n\t\t\\draw    (373.02,124.76) -- (528.02,105.76) ;\n\t\t\n\t\t\\draw    (343.29,104.55) -- (528.02,105.76) ;\n\t\t\n\t\t\\draw [color={rgb, 255:red, 208; green, 2; blue, 27 }  ,draw opacity=1 ] [dash pattern={on 4.5pt off 4.5pt}]  (373.02,124.76) -- (250.22,104.55) ;\n\t\t\n\t\t\\draw  [dash pattern={on 4.5pt off 4.5pt}]  (250.22,104.55) -- (343.29,104.55) ;\n\t\t\n\t\t\\draw [color={rgb, 255:red, 208; green, 2; blue, 27 }  ,draw opacity=1 ]   (373.02,124.76) -- (279.47,135.8) ;\n\t\t\n\t\t\n\t\t\\draw (252.2,28.27) node [anchor=north west][inner sep=0.75pt]  [font=\\footnotesize]  {$A$};\n\t\t\n\t\t\\draw (212.31,146.51) node [anchor=north west][inner sep=0.75pt]  [font=\\footnotesize]  {$B$};\n\t\t\n\t\t\\draw (282.78,228.06) node [anchor=north west][inner sep=0.75pt]  [font=\\footnotesize]  {$C$};\n\t\t\n\t\t\\draw (530.02,109.16) node [anchor=north west][inner sep=0.75pt]  [font=\\footnotesize]  {$M$};\n\t\t\n\t\t\\draw (422.55,156.03) node [anchor=north west][inner sep=0.75pt]  [font=\\footnotesize]  {$D$};\n\t\t\n\t\t\\draw (235,94.09) node [anchor=north west][inner sep=0.75pt]  [font=\\footnotesize]  {$H$};\n\t\t\n\t\t\\draw (263,135.09) node [anchor=north west][inner sep=0.75pt]  [font=\\footnotesize]  {$K$};\n\t\t\n\t\t\\draw (366,109.09) node [anchor=north west][inner sep=0.75pt]  [font=\\footnotesize]  {$L$};\t\t\n\t\\end{tikzpicture}'),
    ]
    cauTN = ""
    for i in _chon_chi_muc(len(MAU), socau):
        hoi, dung, nhieu, giai, hinh = MAU[i]
        cauTN += MC_SA_answer_text(hoi, dung, list(nhieu), giai, hinh or 0, 0, dang)
    return cauTN


def L11_C4_B10_VD052_SA_A_02(socau, dang=2):
    """Trả lời ngắn - 12 câu từ ngân hàng cố định (CD001, CD002, CD003, CD004, CD005, CD006, CD007, CD008, CD009, CD010, CD011, CD012); đáp số ≤ 4 ký tự."""
    MAU = [
        ('Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành, $G$ là trọng tâm tam giác $SCD$, $I$ là điểm thuộc cạnh $AB$ thỏa $AI=2IB$. Đường thẳng $BG$ cắt mặt phẳng $\\left(SIC\\right)$ và mặt phẳng $\\left(SAD\\right)$ lần lượt tại $K$, $H$. Tính tỉ số $\\dfrac{BK}{BH}$ (kết quả làm tròn đến hàng phần trăm).', '0,33',
         'Ta có $BG$, $IM$, $AN\\subset\\left(ABMN\\right)$ và $BG$ không song song với $IM$, $AN$.\\\\\nGọi $K=BG\\cap IM,IM\\subset\\left(SIC\\right)\\Rightarrow K=BG\\cap\\left(SIC\\right)$.\\\\\nGọi $H=BG\\cap AN$, $AN\\subset\\left(SAD\\right)\\Rightarrow H=BG\\cap\\left(SAD\\right)$.\\\\\nXét tam giác $ABH$ ta có $IK\\parallel AH$ $\\Rightarrow\\dfrac{BK}{BH}=\\dfrac{BI}{BA}=\\dfrac{1}{3}\\approx 0{,}33$.',
         '\\begin{tikzpicture}[line join = round, line cap = round,font=\\footnotesize,>=stealth,scale=1]\n\t\t\t\t\\coordinate (B) at (0,0);\n\t\t\t\t\\coordinate (C) at (5,0);\n\t\t\t\t\\coordinate (A) at (2,2);\n\t\t\t\t\\coordinate (D) at ($(A)-(B)+(C)$);\n\t\t\t\t\\coordinate (S) at (3,6);\n\t\t\t\t\\coordinate (E) at ($(C)!0.5!(D)$);\n\t\t\t\t\\coordinate (I) at ($(B)!1/3!(A)$);\n\t\t\t\t\\coordinate (N) at ($(D)!1/3!(S)$);\n\t\t\t\t\\coordinate (M) at ($(C)!1/3!(S)$);\n\t\t\t\t\\coordinate (G) at ($(M)!0.5!(N)$);\n\t\t\t\t\\coordinate (K) at ($(B)!0.5!(G)$);\n\t\t\t\t\\coordinate (H) at ($(K)!2!(G)$);\n\t\t\t\t\\draw (B)--(C)--(D) (S)--(B) (S)--(C) (S)--(D) (S)--(E) (M)--(N) (G)--(H)--(N);\n\t\t\t\t\\draw[dashed,thin] (B)--(A)--(D) (S)--(A) (C)--(I) (B)--(G) (A)--(G) (S)--(I)--(M) (A)--(N);\n\t\t\t\t\\foreach \\i/\\g in {A/180,B/-90,C/-90,D/90,S/90,E/-90,I/90,M/-90,N/90,G/90,K/90,H/90}{\\draw[fill=black](\\i) circle (1pt) ($(\\i)+(\\g:3mm)$) node[scale=1]{$\\i$};}\n\t\t\t\\end{tikzpicture}'),
        ('Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình thang với các cạnh đáy là $AB$ và $CD$. Gọi $I$, $J$ lần lượt là trung điểm của các cạnh $AD$ và $BC$ và $G$ là trọng tâm của tam giác $SAB$. Khi $AB=k\\cdot CD$, $k\\in{\\mathbb{N}^*}$ thì tứ giác tạo bởi các giao tuyến của $\\left(IJG\\right)$ với các mặt của hình chóp là một hình bình hành. Tìm $k$.', '3',
         'Ta có $ABCD$ là hình thang và $I,J$ là trung điểm của $AD,BC$ nên $IJ\\parallel AB$.\\\\\nVậy $\\heva{\n& G\\in\\left(SAB\\right)\\cap\\left(IJG\\right)\\\\\n& AB\\subset\\left(SAB\\right)\\\\\n& IJ\\subset\\left(IJG\\right)\\\\\n& AB\\parallel IJ\\\\\n}$\\\\\n$\\Rightarrow\\left(SAB\\right)\\cap\\left(IJG\\right)=MN\\parallel IJ\\parallel AB$ với\\\\\n$M\\in SA$, $N\\in SB$.\\\\\nDễ thấy hình đa giác tạo bởi các giao tuyến của $\\left(IJG\\right)$ với các mặt của hình chóp là tứ giác $MNJI$.\\\\\nDo $G$ là trọng tâm tam giác $SAB$ và $MN\\parallel AB$ nên $\\dfrac{MN}{AB}=\\dfrac{SG}{SE}=\\dfrac{2}{3}$\\\\\n($E$ là trung điểm của $AB$) $\\Rightarrow MN=\\dfrac{2}{3}AB$.\\\\\nLại có $IJ=\\dfrac{1}{2}\\left(AB+CD\\right)$. Vì $MN\\parallel IJ$ nên $MNIJ$ là hình thang, do đó $MNIJ$ là hình bình hành khi $MN=IJ$\\\\\n$\\Leftrightarrow\\dfrac{2}{3}AB=\\dfrac{1}{2}\\left(AB+CD\\right)\\Leftrightarrow AB=3CD$.\\\\\nVậy thiết diện là hình bình hành khi $AB=3CD$.',
         '\\begin{tikzpicture}[line join = round, line cap = round,font=\\footnotesize,>=stealth,scale=1]\n\t\t\t\t\\coordinate (A) at (-1,2);\n\t\t\t\t\\coordinate (B) at (5,2);\n\t\t\t\t\\coordinate (D) at (0,0);\n\t\t\t\t\\coordinate (C) at (3,0);\n\t\t\t\t\\coordinate (S) at (2,6);\n\t\t\t\t\\coordinate (E) at ($(A)!0.5!(B)$);\n\t\t\t\t\\coordinate (I) at ($(A)!0.5!(D)$);\n\t\t\t\t\\coordinate (J) at ($(C)!0.5!(B)$);\n\t\t\t\t\\coordinate (M) at ($(S)!2/3!(A)$);\n\t\t\t\t\\coordinate (N) at ($(S)!2/3!(B)$);\n\t\t\t\t\\coordinate (G) at ($(M)!0.5!(N)$);\n\t\t\t\t\\draw (A)--(D)--(C)--(B) (S)--(A) (S)--(B) (S)--(C) (S)--(D) (M)--(I) (N)--(J)  ;\n\t\t\t\t\\draw[dashed,thin](A)--(B) (S)--(E) (I)--(J) (M)--(N) (I)--(G)--(J);\n\t\t\t\t\\foreach \\i/\\g in {A/90,B/90,C/-90,D/-90,E/-90,I/-90,J/-90,S/90,M/130,N/90,G/130}{\\draw[fill=black](\\i) circle (1pt) ($(\\i)+(\\g:3mm)$) node[scale=1]{$\\i$};}\n\t\t\t\\end{tikzpicture}'),
        ('Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành. Gọi $I$, $K$ lần lượt là trung điểm của $BC$ và $CD$. Gọi $M$ là trung điểm của $SB$. Gọi $F$ là giao điểm của $DM$ và $(SIK)$. Tính tỉ số $\\dfrac{MF}{MD}$.', '1',
         'Ta có $S\\in(SIK)\\cap(SAC)$.\\\\\nTrong mặt phẳng $(A B C D)$, gọi $E=IK\\cap AC$, suy ra $\\heva{&E\\in I K\\subset(S I K)\\\\&E\\in A C\\subset(S A C).}$\\\\ Do đó $E\\in(S I K)\\cap(S A C)$.\\\\\nSuy ra $S E=(S I K)\\cap(S A C)$.\\\\\nTa có $\\heva{&S \\in(S I K) \\cap(S B D) \\\\ &B D \\subset(S B D),\\, I K \\subset(S I K)\\\\&B D\\parallel I K} \\Rightarrow(S I K) \\cap(S B D)=S x,(S x\\parallel B D\\parallel I K)$.\\\\\nTrong mp$(S B D)$, gọi $F=S x \\cap D M \\Rightarrow\\left\\{\\begin{array}{l}S \\in D M \\\\ S \\in S x \\subset(S I K)\\end{array} \\Rightarrow F=D M \\cap(S I K)\\right.$.\\\\\nTa có $S F \\parallel B D \\Rightarrow \\dfrac{M F}{M D}=\\dfrac{M S}{M B}=1$.',
         '\\begin{tikzpicture}[line join = round, line cap = round,font=\\footnotesize,>=stealth,scale=1]\n\t\t\t\t\\coordinate (A) at (2,2);\n\t\t\t\t\\coordinate (D) at (6,2);\n\t\t\t\t\\coordinate (B) at (0,0);\n\t\t\t\t\\coordinate (C) at ($(D)+(B)-(A)$);\n\t\t\t\t\\coordinate (S) at (1,5);\n\t\t\t\t\\coordinate (I) at ($(B)!0.5!(C)$);\n\t\t\t\t\\coordinate (K) at ($(C)!0.5!(D)$);\n\t\t\t\t\\coordinate (M) at ($(S)!0.5!(B)$);\n\t\t\t\t\\coordinate (O) at ($(A)!0.5!(C)$);\n\t\t\t\t\\coordinate (E) at ($(I)!0.5!(K)$);\n\t\t\t\t\\coordinate (F) at ($(M)!-1!(D)$);\n\t\t\t\t\\coordinate (x) at ($(F)!2!(S)$);\n\t\t\t\t\\draw (B)--(C)--(D) (S)--(B) (S)--(I) (S)--(C) (S)--(K) (S)--(D) (M)--(C) (M)--(F)--(x);\n\t\t\t\t\\draw[dashed,thin] (D)--(B)--(A)--(D) (I)--(K) (S)--(A)--(C) (A)--(M)--(O) (M)--(D);\n\t\t\t\t\\foreach \\i/\\g in {A/90,B/-90,C/-90,D/30,S/90,I/-90,K/-60,M/-145,O/-180,F/-180,E/90}{\\draw[fill=black](\\i) circle (1pt) ($(\\i)+(\\g:3mm)$) node[scale=1]{$\\i$};}\n\t\t\t\t\\draw (x) node[below]{$x$};\n\t\t\t\\end{tikzpicture}'),
        ('Cho tứ diện $ABCD$. Điểm $I$ và $J$ theo thứ tự là trung điểm của $AD$ và $AC$, $G$ là trọng tâm tam giác $BCD$. Giao tuyến của hai mặt phẳng $(GIJ)$ và $(BCD)$ cắt $BD$ tại $E$, cắt $BC$ tại $F$. Tính tỉ số $\\dfrac{IJ}{EF}$?', '1,5',
         '$IJ$ là đường trung bình của $\\triangle ACD$ nên $IJ \\parallel CD$ và $IJ = \\dfrac{1}{2} CD.\\qquad(1)$\\\\\nTa có $\\heva{&IJ \\parallel CD \\\\ &IJ \\subset(GIJ) \\\\ &CD \\subset(BCD) \\\\ &G \\in(IJG) \\cap(BCD)} \\Rightarrow \\heva{&G x=(GIJ) \\cap (BCD) \\\\ &Gx \\parallel IJ \\parallel CD}.$\nSuy ra giao tuyến $Gx \\equiv EF$.\nTứ giác $IJFE$ có $IJ \\parallel FE$ nên là hình thang.\nVì $G$ là trọng tâm $\\triangle BCD$ và $EF \\parallel CD$.\\\\\nNên $\\dfrac{EF}{CD} = \\dfrac{BE}{BD} = \\dfrac{BG}{BK} = \\dfrac{1}{3}. \\qquad(2)$\\\\\nTừ $(1)$ và $(2)$, suy ra $\\dfrac{IJ}{EF} = \\dfrac{\\dfrac{1}{2}}{\\dfrac{2}{3}} = \\dfrac{3}{2} = 1{,}5$.',
         '\\begin{tikzpicture}[scale=0.7, font=\\footnotesize,line join=round, line cap=round, >=stealth]\n\t\t\t\t\\path\n\t\t\t\t(0,0) coordinate (B)\n\t\t\t\t++(-45:3) coordinate (C)\n\t\t\t\t($(B)+(5,0)$) coordinate (D)\n\t\t\t\t($(B)+(1,4)$) coordinate (A)\n\t\t\t\t($(A)!0.5!(C)$) coordinate (J)\n\t\t\t\t($(A)!0.5!(D)$) coordinate (I)\n\t\t\t\t($(B)!2/3!(C)$) coordinate (F)\n\t\t\t\t($(B)!2/3!(D)$) coordinate (E)\n\t\t\t\t($(E)!0.5!(F)$) coordinate (G)\n\t\t\t\t($(C)!0.5!(D)$) coordinate (K)\n\t\t\t\t($(E)!1.5!(F)$) coordinate (X) node[above] {$x$}\n\t\t\t\t;\n\t\t\t\t\\foreach \\i in {B,C,D}{\\draw (A)--(\\i);}\n\t\t\t\t\\draw\n\t\t\t\t(B)--(C)--(D)\n\t\t\t\t(X)--(F)--(J)--(I)\n\t\t\t\t;\n\t\t\t\t\\draw[dashed,thin]\n\t\t\t\t(B)--(D)\n\t\t\t\t(F)--(E)--(I)\n\t\t\t\t(J)--(G)--(I)\n\t\t\t\t(B)--(K)\n\t\t\t\t;\n\t\t\t\t\\foreach \\i/\\g in {A/90,B/180,C/-90,D/0,I/30,J/-150,E/45,F/-90, G/-90, K/-30}\n\t\t\t\t\\fill[black] (\\i) circle(1pt)+(\\g:4mm)node[scale=1]{$\\i$};\n\t\t\\end{tikzpicture}'),
        ('\\immini[thm]{Cho hình chóp $S.ABCD$ có đáy là hình bình hành. Trên cạnh $SA$ lấy điểm $M$ sao cho $MA = 2MS$. Mặt phẳng $(CDM)$ cắt $SB$ tại $N$. Biết rằng $AB=2$, tính tổng $MN+CD$. Kết quả làm tròn đến hàng phần trăm.\\\\\n}{\n}', '2,67',
         'Xét hai mặt phẳng $(MCD)$ và $(SAB)$ có $M$ là điểm chung, mà $AB \\parallel CD$. Do đó giao tuyến của hai mặt phẳng $(MCD)$ và $(SAB)$ là $MN$ $(MN\\parallel AB$, với $N$ thuộc $SB$).\\\\\nTheo định lí Ta-lét trong tam giác $SAB$, ta có $\\dfrac{MN}{AB}=\\dfrac{SM}{SA}=\n\\dfrac{1}{3}\\Leftrightarrow MN=AB\\cdot\\dfrac{1}{3}=\\dfrac{2}{3}$.\\\\\nVì $ABCD$ là hình bình hành nên $CD=AB=2$. Do đó  $MN+CD=\\dfrac{2}{3}+2=\\dfrac{8}{3}\\approx 2{,}67$.',
         '\\begin{tikzpicture}[scale=1,>=stealth, font=\\footnotesize, line join=round, line cap=round]\n\t\t\t\\coordinate (A) at (0,0);\n\t\t\t\\coordinate (B) at (-1.6,-1);\n\t\t\t\\coordinate (D) at (3.5,0);\n\t\t\t\\coordinate (C) at ($(B)+(D)-(A)$);\n\t\t\t\\coordinate (S) at ($(A)+(-0.7,3)$);\n\t\t\t\\coordinate (M) at ($(A)!0.66!(S)$);\n\t\t\t\\coordinate (N) at ($(B)!0.66!(S)$);\t\t\t\n\t\t\t\\draw (S)--(B)--(C)--(D)--cycle;\n\t\t\t\\draw (S)--(B) (S)--(C);\n\t\t\t\\draw[dashed] (A)--(B) (A)--(D)--(M)--(C) (S)--(A);\n\t\t\t\\foreach \\p/\\r in {S/90,A/170,B/-90,C/-45,D/0,M/135}\n\t\t\t\\fill (\\p) circle (1.5pt) node[shift={(\\r:3mm)}]{$\\p$};\n\t\\end{tikzpicture}'),
        ('Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành tâm $O$. Gọi hai điểm $M, N$ lần lượt trên các cạnh $SB, SC$ sao cho $\\dfrac{SN}{SC}=\\dfrac{1}{2}$ và $\\dfrac{SM}{SB}=\\dfrac{2}{3}$. Gọi $P$ là giao điểm của $SD$ và $(AMN)$. Tính tỉ số $\\dfrac{SP}{SD}$ (kết quả làm tròn đến hàng phần trăm).\\\\', '0,67',
         'Trong mặt phẳng $(SAC)$, gọi $K=SO\\cap AN$.\\\\\nTrong mặt phẳng $(SBD)$, gọi $P=SD\\cap MK$. \\\\\nMà $MK\\subset (AMN)$ nên $P=SD\\cap (AMN)$. \\\\\nTam giác $SAC$ có $AN$ và $SO$ là hai đường trung tuyến nên $K$ là trọng tâm của tam giác $SAC$. Suy ra $\\dfrac{SK}{SO}=\\dfrac{2}{3}$. $\\quad \\quad (1)$\\\\\nMà $\\dfrac{SM}{SB}=\\dfrac{2}{3}$. $ \\quad \\quad (2)$ \\\\\nTừ $(1)$ và $(2)$, suy ra $ \\dfrac{SK}{SO}=\\dfrac{SM}{SB}$.\\\\\n\\noindent\nTheo định lí Ta-lét đảo trong tam giác $SBO$, ta có\n$KM \\parallel BO$.\\\\\nDo đó $\\dfrac{SP}{SD}=\\dfrac{SK}{SO}=\\dfrac{2}{3}\\approx 0{,}67$.',
         '\\begin{tikzpicture}[scale=1,>=stealth, font=\\footnotesize, line join=round, line cap=round]\n\t\t\t\t\\coordinate (B) at (0,0);\n\t\t\t\t\\coordinate (A) at (-1.6,-1);\n\t\t\t\t\\coordinate (C) at (3.5,0);\n\t\t\t\t\\coordinate (D) at ($(C)-(B)+(A)$);\n\t\t\t\t\\coordinate (S) at ($(A)+(1.2,4.5)$);\n\t\t\t\t\\coordinate (M) at ($(S)!0.67!(B)$);\n\t\t\t\t\\coordinate (N) at ($(S)!0.5!(C)$);\t\t\t\n\t\t\t\t\\draw(S)--(A)--(D)--(C)--(S)--(D);\n\t\t\t\t\n\t\t\t\t\\draw[dashed] (A)--(B)--(C) (S)--(B) (A)--(C) (B)--(D) (A)--(M)--(N)--cycle;\n\t\t\t\t\\coordinate (O) at  (intersection of A--C and B--D);\n\t\t\t\t\\coordinate (K) at  (intersection of S--O and A--N);\n\t\t\t\t\\coordinate (P) at  (intersection of M--K and S--D);\n\t\t\t\t\\draw[dashed] (S)--(O) (M)--(P);\n\t\t\t\t\\foreach \\p/\\r in {S/90,A/170,B/-90,C/-45,D/-30,M/135,N/100,O/-90,K/70,P/40}\n\t\t\t\t\\fill (\\p) circle (1.5pt) node[shift={(\\r:3mm)}]{$\\p$};\n\t\t\\end{tikzpicture}'),
        ('Cho tứ diện $ABCD$. Điểm $I$ và $J$ theo thứ tự là trung điểm của $AD$ và $AC$, $G$ là trọng tâm tam giác $BCD$. Giao tuyến của hai mặt phẳng $(GIJ)$ và $(BCD)$ cắt $BD$ tại $E$, cắt $BC$ tại $F$. Tính tỉ số $\\dfrac{EF}{IJ}$ (kết quả làm tròn đến hàng phần trăm).', '0,67',
         '$IJ$ là đường trung bình của $\\triangle ACD$ nên $IJ \\parallel CD$ và $IJ = \\dfrac{1}{2} CD.\\quad (1)$\\\\\nTa có $\\heva{&IJ \\parallel CD \\\\ &IJ \\subset(GIJ) \\\\ &CD \\subset(BCD) \\\\ &G \\in(IJG) \\cap(BCD)} \\Rightarrow \\heva{&G x=(GIJ) \\cap (BCD) \\\\ &Gx \\parallel IJ \\parallel CD.}$\\\\\nSuy ra giao tuyến $Gx \\equiv EF$.\\\\\nTứ giác $IJFE$ có $IJ \\parallel FE$ nên là hình thang.\\\\\nVì $G$ là trọng tâm $\\triangle BCD$ và $EF \\parallel CD$.\\\\\nNên $\\dfrac{EF}{CD} = \\dfrac{BE}{BD} = \\dfrac{BG}{BK} = \\dfrac{1}{3}. \\quad (2)$\\\\\nTừ $(1)$ và $(2)$, suy ra $\\dfrac{EF}{IJ} = \\dfrac{\\dfrac{2}{3}}{\\dfrac{1}{2}} = \\dfrac{2}{3}\\approx 0{,}67$.',
         '\\begin{tikzpicture}[scale=0.7, font=\\footnotesize,line join=round, line cap=round, >=stealth]\n\t\t\t\t\\path\n\t\t\t\t(0,0) coordinate (B)\n\t\t\t\t++(-45:3) coordinate (C)\n\t\t\t\t($(B)+(5,0)$) coordinate (D)\n\t\t\t\t($(B)+(1,4)$) coordinate (A)\n\t\t\t\t($(A)!0.5!(C)$) coordinate (J)\n\t\t\t\t($(A)!0.5!(D)$) coordinate (I)\n\t\t\t\t($(B)!2/3!(C)$) coordinate (F)\n\t\t\t\t($(B)!2/3!(D)$) coordinate (E)\n\t\t\t\t($(E)!0.5!(F)$) coordinate (G)\n\t\t\t\t($(C)!0.5!(D)$) coordinate (K)\n\t\t\t\t($(E)!1.5!(F)$) coordinate (X) node[above] {$x$}\n\t\t\t\t;\n\t\t\t\t\\foreach \\i in {B,C,D}{\\draw (A)--(\\i);}\n\t\t\t\t\\draw\n\t\t\t\t(B)--(C)--(D)\n\t\t\t\t(X)--(F)--(J)--(I)\n\t\t\t\t;\n\t\t\t\t\\draw[dashed,thin]\n\t\t\t\t(B)--(D)\n\t\t\t\t(F)--(E)--(I)\n\t\t\t\t(J)--(G)--(I)\n\t\t\t\t(B)--(K)\n\t\t\t\t;\n\t\t\t\t\\foreach \\i/\\g in {A/90,B/180,C/-90,D/0,I/30,J/-150,E/45,F/-90, G/-90, K/-30}\n\t\t\t\t\\fill[black] (\\i) circle(1pt)+(\\g:4mm)node[scale=1]{$\\i$};\n\t\t\t\\end{tikzpicture}'),
        ('\\immini{Cho tứ diện $ABCD$ có $N$, $P$ lần lượt là trung điểm của $BC$, $BD$. Điểm $M $ là điểm thay đổi trên cạnh $AC$. Mặt phẳng $(MNP)$ cắt $AD$ tại $Q$. Giả sử $AM=kAC $. Tìm $k$ để tứ giác $MNPQ$ là hình bình hành.}\n{}', '0,5',
         'Vì $NP$ là đường trung bình của tam giác $BCD$ nên $NP \\parallel CD $.\\\\\nTa có $M$ là điểm chung của $(MNP)$ và $(ACD)$.\\\\\nLại có $\\heva{&NP \\parallel CD\\\\& NP \\subset (MNP)\\\\& CD \\subset (ACD)}$\\\\\n$ \\Rightarrow (MNP) \\cap (ACD)=Mx \\parallel CD$.\\\\\nTrong mặt phẳng $(ACD)$, gọi $Q=Mx\\cap AD$ thì $Q=AD \\cap (MNP)$.\\\\\nSuy ra tứ giác $MNPQ$ có $MQ \\parallel  NP \\parallel CD$ nên tứ giác $MNPQ$ là hình thang.\\\\\nĐể tứ giác $MNPQ$ là hình bình hành thì $MQ=NP$ mà $NP=\\dfrac{1}{2}CD$ nên $ MQ=\\dfrac{1}{2}CD$.\\\\\nVậy $MQ$ là đường trung bình của $\\triangle ACD$, $M$ là trung điểm của $AC$ và $AM=\\dfrac{1}{2}AC$.',
         '\\begin{tikzpicture}[line cap=round,line join=round,scale=0.8]\n\t\t\t\\coordinate[label=left:$B$] (B) at (0,0);\n\t\t\t\\coordinate[label=right:$D$] (D) at (5.5,0);\n\t\t\t\\coordinate[label=below:$C$] (C) at (3,-2);\n\t\t\t\\coordinate[label=above:$A$] (A) at ($(B)+(0.5,4)$);\n\t\t\t\\coordinate[label=below:$N$] (N) at ($(B)!0.5!(C)$);\n\t\t\t\\coordinate[label=below:$P$] (P) at ($(B)!0.5!(D)$);\n\t\t\t\\coordinate[label=left:$M$] (M) at ($(A)!.3!(C)$);\n\t\t\t\n\t\t\t\\draw (A)--(B)--(C)--(D)--cycle (A)--(C) (N)--(M);\n\t\t\t\\draw[dashed] (B)--(D) (N)--(P)--(M);\n\t\t\t\\foreach \\diem in {A,B,C,P,D,M,N,P}\t\\fill (\\diem)circle(1.5pt);\n\t\\end{tikzpicture}'),
        ('\\immini[thm]{Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình vuông cạnh bằng $4$, $SB=SC=4$. Gọi $M$, $N$, $P$ lần lượt là trung điểm của $SA$, $AB$, $CD$. Gọi $Q$ là giao điểm của $(MNP)$ và $SD$. Tính diện tích của đa giác $MNPQ$. (Làm tròn kết quả đến hàng phần chục)}\n{\n}', '5,2',
         'Vì $M$ là điểm chung thứ nhất của $(SAD)$ và $(MNP)$.\\\\\nLại có $\\heva{&NP \\parallel AD \\parallel BC\\\\& NP\\subset (MNP)\\\\& AD\\subset (SAD)}$\\\\\n$\\Rightarrow(MNP)\\cap (SAD)=Mx\\parallel AD$.\\\\\nTrong $(SAD)$, gọi $Q=Mx\\cap SD$ thì $Q=SD\\cap (MNP)$.\\\\\nVì $Mx \\parallel AD$ nên $Q$ là trung điểm của $SD$ và $MQ=\\dfrac{1}{2}AD=2$.\\\\\nTứ giác $MNPQ$ có $MQ\\parallel NP$, $MQ=2$, $NP=4$, $MN=\\dfrac{1}{2}SB=2$, $QP=\\dfrac{1}{2}SC=2$.\\\\ Suy ra tứ giác $MNPQ$ là hình thang cân.\\\\\nKẻ $QH\\perp NP$, $H\\in NP$. Dễ thấy $PH=1 \\Rightarrow QH=\\sqrt{QP^2-PH^2}=\\sqrt{3}$.\\\\\nVậy diện tích hình thang cân $ MNPQ $ bằng $ \\dfrac{\\left(2+4\\right)\\cdot\\sqrt{3}}{2}=3\\sqrt{3}\\approx 5{,}2$.',
         '\\begin{tikzpicture}[=>stealth,line join=round,line cap=round, font=\\footnotesize, scale=.7]\n\t\t\t\\def\\a{6}\n\t\t\t\\def\\goc{230}\n\t\t\t\\def\\b{4}\n\t\t\t\\def\\h{5.5}\n\t\t\t\\path\n\t\t\t(0,0)coordinate (A)++(0:\\a)coordinate (B)++(\\goc:\\b)coordinate (C)++(180:\\a)coordinate(D)\n\t\t\t($(A)!.5!(C)$)coordinate (O)\n\t\t\t($(A)!.5!(B)$)coordinate (N)\n\t\t\t($(C)!.5!(D)$)coordinate (P)\n\t\t\t(O)++(100:\\h)coordinate (S)\t\t\n\t\t\t($(S)!.5!(A)$)coordinate (M)\n\t\t\t;\n\t\t\t\\draw (S)--(B)--(C)--(D)--cycle (S)--(C) ;\n\t\t\t\\draw[dashed] (S)--(A)--(C) (B)--(A)--(D)--(B) (M)--(N)--(P)--(M)\n\t\t\t;\n\t\t\t\\foreach \\x/\\g in{A/160,B/0,C/-90,S/90,N/-90,D/-90,M/10,P/-90}\n\t\t\t\\fill[black](\\x)circle(1pt) ($(\\x)+(\\g:3.5mm)$)node{$\\x$}\n\t\t\t;\n\t\t\\end{tikzpicture}'),
        ('Cho hình chóp $S.ABCD$ có đáy là hình bình hành, cạnh $AB=6$ cm, $AC$ và $BD$ cắt nhau tại $O$. Gọi $I$ là trung điểm của $SO$. Mặt phẳng $(ICD)$ cắt $SA$, $SB$ lần lượt tại $M$, $N$. Độ dài $MN$ là', '2',
         'Ta có $\\heva{&I \\in (ICD)\\\\&I \\in SO \\subset (SAC)\\\\&C \\in (ICD)\\\\&C \\in (SAC)} \\Rightarrow IC$ là giao tuyến của $(ICD)$ và $(SAC)$.\\\\\nMặt khác điểm $M$ là giao điểm của $SA$ và $(ICD)$, mà $SA \\subset (SAC)$ nên $M$ nằm trên giao tuyến của $(ICD)$ và $(SAC)$.\\\\\nSuy ra $M$, $I$, $C$ thẳng hàng.\nTương tự, ta cũng chứng minh được $N$, $I$, $D$ thẳng hàng.\\\\\nÁp dụng Định lý Menelaus trong $\\triangle SAO$\\\\\n$$\\dfrac{CA}{CO}\\cdot \\dfrac{IO}{IS} \\cdot \\dfrac{MS}{MA} = 1\\Rightarrow 2\\cdot 1\\cdot \\dfrac{MS}{MA} = 1\\Rightarrow \\dfrac{MS}{MA} = \\dfrac{1}{2}\\Rightarrow \\dfrac{SM}{SA} = \\dfrac{1}{3}.$$\nTa thấy $AB$, $CD$, $MN$ lần lượt là giao tuyến của ba mặt phẳng $(SAB)$, $(SCD)$ và $(ICD)$.\\\\\nTheo định lý về giao tuyến của ba mặt phẳng và $AB \\parallel CD$ nên $MN \\parallel AB \\parallel CD$.\\\\\nÁp dụng Định lý Thales trong $\\triangle SAB$\n$$\\dfrac{MN}{AB} = \\dfrac{SM}{SA} = \\dfrac{1}{3}\\Rightarrow MN = \\dfrac{1}{3}\\cdot AB = \\dfrac{1}{3}\\cdot 6 = 2.$$',
         '\\begin{tikzpicture}[scale=0.5, font=\\footnotesize,line join=round, line cap=round, >=stealth]\n\t\t\t\\path \n\t\t\t(0,0) coordinate (A)\n\t\t\t++(-140:3) coordinate (B)\n\t\t\t++(0:8) coordinate (C)\n\t\t\t($(A)+(C)-(B)$) coordinate (D)\n\t\t\t($(A)+(1,6)$) coordinate (S)\n\t\t\t($(A)!0.5!(C)$) coordinate (O)\n\t\t\t($(S)!0.5!(O)$) coordinate (I)\n\t\t\t;\n\t\t\t\\foreach \\i in{B,C,D}{\\draw (S)--(\\i);};\n\t\t\t\\draw (B)--(C)--(D);\n\t\t\t\\draw[dashed] (O)--(S)--(A)--(B)--(D)--(A)--(C) (D)--(I)--(C);\n\t\t\t\\foreach \\i/\\g in {A/-90,B/-90,C/-90,D/-90,S/90,O/-90,I/30}\n\t\t\t\\fill[black] (\\i) circle(1pt)+(\\g:4mm)node[scale=1]{$\\i$};\n\t\t\\end{tikzpicture}'),
        ('Cho tứ diện $ABCD$. Gọi $G_1, G_2, G_3$ lần lượt là trọng tâm của các tam giác $ABC$, $ACD$ và $ADB$. Diện tích tam giác $BCD$ bằng $k$ lần diện tích thiết diện tạo bởi mặt phẳng $(G_1G_2G_3)$ với tứ diện $ABCD$. Tính giá trị của $k$.', '2,25',
         "Gọi $M$, $N$, $P$ lần lượt là trung điểm của các cạnh $BC$, $CD$, $BD$.\\\\\nTa có $\\dfrac{AG_1}{AM}=\\dfrac{AG_2}{AN}=\\dfrac{AG_3}{AP}=\\dfrac{2}{3}\\Rightarrow \\heva{&G_1G_2\\parallel MN\\\\&G_2G_3\\parallel NP}\\Rightarrow (G_1G_2G_3)\\parallel (BCD)$.\\\\\nQua $G_1$ kẻ $B'C'\\parallel BC$ ($B'\\in AB$, $C'\\in AC$).\\\\\nQua $G_2$ kẻ $C'D'\\parallel CD$ ($D'\\in AD$).\\\\\nKhi đó thiết diện của hình chóp cắt bởi mặt phẳng $(G_1G_2G_3)$ là $\\triangle B'C'D'$.\\\\\nTa có $\\dfrac{B'C'}{BC}=\\dfrac{AG_1}{AM}=\\dfrac{2}{3}\\Rightarrow \\triangle B'C'D'\\backsim \\triangle BCD$ theo tỉ số $\\dfrac{2}{3}$.\\\\\nDo đó $\\dfrac{S_{\\triangle BCD}}{S_{\\triangle B'C'D'}}=\\left(\\dfrac{3}{2}\\right)^2=\\dfrac{9}{4}=2{,25}$.",
         "\\begin{tikzpicture}[scale=1,line join=round,font=\\footnotesize,line cap=round,thick]\n\t\t\\coordinate (A) at (0.5,5);\n\t\t\\coordinate (B) at (-2,0);\n\t\t\\coordinate (C) at (2,-2);\n\t\t\\coordinate (D) at (4,0);\n\\path ($(B)!0.5!(C)$) coordinate (M);\n\\path ($(C)!0.5!(D)$) coordinate (N);\n\\path ($(B)!0.5!(D)$) coordinate (P);\n\\path ($(A)!2/3!(M)$) coordinate (G_1);\n\\path ($(A)!2/3!(N)$) coordinate (G_2);\n\\path ($(A)!2/3!(P)$) coordinate (G_3);\n\\path ($(A)!2/3!(B)$) coordinate (B');\n\\path ($(A)!2/3!(C)$) coordinate (C');\n\\path ($(A)!2/3!(D)$) coordinate (D');\n\t\t\\draw(A)--(B) (A)--(C) (A)--(D) (C)--(D) (B)--(C)(A)--(M)(A)--(N) (B')--(C')--(D');\n\t\t\\draw[dashed,thin](B)--(D)(A)--(P) (G_1)--(G_2)--(G_3)--cycle (M)--(N)--(P)--cycle (B')--(D');\n\t\t\\foreach \\i/\\g in {A/90,B/180,C/-90,D/0,M/210,N/-45,P/-90,G_1/180,G_2/-15,G_3/140,B'/180,C'/-20,D'/45}{\\draw[fill=black](\\i) circle (1.5pt) ($(\\i)+(\\g:3mm)$) node[scale=1]{$\\i$};}\n\t\\end{tikzpicture}"),
        ('Cho tứ diện $ABCD$ có $M$ và $N$ lần lượt là trung điểm $AB$ và $BC$. $P$ là điểm thuộc cạnh $CD$ sao cho $PD=2PC$. Gọi $Q$ là giao điểm của đường thẳng $AD$ và mặt phẳng $\\left( MNP\\right) $. Tỉ số $\\dfrac {AQ}{AD}$ bằng', '0,33',
         'Ta có $ M, N$ lần lượt là trung điểm $AB, BC$ nên $MN$ là đường trung bình tam giác $ABC$. Do đó $MN\\parallel AC$.\\\\\nTa có \\mbox{$\\heva{&MN\\parallel AC\\\\&AC\\subset \\left( ACD\\right)\\\\&MN \\not\\subset \\left( ACD\\right)  }\\Rightarrow MN \\parallel\\left( ACD\\right) $} .\n$\\heva{&AC\\parallel MN\\\\&AC\\subset \\left( ACD\\right) \\\\&MN\\subset\\left( MNP\\right) \\\\& P \\in \\left( ACD\\right) \\cap \\left( MNP\\right) }\\Rightarrow \\left( ACD\\right) \\cap\\left( MNP\\right) =Px\\parallel AC\\parallel MN$.\\\\\nGọi $Q=Px \\cap AD\\Rightarrow Q=AD\\cap \\left( MNP\\right) $.\\\\\nTrong tam giác $ACD$ có $PQ\\parallel AC$. Nên $\\dfrac{AQ}{AD}=\\dfrac{CP}{CD}=\\dfrac{1}{3}$.',
         '\\begin{tikzpicture}[scale=0.8,font=\\footnotesize, line join=round, line cap=round, >=stealth]\n\t\t\t\t\t\\coordinate (B) at (-4,0);\\draw[fill=black] (B) circle(1pt);\n\t\t\t\t\t\\coordinate (D) at (3,0);\\draw[fill=black] (D) circle(1pt);\n\t\t\t\t\t\\coordinate (C) at (0,-2);\\draw[fill=black] (C) circle(1pt);\n\t\t\t\t\t\\coordinate (A) at (0.5,6);\\draw[fill=black] (A) circle(1pt);\n\t\t\t\t\t\\coordinate (M) at (-1.75,3);\\draw[fill=black] (M) circle(1pt);\n\t\t\t\t\t\\coordinate (N) at (-2,-1);\\draw[fill=black] (N) circle(1pt);\n\t\t\t\t\t\\coordinate (P) at (1.08,-1.28);\\draw[fill=black] (P) circle(1pt);\n\t\t\t\t\t\\coordinate (Q) at (1.36,3.95);\\draw[fill=black] (Q) circle(1pt);\n\t\t\t\t\t\\draw (B) node[left]{$B$}--(C)node[below]{$C$}--(D)node[right]{$D$}--(A)node[above]{$A$}--(C);\n\t\t\t\t\t\\draw (B)--(A);\n\t\t\t\t\t\\draw[dashed] (B)--(D);\n\t\t\t\t\t\\draw (M)node[left]{$M$}--(N)node[below]{$N$};\n\t\t\t\t\t\\draw[dashed] (N)--(P)node[right]{$P$};\n\t\t\t\t\t\\draw[dashed] (M)--(Q)node[right]{$Q$};\n\t\t\t\t\t\\draw (P)--(Q);\n\t\t\t\\end{tikzpicture}'),
    ]
    cau = ""
    for i in _chon_chi_muc(len(MAU), socau):
        hoi, dap, giai, hinh = MAU[i]
        cau += MC_SA_answer_const(hoi, dap, _cd_nhieu_so(dap), giai, hinh or 0, 0, 2)
    return cau


def L11_C4_B10_VD054_MC_A_02(socau, dang=1):
    """Trắc nghiệm - 2 câu từ ngân hàng cố định (CD001, CD002)."""
    MAU = [
        ('Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình thang, đáy lớn $AB$ gấp đôi đáy nhỏ $CD$, $E$ là trung điểm của đoạn $AB$. Hình vẽ nào sau đây đúng quy tắc?', '\\begin{tikzpicture}[line join = round, line cap = round,font=\\footnotesize,>=stealth,scale=1]\n\t\t\t\\coordinate (B) at (-1,1);\n\t\t\t\\coordinate (A) at (3,1);\n\t\t\t\\coordinate (C) at (0,0);\n\t\t\t\\coordinate (D) at (2,0);\n\t\t\t\\coordinate (S) at (-1,4);\n\t\t\t\\coordinate (E) at ($(A)!0.5!(B)$);\n\t\t\t\\draw (B)--(C)--(D)--(A) (C)--(S)--(B) (A)--(S)--(D);\n\t\t\t\\draw[dashed,thin](B)--(A) ;\n\t\t\t\\foreach \\i/\\g in {A/0,B/180,C/-90,D/-90,S/90,E/-90}{\\draw[fill=black](\\i) circle (1pt) ($(\\i)+(\\g:3mm)$) node[scale=1]{$\\i$};}\n\t\\end{tikzpicture}', ['\\begin{tikzpicture}[line join = round, line cap = round,font=\\footnotesize,>=stealth,scale=1]\n\t\t\t\\coordinate (B) at (-1,1);\n\t\t\t\\coordinate (A) at (3,2);\n\t\t\t\\coordinate (C) at (0,0);\n\t\t\t\\coordinate (D) at (2,0);\n\t\t\t\\coordinate (S) at (-1,4);\n\t\t\t\\coordinate (E) at ($(A)!0.5!(B)$);\n\t\t\t\\draw (B)--(C)--(D)--(A) (C)--(S)--(B) (A)--(S)--(D);\n\t\t\t\\draw[dashed,thin](B)--(A) ;\n\t\t\t\\foreach \\i/\\g in {A/0,B/180,C/-90,D/-90,S/90,E/90}{\\draw[fill=black](\\i) circle (1pt) ($(\\i)+(\\g:3mm)$) node[scale=1]{$\\i$};}\n\t\\end{tikzpicture}', '\\begin{tikzpicture}[line join = round, line cap = round,font=\\footnotesize,>=stealth,scale=1]\n\t\t\t\\coordinate (B) at (-1,1);\n\t\t\t\\coordinate (A) at (3,1);\n\t\t\t\\coordinate (C) at (0,0);\n\t\t\t\\coordinate (D) at (2,0);\n\t\t\t\\coordinate (S) at (-1,4);\n\t\t\t\\coordinate (E) at ($(A)!0.5!(B)$);\n\t\t\t\\draw (A)--(B)--(C)--(D)--(A) (C)--(S)--(B) (A)--(S)--(D);\n\t\t\t\\foreach \\i/\\g in {A/0,B/180,C/-90,D/-90,S/90,E/90}{\\draw[fill=black](\\i) circle (1pt) ($(\\i)+(\\g:3mm)$) node[scale=1]{$\\i$};}\n\t\\end{tikzpicture}', '\\begin{tikzpicture}[line join = round, line cap = round,font=\\footnotesize,>=stealth,scale=1]\n\t\t\t\\coordinate (B) at (-1,1);\n\t\t\t\\coordinate (A) at (3,1);\n\t\t\t\\coordinate (C) at (0,0);\n\t\t\t\\coordinate (D) at (2,0);\n\t\t\t\\coordinate (S) at (-1,4);\n\t\t\t\\coordinate (E) at ($(B)!0.7!(A)$);\n\t\t\t\\draw (B)--(C)--(D)--(A) (C)--(S)--(B) (A)--(S)--(D);\n\t\t\t\\draw[dashed,thin](B)--(A) ;\n\t\t\t\\foreach \\i/\\g in {A/0,B/180,C/-90,D/-90,S/90,E/90}{\\draw[fill=black](\\i) circle (1pt) ($(\\i)+(\\g:3mm)$) node[scale=1]{$\\i$};}\n\t\\end{tikzpicture}'],
         'Hình vẽ đúng qui tắc là hình vẽ sau:',
         '\\begin{tikzpicture}[line join = round, line cap = round,font=\\footnotesize,>=stealth,scale=1]\n\t\t\t\\coordinate (B) at (-1,1);\n\t\t\t\\coordinate (A) at (3,1);\n\t\t\t\\coordinate (C) at (0,0);\n\t\t\t\\coordinate (D) at (2,0);\n\t\t\t\\coordinate (S) at (-1,4);\n\t\t\t\\coordinate (E) at ($(A)!0.5!(B)$);\n\t\t\t\\draw (B)--(C)--(D)--(A) (C)--(S)--(B) (A)--(S)--(D);\n\t\t\t\\draw[dashed,thin](B)--(A) ;\n\t\t\t\\foreach \\i/\\g in {A/0,B/180,C/-90,D/-90,S/90,E/-90}{\\draw[fill=black](\\i) circle (1pt) ($(\\i)+(\\g:3mm)$) node[scale=1]{$\\i$};}\n\t\t\\end{tikzpicture}'),
        ('Một tấm bảng nghiêng so với mặt đất được chiếu lên bức tường thẳng đứng bằng ánh sáng chiếu xiên từ một nguồn sáng xa. Hình ảnh của tấm bảng trên bức tường sẽ là', 'Một hình chữ nhật', ['Một đường thẳng', 'Một hình tam giác', 'Một hình tròn'],
         '\\begin{itemize}\n\\item Khi ánh sáng chiếu xiên từ một nguồn sáng xa, các tia chiếu song song sẽ chiếu hình ảnh của tấm bảng nghiêng lên bức tường thẳng đứng.\n\\item Tấm bảng nghiêng có hình chữ nhật, khi chiếu song song lên bức tường, hình ảnh của nó vẫn giữ nguyên dạng là hình chữ nhật, nhưng có thể bị biến dạng theo góc chiếu.\n\\item Tuy nhiên, do tính chất của phép chiếu song song, các cạnh của hình chữ nhật sẽ vẫn song song và duy trì hình dạng cơ bản của nó.\n\\end{itemize}\nVậy hình ảnh của tấm bảng trên bức tường sẽ là \\lq\\lq Một hình chữ nhật\\rq\\rq.',
         ''),
    ]
    cauTN = ""
    for i in _chon_chi_muc(len(MAU), socau):
        hoi, dung, nhieu, giai, hinh = MAU[i]
        cauTN += MC_SA_answer_text(hoi, dung, list(nhieu), giai, hinh or 0, 0, dang)
    return cauTN


def L11_C4_B11_NB055_MC_A_02(socau, dang=1):
    """Trắc nghiệm - 3 câu từ ngân hàng cố định (CD001, CD002, CD003)."""
    MAU = [
        ('Cho hai đường thẳng phân biệt không có điểm chung cùng nằm trong một mặt phẳng thì hai đường thẳng đó', 'song song', ['trùng nhau', 'chéo nhau', 'cắt nhau'],
         'Hai đường thẳng phân biệt không có điểm chung cùng nằm trong một mặt phẳng thì hai đường thẳng đó song song.',
         ''),
        ('Cho các mệnh đề sau đây, mệnh đề nào đúng?', 'Trong không gian hai đường thẳng phân biệt cùng nằm trong một mặt phẳng thì không chéo nhau', ['Trong không gian hai đường thẳng phân biệt không chéo nhau thì cắt nhau', 'Trong không gian hai đường thẳng phân biệt không song song thì chéo nhau', 'Trong không gian hai đường thẳng phân biệt không có điểm chung thì chéo nhau'],
         'Mệnh đề đúng là: \\lq\\lq Trong không gian hai đường thẳng phân biệt cùng nằm trong một mặt phẳng thì không chéo nhau\\rq\\rq.',
         ''),
        ('Chọn khẳng định đúng trong các khẳng định sau.', 'Trong không gian, hai đường thẳng song song là hai đường thẳng cùng nằm trong một mặt phẳng và không có điểm chung', ['Trong không gian, hai đường thẳng cắt nhau là hai đường thẳng không có điểm chung', 'Trong không gian, hai đường thẳng không có điểm chung là hai đường thẳng song song', 'Trong không gian, hai đường thẳng không có điểm chung là hai đường thẳng chéo nhau'],
         'Trong không gian,\n\\begin{enumerate}[\\faCheckSquareO]\n\\item Hai đường thẳng cắt nhau là hai đường thẳng có một điểm chung duy nhất.\n\\item Hai đường thẳng song song là hai đường thẳng cùng nằm trong một mặt phẳng và không có điểm chung\n\\item Hai đường thẳng chéo nhau là hai đường thẳng không cùng nằm trên một mặt phẳng. Suy ra hai đường thẳng chéo nhau không có điểm chung.\n\\end{enumerate}\nVậy trong không gian, hai đường thẳng không có điểm chung có thể là hai đường thẳng song song hoặc hai đường thẳng chéo nhau.',
         ''),
    ]
    cauTN = ""
    for i in _chon_chi_muc(len(MAU), socau):
        hoi, dung, nhieu, giai, hinh = MAU[i]
        cauTN += MC_SA_answer_text(hoi, dung, list(nhieu), giai, hinh or 0, 0, dang)
    return cauTN


def L11_C4_B11_TH056_MC_A_02(socau, dang=1):
    """Trắc nghiệm - 1 câu từ ngân hàng cố định (CD001)."""
    MAU = [
        ('Trong không gian, cho hai đường thẳng $a$, $b$ và mặt phẳng $\\left( P \\right)$. Mệnh đề nào đúng?', 'Nếu $b$ chứa hai điểm phân biệt thuộc $\\left( P \\right)$ thì $b$ nằm trong $\\left( P \\right)$', ['Nếu $a$ nằm trong $\\left( P \\right)$ và $a$ cắt $b$ thì $b$ nằm trong $\\left( P \\right)$', 'Nếu $a$ chỉ chứa một điểm chung với $\\left( P \\right)$ thì $a$ nằm trong $\\left( P \\right)$', 'Nếu $a$ và $b$ cùng nằm trong $\\left( P \\right)$ thì $a$ cắt $b$'],
         '',
         ''),
    ]
    cauTN = ""
    for i in _chon_chi_muc(len(MAU), socau):
        hoi, dung, nhieu, giai, hinh = MAU[i]
        cauTN += MC_SA_answer_text(hoi, dung, list(nhieu), giai, hinh or 0, 0, dang)
    return cauTN


def L11_C4_B11_VD057_MC_A_02(socau, dang=1):
    """Trắc nghiệm - 15 câu từ ngân hàng cố định (CD001, CD002, CD003, CD004, CD005, CD006, CD007, CD008, CD009, CD010, CD011, CD012, CD013, CD014, CD015)."""
    MAU = [
        ('Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành. Gọi $I$, $J$, $E$, $F$ lần lượt là trung điểm $SA$, $SB$, $SC$, $SD$. Trong các đường thẳng sau, đường thẳng nào \\textbf{không} song song với $IJ?$', '$AD$', ['$DC$', '$EF$', '$AB$'],
         'Ta có $IJ$ là đường trung bình $\\triangle SAB$.\\\\\nSuy ra $IJ\\parallel AB$ mà $AB\\parallel CD\\Rightarrow IJ\\parallel CD$.\\\\\nTa lại có $EF$ là đường trung bình $\\triangle SCD$. \\\\\nSuy ra $EF\\parallel CD\\Rightarrow IJ\\parallel EF$.\\\\\nVì $AD \\parallel IF$ nên $AD$ không song song với $IJ$.',
         '\\begin{tikzpicture}[line join=round,line cap=round,>=stealth,scale=0.6,font=\\footnotesize]\n\t\t\t\t\\foreach \\x/\\y/\\n in {0/0/A,-2.5/-2/B,6/0/D} \\coordinate (\\n) at (\\x,\\y);\n\t\t\t\t\\coordinate (C) at ($(B)+(D)-(A)$);\n\t\t\t\t\\coordinate (S) at ($(A)+(0,4)$);\n\t\t\t\t\\coordinate (I) at ($(S)!0.5!(A)$);\n\t\t\t\t\\coordinate (J) at ($(S)!0.5!(B)$);\n\t\t\t\t\\coordinate (E) at ($(S)!0.5!(C)$);\n\t\t\t\t\\coordinate (F) at ($(S)!0.5!(D)$);\n\t\t\t\t\\draw (S)--(B)--(C)--(D)--(S)--(C) (F)--(E)--(J);\n\t\t\t\t\\draw[dashed] (S)--(A)--(D) (A)--(B) (J)--(I)--(F); \n\t\t\t\t\\foreach \\t/\\g in {A/150,B/-150,C/-30,D/30,S/90,I/150,J/180,E/0,F/30}{\n\t\t\t\t\t\\draw[fill=black] (\\t) circle (1pt) node[shift={(\\g:7pt)}]{$ \\t $};\n\t\t\t\t} \n\t\t\\end{tikzpicture}'),
        ('Cho tứ diện $ABCD$. Gọi $I$, $J$ lần lượt là trọng tâm các tam giác $ABC$ và $ABD$. Chọn khẳng định đúng trong các khẳng định sau.', '$IJ$ song song với $CD$', ['$IJ$ song song với $AB$', '$IJ$ chéo $CD$', '$IJ$ cắt $AB$'],
         'Gọi $M$, $N$ lần lượt là trung điểm của $BC$, $BD$.\\\\\nTa có $MN\\parallel CD$.\\\\\nXét $\\triangle AMN$ có $\\dfrac{AI}{AM}=\\dfrac{AJ}{AN}=\\dfrac{2}{3}\\Rightarrow IJ\\parallel MN$.\\\\\nSuy ra $IJ\\parallel CD$.',
         '\\begin{tikzpicture}[line join=round,line cap=round,>=stealth,scale=0.6,font=\\footnotesize]\n\t\t\t\t\\foreach \\x/\\y/\\n in {0/0/B,2/-2/C,6/0/D} \\coordinate (\\n) at (\\x,\\y);\n\t\t\t\t\\coordinate (A) at ($(B)+(2,4)$);\n\t\t\t\t\\coordinate (M) at ($(B)!0.5!(C)$);\n\t\t\t\t\\coordinate (N) at ($(B)!0.5!(D)$);\n\t\t\t\t\\coordinate (I) at ($(A)!2/3!(M)$);\n\t\t\t\t\\coordinate (J) at ($(A)!2/3!(N)$);\n\t\t\t\t\\draw (A)--(B)--(C)--(D)--(A)--(C) (A)--(M);\n\t\t\t\t\\draw[dashed] (B)--(D) (M)--(N)--(A) (I)--(J); \n\t\t\t\t\\foreach \\t/\\g in {A/90,B/180,C/-90,D/0,I/180,J/0,M/-150,N/45}{\n\t\t\t\t\t\\draw[fill=black] (\\t) circle (1pt) node[shift={(\\g:8pt)}]{$ \\t $};\n\t\t\t\t} \n\t\t\\end{tikzpicture}'),
        ('Cho hình chóp $S.ABCD$. Gọi $G$, $E$ lần lượt là trọng tâm các tam giác $SAD$ và $SCD$. Lấy $M$, $N$ lần lượt là trung điểm $AB$, $BC$. Khi đó ta có', '$GE$ và $MN$ song song với nhau', ['$GE$ và $MN$ trùng nhau', '$GE$ và $MN$ chéo nhau', '$GE$ cắt $BC$'],
         'Gọi $I$ là trung điểm của $SD$. Xét tam giác $IAC$ có $$\\dfrac{IG}{IA}=\\dfrac{IE}{IC}=\\dfrac{1}{3}.$$\nTheo định lí đảo của định lí Thalet, ta có $GE\\parallel AC$\\quad (1).\\\\\nMặt khác, ta có $MN$ là đường trung bình của $\\triangle ABC$ nên suy ra $MN\\parallel AC$\\quad (2).\\\\\nTừ (1) và (2) ta có $MN\\parallel GE$',
         '\\begin{tikzpicture}[line join=round,line cap=round,>=stealth,scale=0.65,font=\\footnotesize]\n\t\t\t\t\\tikzset{every node/.style={outer sep=-0.5mm}}\n\t\t\t\t\\foreach \\x/\\y/\\n in {0/0/A,1.5/-2/B,6/0/D,5/-1.5/C} \\coordinate (\\n) at (\\x,\\y);\n\t\t\t\t\\coordinate (O) at (intersection of A--C and B--D);\n\t\t\t\t\\coordinate (S) at ($(A)+(3,4)$);\n\t\t\t\t\\coordinate (M) at ($(A)!0.5!(B)$);\n\t\t\t\t\\coordinate (N) at ($(C)!0.5!(B)$);\n\t\t\t\t\\coordinate (H) at ($(A)!0.5!(D)$);\n\t\t\t\t\\coordinate (G) at ($(S)!2/3!(H)$);\n\t\t\t\t\\coordinate (K) at ($(C)!0.5!(D)$);\n\t\t\t\t\\coordinate (E) at ($(S)!2/3!(K)$);\n\t\t\t\t\\coordinate (I) at ($(S)!1/2!(D)$);\n\t\t\t\t\\draw[thin,dashed] (A)--(D) (S)--(H) (I)--(A) (G)--(E) (A)--(C) (M)--(N);\n\t\t\t\t\\draw (B)--(A)--(S)--(B)--(C)--(D)--(S)--(C) (S)--(K) (I)--(C); \n\t\t\t\t\\foreach \\n/\\l in {A/above left,B/below left,C/below right,D/above right,S/above,M/below left,N/below,G/above left,E/right,I/above right} \\fill (\\n) node[\\l]{$\\n$} circle (1.5pt);\n\t\t\t\t\\foreach \\x/\\y in {A/D,C/D} \\fill ($(\\x)!1/2!(\\y)$) circle (1.5pt);\n\t\t\t\t\\end{tikzpicture}'),
        ('Cho hình chóp tứ giác $S.ABCD$. Gọi $G_1$, $G_2$ lần lượt là trọng tâm các tam giác $SAC$ và $ACD$. Khi đó $G_1G_2$ song song với đường thẳng', '$SD$', ['$AC$', '$AD$', '$BC$'],
         'Gọi $E$ là trung điểm của $AC$. \\\\\nTrong $\\triangle SED$, ta có $$\\dfrac{EG_1}{ES}=\\dfrac{EG_2}{ED}=\\dfrac{1}{3}.$$\nSuy ra $G_1G_2\\parallel SD$.',
         '\\begin{tikzpicture}[line join=round,line cap=round,>=stealth,scale=0.7,font=\\footnotesize]\n\t\t\t\\foreach \\x/\\y/\\n in {0/0/A,1/-2.5/D,4.5/-2/C,6/0/B} \\coordinate (\\n) at (\\x,\\y);\n\t\t\t\\coordinate (S) at ($(A)+(2,4)$);\n\t\t\t\\coordinate (E) at ($(C)!0.5!(A)$);\n\t\t\t\\coordinate (G_1) at ($(S)!2/3!(E)$);\n\t\t\t\\coordinate (G_2) at ($(D)!2/3!(E)$);\n\t\t\t\\draw (S)--(A)--(D)--(C)--(B)--(S)--(C) (S)--(D);\n\t\t\t\\draw[dashed] (C)--(A)--(B) (S)--(E)--(D) (G_1)--(G_2); \n\t\t\t\\foreach \\t/\\g in {A/180,B/0,C/-30,D/-150,S/90,E/30,G_1/0,G_2/-45}{\n\t\t\t\t\\draw[fill=black] (\\t) circle (1pt) node[shift={(\\g:8pt)}]{$ \\t $};\n\t\t\t} \n\t\t\t\\end{tikzpicture}'),
        ('Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành và $M$ là trung điểm cạnh $SC$. Khi đó thiết diện của hình chóp khi cắt bởi mặt phẳng $\\left(MAB\\right)$ là', 'một hình thang', ['một tam giác', 'một hình bình hành', 'một hình ngũ giác'],
         'Ta có $\\heva{&\\left(ABCD\\right)\\cap\\left(SCD\\right)=CD\\\\\n&\\left(ABCD\\right)\\cap\\left(MAB\\right)=AB\\\\\n&\\left(MAB\\right)\\cap\\left(SCD\\right)=d\\\\\n&AB\\parallel CD}$\\\\\nnên $AB$, $CD$, $d$ đôi một song song.\\\\\nMặt khác $M$ là điểm chung của $\\left(MAB\\right)$; $\\left(SCD\\right)$.\\\\\nSuy ra $d$ đi qua $M$ và song song với $CD$, cắt $SD$ tại $N$.\\\\\nKhi đó thiết diện của hình chóp khi cắt bởi mặt phẳng $\\left(MAB\\right)$ là một hình thang.',
         '\\begin{tikzpicture}[line join=round,line cap=round,>=stealth,scale=0.6,font=\\footnotesize]\n\t\t\t\t\\foreach \\x/\\y/\\n in {0/0/A,-1.5/-1.5/D,6/0/B} \\coordinate (\\n) at (\\x,\\y);\n\t\t\t\t\\coordinate (C) at ($(B)+(D)-(A)$);\n\t\t\t\t\\coordinate (S) at ($(A)+(1,4.5)$);\n\t\t\t\t\\coordinate (M) at ($(S)!0.5!(C)$);\n\t\t\t\t\\coordinate (N) at ($(S)!0.5!(D)$);\n\t\t\t\t\\draw (S)--(B)--(C)--(D)--(S)--(C) (B)--(M)--(N);\n\t\t\t\t\\draw[dashed] (S)--(A)--(D) (A)--(B) (M)--(A)--(N); \n\t\t\t\t\\foreach \\t/\\g in {A/170,D/-150,C/-30,B/30,S/90,M/60,N/180}{\n\t\t\t\t\t\\draw[fill=black] (\\t) circle (1pt) node[shift={(\\g:7pt)}]{$ \\t $};\n\t\t\t\t} \n\t\t\\end{tikzpicture}'),
        ('Cho tứ diện $ABCD$. $M$ là một điểm bất kỳ nằm trên đoạn $AC$ (khác $A$, $C$). Mặt phẳng $(P)$ qua $M$ và song song với các đường thẳng $AB$, $CD$. Thiết diện của $(P)$ với tứ diện đã cho là hình gì?', 'Hình bình hành', ['Hình chữ nhật', 'Hình thang', 'Hình vuông'],
         'Trong mp$\\left(ABC\\right)$, qua $M$ kẻ đường thẳng song song với $AB$, cắt $BC$ tại $N$.\\\\\nTrong mp$\\left(ACD\\right)$, qua $M$ kẻ đường thẳng song song với $CD$, cắt $AD$ tại $Q$.\\\\\nTrong mp$\\left(BCD\\right)$, qua $M$ kẻ đường thẳng song song với $CD$, cắt $BD$ tại $P$.\\\\\nSuy ra thiết diện của $(P)$ với tứ diện là tứ giác $MNPQ$.\\\\\nMặt khác $\\heva{\n&MQ\\parallel NP&\\left(\\parallel CD\\right)\\\\\n&MN\\parallel PQ&\\left(\\parallel AB\\right)} $\\\\\n$\\Rightarrow MNPQ$ là hình bình hành.',
         '\\begin{tikzpicture}[line join=round,line cap=round,>=stealth,scale=0.6,font=\\footnotesize]\n\t\t\t\t\\foreach \\x/\\y/\\n in {0/0/B,1.5/-2/C,6/0/D} \\coordinate (\\n) at (\\x,\\y);\n\t\t\t\t\\coordinate (A) at ($(B)+(2,4)$);\n\t\t\t\t\\coordinate (M) at ($(A)!1/3!(C)$);\n\t\t\t\t\\coordinate (N) at ($(B)!1/3!(C)$);\n\t\t\t\t\\coordinate (Q) at ($(A)!1/3!(D)$);\n\t\t\t\t\\coordinate (P) at ($(B)!1/3!(D)$);\n\t\t\t\t\\draw (A)--(B)--(C)--(D)--(A)--(C) (N)--(M)--(Q);\n\t\t\t\t\\draw[dashed] (B)--(D) (N)--(P)--(Q); \n\t\t\t\t\\foreach \\t/\\g in {A/90,B/180,C/-90,D/0,P/-90,Q/45,M/180,N/-145}{\n\t\t\t\t\t\\draw[fill=black] (\\t) circle (1pt) node[shift={(\\g:8pt)}]{$ \\t $};\n\t\t\t\t} \n\t\t\\end{tikzpicture}'),
        ('Cho tứ diện $ABCD$. Gọi $M$, $N$ lần lượt là trung điểm của $AB$ và $AC$. $E$ là điểm trên cạnh $CD$ và $ED=3EC$. Thiết diện tạo bởi mặt phẳng $\\left(MNE\\right)$ và tứ diện $ABCD$ là', 'Hình thang $MNEF$ với $F$ là điểm trên cạnh $BD$ mà $EF\\parallel BC$', ['Tam giác $MNE$', 'Tứ giác $MNEF$ với $F$ là điểm bất kì trên cạnh $BD$', 'Hình bình hành $MNEF$ với $F$ là điểm trên cạnh $BD$ mà $EF\\parallel BC$'],
         'Xét hai mặt phẳng $\\left(MNE\\right)$ và $\\left(BCD\\right)$, có\n$$\\heva{&E\\in\\left(MNE\\right)\\cap\\left(BCD\\right)\\\\\n&MN\\parallel BC \\text{ ($MN$ là đường trung bình của $\\triangle ABC$)}\\\\ &MN\\subset\\left(MNE\\right),\\,BC\\subset\\left(BCD\\right)}$$\nSuy ra $\\left(MNE\\right)\\cap\\left(BCD\\right)=EF$  với $EF\\parallel MN\\parallel BC$ và $F=BD\\cap EF$.\\\\\nDo đó thiết diện tạo bởi mặt phẳng $\\left(MNE\\right)$ và tứ diện $ABCD$ là hình thang $MNEF$ ($MN\\parallel EF$).',
         '\\begin{tikzpicture}[line join=round,line cap=round,>=stealth,scale=0.7,font=\\footnotesize]\n\t\t\t\t\\foreach \\x/\\y/\\n in {0/0/B,2.5/-2/C,6/0/D} \\coordinate (\\n) at (\\x,\\y);\n\t\t\t\t\\coordinate (A) at ($(B)+(2,4)$);\n\t\t\t\t\\coordinate (M) at ($(A)!1/2!(B)$);\n\t\t\t\t\\coordinate (N) at ($(A)!1/2!(C)$);\n\t\t\t\t\\coordinate (E) at ($(C)!1/4!(D)$);\n\t\t\t\t\\coordinate (F) at ($(B)!1/4!(D)$);\n\t\t\t\t\\draw (A)--(B)--(C)--(D)--(A)--(C) (M)--(N)--(E);\n\t\t\t\t\\draw[dashed] (B)--(D) (M)--(F)--(E); \n\t\t\t\t\\foreach \\t/\\g in {A/90,B/180,C/-90,D/0,E/-90,F/45,M/180,N/45}{\n\t\t\t\t\t\\draw[fill=black] (\\t) circle (1pt) node[shift={(\\g:8pt)}]{$ \\t $};\n\t\t\t\t} \n\t\t\\end{tikzpicture}'),
        ('Cho hình chóp $S.ABCD$ có đáy là hình bình hành. Gọi $M$, $N$ lần lượt là trung điểm $SA$, $SB$. $P$ là một điểm trên cạnh $BC$. Thiết diện tạo bởi mặt phẳng $\\left(MNP\\right)$ với hình chóp có dạng là', 'Hình thang', ['Hình chữ nhật', 'Hình tam giác', 'Hình bình hành'],
         'Do $MN\\parallel AB$ và $MN=\\dfrac{1}{2}AB$ nên \\begin{center}\n$\\left(MNP\\right)\\cap\\left(ABCD\\right)=PQ$ với $PQ\\parallel AB,Q\\in AD$.\n\\end{center}\nThiết diện tạo bởi mặt phẳng $\\left(MNP\\right)$ với hình chóp là hình thang $MNPQ$ (vì $MN\\parallel PQ$).',
         '\\begin{tikzpicture}[line join=round,line cap=round,>=stealth,scale=0.6,font=\\footnotesize]\n\t\t\t\t\\foreach \\x/\\y/\\n in {0/0/A,-1.5/-1.5/B,6/0/D} \\coordinate (\\n) at (\\x,\\y);\n\t\t\t\t\\coordinate (C) at ($(B)+(D)-(A)$);\n\t\t\t\t\\coordinate (S) at ($(A)+(1,4.5)$);\n\t\t\t\t\\coordinate (M) at ($(S)!0.5!(A)$);\n\t\t\t\t\\coordinate (N) at ($(S)!0.5!(B)$);\n\t\t\t\t\\coordinate (P) at ($(C)!0.6!(B)$);\n\t\t\t\t\\coordinate (Q) at ($(D)!0.6!(A)$);\n\t\t\t\t\\draw (S)--(B)--(C)--(D)--(S)--(C) (P)--(N);\n\t\t\t\t\\draw[dashed] (S)--(A)--(D) (A)--(B) (N)--(M)--(Q)--(P); \n\t\t\t\t\\foreach \\t/\\g in {A/170,B/-150,C/-30,D/30,S/90,M/30,N/180,P/-90,Q/60}{\n\t\t\t\t\t\\draw[fill=black] (\\t) circle (1pt) node[shift={(\\g:7pt)}]{$ \\t $};\n\t\t\t\t} \n\t\t\\end{tikzpicture}'),
        ('Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành, $I$ là trung điểm của $SA$. Thiết diện của hình chóp $S.ABCD$ cắt bởi mặt phẳng $\\left(IBC\\right)$ là', 'Hình thang $IJBC$ ($J$ là trung điểm của $SD$)', ['$\\triangle IBC$', 'Hình thang $IGBC$ ($G$ là trung điểm của $SB$)', 'Tứ giác $IBCD$'],
         'Ta có $\\left(IBC\\right)\\cap\\left(ABCD\\right)=BC$; $\\left(IBC\\right)\\cap\\left(SAB\\right)=IB$.\\\\\nTìm $\\left(IBC\\right)\\cap\\left(SAD\\right)$.\\\\\nTa có $\\heva{\n&I\\in\\left(IBC\\right)\\cap\\left(SAD\\right)\\\\\n&BC\\in\\left(IBC\\right)\\\\\n&AD\\in\\left(SAD\\right)\\\\\n&BC\\parallel AD}\\Rightarrow\\heva{&\\left(IBC\\right)\\cap\\left(SAD\\right)=Ix\\\\&Ix\\parallel AD\\parallel BC.}$\\\\\nXét $\\left(SAD\\right)$, gọi $J=Ix\\cap SD$.\\\\\nMà $IA=IS$, $Ix\\parallel AD\\Rightarrow JS=JD$.\\\\\nSuy ra $\\left(IBC\\right)\\cap\\left(SAD\\right)=IJ\\Rightarrow\\left(IBC\\right)\\cap\\left(SDC\\right)=JC$.\\\\\nVậy thiết diện cần tìm là hình thang $IJBC$.',
         '\\begin{tikzpicture}[line join=round,line cap=round,>=stealth,scale=0.55,font=\\footnotesize]\n\t\t\\foreach \\x/\\y/\\n in {0/0/A,-2.5/-1.5/D,5/0/B} \\coordinate (\\n) at (\\x,\\y);\n\t\t\\coordinate (C) at ($(B)+(D)-(A)$);\n\t\t\\coordinate (S) at ($(A)+(1,5)$);\n\t\t\\coordinate (I) at ($(S)!0.5!(A)$);\n\t\t\\coordinate (J) at ($(S)!0.5!(D)$);\n\t\t\\draw (S)--(B)--(C)--(D)--(S)--(C)--(J);\n\t\t\\draw[dashed] (S)--(A)--(D) (A)--(B)--(I)--(C) (I)--(J); \n\t\t\\foreach \\t/\\g in {A/170,D/-150,C/-30,B/30,S/90,I/40,J/165}{\n\t\t\t\\draw[fill=black] (\\t) circle (1pt) node[shift={(\\g:7pt)}]{$ \\t $};\n\t\t} \n\t\t\\end{tikzpicture}'),
        ('Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình thang $\\left(AD\\parallel BC\\right)$. Gọi $M$, $N$, $P$ lần lượt là trung điểm của $SB$, $CD$ và $AC$. Hãy cho biết thiết diện của hình chóp $S.ABCD$ khi cắt bởi mặt phẳng $\\left(MNP\\right)$ là hình gì?', 'Hình thang', ['Hình bình hành', 'Hình chữ nhật', 'Hình tam giác'],
         'Trong mp$\\left(ABCD\\right)$, gọi $E=NP\\cap AB$.\\\\\nKhi đó  $\\heva{&\\left(MNP\\right)\\cap\\left(ABCD\\right)=NE \\\\&\\left(MNP\\right)\\cap\\left(SAB\\right)=EM.}$\\quad (1)\\\\\nXét $\\triangle ACD$ có $P$, $N$ lần lượt là trung điểm của $AC$, $CD$, suy ra $NP \\parallel AD \\parallel BC$.\\\\\nTa có $\\heva{&NP \\parallel BC\\\\& NP\\subset\\left(MNP\\right)\\\\& BC\\subset\\left(SBC\\right)\\\\& M\\in\\left(MNP\\right)\\cap\\left(SBC\\right)}$\\\\\n$\\Rightarrow (MNP)\\cap(SBC)=Mx\\parallel BC\\parallel NP$.\\\\\nGọi $F=Mx\\cap SC$.\\\\\nKhi đó  $\\heva{&\\left(MNP\\right)\\cap\\left(SBC\\right)=MF\\\\&\\left(MNP\\right)\\cap\\left(SCD\\right)=FN.}$\\quad(2)\\\\\nTừ (1) và (2), thiết diện của hình chóp là tứ giác $MENF$.\\\\\nTứ giác $MENF$ có $MF\\parallel EN$ nên $MENF$ là hình thang.',
         '\\begin{tikzpicture}[line join=round,line cap=round,>=stealth,scale=0.65,font=\\footnotesize]\n\t\t\t\\foreach \\x/\\y/\\n in {0/0/A,2/-2/B,6/0/D} \\coordinate (\\n) at (\\x,\\y);\n\t\t\t\\coordinate (C) at ($(B)+(0:3)$);\n\t\t\t\\coordinate (S) at ($(A)+(2.5,4)$);\n\t\t\t\\coordinate (M) at ($(S)!1/2!(B)$);\n\t\t\t\\coordinate (N) at ($(D)!1/2!(C)$);\n\t\t\t\\coordinate (P) at ($(C)!1/2!(A)$);\n\t\t\t\\coordinate (E) at ($(B)!1/2!(A)$);\n\t\t\t\\coordinate (F) at ($(S)!1/2!(C)$);\n\t\t\t\\draw (S)--(A)--(B)--(C)--(D)--(S)--(C) (S)--(B) (E)--(M)--(F)--(N);\n\t\t\t\\draw[dashed] (A)--(D) (A)--(C) (N)--(E) (P)--(M)--(N); \n\t\t\t\\foreach \\t/\\g in {A/150,B/-150,C/-30,D/30,S/90,P/-90,M/160,N/-30,E/-150,F/30}{\n\t\t\t\t\\draw[fill=black] (\\t) circle (1pt) node[shift={(\\g:7pt)}]{$ \\t $};\n\t\t\t} \n\t\t\t\\end{tikzpicture}'),
        ('Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành tâm $O$. Gọi $M$, $N$ lần lượt là trung điểm của $SA$ và $SD$. Trong các khẳng định sau, khẳng định nào \\textbf{sai}?', '$ON \\parallel SC$', ['$MN \\parallel BC$', '$ON \\parallel SB$', '$OM \\parallel SC$'],
         'Ta có $M N$ là đường trung bình của tam giác $S A D$. Suy ra, $M N \\parallel A D$ mà $A D \\parallel B C$ nên $M N \\parallel B C$.\\\\\nXét tam giác $S B D$ có $O N$ là đường trung bình. Suy ra, $O N \\parallel S B$.\\\\\nXét tam giác $S A C$ có $O M$ là đường trung bình. Suy ra, $O M \\parallel S C$.\\\\\nVậy khẳng định $O N \\parallel S C$ là sai.',
         '\\begin{tikzpicture}[line join = round, line cap = round,font=\\footnotesize,>=stealth,scale=1]\n\t\t\t\t\\coordinate (B) at (0,0);\n\t\t\t\t\\coordinate (C) at (5,0);\n\t\t\t\t\\coordinate (A) at (2,2);\n\t\t\t\t\\coordinate (D) at ($(A)-(B)+(C)$);\n\t\t\t\t\\coordinate (S) at (1,5);\n\t\t\t\t\\coordinate (M) at ($(S)!0.5!(A)$);\n\t\t\t\t\\coordinate (N) at ($(S)!0.5!(D)$);\n\t\t\t\t\\coordinate (O) at ($(A)!0.5!(C)$);\n\t\t\t\t\\draw (B)--(C)--(D)--(S)--(B)--(S)--(C);\n\t\t\t\t\\draw[dashed,thin] (D)--(B)--(A)--(D) (S)--(A)--(C) (M)--(N)--(O)--(M);\n\t\t\t\t\\foreach \\i/\\g in {A/90,B/-90,C/-90,D/90,S/90,M/180,N/90,O/-90}{\\draw[fill=black](\\i) circle (1pt) ($(\\i)+(\\g:3mm)$) node[scale=1]{$\\i$};}\n\t\t\t\\end{tikzpicture}'),
        ('Cho hình chóp tứ giác $ S.ABCD$ với đáy $ ABCD$ có các cạnh đối diện không song song với nhau.\\\\\nGiao điểm của $ BC$ và mặt phẳng $\\left(SAD\\right)$ là', 'Điểm $ K$, trong đó $ K=AD\\cap BC$', ['Điểm $ H$, trong đó $ H=AB\\cap CD$', 'Giao điểm của $ BC$ và $ SD$', 'Giao điểm của $ BC$ và $ SA$'],
         'Giao điểm của $ BC$ và mặt phẳng $\\left(SAD\\right)$ là điểm $ K$, trong đó $ K=AD\\cap BC$.',
         '\\begin{tikzpicture}[line join = round, line cap = round,font=\\footnotesize,>=stealth,scale=1]\n\t\t\t\\coordinate (B) at (0,0);\n\t\t\t\\coordinate (C) at (3,0.5);\n\t\t\t\\coordinate (A) at (-1,2);\n\t\t\t\\coordinate (D) at (5,2);\n\t\t\t\\coordinate (S) at (1,5);\n\t\t\t\\draw (S)--(A)--(B)--(C)--(D)--(S)--(B) (S)--(C);\n\t\t\t\\draw[dashed,thin](A)--(D) ;\n\t\t\t\\foreach \\i/\\g in {A/180,B/-90,C/-90,D/-90,S/90}{\\draw[fill=black](\\i) circle (1pt) ($(\\i)+(\\g:3mm)$) node[scale=1]{$\\i$};}\n\t\t\\end{tikzpicture}'),
        ('Cho hình chóp $ S.ABCD$ có đáy $ ABCD$ là hình bình hành. Gọi $ d$ là giao tuyến của hai mặt phẳng $\\left(SAD\\right)$ và $\\left(SBC\\right)$. Khẳng định nào sau đây đúng?', '$ d$ qua $ S$ và song song với $ BC$', ['$ d$ qua $ S$ và song song với $ BD$', '$ d$ qua $ S$ và song song với $ DC$', '$ d$ qua $ S$ và song song với $ AB$'],
         'Xét 2 mặt phẳng $\\left(SAD\\right)$ và $\\left(SBC\\right)$.\nTa có: $\\heva{&\tS\\in\\left(SAD\\right)\\cap\\left(SBC\\right)\\\\\n&AD\\subset\\left(SAD\\right)\\\\\n&BC\\subset\\left(SBC\\right)\\\\\n&AD \\parallel BC\n}$\nNên giao tuyến hai mặt phẳng $\\left(SAD\\right)$ và $\\left(SBC\\right)$ là đường thẳng $ d$ qua $ S$ và song song với $ BC$.',
         '\\begin{tikzpicture}[line join = round, line cap = round,font=\\footnotesize,>=stealth,scale=1]\n\t\t\t\t\\coordinate (A) at (0,0);\n\t\t\t\t\\coordinate (C) at (5,0);\n\t\t\t\t\\coordinate (B) at (2,2);\n\t\t\t\t\\coordinate (D) at ($(B)+(C)-(A)$);\n\t\t\t\t\\coordinate (S) at (3,5);\n\t\t\t\t\\coordinate (K) at ($(C)+(S)-(A)$);\n\t\t\t\t\\coordinate (M) at ($(S)!-1!(K)$);\n\t\t\t\t\\draw (K)--(S)--(A)--(C)--(D)--(S)--(C) (M)--(S);\n\t\t\t\t\\draw[dashed,thin] (A)--(B)--(D) (S)--(B) ;\n\t\t\t\t\\foreach \\i/\\g in {A/-90,B/180,C/-90,D/0,S/90}{\\draw[fill=black](\\i) circle (1pt) ($(\\i)+(\\g:3mm)$) node[scale=1]{$\\i$};}\n\t\t\t\\end{tikzpicture}'),
        ('Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành. Giao tuyến của hai mặt phẳng $(SAB)$ và $(SCD)$ là đường thẳng song song với đường thẳng nào sau đây?', '$AB$', ['$BD$', '$SC$', '$AC$'],
         'Ta có $\\heva{&S\\in (SAB)\\cap (SCD) \\\\&AB\\parallel CD\\\\&AB\\subset (SAB)\\\\&CD\\subset(SCD)}$\\\\\n$\\Rightarrow Sx=(SAB)\\cap (SCD)\\quad $(với $Sx \\parallel AB\\parallel CD$).',
         '\\begin{tikzpicture}[line join=round, line cap=round,thick, scale=.7]\n\t\t\t\t\\coordinate (S) at (0,4);\n\t\t\t\t\\coordinate (A) at (0,0);\n\t\t\t\t\\coordinate (D) at (-2,-2);\n\t\t\t\t\\coordinate (C) at (3,-2);\n\t\t\t\t\\coordinate (B) at (5,0);\n\t\t\t\t\\coordinate (E) at (-2,4);\n\t\t\t\t\\coordinate (F) at (5,4);\n\t\t\t\t\\draw(S)--(B) (S)--(C) (S)--(D) (B)--(C) (C)--(D) (E)--(F) node[below]{$x$};\n\t\t\t\t\\draw[dashed,thin](A)--(D) (S)--(A) (A)--(B);\n\t\t\t\t\\foreach \\i/\\g in {S/90,A/180,B/-80,C/-80,D/180}{\\draw[fill=black](\\i) circle (1.5pt) ($(\\i)+(\\g:3mm)$) node[scale=1]{$\\i$};}\n\t\t\\end{tikzpicture}'),
        ('Cho hình chóp $S.ABCD$ có đáy là hình bình hành. Gọi $M,\\, N$ lần lượt là trung điểm của $AB$ và $CD$, $P$ là điểm thuộc $SA$. Giao tuyến của hai mặt phẳng $(SAD)$ và $(PMN)$ là đường thẳng:', 'Qua $P$ song song với $AD$', ['Qua $P$ song song với $AB$', '$PD$', 'Qua $P$ song song với $MC$'],
         'Ta có: $\\heva{&MN \\parallel AD\\\\&MC \\subset (PMN)\\\\&AD \\subset (SAD)\\\\&P \\in (PMN) \\cap (SAD)}$\\\\\nNên giao tuyến của hai mặt phẳng $(SAD)$ và $(PMN)$ là đường thẳng qua $P$ song song với $AD$.',
         '\\begin{tikzpicture}\n\t\t\t\t\t\\coordinate (A) at (0,0);\n\t\t\t\t\t\\coordinate (B) at (-2,-2);\n\t\t\t\t\t\\coordinate (C) at (3,-2);\n\t\t\t\t\t\\coordinate (D) at (5,0);\n\t\t\t\t\t\\coordinate (S) at (1,4);\n\t\t\t\t\t\\coordinate (M) at (-1,-1);\n\t\t\t\t\t\\coordinate (P) at (0.3,1.2);\n\t\t\t\t\t\\coordinate (P1) at (3.8,1.2);\n\t\t\t\t\t\\draw [thick] (B) -- (C) -- (D);\n\t\t\t\t\t\\draw [thick] (S) -- (B);\n\t\t\t\t\t\\draw [thick] (S) -- (C);\n\t\t\t\t\t\\draw [thick] (S) -- (D);\n\t\t\t\t\t\\draw [dashed] (S) -- (A);\n\t\t\t\t\t\\draw [dashed] (A) -- (B);\n\t\t\t\t\t\\draw [dashed] (A) -- (D);\n\t\t\t\t\t\\draw [dashed] (P) -- (P1);\n\t\t\t\t\t\\draw [dashed] (P) -- (M);\n\t\t\t\t\t\\filldraw (S) circle(1.5pt) node[above] {$S$};\n\t\t\t\t\t\\filldraw (A) circle(1.5pt) node[below right] {$A$};\n\t\t\t\t\t\\filldraw (B) circle(1.5pt) node[below left] {$B$};\n\t\t\t\t\t\\filldraw (C) circle(1.5pt) node[below right] {$C$};\n\t\t\t\t\t\\filldraw (D) circle(1.5pt) node[right] {$D$};\n\t\t\t\t\t\\filldraw (M) circle(1.5pt) node[below right] {$M$};\n\t\t\t\t\t\\filldraw (P) circle(1.5pt) node[left] {$P$};\n\t\t\t\t\\end{tikzpicture}'),
    ]
    cauTN = ""
    for i in _chon_chi_muc(len(MAU), socau):
        hoi, dung, nhieu, giai, hinh = MAU[i]
        cauTN += MC_SA_answer_text(hoi, dung, list(nhieu), giai, hinh or 0, 0, dang)
    return cauTN


def L11_C4_B11_VD057_SA_A_02(socau, dang=2):
    """Trả lời ngắn - 5 câu từ ngân hàng cố định (CD001, CD002, CD003, CD004, CD005); đáp số ≤ 4 ký tự."""
    MAU = [
        ('Cho tứ diện $ABCD$. Gọi $I$, $J$ lần lượt là trọng tâm các tam giác $ABC$, $ABD$. Khi đó tỉ số $\\dfrac{CD}{IJ}$ bằng bao nhiêu?', '3',
         'Gọi $M$, $N$ lần lượt là trung điểm của $BC$, $BD$.\\\\\nTa có $MN\\parallel CD$ và $MN=\\dfrac{1}{2}CD$.\\\\\nXét $\\triangle AMN$ có $\\dfrac{AI}{AM}=\\dfrac{AJ}{AN}=\\dfrac{2}{3}\\Rightarrow IJ\\parallel MN$ và $\\dfrac{IJ}{MN}=\\dfrac{2}{3}$.\\\\\nSuy ra $CD=2MN=2\\cdot\\dfrac{3IJ}{2}=3IJ$.\\\\\nVậy $\\dfrac{CD}{IJ}=3$.',
         '\\begin{tikzpicture}[line join=round,line cap=round,>=stealth,scale=0.6,font=\\footnotesize]\n\t\t\t\t\\foreach \\x/\\y/\\n in {0/0/B,2/-2/C,6/0/D} \\coordinate (\\n) at (\\x,\\y);\n\t\t\t\t\\coordinate (A) at ($(B)+(2,4)$);\n\t\t\t\t\\coordinate (M) at ($(B)!0.5!(C)$);\n\t\t\t\t\\coordinate (N) at ($(B)!0.5!(D)$);\n\t\t\t\t\\coordinate (I) at ($(A)!2/3!(M)$);\n\t\t\t\t\\coordinate (J) at ($(A)!2/3!(N)$);\n\t\t\t\t\\draw (A)--(B)--(C)--(D)--(A)--(C) (A)--(M);\n\t\t\t\t\\draw[dashed] (B)--(D) (M)--(N)--(A) (I)--(J); \n\t\t\t\t\\foreach \\t/\\g in {A/90,B/180,C/-90,D/0,I/180,J/0,M/-150,N/45}{\n\t\t\t\t\t\\draw[fill=black] (\\t) circle (1pt) node[shift={(\\g:8pt)}]{$ \\t $};\n\t\t\t\t} \n\t\t\\end{tikzpicture}'),
        ('Cho tứ diện $ABCD$ với $M$, $N$ lần lượt là trung điểm $AC$, $BC$. Điểm $E$ thuộc cạnh $AD$ sao cho $\\dfrac{DE}{DA}=\\dfrac{1}{3}$. Mặt phẳng $(MNE)$ cắt cạnh $BD$ tại điểm $P$. Khi đó tổng $\\dfrac{DP}{BP}+\\dfrac{EP}{MN}$ bằng bao nhiêu (kết quả làm tròn đến hàng phần trăm)?', '1,17',
         'Ta có $MN\\parallel AB$ (do $MN$ là đường trung bình $\\triangle CAB$).\\\\\nKhi đó $\\heva{&E\\in(MNE)\\cap(ABD)\\\\&MN\\parallel AB}\\Rightarrow (MNE)\\cap (ABD)=Ex$, với $Ex\\parallel AB$.\\\\\nMà $P=(MNE)\\cap BD\\Rightarrow P\\in (MNE)\\cap(ABD)=Ex$, suy ra $P=Ex\\cap BD$.\\\\\nVì $PE\\parallel AB\\Rightarrow \\dfrac{DP}{DB}=\\dfrac{DE}{DA}=\\dfrac{EP}{AB}=\\dfrac{1}{3}$.\\\\\nSuy ra $\\dfrac{DP}{BP}=\\dfrac{1}{2}$ và $\\dfrac{EP}{MN}=\\dfrac{\\dfrac{1}{3}AB}{\\dfrac{1}{2}AB}=\\dfrac{2}{3}$.\\\\\nVậy $\\dfrac{DP}{BP}+\\dfrac{EP}{MN}=\\dfrac{1}{2}+\\dfrac{2}{3}=\\dfrac{7}{6}\\approx 1{,}17$',
         '\\begin{tikzpicture}[line join=round,line cap=round,>=stealth,scale=0.6,font=\\footnotesize]\n\t\t\t\t\\foreach \\x/\\y/\\n in {0/0/B,2/-2/C,6/0/D} \\coordinate (\\n) at (\\x,\\y);\n\t\t\t\t\\coordinate (A) at ($(B)+(2,4)$);\n\t\t\t\t\\coordinate (M) at ($(A)!0.5!(C)$);\n\t\t\t\t\\coordinate (N) at ($(B)!0.5!(C)$);\n\t\t\t\t\\coordinate (E) at ($(D)!1/3!(A)$);\n\t\t\t\t\\coordinate (P) at ($(D)!1/3!(B)$);\n\t\t\t\t\\draw (A)--(B)--(C)--(D)--(A)--(C) (N)--(M)--(E);\n\t\t\t\t\\draw[dashed] (B)--(D) (E)--(P)--(N)--(E); \n\t\t\t\t\\foreach \\t/\\g in {A/90,B/180,C/-90,D/0,E/60,P/-90,M/150,N/-135}{\n\t\t\t\t\t\\draw[fill=black] (\\t) circle (1pt) node[shift={(\\g:8pt)}]{$ \\t $};\n\t\t\t\t} \n\t\t\\end{tikzpicture}'),
        ('Cho hình chóp $S.ABCD$ có đáy $ ABCD $ là hình thoi tâm $ I $. Gọi $ M $ là trung điểm của $ CD $. Trên cạnh $ SM $ lấy điểm $ N $ sao cho $ SN=\\dfrac{1}{3}SM $. Giao tuyến của hai mặt phẳng $ (NAD) $ và $ (NBC) $ cắt $ SI $ tại $ P $. Tính $ \\dfrac{SP}{PI} \\cdot \\dfrac{SN}{NM} $.', '0,25',
         'Ta có $\\heva{\n&AD\\parallel BC\\\\ &(NAD)\\cap (NBC)=NP.}$\\\\\nSuy ra $NP\\parallel AD$.\\\\\nMặt khác $ IM\\parallel AD $. Do đó, $ IM\\parallel NP $.\\\\\nSuy ra, $ \\dfrac{SP}{SI}=\\dfrac{SN}{SM}=\\dfrac{1}{3} $.\\\\\nVậy $ \\dfrac{SP}{PI}\\cdot\\dfrac{SN}{NM}=\\dfrac{1}{2}\\cdot\\dfrac{1}{2}=\\dfrac{1}{4}=0{,}25$.',
         '\\begin{tikzpicture}[scale=0.6, line join = round, line cap = round,font=\\footnotesize]\n\t\t\t\t\\tikzset{label style/.style={font=\\footnotesize}}\n\t\t\t\t\\coordinate[label = right:$C$] (C) at (7,0);\n\t\t\t\t\\coordinate[label = left:$A$] (A) at (3,3);\n\t\t\t\t\\coordinate[label = left:$B$] (B) at (0,0);\n\t\t\t\t\\coordinate[label = right:$D$] (D) at ($(A)+(C)-(B)$);\n\t\t\t\t\\coordinate (H) at ($(A)!0.3!(C)$);\n\t\t\t\t\\coordinate[label = above:$S$] (S) at ($(H)+(0,6)$);\n\t\t\t\t\\coordinate[label = left:$I$] (I) at ($(C)!0.5!(A)$);\n\t\t\t\t\\coordinate[label = right:$M$] (M) at ($(C)!0.5!(D)$);\n\t\t\t\t\\coordinate[label = right:$N$] (N) at ($(S)!0.33!(M)$);\n\t\t\t\t\\coordinate[label = left:$P$] (P) at ($(S)!0.33!(I)$);\n\t\t\t\t\\draw (S)--(D)--(C)--(B)--cycle (S)--(C) (S)--(M);\n\t\t\t\t\\draw[dashed] (A)--(S) (A)--(D) (A)--(B) (I)--(S) (N)--(P) (M)--(I);\n\t\t\t\t\\foreach \\diem in {B,C,A,D,S,M,N,P,I}\\fill (\\diem)circle(1.5pt);\n\t\t\t\\end{tikzpicture}'),
        ('Cho tứ diện $ABCD$ có $I$ và $J$ lần lượt là trung điểm của các cạnh $BC$ và $BD$. Gọi $(P)$ là mặt phẳng đi qua $I$, $J$ và cắt hai cạnh $AC$ và $AD$ lần lượt tại $M$ và $N$. Để $IJNM$ là hình thoi thì $AC=kAM$ và $AB=mCD$. Khi đó giá trị của $k+m$ bằng bao nhiêu?', '3',
         '\\begin{itemize}\n\\item Ba mặt phẳng $(ACD)$, $(BCD)$, $(P)$ đôi một cắt nhau theo các giao tuyến $CD$, $IJ$, $MN$.\\\\\nVì $IJ \\parallel CD$ ($IJ$ là đường trung bình của $\\triangle BCD$) nên $IJ \\parallel MN$.\\\\\nVậy tứ giác $IJNM$ là một hình thang.\n\\item Để tứ giác $IJNM$ là hình bình hành thì $\\heva{&MN=IJ \\\\& MN \\parallel IJ.}$\\\\\nMặt khác $\\heva{&IJ=\\dfrac{1}{2} CD \\\\& IJ \\parallel CD} \\Rightarrow\\heva{&MN=\\dfrac{1}{2} CD \\\\& MN \\parallel CD} $\\\\\n$\\Rightarrow M, N$ lần lượt là trung điểm của $AC$, $AD$.\\\\\nĐể hình bình hành $IJMN$ là hình thoi thì $$IM=IJ\\Rightarrow \\dfrac{1}{2}AB=\\dfrac{1}{2}CD\\Rightarrow AB=CD.$$\nVậy $AC=2AM$ và $AB=CD$ thì $IJMN$ là hình thoi. Suy ra $k+m=3$.\n\\end{itemize}',
         '\\begin{tikzpicture}[line join=round,line cap=round,>=stealth,scale=0.6,font=\\footnotesize]\n\t\t\\foreach \\x/\\y/\\n in {0/0/B,2/-2/C,6/0/D} \\coordinate (\\n) at (\\x,\\y);\n\t\t\\coordinate (A) at ($(B)+(2,4)$);\n\t\t\\coordinate (I) at ($(B)!0.5!(C)$);\n\t\t\\coordinate (J) at ($(B)!0.5!(D)$);\n\t\t\\coordinate (M) at ($(A)!1/3!(C)$);\n\t\t\\coordinate (N) at ($(A)!1/3!(D)$);\n\t\t\\draw (A)--(B)--(C)--(D)--(A)--(C) (I)--(M)--(N);\n\t\t\\draw[dashed] (B)--(D) (N)--(J)--(I); \n\t\t\\foreach \\t/\\g in {A/90,B/180,C/-90,D/0,I/-150,J/50,M/-180,N/45}{\n\t\t\t\\draw[fill=black] (\\t) circle (1pt) node[shift={(\\g:8pt)}]{$ \\t $};\n\t\t} \n\t\t\\end{tikzpicture}'),
        ('Cho tứ diện $ABCD$; $M$ là điểm thuộc $AB$ sao cho $\\dfrac{AM}{AB}=\\dfrac{1}{3}$ và $N$ là điểm thuộc $AC$ mà $AN=3NC$ ; Gọi $I$ là trung điểm của $CD$, $G$ là trọng tâm tam giác $\\Delta BCD$. Gọi $J$ là giao điểm của $CD$ và mặt phẳng $\\left(MNG\\right)$. Vị trí tương đối của $NJ$ và $AI$ là gì?\\\\\n(Chọn một trong các số sau rồi điền vào ô kết quả: 1. Song song, 2. cắt nhau, 3. chéo nhau, 4. cùng nằm trên 1 đường thẳng.)', '1',
         'Ta có: $\\dfrac{BM}{BA}=\\dfrac{BG}{BI}=\\dfrac{2}{3}$\\\\\nSuy ra: $MG\\parallel AI$\\\\\nMà:\\\\\n$\\begin{aligned}\n& MG\\subset\\left(MNG\\right);AI\\subset\\left(ACD\\right)\\\\\n& N\\in\\left(MNG\\right)\\cap\\left(ACD\\right)\\\\\n\\end{aligned}$\\\\\n$\\Rightarrow\\left(MNG\\right)\\cap\\left(ACD\\right)=Nx\\parallel MG\\parallel AI$\\\\\nTrên mp$\\left(ACD\\right)$ : $Nx\\cap CD=J\\Rightarrow J=\\left(MNG\\right)\\cap CD$. Suy ra $NJ\\parallel AI\\Rightarrow $ chọn 1.',
         '\\begin{tikzpicture}[line join = round, line cap = round,font=\\footnotesize,>=stealth,scale=1]\n\t\t\t\t\\coordinate (A) at (2,4);\n\t\t\t\t\\coordinate (B) at (0,0);\n\t\t\t\t\\coordinate (C) at (6,0);\n\t\t\t\t\\coordinate (D) at (1,-2);\n\t\t\t\t\\coordinate (I) at ($(D)!1/2!(C)$);\n\t\t\t\t\\coordinate (G) at ($(B)!2/3!(I)$);\n\t\t\t\t\\coordinate (M) at ($(A)!1/3!(B)$);\n\t\t\t\t\\coordinate (N) at ($(C)!1/3!(A)$);\n\t\t\t\t\\coordinate (J) at ($(C)!1/3!(I)$);\n\t\t\t\t\\draw (D)--(A)--(C) (I)--(A)--(B)--(D)--(C) (N)--(J);\n\t\t\t\t\\draw[dashed,thin] (I)--(B)--(C) (M)--(N)--(G)--(M);\n\t\t\t\t\\foreach \\i/\\g in {A/90,B/180,C/-90,D/-90,I/-90,G/-90,M/180,N/90,J/-90}{\\draw[fill=black](\\i) circle (1pt) ($(\\i)+(\\g:3mm)$) node[scale=1]{$\\i$};}\n\t\t\t\\end{tikzpicture}'),
    ]
    cau = ""
    for i in _chon_chi_muc(len(MAU), socau):
        hoi, dap, giai, hinh = MAU[i]
        cau += MC_SA_answer_const(hoi, dap, _cd_nhieu_so(dap), giai, hinh or 0, 0, 2)
    return cau


def L11_C4_B12_TH059_MC_A_02(socau, dang=1):
    """Trắc nghiệm - 2 câu từ ngân hàng cố định (CD001, CD002)."""
    MAU = [
        ('Tìm khẳng định đúng trong các khẳng định sau.', 'Nếu một đường thẳng song song với một mặt phẳng thì nó song song với một đường thẳng nào đó nằm trong mặt phẳng đó', ['Nếu hai mặt phẳng cùng song song với mặt phẳng thứ ba thì chúng song song với nhau', 'Nếu ba mặt phẳng phân biệt đôi một cắt nhau theo ba giao tuyến thì ba giao tuyến đó phải đồng quy', 'Trong không gian, hai đường thẳng cùng vuông góc với đường thẳng thứ ba thì hai đường thẳng đó song song với nhau'],
         '\\begin{itemize}\n\\item Nếu một đường thẳng song song với một mặt phẳng thì nó song song với một đường thẳng nào đó nằm trong mặt phẳng đó là mệnh đề đúng.\n\\item Nếu hai mặt phẳng cùng song song với mặt phẳng thứ ba thì chúng song song với nhau sai vì hai mặt phẳng có thể trùng nhau.\n\\item Nếu ba mặt phẳng phân biệt đôi một cắt nhau theo ba giao tuyến thì ba giao tuyến đó phải đồng quy sai vì ba giao tuyến có thể song song hoặc trùng nhau.\n\\item Trong không gian, hai đường thẳng cùng vuông góc với đường thẳng thứ ba thì hai đường thẳng đó song song với nhau sai vì hai đường thẳng đó có thể trùng nhau hoặc chéo nhau hoặc cắt nhau.\n\\end{itemize}',
         ''),
        ('Cho mặt phẳng $\\left( P \\right)$ và điểm $A$ không thuộc mặt phẳng $\\left( P \\right)$. Số đường thẳng qua $A$ và song song với mặt phẳng $\\left( P \\right)$ là', 'Vô số', ['$0$', '$1$', '$2$'],
         'Cho mặt phẳng $\\left( P \\right)$ và điểm $A$ không thuộc mặt phẳng $\\left( P \\right)$. Số đường thẳng qua $A$ và song song với mặt phẳng $\\left( P \\right)$ là ô số.',
         ''),
    ]
    cauTN = ""
    for i in _chon_chi_muc(len(MAU), socau):
        hoi, dung, nhieu, giai, hinh = MAU[i]
        cauTN += MC_SA_answer_text(hoi, dung, list(nhieu), giai, hinh or 0, 0, dang)
    return cauTN


def L11_C4_B12_VD061_MC_A_02(socau, dang=1):
    """Trắc nghiệm - 12 câu từ ngân hàng cố định (CD001, CD002, CD003, CD004, CD005, CD006, CD007, CD008, CD009, CD010, CD011, CD012)."""
    MAU = [
        ('Cho tứ diện $ABCD$. Gọi $G_1$ và $G_2$ lần lượt là trọng tâm các tam giác $BCD$ và $ACD$. Chọn khẳng định {\\bf sai}?', '$G_1 G_2=\\dfrac{2}{3} AB$', ['$G_1 G_2 \\parallel \\left(ABD\\right)$', '$G_1 G_2 \\parallel \\left(ABC\\right)$', '$BG_1$, $AG_2$ và $CD$ đồng qui'],
         'Ta có $G_1$ và $G_2$ lần lượt là trọng tâm các $\\triangle BCD$ và $\\triangle ACD$.\\\\\nSuy ra $BG_1$, $AG_2$ và $CD$ đồng qui tại $M$ với $M$ là trung điểm $CD$.\\\\\nVì $G_1 G_2 \\parallel AB$ nên $G_1 G_2 \\parallel \\left(ABD\\right)$ và $G_1 G_2 \\parallel \\left(ABC\\right)$.\\\\\nLại có $\\dfrac{G_1 G_2}{AB}=\\dfrac{MG_1}{MB}=\\dfrac{1}{3}$ $\\Rightarrow$ $G_1 G_2=\\dfrac{1}{3} AB$.',
         '\\begin{tikzpicture}[font=\\footnotesize,scale=.7]\n\t\t\t\t\\def\\a{4}\n\t\t\t\t\\path \t(0:0) coordinate (B)\n\t\t\t\t++(0:\\a) coordinate (D)\n\t\t\t\t++(-145:.68*\\a) coordinate (C)\n\t\t\t\t($(B)+(70:.8*\\a)$) coordinate (A)\n\t\t\t\t($(C)!.5!(D)$) coordinate (M)\n\t\t\t\t($(M)!1/3!(B)$) coordinate (G_1)\n\t\t\t\t($(M)!1/3!(A)$) coordinate (G_2);\n\t\t\t\t\\draw[dashed] \t(B)--(D)\t(M)--(B)\t(G_1)--(G_2);\n\t\t\t\t\\draw\t(B)--(A)--(D) (A)--(C)\t(B)--(C)--(D) (A)--(M);\n\t\t\t\t\\foreach \\x/\\g in {A/90,B/180,C/-45,D/0,M/-45,G_1/-45,G_2/5}\n\t\t\t\t\\fill[black] \t(\\x) circle (1pt)\n\t\t\t\t($(\\g:4mm)+(\\x)$) node {$\\x$};\n\t\t\\end{tikzpicture}'),
        ('Cho hình chóp tứ giác $S.ABCD$. Gọi $M$ và lần lượt là trung điểm của $SA$ và $SC$. Khẳng định nào sau đây đúng?', '$MN\\parallel (ABCD)$', ['$MN\\parallel (SAB)$', '$MN\\parallel (SCD)$', '$MN\\parallel (SBC)$'],
         'Ta có $MN$ là đường trung bình của $\\triangle SAC$ nên $MN\\parallel AC$.\\\\\nMà $MN\\not\\subset (ABCD)$, $CD\\subset (ABCD)$ nên $MN\\parallel (ABCD)$.',
         '\\begin{tikzpicture}\n\t\t\t\t\\def\\a{3}\n\t\t\t\t\\path \t(0:0) coordinate (A)\n\t\t\t\t++(0:\\a) coordinate (D)\n\t\t\t\t++(-130:.6*\\a) coordinate (C)\n\t\t\t\t++(-170:.5*\\a) coordinate (B)\n\t\t\t\t($(A)+(70:\\a)$) coordinate (S)\n\t\t\t\t($(A)!.5!(S)$) coordinate (M)\n\t\t\t\t($(C)!.5!(S)$) coordinate (N);\n\t\t\t\t\\draw[dashed] \t(C)--(A)--(D) (M)--(N);\n\t\t\t\t\\draw\t(A)--(B)--(C)--(D)\n\t\t\t\t(A)--(S)\t(B)--(S)\t(C)--(S)\t(D)--(S);\n\t\t\t\t\\foreach \\x/\\g in {A/180,B/-135,C/-45,D/0,S/90,M/170,N/0}\n\t\t\t\t\\fill[black] \t(\\x) circle (1pt)\n\t\t\t\t($(\\g:3mm)+(\\x)$) node {$\\x$};\t\n\t\t\\end{tikzpicture}'),
        ('Cho tứ diện $ABCD$. Gọi $G$ là trọng tâm của tam giác $ABD$, $Q$ thuộc cạnh $AB$ sao cho $AQ=2QB$, $P$ là trung điểm của $CB$. Khẳng định nào sau đây đúng?', '$GQ\\parallel (BCD)$', ['$PQ\\parallel (BCD)$', '$PQ\\parallel (ACD)$', '$Q\\in (GDP)$'],
         'Ta có $\\dfrac{AG}{AM}=\\dfrac{AQ}{AB}=\\dfrac{2}{3} \\Rightarrow GQ\\parallel MB\\subset (BCD)$ $\\Rightarrow GQ\\parallel (BCD)$.',
         '\\begin{tikzpicture}[scale=.5,font=\\footnotesize]\n\t\\def\\a{5}\n\t\\path \t(0:0) coordinate (D)\n\t\t\t++(0:\\a) coordinate (A)\n\t\t\t++(-145:.8*\\a) coordinate (B)\n\t\t\t($(D)+(65:.9*\\a)$) coordinate (C)\n\t\t\t($(D)!.5!(B)$) coordinate (M)\n\t\t\t($(B)!.5!(A)$) coordinate (N)\n\t\t\t($(A)!2/3!(B)$) coordinate (Q)\n\t\t\t(intersection of D--N and A--M) coordinate (G);\n\t\\draw[dashed] \t(A)--(D)--(N)\t(A)--(M) (G)--(Q);\n\t\\draw\t(D)--(C)--(A) (B)--(C)\n\t\t\t\t\t(A)--(B)--(D);\n\t\\foreach \\x/\\g in {A/0,B/-45,C/90,D/180,Q/-90,M/-135,N/-45,G/90}\n\t\t\t\\fill[black] \t(\\x) circle (1pt)\n\t\t\t($(\\g:4mm)+(\\x)$) node {$\\x$};\n\\end{tikzpicture}'),
        ('Cho tứ diện $ABCD$, $G$ là trọng tâm tam giác $ABD$. Trên đoạn $BC$ lấy điểm $M$ sao cho $MB=2MC$. Khẳng định nào sau đây đúng?', '$MG$ song song $(ACD)$', ['$MG$ song song $(ABD)$', '$MG$ song song $(ACB)$', '$MG$ song song $(BCD)$'],
         'Gọi $N$ là trung điểm của $AD$.\\\\\nTa có\n\\begin{itemize}\n\\item Vì $G$ là trọng tâm $\\triangle ABD$ nên $\\dfrac{BG}{BN}=\\dfrac{2}{3}$.\\tagEX{1}\n\\item $\\dfrac{BM}{BC}=\\dfrac{2}{3}$ vì $MB=2MC$.\\tagEX{2}\n\\end{itemize}\nTừ (1) và (2) thoe định lí Tha-lès  ta có $MG\\parallel CN$.\\\\\nMà $CN\\subset (ACD)$ nên $MG\\parallel (ACD)$.',
         '\\begin{tikzpicture}[font=\\footnotesize,scale=.7]\n\t\\def\\a{4}\n\t\\path \t(0:0) coordinate (B)\n\t\t\t++(0:\\a) coordinate (D)\n\t\t\t++(-135:.6*\\a) coordinate (C)\n\t\t\t($(B)+(62:\\a)$) coordinate (A)\n\t\t\t($(B)!2/3!(C)$) coordinate (M)\n\t\t\t($(D)!.5!(A)$) coordinate (N)\n\t\t\t($(B)!2/3!(N)$) coordinate (G);\n\t\\draw[dashed] \t(B)--(D) (B)--(N) (G)--(M);\n\t\\draw\t\t\t(B)--(A)--(D) (A)--(C)--(N)\n\t\t\t\t\t(B)--(C)--(D);\n\t\\foreach \\x/\\g in {A/90,B/180,C/-45,D/0,M/-135,N/45,G/120}\n\t\t\t\\fill[black] \t(\\x) circle (1pt)\n\t\t\t($(\\g:3mm)+(\\x)$) node {$\\x$};\n\\end{tikzpicture}'),
        ('Cho hình chóp $S.ABCD$ đáy $ABCD$ là hình chữ nhật tâm $O$. Gọi $M$ là trung điểm của $OC$. Mặt phẳng $(\\alpha)$ qua $M$ và $(\\alpha)$ song song với $SA$ và $BD$. Thiết diện của hình chóp $S.ABCD$ và mặt phẳng $(\\alpha)$ là hình gì?', 'hình tam giác', ['hình bình hành', 'hình chữ nhật', 'hình ngũ giác'],
         'Ta có\n\\begin{itemize}\n\\item $\\heva{&M\\in(\\alpha)\\cap(SAC)\\\\&SA\\parallel (\\alpha)}\\Rightarrow (\\alpha)\\cap (SAC)=Mx\\parallel SA$.\n\\item $\\heva{&M\\in(\\alpha)\\cap(ABCD)\\\\&BD\\parallel (\\alpha)}\\Rightarrow (\\alpha)\\cap (ABCD)=My\\parallel BD$.\n\\end{itemize}\nGọi $E$, $F$, $G$ lần lượt là trung điểm cạnh $BC$, $CD$ và $SC$ thì\n\\begin{itemize}\n\\item $(\\alpha)\\cap(ABCD)=EF$.\n\\item $(\\alpha)\\cap(SCD)=FG$.\n$(\\alpha)\\cap(SBC)=GE$.\n\\end{itemize}\nVậy $(\\alpha)$ cắt hình chóp $S.ABCD$ theo thiết diện là $\\triangle EFG$.',
         '\\begin{tikzpicture}[scale=.6,font=\\footnotesize]\n\t\\def\\a{4}\n\t\\path \t(0:0) coordinate (A)\n\t\t\t++(0:\\a) coordinate (D)\n\t\t\t++(-125:.65*\\a) coordinate (C)\n\t\t\t($(A)+(C)-(D)$) coordinate (B)\n\t\t\t($(A)+(85:\\a)$) coordinate (S)\n\t(intersection of A--C and B--D) coordinate (O)\n\t($(O)!.5!(C)$) coordinate (M)\n\t($(S)!.75!(C)$) coordinate (G)\n\t($(B)!.5!(C)$) coordinate (E)\n\t($(D)!.5!(C)$) coordinate (F);\n\t\\draw[dashed] \t(B)--(A)--(D)\t(A)--(S) (A)--(C) (B)--(D) (M)--(G) (E)--(F);\n\t\\draw[thick] (B)-- (C)--(D)\t(E)--(G)--(F)\n\t\t\t\t\t(B)--(S)\t(C)--(S)\t(D)--(S);\n\t\\foreach \\x/\\g in {A/135,B/-135,C/-45,D/45,S/90,O/90,M/-90,E/-90,F/-45,G/45}\n\t\t\t\\fill[black] \t(\\x) circle (1pt)\n\t\t\t($(\\g:4mm)+(\\x)$) node {$\\x$};\t\n\\end{tikzpicture}'),
        ('Cho hình chóp $S.ABCD$ có $ABCD$ là hình thang cân đáy lớn $AD$. $M,N$ lần lượt là hai trung điểm của $AB$ và $CD$. $(P)$ là mặt phẳng qua $MN$ và cắt mặt bên $(SBC)$ theo một giao tuyến. Thiết diện của $(P)$ và hình chóp là', 'Hình thang', ['Hình bình hành', 'Hình chữ nhật', 'Hình vuông'],
         'Có $MN \\parallel BC$ nên $MN \\parallel (SBC)$.\\\\\nDo đó $(P)$ cắt $(SBC)$ theo giao tuyến $PQ$ song song $MN$.\\\\\nVậy thiết diện là hình thang $MNPQ$.',
         '\\begin{tikzpicture}[scale=.7,font=\\footnotesize]\n\t\\def\\a{5}\n\t\\def\\h{4}\n\t\\path \t(0:0) coordinate (A)\n\t\t\t++(0:\\a) coordinate (D)\n\t\t\t($(A)+(-50:.4*\\a)$) coordinate (B)\n\t\t\t($(B)+(D)-(A)$) coordinate (Ct)\n\t\t\t($(B)!1/2!(Ct)$) coordinate (C)\n\t\t\t($(A)+(60:\\h)$) coordinate (S)\n\t\t\t($(A)!.5!(B)$) coordinate (M)\n\t\t\t($(C)!.5!(D)$) coordinate (N)\n\t\t\t($(S)!.4!(C)$) coordinate (P)\n\t\t\t($(S)!.4!(B)$) coordinate (Q);\n\t\\draw[dashed] (A)--(D)\t(M)--(N);\n\t\\draw\t(A)--(B)--(C)--(D)\t(B)--(S)\t(C)--(S)\t(D)--(S)\t(A)--(S)\n\t(M)--(Q)--(P)--(N);\n\t\\foreach \\x/\\g in {A/180,B/-135,C/-45,D/0,S/90,M/-135,N/-45,P/45,Q/135}\n\t\t\t\\fill[black] \t(\\x) circle (1pt)\n\t\t\t($(\\g:3mm)+(\\x)$) node {$\\x$};\t\n\\end{tikzpicture}'),
        ('Cho tứ diện $ABCD$, điểm $I$ nằm trong tam giác $ABC$, mặt phẳng $(\\alpha)$ đi qua $I$ và song song với $AB,CD$. Thiết diện của tứ diện $ABCD$ và mặt phẳng $(\\alpha)$ là', 'hình bình hành', ['hình chữ nhật', 'hình vuông', 'tam giác'],
         '\\begin{itemize}\n\\item Xét trong $(ABC)$ ta có\\\\ $\\heva{&{I\\in (\\alpha)\\cap (ABC)} \\\\&{(\\alpha)\\parallel AB}} \\Rightarrow (\\alpha)\\cap (ABC)=ON\\parallel AB$, với $I\\in ON;O\\in AC;N\\in BC$.\n\\item Xét trong $(ADC)$ ta có\\\\ $\\heva{&{O\\in (\\alpha)\\cap (ADC)} \\\\&{(\\alpha)\\parallel CD}} \\Rightarrow (\\alpha)\\cap (ADC)=OQ\\parallel CD$, với $Q\\in AD$.\n\\item Xét trong $(BDC)$ ta có\\\\ $\\heva{&{N\\in (\\alpha)\\cap (BDC)} \\\\&{(\\alpha)\\parallel CD}\n} \\Rightarrow (\\alpha)\\cap (BDC)=NP\\parallel \\; CD$, với $P\\in PD$.\\\\\nSuy ra $(\\alpha)\\cap (ABD)=PQ\\parallel AB$.\n\\end{itemize}\nTa có $\\heva{&{ON\\parallel QP\\parallel AB} \\\\\n&{OQ\\parallel NP\\parallel CD}\n}$ nên thiết diện tạo thành là hình bình hành $ONPQ$.',
         '\\begin{tikzpicture}[font=\\footnotesize,scale=.7]\n\t\\def\\a{4}\n\t\\path \t(0:0) coordinate (B)\n\t\t\t++(0:\\a) coordinate (D)\n\t\t\t++(-135:\\a/2) coordinate (C)\n\t\t\t($(B)+(70:\\a)$) coordinate (A)\n\t\t\t($(B)!.45!(C)$) coordinate (N)\n\t\t\t($(B)!.45!(D)$) coordinate (P)\n\t\t\t($(C)!.55!(A)$) coordinate (O)\n\t\t\t($(D)!.55!(A)$) coordinate (Q)\n\t\t\t($(N)!.6!(O)$) coordinate (I);\n\t\\draw[dashed] \t(B)--(D) (N)--(P)--(Q);\n\t\t\\draw\t(B)--(A)--(D) (A)--(C)\t(B)--(C)--(D)\t(N)--(O)--(Q);\n\t\t\\fill[pattern=north west lines](O)--(N)--(P)--(Q)--cycle;\n\t\\foreach \\x/\\g in {A/90,B/180,C/-45,D/0,N/-90,P/-60,O/180,Q/45,I/180}\n\t\t\t\\fill[black] \t(\\x) circle (1pt)\n\t\t\t($(\\g:3mm)+(\\x)$) node {$\\x$};\n\\end{tikzpicture}'),
        ('Cho hình chóp tứ giác $S.ABCD$. Gọi $M$ và $N$ lần lượt là trung điểm của $SB$ và $BD$. Khẳng định nào sau đây đúng?', '$MN\\parallel (SAD)$', ['$MN\\parallel (SAC)$', '$MN\\parallel (SAB)$', '$MN\\parallel (SBC)$'],
         'Ta có $MN$ là đường trung bình của tam giác $SBD$.\\\\\nSuy ra $MN\\parallel SD$.\\\\\nMà $SD\\subset (SAD)$ nên suy ra $MN\\parallel (SAD)$.',
         '\\begin{tikzpicture}\n\t\t\t\t\\def\\a{3}\n\t\t\t\t\\path \t(0:0) coordinate (A)\n\t\t\t\t++(0:\\a) coordinate (D)\n\t\t\t\t++(-130:.6*\\a) coordinate (C)\n\t\t\t\t++(172:.5*\\a) coordinate (B)\n\t\t\t\t($(D)+(105:\\a)$) coordinate (S)\n\t\t\t\t($(S)!.5!(B)$) coordinate (M)\n\t\t\t\t($(B)!.5!(D)$) coordinate (N);\n\t\t\t\t\\draw[dashed] \t(A)--(D) (M)--(N) (B)--(D);\n\t\t\t\t\\draw\t(A)--(B)--(C)--(D)\n\t\t\t\t(A)--(S)\t(B)--(S)\t(C)--(S)\t(D)--(S);\n\t\t\t\t\\foreach \\x/\\g in {A/180,B/-135,C/-45,D/0,S/90,M/170,N/-90}\n\t\t\t\t\\fill[black] \t(\\x) circle (1pt)\n\t\t\t\t($(\\g:3mm)+(\\x)$) node {$\\x$};\t\n\t\t\\end{tikzpicture}'),
        ('Cho tứ diện $ABCD$. Gọi $M$ là trọng tâm của $\\triangle ABC$ và $N$ là điểm nằm trên cạnh $AD$ sao cho $AN=2ND$. Khi đó ta có', '$MN\\parallel (BCD)$', ['$MN$ cắt $BD$', '$MN\\parallel CD$', '$AC$ cắt $BD$'],
         'Gọi $E$ là trung điểm $BC$.\\\\\nTrong $\\triangle AED$, có $\\dfrac{AM}{AE}=\\dfrac{AN}{AD}=\\dfrac{2}{3} \\\\\n\\Rightarrow MN\\parallel ED\\Rightarrow MN\\parallel (BCD)$.',
         '\\begin{tikzpicture}[font=\\footnotesize,scale=.7]\n\t\\def\\a{4}\n\t\\path \t(0:0) coordinate (B)\n\t\t\t++(0:\\a) coordinate (D)\n\t\t\t++(-120:\\a/2) coordinate (C)\n\t\t\t($(B)+(70:\\a)$) coordinate (A)\n\t\t\t($(B)!.5!(C)$) coordinate (E)\n\t\t\t($(A)!2/3!(E)$) coordinate (M)\n\t\t\t($(A)!2/3!(D)$) coordinate (N);\n\t\\draw[dashed] \t(B)--(D) (M)--(N) (E)--(D);\n\t\\draw\t(B)--(A)--(D) (A)--(C)\t(B)--(C)--(D)\t(A)--(E);\n\t\\foreach \\x/\\g in {A/90,B/180,C/-45,D/0,E/-90,M/150,N/45}\n\t\t\t\\fill[black] \t(\\x) circle (1pt)\n\t\t\t($(\\g:3mm)+(\\x)$) node {$\\x$};\n\\end{tikzpicture}'),
        ('Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành. Điểm $M$ thỏa mãn $\\overrightarrow{MA}=3\\overrightarrow{MB}$. Mặt phẳng $(P)$ qua $M$ và song song với $SC$, $BD$. Mệnh đề nào sau đây đúng?', '$(P)$ cắt hình chóp theo thiết diện là một ngũ giác', ['$(P)$ cắt hình chóp theo thiết diện là một tam giác', '$(P)$ cắt hình chóp theo thiết diện là một tứ giác', '$(P)$ không cắt hình chóp'],
         '\\begin{itemize}\n\\item Trong $(ABCD)$, kẻ đường thẳng qua $M$ và song song với $BD$ cắt $BC$, $CD$, $CA$ tại $E$, $N$, $I$.\n\\item Trong $(SCD)$, kẻ đường thẳng qua $N$ và song song với $SC$ cắt $SD$ tại $P$.\n\\item Trong $(SCB)$, kẻ đường thẳng qua $E$ và song song với $SC$ cắt $SB$ tại $Q$.\n\\item Trong $(SAC)$, kẻ đường thẳng qua $I$ và song song với $SC$ cắt $SA$ tại $R$.\n\\end{itemize}\nThiết diện là ngũ giác $KNPRQ$.',
         '\\begin{tikzpicture}[font=\\footnotesize,scale=.7]\n\t\\def\\a{4}\n\t\\path \t(0:0) coordinate (D)\n\t\t\t++(0:\\a) coordinate (A)\n\t\t\t++(-130:\\a/2) coordinate (B)\n\t\t\t($(D)+(B)-(A)$) coordinate (C)\n\t\t\t($(D)+(95:\\a)$) coordinate (S)\n\t\t\t($(A)!1.5!(B)$) coordinate (M)\n\t\t\t($(D)!.5!(C)$) coordinate (N)\n\t\t\t($(S)!.5!(D)$) coordinate (P)\n\t\t\t($(S)!.5!(B)$) coordinate (Q)\n\t\t\t($(A)!.75!(S)$) coordinate (R)\n\t(intersection of M--N and B--C) coordinate (E)\n\t(intersection of M--N and A--C) coordinate (I);\n\t\\fill[pattern=dots] (N)--(P)--(R)--(Q)--(E)--cycle;\n\t\\draw[dashed] \t(C)--(D)--(A)--cycle\t(B)--(D)--(S) (E)--(N)--(P)--(R) (I)--(R);\n\t\\draw\t(C)--(B)--(A) (B)--(S) (C)--(S)\t(A)--(S) (E)--(M)--(B)\n\t(E)--(Q)--(R);\n\t\\foreach \\x/\\g in {A/0,B/-45,C/180,D/180,S/90,M/-45,N/135,I/-90,E/-90,R/45,P/180,Q/0}\n\t\t\t\\fill[black] \t(\\x) circle (1pt)\n\t\t\t($(\\g:3mm)+(\\x)$) node {$\\x$};\t\n\\end{tikzpicture}'),
        ('Cho tứ diện $ABCD$. Gọi $H$ là một điểm nằm trong tam giác $ABC$, $(\\alpha)$ là mặt phẳng đi qua $H$ song song với $AB$ và $CD$. Mệnh đề nào sau đây đúng về thiết diện của $(\\alpha)$ và tứ diện?', 'Thiết diện là hình bình hành', ['Thiết diện là hình vuông', 'Thiết diện là hình thang cân', 'Thiết diện là hình chữ nhật'],
         '\\begin{itemize}\n\\item $(ABC)$ cắt $(\\alpha)$ theo giao tuyến $MN$ đi qua $H$ và song song với $AB$ ($M\\in AC,N\\in BC$).\n\\item $(BCD)$ cắt $(\\alpha)$ theo giao tuyến $NP\\parallel CD$ ($P\\in BD$).\n\\item $(ACD)$ cắt $(\\alpha)$ theo giao tuyến $MQ\\parallel CD$ ($Q\\in AD$).\n\\item $(ABD)$ cắt $(\\alpha)$ theo giao tuyến $PQ\\parallel AB$.\n\\item Có $MQ\\parallel NP$ (vì cùng song song $CD$).\n\\item Có $MN\\parallel PQ$ (vì cùng song song $AB$).\n\\end{itemize}\nVậy thiết diện là hình bình hành $MNPQ$.',
         '\\begin{tikzpicture}[font=\\footnotesize,scale=.7]\n\t\\def\\a{4}\n\t\\path \t(0:0) coordinate (B)\n\t\t\t++(0:\\a) coordinate (D)\n\t\t\t++(-135:\\a/2) coordinate (C)\n\t\t\t($(B)+(65:\\a)$) coordinate (A)\n\t\t\t($(C)!.5!(A)$) coordinate (M)\n\t\t\t($(C)!.5!(B)$) coordinate (N)\n\t\t\t($(B)!.5!(D)$) coordinate (P)\n\t\t\t($(A)!.5!(D)$) coordinate (Q);\n\t\\fill[pattern=dots](M)--(N)--(P)--(Q)--cycle;\n\t\\draw[dashed] \t(B)--(D) (N)--(P)--(Q);\n\t\\draw\t(B)--(A)--(D) (A)--(C) (B)--(C)--(D) (N)--(M)--(Q);\n\t\\foreach \\x/\\g in {A/90,B/180,C/-45,D/0,M/180,N/-90,P/-80,Q/45}\n\t\t\t\\fill[black] \t(\\x) circle (1pt)\n\t\t\t($(\\g:3mm)+(\\x)$) node {$\\x$};\n\\end{tikzpicture}'),
        ('Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành. Chọn khẳng định đúng.', '$AD \\parallel (SBC)$', ['$AB \\parallel (SBD)$', '$BC\\parallel (SCD)$', '$BD \\parallel (SAC)$'],
         'Vì $ABCD$ là hình bình hành nên $AD \\parallel BC$, $AD\\not\\subset (SBC)$ nên $AD \\parallel (SBC)$.',
         '\\begin{tikzpicture}[scale=1,font=\\footnotesize,line join=round,line cap=round,>=stealth] \n\t\t\t\\path \n\t\t\t(0,0) coordinate (A) \n\t\t\t(-1,-1) coordinate (B) \n\t\t\t($(A)+(4,0)$) coordinate (D) \n\t\t\t($(B)+(4,0)$) coordinate (C) \n\t\t\t($(A)+(0.5,3)$) coordinate (S)\n\t\t\t(intersection of A--C and B--D) coordinate (O); \n\t\t\t\\draw[dashed] (S)--(A)--(B) (C)--(A)--(D) (B)--(D); \n\t\t\t\\draw (S)--(B)--(C)--(D)--(S)--(C); \n\t\t\t\\foreach \\p/\\g in {S/135,A/135,B/-135,C/-45,D/45,O/-45} \n\t\t\t\\fill[black](\\p) circle (1pt) ($(\\p)+(\\g:3mm)$) node{$\\p$}; \n\t\t\\end{tikzpicture}'),
    ]
    cauTN = ""
    for i in _chon_chi_muc(len(MAU), socau):
        hoi, dung, nhieu, giai, hinh = MAU[i]
        cauTN += MC_SA_answer_text(hoi, dung, list(nhieu), giai, hinh or 0, 0, dang)
    return cauTN


def L11_C4_B12_VD061_SA_A_02(socau, dang=2):
    """Trả lời ngắn - 9 câu từ ngân hàng cố định (CD001, CD002, CD003, CD004, CD005, CD006, CD007, CD008, CD009); đáp số ≤ 4 ký tự."""
    MAU = [
        ('Cho tứ diện $ABCD,G$ là trọng tâm của $\\triangle ABD$ và $M$ là một điểm trên cạnh $BC$ sao cho $MB=2MC$. Biết độ dài $MG=2$ cm và $AD=3$ cm, tính diện tích tam giác $ACD$.', '4,50',
         'Gọi $K$ là trung điểm đoạn $AD$. \\\\\nSuy ra $\\dfrac{BG}{BK}=\\dfrac{2}{3}$ ($G$ là trọng tâm của tam giác $ABD$).\\\\\nMặt khác $\\dfrac{BM}{BC}=\\dfrac{2}{3}$.\\\\\nSuy ra $\\triangle BCK$ có $\\dfrac{BM}{BC}=\\dfrac{BG}{BK}$ (góc $B$ chung) nên $MG\\parallel CK$.\\\\\nvà $CK=\\dfrac{3}{2}MG=\\dfrac{3}{2}\\cdot 2=3$ cm.\\\\\nVậy $S_{ACD}=\\dfrac{1}{2}\\cdot CK\\cdot AD=\\dfrac{1}{2}\\cdot 3\\cdot 3=4{,}5$ (cm$^2$).',
         '\\begin{tikzpicture}[font=\\footnotesize,scale=.7]\n\t\\def\\a{4}\n\t\\path \t(0:0) coordinate (A)\n\t\t\t++(0:\\a) coordinate (B)\n\t\t\t++(-145:.7*\\a) coordinate (D)\n\t\t\t($(A)+(60:\\a)$) coordinate (C)\n\t\t\t($(A)!.5!(D)$) coordinate (K)\n\t\t\t($(B)!2/3!(K)$) coordinate (G)\n\t\t\t($(B)!2/3!(C)$) coordinate (M);\n\t\\draw[dashed] \t(K)--(B)--(A) (M)--(G);\n\t\\draw\t(A)--(D)--(B) (D)--(C)--(K)\t(A)--(C)--(B);\n\t\\foreach \\x/\\g in {A/180,B/0,C/90,D/-45,K/-135,G/-45,M/45}\n\t\t\t\\fill[black] \t(\\x) circle (1pt)\n\t\t\t($(\\g:3mm)+(\\x)$) node {$\\x$};\n\\end{tikzpicture}'),
        ('Cho tứ diện $ABCD$ có $AB=CD=1$. Mặt phẳng $\\left(\\alpha \\right)$ qua trung điểm của $AC$ và song song với $AB$, $CD$ cắt $ABCD$ theo thiết diện có chu vi bằng bao nhiêu?', '4',
         'Gọi $M$ là trung điểm của $AC$.\\\\\nTa có\n\\begin{itemize}\n\\item $\\heva{&{M\\in (\\alpha)\\cap (ABC)} \\\\\n&{(\\alpha) \\parallel AB\\subset (ABC)}\n&} \\Rightarrow (\\alpha)\\cap (ABC)=MN\\parallel AB$, $N$ là trung điểm $BC$.\n\\item $\\heva{&{N\\in (\\alpha)\\cap (BCD)} \\\\\n&{(\\alpha) \\parallel CD\\subset (BCD)}\n&} \\Rightarrow (\\alpha)\\cap (BCD)=NP\\parallel CD$, $P$ là trung điểm $BD$.\n\\item $\\heva{&{P\\in (\\alpha)\\cap (BDA)} \\\\\n&{(\\alpha) \\parallel AB\\subset (BDA)}\n&} \\Rightarrow (\\alpha)\\cap (BDA)=PQ\\parallel AB$, $Q$ là trung điểm $AD$.\n\\item $\\heva{&{MQ=(\\alpha)\\cap (ADC)} \\\\\n&{(\\alpha) \\parallel CD\\subset (ADC)}\n&} \\Rightarrow QM \\parallel CD$.\n\\end{itemize}\nKhi đó thiết diện là hình bình hành $MNPQ$. \\\\\nLại có $AB=CD$ suy ra $MN=NP$.\\\\\nVậy thiết diện cần tìm là hình thoi $MNPQ$ có chu vi là $4$ cm.',
         '\\begin{tikzpicture}[scale=.7]\n\t\\def\\a{4}\n\t\\path \t(0:0) coordinate (A)\n\t\t\t++(0:\\a) coordinate (B)\n\t\t\t++(-140:.7*\\a) coordinate (C)\n\t\t\t($(A)+(70:\\a)$) coordinate (D)\n\t\t\t($(A)!.5!(C)$) coordinate (M)\n\t\t\t($(B)!.5!(C)$) coordinate (N)\n\t\t\t($(B)!.5!(D)$) coordinate (P)\n\t\t\t($(A)!.5!(D)$) coordinate (Q);\n\t\\draw[dashed] \t(B)--(A)\t(M)--(N)\t(P)--(Q);\n\t\\draw\t(A)--(D)--(B) (D)--(C)\t(B)--(C)--(A)\t(M)--(Q)\t(N)--(P);\n\t\\foreach \\x/\\g in {A/180,B/0,C/-45,D/90,M/-135,N/-45,P/45,Q/135}\n\t\t\t\\fill[black] \t(\\x) circle (1pt)\n\t\t\t($(\\g:3mm)+(\\x)$) node {$\\x$};\n\\end{tikzpicture}'),
        ('Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành. Mặt phẳng $\\left(\\alpha \\right)$ qua $BD$ và song song với $SA$, mặt phẳng $\\left(\\alpha \\right)$ cắt $SC$ tại $K$. Biết $SK=mKC$, với $m$ là số hữ tỉ. Tính giá trị của biểu thức $m^2+2$, (làm tròn kết quả đến hàng đơn vị).', '3',
         'Gọi $O$ là giao điểm của $AC$ và $BD$. Do mặt phẳng $(\\alpha)$ qua $BD$ nên $O\\in (\\alpha)$.\\\\\nTrong tam giác $SAC$, kẻ $OK$ song song $SA$ $(K\\in SC)$.\\\\\nDo $\\heva{&{(\\alpha)\\parallel SA} \\\\\n&{OK\\parallel SA} \\\\\n&{O\\in (\\alpha)}\n&} \\Rightarrow OK\\subset (\\alpha)\\Rightarrow SC\\cap (\\alpha)=\\left\\{K\\right\\}$.\\\\\nTrong tam giác $SAC$ ta có $\\heva{&{OK\\parallel SA} \\\\\n&{OA=OC}\n&} \\Rightarrow OK$ là đường trung bình của $\\triangle SAC$.\\\\\nSuy ra $SK=KC$. Mà theo giả thiết ta có $SK=mKC$ suy ra $m=1$.\\\\\nVậy giá trị của biểu thức $m^2+2=3$.',
         '\\begin{tikzpicture}[scale=.6]\n\t\\def\\a{4}\n\t\\path \t(0:0) coordinate (A)\n\t\t\t++(0:\\a) coordinate (D)\n\t\t\t++(-130:.6*\\a) coordinate (C)\n\t\t\t($(A)+(C)-(D)$) coordinate (B)\n\t\t\t($(A)+(80:\\a)$) coordinate (S)\n\t\t\t($(S)!.5!(C)$) coordinate (K)\n\t(intersection of A--C and B--D) coordinate (O);\n\t\\draw[dashed] \t(B)--(A)--(D)\t(A)--(S)\t(A)--(C)\t(B)--(D)\t(O)--(K);\n\t\\draw\t(B)-- (C)--(D)\t(B)--(S)\t(C)--(S)\t(D)--(S);\n\t\\foreach \\x/\\g in {A/135,B/-135,C/-45,D/45,S/90,O/-90,K/10}\n\t\t\t\\fill[black] \t(\\x) circle (1pt)\n\t\t\t($(\\g:3mm)+(\\x)$) node {$\\x$};\t\n\\end{tikzpicture}'),
        ('Cho tứ diện đều $ABCD$ có cạnh bằng $2$ cm. Điểm $M$ là trung điểm của $AB$. Tính diện tích thiết diện của hình tứ diện cắt bởi mặt phẳng $\\left(P\\right)$ đi qua $M$ và song song với $AD$ và $AC$ (làm tròn kết quả đến hàng phần trăm).', '0,43',
         'Qua $M$ kẻ hai đường thẳng lần lượt song song với $AD$, $AC$ cắt $BD$ tại $N$ và cắt $BC$ tại $P$.\\\\\nThiết diện tạo bởi $\\left(P\\right)$ và tứ diện là tam giác đều $MNP$.\\\\\nTa có $MN=NP=PM=1$ cm. \\\\\nDo đó diện tích thiết diện là $S_{MNP}=\\dfrac{1^2.\\sqrt{3}}{4}=\\dfrac{\\sqrt{3}}{4}\\approx 0{,}43$ (cm$^2$).',
         '\\begin{tikzpicture}[scale=.8]\n\t\\def\\a{4}\n\t\\path \t(0:0) coordinate (B)\n\t\t\t++(0:\\a) coordinate (D)\n\t\t\t++(-120:.6*\\a) coordinate (C)\n\t\t\t($(B)+(70:\\a)$) coordinate (A)\n\t\t\t($(B)!.5!(A)$) coordinate (M)\n\t\t\t($(B)!.5!(D)$) coordinate (N)\n\t\t\t($(B)!.5!(C)$) coordinate (P);\n\t\\draw[dashed] \t(B)--(D)\t(M)--(N)--(P);\n\t\\draw\t(B)--(A)--(D) (A)--(C)\t(B)--(C)--(D)\t(P)--(M);\n\t\\foreach \\x/\\g in {A/90,B/180,C/-45,D/0,M/135,N/-50,P/-135}\n\t\t\t\\fill[black] \t(\\x) circle (1pt)\n\t\t\t($(\\g:3mm)+(\\x)$) node {$\\x$};\n\\end{tikzpicture}'),
        ('Cho hình chóp $S.ABCD$, đáy $ABCD$ là hình vuông cạnh $1$ cm, mặt bên $\\left(SAB\\right)$ là tam giác đều. Biết $SC=SD=\\sqrt{3}$ cm. Gọi $H,K$ lần lượt là trung điểm của $SA,SB$. Gọi $M$ là một điểm trên cạnh $AD$. Mặt phẳng $\\left(HKM\\right)$ cắt $BC$ tại $N$. Cho biết $\\left(HKMN\\right)$ là hình thang cân. Đặt $AM=x \\; \\left(0\\le x\\le 1\\right)$. Tìm $x$ để diện tích $HKMN$ là nhỏ nhất.', '0,25',
         'Ta có ngay $MN=1$ cm và $KH=\\dfrac{1}{2} AB=\\dfrac{1}{2}$.\\\\\nTrong tam giác $SAD$, ta có\n\\[\\cos \\widehat{SAD}=\\dfrac{SA^2+AD^2-SD^2}{2\\cdot SA\\cdot AD}=\\dfrac{1^2+1^2-3}{2\\cdot 1\\cdot 1}=-\\dfrac{1}{2}\n\\]\nTrong tam giác $HAM$, ta có \\[MH^2=AH^2+AM^2-2AH\\cdot AM\\cdot \\cos \\widehat{HAM}=\\dfrac{1}{4}+x^2-2\\cdot \\dfrac{1}{2}\\cdot x\\cdot \\left(-\\dfrac{1}{2} \\right)\\Rightarrow MH=\\dfrac{1}{2} \\sqrt{4x^2+2x+1}.\\]\nTrong hình thang cân $MNKH$, gọi $P$ là chân đường cao hạ từ $H$, ta có \\[HP=\\sqrt{MH^2-MP^2}=\\sqrt{MH^2-\\left(\\dfrac{MN-HK}{2} \\right)^2}=\\dfrac{1}{4} \\sqrt{16x^2-8x+3}.\\]\nSuy ra \\[S_{MNKH}=\\dfrac{1}{2} \\left(MN+KH\\right)HP=\\dfrac{1}{2} \\left(1+\\dfrac{1}{2} \\right).\\dfrac{1}{4} \\sqrt{16x^2-8x+3}=\\dfrac{3}{16} \\sqrt{16x^2-8x+3}.\\]\nTa có biến đổi $S_{MNKH}=\\dfrac{3}{16} \\sqrt{16x^2-8x+3}=\\dfrac{3}{16} \\sqrt{\\left(4x-1\\right)^2+2} \\ge \\dfrac{3\\sqrt{2}}{16}$.\\\\\nVậy $\\left(S_{MNKH} \\right)_{\\min}=\\dfrac{3\\sqrt{2}}{16}$ đạt được khi $x=\\dfrac{1}{4}=0{,}25$ (cm).',
         '\\begin{tikzpicture}[scale=.7,font=\\footnotesize]\n\t\\def\\a{4}\n\t\\path \t(0:0) coordinate (A)\n\t\t\t++(0:\\a) coordinate (D)\n\t\t\t++(-130:.65*\\a) coordinate (C)\n\t\t\t($(A)+(C)-(D)$) coordinate (B)\n\t\t\t($(A)+(100:.9*\\a)$) coordinate (S)\n\t\t\t($(A)!.5!(S)$) coordinate (H)\n\t\t\t($(B)!.5!(S)$) coordinate (K)\n\t\t\t($(A)!.65!(D)$) coordinate (M)\n\t\t\t($(B)!.65!(C)$) coordinate (N);\n\t\\draw[dashed] \t(B)--(A)--(D)\t(A)--(S)\t(N)--(M)--(H)--(K);\n\t\\draw\t(B)-- (C)--(D)\t(B)--(S)\t(C)--(S)\t(D)--(S)\t(N)--(K);\n\t\\foreach \\x/\\g in {A/45,B/-135,C/-45,D/45,S/90,H/45,K/180,M/45,N/-90}\n\t\t\t\\fill[black] \t(\\x) circle (1pt)\n\t\t\t($(\\g:3mm)+(\\x)$) node {$\\x$};\t\n\\end{tikzpicture}'),
        ("Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành. Gọi $C'$ là điểm trên cạnh $SC$ sao cho $\\dfrac{C'S}{C'C}=\\dfrac{1}{2}$, $M$ là điểm trên cạnh $SA$. Mặt phẳng $\\left(P\\right)$ qua $C'M$ và song song với $BC$. Khi $\\left(P\\right)$ cắt hình chóp theo thiết diện là hình bình hành thì tỉ số $\\dfrac{MA}{MS}$ bằng bao nhiêu.", '2',
         "Ta có \\begin{itemize}\n\\item $(P)\\parallel BC\\Rightarrow (P)\\cap (SBC)=d_1$ với $d_1$ qua $C'$ và song song $BC$.\n\\item $d_1\\cap SB=N;(P)\\cap (SAB)=MN$.\n\\item $(P)\\parallel BC\\Rightarrow (P)\\parallel AD\\Rightarrow (P)\\cap (SAD)=d_2$, với $d_2$ qua $M$ và $d_2\\parallel AD$, $d_2\\cap SD=P$.\n\\end{itemize}\nKhi đó $(P)$ cắt hình chóp $S.ABCD$ theo thiết diện là tứ giác $MNC'P$ có $C'N\\parallel MP$ nên thiết diện là hình thang.\\\\\nTa có $C'N\\parallel BC\\Rightarrow \\dfrac{SC'}{SC}=\\dfrac{C'N}{BC}=\\dfrac{1}{3} \\Rightarrow C'N=\\dfrac{1}{3} BC$.\\\\\nTứ giác $MNC'P$ là hình bình hành khi $MP=NC'=\\dfrac{1}{3} BC=\\dfrac{1}{3} AD\\Leftrightarrow \\dfrac{MP}{AD}=\\dfrac{1}{3}$.\n\\[MP\\parallel AD\\Rightarrow \\dfrac{SM}{SA}=\\dfrac{1}{3} \\Leftrightarrow \\dfrac{MA}{MS}=2.\n\\]",
         "\\begin{tikzpicture}[scale=.7,font=\\footnotesize]\n\t\t\t\t\\def\\a{4}\n\t\t\t\t\\path \t(0:0) coordinate (A)\n\t\t\t\t++(0:\\a) coordinate (D)\n\t\t\t\t++(-130:.6*\\a) coordinate (C)\n\t\t\t\t($(A)+(C)-(D)$) coordinate (B)\n\t\t\t\t($(A)+(100:\\a)$) coordinate (S)\n\t\t\t\t($(S)!1/3!(C)$) coordinate (C')\n\t\t\t\t($(S)!1/3!(A)$) coordinate (M)\n\t\t\t\t($(S)!1/3!(B)$) coordinate (N)\n\t\t\t\t($(S)!1/3!(D)$) coordinate (P);\n\t\t\t\t\\draw[dashed] \t(B)--(A)--(D)\t(A)--(S)\t(N)--(M)--(P);\n\t\t\t\t\\draw\t(B)-- (C)--(D)\t(B)--(S)\t(C)--(S)\t(D)--(S)\t(N)--(C')--(P);\n\t\t\t\t\\foreach \\x/\\g in {A/45,B/-135,C/-45,D/45,S/90,M/45,N/180,C'/0,P/45}\n\t\t\t\t\\fill[black] \t(\\x) circle (1pt)\n\t\t\t\t($(\\g:3mm)+(\\x)$) node {$\\x$};\t\n\t\t\t\\end{tikzpicture}"),
        ('Cho tứ diện $ABCD$. Gọi $M$ là một điểm bất kì trên cạnh $BC$ sao cho $BM=3MC$, $\\left(\\alpha\\right)$ là mặt phẳng qua $M$ và song song với $AB$ và $CD$, cắt các cạnh $BD$, $AD$, $AC$ lần lượt tại $N$, $P$, $Q$. Tính tỷ số $\\dfrac{MN}{PQ}$.', '1',
         'Ta có $\n\\left.\\begin{array}{l}\nA B \\parallel (\\alpha) \\\\\n(A B C) \\supset A B \\\\\n(A B C) \\cap(\\alpha)=M Q\n\\end{array}\\right\\}\\Rightarrow M Q \\parallel AB\\quad(1)\n$.\nTương tự, ta có $NP \\parallel AB\\quad(2)$.\\\\\nLại có\t\t$\\left.\\begin{array}{l}\nC D \\parallel (\\alpha) \\\\\n(A C D) \\supset C D \\\\\n(A C D) \\cap(\\alpha)=PQ\n\\end{array}\\right\\}\\Rightarrow PQ \\parallel CD\\quad(3)$\nTương tự, ta có $M N \\parallel C D\\quad(4)$\\\\\nTừ (1) và (2) suy ra $M Q \\parallel N P\\quad(5)$.\\\\\nTừ (3) và (4) suy ra $P Q \\parallel M N\\quad(6)$.\\\\\nTừ (5) và (6) suy ra $MNPQ$ là hình bình hành.\\\\\nSuy ra $\\dfrac{MN}{PQ}=1$.',
         '\\begin{tikzpicture}[line join = round, line cap = round,font=\\footnotesize,>=stealth,scale=1]\n\t\t\t\t\\path\n\t\t\t\t(0:0) coordinate (B)\n\t\t\t\t(70:3.5) coordinate (A)\n\t\t\t\t(0:5) coordinate (C)\n\t\t\t\t(-20:3.5) coordinate (D)\n\t\t\t\t($(B)!.6667!(C)$) coordinate (M)\n\t\t\t\t($(B)!.6667!(D)$) coordinate (N)\n\t\t\t\t($(D)!.3333!(A)$) coordinate (P)\n\t\t\t\t($(A)!.6667!(C)$) coordinate (Q)\n\t\t\t\t;\n\t\t\t\t\\draw (A)--(B)--(D)--(C)--cycle (A)--(D) (N)--(P)--(Q);\n\t\t\t\t\\draw[dashed] (B)--(C) (N)--(M)--(Q);\n\t\t\t\t\\foreach \\x/\\g in {A/90,B/180,D/-90,C/30,M/-50,N/-100,P/150,Q/66}\\draw[fill=black] (\\x) circle (.05)+(\\g:.3)node{$\\x$};\n\t\t\\end{tikzpicture}'),
        ('Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành và một điểm $M$ nằm trên cạnh $AD$ (giữa $A$ và $D$) sao cho $AD = 3MD$. Một mặt phẳng $(\\alpha)$ đi qua $M$, song song với $CD$ và $SA$, cắt $BC$, $SC$, $SD$ lần lượt tại $N$, $P$, $Q$. Với cạnh $CD = 9{,}3$ (cm) thì độ dài đoạn $PQ$ là bao nhiêu?', '6,2',
         'Ta có $MN$, $CD$, $PQ$ là ba giao tuyến của ba mặt phẳng $(ABCD)$, $(MNPQ)$, $(SCD)$.\\\\ Theo Định lý ba đường giao tuyến ta suy ra $MN \\parallel CD \\parallel PQ$.\\\\\nTheo tính chất song song, $SA \\parallel (\\alpha)$ nên $SA \\parallel MQ$, với $MQ$ là giao tuyến của $(\\alpha)$ với $(SAD)$.\\\\\nTheo Định lý Thales trong $\\triangle SAD$ và $\\triangle SCD$\\\\\n$\\dfrac{PQ}{CD} = \\dfrac{SQ}{SD} = \\dfrac{AM}{AD} = \\dfrac{2}{3} \\Rightarrow PQ = \\dfrac{2}{3} \\cdot 9{,}3 = 6{,}2$.',
         '\\begin{tikzpicture}[scale=0.5, font=\\footnotesize,line join=round, line cap=round, >=stealth]\n\t\t\t\\path \n\t\t\t(0,0) coordinate (A)\n\t\t\t++(-140:3) coordinate (B)\n\t\t\t++(0:8) coordinate (C)\n\t\t\t($(A)+(C)-(B)$) coordinate (D)\n\t\t\t($(A)+(1,6)$) coordinate (S)\n\t\t\t($(D)!1/3!(A)$) coordinate (M)\n\t\t\t($(C)!1/3!(B)$) coordinate (N)\n\t\t\t($(C)!1/3!(S)$) coordinate (P)\n\t\t\t($(D)!1/3!(S)$) coordinate (Q)\n\t\t\t;\n\t\t\t\\foreach \\i in{B,C,D}{\\draw (S)--(\\i);};\n\t\t\t\\draw (B)--(C)--(D) (N)--(P)--(Q);\n\t\t\t\\draw[dashed] (S)--(A)--(B) (A)--(D) (N)--(M)--(Q);\n\t\t\t\\foreach \\i/\\g in {A/-90,B/-90,C/-90,D/-90,S/90,M/-60,N/-90,P/180,Q/60}\n\t\t\t\\fill[black] (\\i) circle(1pt)+(\\g:3mm)node[scale=1]{$\\i$};\n\t\t\\end{tikzpicture}'),
        ('Cho hình chóp $S.ABCD$, đáy $ABCD$ là hình bình hành có $O$ là giao điểm của của $AC$ và $BD$, $AC=6$, $BD=8$; tam giác $SBD$ là tam giác đều. Gọi $I$ là điểm nằm trên doạn thẳng $AC$ sao cho $AI=x\\,(0<x<3)$, $(P)$ là mặt phẳng đi qua diểm $I$ và song song với mặt phẳng $(SBD)$. Diện tích của hình tạo bởi các đoạn giao tuyến của mặt phẳng $(P)$ với các mặt của hình chóp $S.ABCD$ bằng $\\dfrac{m^2x^2\\sqrt{3}}{n^2}$. Tính giá trị của biểu thức $P=m^2+n^2$.', '73',
         'Trong mặt phẳng $(ABCD)$, kẻ $MN$ đi qua $I$ và $MN\\parallel BD\\,(M\\in AB, N\\in AD)$.\\\\\nTrong mặt phẳng $(SAD)$, kẻ $IJ\\parallel SD\\,(J\\in SA)$.\\\\\nTrong mặt phẳng $(SAB)$ nối $JM$.\\\\\nKhi đó $(P)\\cap (SAB)=JM$, $(P)\\cap (SAD)=JN$, $(P)\\cap (ABCD)=MN$.\\\\\nDo đó các đoạn giao tuyến của mặt phẳng $(P)$ với các mặt của hình chóp $S.ABCD$ tạo thành tam giác $JMN$.\\\\\nTa có $\\triangle JMN\\backsim \\triangle SBD$ nên $\\triangle JMN$ là tam giác đều.\\\\\nKhi đó $MN\\parallel BD$, suy ra $\\dfrac{MN}{BD}=\\dfrac{AI}{AO}=\\dfrac{x}{3}\\Rightarrow MN=\\dfrac{8x}{3}$\\\\\n$\\Rightarrow S_{\\triangle JMN}=\\dfrac{8^2x^2\\sqrt{3}}{3^2}\\Rightarrow m^2=8^2$ và $n^2=3^2$.\\\\\nVậy $P=m^2+n^2=8^2+3^2=73$.',
         '\\begin{tikzpicture}[scale=1,line join=round,font=\\footnotesize ,line cap=round,thick]\n\t\t\\coordinate (A) at (0,0);\n\t\t\\coordinate (B) at (-2,-2);\n\t\t\\coordinate (D) at (5,0);\n\t\t\\coordinate (C) at ($(B)+(D)-(A)$);\n\t\t\\coordinate (S) at ($(A)+(1,4)$);\n\t\\path ($(A)!0.5!(C)$) coordinate (O) ;\t\n\t\\path ($(A)!0.4!(O)$) coordinate (I) ;\n\t\\path ($(A)!0.4!(B)$) coordinate (M) ;\n\t\\path ($(A)!0.4!(D)$) coordinate (N) ;\n\t\\path ($(S)!0.6!(A)$) coordinate (J) ;\n\t\t\\draw(S)--(B) (S)--(C) (S)--(D) (B)--(C)--(D);\n\t\t\\draw[dashed,thin](S)--(A) (A)--(B) (A)--(D)(A)--(C)(B)--(D) (M)--(N)--(J)--cycle;\n\t\t\\foreach \\i/\\g in {S/90,A/45,B/-90,C/-90,D/0,O/-90,M/180,N/-90,J/45,I/-90}{\\draw[fill=black](\\i) circle (1pt) ($(\\i)+(\\g:3mm)$) node[scale=1]{$\\i$};}\n\t\\end{tikzpicture}'),
    ]
    cau = ""
    for i in _chon_chi_muc(len(MAU), socau):
        hoi, dap, giai, hinh = MAU[i]
        cau += MC_SA_answer_const(hoi, dap, _cd_nhieu_so(dap), giai, hinh or 0, 0, 2)
    return cau


def L11_C4_B13_NB062_MC_A_02(socau, dang=1):
    """Trắc nghiệm - 3 câu từ ngân hàng cố định (CD001, CD002, CD003)."""
    MAU = [
        ('Tìm khẳng định {\\bfseries sai} trong các khẳng định sau đây?', 'Nếu mặt phẳng $(P)$ có chứa hai đường thẳng phân biệt và hai đường thẳng đó cùng song song song với mặt phẳng $(Q)$ thì mặt phẳng $(P)$ song song với mặt phẳng $(Q)$', ['Nếu hai mặt phẳng song song cùng cắt mặt phẳng thứ ba thì hai giao tuyến tạo thành song song với nhau', 'Ba mặt phẳng đôi một song song chắn trên hai đường thẳng chéo nhau những đoạn thẳng tương ứng tỉ lệ', 'Nếu mặt phẳng $(P)$ song song với mặt phẳng $(Q)$ thì mọi đường thẳng nằm trên mặt phẳng $(P)$ đều song song với mặt phẳng $(Q)$'],
         "``Nếu mặt phẳng $(P)$ có chứa hai đường thẳng phân biệt và hai đường thẳng đó cùng song song song với mặt phẳng $(Q)$ thì mặt phẳng $(P)$ song song với mặt phẳng $(Q)$'' là mệnh đề sai khi hai đường thẳng đó song song với nhau.",
         ''),
        ('Cho hai mặt phẳng song song $\\left( P \\right)$ và $\\left( Q \\right)$, mệnh đề nào sau đây \\textbf{sai}?', 'Nếu một đường thẳng nằm trên $\\left( P \\right)$ thì nó song song với mọi đường thẳng nằm trên $\\left( Q \\right)$', ['Mọi đường thẳng nằm trên $\\left( P \\right)$ đều song song với $\\left( Q \\right)$', 'Nếu một mặt phẳng cắt mặt phẳng $\\left( P \\right)$ thì nó cắt mặt phẳng $\\left( Q \\right)$', 'Nếu một đường thẳng cắt mặt phẳng $\\left( P \\right)$ thì nó cắt mặt phẳng $\\left( Q \\right)$'],
         'Mệnh đề sai là: \\lq\\lq Nếu một đường thẳng nằm trên $\\left( P \\right)$ thì nó song song với mọi đường thẳng nằm trên $\\left( Q \\right)$\\rq\\rq.',
         ''),
        ('Trong các mệnh đề sau. Mệnh đề đúng là', 'Hai mặt phẳng được gọi là song song với nhau nếu chúng không có điểm chung', ['Hai mặt phẳng được gọi là song song với nhau nếu chúng có một điểm chung', 'Hai mặt phẳng được gọi là song song với nhau nếu chúng có hai điểm chung', 'Hai mặt phẳng được gọi là song song với nhau nếu chúng có vô số điểm chung'],
         'Mệnh đề đúng là: \\lq\\lq Hai mặt phẳng được gọi là song song với nhau nếu chúng không có điểm chung \\rq\\rq.',
         ''),
    ]
    cauTN = ""
    for i in _chon_chi_muc(len(MAU), socau):
        hoi, dung, nhieu, giai, hinh = MAU[i]
        cauTN += MC_SA_answer_text(hoi, dung, list(nhieu), giai, hinh or 0, 0, dang)
    return cauTN


def L11_C4_B13_TH064_MC_A_02(socau, dang=1):
    """Trắc nghiệm - 4 câu từ ngân hàng cố định (CD001, CD002, CD003, CD004)."""
    MAU = [
        ("Cho hình hộp $ABCD.A{B}'C{D}'$ có hình vẽ dưới đây.\nMặt phẳng $\\left( AB'D' \\right)$ song song với mặt phẳng nào trong các mặt phẳng sau đây?", "$\\left( BC'D \\right)$", ['$\\left( BCA \\right)$', '$\\left( ACC \\right)$', '$\\left( BDA \\right)$'],
         "Ta có $\\left( AB'D' \\right)\\parallel\\left( BC'D \\right)$.",
         "\\begin{tikzpicture}[line join = round, line cap = round,font=\\footnotesize,>=stealth,scale=1]\n\t\t\t\\coordinate (D) at (0,0);\n\t\t\t\\coordinate (C) at (3,0);\n\t\t\t\\coordinate (A) at (1,1);\n\t\t\t\\coordinate (B) at ($(A)+(C)-(D)$);\t\n\t\t\t\\coordinate (D') at (1,3);\n\t\t\t\\coordinate (C') at (4,3);\n\t\t\t\\coordinate (A') at (2,4);\n\t\t\t\\coordinate (B') at ($(A')+(C')-(D')$);\n\t\t\t\\draw (B')--(B)--(C)--(D)--(D') (A')--(B')--(C')--(D')--(A') (C)--(C');\n\t\t\t\\draw[dashed,thin] (B)--(A)--(D) (A')--(A);\n\t\t\t\\foreach \\i/\\g in {A'/90,B'/90,C'/0,D'/180,A/180,B/0,C/-90,D/-90}{\\draw[fill=black](\\i) circle (1pt) ($(\\i)+(\\g:3mm)$) node[scale=1]{$\\i$};}\n\t\t\\end{tikzpicture}"),
        ("Cho hình hộp chữ nhật $ABCD.A'B'C'D'$ như hình. Mệnh đề nào sau đây là \\textbf{sai}?", "$AB \\parallel A'C'$", ['$AB \\parallel CD$', "$AB \\parallel C'D'$", "$AB \\parallel A'B'$"],
         "Rõ ràng là $AB$ không song song với $A'C'$.",
         "\\begin{tikzpicture}[scale=0.6, font=\\footnotesize,line join=round, line cap=round, >=stealth]\n\t\t\t\\path \n\t\t\t(0,0) coordinate (A)\n\t\t\t++(-130:3) coordinate (B)\n\t\t\t++(0:6) coordinate (C)\n\t\t\t($(A)+(C)-(B)$) coordinate (D)\n\t\t\t($(A)!1/2!(C)$) coordinate (O)\n\t\t\t;\n\t\t\t\\foreach \\i in {A,B,C,D}{\n\t\t\t\t\\coordinate (\\i') at ($(\\i)+(0,4)$);\n\t\t\t}\n\t\t\t\\draw (A')--(B')--(C')--(D')--cycle;\n\t\t\t\\draw (B)--(B') (C)--(C') (D)--(D')  (B)--(C)--(D) (A')--(C');\n\t\t\t\\draw[dashed,thin](B)--(A)--(A') (C)--(A)--(D);\n\t\t\t\\foreach \\i/\\g in {A'/90,B'/90,C'/90,D'/90,A/-90,B/-90,C/-90,D/-90}\n\t\t\t\\fill[black] (\\i) circle(1pt)+(\\g:5mm)node[scale=1]{$\\i$};\n\t\t\\end{tikzpicture}"),
        ("Cho hình hộp $ABCD.A'B'C'D'$. Mặt phẳng $(AB'D')$ song song với mặt phẳng nào sau đây?", "$(C'BD)$", ["$(BA'C')$", "$(BDA')$", "$(ACD')$"],
         "Ta có $\\heva{&B'D'\\parallel BD\\\\&BD\\subset (C'BD)}\\Rightarrow B'D'\\parallel (C'BD)$.\\\\\nMặt khác $\\heva{&AB'\\parallel C'D\\\\&C'D\\subset (C'BD)}\\Rightarrow AB'\\parallel (C'BD)$.\\\\\nMà $\\heva{&B'D',AB'\\subset (AB'D')\\\\&B'D'\\cap AB'=B'}$.\\\\\nVậy $(AB'D')\\parallel ((C'BD))$.",
         "\\begin{tikzpicture}[scale=1,line join=round,font=\\footnotesize ,line cap=round,>=stealth,thick]\n\t\\def\\a{3.5}\n\t\\def\\h{4.5}\n\t\\path \t(0:0) coordinate (A)\n\t++(0:\\a) coordinate (D)\n\t++(-130:\\a/2) coordinate (C)\n\t($(A)+(C)-(D)$) coordinate (B)\t\n\t($(A)!0.45!(C)$) coordinate (H)\n\t($(H)+(90:\\h)$) coordinate (A')\n\t($(A')+(C)-(A)$) coordinate (C')\n\t($(C')+(B)-(C)$) coordinate (B')\n\t($(A')+(D)-(A)$) coordinate (D');\n\t\\draw[dashed,thick] \t(B)--(A)--(D)\t(A)--(A') (D')--(A)--(B') (B)--(D);\n\t\\draw[thick] (B')--(D')\t(C)--(C') \t(D)--(D') \t(B)--(B')  (B)--(C)--(D) (A')--(B')--(C')--(D')--cycle (D)--(C')--(B);\n\t\\foreach \\x/\\g in {A/180,B/180,C/0,D/0,A'/180,B'/180,C'/0,D'/0}\n\t\\fill[black] \t(\\x) circle (1pt)\n\t($(\\g:4mm)+(\\x)$) node {$\\x$};\n\n\\end{tikzpicture}"),
        ('Quan hệ song song trong không gian có tính chất nào trong các tính chất sau?', 'Nếu hai mặt phẳng $(P)$ và $(Q)$ song song với nhau thì mọi đường thẳng nằm trong $(P)$ đều song song với $(Q)$', ['Nếu hai mặt phẳng $(P)$ và $(Q)$ song song với nhau thì mọi đường thẳng nằm trong $(P)$ đều song song với mọi đường thẳng nằm trong $(Q)$', 'Nếu hai đường thẳng song song với nhau lần lượt nằm trong hai mặt phẳng phân biệt $(P)$ và $(Q)$ thì $(P)$ và $(Q)$ song song với nhau', 'Qua một điểm nằm ngoài mặt phẳng cho trước ta vẽ được một và chỉ một đường thẳng song song với mặt phẳng cho trước đó'],
         'Ta thấy tính chất\n\\begin{itemize}\n\\item Nếu hai mặt phẳng $(P)$ và $(Q)$ song song với nhau thì mọi đường thẳng nằm trong $(P)$ đều song song với $(Q)$ là đúng.\n\\item Nếu hai mặt phẳng $(P)$ và $(Q)$ song song với nhau thì mọi đường thẳng nằm trong $(P)$ đều song song với mọi đường thẳng nằm trong $(Q)$ là sai vì có thể xảy ra hai đường thẳng chéo nhau.\n\\item Nếu hai đường thẳng song song với nhau lần lượt nằm trong hai mặt phẳng phân biệt $(P)$ và $(Q)$ thì $(P)$ và $(Q)$ song song với nhau là sai theo tính chất thì phải là hai đường thẳng cắt nhau.\n\\item Qua một điểm nằm ngoài mặt phẳng cho trước ta vẽ được một và chỉ một đường thẳng song song với mặt phẳng cho trước đó là sai vì có thể vẽ được vô số các đường thẳng.\n\\end{itemize}',
         ''),
    ]
    cauTN = ""
    for i in _chon_chi_muc(len(MAU), socau):
        hoi, dung, nhieu, giai, hinh = MAU[i]
        cauTN += MC_SA_answer_text(hoi, dung, list(nhieu), giai, hinh or 0, 0, dang)
    return cauTN


def L11_C4_B13_TH065_SA_A_02(socau, dang=2):
    """Trả lời ngắn - 4 câu từ ngân hàng cố định (CD001, CD002, CD003, CD004); đáp số ≤ 4 ký tự."""
    MAU = [
        ("Trong hình hộp $ABCD.A'B'C'D'$, các đường thẳng $AC'$, $BD'$, $CA'$ cùng đi qua điểm $I$. Tính tỉ số  $\\dfrac{IB'}{ID}$.", '1',
         "Trong hình hộp, các đường chéo $AC'$, $BD'$, $CA'$ và $DB'$ đồng quy tại tâm $I$ là trung điểm của mỗi đường.\\\\\nVậy $\\dfrac{IB'}{ID}=1$.",
         "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round,>=stealth]\n\\path (-0.7,2.5) coordinate (h) (0,0)coordinate (B)++(2.2,0) coordinate (C)++(1,0.8) coordinate (D) ($(B)+(D)-(C)$) coordinate (A);\n\\foreach \\p in {A,B,C,D}\\path ($(\\p)+(h)$) coordinate (\\p');\n\\path (barycentric cs:A=1,C'=1) coordinate (I);\n\\draw (A')--(B')--(B)--(C)--(D)--(D')--cycle (B')--(C')--(D') (C)--(C');\n\\draw[dashed] (D')--(B)--(A)--(D)--(B') (C')--(A)--(A')--(C);\n\\foreach \\p/\\g in {A/45,B/240,C/-60,D/0,A'/90,B'/180,C'/90,D'/45,I/10} \\fill[black] (\\p) circle(1pt)+(\\g:0.3) node{$\\p$};\n\\end{tikzpicture}"),
        ('Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình thang với $AD$ là đáy lớn và $AD=2BC$. Gọi $M$, $N$ lần lượt là trung điểm của $SA$ và $AD$. Biết mặt phẳng $(\\alpha)$ đi qua $MN$ và song song với $(SCD)$ cắt cạnh $BC$ tại điểm $E$. Tính tỉ số $\\dfrac{CE}{CB}$.', '1',
         'Ta có $(\\alpha)\\cap (ABCD)=NE$, $(SCD)\\cap (ABCD)=CD$ và $(\\alpha)\\parallel (SCD)$ nên $NE\\parallel CD$.\\\\\nTheo đề bài thì $ND\\parallel BC$.\\\\\nDo đó $NECD$ là hình bình hành. Suy ra $$CE=ND=\\dfrac{1}{2}AD=BC.$$\nVậy $E\\equiv B$ và $\\dfrac{CE}{CB}=1$.',
         '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round,>=stealth]\n\\path (0,0)coordinate (B)++(2,0) coordinate (C)++(1.3,1) coordinate (D) ($(B)+(D)-(C)$) coordinate (a) (barycentric cs:a=-2,D=1) coordinate (A) (1,2.5) coordinate (h) ($(A)+(h)$) coordinate (S) (barycentric cs:S=1,A=1) coordinate (M) (barycentric cs:D=1,A=1) coordinate (N);\n\\draw (S)--(A)--(B)--(C)--(D)--cycle (M)--(B)--(S)--(C);\n\\draw[dashed] (A)--(D) (M)--(N)--(B);\n\\foreach \\p/\\g in {A/150,B/240,C/-60, D/0, S/90,M/150,N/-90} \\fill[black] (\\p) circle(1pt)+(\\g:0.3) node{$\\p$};\n\\end{tikzpicture}'),
        ('Cho hình chóp $S.ABCD$, có đáy $ABCD$ là hình bình hành tâm $O$. Gọi $M$, $N$, $E$ lần lượt là trung điểm của $SA$, $SD$ và $AB$.\nGọi $F$ là một điểm thuộc $ON$. Đường thẳng $AF$ cắt mặt phẳng $(SBC)$ tại $G$. Tính tỉ số $\\dfrac{AF}{AG}$.', '0,5',
         'Ta có $MN$ là đường trung bình của tam giác $SAD$ nên $MN\\parallel AD\\parallel BC\\Rightarrow MN\\parallel (SBC)$.\\\\\nTương tự, $ME\\parallel (SBC)$.\\\\\nSuy ra $(MNE)\\parallel (SBC)$.\\\\\nTa có $OE$ cũng là đường trung bình của tam giác $ABD$ nên $OE\\parallel AD\\parallel MN$. Do đó $OE\\subset (MNE)$ hay $(MNE)\\equiv (MNOE)$.\n\\noindent\nNhư thế $EF\\subset (MNOE)\\parallel (SBC)$ nên $EF\\parallel (SBC)$.\\\\\nTa có $(AEF)\\cap (SBC)=BG$ nên $EF\\parallel BG\\Rightarrow\\dfrac{AF}{AG}=\\dfrac{AE}{AB}=0{,}5$.',
         '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round,>=stealth]\n\\path (0,0)coordinate (B)++(3,0) coordinate (C)++(1.5,1) coordinate (D) ($(B)+(D)-(C)$) coordinate (A) (-0.5,2.5) coordinate (h) ($(A)+(h)$) coordinate (S) (barycentric cs:S=1,A=1) coordinate (M) (barycentric cs:S=1,D=1) coordinate (N) (barycentric cs:B=1,A=1) coordinate (E) (barycentric cs:C=1,A=1) coordinate (O) ($(O)!0.6!(N)$) coordinate (F);\n\\draw (S)--(B)--(C)--(D)--cycle (S)--(C);\n\\draw[dashed] (S)--(A)--(B) (C)--(A)--(D)--(B) (M)--(N)--(O)--(E)--(M);\n\\foreach \\p/\\g in {A/150,B/240,C/-60, D/0, S/90,M/150,N/30,E/150,F/0,O/-90} \\fill[black] (\\p) circle(1pt)+(\\g:0.3) node{$\\p$};\n\\end{tikzpicture}'),
        ("Cho hình hộp $ABCD.A'B'C'D'$ có $M$, $N$, $P$ lần lượt là trung điểm của $A'B'$, $BC$, $DD'$. Gọi $E$, $F$, $G$ lần lượt là giao điểm của $AC'$ với các mặt phẳng $(A'BD)$, $(MNP)$, $(CB'D')$. Tính tỉ số $\\dfrac{EG}{EF}$.", '2',
         "Gọi $H$, $I$ lần lượt là trung điểm của $B'C$ và $B'D$.\\\\\nTa có $HN$ là đường trung bình của tam giác $CBB'$ nên $HN\\parallel BB'\\parallel DD'$ và $$HN=\\dfrac{1}{2}BB'=\\dfrac{1}{2}DD'=D'P.$$\nSuy ra $PNHD'$ là hình bình hành. Do đó $$PN\\parallel D'H\\Rightarrow PN\\parallel (CB'D').$$\\noindent\nChứng minh tương tự, $MN\\parallel (CB'D')$.\\\\\nDo đó $(MNP)\\parallel (CB'D')$.\\\\\nTa cũng chứng minh được $(MNP)\\parallel (A'BD)$.\\\\\nBa mặt phẳng $(A'BD)$, $(MNP)$, $(CB'D')$ song song với nhau nên chắn trên các đường thẳng $A'B'$ và $AC'$ những đoạn thẳng tương ứng tỉ lệ. Tức là $$\\dfrac{EG}{A'B'}=\\dfrac{EF}{A'M}\\Rightarrow\\dfrac{EG}{EF}=\\dfrac{A'B'}{A'M}=2.$$",
         "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round,>=stealth]\n\\path (-0.8,3) coordinate (h) (0,0)coordinate (D)++(3.5,0) coordinate (C)++(1.3,1) coordinate (B) ($(D)+(B)-(C)$) coordinate (A);\n\\foreach \\p in {A,B,C,D}\\path ($(\\p)+(h)$) coordinate (\\p');\n\\path (barycentric cs:A'=1,B'=1) coordinate (M) (barycentric cs:C=1,B=1) coordinate (N) (barycentric cs:D=1,D'=1) coordinate (P) (barycentric cs:C=1,B'=1) coordinate (H) (barycentric cs:B'=1,D'=1) coordinate (I);\n\\draw (A')--(D')--(D)--(C)--(B)--(B')--cycle (B')--(D')--(C')--(B')--(C)--(C') (D')--(C) (H)--(N);\n\\draw[dashed] (D)--(A)--(B) (C')--(A)--(A')  (M)--(N)--(P)--(M) (D')--(H) (C)--(I);\n\\foreach \\p/\\g in {A/180,D/240,C/-60,B/0,A'/90,D'/180,C'/135,B'/45,M/90,N/-30,P/180,H/30,I/90} \\fill[black] (\\p) circle(1pt)+(\\g:0.3) node{$\\p$};\n\\end{tikzpicture}"),
    ]
    cau = ""
    for i in _chon_chi_muc(len(MAU), socau):
        hoi, dap, giai, hinh = MAU[i]
        cau += MC_SA_answer_const(hoi, dap, _cd_nhieu_so(dap), giai, hinh or 0, 0, 2)
    return cau


def L11_C4_B13_TH066_MC_A_02(socau, dang=1):
    """Trắc nghiệm - 5 câu từ ngân hàng cố định (CD001, CD002, CD003, CD004, CD005)."""
    MAU = [
        ("Cho hình hộp $ABCD.A'B'C'D'$. Mệnh đề nào sau đây \\textbf{sai}?", "$(ABA')\\parallel(CB'D')$", ["$\\left(BA'C'\\right)\\parallel\\left(ACD'\\right)$", "$\\left(ADD'A'\\right)\\parallel\\left(BCC'B'\\right)$", "$\\left(BA'D\\right)\\parallel\\left(CB'D'\\right)$"],
         "Ta có\\\\\n\\begin{itemize}\n\\item $\\heva{& BA'\\parallel CD' \\\\ & A'C'\\parallel AC }$$\\Rightarrow (BA'C')\\parallel(ACD')$.\n\\item $\\heva{& AD\\parallel BC \\\\ & AA'\\parallel BB' }$$\\Rightarrow (ADD'A')\\parallel(BCC'B')$.\n\\item $\\heva{& BD\\parallel B'D' \\\\ & A'D\\parallel B'C }$$\\Rightarrow (BA'D)\\parallel(CB'D')$.\n\\end{itemize}\nMặt khác $B'\\in (ABA')\\cap (CB'D') $ nên D sai.",
         "\\begin{tikzpicture}[scale=0.6, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n\t\t\t\t\\def\\bc{4} \n\t\t\t\t\\def\\ba{2} \n\t\t\t\t\\def\\h{4} \n\t\t\t\t\\def\\gocB{35} \n\t\t\t\t\\coordinate[label=below left:$B$] (B) at (0,0);\n\t\t\t\t\\coordinate[label=above left:$A$] (A) at (\\gocB:\\ba);\n\t\t\t\t\\coordinate[label=below:$C$] (C) at (\\bc,0);\n\t\t\t\t\\coordinate[label=right:$D$] (D) at ($(C)-(B)+(A)$);\n\t\t\t\t\\coordinate (H) at ($(B)!0.4!(D)$); \n\t\t\t\t\\coordinate[label=above left:$A'$] (A') at ($(H)+(90:\\h)$);\n\t\t\t\t\\coordinate[label=left:$B'$] (B') at ($(B)-(A)+(A')$);\n\t\t\t\t\\coordinate[label=below right:$C'$] (C') at ($(C)-(A)+(A')$);\n\t\t\t\t\\coordinate[label=right:$D'$] (D') at ($(D)-(A)+(A')$);\n\t\t\t\t\\draw (B')--(B)--(C)--(D)--(D')--(A')--(B')--(C')--(D') (C)--(C');\n\t\t\t\t\\draw[dashed] (A)--(D) (A')--(A)--(B);\n\t\t\t\t\\foreach \\diem in {A,B,C,D,A',B',C',D'}\t\\fill (\\diem)circle(1.5pt);\n\t\t\t\\end{tikzpicture}"),
        ("Cho hình hộp $ABCD.A'B'C'D'$. Trong các khẳng định sau, khẳng định nào \\textbf{sai}?", "$(BDD')\\parallel (ACC')$", ["$(ABCD) \\parallel (A'B'C'D')$", "$(AA'D')\\parallel (BCC')$", "$(ABB')\\parallel (CDC')$"],
         "Khẳng định ``$(BDD')\\parallel (ACC')$''\tsai vì hai mặt phẳng này có điểm chung là $O$ với $O=AC\\cap BD$.",
         "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n\t\t\t\t\\def\\bc{4} \n\t\t\t\t\\def\\ba{2} \n\t\t\t\t\\def\\h{4} \n\t\t\t\t\\def\\gocB{35} \n\t\t\t\t\\coordinate[label=below left:$B$] (B) at (0,0);\n\t\t\t\t\\coordinate[label=above left:$A$] (A) at (\\gocB:\\ba);\n\t\t\t\t\\coordinate[label=below:$C$] (C) at (\\bc,0);\n\t\t\t\t\\coordinate[label=right:$D$] (D) at ($(C)-(B)+(A)$);\n\t\t\t\t\\coordinate (H) at ($(B)!0.4!(D)$); \n\t\t\t\t\\coordinate[label=above left:$A'$] (A') at ($(H)+(90:\\h)$);\n\t\t\t\t\\coordinate[label=left:$B'$] (B') at ($(B)-(A)+(A')$);\n\t\t\t\t\\coordinate[label=below right:$C'$] (C') at ($(C)-(A)+(A')$);\n\t\t\t\t\\coordinate[label=right:$D'$] (D') at ($(D)-(A)+(A')$);\n\t\t\t\t\\draw (B')--(B)--(C)--(D)--(D')--(A')--(B')--(C')--(D') (C)--(C') (A')--(C') (B')--(D');\n\t\t\t\t\\draw[dashed] (C)--(A)--(D)--(B) (A')--(A)--(B) (A)--(C) (B)--(D);\n\t\t\t\t\\foreach \\diem in {A,B,C,D,A',B',C',D'}\t\\fill (\\diem)circle(1.5pt);\n\t\t\t\\end{tikzpicture}"),
        ("Cho hình hộp $ABCD.A'B'C'D'$. Gọi $O$, $O'$ lần lượt là tâm của hai đáy $ABCD$ và $A'B'C'D'$. Mệnh đề nào sau đây \\textbf{sai}?", "$(BA'D')\\parallel(ADC')$", ["$(ABB')\\parallel(CDD')$", "$(B'AC)\\parallel(DA'C')$", "$(ABO')\\parallel(OC'D')$"],
         "Ta thấy $AB'\\cap A'B$, mà $(BA'D')\\equiv (CBA'D')$ và $(ADC')\\equiv (ADC'B')$ nên hai mặt này cắt nhau.",
         "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n\t\t\t\t\\def\\bc{4} \n\t\t\t\t\\def\\ba{2} \n\t\t\t\t\\def\\h{4} \n\t\t\t\t\\def\\gocB{35} \n\t\t\t\t\\coordinate[label=below left:$B$] (B) at (0,0);\n\t\t\t\t\\coordinate[label=above left:$A$] (A) at (\\gocB:\\ba);\n\t\t\t\t\\coordinate[label=below:$C$] (C) at (\\bc,0);\n\t\t\t\t\\coordinate[label=right:$D$] (D) at ($(C)-(B)+(A)$);\n\t\t\t\t\\coordinate (H) at ($(B)!0.4!(D)$); \n\t\t\t\t\\coordinate[label=above left:$A'$] (A') at ($(H)+(90:\\h)$);\n\t\t\t\t\\coordinate[label=left:$B'$] (B') at ($(B)-(A)+(A')$);\n\t\t\t\t\\coordinate[label=below right:$C'$] (C') at ($(C)-(A)+(A')$);\n\t\t\t\t\\coordinate[label=right:$D'$] (D') at ($(D)-(A)+(A')$);\n\t\t\t\t\\coordinate[label=below:$O$] (O) at ($(A)!0.5!(C)$);\n\t\t\t\t\\coordinate[label=above:$O'$] (O') at ($(A')!0.5!(C')$);\n\t\t\t\t\\draw (B')--(B)--(C)--(D)--(D')--(A')--(B')--(C')--(D') (C)--(C') (A')--(C') (B')--(D');\n\t\t\t\t\\draw[dashed] (C)--(A)--(D)--(B) (A')--(A)--(B) (A)--(C) (B)--(D);\n\t\t\t\t\\foreach \\diem in {A,B,C,D,A',B',C',D',O,O'}\t\\fill (\\diem)circle(1.5pt);\n\t\t\t\\end{tikzpicture}"),
        ("Cho hình lăng trụ $ABC.A'B'C'$ (như hình vẽ)\nLấy các điểm $D$, $E$, $F$ lần lượt là trung điểm của $AA'$, $BB'$, $CC'$ và điểm $G$ là trọng tâm của tam giác $ABC$. Mệnh đề nào sau đây đúng?", "$(DB'C')\\parallel (AEF)$", ["$(DEB)\\parallel (A'B'F)$", '$(EFG)\\parallel (BCD)$', "$(DEG)\\parallel (A'B'C)$"],
         "Ta có các tứ giác $B'C'FE$; $B'DAE$ là hình bình hành nên $B'C'\\parallel (AEF)$ và\\\\ $B'D\\parallel (AEF)$$\\Rightarrow (DB'C')\\parallel (AEF)$.",
         "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n\t\t\t\t\\def\\ac{4} \n\t\t\t\t\\def\\ab{2} \n\t\t\t\t\\def\\ben{5} \n\t\t\t\t\\def\\gocnghieng{75} \n\t\t\t\t\\def\\gocA{50} \n\t\t\t\t\\coordinate[label=left:$A$] (A) at (0,0);\n\t\t\t\t\\coordinate[label=right:$C$] (C) at (\\ac,0);\n\t\t\t\t\\coordinate[label=below left:$B$] (B) at (-\\gocA:\\ab);\n\t\t\t\t\\coordinate[label=left:$A'$] (A') at ($(A)+(\\gocnghieng:\\ben)$);\n\t\t\t\t\\coordinate[label=below left:$B'$] (B') at ($(B)-(A)+(A')$);\n\t\t\t\t\\coordinate[label=right:$C'$] (C') at ($(C)-(A)+(A')$);\n\t\t\t\t\\coordinate[label=left:$D$] (D) at ($(A)!0.5!(A')$);\n\t\t\t\t\\coordinate[label=below left:$E$] (E) at ($(B)!0.5!(B')$);\n\t\t\t\t\\coordinate[label=above right:$F$] (F) at ($(C)!0.5!(C')$);\n\t\t\t\t\\coordinate (M) at ($(C)!0.5!(B)$);\n\t\t\t\t\\coordinate[label=below:$G$] (G) at ($(A)!2/3!(M)$);\n\t\t\t\t\n\t\t\t\t\\draw (A')--(A)--(B)--(C)--(C')--(A')--(B')--(C') (B)--(B') (D)--(E)--(F);\n\t\t\t\t\\draw[dashed] (A)--(C) (D)--(F) (A)--(M);\n\t\t\t\t\\foreach \\diem in {A,B,C,A',B',C',D,E,F,M,G} \\fill (\\diem)circle(1.5pt);\n\t\t\t\\end{tikzpicture}"),
        ("Cho hình lập phương $ABCD.A'B'C'D'$. Chọn khẳng định đúng.", "$\\left(ABCD\\right)\\parallel \\left(A'B'D'\\right)$", ["$\\left(A'D'C\\right)\\parallel \\left(ABCD\\right)$", "$\\left(D'C'A\\right)\\parallel \\left(ABCD\\right)$", "$\\left(BCC'B'\\right)\\parallel \\left(ABCD\\right)$"],
         "Dựa vào hình vẽ của hình lập phương, ta có $\\left(ABCD\\right)\\parallel \\left(A'B'D'\\right)$.",
         "\\begin{tikzpicture}[scale=.7,line cap=round,line join=round,font=\\footnotesize,>=stealth]\n\t\t\t\\path (0,0) coordinate (A)++(0:3) coordinate (B)++(-130:2)coordinate (C)\n\t\t\t($(A)!.5!(C)$) coordinate (O) \n\t\t\t($(O)!-1!(B)$) coordinate (D);\n\t\t\t\\begin{scope}[yshift=3cm]\n\t\t\t\t\\path (0,0) coordinate (A')++(0:3) coordinate (B')++(-130:2)coordinate (C')\n\t\t\t\t($(A')!.5!(C')$) coordinate (O')\n\t\t\t\t($(O')!-1!(B')$) coordinate (D');\n\t\t\t\\end{scope}\n\t\t\t\\draw (D)--(C)--(B)--(B')--(A')--(D')--cycle\n\t\t\t(D')--(C')--(B') (C')--(C) (A')--(C') (B')--(D');\n\t\t\t\\draw[dashed] (D)--(A)--(A') (A)--(B)--(D) (A)--(C);\n\t\t\t\\foreach \\a/\\b in {A/180,B/0,C/-30,D/200,O/-90,A'/90,B'/50,C'/90,D'/170,O'/90}{\n\t\t\t\t\\fill[draw=black] (\\a)circle(.7pt) ($(\\a)+(\\b:2mm)$)node[scale=.7]{$\\a$};\n\t\t\t}\n\t\t\\end{tikzpicture}"),
    ]
    cauTN = ""
    for i in _chon_chi_muc(len(MAU), socau):
        hoi, dung, nhieu, giai, hinh = MAU[i]
        cauTN += MC_SA_answer_text(hoi, dung, list(nhieu), giai, hinh or 0, 0, dang)
    return cauTN


def L11_C4_B13_VD067_MC_A_02(socau, dang=1):
    """Trắc nghiệm - 12 câu từ ngân hàng cố định (CD001, CD002, CD003, CD004, CD005, CD006, CD007, CD008, CD009, CD010, CD011, CD012)."""
    MAU = [
        ('Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành. Gọi $M$, $N$, $K$ lần lượt là trung điểm các cạnh $AB$, $BC$, $SB$. Chọn khẳng định đúng trong các khẳng định dưới đây.', '$\\left(MNK\\right)\\parallel \\left(SAC\\right)$', ['$\\left(MNK\\right)\\parallel \\left(SAD\\right)$', '$\\left(MNK\\right)\\parallel \\left(SCD\\right)$', '$\\left(MNK\\right)\\parallel \\left(SAB\\right)$'],
         'Ta có $MK$ là đường trung bình của tam giác $SAB$ nên $MK\\parallel SA$. \\hfill $(1)$\\\\\nTa có $NK$ là đường trung bình của tam giác $SBC$ nên $NK\\parallel SC$. \\hfill $(1)$\\\\\nTừ $(1)$ và $(2)$ suy ra $\\left(MNK\\right)\\parallel \\left(SAC\\right)$.',
         '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round,>=stealth]\n\\path (0,0)coordinate (D)++(3.5,0) coordinate (C)++(1.5,1) coordinate (B) ($(B)+(D)-(C)$) coordinate (A) (0.7,2.5) coordinate (h) ($(A)+(h)$) coordinate (S) (barycentric cs:A=1,B=1) coordinate (M) (barycentric cs:C=1,B=1) coordinate (N) (barycentric cs:S=1,B=1) coordinate (K);\n\\draw (S)--(D)--(C)--(B)--cycle (S)--(C) (N)--(K);\n\\draw[dashed] (S)--(A)--(D) (C)--(A)--(B) (K)--(M)--(N);\n\\foreach \\p/\\g in {A/150,D/240,C/-60, B/0, S/90,M/30,N/-30,K/30} \\fill[black] (\\p) circle(1pt)+(\\g:0.3) node{$\\p$};\n\\end{tikzpicture}'),
        ('Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành tâm $O$. Gọi $M$, $N$, $P$ theo thứ tự là trung điểm của $SA$, $SD$ và $AB$. Khẳng định nào sau đây đúng?', '$(MON)\\parallel (SBC)$', ['$(MON)\\parallel (SDC)$', '$(NMP)\\parallel (SBD)$', '$(MNP)\\parallel (BCD)$'],
         'Ta có $MN$ là đường trung bình của tam giác $SAD$ suy ra $MN\\parallel AD$.\\\\\nMà $AD\\parallel BC$ nên $MN\\parallel (BC)$\\hfill $(1)$\\\\\nĐường thẳng $OM$ là đường trung bình của tam giác $SAC$ suy ra $OM\\parallel SC$.\\hfill $(2)$\\\\\nTừ $(1)$ và $(2)$ suy ra  $(MON)\\parallel (SBC)$.',
         '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round,>=stealth]\n\\path (0,0)coordinate (B)++(3,0) coordinate (C)++(1.5,1) coordinate (D) ($(B)+(D)-(C)$) coordinate (A) (-0.5,2.5) coordinate (h) ($(A)+(h)$) coordinate (S) (barycentric cs:S=1,A=1) coordinate (M) (barycentric cs:S=1,D=1) coordinate (N) (barycentric cs:B=1,A=1) coordinate (P) (barycentric cs:C=1,A=1) coordinate (O);\n\\draw (S)--(B)--(C)--(D)--cycle (S)--(C);\n\\draw[dashed] (S)--(A)--(B)--(D)--(A)--(C) (M)--(N)--(O)--cycle;\n\\foreach \\p/\\g in {A/150,B/240,C/-60, D/0, S/90,M/180,N/30,P/150,O/-90} \\fill[black] (\\p) circle(1pt)+(\\g:0.3) node{$\\p$};\n\\end{tikzpicture}'),
        ("Cho hình lăng trụ $ABC.A'B'C'$. Cắt hình lăng trụ bởi một mặt phẳng ta được một thiết diện. Thiết diện này có tối đa bao nhiêu cạnh?", '$5$', ['$4$', '$3$', '$6$'],
         "Hình lăng trụ $ABC.A'B'C'$ có tất cả $5$ mặt. Do đó một phẳng cắt hình lăng trụ $ABC.A'B'C'$ theo một thiết diện là hình đa giác có nhiều nhất là $5$ cạnh.",
         ''),
        ('Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành, mặt bên $SBC$ là tam giác đều. Gọi $M$ là điểm di động trên đoạn thẳng $AB$, $M\\ne A;M\\ne B$. Qua $M$ dựng mặt phẳng $(\\alpha)$ song song với mặt phẳng $(SBC)$. Thiết diện tạo với mặt phẳng $(\\alpha)$ và hình chóp $S.ABCD$ là hình gì?', 'Hình thang cân', ['Hình thang vuông', 'Hình tam giác', 'Hình bình hành'],
         'Ta có $(ABCD)\\cap (SBC)=BC$, $M\\in (\\alpha)\\cap (ABCD)$ và $(\\alpha)\\parallel (SBC)$ nên giao tuyến của $(\\alpha)$ và $(ABCD)$ là đường thẳng đi qua $M$ và song song với $BC$, cắt $DC$ tại $N$.\\\\\nTương tự,\n\\begin{itemize}\n\\item giao tuyến của $(\\alpha)$ và $(SAB)$ là đường thẳng đi qua $M$ và song song với $SB$, cắt $SA$ tại $Q$;\n\\item giao tuyến của $(\\alpha)$ và $(SCD)$ là đường chứa $N$ và song song với $SC$, cắt $SD$ tại $P$.\n\\end{itemize}\n\\noindent\\\\\nKhi đó, thiết diện là hình thang $MNPQ$.\\\\\nTa có $(\\alpha)\\cap (SAD)=PQ$, $(\\alpha)\\cap (ABCD)=MN$, $(SAD)\\cap (ABCD)=AD$ và $MN\\parallel BC\\parallel AD$ nên $PQ\\parallel MN$.\\\\\nSuy ra $MNPQ$ là hình thang.\\\\\nDễ thấy được $\\dfrac{PN}{SC}=\\dfrac{DN}{DC}=\\dfrac{AM}{AB}=\\dfrac{QM}{SB}$.\\\\\nHơn nữa, tam giác $SBC$ đều nên $SB=SC$. Do đó $MQ=NP$.\\\\\nVậy $MNPQ$ là hình thang cân.',
         '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round,>=stealth]\n\\def\\k{0.6};\n\\path (0,0)coordinate (D)++(3,0) coordinate (C)++(1.1,1) coordinate (B) ($(B)+(D)-(C)$) coordinate (A) (0.7,2.5) coordinate (h) ($(A)+(h)$) coordinate (S) ($(A)!{\\k}!(B)$) coordinate (M) ($(D)!{\\k}!(C)$) coordinate (N) ($(A)!{\\k}!(S)$) coordinate (Q) ($(D)!{\\k}!(S)$) coordinate (P);\n\\draw (S)--(D)--(C)--(B)--cycle (S)--(C) (P)--(N);\n\\draw[dashed] (S)--(A)--(D) (A)--(B) (P)--(Q)--(M)--(N);\n\\foreach \\p/\\g in {A/150,D/240,C/-60, B/0, S/90,M/45,N/-90,P/120,Q/0} \\fill[black] (\\p) circle(1pt)+(\\g:0.3) node{$\\p$};\n\\end{tikzpicture}'),
        ('Cho hình chóp $S.ABC$có đáy là tam giác $ABC$ thỏa mãn $AB=AC=2\\sqrt{3}$, $\\widehat{BAC}=30^\\circ$. Mặt phẳng $(P)$ song song với $(ABC)$ cắt đoạn $SA$ tại $M$ sao cho $SA=3AM$. Thiết diện của mặt phẳng $(P)$ và hình chóp $S.ABC$ có diện tích bằng', '$\\dfrac{4}{3}$', ['$\\dfrac{4}{9}$', '$\\dfrac{13}{3}$', '$1$'],
         'Gọi $N$, $K$ lần lượt là giao điểm của mặt phẳng $(P)$ và các cạnh $SB$ và $SC$.\\\\\nKhi đó thiết diện của mặt phẳng $(P)$ và hình chóp $S.ABC$ là tam giác $MNK$.\\\\\nTa có $(P)\\cap (SAB)=MN$, $(ABC)\\cap (SAB)=AB$ và  $(P)\\parallel (ABC)$ nên  $$MN\\parallel AB\\Rightarrow\\dfrac{MN}{AB}=\\dfrac{SM}{SA}=\\dfrac{2}{3}\\Rightarrow MN=\\dfrac{2}{3}AB.$$\n\\noindent\nTương tự, $MK=\\dfrac{2}{3}AC$.\\\\\nDo $MN\\parallel AB$ và $MK\\parallel AC$ nên $\\widehat{NMK}=\\widehat{BAC}=30^\\circ$.\\\\\nVậy diện tích tam giác $MNK$ là $$S_{MNK}=\\dfrac{1}{2}\\cdot MN\\cdot MK\\cdot\\sin\\widehat{NMK}=\\dfrac{1}{2}\\cdot\\dfrac{2}{3}AB\\cdot\\dfrac{2}{3}AC\\cdot\\sin 30^\\circ=\\dfrac{4}{3}.$$',
         '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round,>=stealth]\n\\path (0,0)coordinate (A) (4,0) coordinate (C) (1,-1) coordinate (B) ($(A)+(1.5,2.5)$) coordinate (S) (barycentric cs:S=1,A=2) coordinate (M) (barycentric cs:S=1,B=2) coordinate (N) (barycentric cs:S=1,C=2) coordinate (K);\n\\draw (S)--(A)--(B)--(C)--cycle (S)--(B) (M)--(N)--(K);\n\\draw[dashed] (A)--(C) (M)--(K);\n\\foreach \\p/\\g in {A/180,B/-90,C/0,S/90,M/120,N/180,K/45} \\fill[black] (\\p) circle(1pt)+(\\g:0.3) node{$\\p$};\n\\end{tikzpicture}'),
        ("Cho hai hình bình hành $ABCD$ và $ABEF$ có tâm lần lượt là $O$ và $O'$, không cùng nằm trong một mặt phẳng. Gọi $M$ là trung điểm $AB$, xét các khẳng định\n\\begin{description}\n\\item[(I)] $(ADF)\\parallel(BCE)$\n\\item[(II)] $(MOO')\\parallel(ADF)$\n\\item[(III)] $(MOO')\\parallel(BCE)$\n\\item[(IV)] $(ACE)\\parallel(BDF)$\n\\end{description}\nNhững khẳng định nào đúng?", '$(I),(II),(III)$', ['$(I)$', '$(I),(I)$', '$(I),(II),(III),(IV)$'],
         "Xét hai mặt phẳng $(ADF)$ và $(BCE)$ có  $\\heva{& AD\\parallel BC \\\\ & AF\\parallel BE }$ nên khẳng định $(I)$: $$(ADF)\\parallel(BCE) \\text{ là đúng}.$$\nXét hai mặt phẳng $(ADF)$ và $(MOO')$ có  $\\heva{& AD\\parallel MO \\\\ & AF\\parallel MO' }$ nên khẳng định $(II)$: $$(MOO')\\parallel(ADF) \\text{ là đúng}.$$\nVì $(I)\\colon (ADF)\\parallel(BCE)$ đúng và $(II)\\colon (MOO')\\parallel(ADF)$ đúng nên theo tính chất bắc cầu ta có khẳng định $(III)\\colon (MOO')\\parallel(BCE)$ đúng.\\\\\nXét mặt phẳng $(ABCD)$ có $AC\\cap BD=O$ nên hai mặt phẳng $(ACE)$ và $(BDF)$ có điểm $O$ chung vì vậy không song song nên khẳng định $(IV)\\colon (ACE)\\parallel(BDF)$ sai.",
         "\\begin{tikzpicture}[>=stealth,line join=round,line cap=round,font=\\footnotesize,scale=1]\n\t\t\t\t\\path (0,0)coordinate[label=left:$A$](A) (4,0)coordinate[label=right:$B$](B) (5,-1)coordinate[label=right:$C$](C) (1,-1)coordinate[label=left:$D$](D) (1,2)coordinate[label=above:$F$](F) (5,2)coordinate[label=above:$E$](E) ;\n\t\t\t\t\\coordinate[label=above left:$M$] (M) at ($(A)!0.5!(B)$);\n\t\t\t\t\\coordinate[label=below:$O$] (O) at ($(D)!0.5!(B)$);\n\t\t\t\t\\coordinate[label=above:$O'$] (O') at ($(F)!0.5!(B)$);\n\t\t\t\t\\draw (C)--(D)--(F)--(E)--cycle (D)--(A)--(F) ;\n\t\t\t\t\\draw[dashed] (A)--(B)--(D) (E)--(B)--(F) (M)--(O)--(O')--cycle (B)--(C);\n\t\t\t\t\\foreach \\diem in {A,B,C,D,E,F,M,O,O'} \\fill[black](\\diem)circle(1.5pt);\t\t\n\t\t\t\\end{tikzpicture}"),
        ('Cho tứ diện đều $ABCD$. Gọi $I$ là trung điểm đoạn $CD$, $M$ là điểm nằm trên đoạn $BC$ ($M$ khác $B$ và $C$), $(\\alpha)$ là mặt phẳng qua $M$ và song song với mặt phẳng $(ABI)$. Khi đó thiết diện của tứ diện $ABCD$ khi cắt bởi $(\\alpha)$ là', 'Một tam giác cân', ['Một tam giác vuông cân', 'Một tam giác đều', 'Một hình bình hành'],
         '\\begin{itemize}\n\\item $(ABI)\\cap (BCD)=BI$, $(\\alpha)$ và $(BCD)$ có điểm $M$ chung. Vậy giao tuyến của $(\\alpha)$ và $(BCD)$ là đường thẳng qua $M$ song song với $IB$, giả sử cắt $CD$ tại $N$.\n\\item Lập luận tương tự ta được $NP\\parallel AI$, $P\\in AC$; $PM\\parallel AB$.\n\\item Do $ABCD$ là tứ diện đều nên tam giác $ABI$ cân tại $I$. Suy ra $ \\vartriangle MNP$ cân tại $N$.\n\\end{itemize}',
         '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n\t\t\t\t\t\\def\\ac{4} \n\t\t\t\t\t\\def\\ab{2} \n\t\t\t\t\t\\def\\h{4} \n\t\t\t\t\t\\def\\gocA{50} \n\t\t\t\t\t\\coordinate[label=left:$A$] (A) at (0,0);\n\t\t\t\t\t\\coordinate[label=right:$C$] (C) at (\\ac,0);\n\t\t\t\t\t\\coordinate[label=below left:$B$] (B) at (-\\gocA:\\ab);\n\t\t\t\t\t\\coordinate(M) at ($(B)!.5!(C)$);\n\t\t\t\t\t\\coordinate (G) at ($(A)!2/3!(M)$);\n\t\t\t\t\t\\coordinate[label=above:$D$] (D) at ($(G)+(90:\\h)$);\n\t\t\t\t\t\\coordinate[label=right:$I$] (I) at ($(C)!0.5!(D)$);\n\t\t\t\t\t\\coordinate[label=below:$M$] (m) at ($(C)!0.7!(B)$);\n\t\t\t\t\t\\coordinate[label=below:$P$] (P) at ($(C)!0.7!(A)$);\n\t\t\t\t\t\\coordinate[label=right :$N$] (N) at ($(C)!0.7!(I)$);\n\t\t\t\t\t\\draw (A)--(B)--(C)--(D)--cycle (D)--(B)--(I) (m)--(N);\n\t\t\t\t\t\\draw[dashed] (A)--(C) (D) (A)--(I) (m)--(P)--(N);\n\t\t\t\t\t\\foreach \\diem in {A,B,C,D,I,m,N,P}\t\\fill (\\diem)circle(1.5pt);\n\t\t\t\t\\end{tikzpicture}'),
        ('Cho hình chóp $S.ABCD$ đáy là hình thang, $AB\\parallel CD$, $AB=a$; $CD=2a$, gọi $I$ là giao điểm của $AC$ và $BD$. Qua $I$ kẻ đường thẳng song song $CD$ cắt $BC$ tại $M$. Trên cạnh $SC$ lấy điểm $N$ sao cho $CN=2NS$ (tham khảo hình vẽ)\nKhẳng định nào sau đây đúng?', '$(IMN)\\parallel (SAB)$', ['$(IMN)\\parallel (SAD)$', '$(IMN)\\parallel (SAC)$', '$(IMN)\\parallel (SBD)$'],
         'Ta có $IM\\parallel CD\\Rightarrow IM\\parallel AB\\Rightarrow IM\\parallel (SAB)\\quad (1)$.\\\\\nTrong $(ABCD)$ ta có $\\dfrac {IA}{IC}=\\dfrac {AB}{CD}=\\dfrac {1}{2}\\Rightarrow \\dfrac {IC}{AC}=\\dfrac {2}{3}=\\dfrac {CM}{CB}$.\\\\\nMà $\\dfrac {CN}{CS}=\\dfrac {2}{3}\\Rightarrow \\dfrac {CN}{CS}=\\dfrac {CM}{CB}\\Rightarrow MN\\parallel SB\\Rightarrow MN\\parallel (SAB)\\quad(2)$.\\\\\nTừ $(1)$ và $(2)$ suy ra $(IMN)\\parallel (SAB)$.',
         '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n\t\t\t\t\\def\\ad{4} \n\t\t\t\t\\def\\ab{2} \n\t\t\t\t\\def\\bc{2} \n\t\t\t\t\\def\\as{4} \n\t\t\t\t\\def\\gocA{50} \n\t\t\t\t\\def\\gocB{130} \n\t\t\t\t\\coordinate[label=left:$B$] (A) at (0,0);\n\t\t\t\t\\coordinate[label=below left:$A$] (B) at (-\\gocA:\\ab);\n\t\t\t\t\\coordinate[label=below right:$D$] (C) at ($(B)+(180-\\gocA-\\gocB:\\bc)$);\n\t\t\t\t\\coordinate[label=right:$C$] (D) at (\\ad,0);\n\t\t\t\t\\coordinate[label=above:$S$] (S) at (75:\\as); \n\t\t\t\t\\coordinate[label=above:$I$] (I) at (intersection cs:first line={(A)--(C)}, second line={(B)--(D)});\n\t\t\t\t\\coordinate[label=right:$M$] (M) at ($(D)!2/3!(C)$);\n\t\t\t\t\\coordinate[label=right:$N$] (N) at ($(D)!2/3!(S)$);\n\t\t\t\t\\draw (A)--(B)--(C)--(D)--(S)--cycle (B)--(S)--(C);\n\t\t\t\t\\draw[dashed] (C)--(A)--(D)--(B) (I)--(M);\n\t\t\t\t\\foreach \\diem in {A,B,C,D,S,I,M,N}\t\\fill (\\diem)circle(1.5pt);\n\t\t\t\\end{tikzpicture}'),
        ("Cho hình lăng trụ $ABC.A'B'C'$. Gọi $I$, $J$, $K$ lần lượt là trọng tâm của các tam giác $ABC$, $ACC'$, $A'B'C'$. Mặt phẳng nào sau đây song song với mặt phẳng $(IJK)$?", "$(BB'C')$", ["$(AA'C)$", "$(A'BC')$", '$(ABC)$'],
         "Gọi $M$, $N$, $E$ lần lượt là trung điểm của $BC$, $CC'$, $B'C'$. Suy ra $\\dfrac {AI}{IM}=\\dfrac {AJ}{JN}=2$ nên $IJ\\parallel MN$ $\\quad(1)$.\\\\\nTrong mặt phẳng $(AA'ME)$ ta có $\\dfrac {AI}{IM}=\\dfrac {A'K}{KE}=2$ suy ra $IK\\parallel ME$ mà $ME\\parallel BB'$ nên $IK\\parallel BB'$$\\quad (2)$.\\\\\nTừ $(1)$ và $(2)$ và $(IJK)$ và $(BB'C')$ là hai mặt phẳng phân biệt,  $IJ,IK\\subset (IJK)$ nên $IJ\\parallel (BB'C')$, $IK\\parallel (BB'C')$ suy ra $(IJK)\\parallel (BB'C')$.",
         "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n\t\t\t\t\\def\\ac{4} \n\t\t\t\t\\def\\ab{2} \n\t\t\t\t\\def\\ben{4} \n\t\t\t\t\\def\\gocnghieng{75} \n\t\t\t\t\\def\\gocA{50} \n\t\t\t\t\\coordinate[label=left:$A$] (A) at (0,0);\n\t\t\t\t\\coordinate[label=right:$C$] (C) at (\\ac,0);\n\t\t\t\t\\coordinate[label=below left:$B$] (B) at (-\\gocA:\\ab);\n\t\t\t\t\\coordinate[label=left:$A'$] (A') at ($(A)+(\\gocnghieng:\\ben)$);\n\t\t\t\t\\coordinate[label=below left:$B'$] (B') at ($(B)-(A)+(A')$);\n\t\t\t\t\\coordinate[label=right:$C'$] (C') at ($(C)-(A)+(A')$);\n\t\t\t\t\\coordinate[label=below right:$M$] (M) at ($(C)!0.5!(B)$);\n\t\t\t\t\\coordinate[label=above:$E$] (E) at ($(C')!0.5!(B')$);\n\t\t\t\t\\coordinate[label=right:$N$] (N) at ($(C)!0.5!(C')$);\n\t\t\t\t\\coordinate[label=below:$I$] (I) at ($(A)!2/3!(M)$);\n\t\t\t\t\\coordinate[label=left:$J$] (J) at ($(A)!2/3!(N)$);\n\t\t\t\t\\coordinate[label=above:$K$] (K) at ($(A')!2/3!(E)$);\n\t\t\t\t\n\t\t\t\t\\draw (M)--(E)--(A')--(A)--(B)--(C)--(C')--(A')--(B')--(C') (B)--(B') (B)--(C') (M)--(N);\n\t\t\t\t\\draw[dashed] (C')--(A)--(C) (K)--(I) (M)--(A)--(N) (K)--(J)--(I);\n\t\t\t\t\\foreach \\diem in {A,B,C,A',B',C',M,N,E,K,I,J} \\fill (\\diem)circle(1.5pt);\n\t\t\t\\end{tikzpicture}"),
        ("Cho hình chóp $S.ABCD$, đáy $ABCD$ là hình bình hành. Gọi $A'$, $B'$, $C'$, $D'$ lần lượt là trung điểm $SA$, $SB$, $SC$, $SD$. Khẳng định nào sau đây đúng?", "$(A'C'D')\\parallel (ABC)$", ["$A'C'\\parallel BD$", "$A'B'\\parallel (SAD)$", "$A'C'\\parallel (SBD)$"],
         "Ta có\t$\\heva{& A'D'\\parallel AD \\\\ & C'D'\\parallel CD }\\Rightarrow (A'C'D')\\parallel (ABC)$.",
         "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n\t\t\t\t\t\\def\\bc{4} \n\t\t\t\t\t\\def\\ba{2} \n\t\t\t\t\t\\def\\h{4} \n\t\t\t\t\t\\def\\gocB{30} \n\t\t\t\t\t\\coordinate[label=below left:$B$] (B) at (0,0);\n\t\t\t\t\t\\coordinate[label=above left:$A$] (A) at (\\gocB:\\ba);\n\t\t\t\t\t\\coordinate[label=below:$C$] (C) at (\\bc,0);\n\t\t\t\t\t\\coordinate[label=right:$D$] (D) at ($(C)-(B)+(A)$);\n\t\t\t\t\t\\coordinate[label=below:$O$] (O) at ($(A)!.5!(C)$);\n\t\t\t\t\t\\coordinate[label=above:$S$] (S) at ($(O)+(105:\\h)$);\n\t\t\t\t\t\\coordinate[label=above left:$A'$] (A') at ($(S)!0.5!(A)$);\n\t\t\t\t\t\\coordinate[label=below left:$B'$] (B') at ($(S)!0.5!(B)$);\n\t\t\t\t\t\\coordinate[label=below left:$C'$] (C') at ($(S)!0.5!(C)$);\n\t\t\t\t\t\\coordinate[label=right:$D'$] (D') at ($(S)!0.5!(D)$);\n\t\t\t\t\t\\draw (B)--(C)--(D)--(S)--cycle (S)--(C) (B')--(C')--(D');\n\t\t\t\t\t\\draw[dashed] (C)--(A)--(D)--(B) (S)--(A)--(B) (B')--(A')--(D');\n\t\t\t\t\t\\foreach \\diem in {A,B,C,D,S,A',B',C',D',O}\t\\fill (\\diem)circle(1.5pt);\n\t\t\t\t\\end{tikzpicture}"),
        ("Cho lăng trụ đứng $ ABC.A'B'C'$. Gọi $M$, $N$ lần lượt là trung điểm của $ A'B'$ và $ CC'$. Khi đó $ CB'$ song song với", "$\\left(AC'M\\right)$", ['$AM$', "$A'N$", "$\\left(BC'M\\right)$"],
         "Gọi $ I$ là trung điểm của $ A'C$. Ta có $ MI\\parallel B'C$ và $ MI\\subset\\left(AC'M\\right)$. Do đó $ CB'\\parallel\\left(AC'M\\right)$.",
         "\\begin{tikzpicture}[line join = round, line cap = round,font=\\footnotesize,>=stealth,scale=1]\n\t\t\t\t\\coordinate (B') at (0,0);\n\t\t\t\t\\coordinate (A') at (-2,1);\n\t\t\t\t\\coordinate (C') at (4,1);\n\t\t\t\t\n\t\t\t\t\\coordinate (B) at (0,4);\n\t\t\t\t\\coordinate (A) at (-2,5);\n\t\t\t\t\\coordinate (C) at (4,5);\n\t\t\t\t\\coordinate (M) at ($(A')!0.5!(B')$);\n\t\t\t\t\\coordinate (N) at ($(C)!0.5!(C')$);\n\t\t\t\t\\coordinate (I) at (intersection of A--C' and A'--C);\n\t\t\t\t\\draw (A')--(B')--(C')--(C) (A)--(B)--(C)--(A)--(A') (B)--(B');\n\t\t\t\t\\draw[dashed,thin] (A)--(C')--(A')--(C) (I)--(M);\n\t\t\t\t\\foreach \\i/\\g in {A'/-90,B'/-90,C'/-90,A/90,B/90,C/90,M/-90,N/0,I/90}{\\draw[fill=black](\\i) circle (1pt) ($(\\i)+(\\g:3mm)$) node[scale=1]{$\\i$};}\n\t\t\t\\end{tikzpicture}"),
        ("Cho hình lăng trụ $ABC.A'B'C'$. Gọi $M$, $N$, $P$, $Q$ lần lượt là trung điểm của các cạnh $AC$, $AA'$, $A'C'$, $BC$. Ta có", "$(MPQ) \\parallel \\left(ABA'\\right)$", ['$(MNP) \\parallel (BCA)$', "$(MNQ) \\parallel \\left(A'B'C'\\right)$", '$(NQP) \\parallel (CAB)$'],
         "Ta có $MP\\parallel AA' \\subset (ABA')$, $MQ\\parallel AB \\subset (ABA')$.\\\\\nMà $MP\\cap MQ$ nên $(MNP)\\parallel (ABA')$.",
         "\\begin{tikzpicture}[scale=0.9,font=\\footnotesize,line join=round,line cap=round,>=stealth]\n\t\t\t\t\\path\n\t\t\t\t(0,0)coordinate(A)\n\t\t\t\t(1.5,-1)coordinate(B)\n\t\t\t\t(3,0)coordinate(C)\n\t\t\t\t(0.5,3)coordinate(A')\n\t\t\t\t(2,2)coordinate(B')\n\t\t\t\t(3.5,3)coordinate(C');\n\t\t\t\t\\coordinate (M) at ($(A)!.5!(C)$);\n\t\t\t\t\\coordinate (N) at ($(A)!.5!(A')$);\n\t\t\t\t\\coordinate (P) at ($(A')!.5!(C')$);\n\t\t\t\t\\coordinate (Q) at ($(B)!.5!(C)$);\n\t\t\t\t\\draw (A)--(B)--(C)--(C')--(A')--cycle;\n\t\t\t\t\\draw (A')--(B')--(C') (B)--(B');\n\t\t\t\t\\draw[dashed](A)--(C) (M)--(Q)--(P)--cycle;\n\t\t\t\t\\foreach \\x/\\g in{A/180,B/-90,C/0,A'/90,B'/0,C'/45,M/120,N/-180,P/90,Q/-90}\n\t\t\t\t\\fill[black](\\x)circle(1pt)\n\t\t\t\t($(\\x)+(\\g:3mm)$)node{$\\x$};\n\t\t\\end{tikzpicture}"),
    ]
    cauTN = ""
    for i in _chon_chi_muc(len(MAU), socau):
        hoi, dung, nhieu, giai, hinh = MAU[i]
        cauTN += MC_SA_answer_text(hoi, dung, list(nhieu), giai, hinh or 0, 0, dang)
    return cauTN


def L11_C4_B13_VD067_SA_A_02(socau, dang=2):
    """Trả lời ngắn - 10 câu từ ngân hàng cố định (CD001, CD002, CD003, CD004, CD005, CD006, CD007, CD008, CD009, CD010); đáp số ≤ 4 ký tự."""
    MAU = [
        ('Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành tâm $O$. Gọi $M$, $N$ lần lượt là trung điểm của $SA$ và $SD$. Tính tỉ số diện tích $\\dfrac{S_{\\triangle SBC}}{S_{\\triangle OMN}}$.', '4',
         'Ta có $OM$, $ON$ lần lượt là đường trung bình của tam giác $SAC$ và $SBD$ nên $SC\\parallel OM$, $SC=2OM$ và $SB\\parallel ON$, $SB=2ON$.\\\\\nDo đó, $$\\dfrac{S_{\\triangle SBC}}{S_{\\triangle OMN}}=\\dfrac{\\tfrac{1}{2}\\cdot SB\\cdot SC\\cdot\\sin\\widehat{BSC}}{\\tfrac{1}{2}\\cdot ON\\cdot OM\\cdot\\widehat{NOM}}=\\dfrac{SB}{ON}\\cdot\\dfrac{SC}{OM}=4.$$',
         '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round,>=stealth]\n\\path (0,0)coordinate (B)++(3,0) coordinate (C)++(1.5,1) coordinate (D) ($(B)+(D)-(C)$) coordinate (A) (0.5,2.5) coordinate (h) ($(A)+(h)$) coordinate (S) (barycentric cs:S=1,A=1) coordinate (M) (barycentric cs:S=1,D=1) coordinate (N) (barycentric cs:C=1,A=1) coordinate (O);\n\\draw (S)--(B)--(C)--(D)--cycle (S)--(C);\n\\draw[dashed] (S)--(A)--(B)--(D)--(A)--(C) (O)--(M)--(N)--cycle;\n\\foreach \\p/\\g in {A/150,B/240,C/-60, D/0, S/90,M/180,N/30,O/-90} \\fill[black] (\\p) circle(1pt)+(\\g:0.3) node{$\\p$};\n\\end{tikzpicture}'),
        ("Cho hình chóp $S.ABC$ có $D$, $E$, $F$ lần lượt là trọng tâm các tam giác $SAB$, $SBC$, $SCA$. Tam giác $ABC$ có diện tích bằng $2025$ cm$^2$. Mặt phẳng $(DEF)$ cắt các cạnh $SA$, $SB$, $SC$ lần lượt tại $A'$, $B'$, $C'$. Tính diện tích tam giác $A'B'C'$.", '900',
         "Gọi $M$, $N$, $P$ lần lượt là trung điểm của $AB$, $BC$, $CA$.\\\\\nTa có $\\dfrac{SD}{SM}=\\dfrac{1}{3}=\\dfrac{SE}{SN}\\Rightarrow DE\\parallel MN$. Mà $MN\\subset (ABC)$ nên $DE\\parallel (ABC)$.\\\\\nTương tự, $DF\\parallel (ABC)$.\\\\\nSuy ra $(DEF)\\parallel (ABC)$.\\\\\nTa có $(DEF)\\equiv (A'B'C')$ nên $(A'B'C')\\parallel (ABC)$.\\\\\nDễ thấy $A'B'\\parallel AB$ nên $\\dfrac{A'B'}{AB}=\\dfrac{SD}{SM}=\\dfrac{2}{3}$.\\\\\nTương tự $\\dfrac{A'C'}{AC}=\\dfrac{2}{3}$.\\noindent\nTa có $\\dfrac{S_{\\triangle A'B'C'}}{S_{\\triangle ABC}}=\\dfrac{\\tfrac{1}{2}\\cdot A'B'\\cdot A'C'\\cdot\\sin\\widehat{B'A'C'}}{\\tfrac{1}{2}\\cdot AB\\cdot AC\\cdot\\sin\\widehat{BAC}}=\\dfrac{A'B'}{AB}\\cdot\\dfrac{A'C'}{AC}=\\dfrac{4}{9}$.\\\\\nVậy $S_{\\triangle A'B'C'}=\\dfrac{4}{9}\\cdot S_{\\triangle ABC}=\\dfrac{4}{9}\\cdot 2025=900$ cm$^2$.",
         "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round,>=stealth]\n\\path (0,0)coordinate (A) (4,0) coordinate (C) (1,-1) coordinate (B) ($(A)+(1.5,2.5)$) coordinate (S) (barycentric cs:S=1,A=2) coordinate (A') (barycentric cs:S=1,B=2) coordinate (B') (barycentric cs:S=1,C=2) coordinate (C') (barycentric cs:S=1,A=1,B=1) coordinate (D) (barycentric cs:S=1,B=1,C=1) coordinate (E) (barycentric cs:S=1,A=1,C=1) coordinate (F) (barycentric cs:A=1,B=1) coordinate (M) (barycentric cs:C=1,B=1) coordinate (N) (barycentric cs:A=1,C=1) coordinate (P);\n\\draw (S)--(A)--(B)--(C)--cycle (M)--(S)--(B) (N)--(S) (A')--(B')--(C');\n\\draw[dashed] (A)--(C) (S)--(P) (A')--(C');\n\\foreach \\p/\\g in {A/180,B/-90,C/0,S/90,A'/150,B'/45,C'/30,D/210,E/-30,F/135,M/-120,N/-60,P/-90} \\fill[black] (\\p) circle(1pt)+(\\g:0.3) node{$\\p$};\n\\end{tikzpicture}"),
        ('Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành tâm $O$, gọi $M$, $N$ lần lượt là trung điểm của $SA$, $SD$. Số giao tuyến của hai mặt phẳng $(OMN)$ với các mặt phẳng $(SBC)$, $(SAB)$, $(SAD)$ và $(ABCD)$ là', '3',
         '\\begin{itemize}\n\\item Ta có $O$, $M$ lần lượt là trung điểm của $ AC, SA$ nên $OM$ là đường trung bình của $\\Delta SAC$ nên $OM \\parallel  SC \\Rightarrow OM \\parallel (SBC)$. (1)\\\\\n$O N$ là đường trung bình của $\\Delta SBD \\Rightarrow ON\\parallel  SB \\Rightarrow ON \\parallel (SBC)$.(2)\\\\\nMặt khác $O M \\subset(OMN), ON \\subset(OMN)$ và $OM \\cap ON=O$.(3)\\\\\nTừ (1), (2), (3) suy ra $(OMN) \\parallel (SBC)$.\n\\item Vì $\\heva{&M\\in(OMN)\\cap (SAB)\\\\&M\\in(OMN)\\cap (SAD)\\\\&O\\in(OMN)\\cap (ABCD)}$ nên mặt phẳng $(OMN)$ có giao tuyến với các mặt phẳng $(SAB)$, $(SAD)$ và $(ABCD)$.\n\\end{itemize}',
         '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n\t\t\t\\def\\bc{4} \n\t\t\t\\def\\ba{2} \n\t\t\t\\def\\h{4} \n\t\t\t\\def\\gocB{30} \n\t\t\t\\coordinate[label=below left:$B$] (B) at (0,0);\n\t\t\t\\coordinate[label=above right:$A$] (A) at (\\gocB:\\ba);\n\t\t\t\\coordinate[label=below:$C$] (C) at (\\bc,0);\n\t\t\t\\coordinate[label=right:$D$] (D) at ($(C)-(B)+(A)$);\n\t\t\t\\coordinate[label=below:$O$] (O) at ($(A)!.5!(C)$);\n\t\t\t\\coordinate[label=above:$S$] (S) at ($(O)+(105:\\h)$);\n\t\t\t\\coordinate[label=left:$M$] (M) at ($(S)!0.5!(A)$);\n\t\t\t\\coordinate[label=above right:$N$] (N) at ($(S)!0.5!(D)$);\n\t\t\t\n\t\t\t\\draw (B)--(C)--(D)--(S)--cycle (S)--(C);\n\t\t\t\\draw[dashed] (C)--(A)--(D)--(B) (S)--(A)--(B) (O)--(M)--(N)--cycle;\n\t\t\t\\foreach \\diem in {A,B,C,D,S,O}\t\\fill (\\diem)circle(1.5pt);\n\t\t\\end{tikzpicture}'),
        ('Cho hình chóp $S.ABCD$ có đáy là hình thang với $AD$ là đáy lớn và $AD=2 BC$. Gọi ${M, N}$ theo thứ tự là trung điểm của $SA$ và $AD$. Số giao tuyến hai mặt phẳng $(BMN)$ với các mặt phẳng $(SCD)$, $(SAB)$, $(SAD)$, $(SBC)$ và $(ABCD)$ là', '4',
         '\\begin{itemize}\n\\item Ta có $DN \\parallel  BC$ và $DN=BC=\\dfrac{1}{2} AD$ nên $BCDN$ là hình bình hành. \\\\\nSuy ra $BN \\parallel  CD \\Rightarrow BN \\parallel (SCD)$. (1)\\\\\nVì $MN$ là đường trung bình của tam giác $SAD$ nên $MN \\parallel  SD \\Rightarrow MN \\parallel (SCD)$. (2) \\\\\nMặt khác $BN \\subset(BMN), MN \\subset(BMN), BN \\cap MN=N$.(3)\\\\\nTừ (1), (2), (3) suy ra $(BMN) \\parallel (SCD)$.\n\\item Vì $\\heva{&M\\in(BMN)\\cap (SAB)\\\\&M\\in(BMN)\\cap (SAD)\\\\&B\\in(BMN)\\cap (ABCD)}$ nên mặt phẳng $(BMN)$ có giao tuyến với các mặt phẳng $(SAB)$, $(SAD)$, $(SBC)$ và $(ABCD)$.\n\\end{itemize}',
         '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n\t\t\t\\def\\ad{4} \n\t\t\t\\def\\ab{2} \n\t\t\t\\def\\bc{2} \n\t\t\t\\def\\as{4} \n\t\t\t\\def\\gocA{50} \n\t\t\t\\def\\gocB{130} \n\t\t\t\\coordinate[label=left:$A$] (A) at (0,0);\n\t\t\t\\coordinate[label=below left:$B$] (B) at (-\\gocA:\\ab);\n\t\t\t\\coordinate[label=below right:$C$] (C) at ($(B)+(180-\\gocA-\\gocB:\\bc)$);\n\t\t\t\\coordinate[label=right:$D$] (D) at (\\ad,0);\n\t\t\t\\coordinate[label=above:$S$] (S) at (75:\\as); \n\t\t\t\\coordinate[label=left:$M$] (M) at ($(S)!0.5!(A)$);\n\t\t\t\\coordinate[label=above right:$N$] (N) at ($(A)!0.5!(D)$);\n\t\t\t\n\t\t\t\\draw (A)--(B)--(C)--(D)--(S)--cycle (B)--(S)--(C) (M)--(B);\n\t\t\t\\draw[dashed] (A)--(D) (M)--(N)--(B);\n\t\t\t\\foreach \\diem in {A,B,C,D,S,M,N}\t\\fill (\\diem)circle(1.5pt);\n\t\t\\end{tikzpicture}'),
        ('Cho hình chóp $S.ABC$ có $G_1$, $G_2$, $G_3$ lần lượt là trọng tâm các tam giác $SAB$, $SBC$, $SAC$. Số giao tuyến của mặt phẳng $(G_1G_2G_3 )$ với các mặt của hình chóp $S.ABC$ là', '3',
         '\\begin{itemize}\n\\item Gọi $M$, $N$, $P$ theo thứ tự là trung điểm các cạnh $AB$, $BC$, $AC$.\\\\\nTam giác $SMN$ có $\\dfrac{SG_1}{SM}=\\dfrac{SG_2}{SN}=\\dfrac{2}{3}$ (tính chất trọng tâm).\\\\\nSuy ra $G_1G_2 \\parallel  MN$ mà $MN \\subset(ABC) \\Rightarrow G_1G_2 \\parallel (ABC)$. (1)\\\\\nTương tự, tam giác $SMP$ có $\\dfrac{SG_1}{S M}=\\dfrac{SG_3}{S P}=\\dfrac{2}{3}$ (tính chất trọng tâm).\\\\\nSuy ra $G_1G_3 \\parallel  MP$ mà $M P \\subset(ABC) \\Rightarrow G_1G_3 \\parallel (ABC)$. (2)\\\\\nTừ (1) và $(2)$ suy ra $(G_1G_2G_3) \\parallel (ABC)$.\n\\item Vì $\\heva{&G_1\\in(G_1G_2G_3)\\cap (SAB)\\\\&G_2\\in(G_1G_2G_3)\\cap (SBC)\\\\&G_3\\in(G_1G_2G_3)\\cap (SAC)}$ nên mặt phẳng $(G_1G_2G_3)$ có giao tuyến với các mặt phẳng $(SAB)$, $(SAC)$ và $(SBC)$.\n\\end{itemize}',
         '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n\t\t\t\\def\\ac{4} \n\t\t\t\\def\\ab{2} \n\t\t\t\\def\\as{4} \n\t\t\t\\def\\gocA{50} \n\t\t\t\\coordinate[label=left:$A$] (A) at (0,0);\n\t\t\t\\coordinate[label=right:$C$] (C) at (\\ac,0);\n\t\t\t\\coordinate[label=below left:$B$] (B) at (-\\gocA:\\ab);\n\t\t\t\\coordinate[label=above:$S$] (S) at (70:\\as);\n\t\t\t\\coordinate[label=left:$M$] (M) at ($(A)!0.5!(B)$);\n\t\t\t\\coordinate[label=below right:$N$] (N) at ($(B)!0.5!(C)$);\n\t\t\t\\coordinate[label=below:$P$] (P) at ($(A)!0.5!(C)$);\n\t\t\t\\coordinate[label=left:$G_1$] (G1) at ($(S)!2/3!(M)$);\n\t\t\t\\coordinate[label=right:$G_2$] (G2) at ($(S)!2/3!(N)$);\n\t\t\t\\coordinate[label=left:$G_3$] (G3) at ($(S)!2/3!(P)$);\n\t\t\t\\draw (A)--(B)--(C)--(S)--cycle (S)--(B) (M)--(S)--(N);\n\t\t\t\\draw[dashed] (A)--(C) (S)--(P) (M)--(N)--(P)--cycle (G1)--(G2)--(G3)--cycle;\n\t\t\t\\foreach \\diem in {A,B,C,S,M,N,P,G1,G2,G3}\\fill (\\diem)circle(1.5pt);\n\t\t\\end{tikzpicture}'),
        ("Cho hình hộp $ABCD.A'B'C'D'$. Trong các đoạn thẳng là cạnh hoặc đường chéo của hình hộp, số đoạn thẳng đồng quy tại một điểm là?", '4',
         "Dễ thấy $\\heva{&AA'\\parallel  CC'\\\\ &AA'=CC'}\\Rightarrow ACC'A'$ là hình bình hành, suy ra giao điểm $O$ của $AC'$ và $CA'$ là trung điểm của mỗi đường.\\\\\nTương tự, ta có $\\heva{&AB\\parallel  C'D'\\\\ &AB=C'D'}\\Rightarrow ABC'D'$ là hình bình hành; suy ra $ AC'$, $BD'$ cắt nhau tại trung điểm của mỗi đường, do đó $ BD'$ nhận $O$ làm trung điểm. Chứng minh tương tự như thế, ta cũng có $ DB'$ nhận $O$ làm trung điểm.\\\\\nVậy các đường chéo của hình hộp là $AC'$, $BD'$, $CA'$, $DB'$ cùng đi qua trung điểm $O$ của mỗi đường.",
         "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n\t\t\t\\def\\bc{4} \n\t\t\t\\def\\ba{2} \n\t\t\t\\def\\h{4} \n\t\t\t\\def\\gocB{55} \n\t\t\t\\coordinate[label=below left:$B$] (B) at (0,0);\n\t\t\t\\coordinate[label=above left:$A$] (A) at (\\gocB:\\ba);\n\t\t\t\\coordinate[label=below:$C$] (C) at (\\bc,0);\n\t\t\t\\coordinate[label=right:$D$] (D) at ($(C)-(B)+(A)$);\n\t\t\t\\coordinate (H) at ($(B)!0.4!(D)$); \n\t\t\t\\coordinate[label=above left:$A'$] (A') at ($(H)+(90:\\h)$);\n\t\t\t\\coordinate[label=left:$B'$] (B') at ($(B)-(A)+(A')$);\n\t\t\t\\coordinate[label=below right:$C'$] (C') at ($(C)-(A)+(A')$);\n\t\t\t\\coordinate[label=right:$D'$] (D') at ($(D)-(A)+(A')$);\n\t\t\t\\coordinate[label=below:$O$] (O) at ($(A)!0.5!(C')$);\t\t\t\n\t\t\t\\draw (B')--(B)--(C)--(D)--(D')--(A')--(B')--(C')--(D') (C)--(C');\n\t\t\t\\draw[dashed] (A)--(D) (A')--(A)--(B) (A')--(C) (B')--(D) (A)--(C') (B)--(D');\n\t\t\t\\foreach \\diem in {A,B,C,D,A',B',C',D',O}\t\\fill (\\diem)circle(1.5pt);\n\t\t\\end{tikzpicture}"),
        ("Cho hình lập phương $ABCD.A'B'C'D'$. Các điểm $M$, $N$, $P$ theo thứ tự là trung điểm các cạnh $A'B'$, $BC$, $DD'$. Số giao tuyến của mặt phẳng $(MNP)$ với các mặt phẳng $(CB'D')$, $(A'BD)$, $(ABCD)$ và $(A'B'C'D')$ là", '2',
         "\\begin{itemize}\n\\item Gọi $O, I$ theo thứ tự là trung điểm của $B'C$ và $B'D$.\\\\\nVì $ON$ là đường trung bình của tam giác $ CB'$ nên $\\heva{&ON\\parallel  BB'\\\\ & ON=\\dfrac 12BB'}\\Rightarrow\\heva{&ON\\parallel PD'\\\\ & ON=PD'}$.\\\\\nSuy ra $PNOD'$ là hình bình hành.\\\\\nVì vậy $PN\\parallel  OD'$ mà $OD'\\subset(B'D'C)$ nên $PN\\parallel(B'D'C)$.(1)\nTương tự, $IM$ là đường trung bình của tam giác $A'B'D'$ nên $\\heva{&I M\\parallel  A'D'\\\\ & I M=\\dfrac 12A'D'}$\\\\\n$\\Rightarrow\\heva{&I M \\parallel  CN \\\\& IM=CN}$. Do vậy $IMNC$ là hình bình hành.\\\\\nSuy ra $\\heva{& MN\\parallel  IC\\\\ & IC\\subset(B'D'C)}\n\\Rightarrow MN\\parallel(B'D'C)$.(2)\\\\\nTừ (1) và (2) suy ra $(MNP)\\parallel(B'D'C)$.\n\\item Tương tự $(MNP)\\parallel(A'BD)$.\n\\item Vì $\\heva{&M\\in(MNP)\\cap (A'B'C'D')\\\\&N\\in(MNP)\\cap (ABCD)\\\\&B\\in(BMN)\\cap (ABCD)}$ nên mặt phẳng $(MNP)$ có giao tuyến với các mặt phẳng $(ABCD)$ và $(A'B'C'D')$.\n\\end{itemize}",
         "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n\t\t\t\\def\\bc{4} \n\t\t\t\\def\\ba{2} \n\t\t\t\\def\\gocB{35} \n\t\t\t\\coordinate[label=below left:$B$] (B) at (0,0);\n\t\t\t\\coordinate[label=above left:$A$] (A) at (\\gocB:\\ba);\n\t\t\t\\coordinate[label=below:$C$] (C) at (\\bc,0);\n\t\t\t\\coordinate[label=right:$D$] (D) at ($(C)-(B)+(A)$);\n\t\t\t\\coordinate[label=above left:$A'$] (A') at ($(A)+(90:\\bc)$);\n\t\t\t\\coordinate[label=left:$B'$] (B') at ($(B)-(A)+(A')$);\n\t\t\t\\coordinate[label=above:$C'$] (C') at ($(C)-(A)+(A')$);\n\t\t\t\\coordinate[label=right:$D'$] (D') at ($(D)-(A)+(A')$);\n\t\t\t\\coordinate[label=above:$M$] (M) at ($(A')!0.5!(B')$);\n\t\t\t\\coordinate[label=below:$N$] (N) at ($(B)!0.5!(C)$);\n\t\t\t\\coordinate[label=right:$P$] (P) at ($(D)!0.5!(D')$);\n\t\t\t\\coordinate[label=below:$O$] (O) at ($(C)!0.5!(B')$);\n\t\t\t\\coordinate[label=above:$I$] (I) at ($(D')!0.5!(B')$);\t\t\t\n\t\t\t\\draw (B')--(B)--(C)--(D)--(D')--(A')--(B')--(C')--(D') (B')--(C)--(C') (B')--(D');\n\t\t\t\\draw[dashed] (A')--(A)--(D) (A)--(B) (M)--(N)--(P)--cycle (D')--(O) (C)--(I);\n\t\t\t\\foreach \\diem in {A,B,C,D,A',B',C',D',M,N,P,O,I}\t\\fill (\\diem)circle(1.5pt);\n\t\t\\end{tikzpicture}"),
        ('Cho hình chóp $S.ABCD$, đáy $ABCD$ là hình bình hành có $O$ là giao điểm của hai đường chéo. Gọi $M$, $N$ lần lượt là trung điểm của $SA$, $SD$. Gọi $E$ là trung điểm của $AB$ và $F$ là một điểm thuộc $ON$. Đường thẳng $EF$ cắt bao nhiêu mặt của hình chóp $S.ABCD$.', '4',
         '\\begin{itemize}\n\\item Do $OM$ là đường trung bình của tam giác $SAC$ nên $OM \\parallel  SC$ (1) .\\\\\nLại có, $ON$ là đường trung bình của tam giác $SDB$ nên $ON \\parallel  SB$ (2).\\\\\nTừ (1) và (2) suy ra $(OMN) \\parallel (SBC)$.\\\\\nTa có $OE$ là đường trung bình của tam giác $ABD$ nên $OE \\parallel  AD$, mà $AD \\parallel  MN$, suy ra $OE \\parallel  MN$. Do đó $E$ sẽ thuộc mặt phẳng $(OMN)$. Suy ra $EF \\subset(OMN)$. Ta có $(OMN) \\parallel (SBC)$ nên $EF \\parallel (SBC)$.\n\\item Vì $\\heva{&E\\in(EF)\\cap (ABCD)\\\\&E\\in(EF)\\cap (SAB)\\\\&EF\\nparallel MN\\Rightarrow EF \\text{ cắt } (SAD)\\\\&EF\\parallel(SBC) \\text{ mà } (SCD)\\text{ cắt } (SBC) \\text{ nên } EF \\text{ cắt } (SCD)} $ do đó mặt phẳng $EF$ có giao điểm với các mặt phẳng $(SAB)$, $(SAD)$, $(ABCD)$ và $(SCD)$.\n\\end{itemize}',
         '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n\t\t\t\\def\\bc{4} \n\t\t\t\\def\\ba{2} \n\t\t\t\\def\\h{5} \n\t\t\t\\def\\gocB{40} \n\t\t\t\\coordinate[label=below left:$B$] (B) at (0,0);\n\t\t\t\\coordinate[label=above right:$A$] (A) at (\\gocB:\\ba);\n\t\t\t\\coordinate[label=below:$C$] (C) at (\\bc,0);\n\t\t\t\\coordinate[label=right:$D$] (D) at ($(C)-(B)+(A)$);\n\t\t\t\\coordinate[label=below:$O$] (O) at ($(A)!.5!(C)$);\n\t\t\t\\coordinate[label=above:$S$] (S) at ($(O)+(90:\\h)$);\n\t\t\t\\coordinate[label=left:$M$] (M) at ($(S)!0.5!(A)$);\n\t\t\t\\coordinate[label=right:$N$] (N) at ($(S)!0.5!(D)$);\n\t\t\t\\coordinate[label=left:$E$] (E) at ($(A)!0.5!(B)$);\n\t\t\t\\coordinate[label=right:$F$] (F) at ($(O)!0.65!(N)$);\n\t\t\t\\draw (B)--(C)--(D)--(S)--cycle (S)--(C);\n\t\t\t\\draw[dashed] (C)--(A)--(D)--(B) (O)--(S)--(A)--(B) (M)--(N)--(O)--(E)--cycle (E)--(F);\n\t\t\t\\foreach \\diem in {A,B,C,D,S,O,M,N,E,F}\t\\fill (\\diem)circle(1.5pt);\n\t\t\\end{tikzpicture}'),
        ("Cho hình hộp $ABCD\\cdot A'B'C'D'$. Gọi $G$ và $G'$ lần lượt là trọng tâm của hai tam giác $B'D'A$ và $BDC'$. Khi đó: $GG'=kA'C$. Tìm $k$.\n(làm tròn đến hàng phần trăm).", '0,33',
         "Gọi $O$, $O'$ và $Q$ lần lượt là tâm các hình bình hành $ABCD$, $A'B'C'D'$ và $AA'C'C$.\\\\\nVì $G$ là trọng tâm tam giác $AB'D'\\Rightarrow A'Q$ đi qua $G$.\\\\\nVì $G'$ là trọng tâm tam giác $BDC'\\Rightarrow CQ$ đi qua $G'$.\\\\\nDo đó $A' C$ qua $G$ và $G'$.\\\\\nLại có $\\dfrac{A' G}{A' Q}=\\dfrac{2}{3}\\Rightarrow\\dfrac{A' G}{A' C}=\\dfrac{1}{3}\\Rightarrow A'G=\\dfrac{1}{3}A'C$ ; $\\dfrac{C{G'}}{CQ}=\\dfrac{2}{3}\\Rightarrow\\dfrac{C{G'}}{A' C}=\\dfrac{1}{3}\\Rightarrow C{G'}=\\dfrac{1}{3}A'C$.\\\\\nDo đó $A' G=G{G'}=G' C=\\dfrac{1}{3}A'C$.\\\\\nVậy $k=\\dfrac{1}{3}\\approx 0{,}33$.",
         "\\begin{tikzpicture}[line join = round, line cap = round,font=\\footnotesize,>=stealth,scale=1]\n\t\t\t\t\\coordinate (A') at (3,5);\n\t\t\t\t\\coordinate (B') at (1,3);\n\t\t\t\t\\coordinate (C') at (5,3);\n\t\t\t\t\\coordinate (D') at (7,5);\n\t\t\t\t\\coordinate (A) at (2,2);\n\t\t\t\t\\coordinate (B) at (0,0);\n\t\t\t\t\\coordinate (C) at (4,0);\n\t\t\t\t\\coordinate (D) at (6,2);\n\t\t\t\t\\coordinate (O') at ($(A')!0.5!(C')$);\n\t\t\t\t\\coordinate (O) at ($(A)!0.5!(C)$);\n\t\t\t\t\\coordinate (G) at ($(C)!1/3!(A')$);\n\t\t\t\t\\coordinate (G') at ($(A')!1/3!(C)$);\n\t\t\t\t\\draw (A')--(B')--(C')--(D')--(A') (B)--(B') (C')--(C)--(B) (C)--(D)--(D') (A')--(C') (B')--(D') (B)--(C')--(D);\n\t\t\t\t\\draw[dashed,thin](A)--(B) (A')--(A)--(D) (A)--(C) (B)--(D) (B')--(A)--(D') (A')--(C);\n\t\t\t\t\\foreach \\i/\\g in {A'/90,B'/90,C'/90,D'/90,A/180,B/-90,C/-90,D/0,O'/-90,O/-90,G/-180,G'/-180}{\\draw[fill=black](\\i) circle (1pt) ($(\\i)+(\\g:3mm)$) node[scale=1]{$\\i$};}\n\t\t\t\\end{tikzpicture}"),
        ('Cho hình lăng trụ $ADF.BCE$. Gọi $M$ là trọng tâm $\\triangle ABE$. Gọi $(P)$ là mặt phẳng đi qua $M$ và song song với mặt $(ADF)$. Lấy $N$ là giao điểm của $(P)$ và $AC$. Tính $\\dfrac{AN}{NC}$.', '2',
         'Vẽ mp$(P)$ chứa $M$ và $(P)\\parallel(ADF)$ cắt $AB$, $AC$, $CD$, $EF$ lần lượt tại $I$, $N$, $K$, $J$.\\\\\nTa có: $\\dfrac{AI}{BI}=\\dfrac{AN}{NC}\\;(IN\\parallel BC)$; $\\dfrac{EJ}{IS}=\\dfrac{ME}{MS}=2\\;(IS\\parallel JE)$\\\\\n$BI=EJ$ (tứ giác $BIJE$ là hình bình hành)\\\\\n$\\Rightarrow\\dfrac{BI}{IS}=2\\Rightarrow\\dfrac{BI}{2}=\\dfrac{IS}{1}=\\dfrac{BI+IS}{2+1}=\\dfrac{BS}{3}$\\\\\n$\\Rightarrow BI=\\dfrac{2}{3}BS$; $IS=\\dfrac{1}{3}BS$.\\\\\nTa có: $AI=AS+AI=BS+\\dfrac{1}{3}BS=\\dfrac{4}{3}BS\\Rightarrow\\dfrac{AI}{BI}=\\dfrac{\\dfrac{4}{3}BS}{\\dfrac{2}{3}BS}=2\\Rightarrow\\dfrac{AN}{NC}=2$.',
         '\\begin{tikzpicture}[line join = round, line cap = round,font=\\footnotesize,>=stealth,scale=1]\n\t\t\t\t\\coordinate (A) at (3,2);\n\t\t\t\t\\coordinate (D) at (10,2);\n\t\t\t\t\\coordinate (B) at (0,0);\n\t\t\t\t\\coordinate (C) at ($(D)+(B)-(A)$);\n\t\t\t\t\\coordinate (S) at ($(A)!1/2!(B)$);\n\t\t\t\t\\coordinate (I) at ($(B)!1/3!(A)$);\n\t\t\t\t\\coordinate (E) at (2,4);\n\t\t\t\t\\coordinate (F) at (5,6);\n\t\t\t\t\\coordinate (J) at ($(E)!1/3!(F)$);\n\t\t\t\t\\coordinate (K) at ($(C)!1/3!(D)$);\n\t\t\t\t\\coordinate (N) at ($(C)!1/3!(A)$);\n\t\t\t\t\\coordinate (M) at ($(I)!1/3!(J)$);\n\t\t\t\t\\draw (B)--(E)--(C)--(D) (B)--(C) (F)--(D) (E)--(F) (K)--(J);\n\t\t\t\t\\draw[dashed,thin] (B)--(A)--(F) (C)--(A)--(D) (S)--(E) (K)--(I)--(J) (E)--(A);\n\t\t\t\t\\foreach \\i/\\g in {A/90,B/-90,C/-90,D/30,F/90,E/90, S/0, I/-90, J/90, K/-90, N/-90, M/0}{\\draw[fill=black](\\i) circle (1pt) ($(\\i)+(\\g:3mm)$) node[scale=1]{$\\i$};}\n\t\t\t\\end{tikzpicture}'),
    ]
    cau = ""
    for i in _chon_chi_muc(len(MAU), socau):
        hoi, dap, giai, hinh = MAU[i]
        cau += MC_SA_answer_const(hoi, dap, _cd_nhieu_so(dap), giai, hinh or 0, 0, 2)
    return cau


def L11_C4_B14_NB068_MC_A_02(socau, dang=1):
    """Trắc nghiệm - 5 câu từ ngân hàng cố định (CD001, CD002, CD003, CD004, CD005)."""
    MAU = [
        ("Phép chiếu song song theo phương $l$ không song song với $a$ hoặc $b$, mặt phẳng chiếu là $(P)$, hai đường thẳng $a$ và $b$ biến thành $a'$ và $b'$. Quan hệ nào giữa $a$ và $b$ không được bảo toàn đối với phép chiếu song song?", 'Chéo nhau', ['Cắt nhau', 'Song song', 'Trùng nhau'],
         'Phép chiếu song song lên mặt phẳng không bảo toàn mối quan hệ giữa hai đường thẳng chéo nhau trong không gian.',
         ''),
        ('Trong không gian, mệnh đề nào sau đây đúng?', 'Phép chiếu song song biến hai đường thẳng cắt nhau thành hai đường thẳng cắt nhau hoặc trùng nhau', ['Phép chiếu song song biến hai đường thẳng cắt nhau thành hai đường thẳng cắt nhau', 'Phép chiếu song song biến hai đường thẳng cắt nhau thành hai đường thẳng trùng nhau', 'Phép chiếu song song biến hai đường thẳng cắt nhau thành hai đường thẳng song song nhau'],
         'Hai đường thẳng cắt nhau xác định cho ta một mặt phẳng.\\\\\nNếu phép chiếu song song với phương chiếu không song song với mặt phẳng chứa hai đường thẳng cắt nhau thì cho ta hai đường thẳng cắt nhau.\\\\\nNếu phép chiếu song song với phương chiếu song song với mặt phẳng chứa hai đường thẳng cắt nhau thì cho ta môộ đường thẳng hay cho ta hai đường thẳng trùng nhau.',
         ''),
        ('Phép chiếu song song theo phương không song song với hoặc, mặt phẳng chiếu là, hai đường thẳng và biến thành và. Quan hệ nào giữa và không được bảo toàn đối với phép chiếu song song?', 'Chéo nhau', ['Cắt nhau', 'Song song', 'Trùng nhau'],
         'Phép chiếu song song lên mặt phẳng không bảo toàn mối quan hệ giữa hai đường thẳng chéo nhau trong không gian.',
         ''),
        ("Cho hình hộp $ABCD.A'B'C'D'$. Đường thẳng $AC'$ cắt $(DBA')$ và $(D'B'C)$ lần lượt tại $H, K$. Khẳng định nào {\\bf sai}?", "Các trung điểm của sáu cạnh $BC, CD, DD', D'A', A'B', B'B$ không thuộc cùng một mặt phẳng", ["$(BDA') \\parallel (B'D'C) $", "$AH=HK=KC'$", "$H, K$ lần lượt là trọng tâm của các tam $BDA'$ và $B'D'C$"],
         "Ta có $BD \\parallel B'D'$ và $A'B \\parallel D'C$, suy ra $(BDA') \\parallel (B'D'C)$.\\\\\nTrong mặt phẳng $(AA'C'C)$, tam giác $AA'C$ có $AO$ và $A'I$ là hai đường trung tuyến, do đó $H=AC' \\cap (A'BD)$ là trọng tâm tam giác $A'BD$, tương tự $K$ là trọng tâm tam giác $CB'D'$.\\\\\nÁp dụng định lí Ta-lét trong không gian với cặp mặt phẳng song song $(BDA') \\parallel (B'D'C) $ và 2 cát tuyến $AOC, AHK$, ta có $\\dfrac{AH}{HK}=\\dfrac{AO}{OC}=1$ suy ra $AH=HK$. Tương tự ta có $C'K=HK$.",
         "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n\t\t\\def\\bc{4} \n\t\t\\def\\ba{2} \n\t\t\\def\\h{4} \n\t\t\\def\\gocB{35} \n\t\t\\coordinate[label=below left:$B$] (B) at (0,0);\n\t\t\\coordinate[label=above left:$A$] (A) at (\\gocB:\\ba);\n\t\t\\coordinate[label=below:$C$] (C) at (\\bc,0);\n\t\t\\coordinate[label=right:$D$] (D) at ($(C)-(B)+(A)$);\n\t\t\\coordinate (H) at ($(B)!0.4!(D)$); \n\t\t\\coordinate[label=above left:$A'$] (A') at ($(H)+(90:\\h)$);\n\t\t\\coordinate[label=left:$B'$] (B') at ($(B)-(A)+(A')$);\n\t\t\\coordinate[label=below right:$C'$] (C') at ($(C)-(A)+(A')$);\n\t\t\\coordinate[label=right:$D'$] (D') at ($(D)-(A)+(A')$);\n\t\t\\coordinate[label=below:$O$] (O) at ($(A)!.5!(C)$);\n\t\t\\coordinate[label=above:$O'$] (O') at ($(A')!.5!(C')$);\n\t\t\\coordinate[label=right:$H$] (H) at ($(A')!2/3!(O)$);\n\t\t\\coordinate[label=left:$K$] (K) at ($(H)!.5!(C')$);\n\t\t\\draw (B')--(B)--(C)--(D)--(D')--(A')--(B')--(C')--(D')--(B')--(C)--(C')(C)--(D');\n\t\t\\draw[dashed] (O')--(C)--(A)--(D)--(B)--(A')--(D) (O)--(A')--(A)--(B) (A)--(C');\n\t\t\\foreach \\diem in {A,B,C,D,A',B',C',D',O,H,O',K}\t\\fill (\\diem)circle(1.5pt);\n\t\t\\end{tikzpicture}"),
        ('Qua phép chiếu song song, tính chất nào sau đây \\textbf{không} được bảo toàn?', 'chéo nhau', ['đồng qui', 'song song', 'thẳng hàng'],
         'Qua phép chiếu song song, tính chất chéo nhau không được bảo toàn.',
         ''),
    ]
    cauTN = ""
    for i in _chon_chi_muc(len(MAU), socau):
        hoi, dung, nhieu, giai, hinh = MAU[i]
        cauTN += MC_SA_answer_text(hoi, dung, list(nhieu), giai, hinh or 0, 0, dang)
    return cauTN


def L11_C4_B14_TH069_MC_A_02(socau, dang=1):
    """Trắc nghiệm - 3 câu từ ngân hàng cố định (CD001, CD002, CD003)."""
    MAU = [
        ('Hình chiếu song song của hai đường thẳng chéo nhau không thể có vị trí nào trong các vị trí tương đối sau?', 'Chéo nhau', ['Cắt nhau', 'Song song', 'Trùng nhau'],
         'Do hình chiếu của hai đường thẳng ban đầu nằm trên cùng một mặt phẳng nên chúng không thể chéo nhau.',
         ''),
        ('Hình chiếu của hình chữ nhật không thể là hình nào trong các hình sau?', 'Hình thang', ['Hình bình hành', 'Hình chữ nhật', 'Hình thoi'],
         'Do phép chiếu song song biến hai đường thẳng song song thành hai đường thẳng song song hoặc trùng nhau, nên không thể có Hình thang.',
         ''),
        ('Cho hình chóp $S.ABCD$ có đáy là hình bình hành, gọi $M$ là trung điểm của $SC$.\nHình chiếu song song của điểm $M$ theo phương $AC$ lên mặt phẳng $(SAD)$ là điểm nào sau đây?', 'Trung điểm của $SA$', ['Trung điểm của $SB$', 'Trung điểm của $SD$', 'Điểm $D$'],
         'Gọi $N$ là trung điểm $SA$.\\\\\nKhi đó $MN \\parallel AC$ nên hình chiếu song song của điểm $M$ lên mặt phẳng $(SAD)$ là trung điểm $SA$.',
         '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n\\def\\bc{4} \n\\def\\ba{2} \n\\def\\h{4} \n\\def\\gocB{30} \n\\coordinate[label=below left:$B$] (B) at (0,0);\n\\coordinate[label=above left:$A$] (A) at (\\gocB:\\ba);\n\\coordinate[label=below:$C$] (C) at (\\bc,0);\n\\coordinate[label=right:$D$] (D) at ($(C)-(B)+(A)$);\n\\coordinate[label=above:$S$] (S) at ($(A)+(0:.5)+(90:\\h)$);\n\\coordinate[label=right:$M$] (M) at ($(S)!.5!(C)$);\n\\coordinate[label=left:$N$] (N) at ($(S)!.5!(A)$);\n\\draw (B)--(C)--(D)--(S)--cycle (S)--(C);\n\\draw[dashed] (C)--(A)--(D) (M)--(N) (S)--(A)--(B);\n\\foreach \\diem in {A,B,C,D,S,M,N}\t\\fill (\\diem)circle(1.5pt);\n\\newcommand{\\gocv}[4][black]{\\draw[#1] ($(#3)!5pt!(#2)$)--($(#3)!2!($($(#3)!5pt!(#2)$)!.5!($(#3)!5pt!(#4)$)$)$)--($(#3)!5pt!(#4)$);}\n\n\\end{tikzpicture}'),
    ]
    cauTN = ""
    for i in _chon_chi_muc(len(MAU), socau):
        hoi, dung, nhieu, giai, hinh = MAU[i]
        cauTN += MC_SA_answer_text(hoi, dung, list(nhieu), giai, hinh or 0, 0, dang)
    return cauTN


def L11_C4_B14_TH070_MC_A_02(socau, dang=1):
    """Trắc nghiệm - 3 câu từ ngân hàng cố định (CD001, CD002, CD003)."""
    MAU = [
        ('Chọn mệnh đề đúng trong các mệnh đề sau đây?', 'Trong không gian hai đường thẳng chéo nhau thì không có điểm chung', ['Trong không gian hai đường thẳng phân biệt cùng song song với một mặt phẳng thì song song với nhau', 'Nếu mặt phẳng $(P)$ chứa hai đường thẳng cùng song song với mặt phẳng $(Q)$ thì $(P)$ và $(Q)$ song song với nhau', 'Trong không gian hình biểu diễn của một góc thì phải là một góc bằng nó'],
         'Mệnh đề đúng là \\lq\\lq Trong không gian hai đường thẳng chéo nhau thì không có điểm chung.\\rq\\rq',
         ''),
        ('Trong các hình sau\n\\begin{tikzpicture}[scale=0.6, font=\\footnotesize,line join=round, line cap=round,>=stealth]\n\\def\\h{4}\n\\path\n(0,0) coordinate (B)\n(2,1.5) coordinate (C)\n(5,0) coordinate (D)\n(2,4.5) coordinate (A)\n(B)+(-20:2) node{(II)}\n;\n\\draw\n(A)--(B)--(D)--cycle\n;\n\\draw[dashed]\n(C)--(B) (A)--(C) (C)--(D)\n;\n\\foreach \\p/\\g in {A/90,B/180,C/30,D/0}\n\\draw[fill=black] (\\p) circle (1.5pt)+(\\g:0.3) node{$\\p$};\n\\end{tikzpicture}\n\\begin{tikzpicture}[scale=0.6, font=\\footnotesize,line join=round, line cap=round,>=stealth]\n\\def\\h{4}\n\\path\n(0,0) coordinate (B)\n(2,0) coordinate (C)\n(5,0) coordinate (D)\n(2,4.5) coordinate (A)\n(C)+(-60:1) node{(III)}\n;\n\\draw\n(A)--(B)--(D)--cycle\n(A)--(C)\n;\n\\foreach \\p/\\g in {A/90,B/180,C/-90,D/0}\n\\draw[fill=black] (\\p) circle (1.5pt)+(\\g:0.3) node{$\\p$};\n\\end{tikzpicture}\n\\begin{tikzpicture}[scale=0.6, font=\\footnotesize,line join=round, line cap=round,>=stealth]\n\\def\\h{4}\n\\path\n(0,0) coordinate (B)\n(2,1.5) coordinate (C)\n(5,0) coordinate (D)\n(2,4.5) coordinate (A)\n(B)+(-20:2) node{(VI)}\n;\n\\draw\n(A)--(B)--(D)--cycle\n(C)--(B) (A)--(C) (C)--(D)\n;\n\\foreach \\p/\\g in {A/90,B/180,C/40,D/0}\n\\draw[fill=black] (\\p) circle (1.5pt)+(\\g:0.3) node{$\\p$};\n\\end{tikzpicture}\nHình nào có thể là hình biểu diễn của một hình tứ diện?', '(I), (II), (III), (IV)', ['(I)', '(I), (II)', '(I), (II), (IV)'],
         'Tất cả các hình trên đều có thể là biểu diễn của một tứ diện.',
         '\\begin{tikzpicture}[scale=0.6, font=\\footnotesize,line join=round, line cap=round,>=stealth]\n\t\t\t\\def\\h{4}\n\t\t\t\\path\n\t\t\t(0,0) coordinate (D)\n\t\t\t(1,-2) coordinate (C)\n\t\t\t(4,0) coordinate (B)\n\t\t\t(2,3) coordinate (A)\n\t\t\t(C)+(-50:0.7) node{(I)}\n\t\t\t;\n\t\t\t\\draw\n\t\t\t(D)--(C)--(B)\n\t\t\t(A)--(B) (A)--(C) (A)--(D)\n\t\t\t;\n\t\t\t\\draw[dashed] (D)--(B)\n\t\t\t;\n\t\t\t\\foreach \\p/\\g in {A/90,B/0,C/-110,D/180}\n\t\t\t\\draw[fill=black] (\\p) circle (1.5pt)+(\\g:0.3) node{$\\p$};\n\t\t\\end{tikzpicture}'),
        ('Trong không gian, khẳng định nào sau đây đúng?', 'Hình biểu diễn của một hình tròn qua phép chiếu song song có thể là một hình elip', ['Phép chiếu song song luôn biến hai đường thẳng song song thành hai đường thẳng song song', 'Hình chiếu song song của một đường thẳng là một đường thẳng', 'Phép chiếu song song biến ba điểm thẳng hàng thành ba điểm thẳng hàng và không làm thay đổi thứ tự ba điểm đó'],
         '\\begin{itemize}\n\\item Phương chiếu song song với $(a, b)$ với $a\\parallel b$ thì ảnh là hai đường thẳng trùng nhau.\n\\item Phương chiếu song song với đường thẳng thì hình chiếu là một điểm.\n\\item Phương chiếu tạo với mặt phẳng chứa đường tròn một góc nhọn thì được một hình elip.\n\\item Phương chiếu song song với đường thẳng chứa ba điểm thì ảnh là ba điểm trùng nhau (một điểm).\n\\end{itemize}',
         ''),
    ]
    cauTN = ""
    for i in _chon_chi_muc(len(MAU), socau):
        hoi, dung, nhieu, giai, hinh = MAU[i]
        cauTN += MC_SA_answer_text(hoi, dung, list(nhieu), giai, hinh or 0, 0, dang)
    return cauTN


def L11_C4_B14_VD071_MC_A_02(socau, dang=1):
    """Trắc nghiệm - 4 câu từ ngân hàng cố định (CD001, CD002, CD003, CD004)."""
    MAU = [
        ('Cho tứ diện diện $ABCD$. Gọi $M,N,K$ lần lượt là trung điểm của $AB$, $AD$, $MN$ và $L$ là một điểm nằm trên đoạn $BD$ sao cho $BL=\\dfrac{1}{4}BD$.', '$KL\\parallel AB$', ['$KQ\\parallel MC$', '$KL\\parallel NC$', '$KQ\\parallel BC$'],
         'Gọi $Q$ là trung điểm $BD$.\\\\\nQua phép chiếu song song theo phương $AB$ lên mặt phẳng $BCD$ biến:\\\\\n$A$ thành $B$.\\\\\n$N$ thành $Q$.\\\\\nVì $BL=\\dfrac{1}{4}BD=\\dfrac{1}{2}BQ$ suy ra $L$ là trung điểm $BQ$.\\\\\nDo đó phép chiếu song song theo phương $AB$ lên $(BCD)$ biến $K$ thành $L$.\\\\\nVậy $KL\\parallel AB$.',
         '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n\t\t\\def\\ac{4} \n\t\t\\def\\ab{3} \n\t\t\\def\\as{4} \n\t\t\\def\\gocA{40} \n\t\t\\coordinate[label=left:$A$] (A) at (0,0);\n\t\t\\coordinate[label=right:$C$] (C) at (\\ac,0);\n\t\t\\coordinate[label=below left:$B$] (B) at (-\\gocA:\\ab);\n\t\t\\coordinate[label=above:$D$] (D) at (70:\\as);\n\t\t\\coordinate[label=below:$M$] (M) at ($(A)!.5!(B)$);\n\t\t\\coordinate[label=left:$N$] (N) at ($(A)!.5!(D)$);\n\t\t\\coordinate[label=left:$K$] (K) at ($(M)!.5!(N)$);\n\t\t\\coordinate[label=right:$Q$] (Q) at ($(B)!.5!(D)$);\n\t\t\\coordinate[label=right:$L$] (L) at ($(B)!.5!(Q)$);\n\t\t\\draw (A)--(B)--(C)--(D)--cycle (D)--(B) (K)--(L)--(M)--(N)--(Q)--(K);\n\t\t\\draw[dashed] (A)--(C);\n\t\t\\foreach \\diem in {A,B,C,D,N,M,K,L,Q}\\fill (\\diem)circle(1.5pt);\n\t\t\\end{tikzpicture}'),
        ('Cho tứ diện $ABCD$. Gọi $I, J$ là hai điểm di động trên $AD, BC$ sao cho luôn có $\\dfrac{IA}{ID}=\\dfrac{JB}{JC}$. Đường thẳng $IJ$ luôn song song với một mặt phẳng cố định nào?', 'Mặt phẳng đi qua $AB$ và song song với $CD$', ['Mặt phẳng đi qua $AC$ và song song với $BD$', 'Mặt phẳng đi qua $AC$ và song song với $AB$', 'Mặt phẳng đi qua trung tuyến tam giác $ABD$ và song song với $AC$'],
         'Qua $I$ ta vẽ $IH \\parallel CD, (H \\in AC)$. Ta có $\\dfrac{HA}{HC}=\\dfrac{IA}{ID}$, kết hợp với giải thiết $\\dfrac{IA}{ID}=\\dfrac{JB}{JC}$, suy ra $HJ \\parallel AB$ do đó mặt phẳng $(IJH) \\parallel (AB)$ và $(IJH) \\parallel CD$.\\\\\nGọi $(\\alpha)$ là mặt phẳng cố định đi qua $AB$ và song song $CD$ ta có $IJ \\parallel (\\alpha)$.',
         '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n\t\t\\def\\ac{5} \n\t\t\\def\\ab{3} \n\t\t\\def\\as{3} \n\t\t\\def\\gocA{40} \n\t\t\\coordinate[label=left:$D$] (D) at (0,0);\n\t\t\\coordinate[label=right:$C$] (C) at (\\ac,0);\n\t\t\\coordinate[label=below left:$B$] (B) at (-\\gocA:\\ab);\n\t\t\\coordinate[label=above:$A$] (A) at (60:\\as);\n\t\t\\coordinate[label=left:$I$] (I) at ($(D)!.35!(A)$);\n\t\t\\coordinate[label=below right:$J$] (J) at ($(C)!.35!(B)$);\n\t\t\\coordinate[label=above right:$H$] (H) at ($(C)!.35!(A)$);\n\t\t\\draw (D)--(B)--(C)--(A)--cycle (B)--(A) (H)--(J);\n\t\t\\draw[dashed] (D)--(C) (J)--(I)--(H);\n\t\t\\foreach \\diem in {A,B,C,D,H,I,J}\\fill (\\diem)circle(1.5pt);\n\t\t\\end{tikzpicture}'),
        ("Cho hình lập phương $ABCD.A'B'C'D'$ cạnh $a$. Trên $AB, CC', C'D', AA'$ lần lượt lấy các điểm $M, N, P, Q$ sao cho $AM=C'N=C'P=AQ=x$ $(0 \\le x \\le a)$. Gọi $R, S$ lần lượt là trung điểm các cạnh $BC, A'D'$. Mặt phẳng $(MNP)$ luôn chứa một đường thẳng cố định là", '$RS$', ["$A'B$", "đi qua $S$ song songg với $A'C$", "đi qua $R$ song song với $AC'$"],
         "Ta có $AQ=NC'$ và $AQ \\parallel NC'$, suy ra  $MNPQ$ là hình bình hành.\\\\\nMặt khác $AM=AQ=x; AB=AA'=a$, suy ra $MQ \\parallel A'B$, do đó $(MNPQ) \\parallel A'B$.\\\\\nVậy $(MNPQ)$ chứa đường thẳng cố định đi qua $O$ và song song $A'B$, đó là $RS$.",
         "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n\t\t\t\\def\\bc{4} \n\t\t\t\\def\\ba{2} \n\t\t\t\\def\\h{4} \n\t\t\t\\def\\gocB{35} \n\t\t\t\\coordinate[label=below left:$B$] (B) at (0,0);\n\t\t\t\\coordinate[label=below:$A$] (A) at (\\gocB:\\ba);\n\t\t\t\\coordinate[label=below:$C$] (C) at (\\bc,0);\n\t\t\t\\coordinate[label=right:$D$] (D) at ($(C)-(B)+(A)$);\n\t\t\t\\coordinate[label=above left:$A'$] (A') at ($(A)+(90:\\h)$);\n\t\t\t\\coordinate[label=left:$B'$] (B') at ($(B)-(A)+(A')$);\n\t\t\t\\coordinate[label=above:$C'$] (C') at ($(C)-(A)+(A')$);\n\t\t\t\\coordinate[label=right:$D'$] (D') at ($(D)-(A)+(A')$);\n\t\t\t\\coordinate[label=below:$R$] (R) at ($(B)!.5!(C)$);\n\t\t\t\\coordinate[label=above:$S$] (S) at ($(A')!.5!(D')$);\n\t\t\t\\coordinate[label=left:$M$] (M) at ($(A)!.35!(B)$);\n\t\t\t\\coordinate[label=left:$N$] (N) at ($(C')!.35!(C)$);\n\t\t\t\\coordinate[label=above:$P$] (P) at ($(C')!.35!(D')$);\n\t\t\t\\coordinate[label=left:$Q$] (Q) at ($(A)!.35!(A')$);\n\t\t\t\\coordinate[label=left:$O$] (O) at ($(M)!.5!(P)$);\n\t\t\t\\draw (B')--(B)--(C)--(D)--(D')--(A')--(B')--(C')--(D') (C)--(C') (N)--(P);\n\t\t\t\\draw[dashed] (A)--(B)--(A')--(A)--(D)  (M)--(Q)--(P)--(M)--(N) (R)--(S);\n\t\t\t\\foreach \\diem in {A,B,C,D,A',B',C',D',M,N,P,Q,R,O,S}\t\\fill (\\diem)circle(1.5pt);\n\t\t\t\\end{tikzpicture}"),
        ("Cho hình hộp $ABCD.A'B'C'D'$. Hai điểm $M, N$ lần lượt nằm trên hai cạnh $AD, CC'$ sao cho $\\dfrac{AM}{MD}=\\dfrac{CN}{NC'}$. Thiết diện của hình hộp cắt bởi mặt phẳng qua $MN$ và song song với $(ACB')$ là", 'Lục giác', ['Hình bình hành', 'Ngũ giác', 'Hình thang'],
         "Gọi $I$ là điểm trên $AA'$ sao cho $\\dfrac{AI}{IA'}=\\dfrac{AM}{MD}$ suy ra $IM \\parallel A'D \\parallel CB'$.\\\\\nMặt khác $\\dfrac{AI}{IA'}=\\dfrac{CN}{NC'}$ suy ra $IN \\parallel AC$ do đó $(MNI) \\parallel (ACB')$.\\\\\nQua $M$ kẻ $ME \\parallel AC$ $(E \\in DC)$; qua $N$ kẻ $NF \\parallel B'C'$ $(F \\in B'C')$; qua $F$ kẻ $FK \\parallel A'C'$ $(K \\in A'B')$. Thiết diện cần tìm là lục giác $MENFKI$.",
         "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n\t\t\t\\def\\bc{5} \n\t\t\t\\def\\ba{2} \n\t\t\t\\def\\h{4} \n\t\t\t\\def\\gocB{35} \n\t\t\t\\coordinate[label=below left:$B$] (B) at (0,0);\n\t\t\t\\coordinate[label=above left:$A$] (A) at (\\gocB:\\ba);\n\t\t\t\\coordinate[label=below:$C$] (C) at (\\bc,0);\n\t\t\t\\coordinate[label=right:$D$] (D) at ($(C)-(B)+(A)$);\n\t\t\t\\coordinate (H) at ($(B)!0.4!(D)$); \n\t\t\t\\coordinate[label=above left:$A'$] (A') at ($(H)+(90:\\h)$);\n\t\t\t\\coordinate[label=left:$B'$] (B') at ($(B)-(A)+(A')$);\n\t\t\t\\coordinate[label=below right:$C'$] (C') at ($(C)-(A)+(A')$);\n\t\t\t\\coordinate[label=right:$D'$] (D') at ($(D)-(A)+(A')$);\n\t\t\t\\coordinate[label=below:$M$] (M) at ($(A)!.3!(D)$);\n\t\t\t\\coordinate[label=right:$N$] (N) at ($(C)!.3!(C')$);\n\t\t\t\\coordinate[label=left:$I$] (I) at ($(A)!.3!(A')$);\n\t\t\t\\coordinate[label=below right:$E$] (E) at ($(C)!.3!(D)$);\n\t\t\t\\coordinate[label=above:$F$] (F) at ($(B')!.3!(C')$);\n\t\t\t\\coordinate[label=left:$K$] (K) at ($(B')!.3!(A')$);\n\t\t\t\\draw (B')--(B)--(C)--(D)--(D')--(A')--(B')--(C')--(D') (K)--(F)--(N)--(E)(B')--(C)--(C')--(A');\n\t\t\t\\draw[dashed] (C)--(A)--(D)--(B) (A')--(A)--(B) (N)--(I)--(M)--(E) (A')--(D) (K)--(I);\n\n\n\t\t\t\\foreach \\diem in {A,B,C,D,A',B',C',D',M,N,I,E,F,K}\t\\fill (\\diem)circle(1.5pt);\n\t\t\t\\end{tikzpicture}"),
    ]
    cauTN = ""
    for i in _chon_chi_muc(len(MAU), socau):
        hoi, dung, nhieu, giai, hinh = MAU[i]
        cauTN += MC_SA_answer_text(hoi, dung, list(nhieu), giai, hinh or 0, 0, dang)
    return cauTN


def L11_C4_B14_VD071_SA_A_02(socau, dang=2):
    """Trả lời ngắn - 7 câu từ ngân hàng cố định (CD001, CD002, CD003, CD004, CD005, CD006, CD007); đáp số ≤ 4 ký tự."""
    MAU = [
        ('Cho tứ diện $ABC D$. Điểm $G$ là trọng tâm của tam giác $ABC$ và $M$ là trung điểm $A B$. Hình chiếu song song của điểm $M$ và $G$ theo phương $C D$ lên mặt phẳng $(ABD)$ là $E$. Khi đó $\\overrightarrow{MA}+\\overrightarrow{MB}+\\overrightarrow{MD}=k\\overrightarrow{ME}$. Với điểm $M$ bất kỳ, giá trị của $k$ bằng', '3',
         'Vì $M$ thuộc mặt phẳng $(ABD)$ nên hình chiếu song song của $M$ theo phương $C D$ lên mặt phẳng $(ABD)$ cũng là chính nó.\\\\\nGọi $E$ là trọng tâm tam giác $ABD$. Vì $G$, $E$ lần lượt là trọng tâm của tam giác $ABC$, $ABD$ nên $\\dfrac{MG}{MC}=\\dfrac{ME}{MD}=\\dfrac{1}{3} \\Rightarrow GE \\parallel CD$ (định lí Thalès).\\\\\nVậy hình chiếu song song của điểm $G$ theo phương $CD$ lên mặt phẳng $(ABD)$ là trọng tâm $E$ của tam giác $ABD$.\\\\\nKhi đó với điểm $M$ bất kỳ, ta có $\\overrightarrow{MA}+\\overrightarrow{MB}+\\overrightarrow{MD}=3\\overrightarrow{ME}$ nên giá trị của $k$ bằng $3$.',
         ''),
        ('Cho hình chóp $S.ABCD$, đáy là hình thang ($AB\\parallel CD$). Gọi $M$ là trung điểm của $SB$. Mặt phẳng qua $DM$, song song với $AB$ cắt đường thẳng $SC$ tại $Q$. Tính tỉ số $\\dfrac{SC}{SQ}$.', '1',
         'Gọi $(\\alpha)$ là mặt phẳng qua $DM$ và song song với $AB$. \\\\\nVì $AB\\parallel(\\alpha)$ và $AB\\subset(ABCD)$ nên giao tuyến của $(\\alpha)$ và $(ABCD)$ là đường thẳng qua $D$ và song song với $AB$. Ta có $DC\\parallel AB$ nên $DC$ chính là giao tuyến của $(\\alpha)$ và $(ABCD)$. Do đó $(\\alpha)$ cắt $SC$ tại $C$, tức là $Q$ trùng với $C$. Vì vậy $\\dfrac{SC}{SQ}=1$.',
         '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n\t\t\t\\def\\bc{4} \n\t\t\t\\def\\ba{2} \n\t\t\t\\def\\h{4} \n\t\t\t\\def\\gocB{30} \n\t\t\t\\coordinate[label=below left:$B$] (B) at (0,0);\n\t\t\t\\coordinate[label=above left:$A$] (A) at (\\gocB:\\ba);\n\t\t\t\\coordinate[label=below:$C$] (C) at (\\bc,0);\n\t\t\t\\coordinate[label=right:$D$] (D) at ($.8*(A)-.8*(B)+(C)$);\n\t\t\t\\coordinate[label=above:$S$] (S) at ($(A)+(0:.5)+(90:\\h)$);\n\t\t\t\\coordinate[label=left:$N$] (N) at ($(A)!.5!(S)$);\n\t\t\t\\coordinate[label=left:$M$] (M) at ($(B)!.5!(S)$);\n\t\t\t\\draw (B)--(C)--(D)--(S)--cycle (S)--(C)--(M);\n\t\t\t\\draw[dashed] (A)--(D)--(M)--(N)--(D) (S)--(A)--(B);\n\t\t\t\\foreach \\diem in {A,B,C,D,S,M,N}\t\\fill (\\diem)circle(1.5pt);\n\t\t\t\\end{tikzpicture}'),
        ("Cho lăng trụ tam giác $ABC.A' B' C$. Trên đường thẳng $B A$ lấy điểm $M$ sao cho $A$ nằm giữa $B$ và $M$, $M A=\\dfrac{1}{2} $A$ B$. Gọi $E$ là trung điểm của $A C$. Gọi $D=BC\\cap(M B' E)$. Tính tỉ số $\\dfrac{B D}{C D}$.", '3',
         "Trong $(ABB'A')$ gọi $K=M B'\\cap AA'$. Trong $(ABC)$ gọi $D=ME\\cap CB$.\\\\ Thiết diện là tứ giác $DEK B'$.\nKẻ $EF\\parallel  AB\\,(F \\in CB)$. Khi đó $E F$ là đường trung bình của tam giác $ABC$ và $E F=\\dfrac{A B}{2}$.\\\\\nXét tam giác $DBM$ ta có $\\dfrac{F D}{B D}=\\dfrac{E F}{B M}=\\dfrac{1}{3} \\Rightarrow FD=\\dfrac{1}{2} FB=\\dfrac{1}{2} FC$ suy ra $D$ là trung điểm của $F C$ do đó $\\dfrac{B D}{C D}=3$.",
         "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n\t\\def\\ac{4} \n\t\\def\\ab{2} \n\t\\def\\ben{4} \n\t\\def\\gocnghieng{75} \n\t\\def\\gocA{50} \n\t\\coordinate[label=left:$A$] (A) at (0,0);\n\t\\coordinate[label=right:$C$] (C) at (\\ac,0);\n\t\\coordinate[label=below left:$B$] (B) at (-\\gocA:\\ab);\n\t\\coordinate[label=left:$A'$] (A') at ($(A)+(\\gocnghieng:\\ben)$);\n\t\\coordinate[label=above :$B'$] (B') at ($(B)-(A)+(A')$);\n\t\\coordinate[label=right:$C'$] (C') at ($(C)-(A)+(A')$);\n\t\\coordinate[label=left:$M$] (M) at ($(A)+.5*(A)-.5*(B)$);\n\t\\coordinate[label=above:$E$] (E) at ($(A)!.5!(C)$);\n\t\\coordinate[label=below right:$F$] (F) at ($(B)!.5!(C)$);\n\t\\coordinate[label=below right:$D$] (D) at ($(F)+.5*(F)-.5*(B)$);\n\t\\draw (A')--(A)--(B)--(C)--(C')--(A')--(B')--(C') (B)--(B')--(M)--(A) (B')--(D);\n\t\\draw[dashed] (A)--(C) (M)--(D) (F)--(E);\n\t\\foreach \\diem in {A,B,C,A',B',C',E,F,D,M} \\fill (\\diem)circle(1.5pt);\n\t\\end{tikzpicture}"),
        ("Cho tứ diện $ABCD$ và $M$ là điểm bất kì thuộc miền trong của tam giác $BCD$. Gọi $B'$, $C'$, $D'$ lần lượt là hình chiếu song song của $M$ theo các phương $AB$, $AC$, $AD$ lên các mặt $(ACD)$, $(ABD)$, $(ABC)$. Tính $\\dfrac{MB'}{AB}+\\dfrac{MC'}{AC}+\\dfrac{MD'}{AD}$.", '1',
         "Trong tam giác $ABI$ ta có $\\dfrac{MB'}{AB}=\\dfrac{MI}{BI}$.\\\\\nTương tự ta cũng có $\\dfrac{MC'}{AC}=\\dfrac{MJ}{CJ}$ và $\\dfrac{MD'}{AD}=\\dfrac{MK}{DK}$.\\\\\nDễ thấy rằng $\\dfrac{S_{MBD}}{S_{CBD}}=\\dfrac{MJ}{CJ}$, $\\dfrac{S_{MCD}}{S_{BCD}}=\\dfrac{MI}{BI}$, $\\dfrac{S_{MBC}}{S_{DBC}}=\\dfrac{MK}{DK}$.\\\\\nCộng các đẳng thức với nhau vế theo vế ta được $$\\dfrac{MB'}{AB}+\\dfrac{MC'}{AC}+\\dfrac{MD'}{AD}=1.$$",
         "\\begin{tikzpicture}[scale=0.5]\n\t\\draw [dashed] (2.,5.)-- (10.,5.);\n\t\\draw [line width=1.2pt] (2.,5.)-- (4.,2.);\n\t\\draw [line width=1.2pt] (4.,2.)-- (10.,5.);\n\t\\draw [line width=1.2pt] (3.,11.)-- (2.,5.);\n\t\\draw [line width=1.2pt] (3.,11.)-- (4.,2.);\n\t\\draw [line width=1.2pt] (3.,11.)-- (10.,5.);\n\t\\draw [line width=1.2pt] (3.,11.)-- (7.,3.5);\n\t\\draw [dashed] (2.,5.)-- (7,3.5);\n\t\\draw [dashed] (10.,5.)-- (3.,3.5);\n\t\\draw [dashed] (4.,2.)-- (6.,5.);\n\t\\draw [dashed] (5.4,4)-- (5.7,6);\n\t\\begin{scriptsize}\n\t\\draw (2.14,5.33) node[left] {$B$};\n\t\\draw (10.14,5.33) node {$D$};\n\t\\draw (4.14,2.1) node [below]{$C$};\n\t\\draw (3.14,11.33) node {$A$};\n\t\\draw (7.3,3.83) node [below right]{$I$};\n\t\\draw (3,3.81) node [below left]{$K$};\n\t\\draw (6.14,5.33) node [right]{$J$};\n\t\\draw (5.5,4.1) node [below]{$M$};\n\t\\draw (5.82,6.31) node [above]{$B'$};\n\t\\end{scriptsize}\n\t\\end{tikzpicture}"),
        ("Cho tứ diện $ABCD$ và $M$ là điểm bất kì thuộc miền trong của tam giác $BCD$. Gọi $B'$, $C'$, $D'$ lần lượt là hình chiếu song song của $M$ theo các phương $AB$, $AC$, $AD$ lên các mặt $(ACD)$, $(ABD)$, $(ABC)$. Tìm giá trị lớn nhất của $\\dfrac{MB'}{AB}\\cdot\\dfrac{MC'}{AC}\\cdot\\dfrac{MD'}{AD}$ là $\\dfrac{a}{b}$ với $a,b$ nguyên và $(a,b)=1$. Giá trị của $a+b$ bằng", '10',
         "Trong tam giác $ABI$ ta có $\\dfrac{MB'}{AB}=\\dfrac{MI}{BI}$.\\\\\nTương tự ta cũng có $\\dfrac{MC'}{AC}=\\dfrac{MJ}{CJ}$ và $\\dfrac{MD'}{AD}=\\dfrac{MK}{DK}$.\\\\\nDễ thấy rằng $\\dfrac{S_{MBD}}{S_{CBD}}=\\dfrac{MJ}{CJ}$, $\\dfrac{S_{MCD}}{S_{BCD}}=\\dfrac{MI}{BI}$, $\\dfrac{S_{MBC}}{S_{DBC}}=\\dfrac{MK}{DK}$.\\\\\nCộng các đẳng thức với nhau vế theo vế ta được\n$$\\dfrac{MB'}{AB}+\\dfrac{MC'}{AC}+\\dfrac{MD'}{AD}=1$$\nTheo bất đẳng thức AM-GM cho bộ ba số không âm ta có\n$$\\dfrac{MB'}{AB}\\cdot\\dfrac{MC'}{AC}\\cdot\\dfrac{MD'}{AD}\\leq \\left (\\dfrac{\\dfrac{MB'}{AB}+\\dfrac{MC'}{AC}+\\dfrac{MD'}{AD}}{3}\\right )^3=\\dfrac{1}{9}.$$\nDấu bằng xảy ra khi $\\dfrac{MB'}{AB}=\\dfrac{MC'}{AC}=\\dfrac{MD'}{AD}$ hay $\\dfrac{MI}{BI}=\\dfrac{MJ}{CJ}=\\dfrac{MK}{DK}=\\dfrac{1}{3}$, tức $M$ là trọng tâm tam giác $ABC$.",
         "\\begin{tikzpicture}[scale=0.5]\n\t\\draw [dashed] (2.,5.)-- (10.,5.);\n\t\\draw [line width=1.2pt] (2.,5.)-- (4.,2.);\n\t\\draw [line width=1.2pt] (4.,2.)-- (10.,5.);\n\t\\draw [line width=1.2pt] (3.,11.)-- (2.,5.);\n\t\\draw [line width=1.2pt] (3.,11.)-- (4.,2.);\n\t\\draw [line width=1.2pt] (3.,11.)-- (10.,5.);\n\t\\draw [line width=1.2pt] (3.,11.)-- (7.,3.5);\n\t\\draw [dashed] (2.,5.)-- (7,3.5);\n\t\\draw [dashed] (10.,5.)-- (3.,3.5);\n\t\\draw [dashed] (4.,2.)-- (6.,5.);\n\t\\draw [dashed] (5.4,4)-- (5.7,6);\n\t\\begin{scriptsize}\n\t\\draw (2.14,5.33) node[left] {$B$};\n\t\\draw (10.14,5.33) node {$D$};\n\t\\draw (4.14,2.1) node [below]{$C$};\n\t\\draw (3.14,11.33) node {$A$};\n\t\\draw (7.3,3.83) node [below right]{$I$};\n\t\\draw (3,3.81) node [below left]{$K$};\n\t\\draw (6.14,5.33) node [right]{$J$};\n\t\\draw (5.5,4.1) node [below]{$M$};\n\t\\draw (5.82,6.31) node [above]{$B'$};\n\t\\end{scriptsize}\n\t\\end{tikzpicture}"),
        ('Cho hình chóp $S.ABCD$ đáy là hình bình hành tâm $O$. Điểm $M$ di động trên $SC$ ($M$ không trùng với $S$ và $C$), $(\\alpha)$ là mặt phẳng chứa $AM$ và song song với $BD$. Gọi $H$ và $K$ lần lượt là giao điểm của $(\\alpha)$ với $SB$ và $SD$. Giá trị của biểu thức $\\dfrac{SB}{SH}+\\dfrac{SD}{SK}-\\dfrac{SC}{SM}$ có giá trị bằng', '1',
         'Gọi $I$ là giao điểm của $SO$ và $AM$, $J$ là trung điểm của $MC$.\\\\\nVì $(\\alpha) \\parallel BD$ $(\\alpha)$ cắt mặt phẳng $(SBD)$ theo giao tuyến là đường thẳng $HK$ đi qua $I$ và song song với $BD$ ($H \\in SB$, $K \\in SD$).\\\\\nTheo định lý Ta-lét ta có: $\\dfrac{SB}{SH}=\\dfrac{SO}{SI}=\\dfrac{SD}{SK}$.\\\\\nSuy ra $\\dfrac{SB}{SH}+\\dfrac{SD}{SK}-\\dfrac{SC}{SM}=\\dfrac{2SO}{SI}-\\dfrac{SC}{SM}=\\dfrac{2SJ}{SM}-\\dfrac{SC}{SM}=\\dfrac{2SC-2JC-SC}{SM}=\\dfrac{SC-2JC}{SM}=\\dfrac{SC-MC}{SM}=\\dfrac{SM}{SM}=1$.',
         '\\begin{tikzpicture}[line cap=round,line join=round,>=triangle 45,x=1.0cm,y=1.0cm]\n\t\t\\clip(-1.9,0.48) rectangle (4.66,8.06);\n\t\t\\draw [line width=1.2pt,dash pattern=on 2pt off 2pt] (-1.42,0.82)-- (0.04,3.26);\n\t\t\\draw [line width=1.2pt,dash pattern=on 2pt off 2pt] (0.04,3.26)-- (4.18,3.3);\n\t\t\\draw [line width=1.2pt,dash pattern=on 2pt off 2pt] (0.92,7.34)-- (0.04,3.26);\n\t\t\\draw [line width=1.2pt] (0.92,7.34)-- (-1.42,0.82);\n\t\t\\draw [line width=1.2pt] (-1.42,0.82)-- (2.72,0.86);\n\t\t\\draw [line width=1.2pt] (2.72,0.86)-- (4.18,3.3);\n\t\t\\draw [line width=1.2pt] (0.92,7.34)-- (2.72,0.86);\n\t\t\\draw [line width=1.2pt] (0.92,7.34)-- (4.18,3.3);\n\t\t\\draw [line width=1.2pt,dash pattern=on 2pt off 2pt] (-1.42,0.82)-- (4.18,3.3);\n\t\t\\draw [line width=1.2pt,dash pattern=on 2pt off 2pt] (2.72,0.86)-- (0.04,3.26);\n\t\t\\draw [line width=1.2pt,dash pattern=on 2pt off 2pt] (0.92,7.34)-- (1.38,2.06);\n\t\t\\draw [line width=1.2pt,dash pattern=on 2pt off 2pt] (-1.42,0.82)-- (1.38,2.06);\n\t\t\\draw [line width=1.2pt,dash pattern=on 2pt off 2pt] (1.38,2.06)-- (3.12,4.62);\n\t\t\\draw [line width=1.2pt,dash pattern=on 2pt off 2pt] (0.46,5.23)-- (1.85,3.99);\n\t\t\\draw [line width=1.2pt] (1.85,3.99)-- (-1.42,0.82);\n\t\t\\draw [line width=1.2pt,dash pattern=on 2pt off 2pt] (-1.42,0.82)-- (0.46,5.23);\n\t\t\\draw [line width=1.2pt,dash pattern=on 2pt off 2pt] (0.46,5.23)-- (2.06,5.93);\n\t\t\\draw [line width=1.2pt] (2.06,5.93)-- (1.85,3.99);\n\t\t\\draw (0.7,7.78) node[anchor=north west] {$S$};\n\t\t\\draw (-1.86,0.92) node[anchor=north west] {$A$};\n\t\t\\draw (2.78,0.92) node[anchor=north west] {$B$};\n\t\t\\draw (4.28,3.4) node[anchor=north west] {$C$};\n\t\t\\draw (-0.34,3.38) node[anchor=north west] {$D$};\n\t\t\\draw (1.12,1.92) node[anchor=north west] {$O$};\n\t\t\\draw (2.02,4.18) node[anchor=north west] {$H$};\n\t\t\\draw (0.62,5.64) node[anchor=north west] {$K$};\n\t\t\\draw (0.82,4.7) node[anchor=north west] {$I$};\n\t\t\\draw (2.14,6.16) node[anchor=north west] {$M$};\n\t\t\\draw (3.22,4.82) node[anchor=north west] {$J$};\n\t\t\\begin{scriptsize}\n\t\t\\draw [fill=black] (-1.42,0.82) circle (1.0pt);\n\t\t\\draw [fill=black] (0.04,3.26) circle (1.0pt);\n\t\t\\draw [fill=black] (4.18,3.3) circle (1.0pt);\n\t\t\\draw [fill=black] (2.72,0.86) circle (1.0pt);\n\t\t\\draw [fill=black] (0.92,7.34) circle (1.0pt);\n\t\t\\draw [fill=black] (1.38,2.06) circle (1.0pt);\n\t\t\\draw [fill=black] (2.06,5.93) circle (1.0pt);\n\t\t\\draw [fill=black] (3.12,4.61) circle (1.0pt);\n\t\t\\draw [fill=black] (1.16,4.61) circle (1.0pt);\n\t\t\\draw [fill=black] (0.46,5.23) circle (1.0pt);\n\t\t\\draw [fill=black] (1.85,3.99) circle (1.0pt);\n\t\t\\end{scriptsize}\n\t\t\\end{tikzpicture}'),
        ('Cho hình chóp $S.ABCD$ đáy là hình bình hành, $O$ là tâm của đáy. Trên cạnh $SB$, $SD$ lần lượt lấy điểm $M; N$ sao cho $SM=2MB$ và $SN=\\dfrac{1}{3}SD$. Hình chiếu của $M; N$ qua phép chiếu song song đường thẳng $SO$ lên mặt phẳng chiếu $(ABCD)$ lần lượt là $P; Q$. Tính tỉ số $\\dfrac{OP}{OQ}$.', '2',
         '\\begin{itemize}\n\\item Do $P$ là hình chiếu của $M$ qua phép chiếu song song với phương $SO$ nên ta có\n$MP\\parallel SO \\Rightarrow \\dfrac{BM}{BS}=\\dfrac{BP}{BO}=\\dfrac{1}{3}\n\\Rightarrow \\dfrac{OP}{OB}=\\dfrac{2}{3}\\cdot$\n\\item Tương tự, ta có $\\dfrac{OQ}{OD}=\\dfrac{1}{3}\\cdot$\n\\end{itemize}\nTa được $\\dfrac{OP}{OQ}=\\dfrac{OP:OB}{OQ:OD}=2$ (do $OB=OD$).',
         '\\begin{tikzpicture}[scale=1,line cap=round,line join=round,font=\\footnotesize,>=stealth]\n\t\t\t\\path (0,0) coordinate (A)++(0:4) coordinate (B)++(-130:2)coordinate (C)\n\t\t\t($(A)!.5!(C)$) coordinate (O)++(110:4) coordinate (S)\n\t\t\t($(O)!-1!(B)$) coordinate (D)\n\t\t\t($(S)!2/3!(B)$) coordinate (M) ($(S)!1/3!(D)$) coordinate (N)\n\t\t\t($(O)!2/3!(B)$) coordinate (P) ($(O)!1/3!(D)$) coordinate (Q);\n\t\t\t\\draw[dashed] (D)--(A)--(B)--cycle\n\t\t\t(S)--(A)--(C) (S)--(O)\n\t\t\t(M)--(P) (N)--(Q)\n\t\t\t;\n\t\t\t\\draw (S)--(B)--(C)--(D)--cycle\n\t\t\t(S)--(C);\n\t\t\t\\foreach \\a/\\b in {A/170,B/0,C/-30,D/200,O/-90,S/40,M/50,N/130,P/-90,Q/-90}{\n\t\t\t\t\\fill[draw=black] (\\a)circle(.7pt) ($(\\a)+(\\b:2mm)$)node[scale=.8]{$\\a$};\n\t\t\t}\n\t\t\\end{tikzpicture}'),
    ]
    cau = ""
    for i in _chon_chi_muc(len(MAU), socau):
        hoi, dap, giai, hinh = MAU[i]
        cau += MC_SA_answer_const(hoi, dap, _cd_nhieu_so(dap), giai, hinh or 0, 0, 2)
    return cau


# ----- CLAUDE 29/12/2026 (co Lan): doi cau dan ngau nhien ngay trong ID, xem cach_hoi_chung.py -----
from cach_hoi_chung import ap_dung_chung

ap_dung_chung(globals(), r"^L11_C4_.*_\d\d$")
