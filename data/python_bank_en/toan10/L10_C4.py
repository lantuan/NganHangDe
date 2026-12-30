# ==========================================================
# CHƯƠNG 4 (lớp 10): VECTƠ
#   Bài 7.  Các khái niệm mở đầu
#   Bài 8.  Tổng và hiệu của hai vectơ
#   Bài 9.  Tích của một vectơ với một số
#   Bài 10. Vectơ trong mặt phẳng toạ độ
#   Bài 11. Tích vô hướng của hai vectơ
#
# Nguồn: tệp LopXChuong4.py của cô Lan. Tệp ấy viết theo FORM CŨ (tự mở
# tệp de.tex rồi de.write), nên ở đây viết lại cho đúng khuôn math_type -
# math_type.py GIỮ NGUYÊN, không sửa một dòng nào.
#
# Nội dung toán của cô được giữ ở các dạng NB038, TH042, TH048, VD060,
# VD061; phần còn lại viết mới, đều ghi rõ CLAUDE THEM.
# ==========================================================
import math
import random

from math_type import *
import gan_ma
from gan_ma import ml as _ml  # mã lỗi của phương án nhiễu

# CLAUDE THEM 13/12/2026 - cô Lan duyệt lại. Bảng mã lỗi MỚI (data/ma_loi/L10_C4.json, 25 đơn vị, 80 mã, làm theo đề chẩn đoán).
# Các hàm viết trước đó gắn mã theo bảng CŨ (178 mã) qua loi(số, phương án). Để không sửa từng dòng, loi() đổi số cũ -> số mới theo
# đơn vị của hàm đang chạy (_DOI_MA, None = bỏ mã, phương án chấm .00). Số >= 80 (lỗi chung của toán) và 98 giữ nguyên.
# Hàm nào mã hoá lại theo bảng mới thì dùng loi(số mới) bình thường và THÊM tên hàm vào _HAM_MA_MOI (khi đó không bị đổi số).
import functools as _ft
import re as _re

loi_moi = loi          # math_type.loi: số mã đúng như bảng mới
_DV = None             # đơn vị (3 chữ số) của hàm sinh câu đang chạy
_HAM_MA_MOI = {        # hàm ĐÃ mã hoá theo bảng mới (số trong loi() là số mới, KHÔNG đổi); các hàm còn lại coi là mã cũ
    "L10_C4_B7_NB037_MC_A_01", "L10_C4_B7_NB037_MC_A_02", "L10_C4_B7_NB037_MC_A_03", "L10_C4_B7_NB037_MC_B_01",
    "L10_C4_B7_NB037_MC_C_01", "L10_C4_B7_NB037_MC_D_01", "L10_C4_B7_NB037_MC_E_02",
}
_DOI_MA = {
    "037": {1: 90, 2: 90, 3: 90, 4: 90, 5: 90, 6: 2, 7: 2, 8: 83, 9: 90},
    "038": {1: 1, 2: 1, 3: 1, 4: 2, 5: 1, 6: 1, 7: 2, 8: 1, 9: 3, 10: 4, 11: 4, 12: 1},
    "039": {1: 2, 2: 1, 3: 1, 4: 1, 5: 1, 6: 1, 7: 1, 8: 90, 9: 1, 10: 1, 11: 1, 12: 84, 13: 83, 14: 83, 15: 84, 16: 1},
    "040": {1: 4, 2: 2, 3: 1, 4: 1, 5: 4, 6: 2, 7: 3, 8: 3, 9: 2, 10: 1, 11: 1, 12: 90, 13: 89, 14: 84, 15: None, 16: 89, 17: 84, 18: 2, 19: 2},
    "041": {1: 3, 2: 1, 3: 1, 4: 2, 5: 2, 6: 2, 7: 2, 8: 1, 9: 4, 10: 1, 11: 1, 12: 1},
    "042": {1: 4, 2: 4, 3: 1, 4: 1, 5: 2, 6: 80, 7: 2},
    "043": {1: 2, 2: 1, 3: 2, 4: 2, 5: 1, 6: 83, 7: 83},
    "044": {1: 1, 2: 2, 3: 2, 4: 1, 5: 81, 6: 80, 7: None, 8: None},
    "045": {1: 4, 2: 4, 3: 1, 4: 1, 5: 1, 6: 1, 7: 1, 8: 83},
    "046": {1: 2, 2: 3, 3: 2, 4: 1, 5: 2},
    "047": {1: 1, 2: 2, 3: 1, 4: 1, 5: 3, 6: 83},
    "048": {1: 1, 2: 1, 3: 3, 4: 2, 5: 3, 6: 83},
    "049": {1: 1, 2: 80, 3: 80, 4: 80, 5: 2},
    "050": {1: 1, 2: 1, 3: 5, 4: 4},
    "051": {1: 1, 2: 1, 3: 1, 4: None},
    "052": {1: 80, 2: 1, 3: 81, 4: 3, 5: None, 6: 4, 7: 80, 8: 3, 9: 80},
    "053": {1: 1, 2: 1, 3: 1, 4: None},
    "054": {1: 1, 2: 1, 3: 1, 4: 1, 5: 1, 6: 1, 7: 2, 8: 1},
    "055": {1: 2, 2: 2, 3: 2, 4: 3},
    "056": {1: 1, 2: 1, 3: None, 4: 1},
    "057": {1: 1, 2: 1, 3: 3, 4: 3},
    "058": {1: 1, 2: 1, 3: 1, 4: 1, 5: 89},
    "059": {1: 3, 2: 3, 3: 4, 4: 2},
    "060": {1: 1, 2: 1, 3: 3, 4: None},
    "061": {1: 1, 2: 1, 3: 1, 4: None},
}


def loi(khoa, gia_tri):
	n = int(khoa)
	if n >= 80:
		return loi_moi(n, gia_tri)
	moi = _DOI_MA.get(_DV, {}).get(n, n if _DV not in _DOI_MA else None)
	return gia_tri if moi is None else loi_moi(moi, gia_tri)


def _ma_tf(ma, nn):
	"""Mã của ý SAI trong câu Đúng/Sai viết theo bảng CŨ -> số theo bảng mới (30/12/2026); không có thì 0."""
	return nn if nn >= 80 else _DOI_MA[ma[-3:]].get(nn) or 0


def _gan_don_vi(ten, ham):
	dv = _re.match(r"L10_C4_B\d+_(?:NB|TH|VDC|VD)(\d{3})", ten).group(1)

	@_ft.wraps(ham)
	def bao(*a, **k):
		global _DV
		cu, _DV = _DV, dv
		try:
			return ham(*a, **k)
		finally:
			_DV = cu
	return bao

DAU_THAP_PHAN = ","


def _xx4(x, n=2):
    """Làm tròn n chữ số thập phân rồi viết thành chuỗi (bỏ đuôi 0 thừa)."""
    s = ("%%.%df" % n) % float(x)
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    if s in ("-0", ""):
        s = "0"
    return s.replace(".", DAU_THAP_PHAN)


def _ba_nhieu4(dapso, ung_vien, buoc=None):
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


def _toa(x):
    """Số dùng LÀM TOẠ ĐỘ TikZ - luôn dùng dấu CHẤM.

    Không được dùng _xx4 ở đây: _xx4 đổi dấu chấm thành dấu phẩy theo
    cách viết số của Việt Nam, nên toạ độ (4.4, 2.2) sẽ thành
    (4,4, 2,2) và TikZ đọc thành bốn số - hình vẽ méo hoàn toàn.
    Đã vấp đúng lỗi này khi dựng hình bài 7.
    """
    s = "%.4f" % float(x)
    return s.rstrip("0").rstrip(".") or "0"


def _vt(dau, cuoi):
    r"""Vectơ $\overrightarrow{AB}$."""
    return r"\overrightarrow{%s%s}" % (dau, cuoi)


def _toado(x, y):
    return r"\left(%s;\ %s\right)" % (_xx4(x), _xx4(y))


def _bt_ij(x, y, i=r"\overrightarrow{i}", j=r"\overrightarrow{j}"):
    r"""Viết x.i + y.j cho đẹp: bỏ hệ số 1, bỏ hạng tử 0, dấu trừ gọn.

    CLAUDE THEM 29/09/2026. _bt_ij(-5, -1) -> "-5\overrightarrow{i} - \overrightarrow{j}";
    _bt_ij(0, 3) -> "3\overrightarrow{j}"; _bt_ij(0, 0) -> "\overrightarrow{0}".
    """
    def hang(h, vt):
        if h == 1:
            return vt
        if h == -1:
            return "-" + vt
        return "%s%s" % (_xx4(h), vt)
    phan = [(h, vt) for h, vt in ((x, i), (y, j)) if h != 0]
    if not phan:
        return r"\overrightarrow{0}"
    kq = hang(*phan[0])
    for h, vt in phan[1:]:
        kq += (" - " if h < 0 else " + ") + hang(abs(h), vt)
    return kq


# ---------------------------------------------------------------------
# HÌNH VẼ. Mọi hình đều là TikZ thuần để đường ra hình cho web dịch được.
# ---------------------------------------------------------------------

def _hinh_tu_giac(ten, toado, them=""):
    """Tứ giác ABCD (hoặc MNPQ) với nhãn đỉnh đặt ra phía ngoài."""
    A, B, C, D = ten
    xa, ya = toado[0]
    xb, yb = toado[1]
    xc, yc = toado[2]
    xd, yd = toado[3]
    return (
        "\\begin{tikzpicture}[>=stealth,x=1cm,y=1cm,thick,scale=0.9]\n"
        "\\coordinate (%s) at (%s,%s);\n" % (A, _toa(xa), _toa(ya)) +
        "\\coordinate (%s) at (%s,%s);\n" % (B, _toa(xb), _toa(yb)) +
        "\\coordinate (%s) at (%s,%s);\n" % (C, _toa(xc), _toa(yc)) +
        "\\coordinate (%s) at (%s,%s);\n" % (D, _toa(xd), _toa(yd)) +
        "\\draw (%s) -- (%s) -- (%s) -- (%s) -- cycle;\n" % (A, B, C, D) +
        them +
        "\\foreach \\p/\\n in {%s/above left, %s/above right, "
        "%s/below right, %s/below left}\n" % (A, B, C, D) +
        "  \\fill[black] (\\p) circle[radius=1.4pt] node[\\n]"
        "{\\footnotesize $\\p$};\n"
        "\\end{tikzpicture}")


def _hinh_tam_giac_trong_tam(ten="ABC", trong_tam="G", trung_diem="I"):
    """Tam giác với trung tuyến AI và trọng tâm G."""
    A, B, C = ten
    return (
        "\\begin{tikzpicture}[>=stealth,x=1cm,y=1cm,thick,scale=0.9]\n"
        "\\coordinate (%s) at (1.2,3.2);\n" % A +
        "\\coordinate (%s) at (0,0);\n" % B +
        "\\coordinate (%s) at (4.4,0);\n" % C +
        "\\coordinate (%s) at (2.2,0);\n" % trung_diem +
        "\\coordinate (%s) at (1.8667,1.0667);\n" % trong_tam +
        "\\draw (%s) -- (%s) -- (%s) -- cycle;\n" % (A, B, C) +
        "\\draw (%s) -- (%s);\n" % (A, trung_diem) +
        "\\fill[black] (%s) circle[radius=1.4pt] node[above]"
        "{\\footnotesize $%s$};\n" % (A, A) +
        "\\fill[black] (%s) circle[radius=1.4pt] node[below left]"
        "{\\footnotesize $%s$};\n" % (B, B) +
        "\\fill[black] (%s) circle[radius=1.4pt] node[below right]"
        "{\\footnotesize $%s$};\n" % (C, C) +
        "\\fill[black] (%s) circle[radius=1.4pt] node[below]"
        "{\\footnotesize $%s$};\n" % (trung_diem, trung_diem) +
        "\\fill[black] (%s) circle[radius=1.4pt] node[right]"
        "{\\footnotesize $%s$};\n" % (trong_tam, trong_tam) +
        "\\end{tikzpicture}")


# =====================================================================
# BÀI 7. CÁC KHÁI NIỆM MỞ ĐẦU
# =====================================================================

def L10_C4_B7_NB037_MC_A_01(socau, dang=1):
    r"""Nhận ra hai vectơ cùng phương, cùng hướng trong hình cho trước.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.

    Có HÌNH VẼ: cô Lan đã chốt câu hình phải có hình cả trên web, vì
    không có hình thì mức độ của câu bị lệch.
    """
    BO_TEN = ["ABCD", "MNPQ"]
    gt = []
    while len(gt) < socau:
        i = random.randrange(len(BO_TEN))
        cap = random.choice([0, 1])
        if (i, cap) not in gt:
            gt.append((i, cap))
        if len(gt) >= 2 * len(BO_TEN):
            break

    cauTN = ""
    for i, cap in gt:
        ten = BO_TEN[i]
        A, B, C, D = ten
        # hình bình hành: A(0;0), B(3.6;0), C(4.6;2.2), D(1;2.2)
        # nhãn đỉnh theo thứ tự A dưới trái, B dưới phải, C trên phải,
        # D trên trái nên dùng toạ độ đi theo chiều đó.
        hinh = _hinh_tu_giac(
            ten, [(1, 2.2), (4.6, 2.2), (3.6, 0), (0, 0)])
        # ở hình trên: A trên trái, B trên phải, C dưới phải, D dưới trái
        # => AB cùng hướng DC ; AD cùng hướng BC
        if cap == 0:
            dung = r"$%s$ and $%s$ have the same direction" % (_vt(A, B), _vt(D, C))
            nhieu = [r"$%s$ and $%s$ have the same direction" % (_vt(A, B), _vt(C, D)),
                     r"$%s$ and $%s$ are collinear" % (_vt(A, B), _vt(A, D)),
                     r"$%s$ and $%s$ are collinear" % (_vt(A, C), _vt(B, D)),
                     r"$%s$ and $%s$ have the same direction" % (_vt(B, A), _vt(D, C))]
            ly_do = (r"Since $%s%s%s%s$ is a parallelogram, $%s$ is parallel and "
                     r"equal to $%s$; moreover, the two vectors $%s$ and $%s$ point to the same "
                     r"side, so they have the \textbf{same direction}."
                     % (A, B, C, D, A + B, D + C, _vt(A, B), _vt(D, C)))
        else:
            dung = r"$%s$ and $%s$ have the same direction" % (_vt(A, D), _vt(B, C))
            nhieu = [r"$%s$ and $%s$ have the same direction" % (_vt(A, D), _vt(C, B)),
                     r"$%s$ and $%s$ are collinear" % (_vt(A, D), _vt(A, B)),
                     r"$%s$ and $%s$ are collinear" % (_vt(A, C), _vt(B, D)),
                     r"$%s$ and $%s$ have the same direction" % (_vt(D, A), _vt(B, C))]
            ly_do = (r"Since $%s%s%s%s$ is a parallelogram, $%s$ is parallel and equal "
                     r"to $%s$; the two vectors $%s$ and $%s$ point to the same side, so "
                     r"they have the \textbf{same direction}."
                     % (A, B, C, D, A + D, B + C, _vt(A, D), _vt(B, C)))

        debai = (r"Given parallelogram $%s$ as shown in the figure. Which of the following statements is "
                 r"\textbf{true}?" % ten)
        giai = (r"Two vectors are \textbf{collinear} if their lines of action are parallel "
                r"or coincide; among collinear vectors, two vectors have the "
                r"\textbf{same direction} when they point to the same side."
                "\\\\\n" + ly_do +
                "\\\\\n"
                r"The two diagonals $%s$ and $%s$ intersect, so $%s$ and $%s$ "
                r"are not collinear." % (A + C, B + D, _vt(A, C), _vt(B, D)))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, hinh, 0, dang)
    return cauTN


def L10_C4_B7_NB038_MC_A_01(socau, dang=1):
    r"""Nhận ra hai vectơ bằng nhau trong hình cho trước.

    Giữ nguyên bài của cô Lan (K10_2_3_1_2_NB): hình chữ nhật với hai
    trung điểm của hai cạnh đối, hỏi khẳng định nào SAI.

    Bản cũ của cô có hai lỗi LaTeX đã sửa ở đây:
      - phương án thứ tư thừa một dấu } làm hỏng khối \immini;
      - khối tikzpicture đặt sau \choice nên hình rơi ra ngoài ô hình.
    Nội dung toán của cô ĐÚNG, đã kiểm lại bằng toạ độ:
    với $M$, $N$ là trung điểm $AB$, $CD$ thì
    $\overrightarrow{DA} = -\overrightarrow{MN}$ nên khẳng định
    $\overrightarrow{DA} = \overrightarrow{MN}$ là SAI.
    """
    BO = [("ABCD", "M", "N"), ("MNPQ", "R", "S")]
    gt = []
    while len(gt) < socau:
        i = random.randrange(len(BO))
        if i not in gt:
            gt.append(i)
        if len(gt) >= len(BO):
            break

    cauTN = ""
    for i in gt:
        ten, M, N = BO[i]
        A, B, C, D = ten
        # A trên trái, B trên phải, C dưới phải, D dưới trái
        them = ("\\coordinate (%s) at (2.2,2.2);\n" % M +
                "\\coordinate (%s) at (2.2,0);\n" % N +
                "\\draw (%s) -- (%s);\n" % (M, N) +
                "\\fill[black] (%s) circle[radius=1.4pt] node[above]"
                "{\\footnotesize $%s$};\n" % (M, M) +
                "\\fill[black] (%s) circle[radius=1.4pt] node[below]"
                "{\\footnotesize $%s$};\n" % (N, N))
        hinh = _hinh_tu_giac(ten, [(0, 2.2), (4.4, 2.2), (4.4, 0), (0, 0)],
                             them)

        dung = r"$%s = %s$" % (_vt(D, A), _vt(M, N))
        nhieu = [loi(98, r"$%s = %s$" % (_vt(M, B), _vt(N, C))),     # 98: khang dinh DUNG trong cau hoi "sai" (02/12/2026)
                 loi(98, r"$%s = %s$" % (_vt(A, B), _vt(D, C))),
                 loi(98, r"$%s = %s$" % (_vt(M, A), _vt(C, N)))]

        debai = (r"Let $%s$ be a rectangle, with $%s$ and $%s$ the midpoints of "
                 r"sides $%s$ and $%s$, respectively (see figure). Which of the "
                 r"following statements is \textbf{false}?"
                 % (ten, M, N, A + B, C + D))
        giai = (r"Two vectors are equal when they have the \textbf{same direction} and "
                r"the \textbf{same magnitude}."
                "\\\\\n"
                r"$%s$ points upward, while $%s$ points downward: these two "
                r"vectors have \textbf{opposite directions} (they are opposite "
                r"vectors), so $%s = %s$ is a false statement."
                % (_vt(D, A), _vt(M, N), _vt(D, A), _vt(M, N)) +
                "\\\\\n"
                r"The other three statements are all true: $%s$ and $%s$ have the same direction and "
                r"the same length (both equal to half of side $%s$); $%s$ and $%s$ have the "
                r"same direction and the same length; $%s$ and $%s$ have the same direction and the same length."
                % (_vt(M, B), _vt(N, C), A + B, _vt(A, B), _vt(D, C),
                   _vt(M, A), _vt(C, N)))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, hinh, 0, dang)
    return cauTN


def L10_C4_B7_TH039_MC_A_01(socau, dang=1):
    """Biểu thị một đại lượng thực tiễn bằng vectơ.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    LA_VECTO = [
        "The velocity of a moving boat",
        "The pulling force acting on a crate",
        "The displacement of an object from one position to another",
        "The acceleration of a moving object",
    ]
    KHONG_VECTO = [
        "The air temperature in a room",
        "The mass of a bag of rice",
        "The time taken to cover the distance",
        "The area of a garden",
    ]
    gt = []
    while len(gt) < socau:
        i = random.randrange(len(LA_VECTO))
        if i not in gt:
            gt.append(i)
        if len(gt) >= len(LA_VECTO):
            break

    cauTN = ""
    for i in gt:
        dung = "%s." % LA_VECTO[i]
        nhieu = [loi(1, "%s." % t) for t in KHONG_VECTO]
        debai = (r"Which of the following quantities is a "
                 r"\textbf{vector} quantity, that is, one that needs both magnitude and direction to describe it?")
        giai = (r"A vector quantity is a quantity that must be described by \textbf{both magnitude "
                r"and direction}; a scalar quantity needs only magnitude."
                "\\\\\n"
                r"``%s'' requires a specified direction to be fully determined, so it is a vector "
                r"quantity." % LA_VECTO[i] +
                "\\\\\n"
                r"Temperature, mass, time, and area need only one number to "
                r"measure, so they are scalar quantities.")
        cauTN += _MC_khong_cham(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


# =====================================================================
# BÀI 8. TỔNG VÀ HIỆU CỦA HAI VECTƠ
# =====================================================================

def L10_C4_B8_TH040_MC_A_01(socau, dang=1):
    """Tổng hai vectơ theo quy tắc ba điểm.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    BO_DIEM = [("M", "N", "P"), ("A", "B", "C"), ("X", "Y", "Z"),
               ("D", "E", "F")]
    gt = []
    while len(gt) < socau:
        i = random.randrange(len(BO_DIEM))
        if i not in gt:
            gt.append(i)
        if len(gt) >= len(BO_DIEM):
            break

    cauTN = ""
    for i in gt:
        X, Y, Z = BO_DIEM[i]
        dung = r"$%s + %s = %s$" % (_vt(X, Y), _vt(Y, Z), _vt(X, Z))
        nhieu = [loi(2, r"$%s + %s = %s$" % (_vt(X, Y), _vt(Y, Z), _vt(Z, X))),     # 02/12/2026, co Lan duyet lai
                 loi(1, r"$%s + %s = %s$" % (_vt(X, Y), _vt(X, Z), _vt(Y, Z))),
                 loi(1, r"$%s + %s = %s$" % (_vt(Y, X), _vt(Y, Z), _vt(X, Z))),
                 loi(1, r"$%s + %s = %s$" % (_vt(X, Y), _vt(Z, Y), _vt(X, Z)))]
        debai = (r"For any three points $%s$, $%s$, $%s$, which of the following "
                 r"statements is \textbf{true}?" % (X, Y, Z))
        giai = (r"Triangle rule (Chasles' rule): for any three points, the vector whose initial point is "
                r"the first point and whose terminal point is the third point equals the sum of the two "
                r"vectors passing through the middle point:"
                "\\\\\n"
                r"$%s + %s = %s$." % (_vt(X, Y), _vt(Y, Z), _vt(X, Z)) +
                "\\\\\n"
                r"The key point is that the terminal point of the first vector must "
                r"coincide with the initial point of the second vector (here, point "
                r"$%s$)." % Y)
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C4_B8_TH040_MC_B_01(socau, dang=1):
    """Tổng hai vectơ theo quy tắc hình bình hành - CÓ HÌNH VẼ.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    BO_TEN = ["ABCD", "MNPQ"]
    gt = []
    while len(gt) < socau:
        i = random.randrange(len(BO_TEN))
        if i not in gt:
            gt.append(i)
        if len(gt) >= len(BO_TEN):
            break

    cauTN = ""
    for i in gt:
        ten = BO_TEN[i]
        A, B, C, D = ten
        hinh = _hinh_tu_giac(ten, [(1, 2.2), (4.6, 2.2), (3.6, 0), (0, 0)])
        dung = r"$%s$" % _vt(A, C)
        nhieu = [loi(3, r"$%s$" % _vt(B, D)), loi(2, r"$%s$" % _vt(C, A)),
                 loi(3, r"$%s$" % _vt(D, B)), loi(4, r"$%s$" % _vt(A, B))]
        debai = (r"Given parallelogram $%s$ as shown in the figure. The sum "
                 r"$%s + %s$ equals which of the following vectors?"
                 % (ten, _vt(A, B), _vt(A, D)))
        giai = (r"Parallelogram rule: if $%s%s%s%s$ is a parallelogram, "
                r"then the sum of two vectors starting from the same vertex $%s$ is the "
                r"diagonal vector also starting from $%s$:" % (A, B, C, D, A, A) +
                "\\\\\n"
                r"$%s + %s = %s$." % (_vt(A, B), _vt(A, D), _vt(A, C)) +
                "\\\\\n"
                r"This can be checked with the triangle rule: $%s = %s$, so "
                r"$%s + %s = %s + %s = %s$."
                % (_vt(A, D), _vt(B, C), _vt(A, B), _vt(A, D),
                   _vt(A, B), _vt(B, C), _vt(A, C)))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, hinh, 0, dang)
    return cauTN


def L10_C4_B8_TH041_MC_A_01(socau, dang=1):
    """Hiệu hai vectơ, quy tắc trừ.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    BO_DIEM = [("M", "A", "B"), ("O", "A", "B"), ("I", "X", "Y"),
               ("O", "M", "N")]
    gt = []
    while len(gt) < socau:
        i = random.randrange(len(BO_DIEM))
        if i not in gt:
            gt.append(i)
        if len(gt) >= len(BO_DIEM):
            break

    cauTN = ""
    for i in gt:
        O, X, Y = BO_DIEM[i]
        dung = r"$%s$" % _vt(Y, X)
        nhieu = [loi(1, r"$%s$" % _vt(X, Y)), loi(2, r"$%s$" % _vt(O, X)),
                 loi(2, r"$%s$" % _vt(O, Y)), loi(3, r"$\overrightarrow{0}$")]
        debai = (r"For any three points $%s$, $%s$, $%s$, the difference $%s - %s$ "
                 r"equals which of the following vectors?" % (O, X, Y, _vt(O, X), _vt(O, Y)))
        giai = (r"Subtraction rule (difference rule): if two vectors have a \textbf{common "
                r"initial point}, then their difference is the vector joining the two terminal points, "
                r"directed from the terminal point of the subtrahend to the terminal point of the "
                r"minuend:"
                "\\\\\n"
                r"$%s - %s = %s$." % (_vt(O, X), _vt(O, Y), _vt(Y, X)) +
                "\\\\\n"
                r"Check with the triangle rule: "
                r"$%s + %s = %s$, so $%s = %s - %s$."
                % (_vt(O, Y), _vt(Y, X), _vt(O, X), _vt(Y, X),
                   _vt(O, X), _vt(O, Y)))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C4_B8_TH041_MC_B_01(socau, dang=1):
    r"""Vectơ đối trong hình vuông - CÓ HÌNH VẼ.

    Giữ bài của cô Lan (K10_2_3_1_3_TH): hình vuông, $O$ là giao điểm hai
    đường chéo, hỏi khẳng định nào đúng. Đã kiểm lại: $O$ là trung điểm
    của $AC$ nên $\overrightarrow{OA} + \overrightarrow{OC} =
    \overrightarrow{0}$ - nội dung toán của cô đúng.

    CLAUDE THEM 28/09/2026 (chuyen sang khuon math_type, them hinh va loi
    giai) - co Lan kiem tra lai ID va mo ta.
    """
    BO_TEN = ["ABCD", "MNPQ"]
    gt = []
    while len(gt) < socau:
        i = random.randrange(len(BO_TEN))
        if i not in gt:
            gt.append(i)
        if len(gt) >= len(BO_TEN):
            break

    cauTN = ""
    for i in gt:
        ten = BO_TEN[i]
        A, B, C, D = ten
        O = "O"
        them = ("\\coordinate (%s) at (1.6,1.6);\n" % O +
                "\\draw (%s) -- (%s);\n" % (A, C) +
                "\\draw (%s) -- (%s);\n" % (B, D) +
                "\\fill[black] (%s) circle[radius=1.4pt] node[below right]"
                "{\\footnotesize $%s$};\n" % (O, O))
        hinh = _hinh_tu_giac(ten, [(0, 3.2), (3.2, 3.2), (3.2, 0), (0, 0)],
                             them)

        dung = r"$%s + %s = \overrightarrow{0}$" % (_vt(O, A), _vt(O, C))
        nhieu = [loi(5, r"$%s + %s = \overrightarrow{0}$" % (_vt(O, A), _vt(O, B))),
                 loi(6, r"$%s + %s = \overrightarrow{0}$" % (_vt(A, O), _vt(O, C))),
                 r"$%s + %s + %s = \overrightarrow{0}$"
                 % (_vt(O, A), _vt(O, B), _vt(A, B))]
        debai = (r"Let $%s$ be a square and let $%s$ be the intersection of its two "
                 r"diagonals (see figure). Which of the following statements is "
                 r"\textbf{true}?" % (ten, O))
        giai = (r"The two diagonals of a square intersect at the midpoint of each "
                r"diagonal, so $%s$ is the midpoint of $%s$." % (O, A + C) +
                "\\\\\n"
                r"Hence $%s$ and $%s$ are \textbf{opposite} vectors (same length, opposite "
                r"direction), so $%s + %s = \overrightarrow{0}$."
                % (_vt(O, A), _vt(O, C), _vt(O, A), _vt(O, C)) +
                "\\\\\n"
                r"The remaining statements are all false: $%s$ and $%s$ are not "
                r"collinear; $%s + %s = %s \ne \overrightarrow{0}$; and "
                r"$%s + %s + %s = 2%s \ne \overrightarrow{0}$ because "
                r"$%s = %s - %s$."
                % (_vt(O, A), _vt(O, B), _vt(A, O), _vt(O, C), _vt(A, C),
                   _vt(O, A), _vt(O, B), _vt(A, B), _vt(O, B),
                   _vt(A, B), _vt(O, B), _vt(O, A)))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, hinh, 0, dang)
    return cauTN


def L10_C4_B8_TH042_MC_A_01(socau, dang=1):
    """Tính chất giao hoán, kết hợp của phép cộng vectơ.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    a = r"\overrightarrow{a}"
    b = r"\overrightarrow{b}"
    c = r"\overrightarrow{c}"
    kh = r"\overrightarrow{0}"
    DUNG = [
        (r"$%s + %s = %s + %s$" % (a, b, b, a),
         r"the \textbf{commutative} property of vector addition"),
        (r"$\left(%s + %s\right) + %s = %s + \left(%s + %s\right)$"
         % (a, b, c, a, b, c),
         r"the \textbf{associative} property of vector addition"),
        (r"$%s + %s = %s$" % (a, kh, a),
         r"the zero vector is the \textbf{identity} element of vector addition"),
    ]
    SAI = [
        r"$%s + %s = %s - %s$" % (a, b, b, a),
        r"$\left(%s + %s\right) + %s = %s + \left(%s - %s\right)$"
        % (a, b, c, a, b, c),
        r"$%s + %s = %s$" % (a, kh, kh),
        r"$%s - %s = %s - %s$" % (a, b, b, a),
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
        dung, ten_tc = DUNG[i]
        nhieu = [loi(k, t) if k else t for k, t in zip((3, 4, 5, None), SAI)]      # 02/12/2026, co Lan duyet lai
        debai = (r"Given three arbitrary vectors $%s$, $%s$, $%s$. Which of the following statements is "
                 r"\textbf{true}?" % (a, b, c))
        giai = (r"Statement $%s$ is exactly %s."
                % (dung.strip("$"), ten_tc) +
                "\\\\\n"
                r"The remaining statements are all false. Note that $%s - %s$ and "
                r"$%s - %s$ are \textbf{opposite} vectors, not equal vectors, and "
                r"$%s + %s = %s$, not $%s$."
                % (a, b, b, a, a, kh, a, kh))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


# =====================================================================
# BÀI 9. TÍCH CỦA MỘT VECTƠ VỚI MỘT SỐ
# =====================================================================

def L10_C4_B9_NB043_MC_A_01(socau, dang=1):
    r"""Tích của một số với một vectơ - độ dài và hướng (nhận biết định nghĩa). Mức NB, NGOÀI YCCĐ.

    19/11/2026: đổi ID từ TH043_MC_A (co Lan chon) - bảng data/mapping/doi_id/L10_C4_20261119.json.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    a = r"\overrightarrow{a}"
    gt = []
    while len(gt) < socau:
        k = random.choice([-4, -3, -2, 2, 3, 4])
        if k not in gt:
            gt.append(k)
        if len(gt) >= 6:
            break

    cauTN = ""
    for k in gt:
        huong = "same direction" if k > 0 else "opposite direction"
        huong_sai = "opposite direction" if k > 0 else "same direction"
        dung = (r"$%d%s$ is in the %s relative to $%s$ and has magnitude $%d\left|%s\right|$"
                % (k, a, huong, a, abs(k), a))
        nhieu = [
            loi(2, r"$%d%s$ is in the %s relative to $%s$ and has magnitude $%d\left|%s\right|$"
                % (k, a, huong_sai, a, abs(k), a)),
            loi(3, r"$%d%s$ is in the %s relative to $%s$ and has magnitude $%d\left|%s\right|$"
                % (k, a, huong, a, abs(k) + 1, a)),
            loi(2, r"$%d%s$ is in the %s relative to $%s$ and has length equal to $\left|%s\right|$"
                % (k, a, huong_sai, a, a)),
        ]
        debai = (r"Given a vector $%s \ne \overrightarrow{0}$. Which of the following statements "
                 r"is \textbf{true}?" % a)
        giai = (r"For a real number $k \ne 0$ and a vector $%s \ne \overrightarrow{0}$, "
                r"the vector $k%s$ has:" % (a, a) +
                "\\\\\n"
                r"$\bullet$ \textbf{direction}: same direction as $%s$ if $k > 0$, "
                r"opposite direction to $%s$ if $k < 0$;" % (a, a) +
                "\\\\\n"
                r"$\bullet$ \textbf{magnitude}: "
                r"$\left|k%s\right| = \left|k\right|\cdot\left|%s\right|$."
                % (a, a) +
                "\\\\\n"
                r"Here $k = %d$, so $%d%s$ points in the %s relative to $%s$ and has magnitude "
                r"$\left|%d\right|\cdot\left|%s\right| = %d\left|%s\right|$."
                % (k, k, a, huong, a, k, a, abs(k), a))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C4_B9_NB044_MC_A_01(socau, dang=1):
    """Tính chất của phép nhân một số với một vectơ (dạng chữ k, l - nhận biết). Mức NB, NGOÀI YCCĐ.

    19/11/2026: đổi ID từ TH044_MC_A (co Lan chon) - bảng data/mapping/doi_id/L10_C4_20261119.json.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    a = r"\overrightarrow{a}"
    b = r"\overrightarrow{b}"
    DUNG = [
        (r"$k\left(%s + %s\right) = k%s + k%s$" % (a, b, a, b),
         r"the fact that multiplying a number by a vector is "
         r"\textbf{distributive} over vector addition"),
        (r"$\left(k + l\right)%s = k%s + l%s$" % (a, a, a),
         r"multiplying a number by a vector is \textbf{distributive} over "
         r"addition of numbers"),
        (r"$k\left(l%s\right) = \left(kl\right)%s$" % (a, a),
         r"the \textbf{associative} property of multiplying a number by a " r"vector"),
    ]
    SAI = [
        loi(1, r"$k\left(%s + %s\right) = k%s + %s$" % (a, b, a, b)),
        loi(2, r"$\left(k + l\right)%s = kl%s$" % (a, a)),
        loi(3, r"$k\left(l%s\right) = \left(k + l\right)%s$" % (a, a)),
        loi(4, r"$k\left(%s - %s\right) = k%s + k%s$" % (a, b, a, b)),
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
        dung, ten_tc = DUNG[i]
        debai = (r"Given two vectors $%s$, $%s$ and two real numbers $k$, $l$. Which of the following "
                 r"statements is \textbf{true}?" % (a, b))
        giai = (r"Statement $%s$ is exactly %s." % (dung.strip("$"), ten_tc) +
                "\\\\\n"
                r"The other statements are false because they omit the factor $k$ in some "
                r"terms, or confuse addition of numbers with multiplication of numbers, or "
                r"do not change the sign when distributing over a difference.")
        cauTN += MC_SA_answer_text(debai, dung, list(SAI), giai, 0, 0, dang)
    return cauTN


def L10_C4_B9_NB045_MC_A_01(socau, dang=1):
    r"""Điều kiện để hai vectơ cùng phương - mức NB, NGOÀI YCCĐ.

    Kiểu 1 (câu gốc 28/09/2026): "cùng phương khi và chỉ khi điều kiện nào"; kiểu 2: $\vec b = k\vec a$, chọn khẳng
    định đúng từ kho chung với NB045_SA_A (cùng phương, cùng / ngược hướng, độ dài).

    19/11/2026: đổi ID từ TH045_MC_A (câu nhận biết) - bảng data/mapping/doi_id/L10_C4_20261119.json; thêm kiểu 2 vì
    bản cũ lần nào cũng ra cùng một đề. CLAUDE THEM 28/09/2026, sua 19/11/2026 - co Lan duyet lai.
    """
    a = r"\overrightarrow{a}"
    b = r"\overrightarrow{b}"
    kh = r"\overrightarrow{0}"
    cauTN = ""
    for _ in range(socau):
        if random.random() < 0.3:
            dung = (r"There exists a real number $k$ such that $%s = k%s$" % (b, a))
            nhieu = [loi(1, r"There exists a real number $k > 0$ such that $%s = k%s$" % (b, a)),
                     loi(3, r"$\left|%s\right| = \left|%s\right|$" % (a, b)),
                     loi(4, r"$%s + %s = %s$" % (a, b, kh)),
                     loi(1, r"There exists a real number $k$ such that $%s = k%s$ and $k > 1$" % (b, a))]
            debai = (r"Given a vector $%s \ne %s$ and an arbitrary vector $%s$. Vectors $%s$ and $%s$ are collinear if and only if which of the following conditions holds?"
                     r""
                     r"" % (a, kh, b, a, b))
            giai = (r"Collinearity condition: for $%s \ne %s$, vectors $%s$ and $%s$ are collinear if and only if there exists a real number $k$ such that "
                    r""
                    r"$%s = k%s$." % (a, kh, a, b, b, a) +
                    "\\\\\n"
                    r"Requiring $k > 0$ is not necessary: when $k < 0$ the two vectors have opposite directions but \textbf{are still collinear}. Requiring $k > 1$ is not necessary either."
                    r"||| The condition $\left|%s\right| = \left|%s\right|$ only concerns length and says nothing about direction; and $%s + %s = %s$ is the condition for two vectors to be \textbf{opposite}, which is much stricter."
                    "\\\\\n"
                    r"|||"
                    r""
                    r""
                    % (a, b, a, b, kh))
            cauTN += MC_SA_answer_text(debai, dung, list(nhieu), giai, 0, 0, dang)
        else:
            dung_ds, sai_ds = _b9_nb045_kho()
            d, s3 = _b9_chon_mc(dung_ds, sai_ds)
            debai = (r"Given a vector $%s \ne %s$ and a vector $%s = k%s$ where $k$ is a real number. Which of the following statements is \textbf{true}?"
                     r"" % (a, kh, b, a))
            cauTN += MC_SA_answer_text(debai, d[0], [_lk(_B9_MA045.get(x[2]), x[0]) for x in s3], _b9_giai_mc(d, s3), 0, 0, dang)
    return cauTN

def L10_C4_B10_TH052_MC_B_01(socau, dang=1):
    """Ba điểm thẳng hàng theo toạ độ: tìm k để AB = k.AC (toạ độ của tích một số với một vectơ - Bài 10).

    19/11/2026: chuyển từ L10_C4_B9_TH046_MC_A (dùng toạ độ, học sinh chưa học ở Bài 9; co Lan chon chuyen sang
    Bai 10) - bảng data/mapping/doi_id/L10_C4_20261119.json. Thân hàm giữ nguyên.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        # A, B, C với AB = k*AC, chọn k hữu tỉ đẹp
        xa, ya = random.randint(-4, 2), random.randint(-4, 2)
        u, v = random.randint(1, 3), random.randint(1, 3)
        k = random.choice([2, 3, -2])
        v0 = (xa, ya, u, v, k)
        if v0 not in gt:
            gt.append(v0)

    cauTN = ""
    for xa, ya, u, v, k in gt:
        # AC = (u; v), AB = k * AC
        xc, yc = xa + u, ya + v
        xb, yb = xa + k * u, ya + k * v
        dung = r"$%s = %d\,%s$" % (_vt("A", "B"), k, _vt("A", "C"))
        nhieu = [loi(5, r"$%s = %d\,%s$" % (_vt("A", "B"), k + 1, _vt("A", "C"))),
                 loi(7, r"$%s = %d\,%s$" % (_vt("A", "B"), -k, _vt("A", "C"))),
                 loi(6, r"$%s = %d\,%s$" % (_vt("A", "C"), k, _vt("A", "B"))),
                 loi(6, r"$%s = %d\,%s$" % (_vt("B", "C"), k, _vt("A", "C")))]
        debai = (r"In the coordinate plane $Oxy$, given three points "
                 r"$A%s$, $B%s$, $C%s$. Which of the following statements is \textbf{true}, "
                 r"from which we conclude that $A$, $B$, $C$ are collinear?"
                 % (_toado(xa, ya), _toado(xb, yb), _toado(xc, yc)))
        giai = (r"$%s = %s$ and $%s = %s$."
                % (_vt("A", "B"), _toado(xb - xa, yb - ya),
                   _vt("A", "C"), _toado(xc - xa, yc - ya)) +
                "\\\\\n"
                r"Note that $%s = %d\cdot %s$ and $%s = %d\cdot %s$, so "
                r"$%s = %d\,%s$."
                % (_xx4(xb - xa), k, _xx4(xc - xa),
                   _xx4(yb - ya), k, _xx4(yc - ya),
                   _vt("A", "B"), k, _vt("A", "C")) +
                "\\\\\n"
                r"The vectors $%s$, $%s$ are collinear and share the initial point $A$, "
                r"so the three points $A$, $B$, $C$ are collinear."
                % (_vt("A", "B"), _vt("A", "C")))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C4_B9_TH046_TL_A_01(socau, dong=1):
    """Tự luận: chứng minh ba điểm thẳng hàng.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        xa, ya = random.randint(-3, 2), random.randint(-3, 2)
        u, v = random.randint(1, 3), random.randint(1, 3)
        k = random.choice([2, 3, -2])
        v0 = (xa, ya, u, v, k)
        if v0 not in gt:
            gt.append(v0)

    cauTN = ""
    for xa, ya, u, v, k in gt:
        xc, yc = xa + u, ya + v
        xb, yb = xa + k * u, ya + k * v

        debai = (r"In the coordinate plane $Oxy$, given three points "
                 r"$A%s$, $B%s$, $C%s$."
                 % (_toado(xa, ya), _toado(xb, yb), _toado(xc, yc)))

        hoi_a = r"Find the coordinates of the two vectors $%s$ and $%s$." % (
            _vt("A", "B"), _vt("A", "C"))
        giai_a = (r"The coordinates of a vector equal the coordinates of the terminal point minus those of the initial point:"
                  "\\\\\n"
                  r"$%s = %s$; $%s = %s$."
                  % (_vt("A", "B"), _toado(xb - xa, yb - ya),
                     _vt("A", "C"), _toado(xc - xa, yc - ya)))

        hoi_b = r"Prove that the three points $A$, $B$, $C$ are collinear."
        giai_b = (r"We see that $%s = %d\,%s$ because $%s = %d\cdot %s$ and "
                  r"$%s = %d\cdot %s$."
                  % (_vt("A", "B"), k, _vt("A", "C"),
                     _xx4(xb - xa), k, _xx4(xc - xa),
                     _xx4(yb - ya), k, _xx4(yc - ya)) +
                  "\\\\\n"
                  r"Hence $%s$ and $%s$ are collinear and share the initial point $A$, "
                  r"so the three points $A$, $B$, $C$ are collinear."
                  % (_vt("A", "B"), _vt("A", "C")))

        ds_abcd = [(hoi_a, r"%s = %s,\ %s = %s"
                    % (_vt("A", "B"), _toado(xb - xa, yb - ya).replace("\\left", "").replace("\\right", ""),
                       _vt("A", "C"), _toado(xc - xa, yc - ya).replace("\\left", "").replace("\\right", "")),
                    giai_a),
                   (hoi_b, r"%s = %d\,%s" % (_vt("A", "B"), k, _vt("A", "C")),
                    giai_b)]
        cauTN += TL_answer_text(debai, ds_abcd, 0, 0, dong)
    return cauTN


def L10_C4_B9_TH047_MC_A_01(socau, dang=1):
    """Đẳng thức vectơ về trung điểm đoạn thẳng.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    BO = [("I", "A", "B", "M"), ("J", "X", "Y", "N"), ("K", "P", "Q", "O")]
    gt = []
    while len(gt) < socau:
        i = random.randrange(len(BO))
        kieu = random.choice([0, 1])
        if (i, kieu) not in gt:
            gt.append((i, kieu))
        if len(gt) >= 2 * len(BO):
            break

    cauTN = ""
    for i, kieu in gt:
        I, A, B, M = BO[i]
        kh = r"\overrightarrow{0}"
        if kieu == 0:
            dung = r"$%s + %s = %s$" % (_vt(I, A), _vt(I, B), kh)
            nhieu = [_ml(1, r"$%s + %s = %s$" % (_vt(A, I), _vt(I, B), kh)),
                     _ml(80, r"$%s - %s = %s$" % (_vt(I, A), _vt(I, B), kh)),
                     _ml(1, r"$%s + %s = 2%s$" % (_vt(I, A), _vt(I, B), _vt(I, A)))]
            them = (r"Since $%s$ is the midpoint of $%s$, $%s$ and $%s$ are opposite "
                    r"vectors, so $%s + %s = %s$."
                    % (I, A + B, _vt(I, A), _vt(I, B),
                       _vt(I, A), _vt(I, B), kh))
        else:
            dung = r"$%s + %s = 2%s$" % (_vt(M, A), _vt(M, B), _vt(M, I))
            nhieu = [_ml(2, r"$%s + %s = %s$" % (_vt(M, A), _vt(M, B), _vt(M, I))),
                     _ml(2, r"$%s + %s = 3%s$" % (_vt(M, A), _vt(M, B), _vt(M, I))),
                     _ml(2, r"$%s + %s = 2%s$" % (_vt(M, A), _vt(M, B), _vt(A, B)))]
            them = (r"For any point $%s$: $%s = %s + %s$ and "
                    r"$%s = %s + %s$." % (M, _vt(M, A), _vt(M, I), _vt(I, A),
                                          _vt(M, B), _vt(M, I), _vt(I, B)) +
                    "\\\\\n"
                    r"Adding: $%s + %s = 2%s + \left(%s + %s\right) "
                    r"= 2%s + %s = 2%s$."
                    % (_vt(M, A), _vt(M, B), _vt(M, I), _vt(I, A), _vt(I, B),
                       _vt(M, I), kh, _vt(M, I)))

        debai = (r"Let $%s$ be the midpoint of segment $%s$ and let $%s$ be any "
                 r"point. Which of the following statements is \textbf{true}?"
                 % (I, A + B, M))
        giai = them
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C4_B9_TH048_MC_A_01(socau, dang=1):
    r"""Đẳng thức vectơ về trọng tâm tam giác - CÓ HÌNH VẼ.

    Giữ ý bài của cô Lan (K10_2_3_1_4_TH): tam giác với trọng tâm $G$ và
    trung điểm $I$ của cạnh đối. Đã kiểm lại bằng toạ độ:
    $AG = 2GI$ nên $\left|\overrightarrow{AG}\right| =
    2\left|\overrightarrow{IG}\right|$ - nội dung của cô đúng.

    CLAUDE THEM 28/09/2026 (chuyen sang khuon math_type, them hinh va loi
    giai) - co Lan kiem tra lai ID va mo ta.
    """
    BO = [("ABC", "G", "I"), ("XYZ", "G", "I"), ("MNP", "G", "I")]
    gt = []
    while len(gt) < socau:
        i = random.randrange(len(BO))
        kieu = random.choice([0, 1])
        if (i, kieu) not in gt:
            gt.append((i, kieu))
        if len(gt) >= 2 * len(BO):
            break

    cauTN = ""
    for i, kieu in gt:
        ten, G, I = BO[i]
        A, B, C = ten
        kh = r"\overrightarrow{0}"
        hinh = _hinh_tam_giac_trong_tam(ten, G, I)

        if kieu == 0:
            dung = r"$%s + %s + %s = %s$" % (_vt(G, A), _vt(G, B),
                                             _vt(G, C), kh)
            nhieu = [_ml(1, r"$%s + %s + %s = %s$" % (_vt(A, G), _vt(G, B),
                                               _vt(G, C), kh)),
                     _ml(1, r"$%s + %s + %s = 3%s$" % (_vt(G, A), _vt(G, B),
                                                _vt(G, C), _vt(G, A))),
                     _ml(1, r"$%s + %s = %s$" % (_vt(G, B), _vt(G, C), kh))]
            giai = (r"Centroid property: $%s$ is the centroid of triangle $%s$ "
                    r"if and only if $%s + %s + %s = %s$."
                    % (G, ten, _vt(G, A), _vt(G, B), _vt(G, C), kh) +
                    "\\\\\n"
                    r"Indeed, let $%s$ be the midpoint of $%s$; then $%s + %s = 2%s$, "
                    r"while $%s = -2%s$ (since $%s$ lies on $%s$ with $%s = 2%s$), so "
                    r"the sum of the three vectors equals $%s$."
                    % (I, B + C, _vt(G, B), _vt(G, C), _vt(G, I),
                       _vt(G, A), _vt(G, I), G, A + I,
                       _vt(A, G), _vt(G, I), kh))
        else:
            dung = (r"$\left|%s\right| = 2\left|%s\right|$"
                    % (_vt(A, G), _vt(I, G)))
            nhieu = [_ml(3, r"$\left|%s\right| = 3\left|%s\right|$"
                     % (_vt(A, I), _vt(A, G))),
                     _ml(3, r"$\left|%s\right| = \left|%s\right|$"
                     % (_vt(G, A), _vt(G, I))),
                     _ml(3, r"$\left|%s\right| = 2\left|%s\right|$"
                     % (_vt(I, A), _vt(I, G)))]
            giai = (r"The centroid $%s$ lies on the median $%s$ and divides the "
                    r"median in the ratio $%s = \dfrac{2}{3}%s$, "
                    r"$%s = \dfrac{1}{3}%s$." % (G, A + I, _vt(A, G),
                                                 _vt(A, I), _vt(G, I),
                                                 _vt(A, I)) +
                    "\\\\\n"
                    r"Therefore $\left|%s\right| = 2\left|%s\right| = "
                    r"2\left|%s\right|$."
                    % (_vt(A, G), _vt(G, I), _vt(I, G)) +
                    "\\\\\n"
                    r"The other statements are false: $\left|%s\right| = "
                    r"\dfrac{3}{2}\left|%s\right|$ rather than $3$ times; "
                    r"$\left|%s\right| = 2\left|%s\right|$ rather than being "
                    r"equal; and $\left|%s\right| = 3\left|%s\right|$."
                    % (_vt(A, I), _vt(A, G), _vt(G, A), _vt(G, I),
                       _vt(I, A), _vt(I, G)))

        debai = (r"Given triangle $%s$ with centroid $%s$; let $%s$ be the "
                 r"midpoint of side $%s$ (see the figure). Which of the following statements is "
                 r"\textbf{true}?" % (ten, G, I, B + C))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, hinh, 0, dang)
    return cauTN


def L10_C4_B9_TH048_SA_A_01(socau, dang=2):
    r"""Trả lời ngắn - bản trả lời ngắn của TH048_MC_A (cùng Dang: đẳng thức vectơ về trọng tâm tam giác): $G$ là
    trọng tâm, $I$ là trung điểm cạnh đối, $M$ bất kì (câu dẫn chỉ nêu điểm có trong bốn đẳng thức); hỏi có bao nhiêu
    đẳng thức đúng (sai). Chân trị TÍNH bằng toạ độ ngẫu nhiên.

    19/11/2026 viết lại: bản cũ luôn ra đáp số 3 (chỉ hỏi $\vec{MA} + \vec{MB} + \vec{MC} = k\vec{MG}$), đoán được;
    dạng "tìm k" nay là TH048_MC_B / SA_B. CLAUDE THEM 28/09/2026, viet lai 19/11/2026 - co Lan duyet lai.
    """
    cau = ""
    for _ in range(socau):
        A, B, C, G, I, M = random.choice([("A", "B", "C", "G", "I", "M"), ("M", "N", "P", "G", "I", "O"),
                                          ("D", "E", "F", "G", "K", "M"), ("X", "Y", "Z", "G", "M", "O")])
        v, n = _b5_vt, _b5_nhan
        tm = _b5_cong(v(M, A), v(M, B), v(M, C))
        gbc = _b5_cong(v(G, B), v(G, C))
        abc = _b5_cong(v(A, B), v(A, C))
        cap = [(_b5_cong(v(G, A), v(G, B), v(G, C)), _B5_0), (tm, n(3, v(M, G))), (v(A, G), n(2, v(G, I))),
               (v(G, A), n(-2, v(G, I))), (v(A, I), n(3, v(G, I))), (gbc, n(2, v(G, I))), (gbc, v(A, G)),
               (abc, n(3, v(A, G))),
               (_b5_cong(v(G, A), v(G, B)), v(G, C)), (tm, v(M, G)), (v(A, G), n(_Fr5(1, 3), v(A, I))),
               (v(G, A), n(2, v(G, I))), (v(A, I), n(3, v(I, G))), (gbc, v(G, A)), (abc, n(2, v(A, G))),
               (gbc, v(G, I))]

        def rb(E):
            E[I] = (E[B] + E[C]) / 2
            E[G] = (E[A] + E[B] + E[C]) / 3
        envs = _b5_env_diem([A, B, C, M], rb)
        dung, sai = _c4s_phan_loai(cap, envs, [A, B, C, G, I, M])

        def mo(cac, A=A, B=B, C=C, G=G, I=I, M=M):
            s = r"Given triangle $%s%s%s$ with centroid $%s$" % (A, B, C, G)
            if _b9_co_diem(cac, I):
                s += r", $%s$ the midpoint of side $%s%s$" % (I, B, C)
            if _b9_co_diem(cac, M):
                s += r" and $%s$ an arbitrary point" % M
            return s + "."
        giai_mo = (r"Since $%s$ is the centroid, $%s + %s + %s = %s$ and $%s + %s + %s = 3%s$ for every point $%s$; $%s$ lies on the median $%s%s$ ($%s$ is the midpoint of $%s%s$), between $%s$ and $%s$, and $%s%s = 2%s%s$.\\ "
                   r""
                   % (G, _vt(G, A), _vt(G, B), _vt(G, C), _B9_0, _vt(M, A), _vt(M, B), _vt(M, C), _vt(M, G), M, G,
                      A, I, I, B, C, A, I, A, G, G, I))
        cau += _b9_dem(mo, dung, sai, dang, giai_mo=giai_mo)
    return cau


# =====================================================================
# BÀI 10. VECTƠ TRONG MẶT PHẲNG TOẠ ĐỘ
# =====================================================================

# Bộ ba Pytago, dùng khi cần ĐỘ DÀI RA SỐ NGUYÊN (câu trả lời ngắn chấm
# bằng so khớp chuỗi nên không để đáp số là căn thức hay số vô hạn).
BO_BA_PYTAGO4 = [(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17),
                 (9, 12, 15), (7, 24, 25), (20, 21, 29)]


def L10_C4_B10_NB049_MC_A_01(socau, dang=1):
    r"""Nhận ra toạ độ của vectơ trong hệ trục toạ độ.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    i = r"\overrightarrow{i}"
    j = r"\overrightarrow{j}"
    u = r"\overrightarrow{u}"
    gt = []
    while len(gt) < socau:
        p = random.randint(-5, 5)
        q = random.randint(-5, 5)
        if p == 0 or q == 0 or p == q or (p, q) in gt:
            continue
        gt.append((p, q))

    cauTN = ""
    for p, q in gt:
        dung = r"$%s = %s$" % (u, _toado(p, q))
        nhieu = [loi(1, r"$%s = %s$" % (u, _toado(q, p))),
                 loi(2, r"$%s = %s$" % (u, _toado(-p, q))),
                 loi(3, r"$%s = %s$" % (u, _toado(p, -q))),
                 loi(4, r"$%s = %s$" % (u, _toado(-p, -q)))]
        # SUA 29/09/2026: truoc in "-5\vec i - 1\vec j" (he so 1) -> dung _bt_ij
        debai = (r"In the coordinate plane $Oxy$ with two unit vectors $%s$, $%s$, "
                 r"let vector $%s = %s$. Which of the following statements is "
                 r"\textbf{true}?" % (i, j, u, _bt_ij(p, q)))
        giai = (r"If $%s = x%s + y%s$, then the ordered pair $\left(x;\ y\right)$ is called "
                r"the \textbf{coordinates} of $%s$, written $%s = \left(x;\ y\right)$."
                % (u, i, j, u, u) +
                "\\\\\n"
                r"Here the coefficient of $%s$ is $%d$ and the coefficient of $%s$ is $%d$, so "
                r"$%s = %s$." % (i, p, j, q, u, _toado(p, q)))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN



def L10_C4_B10_NB049_MC_A_02(socau, dang=1):
    r"""Nhận ra toạ độ của vectơ - HỎI NGƯỢC: cho toạ độ, chọn cách biểu
    diễn qua hai vectơ đơn vị.

    CLAUDE THEM 29/09/2026 - bien the 02, cung dang voi _01 (mapping:
    "Nhan ra toa do cua vecto trong he truc toa do"), khac loi dan: _01
    cho u = xi + yj hoi toa do; _02 cho toa do hoi bieu dien. Co Lan duyet.
    """
    i = r"\overrightarrow{i}"
    j = r"\overrightarrow{j}"
    gt = []
    while len(gt) < socau:
        p = random.randint(-6, 6)
        q = random.randint(-6, 6)
        if 0 in (p, q) or abs(p) == abs(q) or (p, q) in gt:
            continue
        gt.append((p, q))

    cauTN = ""
    for p, q in gt:
        ten = random.choice(["a", "u", "v", "m"])
        vt = r"\overrightarrow{%s}" % ten
        dung = r"$%s = %s$" % (vt, _bt_ij(p, q))
        nhieu = _ba_nhieu4(dung, [
            loi(1, r"$%s = %s$" % (vt, _bt_ij(q, p))),      # dao thu tu hoanh/tung
            loi(3, r"$%s = %s$" % (vt, _bt_ij(p, -q))),
            loi(2, r"$%s = %s$" % (vt, _bt_ij(-p, q))),
            loi(4, r"$%s = %s$" % (vt, _bt_ij(-p, -q)))])
        debai = (r"In the coordinate plane $Oxy$ with two unit vectors $%s$, $%s$, "
                 r"given the vector $%s = %s$. Which of the following statements is \textbf{true}?"
                 % (i, j, vt, _toado(p, q)))
        giai = (r"By definition, $%s = \left(x;\ y\right)$ if and only if "
                r"$%s = x%s + y%s$: the x-coordinate is the coefficient of $%s$, the y-coordinate is the "
                r"coefficient of $%s$." % (vt, vt, i, j, i, j) +
                "\\\\\n"
                r"Since $%s = %s$, we have $%s = %s$." % (vt, _toado(p, q), vt, _bt_ij(p, q)))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C4_B10_NB049_MC_A_03(socau, dang=1):
    r"""Nhận ra toạ độ của vectơ - vectơ viết thiếu một thành phần hoặc viết
    đảo thứ tự ($3\vec{j}$, $-2\vec{i}$, $4\vec{j} - \vec{i}$...).

    CLAUDE THEM 29/09/2026 - bien the 03, cung dang voi _01. Kiem tra dung
    y "hoanh do la he so cua i, tung do la he so cua j" o cac cach viet de
    nham. Co Lan duyet.
    """
    i = r"\overrightarrow{i}"
    j = r"\overrightarrow{j}"
    gt = []
    while len(gt) < socau:
        kieu = random.choice(["chi_i", "chi_j", "dao"])
        p = random.choice([k for k in range(-6, 7) if k not in (0, 1)])
        q = random.choice([k for k in range(-6, 7) if k not in (0,)])
        if kieu == "chi_i":
            x, y = p, 0
        elif kieu == "chi_j":
            x, y = 0, p
        else:
            x, y = p, q
            if abs(x) == abs(y):
                continue
        if (kieu, x, y) not in gt:
            gt.append((kieu, x, y))

    cauTN = ""
    for kieu, x, y in gt:
        ten = random.choice(["a", "b", "u", "w"])
        vt = r"\overrightarrow{%s}" % ten
        if kieu == "dao":
            # viet hang tu j TRUOC: y.j + x.i
            bieu_dien = _bt_ij(y, x, i=j, j=i)
        else:
            bieu_dien = _bt_ij(x, y)
        dung = "$%s$" % _toado(x, y)
        ung_vien = ["$%s$" % _toado(y, x)]
        if kieu == "dao":
            ung_vien += [loi(2, "$%s$" % _toado(-x, y)), loi(3, "$%s$" % _toado(x, -y))]
        else:
            k = x if y == 0 else y
            ung_vien += [loi(5, "$%s$" % _toado(k, k)), loi(5, "$%s$" % _toado(1, k)),
                         loi(5, "$%s$" % _toado(k, 1))]
        nhieu = _ba_nhieu4(dung, ung_vien)
        debai = (r"In the coordinate plane $Oxy$ with unit vectors $%s$, $%s$, "
                 r"the coordinate pair of the vector $%s = %s$ is" % (i, j, vt, bieu_dien))
        if kieu == "dao":
            them = (r"Rewrite in the correct order: $%s = %s$ (the order of the terms "
                    r"in the sum does not matter)." % (vt, _bt_ij(x, y)))
        elif kieu == "chi_i":
            them = (r"There is no term containing $%s$, that is, the coefficient of $%s$ equals "
                    r"$0$: $%s = %s$." % (j, j, vt, _bt_ij(x, 0) + " + 0" + j))
        else:
            them = (r"There is no term containing $%s$, so the coefficient of $%s$ equals "
                    r"$0$: $%s = 0%s %s %s$." % (i, i, vt, i, "+" if y > 0 else "-", _bt_ij(0, abs(y))))
        giai = (r"Coordinates of a vector: the x-coordinate is the coefficient of $%s$, "
                r"and the y-coordinate is the coefficient of $%s$." % (i, j) +
                "\\\\\n" + them +
                "\\\\\n"
                r"Therefore, $%s = %s$." % (vt, _toado(x, y)))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN

def L10_C4_B10_TH050_MC_A_01(socau, dang=1):
    """Tìm toạ độ vectơ, toạ độ điểm trong hệ trục.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        xa, ya = random.randint(-5, 5), random.randint(-5, 5)
        xb, yb = random.randint(-5, 5), random.randint(-5, 5)
        if (xa, ya) == (xb, yb) or (xa, ya, xb, yb) in gt:
            continue
        gt.append((xa, ya, xb, yb))

    cauTN = ""
    for xa, ya, xb, yb in gt:
        u, v = xb - xa, yb - ya
        dung = r"$%s$" % _toado(u, v)
        # Qua _ba_nhieu4: bo so suy bien (u = v, hai diem doi xung qua goc...)
        # lam hai phuong an trung nhau -> NhieuTrungError, cau bien thanh
        # o "[THIEU O PYTHON]" trong de. Do duoc 29/09/2026.
        nhieu = _ba_nhieu4(
            dung,
            [loi(1, r"$%s$" % _toado(-u, -v)), loi(2, r"$%s$" % _toado(xa + xb, ya + yb)),
             loi(3, r"$%s$" % _toado(v, u)), loi(4, r"$%s$" % _toado(xb, yb))],
            buoc=lambda t: r"$%s$" % _toado(u + t, v))
        debai = (r"In the coordinate plane $Oxy$, given two points $A%s$ and $B%s$. "
                 r"The coordinates of vector $%s$ are"
                 % (_toado(xa, ya), _toado(xb, yb), _vt("A", "B")))
        giai = (r"The coordinates of the vector equal the coordinates of the terminal point minus those of the initial point:"
                "\\\\\n"
                r"$%s = \left(x_B - x_A;\ y_B - y_A\right) = "
                r"\left(%d - \left(%d\right);\ %d - \left(%d\right)\right) "
                r"= %s$."
                % (_vt("A", "B"), xb, xa, yb, ya, _toado(u, v)) +
                "\\\\\n"
                r"Note that $%s = %s$ is the \textbf{opposite} vector; do not mix them up."
                % (_vt("B", "A"), _toado(-u, -v)))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C4_B10_TH050_SA_B_01(socau, dang=2):
    """Toạ độ của điểm thoả điều kiện - đỉnh thứ tư của hình bình hành.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.

    Chỉ hỏi MỘT số (hoành độ) để câu trả lời ngắn có đúng một đáp án.
    """
    gt = []
    while len(gt) < socau:
        xa, ya = random.randint(-4, 4), random.randint(-4, 4)
        xb, yb = random.randint(-4, 4), random.randint(-4, 4)
        xc, yc = random.randint(-4, 4), random.randint(-4, 4)
        if len({(xa, ya), (xb, yb), (xc, yc)}) < 3:
            continue
        # ba điểm không thẳng hàng
        if (xb - xa) * (yc - ya) - (yb - ya) * (xc - xa) == 0:
            continue
        if (xa, ya, xb, yb, xc, yc) in gt:
            continue
        gt.append((xa, ya, xb, yb, xc, yc))

    cau = ""
    for xa, ya, xb, yb, xc, yc in gt:
        # ABCD là hình bình hành  <=>  AB = DC  <=>  D = A + C - B
        xd, yd = xa + xc - xb, ya + yc - yb
        debai = (r"In the coordinate plane $Oxy$, given three points $A%s$, $B%s$, "
                 r"$C%s$. Find the \textbf{x-coordinate} of point $D$ such that $ABCD$ "
                 r"is a parallelogram."
                 % (_toado(xa, ya), _toado(xb, yb), _toado(xc, yc)))
        giai = (r"$ABCD$ is a parallelogram if and only if $%s = %s$."
                % (_vt("A", "B"), _vt("D", "C")) +
                "\\\\\n"
                r"$%s = %s$; $%s = \left(%d - x_D;\ %d - y_D\right)$."
                % (_vt("A", "B"), _toado(xb - xa, yb - ya),
                   _vt("D", "C"), xc, yc) +
                "\\\\\n"
                r"Setting the coordinates equal: $%d - x_D = %d$, so "
                r"$x_D = %d$; similarly $y_D = %d$."
                % (xc, xb - xa, xd, yd) +
                "\\\\\n"
                r"Thus $D%s$, and the x-coordinate of $D$ equals $%d$."
                % (_toado(xd, yd), xd))
        nhieu = _ba_nhieu4(xd, [_ml(6, xa + xb - xc), _ml(6, xb + xc - xa), _ml(80, -xd), xd + 1],
                           buoc=lambda t: xd + 2 * t)
        cau += MC_SA_answer_const(debai, xd, nhieu, giai, 0, 0, dang)
    return cau


def L10_C4_B10_TH051_MC_A_01(socau, dang=1):
    """Tính độ dài vectơ từ toạ độ hai đầu mút.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        p, q, r = random.choice(BO_BA_PYTAGO4)
        if random.choice([True, False]):
            p, q = q, p
        sx, sy = random.choice([1, -1]), random.choice([1, -1])
        xa, ya = random.randint(-4, 4), random.randint(-4, 4)
        v = (xa, ya, sx * p, sy * q, r)
        if v not in gt:
            gt.append(v)

    cauTN = ""
    for xa, ya, u, v, r in gt:
        xb, yb = xa + u, ya + v
        dung = r"$%d$" % r
        nhieu = [loi(2, r"$%d$" % (abs(u) + abs(v))), loi(1, r"$%d$" % (u * u + v * v)),
                 loi(3, r"$%d$" % abs(abs(u) - abs(v))), loi(4, r"$%d$" % (r + 1))]
        debai = (r"In the coordinate plane $Oxy$, given two points $A%s$ and $B%s$. "
                 r"The length of vector $%s$ equals"
                 % (_toado(xa, ya), _toado(xb, yb), _vt("A", "B")))
        giai = (r"$%s = %s$." % (_vt("A", "B"), _toado(u, v)) +
                "\\\\\n"
                r"If $%s = \left(x;\ y\right)$ then "
                r"$\left|%s\right| = \sqrt{x^2 + y^2}$."
                % (r"\overrightarrow{u}", r"\overrightarrow{u}") +
                "\\\\\n"
                r"Therefore $\left|%s\right| = \sqrt{\left(%d\right)^2 + "
                r"\left(%d\right)^2} = \sqrt{%d} = %d$."
                % (_vt("A", "B"), u, v, u * u + v * v, r))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C4_B10_TH051_SA_A_01(socau):
    """Độ dài đoạn thẳng theo toạ độ - đáp số nguyên.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        p, q, r = random.choice(BO_BA_PYTAGO4)
        if random.choice([True, False]):
            p, q = q, p
        sx, sy = random.choice([1, -1]), random.choice([1, -1])
        xa, ya = random.randint(-5, 5), random.randint(-5, 5)
        v = (xa, ya, sx * p, sy * q, r)
        if v not in gt:
            gt.append(v)

    cau = ""
    for xa, ya, u, v, r in gt:
        xb, yb = xa + u, ya + v
        debai = (r"In the coordinate plane $Oxy$, given two points $A%s$ and $B%s$. "
                 r"Find the length of segment $AB$."
                 % (_toado(xa, ya), _toado(xb, yb)))
        giai = (r"$AB = \left|%s\right|$ where $%s = %s$."
                % (_vt("A", "B"), _vt("A", "B"), _toado(u, v)) +
                "\\\\\n"
                r"$AB = \sqrt{\left(x_B - x_A\right)^2 + "
                r"\left(y_B - y_A\right)^2} = "
                r"\sqrt{\left(%d\right)^2 + \left(%d\right)^2} "
                r"= \sqrt{%d} = %d$."
                % (u, v, u * u + v * v, r))
        nhieu = _ba_nhieu4(r, [_ml(1, abs(u) + abs(v)), _ml(1, u * u + v * v),
                               _ml(1, abs(abs(u) - abs(v))), r + 2],
                           buoc=lambda t: r + 3 * t)
        cau += MC_SA_answer_const(debai, r, nhieu, giai, 0, 0, 2)
    return cau


def L10_C4_B10_TH052_MC_A_01(socau, dang=1):
    """Toạ độ vectơ tổng, hiệu, tích với một số.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    u = r"\overrightarrow{u}"
    v = r"\overrightarrow{v}"
    gt = []
    while len(gt) < socau:
        a1, a2 = random.randint(-5, 5), random.randint(-5, 5)
        b1, b2 = random.randint(-5, 5), random.randint(-5, 5)
        m = random.choice([2, 3, -2])
        n = random.choice([1, 2, -1])
        w = (a1, a2, b1, b2, m, n)
        if (a1, a2) == (0, 0) or (b1, b2) == (0, 0) or w in gt:
            continue
        gt.append(w)

    cauTN = ""
    for a1, a2, b1, b2, m, n in gt:
        c1, c2 = m * a1 + n * b1, m * a2 + n * b2
        dung = r"$%s$" % _toado(c1, c2)
        nhieu = _ba_nhieu4(
            dung,
            [loi(1, r"$%s$" % _toado(m * a1 + n * b1, m * a2 - n * b2)),
             loi(2, r"$%s$" % _toado(m * a1 * n * b1, m * a2 * n * b2)),
             loi(3, r"$%s$" % _toado(a1 + b1, a2 + b2)),
             loi(4, r"$%s$" % _toado(c2, c1))],
            buoc=lambda t: r"$%s$" % _toado(c1 + t, c2))
        dau = "+" if n > 0 else "-"
        he_so_n = "" if abs(n) == 1 else "%d" % abs(n)
        debai = (r"In the coordinate plane $Oxy$, given two vectors $%s = %s$ and "
                 r"$%s = %s$. The coordinates of vector $%d%s %s %s%s$ are"
                 % (u, _toado(a1, a2), v, _toado(b1, b2), m, u, dau,
                    he_so_n, v))
        giai = (r"To multiply a number by a vector, multiply \textbf{each} coordinate; "
                r"to add two vectors, add the corresponding coordinates \textbf{one by one}."
                "\\\\\n"
                r"$%d%s = %s$; $%s%s%s = %s$."
                % (m, u, _toado(m * a1, m * a2), dau, he_so_n, v,
                   _toado(n * b1, n * b2)) +
                "\\\\\n"
                r"Add coordinate by coordinate: $%s$." % _toado(c1, c2))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C4_B10_TH052_SA_A_01(socau):
    """Toạ độ vectơ sau phép toán - hỏi MỘT thành phần.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    u = r"\overrightarrow{u}"
    v = r"\overrightarrow{v}"
    gt = []
    while len(gt) < socau:
        a1, a2 = random.randint(-5, 5), random.randint(-5, 5)
        b1, b2 = random.randint(-5, 5), random.randint(-5, 5)
        m = random.choice([2, 3, -2])
        w = (a1, a2, b1, b2, m)
        if w in gt:
            continue
        gt.append(w)

    cau = ""
    for a1, a2, b1, b2, m in gt:
        c1 = m * a1 - b1
        debai = (r"In the coordinate plane $Oxy$, given two vectors $%s = %s$ and "
                 r"$%s = %s$. Find the \textbf{x-coordinate} of the vector $%d%s - %s$."
                 % (u, _toado(a1, a2), v, _toado(b1, b2), m, u, v))
        giai = (r"$%d%s = %s$." % (m, u, _toado(m * a1, m * a2)) +
                "\\\\\n"
                r"$%d%s - %s = \left(%d - \left(%d\right);\ "
                r"%d - \left(%d\right)\right) = %s$."
                % (m, u, v, m * a1, b1, m * a2, b2,
                   _toado(c1, m * a2 - b2)) +
                "\\\\\n"
                r"Therefore, the required x-coordinate is $%d$." % c1)
        nhieu = _ba_nhieu4(c1, [_ml(80, m * a1 + b1), _ml(81, a1 - b1), _ml(3, m * a2 - b2), _ml(80, -c1)],
                           buoc=lambda t: c1 + 2 * t)
        cau += MC_SA_answer_const(debai, c1, nhieu, giai, 0, 0, 2)
    return cau


def L10_C4_B10_TH053_MC_A_01(socau, dang=1):
    """Tính tích vô hướng hai vectơ bằng toạ độ.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    u = r"\overrightarrow{u}"
    v = r"\overrightarrow{v}"
    gt = []
    while len(gt) < socau:
        a1, a2 = random.randint(-5, 5), random.randint(-5, 5)
        b1, b2 = random.randint(-5, 5), random.randint(-5, 5)
        w = (a1, a2, b1, b2)
        if (a1, a2) == (0, 0) or (b1, b2) == (0, 0) or w in gt:
            continue
        gt.append(w)

    cauTN = ""
    for a1, a2, b1, b2 in gt:
        kq = a1 * b1 + a2 * b2
        dung = r"$%d$" % kq
        # phải lọc qua _ba_nhieu4: với một số bộ toạ độ, mấy biểu thức
        # nhiễu dưới đây cho ra CÙNG một số (ví dụ khi a2 = 0) nên nếu
        # truyền thẳng thì math_type báo NhieuTrungError, câu hỏng.
        nhieu = _ba_nhieu4(
            dung, [loi(1, r"$%d$" % (a1 * b1 - a2 * b2)), loi(2, r"$%d$" % (a1 * b2 + a2 * b1)),
                   loi(3, r"$%d$" % (a1 * b2 - a2 * b1)), loi(4, r"$%d$" % (kq + 2)), loi(4, r"$%d$" % (kq - 3))],
            buoc=lambda t: r"$%d$" % (kq + 5 * t))
        debai = (r"In the coordinate plane $Oxy$, given two vectors $%s = %s$ and "
                 r"$%s = %s$. The dot product $%s \cdot %s$ equals"
                 % (u, _toado(a1, a2), v, _toado(b1, b2), u, v))
        giai = (r"If $%s = \left(x_1;\ y_1\right)$ and "
                r"$%s = \left(x_2;\ y_2\right)$, then "
                r"$%s \cdot %s = x_1x_2 + y_1y_2$." % (u, v, u, v) +
                "\\\\\n"
                r"$%s \cdot %s = \left(%d\right)\cdot\left(%d\right) + "
                r"\left(%d\right)\cdot\left(%d\right) = %d + %d = %d$."
                % (u, v, a1, b1, a2, b2, a1 * b1, a2 * b2, kq))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C4_B10_TH053_SA_A_01(socau):
    """Tích vô hướng theo toạ độ - trả lời ngắn.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        xa, ya = random.randint(-5, 5), random.randint(-5, 5)
        xb, yb = random.randint(-5, 5), random.randint(-5, 5)
        xc, yc = random.randint(-5, 5), random.randint(-5, 5)
        if len({(xa, ya), (xb, yb), (xc, yc)}) < 3:
            continue
        w = (xa, ya, xb, yb, xc, yc)
        if w in gt:
            continue
        gt.append(w)

    cau = ""
    for xa, ya, xb, yb, xc, yc in gt:
        u1, u2 = xb - xa, yb - ya
        v1, v2 = xc - xa, yc - ya
        kq = u1 * v1 + u2 * v2
        debai = (r"In the coordinate plane $Oxy$, given three points $A%s$, $B%s$, "
                 r"$C%s$. Calculate the dot product $%s \cdot %s$."
                 % (_toado(xa, ya), _toado(xb, yb), _toado(xc, yc),
                    _vt("A", "B"), _vt("A", "C")))
        giai = (r"$%s = %s$; $%s = %s$."
                % (_vt("A", "B"), _toado(u1, u2),
                   _vt("A", "C"), _toado(v1, v2)) +
                "\\\\\n"
                r"$%s \cdot %s = \left(%d\right)\cdot\left(%d\right) + "
                r"\left(%d\right)\cdot\left(%d\right) = %d$."
                % (_vt("A", "B"), _vt("A", "C"), u1, v1, u2, v2, kq))
        nhieu = _ba_nhieu4(kq, [_ml(1, u1 * v1 - u2 * v2), _ml(1, u1 * v2 - u2 * v1),
                                _ml(1, u1 * v2 + u2 * v1), kq + 3],
                           buoc=lambda t: kq + 4 * t)
        cau += MC_SA_answer_const(debai, kq, nhieu, giai, 0, 0, 2)
    return cau


def L10_C4_B10_VD054_MC_A_01(socau, dang=1):
    r"""Bài toán hình học phẳng giải bằng toạ độ - nhận dạng tam giác.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.

    Số liệu dựng từ bộ ba Pytago nên tam giác VUÔNG thật sự, không phải
    vuông "gần đúng" do làm tròn.
    """
    gt = []
    while len(gt) < socau:
        p, q, _r = random.choice(BO_BA_PYTAGO4[:4])
        xa, ya = random.randint(-3, 3), random.randint(-3, 3)
        sx, sy = random.choice([1, -1]), random.choice([1, -1])
        w = (xa, ya, sx * p, sy * q)
        if w not in gt:
            gt.append(w)

    cauTN = ""
    for xa, ya, u, v in gt:
        # AB = (u; v), AC vuông góc với AB: AC = (-v; u)
        xb, yb = xa + u, ya + v
        xc, yc = xa - v, ya + u
        dung = r"Right isosceles triangle at $A$"
        nhieu = [loi(1, r"Right triangle at $A$, but not isosceles"),
                 loi(2, r"Triangle isosceles at $A$ but not right"),
                 loi(3, r"Equilateral triangle"), loi(4, r"Triangle with an obtuse angle at $A$")]
        # AB va AC cung do dai nen vuong can
        debai = (r"In the coordinate plane $Oxy$, given three points $A%s$, $B%s$, "
                 r"$C%s$. What type of triangle is $ABC$?"
                 % (_toado(xa, ya), _toado(xb, yb), _toado(xc, yc)))
        giai = (r"$%s = %s$; $%s = %s$."
                % (_vt("A", "B"), _toado(u, v),
                   _vt("A", "C"), _toado(-v, u)) +
                "\\\\\n"
                r"Dot product: $%s \cdot %s = \left(%d\right)\cdot\left(%d\right) + "
                r"\left(%d\right)\cdot\left(%d\right) = 0$ so $%s \perp %s$, and "
                r"the triangle is right-angled at $A$."
                % (_vt("A", "B"), _vt("A", "C"), u, -v, v, u,
                   _vt("A", "B"), _vt("A", "C")) +
                "\\\\\n"
                r"Lengths: $AB = \sqrt{%d} = AC$, so the triangle is also isosceles at $A$."
                % (u * u + v * v) +
                "\\\\\n"
                r"Therefore, triangle $ABC$ is an isosceles right triangle with the right angle at $A$.")
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C4_B10_VD054_TL_A_01(socau, dong=1):
    """Tự luận: chứng minh tính chất hình học bằng toạ độ.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        p, q, r = random.choice(BO_BA_PYTAGO4[:4])
        xa, ya = random.randint(-3, 3), random.randint(-3, 3)
        sx, sy = random.choice([1, -1]), random.choice([1, -1])
        w = (xa, ya, sx * p, sy * q, r)
        if w not in gt:
            gt.append(w)

    cauTN = ""
    for xa, ya, u, v, r in gt:
        xb, yb = xa + u, ya + v
        xc, yc = xa - v, ya + u
        dt = (u * u + v * v) / 2.0

        debai = (r"In the coordinate plane $Oxy$, given three points $A%s$, $B%s$, "
                 r"$C%s$." % (_toado(xa, ya), _toado(xb, yb),
                              _toado(xc, yc)))

        hoi_a = r"Find the coordinates of the two vectors $%s$ and $%s$." % (
            _vt("A", "B"), _vt("A", "C"))
        giai_a = (r"$%s = %s$; $%s = %s$."
                  % (_vt("A", "B"), _toado(u, v),
                     _vt("A", "C"), _toado(-v, u)))

        hoi_b = r"Prove that triangle $ABC$ is right-angled at $A$."
        giai_b = (r"$%s \cdot %s = \left(%d\right)\left(%d\right) + "
                  r"\left(%d\right)\left(%d\right) = 0$."
                  % (_vt("A", "B"), _vt("A", "C"), u, -v, v, u) +
                  "\\\\\n"
                  r"The dot product equals $0$, so $%s \perp %s$, that is, triangle "
                  r"$ABC$ has a right angle at $A$."
                  % (_vt("A", "B"), _vt("A", "C")))

        hoi_c = r"Calculate the area of triangle $ABC$."
        giai_c = (r"$AB = \sqrt{\left(%d\right)^2 + \left(%d\right)^2} = %d$ "
                  r"and $AC = %d$ (computed similarly)." % (u, v, r, r) +
                  "\\\\\n"
                  r"Since the triangle has a right angle at $A$, "
                  r"$S = \dfrac{1}{2}\cdot AB \cdot AC = "
                  r"\dfrac{1}{2}\cdot %d \cdot %d = %s$ (square units)."
                  % (r, r, _xx4(dt)))

        ds_abcd = [(hoi_a, r"%s = \left(%d;\ %d\right),\ %s = \left(%d;\ %d\right)"
                    % (_vt("A", "B"), u, v, _vt("A", "C"), -v, u), giai_a),
                   (hoi_b, r"%s \cdot %s = 0"
                    % (_vt("A", "B"), _vt("A", "C")), giai_b),
                   (hoi_c, r"S = %s" % _xx4(dt), giai_c)]
        cauTN += TL_answer_text(debai, ds_abcd, 0, 0, dong)
    return cauTN


def L10_C4_B10_VD055_MC_A_01(socau, dang=1):
    """Vị trí của vật trên mặt phẳng toạ độ.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        x0, y0 = random.randint(-6, 6), random.randint(-6, 6)
        vx, vy = random.randint(-5, 5), random.randint(-5, 5)
        t = random.randint(2, 5)
        if (vx, vy) == (0, 0):
            continue
        w = (x0, y0, vx, vy, t)
        if w in gt:
            continue
        gt.append(w)

    cauTN = ""
    for x0, y0, vx, vy, t in gt:
        x1, y1 = x0 + t * vx, y0 + t * vy
        dung = r"$%s$" % _toado(x1, y1)
        nhieu = [loi(1, r"$%s$" % _toado(x0 + vx, y0 + vy)),
                 loi(2, r"$%s$" % _toado(t * vx, t * vy)),
                 loi(3, r"$%s$" % _toado(x0 - t * vx, y0 - t * vy)),
                 loi(4, r"$%s$" % _toado(y1, x1)),
                 r"$%s$" % _toado(x1 + vx, y1 + vy)]
        debai = (r"A motorboat starts from position $A%s$ in the coordinate plane "
                 r"$Oxy$ (the unit on each axis is a kilometer) and moves in a "
                 r"straight line at constant velocity $\overrightarrow{v} = %s$ "
                 r"(unit: km/h). After $%d$ h, where is the motorboat?"
                 % (_toado(x0, y0), _toado(vx, vy), t))
        giai = (r"For uniform straight-line motion, the displacement after $%d$ hours is "
                r"$%d\overrightarrow{v} = %s$."
                % (t, t, _toado(t * vx, t * vy)) +
                "\\\\\n"
                r"Let $B$ be the position after $%d$ hours; then $%s = %d\overrightarrow{v}$, "
                r"so the coordinates of $B$ equal the coordinates of $A$ plus the "
                r"displacement:" % (t, _vt("A", "B"), t) +
                "\\\\\n"
                r"$B\left(%d + %d;\ %d + %d\right) = B%s$."
                % (x0, t * vx, y0, t * vy, _toado(x1, y1)))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C4_B10_VD056_MC_A_01(socau, dang=1):
    """Giải tam giác bằng phương pháp toạ độ - tính diện tích.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        xa, ya = random.randint(-4, 4), random.randint(-4, 4)
        u1, u2 = random.randint(-5, 5), random.randint(-5, 5)
        v1, v2 = random.randint(-5, 5), random.randint(-5, 5)
        d = u1 * v2 - u2 * v1
        if d == 0 or abs(d) % 2 != 0:
            continue
        w = (xa, ya, u1, u2, v1, v2)
        if w in gt:
            continue
        gt.append(w)

    cauTN = ""
    for xa, ya, u1, u2, v1, v2 in gt:
        xb, yb = xa + u1, ya + u2
        xc, yc = xa + v1, ya + v2
        d = u1 * v2 - u2 * v1
        S = abs(d) // 2
        dung = r"$%d$" % S
        nhieu = _ba_nhieu4(
            dung,
            [loi(1, r"$%d$" % abs(d)), loi(2, r"$%d$" % (abs(u1 * v1 + u2 * v2) // 2 + 1)),
             loi(3, r"$%d$" % (S + 1)), loi(4, r"$%d$" % (S * 2 + 1))],
            buoc=lambda t: r"$%d$" % (S + 1 + t))
        debai = (r"In the coordinate plane $Oxy$, given triangle $ABC$ with "
                 r"$A%s$, $B%s$, $C%s$. The area of triangle $ABC$ equals"
                 % (_toado(xa, ya), _toado(xb, yb), _toado(xc, yc)))
        giai = (r"$%s = %s$; $%s = %s$."
                % (_vt("A", "B"), _toado(u1, u2),
                   _vt("A", "C"), _toado(v1, v2)) +
                "\\\\\n"
                r"For $%s = \left(x_1;\ y_1\right)$, $%s = "
                r"\left(x_2;\ y_2\right)$, the area of the triangle equals"
                % (_vt("A", "B"), _vt("A", "C")) +
                "\\\\\n"
                r"$S = \dfrac{1}{2}\left|x_1y_2 - x_2y_1\right| = "
                r"\dfrac{1}{2}\left|\left(%d\right)\left(%d\right) - "
                r"\left(%d\right)\left(%d\right)\right| = "
                r"\dfrac{1}{2}\cdot %d = %d$."
                % (u1, v2, v1, u2, abs(d), S))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C4_B10_VD056_TL_A_01(socau, dong=1):
    """Tự luận: tính cạnh, góc, diện tích tam giác bằng toạ độ.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        p, q, r = random.choice(BO_BA_PYTAGO4[:4])
        xa, ya = random.randint(-3, 3), random.randint(-3, 3)
        sx, sy = random.choice([1, -1]), random.choice([1, -1])
        w = (xa, ya, sx * p, sy * q, r)
        if w not in gt:
            gt.append(w)

    cauTN = ""
    for xa, ya, u, v, r in gt:
        xb, yb = xa + u, ya + v
        xc, yc = xa - v, ya + u
        dt = (u * u + v * v) / 2.0

        debai = (r"In the coordinate plane $Oxy$, given triangle $ABC$ with "
                 r"$A%s$, $B%s$, $C%s$."
                 % (_toado(xa, ya), _toado(xb, yb), _toado(xc, yc)))

        hoi_a = r"Calculate the lengths of the two sides $AB$ and $AC$."
        giai_a = (r"$%s = %s$, so $AB = \sqrt{\left(%d\right)^2 + "
                  r"\left(%d\right)^2} = %d$."
                  % (_vt("A", "B"), _toado(u, v), u, v, r) +
                  "\\\\\n"
                  r"$%s = %s$ so $AC = \sqrt{\left(%d\right)^2 + \left(%d\right)^2} = "
                  r"%d$."
                  % (_vt("A", "C"), _toado(-v, u), -v, u, r))

        hoi_b = r"Calculate the measure of angle $\widehat{BAC}$."
        giai_b = (r"$\cos\widehat{BAC} = \dfrac{%s \cdot %s}"
                  r"{\left|%s\right|\cdot\left|%s\right|} = "
                  r"\dfrac{0}{%d\cdot %d} = 0$."
                  % (_vt("A", "B"), _vt("A", "C"), _vt("A", "B"),
                     _vt("A", "C"), r, r) +
                  "\\\\\n"
                  r"Hence $\widehat{BAC} = 90^{\circ}$.")

        hoi_c = r"Calculate the area of triangle $ABC$."
        giai_c = (r"Since the triangle is right-angled at $A$, "
                  r"$S = \dfrac{1}{2}\cdot AB \cdot AC = "
                  r"\dfrac{1}{2}\cdot %d\cdot %d = %s$." % (r, r, _xx4(dt)))

        ds_abcd = [(hoi_a, r"AB = AC = %d" % r, giai_a),
                   (hoi_b, r"\widehat{BAC} = 90^{\circ}", giai_b),
                   (hoi_c, r"S = %s" % _xx4(dt), giai_c)]
        cauTN += TL_answer_text(debai, ds_abcd, 0, 0, dong)
    return cauTN


# =====================================================================
# BÀI 11. TÍCH VÔ HƯỚNG CỦA HAI VECTƠ
# =====================================================================

# ---------------------------------------------------------------------
# GÓC GIỮA HAI VECTƠ - SỬA 29/09/2026 theo cô Lan: tách theo MỨC ĐỘ
#   NB057_MC_A : hai vectơ CHUNG ĐIỂM ĐẦU (đọc thẳng góc trên hình)
#   TH057_MC_A : hai vectơ KHÔNG chung điểm đầu, không chung điểm cuối
#                (phải dời vectơ / đổi hướng)
#   TH057_MC_B : hai vectơ CHUNG ĐIỂM CUỐI (đổi hướng cả hai vectơ)
# Góc luôn TÍNH TỪ TOẠ ĐỘ (không gõ tay), lời giải sinh theo loại cặp.
# ---------------------------------------------------------------------

_TG_DEU = {"A": (1.5, 2.598076), "B": (0.0, 0.0), "C": (3.0, 0.0), "H": (1.5, 0.0)}
_HV = {"A": (0.0, 3.0), "B": (3.0, 3.0), "C": (3.0, 0.0), "D": (0.0, 0.0),
       "O": (1.5, 1.5)}
_GOC_TG = (0, 30, 60, 90, 120, 150, 180)
_GOC_HV = (0, 45, 90, 135, 180)


def _hinh_tg_deu_H():
    """Tam giác đều ABC, H là trung điểm BC, có đoạn AH."""
    return (
        "\\begin{tikzpicture}[>=stealth,x=1cm,y=1cm,thick,scale=0.95]\n"
        "\\coordinate (A) at (1.5,2.598);\n\\coordinate (B) at (0,0);\n"
        "\\coordinate (C) at (3,0);\n\\coordinate (H) at (1.5,0);\n"
        "\\draw (A) -- (B) -- (C) -- cycle;\n\\draw[dashed] (A) -- (H);\n"
        "\\fill[black] (A) circle[radius=1.4pt] node[above]{\\footnotesize $A$};\n"
        "\\fill[black] (B) circle[radius=1.4pt] node[below left]{\\footnotesize $B$};\n"
        "\\fill[black] (C) circle[radius=1.4pt] node[below right]{\\footnotesize $C$};\n"
        "\\fill[black] (H) circle[radius=1.4pt] node[below]{\\footnotesize $H$};\n"
        "\\end{tikzpicture}")


def _hinh_hv_O():
    """Hình vuông ABCD, O là giao điểm hai đường chéo."""
    them = ("\\draw[thin] (A) -- (C);\n\\draw[thin] (B) -- (D);\n"
            "\\fill[black] (1.5,1.5) circle[radius=1.4pt] node[right=2pt]"
            "{\\footnotesize $O$};\n")
    return _hinh_tu_giac("ABCD", [_HV["A"], _HV["B"], _HV["C"], _HV["D"]], them)


def _goc2(TD, v1, v2):
    x1, y1 = TD[v1[1]][0] - TD[v1[0]][0], TD[v1[1]][1] - TD[v1[0]][1]
    x2, y2 = TD[v2[1]][0] - TD[v2[0]][0], TD[v2[1]][1] - TD[v2[0]][1]
    c = (x1 * x2 + y1 * y2) / math.hypot(x1, y1) / math.hypot(x2, y2)
    return int(round(math.degrees(math.acos(max(-1.0, min(1.0, c))))))


def _goc_ten(P, Q, R, g):
    r"""Tên góc $\widehat{PQR}$ (đỉnh Q) hoặc mô tả khi thẳng hàng."""
    if g == 180:
        return r"$%s$, $%s$, $%s$ are collinear and $%s$ lies between the other two, so the angle equals $180^{\circ}$" % (P, Q, R, Q)
    if g == 0:
        return r"the two vectors have the same direction, so the angle equals $0^{\circ}$"
    return r"$\widehat{%s%s%s} = %d^{\circ}$" % (P, Q, R, g)


def _loi_giai_goc(TD, v1, v2, g, _sau=True):
    """Lời giải theo loại cặp vectơ (chung gốc / chung ngọn / nối đuôi /
    dời vectơ cùng phương / vuông góc). Góc g đã tính từ toạ độ."""
    u, v = _vt(*v1), _vt(*v2)
    diem = list(TD)

    def cung_phuong_tu(goc_diem, mau):
        """Vectơ (goc_diem -> Y) cùng hướng (0) hoặc ngược hướng (180) với mau."""
        for Y in diem:
            if Y == goc_diem:
                continue
            w = (goc_diem, Y)
            gg = _goc2(TD, mau, w)
            if gg in (0, 180):
                return w, gg
        return None, None

    if v1[0] == v2[0]:
        return (r"The two vectors $%s$ and $%s$ share the initial point $%s$, so "
                r"the angle between them is the angle formed by the two rays "
                r"$%s%s$, $%s%s$: %s."
                % (u, v, v1[0], v1[0], v1[1], v2[0], v2[1],
                   _goc_ten(v1[1], v1[0], v2[1], g)))
    if g in (0, 180):
        return (r"The vectors $%s$ and $%s$ point in the %s, so the angle between them equals $%d^{\circ}$."
                % (u, v, r"\textbf{same direction}" if g == 0 else r"\textbf{opposite direction}", g))
    if v1[1] == v2[1]:
        X = v1[1]
        return (r"The two vectors share the \textbf{terminal point} $%s$. Reversing both vectors "
                r"does not change the angle between them: the angle between $%s$, $%s$ equals the angle "
                r"between $%s$, $%s$ - these two vectors share the initial point $%s$."
                % (X, u, v, _vt(X, v1[0]), _vt(X, v2[0]), X) +
                "\\\\\n" + r"Therefore the required angle is %s." % _goc_ten(v1[0], X, v2[0], g))
    if v1[1] == v2[0] or v2[1] == v1[0]:
        # noi duoi: doi huong vecto ket thuc tai diem chung
        if v1[1] == v2[0]:
            X, w1, w2 = v1[1], (v1[1], v1[0]), v2
        else:
            X, w1, w2 = v1[0], v1, (v2[1], v2[0])
        g2 = 180 - g
        doi = u if w1 != v1 else v
        return (r"The two vectors do not yet share an initial point. Reversing $%s$ (to get a vector "
                r"with initial point $%s$) changes the angle between the two vectors to its supplement."
                % (doi, X) + "\\\\\n" +
                r"The angle between $%s$ and $%s$ is %s, so the required angle equals "
                r"$180^{\circ} - %d^{\circ} = %d^{\circ}$."
                % (_vt(*w1), _vt(*w2), _goc_ten(w1[1], X, w2[1], g2), g2, g))
    w, gg = cung_phuong_tu(v1[0], v2)
    if w:
        gw = _goc2(TD, v1, w)
        return (r"The two vectors do not yet share an initial point. Vector $%s$ "
                r"has the %s relative to $%s$ (same initial point $%s$ as $%s$)" % (v, "same direction" if gg == 0 else "opposite direction",
                                              _vt(*w), v1[0], u) +
                (r" so the required angle equals the angle between $%s$ and $%s$: %s."
                 % (u, _vt(*w), _goc_ten(v1[1], v1[0], w[1], g)) if gg == 0 else
                 r" so the required angle equals $180^{\circ}$ minus the angle "
                 r"between $%s$, $%s$, that is, $180^{\circ} - %d^{\circ} = "
                 r"%d^{\circ}$." % (u, _vt(*w), gw, g)))
    w, gg = cung_phuong_tu(v2[0], v1)
    if w:
        gw = _goc2(TD, w, v2)
        return (r"The two vectors do not yet share an initial point. Vector $%s$ "
                r"has the %s relative to $%s$ (same initial point $%s$ as $%s$)" % (u, "same direction" if gg == 0 else "opposite direction",
                                              _vt(*w), v2[0], v) +
                (r" so the required angle equals the angle between $%s$ and $%s$: %s."
                 % (_vt(*w), v, _goc_ten(w[1], v2[0], v2[1], g)) if gg == 0 else
                 r" so the required angle equals $180^{\circ}$ minus the angle "
                 r"between $%s$, $%s$, that is, $180^{\circ} - %d^{\circ} = "
                 r"%d^{\circ}$." % (_vt(*w), v, gw, g)))
    if g == 90:
        return (r"Lines $%s%s$ and $%s%s$ are perpendicular, so the angle between "
                r"the vectors $%s$, $%s$ equals $90^{\circ}$." % (v1[0], v1[1], v2[0], v2[1], u, v))
    if _sau:
        # thay v2 bang vecto cung huong co ten khac roi giai lai
        for Y in diem:
            for Z in diem:
                w = (Y, Z)
                if Y == Z or w == v2 or _goc2(TD, v2, w) != 0:
                    continue
                phu = _loi_giai_goc(TD, v1, w, g, _sau=False)
                if "move" not in phu:
                    return (r"Vector $%s$ has the same direction as $%s$, so the angle between $%s$ and $%s$ "
                            r"equals the angle between $%s$ and $%s$." % (v, _vt(*w), u, v, u, _vt(*w)) +
                            "\\\\\n" + phu)
    return (r"The two vectors do not share an initial point: move $%s$ to the initial point $%s$, then read "
            r"the angle formed, which is $%d^{\circ}$." % (v, v1[0], g))


def _cau_goc_vecto(socau, dang, TD, hinh, ten_hinh, CAP, GOC, tra_loi_ngan=False):
    """tra_loi_ngan=True (CLAUDE THEM 15/10/2026): ban tra loi ngan cung dang - hoi "bang bao nhieu do", dap so la so
    nguyen (khong kem dau do); phan con lai (thu tu ngau nhien, loi giai) giu nguyen nhu ban trac nghiem."""
    ds = list(range(len(CAP)))
    random.shuffle(ds)
    cauTN = ""
    for i in ds[:min(socau, len(CAP))]:
        v1, v2 = CAP[i]
        g = _goc2(TD, v1, v2)
        dung = r"$%d^{\circ}$" % g
        uu_tien = [x for x in (180 - g,) if x != g and x in GOC]
        con = [x for x in GOC if x != g and x not in uu_tien]
        random.shuffle(con)
        nhieu = [loi(1 if x in uu_tien else 2, r"$%d^{\circ}$" % x) for x in (uu_tien + con)[:3]]
        debai = (r"Given %s as shown in the figure. The angle between the vectors $%s$ and $%s$ equals"
                 % (ten_hinh, _vt(*v1), _vt(*v2)))
        giai = _loi_giai_goc(TD, v1, v2, g)
        if tra_loi_ngan:
            debai = (r"Given %s as shown in the figure. What is the angle between the two vectors $%s$ and $%s$ in degrees?"
                     % (ten_hinh, _vt(*v1), _vt(*v2)))
            cauTN += MC_SA_answer_const(debai, str(g), [_ml(1 if x in uu_tien else 0, str(x), True) for x in (uu_tien + con)[:3]], giai, hinh, 0, dang)
            continue
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, hinh, 0, dang)
    return cauTN


_TEN_TG = r"equilateral triangle $ABC$ in which $H$ is the midpoint of $BC$"
_TEN_HV = r"square $ABCD$ with $O$ the intersection of its two diagonals"


def L10_C4_B11_NB057_MC_A_01(socau, dang=1):
    r"""Góc giữa hai vectơ CHUNG ĐIỂM ĐẦU - tam giác đều (mức NB).

    CLAUDE SUA 29/09/2026 (co Lan: tach theo muc do): chi con cac cap chung
    diem dau, doc thang goc tren hinh. Cap khac diem dau chuyen sang
    L10_C4_B11_TH057_MC_A, cap chung diem cuoi sang TH057_MC_B.
    """
    CAP = [("AB", "AC"), ("BA", "BC"), ("CA", "CB"), ("HB", "HC"),
           ("HA", "HB"), ("HC", "HA"), ("BC", "BA"), ("AC", "AB")]
    return _cau_goc_vecto(socau, dang, _TG_DEU, _hinh_tg_deu_H(), _TEN_TG, CAP, _GOC_TG)


def L10_C4_B11_NB057_MC_A_02(socau, dang=1):
    r"""Góc giữa hai vectơ CHUNG ĐIỂM ĐẦU - hình vuông (mức NB).

    CLAUDE THEM 29/09/2026, sua cung ngay: chi cap chung diem dau.
    """
    CAP = [("AB", "AD"), ("AB", "AC"), ("DA", "DB"), ("BA", "BD"),
           ("CB", "CD"), ("OA", "OB"), ("OA", "OC"), ("CA", "CD")]
    return _cau_goc_vecto(socau, dang, _HV, _hinh_hv_O(), _TEN_HV, CAP, _GOC_HV)


def L10_C4_B11_NB057_MC_A_03(socau, dang=1):
    r"""Góc giữa hai vectơ cùng hướng / ngược hướng (0 hoặc 180 độ) - cho
    bằng hệ thức $\vec a = k\vec b$ hoặc trung điểm, CHUNG ĐIỂM ĐẦU.

    CLAUDE THEM 29/09/2026, sua cung ngay: trung diem chi con cap chung
    diem dau.
    """
    a = r"\overrightarrow{a}"
    b = r"\overrightarrow{b}"
    VI_TRI = {"A": 0, "M": 1, "B": 2}
    CAP_TD = [("MA", "MB"), ("AM", "AB"), ("BM", "BA"), ("MB", "MA")]
    gt = []
    lan = 0
    while len(gt) < socau and lan < 500:
        lan += 1
        if random.random() < 0.5:
            muc = ("he_thuc", random.choice([-5, -4, -3, -2, 2, 3, 4, 5]))
        else:
            muc = ("trung_diem", random.randrange(len(CAP_TD)))
        if muc not in gt:
            gt.append(muc)

    cauTN = ""
    for kieu, t in gt:
        if kieu == "he_thuc":
            g = 0 if t > 0 else 180
            debai = (r"Given two vectors $%s$, $%s$ different from the vector $\overrightarrow{0}$ "
                     r"satisfying $%s = %d%s$. The angle between the two vectors $%s$ and $%s$ equals"
                     % (a, b, a, t, b, a, b))
            giai = (r"Since $%s = %d%s$ with $%d %s 0$, $%s$ and $%s$ have the "
                    % (a, t, b, t, ">" if t > 0 else "<", a, b) +
                    (r"\textbf{same direction}" if t > 0 else r"\textbf{opposite direction}") +
                    r", so the angle between them equals $%d^{\circ}$." % g)
        else:
            v1, v2 = CAP_TD[t]
            h1 = VI_TRI[v1[1]] - VI_TRI[v1[0]]
            h2 = VI_TRI[v2[1]] - VI_TRI[v2[0]]
            g = 0 if h1 * h2 > 0 else 180
            debai = (r"Given segment $AB$ with midpoint $M$. The angle between the two vectors "
                     r"$%s$ and $%s$ equals" % (_vt(*v1), _vt(*v2)))
            giai = (r"The two vectors share the initial point $%s$; the three points "
                    r"$A$, $M$, $B$ are collinear, so $%s$ and $%s$ have the " % (v1[0], _vt(*v1), _vt(*v2)) +
                    (r"\textbf{same direction}" if g == 0 else r"\textbf{opposite direction}") +
                    r", so the angle between them equals $%d^{\circ}$." % g)
        dung = r"$%d^{\circ}$" % g
        nhieu = [loi(3 if x in (0, 180) else 4, r"$%d^{\circ}$" % x) for x in (0, 90, 180, 45) if x != g][:3]
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C4_B11_TH057_MC_A_01(socau, dang=1):
    r"""Góc giữa hai vectơ KHÔNG chung điểm đầu - tam giác đều (mức TH).

    CLAUDE THEM 29/09/2026 (co Lan: "chi xet nhung vecto luon khac dinh
    (TH)"). Phai doi vecto / doi huong moi doc duoc goc. Co Lan duyet.
    """
    CAP = [("AB", "BC"), ("AB", "CA"), ("BC", "CA"), ("AH", "BC"),
           ("AB", "HC"), ("HA", "BC"), ("BH", "CA"), ("AC", "HB")]
    return _cau_goc_vecto(socau, dang, _TG_DEU, _hinh_tg_deu_H(), _TEN_TG, CAP, _GOC_TG)


def L10_C4_B11_TH057_MC_A_02(socau, dang=1):
    r"""Góc giữa hai vectơ KHÔNG chung điểm đầu - hình vuông (mức TH).

    CLAUDE THEM 29/09/2026. Co Lan duyet.
    """
    CAP = [("AB", "CD"), ("AB", "DC"), ("AC", "BD"), ("AB", "CA"),
           ("AD", "CB"), ("AB", "BD"), ("AO", "BC"), ("DO", "AB")]
    return _cau_goc_vecto(socau, dang, _HV, _hinh_hv_O(), _TEN_HV, CAP, _GOC_HV)


def L10_C4_B11_TH057_MC_B_01(socau, dang=1):
    r"""Góc giữa hai vectơ CHUNG ĐIỂM CUỐI - tam giác đều (mức TH).

    CLAUDE THEM 29/09/2026 (co Lan: "chi lay nhung vecto luon cung ngon").
    Doi huong ca hai vecto de ve chung diem dau. Co Lan duyet muc do.
    """
    CAP = [("AB", "CB"), ("BA", "CA"), ("AC", "BC"), ("AH", "BH"),
           ("BH", "CH"), ("AB", "HB"), ("HC", "AC"), ("CH", "AH")]
    return _cau_goc_vecto(socau, dang, _TG_DEU, _hinh_tg_deu_H(), _TEN_TG, CAP, _GOC_TG)


def L10_C4_B11_TH057_MC_B_02(socau, dang=1):
    r"""Góc giữa hai vectơ CHUNG ĐIỂM CUỐI - hình vuông (mức TH).

    CLAUDE THEM 29/09/2026. Co Lan duyet muc do.
    """
    CAP = [("AB", "CB"), ("AC", "BC"), ("AC", "DC"), ("BD", "AD"),
           ("AB", "DB"), ("AO", "CO"), ("AO", "BO"), ("DC", "BC")]
    return _cau_goc_vecto(socau, dang, _HV, _hinh_hv_O(), _TEN_HV, CAP, _GOC_HV)


def L10_C4_B11_TH058_MC_A_01(socau, dang=1):
    r"""Tính tích vô hướng của hai vectơ theo định nghĩa.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.

    Chỉ dùng góc đặc biệt để $\cos$ ra số hữu tỉ, đáp số đẹp.
    """
    COS_DEP = {0: (1, "1"), 60: (0.5, r"\dfrac{1}{2}"),
               90: (0, "0"), 120: (-0.5, r"-\dfrac{1}{2}"),
               180: (-1, "-1")}
    a = r"\overrightarrow{a}"
    b = r"\overrightarrow{b}"
    gt = []
    while len(gt) < socau:
        goc = random.choice(list(COS_DEP.keys()))
        p = random.choice([2, 4, 6, 8])
        q = random.choice([3, 5, 7, 9])
        w = (goc, p, q)
        if w not in gt:
            gt.append(w)

    cauTN = ""
    for goc, p, q in gt:
        c, c_tex = COS_DEP[goc]
        kq = p * q * c
        dung = r"$%s$" % _xx4(kq)
        # khi góc bằng 90 độ thì kq = 0 và -kq cũng bằng 0, hai phương án
        # trùng nhau; lọc qua _ba_nhieu4 cho chắc.
        nhieu = _ba_nhieu4(
            r"$%s$" % _xx4(kq), [loi(1, r"$%s$" % _xx4(-kq)), loi(2, r"$%s$" % _xx4(p * q)),
                                 loi(3, r"$%s$" % _xx4(-p * q)), loi(4, r"$%s$" % _xx4(p + q)),
                                 loi(5, r"$%s$" % _xx4(p * q / 2.0))],
            buoc=lambda t: r"$%s$" % _xx4(kq + 2 * t))
        debai = (r"Given two vectors $%s$, $%s$ with $\left|%s\right| = %d$, "
                 r"$\left|%s\right| = %d$ and the angle between them equal to "
                 r"$%d^{\circ}$. Find $%s \cdot %s$."
                 % (a, b, a, p, b, q, goc, a, b))
        giai = (r"Definition of the dot product:"
                "\\\\\n"
                r"$%s \cdot %s = \left|%s\right|\cdot\left|%s\right|\cdot"
                r"\cos\left(%s,\ %s\right)$." % (a, b, a, b, a, b) +
                "\\\\\n"
                r"$%s \cdot %s = %d \cdot %d \cdot \cos %d^{\circ} = "
                r"%d \cdot %s = %s$."
                % (a, b, p, q, goc, p * q, c_tex, _xx4(kq)))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C4_B11_TH058_SA_A_01(socau):
    """Tính tích vô hướng - trả lời ngắn, đáp số nguyên.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    a = r"\overrightarrow{a}"
    b = r"\overrightarrow{b}"
    gt = []
    while len(gt) < socau:
        goc = random.choice([60, 120])
        p = random.choice([2, 4, 6, 8, 10])
        q = random.choice([3, 5, 7, 9])
        w = (goc, p, q)
        if w not in gt:
            gt.append(w)

    cau = ""
    for goc, p, q in gt:
        c = 0.5 if goc == 60 else -0.5
        c_tex = r"\dfrac{1}{2}" if goc == 60 else r"-\dfrac{1}{2}"
        kq = int(p * q * c)
        debai = (r"Given two vectors $%s$, $%s$ with $\left|%s\right| = %d$, "
                 r"$\left|%s\right| = %d$ and the angle between them equal to "
                 r"$%d^{\circ}$. Find $%s \cdot %s$."
                 % (a, b, a, p, b, q, goc, a, b))
        giai = (r"$%s \cdot %s = \left|%s\right|\cdot\left|%s\right|\cdot"
                r"\cos %d^{\circ} = %d \cdot %d \cdot %s = %d$."
                % (a, b, a, b, goc, p, q, c_tex, kq))
        nhieu = _ba_nhieu4(kq, [_ml(80, -kq), _ml(1, p * q), _ml(1, p + q), kq + 2],
                           buoc=lambda t: kq + 3 * t)
        cau += MC_SA_answer_const(debai, kq, nhieu, giai, 0, 0, 2)
    return cau


def L10_C4_B11_TH059_MC_A_01(socau, dang=1):
    """Tính chất của tích vô hướng.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    a = r"\overrightarrow{a}"
    b = r"\overrightarrow{b}"
    c = r"\overrightarrow{c}"
    DUNG = [
        (r"$%s \cdot %s = %s \cdot %s$" % (a, b, b, a),
         r"the dot product is \textbf{commutative}"),
        (r"$%s \cdot \left(%s + %s\right) = %s \cdot %s + %s \cdot %s$"
         % (a, b, c, a, b, a, c),
         r"the fact that the dot product is \textbf{distributive} over " r"vector addition"),
        (r"$%s \cdot %s = \left|%s\right|^{2}$" % (a, a, a),
         r"the scalar square of a vector equals the square of its length"),
    ]
    SAI = [
        loi(1, r"$%s \cdot %s = -\,%s \cdot %s$" % (a, b, b, a)),
        loi(2, r"$%s \cdot \left(%s + %s\right) = %s \cdot %s \cdot %s$"
            % (a, b, c, a, b, c)),
        loi(3, r"$%s \cdot %s = \left|%s\right|$" % (a, a, a)),
        loi(4, r"$%s \cdot %s = 0$ implies $%s = \overrightarrow{0}$ or "
            r"$%s = \overrightarrow{0}$" % (a, b, a, b)),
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
        dung, ten_tc = DUNG[i]
        debai = (r"Given three arbitrary vectors $%s$, $%s$, $%s$. Which of the following statements is "
                 r"\textbf{true}?" % (a, b, c))
        giai = (r"Statement $%s$ is exactly %s." % (dung.strip("$"), ten_tc) +
                "\\\\\n"
                r"Note in particular that the statement ``$%s \cdot %s = 0$ implies $%s$ or "
                r"$%s$ is $\overrightarrow{0}$'' is \textbf{false}: the dot "
                r"product is also $0$ when the two vectors are \textbf{perpendicular} "
                r"to each other." % (a, b, a, b))
        cauTN += MC_SA_answer_text(debai, dung, list(SAI), giai, 0, 0, dang)
    return cauTN


# Các cặp (p; q) làm cho p^2 + pq + q^2 là số chính phương - dùng cho bài
# ba lực cân bằng với góc giữa hai lực bằng 60 độ, để độ lớn lực thứ ba
# ra SỐ NGUYÊN.
# TÍNH BẰNG MÁY, không gõ tay: bản gõ tay đầu tiên có cặp (16; 19; 31)
# sai - 16^2 + 16*19 + 19^2 = 921 chứ không phải 31^2 = 961, để nguyên thì
# bài ba lực ra đáp số sai.
CAP_LUC_60 = []
for _p in range(3, 40):
    for _q in range(_p + 1, 60):
        _k2 = _p * _p + _p * _q + _q * _q
        _k = math.isqrt(_k2)
        if _k * _k == _k2:
            CAP_LUC_60.append((_p, _q, _k))


def L10_C4_B11_VD060_MC_A_01(socau, dang=1):
    r"""Tổng hợp lực tác dụng lên vật bằng vectơ.

    Giữ ý bài của cô Lan (K10_2_3_2_1_VD): chất điểm chịu ba lực và ở
    trạng thái cân bằng, biết góc giữa hai lực, tính độ lớn lực thứ ba.

    Bản của cô cho góc chạy qua nhiều giá trị nên $\left|F_3\right|$ hay
    ra căn thức lẻ; ở đây cố định góc $60^{\circ}$ và chỉ lấy những cặp
    độ lớn làm cho kết quả ra SỐ NGUYÊN.

    CLAUDE THEM 28/09/2026 (chuyen sang khuon math_type) - co Lan kiem
    tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        i = random.randrange(len(CAP_LUC_60))
        if i not in gt:
            gt.append(i)
        if len(gt) >= len(CAP_LUC_60):
            break

    cauTN = ""
    for i in gt:
        p, q, k = CAP_LUC_60[i]
        dung = r"$%d\ \text{N}$" % k
        nhieu = [loi(1, r"$%d\ \text{N}$" % (p + q)), loi(2, r"$%d\ \text{N}$" % abs(p - q)),
                 loi(3, r"$%d\ \text{N}$" % (k * k)), loi(4, r"$%d\ \text{N}$" % (k + 1))]
        debai = (r"In the plane, particle $A$ is acted on by three forces "
                 r"$\overrightarrow{F_1}$, $\overrightarrow{F_2}$, "
                 r"$\overrightarrow{F_3}$ and is in equilibrium. Given that "
                 r"$\left|\overrightarrow{F_1}\right| = %d\ \text{N}$, "
                 r"$\left|\overrightarrow{F_2}\right| = %d\ \text{N}$ and the angle "
                 r"between the two vectors $\overrightarrow{F_1}$, "
                 r"$\overrightarrow{F_2}$ equals $60^{\circ}$. Find the magnitude of "
                 r"force $\overrightarrow{F_3}$." % (p, q))
        giai = (r"The particle is in equilibrium, so $\overrightarrow{F_1} + "
                r"\overrightarrow{F_2} + \overrightarrow{F_3} = "
                r"\overrightarrow{0}$, which gives $\overrightarrow{F_3} = "
                r"-\left(\overrightarrow{F_1} + \overrightarrow{F_2}\right)$ "
                r"and therefore $\left|\overrightarrow{F_3}\right| = "
                r"\left|\overrightarrow{F_1} + \overrightarrow{F_2}\right|$."
                "\\\\\n"
                r"Squaring both sides (dot product):"
                "\\\\\n"
                r"$\left|\overrightarrow{F_1} + \overrightarrow{F_2}\right|^2 "
                r"= \left|\overrightarrow{F_1}\right|^2 + "
                r"\left|\overrightarrow{F_2}\right|^2 + "
                r"2\left|\overrightarrow{F_1}\right|\left|"
                r"\overrightarrow{F_2}\right|\cos 60^{\circ}$."
                "\\\\\n"
                r"$= %d^2 + %d^2 + 2\cdot %d\cdot %d\cdot\dfrac{1}{2} = %d$."
                % (p, q, p, q, p * p + q * q + p * q) +
                "\\\\\n"
                r"Hence $\left|\overrightarrow{F_3}\right| = \sqrt{%d} = %d\ "
                r"\text{N}$." % (k * k, k))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C4_B11_VD060_TL_A_01(socau, dong=1):
    """Tự luận: bài toán về lực dùng vectơ.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        i = random.randrange(len(CAP_LUC_60))
        if i not in gt:
            gt.append(i)
        if len(gt) >= len(CAP_LUC_60):
            break

    cauTN = ""
    for i in gt:
        p, q, k = CAP_LUC_60[i]
        tich = p * q // 2 if (p * q) % 2 == 0 else None
        tich_tex = (r"%d" % (p * q // 2)) if tich is not None \
            else r"\dfrac{%d}{2}" % (p * q)
        tich_val = p * q / 2.0

        debai = (r"A particle $A$ is acted on by three forces "
                 r"$\overrightarrow{F_1}$, $\overrightarrow{F_2}$, "
                 r"$\overrightarrow{F_3}$ and is in equilibrium. Given "
                 r"$\left|\overrightarrow{F_1}\right| = %d\ \text{N}$, "
                 r"$\left|\overrightarrow{F_2}\right| = %d\ \text{N}$ and the angle "
                 r"between $\overrightarrow{F_1}$, $\overrightarrow{F_2}$ equals "
                 r"$60^{\circ}$." % (p, q))

        hoi_a = (r"Find the dot product $\overrightarrow{F_1} \cdot "
                 r"\overrightarrow{F_2}$.")
        giai_a = (r"$\overrightarrow{F_1} \cdot \overrightarrow{F_2} = "
                  r"\left|\overrightarrow{F_1}\right|\cdot"
                  r"\left|\overrightarrow{F_2}\right|\cdot\cos 60^{\circ} = "
                  r"%d\cdot %d\cdot\dfrac{1}{2} = %s$." % (p, q, tich_tex))

        hoi_b = (r"Show that $\overrightarrow{F_3} = "
                 r"-\left(\overrightarrow{F_1} + "
                 r"\overrightarrow{F_2}\right)$.")
        giai_b = (r"A particle in equilibrium means that the sum of the forces "
                  r"acting on it equals the zero vector:"
                  "\\\\\n"
                  r"$\overrightarrow{F_1} + \overrightarrow{F_2} + "
                  r"\overrightarrow{F_3} = \overrightarrow{0}$."
                  "\\\\\n"
                  r"Rearranging: $\overrightarrow{F_3} = "
                  r"-\left(\overrightarrow{F_1} + "
                  r"\overrightarrow{F_2}\right)$.")

        hoi_c = (r"Find the magnitude of force $\overrightarrow{F_3}$.")
        giai_c = (r"$\left|\overrightarrow{F_3}\right|^2 = "
                  r"\left|\overrightarrow{F_1} + "
                  r"\overrightarrow{F_2}\right|^2 = "
                  r"\left|\overrightarrow{F_1}\right|^2 + "
                  r"\left|\overrightarrow{F_2}\right|^2 + "
                  r"2\,\overrightarrow{F_1}\cdot\overrightarrow{F_2}$."
                  "\\\\\n"
                  r"$= %d^2 + %d^2 + 2\cdot %s = %d$."
                  % (p, q, tich_tex, p * p + q * q + p * q) +
                  "\\\\\n"
                  r"Hence $\left|\overrightarrow{F_3}\right| = \sqrt{%d} = "
                  r"%d\ \text{N}$." % (k * k, k))

        ds_abcd = [(hoi_a, tich_tex, giai_a),
                   (hoi_b, r"\overrightarrow{F_3} = -\left("
                           r"\overrightarrow{F_1} + "
                           r"\overrightarrow{F_2}\right)", giai_b),
                   (hoi_c, r"%d\ \text{N}" % k, giai_c)]
        cauTN += TL_answer_text(debai, ds_abcd, 0, 0, dong)
    return cauTN


def L10_C4_B11_VD061_MC_A_01(socau, dang=1):
    r"""Phân tích một vectơ theo hai vectơ không cùng phương - CÓ HÌNH VẼ.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.

    Điểm $M$ nằm trên cạnh $BC$ với $\overrightarrow{BM} =
    k\,\overrightarrow{BC}$, khi đó
    $\overrightarrow{AM} = (1-k)\overrightarrow{AB} +
    k\,\overrightarrow{AC}$.
    """
    # (tử, mẫu) của k, chọn để hệ số ra phân số đẹp
    BO_K = [(1, 2), (1, 3), (2, 3), (1, 4), (3, 4)]

    def _ps(tu, mau):
        from math import gcd
        g = gcd(abs(tu), mau)
        tu, mau = tu // g, mau // g
        if mau == 1:
            return "%d" % tu
        return r"\dfrac{%d}{%d}" % (tu, mau)

    gt = []
    while len(gt) < socau:
        i = random.randrange(len(BO_K))
        if i not in gt:
            gt.append(i)
        if len(gt) >= len(BO_K):
            break

    cauTN = ""
    for i in gt:
        tu, mau = BO_K[i]
        # hình: tam giác ABC với M trên BC, BM = (tu/mau) BC
        t = tu / mau
        xm = 0 + t * (4.4 - 0)
        ym = 0.0
        hinh = (
            "\\begin{tikzpicture}[>=stealth,x=1cm,y=1cm,thick,scale=0.95]\n"
            "\\coordinate (A) at (1.2,3.0);\n"
            "\\coordinate (B) at (0,0);\n"
            "\\coordinate (C) at (4.4,0);\n"
            "\\coordinate (M) at (%s,%s);\n" % (_toa(xm), _toa(ym)) +
            "\\draw (A) -- (B) -- (C) -- cycle;\n"
            "\\draw (A) -- (M);\n"
            "\\fill[black] (A) circle[radius=1.4pt] node[above]"
            "{\\footnotesize $A$};\n"
            "\\fill[black] (B) circle[radius=1.4pt] node[below left]"
            "{\\footnotesize $B$};\n"
            "\\fill[black] (C) circle[radius=1.4pt] node[below right]"
            "{\\footnotesize $C$};\n"
            "\\fill[black] (M) circle[radius=1.4pt] node[below]"
            "{\\footnotesize $M$};\n"
            "\\end{tikzpicture}")

        hs_ab = _ps(mau - tu, mau)
        hs_ac = _ps(tu, mau)
        dung = r"$%s = %s\,%s + %s\,%s$" % (
            _vt("A", "M"), hs_ab, _vt("A", "B"), hs_ac, _vt("A", "C"))
        # khi k = 1/2 thì hs_ab = hs_ac, mấy phương án dưới đây trùng
        # nhau, nên phải lọc qua _ba_nhieu4.
        def _pa(h1, h2, dau="+"):
            return r"$%s = %s\,%s %s %s\,%s$" % (
                _vt("A", "M"), h1, _vt("A", "B"), dau, h2, _vt("A", "C"))

        nhieu = _ba_nhieu4(
            dung, [loi(1, _pa(hs_ac, hs_ab)), loi(2, _pa(hs_ab, hs_ac, "-")),
                   loi(3, _pa(hs_ac, hs_ac)), loi(3, _pa(hs_ab, hs_ab)),
                   loi(2, _pa(hs_ac, hs_ab, "-"))],
            buoc=lambda t: _pa(_ps(tu + t, mau), _ps(tu, mau)))

        debai = (r"Given triangle $ABC$ and a point $M$ on side $BC$ such that $%s = "
                 r"%s\,%s$ (see figure). Express $%s$ in terms of the two vectors "
                 r"$%s$ and $%s$."
                 % (_vt("B", "M"), _ps(tu, mau), _vt("B", "C"),
                    _vt("A", "M"), _vt("A", "B"), _vt("A", "C")))
        giai = (r"By the triangle rule: $%s = %s + %s$."
                % (_vt("A", "M"), _vt("A", "B"), _vt("B", "M")) +
                "\\\\\n"
                r"Since $%s = %s\,%s$ and $%s = %s - %s$, we get"
                % (_vt("B", "M"), _ps(tu, mau), _vt("B", "C"),
                   _vt("B", "C"), _vt("A", "C"), _vt("A", "B")) +
                "\\\\\n"
                r"$%s = %s + %s\left(%s - %s\right) = "
                r"\left(1 - %s\right)%s + %s\,%s$."
                % (_vt("A", "M"), _vt("A", "B"), _ps(tu, mau),
                   _vt("A", "C"), _vt("A", "B"), _ps(tu, mau),
                   _vt("A", "B"), _ps(tu, mau), _vt("A", "C")) +
                "\\\\\n"
                r"Therefore $%s = %s\,%s + %s\,%s$."
                % (_vt("A", "M"), hs_ab, _vt("A", "B"),
                   hs_ac, _vt("A", "C")) +
                "\\\\\n"
                r"Note that the sum of the two coefficients is always $1$ because $M$ lies on line "
                r"$BC$.")
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, hinh, 0, dang)
    return cauTN


def L10_C4_B11_VD061_TL_A_01(socau, dong=1):
    """Tự luận: chứng minh đẳng thức vectơ trong tam giác.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    BO = [("ABC", "G", "I"), ("MNP", "G", "I"), ("XYZ", "G", "I")]
    gt = []
    while len(gt) < socau:
        i = random.randrange(len(BO))
        if i not in gt:
            gt.append(i)
        if len(gt) >= len(BO):
            break

    cauTN = ""
    for i in gt:
        ten, G, I = BO[i]
        A, B, C = ten
        kh = r"\overrightarrow{0}"
        hinh = _hinh_tam_giac_trong_tam(ten, G, I)

        debai = (r"Given triangle $%s$ with centroid $%s$; let $%s$ be the midpoint "
                 r"of side $%s$ (see figure)." % (ten, G, I, B + C))

        hoi_a = r"Prove that $%s + %s = 2%s$." % (_vt(A, B), _vt(A, C),
                                                  _vt(A, I))
        giai_a = (r"Since $%s$ is the midpoint of $%s$, $%s + %s = %s$." %
                  (I, B + C, _vt(I, B), _vt(I, C), kh) +
                  "\\\\\n"
                  r"By the triangle rule: $%s = %s + %s$ and $%s = %s + %s$."
                  % (_vt(A, B), _vt(A, I), _vt(I, B),
                     _vt(A, C), _vt(A, I), _vt(I, C)) +
                  "\\\\\n"
                  r"Adding them: $%s + %s = 2%s + \left(%s + %s\right) = 2%s$."
                  % (_vt(A, B), _vt(A, C), _vt(A, I), _vt(I, B),
                     _vt(I, C), _vt(A, I)))

        hoi_b = r"Prove that $%s = \dfrac{1}{3}\left(%s + %s\right)$." % (
            _vt(A, G), _vt(A, B), _vt(A, C))
        giai_b = (r"The centroid $%s$ lies on the median $%s$ with "
                  r"$%s = \dfrac{2}{3}%s$." % (G, A + I, _vt(A, G), _vt(A, I)) +
                  "\\\\\n"
                  r"By the previous part, $%s = \dfrac{1}{2}\left(%s + %s\right)$, so"
                  % (_vt(A, I), _vt(A, B), _vt(A, C)) +
                  "\\\\\n"
                  r"$%s = \dfrac{2}{3}\cdot\dfrac{1}{2}\left(%s + %s\right) "
                  r"= \dfrac{1}{3}\left(%s + %s\right)$."
                  % (_vt(A, G), _vt(A, B), _vt(A, C),
                     _vt(A, B), _vt(A, C)))

        hoi_c = r"Prove that $%s + %s + %s = %s$." % (
            _vt(G, A), _vt(G, B), _vt(G, C), kh)
        giai_c = (r"From part b) we have $%s = \dfrac{1}{3}\left(%s + %s\right)$, "
                  r"that is, $3%s = %s + %s$."
                  % (_vt(A, G), _vt(A, B), _vt(A, C),
                     _vt(A, G), _vt(A, B), _vt(A, C)) +
                  "\\\\\n"
                  r"Also $%s = %s + %s$ and $%s = %s + %s$."
                  % (_vt(A, B), _vt(A, G), _vt(G, B),
                     _vt(A, C), _vt(A, G), _vt(G, C)) +
                  "\\\\\n"
                  r"Substituting: $3%s = 2%s + %s + %s$, so "
                  r"$%s = %s + %s$."
                  % (_vt(A, G), _vt(A, G), _vt(G, B), _vt(G, C),
                     _vt(A, G), _vt(G, B), _vt(G, C)) +
                  "\\\\\n"
                  r"Since $%s = -%s$, we have $%s + %s + %s = %s$."
                  % (_vt(A, G), _vt(G, A), _vt(G, A), _vt(G, B),
                     _vt(G, C), kh))

        ds_abcd = [(hoi_a, r"%s + %s = 2%s" % (_vt(A, B), _vt(A, C),
                                               _vt(A, I)), giai_a),
                   (hoi_b, r"%s = \dfrac{1}{3}\left(%s + %s\right)"
                    % (_vt(A, G), _vt(A, B), _vt(A, C)), giai_b),
                   (hoi_c, r"%s + %s + %s = %s"
                    % (_vt(G, A), _vt(G, B), _vt(G, C), kh), giai_c)]
        cauTN += TL_answer_text(debai, ds_abcd, 0, 0, dong)
    return cauTN


# =====================================================================
# CÂU ĐÚNG/SAI - bốn ý phải TĂNG DẦN mức độ NB, TH, VD, VDC
# =====================================================================

def L10_C4_TF_A_01(socau, socot=1):
    r"""Đúng/Sai - khái niệm mở đầu; tổng, hiệu; tích với một số.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    # Đơn vị + mức từng ý (CLAUDE GAN 02/12/2026 - cô Lan duyệt). Đơn vị phải có thật; mức do người viết hàm khai báo.
    # Đơn vị chưa mã hoá lỗi -> mọi ý sai ghi .00 (số 0 trong y_sai).
    MA_A, MA_B, MA_C, MA_D = ("L10_C4_B7_NB038", "L10_C4_B8_TH040", "L10_C4_B8_VD040", "L10_C4_B8_VDC040")
    BO_TEN = ["ABCD", "MNPQ"]
    gt = []
    while len(gt) < socau:
        i = random.randrange(len(BO_TEN))
        if i not in gt:
            gt.append(i)
        if len(gt) >= len(BO_TEN):
            break

    cauTF = ''
    for i in gt:
        ten = BO_TEN[i]
        A, B, C, D = ten
        O = "O"
        kh = r"\overrightarrow{0}"
        them = ("\\coordinate (%s) at (2.3,1.1);\n" % O +
                "\\draw (%s) -- (%s);\n" % (A, C) +
                "\\draw (%s) -- (%s);\n" % (B, D) +
                "\\fill[black] (%s) circle[radius=1.4pt] node[below right]"
                "{\\footnotesize $%s$};\n" % (O, O))
        hinh = _hinh_tu_giac(ten, [(1, 2.2), (4.6, 2.2), (3.6, 0), (0, 0)],
                             them)

        debai = (r"Given parallelogram $%s$ whose two diagonals intersect at "
                 r"$%s$ (see the figure)." % (ten, O))

        ds_abcd = (
            # a) NB - nhắc lại một tính chất
            [
                (y_dung(MA_A, r"{\True $%s = %s$}" % (_vt(A, B), _vt(D, C))),
                 r"True. In a parallelogram, $%s$ is parallel and equal to $%s$, and "
                 r"they also have the same direction, so the two vectors are equal."
                 % (A + B, D + C)),
                (y_sai(MA_A, 0, r"{$%s = %s$}" % (_vt(A, B), _vt(C, D))),
                 r"False. $%s$ and $%s$ have the same magnitude but \textbf{opposite directions}, "
                 r"so they are opposite vectors." % (_vt(A, B), _vt(C, D))),
            ],
            # b) TH - thay vào đúng một quy tắc
            [
                (y_dung(MA_B, r"{\True $%s + %s = %s$}" % (_vt(A, B), _vt(A, D), _vt(A, C))),
                 r"True. This is exactly the parallelogram rule: the sum of two vectors "
                 r"starting from $%s$ is the diagonal vector starting from "
                 r"$%s$." % (A, A)),
                (y_sai(MA_B, 0, r"{$%s + %s = %s$}" % (_vt(A, B), _vt(A, D), _vt(B, D))),
                 r"False. $%s$ is the \textbf{difference} vector $%s - %s$, not the "
                 r"sum." % (_vt(B, D), _vt(A, D), _vt(A, B))),
            ],
            # c) VD - phải dùng được tính chất giao điểm hai đường chéo
            [
                (y_dung(MA_C, r"{\True $%s + %s = %s$}" % (_vt(O, A), _vt(O, C), kh)),
                 r"True. The two diagonals of a parallelogram intersect at the "
                 r"midpoint of each diagonal, so $%s$ is the midpoint of $%s$; hence "
                 r"$%s$ and $%s$ are opposite vectors."
                 % (O, A + C, _vt(O, A), _vt(O, C))),
                (y_sai(MA_C, 0, r"{$%s + %s = %s$}" % (_vt(O, A), _vt(O, B), kh)),
                 r"False. $%s$ is the midpoint of $%s$, not of $%s$, "
                 r"so $%s$ and $%s$ are not opposite vectors."
                 % (O, A + C, A + B, _vt(O, A), _vt(O, B))),
            ],
            # d) VDC - phải tự ghép hai quy tắc, không có công thức sẵn
            [
                (y_dung(MA_D, r"{\True $%s + %s + %s + %s = %s$}"
                 % (_vt(A, B), _vt(A, D), _vt(C, B), _vt(C, D), kh)),
                 r"True. By the parallelogram rule, $%s + %s = %s$ and "
                 r"$%s + %s = %s$."
                 % (_vt(A, B), _vt(A, D), _vt(A, C),
                    _vt(C, B), _vt(C, D), _vt(C, A)) +
                 "\\\\\n"
                 r"Since $%s$ and $%s$ are opposite vectors, their sum equals $%s$."
                 % (_vt(A, C), _vt(C, A), kh)),
                (y_sai(MA_D, 0, r"{$%s + %s + %s + %s = 2%s$}"
                 % (_vt(A, B), _vt(A, D), _vt(C, B), _vt(C, D), _vt(A, C))),
                 r"False. The sum equals $%s + %s = %s$, not $2%s$."
                 % (_vt(A, C), _vt(C, A), kh, _vt(A, C))),
            ])
        cauTF += TF_baitoan_du(debai, ds_abcd, hinh, 0, socot)
    return cauTF


def L10_C4_TF_B_01(socau, socot=1):
    """Đúng/Sai - vectơ trong mặt phẳng toạ độ; tích vô hướng.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        p, q, r = random.choice(BO_BA_PYTAGO4[:4])
        xa, ya = random.randint(-3, 3), random.randint(-3, 3)
        sx, sy = random.choice([1, -1]), random.choice([1, -1])
        w = (xa, ya, sx * p, sy * q, r)
        if w not in gt:
            gt.append(w)

    # Đơn vị + mức từng ý (CLAUDE GAN 02/12/2026 - cô Lan duyệt); đơn vị chưa mã hoá lỗi -> ý sai ghi .00
    MA_A, MA_B, MA_C, MA_D = ("L10_C4_B10_NB049", "L10_C4_B10_TH051", "L10_C4_B10_VD054", "L10_C4_B10_VDC054")
    cauTF = ''
    for xa, ya, u, v, r in gt:
        xb, yb = xa + u, ya + v
        xc, yc = xa - v, ya + u          # AC vuông góc AB, cùng độ dài
        S = (u * u + v * v) / 2.0

        debai = (r"In the coordinate plane $Oxy$, given three points $A%s$, $B%s$, "
                 r"$C%s$." % (_toado(xa, ya), _toado(xb, yb),
                              _toado(xc, yc)))

        ds_abcd = (
            # a) NB - nhắc lại một công thức
            [
                (y_dung(MA_A, r"{\True $%s = %s$}" % (_vt("A", "B"), _toado(u, v))),
                 r"True. The coordinates of a vector equal the coordinates of the terminal point minus those of the initial "
                 r"point: $%s = \left(%d - \left(%d\right);\ %d - "
                 r"\left(%d\right)\right) = %s$."
                 % (_vt("A", "B"), xb, xa, yb, ya, _toado(u, v))),
                (y_sai(MA_A, 0, r"{$%s = %s$}" % (_vt("A", "B"), _toado(-u, -v))),
                 r"False. It is $%s$ that is the vector $%s$; taking the initial point minus the terminal point "
                 r"gives the opposite vector." % (_toado(-u, -v), _vt("B", "A"))),
            ],
            # b) TH - thay số vào đúng một công thức
            [
                (y_dung(MA_B, r"{\True $AB = %d$}" % r),
                 r"True. $AB = \sqrt{\left(%d\right)^2 + \left(%d\right)^2} "
                 r"= \sqrt{%d} = %d$." % (u, v, u * u + v * v, r)),
                (y_sai(MA_B, 0, r"{$AB = %d$}" % (abs(u) + abs(v))),
                 r"False. $%d$ is the sum of the two coordinates, not the length; "
                 r"$AB = \sqrt{%d} = %d$."
                 % (abs(u) + abs(v), u * u + v * v, r)),
            ],
            # c) VD - phải tính được tích vô hướng mới kết luận được
            [
                (y_dung(MA_C, r"{\True Triangle $ABC$ has a right angle at $A$}"),
                 r"True. $%s = %s$, $%s = %s$, so "
                 r"$%s \cdot %s = \left(%d\right)\left(%d\right) + "
                 r"\left(%d\right)\left(%d\right) = 0$."
                 % (_vt("A", "B"), _toado(u, v), _vt("A", "C"),
                    _toado(-v, u), _vt("A", "B"), _vt("A", "C"),
                    u, -v, v, u) +
                 "\\\\\n"
                 r"The dot product equals $0$, so the two vectors are perpendicular."),
                (y_sai(MA_C, 0, r"{Triangle $ABC$ has a right angle at $B$}"),
                 r"False. Computing $%s \cdot %s$ gives $0$, so the right angle is at "
                 r"vertex $A$, not vertex $B$."
                 % (_vt("A", "B"), _vt("A", "C"))),
            ],
            # d) VDC - phải tự nghĩ ra cách, không có công thức sẵn
            [
                (y_dung(MA_D, r"{\True The area of triangle $ABC$ equals $%s$}" % _xx4(S)),
                 r"True. The triangle is right-angled at $A$ and $AB = AC = %d$, so"
                 "\\\\\n"
                 r"$S = \dfrac{1}{2}\cdot AB\cdot AC = "
                 r"\dfrac{1}{2}\cdot %d\cdot %d = %s$." % (r, r, r, _xx4(S))),
                (y_sai(MA_D, 0, r"{The area of triangle $ABC$ equals $%d$}" % (r * r)),
                 r"False. $%d$ is the product $AB \cdot AC$; the area of a right triangle "
                 r"equals \textbf{half} the product of the two legs, that is "
                 r"$%s$." % (r * r, _xx4(S))),
            ])
        cauTF += TF_baitoan_du(debai, ds_abcd, 0, 0, socot)
    return cauTF


# ---------------------------------------------------------------------
# Năm dạng TRẢ LỜI NGẮN bổ sung cho các yêu cầu mức Vận dụng.
# Sau khi sửa phạm vi đề hệ số 1 (chạy hết chương, không dừng ở mốc thi
# giữa kỳ), bộ chọn câu cần trả lời ngắn cho VD054, VD055, VD056, VD060,
# VD061 mà Mapping chưa khai, nên đề mất 12/60 câu.
# CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
# ---------------------------------------------------------------------

def L10_C4_B10_VD054_SA_B_01(socau, dang=2):
    """Bài toán hình học bằng toạ độ - độ dài trung tuyến, đáp số nguyên.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        p, q, r = random.choice(BO_BA_PYTAGO4[:5])
        xa, ya = random.randint(-4, 4), random.randint(-4, 4)
        sx, sy = random.choice([1, -1]), random.choice([1, -1])
        w = (xa, ya, sx * p, sy * q, r)
        if w not in gt:
            gt.append(w)

    cau = ""
    for xa, ya, u, v, r in gt:
        # B và C đối xứng nhau qua A theo hướng (u; v): trung điểm BC là A
        xb, yb = xa + u, ya + v
        xc, yc = xa - u, ya - v
        # lấy điểm D để trung tuyến từ D tới trung điểm BC (chính là A)
        xd, yd = xa + 2 * (-v), ya + 2 * u
        kq = 2 * r
        debai = (r"In the coordinate plane $Oxy$, given triangle $DBC$ with "
                 r"$D%s$, $B%s$, $C%s$. Let $A$ be the midpoint of $BC$. "
                 r"Find the length of median $DA$."
                 % (_toado(xd, yd), _toado(xb, yb), _toado(xc, yc)))
        giai = (r"The midpoint $A$ of $BC$ has coordinates "
                r"$\left(\dfrac{x_B + x_C}{2};\ \dfrac{y_B + y_C}{2}\right) "
                r"= %s$." % _toado(xa, ya) +
                "\\\\\n"
                r"$%s = %s$." % (_vt("D", "A"), _toado(xa - xd, ya - yd)) +
                "\\\\\n"
                r"$DA = \sqrt{\left(%d\right)^2 + \left(%d\right)^2} = "
                r"\sqrt{%d} = %d$."
                % (xa - xd, ya - yd, (xa - xd) ** 2 + (ya - yd) ** 2, kq))
        nhieu = _ba_nhieu4(kq, [_ml(90, r), _ml(4, kq * kq), kq + 1, _ml(90, abs(u) + abs(v))],
                           buoc=lambda t: kq + 3 * t)
        cau += MC_SA_answer_const(debai, kq, nhieu, giai, 0, 0, dang)
    return cau


def L10_C4_B10_VD055_SA_A_01(socau):
    """Vị trí của vật trên mặt phẳng toạ độ - trả lời ngắn.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        x0, y0 = random.randint(-6, 6), random.randint(-6, 6)
        vx, vy = random.randint(-5, 5), random.randint(-5, 5)
        t = random.randint(2, 5)
        if (vx, vy) == (0, 0):
            continue
        w = (x0, y0, vx, vy, t)
        if w not in gt:
            gt.append(w)

    cau = ""
    for x0, y0, vx, vy, t in gt:
        x1 = x0 + t * vx
        debai = (r"A motorboat starts from position $A%s$ in the coordinate plane "
                 r"$Oxy$ (the unit on each axis is a kilometer) and moves in a "
                 r"straight line at constant velocity $\overrightarrow{v} = %s$ "
                 r"(unit: km/h). Find the \textbf{x-coordinate} of the motorboat's "
                 r"position after $%d$ h." % (_toado(x0, y0), _toado(vx, vy), t))
        giai = (r"After $%d$ h, the displacement is $%d\overrightarrow{v} = %s$."
                % (t, t, _toado(t * vx, t * vy)) +
                "\\\\\n"
                r"New x-coordinate of the position: $%d + %d\cdot\left(%d\right) = %d$."
                % (x0, t, vx, x1))
        nhieu = _ba_nhieu4(x1, [_ml(4, x0 + vx), _ml(5, t * vx), _ml(80, x0 - t * vx), _ml(3, y0 + t * vy)],
                           buoc=lambda k: x1 + 2 * k)
        cau += MC_SA_answer_const(debai, x1, nhieu, giai, 0, 0, 2)
    return cau


def L10_C4_B10_VD056_SA_A_01(socau):
    """Diện tích tam giác bằng toạ độ - trả lời ngắn, đáp số nguyên.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        xa, ya = random.randint(-4, 4), random.randint(-4, 4)
        u1, u2 = random.randint(-5, 5), random.randint(-5, 5)
        v1, v2 = random.randint(-5, 5), random.randint(-5, 5)
        d = u1 * v2 - u2 * v1
        if d == 0 or abs(d) % 2 != 0:
            continue
        w = (xa, ya, u1, u2, v1, v2)
        if w not in gt:
            gt.append(w)

    cau = ""
    for xa, ya, u1, u2, v1, v2 in gt:
        xb, yb = xa + u1, ya + u2
        xc, yc = xa + v1, ya + v2
        d = u1 * v2 - u2 * v1
        S = abs(d) // 2
        debai = (r"In the coordinate plane $Oxy$, given triangle $ABC$ with "
                 r"$A%s$, $B%s$, $C%s$. Calculate the area of triangle $ABC$."
                 % (_toado(xa, ya), _toado(xb, yb), _toado(xc, yc)))
        giai = (r"$%s = %s$; $%s = %s$."
                % (_vt("A", "B"), _toado(u1, u2),
                   _vt("A", "C"), _toado(v1, v2)) +
                "\\\\\n"
                r"$S = \dfrac{1}{2}\left|x_1y_2 - x_2y_1\right| = "
                r"\dfrac{1}{2}\left|\left(%d\right)\left(%d\right) - "
                r"\left(%d\right)\left(%d\right)\right| = "
                r"\dfrac{1}{2}\cdot %d = %d$."
                % (u1, v2, v1, u2, abs(d), S))
        nhieu = _ba_nhieu4(S, [_ml(1, abs(d)), S + 1, 2 * S + 1,
                               _ml(1, abs(u1 * v1 + u2 * v2))],
                           buoc=lambda t: S + 3 * t)
        cau += MC_SA_answer_const(debai, S, nhieu, giai, 0, 0, 2)
    return cau


def L10_C4_B11_VD060_SA_A_01(socau):
    """Tổng hợp lực - trả lời ngắn, độ lớn lực thứ ba ra số nguyên.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    gt = []
    while len(gt) < socau:
        i = random.randrange(len(CAP_LUC_60))
        if i not in gt:
            gt.append(i)
        if len(gt) >= len(CAP_LUC_60):
            break

    cau = ""
    for i in gt:
        p, q, k = CAP_LUC_60[i]
        debai = (r"Particle $A$ is acted on by three forces "
                 r"$\overrightarrow{F_1}$, $\overrightarrow{F_2}$, "
                 r"$\overrightarrow{F_3}$ and is in equilibrium. Given "
                 r"$\left|\overrightarrow{F_1}\right| = %d\ \text{N}$, "
                 r"$\left|\overrightarrow{F_2}\right| = %d\ \text{N}$, and the angle "
                 r"between $\overrightarrow{F_1}$ and $\overrightarrow{F_2}$ "
                 r"equals $60^{\circ}$. Find $\left|\overrightarrow{F_3}\right|$ "
                 r"(unit: N)." % (p, q))
        giai = (r"Since the particle is in equilibrium, $\overrightarrow{F_3} = "
                r"-\left(\overrightarrow{F_1} + \overrightarrow{F_2}\right)$, "
                r"hence $\left|\overrightarrow{F_3}\right| = "
                r"\left|\overrightarrow{F_1} + \overrightarrow{F_2}\right|$."
                "\\\\\n"
                r"$\left|\overrightarrow{F_1} + \overrightarrow{F_2}\right|^2 "
                r"= %d^2 + %d^2 + 2\cdot %d\cdot %d\cdot\cos 60^{\circ} = %d$."
                % (p, q, p, q, p * p + q * q + p * q) +
                "\\\\\n"
                r"Hence $\left|\overrightarrow{F_3}\right| = \sqrt{%d} = %d$."
                % (k * k, k))
        nhieu = _ba_nhieu4(k, [_ml(1, p + q), _ml(1, abs(p - q)), _ml(5, k * k), k + 2],
                           buoc=lambda t: k + 3 * t)
        cau += MC_SA_answer_const(debai, k, nhieu, giai, 0, 0, 2)
    return cau


def L10_C4_B11_VD061_SA_A_01(socau):
    r"""Phân tích vectơ - trả lời ngắn, hỏi MỘT số nguyên.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.

    Hỏi mẫu số $n$ trong $\overrightarrow{AM} =
    \dfrac{1}{n}\left(\overrightarrow{AB} + \overrightarrow{AC}\right)$
    để đáp số là số nguyên.
    """
    BO = [("the midpoint of side $BC$", "M", 2,
           r"Since $M$ is the midpoint of $BC$, $\overrightarrow{AM} = "
           r"\dfrac{1}{2}\left(\overrightarrow{AB} + "
           r"\overrightarrow{AC}\right)$."),
          ("the centroid of triangle $ABC$", "G", 3,
           r"Since $G$ is the centroid, $\overrightarrow{AG} = "
           r"\dfrac{2}{3}\overrightarrow{AI}$ where $I$ is the midpoint of "
           r"$BC$; and $\overrightarrow{AI} = "
           r"\dfrac{1}{2}\left(\overrightarrow{AB} + "
           r"\overrightarrow{AC}\right)$, so $\overrightarrow{AG} = "
           r"\dfrac{1}{3}\left(\overrightarrow{AB} + "
           r"\overrightarrow{AC}\right)$.")]
    gt = []
    while len(gt) < socau:
        i = random.randrange(len(BO))
        if i not in gt:
            gt.append(i)
        if len(gt) >= len(BO):
            break

    cau = ""
    for i in gt:
        mo_ta, ten, kq, ly_do = BO[i]
        debai = (r"In triangle $ABC$, point $%s$ is %s. It is given that "
                 r"$\overrightarrow{A%s} = \dfrac{1}{n}\left("
                 r"\overrightarrow{AB} + \overrightarrow{AC}\right)$. "
                 r"Find the positive integer $n$." % (ten, mo_ta, ten))
        giai = ly_do + "\\\\\n" + r"Therefore $n = %d$." % kq
        nhieu = _ba_nhieu4(kq, [1, 4, 6, 2 if kq != 2 else 5],
                           buoc=lambda t: kq + 3 * t)
        cau += MC_SA_answer_const(debai, kq, nhieu, giai, 0, 0, 2)
    return cau


def L10_C4_B10_VD055_TL_A_01(socau, dong=1):
    """Tự luận: vị trí của vật trên mặt phẳng toạ độ.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.

    Vectơ vận tốc lấy từ bộ ba Pytago nên tốc độ và quãng đường ra SỐ
    NGUYÊN, học sinh không phải làm tròn giữa chừng.
    """
    gt = []
    while len(gt) < socau:
        p, q, r = random.choice(BO_BA_PYTAGO4[:5])
        sx, sy = random.choice([1, -1]), random.choice([1, -1])
        x0, y0 = random.randint(-6, 6), random.randint(-6, 6)
        t = random.randint(2, 4)
        w = (x0, y0, sx * p, sy * q, r, t)
        if w not in gt:
            gt.append(w)

    cauTN = ""
    for x0, y0, vx, vy, r, t in gt:
        x1, y1 = x0 + t * vx, y0 + t * vy

        debai = (r"In the coordinate plane $Oxy$ (the unit on each axis is "
                 r"one kilometer), a motorboat starts from position $A%s$ and moves "
                 r"in uniform straight-line motion with velocity vector $\overrightarrow{v} = %s$ "
                 r"(unit: km/h)." % (_toado(x0, y0), _toado(vx, vy)))

        hoi_a = r"Find the speed of the motorboat."
        giai_a = (r"Speed is the magnitude of the velocity vector:"
                  "\\\\\n"
                  r"$\left|\overrightarrow{v}\right| = "
                  r"\sqrt{\left(%d\right)^2 + \left(%d\right)^2} = "
                  r"\sqrt{%d} = %d$ (km/h)."
                  % (vx, vy, vx * vx + vy * vy, r))

        hoi_b = r"Find the coordinates of the position $B$ of the boat after $%d$ hours." % t
        giai_b = (r"For uniform straight-line motion, the displacement after $%d$ hours is "
                  r"$%s = %d\overrightarrow{v} = %s$."
                  % (t, _vt("A", "B"), t, _toado(t * vx, t * vy)) +
                  "\\\\\n"
                  r"The coordinates of $B$ equal the coordinates of $A$ plus the "
                  r"displacement:"
                  "\\\\\n"
                  r"$B\left(%d + %d;\ %d + %d\right) = B%s$."
                  % (x0, t * vx, y0, t * vy, _toado(x1, y1)))

        hoi_c = r"Calculate the distance the motorboat travels after $%d$ hours." % t
        giai_c = (r"The boat moves in a straight line at constant speed, so distance equals speed times "
                  r"time:"
                  "\\\\\n"
                  r"$s = %d \cdot %d = %d$ (km)." % (r, t, r * t) +
                  "\\\\\n"
                  r"Check using the length $AB$: "
                  r"$AB = \sqrt{\left(%d\right)^2 + \left(%d\right)^2} = %d$ "
                  r"(km), which matches the result above."
                  % (t * vx, t * vy, r * t))

        ds_abcd = [(hoi_a, r"%d\ \text{km/h}" % r, giai_a),
                   (hoi_b, r"B\left(%d;\ %d\right)" % (x1, y1), giai_b),
                   (hoi_c, r"%d\ \text{km}" % (r * t), giai_c)]
        cauTN += TL_answer_text(debai, ds_abcd, 0, 0, dong)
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


def _lk(khoa, x):
    """Gan ma loi neu co (khoa rong/None -> giu nguyen). CLAUDE THEM 02/12/2026 - co Lan duyet lai."""
    return loi(khoa, x) if khoa else x


def _bo_cham_giu_loi(x):
    """_bo_cham_cuoi nhung giu ma loi cua phuong an nhieu (CLAUDE THEM 02/12/2026)."""
    kq = _bo_cham_cuoi(x)
    k = getattr(x, "khoa", None)
    return loi(k, kq) if k else kq


def _MC_khong_cham(debai, dung, nhieu, *con_lai):
    """Nhu MC_SA_answer_text nhung bo dau "." cuoi cua 4 phuong an (giu ma loi cua phuong an nhieu)."""
    return MC_SA_answer_text(debai, _bo_cham_cuoi(dung),
                             [_bo_cham_giu_loi(x) for x in nhieu], *con_lai)


# =====================================================================
# BÀI 7 - BỔ SUNG TỪ TÀI LIỆU CĐ DẠY THÊM TOÁN 10 "KHÁI NIỆM VECTƠ" (file docx cô Lan gửi 01/10/2026)
# CLAUDE THEM 01/10/2026 - co Lan duyet lai. Chỉ ba đơn vị NB037, NB038, TH039 (YCCĐ của Bộ):
# không dùng tổng, hiệu, tích với số, vectơ đối (Bài 8). Mọi quan hệ cùng phương, cùng hướng, bằng nhau,
# mọi số đếm đều do Python tính từ toạ độ của hình; hình là TikZ thuần (hiện cả trên web).
# Kho hình lấy xoay vòng: hình đã ra thì chỉ ra lại khi đã dùng hết kho.
# =====================================================================
import sys as _sys4
import types as _types4
from sympy import sqrt as _sq4, nsimplify as _ns4, latex as _lx4, Symbol as _Sym4, Rational as _R4

_C4_XV = _sys4.modules.setdefault("_ngan_hang_xoay_vong", _types4.ModuleType("_ngan_hang_xoay_vong"))
if not hasattr(_C4_XV, "da_dung"):
    _C4_XV.da_dung = {}


def _c4_uu_tien(ten, ung):
    """Thứ tự lấy các phần tử của kho 'ten' (danh sách khoá): CHƯA dùng trước, đã dùng sau; hết thì vòng mới."""
    da = _C4_XV.da_dung.setdefault(ten, set())
    if all(k in da for k in ung):
        da.difference_update(ung)
    chua = [k for k in ung if k not in da]
    roi = [k for k in ung if k in da]
    random.shuffle(chua)
    random.shuffle(roi)
    return chua + roi


def _c4_danh_dau(ten, ds):
    _C4_XV.da_dung.setdefault(ten, set()).update(ds)


# ---------------------------------------------------------------------
# KHO HÌNH: toạ độ vẽ (dùng luôn để xét phương, hướng, bằng nhau), đoạn cần vẽ, lời mô tả
# ---------------------------------------------------------------------
_C4_TU_GIAC_TEN = [("ABCD", "O"), ("MNPQ", "O"), ("ABCD", "I"), ("EFGH", "O")]


def _c4_hinh(kieu):
    """Một hình của kho. Trả về dict: P (tên -> (x, y)), canh (đoạn vẽ), mo (lời mô tả), kieu, tam (điểm giữa hình)."""
    if kieu in ("hbh", "hcn", "thoi", "vuong"):
        ten, o = random.choice(_C4_TU_GIAC_TEN)
        A, B, C, D = ten
        toa = {"hbh": [(0, 0), (4, 0), (5.2, 2.4), (1.2, 2.4)],
               "hcn": [(0, 0), (4.4, 0), (4.4, 2.4), (0, 2.4)],
               "thoi": [(0, 1.5), (2.4, 0), (4.8, 1.5), (2.4, 3)],
               "vuong": [(0, 0), (3, 0), (3, 3), (0, 3)]}[kieu]
        P = dict(zip(ten, toa))
        P[o] = ((toa[0][0] + toa[2][0]) / 2, (toa[0][1] + toa[2][1]) / 2)
        ten_hinh = {"hbh": "parallelogram", "hcn": "rectangle", "thoi": "rhombus", "vuong": "square"}[kieu]
        return dict(kieu=kieu, P=P, canh=[(A, B), (B, C), (C, D), (D, A), (A, C), (B, D)], tam=o,
                    mo=r"Given %s $%s$ whose two diagonals intersect at $%s$ (see figure)." % (ten_hinh, ten, o),
                    da_giac=list(ten))
    if kieu == "luc_giac":
        ten = "ABCDEF"
        P = {ten[i]: (2 * math.cos(math.pi / 3 * i), 2 * math.sin(math.pi / 3 * i)) for i in range(6)}
        P["O"] = (0.0, 0.0)
        canh = [(ten[i], ten[(i + 1) % 6]) for i in range(6)] + [("A", "D"), ("B", "E"), ("C", "F")]
        return dict(kieu=kieu, P=P, canh=canh, tam="O", da_giac=list(ten),
                    mo=r"Given a regular hexagon $ABCDEF$ with center $O$ (see the figure).")
    if kieu == "tg_trung_diem":
        A, B, C = "ABC"
        M, N, Q = random.choice([("M", "N", "P"), ("D", "E", "F"), ("I", "J", "K")])
        P = {A: (1.4, 3.0), B: (0.0, 0.0), C: (4.8, 0.0)}
        tb = lambda X, Y: ((P[X][0] + P[Y][0]) / 2, (P[X][1] + P[Y][1]) / 2)
        P[M], P[N], P[Q] = tb(B, C), tb(C, A), tb(A, B)
        return dict(kieu=kieu, P=P, canh=[(A, B), (B, C), (C, A), (M, N), (N, Q), (Q, M)], tam=None, da_giac=[A, B, C],
                    mo=r"Given triangle $ABC$ where $%s$, $%s$, $%s$ are the midpoints of sides $BC$, $CA$, $AB$, respectively "
                       r"(see the figure)." % (M, N, Q))
    if kieu == "thang":
        ten = random.choice(["ABCD", "MNPQ"])
        A, B, C, D = ten
        E = "I" if ten == "ABCD" else "E"
        P = {A: (1.0, 2.2), B: (3.2, 2.2), C: (4.4, 0.0), D: (0.0, 0.0), E: (2.2, 0.0)}
        return dict(kieu=kieu, P=P, canh=[(A, B), (B, C), (C, D), (D, A), (A, E), (B, E)], tam=None, da_giac=[A, B, C, D],
                    mo=r"Given trapezoid $%s$ with two bases $%s$, $%s$ where $%s = 2%s$; " r"$%s$ is the midpoint of $%s$ (see figure)."
                       % (ten, A + B, D + C, D + C, A + B, E, D + C))
    raise ValueError(kieu)


_C4_KIEU_HINH = ["hbh", "hcn", "thoi", "vuong", "luc_giac", "tg_trung_diem", "thang"]


def _c4_chon_hinh(ten_kho, cho_phep=None):
    """Chọn một kiểu hình theo xoay vòng (chung cho cả Bài 7 nên trong một đề ít lặp hình)."""
    ung = [k for k in _C4_KIEU_HINH if cho_phep is None or k in cho_phep]
    k = _c4_uu_tien("c4_b7_hinh", ung)[0]
    _c4_danh_dau("c4_b7_hinh", [k])
    return _c4_hinh(k)


def _c4_tikz(H, ve_vt=None):
    """TikZ của hình H; nhãn đặt ra phía ngoài (theo hướng từ trọng tâm hình tới điểm)."""
    P = H["P"]
    cx = sum(x for x, _ in P.values()) / len(P)
    cy = sum(y for _, y in P.values()) / len(P)
    out = ["\\begin{tikzpicture}[>=stealth,x=1cm,y=1cm,thick,scale=0.85]"]
    for t, (x, y) in P.items():
        out.append("\\coordinate (%s) at (%s,%s);" % (t, _toa(x), _toa(y)))
    out.append("\\draw " + " ".join("(%s) -- (%s)" % c for c in H["canh"]) + ";")
    for t, (x, y) in P.items():
        dx, dy = x - cx, y - cy
        if abs(dx) < 1e-6 and abs(dy) < 1e-6 or t == H.get("tam"):
            neo = "below"
        else:
            g = math.degrees(math.atan2(dy, dx)) % 360
            neo = ["right", "above right", "above", "above left", "left", "below left", "below", "below right"][
                int(((g + 22.5) % 360) // 45)]
        out.append("\\fill[black] (%s) circle[radius=1.4pt] node[%s]{\\footnotesize $%s$};" % (t, neo, t))
    out.append("\\end{tikzpicture}")
    return "\n".join(out)


def _c4_v(H, X, Y):
    return (H["P"][Y][0] - H["P"][X][0], H["P"][Y][1] - H["P"][X][1])


def _c4_cp(u, v):
    return abs(u[0] * v[1] - u[1] * v[0]) < 1e-7


def _c4_ch(u, v):
    return _c4_cp(u, v) and u[0] * v[0] + u[1] * v[1] > 0


def _c4_bang(u, v):
    return abs(u[0] - v[0]) < 1e-7 and abs(u[1] - v[1]) < 1e-7


def _c4_tat_ca_vt(H):
    ds = list(H["P"])
    return [(X, Y) for X in ds for Y in ds if X != Y]


def _c4_loc(H, v, quan_he):
    """Các vectơ (điểm đầu, cuối thuộc hình, khác v) có quan hệ quan_he với v."""
    vv = _c4_v(H, *v)
    f = {"cung_phuong": _c4_cp, "cung_huong": _c4_ch, "nguoc_huong": lambda a, b: _c4_cp(a, b) and not _c4_ch(a, b),
         "bang": _c4_bang,
         "doi": lambda a, b: _c4_bang(a, (-b[0], -b[1]))}[quan_he]   # "doi": vectơ đối - CLAUDE THEM 22/11/2026
    return [w for w in _c4_tat_ca_vt(H) if w != v and f(_c4_v(H, *w), vv)]


def _c4_ds_vt(ds):
    return ", ".join("$%s$" % _vt(*w) for w in ds)


_C4_TEN_QH = {"cung_phuong": "collinear", "cung_huong": "same direction", "nguoc_huong": "opposite direction", "bang": "equal to"}


def _c4_ly_qh(H, v, qh, ds):
    """Lời giải liệt kê."""
    vv = _vt(*v)
    if qh == "bang":
        dau = r"Vectors equal to $%s$ must have the same direction and the same length as $%s$" % (vv, vv)
    elif qh == "cung_phuong":
        dau = (r"The vectors collinear with $%s$ have lines of action parallel or identical to the line $%s$"
               % (vv, v[0] + v[1]))
    else:
        dau = (r"Vectors in the %s relative to $%s$ must be collinear with $%s$ (their line of support is parallel to or coincides with $%s$) and point to %s side"
               % (_C4_TEN_QH[qh], vv, vv, v[0] + v[1], "the same" if qh == "cung_huong" else "the opposite"))
    return dau + r": %s. The number of vectors is $%d$." % (_c4_ds_vt(ds) if ds else "does not include", len(ds))


def _c4_chon_vt(H, qh, lo=1, hi=12):
    """Chọn vectơ v (cạnh, đường chéo, nửa đường chéo) sao cho số vectơ có quan hệ qh nằm trong [lo; hi]."""
    ung = [c for c in H["canh"]] + [(c[1], c[0]) for c in H["canh"]]
    if H.get("tam"):
        ung += [(X, H["tam"]) for X in H["da_giac"]] + [(H["tam"], X) for X in H["da_giac"]]
    random.shuffle(ung)
    for v in ung:
        if lo <= len(_c4_loc(H, v, qh)) <= hi:
            return v
    return None


def _c4_nhieu_so(dap, ung):
    ra = []
    for x in list(ung) + [dap + 1, dap - 1, dap + 2, dap - 2, dap + 3, 2 * dap]:
        if isinstance(x, int) and x >= 0 and x != dap and x not in ra:
            ra.append(x)
    return ra[:3]


def _c4_nhieu_so_k(dap, ung, dinh_dang="$%d$"):
    """Nhu _c4_nhieu_so nhung ung co the chua cap (so, ma loi); tra ve cac chuoi (kem ma loi neu co).
    CLAUDE THEM 02/12/2026 - co Lan duyet lai."""
    kq = {}
    for x in list(ung) + [dap + 1, dap - 1, dap + 2, dap - 2, dap + 3, 2 * dap]:
        v, k = x if isinstance(x, tuple) else (x, None)
        if isinstance(v, int) and v >= 0 and v != dap:
            t = dinh_dang % v
            if t not in kq or (k and not getattr(kq[t], "khoa", None)):
                kq[t] = _lk(k, t)
    return list(kq.values())[:3]


# ---------------------------------------------------------------------
# NB037_MC_A_02: khẳng định đúng (sai) về cùng phương, cùng hướng, ngược hướng trong hình
# ---------------------------------------------------------------------
def _c4_pb_huong(H):
    """Các phát biểu ``u và w <quan hệ>'' kèm chân trị, u, w có điểm mút thuộc hình."""
    vts = [c for c in H["canh"]] + [(c[1], c[0]) for c in H["canh"]]
    if H.get("tam"):
        vts += [(X, H["tam"]) for X in H["da_giac"]]
    ra = []
    for u in vts:
        for w in vts:
            if u == w or set(u) == set(w):
                continue
            a, b = _c4_v(H, *u), _c4_v(H, *w)
            cp, ch = _c4_cp(a, b), _c4_ch(a, b)
            for qh, gt in (("same direction", ch), ("opposite direction", cp and not ch), ("collinear", cp),
                           ("not collinear", not cp)):
                ra.append((r"$%s$ and $%s$: %s" % (_vt(*u), _vt(*w), qh), gt, u, w, cp, ch))
    return ra


def L10_C4_B7_NB037_MC_A_02(socau, dang=1):
    r"""Cách hỏi khác của NB037_MC_A_01 với KHO HÌNH xoay vòng (hình bình hành, hình chữ nhật, hình thoi, hình vuông
    có tâm; lục giác đều có tâm; tam giác có ba trung điểm; hình thang có trung điểm đáy lớn): chọn khẳng định đúng
    (hoặc sai) về hai vectơ cùng phương, cùng hướng, ngược hướng. Chân trị do Python tính từ toạ độ.

    CLAUDE THEM 01/10/2026 - theo phan dang 2, MC 4, 6, 8, 9 tai lieu CĐ day them "Khai niem vecto". Co Lan duyet lai.
    """
    cau = ""
    for _ in range(socau):
        H = _c4_chon_hinh("nb037_a")
        pb = _c4_pb_huong(H)
        hoi_dung = random.random() < 0.6
        # ưu tiên các cặp cùng phương (dễ nhầm hướng)
        dung = [p for p in pb if p[1] == hoi_dung and (p[4] or random.random() < 0.3)]
        sai = [p for p in pb if p[1] != hoi_dung and p[4]]
        random.shuffle(dung)
        random.shuffle(sai)
        chon = [dung[0]]
        sai2 = [p for p in pb if p[1] != hoi_dung and not p[4]]
        random.shuffle(sai2)
        for p in sai + sai2:
            khoa = lambda q: frozenset([q[2], q[3]])
            if all(khoa(p) != khoa(q) for q in chon) and len(chon) < 4:
                chon.append(p)
        ly = []
        for p in chon:
            u, w = p[2], p[3]
            mo_ta = ("same direction" if p[5] else "opposite direction") if p[4] else "not collinear (the support lines intersect)"
            ly.append(r"$%s$ and $%s$: %s, so the statement ``%s'' is %s." % (_vt(*u), _vt(*w), mo_ta, p[0], "true" if p[1] else "false"))
        debai = H["mo"] + r" Which of the following statements is %s?" % (r"\textbf{true}" if hoi_dung else r"\textbf{false}")
        giai = (r"Two vectors are collinear when their support lines are parallel or coincide; collinear vectors have the same direction "
                r"or opposite direction.\\ " + r"\\ ".join(ly))
        cau += MC_SA_answer_text(debai, chon[0][0], [p[0] for p in chon[1:4]], giai, _c4_tikz(H), 0, dang)
    return cau


# ---------------------------------------------------------------------
# NB037_MC_B / SA_A: đếm số vectơ khác vectơ-không tạo từ n điểm
# ---------------------------------------------------------------------
def _c4_dem_diem():
    """(đề, đáp số, lời giải, nhiễu): n điểm phân biệt -> n(n - 1) vectơ; có điểm đầu cố định -> n - 1."""
    kieu = random.randint(0, 2)
    if kieu == 0:
        k = random.choice([3, 4, 5, 6])
        ten = {3: "triangle $ABC$", 4: "quadrilateral $ABCD$", 5: "pentagon $ABCDE$", 6: "hexagon $ABCDEF$"}[k]
        dinh = "ABCDEF"[:k]
        de = (r"Given %s. How many nonzero vectors have their initial and " r"terminal points at the vertices of such %s?"
              % (ten, "triangles" if k == 3 else "quadrilaterals" if k == 4 else "pentagon" if k == 5 else "hexagon"))
        dap = k * (k - 1)
        ly = (r"Each nonzero vector is determined by an ordered pair of different initial and terminal points. There are "
              r"$%d$ choices for the initial point and $%d$ choices for the terminal point, so there are $%d \cdot %d = %d$ vectors" % (k, k - 1, k, k - 1, dap))
        if k <= 4:
            ly += ": " + _c4_ds_vt([(X, Y) for X in dinh for Y in dinh if X != Y])
        return de, dap, ly + ".", [_ml(5, k * (k - 1) // 2), _ml(5, k), _ml(5, k * k), _ml(5, 2 * k)]
    if kieu == 1:
        k = random.choice([4, 5, 6, 7])
        ten = ", ".join("$%s$" % c for c in "ABCDEFG"[:k])
        X = random.choice("ABCDEFG"[:k])
        dau = random.random() < 0.5
        de = (r"Given $%d$ distinct points %s. How many nonzero vectors have %s $%s$ and have their %s point among the "
              r"given points?" % (k, ten, "initial point" if dau else "terminal point", X, "terminal" if dau else "initial"))
        dap = k - 1
        khac = [c for c in "ABCDEFG"[:k] if c != X]
        ly = (r"The %s point must differ from $%s$ (the vector must be nonzero), " r"so there are $%d$ vectors: %s."
              % ("terminal" if dau else "initial", X, dap, _c4_ds_vt([(X, Y) if dau else (Y, X) for Y in khac])))
        return de, dap, ly, [_ml(5, k), _ml(5, 2 * (k - 1)), _ml(5, k * (k - 1))]
    k = random.choice([3, 4, 5])
    de = (r"Given $%d$ distinct points, no three of which are collinear. How many nonzero vectors have "
          r"their initial point and terminal point among the given points?" % k)
    dap = k * (k - 1)
    ly = (r"Each pair of distinct points $X$, $Y$ gives exactly two vectors $\overrightarrow{XY}$ and $\overrightarrow{YX}$. There are $%d$ "
          r"pairs of points, so there are $2 \cdot %d = %d$ vectors." % (k * (k - 1) // 2, k * (k - 1) // 2, dap))
    return de, dap, ly, [_ml(5, k * (k - 1) // 2), _ml(5, k * k), _ml(5, 2 * k)]


def L10_C4_B7_NB037_MC_B_01(socau, dang=1):
    r"""Đếm số vectơ khác vectơ-không có điểm đầu, điểm cuối thuộc $n$ điểm cho trước (các đỉnh của đa giác, $n$ điểm
    không có ba điểm thẳng hàng; hoặc cố định điểm đầu / điểm cuối). Lời giải liệt kê khi $n \le 4$.

    CLAUDE THEM 01/10/2026 - theo phan dang 1, MC 12, 14, 15, TL 4 tai lieu CĐ day them "Khai niem vecto". Co Lan duyet lai.
    """
    cau = ""
    for _ in range(socau):
        de, dap, ly, ung = _c4_dem_diem()
        cau += MC_SA_answer_text(de, "$%d$" % dap, ["$%d$" % x for x in _c4_nhieu_so(dap, ung)], ly, 0, 0, dang)
    return cau


def L10_C4_B7_NB037_SA_A_01(socau, dang=2):
    r"""Trả lời ngắn - bản trả lời ngắn của NB037_MC_A (cùng kiểu, cùng Dang): cho hình, xét bốn cặp vectơ có điểm
    mút thuộc hình, hỏi có bao nhiêu cặp cùng hướng (hoặc ngược hướng). Quan hệ do Python tính từ toạ độ.

    CLAUDE THEM 14/10/2026 theo quy uoc cua co Lan (MC_x va SA_x cung kieu, cung chu cai). Co Lan duyet.
    """
    cau = ""
    for _ in range(socau):
        H = _c4_chon_hinh("nb037_a")
        pb = _c4_pb_huong(H)
        cap = {}  # khoá = tập hai vectơ -> (u, w, cùng phương, cùng hướng)
        for p in pb:
            cap.setdefault(frozenset([p[2], p[3]]), (p[2], p[3], p[4], p[5]))
        ds = list(cap.values())
        hoi = random.choice(["same direction", "opposite direction"])
        kt = (lambda c: c[3]) if hoi == "same direction" else (lambda c: c[2] and not c[3])
        cp = [c for c in ds if c[2]]
        kcp = [c for c in ds if not c[2]]
        for _lan in range(200):
            # ba cặp cùng phương (dễ nhầm hướng) và một cặp không cùng phương; đáp số từ 1 đến 3
            chon = random.sample(cp, 3) + random.sample(kcp, 1)
            random.shuffle(chon)
            if 1 <= sum(1 for c in chon if kt(c)) <= 3:
                break
        dap = sum(1 for c in chon if kt(c))
        dong = r"\\ ".join(r"%d) $%s$ and $%s$" % (i + 1, _vt(*c[0]), _vt(*c[1])) for i, c in enumerate(chon))
        de = H["mo"] + r" Consider four pairs of vectors: \\ " + dong + r"\\ How many pairs of vectors have the %s?" % hoi
        ly = []
        for i, c in enumerate(chon):
            mo_ta = ("same direction" if c[3] else "opposite direction") if c[2] else "not collinear (the support lines intersect)"
            ly.append(r"Pair %d: $%s$ and $%s$: %s." % (i + 1, _vt(*c[0]), _vt(*c[1]), mo_ta))
        ly = r"\\ ".join(ly) + r"\\ So there are $%d$ pairs of vectors with the %s." % (dap, hoi)
        ung = [4 - dap, dap + 1, dap - 1, 3, 2]
        cau += MC_SA_answer_const(de, str(dap), [str(x) for x in _c4_nhieu_so(dap, ung)], ly, _c4_tikz(H), 0, dang)
    return cau


def L10_C4_B7_NB037_SA_B_01(socau, dang=2):
    r"""Trả lời ngắn - bản trả lời ngắn của NB037_MC_B (cùng Dang).

    CLAUDE THEM 01/10/2026. DOI ID 14/10/2026: NB037_SA_A -> NB037_SA_B (cung dang voi MC_B, cung chu cai); co Lan duyet.
    """
    cau = ""
    for _ in range(socau):
        de, dap, ly, ung = _c4_dem_diem()
        cau += MC_SA_answer_const(de, str(dap), [str(x) for x in _c4_nhieu_so(dap, ung)], ly, 0, 0, dang)
    return cau


# ---------------------------------------------------------------------
# NB037_MC_C / SA_B: đếm vectơ cùng phương, cùng hướng, ngược hướng với một vectơ trong hình
# ---------------------------------------------------------------------
def _c4_cau_dem(qh_ds, ten_kho):
    for _ in range(50):
        H = _c4_chon_hinh(ten_kho)
        qh = random.choice(qh_ds)
        v = _c4_chon_vt(H, qh, 1, 12)
        if v:
            break
    ds = _c4_loc(H, v, qh)
    ten_diem = ", ".join("$%s$" % t for t in H["P"])
    de = (H["mo"] + r" How many vectors other than vector $%s$ are %s $%s$ and have " r"their initial and terminal points among the points %s?"
          % (_vt(*v), "equal to vector" if qh == "bang" else _C4_TEN_QH[qh] + " with", _vt(*v), ten_diem))
    ly = _c4_ly_qh(H, v, qh, ds)
    khac = [len(_c4_loc(H, v, q)) for q in ("cung_phuong", "cung_huong", "nguoc_huong", "bang") if q != qh]
    if qh_ds == ["bang"]:      # NB038 (02/12/2026): 05 = dem theo quan he khac, 06 = dem ca vecto da cho
        return H, de, len(ds), ly, [(x, 5) for x in khac] + [(len(ds) + 1, 6)]
    return H, de, len(ds), ly, khac + [len(ds) + 1]


def L10_C4_B7_NB037_MC_C_01(socau, dang=1):
    r"""Đếm số vectơ (điểm đầu, điểm cuối thuộc các điểm của hình, khác vectơ đã cho) cùng phương, cùng hướng hoặc
    ngược hướng với một vectơ cho trước; kho hình xoay vòng; lời giải liệt kê các vectơ.

    CLAUDE THEM 01/10/2026 - theo phan dang 2, MC 20, 21, 27, TF 1, 6, 7 tai lieu CĐ day them "Khai niem vecto"
    (tai lieu khi tinh ca vecto da cho, khi khong - o day luon ghi ro "khac vecto da cho"). Co Lan duyet lai.
    """
    cau = ""
    for _ in range(socau):
        H, de, dap, ly, ung = _c4_cau_dem(["cung_phuong", "cung_huong", "nguoc_huong"], "nb037_c")
        cau += MC_SA_answer_text(de, "$%d$" % dap, ["$%d$" % x for x in _c4_nhieu_so(dap, ung)], ly, _c4_tikz(H), 0, dang)
    return cau


def L10_C4_B7_NB037_SA_C_01(socau, dang=2):
    r"""Trả lời ngắn - bản trả lời ngắn của NB037_MC_C (cùng Dang).

    CLAUDE THEM 01/10/2026. DOI ID 14/10/2026: NB037_SA_B -> NB037_SA_C (cung dang voi MC_C, cung chu cai); co Lan duyet.
    """
    cau = ""
    for _ in range(socau):
        H, de, dap, ly, ung = _c4_cau_dem(["cung_phuong", "cung_huong", "nguoc_huong"], "nb037_c")
        cau += MC_SA_answer_const(de, str(dap), [str(x) for x in _c4_nhieu_so(dap, ung)], ly, _c4_tikz(H), 0, dang)
    return cau


# ---------------------------------------------------------------------
# NB037_MC_D: khẳng định đúng / sai về khái niệm vectơ, cùng phương, cùng hướng (kho xoay vòng)
# ---------------------------------------------------------------------
_C4_KN_NB037 = [  # (phát biểu, đúng?, lí do)
    (r"A vector is a directed line segment", True, "that is the definition of a vector"),
    (r"Vector $\overrightarrow{AB}$ has initial point $A$ and terminal point $B$", True, "it follows from the vector notation"),
    (r"The magnitude of vector $\overrightarrow{AB}$ equals the length of segment $AB$", True, "it follows from the definition of vector length"),
    (r"The vectors $\overrightarrow{AB}$ and $\overrightarrow{BA}$ have the same length", True, "both are equal to $AB$"),
    (r"The support line of vector $\overrightarrow{AB}$ is line $AB$", True, "the supporting line is the line passing through the initial point " "and the terminal point"),
    (r"Two collinear vectors have the same direction or opposite directions", True, "this is a remark in the textbook"),
    (r"If two vectors have the same direction, then they are collinear", True, "same direction is only considered for two collinear vectors"),
    (r"The vectors $\overrightarrow{AB}$ and $\overrightarrow{BA}$ have opposite directions", True, "two vectors with the same line of action pointing in opposite directions"),
    (r"Three distinct points $A$, $B$, $C$ are collinear if and only if " r"$\overrightarrow{AB}$ and $\overrightarrow{AC}$ are collinear", True,
     "two vectors with a common initial point $A$ are collinear if and only if they have the same support line"),
    (r"If $\overrightarrow{a}$, $\overrightarrow{b}$ have the same direction as $\overrightarrow{c}$ (all different from $\overrightarrow{0}$), then "
     r"$\overrightarrow{a}$ has the same direction as $\overrightarrow{b}$", True, "the same-direction relation is transitive for nonzero vectors"),
    (r"Two collinear vectors have the same direction", False, "they can have opposite directions, for example $\\overrightarrow{AB}$ and $\\overrightarrow{BA}$"),
    (r"If two vectors have the same length, then they are collinear", False, "magnitude does not determine direction, for example two adjacent sides of a square"),
    (r"If two vectors are collinear, then they have the same supporting " r"line", False, "their support lines may only be parallel"),
    (r"The vectors $\overrightarrow{AB}$ and $\overrightarrow{BA}$ have the same direction", False, "they have the opposite direction"),
    (r"Two vectors in opposite direction are not collinear", False, "the opposite direction is only considered for two collinear " "vectors"),
    (r"The magnitude of vector $\overrightarrow{AB}$ differs from the magnitude of vector $\overrightarrow{BA}$", False, "both are equal to $AB$"),
    (r"A vector is a line segment", False, "a vector is a DIRECTED line segment (its initial point and " "terminal point must be specified)"),
    (r"Two vectors collinear with a third vector (different from $\overrightarrow{0}$) have the same direction", False,
     "they are only collinear and may have opposite direction"),
    (r"Three distinct points $A$, $B$, $C$ are collinear if and only if $\overrightarrow{AB}$ and $\overrightarrow{AC}$ have the same direction", False,
     "if $A$ lies between $B$ and $C$, then the two vectors have the " "opposite direction while the three points are still collinear"),
]


def _c4_mc_kho(kho, ten_kho, dang, debai_mo, giai_mo, khoa=None, ma98=False):
    """khoa: ham (phat bieu -> ma loi hoac None) cho nhieu la khang dinh SAI (cau hoi "dung");
    ma98: nhieu la khang dinh DUNG trong cau hoi "sai" -> ma chung 98 (doc de chua ki). CLAUDE THEM 02/12/2026."""
    cau = ""
    hoi = random.random() < 0.55
    idx = _c4_uu_tien(ten_kho, list(range(len(kho))))
    d = [i for i in idx if kho[i][1] == hoi][:1]
    s = [i for i in idx if kho[i][1] != hoi][:3]
    _c4_danh_dau(ten_kho, d + s)
    debai = debai_mo + r" Which of the following statements is %s?" % (r"\textbf{true}" if hoi else r"\textbf{false}")
    giai = giai_mo + r"\\ ".join(r"``%s'' is a %s statement because %s." % (kho[i][0], "true" if kho[i][1] else "false", kho[i][2])
                                 for i in d + s)
    nh = [_lk((khoa(kho[i][0]) if khoa else None) if hoi else (98 if ma98 else None), kho[i][0]) for i in s]
    return _MC_khong_cham(debai, kho[d[0]][0], nh, giai, 0, 0, dang)


def L10_C4_B7_NB037_MC_D_01(socau, dang=1):
    r"""Khẳng định đúng (sai) về khái niệm vectơ, giá, độ dài, cùng phương, cùng hướng, ngược hướng; kho 19 khẳng
    định lấy xoay vòng.

    CLAUDE THEM 01/10/2026 - theo MC 1, 2, 5, 11, TL 13 tai lieu CĐ day them "Khai niem vecto" (MC 1 tai lieu co hai
    phuong an dung). Co Lan duyet lai.
    """
    cau = ""
    for _ in range(socau):
        cau += _c4_mc_kho(_C4_KN_NB037, "c4_kn_nb037", dang, "", "")
    return cau


def L10_C4_B7_NB037_SA_D_01(socau, dang=2):
    r"""Trả lời ngắn - bản trả lời ngắn của NB037_MC_D (cùng kiểu, cùng Dang): cho bốn khẳng định về khái niệm vectơ,
    giá, độ dài, cùng phương, cùng hướng, ngược hướng (lấy từ kho 19 khẳng định của MC_D); hỏi có bao nhiêu khẳng
    định đúng. Kho lấy xoay vòng riêng.

    CLAUDE THEM 14/10/2026 theo quy uoc cua co Lan (MC_x va SA_x cung kieu, cung chu cai). Co Lan duyet.
    """
    cau = ""
    for _ in range(socau):
        ten = "c4_kn_nb037_sa"
        so_dung = random.choice([1, 2, 2, 3])
        idx = _c4_uu_tien(ten, list(range(len(_C4_KN_NB037))))
        d = [i for i in idx if _C4_KN_NB037[i][1]][:so_dung]
        sai = [i for i in idx if not _C4_KN_NB037[i][1]][:4 - so_dung]
        chon = d + sai
        _c4_danh_dau(ten, chon)
        random.shuffle(chon)
        dap = so_dung
        de = (r"Consider the following statements: \\ " + r"\\ ".join(r"%d) %s;" % (k + 1, _C4_KN_NB037[i][0]) for k, i in enumerate(chon))
              + r"\\ How many of these statements are true?")
        ly = r"\\ ".join(r"Statement %d is %s because %s." % (k + 1, "true" if _C4_KN_NB037[i][1] else "false", _C4_KN_NB037[i][2])
                           for k, i in enumerate(chon)) + r"\\ So there are $%d$ true statements." % dap
        ung = [4 - dap, dap + 1, dap - 1, 0, 4]
        cau += MC_SA_answer_const(de, str(dap), [str(x) for x in _c4_nhieu_so(dap, ung)], ly, 0, 0, dang)
    return cau


# ---------------------------------------------------------------------
# NB037_MC_E / SA_C: độ dài vectơ trong hình đơn giản
# ---------------------------------------------------------------------
def _c4_do_dai(so):
    """Một câu độ dài vectơ. so=True: số liệu bằng số (trả lời ngắn, làm tròn hàng phần mười); False: theo a.
    Trả về (mô tả, vectơ, độ dài sympy, lời giải, các độ dài nhiễu, hình H)."""
    a = random.choice([2, 3, 4, 5, 6, 8, 10]) if so else _Sym4("a", positive=True)
    kieu = random.choice(["hcn", "vuong", "thoi", "luc_giac", "tg_deu"] if not so else ["hcn", "vuong", "thoi", "luc_giac", "tg_deu"])
    if kieu == "hcn":
        p, q = random.choice([(3, 4), (6, 8), (5, 12), (8, 6), (4, 3), (12, 5), (8, 15), (9, 12)])
        if not so:
            p, q = random.choice([(1, 2), (2, 1), (1, 3), (3, 1)])
            p, q = p * a, q * a
            if random.random() < 0.5:
                p, q = a, a * _sq4(3)
        H = _c4_hinh("hcn")
        A, B, C, D = H["da_giac"]
        tl = 4.4 / float(max(p, q) if so else max(p / a, q / a))
        pp, qq = (float(p) * tl, float(q) * tl) if so else (float(p / a) * tl, float(q / a) * tl)
        H["P"].update({A: (0, 0), B: (pp, 0), C: (pp, qq), D: (0, qq), H["tam"]: (pp / 2, qq / 2)})
        O = H["tam"]
        cheo = _sq4(p ** 2 + q ** 2)
        mo = r"Given rectangle $%s$ with center $%s$ and $%s = %s$, $%s = %s$." % ("".join(H["da_giac"]), O, A + B, _c4_tx(p), A + D, _c4_tx(q))
        v, L = random.choice([((A, C), cheo), ((B, D), cheo), ((O, A), cheo / 2), ((C, O), cheo / 2), ((D, B), cheo)])
        ly = (r"$%s = %s = \sqrt{%s^{2} + %s^{2}} = %s$ (Pythagorean theorem)" % (A + C, B + D, _c4_ng(p), _c4_ng(q), _c4_tx(cheo))
              + ("" if O not in v else r", $%s$ is the midpoint of the diagonal, so $%s = \dfrac{%s}{2} = " r"%s$" % (O, v[0] + v[1], A + C, _c4_tx(cheo / 2))))
        # KHOA LOI (02/12/2026, docs/31) - CLAUDE THEM, co Lan duyet lai: (gia tri nhieu, khoa loi)
        return mo, v, L, ly, [
            (p + q, "01"),                                              # AC = AB + AD thay vi Pythagore
            (cheo / 2, "03") if O not in v else (cheo, "04"),  # nham giua duong cheo va nua duong cheo
            (abs(q - p), "02") if p != q else 2 * p,                    # lay hieu hai canh
        ], H
    if kieu == "vuong":
        H = _c4_hinh("vuong")
        A, B, C, D = H["da_giac"]
        O = H["tam"]
        mo = r"Given square $%s$ with center $%s$ and side length $%s$." % ("".join(H["da_giac"]), O, _c4_tx(a))
        cheo = a * _sq4(2)
        v, L = random.choice([((A, C), cheo), ((D, B), cheo), ((O, B), cheo / 2), ((A, O), cheo / 2), ((C, D), a)])
        ly = r"$%s = %s\sqrt{2}$ (diagonal of a square)" % (A + C, _c4_tx(a))
        if O in v:
            ly += r", $%s$ is the midpoint of the diagonal, so $%s = \dfrac{%s}{2} = " r"%s$" % (O, v[0] + v[1], A + C, _c4_tx(cheo / 2))
        elif v == (C, D):
            ly = r"$%s = %s$ (side of the square)" % (C + D, _c4_tx(a))
        # KHOA LOI (02/12/2026, docs/31) - CLAUDE THEM, co Lan duyet lai
        if v == (C, D):      # dap so la chinh canh a: cac nhieu khac khong co khoa chac chan
            return mo, v, L, ly, [_ml(90, a), _ml(90, 2 * a), _ml(90, cheo / 2 if O not in v else cheo), _ml(90, a * _sq4(3))], H
        return mo, v, L, ly, [
            (a, "05"),                                            # lay do dai canh lam dap so
            (2 * a, "01") if O not in v else 2 * a,                     # AC = AB + BC thay vi Pythagore
            (cheo / 2, "03") if O not in v else (cheo, "04"),
            a * _sq4(3),
        ], H
    if kieu == "thoi":
        H = _c4_hinh("thoi")
        A, B, C, D = H["da_giac"]
        O = H["tam"]
        if so:
            d1, d2 = random.choice([(6, 8), (8, 6), (10, 24), (12, 16), (16, 12), (24, 10)])
            tl = 4.8 / max(d1, d2)
            H["P"].update({A: (0, d2 * tl / 2), B: (d1 * tl / 2, 0), C: (d1 * tl, d2 * tl / 2), D: (d1 * tl / 2, d2 * tl),
                           O: (d1 * tl / 2, d2 * tl / 2)})
            mo = r"Given rhombus $%s$ with center $%s$, where $%s = %d$, $%s = %d$." % ("".join(H["da_giac"]), O, A + C, d1, B + D, d2)
            canh = _sq4((d1 / _R4(2)) ** 2 + (d2 / _R4(2)) ** 2)
            v, L = random.choice([((A, B), canh), ((C, D), canh), ((O, A), _R4(d1, 2)), ((B, O), _R4(d2, 2))])
            ly = (r"The two diagonals are perpendicular at the midpoint $%s$: $%s = %s$, $%s = %s$; $%s = \sqrt{%s^{2} + %s^{2}} = %s$"
                  % (O, O + A, _c4_tx(_R4(d1, 2)), O + B, _c4_tx(_R4(d2, 2)), A + B, _c4_tx(_R4(d1, 2)), _c4_tx(_R4(d2, 2)), _c4_tx(canh)))
            return mo, v, L, ly, [_ml(90, d1), _ml(90, d2), _ml(90, _R4(d1 + d2, 2))], H
        r3 = math.sqrt(3)
        H["P"].update({A: (0, 1.2), B: (1.2 * r3, 0), C: (2.4 * r3, 1.2), D: (1.2 * r3, 2.4), O: (1.2 * r3, 1.2)})
        mo = (r"Given rhombus $%s$ with center $%s$, side length $%s$ and $\widehat{%s} = 60^{\circ}$."
              % ("".join(H["da_giac"]), O, _c4_tx(a), B + A + D))
        v, L = random.choice([((B, D), a), ((A, C), a * _sq4(3)), ((O, A), a * _sq4(3) / 2), ((D, O), a / 2)])
        ly = (r"Triangle $%s$ is isosceles at $%s$ with a $60^{\circ}$ angle, so "
              r"it is equilateral: $%s = %s$. $%s$ is the altitude of an "
              r"equilateral triangle with side $%s$ so $%s = "
              r"\dfrac{%s\sqrt{3}}{2}$, $%s = 2%s = %s\sqrt{3}$" % (A + B + D, A, B + D, _c4_tx(a), A + O, _c4_tx(a), A + O,
                                                                              _c4_tx(a), A + C, A + O, _c4_tx(a)))
        return mo, v, L, ly, [_ml(90, a), _ml(90, a * _sq4(3)), _ml(90, a * _sq4(3) / 2), _ml(90, a / 2), _ml(90, a * _sq4(2))], H
    if kieu == "luc_giac":
        H = _c4_hinh("luc_giac")
        mo = r"Given a regular hexagon $ABCDEF$ with center $O$ and side length $%s$." % _c4_tx(a)
        v, L = random.choice([(("A", "D"), 2 * a), (("B", "E"), 2 * a), (("O", "C"), a), (("A", "C"), a * _sq4(3)),
                              (("F", "B"), a * _sq4(3)), (("E", "O"), a)])
        ly = (r"The regular hexagon is divided into six equilateral triangles of side $%s$ sharing vertex $O$, so $OA = OB = \ldots = %s$, "
              r"$AD = BE = CF = 2 \cdot %s$; $AC = BD = \ldots = 2 \cdot \dfrac{%s\sqrt{3}}{2} = %s\sqrt{3}$ (twice the altitude of an "
              r"equilateral triangle)" % (_c4_tx(a), _c4_tx(a), _c4_tx(a), _c4_tx(a), _c4_tx(a)))
        return mo, v, L, ly, [_ml(90, a), _ml(90, 2 * a), _ml(90, a * _sq4(3)), _ml(90, a * _sq4(3) / 2), _ml(90, a * _sq4(2))], H
    H = _c4_hinh("tg_trung_diem")
    M, N, Q = [t for t in H["P"] if t not in "ABC"]
    r3 = math.sqrt(3)
    H["P"].update({"A": (2.2, 2.2 * r3), "B": (0, 0), "C": (4.4, 0), M: (2.2, 0), N: (3.3, 1.1 * r3), Q: (1.1, 1.1 * r3)})
    mo = (r"Given equilateral triangle $ABC$ with side length $%s$; $%s$, $%s$, $%s$ are the midpoints of $BC$, $CA$, $AB$ respectively."
          % (_c4_tx(a), M, N, Q))
    v, L = random.choice([(("A", M), a * _sq4(3) / 2), ((N, "B"), a * _sq4(3) / 2), ((M, N), a / 2), ((Q, "B"), a / 2)])
    ly = (r"The median of an equilateral triangle is also an altitude, with length $\dfrac{%s\sqrt{3}}{2}$; the segment joining two midpoints "
          r"(the midsegment) and half a side are both equal to $\dfrac{%s}{2}$" % (_c4_tx(a), _c4_tx(a)))
    return mo, v, L, ly, [_ml(90, a), _ml(90, a * _sq4(3)), _ml(90, a * _sq4(3) / 2), _ml(90, a / 2), _ml(90, a * _sq4(2) / 2)], H


def _c4_nhieu(ung, dap):
    """Doi danh sach nhieu cua _c4_do_dai (gia tri hoac (gia tri, khoa loi)) thanh chuoi "$...$" (kem khoa loi neu co),
    bo trung, bo dap so. Hai nhieu trung chuoi thi giu cai CO khoa. (02/12/2026, docs/31)"""
    kq = {}
    for x in ung:
        gt, khoa = x if isinstance(x, tuple) else (x, None)
        chuoi = "$%s$" % _c4_tx(gt)
        if chuoi == dap:
            continue
        if chuoi not in kq or (khoa and not getattr(kq[chuoi], "khoa", None)):
            kq[chuoi] = loi(khoa, chuoi) if khoa else chuoi
    return list(kq.values())


def _c4_tx(x):
    """Viết độ dài kiểu đề thi: a\\sqrt{3}, \\dfrac{a\\sqrt{3}}{2}, 2a, 10, 5\\sqrt{2}..."""
    x = _ns4(x)
    a = [t for t in x.free_symbols]
    he = _ns4(x / a[0]) if a else x
    c, r = he.as_coeff_Mul()
    c = _R4(c)
    can = "" if r == 1 else r"\sqrt{%s}" % _lx4(r ** 2)
    if r != 1 and not (r ** 2).is_Integer:
        return _lx4(x).replace(r"\frac", r"\dfrac")
    chu = "a" if a else ""
    tu = ("" if (c.p == 1 and (chu or can)) else "%d" % c.p) + chu + can
    if c.p == 1 and not chu and not can:
        tu = "1"
    return tu if c.q == 1 else r"\dfrac{%s}{%d}" % (tu, c.q)


def _c4_ng(x):
    x = _ns4(x)
    s = _c4_tx(x)
    return s if x.is_Atom else r"\left(%s\right)" % s


def L10_C4_B7_TH037_MC_A_01(socau, dang=1):
    r"""Độ dài vectơ trong hình đơn giản (hình chữ nhật, hình vuông, hình thoi góc $60^{\circ}$, lục giác đều, tam giác
    đều có trung điểm), độ dài theo $a$; một bước Pythagore hoặc đường cao tam giác đều.

    CLAUDE THEM 01/10/2026 - theo phan dang 3, MC 29 - 36, TL 5, 6 tai lieu CĐ day them "Khai niem vecto" (chi lay cac
    cau mot buoc tinh; cau trong tam, trung diem AG, phan giac... vuot muc NB037 nen khong lay). Co Lan duyet lai.
    """
    cau = ""
    so = 0
    while so < socau:
        mo, v, L, ly, ung, H = _c4_do_dai(False)
        dap = "$%s$" % _c4_tx(L)
        nh = _c4_nhieu(ung, dap)
        if len(nh) < 3:
            continue
        so += 1
        debai = mo + r" The length of vector $%s$ equals" % _vt(*v)
        giai = ly.replace(r"\frac", r"\dfrac") + r".\\ Hence $\left|%s\right| = %s = %s$." % (_vt(*v), v[0] + v[1], dap.strip("$"))
        cau += MC_SA_answer_text(debai, dap, nh[:3], giai, _c4_tikz(H), 0, dang)
    return cau


def L10_C4_B7_TH037_SA_A_01(socau, dang=2):
    r"""Trả lời ngắn - độ dài vectơ trong hình đơn giản với số liệu bằng số; kết quả làm tròn đến hàng phần mười
    (bản trả lời ngắn của NB037_MC_E, cùng Dang).

    CLAUDE THEM 01/10/2026. Co Lan duyet lai.
    """
    cau = ""
    so = 0
    while so < socau:
        mo, v, L, ly, ung, H = _c4_do_dai(True)
        gt = float(L)
        s = _xx4(round(gt, 1), 1)
        if len(s) > 4:
            continue
        so += 1
        chinh_xac = abs(gt - round(gt, 1)) < 1e-9
        debai = mo + r" Find the length of vector $%s$%s." % (_vt(*v), "" if chinh_xac else " (round the result to the nearest tenth)")
        giai = ly + r".\\ Hence $\left|%s\right| = %s %s %s$." % (_vt(*v), _c4_tx(L), "=" if chinh_xac else r"\approx", s)
        nhd = {}                       # nhieu -> khoa loi (docs/31, 02/12/2026); trung gia tri thi uu tien cai co khoa
        for x in ung:
            gt_x, khoa = x if isinstance(x, tuple) else (x, None)
            t = _xx4(round(float(gt_x), 1), 1)
            if t != s and len(t) <= 4 and (t not in nhd or (khoa and not getattr(nhd[t], "khoa", None))):
                nhd[t] = loi(khoa, t) if khoa else t
        nh = list(nhd.values())
        cau += MC_SA_answer_const(debai, s, (nh + ["1", "2", "3"])[:3] if len(nh) < 3 else nh[:3], giai, _c4_tikz(H), 0, dang)
    return cau


# ---------------------------------------------------------------------
# NB038_MC_A_02: đẳng thức vectơ bằng nhau đúng / sai trong hình (kho hình)
# ---------------------------------------------------------------------
def L10_C4_B7_NB038_MC_A_02(socau, dang=1):
    r"""Cách hỏi khác của NB038_MC_A_01 với KHO HÌNH xoay vòng: trong bốn đẳng thức $\overrightarrow{XY} =
    \overrightarrow{ZT}$, chọn đẳng thức đúng (hoặc sai). Các đẳng thức sai đều là cặp dễ nhầm: cùng độ dài nhưng
    ngược hướng, cùng hướng nhưng khác độ dài, cùng độ dài nhưng không cùng phương.

    CLAUDE THEM 01/10/2026 - theo phan dang 2, MC 22 - 26, 41, TF 5, 8, 9 tai lieu CĐ day them "Khai niem vecto". Co Lan
    duyet lai.
    """
    cau = ""
    so = 0
    while so < socau:
        H = _c4_chon_hinh("nb038_a")
        vts = _c4_tat_ca_vt(H)
        do = lambda w: math.hypot(*_c4_v(H, *w))
        dung, sai = [], []
        for i, u in enumerate(vts):
            for w in vts[i + 1:]:
                if set(u) == set(w):
                    continue
                a, b = _c4_v(H, *u), _c4_v(H, *w)
                cung_do = abs(do(u) - do(w)) < 1e-7
                if _c4_bang(a, b):
                    dung.append((u, w, "have the same direction and the same length"))
                elif cung_do and _c4_cp(a, b):
                    sai.append((u, w, "opposite direction"))
                elif _c4_ch(a, b):
                    sai.append((u, w, "same direction but different magnitudes"))
                elif cung_do and not _c4_cp(a, b):
                    sai.append((u, w, "have the same length but are not collinear"))
        hoi = random.random() < 0.55
        A_, B_ = (dung, sai) if hoi else (sai, dung)
        if not A_ or len(B_) < 3:
            continue
        random.shuffle(A_)
        random.shuffle(B_)
        chon = [A_[0]] + B_[:3]
        so += 1
        tex = lambda c: r"$%s = %s$" % (_vt(*c[0]), _vt(*c[1]))
        debai = H["mo"] + r" Which of the following equalities is %s?" % (r"\textbf{true}" if hoi else r"\textbf{false}")
        giai = (r"Two vectors are equal when they have the same direction and the same magnitude.\\ "
                + r"\\ ".join(r"$%s$ and $%s$ %s, so %s is %s." % (_vt(*c[0]), _vt(*c[1]), c[2], tex(c), "true" if c in dung else "false")
                              for c in chon))
        ma_qh = {"opposite direction": 1, "have the same length but are not collinear": 2, "same direction but different magnitudes": 3}
        nh_ = [loi(98 if c in dung else ma_qh[c[2]], tex(c)) for c in chon[1:]]       # 02/12/2026, co Lan duyet lai
        cau += MC_SA_answer_text(debai, tex(chon[0]), nh_, giai, _c4_tikz(H), 0, dang)
    return cau


# ---------------------------------------------------------------------
# NB038_MC_B / SA_A: đếm số vectơ bằng một vectơ cho trước
# ---------------------------------------------------------------------
def L10_C4_B7_NB038_MC_B_01(socau, dang=1):
    r"""Đếm số vectơ (điểm đầu, điểm cuối thuộc các điểm của hình, khác vectơ đã cho) bằng một vectơ cho trước;
    kho hình xoay vòng; lời giải liệt kê.

    CLAUDE THEM 01/10/2026 - theo MC 20, 21, 37, 39, TF 7, 10, TL 18 tai lieu CĐ day them "Khai niem vecto". Co Lan duyet lai.
    """
    cau = ""
    for _ in range(socau):
        H, de, dap, ly, ung = _c4_cau_dem(["bang"], "nb038_b")
        cau += MC_SA_answer_text(de, "$%d$" % dap, _c4_nhieu_so_k(dap, ung, "$%d$"), ly, _c4_tikz(H), 0, dang)
    return cau


def L10_C4_B7_NB038_SA_B_01(socau, dang=2):
    r"""Trả lời ngắn - bản trả lời ngắn của NB038_MC_B (cùng Dang).

    CLAUDE THEM 01/10/2026. Co Lan duyet lai.
    """
    cau = ""
    for _ in range(socau):
        H, de, dap, ly, ung = _c4_cau_dem(["bang"], "nb038_b")
        cau += MC_SA_answer_const(de, str(dap), _c4_nhieu_so_k(dap, ung, "%d"), ly, _c4_tikz(H), 0, dang)
    return cau


# ---------------------------------------------------------------------
# NB038_MC_C: khẳng định về hai vectơ bằng nhau, vectơ-không (kho xoay vòng)
# ---------------------------------------------------------------------
_C4_KN_NB038 = [
    (r"Equal vectors have the same length", True, "two equal vectors are two vectors with the same direction and the same magnitude"),
    (r"If two vectors are equal, then they have the same direction", True, "by the definition of equal vectors"),
    (r"Two equal vectors are collinear", True, "they have the same direction, so they are collinear"),
    (r"The zero vector is a vector whose initial point and terminal " r"point coincide", True, "that is the definition of the zero vector"),
    (r"The zero vector has magnitude $0$", True, "$\\left|\\overrightarrow{AA}\\right| = 0$"),
    (r"The zero vector is collinear with every vector and has the same direction as every vector", True, "that is the convention in the textbook"),
    (r"$\overrightarrow{AA} = \overrightarrow{BB}$ for all points $A$, $B$", True, "all zero vectors are equal and are denoted by " "$\\overrightarrow{0}$"),
    (r"If $\overrightarrow{a} = \overrightarrow{b}$ and $\overrightarrow{b} = \overrightarrow{c}$ then $\overrightarrow{a} = \overrightarrow{c}$", True,
     "three vectors with the same direction and the same magnitude"),
    (r"Quadrilateral $ABCD$ is a parallelogram if and only if $\overrightarrow{AB} = \overrightarrow{DC}$ ($A$, $B$, $C$, $D$ not collinear)", True,
     "$\\overrightarrow{AB} = \\overrightarrow{DC}$ means $AB \\parallel DC$, $AB = DC$ and the same direction"),
    (r"If two vectors have the same length, then they are equal", False, "they must also have the same direction"),
    (r"If two vectors are collinear and have the same length, then they " r"are equal", False, "they can have opposite directions, for example $\\overrightarrow{AB}$ and $\\overrightarrow{BA}$"),
    (r"Two vectors with the same direction are equal", False, "they must also have the same length"),
    (r"$\overrightarrow{AB} = \overrightarrow{BA}$ for all points $A$, $B$", False, "when $A \\ne B$ the two vectors have opposite directions"),
    (r"The zero vector is not collinear with any vector", False, "the zero vector is collinear with every vector"),
    (r"The magnitude of the zero vector equals $1$", False, "the magnitude of the zero vector equals $0$"),
    (r"$\overrightarrow{AB} = \overrightarrow{CD}$ if and only if $AB = " r"CD$", False, "$AB = CD$ only says that the two vectors have the same length"),
    (r"If $\overrightarrow{AB} = \overrightarrow{CD}$, then $A$, $B$, $C$, $D$ are the four vertices of parallelogram $ABCD$", False,
     "in that case $ABDC$ (or four collinear points) is the correct statement, not $ABCD$"),
    (r"If $\overrightarrow{AB} = \overrightarrow{AC}$ then $B$ is different from $C$", False, "if two vectors with the same initial point are equal, then $B " "\\equiv C$"),
]


_KHOA_KN_NB038 = [      # (tien to phat bieu SAI, ma loi 038) - CLAUDE THEM 02/12/2026, co Lan duyet lai
    ("Two vectors with the same length are equal", 2),
    ("Two collinear vectors with the same length are equal", 1),
    ("Two vectors with the same direction are equal", 3),
    (r"$\overrightarrow{AB} = \overrightarrow{BA}$ for all", 1),
    ("The zero vector is not collinear", 4),
    ("The length of the zero vector equals $1$", 4),
    (r"$\overrightarrow{AB} = \overrightarrow{CD}$ if and only if", 2),
    (r"If $\overrightarrow{AB} = \overrightarrow{CD}$ then $A$, $B$, $C$, $D$ are the four vertices of", 9),
    (r"If $\overrightarrow{AB} = \overrightarrow{AC}$ then $B$ is different from $C$", 9),
]


def _khoa_kn_nb038(t):
    return next((k for p, k in _KHOA_KN_NB038 if t.startswith(p)), None)


def L10_C4_B7_NB038_MC_C_01(socau, dang=1):
    r"""Khẳng định đúng (sai) về hai vectơ bằng nhau, vectơ-không; kho 18 khẳng định lấy xoay vòng.

    CLAUDE THEM 01/10/2026 - theo MC 3, 7, 13, 16, 40 tai lieu CĐ day them "Khai niem vecto" (bo cac khang dinh ve vecto doi
    nhau - thuoc Bai 8). Co Lan duyet lai.
    """
    cau = ""
    for _ in range(socau):
        cau += _c4_mc_kho(_C4_KN_NB038, "c4_kn_nb038", dang, "", "", _khoa_kn_nb038, True)
    return cau


# ---------------------------------------------------------------------
# NB038_MC_D: dựng điểm từ hai vectơ bằng nhau -> hình bình hành
# ---------------------------------------------------------------------
def L10_C4_B7_NB038_MC_D_01(socau, dang=1):
    r"""Ba điểm $A$, $B$, $C$ không thẳng hàng và điểm $D$ thoả mãn một đẳng thức vectơ bằng nhau
    ($\overrightarrow{AB} = \overrightarrow{DC}$, $\overrightarrow{AB} = \overrightarrow{CD}$, $\overrightarrow{AD} =
    \overrightarrow{BC}$...): tứ giác nào là hình bình hành. Python kiểm tra bằng toạ độ.

    CLAUDE THEM 01/10/2026 - theo MC 25, TF 9, 10, 19, TL 12, 15 tai lieu CĐ day them "Khai niem vecto". Co Lan duyet lai.
    """
    import itertools
    cau = ""
    for _ in range(socau):
        ten = random.choice(["ABC", "MNP", "EFG"])
        X, Y, Z = ten
        T = {"ABC": "D", "MNP": "Q", "EFG": "H"}[ten]
        P = {X: (0, 0), Y: (random.randint(3, 5), 0), Z: (random.randint(1, 4), random.randint(2, 4))}
        cap = random.choice([((X, Y), (T, Z)), ((X, Y), (Z, T)), ((X, T), (Y, Z)), ((Y, X), (Z, T)), ((T, X), (Z, Y)),
                             ((X, Z), (T, Y)), ((X, Z), (Y, T)), ((Z, Y), (T, X))])
        (p1, p2), (q1, q2) = cap
        # q2 - q1 = p2 - p1, T là q1 hoặc q2 hoặc p1, p2
        ve = lambda a, b: (P[b][0] - P[a][0], P[b][1] - P[a][1])
        if T in (q1, q2):
            k = ve(p1, p2)
            P[T] = (P[q2][0] - k[0], P[q2][1] - k[1]) if T == q1 else (P[q1][0] + k[0], P[q1][1] + k[1])
        else:
            k = ve(q1, q2)
            P[T] = (P[p2][0] - k[0], P[p2][1] - k[1]) if T == p1 else (P[p1][0] + k[0], P[p1][1] + k[1])

        def la_hbh(o):
            a, b, c, d = (P[t] for t in o)
            return abs(a[0] + c[0] - b[0] - d[0]) < 1e-9 and abs(a[1] + c[1] - b[1] - d[1]) < 1e-9
        tu = [X + Y + Z + T, X + Y + T + Z, X + Z + Y + T]
        dung = [o for o in tu if la_hbh(o)][0]
        sai = [o for o in tu if o != dung]
        pa_d = r"$%s$ is a parallelogram" % dung
        nhieu = [loi(9, r"$%s$ is a parallelogram" % o) for o in sai] + [loi(9, r"$%s$ is the midpoint of $%s$" % (T, X + Z))]
        debai = (r"Given three non-collinear points $%s$, $%s$, $%s$ and a point " r"$%s$ satisfying $%s = %s$. Which of the following statements is " r"true?"
                 % (X, Y, Z, T, _vt(p1, p2), _vt(q1, q2)))
        giai = (r"$%s = %s$, so the segments $%s$ and $%s$ are parallel (the three points are not collinear), equal in length, and the two vectors have the same direction. "
                r"Therefore quadrilateral $%s$ (taken in the order $%s \to %s \to %s \to %s$) is a parallelogram: the two opposite sides $%s$ and $%s$ are parallel and "
                r"equal." % (_vt(p1, p2), _vt(q1, q2), p1 + p2, q1 + q2, dung, *dung, dung[0] + dung[1], dung[3] + dung[2]))
        cau += _MC_khong_cham(debai, pa_d, nhieu, giai, 0, 0, dang)
    return cau


# ---------------------------------------------------------------------
# TH039: biểu diễn đại lượng thực tiễn bằng vectơ
# ---------------------------------------------------------------------
_C4_HUONG = {(1, 0): "east", (-1, 0): "west", (0, 1): "north", (0, -1): "south",
             (1, 1): "northeast", (-1, 1): "northwest", (1, -1): "southeast", (-1, -1): "southwest"}


def _c4_luoi(ds, nhan, rong=10, cao=6, la_ban=False):
    """Lưới ô vuông với các mũi tên ds = [(x0, y0, dx, dy)] và nhãn."""
    out = ["\\begin{tikzpicture}[>=stealth,x=0.5cm,y=0.5cm,scale=1]",
           "\\draw[gray!50, very thin] (0,0) grid[step=1] (%d,%d);" % (rong, cao)]
    for (x0, y0, dx, dy), t in zip(ds, nhan):
        out.append("\\draw[->, very thick] (%d,%d) -- (%d,%d) node[midway, %s]{\\footnotesize $%s$};"
                   % (x0, y0, x0 + dx, y0 + dy, "above" if dy == 0 else "right", t))
    if la_ban:
        out.append("\\draw[->] (%d,%d) -- (%d,%d) node[above]{\\scriptsize North};" % (rong + 2, cao - 3, rong + 2, cao - 1))
        out.append("\\draw[->] (%d,%d) -- (%d,%d) node[right]{\\scriptsize East};" % (rong + 2, cao - 3, rong + 4, cao - 3))
    out.append("\\end{tikzpicture}")
    return "\n".join(out)


def _c4_dat_mui_ten(vec, rong=10, cao=6):
    """Đặt các mũi tên (dx, dy) không chồng nhau trên lưới."""
    for _ in range(500):
        ds, chiem = [], set()
        ok = True
        for dx, dy in vec:
            for _t in range(200):
                x0 = random.randint(max(0, -dx), min(rong, rong - dx))
                y0 = random.randint(max(0, -dy), min(cao, cao - dy))
                o = {(x0 + round(dx * t / 4), y0 + round(dy * t / 4)) for t in range(5)}
                vung = {(a + i, b + j) for a, b in o for i in (-1, 0, 1) for j in (-1, 0, 1)}
                if not (vung & chiem):
                    chiem |= o
                    ds.append((x0, y0, dx, dy))
                    break
            else:
                ok = False
                break
        if ok:
            return ds
    raise ValueError("khong dat duoc")


def L10_C4_B7_TH039_MC_B_01(socau, dang=1):
    r"""Các lực $\overrightarrow{F_1}, \ldots, \overrightarrow{F_4}$ được biểu diễn trên lưới ô vuông (mỗi cạnh ô ứng với
    $10$ N): chọn cặp lực cùng hướng / ngược hướng / bằng nhau. Python xét bằng toạ độ.

    CLAUDE THEM 01/10/2026 - theo TL 19 (Hinh 18), TL 14, 17 tai lieu CĐ day them "Khai niem vecto". Co Lan duyet lai.
    """
    import itertools
    cau = ""
    so = 0
    while so < socau:
        hoi = random.choice(["same direction", "opposite direction", "are equal"])
        goc = random.choice([(1, 0), (0, 1), (1, 1), (1, -1)])
        k1 = random.randint(2, 3)
        k2 = k1 if hoi == "are equal" else random.choice([k for k in (1, 2, 3) if k != k1] if hoi == "same direction" else [1, 2, 3])
        s2 = -1 if hoi == "opposite direction" else 1
        v1 = (goc[0] * k1, goc[1] * k1)
        v2 = (s2 * goc[0] * k2, s2 * goc[1] * k2)
        khac = [d for d in _C4_HUONG if d != goc and d != (-goc[0], -goc[1])]
        d3, d4 = random.sample(khac, 2)
        v3 = (d3[0] * random.randint(1, 3), d3[1] * random.randint(1, 3))
        v4 = (d4[0] * random.randint(1, 3), d4[1] * random.randint(1, 3))
        if hoi != "are equal":
            v3 = (goc[0] * (-s2) * random.randint(1, 3), goc[1] * (-s2) * random.randint(1, 3)) if random.random() < .5 else v3
        V = [v1, v2, v3, v4]
        random.shuffle(V)
        ten = [r"\overrightarrow{F_{%d}}" % (i + 1) for i in range(4)]
        def qh(a, b):
            if _c4_bang(a, b):
                return "are equal"
            if _c4_ch(a, b):
                return "same direction"
            if _c4_cp(a, b):
                return "opposite direction"
            return "not collinear"
        cap = list(itertools.combinations(range(4), 2))
        dung = [c for c in cap if qh(V[c[0]], V[c[1]]) == hoi or (hoi == "same direction" and qh(V[c[0]], V[c[1]]) == "are equal")]
        if len(dung) != 1:
            continue
        sai = [c for c in cap if c not in dung]
        random.shuffle(sai)
        try:
            ds = _c4_dat_mui_ten(V)
        except ValueError:
            continue
        so += 1
        tx = lambda c: r"$%s$ and $%s$" % (ten[c[0]], ten[c[1]])
        debai = (r"The forces $%s$ acting on objects are represented by vectors on a square grid as shown in the figure. Which pair of forces "
                 r"below is \textbf{%s}?" % ("$, $".join(ten), hoi))
        giai = r"\\ ".join(r"%s %s." % (tx(c), qh(V[c[0]], V[c[1]]) if qh(V[c[0]], V[c[1]]) != "not collinear" else
                                        "not collinear (the support lines intersect)") for c in dung + sai[:3])
        giai = r"Read the direction and length of each vector on the grid:\\ " + giai
        def _ma_cap(c):         # 02/12/2026: ma loi 039 cua cap sai
            a_, b_ = V[c[0]], V[c[1]]
            q_ = qh(a_, b_)
            if q_ == "not collinear":
                return 5
            if hoi == "are equal":
                if q_ == "same direction":
                    return 4
                if q_ == "opposite direction":
                    return 3 if abs(math.hypot(*a_) - math.hypot(*b_)) < 1e-9 else 2
                return None
            return 2
        cau += MC_SA_answer_text(debai, tx(dung[0]), [_lk(_ma_cap(c), tx(c)) for c in sai[:3]], giai, _c4_luoi(ds, ten), 0, dang)
    return cau


def L10_C4_B7_TH039_MC_C_01(socau, dang=1):
    r"""Vận tốc trên lưới ô vuông có la bàn (mỗi cạnh ô ứng với $10$ km/h): vectơ nào biểu diễn vận tốc ``$v$ km/h theo
    hướng đông / tây / nam / bắc''. Nhiễu: đúng hướng sai độ lớn, đúng độ lớn ngược hướng, đúng độ lớn vuông góc.

    CLAUDE THEM 01/10/2026 - theo TL 9 (con bao di chuyen theo huong dong bac), TL 1 tai lieu CĐ day them "Khai niem vecto".
    Co Lan duyet lai.
    """
    cau = ""
    so = 0
    while so < socau:
        huong = random.choice([(1, 0), (-1, 0), (0, 1), (0, -1)])
        k = random.randint(2, 4)
        k2 = random.choice([x for x in (1, 2, 3, 4, 5) if x != k])
        vuong = (huong[1], huong[0])
        V = [(huong[0] * k, huong[1] * k), (huong[0] * k2, huong[1] * k2), (-huong[0] * k, -huong[1] * k),
             (vuong[0] * k, vuong[1] * k)]
        thu_tu = list(range(4))
        random.shuffle(thu_tu)
        ten = [r"\overrightarrow{%s}" % c for c in "abcd"]
        try:
            ds = _c4_dat_mui_ten([V[i] for i in thu_tu], 10, 6)
        except ValueError:
            continue
        so += 1
        vi = {i: ten[thu_tu.index(i)] for i in range(4)}
        vat = random.choice(["a boat", "a storm", "a car", "a flock of birds", "an airplane"])
        debai = (r"On the square grid (see figure; up is north, right is east), each "
                 r"side of a grid square corresponds to $10$ km/h. Which vector "
                 r"represents the velocity of %s heading %s at a speed of $%d$ km/h?"
                 % (vat, _C4_HUONG[huong], 10 * k))
        giai = (r"The required vector points %s and has length $%d$ grid squares (corresponding to $%d$ km/h): it is $%s$.\\ $%s$ has the correct direction but "
                r"is $%d$ squares long; $%s$ is $%d$ squares long but points %s; $%s$ is $%d$ squares long but points %s."
                % (_C4_HUONG[huong], k, 10 * k, vi[0], vi[1], k2, vi[2], k, _C4_HUONG[(-huong[0], -huong[1])], vi[3], k,
                   _C4_HUONG[vuong]))
        cau += MC_SA_answer_text(debai, "$%s$" % vi[0], [loi(k, "$%s$" % vi[i]) for i, k in ((1, 6), (2, 2), (3, 5))], giai,
                                 _c4_luoi(ds, ten, la_ban=True), 0, dang)
    return cau


def _c4_kho_song():
    """Khẳng định về vận tốc trên dòng sông / đường thẳng: [(phát biểu, đúng?, lí do)]."""
    vn = random.randint(3, 6)
    a = random.choice([12, 15, 18, 20])
    b = random.choice([v for v in (12, 15, 18, 20) if v != a])
    if random.random() < 0.5:
        mo = (r"A river flows in a straight line with current velocity $\overrightarrow{v_n}$ ($%d$ km/h). Boat $A$ travels downstream, boat $B$ "
              r"travels upstream, boat $C$ travels downstream; the velocities of the boats are $\overrightarrow{v_A}$, $\overrightarrow{v_B}$, "
              r"$\overrightarrow{v_C}$ with magnitudes $%d$ km/h, $%d$ km/h, $%d$ km/h, respectively." % (vn, a, a, b))
        X = [(r"$\overrightarrow{v_A}$ has the same direction as $\overrightarrow{v_n}$", True, "boat $A$ travels downstream"),
             (r"$\overrightarrow{v_B}$ has the opposite direction to $\overrightarrow{v_n}$", True, "boat $B$ is going upstream"),
             (r"$\overrightarrow{v_A}$ and $\overrightarrow{v_B}$ are collinear", True, "both move along the river"),
             (r"$\overrightarrow{v_A}$ and $\overrightarrow{v_C}$ have the same direction", True, "both boats are going downstream"),
             (r"$\overrightarrow{v_A} = \overrightarrow{v_B}$", False, "the two vectors have the same magnitude but opposite directions"),
             (r"$\overrightarrow{v_A} = \overrightarrow{v_C}$", False, "the two vectors have the same direction but different magnitudes " "($%d \\ne %d$)" % (a, b)),
             (r"$\overrightarrow{v_B}$ has the same direction as $\overrightarrow{v_n}$", False, "boat $B$ is going upstream"),
             (r"$\overrightarrow{v_A}$ and $\overrightarrow{v_B}$ have the same direction", False, "one boat goes downstream and the other goes upstream")]
        return mo, X
    mo = (r"On a straight stretch of road running in the north-south direction, car $A$ travels north at a speed of $%d$ km/h, car $B$ travels south "
          r"at a speed of $%d$ km/h, and car $C$ travels north at a speed of $%d$ km/h. Let $\overrightarrow{v_A}$, $\overrightarrow{v_B}$, "
          r"$\overrightarrow{v_C}$ be the velocity vectors of the three cars." % (a * 3, a * 3, b * 3))
    X = [(r"$\overrightarrow{v_A}$ and $\overrightarrow{v_B}$ have opposite directions", True, "the two cars travel in opposite directions on the same road"),
         (r"$\overrightarrow{v_A}$ and $\overrightarrow{v_C}$ have the same direction", True, "two cars both traveling north"),
         (r"$\overrightarrow{v_B}$ and $\overrightarrow{v_C}$ are collinear", True, "the vehicles move along the same straight line"),
         (r"$\left|\overrightarrow{v_A}\right| = \left|\overrightarrow{v_B}\right|$", True, "the two cars have the same speed of $%d$ km/h" % (a * 3)),
         (r"$\overrightarrow{v_A} = \overrightarrow{v_B}$", False, "the two vectors have the same magnitude but opposite directions"),
         (r"$\overrightarrow{v_A} = \overrightarrow{v_C}$", False, "the two vectors have the same direction but different magnitudes"),
         (r"$\overrightarrow{v_B}$ and $\overrightarrow{v_C}$ have the same direction", False, "car $B$ heads south, car $C$ heads north"),
         (r"$\overrightarrow{v_A}$ and $\overrightarrow{v_B}$ are not " r"collinear", False, "the two cars travel on the same straight line")]
    return mo, X


_KHOA_SONG = {          # khang dinh SAI -> ma loi 039 (02/12/2026, co Lan duyet lai)
    r"$\overrightarrow{v_A} = \overrightarrow{v_B}$": 3,
    r"$\overrightarrow{v_A} = \overrightarrow{v_C}$": 4,
    r"$\overrightarrow{v_B}$ has the same direction as $\overrightarrow{v_n}$": 2,
    r"$\overrightarrow{v_A}$ and $\overrightarrow{v_B}$ have the same direction": 2,
    r"$\overrightarrow{v_B}$ and $\overrightarrow{v_C}$ have the same direction": 2,
    r"$\overrightarrow{v_A}$ and $\overrightarrow{v_B}$ are not " r"collinear": 5,
}


def L10_C4_B7_TH039_MC_D_01(socau, dang=1):
    r"""Biểu diễn vận tốc bằng vectơ trong bối cảnh dòng sông (thuyền xuôi, ngược dòng) hoặc ba xe trên đường thẳng: chọn
    khẳng định đúng (sai) về cùng hướng, ngược hướng, bằng nhau, độ lớn.

    CLAUDE THEM 01/10/2026 - theo TL 1 (hai thuyen nguoc dong) tai lieu CĐ day them "Khai niem vecto". Co Lan duyet lai.
    """
    cau = ""
    for _ in range(socau):
        mo, X = _c4_kho_song()
        hoi = random.random() < 0.55
        d = random.choice([x for x in X if x[1] == hoi])
        s = random.sample([x for x in X if x[1] != hoi], 3)
        debai = mo + r" Which of the following statements is %s?" % (r"\textbf{true}" if hoi else r"\textbf{false}")
        giai = r"\\ ".join(r"%s is a %s statement because %s." % (x[0], "true" if x[1] else "false", x[2]) for x in [d] + s)
        cau += _MC_khong_cham(debai, d[0], [_lk(_KHOA_SONG.get(x[0]) if hoi else 98, x[0]) for x in s], giai, 0, 0, dang)
    return cau


# ---------------------------------------------------------------------
# TỰ LUẬN HAI ĐƠN VỊ
# ---------------------------------------------------------------------
def _c4_tl_ds(ds):
    return r",\ ".join(_vt(*w) for w in ds) if ds else r"\text{none}"


def L10_C4_NB037_NB038_TL_A_01(socau, dong=1):
    r"""Tự luận hai ý trong một hình (kho hình xoay vòng):
    a) (NB037) Tìm các vectơ cùng hướng với $\overrightarrow{v}$ (khác $\overrightarrow{v}$, điểm mút thuộc hình);
    b) (NB038) Tìm các vectơ bằng $\overrightarrow{v}$.

    CLAUDE THEM 01/10/2026 - tu luan hai y hai don vi theo co Lan; theo TL 7, 10, 11, 18 tai lieu CĐ day them "Khai niem
    vecto". Co Lan duyet lai.
    """
    cau = ""
    so = 0
    while so < socau:
        H = _c4_chon_hinh("tl_b7")
        v = _c4_chon_vt(H, "bang", 1, 4)
        if not v:
            continue
        ch = _c4_loc(H, v, "cung_huong")
        bg = _c4_loc(H, v, "bang")
        if len(ch) > 8 or len(ch) == len(bg):
            continue
        so += 1
        de = H["mo"] + r" Consider the vectors other than vector $%s$ whose initial and " r"terminal points are two of the points %s." % (
            _vt(*v), ", ".join("$%s$" % t for t in H["P"]))
        ds = [(r"Find the vectors with the same direction as the vector $%s$." % _vt(*v), _c4_tl_ds(ch), _c4_ly_qh(H, v, "cung_huong", ch)),
              (r"Find the vectors equal to vector $%s$." % _vt(*v), _c4_tl_ds(bg),
               _c4_ly_qh(H, v, "bang", bg) + r" (Among the vectors with the same direction in part a), keep only those with magnitude $%s$.)" % (v[0] + v[1]))]
        cau += TL_answer_text(de, ds, _c4_tikz(H), 0, dong)
    return cau


def L10_C4_NB037_TH039_TL_A_01(socau, dong=1):
    r"""Tự luận hai ý - các lực biểu diễn trên lưới ô vuông (mỗi cạnh ô ứng với $10$ N, các lực theo phương ngang hoặc dọc):
    a) (NB037) Tìm các lực cùng hướng, ngược hướng với $\overrightarrow{F_1}$;
    b) (TH039) Tính độ lớn và nêu hướng (đông, tây, nam, bắc) của từng lực.

    CLAUDE THEM 01/10/2026 - tu luan hai y hai don vi theo co Lan; theo TL 9, 19 tai lieu CĐ day them "Khai niem vecto".
    Co Lan duyet lai.
    """
    cau = ""
    so = 0
    while so < socau:
        H4 = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        h1 = random.choice(H4)
        dirs = [h1, h1, (-h1[0], -h1[1]), random.choice([d for d in H4 if d not in (h1, (-h1[0], -h1[1]))])]
        V = [(d[0] * random.randint(1, 4), d[1] * random.randint(1, 4)) for d in dirs]
        thu = [0] + random.sample([1, 2, 3], 3)
        V = [V[i] for i in thu]
        try:
            ds = _c4_dat_mui_ten(V)
        except ValueError:
            continue
        so += 1
        ten = [r"\overrightarrow{F_{%d}}" % (i + 1) for i in range(4)]
        ch = [ten[i] for i in range(1, 4) if _c4_ch(V[i], V[0])]
        ng = [ten[i] for i in range(1, 4) if _c4_cp(V[i], V[0]) and not _c4_ch(V[i], V[0])]
        do = [abs(v[0]) + abs(v[1]) for v in V]
        hg = [_C4_HUONG[(int(math.copysign(1, v[0])) if v[0] else 0, int(math.copysign(1, v[1])) if v[1] else 0)] for v in V]
        de = (r"The four forces $%s$ are represented by vectors on a square grid as shown (up is north, right is "
              r"east); each grid square side corresponds to $10$ N." % "$, $".join(ten))
        ys = [(r"Find the forces with the same direction as $%s$ and the forces " r"with the opposite direction." % ten[0],
               _c4_tl_dap4(r"same direction: $%s$; opposite direction: $%s$" % (r",\ ".join(ch) or r"\text{none}", r",\ ".join(ng) or r"\text{none}")),
               r"The forces collinear with $%s$ are those whose lines of action are horizontal%s. Among them, same direction: $%s$; opposite direction: $%s$."
               % (ten[0], "" if V[0][1] == 0 else "" , r",\ ".join(ch) or r"\text{none}", r",\ ".join(ng) or r"\text{none}")
               if V[0][1] == 0 else
               r"The forces collinear with $%s$ are the forces whose lines of support are vertical. Among them, same direction: $%s$; opposite direction: $%s$."
               % (ten[0], r",\ ".join(ch) or r"\text{none}", r",\ ".join(ng) or r"\text{none}")),
              (r"Find the magnitude and state the direction of each force.",
               _c4_tl_dap4("; ".join(r"$\left|%s\right| = %d$ N (%s)" % (ten[i], 10 * do[i], hg[i]) for i in range(4))),
               r"Count the grid-square sides of each vector, then multiply by $10$ " r"N: " +
               "; ".join(r"$%s$ has length $%d$ (grid squares) and points %s, so $\left|%s\right| = %d$ N" % (ten[i], do[i], hg[i], ten[i], 10 * do[i]) for i in range(4))
               + ".")]
        cau += TL_answer_text(de, ys, _c4_luoi(ds, ten, la_ban=True), 0, dong)
    return cau


def _c4_tl_dap4(s):
    """Đáp án tự luận đặt trong $...$: phần chữ bọc \\text{}."""
    ra = []
    for i, phan in enumerate(s.split("$")):
        if i % 2 == 0:
            if phan:
                ra.append(r"\text{%s}" % phan)
        else:
            ra.append(phan)
    return "".join(ra)


# =====================================================================
# BỔ SUNG 15/10/2026 (cô Lan: "ghép các dạng đã thấy giống, cùng dạng; các dạng thiếu làm bổ sung luôn")
# Bản TRẢ LỜI NGẮN (SA) / TRẮC NGHIỆM (MC) cùng chữ, cùng "Dang" với câu đã có.
# MC "chọn khẳng định đúng" -> SA "có bao nhiêu khẳng định đúng (sai)". Chân trị của MỌI khẳng định do Python
# TÍNH bằng toạ độ (điểm bất kì: thử ba bộ toạ độ ngẫu nhiên; có hình: toạ độ của hình), không gõ tay.
# CLAUDE THEM 15/10/2026 - co Lan duyet lai.
# =====================================================================
import re as _re5
from fractions import Fraction as _Fr5


class _Bt5:
    # Biểu thức vectơ: tex (LaTeX), f (môi trường -> số phức: vectơ (x; y) viết thành x + yi), loai: 'don' (một
    # vectơ), 'tich' (số nhân vectơ), 'tong' (tổng, hiệu).

    def __init__(self, tex, f, loai="don"):
        self.tex, self.f, self.loai = tex, f, loai


def _b5_vt(X, Y):
    return _Bt5(_vt(X, Y), lambda E: E[Y] - E[X])


def _b5_tu(t):
    return _Bt5(r"\overrightarrow{%s}" % t, lambda E: E[t])


_B5_0 = _Bt5(r"\overrightarrow{0}", lambda E: 0)


def _he5(k):
    k = _Fr5(k)
    if k == 1:
        return ""
    if k == -1:
        return "-"
    if k.denominator == 1:
        return str(k.numerator)
    return ("-" if k < 0 else "") + r"\dfrac{%d}{%d}" % (abs(k.numerator), k.denominator)


def _b5_nhan(k, x, ktex=None):
    """k.x; ktex: cách viết riêng của hệ số (vd \\left(2 + 3\\right))."""
    gt = float(_Fr5(k))
    vt = x.tex if x.loai == "don" else r"\left(%s\right)" % x.tex
    return _Bt5((_he5(k) if ktex is None else ktex) + vt, lambda E: gt * x.f(E), "tich")


def _b5_cong(*ds):
    """Tổng; số hạng là tổng (hiệu) thì đặt trong ngoặc để giữ đúng cách nhóm (tính kết hợp)."""
    def boc(d):
        return r"\left(%s\right)" % d.tex if d.loai == "tong" else d.tex
    tex = boc(ds[0])
    for d in ds[1:]:
        tex += (" - " + d.tex[1:]) if (d.loai != "tong" and d.tex.startswith("-")) else (" + " + boc(d))
    return _Bt5(tex, lambda E: sum(d.f(E) for d in ds), "tong")


def _b5_tru(x, y):
    vt = r"\left(%s\right)" % y.tex if (y.loai == "tong" or y.tex.startswith("-")) else y.tex
    return _Bt5(x.tex + " - " + vt, lambda E: x.f(E) - y.f(E), "tong")


def _b5_bang(l, r, envs):
    return all(abs(l.f(E) - r.f(E)) < 1e-9 for E in envs)


def _b5_env_diem(ten, rang_buoc=None, so=3):
    """Ba bộ toạ độ ngẫu nhiên cho các điểm 'bất kì'; rang_buoc(E) bổ sung điểm phụ thuộc (vd trung điểm)."""
    ra = []
    for _ in range(so):
        E = {t: complex(random.uniform(-9, 9), random.uniform(-9, 9)) for t in ten}
        if rang_buoc:
            rang_buoc(E)
        ra.append(E)
    return ra


def _b5_rut_diem(x, envs, uu_tien, ten_diem):
    """Viết gọn một biểu thức vectơ (điểm): vectơ-không, một vectơ, hai lần hoặc nửa một vectơ có tên trong hình.
    uu_tien: các cặp điểm ưu tiên (đã có trong khẳng định). Không gọn được thì giữ nguyên."""
    if x.loai == "don":
        return x.tex
    if _b5_bang(x, _B5_0, envs):
        return _B5_0.tex
    cap = list(uu_tien) + [(U, V) for U in ten_diem for V in ten_diem if U != V and (U, V) not in uu_tien]
    for k in ((1,) if x.loai == "tich" else (1, 2, _Fr5(1, 2))):
        for U, V in cap:
            w = _b5_nhan(k, _b5_vt(U, V)) if k != 1 else _b5_vt(U, V)
            if _b5_bang(x, w, envs):
                return w.tex
    return x.tex


def _b5_cap_trong(*ds):
    """Các cặp điểm (điểm đầu, điểm cuối) xuất hiện trong các biểu thức (đọc từ LaTeX)."""
    ra = []
    for d in ds:
        for m in _re5.finditer(r"\\overrightarrow\{([A-Z])([A-Z])\}", d.tex):
            if (m.group(1), m.group(2)) not in ra:
                ra.append((m.group(1), m.group(2)))
    return ra


def _b5_ly_so_sanh(l, r, gl, gr, bang):
    """Lí do đúng / sai sau khi đã viết gọn hai vế (gl, gr là LaTeX dạng gọn; trùng tex gốc nghĩa là không gọn hơn)."""
    if bang:
        if gl != l.tex and gr != r.tex:
            return r"both sides equal $%s$" % gl
        if gl != l.tex:
            return r"the left-hand side equals $%s$, which is exactly the right-hand side" % gl
        if gr != r.tex:
            return r"the right-hand side equals $%s$, which is exactly the left-hand side" % gr
        return r"$%s$ and $%s$ have the same direction and the same length" % (l.tex, r.tex)
    trai = (r"the left-hand side equals $%s$" % gl) if gl != l.tex else (r"the left-hand side is $%s$" % gl)
    phai = (r"the right-hand side equals $%s$" % gr) if gr != r.tex else (r"the right-hand side is $%s$" % gr)
    return trai + ", while " + phai + "; these two vectors are different"


def _b5_ly_diem(l, r, envs, ten_diem):
    """Lí do đúng / sai của khẳng định l = r (vectơ theo điểm): rút gọn hai vế rồi so sánh."""
    uu = _b5_cap_trong(l, r)
    gl, gr = _b5_rut_diem(l, envs, uu, ten_diem), _b5_rut_diem(r, envs, uu, ten_diem)
    return _b5_ly_so_sanh(l, r, gl, gr, _b5_bang(l, r, envs))


def _b5_to_hop(x, tu):
    """Viết x thành tổ hợp a.u + b.v + ... của các vectơ tự do (x tuyến tính)."""
    he = []
    for t in tu:
        E = {s: (1 if s == t else 0) for s in tu}
        he.append(_Fr5(x.f(E).real).limit_denominator(100))
    hang = [_b5_nhan(k, _b5_tu(t)) if k != 1 else _b5_tu(t) for k, t in zip(he, tu) if k != 0]
    if not hang:
        return _B5_0.tex
    return _b5_cong(*hang).tex if len(hang) > 1 else hang[0].tex


def _b5_ly_tu(l, r, envs, tu):
    gl, gr = _b5_to_hop(l, tu), _b5_to_hop(r, tu)
    return _b5_ly_so_sanh(l, r, gl, gr, _b5_bang(l, r, envs))


def _c4s_chon_bon(dung_ds, sai_ds):
    """Chọn bốn mục (số mục đúng t trong {1; 2; 3}); mục (tex, lí do) hoặc (tex, lí do, khoá): hai mục cùng khoá (vd
    cùng vế trái) không cùng xuất hiện, để khẳng định này không làm lộ khẳng định kia."""
    chuan = lambda ds: list({x[0]: (x[0], x[1], x[2] if len(x) > 2 else x[0]) for x in ds}.values())
    dung_ds, sai_ds = chuan(dung_ds), chuan(sai_ds)
    for _ in range(200):
        t = random.choice([x for x in (1, 2, 3) if x <= len(dung_ds) and 4 - x <= len(sai_ds)])
        random.shuffle(dung_ds)
        random.shuffle(sai_ds)
        khoa, ds = set(), []
        for nguon, can, la_dung in ((dung_ds, t, True), (sai_ds, 4 - t, False)):
            lay = 0
            for x in nguon:
                if lay < can and x[2] not in khoa:
                    ds.append(((x[0], x[1]), la_dung))
                    khoa.add(x[2])
                    lay += 1
        if len(ds) == 4:
            random.shuffle(ds)
            return ds
    raise ValueError("khong du khang dinh khac khoa")


def _c4s_dem(mo, dung_ds, sai_ds, dang, hinh=0, giai_mo=""):
    r"""Câu ĐẾM: bốn khẳng định (đúng có lí do, sai có lí do) lấy từ dung_ds / sai_ds: [(tex có $...$, lí do)].
    Số khẳng định đúng chọn trong {1; 2; 3}; hỏi số khẳng định đúng hoặc số khẳng định sai."""
    ds = _c4s_chon_bon(dung_ds, sai_ds)
    t = sum(1 for _, d in ds if d)
    hoi_dung = random.random() < 0.6
    dap = t if hoi_dung else 4 - t
    tu = r"\textbf{true}" if hoi_dung else r"\textbf{false}"
    debai = (mo + r" How many of the following statements are %s?\\ " % tu
             + r"\\ ".join("%d. %s" % (i + 1, x[0]) for i, (x, _) in enumerate(ds)))
    giai = giai_mo + r"\\ ".join(r"%d. %s is %s because %s." % (i + 1, x[0], "true" if d else "false", x[1])
                                for i, (x, d) in enumerate(ds))
    giai += r"\\ So $%d$ statements are %s." % (dap, tu)
    nhieu = [str(x) for x in (4 - dap, dap + 1, dap - 1, 0, 4, 1, 2, 3) if x != dap and 0 <= x <= 4]
    return MC_SA_answer_const(debai, str(dap), nhieu, giai, hinh, 0, dang)


def _c4s_phan_loai(cap, envs, ten_diem):
    """[(l, r)] -> (đúng, sai) dạng [(tex $l = r$, lí do)]."""
    dung, sai = [], []
    for l, r in cap:
        tex = r"$%s = %s$" % (l.tex, r.tex)
        (dung if _b5_bang(l, r, envs) else sai).append((tex, _b5_ly_diem(l, r, envs, ten_diem), l.tex))
    return dung, sai


_C4S_BO_DIEM = [("A", "B", "C", "D"), ("M", "N", "P", "Q"), ("D", "E", "F", "G"), ("I", "J", "K", "L"), ("X", "Y", "Z", "T")]


# ---------------------------------------------------------------------
# TH040_SA_A: quy tắc ba điểm (đếm khẳng định đúng)
# ---------------------------------------------------------------------
def L10_C4_B8_TH040_SA_A_01(socau, dang=2):
    r"""Trả lời ngắn - bản trả lời ngắn của TH040_MC_A (cùng Dang): với bốn điểm bất kì, cho bốn đẳng thức về tổng
    các vectơ (quy tắc ba điểm), hỏi có bao nhiêu đẳng thức đúng (sai). Chân trị tính bằng toạ độ ngẫu nhiên.

    CLAUDE THEM 15/10/2026 - co Lan duyet lai.
    """
    cau = ""
    for _ in range(socau):
        X, Y, Z, T = random.sample(random.choice(_C4S_BO_DIEM), 4)
        v = _b5_vt
        cap = [(_b5_cong(v(X, Y), v(Y, Z)), v(X, Z)), (_b5_cong(v(Y, X), v(X, Z)), v(Y, Z)),
               (_b5_cong(v(X, Y), v(Y, Z), v(Z, X)), _B5_0), (_b5_cong(v(X, Y), v(Y, Z), v(Z, T)), v(X, T)),
               (_b5_cong(v(Z, X), v(X, Y)), v(Z, Y)), (_b5_cong(v(X, Y), v(Y, T), v(T, Z)), v(X, Z)),
               (_b5_cong(v(X, Y), v(Y, Z)), v(Z, X)), (_b5_cong(v(Y, X), v(X, Z)), v(Z, Y)),
               (_b5_cong(v(X, Y), v(Y, Z), v(Z, T)), v(T, X)), (_b5_cong(v(X, Y), v(Y, Z), v(Z, X)), v(X, Z)),
               (_b5_cong(v(Z, X), v(X, Y)), v(Y, Z)), (_b5_cong(v(T, X), v(X, Y)), v(Y, T))]
        envs = _b5_env_diem([X, Y, Z, T])
        dung, sai = _c4s_phan_loai(cap, envs, [X, Y, Z, T])
        mo = r"Given four arbitrary points $%s$, $%s$, $%s$, $%s$." % tuple(sorted([X, Y, Z, T]))
        giai_mo = (r"Triangle rule: for any three points $%s$, $%s$, $%s$, $%s + %s = %s$.\\ "
                   % (X, Y, Z, _vt(X, Y), _vt(Y, Z), _vt(X, Z)))
        cau += _c4s_dem(mo, dung, sai, dang, 0, giai_mo)
    return cau


# ---------------------------------------------------------------------
# TH040_SA_B: quy tắc hình bình hành, có hình (đếm khẳng định đúng)
# ---------------------------------------------------------------------
def L10_C4_B8_TH040_SA_B_01(socau, dang=2):
    r"""Trả lời ngắn - bản trả lời ngắn của TH040_MC_B (cùng Dang): cho hình bình hành (hình chữ nhật, hình thoi, hình
    vuông) có hình vẽ; bốn đẳng thức dạng $\overrightarrow{XY} + \overrightarrow{XZ} = \ldots$; hỏi có bao nhiêu đẳng
    thức đúng (sai). Chân trị tính bằng toạ độ của hình.

    CLAUDE THEM 15/10/2026 - co Lan duyet lai.
    """
    cau = ""
    for _ in range(socau):
        H = _c4_chon_hinh("th040_sa_b", ["hbh", "hcn", "thoi", "vuong"])
        A, B, C, D = H["da_giac"]
        O = H["tam"]
        v = _b5_vt
        cap = []
        for X, U, W, T in ((A, B, D, C), (B, C, A, D), (C, D, B, A), (D, A, C, B)):
            l = _b5_cong(v(X, U), v(X, W))
            cap += [(l, v(X, T)), (l, v(U, W)), (l, v(W, U)), (l, v(T, X)), (l, _b5_nhan(2, v(X, O))),
                    (l, v(X, O)), (_b5_cong(v(X, U), v(X, T)), v(X, W))]
        envs = [{k: complex(*p) for k, p in H["P"].items()}]
        dung, sai = _c4s_phan_loai(cap, envs, list(H["P"]))
        giai_mo = (r"Parallelogram rule: if $%s$ is a parallelogram then $%s + %s = %s$.\\ "
                   % (A + B + C + D, _vt(A, B), _vt(A, D), _vt(A, C)))
        cau += _c4s_dem(H["mo"], dung, sai, dang, _c4_tikz(H), giai_mo)
    return cau


# ---------------------------------------------------------------------
# TH041_SA_A: hiệu hai vectơ, quy tắc trừ (đếm khẳng định đúng)
# ---------------------------------------------------------------------
def L10_C4_B8_TH041_SA_A_01(socau, dang=2):
    r"""Trả lời ngắn - bản trả lời ngắn của TH041_MC_A (cùng Dang): với ba điểm bất kì, bốn đẳng thức về hiệu hai
    vectơ (quy tắc trừ); hỏi có bao nhiêu đẳng thức đúng (sai). Chân trị tính bằng toạ độ ngẫu nhiên.

    CLAUDE THEM 15/10/2026 - co Lan duyet lai.
    """
    cau = ""
    for _ in range(socau):
        X, Y, Z = random.sample(random.choice(_C4S_BO_DIEM), 3)
        v = _b5_vt
        cap = [(_b5_tru(v(X, Y), v(X, Z)), v(Z, Y)), (_b5_tru(v(X, Y), v(X, Z)), v(Y, Z)),
               (_b5_tru(v(X, Y), v(Z, Y)), v(X, Z)), (_b5_tru(v(X, Y), v(Z, Y)), v(Z, X)),
               (_b5_tru(v(X, Z), v(Y, Z)), v(X, Y)), (_b5_tru(v(X, Z), v(Y, Z)), v(Y, X)),
               (_b5_tru(v(Y, X), v(Z, X)), v(Y, Z)), (_b5_tru(v(Y, X), v(Z, X)), v(Z, Y)),
               (_b5_tru(v(X, Y), v(X, Z)), _b5_cong(v(Z, X), v(X, Y))),
               (_b5_tru(v(X, Y), v(X, Z)), _b5_cong(v(X, Z), v(Y, X))),
               (_b5_tru(v(Z, X), v(Z, Y)), v(Y, X)), (_b5_tru(v(Z, X), v(Z, Y)), v(X, Y))]
        envs = _b5_env_diem([X, Y, Z])
        dung, sai = _c4s_phan_loai(cap, envs, [X, Y, Z])
        mo = r"Given three arbitrary points $%s$, $%s$, $%s$." % tuple(sorted([X, Y, Z]))
        giai_mo = (r"Subtraction rule: for any three points $%s$, $%s$, $%s$, $%s - %s = %s$.\\ "
                   % (X, Y, Z, _vt(X, Y), _vt(X, Z), _vt(Z, Y)))
        cau += _c4s_dem(mo, dung, sai, dang, 0, giai_mo)
    return cau


# ---------------------------------------------------------------------
# TH041_SA_B: vectơ đối trong hình bình hành / hình chữ nhật / hình thoi / hình vuông (có hình)
# ---------------------------------------------------------------------
def L10_C4_B8_TH041_SA_B_01(socau, dang=2):
    r"""Trả lời ngắn - bản trả lời ngắn của TH041_MC_B (cùng Dang): hình có tâm $O$ (hai đường chéo cắt nhau tại $O$),
    bốn khẳng định ``$\vec u + \vec w = \vec 0$'' hoặc ``$\vec u = -\vec w$''; hỏi có bao nhiêu khẳng định đúng (sai).
    Các cặp đưa ra đều có cùng độ dài (dễ nhầm); chân trị tính bằng toạ độ của hình.

    CLAUDE THEM 15/10/2026 - co Lan duyet lai.
    """
    cau = ""
    for _ in range(socau):
        H = _c4_chon_hinh("th041_sa_b", ["hbh", "hcn", "thoi", "vuong"])
        A, B, C, D = H["da_giac"]
        O = H["tam"]
        E = {k: complex(*p) for k, p in H["P"].items()}
        vts = [(A, B), (B, C), (C, D), (D, A), (B, A), (C, B), (D, C), (A, D)] + [(O, X) for X in (A, B, C, D)] + \
              [(X, O) for X in (A, B, C, D)]
        dung, sai = [], []
        for i, u in enumerate(vts):
            for w in vts[i + 1:]:
                a, b = E[u[1]] - E[u[0]], E[w[1]] - E[w[0]]
                if set(u) == set(w) or abs(abs(a) - abs(b)) > 1e-9:
                    continue
                if abs(a + b) < 1e-9:
                    ly = r"$%s$ and $%s$ are opposite vectors (same length, opposite directions)" % (_vt(*u), _vt(*w))
                elif abs(a - b) < 1e-9:
                    ly = r"$%s$ and $%s$ have the same direction, so they are not opposite vectors" % (_vt(*u), _vt(*w))
                else:
                    ly = r"$%s$ and $%s$ are not parallel, so they are not opposite vectors" % (_vt(*u), _vt(*w))
                tex = random.choice([r"$%s + %s = \overrightarrow{0}$" % (_vt(*u), _vt(*w)),
                                     r"$%s = -%s$" % (_vt(*u), _vt(*w))])
                (dung if abs(a + b) < 1e-9 else sai).append((tex, ly))
        dung.append((r"$%s + %s + %s + %s = \overrightarrow{0}$" % tuple(_vt(O, X) for X in (A, B, C, D)),
                     r"$%s + %s = \overrightarrow{0}$ and $%s + %s = \overrightarrow{0}$ ($%s$ is the midpoint of each diagonal)" % (_vt(O, A), _vt(O, C), _vt(O, B), _vt(O, D), O)))
        giai_mo = (r"Two opposite vectors have the same length and opposite directions; $\vec u + \vec w = \overrightarrow{0}$ if and only if $\vec u = -\vec w$.\\ ")
        cau += _c4s_dem(H["mo"], dung, sai, dang, _c4_tikz(H), giai_mo)
    return cau


# ---------------------------------------------------------------------
# TH042_SA_A: tính chất của phép cộng vectơ (đếm khẳng định đúng)
# ---------------------------------------------------------------------
def L10_C4_B8_TH042_SA_A_01(socau, dang=2):
    r"""Trả lời ngắn - bản trả lời ngắn của TH042_MC_A (cùng Dang): ba vectơ tuỳ ý, bốn đẳng thức (giao hoán, kết
    hợp, cộng với vectơ-không, cộng với vectơ đối; các đẳng thức sai là lỗi dấu, nhầm vectơ-không); hỏi có bao nhiêu
    đẳng thức đúng (sai). Chân trị tính bằng ba bộ vectơ ngẫu nhiên.

    CLAUDE THEM 15/10/2026 - co Lan duyet lai.
    """
    cau = ""
    for _ in range(socau):
        tu = random.choice([("a", "b", "c"), ("u", "v", "w"), ("x", "y", "z")])
        a, b, c = (_b5_tu(t) for t in tu)
        cap = [(_b5_cong(a, b), _b5_cong(b, a)), (_b5_cong(_b5_cong(a, b), c), _b5_cong(a, _b5_cong(b, c))),
               (_b5_cong(a, _B5_0), a), (_b5_cong(_b5_cong(a, b), c), _b5_cong(_b5_cong(a, c), b)),
               (_b5_tru(a, b), _b5_nhan(-1, _b5_tru(b, a))), (_b5_cong(a, _b5_tru(b, a)), b),
               (_b5_cong(a, _b5_nhan(-1, a)), _B5_0),
               (_b5_cong(a, b), _b5_tru(b, a)), (_b5_tru(a, b), _b5_tru(b, a)), (_b5_cong(a, _B5_0), _B5_0),
               (_b5_cong(_b5_cong(a, b), c), _b5_cong(a, _b5_tru(b, c))), (_b5_tru(a, _b5_cong(b, c)), _b5_cong(_b5_tru(a, b), c)),
               (_b5_cong(a, _b5_tru(b, a)), a), (_b5_tru(a, b), _b5_tru(a, _b5_nhan(-1, b)))]
        envs = [{t: complex(random.uniform(-9, 9), random.uniform(-9, 9)) for t in tu} for _ in range(3)]
        dung, sai = [], []
        for l, r in cap:
            (dung if _b5_bang(l, r, envs) else sai).append((r"$%s = %s$" % (l.tex, r.tex), _b5_ly_tu(l, r, envs, tu), l.tex))
        mo = r"Given three arbitrary vectors $%s$, $%s$, $%s$." % tuple(r"\overrightarrow{%s}" % t for t in tu)
        giai_mo = (r"Vector addition is commutative and associative; $\vec a + \overrightarrow{0} = \vec a$, $\vec a + \left(-\vec a\right) = \overrightarrow{0}$; group like vectors to simplify each side.\\ ")
        cau += _c4s_dem(mo, dung, sai, dang, 0, giai_mo)
    return cau


# ---------------------------------------------------------------------
# TH043_SA_A: độ dài của vectơ k.a
# ---------------------------------------------------------------------
def L10_C4_B9_TH043_SA_A_01(socau, dang=2):
    r"""Trả lời ngắn - bản trả lời ngắn của TH043_MC_A (cùng Dang: tích của một số với một vectơ, độ dài
    $\left|k\vec a\right| = \left|k\right|\cdot\left|\vec a\right|$): biết $\left|\vec a\right|$ tính độ dài $k\vec a$,
    hoặc biết $\vec b = k\vec a$ và $\left|\vec b\right|$ tính $\left|\vec a\right|$.

    CLAUDE THEM 15/10/2026 - co Lan duyet lai.
    """
    a, b = r"\overrightarrow{a}", r"\overrightarrow{b}"
    gt = []
    lan = 0
    while len(gt) < socau and lan < 500:
        lan += 1
        k = random.choice([-5, -4, -3, -2, 2, 3, 4, 5, _Fr5(1, 2), _Fr5(-1, 2), _Fr5(3, 2), _Fr5(-3, 2)])
        m = random.randint(2, 12)
        kieu = random.choice(["xuoi", "nguoc"])
        if kieu == "nguoc" and (abs(k) * m).denominator != 1:
            continue
        if (k, m, kieu) not in gt:
            gt.append((k, m, kieu))
    cau = ""
    for k, m, kieu in gt:
        n = abs(k) * m
        kt = _he5(k)
        if kieu == "xuoi":
            dap = n
            debai = (r"Given a vector $%s$ with $\left|%s\right| = %d$. What is the length of the vector $%s%s$?"
                     % (a, a, m, kt, a))
            giai = (r"$\left|%s%s\right| = \left|%s\right|\cdot\left|%s\right| = %s\cdot %d = %s$."
                    % (kt, a, kt, a, _xx4(float(abs(k)), 2), m, _xx4(float(n), 2)))
            ung = [_ml(2, m), _ml(1, float(k) * m), _ml(2, n + m), _ml(2, abs(n - m)), 2 * n]
        else:
            dap = _Fr5(m)
            debai = (r"Given two vectors $%s$, $%s$ such that $%s = %s%s$ and $\left|%s\right| = %s$. Find $\left|%s\right|$."
                     % (a, b, b, kt, a, b, _xx4(float(n), 2), a))
            giai = (r"$\left|%s\right| = \left|%s\right|\cdot\left|%s\right| = %s\left|%s\right|$, so $\left|%s\right| = %s : %s = %d$."
                    % (b, kt, a, _xx4(float(abs(k)), 2), a, a, _xx4(float(n), 2), _xx4(float(abs(k)), 2), m))
            ung = [_ml(2, n), _ml(2, float(n) * float(abs(k))), m + 1, m - 1, 2 * m]
        ds = _xx4(float(dap), 2)
        nhieu = [_xx4(float(x), 2) for x in ung if _xx4(float(x), 2) != ds and float(x) > 0]
        cau += MC_SA_answer_const(debai, ds, nhieu + ["%d" % (int(float(dap)) + j) for j in (1, 2, 3)], giai, 0, 0, dang)
    return cau


# ---------------------------------------------------------------------
# TH044_SA_A: tính chất phép nhân số với vectơ (đếm khẳng định đúng)
# ---------------------------------------------------------------------
def L10_C4_B9_TH044_SA_A_01(socau, dang=2):
    r"""Trả lời ngắn - bản trả lời ngắn của TH044_MC_A (cùng Dang): với hai số cụ thể $k$, $l$ và hai vectơ tuỳ ý,
    bốn đẳng thức (phân phối với cộng vectơ, với cộng số, kết hợp; các đẳng thức sai bỏ sót hệ số, sai dấu, nhầm
    cộng số thành nhân số); hỏi có bao nhiêu đẳng thức đúng (sai). Chân trị tính bằng ba bộ vectơ ngẫu nhiên.

    CLAUDE THEM 15/10/2026 - co Lan duyet lai.
    """
    cau = ""
    for _ in range(socau):
        k, l = random.sample([2, 3, 4, 5, -2, -3], 2)
        while k + l == 0:
            k, l = random.sample([2, 3, 4, 5, -2, -3], 2)
        a, b = _b5_tu("a"), _b5_tu("b")
        n = _b5_nhan
        kl_tex = r"\left(%d %s %d\right)" % (k, "+" if l > 0 else "-", abs(l))
        cap = [(n(k, _b5_cong(a, b)), _b5_cong(n(k, a), n(k, b))), (n(k, _b5_tru(a, b)), _b5_cong(n(k, a), n(-k, b))),
               (n(k + l, a, kl_tex), _b5_cong(n(k, a), n(l, a))), (n(k, n(l, a)), n(k * l, a)),
               (n(-k, _b5_tru(a, b)), _b5_cong(n(-k, a), n(k, b))),
               (n(k, _b5_cong(a, b)), _b5_cong(n(k, a), b)), (n(k, _b5_tru(a, b)), _b5_cong(n(k, a), n(k, b))),
               (n(k, _b5_tru(a, b)), _b5_tru(n(k, a), b)), (n(k, n(l, a)), n(k + l, a)),
               (n(k + l, a, kl_tex), n(k * l, a)), (n(-k, _b5_tru(a, b)), _b5_tru(n(-k, a), n(k, b)))]
        envs = [{t: complex(random.uniform(-9, 9), random.uniform(-9, 9)) for t in "ab"} for _ in range(3)]
        dung, sai = [], []
        for x, y in cap:
            (dung if _b5_bang(x, y, envs) else sai).append((r"$%s = %s$" % (x.tex, y.tex), _b5_ly_tu(x, y, envs, "ab"), x.tex))
        mo = r"Given two arbitrary vectors $\overrightarrow{a}$, $\overrightarrow{b}$."
        giai_mo = (r"For two numbers $k$, $l$ and two vectors $\vec a$, $\vec b$: $k\left(\vec a + \vec b\right) = k\vec a + k\vec b$; $\left(k + l\right)\vec a = k\vec a + l\vec a$; $k\left(l\vec a\right) = \left(kl\right)\vec a$.\\ ")
        cau += _c4s_dem(mo, dung, sai, dang, 0, giai_mo)
    return cau


# ---------------------------------------------------------------------
# B10_TH052_SA_B (trước 19/11/2026 là B9_TH046_SA_A): ba điểm thẳng hàng - tìm k để AB = k.AC (toạ độ)
# ---------------------------------------------------------------------
def L10_C4_B10_TH052_SA_B_01(socau, dang=2):
    r"""Trả lời ngắn - bản trả lời ngắn của B10_TH052_MC_B (cùng Dang): cho toạ độ ba điểm thẳng hàng, tìm số $k$ sao
    cho $\overrightarrow{AB} = k\overrightarrow{AC}$ (từ đó suy ra ba điểm thẳng hàng). $k$ nguyên hoặc nửa nguyên.

    CLAUDE THEM 15/10/2026 - co Lan duyet lai.
    """
    gt = []
    lan = 0
    while len(gt) < socau and lan < 2000:
        lan += 1
        k = random.choice([2, 3, -2, -3, 4, -1, _Fr5(1, 2), _Fr5(-1, 2), _Fr5(3, 2), _Fr5(-3, 2)])
        xa, ya = random.randint(-5, 5), random.randint(-5, 5)
        q = _Fr5(k).denominator
        ux, uy = q * random.randint(-3, 3), q * random.randint(-3, 3)
        if (ux, uy) == (0, 0):
            continue
        xc, yc = xa + ux, ya + uy
        xb, yb = xa + int(k * ux), ya + int(k * uy)
        if max(abs(xb), abs(yb), abs(xc), abs(yc)) > 12:
            continue
        w = (xa, ya, xb, yb, xc, yc)
        if w not in gt:
            gt.append(w)
    cau = ""
    for xa, ya, xb, yb, xc, yc in gt:
        ab, ac = (xb - xa, yb - ya), (xc - xa, yc - ya)
        k = _Fr5(ab[0], ac[0]) if ac[0] else _Fr5(ab[1], ac[1])
        debai = (r"In the coordinate plane $Oxy$, given three points $A%s$, $B%s$, $C%s$. Find the real number $k$ such that $\overrightarrow{AB} = k\overrightarrow{AC}$." % (_toado(xa, ya), _toado(xb, yb), _toado(xc, yc)))
        giai = (r"$\overrightarrow{AB} = %s$, $\overrightarrow{AC} = %s$. Since $%s = %s\cdot\left(%d\right)$ and $%s = %s\cdot\left(%d\right)$, $\overrightarrow{AB} = %s\overrightarrow{AC}$, i.e. $k = %s$ (the points $A$, $B$, $C$ are collinear)."
                % (_toado(*ab), _toado(*ac), ab[0], _xx4(float(k), 2), ac[0], ab[1], _xx4(float(k), 2), ac[1],
                   _he5(k) if k not in (1, -1) else str(k), _xx4(float(k), 2)))
        dap = _xx4(float(k), 2)
        ung = [_ml(4, _xx4(float(1 / k), 2)), _ml(80, _xx4(-float(k), 2)), _xx4(float(k) + 1, 2), _xx4(float(k) - 1, 2)]
        cau += MC_SA_answer_const(debai, dap, ung, giai, 0, 0, dang)
    return cau


# ---------------------------------------------------------------------
# TH047_SA_A: đẳng thức vectơ về trung điểm (đếm khẳng định đúng)
# ---------------------------------------------------------------------
def L10_C4_B9_TH047_SA_A_01(socau, dang=2):
    r"""Trả lời ngắn - bản trả lời ngắn của TH047_MC_A (cùng Dang): $J$ là trung điểm của $XY$, $N$ là điểm bất kì;
    bốn đẳng thức vectơ; hỏi có bao nhiêu đẳng thức đúng (sai). Chân trị tính bằng toạ độ ngẫu nhiên ($J$ là trung
    điểm).

    CLAUDE THEM 15/10/2026 - co Lan duyet lai.
    """
    cau = ""
    for _ in range(socau):
        X, Y, J, N = random.choice([("A", "B", "I", "M"), ("M", "N", "I", "O"), ("X", "Y", "J", "N"), ("P", "Q", "K", "M"),
                                    ("E", "F", "I", "S")])
        v = _b5_vt
        cap = [(_b5_cong(v(N, X), v(N, Y)), _b5_nhan(2, v(N, J))), (_b5_cong(v(J, X), v(J, Y)), _B5_0),
               (v(X, J), v(J, Y)), (v(X, Y), _b5_nhan(2, v(X, J))), (v(X, Y), _b5_nhan(2, v(J, Y))),
               (v(J, X), _b5_nhan(_Fr5(-1, 2), v(X, Y))),
               (_b5_cong(v(N, X), v(N, Y)), v(N, J)), (_b5_cong(v(N, X), v(N, Y)), _b5_nhan(2, v(J, N))),
               (v(J, X), v(J, Y)), (v(X, Y), _b5_nhan(2, v(J, X))), (_b5_cong(v(J, X), v(J, Y)), v(X, Y)),
               (_b5_tru(v(N, X), v(N, Y)), _b5_nhan(2, v(N, J))), (v(J, X), _b5_nhan(_Fr5(1, 2), v(X, Y)))]

        def rb(E):
            E[J] = (E[X] + E[Y]) / 2
        envs = _b5_env_diem([X, Y, N], rb)
        dung, sai = _c4s_phan_loai(cap, envs, [X, Y, J, N])
        mo = r"Let $%s$ be the midpoint of segment $%s$ and $%s$ an arbitrary point." % (J, X + Y, N)
        giai_mo = (r"$%s$ is the midpoint of $%s$, so $%s + %s = \overrightarrow{0}$ and for every point $%s$: $%s + %s = 2%s$.\\ " % (J, X + Y, _vt(J, X), _vt(J, Y), N, _vt(N, X), _vt(N, Y), _vt(N, J)))
        cau += _c4s_dem(mo, dung, sai, dang, 0, giai_mo)
    return cau


# ---------------------------------------------------------------------
# NB038_SA_A: vectơ bằng nhau trong hình (đếm đẳng thức đúng)
# ---------------------------------------------------------------------
def L10_C4_B7_NB038_SA_A_01(socau, dang=2):
    r"""Trả lời ngắn - bản trả lời ngắn của NB038_MC_A (cùng Dang: nhận ra hai vectơ bằng nhau trong hình): bốn đẳng
    thức $\overrightarrow{XY} = \overrightarrow{ZT}$ theo hình (kho hình xoay vòng như NB038_MC_A_02); hỏi có bao nhiêu
    đẳng thức đúng (sai). Các đẳng thức sai là cặp dễ nhầm: cùng độ dài nhưng ngược hướng, cùng hướng nhưng khác độ
    dài, cùng độ dài nhưng không cùng phương.

    CLAUDE THEM 15/10/2026 - co Lan duyet lai.
    """
    cau = ""
    so = 0
    while so < socau:
        H = _c4_chon_hinh("nb038_sa_a")
        vts = _c4_tat_ca_vt(H)
        do = lambda w: math.hypot(*_c4_v(H, *w))
        dung, sai = [], []
        for i, u in enumerate(vts):
            for w in vts[i + 1:]:
                if set(u) == set(w):
                    continue
                a, b = _c4_v(H, *u), _c4_v(H, *w)
                cung_do = abs(do(u) - do(w)) < 1e-7
                tex = r"$%s = %s$" % (_vt(*u), _vt(*w))
                if _c4_bang(a, b):
                    dung.append((tex, r"$%s$ and $%s$ have the same direction and the same length" % (_vt(*u), _vt(*w))))
                elif cung_do and _c4_cp(a, b):
                    sai.append((tex, r"$%s$ and $%s$ have opposite directions" % (_vt(*u), _vt(*w))))
                elif _c4_ch(a, b):
                    sai.append((tex, r"$%s$ and $%s$ have the same direction but different lengths" % (_vt(*u), _vt(*w))))
                elif cung_do and not _c4_cp(a, b):
                    sai.append((tex, r"$%s$ and $%s$ have the same length but are not parallel" % (_vt(*u), _vt(*w))))
        if len(dung) < 3 or len(sai) < 3:
            continue
        so += 1
        cau += _c4s_dem(H["mo"], dung, sai, dang, _c4_tikz(H),
                        r"Two vectors are equal when they have the same direction and the same magnitude.\\ ")
    return cau


# ---------------------------------------------------------------------
# TH059_SA_A: tính chất của tích vô hướng (đếm khẳng định đúng)
# ---------------------------------------------------------------------
def _c4s_tvh_kho(k):
    """Kho khẳng định về tích vô hướng: (tex, hàm kiểm tra trên ba vectơ (số phức), lí do)."""
    a, b, c = r"\overrightarrow{a}", r"\overrightarrow{b}", r"\overrightarrow{c}"
    d = lambda u, v: (u.conjugate() * v).real
    return [
        (r"$%s\cdot %s = %s\cdot %s$" % (a, b, b, a), lambda A, B, C: (d(A, B), d(B, A)),
         r"the dot product is commutative"),
        (r"$%s\cdot\left(%s + %s\right) = %s\cdot %s + %s\cdot %s$" % (a, b, c, a, b, a, c),
         lambda A, B, C: (d(A, B + C), d(A, B) + d(A, C)), r"the dot product is distributive over vector addition"),
        (r"$%s\cdot\left(%s - %s\right) = %s\cdot %s - %s\cdot %s$" % (a, b, c, a, b, a, c),
         lambda A, B, C: (d(A, B - C), d(A, B) - d(A, C)), r"the dot product is distributive over vector subtraction"),
        (r"$\left(%d%s\right)\cdot %s = %d\left(%s\cdot %s\right)$" % (k, a, b, k, a, b),
         lambda A, B, C: (d(k * A, B), k * d(A, B)), r"$\left(k\vec a\right)\cdot\vec b = k\left(\vec a\cdot\vec b\right)$"),
        (r"$%s^{2} = \left|%s\right|^{2}$" % (a, a), lambda A, B, C: (d(A, A), abs(A) ** 2),
         r"the scalar square of a vector equals the square of its length"),
        (r"$\left(%s + %s\right)\cdot\left(%s - %s\right) = \left|%s\right|^{2} - \left|%s\right|^{2}$" % (a, b, a, b, a, b),
         lambda A, B, C: (d(A + B, A - B), abs(A) ** 2 - abs(B) ** 2),
         r"expanding the left-hand side gives $\vec a^{2} - \vec a\cdot\vec b + \vec b\cdot\vec a - \vec b^{2} = \left|\vec a\right|^{2} - \left|\vec b\right|^{2}$"),
        (r"$%s\cdot %s = -%s\cdot %s$" % (a, b, b, a), lambda A, B, C: (d(A, B), -d(B, A)),
         r"$\vec a\cdot\vec b = \vec b\cdot\vec a$, so the two sides are equal only when $\vec a\cdot\vec b = 0$"),
        (r"$%s\cdot\left(%s - %s\right) = %s\cdot %s + %s\cdot %s$" % (a, b, c, a, b, a, c),
         lambda A, B, C: (d(A, B - C), d(A, B) + d(A, C)), r"in fact $\vec a\cdot\left(\vec b - \vec c\right) = \vec a\cdot\vec b - \vec a\cdot\vec c$"),
        (r"$\left(%d%s\right)\cdot\left(%d%s\right) = %d\left(%s\cdot %s\right)$" % (k, a, k, b, k, a, b),
         lambda A, B, C: (d(k * A, k * B), k * d(A, B)), r"the left-hand side equals $%d\left(\vec a\cdot\vec b\right)$" % (k * k)),
        (r"$%s^{2} = \left|%s\right|$" % (a, a), lambda A, B, C: (d(A, A), abs(A)),
         r"$\vec a^{2} = \left|\vec a\right|^{2}$, not $\left|\vec a\right|$"),
        (r"$\left(%s + %s\right)\cdot\left(%s - %s\right) = \left|%s\right|^{2} + \left|%s\right|^{2}$" % (a, b, a, b, a, b),
         lambda A, B, C: (d(A + B, A - B), abs(A) ** 2 + abs(B) ** 2),
         r"the left-hand side equals $\left|\vec a\right|^{2} - \left|\vec b\right|^{2}$"),
        (r"$%s\cdot %s = \left|%s\right|\cdot\left|%s\right|$" % (a, b, a, b), lambda A, B, C: (d(A, B), abs(A) * abs(B)),
         r"$\vec a\cdot\vec b = \left|\vec a\right|\cdot\left|\vec b\right|\cdot\cos\left(\vec a, \vec b\right)$, which equals $\left|\vec a\right|\cdot\left|\vec b\right|$ only when the two vectors have the same direction"),
        (r"$\left(%s + %s\right)^{2} = \left|%s\right|^{2} + \left|%s\right|^{2}$" % (a, b, a, b),
         lambda A, B, C: (d(A + B, A + B), abs(A) ** 2 + abs(B) ** 2),
         r"$\left(\vec a + \vec b\right)^{2} = \left|\vec a\right|^{2} + 2\vec a\cdot\vec b + \left|\vec b\right|^{2}$"),
    ]


def L10_C4_B11_TH059_SA_A_01(socau, dang=2):
    r"""Trả lời ngắn - bản trả lời ngắn của TH059_MC_A (cùng Dang: tính chất của tích vô hướng): bốn đẳng thức với ba
    vectơ tuỳ ý; hỏi có bao nhiêu đẳng thức đúng (sai). Chân trị tính bằng ba bộ vectơ ngẫu nhiên.

    CLAUDE THEM 15/10/2026 - co Lan duyet lai.
    """
    cau = ""
    for _ in range(socau):
        k = random.choice([2, 3, 4, 5, -2, -3])
        envs = [tuple(complex(random.uniform(-9, 9), random.uniform(-9, 9)) for _ in range(3)) for _ in range(3)]
        dung, sai = [], []
        for tex, f, ly in _c4s_tvh_kho(k):
            ok = all(abs(f(*E)[0] - f(*E)[1]) < 1e-7 for E in envs)
            (dung if ok else sai).append((tex, ly))
        mo = r"Given three arbitrary vectors $\overrightarrow{a}$, $\overrightarrow{b}$, $\overrightarrow{c}$."
        cau += _c4s_dem(mo, dung, sai, dang)
    return cau


# ---------------------------------------------------------------------
# NB049_SA_A, TH050_SA_A: toạ độ của vectơ
# ---------------------------------------------------------------------
def L10_C4_B10_NB049_SA_A_01(socau, dang=2):
    r"""Trả lời ngắn - bản trả lời ngắn của NB049_MC_A (cùng Dang: nhận ra toạ độ của vectơ trong hệ trục): cho
    $\vec u = x\vec i + y\vec j$ hỏi hoành độ (tung độ) của $\vec u$, hoặc cho $\vec u = \left(x; y\right)$ viết
    $\vec u = m\vec i + n\vec j$ hỏi $m$ (hoặc $n$).

    CLAUDE THEM 15/10/2026 - co Lan duyet lai.
    """
    gt = []
    while len(gt) < socau:
        x, y = random.randint(-9, 9), random.randint(-9, 9)
        if x == 0 and y == 0:
            continue
        w = (x, y, random.choice(["ij_hd", "ij_td", "td_m", "td_n"]))
        if w not in gt:
            gt.append(w)
    cau = ""
    for x, y, kieu in gt:
        u = r"\overrightarrow{u}"
        if kieu.startswith("ij"):
            hoi = "x-coordinate" if kieu == "ij_hd" else "y-coordinate"
            dap = x if kieu == "ij_hd" else y
            debai = (r"In the coordinate plane $Oxy$ with unit vectors $\overrightarrow{i}$, $\overrightarrow{j}$, given the vector $%s = %s$. Find the \textbf{%s} of the vector $%s$." % (u, _bt_ij(x, y), hoi, u))
            giai = r"$%s = %s$ so $%s = %s$, and the %s of $%s$ is $%d$." % (u, _bt_ij(x, y), u, _toado(x, y), hoi, u, dap)
        else:
            dap = x if kieu == "td_m" else y
            debai = (r"In the coordinate plane $Oxy$ with unit vectors $\overrightarrow{i}$, $\overrightarrow{j}$, given the vector $%s = %s$. Suppose $%s = m\overrightarrow{i} + n\overrightarrow{j}$. Find $%s$."
                     % (u, _toado(x, y), u, "m" if kieu == "td_m" else "n"))
            giai = (r"$%s = %s$ means $%s = %s$, so $m = %d$, $n = %d$." % (u, _toado(x, y), u, _bt_ij(x, y), x, y))
        ung = [_ml(1, y if dap == x else x), _ml(80, -dap), dap + 1, dap - 1, dap + 2, dap - 2]
        cau += MC_SA_answer_const(debai, str(dap), [str(t) for t in ung], giai, 0, 0, dang)
    return cau


def L10_C4_B10_TH050_SA_A_01(socau, dang=2):
    r"""Trả lời ngắn - bản trả lời ngắn của TH050_MC_A (cùng Dang: toạ độ vectơ $\overrightarrow{AB}$ từ toạ độ hai
    điểm): hỏi hoành độ hoặc tung độ của $\overrightarrow{AB}$.

    CLAUDE THEM 15/10/2026 - co Lan duyet lai.
    """
    gt = []
    while len(gt) < socau:
        w = tuple(random.randint(-6, 6) for _ in range(4)) + (random.choice(["x-coordinate", "y-coordinate"]),)
        if w[:2] != w[2:4] and w not in gt:
            gt.append(w)
    cau = ""
    for xa, ya, xb, yb, hoi in gt:
        dx, dy = xb - xa, yb - ya
        dap = dx if hoi == "x-coordinate" else dy
        debai = (r"In the coordinate plane $Oxy$, given two points $A%s$ and $B%s$. Find the \textbf{%s} of the vector $\overrightarrow{AB}$." % (_toado(xa, ya), _toado(xb, yb), hoi))
        giai = (r"$\overrightarrow{AB} = \left(x_B - x_A;\ y_B - y_A\right) = \left(%d - \left(%d\right);\ %d - \left(%d\right)\right) = %s$. So the %s of $\overrightarrow{AB}$ is $%d$." % (xb, xa, yb, ya, _toado(dx, dy), hoi, dap))
        ung = [_ml(1, (xa - xb) if hoi == "x-coordinate" else (ya - yb)), _ml(1, (xa + xb) if hoi == "x-coordinate" else (ya + yb)),
               _ml(5, dy if hoi == "x-coordinate" else dx), dap + 1, dap - 1, dap + 2]
        cau += MC_SA_answer_const(debai, str(dap), [str(t) for t in ung], giai, 0, 0, dang)
    return cau


def L10_C4_B10_TH050_MC_B_01(socau, dang=1):
    r"""Trắc nghiệm cùng dạng với TH050_SA_B_01 (toạ độ đỉnh thứ tư của hình bình hành, hỏi hoành độ): gọi lại hàm SA
    với dang=1.

    CLAUDE THEM 15/10/2026 - co Lan duyet lai.
    """
    return L10_C4_B10_TH050_SA_B_01(socau, dang)


def L10_C4_B10_VD054_MC_B_01(socau, dang=1):
    r"""Trắc nghiệm cùng dạng với VD054_SA_B_01 (độ dài trung tuyến theo toạ độ): gọi lại hàm SA với dang=1.

    CLAUDE THEM 15/10/2026 - co Lan duyet lai.
    """
    return L10_C4_B10_VD054_SA_B_01(socau, dang)


# ---------------------------------------------------------------------
# NB057_SA_A, TH057_SA_A, TH057_SA_B: góc giữa hai vectơ trên hình (đáp số là số đo độ)
# ---------------------------------------------------------------------
def L10_C4_B11_NB057_SA_A_01(socau, dang=2):
    r"""Trả lời ngắn - bản trả lời ngắn của NB057_MC_A_01 (cùng cặp vectơ chung điểm đầu, tam giác đều).
    CLAUDE THEM 15/10/2026 - co Lan duyet lai."""
    CAP = [("AB", "AC"), ("BA", "BC"), ("CA", "CB"), ("HB", "HC"),
           ("HA", "HB"), ("HC", "HA"), ("BC", "BA"), ("AC", "AB")]
    return _cau_goc_vecto(socau, dang, _TG_DEU, _hinh_tg_deu_H(), _TEN_TG, CAP, _GOC_TG, tra_loi_ngan=True)


def L10_C4_B11_NB057_SA_A_02(socau, dang=2):
    r"""Trả lời ngắn - bản trả lời ngắn của NB057_MC_A_02 (chung điểm đầu, hình vuông).
    CLAUDE THEM 15/10/2026 - co Lan duyet lai."""
    CAP = [("AB", "AD"), ("AB", "AC"), ("DA", "DB"), ("BA", "BD"),
           ("CB", "CD"), ("OA", "OB"), ("OA", "OC"), ("CA", "CD")]
    return _cau_goc_vecto(socau, dang, _HV, _hinh_hv_O(), _TEN_HV, CAP, _GOC_HV, tra_loi_ngan=True)


def L10_C4_B11_TH057_SA_A_01(socau, dang=2):
    r"""Trả lời ngắn - bản trả lời ngắn của TH057_MC_A_01 (không chung điểm đầu, tam giác đều).
    CLAUDE THEM 15/10/2026 - co Lan duyet lai."""
    CAP = [("AB", "BC"), ("AB", "CA"), ("BC", "CA"), ("AH", "BC"),
           ("AB", "HC"), ("HA", "BC"), ("BH", "CA"), ("AC", "HB")]
    return _cau_goc_vecto(socau, dang, _TG_DEU, _hinh_tg_deu_H(), _TEN_TG, CAP, _GOC_TG, tra_loi_ngan=True)


def L10_C4_B11_TH057_SA_A_02(socau, dang=2):
    r"""Trả lời ngắn - bản trả lời ngắn của TH057_MC_A_02 (không chung điểm đầu, hình vuông).
    CLAUDE THEM 15/10/2026 - co Lan duyet lai."""
    CAP = [("AB", "CD"), ("AB", "DC"), ("AC", "BD"), ("AB", "CA"),
           ("AD", "CB"), ("AB", "BD"), ("AO", "BC"), ("DO", "AB")]
    return _cau_goc_vecto(socau, dang, _HV, _hinh_hv_O(), _TEN_HV, CAP, _GOC_HV, tra_loi_ngan=True)


def L10_C4_B11_TH057_SA_B_01(socau, dang=2):
    r"""Trả lời ngắn - bản trả lời ngắn của TH057_MC_B_01 (chung điểm cuối, tam giác đều).
    CLAUDE THEM 15/10/2026 - co Lan duyet lai."""
    CAP = [("AB", "CB"), ("BA", "CA"), ("AC", "BC"), ("AH", "BH"),
           ("BH", "CH"), ("AB", "HB"), ("HC", "AC"), ("CH", "AH")]
    return _cau_goc_vecto(socau, dang, _TG_DEU, _hinh_tg_deu_H(), _TEN_TG, CAP, _GOC_TG, tra_loi_ngan=True)


def L10_C4_B11_TH057_SA_B_02(socau, dang=2):
    r"""Trả lời ngắn - bản trả lời ngắn của TH057_MC_B_02 (chung điểm cuối, hình vuông).
    CLAUDE THEM 15/10/2026 - co Lan duyet lai."""
    CAP = [("AB", "CB"), ("AC", "BC"), ("AC", "DC"), ("BD", "AD"),
           ("AB", "DB"), ("AO", "CO"), ("AO", "BO"), ("DC", "BC")]
    return _cau_goc_vecto(socau, dang, _HV, _hinh_hv_O(), _TEN_HV, CAP, _GOC_HV, tra_loi_ngan=True)


# =====================================================================
# 16/10/2026 - BAI 7 BO SUNG theo cau mau co Lan gui (co Lan duyet ke hoach):
#   NB037_MC_E_01/_02 (chi MC - ngoai le): dien khuyet dinh nghia / ki hieu, diem dau, diem cuoi cua vecto.
#   NB037_MC_A_03, NB037_SA_A_02: ba, bon diem thang hang THEO THU TU -> cap vecto cung huong / nguoc huong.
#   NB037_MC_F / SA_F: dem so diem D thoa mot dieu kien ve vecto (vo so / 0 / 1 / 2); SA chi dung truong hop huu han.
# Moi de: ten diem, menh de, dieu kien chon ngau nhien.
# =====================================================================

_B7_TEN_DIEM = ["ABCD", "MNPQ", "EFGH", "IJKL", "ABCE", "DEFG", "MNPK", "XYZT"]


def _b7_hai_ten():
    return random.sample(list("ABCDEFGHIKMNPQ"), 2)


# ---------------------------------------------------------------- E: dien khuyet dinh nghia, ki hieu
def _b7_dinh_nghia():
    """Kho mệnh đề điền khuyết; tên điểm ngẫu nhiên. Mỗi phần tử: (câu dẫn, đáp án, [nhiễu], lời giải)."""
    X, Y, Z = random.sample(list("ABCDEFGHIKMNPQ"), 3)
    xy, yx = _vt(X, Y), _vt(Y, X)
    return [
        (r"A vector is a line segment", "that has a direction",
         [_ml(6, "that has a positive and a negative direction"), _ml(6, "that has two endpoints"), _ml(6, "of length $1$"), _ml(6, "that is horizontal")],
         "A vector is a directed line segment, that is, of its two endpoints it is specified which is the initial point and which is the terminal point."),
        (r"The line of action of the vector $%s$ ($%s \ne %s$) is" % (xy, X, Y), r"the line $%s$" % (X + Y),
         [_ml(6, r"the segment $%s$" % (X + Y)), _ml(3, r"the length of the segment $%s$" % (X + Y)), _ml(6, r"tia $%s$" % (X + Y)), _ml(6, r"the point $%s$" % Y)],
         r"The line through the initial point and the terminal point of a vector is called its line of action; the line of action of $%s$ is the line $%s$." % (xy, X + Y)),
        (r"The length of the vector $%s$ is" % xy, r"the length of the segment $%s$" % (X + Y),
         [_ml(6, r"the line $%s$" % (X + Y)), _ml(6, r"tia $%s$" % (Y + X)), _ml(3, r"the vector $%s$" % yx), _ml(6, r"the number $1$")],
         r"The length of a vector is the distance between its initial point and its terminal point: $\left|%s\right| = %s$." % (xy, X + Y)),
        (r"Two vectors are called parallel (collinear) if", "their lines of action are parallel or coincide",
         [_ml(2, "they have the same length"), _ml(2, "their lines of action are perpendicular"), _ml(2, "they have the same initial point"), _ml(2, "their lines of action intersect")],
         "By definition, two vectors are parallel if their lines of action are parallel or coincide."),
        (r"If two vectors are parallel, then", "they have the same direction or opposite directions",
         [_ml(2, "they always have the same direction"), _ml(2, "they have the same length"), _ml(2, "they are equal"), _ml(2, "their lines of action always coincide")],
         "If two vectors are parallel, they can only have the same direction or opposite directions."),
        (r"If two vectors have the same direction, then", "they are parallel",
         [_ml(2, "they are equal"), _ml(2, "they have the same length"), _ml(2, "their lines of action are perpendicular"), _ml(2, "they have the same terminal point")],
         "Two vectors with the same direction must first be parallel (their lines of action are parallel or coincide)."),
        (r"The zero vector is the vector", "whose initial point and terminal point coincide",
         [_ml(6, "of length $1$"), _ml(6, "that has no line of action"), _ml(6, "whose initial point is the origin"), _ml(6, "that is not parallel to any vector")],
         r"The vector whose initial point and terminal point coincide is called the zero vector, denoted $\overrightarrow{0}$."),
        (r"Three distinct points $%s$, $%s$, $%s$ are collinear if and only if the vectors $%s$ and $%s$ are" % (X, Y, Z, xy, _vt(X, Z)),
         "collinear",
         ["same direction", "opposite direction", "of the same length", "are equal"],
         r"$%s$, $%s$, $%s$ are collinear if and only if $%s$ and $%s$ have the same line of action, that is, they are parallel (with the same direction or opposite directions)."
         % (X, Y, Z, xy, _vt(X, Z))),
        (r"The two vectors $%s$ and $%s$" % (xy, yx), "have the same length and opposite directions",
         ["are equal", "same direction", "have different lengths", "not collinear"],
         r"$%s$ and $%s$ have the same line of action $%s$ and the same length $%s$ but opposite directions." % (xy, yx, X + Y, X + Y)),
    ]


def L10_C4_B7_NB037_MC_E_01(socau, dang=1):
    r"""Điền khuyết định nghĩa: vectơ là đoạn thẳng có hướng; giá, độ dài, cùng phương, vectơ-không. Mệnh đề và ba
    phương án nhiễu chọn ngẫu nhiên từ kho (theo câu mẫu cô Lan gửi 16/10/2026: "Véc-tơ là một đoạn thẳng ...").

    CLAUDE THEM 16/10/2026 - chi co MC (ban SA dap so luon 1, vo ly); co Lan duyet ke hoach; co Lan duyet lai."""
    cau = ""
    for mo, dung, sai, ly in random.sample(_b7_dinh_nghia(), min(socau, 9)):
        cau += MC_SA_answer_text(mo, dung, random.sample(sai, 3), ly, 0, 0, dang)
    return cau


def L10_C4_B7_NB037_MC_E_02(socau, dang=1):
    r"""Kí hiệu vectơ: vectơ có điểm đầu $X$, điểm cuối $Y$ kí hiệu thế nào; hoặc cho $\overrightarrow{XY}$, hỏi điểm đầu /
    điểm cuối / độ dài kí hiệu thế nào. Tên điểm ngẫu nhiên (theo câu mẫu cô Lan gửi).

    CLAUDE THEM 16/10/2026 - chi co MC; co Lan duyet lai."""
    cau = ""
    for _ in range(socau):
        X, Y = _b7_hai_ten()
        kieu = random.choice(["ki_hieu", "dau", "cuoi", "do_dai"])
        if kieu == "ki_hieu":
            de = r"The vector with initial point $%s$ and terminal point $%s$ is denoted by" % (X, Y)
            dung = "$%s$" % _vt(X, Y)
            sai = ["$%s$" % (X + Y), "$%s$" % _vt(Y, X), r"$\left|%s\right|$" % _vt(X, Y)]
            ly = r"The vector with initial point $%s$ and terminal point $%s$ is denoted by $%s$." % (X, Y, _vt(X, Y))
        elif kieu in ("dau", "cuoi"):
            de = r"The %s point of the vector $%s$ is" % ("initial" if kieu == "dau" else "terminal", _vt(X, Y))
            dung = "the point $%s$" % (X if kieu == "dau" else Y)
            sai = ["the point $%s$" % (Y if kieu == "dau" else X), "the midpoint of the segment $%s$" % (X + Y),
                   "the line $%s$" % (X + Y)]
            ly = r"The vector $%s$ has initial point $%s$ and terminal point $%s$." % (_vt(X, Y), X, Y)
        else:
            de = r"The length of the vector $%s$ is denoted by" % _vt(X, Y)
            dung = r"$\left|%s\right|$" % _vt(X, Y)
            sai = ["$%s$" % _vt(X, Y), "$%s$" % _vt(Y, X), r"$-%s$" % _vt(X, Y)]
            ly = r"The length of the vector $%s$ is denoted by $\left|%s\right|$, and $\left|%s\right| = %s$." % (
                _vt(X, Y), _vt(X, Y), _vt(X, Y), X + Y)
        cau += MC_SA_answer_text(de, dung, sai, ly, 0, 0, dang)
    return cau


# ---------------------------------------------------------------- A: diem thang hang theo thu tu
def _b7_thang_hang():
    """n điểm thẳng hàng theo thứ tự trên đường thẳng: trả về (tên các điểm, mô tả, danh sách cặp (u, w, cùng hướng))."""
    n = random.choice([3, 3, 4])
    ten = list(random.choice(_B7_TEN_DIEM))[:n]
    if random.random() < 0.3:
        ten = ten[::-1] if n == 3 else ten
    vi_tri = {t: i for i, t in enumerate(ten)}
    vts = [(p, q) for p in ten for q in ten if p != q]
    cap = []
    for i, u in enumerate(vts):
        for w in vts[i + 1:]:
            if set(u) == set(w):              # cung mot doan (AB va BA): qua de
                continue
            hu = vi_tri[u[1]] > vi_tri[u[0]]
            hw = vi_tri[w[1]] > vi_tri[w[0]]
            cap.append((u, w, hu == hw))
    if n == 3:
        mo = r"Given three points $%s$, $%s$, $%s$ that are collinear in that order (point $%s$ lies between $%s$ and $%s$)." % (
            ten[0], ten[1], ten[2], ten[1], ten[0], ten[2])
    else:
        mo = r"Given four distinct points $%s$, $%s$, $%s$, $%s$ that are collinear in that order." % tuple(ten)
    return ten, mo, cap


def _b7_ly_cap(u, w, cung, ten):
    huong = lambda v: "from $%s$ to $%s$" % v
    return (r"$%s$ and $%s$ both lie on the line containing the points; $%s$ points %s and $%s$ points %s, so they have %s."
            % (_vt(*u), _vt(*w), _vt(*u), huong(u), _vt(*w), huong(w), "same direction" if cung else "opposite direction"))


def L10_C4_B7_NB037_MC_A_03(socau, dang=1):
    r"""Ba hoặc bốn điểm thẳng hàng THEO THỨ TỰ (không hình vẽ): cặp vectơ nào cùng hướng (ngược hướng). Ba phương án
    nhiễu là các cặp ngược (cùng) hướng - đều cùng phương nên phải xét hướng.

    CLAUDE THEM 16/10/2026 - theo cau mau co Lan gui; bien the cua NB037_MC_A (nhan ra cung phuong, cung huong); co Lan duyet lai."""
    cau = ""
    for _ in range(socau):
        ten, mo, cap = _b7_thang_hang()
        hoi_cung = random.random() < 0.6
        dung_ds = [c for c in cap if c[2] == hoi_cung]
        sai_ds = [c for c in cap if c[2] != hoi_cung]
        d = random.choice(dung_ds)
        sai = random.sample(sai_ds, 3)
        fmt = lambda c: r"$%s$ and $%s$" % (_vt(*c[0]), _vt(*c[1]))
        de = mo + r" Which of the following pairs of vectors have %s?" % ("same direction" if hoi_cung else "opposite direction")
        ly = r"All the vectors lie on the line containing the points, so they are parallel; compare directions: " + _b7_ly_cap(d[0], d[1], d[2], ten)
        cau += MC_SA_answer_text(de, fmt(d), [fmt(c) for c in sai], ly, 0, 0, dang)
    return cau


def L10_C4_B7_NB037_SA_A_02(socau, dang=2):
    r"""Trả lời ngắn cùng dạng NB037_MC_A_03: ba/bốn điểm thẳng hàng theo thứ tự, cho bốn cặp vectơ, đếm số cặp cùng
    hướng (ngược hướng). Đáp số từ $1$ đến $3$.

    CLAUDE THEM 16/10/2026 - co Lan duyet lai."""
    cau = ""
    for _ in range(socau):
        ten, mo, cap = _b7_thang_hang()
        hoi_cung = random.random() < 0.5
        for _lan in range(200):
            chon = random.sample(cap, 4)
            k = sum(1 for c in chon if c[2] == hoi_cung)
            if 1 <= k <= 3:
                break
        hoi = "same direction" if hoi_cung else "opposite direction"
        dong = r"\\ ".join(r"%d) $%s$ and $%s$" % (i + 1, _vt(*c[0]), _vt(*c[1])) for i, c in enumerate(chon))
        de = mo + r" Consider four pairs of vectors: \\ " + dong + r"\\ How many pairs of vectors have the %s?" % hoi
        ly = (r"All the vectors are parallel (they lie on the line containing the points); we only compare directions:\\ "
              + r"\\ ".join(r"Pair %d: %s" % (i + 1, "same direction" if c[2] else "opposite direction") for i, c in enumerate(chon))
              + r".\\ Hence there are $%d$ pairs of vectors that have %s." % (k, hoi))
        cau += MC_SA_answer_const(de, str(k), [str(x) for x in _c4_nhieu_so(k, [4 - k, k + 1, k - 1, 4, 0])], ly, 0, 0, dang)
    return cau


# ---------------------------------------------------------------- F: dem so diem D thoa dieu kien vecto
def _b7_dieu_kien_D():
    """(câu dẫn, số điểm D: 'vô số' hoặc số nguyên, lời giải). Câu dẫn chỉ nêu các điểm mà điều kiện dùng đến."""
    A, B, C, D = random.choice(["ABCD", "MNPQ", "EFGH", "ABCM", "MNPK", "IJKL"])
    ab, cd, ba = _vt(A, B), _vt(C, D), _vt(B, A)
    k = random.choice([2, 3])
    ds = [
        # (dieu kien, so diem, loi giai, can C ngoai duong thang AB)
        (r"$%s = %s$" % (ab, cd), 1,
         r"$%s = %s$ if and only if $%s$ has the same direction as $%s$ and $%s = %s$: from $%s$ there is exactly one such point $%s$."
         % (ab, cd, cd, ab, C + D, A + B, C, D), False),
        (r"$%s = %s$" % (_vt(D, C), ab), 1,
         r"$%s = %s$ means $%s = %s$, so $%s$ is the unique point such that the vector from $%s$ to $%s$ equals $%s$: there is exactly one point."
         % (_vt(D, C), ab, cd, ba, D, C, D, ba), False),
        (r"$\left|%s\right| = \left|%s\right|$" % (ab, cd), "infinitely many",
         r"$\left|%s\right| = \left|%s\right| \Leftrightarrow %s = %s$: the points $%s$ form the circle with center $%s$ and radius $%s$, so there are infinitely many points."
         % (ab, cd, C + D, A + B, D, C, A + B), False),
        (r"$%s$ is parallel to $%s$ ($%s \ne %s$)" % (cd, ab, D, C), "infinitely many",
         r"$%s$ is parallel to $%s$ when $%s$ lies on the line through $%s$ parallel to (or coinciding with) the line $%s$, other than $%s$: there are infinitely many points."
         % (cd, ab, D, C, A + B, C), False),
        (r"$%s$ is parallel to $%s$ and $\left|%s\right| = \left|%s\right|$" % (cd, ab, cd, ab), 2,
         r"$%s$ lies on the line through $%s$ parallel to $%s$ and $%s = %s$: there are two points, symmetric about $%s$ (one gives $%s$ the same direction, the other gives $%s$ the opposite direction to $%s$)."
         % (D, C, ab, C + D, A + B, C, cd, cd, ab), False),
        (r"$%s$ is parallel to $%s$ and $\left|%s\right| = %d\left|%s\right|$" % (cd, ab, cd, k, ab), 2,
         r"$%s$ lies on the line through $%s$ parallel to $%s$ and $%s = %d%s$: there are two points, symmetric about $%s$."
         % (D, C, ab, C + D, k, A + B, C), False),
        (r"$%s$ has the same direction as $%s$ and $\left|%s\right| = %d\left|%s\right|$" % (cd, ab, cd, k, ab), 1,
         r"On the line through $%s$ parallel to $%s$, there is only one point $%s$ such that $%s$ has the same direction as $%s$ and $%s = %d%s$."
         % (C, ab, D, cd, ab, C + D, k, A + B), False),
        (r"$%s$ has the opposite direction to $%s$ and $\left|%s\right| = \left|%s\right|$" % (cd, ab, cd, ab), 1,
         r"Then $%s = %s$: there is exactly one point $%s$." % (cd, ba, D), False),
        (r"$%s$ is parallel to $%s$ and $%s$ lies on the line $%s$" % (cd, ab, D, A + B), 0,
         r"If $%s$ is parallel to $%s$, then $%s$ lies on the line through $%s$ parallel to $%s$; this line does not meet the line $%s$ (since $%s$ is not on $%s$). So there is no such point."
         % (cd, ab, D, C, A + B, A + B, C, A + B), True),
        (r"$%s = %s$" % (_vt(D, A), _vt(D, B)), 0,
         r"$%s = %s$ implies that $%s$ coincides with $%s$, contradicting $%s \ne %s$. So there is no such point." % (_vt(D, A), _vt(D, B), A, B, A, B), False),
        (r"$%s = %s$" % (_vt(A, D), _vt(D, B)), 1,
         r"$%s = %s$ if and only if $%s$ is the midpoint of the segment $%s$: there is exactly one point." % (_vt(A, D), _vt(D, B), D, A + B), False),
        (r"$\left|%s\right| = \left|%s\right|$" % (_vt(D, A), _vt(D, B)), "infinitely many",
         r"$%s = %s$: $%s$ lies on the perpendicular bisector of the segment $%s$, so there are infinitely many points." % (D + A, D + B, D, A + B), False),
    ]
    dk, so, ly, can_ngoai = random.choice(ds)
    if can_ngoai:
        mo = (r"Given two distinct points $%s$, $%s$ and a point $%s$ not on the line $%s$. How many points $%s$ satisfy %s?"
              % (A, B, C, A + B, D, dk))
    elif C in dk.replace(D, ""):
        mo = r"Given two distinct points $%s$, $%s$ and a point $%s$. How many points $%s$ satisfy %s?" % (A, B, C, D, dk)
    else:
        mo = r"Given two distinct points $%s$, $%s$. How many points $%s$ satisfy %s?" % (A, B, D, dk)
    return mo, so, ly


def L10_C4_B7_NB037_MC_F_01(socau, dang=1):
    r"""Đếm số điểm $D$ thoả một điều kiện về vectơ: bằng nhau, cùng độ dài (đường tròn, trung trực), cùng phương,
    cùng phương và cùng độ dài, vectơ-không... Đáp án trong $\{$vô số; $0$; $1$; $2\}$. Theo câu mẫu cô Lan gửi
    ($\left|\overrightarrow{AB}\right| = \left|\overrightarrow{CD}\right|$: vô số).

    CLAUDE THEM 16/10/2026 - co Lan duyet ke hoach; co Lan duyet lai."""
    cau = ""
    for _ in range(socau):
        mo, so, ly = _b7_dieu_kien_D()
        tat_ca = ["Infinitely many", "$0$", "$1$", "$2$"]
        dung = "Infinitely many" if so == "infinitely many" else "$%d$" % so
        cau += MC_SA_answer_text(mo, dung, [x for x in tat_ca if x != dung], ly, 0, 0, dang)
    return cau


def L10_C4_B7_NB037_SA_F_01(socau, dang=2):
    r"""Trả lời ngắn cùng dạng NB037_MC_F: chỉ dùng điều kiện có HỮU HẠN điểm $D$ ($0$, $1$ hoặc $2$).

    CLAUDE THEM 16/10/2026 - co Lan duyet lai."""
    cau = ""
    for _ in range(socau):
        while True:
            mo, so, ly = _b7_dieu_kien_D()
            if so != "infinitely many":
                break
        cau += MC_SA_answer_const(mo, str(so), [str(x) for x in (0, 1, 2, 3, 4) if x != so], ly, 0, 0, dang)
    return cau


# =====================================================================
# 16/10/2026 - L10_C4_TF_C: DUNG/SAI theo cau mau co Lan gui (hinh binh hanh tam O; luc giac deu tam O canh a; tam giac
# co ba trung diem). Bon y TANG DAN: a) NB vecto bang nhau, cung huong / nguoc huong (Bai 7); b) TH cung phuong, vecto doi,
# ti so do dai (Bai 7); c) VD tong / hieu phai thay mot vecto bang vecto bang no roi dung quy tac ba diem (Bai 8);
# d) VDC do dai cua tong / hieu (Bai 8). MOI y co kho >= 3 phat bieu dung, >= 3 phat bieu sai; chan tri do Python tinh tu
# toa do hinh (chi dung quan he bat bien voi moi hinh binh hanh / tam giac: bang nhau, cung phuong, ti so do dai cung phuong).
# CLAUDE THEM 16/10/2026 - co Lan gui mau; co Lan duyet lai.
# =====================================================================

def _tfc_vec(P, X, Y):
    return (P[Y][0] - P[X][0], P[Y][1] - P[X][1])


def _tfc_bang(u, w, e=1e-9):
    return abs(u[0] - w[0]) < e and abs(u[1] - w[1]) < e


def _tfc_cp(u, w):
    return abs(u[0] * w[1] - u[1] * w[0]) < 1e-9


def _tfc_dai(u):
    return math.hypot(*u)


def _tfc_k(k):
    """Hệ số tỉ lệ hiển thị: 1 -> '', 2 -> '2', 1/2 -> '\\dfrac{1}{2}'."""
    return {1: "", 2: "2", 0.5: r"\dfrac{1}{2}", 3: "3"}[k]


def _tfc_hinh():
    kieu = random.choice(["hbh", "luc_giac", "tg_trung_diem"])
    H = _c4_hinh(kieu)
    if kieu == "luc_giac":
        doi = random.choice(["ABCDEF", "MNPQRS", "ABCDEF"])
        tam = random.choice(["O", "O", "I"])
        mp = dict(zip("ABCDEF", doi))
        mp["O"] = tam
        H["P"] = {mp[t]: v for t, v in H["P"].items()}
        H["canh"] = [(mp[a], mp[b]) for a, b in H["canh"]]
        H["tam"] = tam
        H["mo"] = r"Given a regular hexagon $%s$ with center $%s$ and side $a$ (see the figure)." % (doi, tam)
        H["ly_do"] = r"a regular hexagon with side $a$ is made of six equilateral triangles with side $a$ sharing the vertex $%s$" % tam
        H["ly_do_dai"] = (r"regular hexagon with side $a$: each side and each segment from the center to a vertex equals $a$, a short diagonal equals $a\sqrt{3}$, "
                          r"a diagonal through the center equals $2a$")
    elif kieu == "hbh":
        H["mo"] = r"Given a parallelogram $%s$ with center $%s$ (see the figure)." % ("".join(H["da_giac"]), H["tam"])
        H["ly_do"] = "opposite sides of a parallelogram are parallel and equal, and the center is the midpoint of both diagonals"
    else:
        H["ly_do"] = "properties of midpoints and midlines of a triangle: a midline is parallel to the third side and equal to half of it"
    return H


def _tfc_y(H):
    """Bốn kho phát biểu (a, b, c, d): mỗi phần tử (chuỗi \\choiceTFt, lời giải)."""
    P = H["P"]
    ten = list(P)
    lg = H["kieu"] == "luc_giac"
    vts = [(X, Y) for X in ten for Y in ten if X != Y]
    V = {v: _tfc_vec(P, *v) for v in vts}
    vt = lambda v: _vt(*v)
    don_vi = 2.0                                   # canh luc giac ve dai 2 = a

    def dong(phat, dung, ly):
        """phat: phát biểu đã có $...$ (chữ ở ngoài $)."""
        return (r"{\True %s}" % phat if dung else r"{%s}" % phat, ("True. " if dung else "False. ") + ly)

    # ---------------- a) NB: bang nhau, cung huong / nguoc huong (cac cap cung phuong, khac doan)
    a = []
    for i, u in enumerate(vts):
        for w in vts[i + 1:]:
            if set(u) == set(w) or not _tfc_cp(V[u], V[w]):
                continue
            bang = _tfc_bang(V[u], V[w])
            cung = V[u][0] * V[w][0] + V[u][1] * V[w][1] > 0
            cung_do_dai = abs(_tfc_dai(V[u]) - _tfc_dai(V[w])) < 1e-9
            if bang:
                a.append(dong(r"$%s = %s$" % (vt(u), vt(w)), True,
                              r"$%s$ and $%s$ have the same direction and the same length, so they are equal (%s)." % (vt(u), vt(w), H["ly_do"])))
            elif cung_do_dai or cung:
                a.append(dong(r"$%s = %s$" % (vt(u), vt(w)), False,
                              r"$%s$ and $%s$: %s, so they are not equal." % (vt(u), vt(w), "opposite direction" if not cung else "have different lengths")))
            if not set(u) & set(w):
                hoi = random.choice(["same direction", "opposite direction"])
                a.append(dong(r"$%s$ and $%s$: %s" % (vt(u), vt(w), hoi), cung == (hoi == "same direction"),
                              r"$%s$ and $%s$ are collinear and have the %s (%s)." % (vt(u), vt(w), "same direction" if cung else "opposite direction", H["ly_do"])))

    # ---------------- b) TH: cung phuong (khong tam thuong), vecto doi, ti so do dai
    b = []
    for i, u in enumerate(vts):
        for w in vts[i + 1:]:
            if set(u) & set(w):
                continue
            cp = _tfc_cp(V[u], V[w])
            b.append(dong(r"$%s$ and $%s$ are collinear" % (vt(u), vt(w)), cp,
                          (r"The lines containing $%s$ and $%s$ are parallel or coincide, so the two vectors are collinear." if cp else
                           r"The lines containing $%s$ and $%s$ intersect, so the two vectors are not collinear.") % (vt(u), vt(w))))
            if cp:
                doi = _tfc_bang(V[u], (-V[w][0], -V[w][1]))
                b.append(dong(r"$%s$ and $%s$ are opposite vectors" % (vt(u), vt(w)), doi,
                              (r"$%s$ and $%s$ have opposite directions and the same length, so they are opposite vectors (%s)." if doi else
                               r"$%s$ and $%s$ do not have opposite directions or do not have the same length, so they are not opposite vectors.")
                              % ((vt(u), vt(w), H["ly_do"]) if doi else (vt(u), vt(w)))))
                r = _tfc_dai(V[u]) / _tfc_dai(V[w])
                for k in (0.5, 2):
                    if abs(r - k) < 1e-9:
                        b.append(dong(r"$\left|%s\right| = %s\left|%s\right|$" % (vt(u), _tfc_k(k), vt(w)), True,
                                      r"$%s = %s%s$ (%s)." % ("".join(u), _tfc_k(k), "".join(w), H["ly_do"])))
                        sai_k = 2 if k == 0.5 else 0.5
                        b.append(dong(r"$\left|%s\right| = %s\left|%s\right|$" % (vt(u), _tfc_k(sai_k), vt(w)), False,
                                      r"In fact $%s = %s%s$ (%s)." % ("".join(u), _tfc_k(k), "".join(w), H["ly_do"])))
    if lg:
        for u in vts:
            d = _tfc_dai(V[u]) / don_vi
            that = "a" if abs(d - 1) < 1e-9 else (r"a\sqrt{3}" if abs(d - math.sqrt(3)) < 1e-9 else "2a")
            for c in ("a", r"a\sqrt{3}", "2a"):
                b.append(dong(r"$\left|%s\right| = %s$" % (vt(u), c), c == that,
                              r"$\left|%s\right| = %s = %s$ (%s)." % (vt(u), "".join(u), that, H["ly_do_dai"])))

    # ---------------- c) VD: tong / hieu, phai thay mot vecto bang vecto bang no (khong phai quy tac 3 diem / hbh truc tiep)
    def ten_vt(z):
        if _tfc_dai(z) < 1e-9:
            return r"\overrightarrow{0}"
        for v in vts:
            if _tfc_bang(V[v], z):
                return vt(v)
        return None

    c, d_ = [], []
    for u in vts:
        for v in vts:
            if u == v or set(u) == set(v):
                continue
            for phep in ("+", "-"):
                if phep == "+" and (u[1] == v[0] or u[0] == v[0]):
                    continue               # quy tac ba diem / hbh: qua de cho muc VD
                if phep == "-" and u[0] == v[0]:
                    continue               # quy tac hieu truc tiep
                z = (V[u][0] + V[v][0], V[u][1] + V[v][1]) if phep == "+" else (V[u][0] - V[v][0], V[u][1] - V[v][1])
                # vecto thay the bat dau tai diem cuoi cua u
                can = V[v] if phep == "+" else (-V[v][0], -V[v][1])
                thay = [x for x in vts if x[0] == u[1] and _tfc_bang(V[x], can)]
                if not thay:
                    continue
                t = thay[0]
                ket = ten_vt(z)
                if ket is None:
                    continue
                cuoi = (u[0], t[1])
                bt = r"%s %s %s" % (vt(u), phep, vt(v))
                buoc = (r"Since $%s %s %s$, we have $%s = %s + %s = %s$ (triangle rule)."
                        % (("-" + vt(v)) if phep == "-" else vt(v), "=", vt(t), bt, vt(u), vt(t),
                           vt(cuoi) if cuoi[0] != cuoi[1] else r"\overrightarrow{0}"))
                buoc_dung = buoc
                if ket != (vt(cuoi) if cuoi[0] != cuoi[1] else r"\overrightarrow{0}"):
                    buoc_dung += r" Moreover $%s = %s$ (%s)." % (vt(cuoi), ket, H["ly_do"])
                c.append(dong(r"$%s = %s$" % (bt, ket), True, buoc_dung))
                # sai: nguoc chieu / doi phep tinh
                sai_z = (-z[0], -z[1])
                sai = ten_vt(sai_z) if _tfc_dai(z) > 1e-9 else None
                if sai:
                    c.append(dong(r"$%s = %s$" % (bt, sai), False, buoc + r" It is not $%s$." % sai))
                z2 = (V[u][0] - V[v][0], V[u][1] - V[v][1]) if phep == "+" else (V[u][0] + V[v][0], V[u][1] + V[v][1])
                sai2 = ten_vt(z2)
                if sai2 and not _tfc_bang(z2, z):
                    c.append(dong(r"$%s = %s$" % (bt, sai2), False, buoc + r" It is not $%s$." % sai2))
                # ---------------- d) VDC: do dai cua tong / hieu
                L = _tfc_dai(z)
                if L < 1e-9:
                    continue
                if lg:
                    dd = L / don_vi
                    that = "a" if abs(dd - 1) < 1e-9 else (r"a\sqrt{3}" if abs(dd - math.sqrt(3)) < 1e-9 else
                                                            ("2a" if abs(dd - 2) < 1e-9 else None))
                    if that is None:
                        continue
                    for cc in ("a", r"a\sqrt{3}", "2a"):
                        d_.append(dong(r"$\left|%s\right| = %s$" % (bt, cc), cc == that,
                                       buoc + r" Hence $\left|%s\right| = %s = %s$ (%s)." % (bt, "".join(cuoi), that, H["ly_do_dai"])))
                else:
                    for w in vts:
                        if set(w) == set(cuoi) or not _tfc_cp(V[w], z):
                            continue
                        r = L / _tfc_dai(V[w])
                        for k in (0.5, 2):
                            if abs(r - k) < 1e-9:
                                ly = buoc + r" Hence $\left|%s\right| = %s = %s%s$ (%s)." % (bt, "".join(cuoi), _tfc_k(k), "".join(w), H["ly_do"])
                                d_.append(dong(r"$\left|%s\right| = %s\left|%s\right|$" % (bt, _tfc_k(k), vt(w)), True, ly))
                                d_.append(dong(r"$\left|%s\right| = %s\left|%s\right|$" % (bt, _tfc_k(2 if k == 0.5 else 0.5), vt(w)),
                                               False, ly))
                    # |u + v| = |w| voi w bang hoac doi z (khac ten): dung; voi w cung phuong khac do dai: sai
                    for w in vts:
                        if set(w) == set(cuoi) or not _tfc_cp(V[w], z):
                            continue
                        bang_dd = abs(_tfc_dai(V[w]) - L) < 1e-9
                        ly = buoc + r" Hence $\left|%s\right| = %s$, which is %s $%s$ (%s)." % (
                            bt, "".join(cuoi), "equal to" if bang_dd else "different from", "".join(w), H["ly_do"])
                        d_.append(dong(r"$\left|%s\right| = \left|%s\right|$" % (bt, vt(w)), bang_dd, ly))
    return a, b, c, d_


def _tfc_loc(ds, n=4):
    """Giữ tối đa n đúng + n sai khác nhau, chọn ngẫu nhiên (đủ đa dạng mà lời giải gọn)."""
    dung = list({t: (t, l) for t, l in ds if r"\True" in t}.values())
    sai = list({t: (t, l) for t, l in ds if r"\True" not in t}.values())
    random.shuffle(dung)
    random.shuffle(sai)
    return dung[:n] + sai[:n]


def L10_C4_TF_C_01(socau, socot=1):
    r"""Đúng/Sai theo câu mẫu cô Lan gửi: hình bình hành tâm $O$, lục giác đều tâm $O$ cạnh $a$, tam giác có ba trung điểm.
    a) NB bằng nhau, cùng/ngược hướng; b) TH cùng phương, vectơ đối, tỉ số độ dài (độ dài theo $a$ với lục giác);
    c) VD tổng, hiệu (thay một vectơ bằng vectơ bằng nó rồi dùng quy tắc ba điểm); d) VDC độ dài của tổng, hiệu.

    CLAUDE THEM 16/10/2026 - co Lan gui mau; co Lan duyet lai."""
    cauTF = ""
    da = 0
    while da < socau:
        H = _tfc_hinh()
        # Bon kho do _tfc_y tra ve, dung thu tu:
        # a) NB  - hai vecto bang nhau, cung huong / nguoc huong (Bai 7)
        # b) TH  - cung phuong, hai vecto doi nhau, ti so do dai / do dai theo a (Bai 7)
        # c) VD  - tong, hieu: thay mot vecto bang vecto bang no roi dung quy tac ba diem (Bai 8)
        # d) VDC - do dai cua tong, hieu (Bai 8)
        kho = [_tfc_loc(y) for y in _tfc_y(H)]
        if any(sum(1 for t, _ in y if r"\True" in t) < 3 or sum(1 for t, _ in y if r"\True" not in t) < 3 for y in kho):
            continue
        # Đơn vị + mức từng ý (CLAUDE GAN 02/12/2026 - cô Lan duyệt); đơn vị chưa mã hoá lỗi -> ý sai ghi .00
        ma_y = ("L10_C4_B7_NB038", "L10_C4_B7_TH037", "L10_C4_B8_VD040", "L10_C4_B8_VDC040")
        kho = [[(y_dung(ma, t) if r"\True" in t else y_sai(ma, 0, t), g) for t, g in y] for ma, y in zip(ma_y, kho)]
        debai = H["mo"] + " Determine whether each of the following statements is true or false:"
        cauTF += TF_baitoan_du(debai, kho, _c4_tikz(H), 0, socot)
        da += 1
    return cauTF


# =====================================================================
# 16/10/2026 - L10_C4_B7_VD039 (co Lan: "day la cau VD cua bai 7. Lam cho ca MC va SA"):
# vat chuyen dong deu tu A theo huong (vd N20 do E) voi van toc v trong t gio den B -> AB = v.t va A o huong NGUOC lai so
# voi B (N <-> S, E <-> W, giu nguyen goc). Muc VD cao hon YCCD TH039 cua Bo (bieu dien dai luong thuc tien bang vecto)
# -> LUYEN TAP THEM. Boi canh: tau tren bien Dong, ca no tren ho, may bay (khong trung boi canh co san).
# =====================================================================

_VD039_PT = {
    "tau_bien_dong": ("In the East Sea, a ship moves uniformly", "the ship", [15, 18, 20, 24, 25, 30]),
    "ca_no_tren_ho": ("On a large lake, a motorboat moves uniformly", "the motorboat", [20, 24, 30, 36, 40]),
    "may_bay": ("An airplane flies uniformly in a straight line", "the airplane", [600, 640, 720, 800, 840]),
}


def _vd039_huong(dau1, goc, dau2):
    return r"$\mathrm{%s}%d^\circ\mathrm{%s}$" % (dau1, goc, dau2)


def _vd039_so(x):
    """Số km gọn: 48 -> '48', 22.5 -> '22{,}5'."""
    return ("%d" % x) if abs(x - round(x)) < 1e-9 else ("%g" % x).replace(".", "{,}")


def _vd039_sinh():
    """Thời gian cho bằng giờ hoặc phút (đổi ra giờ); quãng đường là số nguyên hoặc thập phân một chữ số."""
    while True:
        bc = random.choice(list(_VD039_PT))
        mo, ten, ds_v = _VD039_PT[bc]
        v = random.choice(ds_v)
        if random.random() < 0.5:
            t_ph = random.choice([60, 120, 180] if bc != "may_bay" else [60, 120])
        else:
            t_ph = random.choice([30, 45, 90, 150] if bc != "may_bay" else [15, 30, 45, 90])
        d = v * t_ph / 60
        if abs(d * 10 - round(d * 10)) > 1e-9 or len(_vd039_so(d).replace("{,}", ",")) > 4:
            continue
        break
    goc = random.choice(range(10, 85, 5))
    d1, d2 = random.choice("NS"), random.choice("EW")
    n1, n2 = {"N": "S", "S": "N"}[d1], {"E": "W", "W": "E"}[d2]
    if t_ph % 60 == 0:
        tg, doi = r"$%d$ hours" % (t_ph // 60), ""
        t_tex = "%d" % (t_ph // 60)
    else:
        tg = (r"$%d$ hours $%d$ minutes" % (t_ph // 60, t_ph % 60)) if t_ph > 60 else r"$%d$ minutes" % t_ph
        t_tex = _vd039_so(t_ph / 60)
        doi = r"Convert %s $= %s$ hours. " % (tg, t_tex)
    de = (r"%s from position $A$ in the direction %s at a speed of $%d$ km/h. After %s, %s reaches position $B$."
          % (mo, _vd039_huong(d1, goc, d2), v, tg, ten))
    ve = (doi + r"The velocity vector has direction %s and magnitude $%d$ km/h, so the displacement vector $\overrightarrow{AB}$ has the same direction as "
          r"the velocity vector and length $AB = %d\cdot %s = %s$ (km).\\ "
          r"The vector $\overrightarrow{BA}$ has the opposite direction to $\overrightarrow{AB}$: change $\mathrm{%s}$ to $\mathrm{%s}$ and $\mathrm{%s}$ "
          r"to $\mathrm{%s}$, keeping the angle $%d^\circ$. So $A$ is in the direction %s from $B$."
          % (_vd039_huong(d1, goc, d2), v, v, t_tex, _vd039_so(d), d1, n1, d2, n2, goc, _vd039_huong(n1, goc, n2)))
    return bc, de, d, (d1, goc, d2), (n1, goc, n2), v, t_ph, ve


def L10_C4_B7_VD039_MC_A_01(socau, dang=1):
    r"""Toán thực tế (VD): vật chuyển động đều từ $A$ theo hướng $\mathrm{N}\alpha^\circ\mathrm{E}$ (hoặc S, W) với vận tốc $v$
    trong $t$ giờ đến $B$; hỏi $A$ cách $B$ bao nhiêu km và ở hướng nào so với $B$. Nhiễu: giữ nguyên hướng
    $\overrightarrow{AB}$, đổi một chữ, lấy góc phụ, quãng đường sai ($v$, $v + t$).

    CLAUDE THEM 16/10/2026 - theo cau mau co Lan gui (tau tren bien Dong N20 do E, 20 km/h, 2 gio); luyen tap them."""
    cau = ""
    for _ in range(socau):
        bc, de, d, h, n, v, t, ve = _vd039_sinh()
        de += r" How many kilometers is $A$ from $B$, and in which direction is it from $B$?"
        p = lambda kc, hh: r"$%s$ km, direction %s" % (_vd039_so(kc), _vd039_huong(*hh))
        dung = p(d, n)
        kc_sai = v                               # lay van toc lam quang duong
        ung = [loi(9, p(d, h)), loi(10, p(d, (n[0], n[1], h[2]))),
               loi(11, p(d, (n[0], 90 - n[1], n[2]))) if n[1] != 45 else loi(10, p(d, (h[0], n[1], n[2]))),
               loi(12, p(kc_sai, n)), loi(12, p(2 * d, n))]       # 02/12/2026, co Lan duyet lai
        sai = []
        for x in ung:
            if x != dung and x not in sai:
                sai.append(x)
        cau += MC_SA_answer_text(de, dung, random.sample(sai[:4], 3), ve, 0, 0, dang)
    return cau


def L10_C4_B7_VD039_SA_A_01(socau, dang=2):
    r"""Trả lời ngắn cùng dạng VD039_MC_A: hỏi $A$ cách $B$ bao nhiêu kilômét (thời gian có thể cho bằng phút, phải đổi
    ra giờ). Không hỏi góc vì góc chép lại được từ đề.

    CLAUDE THEM 16/10/2026 - co Lan duyet lai."""
    cau = ""
    for _ in range(socau):
        bc, de, d, h, n, v, t, ve = _vd039_sinh()
        de += r" How many kilometers is $A$ from $B$?"
        dap = _vd039_so(d).replace("{,}", ",")
        ung = [loi(12, _vd039_so(x).replace("{,}", ",")) for x in (v, 2 * d, d + v, d / 2)]
        cau += MC_SA_answer_const(de, dap, [x for x in ung if x != dap] + ["1", "2", "3"], ve, 0, 0, dang)
    return cau


# =====================================================================
# 16/10/2026 - L10_C4_B7_VD039 chu B (co Lan: "ra bai ve ung dung nay, la bai VD. ra bai MC va SA thoi" - theo Vi du 4
# SGK: luc day Archimedes F va trong luc P tac dong len vat A chim hoan toan trong chat long, ve tren luoi o vuong).
# Vat chim hoan toan: |F| = d_long.V, |P| = d_vat.V -> d_vat / d_long = |P| / |F| (doc so o tren hinh).
#   chim xuong / nam yen o day: |P| > |F|;  lo lung: |P| = |F|;  dang noi len: |P| < |F|.
# LUYEN TAP THEM nhu VD039_A (YCCD cua Bo chi TH039).
# =====================================================================

_VD039B_TINH_HUONG = {
    "chim": r"An object $A$ is dropped into a cup of liquid; it is completely submerged and rests at the bottom of the cup.",
    "lo_lung": r"An object $A$ is dropped into a cup of liquid and stays suspended, completely submerged in the liquid.",
    "noi": r"An object $A$ is completely submerged in a cup of liquid and is rising.",
}


def _vd039b_hinh(F, P, goc_F=90, chieu_P=-1, tinh_huong="chim", nhan=True, kich=None):
    r"""TikZ cốc chất lỏng trên lưới ô vuông: điểm đặt $A$, vectơ $\overrightarrow{F}$ dài F ô theo góc goc_F (độ),
    vectơ $\overrightarrow{P}$ dài P ô hướng xuống (chieu_P = -1) hoặc lên (+1)."""
    xA = 3
    duoi = (kich if kich else max(P if chieu_P < 0 else 0, F if goc_F > 180 else 0)) + 1   # cho mui ten huong xuong
    yA = duoi + (0.5 if tinh_huong == "chim" else 1.5)
    tren = yA + (kich if kich else max(F if goc_F < 180 else 0, P if chieu_P > 0 else 0)) + 1   # kich: cung khung cho moi phuong an
    H = int(math.ceil(tren)) + 1
    day = yA - 0.5 if tinh_huong == "chim" else duoi
    mat = tren - 0.4
    s = [r"\begin{tikzpicture}[scale=0.45,>=stealth]",
         r"\draw[gray!50,very thin] (0,0) grid (6,%d);" % H,
         r"\fill[cyan!10] (0.8,%s) -- (5.2,%s) -- (5.6,%s) -- (0.4,%s) -- cycle;" % (_toa(day), _toa(day), _toa(mat), _toa(mat)),
         r"\draw[thick] (0.2,%s) -- (0.8,%s) -- (5.2,%s) -- (5.8,%s);" % (_toa(mat + 0.6), _toa(day), _toa(day), _toa(mat + 0.6)),
         r"\draw[dashed,gray] (0.4,%s) -- (5.6,%s);" % (_toa(mat), _toa(mat)),
         r"\fill[gray!55] (2,%s) rectangle (4,%s);" % (_toa(yA - 0.5), _toa(yA + 0.5)),
         r"\node at (2.4,%s) {$A$};" % _toa(yA)]
    gx, gy = math.cos(math.radians(goc_F)) * F, math.sin(math.radians(goc_F)) * F
    s.append(r"\draw[->,thick] (%d,%s) -- (%s,%s);" % (xA, _toa(yA), _toa(xA + gx), _toa(yA + gy)))
    s.append(r"\draw[->,thick,blue] (%d,%s) -- (%d,%s);" % (xA, _toa(yA), xA, _toa(yA + chieu_P * P)))
    if nhan:
        s.append(r"\node[left] at (%s,%s) {$\overrightarrow{F}$};" % (_toa(xA + gx / 2), _toa(yA + gy / 2 + 0.3)))
        s.append(r"\node[right,blue] at (%d,%s) {$\overrightarrow{P}$};" % (xA, _toa(yA + chieu_P * P / 2)))
    s.append(r"\fill[red] (%d,%s) circle (2.5pt);" % (xA, _toa(yA)))
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


def _vd039b_ps(p, q):
    from fractions import Fraction as _Fr
    r = _Fr(p, q)
    return ("%d" % r.numerator) if r.denominator == 1 else r"\dfrac{%d}{%d}" % (r.numerator, r.denominator)


def _vd039b_so_lieu(can_sa):
    while True:
        F, P = random.randint(1, 6), random.randint(1, 6)
        th = "chim" if P > F else ("lo_lung" if P == F else "noi")
        if th == "lo_lung" and random.random() < 0.6:          # it lo lung hon
            continue
        if can_sa:
            from fractions import Fraction as _Fr
            r = _Fr(P, F)
            if r.denominator not in (1, 2, 4, 5) or len(("%g" % float(r))) > 4:
                continue
        return F, P, th


def L10_C4_B7_VD039_MC_B_01(socau, dang=1):
    r"""Hình trên lưới ô vuông biểu diễn lực đẩy Archimedes $\overrightarrow{F}$ và trọng lực $\overrightarrow{P}$ tác động lên
    vật $A$ chìm hoàn toàn (độ dài vectơ tỉ lệ với độ lớn lực): tìm tỉ số trọng lượng riêng của vật và của chất lỏng
    ($d_A : d_\ell = \left|\overrightarrow{P}\right| : \left|\overrightarrow{F}\right|$). Theo Ví dụ 4 SGK.

    CLAUDE THEM 16/10/2026 - co Lan gui mau; luyen tap them; co Lan duyet lai."""
    cau = ""
    for _ in range(socau):
        F, P, th = _vd039b_so_lieu(False)
        hoi_nguoc = random.random() < 0.4
        de = (_VD039B_TINH_HUONG[th] + r" The figure shows the buoyant (Archimedes) force $\overrightarrow{F}$ and the weight "
              r"$\overrightarrow{P}$ acting on the object $A$ (the length of each vector is proportional to the magnitude of the force). Let $d_A$, $d_\ell$ be "
              r"the specific weights of the object $A$ and of the liquid. The ratio $\dfrac{%s}{%s}$ equals"
              % (("d_\\ell", "d_A") if hoi_nguoc else ("d_A", "d_\\ell")))
        tu, mau = (F, P) if hoi_nguoc else (P, F)
        dap = "$%s$" % _vd039b_ps(tu, mau)
        ung = [loi(13, "$%s$" % _vd039b_ps(mau, tu)), loi(14, "$%s$" % _vd039b_ps(tu + mau, mau)),
               loi(14, "$%s$" % _vd039b_ps(abs(tu - mau) or 2, mau)),
               loi(14, "$%s$" % _vd039b_ps(tu, tu + mau)), loi(6, "$%s$" % _vd039b_ps(tu + 1, mau)),
               "$2$", r"$\dfrac{1}{2}$", r"$\dfrac{3}{2}$", "$3$"]
        sai = []
        for x in ung:
            if x != dap and x not in sai:
                sai.append(x)
        giai = (r"Since $A$ is completely submerged, the volume of liquid displaced equals the volume $V$ of the object: "
                r"$\left|\overrightarrow{F}\right| = d_\ell V$, $\left|\overrightarrow{P}\right| = d_A V$.\\ "
                r"In the figure, $\overrightarrow{F}$ is $%d$ squares long and $\overrightarrow{P}$ is $%d$ squares long, so "
                r"$\dfrac{d_A}{d_\ell} = \dfrac{\left|\overrightarrow{P}\right|}{\left|\overrightarrow{F}\right|} = %s$"
                % (F, P, _vd039b_ps(P, F)))
        giai += (r", hence $\dfrac{d_\ell}{d_A} = %s$." % _vd039b_ps(F, P)) if hoi_nguoc else "."
        cau += MC_SA_answer_text(de, dap, sai[:3], giai, _vd039b_hinh(F, P, tinh_huong=th), 0, dang)
    return cau


def L10_C4_B7_VD039_MC_B_02(socau, dang=1):
    r"""Cho tình huống (vật chìm nằm yên ở đáy / lơ lửng / đang nổi lên), chọn hình biểu diễn đúng lực đẩy Archimedes
    $\overrightarrow{F}$ và trọng lực $\overrightarrow{P}$ (Ví dụ 4 SGK hỏi ngược). Nhiễu: $\overrightarrow{F}$ xiên,
    sai quan hệ độ dài, $\overrightarrow{F}$ cùng hướng $\overrightarrow{P}$.

    CLAUDE THEM 16/10/2026 - co Lan gui mau; luyen tap them; co Lan duyet lai."""
    cau = ""
    for _ in range(socau):
        th = random.choice(["chim", "chim", "lo_lung", "noi"])
        a, b = sorted(random.sample(range(1, 5), 2))       # a < b
        dung = {"chim": (a, b), "lo_lung": (b, b), "noi": (b, a)}[th]
        sai_dai = [x for x in ((a, b), (b, b), (b, a)) if x != dung]
        hinh = [_vd039b_hinh(*dung, tinh_huong=th, kich=b)]
        hinh += [_vd039b_hinh(F, P, tinh_huong=th, kich=b) for F, P in sai_dai]
        hinh.append(_vd039b_hinh(dung[0], dung[1], goc_F=random.choice([60, 120]), tinh_huong=th, kich=b))
        de = (_VD039B_TINH_HUONG[th] + r" Which of the following figures correctly shows the buoyant (Archimedes) force $\overrightarrow{F}$ and the "
              r"weight $\overrightarrow{P}$ acting on the object $A$ (the length of each vector is proportional to the magnitude of the force)?")
        ly = {"chim": r"the object sinks to the bottom, so the weight is greater than the buoyant force: $\left|\overrightarrow{P}\right| > \left|\overrightarrow{F}\right|$",
              "lo_lung": r"the object is suspended, so the two forces balance: $\left|\overrightarrow{P}\right| = \left|\overrightarrow{F}\right|$",
              "noi": r"the object is rising, so the buoyant force is greater than the weight: $\left|\overrightarrow{F}\right| > \left|\overrightarrow{P}\right|$"}[th]
        giai = (r"The weight $\overrightarrow{P}$ points vertically downward and the buoyant force $\overrightarrow{F}$ points vertically "
                r"upward (the two vectors have opposite directions on the same vertical line); " + ly
                + r". Only one figure satisfies both the directions and the relation between the lengths.")
        cau += MC_SA_answer_text(de, hinh[0], random.sample([loi(15, h_) for h_ in hinh[1:-1]] + [loi(16, hinh[-1])], 3), giai, 0, 0, dang)
    return cau


def L10_C4_B7_VD039_SA_B_01(socau, dang=2):
    r"""Trả lời ngắn cùng dạng VD039_MC_B: đọc hình, tính tỉ số $\dfrac{d_A}{d_\ell}$ (hoặc $\dfrac{d_\ell}{d_A}$), viết dạng
    số thập phân.

    CLAUDE THEM 16/10/2026 - co Lan duyet lai."""
    cau = ""
    for _ in range(socau):
        F, P, th = _vd039b_so_lieu(True)
        nguoc = random.random() < 0.4 and (P / F) != 1 and len("%g" % (F / P)) <= 4 and (F * 1000 % P == 0)
        de = (_VD039B_TINH_HUONG[th] + r" The figure shows the buoyant (Archimedes) force $\overrightarrow{F}$ and the weight "
              r"$\overrightarrow{P}$ acting on the object $A$ (the length of each vector is proportional to the magnitude of the force). Let $d_A$, $d_\ell$ be "
              r"the specific weights of the object $A$ and of the liquid. Compute the ratio $\dfrac{%s}{%s}$ (as a decimal)."
              % ((r"d_\ell", "d_A") if nguoc else ("d_A", r"d_\ell")))
        v = F / P if nguoc else P / F
        dap = ("%g" % v).replace(".", ",")
        giai = (r"Since $A$ is completely submerged, $\left|\overrightarrow{F}\right| = d_\ell V$, $\left|\overrightarrow{P}\right| = d_A V$ "
                r"($V$ is the volume of the object). In the figure, $\overrightarrow{F}$ is $%d$ squares long and $\overrightarrow{P}$ is $%d$ squares long, so "
                r"$\dfrac{%s}{%s} = \dfrac{%d}{%d} = %s$." % ((F, P) + ((r"d_\ell", "d_A", F, P) if nguoc else ("d_A", r"d_\ell", P, F)) + (dap,)))
        ung = [_lk(k_, ("%g" % x).replace(".", ",")) for x, k_ in ((F / P, 13), (P + F, 14), ((P + F) / F, 14), (P / F + 1, 14))
               if len("%g" % x) <= 4]
        cau += MC_SA_answer_const(de, dap, [x for x in ung if x != dap] + ["1", "2", "0,5", "1,5", "3", "2,5"], giai,
                                  _vd039b_hinh(F, P, tinh_huong=th), 0, dang)
    return cau


# =====================================================================
# BÀI 8 BỔ SUNG 16/10/2026 (cô Lan gửi câu mẫu, đã duyệt kế hoạch ID):
#   TH040_MC_A_02, TH041_MC_A_02, TH040_MC_B_02 (biến thể "khẳng định nào đúng");
#   TH040_MC_C, SA_C (độ dài vectơ tổng), TH041_MC_C, SA_C (độ dài vectơ hiệu) - dạng mới;
#   B11_VD060_MC_A_02, SA_A_02 (hợp lực hai lực, góc bất kì).
# Mọi chân trị kiểm bằng toạ độ (ngẫu nhiên hoặc chính xác bằng sympy), không viết tay.
# =====================================================================
import sympy as _sp8
from decimal import Decimal as _Dec8, ROUND_HALF_UP as _HU8

_B8_BO_DIEM = [("A", "B", "C"), ("M", "N", "P"), ("D", "E", "F"), ("I", "J", "K"), ("X", "Y", "Z"), ("O", "A", "B")]


def _b8_ba_diem(loai):
    r"""Câu ``khẳng định nào luôn đúng'' về $\overrightarrow{UV}$ phân tích qua điểm thứ ba $W$.
    loai 'tong': đáp án là tổng theo quy tắc ba điểm; 'hieu': đáp án là hiệu hai vectơ chung điểm đầu (quy tắc trừ).
    Nhiễu chỉ lấy các khẳng định SAI mà vế phải rút gọn được (về $\overrightarrow{VU}$, hai lần một vectơ, ...) để lời
    giải chỉ rõ vì sao sai."""
    ten = list(random.choice(_B8_BO_DIEM))
    U, V, W = random.sample(ten, 3)
    envs = _b5_env_diem(ten)
    trai = _b5_vt(U, V)
    vts = [(X, Y) for X in ten for Y in ten if X != Y and {X, Y} != {U, V}]
    dung, sai = [], []
    for a in vts:
        for b in vts:
            for phep in "+-":
                if a == b or (phep == "+" and a == (b[1], b[0])):
                    continue
                x, y = _b5_vt(*a), _b5_vt(*b)
                ve = _b5_cong(x, y) if phep == "+" else _b5_tru(x, y)
                kd = (r"$%s = %s$" % (trai.tex, ve.tex), ve, a)
                if not _b5_bang(trai, ve, envs):
                    gon = _b5_rut_diem(ve, envs, _b5_cap_trong(ve), ten)
                    if gon != ve.tex:
                        dao = _b5_bang(ve, _b5_vt(V, U), envs)       # vế phải = vectơ đối của vế trái (đảo chiều)
                        if loai == "tong":      # 040: 01 cộng không nối tiếp, 02 kết quả đảo chiều (CLAUDE THEM 02/12/2026)
                            ma = None if phep == "-" else (2 if (a[1] == b[0] or b[1] == a[0]) and dao else
                                                           (1 if not (a[1] == b[0] or b[1] == a[0]) else None))
                        else:                   # 041: 01 trừ đảo chiều, 09 nhầm hiệu thành tổng
                            ma = 9 if phep == "+" else (1 if dao and a[0] == b[0] else None)
                        sai.append(kd + (gon, ma))
                elif loai == "tong" and phep == "+":
                    dung.append(kd)
                elif loai == "hieu" and phep == "-" and a[0] == b[0]:
                    dung.append(kd)
    dap = random.choice(dung)
    random.shuffle(sai)
    # hai nhiễu rút gọn về một vectơ (thường là vectơ đối $\overrightarrow{VU}$, viết dưới hai dạng khác nhau) và một
    # nhiễu dạng hai lần một vectơ (trừ hai vectơ đối nhau)
    mot = [x for x in sai if not x[3].startswith("2")]
    hai = [x for x in sai if x[3].startswith("2")]
    nhieu = mot[:2] + hai[:1]
    for x in sai:
        if len(nhieu) < 3 and x not in nhieu:
            nhieu.append(x)
    ve = dap[1]
    a = dap[2]
    if loai == "tong":
        if a[0] == U:
            ly = (r"By the three-point rule: $%s = %s$, which holds for \emph{every} position of $%s$, $%s$, $%s$."
                  % (ve.tex, trai.tex, U, V, W))
        else:
            ly = (r"By the three-point rule: $%s + %s = %s$; vector addition is commutative, so $%s = %s$, "
                  r"which holds for \emph{every} position of $%s$, $%s$, $%s$."
                  % (_vt(U, W), _vt(W, V), trai.tex, ve.tex, trai.tex, U, V, W))
    else:
        ly = (r"By the subtraction rule (two vectors with the common initial point $%s$): $%s = %s$, which holds for \emph{every} position of "
              r"$%s$, $%s$, $%s$." % (a[0], ve.tex, trai.tex, U, V, W))
    ly += (r"\\ The other statements are false because: "
           + "; ".join(r"$%s = %s \ne %s$" % (n[1].tex, n[3], trai.tex) for n in nhieu) + ".")
    debai = (r"Given three distinct arbitrary points $%s$, $%s$, $%s$. Which of the following statements is always true?"
             % tuple(sorted(ten)))
    return debai, dap[0], [loi(n[4], n[0]) if n[4] else n[0] for n in nhieu], ly


def L10_C4_B8_TH040_MC_A_02(socau, dang=1):
    r"""Tổng hai vectơ theo quy tắc ba điểm: cho ba điểm phân biệt bất kì, chọn khẳng định luôn đúng
    $\overrightarrow{UV} = \overrightarrow{UW} + \overrightarrow{WV}$ (nhiễu trộn tổng, hiệu, đổi chiều). Theo câu mẫu
    cô Lan gửi. Chân trị kiểm bằng ba bộ toạ độ ngẫu nhiên.

    CLAUDE THEM 16/10/2026 - co Lan duyet ke hoach; co Lan duyet lai."""
    cau = ""
    for _ in range(socau):
        debai, dap, nhieu, giai = _b8_ba_diem("tong")
        cau += MC_SA_answer_text(debai, dap, nhieu, giai, 0, 0, dang)
    return cau


def L10_C4_B8_TH041_MC_A_02(socau, dang=1):
    r"""Hiệu hai vectơ, quy tắc trừ: cho ba điểm phân biệt bất kì, chọn khẳng định luôn đúng
    $\overrightarrow{UV} = \overrightarrow{WV} - \overrightarrow{WU}$ (nhiễu trộn tổng, hiệu, đổi chiều). Theo câu mẫu
    cô Lan gửi. Chân trị kiểm bằng ba bộ toạ độ ngẫu nhiên.

    CLAUDE THEM 16/10/2026 - co Lan duyet ke hoach; co Lan duyet lai."""
    cau = ""
    for _ in range(socau):
        debai, dap, nhieu, giai = _b8_ba_diem("hieu")
        cau += MC_SA_answer_text(debai, dap, nhieu, giai, 0, 0, dang)
    return cau


def L10_C4_B8_TH040_MC_B_02(socau, dang=1):
    r"""Tổng hai vectơ theo quy tắc hình bình hành tại một đỉnh ngẫu nhiên: các phương án cùng vế phải là vectơ
    đường chéo $\overrightarrow{XT}$, khác vế trái (cạnh ở đỉnh khác, hai vectơ đối nhau, ra vectơ ngược hướng).
    Theo câu mẫu cô Lan gửi. Chân trị kiểm bằng ba hình bình hành ngẫu nhiên.

    CLAUDE THEM 16/10/2026 - co Lan duyet ke hoach; co Lan duyet lai."""
    cau = ""
    for _ in range(socau):
        ten = list(random.choice(["ABCD", "MNPQ", "EFGH"]))
        envs = []
        for _k in range(3):
            E = {t: complex(random.uniform(-9, 9), random.uniform(-9, 9)) for t in ten[:2] + ten[3:]}
            E[ten[2]] = E[ten[1]] + E[ten[3]] - E[ten[0]]
            envs.append(E)
        k = random.randrange(4)
        X, U, T, W = (ten[(k + i) % 4] for i in range(4))
        phai = _b5_vt(X, T)
        canh = [(ten[i], ten[(i + 1) % 4]) for i in range(4)]
        canh += [(q, p) for p, q in canh]
        dung = [r"$%s + %s = %s$" % (_vt(X, U), _vt(X, W), phai.tex), r"$%s + %s = %s$" % (_vt(X, W), _vt(X, U), phai.tex)]
        dap = random.choice(dung)
        nhom = {"nguoc": [], "khong": [], "cheo_khac": [], "khac": []}
        for a in canh:
            for b in canh:
                if a == b or a == (b[1], b[0]):
                    continue
                l = _b5_cong(_b5_vt(*a), _b5_vt(*b))
                if _b5_bang(l, phai, envs):
                    continue
                kd = (r"$%s = %s$" % (l.tex, phai.tex), l)
                if _b5_bang(l, _b5_nhan(-1, phai), envs):
                    nhom["nguoc"].append(kd)
                elif _b5_bang(l, _B5_0, envs):
                    nhom["khong"].append(kd)
                elif any(_b5_bang(l, _b5_vt(p, q), envs) for p, q in ((U, W), (W, U))):
                    nhom["cheo_khac"].append(kd)
                else:
                    nhom["khac"].append(kd)
        nhieu, ma_n = [], []
        for g in ("nguoc", "khong", "cheo_khac", "khac"):
            if nhom[g] and len(nhieu) < 3:
                nhieu.append(random.choice(nhom[g]))
                ma_n.append({"nguoc": 2, "khong": 6, "cheo_khac": 3, "khac": 5}[g])     # 02/12/2026, co Lan duyet lai
        giai = (r"Apply the parallelogram rule at vertex $%s$: the two sides starting from $%s$ are $%s$, $%s$, and the diagonal "
                r"starting from $%s$ is $%s$, so $%s + %s = %s$."
                % (X, X, _vt(X, U), _vt(X, W), X, phai.tex, _vt(X, U), _vt(X, W), phai.tex))
        giai += (r"\\ The other statements are false because: "
                 + "; ".join(r"$%s = %s \ne %s$" % (l.tex, _b5_rut_diem(l, envs, _b5_cap_trong(l), ten), phai.tex)
                             for _, l in nhieu) + ".")
        debai = r"Given a parallelogram $%s$. Which of the following statements is true?" % "".join(ten)
        cau += MC_SA_answer_text(debai, dap, [loi(m, n[0]) for m, n in zip(ma_n, nhieu)], giai, 0, 0, dang)
    return cau


# ---------------------------------------------------------------------
# TH040_C, TH041_C: độ dài vectơ tổng / hiệu trong hình (hình vuông, hình chữ nhật, hình thoi góc 60 độ, tam giác
# đều, tam giác vuông). Toạ độ CHÍNH XÁC bằng sympy; MC theo cạnh a, SA cho số cụ thể.
# ---------------------------------------------------------------------
_A8 = _sp8.Symbol("a", positive=True)


def _b8_tex(x):
    """LaTeX gọn của một độ dài (có thể chứa a): a\\sqrt{2}, \\dfrac{a\\sqrt{3}}{2}, 2a, a + a\\sqrt{2}, ..."""
    x = _sp8.expand(_sp8.radsimp(_sp8.nsimplify(x)))
    if x == 0:
        return "0"
    phan = []
    for t in sorted(_sp8.Add.make_args(x), key=lambda t: (float(t.subs(_A8, 1)) < 0, t.subs(_A8, 1).is_Rational is False,
                                                          str(t))):
        c, con = t.as_coeff_Mul()
        c = _sp8.Rational(c)
        bac = _sp8.degree(con, _A8) if con.has(_A8) else 0
        can = _sp8.nsimplify(con.subs(_A8, 1))
        than = ""
        if abs(c.p) != 1 or (not bac and can == 1):
            than = str(abs(c.p))
        if bac:
            than += "a" if bac == 1 else "a^%d" % bac
        if can != 1:
            than += r"\sqrt{%s}" % _sp8.nsimplify(can ** 2)
        if c.q != 1:
            than = r"\dfrac{%s}{%d}" % (than, c.q)
        phan.append(("-" if c < 0 else "+", than))
    s = ("-" if phan[0][0] == "-" else "") + phan[0][1]
    for d, t in phan[1:]:
        s += " %s %s" % (d, t)
    return s


def _b8_sa(v):
    """Đáp số SA (<= 4 kí tự): số nguyên giữ nguyên; không thì làm tròn hàng phần trăm (< 10) hoặc hàng phần mười.
    Làm tròn từ giá trị CHÍNH XÁC (sympy, 40 chữ số). -> (chuỗi, 'hàng phần trăm' / 'hàng phần mười' / None)."""
    v = _sp8.nsimplify(v)
    if v.is_Integer:
        return str(int(v)), None
    x = _Dec8(str(v.evalf(40)))
    muc, q = ("nearest hundredth", "0.01") if x < 10 else ("nearest tenth", "0.1")
    t = str(x.quantize(_Dec8(q), rounding=_HU8))
    t = t.rstrip("0").rstrip(".").replace(".", DAU_THAP_PHAN)
    return t, muc


def _b8_ten_moi(da, so=2):
    return [t for t in "MNPQTKHEFGIJ" if t not in da][:so]


def _b8_hinh(kieu, so):
    """Hình cho câu độ dài. so=False: theo cạnh a (MC); so=True: số cụ thể (SA).
    Trả về dict: kieu, dinh (tên đỉnh), O (tên tâm hoặc None), P (toạ độ sympy), L ({frozenset: (độ dài, lí do)}),
    mo(co_O) (câu dẫn)."""
    r3 = _sp8.sqrt(3)
    H = dict(kieu=kieu, O=None)
    if kieu in ("vuong", "hcn", "thoi"):
        ten = random.choice(["ABCD", "MNPQ", "EFGH"])
        A, B, C, D = ten
        if kieu == "vuong":
            p = _A8 if not so else random.randint(2, 9)
            q = p
            P = {A: (0, 0), B: (p, 0), C: (p, p), D: (0, p)}
            mo = r"Given a square $%s$ with side $%s$" % (ten, _b8_tex(p))
        elif kieu == "hcn":
            if not so:
                p, q = random.choice([(_A8, 2 * _A8), (2 * _A8, _A8), (_A8, _A8 * r3), (_A8 * r3, _A8), (3 * _A8, 4 * _A8),
                                      (4 * _A8, 3 * _A8)])
            else:
                p, q = random.choice([(3, 4), (4, 3), (6, 8), (8, 6), (5, 12)] + [tuple(random.sample(range(2, 10), 2))] * 3)
            P = {A: (0, 0), B: (p, 0), C: (p, q), D: (0, q)}
            mo = r"Given a rectangle $%s$ with $%s = %s$, $%s = %s$" % (ten, A + B, _b8_tex(p), A + D, _b8_tex(q))
        else:
            p = _A8 if not so else random.randint(2, 9)
            q = p
            P = {A: (0, 0), B: (p, 0), D: (p / _sp8.Integer(2), p * r3 / 2)}
            P[C] = (P[B][0] + P[D][0], P[B][1] + P[D][1])
            mo = r"Given a rhombus $%s$ with side $%s$ and $\widehat{%s} = 60^\circ$" % (ten, _b8_tex(p), B + A + D)
        O = "O" if "O" not in ten else "I"
        P[O] = ((P[A][0] + P[C][0]) / 2, (P[A][1] + P[C][1]) / 2)
        H.update(dinh=list(ten), O=O, P=P,
                 mo=lambda co_O, mo=mo, O=O: mo + ((r" whose two diagonals intersect at $%s$." % O) if co_O else "."))
        L = {}
        for X, Y, d in ((A, B, p), (B, C, q), (C, D, p), (D, A, q)):
            L[frozenset((X, Y))] = (d, None)
        if kieu in ("vuong", "hcn"):
            cheo = _sp8.sqrt(p ** 2 + q ** 2)
            for X, Y, Z in ((A, B, C), (B, C, D)):
                L[frozenset((X, Z))] = (cheo, r"$%s = \sqrt{%s^2 + %s^2} = \sqrt{%s + %s} = %s$ (Pythagorean theorem in "
                                               r"the triangle $%s$ right-angled at $%s$)"
                                        % (X + Z, X + Y, Y + Z, _b8_tex(_sp8.expand(L[frozenset((X, Y))][0] ** 2)),
                                           _b8_tex(_sp8.expand(L[frozenset((Y, Z))][0] ** 2)), _b8_tex(cheo), X + Y + Z, Y))
            for X in ten:
                L[frozenset((O, X))] = (cheo / 2, r"$%s$ is the midpoint of both diagonals, so $%s = \dfrac{1}{2}%s = %s$"
                                        % (O, O + X, A + C if X in (A, C) else B + D, _b8_tex(cheo / 2)))
        else:
            L[frozenset((B, D))] = (p, r"the triangle $%s$ has $%s = %s$ and $\widehat{%s} = 60^\circ$, so it is equilateral, "
                                       r"$%s = %s$" % (A + B + D, A + B, A + D, B + A + D, B + D, _b8_tex(p)))
            L[frozenset((A, C))] = (p * r3, r"$%s$ is the midpoint of $%s$ and $%s$ is perpendicular to $%s$, so $%s = 2%s = "
                                            r"2\sqrt{%s^2 - %s^2} = 2\sqrt{%s - %s} = %s$"
                                    % (O, A + C, A + C, B + D, A + C, A + O, A + B, B + O, _b8_tex(p ** 2),
                                       _b8_tex(p ** 2 / 4), _b8_tex(p * r3)))
            for X in (B, D):
                L[frozenset((O, X))] = (p / 2, r"$%s = \dfrac{1}{2}%s = %s$" % (O + X, B + D, _b8_tex(p / 2)))
            for X in (A, C):
                L[frozenset((O, X))] = (p * r3 / 2, r"$%s = \dfrac{1}{2}%s = %s$" % (O + X, A + C, _b8_tex(p * r3 / 2)))
        H["L"] = L
        return H
    ten = random.choice(["ABC", "MNP", "DEF"])
    A, B, C = ten
    if kieu == "tg_deu":
        p = _A8 if not so else random.randint(2, 9)
        P = {B: (0, 0), C: (p, 0), A: (p / _sp8.Integer(2), p * r3 / 2)}
        L = {frozenset(c): (p, None) for c in ((A, B), (B, C), (C, A))}
        mo = r"Given an equilateral triangle $%s$ with side $%s$." % (ten, _b8_tex(p))
    else:
        if not so:
            p, q = random.choice([(_A8, _A8 * r3), (_A8 * r3, _A8), (3 * _A8, 4 * _A8), (4 * _A8, 3 * _A8), (_A8, 2 * _A8),
                                  (2 * _A8, _A8)])
        else:
            p, q = random.choice([(6, 8), (8, 6), (3, 4), (5, 12), (12, 5)] + [tuple(random.sample(range(2, 10), 2))] * 3)
        P = {A: (0, 0), B: (p, 0), C: (0, q)}
        bc = _sp8.sqrt(p ** 2 + q ** 2)
        L = {frozenset((A, B)): (p, None), frozenset((A, C)): (q, None),
             frozenset((B, C)): (bc, r"$%s = \sqrt{%s^2 + %s^2} = \sqrt{%s + %s} = %s$ (Pythagorean theorem)"
                                 % (B + C, A + B, A + C, _b8_tex(_sp8.expand(p ** 2)), _b8_tex(_sp8.expand(q ** 2)),
                                    _b8_tex(bc)))}
        mo = r"Given a triangle $%s$ right-angled at $%s$ with $%s = %s$, $%s = %s$." % (ten, A, A + B, _b8_tex(p), A + C, _b8_tex(q))
    H.update(dinh=list(ten), P=P, L=L, mo=lambda co_O, mo=mo: mo, canh=p)
    return H


def _b8_vec(H, X, Y):
    """Vectơ XY bằng số thực (a = 1) - chỉ dùng để so sánh bằng nhau, nhanh hơn sympy."""
    if "Pf" not in H:
        H["Pf"] = {k: (float(_sp8.sympify(x).subs(_A8, 1)), float(_sp8.sympify(y).subs(_A8, 1)))
                   for k, (x, y) in H["P"].items()}
    return (H["Pf"][Y][0] - H["Pf"][X][0], H["Pf"][Y][1] - H["Pf"][X][1])


def _b8_bang_v(u, v):
    return abs(u[0] - v[0]) < 1e-9 and abs(u[1] - v[1]) < 1e-9


def _b8_tim(H, v, diem):
    """Điểm T trong 'diem' với vectơ (Q -> T) = w, v = (Q, w); trả về T hoặc None."""
    Q, w = v
    for T in diem:
        if T != Q and _b8_bang_v(_b8_vec(H, Q, T), w):
            return T
    return None


def _b8_bieu_thuc(H, phep):
    """Liệt kê các biểu thức u + v (phep '+') hoặc u - v ('-') rút được về MỘT đoạn thẳng đã biết độ dài, kèm quy tắc.
    Trả về [(u, v, (X, Y) kết quả, lí do biến đổi, nhóm quy tắc)]."""
    diem = H["dinh"] + ([H["O"]] if H["O"] else [])
    vts = [(X, Y) for X in diem for Y in diem if X != Y]
    ra = []
    for u in vts:
        for v in vts:
            if u == v or u == (v[1], v[0]):
                continue
            P_, Q = u
            R, S = v
            kq, ly, nhom = None, None, None
            if phep == "+":
                if Q == R and P_ != S:
                    kq, nhom = (P_, S), "ba_diem"
                    ly = r"$%s + %s = %s$ (three-point rule)" % (_vt(*u), _vt(*v), _vt(P_, S))
                elif P_ == R:
                    wv = _b8_vec(H, R, S)
                    T = _b8_tim(H, (Q, wv), diem)
                    if T and T != P_:
                        kq, nhom = (P_, T), "hbh"
                        ly = (r"$%s%s%s%s$ is a parallelogram, so $%s + %s = %s$ (parallelogram rule)"
                              % (P_, Q, T, S, _vt(*u), _vt(*v), _vt(P_, T)))
                if kq is None and Q != R and P_ != R:
                    T = _b8_tim(H, (Q, _b8_vec(H, R, S)), diem)
                    if T and T != P_:
                        kq, nhom = (P_, T), "thay"
                        ly = (r"$%s = %s$, so $%s + %s = %s + %s = %s$"
                              % (_vt(*v), _vt(Q, T), _vt(*u), _vt(*v), _vt(*u), _vt(Q, T), _vt(P_, T)))
            else:
                if P_ == R and Q != S:
                    kq, nhom = (S, Q), "tru"
                    ly = r"$%s - %s = %s$ (subtraction rule)" % (_vt(*u), _vt(*v), _vt(S, Q))
                elif Q == S and P_ != R:
                    kq, nhom = (P_, R), "doi"
                    ly = (r"$%s - %s = %s + %s = %s$ (opposite vector, three-point rule)"
                          % (_vt(*u), _vt(*v), _vt(*u), _vt(S, R), _vt(P_, R)))
                elif P_ != R:
                    T = _b8_tim(H, (P_, _b8_vec(H, R, S)), diem)
                    if T and T != Q:
                        kq, nhom = (T, Q), "thay"
                        ly = (r"$%s = %s$, so $%s - %s = %s - %s = %s$ (subtraction rule)"
                              % (_vt(*v), _vt(P_, T), _vt(*u), _vt(*v), _vt(*u), _vt(P_, T), _vt(T, Q)))
            if kq and frozenset(kq) in H["L"]:
                ra.append((u, v, kq, ly, nhom))
    # tứ giác: tổng / hiệu HAI ĐƯỜNG CHÉO (câu mẫu |AC - BD| = 2AB): tách mỗi đường chéo qua một đỉnh để hai vectơ đối
    # nhau triệt tiêu, còn lại hai vectơ cạnh bằng nhau
    if H["kieu"] in ("vuong", "hcn", "thoi"):
        A, B, C, D = H["dinh"]
        for d1 in ((A, C), (C, A)):
            for d2 in ((B, D), (D, B)):
                e2 = d2 if phep == "+" else (d2[1], d2[0])           # u - v = u + (-v)
                xong = False
                for Y in H["dinh"]:
                    for Z in H["dinh"]:
                        if xong or Y in d1 or Z in e2:
                            continue
                        if not _b8_bang_v(_b8_vec(H, Y, d1[1]), _b8_vec(H, e2[1], Z)):
                            continue                              # Y d1[1] và Z e2[1] phải đối nhau
                        w1, w2 = (d1[0], Y), (e2[0], Z)
                        if not _b8_bang_v(_b8_vec(H, *w1), _b8_vec(H, *w2)):
                            continue
                        bt_goc = r"%s %s %s" % (_vt(*d1), phep, _vt(*d2))
                        ly = r"We have $%s = " % bt_goc
                        if phep == "-":
                            ly += r"%s + %s = " % (_vt(*d1), _vt(*e2))
                        ly += (r"\left(%s + %s\right) + \left(%s + %s\right) = %s + %s$ (since $%s + %s = \overrightarrow{0}$). "
                               r"The two vectors $%s$, $%s$ are equal (opposite sides of a parallelogram), so "
                               r"$\left|%s + %s\right| = 2%s$"
                               % (_vt(d1[0], Y), _vt(Y, d1[1]), _vt(e2[0], Z), _vt(Z, e2[1]), _vt(*w1), _vt(*w2),
                                  _vt(Y, d1[1]), _vt(Z, e2[1]), _vt(*w1), _vt(*w2), _vt(*w1), _vt(*w2),
                                  w1[0] + w1[1]))
                        dd, ly_dd = H["L"][frozenset(w1)]
                        ly = (ly[:-1] + r" = %s$" % _b8_tex(2 * dd)) if ly_dd is None else (ly + r", where %s" % ly_dd)
                        ra.append((d1, d2, None, ly, ("hai_cheo", 2 * dd)))
                        xong = True
    # tam giác: tổng hai cạnh chung đỉnh (dựng hình bình hành ngoài hình)
    if phep == "+" and H["kieu"] in ("tg_deu", "tg_vuong"):
        A, B, C = H["dinh"]
        goc = [A, B, C] if H["kieu"] == "tg_deu" else [A]
        for X in goc:
            Y, Z = [t for t in H["dinh"] if t != X]
            if random.random() < 0.5:
                Y, Z = Z, Y
            M, T = _b8_ten_moi(H["dinh"])
            if H["kieu"] == "tg_deu":
                d = H["canh"] * _sp8.sqrt(3)
                ly = (r"Let $%s$ be the midpoint of $%s$ and construct the parallelogram $%s%s%s%s$; then $%s + %s = %s$ (parallelogram "
                      r"rule) and $%s$ is the midpoint of $%s$. An equilateral triangle with side $%s$ has median "
                      r"$%s = %s$, so $%s = 2%s = %s$"
                      % (M, Y + Z, X, Y, T, Z, _vt(X, Y), _vt(X, Z), _vt(X, T), M, X + T, _b8_tex(H["canh"]), X + M,
                         _b8_tex(H["canh"] * _sp8.sqrt(3) / 2), X + T, X + M, _b8_tex(d)))
            else:
                d = H["L"][frozenset((B, C))][0]
                ly = (r"Construct the rectangle $%s%s%s%s$; then $%s + %s = %s$ (parallelogram rule) and $%s = %s$ (the two "
                      r"diagonals of a rectangle are equal). Moreover, %s"
                      % (X, Y, T, Z, _vt(X, Y), _vt(X, Z), _vt(X, T), X + T, B + C, H["L"][frozenset((B, C))][1]))
            ra.append(((X, Y), (X, Z), None, ly, ("tg", d)))
    return ra


def _b8_do_dai(phep, so):
    """Một câu độ dài |u + v| hoặc |u - v|. -> (debai_than, bieu thuc tex, do dai dung, nhieu (do dai), giai)."""
    kieu = _c4_uu_tien("b8_do_dai", ["vuong", "hcn", "thoi", "tg_deu", "tg_vuong"])[0]
    _c4_danh_dau("b8_do_dai", [kieu])
    H = _b8_hinh(kieu, so)
    ds = _b8_bieu_thuc(H, phep)
    nhom = {}
    for x in ds:
        k = x[4][0] if isinstance(x[4], tuple) else x[4]
        nhom.setdefault(k, []).append(x)
    # ưu tiên quy tắc hình bình hành / tam giác (như câu mẫu), rồi các quy tắc khác
    uu = [g for g in nhom if g != "ba_diem"]
    k = random.choice(uu if uu and random.random() < 0.8 else list(nhom))
    # ưu tiên kết quả là đoạn phải tính (đường chéo, nửa đường chéo...) hơn là cạnh đã cho
    kho = [x for x in nhom[k] if not x[2] or H["L"][frozenset(x[2])][1]]
    u, v, kq, ly, nh = random.choice(kho if kho and random.random() < 0.7 else nhom[k])
    if isinstance(nh, tuple):
        d, ly_dd = nh[1], None
    else:
        d, ly_dd = H["L"][frozenset(kq)]
    co_O = H["O"] is not None and H["O"] in u + v
    bt = r"%s %s %s" % (_vt(*u), phep, _vt(*v))
    giai = (ly if not kq else r"Note that %s" % ly) + "."
    if ly_dd:
        giai += r"\\ Moreover, %s." % ly_dd
    giai += r"\\ Therefore $\left|%s\right| = %s$." % (bt, _b8_tex(d))
    du, dv = H["L"][frozenset(u)][0], H["L"][frozenset(v)][0]
    hieu_dd = du - dv if float(_sp8.sympify(du - dv).subs(_A8, 1)) >= 0 else dv - du
    ung = [du + dv, hieu_dd, 2 * d, d / 2] + [x[0] for x in H["L"].values()] + \
          [d * _sp8.sqrt(2), d * _sp8.sqrt(3), d * _sp8.sqrt(3) / 2, d * _sp8.sqrt(2) / 2, 3 * d]
    so_f = lambda x: float(_sp8.sympify(x).subs(_A8, 1))
    nhieu, da, ma_n = [], [so_f(d)], []
    for i, x in enumerate(ung):
        f = so_f(x)
        if f > 1e-9 and all(abs(f - y) > 1e-9 for y in da):
            x = _sp8.radsimp(_sp8.sympify(x))
            if i < 2 or len(_sp8.Add.make_args(_sp8.expand(x))) == 1:     # |u| + |v|, |u| - |v| được hai số hạng
                nhieu.append(x)
                da.append(f)
                # 02/12/2026: 040 -> 07 tổng độ dài, 08 hiệu độ dài, 09 sai đoạn/hệ số; 041 -> 10, 10, 12
                ma_n.append((7 if i == 0 else 8) if phep == "+" and i < 2 else (10 if i < 2 else (9 if phep == "+" else 12)))
    return H["mo"](co_O), bt, d, nhieu, giai, ma_n


def _b8_mc_do_dai(phep, socau, dang):
    cau = ""
    for _ in range(socau):
        mo, bt, d, nhieu, giai, ma_n = _b8_do_dai(phep, False)
        debai = mo + r" The length of vector $%s$ equals" % bt
        # nhiễu thứ nhất luôn là lỗi hay gặp |u| + |v| (nếu khác đáp số), hai nhiễu còn lại chọn ngẫu nhiên
        cap_ = list(zip(nhieu, ma_n))
        chon = cap_[:1] + random.sample(cap_[1:], 2)
        cau += MC_SA_answer_text(debai, "$%s$" % _b8_tex(d), [loi(m, "$%s$" % _b8_tex(x)) for x, m in chon], giai, 0, 0, dang)
    return cau


def _b8_sa_do_dai(phep, socau, dang):
    cau = ""
    for _ in range(socau):
        mo, bt, d, nhieu, giai, ma_n = _b8_do_dai(phep, True)
        dap, muc = _b8_sa(d)
        debai = mo + r" Compute $\left|%s\right|$%s." % (bt, (r" (round the result to the %s)" % muc) if muc else "")
        if muc:
            giai += r" Hence $\left|%s\right| \approx %s$." % (bt, dap)
        ung = [loi(m, _b8_sa(x)[0]) for x, m in zip(nhieu, ma_n)]
        cau += MC_SA_answer_const(debai, dap, [x for x in ung if x != dap] + [str(i) for i in range(1, 20)], giai, 0, 0,
                                  dang)
    return cau


def L10_C4_B8_TH040_MC_C_01(socau, dang=1):
    r"""Độ dài vectơ tổng trong hình (hình vuông, hình chữ nhật, hình thoi góc $60^\circ$, tam giác đều, tam giác vuông):
    đưa tổng về một vectơ (quy tắc ba điểm, hình bình hành, thay vectơ bằng nhau) rồi tính độ dài theo $a$. Nhiễu:
    $\left|\vec u\right| + \left|\vec v\right|$, hiệu hai độ dài, các đoạn khác trong hình. Theo câu mẫu cô Lan gửi.

    CLAUDE THEM 16/10/2026 - co Lan duyet ke hoach; co Lan duyet lai."""
    return _b8_mc_do_dai("+", socau, dang)


def L10_C4_B8_TH040_SA_C_01(socau, dang=2):
    r"""Trả lời ngắn - cùng Dang với TH040_MC_C: độ dài vectơ tổng trong hình với số đo cụ thể; đáp số nguyên hoặc làm
    tròn (<= 4 kí tự).

    CLAUDE THEM 16/10/2026 - co Lan duyet ke hoach; co Lan duyet lai."""
    return _b8_sa_do_dai("+", socau, dang)


def L10_C4_B8_TH041_MC_C_01(socau, dang=1):
    r"""Độ dài vectơ hiệu trong hình (hình vuông, hình chữ nhật, hình thoi góc $60^\circ$, tam giác đều, tam giác vuông):
    đưa hiệu về một vectơ (quy tắc trừ, vectơ đối, thay vectơ bằng nhau) rồi tính độ dài theo $a$.

    CLAUDE THEM 16/10/2026 - co Lan duyet ke hoach; co Lan duyet lai."""
    return _b8_mc_do_dai("-", socau, dang)


def L10_C4_B8_TH041_SA_C_01(socau, dang=2):
    r"""Trả lời ngắn - cùng Dang với TH041_MC_C: độ dài vectơ hiệu trong hình với số đo cụ thể; đáp số nguyên hoặc làm
    tròn (<= 4 kí tự).

    CLAUDE THEM 16/10/2026 - co Lan duyet ke hoach; co Lan duyet lai."""
    return _b8_sa_do_dai("-", socau, dang)


# ---------------------------------------------------------------------
# B11_VD060_A_02: hợp lực của hai lực với góc bất kì (0 độ đến 180 độ), hoặc lực thứ ba giữ vật cân bằng.
# ---------------------------------------------------------------------
_B8_COS = {30: (0, 1, 3), 45: (0, 1, 2), 60: (_Fr5(1, 2), 0, 1), 90: (0, 0, 1), 120: (_Fr5(-1, 2), 0, 1),
           135: (0, -1, 2), 150: (0, -1, 3)}         # cos = r + s*sqrt(m)/2


def _b8_luc_so(v):
    """Độ lớn lực (sympy) -> (chuỗi, có làm tròn): số nguyên giữ nguyên, không thì làm tròn hàng phần mười."""
    v = _sp8.nsimplify(v)
    if v.is_Integer:
        return str(int(v)), False
    t = str(_Dec8(str(v.evalf(40))).quantize(_Dec8("0.1"), rounding=_HU8))
    return t.rstrip("0").rstrip(".").replace(".", DAU_THAP_PHAN), True


def _b8_luc_sinh():
    can_bang = random.random() < 0.5
    while True:
        g = random.choice([0, 180, 90, 60, 120, 45, 135, 30, 150, 60, 120, 135])
        p = random.randint(2, 40)
        q = p if random.random() < 0.3 else random.randint(2, 40)
        if can_bang and (g == 180 and p == q):
            continue
        if not can_bang and g == 0 and random.random() < 0.7:
            continue
        break
    cos = _sp8.cos(_sp8.pi * g / 180)
    R = _sp8.sqrt(_sp8.nsimplify(p * p + q * q + 2 * p * q * cos))
    return can_bang, g, p, q, R


def _b8_luc_cau(dang):
    can_bang, g, p, q, R = _b8_luc_sinh()
    F1, F2, F3 = (r"\overrightarrow{F_%d}" % i for i in (1, 2, 3))
    do = lambda F: r"\left|%s\right|" % F
    if p == q:
        so = r"$%s = %s = %d\ \text{N}$" % (do(F1), do(F2), p)
    else:
        so = r"$%s = %d\ \text{N}$, $%s = %d\ \text{N}$" % (do(F1), p, do(F2), q)
    if g == 0:
        quan_he = r"the two forces $%s$, $%s$ are parallel and point in the same direction" % (F1, F2)
    elif g == 180:
        quan_he = r"the two forces $%s$, $%s$ are parallel and point in opposite directions" % (F1, F2)
    else:
        quan_he = r"the angle between the two vectors $%s$, $%s$ is $%d^\circ$" % (F1, F2, g)
    dap, tron = _b8_luc_so(R)
    lam_tron = r" (round the result to the nearest tenth)" if tron else ""
    if can_bang:
        debai = (r"An object is at rest under the action of three forces $%s$, $%s$, $%s$, where %s and %s. Find the magnitude of the force "
                 r"$%s$%s." % (F1, F2, F3, so, quan_he, F3, lam_tron))
        giai = (r"The object is at rest (in equilibrium), so $%s + %s + %s = \overrightarrow{0}$, hence $%s = -\left(%s + %s\right)$, "
                r"and therefore $%s = \left|%s + %s\right|$.\\ " % (F1, F2, F3, F3, F1, F2, do(F3), F1, F2))
        hoi = do(F3)
    else:
        debai = (r"Two forces $%s$, $%s$ act on the same object, where %s and %s. Find the magnitude of the resultant force "
                 r"$%s + %s$%s." % (F1, F2, so, quan_he, F1, F2, lam_tron))
        giai, hoi = "", r"\left|%s + %s\right|" % (F1, F2)
    tong = r"\left|%s + %s\right|" % (F1, F2)
    if g == 0:
        giai += r"The two forces point in the same direction, so $%s = %d + %d = %d\ \text{N}$." % (tong, p, q, p + q)
    elif g == 180:
        giai += (r"The two forces point in opposite directions, so $%s = \left|%d - %d\right| = %d\ \text{N}$%s." % (tong, p, q, abs(p - q),
                 r" (the two forces are opposite, the resultant force is $\overrightarrow{0}$)" if p == q else ""))
    else:
        R2 = _sp8.nsimplify(R ** 2)
        giai += (r"Let $\overrightarrow{OA} = %s$, $\overrightarrow{OB} = %s$ and construct the parallelogram $OACB$; then "
                 r"$%s + %s = \overrightarrow{OC}$ (parallelogram rule). The triangle $OAC$ has $OA = %d$, $AC = OB = %d$, "
                 r"$\widehat{OAC} = 180^\circ - %d^\circ = %d^\circ$. By the law of cosines:\\ "
                 r"$OC^2 = OA^2 + AC^2 - 2\cdot OA\cdot AC\cdot\cos\widehat{OAC} = %d^2 + %d^2 - 2\cdot %d\cdot %d\cdot\cos %d^\circ "
                 r"= %s$.\\ " % (F1, F2, F1, F2, p, q, g, 180 - g, p, q, p, q, 180 - g, _b8_tex(R2)))
        if tron:
            giai += r"Hence $%s = OC = \sqrt{%s} \approx %s\ \text{N}$." % (tong, _b8_tex(R2), dap)
        else:
            giai += r"Hence $%s = OC = \sqrt{%s} = %s\ \text{N}$." % (tong, _b8_tex(R2), dap)
    if can_bang:
        giai += r"\\ Hence $%s %s %s\ \text{N}$." % (hoi, r"\approx" if tron else "=", dap)
    cos = _sp8.cos(_sp8.pi * g / 180)
    ung = [_ml(1, p + q), _ml(1, abs(p - q)), _ml(3, _sp8.sqrt(_sp8.nsimplify(p * p + q * q - 2 * p * q * cos))), _ml(3, _sp8.sqrt(p * p + q * q))]
    ds = []
    for x in ung:
        t = _b8_luc_so(x)[0]
        if t != dap and t not in ds and (len(t) <= 4 or dang == 1):
            ds.append(t)
    return debai, dap, ds, giai


def L10_C4_B11_VD060_MC_A_02(socau, dang=1):
    r"""Tổng hợp lực: hai lực có góc bất kì ($0^\circ$, $30^\circ$, ..., $180^\circ$), hỏi độ lớn hợp lực hoặc lực thứ ba
    giữ vật đứng yên (cân bằng). Quy tắc hình bình hành + định lí côsin; kết quả nguyên hoặc làm tròn hàng phần mười.
    Nhiễu: cộng độ lớn, hiệu độ lớn, nhầm dấu côsin, bỏ góc. Theo câu mẫu cô Lan gửi (hai lực ngược chiều cùng độ
    lớn; ba lực, $F_1 = F_2 = 25$ N, góc $135^\circ$).

    CLAUDE THEM 16/10/2026 - co Lan duyet ke hoach; co Lan duyet lai."""
    cau = ""
    for _ in range(socau):
        debai, dap, ds, giai = _b8_luc_cau(dang)
        d = float(dap.replace(",", "."))
        du = [_xx4(d + k, 1) for k in (1, -1, 2, -2, 3, 5) if d + k > 0]
        nhieu = [r"$%s\ \text{N}$" % t for t in (ds + [x for x in du if x != dap and x not in ds])[:3]]
        cau += MC_SA_answer_text(debai, r"$%s\ \text{N}$" % dap, nhieu, giai, 0, 0, dang)
    return cau


def L10_C4_B11_VD060_SA_A_02(socau, dang=2):
    r"""Trả lời ngắn - cùng Dang với VD060_MC_A: như VD060_MC_A_02, đáp số (đơn vị N) nguyên hoặc làm tròn hàng phần
    mười, <= 4 kí tự.

    CLAUDE THEM 16/10/2026 - co Lan duyet ke hoach; co Lan duyet lai."""
    cau = ""
    for _ in range(socau):
        debai, dap, ds, giai = _b8_luc_cau(dang)
        debai = debai[:-1] + r" (unit: N)."
        d = float(dap.replace(",", "."))
        du = [_xx4(d + k, 1) for k in (1, -1, 2, -2, 3, 5) if d + k > 0]
        cau += MC_SA_answer_const(debai, dap, ds + du, giai, 0, 0, dang)
    return cau


# ---------------------------------------------------------------------
# B11_VD060_B (vận tốc thực = tổng hai vectơ vận tốc) và VD060_C (hợp lực trong bối cảnh thực tế). Bài toán thực tế
# tách riêng chữ C với VD060_A (không thực tế) theo ý cô Lan 16/10/2026.
# ---------------------------------------------------------------------
_B8_MUC = {0: "nearest whole number", 1: "nearest tenth", 2: "nearest hundredth"}


def _b8_tron(v, so_le):
    """Làm tròn giá trị CHÍNH XÁC (sympy) đến so_le chữ số thập phân -> chuỗi dấu phẩy (bỏ 0 thừa)."""
    v = _sp8.sympify(v)
    if v.is_Rational and (v * 10 ** so_le).is_Integer:
        t = str(_Dec8(str(_sp8.N(v, 40))).quantize(_Dec8(1).scaleb(-so_le), rounding=_HU8))
    else:
        t = str(_Dec8(str(v.evalf(40))).quantize(_Dec8(1).scaleb(-so_le), rounding=_HU8))
    if "." in t:
        t = t.rstrip("0").rstrip(".")
    return t.replace(".", DAU_THAP_PHAN)


def _b8_can_tron(v, so_le):
    """True nếu giá trị chính xác v KHÔNG viết được đúng với so_le chữ số thập phân (phải làm tròn)."""
    v = _sp8.sympify(v)
    return not (v.is_Rational and (v * 10 ** so_le).is_Integer)


def _b8_so(x):
    """Số liệu trong đề (sympy Rational) -> chuỗi dấu phẩy."""
    x = _sp8.sympify(x)
    return str(x) if x.is_Integer else _xx4(float(x), 2)


def _b8_tong_hai(p, q, g):
    """Độ lớn tổng hai vectơ độ lớn p, q, góc g độ (chính xác, sympy)."""
    return _sp8.sqrt(_sp8.sympify(p ** 2 + q ** 2 + 2 * p * q * _sp8.cos(_sp8.pi * g / 180)))


def _b8_giai_tong(u, w, p, q, g, dv, dap, tron):
    """Lời giải |u + w| với |u| = p, |w| = q, góc g: cùng hướng / vuông góc / định lí côsin."""
    tong = r"\left|%s + %s\right|" % (u, w)
    if g == 90:
        gi = (r"Since $%s \perp %s$, the parallelogram constructed on these two vectors is a rectangle, so "
              r"$%s = \sqrt{%s^2 + %s^2} = \sqrt{%s}" % (u, w, tong, _b8_so(p), _b8_so(q), _b8_so(p * p + q * q)))
    else:
        R2 = _sp8.sympify(p ** 2 + q ** 2 + 2 * p * q * _sp8.cos(_sp8.pi * g / 180))
        gt = _b8_tex(R2) if R2.is_Rational or g in (30, 45, 60, 120, 135, 150) else r"\approx %s" % _b8_tron(R2, 2)
        gi = (r"Let $\overrightarrow{OA} = %s$, $\overrightarrow{OB} = %s$ and construct the parallelogram $OACB$; then "
              r"$%s + %s = \overrightarrow{OC}$ (parallelogram rule). The triangle $OAC$ has $OA = %s$, $AC = OB = %s$, "
              r"$\widehat{OAC} = 180^\circ - %d^\circ = %d^\circ$. By the law of cosines:\\ "
              r"$OC^2 = %s^2 + %s^2 - 2\cdot %s\cdot %s\cdot\cos %d^\circ %s%s$.\\ $%s = OC"
              % (u, w, u, w, _b8_so(p), _b8_so(q), g, 180 - g, _b8_so(p), _b8_so(q), _b8_so(p), _b8_so(q), 180 - g,
                 "" if gt.startswith(r"\approx") else "= ", gt, tong))
    return gi + (r" \approx %s$ (%s)." % (dap, dv) if tron else r" = %s$ (%s)." % (dap, dv))


def _b8_nhieu_tong(p, q, g, so_le, dap, them=()):
    """Nhiễu: cộng độ lớn, hiệu độ lớn, nhầm dấu côsin, bỏ góc (định lí Pythagore), rồi số lân cận."""
    cos = _sp8.cos(_sp8.pi * g / 180)
    ung = [_ml(1, p + q), _ml(1, abs(p - q)), _ml(3, _sp8.sqrt(_sp8.sympify(p * p + q * q - 2 * p * q * cos))), _ml(3, _sp8.sqrt(p * p + q * q))]
    ung = [x * k for x in ung for k in ([1] + list(them))]
    ds = []
    for x in ung:
        t = _b8_tron(x, so_le)
        if t != dap and t not in ds and float(t.replace(",", ".")) > 0:
            ds.append(t)
    d = float(dap.replace(",", "."))
    buoc = 10 ** (-so_le) * random.choice([1, 2, 3])
    for k in (1, -1, 2, -2, 3, 5):
        t = _b8_tron(_sp8.sympify(round(d + k * buoc, so_le)), so_le)
        if t != dap and t not in ds and d + k * buoc > 0:
            ds.append(t)
    return ds


def _b8_van_toc():
    """Một câu vận tốc thực. -> (debai không có câu hỏi làm tròn, câu hỏi, đáp số, độ chính xác, nhiễu, lời giải)."""
    bc = _c4_uu_tien("b8_van_toc", ["thuyen_qua_song", "nguoi_boi_qua_song", "flycam_gap_gio"])[0]
    _c4_danh_dau("b8_van_toc", [bc])
    v1, v2 = r"\overrightarrow{v_1}", r"\overrightarrow{v_2}"
    hoi_qd = False
    if bc == "thuyen_qua_song":
        p, q = random.randint(10, 40), random.randint(2, 8)
        g = random.choice([90, 90, 90, random.choice([60, 70, 75, 80, 100, 105, 110, 120])])
        if g == 90:
            huong = r"its bow always points perpendicular to the bank"
        elif g < 90:
            huong = r"its bow always points obliquely downstream, making an angle of $%d^\circ$ with the direction of the current" % g
        else:
            huong = r"its bow always points obliquely upstream, making an angle of $%d^\circ$ with the direction of the current" % g
        de = (r"A motorboat crosses a straight section of a river; %s. The velocity of the boat relative to the water has magnitude $%d$ "
              r"km/h, and the current flows parallel to the bank with speed $%d$ km/h." % (huong, p, q))
        dv, so_le = "km/h", 1
        hoi_qd = random.random() < 0.4
        ten = r"the motorboat"
    elif bc == "nguoi_boi_qua_song":
        p = _sp8.Rational(random.choice([10, 12, 13, 14, 15, 16, 18, 20]), 10)
        q = _sp8.Rational(random.choice([4, 5, 6, 7, 8, 9]), 10)
        g = 90
        de = (r"A person swims across a river, always swimming perpendicular to the bank with a velocity (relative to the "
              r"water) of magnitude $%s$ m/s; the current flows parallel to the bank with speed $%s$ m/s." % (_b8_so(p), _b8_so(q)))
        dv, so_le, ten = "m/s", 2, r"the swimmer"
    else:
        p, q = random.randint(8, 20), random.randint(2, 8)
        g, gio = random.choice([(90, "the north"), (90, "the south"), (45, "the northeast"), (135, "the northwest"),
                                (45, "the southeast"), (135, "the southwest")])
        de = (r"A drone flies east with a velocity (relative to the air) of magnitude $%d$ m/s; the wind blows toward "
              r"%s with speed $%d$ m/s." % (p, gio, q))
        dv, so_le, ten = "m/s", 1, r"flycam"
    R = _b8_tong_hai(p, q, g)
    giai = (r"Let $%s$ be the own velocity and $%s$ the velocity of the %s; the actual velocity is $\vec v = %s + %s$, "
            r"the angle between $%s$ and $%s$ is $%d^\circ$.\\ "
            % (v1, v2, "current" if bc != "flycam_gap_gio" else "wind", v1, v2, v1, v2, g))
    if hoi_qd:
        t = random.choice([(15, _sp8.Rational(1, 4)), (20, _sp8.Rational(1, 3)), (30, _sp8.Rational(1, 2)),
                           (45, _sp8.Rational(3, 4)), (90, _sp8.Rational(3, 2))])
        hoi = r"Find the actual distance travelled by the motorboat after $%d$ minutes" % t[0]
        dap = _b8_tron(R * t[1], 1)
        giai += _b8_giai_tong(v1, v2, p, q, g, dv, _b8_tron(R, 3), _b8_can_tron(R, 3))
        giai += (r"\\ The motorboat moves uniformly in a straight line with speed $\left|\vec v\right|$, so after $%d$ minutes $= %s$ hours it travels "
                 r"$s = \left|\vec v\right|\cdot %s \approx %s$ (km)." % (t[0], _b8_tex(t[1]), _b8_tex(t[1]), dap))
        giai = giai if _b8_can_tron(R * t[1], 1) else giai.replace(r"\approx %s$ (km)" % dap, r"= %s$ (km)" % dap)
        nhieu = _b8_nhieu_tong(p * t[1], q * t[1], g, 1, dap)
        return de, hoi, dap, 1, nhieu, giai, "km", _b8_can_tron(R * t[1], 1)
    hoi = r"Find the actual speed of %s" % ten
    dap = _b8_tron(R, so_le)
    giai += _b8_giai_tong(v1, v2, p, q, g, dv, dap, _b8_can_tron(R, so_le))
    return de, hoi, dap, so_le, _b8_nhieu_tong(p, q, g, so_le, dap), giai, dv, _b8_can_tron(R, so_le)


def _b8_cau_thuc_te(sinh, dang, mc):
    cau = ""
    for _ in range(1):
        de, hoi, dap, so_le, nhieu, giai, dv, tron = sinh()
        lam_tron = (r"round the result to the %s" % _B8_MUC[so_le]) if tron else ""
        if mc:
            debai = de + " " + hoi + ((r" (%s)." % lam_tron) if tron else ".")
            fm = lambda t: r"$%s$ %s" % (t, dv)
            return MC_SA_answer_text(debai, fm(dap), [fm(t) for t in nhieu[:3]], giai, 0, 0, dang)
        debai = de + " " + hoi + r" (unit: %s%s)." % (dv, ("; " + lam_tron) if tron else "")
        return MC_SA_answer_const(debai, dap, nhieu, giai, 0, 0, dang)
    return cau


def L10_C4_B11_VD060_MC_B_01(socau, dang=1):
    r"""Vận tốc thực = tổng hai vectơ vận tốc (bối cảnh thực tế ngẫu nhiên): ca nô qua sông (mũi vuông góc bờ hoặc chếch
    xuôi/ngược dòng; có câu hỏi quãng đường sau t phút), người bơi qua sông, flycam gặp gió (Bắc/Nam, Đông Bắc...).
    Quy tắc hình bình hành (hình chữ nhật khi vuông góc) + định lí côsin; làm tròn. Theo câu mẫu cô Lan gửi (tàu
    $40$ km/h vuông góc dòng nước $5$ km/h).

    CLAUDE THEM 16/10/2026 - co Lan duyet ke hoach; co Lan duyet lai."""
    return "".join(_b8_cau_thuc_te(_b8_van_toc, dang, True) for _ in range(socau))


def L10_C4_B11_VD060_SA_B_01(socau, dang=2):
    r"""Trả lời ngắn - cùng Dang với VD060_MC_B: vận tốc thực (hoặc quãng đường thực) khi tổng hợp hai vận tốc;
    đáp số <= 4 kí tự.

    CLAUDE THEM 16/10/2026 - co Lan duyet ke hoach; co Lan duyet lai."""
    return "".join(_b8_cau_thuc_te(_b8_van_toc, dang, False) for _ in range(socau))


def _b8_luc_thuc_te():
    bc = _c4_uu_tien("b8_luc_thuc_te", ["keo_thuyen", "tau_keo_sa_lan", "keo_kien_hang"])[0]
    _c4_danh_dau("b8_luc_thuc_te", [bc])
    F1, F2 = r"\overrightarrow{F_1}", r"\overrightarrow{F_2}"
    g = random.choice([x for x in range(20, 141, 5) if x not in (90,)] + [random.randint(21, 139)])
    deu = random.random() < 0.35
    if bc == "keo_thuyen":
        p, q, dv = random.randint(40, 150), random.randint(40, 150), "N"
        de = (r"Two people standing on the bank pull a boat with two ropes, with forces $%s$, $%s$ of magnitudes "
              r"$%d$ N and $%d$ N respectively; the angle between the two forces is $%d^\circ$." % (F1, F2, p, q, g))
        can, vat = "the water resistance", "the boat"
    elif bc == "tau_keo_sa_lan":
        p, q, dv = random.randint(20, 90), random.randint(20, 90), "kN"
        de = (r"Two tugboats pull a barge with two cables, with forces $%s$, $%s$ of magnitudes $%d$ kN and "
              r"$%d$ kN respectively; the angle between the two cables is $%d^\circ$." % (F1, F2, p, q, g))
        can, vat = "the water resistance", "the barge"
    else:
        p, q, dv = random.randint(50, 200), random.randint(50, 200), "N"
        de = (r"Two workers pull a crate on a horizontal floor with two ropes, with forces $%s$, $%s$ (parallel "
              r"to the floor) of magnitudes $%d$ N and $%d$ N respectively; the angle between the two forces is $%d^\circ$." % (F1, F2, p, q, g))
        can, vat = "the friction force", "the crate"
    R = _b8_tong_hai(p, q, g)
    dap = _b8_tron(R, 0)
    giai = _b8_giai_tong(F1, F2, p, q, g, dv, dap, _b8_can_tron(R, 0))
    if deu:
        de += (r" It is known that %s moves uniformly in a straight line in the direction of the resultant force and %s (opposite to the motion) balances "
               r"the resultant of the two pulling forces." % (vat, can))
        hoi = r"Find the magnitude of %s" % can
        giai = (r"The object moves uniformly in a straight line, so %s $\overrightarrow{F_c}$ balances the resultant force: "
                r"$\overrightarrow{F_c} = -\left(%s + %s\right)$, hence $\left|\overrightarrow{F_c}\right| = "
                r"\left|%s + %s\right|$.\\ " % (can, F1, F2, F1, F2)) + giai
    else:
        hoi = r"Find the magnitude of the resultant of the two pulling forces acting on %s" % vat
        giai = r"The resultant force is $\vec F = %s + %s$.\\ " % (F1, F2) + giai
    return de, hoi, dap, 0, _b8_nhieu_tong(p, q, g, 0, dap), giai, dv, _b8_can_tron(R, 0)


def L10_C4_B11_VD060_MC_C_01(socau, dang=1):
    r"""Hợp lực trong bối cảnh thực tế ngẫu nhiên: hai người kéo thuyền, hai tàu kéo sà lan, hai công nhân kéo kiện hàng;
    góc bất kì (dùng máy tính cầm tay); hỏi hợp lực hoặc lực cản/ma sát khi vật chuyển động thẳng đều; làm tròn hàng đơn
    vị. Theo câu mẫu cô Lan gửi (kéo thuyền $55$ N, $60$ N, góc $50^\circ$). Tách riêng VD060_A (không thực tế).

    CLAUDE THEM 16/10/2026 - co Lan duyet ke hoach; co Lan duyet lai."""
    return "".join(_b8_cau_thuc_te(_b8_luc_thuc_te, dang, True) for _ in range(socau))


def L10_C4_B11_VD060_SA_C_01(socau, dang=2):
    r"""Trả lời ngắn - cùng Dang với VD060_MC_C: hợp lực (hoặc lực cản) trong bối cảnh thực tế, làm tròn hàng đơn vị.

    CLAUDE THEM 16/10/2026 - co Lan duyet ke hoach; co Lan duyet lai."""
    return "".join(_b8_cau_thuc_te(_b8_luc_thuc_te, dang, False) for _ in range(socau))


# ---------------------------------------------------------------------
# B8_VD040 (LUYỆN TẬP THÊM, ngoài YCCĐ): tập hợp điểm M thoả một đẳng thức độ dài vectơ.
# Cô Lan 16/10/2026: dạng A, _01 ra ĐƯỜNG TRUNG TRỰC (|MP| = |MQ|), _02 ra ĐƯỜNG TRÒN (|MP| = độ dài cố định).
# Cách sinh: đi từ kết quả (MP, MQ, vectơ cố định ZW) rồi "che" bằng các phép biến đổi vectơ của Bài 8: tách theo
# quy tắc ba điểm, thay bằng vectơ bằng nó (cạnh đối hình bình hành, trung điểm), vectơ đối, tính chất trọng tâm
# (GB + GC = AG). Lời giải là các bước ngược lại. Hình: hình bình hành (có thể có tâm O), tam giác có trọng tâm G
# và trung điểm I của một cạnh.
# ---------------------------------------------------------------------
def _b8h_hinh():
    """Hình cho câu tập hợp điểm: dict ten (tên đỉnh), diem (mọi điểm có tên), E (vài bộ toạ độ phức), mo(dung) (câu
    dẫn theo các điểm phụ có dùng), kieu, ly_bang(u, w) (lí do hai vectơ bằng nhau)."""
    if random.random() < 0.5:
        ten = random.choice(["ABCD", "EFGH", "PQRS"])
        A, B, C, D = ten
        envs = []
        for _ in range(3):
            E = {t: complex(random.uniform(-9, 9), random.uniform(-9, 9)) for t in (A, B, D)}
            E[C] = E[B] + E[D] - E[A]
            E["O"] = (E[A] + E[C]) / 2
            envs.append(E)
        phu = {"O": r"whose two diagonals intersect at $O$"}
        trung = {"O": [(A, C), (B, D)]}
        return dict(kieu="hbh", ten=ten, dinh=list(ten), diem=list(ten) + ["O"], E=envs, phu=phu, trung=trung,
                    mo=lambda dung: r"Given a parallelogram $%s$%s." % (ten, (" with " + phu["O"]) if "O" in dung else ""))
    ten = random.choice(["ABC", "DEF", "PQR"])
    A, B, C = ten
    _, Y, Z = random.sample(ten, 3) if False else (None,) + tuple(random.sample([B, C, A], 2))
    envs = []
    for _ in range(3):
        E = {t: complex(random.uniform(-9, 9), random.uniform(-9, 9)) for t in ten}
        E["G"] = (E[A] + E[B] + E[C]) / 3
        E["I"] = (E[Y] + E[Z]) / 2
        envs.append(E)
    phu = {"G": r"the centroid $G$", "I": r"$I$ is the midpoint of the side $%s$" % "".join(sorted(Y + Z))}
    trung = {"I": [(Y, Z)]}

    def mo(dung):
        k = [x for x in ("G", "I") if x in dung]
        if not k:
            return r"Given a triangle $%s$." % ten
        if k[0] == "G":
            return r"Given a triangle $%s$ with %s%s." % (ten, phu["G"], (", " + phu["I"]) if len(k) > 1 else "")
        return r"Given a triangle $%s$, %s." % (ten, phu["I"])
    return dict(kieu="tg", ten=ten, dinh=list(ten), diem=list(ten) + ["G", "I"], E=envs, phu=phu, trung=trung, mo=mo)


def _b8h_v(H, U, V, k=0):
    return H["E"][k][V] - H["E"][k][U]


def _b8h_bang(H, u, w):
    return all(abs(_b8h_v(H, *u, k) - _b8h_v(H, *w, k)) < 1e-9 for k in range(len(H["E"])))


def _b8h_ly_bang(H, u, w):
    """Lí do vectơ u = w (u, w là cặp điểm)."""
    for c, ds in H["trung"].items():
        if c in u + w:
            for X, Y in ds:
                if set(u + w) <= {c, X, Y}:
                    return r"$%s$ is the midpoint of $%s$" % (c, X + Y)
    return r"$%s$ is a parallelogram" % H["ten"]


def _b8h_che(H, u):
    """Che một vectơ u = (U, V) của hình. -> (danh sách hạng tử [(dấu, U, V)], câu giải thích ngược hoặc None)."""
    U, V = u
    lua = []
    bang = [(X, Y) for X in H["diem"] for Y in H["diem"] if X != Y and (X, Y) != u and _b8h_bang(H, (X, Y), u)]
    if bang:
        lua.append("bang")
    if H["kieu"] == "tg" and "G" in u and (set(u) - {"G"}) <= set(H["dinh"]):
        lua += ["trong_tam", "trong_tam"]
    lua.append("doi")
    k = random.choice(lua)
    if k == "bang":
        w = random.choice(bang)
        return [(1,) + w], r"$%s = %s$ (since %s)" % (_vt(*w), _vt(U, V), _b8h_ly_bang(H, w, u))
    if k == "doi":
        return [(-1, V, U)], None
    dinh = [t for t in H["dinh"] if t not in u]                    # hai đỉnh còn lại
    if U == "G":                                                   # GA = BG + CG
        hang = [(1, dinh[0], "G"), (1, dinh[1], "G")]
    else:                                                          # AG = GB + GC
        hang = [(1, "G", dinh[0]), (1, "G", dinh[1])]
    return hang, (r"$%s + %s = %s$ (since $G$ is the centroid, $\overrightarrow{G%s} + \overrightarrow{G%s} + "
                  r"\overrightarrow{G%s} = \overrightarrow{0}$)" % (_vt(*hang[0][1:]), _vt(*hang[1][1:]), _vt(U, V),
                                                                   *H["dinh"]))


def _b8h_tex(hang):
    s = ""
    for i, (d, U, V) in enumerate(hang):
        s += ("" if i == 0 and d > 0 else (" - " if d < 0 else " + ")) + _vt(U, V)
    return s.lstrip()


def _b8h_bieu_thuc(H, dau, cuoi, co_M):
    """Biểu thức che của vectơ dau -> cuoi (đi qua 1-2 điểm trung gian). co_M: dau là 'M' (hạng tử MX giữ nguyên).
    -> (tex, các bước giải thích, tex dạng chuỗi ba điểm)."""
    while True:
        so_buoc = random.choice([1, 2]) if co_M else random.choice([2, 2, 3])
        chuoi = [dau]
        trung_gian = [p for p in H["diem"] if p not in (dau, cuoi)]
        random.shuffle(trung_gian)
        chuoi += trung_gian[:so_buoc - 1] + [cuoi] if not co_M else [trung_gian[0]] + trung_gian[1:so_buoc] + [cuoi]
        hop = list(zip(chuoi, chuoi[1:]))
        hang, buoc, so_che = [], [], 0
        for i, u in enumerate(hop):
            if co_M and i == 0:
                hang.append((1,) + u)
                continue
            h, ly = _b8h_che(H, u) if random.random() < 0.85 else ([(1,) + u], None)
            so_che += h != [(1,) + u]
            hang += h
            if ly:
                buoc.append(ly)
        if so_che >= 1 and len(hang) >= 3 - (0 if co_M else 1) and len(hang) <= 4 and any(h[0] > 0 for h in hang):
            break
    dau_hang = hang[:1] if co_M else []
    con = hang[1:] if co_M else hang
    random.shuffle(con)
    hang = dau_hang + con
    if not co_M and hang[0][0] < 0:
        hang = sorted(hang, key=lambda h: h[0] < 0)
    return _b8h_tex(hang), buoc, " + ".join(_vt(*u) for u in hop), hop


def _b8h_giai(tex, buoc, chuoi, kq):
    gi = r"$%s = %s = %s$." % (tex, chuoi, kq)
    if buoc:
        return r"We have " + "; ".join(buoc) + r". Hence " + gi
    return r"Rewrite the subtracted vectors as opposite vectors and use the three-point rule: " + gi


def _b8_tap_hop(kieu):
    """kieu 'trung_truc' (dạng A_01) hoặc 'duong_tron' (A_02). -> (debai đầu, dk tex, dap, nhieu, giai_a, dap_a, giai_b)."""
    H = _b8h_hinh()
    tt = lambda X, Y: r"the perpendicular bisector of the segment $%s$" % "".join(sorted((X, Y))) if X != Y else None
    tron = lambda T, r: r"the circle with center $%s$ and radius $%s$" % (T, r)
    diem = H["diem"]
    if kieu == "trung_truc":
        while True:
            P, Q = random.sample(diem, 2)
            t1, b1, c1, h1 = _b8h_bieu_thuc(H, "M", P, True)
            t2, b2, c2, h2 = _b8h_bieu_thuc(H, "M", Q, True)
            X1, X2 = h1[0][1], h2[0][1]
            if X1 != X2 and {X1, X2} != {P, Q} and t1 != t2 and (b1 or b2):
                break
        dk = r"\left|%s\right| = \left|%s\right|" % (t1, t2)
        dap = tt(P, Q)
        ung = [_ml(5, tt(X1, X2)), _ml(5, tt(P, X2) if X2 != Q else tt(X1, Q)), _ml(5, r"the line $%s$" % "".join(sorted((P, Q)))),
               _ml(5, r"the circle with diameter $%s$" % "".join(sorted((P, Q))))]
        giai_a = _b8h_giai(t1, b1, c1, _vt("M", P)) + r"\\ " + _b8h_giai(t2, b2, c2, _vt("M", Q))
        dap_a = r"%s = %s,\ %s = %s" % (t1, _vt("M", P), t2, _vt("M", Q))
        giai_b = (r"The condition becomes $\left|%s\right| = \left|%s\right|$, that is $M%s = M%s$: $M$ is equidistant from the two points "
                  r"$%s$, $%s$. Hence the set of points $M$ is %s." % (_vt("M", P), _vt("M", Q), P, Q, P, Q, dap))
        dung = set(t1 + t2)
    else:
        while True:
            P = random.choice(diem)
            Z, W = random.sample(H["dinh"], 2)                    # bán kính là một cạnh / đường chéo của hình
            t1, b1, c1, h1 = _b8h_bieu_thuc(H, "M", P, True)
            X1 = h1[0][1]
            if random.random() < 0.4:                              # |MW - MZ| = ZW (quy tắc trừ)
                t2 = r"%s - %s" % (_vt("M", W), _vt("M", Z))
                g2 = r"$%s = %s$ (subtraction rule)" % (t2, _vt(Z, W))
                ban_kinh_sai = None
            else:
                t2, b2, c2, h2 = _b8h_bieu_thuc(H, Z, W, False)
                g2 = _b8h_giai(t2, b2, c2, _vt(Z, W))[:-1]
                ban_kinh_sai = "".join(h2[0])
            if X1 != P and (b1 or (ban_kinh_sai and b2)):
                break
        r = "".join(sorted(Z + W))
        dk = r"\left|%s\right| = \left|%s\right|" % (t1, t2)
        dap = tron(P, r)
        ung = [_ml(5, tron(X1, r)), _ml(5, r"the circle with diameter $%s$" % r), _ml(5, tt(P, X1)),
               _ml(5, tron(P, ban_kinh_sai) if ban_kinh_sai and set(ban_kinh_sai) != set(r) else tron(P, r[0] + P)
               if r[0] != P else None)]
        giai_a = _b8h_giai(t1, b1, c1, _vt("M", P)) + r"\\ " + g2 + r", so $\left|%s\right| = %s$." % (t2, r)
        dap_a = r"%s = %s,\ \left|%s\right| = %s" % (t1, _vt("M", P), t2, r)
        giai_b = (r"The condition becomes $M%s = %s$ ($%s$ is a fixed length). Hence the set of points $M$ is %s."
                  % (P, r, r, dap))
        dung = set(t1 + t2 + P)
    nhieu = []
    for x in ung:
        if x and x != dap and x not in nhieu:
            nhieu.append(x)
    return H["mo"](dung), dk, dap, nhieu, giai_a, dap_a, giai_b


def _b8_vd040_mc(kieu, socau, dang):
    cau = ""
    for _ in range(socau):
        mo, dk, dap, nhieu, ga, da, gb = _b8_tap_hop(kieu)
        debai = mo + r" The set of points $M$ satisfying $%s$ is" % dk
        cau += MC_SA_answer_text(debai, dap, nhieu[:3], ga + r"\\ " + gb, 0, 0, dang)
    return cau


def L10_C4_B8_VD040_MC_A_01(socau, dang=1):
    r"""Tập hợp điểm $M$ là ĐƯỜNG TRUNG TRỰC: điều kiện $\left|\ldots\right| = \left|\ldots\right|$ mỗi vế rút gọn về
    $\overrightarrow{MP}$, $\overrightarrow{MQ}$ (quy tắc ba điểm, vectơ bằng nhau trong hình bình hành / trung điểm,
    vectơ đối, tính chất trọng tâm). Hình bình hành (có thể có tâm $O$) hoặc tam giác có trọng tâm $G$, trung điểm $I$.
    LUYỆN TẬP THÊM. Theo câu tự luận cô Lan gửi.

    CLAUDE THEM 16/10/2026 - co Lan duyet ke hoach (dang A: _01 trung truc, _02 duong tron); luyen tap them."""
    return _b8_vd040_mc("trung_truc", socau, dang)


def L10_C4_B8_VD040_MC_A_02(socau, dang=1):
    r"""Tập hợp điểm $M$ là ĐƯỜNG TRÒN: vế chứa $M$ rút gọn về $\overrightarrow{MP}$, vế kia là độ dài không đổi (vectơ
    của hình viết dưới dạng phức tạp hoặc $\overrightarrow{MW} - \overrightarrow{MZ}$) -> đường tròn tâm $P$, bán kính
    $ZW$. Tâm, bán kính thay đổi (đỉnh, tâm $O$, trọng tâm $G$, trung điểm $I$).

    CLAUDE THEM 16/10/2026 - co Lan duyet ke hoach (dang A: _01 trung truc, _02 duong tron); luyen tap them."""
    return _b8_vd040_mc("duong_tron", socau, dang)


def L10_C4_B8_VD040_TL_A_01(socau, dong=1):
    r"""Tự luận - cùng Dang với VD040_MC_A: a) rút gọn các vectơ trong điều kiện; b) tìm tập hợp điểm $M$ (đường trung
    trực hoặc đường tròn).

    CLAUDE THEM 16/10/2026 - co Lan duyet ke hoach; luyen tap them; co Lan duyet lai."""
    cau = ""
    for _ in range(socau):
        mo, dk, dap, nhieu, ga, da, gb = _b8_tap_hop(random.choice(["trung_truc", "duong_tron"]))
        hoi_a = r"Simplify the vector expressions in the equality $%s$." % dk
        hoi_b = r"Find the set of points $M$ satisfying $%s$." % dk
        dap_b = r"\text{%s}" % dap.replace("$", "")
        cau += TL_answer_text(mo, [(hoi_a, da, ga), (hoi_b, dap_b, gb)], 0, 0, dong)
    return cau


# =====================================================================
# BÀI 8 MỨC NHẬN BIẾT (cô Lan 17/10/2026: "NB tổng hiệu bài 8 chưa có - nhận biết các khái niệm tổng hiệu vectơ cơ
# bản"; cô duyệt kế hoạch ID). Đơn vị NB040, NB041, NB042 DƯỚI YCCĐ TH của Bộ (không phải ngoài YCCĐ).
#   NB040_MC_A, NB041_MC_A, NB042_MC_A: điền khuyết / gọi tên quy tắc, tính chất (chỉ MC: bản SA vô lý);
#   NB040_MC_B + SA_B, NB041_MC_B + SA_B: chọn / đếm khẳng định đúng về khái niệm.
# Tên điểm, tên vectơ ngẫu nhiên mỗi lần sinh.
# =====================================================================
_B8NB_TEN = list("ABCDEFHIKNPQ")
_B8NB_TU = [("a", "b", "c"), ("u", "v", "w"), ("x", "y", "z")]


def _b8nb_ten():
    X, Y, Z, T = random.sample(_B8NB_TEN, 4)
    a, b, c = (r"\overrightarrow{%s}" % t for t in random.choice(_B8NB_TU))
    return X, Y, Z, T, a, b, c


_B8NB_QT = ["the three-point rule", "the parallelogram rule", "the subtraction rule", "the commutative property of vector addition"]


def _b8nb_dien_tong():
    """Kho điền khuyết về tổng hai vectơ. -> [(câu dẫn, đáp án, [nhiễu], lời giải)]."""
    X, Y, Z, T, a, b, c = _b8nb_ten()
    v = _vt
    return [
        (r"Given two vectors $%s$, $%s$. Take an arbitrary point $%s$ and draw $%s = %s$ and $%s = %s$. Then the vector $%s + %s$ is"
         % (a, b, X, v(X, Y), a, v(Y, Z), b, a, b), "$%s$" % v(X, Z), ["$%s$" % v(Z, X), "$%s$" % v(Y, X), "$%s$" % v(Z, Y)],
         r"By the definition of the sum of two vectors: draw $%s = %s$, $%s = %s$, then $%s + %s = %s$." % (v(X, Y), a, v(Y, Z), b, a, b,
                                                                                    v(X, Z))),
        (r"For any three points $%s$, $%s$, $%s$, the equality $%s + %s = %s$ is called" % (X, Y, Z, v(X, Y), v(Y, Z), v(X, Z)),
         _B8NB_QT[0], _B8NB_QT[1:], r"The equality $%s + %s = %s$ is the three-point rule." % (v(X, Y), v(Y, Z), v(X, Z))),
        (r"Given a parallelogram $%s$. The equality $%s + %s = %s$ is called" % (X + Y + Z + T, v(X, Y), v(X, T), v(X, Z)),
         _B8NB_QT[1], [_B8NB_QT[0], _B8NB_QT[2], _B8NB_QT[3]],
         r"For the parallelogram $%s$: $%s + %s = %s$ is the parallelogram rule." % (X + Y + Z + T, v(X, Y), v(X, T), v(X, Z))),
        (r"Given a parallelogram $%s$. By the parallelogram rule, $%s + %s$ equals" % (X + Y + Z + T, v(X, Y), v(X, T)),
         "$%s$" % v(X, Z), ["$%s$" % v(Y, T), "$%s$" % v(T, Y), "$%s$" % v(Z, X)],
         r"Parallelogram rule: the sum of the two side vectors starting from vertex $%s$ is the diagonal vector starting from $%s$: "
         r"$%s + %s = %s$." % (X, X, v(X, Y), v(X, T), v(X, Z))),
        (r"By the three-point rule, for any three points $%s$, $%s$, $%s$, $%s + %s$ equals" % (X, Y, Z, v(X, Y), v(Y, Z)),
         "$%s$" % v(X, Z), ["$%s$" % v(Z, X), "$%s$" % v(Y, Y), "$%s$" % v(X, Y)],
         r"Three-point rule: $%s + %s = %s$." % (v(X, Y), v(Y, Z), v(X, Z))),
        (r"For every vector $%s$, the sum $%s + \overrightarrow{0}$ equals" % (a, a), "$%s$" % a,
         [r"$\overrightarrow{0}$", "$-%s$" % a, "$%s + %s$" % (a, a)],
         r"Adding the zero vector to any vector gives that vector: $%s + \overrightarrow{0} = %s$." % (a, a)),
        (r"For any point $%s$, the vector $%s$ is" % (X, v(X, X)), r"the zero vector",
         [r"the opposite vector of $%s$" % v(X, Y), r"the vector of length $1$", r"not a vector"],
         r"A vector whose initial and terminal points coincide is the zero vector: $%s = \overrightarrow{0}$." % v(X, X)),
    ]


def _b8nb_dien_hieu():
    X, Y, Z, T, a, b, c = _b8nb_ten()
    v = _vt
    return [
        (r"The opposite vector of the vector $%s$ is" % v(X, Y), "$%s$" % v(Y, X),
         ["$%s$" % v(X, Y), r"$\overrightarrow{0}$", "$-%s$" % v(Y, X)],
         r"The opposite vector of $%s$ is the vector with the same length and opposite direction, that is $%s$: $-%s = %s$." % (v(X, Y), v(Y, X), v(X, Y),
                                                                                        v(Y, X))),
        (r"The opposite vector of the zero vector is", "the zero vector",
         ["does not exist", r"every vector different from $\overrightarrow{0}$", r"the vector of length $1$"],
         r"The opposite vector of $\overrightarrow{0}$ is $\overrightarrow{0}$."),
        (r"Two opposite vectors are two vectors that", "have the same length and opposite directions",
         ["have the same length and the same direction", "opposite direction", "of the same length"],
         r"The opposite vector of $\vec a$ is the vector with the same length as and opposite direction to $\vec a$."),
        (r"Given two vectors $%s$, $%s$. The difference $%s - %s$ is" % (a, b, a, b), r"$%s + \left(-%s\right)$" % (a, b),
         [r"$%s + \left(-%s\right)$" % (b, a), r"$-%s - %s$" % (a, b), r"$%s + %s$" % (a, b)],
         r"By definition: $%s - %s = %s + \left(-%s\right)$ (add the opposite vector of $%s$)." % (a, b, a, b, b)),
        (r"For any three points $%s$, $%s$, $%s$, the equality $%s - %s = %s$ is called" % (Z, X, Y, v(Z, Y), v(Z, X), v(X, Y)),
         _B8NB_QT[2], [_B8NB_QT[0], _B8NB_QT[1], _B8NB_QT[3]],
         r"Two vectors with the common initial point $%s$: $%s - %s = %s$ is the subtraction rule." % (Z, v(Z, Y), v(Z, X), v(X, Y))),
        (r"For every vector $%s$, the sum $%s + \left(-%s\right)$ equals" % (a, a, a), r"$\overrightarrow{0}$",
         ["$%s$" % a, "$-%s$" % a, "$%s + %s$" % (a, a)],
         r"The sum of a vector and its opposite vector is the zero vector: $%s + \left(-%s\right) = \overrightarrow{0}$." % (a, a)),
        (r"If $%s + %s = \overrightarrow{0}$, then" % (a, b), r"$%s$ is the opposite vector of $%s$" % (b, a),
         [r"$%s = %s$" % (a, b), r"$%s$ and $%s$ have the same direction" % (a, b), r"$%s = \overrightarrow{0}$" % a],
         r"$%s + %s = \overrightarrow{0}$ if and only if $%s = -%s$, that is $%s$ is the opposite vector of $%s$." % (a, b, b, a, b, a)),
    ]


def _b8nb_dien_tinh_chat():
    X, Y, Z, T, a, b, c = _b8nb_ten()
    TEN = [_ml(4, "the commutative property"), _ml(4, "the associative property"), _ml(4, "the zero-vector property"), _ml(4, "the three-point rule")]
    dang_thuc = [r"$%s + %s = %s + %s$" % (a, b, b, a),
                 r"$\left(%s + %s\right) + %s = %s + \left(%s + %s\right)$" % (a, b, c, a, b, c),
                 r"$%s + \overrightarrow{0} = \overrightarrow{0} + %s = %s$" % (a, a, a)]
    ra = []
    for i in range(3):
        ra.append((r"For any vectors $%s$, $%s$, $%s$, the equality %s expresses" % (a, b, c, dang_thuc[i]),
                   TEN[i] + " of vector addition" if i < 2 else TEN[i],
                   [_lk(1 if (i < 2 and j < 2) else 2, t + (" of vector addition" if j < 2 else ""))
                    for j, t in enumerate(TEN) if j != i],
                   r"%s is %s." % (dang_thuc[i], TEN[i] + (" of vector addition" if i < 2 else ""))))
        sai = [_lk(1 if (i < 2 and j < 2) else 2, dang_thuc[j]) for j in range(3) if j != i] + [
            _lk(3 + i, [r"$%s + %s = %s - %s$" % (a, b, b, a), r"$\left(%s + %s\right) + %s = %s + \left(%s - %s\right)$" % (a, b, c, a, b, c),
                        r"$%s + \overrightarrow{0} = \overrightarrow{0}$" % a][i])]
        ra.append((r"For any vectors $%s$, $%s$, $%s$, %s of vector addition is written as"
                   % (a, b, c, TEN[i] if i < 2 else "the zero-vector property"), dang_thuc[i], sai,
                   r"%s is %s." % (dang_thuc[i], TEN[i] + (" of vector addition" if i < 2 else ""))))
    return ra


# Ma loi 02/12/2026 (co Lan duyet lai): (kho, chi so cau) -> ma theo thu tu danh sach nhieu; None = .00
_B8NB_MA_DIEN = {
    ("b8nb_dien_tong", 0): [2, None, None], ("b8nb_dien_tong", 1): [18, 18, 18], ("b8nb_dien_tong", 2): [18, 18, 18],
    ("b8nb_dien_tong", 3): [3, 3, 2], ("b8nb_dien_tong", 4): [2, None, None],
    ("b8nb_dien_hieu", 0): [4, None, 4], ("b8nb_dien_hieu", 1): [7, 7, 7], ("b8nb_dien_hieu", 2): [4, None, 5],
    ("b8nb_dien_hieu", 3): [9, 9, 9], ("b8nb_dien_hieu", 6): [4, 4, None],
}


def _b8nb_mc_dien(kho, ten_kho, socau, dang):
    cau = ""
    for _ in range(socau):
        ds = kho()
        i = _c4_uu_tien(ten_kho, list(range(len(ds))))[0]
        _c4_danh_dau(ten_kho, [i])
        mo, dung, sai, ly = ds[i]
        m_ = dict(zip(sai, _B8NB_MA_DIEN.get((ten_kho, i), [])))       # 02/12/2026: ma loi theo vi tri phuong an nhieu
        cau += MC_SA_answer_text(mo, dung, [_lk(m_.get(x), x) for x in random.sample(sai, 3)], ly, 0, 0, dang)
    return cau


def L10_C4_B8_NB040_MC_A_01(socau, dang=1):
    r"""Nhận biết tổng hai vectơ: điền khuyết định nghĩa tổng, quy tắc ba điểm, quy tắc hình bình hành, cộng với
    vectơ-không; gọi tên quy tắc từ đẳng thức. Tên điểm, tên vectơ ngẫu nhiên; kho xoay vòng.

    CLAUDE THEM 17/10/2026 - chi MC (ban SA vo ly); co Lan duyet ke hoach; co Lan duyet lai."""
    return _b8nb_mc_dien(_b8nb_dien_tong, "b8nb_dien_tong", socau, dang)


def L10_C4_B8_NB041_MC_A_01(socau, dang=1):
    r"""Nhận biết vectơ đối, hiệu hai vectơ: vectơ đối của $\overrightarrow{XY}$, của vectơ-không, định nghĩa hai vectơ
    đối nhau, định nghĩa hiệu, gọi tên quy tắc trừ, $\vec a + (-\vec a)$. Tên điểm, tên vectơ ngẫu nhiên.

    CLAUDE THEM 17/10/2026 - chi MC (ban SA vo ly); co Lan duyet ke hoach; co Lan duyet lai."""
    return _b8nb_mc_dien(_b8nb_dien_hieu, "b8nb_dien_hieu", socau, dang)


def L10_C4_B8_NB042_MC_A_01(socau, dang=1):
    r"""Nhận biết tính chất của phép cộng vectơ: cho đẳng thức, gọi tên tính chất (giao hoán, kết hợp, vectơ-không);
    hoặc cho tên tính chất, chọn đẳng thức đúng. Tên vectơ ngẫu nhiên.

    CLAUDE THEM 17/10/2026 - chi MC (ban SA vo ly); co Lan duyet ke hoach; co Lan duyet lai."""
    return _b8nb_mc_dien(_b8nb_dien_tinh_chat, "b8nb_dien_tinh_chat", socau, dang)


# ---------------------------------------------------------------- B: khẳng định đúng / sai về khái niệm
def _b8nb_kd_tong():
    """[(phát biểu (có $...$), đúng?, lí do)] về tổng hai vectơ."""
    X, Y, Z, T, a, b, c = _b8nb_ten()
    v = _vt
    h = X + Y + Z + T
    return [
        (r"For any three points $%s$, $%s$, $%s$, $%s + %s = %s$" % (X, Y, Z, v(X, Y), v(Y, Z), v(X, Z)), True, "that is the three-point rule"),
        (r"If $%s$ is a parallelogram, then $%s + %s = %s$" % (h, v(X, Y), v(X, T), v(X, Z)), True, "that is the parallelogram rule"),
        (r"For every vector $%s$, $%s + \overrightarrow{0} = %s$" % (a, a, a), True, "adding the zero vector does not change a vector"),
        (r"For all vectors $%s$, $%s$: $%s + %s = %s + %s$" % (a, b, a, b, b, a), True, "vector addition is commutative"),
        (r"The sum of two vectors is a vector", True, "by definition, the sum of two vectors is a vector"),
        (r"For any two points $%s$, $%s$, $%s + %s = \overrightarrow{0}$" % (X, Y, v(X, Y), v(Y, X)), True,
         r"by the three-point rule $%s + %s = %s = \overrightarrow{0}$" % (v(X, Y), v(Y, X), v(X, X))),
        (r"For any three points $%s$, $%s$, $%s$, $%s + %s = %s$" % (X, Y, Z, v(X, Y), v(Y, Z), v(Z, X)), False,
         r"by the three-point rule $%s + %s = %s$, not $%s$" % (v(X, Y), v(Y, Z), v(X, Z), v(Z, X))),
        (r"For any three points $%s$, $%s$, $%s$, $%s + %s = %s$" % (X, Y, Z, v(X, Y), v(X, Z), v(Y, Z)), False,
         "the three-point rule needs the terminal point of the first vector to coincide with the initial point of the second"),
        (r"If $%s$ is a parallelogram, then $%s + %s = %s$" % (h, v(X, Y), v(X, T), v(Y, T)), False,
         r"by the parallelogram rule $%s + %s = %s$" % (v(X, Y), v(X, T), v(X, Z))),
        (r"For every vector $%s$, $%s + \overrightarrow{0} = \overrightarrow{0}$" % (a, a), False,
         r"$%s + \overrightarrow{0} = %s$" % (a, a)),
        (r"For all vectors $%s$, $%s$: $\left|%s + %s\right| = \left|%s\right| + \left|%s\right|$" % (a, b, a, b, a, b), False,
         "it holds only when the two vectors have the same direction (or one of them is the zero vector)"),
        (r"The sum of two vectors is a number", False, "the sum of two vectors is a vector"),
    ]


def _b8nb_kd_hieu():
    X, Y, Z, T, a, b, c = _b8nb_ten()
    v = _vt
    return [
        (r"The opposite vector of $%s$ is $%s$" % (v(X, Y), v(Y, X)), True, "these two vectors have the same length and opposite directions"),
        (r"The opposite vector of the zero vector is the zero vector", True, r"$-\overrightarrow{0} = \overrightarrow{0}$"),
        (r"For all vectors $%s$, $%s$: $%s - %s = %s + \left(-%s\right)$" % (a, b, a, b, a, b), True, "that is the definition of the difference of two vectors"),
        (r"For any three points $%s$, $%s$, $%s$, $%s - %s = %s$" % (Z, X, Y, v(Z, Y), v(Z, X), v(X, Y)), True, "that is the subtraction rule"),
        (r"Two opposite vectors have the same length", True, "the opposite vector has the same length as and the opposite direction to the given vector"),
        (r"For every vector $%s$, $%s + \left(-%s\right) = \overrightarrow{0}$" % (a, a, a), True, "the sum of a vector and its opposite vector is the zero vector"),
        (r"The opposite vector of $%s$ is $%s$" % (v(X, Y), v(X, Y)), False, r"the opposite vector of $%s$ is $%s$" % (v(X, Y), v(Y, X))),
        (r"Two opposite vectors have the same direction", False, "two opposite vectors have opposite directions"),
        (r"For all vectors $%s$, $%s$: $%s - %s = %s - %s$" % (a, b, a, b, b, a), False,
         r"$%s - %s$ and $%s - %s$ are opposite vectors" % (a, b, b, a)),
        (r"For any three points $%s$, $%s$, $%s$, $%s - %s = %s$" % (Z, X, Y, v(Z, Y), v(Z, X), v(Y, X)), False,
         r"by the subtraction rule $%s - %s = %s$" % (v(Z, Y), v(Z, X), v(X, Y))),
        (r"The zero vector has no opposite vector", False, "the opposite vector of the zero vector is the zero vector"),
        (r"Two vectors with the same length are opposite", False, "they must also have opposite directions"),
    ]


_B8NB_MA_KD = {      # ma loi 02/12/2026 (co Lan duyet lai) theo vi tri khang dinh SAI trong kho; None = .00
    "tong": [None] * 6 + [2, 1, 3, None, 7, 18],
    "hieu": [None] * 6 + [4, 4, 8, 1, 7, 5],
}


def _b8nb_mc_kd(kho, socau, dang):
    cau = ""
    ma_kho = _B8NB_MA_KD["tong" if kho is _b8nb_kd_tong else "hieu"]
    for _ in range(socau):
        ds = kho()
        hoi = random.random() < 0.55
        d = random.choice([x for x in ds if x[1] == hoi])
        s = random.sample([x for x in ds if x[1] != hoi], 3)
        ma_txt = {x[0]: ma_kho[i] for i, x in enumerate(ds)}
        debai = r"Which of the following statements is %s?" % (r"\textbf{true}" if hoi else r"\textbf{false}")
        giai = r"\\ ".join(r"``%s'' is a %s statement because %s." % (x[0], "true" if x[1] else "false", x[2]) for x in [d] + s)
        cau += MC_SA_answer_text(debai, d[0], [_lk(ma_txt.get(x[0]) if hoi else 98, x[0]) for x in s], giai, 0, 0, dang)
    return cau


def _b8nb_sa_kd(kho, socau, dang):
    cau = ""
    for _ in range(socau):
        ds = kho()
        so_dung = random.choice([1, 2, 2, 3])
        chon = random.sample([x for x in ds if x[1]], so_dung) + random.sample([x for x in ds if not x[1]], 4 - so_dung)
        random.shuffle(chon)
        de = (r"Consider the following statements: \\ " + r"\\ ".join(r"%d) %s;" % (k + 1, x[0]) for k, x in enumerate(chon))
              + r"\\ How many of these statements are true?")
        ly = r"\\ ".join(r"Statement %d is %s because %s." % (k + 1, "true" if x[1] else "false", x[2]) for k, x in enumerate(chon))
        ly += r"\\ So there are $%d$ true statements." % so_dung
        cau += MC_SA_answer_const(de, str(so_dung), [str(x) for x in (0, 1, 2, 3, 4) if x != so_dung], ly, 0, 0, dang)
    return cau


def L10_C4_B8_NB040_MC_B_01(socau, dang=1):
    r"""Chọn khẳng định đúng (sai) về khái niệm tổng hai vectơ: quy tắc ba điểm, quy tắc hình bình hành, cộng với
    vectơ-không, giao hoán (kho 12 khẳng định, tên điểm/vectơ ngẫu nhiên).

    CLAUDE THEM 17/10/2026 - co Lan duyet ke hoach; co Lan duyet lai."""
    return _b8nb_mc_kd(_b8nb_kd_tong, socau, dang)


def L10_C4_B8_NB040_SA_B_01(socau, dang=2):
    r"""Trả lời ngắn - cùng Dang với NB040_MC_B: bốn khẳng định về tổng hai vectơ, đếm số khẳng định đúng.

    CLAUDE THEM 17/10/2026 - co Lan duyet ke hoach; co Lan duyet lai."""
    return _b8nb_sa_kd(_b8nb_kd_tong, socau, dang)


def L10_C4_B8_NB041_MC_B_01(socau, dang=1):
    r"""Chọn khẳng định đúng (sai) về vectơ đối, hiệu hai vectơ, quy tắc trừ (kho 12 khẳng định, tên ngẫu nhiên).

    CLAUDE THEM 17/10/2026 - co Lan duyet ke hoach; co Lan duyet lai."""
    return _b8nb_mc_kd(_b8nb_kd_hieu, socau, dang)


def L10_C4_B8_NB041_SA_B_01(socau, dang=2):
    r"""Trả lời ngắn - cùng Dang với NB041_MC_B: bốn khẳng định về vectơ đối, hiệu, đếm số khẳng định đúng.

    CLAUDE THEM 17/10/2026 - co Lan duyet ke hoach; co Lan duyet lai."""
    return _b8nb_sa_kd(_b8nb_kd_hieu, socau, dang)


# =====================================================================
# BÀI 8 - LUYỆN TẬP THÊM VD040 (cô Lan 17/10/2026, ảnh SGK): bài 4.9 (hai lực trên hình, góc 120 độ) là mức VẬN DỤNG
# -> VD040_MC_B, SA_B; bài Vận dụng kéo pháo lên dốc nghiêng 30 độ là mức VẬN DỤNG CAO -> VD040_MC_C, SA_C
# (Mapping "muc_do_dang": "VDC" - quy ước docs/04_ID_STANDARD.md). Cùng đơn vị luyện tập thêm L10_C4_B8_VD040.
# =====================================================================
def _b8_hinh_hai_luc(p, q, g, goc0):
    """TikZ: hai vectơ lực chung gốc O, độ dài tỉ lệ độ lớn, cung góc g."""
    s = 3.2 / max(p, q)
    a1, a2 = goc0, goc0 + g
    out = [r"\begin{tikzpicture}[>=stealth,thick,scale=0.85]"]
    for a, d, ten in ((a1, p * s, r"\overrightarrow{F_1}"), (a2, q * s, r"\overrightarrow{F_2}")):
        out.append(r"\draw[->] (0,0) -- (%s:%s);" % (_toa(a), _toa(d)))
        out.append(r"\node at (%s:%s) {$%s$};" % (_toa(a), _toa(d + 0.55), ten))
    r0 = min(0.7, 0.35 * min(p, q) * s)
    if g == 90:
        # Góc vuông: kí hiệu ô vuông nhỏ ở O, không vẽ cung + "90°" (cô Lan 23/10/2026: "góc vuông vẽ sai kí hiệu")
        k = min(0.35, max(0.22, 0.6 * r0))
        u = (k * math.cos(math.radians(a1)), k * math.sin(math.radians(a1)))
        v = (k * math.cos(math.radians(a2)), k * math.sin(math.radians(a2)))
        out.append(r"\draw[thin] (%s,%s) -- (%s,%s) -- (%s,%s);" % (
            _toa(u[0]), _toa(u[1]), _toa(u[0] + v[0]), _toa(u[1] + v[1]), _toa(v[0]), _toa(v[1])))
    else:
        out.append(r"\draw[thin] (%s:%s) arc (%s:%s:%s);" % (_toa(a1), _toa(r0), _toa(a1), _toa(a2), _toa(r0)))
        out.append(r"\node at (%s:%s) {\footnotesize $%d^\circ$};" % (_toa((a1 + a2) / 2), _toa(r0 + 0.5), g))
    out.append(r"\fill (0,0) circle[radius=1.5pt] node[below]{\footnotesize $O$};")
    out.append(r"\end{tikzpicture}")
    return "\n".join(out)


def _b8_vd040b(mc):
    """Bài 4.9: hai lực trên hình. -> (debai, dap, nhieu, giai, hinh)."""
    g = random.choice([60, 90, 120, 120]) if mc else random.choice([30, 45, 60, 90, 120, 135, 150])
    while True:
        p, q = random.randint(1, 8), random.randint(1, 8)
        if p != q or random.random() < 0.2:
            break
    hoi = random.choice(["tong", "tong", "can_bang", "hieu"])
    F1, F2, F3 = (r"\overrightarrow{F_%d}" % i for i in (1, 2, 3))
    cos = _sp8.cos(_sp8.pi * g / 180)
    dau = -1 if hoi == "hieu" else 1
    R2 = _sp8.sympify(p * p + q * q + 2 * dau * p * q * cos)
    R = _sp8.sqrt(R2)
    mo = (r"The figure shows two forces $%s$, $%s$ acting on an object (placed at $O$); the angle between the two forces is "
          r"$%d^\circ$, $\left|%s\right| = %d$ N, $\left|%s\right| = %d$ N." % (F1, F2, g, F1, p, F2, q))
    if hoi == "tong":
        cau_hoi = r"Find the magnitude of the resultant force $%s + %s$" % (F1, F2)
    elif hoi == "can_bang":
        cau_hoi = r"What magnitude must an additional force $%s$ have so that the object stays at rest" % F3
    else:
        cau_hoi = r"Find the magnitude of the vector $%s - %s$" % (F1, F2)
    if hoi == "hieu":
        giai = (r"Let $\overrightarrow{OA} = %s$, $\overrightarrow{OB} = %s$; then $%s - %s = \overrightarrow{OA} - "
                r"\overrightarrow{OB} = \overrightarrow{BA}$ (subtraction rule). The triangle $OAB$ has $OA = %d$, $OB = %d$, "
                r"$\widehat{AOB} = %d^\circ$. By the law of cosines:\\ $AB^2 = %d^2 + %d^2 - 2\cdot %d\cdot %d\cdot\cos %d^\circ = %s$."
                % (F1, F2, F1, F2, p, q, g, p, q, p, q, g, _b8_tex(R2)))
        tong = r"\left|%s - %s\right| = AB" % (F1, F2)
    else:
        giai = (r"Let $\overrightarrow{OA} = %s$, $\overrightarrow{OB} = %s$ and construct the parallelogram $OACB$; then "
                r"$%s + %s = \overrightarrow{OC}$ (parallelogram rule). The triangle $OAC$ has $OA = %d$, $AC = OB = %d$, "
                r"$\widehat{OAC} = 180^\circ - %d^\circ = %d^\circ$. By the law of cosines:\\ "
                r"$OC^2 = %d^2 + %d^2 - 2\cdot %d\cdot %d\cdot\cos %d^\circ = %s$."
                % (F1, F2, F1, F2, p, q, g, 180 - g, p, q, p, q, 180 - g, _b8_tex(R2)))
        tong = r"\left|%s + %s\right| = OC" % (F1, F2)
        if hoi == "can_bang":
            giai = (r"The object is at rest when $%s + %s + %s = \overrightarrow{0}$, that is $%s = -\left(%s + %s\right)$, so "
                    r"$\left|%s\right| = \left|%s + %s\right|$.\\ " % (F1, F2, F3, F3, F1, F2, F3, F1, F2)) + giai
    hinh = _b8_hinh_hai_luc(p, q, g, random.choice([0, 0, 10, 20, -15]))
    sai_dau = _sp8.sqrt(_sp8.sympify(p * p + q * q - 2 * dau * p * q * cos))
    ung = [sai_dau, p + q, abs(p - q), _sp8.sqrt(p * p + q * q), R2] + [_sp8.sqrt(R2 + k) for k in (2, -2, 4, 1, 3) if R2 + k > 0]
    ung_ma = [10, 7, 8, 11, 12] + [None] * (len(ung) - 5)       # 02/12/2026: ma loi 040, co Lan duyet lai
    cham = "?" if hoi == "can_bang" else "."
    if mc:
        dap = _b8_tex(R)
        giai += r"\\ Hence the required magnitude is $%s = \sqrt{%s}%s$ N." % (tong, _b8_tex(R2),
                                                                     "" if _b8_tex(R) == r"\sqrt{%s}" % _b8_tex(R2)
                                                                     else " = " + _b8_tex(R))
        nhieu, ma_n = [], []
        for x, m in zip(ung, ung_ma):
            x = _sp8.sympify(x)
            if x > 0 and abs(float(x) - float(R)) > 1e-9 and all(abs(float(x) - float(y)) > 1e-9 for y in nhieu):
                nhieu.append(x)
                ma_n.append(m)
        return (mo + " " + cau_hoi + cham, r"$%s$ N" % dap,
                [_lk(m, r"$%s$ N" % _b8_tex(x)) for x, m in list(zip(nhieu, ma_n))[:3]], giai, hinh)
    dap, muc = _b8_sa(R)
    giai += r"\\ Hence the required magnitude is $%s = \sqrt{%s} %s %s$ (N)." % (tong, _b8_tex(R2), r"\approx" if muc else "=", dap)
    lam = (r" (unit: N; round the result to the %s)" % muc) if muc else r" (unit: N)"
    nhieu = [_lk(m, _b8_sa(x)[0]) for x, m in zip(ung, ung_ma)]
    return mo + " " + cau_hoi + lam + cham, dap, [x for x in nhieu if x != dap] + ["1", "2", "3", "4"], giai, hinh


def L10_C4_B8_VD040_MC_B_01(socau, dang=1):
    r"""Hai lực $\overrightarrow{F_1}$, $\overrightarrow{F_2}$ biểu diễn trên hình (góc $60^\circ$, $90^\circ$, $120^\circ$):
    độ lớn hợp lực, lực $\overrightarrow{F_3}$ để vật đứng yên, hoặc độ lớn $\overrightarrow{F_1} - \overrightarrow{F_2}$
    (quy tắc trừ); đáp số dạng căn chính xác. Theo bài 4.9 SGK cô Lan gửi (mức VD). LUYỆN TẬP THÊM.

    CLAUDE THEM 17/10/2026 - co Lan xep muc VD; co Lan duyet lai."""
    cau = ""
    for _ in range(socau):
        debai, dap, nhieu, giai, hinh = _b8_vd040b(True)
        cau += MC_SA_answer_text(debai, dap, nhieu, giai, hinh, 0, dang)
    return cau


def L10_C4_B8_VD040_SA_B_01(socau, dang=2):
    r"""Trả lời ngắn - cùng Dang với VD040_MC_B: góc $30^\circ$ đến $150^\circ$, đáp số nguyên hoặc làm tròn (<= 4 kí tự).

    CLAUDE THEM 17/10/2026 - co Lan xep muc VD; co Lan duyet lai."""
    cau = ""
    for _ in range(socau):
        debai, dap, nhieu, giai, hinh = _b8_vd040b(False)
        cau += MC_SA_answer_const(debai, dap, nhieu, giai, hinh, 0, dang)
    return cau


# ---------------------------------------------------------------- C (VDC): kéo vật lên dốc nghiêng
def _b8_hinh_doc(a, beta=0, ten_F=r"\overrightarrow{F}"):
    """TikZ mặt dốc nghiêng góc a độ, vật (hình chữ nhật) có TÂM O, trọng lực P, phản lực w, lực kéo F đặt tại O
    (như Hình 4.18 SGK). Sửa 21/10/2026 (cô Lan): "toạ độ điểm O phải là tâm của hình chữ nhật" - trước đây O là
    trung điểm cạnh đáy (chỗ vật chạm mặt dốc)."""
    r = math.radians(a)
    L = 6.0
    # dốc thoải (dưới 20 độ): đẩy vật lên cao hơn trên dốc để nhãn góc đặt xa đỉnh góc mà không chạm trọng lực P
    u = (math.cos(r), math.sin(r))                       # dọc dốc, hướng lên
    n = (-math.sin(r), math.cos(r))                      # pháp tuyến hướng lên
    rong, cao = 0.9, 0.5                                 # vật: dài 0.9 dọc dốc, cao 0.5
    d = 4.3 if a < 20 else 3.6
    S0 = (d * math.cos(r), d * math.sin(r))              # trung điểm cạnh đáy (chỗ vật chạm mặt dốc)
    O = (S0[0] + n[0] * cao / 2, S0[1] + n[1] * cao / 2)  # TÂM hình chữ nhật: điểm đặt ba lực
    # độ dài vẽ trọng lực: ngọn mũi tên P xuống hẳn dưới mặt đất (không để chữ P đè lên đường nằm ngang);
    # w, F vẽ theo cùng tỉ lệ lp nên tam giác lực vẫn đúng hình dạng
    lp = max(2.2, O[1] + 0.55)
    P = (O[0], O[1] - lp)
    W = (O[0] + n[0] * lp * math.cos(r), O[1] + n[1] * lp * math.cos(r))
    lf = max(lp * math.sin(r), 1.0)                      # dốc thoải: F theo tỉ lệ sẽ nằm lọt trong vật, nên tối thiểu 1
    # dây kéo XIÊN góc beta so với mặt dốc (Điện Biên Phủ, 23/10/2026): F quay thêm beta về phía trên mặt dốc
    rb = math.radians(beta)
    uf = (math.cos(r + rb), math.sin(r + rb))
    F = (O[0] + uf[0] * lf, O[1] + uf[1] * lf)
    goc = [(O[0] + i * rong / 2 * u[0] + j * cao / 2 * n[0], O[1] + i * rong / 2 * u[1] + j * cao / 2 * n[1])
           for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    nhan_O = (O[0] - 0.24 * u[0], O[1] - 0.24 * u[1])    # chữ O trong vật, bên trái tâm (không đè ba mũi tên)
    T = lambda p: "(%s,%s)" % (_toa(p[0]), _toa(p[1]))
    out = [r"\begin{tikzpicture}[>=stealth,thick,scale=0.8]",
           r"\draw (0,0) -- (%s,0);" % _toa(L * math.cos(r) + 0.5),
           r"\draw (0,0) -- %s;" % T((L * math.cos(r), L * math.sin(r))),
           r"\draw[fill=cyan!30] " + " -- ".join(T(p) for p in goc) + " -- cycle;",
           r"\draw[->] %s -- %s node[right]{$\overrightarrow{P}$};" % (T(O), T(P)),
           r"\draw[->] %s -- %s node[above left]{$\overrightarrow{w}$};" % (T(O), T(W)),
           r"\draw[->,blue] %s -- %s node[above]{$%s$};" % (T(O), T(F), ten_F),
           r"\fill %s circle[radius=1.5pt];" % T(O),
           r"\node at %s {\scriptsize $O$};" % T(nhan_O),
           r"\draw[thin] (1,0) arc (0:%s:1);" % _toa(a),
           # nhãn góc: dốc càng thoải đặt càng xa đỉnh (khe giữa hai cạnh đủ rộng cho chữ)
           r"\node at (%s:%s) {\footnotesize $%d^\circ$};" % (_toa(a / 2), _toa(min(2.9, max(1.45, 0.5 / math.tan(r)))), a),
           r"\end{tikzpicture}"]
    if beta:
        # đường dóng theo mặt dốc từ O (nét đứt) + cung góc beta giữa mặt dốc và dây kéo
        D = (O[0] + u[0] * (lf + 0.3), O[1] + u[1] * (lf + 0.3))
        rc = 0.75 * lf
        out[-1:-1] = [r"\draw[dashed,thin] %s -- %s;" % (T(O), T(D)),
                      r"\draw[thin] %s arc (%s:%s:%s);" % (T((O[0] + u[0] * rc, O[1] + u[1] * rc)), _toa(a), _toa(a + beta),
                                                            _toa(rc)),
                      r"\node at %s {\scriptsize $%d^\circ$};" % (
                          T((O[0] + (rc + 0.35) * math.cos(r + rb / 2), O[1] + (rc + 0.35) * math.sin(r + rb / 2))), beta)]
    return "\n".join(out)


_B8_DOC_NGHIENG = {"keo_xe_hang_len_doc": (8, 15), "keo_phao_len_doc": (15, 30), "toi_keo_go_len_doc": (10, 30)}


def _b8_vd040c(mc):
    """Kéo vật lên dốc nghiêng (VDC). -> (debai, dap, nhieu, giai, hinh)."""
    bc = _c4_uu_tien("b8_vd040c", ["keo_phao_len_doc", "keo_xe_hang_len_doc", "toi_keo_go_len_doc"])[0]
    _c4_danh_dau("b8_vd040c", [bc])
    # Góc nghiêng KHOÁ theo thực tế từng bối cảnh (cô Lan 21/10/2026: "độ nghiêng không hợp lý ... khoá độ dốc cho hợp
    # lý"; trước đây rút 10-45 độ cho mọi bối cảnh, ra cả "xe chở hàng lên dốc 40 độ"). Mốc: đường ô tô miền núi theo
    # TCVN 4054 dốc dọc chỉ khoảng 10 % (~6 độ); con phố dốc nhất thế giới khoảng 35 % (~19 độ). Người kéo xe chở hàng
    # trên dốc 8-15 độ là đã rất dốc; kéo pháo qua đường núi 15-30 độ (bài SGK dùng 30 độ); tời kéo gỗ trên sườn /
    # máng 10-30 độ. Dưới 8 độ lực kéo quá nhỏ, mũi tên F trên hình gần như không thấy.
    a = random.randint(*_B8_DOC_NGHIENG[bc])
    r = _sp8.pi * a / 180
    if bc == "keo_phao_len_doc":
        P = random.randint(150, 260) * 100 + random.randint(0, 99)        # N
        vat, nguoi = "the cannon", random.choice([80, 90, 100, 120, 150])
        mo = (r"Soldiers pull a cannon of weight $%s$ N up a slope inclined at $%d^\circ$ to the horizontal "
              r"(see the figure). Assume the cannon is subject to three forces: the weight $\overrightarrow{P}$, the normal force $\overrightarrow{w}$ of "
              r"the slope (perpendicular to the slope) and the pulling force $\overrightarrow{F}$ (along the slope, toward the top of the slope); "
              r"the cannon can be pulled when $\left|\overrightarrow{F}\right|$ is not less than the magnitude needed for "
              r"$\overrightarrow{F} + \overrightarrow{P} + \overrightarrow{w} = \overrightarrow{0}$."
              % (_b8_ngan_cach(P), a))
        hoi = random.choice(["nguoi", "nguoi", "luc_kn", "phan_luc_kn"])
    elif bc == "keo_xe_hang_len_doc":
        P = random.randint(30, 90) * 100                                     # N
        vat, nguoi = "the cargo cart", random.choice([150, 180, 200, 250])
        mo = (r"A group of workers pull a cargo cart of weight $%s$ N up a slope inclined at $%d^\circ$ to the "
              r"horizontal (see the figure). Assume the cart is subject to three forces: the weight $\overrightarrow{P}$, the normal force "
              r"$\overrightarrow{w}$ of the slope (perpendicular to the slope) and the pulling force $\overrightarrow{F}$ (along the "
              r"slope, toward the top of the slope); the cart can be pulled when $\left|\overrightarrow{F}\right|$ is not less than the magnitude needed "
              r"for $\overrightarrow{F} + \overrightarrow{P} + \overrightarrow{w} = \overrightarrow{0}$." % (_b8_ngan_cach(P), a))
        hoi = random.choice(["nguoi", "nguoi", "luc_n", "phan_luc_n"])
    else:
        P = random.randint(20, 95) * 100
        vat, nguoi = "the log", None
        mo = (r"A winch pulls a log of weight $%s$ N up a slope inclined at $%d^\circ$ to the horizontal "
              r"(see the figure). Assume the log is subject to three forces: the weight $\overrightarrow{P}$, the normal force $\overrightarrow{w}$ of the "
              r"slope (perpendicular to the slope) and the pulling force $\overrightarrow{F}$ of the winch cable (along the slope, toward the top of the "
              r"slope); the log moves uniformly, so $\overrightarrow{F} + \overrightarrow{P} + \overrightarrow{w} = "
              r"\overrightarrow{0}$." % (_b8_ngan_cach(P), a))
        hoi = random.choice(["luc_n", "phan_luc_n"])
    Fk = P * _sp8.sin(r)
    Wk = P * _sp8.cos(r)
    giai = (r"Let $\overrightarrow{OA} = \overrightarrow{P}$ (vertical, pointing down) and draw $\overrightarrow{AC} = "
            r"\overrightarrow{w}$; then $\overrightarrow{P} + \overrightarrow{w} = \overrightarrow{OC}$ (three-point rule), "
            r"$\overrightarrow{OC}$ lies along the slope, pointing down. The triangle $OAC$ right-angled at $C$ has $OA = %s$, "
            r"$\widehat{OAC} = %d^\circ$ (its sides are perpendicular to the sides of the slope angle), so "
            r"$OC = OA\sin %d^\circ$, $AC = OA\cos %d^\circ$.\\ "
            r"From $\overrightarrow{F} + \overrightarrow{P} + \overrightarrow{w} = \overrightarrow{0}$ we get "
            r"$\overrightarrow{F} = -\overrightarrow{OC}$, hence $\left|\overrightarrow{F}\right| = %s\sin %d^\circ "
            r"\approx %s$ (N) and $\left|\overrightarrow{w}\right| = %s\cos %d^\circ \approx %s$ (N)."
            % (_b8_ngan_cach(P), a, a, a, _b8_ngan_cach(P), a, _b8_tron(Fk, 1), _b8_ngan_cach(P), a, _b8_tron(Wk, 1)))
    if hoi == "nguoi":
        n = int(_sp8.ceiling(Fk / nguoi))
        cau_hoi = (r"If each person pulls with a force of $%d$ N, at least how many people are needed to pull %s up the slope"
                   % (nguoi, vat))
        giai += (r"\\ We need $k$ people with $%d k \ge %s$, that is $k \ge %s$. Hence at least $%d$ people are needed."
                 % (nguoi, _b8_tron(Fk, 1), _b8_tron(Fk / nguoi, 2), n))
        dap = str(n)
        ung = [_ml(6, int(_sp8.ceiling(Wk / nguoi))), n - 1, _ml(8, int(_sp8.ceiling(P / nguoi))), _ml(6, int(_sp8.ceiling(P * _sp8.tan(r) / nguoi))),
               n + 1, int(_sp8.ceiling(Fk / nguoi / 2))]
        nhieu = [str(x) for x in ung]
        ma_t = {t: m for t, m in reversed(list(zip(nhieu, (13, 15, 14, 14, None, 16))))}      # 02/12/2026, co Lan duyet lai
        don_vi, lam = "people", ""
    else:
        kn = hoi.endswith("kn")
        v = (Fk if hoi.startswith("luc") else Wk) / (1000 if kn else 1)
        so_le = 1 if kn else 0
        dap = _b8_tron(v, so_le)
        doi = (Wk if hoi.startswith("luc") else Fk) / (1000 if kn else 1)
        ung = [_ml(6, doi), _ml(8, _sp8.sympify(P) / (1000 if kn else 1)), v * 2, _ml(6, P * _sp8.tan(r) / (1000 if kn else 1)), v / 2]
        nhieu = [_b8_tron(x, so_le) for x in ung]
        ma_t = {t: m for t, m in reversed(list(zip(nhieu, (13, 14, 16, 14, 16))))}
        don_vi = "kN" if kn else "N"
        if hoi.startswith("luc"):
            cau_hoi = r"Find the minimum magnitude of the pulling force $\overrightarrow{F}$"
        else:
            cau_hoi = r"Find the magnitude of the normal force $\overrightarrow{w}$ of the slope"
        if kn:
            giai += r"\\ In kilonewtons: $%s$ kN." % dap
        lam = r"round the result to the %s" % _B8_MUC[so_le]
    hinh = _b8_hinh_doc(a)
    nhieu = [x for x in dict.fromkeys(nhieu) if x != dap and float(x.replace(",", ".")) > 0]
    if mc:
        fm = lambda t: r"$%s$ %s" % (t, don_vi)
        return (mo + " " + cau_hoi + ((r" (%s)" % lam) if lam else "") + ("?" if hoi == "nguoi" else "."), fm(dap),
                [_lk(ma_t.get(t), fm(t)) for t in nhieu[:3]],
                giai, hinh)
    if don_vi == "people":
        de = mo + " " + cau_hoi + "?"
    else:
        de = mo + " " + cau_hoi + r" (unit: %s; %s)." % (don_vi, lam)
    return de, dap, [_lk(ma_t.get(t), t) for t in nhieu] + [str(i) for i in range(1, 10)], giai, hinh


def _b8_ngan_cach(n):
    """Số nguyên >= 10000 viết có dấu cách nghìn như SGK: 22\\,148."""
    s = str(int(n))
    return s if len(s) <= 4 else s[:-3] + r"\," + s[-3:]


def L10_C4_B8_VD040_MC_C_01(socau, dang=1):
    r"""VẬN DỤNG CAO: kéo vật lên dốc nghiêng (khẩu pháo, xe chở hàng, khúc gỗ kéo bằng tời) - ba lực
    $\overrightarrow{F} + \overrightarrow{P} + \overrightarrow{w} = \overrightarrow{0}$: số người tối thiểu, lực kéo tối
    thiểu hoặc phản lực mặt dốc ($\left|\overrightarrow{P}\right|\sin\alpha$, $\left|\overrightarrow{P}\right|\cos\alpha$).
    Theo bài Vận dụng SGK (kéo pháo $22\,148$ N lên dốc $30^\circ$) cô Lan gửi. LUYỆN TẬP THÊM.

    CLAUDE THEM 17/10/2026 - co Lan xep muc VDC (Mapping muc_do_dang VDC); co Lan duyet lai."""
    cau = ""
    for _ in range(socau):
        debai, dap, nhieu, giai, hinh = _b8_vd040c(True)
        cau += MC_SA_answer_text(debai, dap, nhieu, giai, hinh, 0, dang)
    return cau


def L10_C4_B8_VD040_SA_C_01(socau, dang=2):
    r"""Trả lời ngắn - cùng Dang với VD040_MC_C (VẬN DỤNG CAO): số người tối thiểu / lực kéo / phản lực, <= 4 kí tự.

    CLAUDE THEM 17/10/2026 - co Lan xep muc VDC; co Lan duyet lai."""
    cau = ""
    for _ in range(socau):
        debai, dap, nhieu, giai, hinh = _b8_vd040c(False)
        cau += MC_SA_answer_const(debai, dap, nhieu, giai, hinh, 0, dang)
    return cau


# =====================================================================
# KÉO PHÁO Ở ĐIỆN BIÊN PHỦ (cô Lan 23/10/2026, duyệt kế hoạch): "trận Điện Biên Phủ, bộ đội ta không chỉ kéo lên mà còn
# kéo pháo xuống. Ra bài này với mức độ VDC, ở cả 4 thể trắc nghiệm, tự luận... nếu có thông tin thật thì càng tốt, không
# thì giả sử". Cùng MỘT bối cảnh "keo_phao_dien_bien_phu" (một đề chỉ ra một câu): MC_C/SA_C _02 (kéo vào, bổ sung người),
# _03 (dây kéo xiên - định lí sin), _04 (kéo pháo ra, ghìm pháo xuống dốc bằng dây); TL L10_C4_VD040_VD060_TL_A (số
# người + công của lực kéo); MC_D/SA_D hai nhóm dây; MC_E/SA_E đổi đường dốc; B11_VD060_MC_D/SA_D công khi hạ pháo.
# (TF_D đã bỏ 24/10/2026 - cô Lan: câu Đúng/Sai ra theo chương.) LUYỆN TẬP THÊM (ngoài YCCĐ), mức VDC.
# THÔNG TIN THẬT (chỉ ở câu dẫn, đều có nguồn):
#   - Báo Nhân Dân, Thiếu tướng Đỗ Quốc Ân "Pháo binh trong chiến dịch Điện Biên Phủ": "kéo một khẩu pháo 105 ly nặng gần
#     hai tấn, vượt qua núi cao, vực sâu (có những đoạn đường có độ dốc 40° - 50°) phải dùng cả trăm người kết hợp với
#     tời quay"; "Ngày 5-2-1954, nhiệm vụ kéo pháo ra ... đã hoàn thành".
#   - Báo Nhân Dân, hồi ức Chính ủy Đại đoàn 351 Phạm Ngọc Mậu: "tạm chia cứ mỗi khẩu 30 người (20 bộ binh và 10 pháo
#     thủ)"; "Dốc Bảy Tời ... nay lại từ từ nhả dây dòng pháo xuống".
#   - Thương hiệu & Công luận "Voi trong chiến dịch Điện Biên Phủ": "Có dốc, độ dài lên tới 7 tời (mỗi tời dài 50 m)";
#     "ghìm cỗ pháo nặng 2,5 tấn, lao xuống dốc 50 - 60 độ".
#   - Báo Tiền Phong: đêm 1/2/1954, kéo pháo cao xạ ra, xuống dốc Chuối thì dây tời đứt; Khẩu đội trưởng Tô Vĩnh Diện
#     hy sinh cứu pháo.
# Góc dốc theo nguồn: kéo lên 30° (SGK) đến 50° (Nhân Dân), ghìm xuống tới 60° (TH&CL). Trọng lượng: nguồn ghi từ "gần
# hai tấn" đến 2,5 tấn -> khối lượng 2 000 - 2 500 kg, g = 9,8. Lực kéo mỗi người, sức chịu của dây, góc dây: GIẢ SỬ.
# =====================================================================

_DBP_MO_VAO = (r"During the Dien Bien Phu campaign (1954), our soldiers hauled guns by hand into position over high mountains and deep ravines; some stretches of road had slopes of $40^\circ$ to $50^\circ$, and at first each gun was assigned $30$ people to haul it.")
_DBP_MO_RA = (r"During the Dien Bien Phu campaign (1954), after switching to the motto ``fight steadily, advance steadily'', our soldiers hauled the guns back out of their positions, at times holding a gun back as it went down slopes of $50^\circ$ to $60^\circ$; on the night of $1/2/1954$, while hauling a gun down Chuoi slope, the winch rope snapped, and gun commander To Vinh Dien gave his life to save the gun.")
_DBP_BA_LUC = (r"Assume the gun is acted on by three forces: its weight $\overrightarrow{P}$, the normal force $\overrightarrow{w}$ of the slope (perpendicular to the slope) and the force $\overrightarrow{F}$ of the")


def _dbp_khoi_luong():
    """Khối lượng (kg) và trọng lượng (N, g = 9,8, làm tròn) của khẩu pháo."""
    m = random.randint(200, 250) * 10
    return m, int(_Dec8(str(m * 9.8)).quantize(_Dec8(1), rounding=_HU8))


def _dbp_so(n):
    return _b8_ngan_cach(n)


def _dbp_giai_tam_giac(P, a, Fk_tex):
    """Lời giải chung: dây song song mặt dốc -> |F| = |P| sin a (tam giác lực vuông)."""
    return (r"Let $\overrightarrow{OA} = \overrightarrow{P}$ (vertical, pointing down) and construct $\overrightarrow{AC} = \overrightarrow{w}$; then $\overrightarrow{P} + \overrightarrow{w} = \overrightarrow{OC}$ lies along the slope. From $\overrightarrow{F} + \overrightarrow{P} + \overrightarrow{w} = \overrightarrow{0}$ we get $\overrightarrow{F} = -\overrightarrow{OC}$. Triangle $OAC$ is right-angled at $C$ and $\widehat{OAC} = %d^\circ$ (an angle whose sides are perpendicular to those of the slope angle), so $\left|\overrightarrow{F}\right| = OC = %s\sin %d^\circ \approx %s$ (N)." % (a, _dbp_so(P), a, Fk_tex))


def _dbp_02(mc):
    """Kéo pháo vào, dây song song mặt dốc: phải bổ sung tối thiểu bao nhiêu người so với 30 người ban đầu."""
    a = random.choice([30, 35, 40, 45, 50])
    m, P = _dbp_khoi_luong()
    f = random.choice([80, 100, 120])
    r = _sp8.pi * a / 180
    Fk = P * _sp8.sin(r)
    n = int(_sp8.ceiling(Fk / f))
    them = n - 30
    de = (_DBP_MO_VAO + " " + r"Consider a 105 mm howitzer of mass $%s$ kg (weight $%s$ N) hauled steadily up a slope inclined at $%d^\circ$ to the horizontal (see the figure). " % (_dbp_so(m), _dbp_so(P), a)
          + _DBP_BA_LUC + r" hauling rope (parallel to the slope, pointing up the slope), with $\overrightarrow{F} + \overrightarrow{P} + \overrightarrow{w} = \overrightarrow{0}$. Suppose each person can pull with a force of $%d$ N. Compared with the initial $30$ people, at least how many more people are needed to haul the gun" % f)
    giai = (_dbp_giai_tam_giac(P, a, _b8_tron(Fk, 1)) +
            r"\\ We need $k$ people with $%d k \ge %s$, i.e. $k \ge %s$, so at least $%d$ people are needed. Hence at least $%d - 30 = %d$ more people are needed." % (f, _b8_tron(Fk, 1), _b8_tron(Fk / f, 2), n, n, them))
    ung = [_ml(6, int(_sp8.ceiling(P * _sp8.cos(r) / f)) - 30), _ml(7, n), them - 1, _ml(8, int(_sp8.ceiling(P / f)) - 30),
           _ml(6, int(_sp8.ceiling(P * _sp8.tan(r) / f)) - 30), them + 1]
    ma_ = (13, 17, 15, 14, 14, 15)       # 02/12/2026: 17 = quen tru so nguoi ban dau (40)
    return de + "?", str(them), [_lk(m, str(x)) for x, m in zip(ung, ma_) if x > 0], giai, _b8_hinh_doc(a), "people"


def _dbp_03(mc):
    """Kéo pháo vào, dây kéo XIÊN góc beta so với mặt dốc: số người tối thiểu (định lí sin trong tam giác lực)."""
    while True:
        a = random.choice([30, 35, 40, 45, 50])
        b = random.choice([10, 15, 20, 25, 30])
        if a + b <= 70:
            break
    m, P = _dbp_khoi_luong()
    f = random.choice([80, 100, 120])
    r, rb = _sp8.pi * a / 180, _sp8.pi * b / 180
    Fk = P * _sp8.sin(r) / _sp8.cos(rb)
    n = int(_sp8.ceiling(Fk / f))
    de = (_DBP_MO_VAO + " " + r"Consider a 105 mm howitzer of weight $%s$ N hauled steadily up a slope inclined at $%d^\circ$ to the horizontal; suppose the hauling rope runs upward and makes an angle of $%d^\circ$ with the slope (see the figure). " % (_dbp_so(P), a, b)
          + _DBP_BA_LUC + r" hauling rope, with $\overrightarrow{F} + \overrightarrow{P} + \overrightarrow{w} = \overrightarrow{0}$. Suppose each person can pull with a force of $%d$ N along the rope. At least how many people are needed to haul the gun" % f)
    giai = (r"Let $\overrightarrow{OA} = \overrightarrow{P}$, $\overrightarrow{AC} = \overrightarrow{w}$, $\overrightarrow{CO} = \overrightarrow{F}$ (the three forces add up to $\overrightarrow{0}$, so they form triangle $OAC$). $\widehat{OAC} = %d^\circ$ (the angle between the vertical and the direction perpendicular to the slope); $\overrightarrow{w}$ is perpendicular to the slope and the rope makes an angle of $%d^\circ$ with the slope, so $\widehat{ACO} = 90^\circ + %d^\circ = %d^\circ$.\\ By the law of sines: $\dfrac{OC}{\sin\widehat{OAC}} = \dfrac{OA}{\sin\widehat{ACO}}$, hence $\left|\overrightarrow{F}\right| = \dfrac{%s\sin %d^\circ}{\sin %d^\circ} = \dfrac{%s\sin %d^\circ}{\cos %d^\circ} \approx %s$ (N) (since $\sin %d^\circ = \sin %d^\circ = \cos %d^\circ$, supplementary angles).\\ We need $k$ people with $%d k \ge %s$, i.e. $k \ge %s$. So at least $%d$ people are needed."
            % (a, b, b, 90 + b, _dbp_so(P), a, 90 + b, _dbp_so(P), a, b, _b8_tron(Fk, 1), 90 + b, 90 - b, b, f,
               _b8_tron(Fk, 1), _b8_tron(Fk / f, 2), n))
    sai = [_ml(9, P * _sp8.sin(r)), _ml(6, P * _sp8.sin(r) * _sp8.cos(rb)), P * _sp8.sin(r + rb), _ml(6, P * _sp8.cos(r) / _sp8.cos(rb))]
    ung = [int(_sp8.ceiling(x / f)) for x in sai] + [n + 1, n - 1]
    ma_ = (None, None, None, 13, None, 15)
    return de + "?", str(n), [_lk(m, str(x)) for x, m in zip(ung, ma_) if x > 0], giai, _b8_hinh_doc(a, b), "people"


def _dbp_04(mc):
    """Kéo pháo ra: ghìm pháo xuống dốc đều bằng các sợi dây song song mặt dốc. Hỏi số sợi dây tối thiểu, hoặc lực căng
    mỗi sợi còn lại khi một sợi bị đứt."""
    a = random.choice([30, 35, 40, 45, 50, 55, 60])
    m, P = _dbp_khoi_luong()
    T0 = random.choice([3000, 4000, 5000, 6000])
    r = _sp8.pi * a / 180
    Fk = P * _sp8.sin(r)
    k_min = int(_sp8.ceiling(Fk / T0))
    hoi = random.choice(["so_day", "dut_day"]) if k_min >= 2 else "so_day"
    mo = (_DBP_MO_RA + " " + r"Consider a gun of weight $%s$ N lowered steadily down a slope inclined at $%d^\circ$ to the horizontal (see the figure). " % (_dbp_so(P), a)
          + _DBP_BA_LUC + r" holding ropes (several ropes parallel to the slope, pointing up the slope, sharing the force equally), with $\overrightarrow{F} + \overrightarrow{P} + \overrightarrow{w} = \overrightarrow{0}$.")
    giai = _dbp_giai_tam_giac(P, a, _b8_tron(Fk, 1))
    hinh = _b8_hinh_doc(a)
    if hoi == "so_day":
        de = mo + (r" Suppose each rope can bear a maximum tension of $%s$ N. At least how many ropes are needed to hold the gun?" % _dbp_so(T0))
        giai += (r"\\ With $k$ ropes, each rope bears $\dfrac{%s}{k}$ (N). We need $\dfrac{%s}{k} \le %s$, i.e. $k \ge %s$. So at least $%d$ ropes are needed." % (_b8_tron(Fk, 1), _b8_tron(Fk, 1), _dbp_so(T0), _b8_tron(Fk / T0, 2), k_min))
        ung = [_ml(6, int(_sp8.ceiling(P * _sp8.cos(r) / T0))), k_min + 1, k_min - 1, _ml(8, int(_sp8.ceiling(P / T0))),
               _ml(6, int(_sp8.ceiling(P * _sp8.tan(r) / T0)))]
        ma_ = (13, None, 15, 14, 14)
        return de, str(k_min), [_lk(m, str(x)) for x, m in zip(ung, ma_) if x > 0], giai, hinh, "ropes"
    k = k_min + random.choice([1, 2])
    T = Fk / (k - 1)
    de = mo + (r" Suppose the gun is held by $%d$ ropes and one of them snaps. To keep the gun from sliding down, what tension, in newtons, must each remaining rope bear (round the result to the nearest whole number)?" % k)
    dap = _b8_tron(T, 0)
    giai += (r"\\ When one rope snaps, the remaining $%d$ ropes share the force $\left|\overrightarrow{F}\right|$ equally, so each bears $\dfrac{%s}{%d} \approx %s$ (N)." % (k - 1, _b8_tron(Fk, 1), k - 1, dap))
    ung = [_b8_tron(Fk / k, 0), _ml(6, _b8_tron(P * _sp8.cos(r) / (k - 1), 0)), _ml(8, _b8_tron(P / (k - 1), 0)), _b8_tron(Fk / (k - 2), 0)
           if k > 2 else _b8_tron(Fk, 0)]
    ung = [_lk(m, t) for t, m in zip(ung, (None, 13, 14, None))]
    return de, dap, ung, giai, hinh, "N"


_DBP_BIEN = {"02": _dbp_02, "03": _dbp_03, "04": _dbp_04}


def _dbp_mc(bien, socau, dang):
    cau = ""
    for _ in range(socau):
        de, dap, nhieu, giai, hinh, dv = _DBP_BIEN[bien](True)
        fm = (lambda t: r"$%s^\circ$" % t) if dv == "degrees" else (lambda t: r"$%s$ %s" % (t, dv))
        if dap.isdigit():                       # đủ ba nhiễu dương, gần đáp số
            nhieu = nhieu + [str(int(dap) + k) for k in (2, 3, -2, 4) if int(dap) + k > 0]
        nhieu = [x for x in dict.fromkeys(nhieu) if x != dap]
        cau += MC_SA_answer_text(de, fm(dap), [_lk(getattr(t, "khoa", None), fm(t)) for t in nhieu], giai, hinh, 0, dang)
    return cau


def _dbp_sa(bien, socau, dang):
    cau = ""
    so = 0
    while so < socau:
        de, dap, nhieu, giai, hinh, dv = _DBP_BIEN[bien](False)
        if len(dap) > 4:
            continue
        so += 1
        nhieu = [x for x in dict.fromkeys(nhieu) if x != dap] + [str(i) for i in range(1, 10)]
        cau += MC_SA_answer_const(de, dap, nhieu, giai, hinh, 0, dang)
    return cau


def L10_C4_B8_VD040_MC_C_02(socau, dang=1):
    r"""VDC - Điện Biên Phủ 1954, kéo pháo VÀO: dây song song mặt dốc ($30^\circ$ - $50^\circ$), phải bổ sung tối thiểu
    bao nhiêu người so với $30$ người ban đầu. Thông tin thật ở câu dẫn (Báo Nhân Dân). LUYỆN TẬP THÊM.

    CLAUDE THEM 23/10/2026 - co Lan duyet ke hoach; co Lan duyet lai."""
    return _dbp_mc("02", socau, dang)


def L10_C4_B8_VD040_SA_C_02(socau, dang=2):
    r"""Trả lời ngắn - như VD040_MC_C_02 (số người phải bổ sung).

    CLAUDE THEM 23/10/2026 - co Lan duyet ke hoach; co Lan duyet lai."""
    return _dbp_sa("02", socau, dang)


def L10_C4_B8_VD040_MC_C_03(socau, dang=1):
    r"""VDC - Điện Biên Phủ, kéo pháo VÀO, dây kéo XIÊN góc $\beta$ so với mặt dốc: tam giác lực không vuông, định lí sin
    $\left|\overrightarrow{F}\right| = \left|\overrightarrow{P}\right|\sin\alpha / \cos\beta$; số người tối thiểu.

    CLAUDE THEM 23/10/2026 - co Lan duyet ke hoach; co Lan duyet lai."""
    return _dbp_mc("03", socau, dang)


def L10_C4_B8_VD040_SA_C_03(socau, dang=2):
    r"""Trả lời ngắn - như VD040_MC_C_03 (dây kéo xiên, số người tối thiểu).

    CLAUDE THEM 23/10/2026 - co Lan duyet ke hoach; co Lan duyet lai."""
    return _dbp_sa("03", socau, dang)


def L10_C4_B8_VD040_MC_C_04(socau, dang=1):
    r"""VDC - Điện Biên Phủ, kéo pháo RA: ghìm pháo xuống dốc ($30^\circ$ - $60^\circ$) bằng các sợi dây song song mặt dốc;
    số sợi dây tối thiểu, hoặc lực căng mỗi sợi còn lại khi một sợi đứt. Câu dẫn nhắc anh hùng Tô Vĩnh Diện (Báo Tiền
    Phong). LUYỆN TẬP THÊM.

    CLAUDE THEM 23/10/2026 - co Lan duyet ke hoach; co Lan duyet lai."""
    return _dbp_mc("04", socau, dang)


def L10_C4_B8_VD040_SA_C_04(socau, dang=2):
    r"""Trả lời ngắn - như VD040_MC_C_04 (kéo pháo ra, ghìm pháo bằng dây).

    CLAUDE THEM 23/10/2026 - co Lan duyet ke hoach; co Lan duyet lai."""
    return _dbp_sa("04", socau, dang)



# ---------------------------------------------------------------------
# 24/10/2026 (cô Lan: "bỏ ý TF ... làm các bài dạng khác" - chọn cả ba dạng; "nhớ kiểm tra xem có vượt kiến thức sách
# giáo khoa và sách bài tập Kết nối tri thức 10 không"). Kiến thức dùng: quy tắc ba điểm, quy tắc hình bình hành (Bài 8),
# định lí côsin, giá trị lượng giác của góc bù, dùng máy tính tìm góc khi biết sin (Bài 5, 6), công A = F.d (Bài 11 -
# tích vô hướng, mục Vận dụng về công của lực). Không dùng chiếu lực, ma sát, mômen (Vật lí).
# Thông tin thật thêm: Báo Lào Cai - "phải sử dụng từ 80 đến 100 người đứng thành 4 hàng dây phía trước kết hợp với tời
# quay tay kéo nhích từng đoạn"; Thương hiệu & Công luận - "mở rộng thêm cua cho đoạn đường kéo, hạ bớt độ dốc".
# ---------------------------------------------------------------------

_DBP_MO_DAY = (r"During the Dien Bien Phu campaign (1954), to haul guns weighing several tonnes, our soldiers used $80$ to $100$ people standing in $4$ rope lines in front, together with hand winches, inching the gun forward section by section.")
_DBP_MO_CUA = (r"During the Dien Bien Phu campaign (1954), after the first days of hauling guns, our soldiers widened the bends of the hauling road and reduced its slope.")
_DBP_MO_BAY_TOI = (r"During the Dien Bien Phu campaign (1954), when hauling the guns back out, on Bay Toi slope (as long as $7$ winch lengths, each $50$ m) our soldiers slowly let out the ropes to lower the guns down.")


def _dbp_d(mc):
    """Hai nhóm dây (B8): hai dây trên mặt dốc, đối xứng qua phương dốc, hợp nhau góc t; hai nhóm bằng nhau.
    |F| cần = |P| sin a; hợp lực hai lực bằng nhau F1 góc t: R^2 = 2F1^2(1 + cos t) (hình thoi, định lí côsin)."""
    a = random.choice([30, 35, 40, 45, 50])
    t = random.choice([40, 50, 60, 70, 80, 90, 100, 120])
    m, P = _dbp_khoi_luong()
    f = random.choice([80, 100, 120])
    r, rt = _sp8.pi * a / 180, _sp8.pi * t / 180
    Fk = P * _sp8.sin(r)
    he = _sp8.sqrt(2 + 2 * _sp8.cos(rt))                      # R = he * (lực mỗi dây)
    k = int(_sp8.ceiling(Fk / (f * he)))
    tong = 2 * k
    de = (_DBP_MO_DAY + " " + r"Consider a 105 mm howitzer of weight $%s$ N hauled steadily up a slope inclined at $%d^\circ$ to the horizontal. " % (_dbp_so(P), a) + _DBP_BA_LUC +
          r" hauling ropes (pointing up the slope along the slope line), with $\overrightarrow{F} + \overrightarrow{P} + \overrightarrow{w} = \overrightarrow{0}$. Suppose the road is narrow, so the soldiers split into two groups with equal numbers of people, pulling two ropes $\overrightarrow{F_1}$, $\overrightarrow{F_2}$ that both lie on the slope, are symmetric about the slope line and make an angle of $%d^\circ$ with each other (see the figure), $\overrightarrow{F} = \overrightarrow{F_1} + \overrightarrow{F_2}$; each person can pull with a force of $%d$ N along the rope. At least how many people in total are needed in the two groups" % (t, f))
    giai = (_dbp_giai_tam_giac(P, a, _b8_tron(Fk, 1)) +
            r"\\ With $k$ people in each group, $\left|\overrightarrow{F_1}\right| = \left|\overrightarrow{F_2}\right| = %dk$. Construct the parallelogram (a rhombus) with sides $\overrightarrow{F_1}$, $\overrightarrow{F_2}$; its other angle is $180^\circ - %d^\circ$; by the law of cosines: $\left|\overrightarrow{F}\right|^2 = (%dk)^2 + (%dk)^2 - 2(%dk)^2\cos\left(180^\circ - %d^\circ\right) = 2(%dk)^2\left(1 + \cos %d^\circ\right)$, so $\left|\overrightarrow{F}\right| = %dk\sqrt{2 + 2\cos %d^\circ} \approx %s k$.\\ We need $%s k \ge %s$, i.e. $k \ge %s$, so each group needs at least $%d$ people. Hence at least $%d$ people are needed in total."
            % (f, t, f, f, f, t, f, t, f, t, _b8_tron(f * he, 2), _b8_tron(f * he, 2), _b8_tron(Fk, 1),
               _b8_tron(Fk / (f * he), 2), k, tong))
    sai = [_ml(9, 2 * int(_sp8.ceiling(Fk / (2 * f)))), k, 2 * int(_sp8.ceiling(Fk / (f * _sp8.sqrt(2 - 2 * _sp8.cos(rt))))),
           _ml(8, 2 * int(_sp8.ceiling(P / (f * he)))), tong + 2, 2 * int(_sp8.ceiling(Fk / (f * he * _sp8.cos(rt / 2))))]
    ma_ = (7, None, 10, 14, None, None)
    return (de + "?", str(tong), [_lk(m, str(x)) for x, m in zip(sai, ma_) if x > 0], giai,
            _b8_hinh_hai_luc(1, 1, t, 90 - t / 2), "people")


def _dbp_e(mc):
    """Đổi đường dốc (B8 + Bài 5): đường mới thoải hơn - cần ít hơn bao nhiêu người; hoặc với k người thì dốc nghiêng lớn
    nhất bao nhiêu độ (máy tính: sin a <= k f / P)."""
    m, P = _dbp_khoi_luong()
    f = random.choice([80, 100, 120])
    hoi = random.choice(["it_hon", "goc_max"])
    if hoi == "it_hon":
        a1 = random.choice([40, 45, 50])
        a2 = random.choice([x for x in (25, 30, 35) if x < a1])
        n1 = int(_sp8.ceiling(P * _sp8.sin(_sp8.pi * a1 / 180) / f))
        n2 = int(_sp8.ceiling(P * _sp8.sin(_sp8.pi * a2 / 180) / f))
        de = (_DBP_MO_CUA + " " + r"Consider a 105 mm howitzer of weight $%s$ N hauled steadily up a slope. " % _dbp_so(P)
              + _DBP_BA_LUC + r" hauling rope (parallel to the slope, pointing up the slope), with $\overrightarrow{F} + \overrightarrow{P} + \overrightarrow{w} = \overrightarrow{0}$; each person can pull with a force of $%d$ N. Suppose the old stretch of road has a slope of $%d^\circ$ and the new one a slope of $%d^\circ$ to the horizontal. On the new road, how many fewer people are needed (at minimum) to haul the gun than on the old road" % (f, a1, a2))
        giai = (r"As in hauling a gun up a slope inclined at $\alpha$: the right force triangle gives $\left|\overrightarrow{F}\right| = %s\sin\alpha$ (N), so the minimum number of people is the smallest integer not less than $\dfrac{%s\sin\alpha}{%d}$.\\ Old road: $\dfrac{%s\sin %d^\circ}{%d} \approx %s$, so $%d$ people are needed. New road: $\dfrac{%s\sin %d^\circ}{%d} \approx %s$, so $%d$ people are needed. Hence $%d - %d = %d$ fewer people."
                % (_dbp_so(P), _dbp_so(P), f, _dbp_so(P), a1, f, _b8_tron(P * _sp8.sin(_sp8.pi * a1 / 180) / f, 2),
                   n1, _dbp_so(P), a2, f, _b8_tron(P * _sp8.sin(_sp8.pi * a2 / 180) / f, 2), n2, n1, n2, n1 - n2))
        sai = [_ml(7, n2), _ml(7, n1), _ml(6, int(_sp8.ceiling(P * (_sp8.cos(_sp8.pi * a2 / 180) - _sp8.cos(_sp8.pi * a1 / 180)) / f))),
               n1 - n2 + 1, n1 - n2 - 1, int(_sp8.ceiling(P * _sp8.sin(_sp8.pi * (a1 - a2) / 180) / f))]
        ma_ = (None, None, 13, None, None, None)
        return de + "?", str(n1 - n2), [_lk(m, str(x)) for x, m in zip(sai, ma_) if x > 0], giai, 0, "people"
    while True:
        k = random.choice([100, 110, 120, 130, 140, 150, 160])
        s = _sp8.Rational(k * f, P)
        if _sp8.Rational(1, 3) < s < _sp8.Rational(4, 5):
            break
    g = math.degrees(math.asin(float(s)))
    gmax = int(math.floor(g + 1e-12))
    de = (_DBP_MO_CUA + " " + r"Consider a 105 mm howitzer of weight $%s$ N hauled steadily up a slope inclined at an angle $\alpha$ to the horizontal. " % _dbp_so(P) + _DBP_BA_LUC +
          r" hauling rope (parallel to the slope, pointing up the slope), with $\overrightarrow{F} + \overrightarrow{P} + \overrightarrow{w} = \overrightarrow{0}$. Suppose a gun crew has only $%d$ people, each able to pull with a force of $%d$ N. What is the largest slope angle $\alpha$ (a whole number of degrees) of a stretch of road on which the crew can haul the gun, in degrees"
          % (k, f))
    giai = (r"The right force triangle gives $\left|\overrightarrow{F}\right| = %s\sin\alpha$ (N). The gun can be hauled when $%d\cdot %d \ge %s\sin\alpha$, i.e. $\sin\alpha \le \dfrac{%s}{%s} \approx %s$. Using a calculator: $\alpha \le %s^\circ$. So the largest slope angle (a whole number of degrees) is $%d^\circ$."
            % (_dbp_so(P), k, f, _dbp_so(P), _dbp_so(k * f), _dbp_so(P), _b8_tron(s, 4), _b8_tron(g, 2), gmax))
    c = math.degrees(math.acos(float(s)))
    sai = [int(math.floor(c)), gmax + 1, int(round(math.degrees(math.atan(float(s))))), gmax - 1]
    ma_ = (13, None, None, None)
    return de + "?", str(gmax), [_lk(m, str(x)) for x, m in zip(sai, ma_) if 0 < x < 90], giai, 0, "degrees"


def _dbp_cong(mc):
    """Công khi hạ pháo (B11): độ dời dọc dốc xuống; góc (P, d) = 90 - a -> A_P = P.d.sin a > 0; góc (F, d) = 180 ->
    A_F = -|F|.d < 0 (đơn vị MJ, làm tròn hàng phần mười)."""
    a = random.choice([30, 35, 40, 45, 50, 55, 60])
    m, P = _dbp_khoi_luong()
    d = 350
    r = _sp8.pi * a / 180
    hoi = random.choice(["trong_luc", "luc_ghim"])
    AP = P * d * _sp8.sin(r) / 10 ** 6
    de = (_DBP_MO_BAY_TOI + " " + r"Suppose a gun of weight $%s$ N is lowered steadily down the whole stretch of slope, $%d$ m long and inclined at $%d^\circ$ to the horizontal (see the figure). " % (_dbp_so(P), d, a) + _DBP_BA_LUC +
          r" holding rope (parallel to the slope, pointing up the slope), with $\overrightarrow{F} + \overrightarrow{P} + \overrightarrow{w} = \overrightarrow{0}$; the displacement vector $\overrightarrow{d}$ points down to the foot of the slope, $\left|\overrightarrow{d}\right| = %d$ m. " % d)
    goc_P = (r"The angle between $\overrightarrow{P}$ (vertical, pointing down) and $\overrightarrow{d}$ (along the slope, pointing down) is $90^\circ - %d^\circ = %d^\circ$." % (a, 90 - a))
    if hoi == "trong_luc":
        de += r"Compute the work $A = \overrightarrow{P}\cdot\overrightarrow{d}$ done by the weight (unit: MJ, $1$ MJ $= 10^6$ J; round the result to one decimal place)."
        dap = _b8_tron(AP, 1)
        giai = (goc_P + r" Hence $A = \left|\overrightarrow{P}\right|\cdot\left|\overrightarrow{d}\right|\cdot\cos %d^\circ = %s\cdot %d\cdot\cos %d^\circ \approx %s$ (J) $\approx %s$ MJ."
                % (90 - a, _dbp_so(P), d, 90 - a, _b8_tron(AP * 10 ** 6, 0), dap))
        sai = [_ml(6, _b8_tron(P * d * _sp8.cos(r) / 10 ** 6, 1)), _ml(80, _b8_tron(-AP, 1)), _ml(6, _b8_tron(_sp8.sympify(P) * d / 10 ** 6, 1)),
               _b8_tron(AP / 2, 1), _ml(6, _b8_tron(P * d * _sp8.tan(r) / 10 ** 6, 1))]
    else:
        de += r"Compute the work $A = \overrightarrow{F}\cdot\overrightarrow{d}$ done by the holding force (unit: MJ, $1$ MJ $= 10^6$ J; round the result to one decimal place)."
        dap = _b8_tron(-AP, 1)
        giai = (_dbp_giai_tam_giac(P, a, _b8_tron(P * _sp8.sin(r), 1)) +
                r"\\ $\overrightarrow{F}$ points up the slope and $\overrightarrow{d}$ points down to the foot of the slope, so the angle between them is $180^\circ$. Hence $A = \left|\overrightarrow{F}\right|\cdot\left|\overrightarrow{d}\right|\cdot\cos 180^\circ = -%s\sin %d^\circ\cdot %d \approx %s$ (J) $\approx %s$ MJ."
                % (_dbp_so(P), a, d, _b8_tron(-AP * 10 ** 6, 0), dap))
        sai = [_ml(80, _b8_tron(AP, 1)), _ml(6, _b8_tron(-P * d * _sp8.cos(r) / 10 ** 6, 1)), _ml(6, _b8_tron(-_sp8.sympify(P) * d / 10 ** 6, 1)),
               _b8_tron(-AP / 2, 1), _ml(6, "0")]
    return de, dap, sai, giai, _b8_hinh_doc(a), "MJ"


_DBP_BIEN.update({"D": _dbp_d, "E": _dbp_e, "cong": _dbp_cong})


def L10_C4_B8_VD040_MC_D_01(socau, dang=1):
    r"""VDC - Điện Biên Phủ, HAI NHÓM DÂY: hai dây trên mặt dốc đối xứng qua phương dốc, hợp nhau góc $\theta$; hợp lực
    (hình thoi, định lí côsin) phải bằng $\left|\overrightarrow{P}\right|\sin\alpha$; tổng số người tối thiểu. LUYỆN TẬP THÊM.

    CLAUDE THEM 24/10/2026 - co Lan chon dang; co Lan duyet lai."""
    return _dbp_mc("D", socau, dang)


def L10_C4_B8_VD040_SA_D_01(socau, dang=2):
    r"""Trả lời ngắn - như VD040_MC_D (hai nhóm dây).

    CLAUDE THEM 24/10/2026 - co Lan chon dang; co Lan duyet lai."""
    return _dbp_sa("D", socau, dang)


def L10_C4_B8_VD040_MC_E_01(socau, dang=1):
    r"""VDC - Điện Biên Phủ, ĐỔI ĐƯỜNG DỐC ("mở rộng cua, hạ bớt độ dốc"): đường mới thoải hơn cần ít hơn bao nhiêu
    người; hoặc với $k$ người thì dốc lớn nhất bao nhiêu độ ($\sin\alpha \le kf/P$, máy tính cầm tay). LUYỆN TẬP THÊM.

    CLAUDE THEM 24/10/2026 - co Lan chon dang; co Lan duyet lai."""
    return _dbp_mc("E", socau, dang)


def L10_C4_B8_VD040_SA_E_01(socau, dang=2):
    r"""Trả lời ngắn - như VD040_MC_E (đổi đường dốc).

    CLAUDE THEM 24/10/2026 - co Lan chon dang; co Lan duyet lai."""
    return _dbp_sa("E", socau, dang)


def L10_C4_B11_VD060_MC_D_01(socau, dang=1):
    r"""VDC - Điện Biên Phủ, CÔNG KHI HẠ PHÁO xuống Dốc Bảy Tời ($350$ m): công của trọng lực
    $\overrightarrow{P}\cdot\overrightarrow{d} = \left|\overrightarrow{P}\right| d\sin\alpha > 0$ hoặc của lực ghìm
    $\overrightarrow{F}\cdot\overrightarrow{d} = -\left|\overrightarrow{F}\right| d < 0$ (MJ).

    CLAUDE THEM 24/10/2026 - co Lan chon dang; co Lan duyet lai."""
    return _dbp_mc("cong", socau, dang)


def L10_C4_B11_VD060_SA_D_01(socau, dang=2):
    r"""Trả lời ngắn - như B11_VD060_MC_D (công khi hạ pháo).

    CLAUDE THEM 24/10/2026 - co Lan chon dang; co Lan duyet lai."""
    return _dbp_sa("cong", socau, dang)


def L10_C4_VD040_VD060_TL_A_01(socau, dong=1):
    r"""Tự luận hai đơn vị (VDC) - Điện Biên Phủ, kéo pháo lên Dốc Bảy Tời (dài $7$ tời, mỗi tời $50$ m):
    a) (VD040) dây song song mặt dốc: số người tối thiểu; b) (VD060) dây xiên góc $\beta$: công của lực kéo trên cả đoạn
    dốc $A = \left|\overrightarrow{F}\right|\cdot d\cdot\cos\beta$ (tích vô hướng) - không phụ thuộc $\beta$.

    CLAUDE THEM 23/10/2026 - co Lan duyet ke hoach; co Lan duyet lai."""
    cau = ""
    for _ in range(socau):
        a = random.choice([30, 35, 40, 45, 50])
        b = random.choice([10, 15, 20, 25, 30])
        m, P = _dbp_khoi_luong()
        f = random.choice([80, 100, 120])
        d = 350
        r, rb = _sp8.pi * a / 180, _sp8.pi * b / 180
        Fk = P * _sp8.sin(r)
        n = int(_sp8.ceiling(Fk / f))
        F2 = Fk / _sp8.cos(rb)
        A = F2 * d * _sp8.cos(rb) / 1000                          # kJ
        de = (r"During the Dien Bien Phu campaign (1954), our soldiers hauled guns by hand over long slopes such as Bay Toi slope (as long as $7$ winch lengths, each $50$ m). Consider a 105 mm howitzer of weight $%s$ N hauled steadily up a stretch of slope $%d$ m long, inclined at $%d^\circ$ to the horizontal (assumed). " % (_dbp_so(P), d, a)
              + _DBP_BA_LUC + r" hauling rope, with $\overrightarrow{F} + \overrightarrow{P} + \overrightarrow{w} = \overrightarrow{0}$.")
        hoi_a = (r"Suppose the rope is parallel to the slope and each person can pull with a force of $%d$ N. At least how many people are needed to haul the gun?" % f)
        giai_a = (_dbp_giai_tam_giac(P, a, _b8_tron(Fk, 1)) +
                  r"\\ We need $k$ people with $%d k \ge %s$, that is $k \ge %s$. Hence at least $%d$ people are needed."
                  % (f, _b8_tron(Fk, 1), _b8_tron(Fk / f, 2), n))
        hoi_b = (r"Suppose the rope runs upward, making an angle of $%d^\circ$ with the slope. Compute the work done by the hauling force $\overrightarrow{F}$ in hauling the gun along the whole stretch of slope (unit: kJ, round the result to the nearest whole number)."
                 % b)
        giai_b = (r"The three forces form triangle $OAC$ ($\overrightarrow{OA} = \overrightarrow{P}$, $\overrightarrow{AC} = \overrightarrow{w}$, $\overrightarrow{CO} = \overrightarrow{F}$) with $\widehat{OAC} = %d^\circ$, $\widehat{ACO} = 90^\circ + %d^\circ$. By the law of sines, $\left|\overrightarrow{F}\right| = \dfrac{%s\sin %d^\circ}{\sin\left(90^\circ + %d^\circ\right)} = \dfrac{%s\sin %d^\circ}{\cos %d^\circ} \approx %s$ (N) (supplementary angles: $\sin\left(90^\circ + %d^\circ\right) = \sin\left(90^\circ - %d^\circ\right) = \cos %d^\circ$).\\ The displacement vector $\overrightarrow{d}$ runs along the slope, $\left|\overrightarrow{d}\right| = %d$ m, and the angle between $\overrightarrow{F}$ and $\overrightarrow{d}$ is $%d^\circ$, so the work is $A = \overrightarrow{F}\cdot\overrightarrow{d} = \left|\overrightarrow{F}\right|\cdot %d\cdot\cos %d^\circ = %s\sin %d^\circ\cdot %d \approx %s$ (J) $\approx %s$ kJ.\\ (Remark: the work does not depend on the angle $%d^\circ$ of the rope.)"
                  % (a, b, _dbp_so(P), a, b, _dbp_so(P), a, b, _b8_tron(F2, 1), b, b, b, d, b, d, b, _dbp_so(P), a, d,
                     _b8_tron(A * 1000, 0), _b8_tron(A, 0), b))
        ds = [(hoi_a, r"%d" % n, giai_a), (hoi_b, r"A \approx %s" % _b8_tron(A, 0), giai_b)]
        cau += TL_answer_text(de, ds, _b8_hinh_doc(a, b), 0, dong)
    return cau



# =====================================================================
# TH039 bản TRẢ LỜI NGẮN (cô Lan 17/10/2026: ô SA TH của Bài 7 trống khi chọn "Chỉ theo YCCĐ" vì TH039 chỉ có MC).
# SA_B, SA_C, SA_D cùng Dang với MC_B, MC_C, MC_D; TH039_MC_A (chọn đại lượng là vectơ) chỉ MC.
# =====================================================================
def _c4_qh_luc(a, b):
    if _c4_bang(a, b):
        return "are equal"
    if _c4_ch(a, b):
        return "same direction"
    if _c4_cp(a, b):
        return "opposite direction"
    return "not collinear"


def L10_C4_B7_TH039_SA_B_01(socau, dang=2):
    r"""Trả lời ngắn - cùng Dang với TH039_MC_B: bốn lực $\overrightarrow{F_1}, \ldots, \overrightarrow{F_4}$ trên lưới ô
    vuông; đếm số cặp lực cùng hướng / ngược hướng / bằng nhau / cùng phương. Python xét bằng toạ độ.

    CLAUDE THEM 17/10/2026 - co Lan duyet; co Lan duyet lai."""
    import itertools
    cau = ""
    so = 0
    while so < socau:
        hoi = random.choice(["same direction", "opposite direction", "are equal", "collinear"])
        goc = random.sample([(1, 0), (0, 1), (1, 1), (1, -1)], 2)
        V = []
        for _ in range(4):
            g = random.choice(goc + [random.choice(list(_C4_HUONG))])
            s = random.choice([1, -1])
            k = random.randint(1, 3)
            V.append((s * g[0] * k, s * g[1] * k))
        cap = list(itertools.combinations(range(4), 2))
        qh = {c: _c4_qh_luc(V[c[0]], V[c[1]]) for c in cap}
        if hoi == "same direction":
            dem = [c for c in cap if qh[c] in ("same direction", "are equal")]
        elif hoi == "collinear":
            dem = [c for c in cap if qh[c] != "not collinear"]
        else:
            dem = [c for c in cap if qh[c] == hoi]
        if not 1 <= len(dem) <= 4 or len(set(V)) < 3:
            continue
        try:
            ds = _c4_dat_mui_ten(V)
        except ValueError:
            continue
        so += 1
        ten = [r"\overrightarrow{F_{%d}}" % (i + 1) for i in range(4)]
        tx = lambda c: r"$%s$ and $%s$" % (ten[c[0]], ten[c[1]])
        cau_hoi = {"same direction": r"How many pairs of forces (unordered) \textbf{have the same direction}?",
                   "opposite direction": r"How many pairs of forces (unordered) \textbf{have opposite directions}?",
                   "are equal": r"How many pairs of forces (unordered) \textbf{are equal}?",
                   "collinear": r"How many pairs of forces (unordered) \textbf{are collinear}?"}[hoi]
        ket = {"same direction": r"\\ Hence there are $%d$ pairs of forces with the same direction (including equal pairs).",
               "opposite direction": r"\\ Hence there are $%d$ pairs of forces with opposite directions.",
               "are equal": r"\\ Hence there are $%d$ pairs of equal forces.",
               "collinear": r"\\ Hence there are $%d$ pairs of collinear forces (same or opposite direction)."}[hoi]
        debai = (r"The forces $%s$ acting on objects are represented by the vectors on the square grid in the figure. "
                 % "$, $".join(ten)) + cau_hoi
        giai = (r"Read the directions and lengths of the vectors on the grid and check all $6$ pairs:\\ "
                + r"\\ ".join(r"%s %s." % (tx(c), qh[c]) for c in cap) + ket % len(dem))
        nhieu = [str(x) for x in (len(dem) + 1, len(dem) - 1, 6, 0, len(dem) + 2) if x != len(dem) and x >= 0]
        cau += MC_SA_answer_const(debai, str(len(dem)), nhieu, giai, _c4_luoi(ds, ten), 0, dang)
    return cau


def L10_C4_B7_TH039_SA_C_01(socau, dang=2):
    r"""Trả lời ngắn - cùng Dang với TH039_MC_C: bốn vectơ vận tốc trên lưới ô vuông có la bàn (mỗi cạnh ô ứng với
    $10$ km/h); đọc tốc độ của vật đi theo một hướng cho trước (kể cả hướng đông bắc, tây nam... - đường chéo ô:
    $10k\sqrt{2}$, làm tròn hàng đơn vị).

    CLAUDE THEM 17/10/2026 - co Lan duyet; co Lan duyet lai."""
    cau = ""
    so = 0
    while so < socau:
        huong = random.choice(list(_C4_HUONG))
        cheo = huong[0] != 0 and huong[1] != 0
        k = random.randint(1, 3) if cheo else random.randint(2, 4)
        khac = [h for h in _C4_HUONG if h != huong]
        V = [(huong[0] * k, huong[1] * k)]
        for h in random.sample([(-huong[0], -huong[1])] + random.sample([x for x in khac if x != (-huong[0], -huong[1])], 3), 3):
            kk = random.randint(1, 3) if h[0] and h[1] else random.randint(1, 4)
            V.append((h[0] * kk, h[1] * kk))
        thu_tu = list(range(4))
        random.shuffle(thu_tu)
        ten = [r"\overrightarrow{%s}" % c for c in "abcd"]
        try:
            ds = _c4_dat_mui_ten([V[i] for i in thu_tu], 10, 6)
        except ValueError:
            continue
        so += 1
        vi = ten[thu_tu.index(0)]
        vat, vat_ngan = random.choice([("a boat", "the boat"), ("a storm", "the storm"),
                                       ("a car", "the car"), ("a flock of birds", "the flock of birds"),
                                       ("an airplane", "the airplane")])
        if cheo:
            gt = 10 * k * math.sqrt(2)
            dap = str(int(_Dec8(str(gt)).quantize(_Dec8(1), rounding=_HU8)))
            ly = (r"The vector pointing %s is $%s$; it is the diagonal of a square of side $%d$ cells, so its length is $%d\sqrt{2}$ cells. "
                  r"The speed is $%d\sqrt{2}\cdot 10 = %d\sqrt{2} \approx %s$ (km/h)." % (_C4_HUONG[huong], vi, k, k, k, 10 * k, dap))
            lam = r" (round the result to the nearest whole number)"
        else:
            dap = str(10 * k)
            ly = r"The vector pointing %s is $%s$, of length $%d$ cells, so the speed is $%d\cdot 10 = %s$ (km/h)." % (
                _C4_HUONG[huong], vi, k, k, dap)
            lam = ""
        debai = (r"On the square grid (see the figure, up is north, right is east), each side of a cell corresponds to "
                 r"$10$ km/h. One of the vectors in the figure represents the velocity of %s moving %s. What is the speed "
                 r"of %s in kilometres per hour%s?" % (vat, _C4_HUONG[huong], vat_ngan, lam))
        nhieu = [_lk(8 if cheo else None, str(10 * k)), loi(7, str(k)), loi(6, str(10 * (k + 1))), str(int(10 * k * 1.5)),
                 loi(6, str(10 * (k + 2))), str(10 * k + 5), str(20 * k)]
        cau += MC_SA_answer_const(debai, dap, [x for x in nhieu if x != dap], ly, _c4_luoi(ds, ten, la_ban=True), 0, dang)
    return cau


def L10_C4_B7_TH039_SA_D_01(socau, dang=2):
    r"""Trả lời ngắn - cùng Dang với TH039_MC_D: bối cảnh dòng sông (thuyền xuôi, ngược dòng) hoặc ba xe trên đường
    thẳng; bốn khẳng định về cùng hướng, ngược hướng, bằng nhau, độ lớn; đếm số khẳng định đúng.

    CLAUDE THEM 17/10/2026 - co Lan duyet; co Lan duyet lai."""
    cau = ""
    for _ in range(socau):
        mo, X = _c4_kho_song()
        so_dung = random.choice([1, 2, 2, 3])
        chon = random.sample([x for x in X if x[1]], so_dung) + random.sample([x for x in X if not x[1]], 4 - so_dung)
        random.shuffle(chon)
        de = (mo + r" Consider the following statements: \\ " + r"\\ ".join(r"%d) %s;" % (k + 1, x[0]) for k, x in enumerate(chon))
              + r"\\ How many of these statements are true?")
        ly = r"\\ ".join(r"Statement %d is %s because %s." % (k + 1, "true" if x[1] else "false", x[2]) for k, x in enumerate(chon))
        ly += r"\\ So there are $%d$ true statements." % so_dung
        cau += MC_SA_answer_const(de, str(so_dung), [str(x) for x in (0, 1, 2, 3, 4) if x != so_dung], ly, 0, 0, dang)
    return cau


# =====================================================================
# BỔ SUNG 19/11/2026 - BÀI 9. TÍCH CỦA MỘT VECTƠ VỚI MỘT SỐ
# Cô Lan duyệt kế hoạch 19/11/2026:
#   - mức NB (NGOÀI YCCĐ - Bộ chỉ có TH 043-048) cho 043, 044, 045, 047, 048: MC chọn / SA đếm;
#   - mức TH thêm chữ B cho 043-048, KHÔNG dùng toạ độ (toạ độ là Bài 10);
#   - tự luận cô ra sau.
# Chân trị của khẳng định và đáp số k đều do Python TÍNH bằng toạ độ ngẫu nhiên (DSL _Bt5), không gõ tay.
# CLAUDE THEM 19/11/2026 - co Lan duyet lai.
# =====================================================================

_B9_A, _B9_B, _B9_0 = r"\overrightarrow{a}", r"\overrightarrow{b}", r"\overrightarrow{0}"


def _b9_ps(k):
    r"""Số hữu tỉ viết cho trắc nghiệm: số nguyên hoặc phân số \dfrac (dấu trừ đặt trước)."""
    k = _Fr5(k)
    if k.denominator == 1:
        return str(k.numerator)
    return ("-" if k < 0 else "") + r"\dfrac{%d}{%d}" % (abs(k.numerator), k.denominator)


def _b9_so(k, dang):
    """Đáp số k: trắc nghiệm (dang = 1) viết phân số; trả lời ngắn viết số thập phân dấu phẩy - None nếu không
    viết đúng được trong 4 kí tự (vd 2/3)."""
    k = _Fr5(k)
    if dang == 1:
        return _b9_ps(k)
    s = _xx4(float(k), 2)
    if len(s) > 4 or _Fr5(s.replace(",", ".")) != k:
        return None
    return s


# NB045: khoá kho -> mã lỗi (đơn vị 045)
_B9_MA045 = {"phuong": 1, "duong": 2, "am": 2, "do_dai": 3, "doi": 4, "gap": 3, "bang": 3}


def _b9_nhieu_k(k, dang, kh=None):
    """Phương án nhiễu cho đáp số k: đổi dấu, nghịch đảo, lệch 1, gấp đôi, một nửa.
    kh = (khoá đổi dấu, khoá nghịch đảo, khoá lệch 1, khoá gấp đôi/một nửa) - có thì gắn mã lỗi (02/12/2026)."""
    k = _Fr5(k)
    ung = [(_ml(80, -k), 0)] + ([(_ml(83, 1 / k), 1), (_ml(83, -1 / k), 1)] if k else []) + [(k + 1, 2), (k - 1, 2), (2 * k, 3), (-2 * k, 3), (k / 2, 3)]
    ds = _b9_so(k, dang)
    ra = []
    for u, loai in ung:
        s = _b9_so(u, dang)
        if s is not None and s != ds and s not in ra:
            ra.append(_lk(kh[loai] if kh else None, s))
    return ra


def _b9_ti_so(X, Y, envs):
    """Số thực k để X = k.Y (X, Y là biểu thức _Bt5), tính trên các bộ toạ độ; None nếu không có."""
    ks = []
    for E in envs:
        y = Y.f(E)
        if abs(y) < 1e-9:
            return None
        q = X.f(E) / y
        if abs(q.imag) > 1e-7:
            return None
        ks.append(q.real)
    if max(ks) - min(ks) > 1e-7:
        return None
    return _Fr5(ks[0]).limit_denominator(60)


def _b9_chon_mc(dung_ds, sai_ds):
    """Trắc nghiệm: một mục đúng + ba mục sai, khoá đôi một khác nhau (mục: (tex, lí do, khoá)) để phương án này
    không làm lộ phương án kia."""
    for _ in range(300):
        d = random.choice(dung_ds)
        sai = [x for x in sai_ds if x[2] != d[2]]
        random.shuffle(sai)
        chon, khoa = [], {d[2]}
        for x in sai:
            if x[2] not in khoa:
                chon.append(x)
                khoa.add(x[2])
            if len(chon) == 3:
                return d, chon
    raise ValueError("khong du phuong an sai khac khoa")


def _b9_giai_mc(d, sai, nhan=("is a true statement", "is a false statement")):
    return (r"%s %s because %s." % (d[0], nhan[0], d[1]) + r"\\ " +
            r"\\ ".join(r"%s %s because %s." % (x[0], nhan[1], x[1]) for x in sai))


_B9_HOI_KD = (r"Among the following statements, how many are \textbf{true}?",
              r"Among the following statements, how many are \textbf{false}?",
              "is a true statement", "is a false statement", "true statement(s)", "false statement(s)")


def _b9_dem(mo, dung_ds, sai_ds, dang, hoi=_B9_HOI_KD, giai_mo="", hinh=0):
    r"""Câu ĐẾM như _c4s_dem, thêm hai điều:
    - mo có thể là HÀM (nhận LaTeX bốn mục đã chọn, trả câu dẫn) để câu dẫn chỉ nêu những điểm có mặt trong bốn mục
      (cô Lan: không đưa dữ liệu không dùng vào câu dẫn);
    - hoi = (hỏi số mục đúng, hỏi số mục sai, nhãn mục đúng, nhãn mục sai, tổng mục đúng, tổng mục sai) - để đếm
      "điều kiện cần và đủ", "đẳng thức luôn đúng"... chứ không chỉ "khẳng định"."""
    ds = _c4s_chon_bon(dung_ds, sai_ds)
    t = sum(1 for _, d in ds if d)
    hoi_dung = random.random() < 0.6
    dap = t if hoi_dung else 4 - t
    mo_tex = mo([x[0] for x, _ in ds]) if callable(mo) else mo
    debai = (mo_tex + " " + (hoi[0] if hoi_dung else hoi[1]) + r"\\ "
             + r"\\ ".join("%d. %s" % (i + 1, x[0]) for i, (x, _) in enumerate(ds)))
    giai = giai_mo + r"\\ ".join(r"%d. %s %s because %s." % (i + 1, x[0], hoi[2] if d else hoi[3], x[1])
                                for i, (x, d) in enumerate(ds))
    giai += r"\\ So there are $%d$ %s." % (dap, hoi[4] if hoi_dung else hoi[5])
    nhieu = [str(x) for x in (4 - dap, dap + 1, dap - 1, 0, 4, 1, 2, 3) if x != dap and 0 <= x <= 4]
    return MC_SA_answer_const(debai, str(dap), nhieu, giai, hinh, 0, dang)


def _b9_co_diem(cac_tex, P):
    """Điểm P có mặt (làm điểm đầu / điểm cuối của vectơ) trong các đoạn LaTeX không."""
    mau = _re5.compile(r"\\overrightarrow\{(%s[A-Z]|[A-Z]%s)\}" % (P, P))
    return any(mau.search(s) for s in cac_tex)


# ---------------------------------------------------------------------
# NB043: định nghĩa vectơ k.a (hướng, độ dài) - NGOÀI YCCĐ
# ---------------------------------------------------------------------
def _b9_nb043_kho():
    """Kho khẳng định (tex, lí do, khoá) về định nghĩa tích của một số với một vectơ, với $\\vec a \\ne \\vec 0$.
    Mục đúng và mục sai cùng khoá là hai cách nói về cùng một ý, không xuất hiện cùng nhau."""
    a, o = _B9_A, _B9_0
    p, q = random.sample([2, 3, 4, 5, 6], 2)
    r = random.choice([2, 3, 4, 5])
    s = random.choice([2, 3, 4])
    dung = [
        (r"The vector $%d%s$ has the same direction as the vector $%s$" % (p, a, a), r"$%d > 0$" % p, "duong"),
        (r"The vector $-%d%s$ has the opposite direction to the vector $%s$" % (q, a, a), r"$-%d < 0$" % q, "am"),
        (r"$\left|-%d%s\right| = %d\left|%s\right|$" % (r, a, r, a),
         r"$\left|k%s\right| = \left|k\right|\cdot\left|%s\right|$ and $\left|-%d\right| = %d$" % (a, a, r, r), "do_dai"),
        (r"$\left|\dfrac{1}{%d}%s\right| = \dfrac{1}{%d}\left|%s\right|$" % (s, a, s, a),
         r"$\left|k%s\right| = \left|k\right|\cdot\left|%s\right|$ with $k = \dfrac{1}{%d}$" % (a, a, s), "phan"),
        (r"$0%s = %s$" % (a, o), r"the product of the number $0$ with any vector is the zero vector", "khong"),
        (r"Vectors $%s$ and $-%d%s$ are collinear" % (a, q, a),
         r"the two vectors have opposite directions, and vectors with opposite directions are collinear", "phuong"),
        (r"$\left(-1\right)%s$ is the opposite vector of the vector $%s$" % (a, a), r"$\left(-1\right)%s = -%s$" % (a, a), "doi"),
    ]
    sai = [
        (r"The vector $-%d%s$ has the same direction as the vector $%s$" % (p, a, a), r"$-%d < 0$, so the two vectors have opposite directions" % p, "duong"),
        (r"The vector $%d%s$ has the opposite direction to the vector $%s$" % (q, a, a), r"$%d > 0$, so the two vectors have the same direction" % q, "am"),
        (r"$\left|-%d%s\right| = -%d\left|%s\right|$" % (r, a, r, a),
         r"length cannot be negative; the correct statement is $\left|-%d%s\right| = %d\left|%s\right|$" % (r, a, r, a), "do_dai"),
        (r"$\left|\dfrac{1}{%d}%s\right| = %d\left|%s\right|$" % (s, a, s, a),
         r"the correct statement is $\left|\dfrac{1}{%d}%s\right| = \dfrac{1}{%d}\left|%s\right|$" % (s, a, s, a), "phan"),
        (r"The vector $%d%s$ has the same length as the vector $%s$" % (p, a, a),
         r"$\left|%d%s\right| = %d\left|%s\right|$ and $\left|%s\right| \ne 0$" % (p, a, p, a, a), "bang"),
        (r"Vectors $%s$ and $-%d%s$ are not collinear" % (a, q, a),
         r"the two vectors have opposite directions, and vectors with opposite directions are collinear", "phuong"),
        (r"$\left(-1\right)%s = %s$" % (a, a), r"$\left(-1\right)%s = -%s$ and $-%s \ne %s$ (since $%s \ne %s$)"
         % (a, a, a, a, a, o), "doi"),
    ]
    return dung, sai


def L10_C4_B9_NB043_SA_A_01(socau, dang=2):
    r"""Trả lời ngắn - bản trả lời ngắn của NB043_MC_A (cùng Dang): định nghĩa vectơ $k\vec a$ (hướng, độ dài, $0\vec
    a$, vectơ đối); bốn khẳng định, hỏi có bao nhiêu khẳng định đúng (sai). Mức NB, NGOÀI YCCĐ.

    CLAUDE THEM 19/11/2026 - co Lan duyet lai.
    """
    a = _B9_A
    cau = ""
    for _ in range(socau):
        dung, sai = _b9_nb043_kho()
        mo = r"Given a vector $%s \ne %s$." % (a, _B9_0)
        giai_mo = (r"For $k \ne 0$: the vector $k%s$ has the same direction as $%s$ if $k > 0$, the opposite direction to $%s$ if $k < 0$, and $\left|k%s\right| = \left|k\right|\cdot\left|%s\right|$; also $0%s = %s$.\\ "
                   r""
                   % (a, a, a, a, a, a, _B9_0))
        cau += _b9_dem(mo, dung, sai, dang, giai_mo=giai_mo)
    return cau


# ---------------------------------------------------------------------
# NB044: tính chất phép nhân số với vectơ, dạng chữ k, l - NGOÀI YCCĐ
# ---------------------------------------------------------------------
def _b9_nb044_kho():
    """Kho đẳng thức với chữ $k$, $l$; chân trị tính bằng ba bộ số ngẫu nhiên ($k$, $l$ thực; $\\vec a$, $\\vec b$
    là số phức). Mỗi mục: (vế trái, vế phải, hàm trái, hàm phải, khoá, lí do khi đúng, lí do khi sai)."""
    a, b, o = _B9_A, _B9_B, _B9_0
    cap = [
        (r"k\left(%s + %s\right)" % (a, b), r"k%s + k%s" % (a, b), lambda k, l, A, B: k * (A + B),
         lambda k, l, A, B: k * A + k * B, "k(a+b)", "scalar multiplication of vectors distributes over vector addition", ""),
        (r"k\left(%s + %s\right)" % (a, b), r"k%s + %s" % (a, b), lambda k, l, A, B: k * (A + B),
         lambda k, l, A, B: k * A + B, "k(a+b)", "", r"the correct statement is $k\left(%s + %s\right) = k%s + k%s$" % (a, b, a, b)),
        (r"k\left(%s - %s\right)" % (a, b), r"k%s - k%s" % (a, b), lambda k, l, A, B: k * (A - B),
         lambda k, l, A, B: k * A - k * B, "k(a-b)", "scalar multiplication of vectors distributes over vector subtraction", ""),
        (r"k\left(%s - %s\right)" % (a, b), r"k%s + k%s" % (a, b), lambda k, l, A, B: k * (A - B),
         lambda k, l, A, B: k * A + k * B, "k(a-b)", "", r"the correct statement is $k\left(%s - %s\right) = k%s - k%s$" % (a, b, a, b)),
        (r"\left(k + l\right)%s" % a, r"k%s + l%s" % (a, a), lambda k, l, A, B: (k + l) * A,
         lambda k, l, A, B: k * A + l * A, "(k+l)a", "scalar multiplication of a vector distributes over addition of scalars", ""),
        (r"\left(k + l\right)%s" % a, r"\left(kl\right)%s" % a, lambda k, l, A, B: (k + l) * A,
         lambda k, l, A, B: k * l * A, "(k+l)a", "", r"the correct statement is $\left(k + l\right)%s = k%s + l%s$" % (a, a, a)),
        (r"\left(k - l\right)%s" % a, r"k%s - l%s" % (a, a), lambda k, l, A, B: (k - l) * A,
         lambda k, l, A, B: k * A - l * A, "(k-l)a", "scalar multiplication of a vector distributes over subtraction of scalars", ""),
        (r"\left(k - l\right)%s" % a, r"k%s + l%s" % (a, a), lambda k, l, A, B: (k - l) * A,
         lambda k, l, A, B: k * A + l * A, "(k-l)a", "", r"the correct statement is $\left(k - l\right)%s = k%s - l%s$" % (a, a, a)),
        (r"k\left(l%s\right)" % a, r"\left(kl\right)%s" % a, lambda k, l, A, B: k * (l * A),
         lambda k, l, A, B: k * l * A, "k(la)", "this is the associative property", ""),
        (r"k\left(l%s\right)" % a, r"\left(k + l\right)%s" % a, lambda k, l, A, B: k * (l * A),
         lambda k, l, A, B: (k + l) * A, "k(la)", "", r"the correct statement is $k\left(l%s\right) = \left(kl\right)%s$" % (a, a)),
        (r"1%s" % a, a, lambda k, l, A, B: A, lambda k, l, A, B: A, "1a", r"$1\overrightarrow{a} = \overrightarrow{a}$ "
         r"for every vector $\overrightarrow{a}$", ""),
        (r"\left(-1\right)%s" % a, r"-%s" % a, lambda k, l, A, B: -A, lambda k, l, A, B: -A, "(-1)a",
         r"$\left(-1\right)%s$ is the opposite vector of $%s$" % (a, a), ""),
        (r"\left(-1\right)%s" % a, a, lambda k, l, A, B: -A, lambda k, l, A, B: A, "(-1)a", "",
         r"$\left(-1\right)%s = -%s$, which differs from $%s$ when $%s \ne %s$" % (a, a, a, a, o)),
        (r"k%s" % o, o, lambda k, l, A, B: 0, lambda k, l, A, B: 0, "k0", r"$k%s = %s$ for every real number $k$" % (o, o), ""),
    ]
    thu = [(random.uniform(-9, 9), random.uniform(-9, 9), complex(random.uniform(-9, 9), random.uniform(-9, 9)),
            complex(random.uniform(-9, 9), random.uniform(-9, 9))) for _ in range(3)]
    dung, sai = [], []
    for tr, ph, ft, fp, khoa, ld_d, ld_s in cap:
        bang = all(abs(ft(*x) - fp(*x)) < 1e-9 for x in thu)
        (dung if bang else sai).append((r"$%s = %s$" % (tr, ph), ld_d if bang else ld_s, khoa))
    return dung, sai


def L10_C4_B9_NB044_SA_A_01(socau, dang=2):
    r"""Trả lời ngắn - bản trả lời ngắn của NB044_MC_A (cùng Dang): tính chất của phép nhân một số với một vectơ,
    dạng chữ $k$, $l$; bốn đẳng thức, hỏi có bao nhiêu đẳng thức luôn đúng (không phải luôn đúng). Chân trị tính
    bằng ba bộ số ngẫu nhiên. Mức NB, NGOÀI YCCĐ.

    CLAUDE THEM 19/11/2026 - co Lan duyet lai.
    """
    hoi = (r"Among the following equalities, how many are \textbf{always true}?",
           r"Among the following equalities, how many are \textbf{not always true}?",
           "always true", "not always true", "always-true equality(ies)", "not-always-true equality(ies)")
    cau = ""
    for _ in range(socau):
        dung, sai = _b9_nb044_kho()
        mo = r"Given two vectors $%s$, $%s$ and two arbitrary real numbers $k$, $l$." % (_B9_A, _B9_B)
        cau += _b9_dem(mo, dung, sai, dang, hoi)
    return cau


# ---------------------------------------------------------------------
# NB045: điều kiện hai vectơ cùng phương, b = k.a - NGOÀI YCCĐ
# ---------------------------------------------------------------------
def _b9_nb045_kho():
    """Kho khẳng định về $\\vec b = k\\vec a$ ($\\vec a \\ne \\vec 0$): cùng phương, cùng / ngược hướng, độ dài."""
    a, b, o = _B9_A, _B9_B, _B9_0
    p = random.choice([2, 3, 4, 5])
    dl = "by the definition of the product of a number and a vector"
    dung = [
        (r"Vectors $%s$ and $%s$ are collinear" % (a, b),
         r"for $%s \ne %s$, vectors $%s$, $%s$ are collinear if and only if there is a number $k$ such that $%s = k%s$" % (a, o, a, b, b, a),
         "phuong"),
        (r"If $k > 0$ then $%s$ has the same direction as $%s$" % (b, a), dl, "duong"),
        (r"If $k < 0$ then $%s$ has the opposite direction to $%s$" % (b, a), dl, "am"),
        (r"$\left|%s\right| = \left|k\right|\cdot\left|%s\right|$" % (b, a), dl, "do_dai"),
        (r"If $k = -1$ then $%s$ and $%s$ are opposite vectors" % (a, b), r"then $%s = -%s$" % (b, a), "doi"),
        (r"If $k = %d$ then $\left|%s\right| = %d\left|%s\right|$" % (p, b, p, a),
         r"$\left|%s\right| = \left|%d\right|\cdot\left|%s\right|$" % (b, p, a), "gap"),
        (r"If $k = 0$ then $%s = %s$" % (b, o), r"$0%s = %s$" % (a, o), "khong"),
    ]
    sai = [
        (r"Vectors $%s$ and $%s$ are collinear only when $k > 0$" % (a, b),
         r"when $k < 0$ the two vectors have opposite directions but are still collinear", "phuong"),
        (r"If $k > 0$ then $%s$ has the opposite direction to $%s$" % (b, a), r"$k > 0$ means the two vectors have the same direction", "duong"),
        (r"If $k < 0$ then $%s$ has the same direction as $%s$" % (b, a), r"$k < 0$ means the two vectors have opposite directions", "am"),
        (r"$\left|%s\right| = k\left|%s\right|$" % (b, a),
         r"when $k < 0$ the right side is negative; the correct statement is $\left|%s\right| = \left|k\right|\cdot\left|%s\right|$" % (b, a), "do_dai"),
        (r"If $k = -1$ then $%s = %s$" % (b, a), r"then $%s = -%s$, but $%s \ne %s$" % (b, a, a, o), "doi"),
        (r"If $k = %d$ then $\left|%s\right| = %d\left|%s\right|$" % (p, a, p, b),
         r"the correct statement is $\left|%s\right| = %d\left|%s\right|$" % (b, p, a), "gap"),
        (r"$\left|%s\right| = \left|%s\right|$ for every real number $k$" % (b, a),
         r"$\left|%s\right| = \left|k\right|\cdot\left|%s\right|$, which equals $\left|%s\right|$ only when $k = 1$ or $k = -1$"
         % (b, a, a), "bang"),
    ]
    return dung, sai


def L10_C4_B9_NB045_SA_A_01(socau, dang=2):
    r"""Trả lời ngắn - bản trả lời ngắn của NB045_MC_A (cùng Dang): $\vec a \ne \vec 0$, $\vec b = k\vec a$; bốn khẳng
    định về cùng phương, cùng / ngược hướng, độ dài; hỏi có bao nhiêu khẳng định đúng (sai). Mức NB, NGOÀI YCCĐ.

    CLAUDE THEM 19/11/2026 - co Lan duyet lai.
    """
    cau = ""
    for _ in range(socau):
        dung, sai = _b9_nb045_kho()
        mo = r"Given a vector $%s \ne %s$ and a vector $%s = k%s$ where $k$ is a real number." % (_B9_A, _B9_0, _B9_B, _B9_A)
        cau += _b9_dem(mo, dung, sai, dang)
    return cau


# ---------------------------------------------------------------------
# NB047, NB048: điều kiện cần và đủ để I là trung điểm / G là trọng tâm - NGOÀI YCCĐ
# ---------------------------------------------------------------------
def _b9_la_cd(l, r, ten, phu, X, vi_tri):
    """Đẳng thức l = r có phải ĐIỀU KIỆN CẦN VÀ ĐỦ để điểm X nằm ở vi_tri(E) không: đúng khi X ở vị trí ấy (mọi bộ
    toạ độ của các điểm còn lại, kể cả điểm M bất kì) và sai khi X lấy ngẫu nhiên."""
    def env(ngau_nhien):
        ra = []
        for _ in range(3):
            E = {t: complex(random.uniform(-9, 9), random.uniform(-9, 9)) for t in ten}
            phu(E)
            E[X] = complex(random.uniform(-9, 9), random.uniform(-9, 9)) if ngau_nhien else vi_tri(E)
            ra.append(E)
        return ra
    return _b5_bang(l, r, env(False)) and not _b5_bang(l, r, env(True))


def _b9_kho_cd(kho, ten, phu, X, vi_tri, M, thu_cong, khoas=None, thu_khoas=None):
    """kho: [(l, r, kì vọng, lí do)] -> (đúng, sai) dạng (tex, lí do, khoá). Chân trị do _b9_la_cd TÍNH; lệch kì vọng
    thì báo lỗi ngay (người viết hàm gõ sai). thu_cong: mục không phải đẳng thức vectơ (vd độ dài), chân trị cho sẵn."""
    dung, sai = [], []
    for i_kho, (l, r, kv, ld) in enumerate(kho):
        tex = r"$%s = %s$" % (l.tex, r.tex)
        if M in tex:
            tex += r" for every point $%s$" % M
        ok = _b9_la_cd(l, r, ten, phu, X, vi_tri)
        if ok != kv:
            raise ValueError("chan tri sai: %s" % tex)
        (dung if ok else sai).append((tex, ld, l.tex, khoas[i_kho] if khoas else None))
    for i_tc, (tex, kv, ld, khoa) in enumerate(thu_cong):
        (dung if kv else sai).append((tex, ld, khoa, thu_khoas[i_tc] if thu_khoas else None))
    return dung, sai


def _b9_nb047_kho():
    A, B, I, M = random.choice([("A", "B", "I", "M"), ("M", "N", "I", "O"), ("P", "Q", "K", "M"), ("E", "F", "I", "O")])
    v = _b5_vt
    AI, IB, IA, AB, MI = _vt(A, I), _vt(I, B), _vt(I, A), _vt(A, B), _vt(M, I)
    kho = [
        (_b5_cong(v(I, A), v(I, B)), _B5_0, True,
         r"$%s$, $%s$ are opposite vectors: $%s$ lies between $%s$ and $%s$ and $%s%s = %s%s$" % (IA, IB, I, A, B, I, A, I, B)),
        (v(A, I), v(I, B), True, r"$%s$ lies between $%s$ and $%s$ (the two vectors have the same direction) and $%s%s = %s%s$" % (I, A, B, A, I, I, B)),
        (v(A, B), _b5_nhan(2, v(A, I)), True, r"$%s$ lies on ray $%s%s$ and $%s%s = \dfrac{1}{2}%s%s$" % (I, A, B, A, I, A, B)),
        (v(I, B), _b5_nhan(_Fr5(1, 2), v(A, B)), True,
         r"$%s$ lies on segment $%s%s$ and $%s%s = \dfrac{1}{2}%s%s$" % (I, A, B, I, B, A, B)),
        (_b5_cong(v(M, A), v(M, B)), _b5_nhan(2, v(M, I)), True,
         r"taking $%s$ equal to $%s$ gives $%s + %s = %s$, so $%s$ is the midpoint; conversely, the midpoint satisfies this equality for every point $%s$"
         r"" % (M, I, IA, IB, _B9_0, I, M)),
        (v(I, A), v(I, B), False, r"$%s = %s$ implies $%s$ coincides with $%s$, contradicting the hypothesis" % (IA, IB, A, B)),
        (_b5_cong(v(I, A), v(I, B)), v(A, B), False,
         r"when $%s$ is the midpoint, $%s + %s = %s \ne %s$" % (I, IA, IB, _B9_0, AB)),
        (v(A, B), _b5_nhan(2, v(I, A)), False,
         r"this equality gives $%s = -\dfrac{1}{2}%s$: $%s$ lies outside segment $%s%s$" % (AI, AB, I, A, B)),
        (_b5_cong(v(M, A), v(M, B)), v(M, I), False,
         r"when $%s$ is the midpoint, $%s + %s = 2%s$" % (I, _vt(M, A), _vt(M, B), MI)),
        (_b5_tru(v(I, A), v(I, B)), _B5_0, False,
         r"$%s - %s = %s \ne %s$ for every point $%s$" % (IA, IB, _vt(B, A), _B9_0, I)),
    ]
    thu_cong = [(r"$%s%s = %s%s$" % (I, A, I, B), False,
                 r"every point on the perpendicular bisector of segment $%s%s$ satisfies $%s%s = %s%s$" % (A, B, I, A, I, B), "do_dai")]
    phu = lambda E: None
    dung, sai = _b9_kho_cd(kho, [A, B, M], phu, I, lambda E: (E[A] + E[B]) / 2, M, thu_cong,
                           [None] * 5 + [1, 1, 3, 2, 4], [5])
    return (A, B, I, M), dung, sai


def _b9_nb048_kho():
    A, B, C, G, I, M = random.choice([("A", "B", "C", "G", "I", "M"), ("M", "N", "P", "G", "I", "O"),
                                      ("D", "E", "F", "G", "K", "M"), ("A", "B", "C", "G", "M", "O")])
    v = _b5_vt
    AG, GI, AI, GA = _vt(A, G), _vt(G, I), _vt(A, I), _vt(G, A)
    kho = [
        (_b5_cong(v(G, A), v(G, B), v(G, C)), _B5_0, True, "this is the centroid property of a triangle"),
        (_b5_cong(v(M, A), v(M, B), v(M, C)), _b5_nhan(3, v(M, G)), True,
         r"taking $%s$ equal to $%s$ gives $%s + %s + %s = %s$; conversely, the centroid satisfies this equality for every point $%s$"
         % (M, G, GA, _vt(G, B), _vt(G, C), _B9_0, M)),
        (v(A, G), _b5_nhan(_Fr5(2, 3), v(A, I)), True,
         r"$%s$ lies on the median $%s%s$ and $%s%s = \dfrac{2}{3}%s%s$" % (G, A, I, A, G, A, I)),
        (v(G, A), _b5_nhan(-2, v(G, I)), True,
         r"$%s$ lies between $%s$ and $%s$ (the two vectors have opposite directions) and $%s%s = 2%s%s$, that is $%s%s = \dfrac{2}{3}%s%s$"
         % (G, A, I, G, A, G, I, A, G, A, I)),
        (v(A, G), _b5_nhan(2, v(G, I)), True,
         r"$%s$ lies between $%s$ and $%s$ and $%s%s = 2%s%s$, that is $%s%s = \dfrac{2}{3}%s%s$" % (G, A, I, A, G, G, I, A, G, A, I)),
        (v(A, I), _b5_nhan(3, v(G, I)), True,
         r"$%s$ lies on segment $%s%s$ and $%s%s = \dfrac{1}{3}%s%s$" % (G, A, I, G, I, A, I)),
        (_b5_cong(v(G, A), v(G, B)), v(G, C), False,
         r"when $%s$ is the centroid, $%s + %s = -%s$" % (G, GA, _vt(G, B), _vt(G, C))),
        (v(A, G), _b5_nhan(_Fr5(1, 3), v(A, I)), False, r"the centroid satisfies $%s = \dfrac{2}{3}%s$" % (AG, AI)),
        (v(G, A), _b5_nhan(2, v(G, I)), False,
         r"the centroid satisfies $%s = -2%s$ (the two vectors have opposite directions)" % (GA, GI)),
        (_b5_cong(v(M, A), v(M, B), v(M, C)), v(M, G), False,
         r"when $%s$ is the centroid, $%s + %s + %s = 3%s$" % (G, _vt(M, A), _vt(M, B), _vt(M, C), _vt(M, G))),
        (v(A, I), _b5_nhan(3, v(I, G)), False, r"the centroid satisfies $%s = 3%s$ (same direction as $%s$)" % (AI, GI, AI)),
        (v(A, G), _b5_nhan(_Fr5(2, 3), v(A, B)), False,
         r"the point satisfying this equality lies on side $%s%s$ and is not the centroid" % (A, B)),
    ]
    thu_cong = [(r"$%s%s = %s%s = %s%s$" % (G, A, G, B, G, C), False,
                 r"the point equidistant from the three vertices is the circumcenter, which in general is not the centroid", "do_dai")]

    def phu(E):
        E[I] = (E[B] + E[C]) / 2
    dung, sai = _b9_kho_cd(kho, [A, B, C, M], phu, G, lambda E: (E[A] + E[B] + E[C]) / 3, M, thu_cong,
                           [None] * 6 + [1, 5, 5, 2, 3, 3], [4])
    return (A, B, C, G, I, M), dung, sai


def L10_C4_B9_NB047_MC_A_01(socau, dang=1):
    r"""Trắc nghiệm - điều kiện cần và đủ (hệ thức vectơ) để $I$ là trung điểm của đoạn $AB$; nhiễu: $\vec{IA} =
    \vec{IB}$, $IA = IB$ (chỉ độ dài), sai hệ số, sai hướng. Chân trị TÍNH bằng toạ độ. Mức NB, NGOÀI YCCĐ.

    CLAUDE THEM 19/11/2026 - co Lan duyet lai.
    """
    cau = ""
    for _ in range(socau):
        (A, B, I, M), dung, sai = _b9_nb047_kho()
        d, s3 = _b9_chon_mc(dung, sai)
        debai = (r"Given two distinct points $%s$, $%s$. The necessary and sufficient condition for the point $%s$ to be the midpoint of segment $%s%s$ is"
                 r"" % (A, B, I, A, B))
        giai = _b9_giai_mc(d, s3, ("is a necessary and sufficient condition", "is not a necessary and sufficient condition"))
        cau += MC_SA_answer_text(debai, d[0], [_lk(x[3] if len(x) > 3 else None, x[0]) for x in s3], giai, 0, 0, dang)
    return cau


def L10_C4_B9_NB047_SA_A_01(socau, dang=2):
    r"""Trả lời ngắn - bản trả lời ngắn của NB047_MC_A (cùng Dang): bốn điều kiện, hỏi có bao nhiêu điều kiện là
    (không là) điều kiện cần và đủ để $I$ là trung điểm của $AB$. Mức NB, NGOÀI YCCĐ.

    CLAUDE THEM 19/11/2026 - co Lan duyet lai.
    """
    cau = ""
    for _ in range(socau):
        (A, B, I, M), dung, sai = _b9_nb047_kho()
        doan = "$%s%s$" % (A, B)
        hoi = (r"Among the following conditions, how many \textbf{are} necessary and sufficient conditions for $%s$ to be the midpoint of segment %s?"
               r"" % (I, doan),
               r"Among the following conditions, how many \textbf{are not} necessary and sufficient conditions for $%s$ to be the midpoint of segment %s?"
               r"" % (I, doan),
               "is a necessary and sufficient condition", "is not a necessary and sufficient condition",
               "necessary and sufficient condition(s)", "condition(s) that are not necessary and sufficient")
        mo = r"Given two distinct points $%s$, $%s$ and a point $%s$." % (A, B, I)
        cau += _b9_dem(mo, dung, sai, dang, hoi)
    return cau


def _b9_mo_tam_giac(ten, I, cac_tex, them=""):
    """Câu dẫn tam giác: chỉ nêu trung điểm I của cạnh đối khi I có mặt trong các mục."""
    A, B, C = ten
    mo = r"Given triangle $%s%s%s$%s" % (A, B, C, them)
    if _b9_co_diem(cac_tex, I):
        mo += r", $%s$ the midpoint of side $%s%s$" % (I, B, C)
    return mo + "."


def L10_C4_B9_NB048_MC_A_01(socau, dang=1):
    r"""Trắc nghiệm - điều kiện cần và đủ (hệ thức vectơ) để $G$ là trọng tâm tam giác $ABC$ ($I$ là trung điểm $BC$);
    nhiễu: sai hệ số, sai hướng, $GA = GB = GC$ (tâm ngoại tiếp). Chân trị TÍNH bằng toạ độ. Mức NB, NGOÀI YCCĐ.

    CLAUDE THEM 19/11/2026 - co Lan duyet lai.
    """
    cau = ""
    for _ in range(socau):
        (A, B, C, G, I, M), dung, sai = _b9_nb048_kho()
        d, s3 = _b9_chon_mc(dung, sai)
        debai = (_b9_mo_tam_giac((A, B, C), I, [d[0]] + [x[0] for x in s3]) +
                 r" The necessary and sufficient condition for the point $%s$ to be the centroid of triangle $%s%s%s$ is" % (G, A, B, C))
        giai = _b9_giai_mc(d, s3, ("is a necessary and sufficient condition", "is not a necessary and sufficient condition"))
        cau += MC_SA_answer_text(debai, d[0], [_lk(x[3] if len(x) > 3 else None, x[0]) for x in s3], giai, 0, 0, dang)
    return cau


def L10_C4_B9_NB048_SA_A_01(socau, dang=2):
    r"""Trả lời ngắn - bản trả lời ngắn của NB048_MC_A (cùng Dang): bốn điều kiện, hỏi có bao nhiêu điều kiện là
    (không là) điều kiện cần và đủ để $G$ là trọng tâm tam giác. Mức NB, NGOÀI YCCĐ.

    CLAUDE THEM 19/11/2026 - co Lan duyet lai.
    """
    cau = ""
    for _ in range(socau):
        (A, B, C, G, I, M), dung, sai = _b9_nb048_kho()
        tg = "$%s%s%s$" % (A, B, C)
        hoi = (r"Among the following conditions, how many \textbf{are} necessary and sufficient conditions for the point $%s$ to be the centroid of triangle %s?"
               r"" % (G, tg),
               r"Among the following conditions, how many \textbf{are not} necessary and sufficient conditions for the point $%s$ to be the centroid of triangle %s?"
               r"" % (G, tg),
               "is a necessary and sufficient condition", "is not a necessary and sufficient condition",
               "necessary and sufficient condition(s)", "condition(s) that are not necessary and sufficient")
        mo = lambda cac, A=A, B=B, C=C, I=I: _b9_mo_tam_giac((A, B, C), I, cac)
        cau += _b9_dem(mo, dung, sai, dang, hoi)
    return cau


# ---------------------------------------------------------------------
# TH043_MC_A (mới, bản trắc nghiệm của TH043_SA_A) - độ dài vectơ k.a với số cụ thể
# ---------------------------------------------------------------------
def L10_C4_B9_TH043_MC_A_01(socau, dang=1):
    r"""Trắc nghiệm - bản trắc nghiệm của TH043_SA_A (cùng Dang): biết $\left|\vec a\right|$ tính độ dài $k\vec a$,
    hoặc biết $\vec b = k\vec a$ và $\left|\vec b\right|$ tính $\left|\vec a\right|$. Dùng chung thân hàm
    TH043_SA_A_01 với dang = 1 (câu dẫn, đáp số, nhiễu như nhau; nhiễu luôn dương vì là độ dài).

    19/11/2026: ID TH043_MC_A cũ (câu nhận biết định nghĩa) đã đổi thành NB043_MC_A (bảng
    data/mapping/doi_id/L10_C4_20261119.json). CLAUDE THEM 19/11/2026 - co Lan duyet lai.
    """
    return L10_C4_B9_TH043_SA_A_01(socau, dang)


# ---------------------------------------------------------------------
# TH043_MC_B / SA_B: điểm chia đều đoạn thẳng (có hình) - tìm k
# ---------------------------------------------------------------------
def _b9_hinh_chia(ten):
    """Đoạn thẳng với các điểm chia đều, chỉ ghi tên điểm."""
    s = "\\begin{tikzpicture}[thick,scale=0.9]\n\\draw (0,0) -- (%s,0);\n" % _toa(1.3 * (len(ten) - 1))
    for i, t in enumerate(ten):
        s += "\\fill[black] (%s,0) circle[radius=1.4pt] node[below]{\\footnotesize $%s$};\n" % (_toa(1.3 * i), t)
    return s + "\\end{tikzpicture}"


def L10_C4_B9_TH043_MC_B_01(socau, dang=1):
    r"""Trắc nghiệm (dang = 1) / trả lời ngắn (dang = 2, gọi từ SA_B) - đoạn $AB$ chia thành $n$ đoạn bằng nhau
    ($n = 3..6$) bởi các điểm cho trên hình; tìm $k$ để $\vec{XY} = k\vec{ZT}$ (đếm số đoạn nhỏ, xét cùng / ngược
    hướng). Trả lời ngắn chỉ lấy $k$ viết được trong 4 kí tự.

    CLAUDE THEM 19/11/2026 - co Lan duyet lai.
    """
    cau = ""
    so = 0
    while so < socau:
        n = random.randint(3, 6)
        dau, cuoi, giua = random.choice([("A", "B", "MNPQR"), ("C", "D", "EFGHK"), ("M", "N", "PQRST")])
        ten = [dau] + list(giua[:n - 1]) + [cuoi]
        x, y = random.sample(range(n + 1), 2)
        z, t = random.sample(range(n + 1), 2)
        k = _Fr5(y - x, t - z)
        if (x, y) == (z, t) or k == 1 or _b9_so(k, dang) is None:
            continue
        so += 1
        X, Y, Z, T = ten[x], ten[y], ten[z], ten[t]
        bang = " = ".join("%s%s" % (ten[i], ten[i + 1]) for i in range(n))
        diem = ", ".join("$%s$" % c for c in ten[1:-1])
        debai = (r"On segment $%s%s$ take the points %s such that $%s$ (as in the figure). Find the real number $k$ such that "
                 r"$%s = k%s$." % (dau, cuoi, diem, bang, _vt(X, Y), _vt(Z, T)))
        huong = "same direction" if k > 0 else "opposite direction"
        dd = lambda c: "d" if c == 1 else "%dd" % c
        giai = (r"Let $d$ be the length of each small segment ($%s = d$). Then $%s%s = %s$ and $%s%s = %s$."
                % (bang, X, Y, dd(abs(y - x)), Z, T, dd(abs(t - z))) + r"\\ " +
                r"Vectors $%s$ and $%s$ have the %s, so $%s = %s%s$, that is $k = %s$."
                % (_vt(X, Y), _vt(Z, T), huong, _vt(X, Y), _he5(k), _vt(Z, T), _b9_so(k, dang)))
        cau += MC_SA_answer_const(debai, _b9_so(k, dang), _b9_nhieu_k(k, dang, (5, 6, 7, 7)), giai, _b9_hinh_chia(ten), 0, dang)
    return cau


def L10_C4_B9_TH043_SA_B_01(socau, dang=2):
    r"""Trả lời ngắn - bản trả lời ngắn của TH043_MC_B (cùng Dang, gọi lại hàm MC với dang = 2).

    CLAUDE THEM 19/11/2026 - co Lan duyet lai.
    """
    return L10_C4_B9_TH043_MC_B_01(socau, dang)


# ---------------------------------------------------------------------
# TH044_MC_A (mới, bản trắc nghiệm của TH044_SA_A) - tính chất với k, l là số cụ thể
# ---------------------------------------------------------------------
def _b9_th044_kho():
    """Như kho của TH044_SA_A: k, l là số cụ thể; chân trị TÍNH bằng ba bộ vectơ ngẫu nhiên."""
    k, l = random.sample([2, 3, 4, 5, -2, -3], 2)
    while k + l == 0:
        k, l = random.sample([2, 3, 4, 5, -2, -3], 2)
    a, b = _b5_tu("a"), _b5_tu("b")
    n = _b5_nhan
    kl_tex = r"\left(%d %s %d\right)" % (k, "+" if l > 0 else "-", abs(l))
    cap = [(n(k, _b5_cong(a, b)), _b5_cong(n(k, a), n(k, b))), (n(k, _b5_tru(a, b)), _b5_cong(n(k, a), n(-k, b))),
           (n(k + l, a, kl_tex), _b5_cong(n(k, a), n(l, a))), (n(k, n(l, a)), n(k * l, a)),
           (n(-k, _b5_tru(a, b)), _b5_cong(n(-k, a), n(k, b))),
           (n(k, _b5_cong(a, b)), _b5_cong(n(k, a), b)), (n(k, _b5_tru(a, b)), _b5_cong(n(k, a), n(k, b))),
           (n(k, _b5_tru(a, b)), _b5_tru(n(k, a), b)), (n(k, n(l, a)), n(k + l, a)),
           (n(k + l, a, kl_tex), n(k * l, a)), (n(-k, _b5_tru(a, b)), _b5_tru(n(-k, a), n(k, b)))]
    envs = [{t: complex(random.uniform(-9, 9), random.uniform(-9, 9)) for t in "ab"} for _ in range(3)]
    ma_cap = [None, None, None, None, None, 1, 4, 1, 3, 2, 4]      # mã lỗi từng cặp khi cặp đó sai (02/12/2026)
    dung, sai = [], []
    for (x, y), mc in zip(cap, ma_cap):
        (dung if _b5_bang(x, y, envs) else sai).append((r"$%s = %s$" % (x.tex, y.tex), _b5_ly_tu(x, y, envs, "ab"), x.tex, mc))
    return dung, sai


def L10_C4_B9_TH044_MC_A_01(socau, dang=1):
    r"""Trắc nghiệm - bản trắc nghiệm của TH044_SA_A (cùng Dang): với hai số cụ thể $k$, $l$ và hai vectơ tuỳ ý, chọn
    đẳng thức đúng (phân phối với cộng vectơ, với cộng số, kết hợp); nhiễu bỏ sót hệ số, sai dấu, nhầm cộng số thành
    nhân số. Chân trị tính bằng ba bộ vectơ ngẫu nhiên.

    19/11/2026: ID TH044_MC_A cũ (dạng chữ k, l - nhận biết) đã đổi thành NB044_MC_A. CLAUDE THEM 19/11/2026 - co Lan
    duyet lai.
    """
    cau = ""
    for _ in range(socau):
        dung, sai = _b9_th044_kho()
        d, s3 = _b9_chon_mc(dung, sai)
        debai = (r"Given two arbitrary vectors $%s$, $%s$. Which of the following equalities is \textbf{true}?" % (_B9_A, _B9_B))
        giai = _b9_giai_mc(d, s3, ("true", "sai"))
        cau += MC_SA_answer_text(debai, d[0], [_lk(x[3] if len(x) > 3 else None, x[0]) for x in s3], giai, 0, 0, dang)
    return cau


# ---------------------------------------------------------------------
# TH044_MC_B / SA_B: rút gọn biểu thức về dạng m.a + n.b
# ---------------------------------------------------------------------
def _b9_viet_hang(ds):
    """Viết tổng c1.v1 + c2.v2 + ... theo thứ tự, giữ nguyên từng hạng tử (dùng trong lời giải khai triển)."""
    ra = ""
    for i, (c, vt) in enumerate(ds):
        if c == 0:
            continue
        hs = "" if abs(c) == 1 else str(abs(c))
        if not ra:
            ra = ("-" if c < 0 else "") + hs + vt
        else:
            ra += (" - " if c < 0 else " + ") + hs + vt
    return ra or _B9_0


def _b9_th044b_de():
    while True:
        p = random.choice([2, 3, 4, -2, -3])
        r = random.choice([2, 3, 4, -2, -3, -4])
        x1, y1, x2, y2 = [random.choice([1, 2, 3, -1, -2, -3]) for _ in range(4)]
        m, n = p * x1 + r * x2, p * y1 + r * y2
        if m and n and abs(m) <= 20 and abs(n) <= 20:
            break
    a, b = _B9_A, _B9_B
    u = r"%d\left(%s\right) %s %d\left(%s\right)" % (p, _bt_ij(x1, y1, a, b), "+" if r > 0 else "-", abs(r),
                                                     _bt_ij(x2, y2, a, b))
    hang = _b9_viet_hang([(p * x1, a), (p * y1, b), (r * x2, a), (r * y2, b)])
    giai = r"$\overrightarrow{u} = %s = %s$." % (hang, _bt_ij(m, n, a, b))
    return (p, r, x1, y1, x2, y2, m, n), u, giai


def L10_C4_B9_TH044_MC_B_01(socau, dang=1):
    r"""Trắc nghiệm - rút gọn $\vec u = p(x_1\vec a + y_1\vec b) + r(x_2\vec a + y_2\vec b)$ về dạng $m\vec a + n\vec
    b$; nhiễu: quên nhân hệ số vào số hạng thứ hai trong ngoặc, sai dấu khi nhân số âm, đổi chỗ hệ số.

    CLAUDE THEM 19/11/2026 - co Lan duyet lai.
    """
    a, b = _B9_A, _B9_B
    cau = ""
    for _ in range(socau):
        (p, r, x1, y1, x2, y2, m, n), u, giai = _b9_th044b_de()
        dung = _bt_ij(m, n, a, b)
        ung = [(p * x1 + r * x2, y1 + r * y2, 5), (p * x1 - r * x2, p * y1 - r * y2, 6), (n, m, 7), (m, -n, 6),
               (-m, n, 6), (p * x1 + x2, p * y1 + y2, 5)]
        nhieu, ma_nh = [], {}
        for c in ung:
            s = _bt_ij(c[0], c[1], a, b)
            if (c[0], c[1]) != (m, n) and s not in nhieu:
                nhieu.append(s)
                ma_nh[s] = c[2]
        debai = (r"Given two vectors $%s$, $%s$ and the vector $\overrightarrow{u} = %s$. Which of the following statements is \textbf{true}?"
                 % (a, b, u))
        cau += MC_SA_answer_text(debai, r"$\overrightarrow{u} = %s$" % dung,
                                 [_lk(ma_nh[s], r"$\overrightarrow{u} = %s$" % s) for s in nhieu], giai, 0, 0, dang)
    return cau


def L10_C4_B9_TH044_SA_B_01(socau, dang=2):
    r"""Trả lời ngắn - bản trả lời ngắn của TH044_MC_B (cùng Dang): $\vec a$, $\vec b$ không cùng phương (để $m$, $n$
    xác định duy nhất); rút gọn $\vec u = m\vec a + n\vec b$ rồi tính $m + n$, $m - n$ hoặc $mn$.

    CLAUDE THEM 19/11/2026 - co Lan duyet lai.
    """
    a, b = _B9_A, _B9_B
    cau = ""
    so = 0
    while so < socau:
        (p, r, x1, y1, x2, y2, m, n), u, giai = _b9_th044b_de()
        hoi, dap = random.choice([("m + n", m + n), ("m - n", m - n), ("mn", m * n)])
        if len(str(dap)) > 4:
            continue
        so += 1
        debai = (r"Given two non-collinear vectors $%s$, $%s$ and the vector $\overrightarrow{u} = %s$. Suppose $\overrightarrow{u} = m%s + n%s$ where $m$, $n$ are real numbers. Find $%s$."
                 r""
                 % (a, b, u, a, b, hoi))
        giai2 = giai + r"\\ Hence $m = %d$, $n = %d$, so $%s = %d$." % (m, n, hoi, dap)
        nhieu = [str(x) for x in (dap + 1, dap - 1, _ml(80, -dap), m - n if hoi != "m - n" else m + n, dap + 2)]
        cau += MC_SA_answer_const(debai, str(dap), nhieu, giai2, 0, 0, dang)
    return cau


# ---------------------------------------------------------------------
# TH045_MC_B / SA_B: a, b không cùng phương - vectơ cùng phương với u = p.a + q.b
# ---------------------------------------------------------------------
def L10_C4_B9_TH045_MC_B_01(socau, dang=1):
    r"""Trắc nghiệm - $\vec a$, $\vec b$ không cùng phương, $\vec u = p\vec a + q\vec b$; chọn vectơ cùng phương với
    $\vec u$ (đáp án $t\vec u$); nhiễu không cùng phương: đổi dấu một hệ số, đổi chỗ hệ số, chỉ nhân một hệ số.

    CLAUDE THEM 19/11/2026 - co Lan duyet lai.
    """
    a, b = _B9_A, _B9_B
    cau = ""
    for _ in range(socau):
        while True:
            p, q = random.choice([1, 2, 3, -1, -2, -3, 4]), random.choice([1, 2, 3, -1, -2, -3, -4])
            if abs(p) != abs(q):
                break
        t = random.choice([2, 3, -2, -3, -1])
        dung = (t * p, t * q)
        ung = [(t * p, -t * q, 5), (t * q, t * p, 6), (t * p, q, 7), (p, t * q, 7), (-t * p, t * q, 5),
               (t * p + t, t * q, 7)]
        nhieu, ma_nh = [], {}
        for c in ung:
            if c[0] * q - c[1] * p != 0 and _bt_ij(c[0], c[1], a, b) not in nhieu:
                nhieu.append(_bt_ij(c[0], c[1], a, b))
                ma_nh[nhieu[-1]] = c[2]
        u = _bt_ij(p, q, a, b)
        debai = (r"Given two non-collinear vectors $%s$, $%s$ and $\overrightarrow{u} = %s$. Which of the following vectors is collinear with the vector $\overrightarrow{u}$?"
                 r"" % (a, b, u))
        giai = (r"$%s = %d\left(%s\right) = %d\overrightarrow{u}$, so this vector is collinear with $\overrightarrow{u}$."
                % (_bt_ij(*dung, a, b), t, u, t) + r"\\ " +
                r"For the other vectors, the two coefficients of $%s$ and $%s$ are not in the ratio $%d$ to $%d$; since $%s$, $%s$ are not collinear, they cannot be written as $t\overrightarrow{u}$, that is, they are not collinear with "
                r""
                r"$\overrightarrow{u}$." % (a, b, p, q, a, b))
        cau += MC_SA_answer_text(debai, "$%s$" % _bt_ij(*dung, a, b), [_lk(ma_nh[s], "$%s$" % s) for s in nhieu], giai, 0, 0, dang)
    return cau


def L10_C4_B9_TH045_SA_B_01(socau, dang=2):
    r"""Trả lời ngắn - bản trả lời ngắn của TH045_MC_B (cùng Dang): $\vec a$, $\vec b$ không cùng phương; tìm $m$ để
    $\vec u = p\vec a + q\vec b$ và $\vec v$ (một hệ số là $m$, hệ số kia cho sẵn) cùng phương.

    CLAUDE THEM 19/11/2026 - co Lan duyet lai.
    """
    a, b = _B9_A, _B9_B
    cau = ""
    for _ in range(socau):
        while True:
            p, q = random.choice([1, 2, 3, -1, -2, -3, 4]), random.choice([1, 2, 3, -1, -2, -3, -4])
            if abs(p) != abs(q):
                break
        t = random.choice([2, 3, -2, -3, 4, -4])
        u = _bt_ij(p, q, a, b)
        if random.random() < 0.5:
            dap, biet = t * p, t * q
            v = r"m%s %s %s" % (a, "+" if biet > 0 else "-", _bt_ij(abs(biet), 0, b, a))
            so_sanh = r"comparing the coefficients of $%s$: $%d = %d t$, so $t = %d$" % (b, biet, q, t)
            ket = r"$m = %d\cdot\left(%d\right) = %d$" % (t, p, dap)
        else:
            dap, biet = t * q, t * p
            v = r"%s + m%s" % (_bt_ij(biet, 0, a, b), b)
            so_sanh = r"comparing the coefficients of $%s$: $%d = %d t$, so $t = %d$" % (a, biet, p, t)
            ket = r"$m = %d\cdot\left(%d\right) = %d$" % (t, q, dap)
        debai = (r"Given two non-collinear vectors $%s$, $%s$. Find the real number $m$ such that the vectors $\overrightarrow{u} = %s$ and $\overrightarrow{v} = %s$ are collinear."
                 r"" % (a, b, u, v))
        giai = (r"Since $%s$, $%s$ are not collinear, $\overrightarrow{u} \ne %s$; $\overrightarrow{v}$ is collinear with $\overrightarrow{u}$ if and only if there is a number $t$ such that $\overrightarrow{v} = t\overrightarrow{u} = "
                r""
                r"t\left(%s\right)$." % (a, b, _B9_0, u) + r"\\ " +
                r"Since $%s$, $%s$ are not collinear, the corresponding coefficients are equal; %s, which gives %s." % (a, b, so_sanh, ket))
        nhieu = [str(x) for x in (_ml(80, -dap), dap + 1, dap - 1, t, _ml(80, -t), 2 * dap)]
        cau += MC_SA_answer_const(debai, str(dap), nhieu, giai, 0, 0, dang)
    return cau


# ---------------------------------------------------------------------
# TH046_MC_B / SA_B: ba điểm thẳng hàng từ đẳng thức vectơ (không dùng toạ độ)
# ---------------------------------------------------------------------
def L10_C4_B9_TH046_MC_B_01(socau, dang=1):
    r"""Trắc nghiệm (dang = 1) / trả lời ngắn (dang = 2, gọi từ SA_B) - ba điểm thẳng hàng, KHÔNG dùng toạ độ:
    kiểu 1: $\vec{AB} = p\vec a + q\vec b$, $\vec{AC} = tp\vec a + tq\vec b$ ($\vec a$, $\vec b$ không cùng phương);
    kiểu 2: ba điểm phân biệt thoả $x\vec{AB} + y\vec{AC} = \vec 0$. Tìm $k$ để $\vec{AC} = k\vec{AB}$ (hoặc
    $\vec{AB} = k\vec{AC}$), suy ra ba điểm thẳng hàng.

    19/11/2026: TH046_MC_A / SA_A cũ (dùng toạ độ - kiến thức Bài 10) đã chuyển thành L10_C4_B10_TH052_MC_B / SA_B.
    CLAUDE THEM 19/11/2026 - co Lan duyet lai.
    """
    a, b = _B9_A, _B9_B
    cau = ""
    so = 0
    while so < socau:
        A, B, C = random.choice([("A", "B", "C"), ("M", "N", "P"), ("D", "E", "F")])
        AB, AC = _vt(A, B), _vt(A, C)
        if random.random() < 0.5:
            p, q = random.choice([1, 2, 3, -1, -2, 4]), random.choice([1, 2, 3, -1, -2, -3])
            t = random.choice([2, 3, -2, -3, 4, _Fr5(1, 2), _Fr5(-1, 2), _Fr5(3, 2)])
            if (t * p).denominator != 1 or (t * q).denominator != 1:
                continue
            nguoc = random.random() < 0.4          # hỏi AB = k.AC thay vì AC = k.AB
            k = _Fr5(1, 1) / t if nguoc else t      # phân số chính xác (1 / t với t nguyên ra số thực, in thành phân số khổng lồ)
            X, Y = (AB, AC) if nguoc else (AC, AB)
            if _b9_so(k, dang) is None:
                continue
            debai = (r"Given two non-collinear vectors $%s$, $%s$ and three points $%s$, $%s$, $%s$ satisfying $%s = %s$, $%s = %s$. Find the real number $k$ such that $%s = k%s$."
                     r""
                     % (a, b, A, B, C, AB, _bt_ij(p, q, a, b), AC, _bt_ij(int(t * p), int(t * q), a, b), X, Y))
            giai = (r"We have $%s = %s = %s\left(%s\right) = %s%s$." % (AC, _bt_ij(int(t * p), int(t * q), a, b),
                                                                    _b9_ps(t), _bt_ij(p, q, a, b), _he5(t), AB))
            if nguoc:
                giai += r" Hence $%s = %s%s$." % (AB, _he5(k), AC)
        else:
            x = random.choice([1, 2, 3, 4, -2, -3])
            y = random.choice([1, 2, 3, 4, -1, -2, -3, -4, 6])
            if x + y == 0:
                continue
            nguoc = random.random() < 0.5          # hỏi AC = k.AB
            k = _Fr5(-x, y) if nguoc else _Fr5(-y, x)
            X, Y = (AC, AB) if nguoc else (AB, AC)
            if _b9_so(k, dang) is None:
                continue
            debai = (r"Given three distinct points $%s$, $%s$, $%s$ satisfying $%s = %s$. Find the real number $k$ such that $%s = k%s$."
                     % (A, B, C, _bt_ij(x, y, AB, AC), _B9_0, X, Y))
            if nguoc:
                giai = r"From $%s = %s$ we get $%s%s = %s%s$, hence $%s = %s%s$." % (
                    _bt_ij(x, y, AB, AC), _B9_0, _he5(y), AC, _he5(-x), AB, AC, _he5(k), AB)
            else:
                giai = r"From $%s = %s$ we get $%s%s = %s%s$, hence $%s = %s%s$." % (
                    _bt_ij(x, y, AB, AC), _B9_0, _he5(x), AB, _he5(-y), AC, AB, _he5(k), AC)
        so += 1
        giai += (r"\\ So $k = %s$. Vectors $%s$, $%s$ are collinear and share the initial point $%s$, so the three points $%s$, $%s$, $%s$ are collinear."
                 r"" % (_b9_so(k, dang), AB, AC, A, A, B, C))
        cau += MC_SA_answer_const(debai, _b9_so(k, dang), _b9_nhieu_k(k, dang, (2, 1, 3, 3)), giai, 0, 0, dang)
    return cau


def L10_C4_B9_TH046_SA_B_01(socau, dang=2):
    r"""Trả lời ngắn - bản trả lời ngắn của TH046_MC_B (cùng Dang, gọi lại hàm MC với dang = 2).

    CLAUDE THEM 19/11/2026 - co Lan duyet lai.
    """
    return L10_C4_B9_TH046_MC_B_01(socau, dang)


# ---------------------------------------------------------------------
# TH047_MC_B / SA_B, TH048_MC_B / SA_B: tìm số k trong hệ thức vectơ (trung điểm, trọng tâm)
# ---------------------------------------------------------------------
def _b9_giai_thang_hang(X, Y, k, nen):
    """Lời giải cho X = k.Y khi X, Y là hai vectơ cùng nằm trên một đường thẳng: hướng + tỉ số độ dài."""
    huong = "same direction" if k > 0 else "opposite direction"
    tl = (r"\left|%s\right| = \left|%s\right|" % (X, Y) if abs(k) == 1 else
          r"\left|%s\right| = %s\left|%s\right|" % (X, _b9_ps(abs(k)), Y))
    return nen + r"\\ " + r"Vectors $%s$ and $%s$ have the %s and satisfy $%s$, so $%s = %s%s$." % (X, Y, huong, tl, X, _he5(k), Y)


def L10_C4_B9_TH047_MC_B_01(socau, dang=1):
    r"""Trắc nghiệm (dang = 1) / trả lời ngắn (dang = 2, gọi từ SA_B) - $I$ là trung điểm của $AB$ ($M$ bất kì, chỉ
    nêu khi dùng); tìm $k$ trong $\vec{AB} = k\vec{AI}$, $\vec{IA} = k\vec{AB}$, $\vec{MA} + \vec{MB} = k\vec{MI}$...
    $k$ TÍNH bằng toạ độ ngẫu nhiên.

    CLAUDE THEM 19/11/2026 - co Lan duyet lai.
    """
    cau = ""
    for _ in range(socau):
        A, B, I, M = random.choice([("A", "B", "I", "M"), ("M", "N", "I", "O"), ("P", "Q", "K", "M"), ("E", "F", "I", "O"),
                                    ("C", "D", "O", "M"), ("H", "K", "J", "N"), ("X", "Y", "I", "M")])
        v = _b5_vt
        tong = _b5_cong(v(M, A), v(M, B))
        kho = [(v(A, B), v(A, I)), (v(A, B), v(I, A)), (v(A, I), v(A, B)), (v(I, A), v(A, B)), (v(I, B), v(A, B)),
               (v(B, A), v(B, I)), (v(B, A), v(I, B)), (v(I, A), v(I, B)), (v(B, I), v(B, A)), (v(I, B), v(B, A)),
               (tong, v(M, I)), (tong, v(I, M))]
        X, Y = random.choice(kho)

        def rb(E):
            E[I] = (E[A] + E[B]) / 2
        k = _b9_ti_so(X, Y, _b5_env_diem([A, B, M], rb))
        co_M = M in X.tex + Y.tex
        debai = (r"Given $%s$ is the midpoint of segment $%s%s$%s. Find the real number $k$ such that $%s = k%s$."
                 % (I, A, B, r" and $%s$ an arbitrary point" % M if co_M else "", X.tex, Y.tex))
        if co_M:
            giai = (r"Since $%s$ is the midpoint of $%s%s$, for every point $%s$: $%s = 2%s = -2%s$."
                    % (I, A, B, M, X.tex, _vt(M, I), _vt(I, M)) + r"\\ So $%s = %s%s$." % (X.tex, _he5(k), Y.tex))
        else:
            giai = _b9_giai_thang_hang(X.tex, Y.tex, k, r"Since $%s$ is the midpoint of $%s%s$, $%s%s = %s%s = "
                                       r"\dfrac{1}{2}%s%s$." % (I, A, B, A, I, I, B, A, B))
        giai += r"\\ So $k = %s$." % _b9_so(k, dang)
        cau += MC_SA_answer_const(debai, _b9_so(k, dang), _b9_nhieu_k(k, dang, (6, 6, 6, 6)), giai, 0, 0, dang)
    return cau


def L10_C4_B9_TH047_SA_B_01(socau, dang=2):
    r"""Trả lời ngắn - bản trả lời ngắn của TH047_MC_B (cùng Dang, gọi lại hàm MC với dang = 2).

    CLAUDE THEM 19/11/2026 - co Lan duyet lai.
    """
    return L10_C4_B9_TH047_MC_B_01(socau, dang)


def L10_C4_B9_TH048_MC_B_01(socau, dang=1):
    r"""Trắc nghiệm (dang = 1) / trả lời ngắn (dang = 2, gọi từ SA_B) - $G$ là trọng tâm tam giác $ABC$, $I$ là trung
    điểm $BC$, $M$ bất kì (chỉ nêu điểm có dùng); tìm $k$ trong $\vec{GA} = k\vec{GI}$, $\vec{AI} = k\vec{GI}$,
    $\vec{MA} + \vec{MB} + \vec{MC} = k\vec{MG}$, $\vec{GB} + \vec{GC} = k\vec{AG}$... $k$ TÍNH bằng toạ độ; trả
    lời ngắn bỏ $k$ không viết được trong 4 kí tự (vd $\frac{2}{3}$).

    CLAUDE THEM 19/11/2026 - co Lan duyet lai.
    """
    cau = ""
    so = 0
    while so < socau:
        A, B, C, G, I, M = random.choice([("A", "B", "C", "G", "I", "M"), ("M", "N", "P", "G", "I", "O"),
                                          ("D", "E", "F", "G", "K", "M")])
        v = _b5_vt
        tm = _b5_cong(v(M, A), v(M, B), v(M, C))
        gbc = _b5_cong(v(G, B), v(G, C))
        abc = _b5_cong(v(A, B), v(A, C))
        kho = [(v(A, G), v(A, I)), (v(G, I), v(A, I)), (v(A, I), v(A, G)), (v(G, A), v(G, I)), (v(A, G), v(G, I)),
               (v(A, I), v(G, I)), (v(A, I), v(I, G)), (v(G, I), v(G, A)), (v(I, G), v(I, A)),
               (tm, v(M, G)), (tm, v(G, M)), (gbc, v(G, I)), (gbc, v(A, G)), (gbc, v(G, A)), (abc, v(A, G)),
               (abc, v(A, I))]
        X, Y = random.choice(kho)

        def rb(E):
            E[I] = (E[B] + E[C]) / 2
            E[G] = (E[A] + E[B] + E[C]) / 3
        k = _b9_ti_so(X, Y, _b5_env_diem([A, B, C, M], rb))
        if k is None or _b9_so(k, dang) is None:
            continue
        so += 1
        co_M = M in X.tex + Y.tex
        co_I = _b9_co_diem([X.tex, Y.tex], I)
        debai = (r"Given triangle $%s%s%s$ with centroid $%s$%s%s. Find the real number $k$ such that $%s = k%s$."
                 % (A, B, C, G, r", $%s$ the midpoint of side $%s%s$" % (I, B, C) if co_I else "",
                    r" and $%s$ an arbitrary point" % M if co_M else "", X.tex, Y.tex))
        trung_tuyen = (r"The centroid $%s$ lies on the median $%s%s$, between $%s$ and $%s$, with $%s%s = \dfrac{2}{3}%s%s$, "
                       r"$%s%s = \dfrac{1}{3}%s%s$." % (G, A, I, A, I, A, G, A, I, G, I, A, I))
        if X is tm:
            giai = (r"For every point $%s$: $%s = 3%s = -3%s$ (centroid property)." % (M, tm.tex, _vt(M, G), _vt(G, M)))
        elif X is gbc:
            giai = (r"$%s$ is the midpoint of $%s%s$, so $%s = 2%s$; also $%s = 2%s$ (since $%s%s = 2%s%s$, $%s$ lies between $%s$, $%s$)."
                    r"" % (I, B, C, gbc.tex, _vt(G, I), _vt(A, G), _vt(G, I), A, G, G, I, G, A, I))
        elif X is abc:
            giai = (r"$%s$ is the midpoint of $%s%s$, so $%s = 2%s$; also $%s = \dfrac{3}{2}%s$, so $%s = 3%s$."
                    % (I, B, C, abc.tex, _vt(A, I), _vt(A, I), _vt(A, G), abc.tex, _vt(A, G)))
        else:
            giai = _b9_giai_thang_hang(X.tex, Y.tex, k, trung_tuyen)
        if X.loai != "don":
            giai += r"\\ Therefore $%s = %s%s$." % (X.tex, _he5(k), Y.tex)
        giai += r"\\ So $k = %s$." % _b9_so(k, dang)
        cau += MC_SA_answer_const(debai, _b9_so(k, dang), _b9_nhieu_k(k, dang, (5, 6, 6, 6)), giai, 0, 0, dang)
    return cau


def L10_C4_B9_TH048_SA_B_01(socau, dang=2):
    r"""Trả lời ngắn - bản trả lời ngắn của TH048_MC_B (cùng Dang, gọi lại hàm MC với dang = 2).

    CLAUDE THEM 19/11/2026 - co Lan duyet lai.
    """
    return L10_C4_B9_TH048_MC_B_01(socau, dang)


# =====================================================================
# BỔ SUNG 22/11/2026 - CHƯƠNG 4: các dạng MC/SA còn thiếu so với ngân hàng đề cố định (NganHangDe_CoDinh, cột
# co_trong_mapping = false). Cô Lan: "Claude làm cho tôi, xong chương 4". Bản AI khác viết (nhap/giao_viec/ra) sai toán
# nhiều nên KHÔNG dùng, viết lại toàn bộ. Đáp số / chân trị đều do Python TÍNH (kiểm lại bằng assert trong hàm).
# CLAUDE THEM 22/11/2026 - co Lan duyet lai.
# =====================================================================

def _c4m_bo_sung(dap, nhieu):
    """Bổ sung nhiễu số (dap là số nguyên / thập phân dấu phẩy, có thể kèm đuôi \\text{ J}, \\text{ D}) cho đủ ba."""
    ra = [x for x in nhieu if x != dap]
    ra = list(dict.fromkeys(ra))
    if len(ra) >= 3:
        return ra
    duoi = ""
    for d in (r"\text{ J}", r"\text{ D}"):
        if dap.endswith(d):
            duoi, goc = d, dap[:-len(d)]
            break
    else:
        goc = dap
    try:
        x = _Fr5(goc.replace(",", "."))
    except (ValueError, ZeroDivisionError):
        return ra
    tp = "," in goc
    for w in (x + 1, x - 1, x + 2, 2 * x, x + 3, x - 2, x + 10):
        if w < 0 and x >= 0:
            continue
        t = (_xx4(float(w), 2) if tp else (str(int(w)) if w.denominator == 1 else _xx4(float(w), 2))) + duoi
        if t != dap and t not in ra:
            ra.append(t)
        if len(ra) >= 3:
            break
    return ra


def _c4m_ans(debai, dap, nhieu, giai, hinh, hinh2, dang):
    """MC_SA_answer_const kèm bổ sung nhiễu số khi thiếu."""
    return MC_SA_answer_const(debai, dap, _c4m_bo_sung(dap, list(nhieu)), giai, hinh, hinh2, dang)


def _c4m_hk(c):
    """c.k viết gọn: 1 -> k, -1 -> -k, 3 -> 3k."""
    return "k" if c == 1 else ("-k" if c == -1 else "%dk" % c)


def _c4m_can(s):
    """s = a^2 * b (b không còn thừa số chính phương) -> (a, b)."""
    a, b, k = 1, int(s), 2
    while k * k <= b:
        while b % (k * k) == 0:
            b //= k * k
            a *= k
        k += 1
    return a, b


def _c4m_tex_can(s, chu=""):
    r"""LaTeX của \sqrt{s} đã rút gọn, nhân với chữ chu (vd 'a'): 25 -> '5a', 8 -> '2a\sqrt{2}', 2 -> 'a\sqrt{2}'."""
    a, b = _c4m_can(s)
    if b == 1:
        return chu if (a == 1 and chu) else "%d%s" % (a, chu)
    return r"%s%s\sqrt{%d}" % ("" if a == 1 else str(a), chu, b)


def _c4m_tex_vt_so(x, y):
    """Toạ độ (x; y) gọn cho số nguyên / phân số."""
    return r"\left(%s;\ %s\right)" % (_b9_ps(x), _b9_ps(y))


def _c4m_khac(dung, ung, n=3):
    """Lọc ứng viên nhiễu: khác đáp án, không trùng nhau."""
    ra = []
    for u in ung:
        if u != dung and u not in ra:
            ra.append(u)
    return ra


# ---------------------------------------------------------------------
# NB038_E: đếm vectơ-không / số vectơ (kể cả vectơ-không) tạo từ các điểm cho trước
# ---------------------------------------------------------------------
def _c4m_nb038e(dang):
    hinh = random.choice([("triangles", "ABC"), ("quadrilaterals", "ABCD"), ("quadrilaterals", "MNPQ"), ("pentagon", "ABCDE"),
                          ("hexagon", "ABCDEF"), ("diem", None), ("diem", None)])
    if hinh[0] == "diem":
        n = random.randint(3, 9)
        mo, noi = r"Given $%d$ distinct points." % n, "the given points"
    else:
        n = len(hinh[1])
        mo, noi = r"Cho %s $%s$." % hinh, r"the vertices of the %s" % hinh[0]
    if random.random() < 0.55:
        dap = n
        hoi = r"zero vectors whose initial and terminal points are among %s" % noi
        giai = (r"The zero vector is a vector whose initial and terminal points coincide, so each point gives exactly one zero vector. There are $%d$ points, so there are $%d$ zero vectors."
                r"" % (n, n))
    else:
        dap = n * n
        hoi = r"vectors (including the zero vector) whose initial and terminal points are among %s" % noi
        giai = (r"For each initial point ($%d$ choices), the terminal point is one of the $%d$ points (if it coincides with the initial point we get the zero vector). The number of vectors is $%d\cdot %d = %d$."
                r"" % (n, n, n, n, dap))
    de = mo + (r" The number of %s is" % hoi if dang == 1 else r" How many %s are there?" % hoi)
    ma_ = {n * n: 7, n * (n - 1): 7, n: 7, n * (n - 1) // 2: 8}     # 07 nham pham vi vecto-khong; 08 dem khong phan biet huong
    nhieu = [_lk(ma_.get(x), str(x)) for x in _c4m_khac(dap, [n * n, n * (n - 1), n * (n - 1) // 2, n, 2 * n, n + 1]) if x > 0]
    return de, str(dap), nhieu, giai


def L10_C4_B7_NB038_MC_E_01(socau, dang=1):
    r"""Trắc nghiệm - đếm số vectơ-không (hoặc số vectơ kể cả vectơ-không) có điểm đầu, điểm cuối là các đỉnh của
    đa giác / $n$ điểm phân biệt cho trước. Theo câu cố định L10_C4_B7_NB038_MC_E_CD001.

    CLAUDE THEM 22/11/2026 - co Lan duyet lai.
    """
    cau = ""
    for _ in range(socau):
        de, dap, nhieu, giai = _c4m_nb038e(dang)
        cau += _c4m_ans(de, dap, nhieu, giai, 0, 0, dang)
    return cau


def L10_C4_B7_NB038_SA_E_01(socau, dang=2):
    r"""Trả lời ngắn - bản trả lời ngắn của NB038_MC_E (cùng Dang).

    CLAUDE THEM 22/11/2026 - co Lan duyet lai.
    """
    return L10_C4_B7_NB038_MC_E_01(socau, dang)


# ---------------------------------------------------------------------
# NB038_F: tứ giác có hai vectơ bằng nhau -> hình bình hành; khẳng định luôn đúng / nhận dạng hình
# ---------------------------------------------------------------------
def _c4m_nb038f_kho():
    A, B, C, D = random.choice([("A", "B", "C", "D"), ("M", "N", "P", "Q"), ("E", "F", "G", "H")])
    gt = random.choice([(A, B, D, C), (A, D, B, C), (B, A, C, D), (D, A, C, B)])   # XY = ZT, đều tương đương ABCD là hbh
    v = _b5_vt
    cap = [(v(A, B), v(D, C)), (v(A, D), v(B, C)), (v(B, A), v(C, D)), (v(D, A), v(C, B)),
           (v(A, C), _b5_cong(v(A, B), v(A, D))), (v(B, D), _b5_tru(v(A, D), v(A, B))),
           (_b5_cong(v(A, B), v(C, D)), _B5_0),
           (v(A, C), v(B, D)), (v(A, B), v(C, D)), (v(A, D), v(C, B)), (v(B, A), v(D, C)),
           (v(A, C), _b5_tru(v(A, B), v(A, D))), (_b5_cong(v(A, B), v(A, D)), v(B, D))]
    gtex = r"%s = %s" % (_vt(gt[0], gt[1]), _vt(gt[2], gt[3]))
    cap = [c for c in cap if r"%s = %s" % (c[0].tex, c[1].tex) != gtex]

    def rb(E):
        E[C] = E[B] + E[D] - E[A]
    envs = _b5_env_diem([A, B, D], rb)
    dung, sai = _c4s_phan_loai(cap, envs, [A, B, C, D])
    tg = A + B + C + D
    dung += [(r"Quadrilateral $%s$ is a parallelogram" % tg, r"$%s$ where $%s$, $%s$, $%s$, $%s$ are the four vertices of a quadrilateral" % (
        gtex, A, B, C, D), "hbh"),
             (r"Segments $%s%s$ and $%s%s$ intersect at the midpoint of each segment" % (A, C, B, D),
              r"$%s$ is a parallelogram, so its two diagonals bisect each other" % tg, "trung_diem"),
             (r"$%s%s = %s%s$" % (A, B, C, D), r"opposite sides of a parallelogram are equal", "do_dai_ab")]
    sai += [(r"Quadrilateral $%s$ is a rectangle" % tg, r"the hypothesis only says $%s$ is a parallelogram, which need not have a right angle"
             % tg, "hcn"),
            (r"Quadrilateral $%s$ is a rhombus" % tg, r"a parallelogram need not have four equal sides", "thoi"),
            (r"$%s%s = %s%s$" % (A, C, B, D), r"the two diagonals of a parallelogram are generally not equal", "do_dai_ac")]
    return (A, B, C, D), gtex, dung, sai


_C4M_HOI_LUON = (r"Among the following statements, how many are \textbf{always true}?",
                 r"Among the following statements, how many are \textbf{not always true}?",
                 "always true", "not always true", "always-true statement(s)", "not-always-true statement(s)")


def L10_C4_B7_NB038_MC_F_01(socau, dang=1):
    r"""Trắc nghiệm - tứ giác $ABCD$ có hai vectơ bằng nhau (như $\vec{AB} = \vec{DC}$): kiểu 1 chọn khẳng định luôn
    đúng (vectơ bằng nhau, đường chéo, cạnh; nhiễu: $\vec{AC} = \vec{BD}$, hình chữ nhật...) - chân trị vectơ TÍNH bằng
    toạ độ; kiểu 2 thêm điều kiện độ dài, nhận dạng hình (bình hành, thoi, chữ nhật, vuông). Theo câu cố định
    L10_C4_B7_NB038_MC_F_CD001-CD004.

    CLAUDE THEM 22/11/2026 - co Lan duyet lai.
    """
    cau = ""
    for _ in range(socau):
        (A, B, C, D), gtex, dung, sai = _c4m_nb038f_kho()
        tg = A + B + C + D
        if random.random() < 0.6:
            d, s3 = _b9_chon_mc(dung, sai)
            debai = r"Given quadrilateral $%s$ satisfying $%s$. Which of the following statements is \textbf{always true}?" % (tg, gtex)
            cau += MC_SA_answer_text(debai, d[0], [_lk(10 if x[2] in ("hcn", "thoi", "do_dai_ac") else None, x[0]) for x in s3], _b9_giai_mc(d, s3, ("always true", "not"
                                     "always true")), 0, 0, dang)
        else:
            them = random.choice([
                ("", "Parallelogram", "two equal vectors alone are enough to conclude it is a parallelogram"),
                (r" and $%s%s = %s%s$" % (A, B, A, D), "Rhombus", r"a parallelogram with two equal adjacent sides $%s%s = %s%s$ is a rhombus"
                 r"" % (A, B, A, D)),
                (r" and $%s%s = %s%s$" % (A, C, B, D), "Rectangle", r"a parallelogram with equal diagonals is a rectangle"
                 r""),
                (r", $%s%s = %s%s$ and $%s%s = %s%s$" % (A, B, A, D, A, C, B, D), "Square",
                 r"a parallelogram with both equal adjacent sides (a rhombus) and equal diagonals (a rectangle) is a square"
                 r"")])
            debai = r"Given quadrilateral $%s$ satisfying $%s$%s. What kind of quadrilateral is $%s$?" % (tg, gtex, them[0], tg)
            giai = (r"$%s$, so $%s$ is a parallelogram; %s. Hence $%s$ is a %s." % (gtex, tg, them[2], tg, them[1].lower()))
            nhieu = [x for x in ("Parallelogram", "Rhombus", "Rectangle", "Square", "Isosceles trapezoid")
                     if x != them[1]]
            rank = {"Parallelogram": 1, "Rhombus": 2, "Rectangle": 2, "Square": 3}
            # 11: chon hinh tong quat hon (bo sot dieu kien); 10: ket luan qua muc (gan tinh chat hinh dac biet)
            nhieu = [_lk((11 if rank[x] < rank[them[1]] else 10) if x in rank else None, x) for x in nhieu]
            cau += MC_SA_answer_text(debai, them[1], nhieu, giai, 0, 0, dang)
    return cau


def L10_C4_B7_NB038_SA_F_01(socau, dang=2):
    r"""Trả lời ngắn - bản trả lời ngắn của NB038_MC_F (cùng Dang): bốn khẳng định, đếm khẳng định luôn đúng (không
    phải luôn đúng).

    CLAUDE THEM 22/11/2026 - co Lan duyet lai.
    """
    cau = ""
    for _ in range(socau):
        (A, B, C, D), gtex, dung, sai = _c4m_nb038f_kho()
        mo = r"Given quadrilateral $%s$ satisfying $%s$." % (A + B + C + D, gtex)
        cau += _b9_dem(mo, dung, sai, dang, _C4M_HOI_LUON)
    return cau


# ---------------------------------------------------------------------
# NB041_C: vectơ đối trong hình (có hình) - chọn / đếm
# ---------------------------------------------------------------------
def _c4m_nb041c():
    for _ in range(60):
        H = _c4_chon_hinh("nb041_c")
        v = _c4_chon_vt(H, "doi", 1, 8)
        if v:
            break
    return H, v, _c4_loc(H, v, "doi")


def _c4m_do_dai(H, w):
    return math.hypot(*_c4_v(H, *w))


def L10_C4_B8_NB041_MC_C_01(socau, dang=1):
    r"""Trắc nghiệm - trong hình (kho hình xoay vòng, có hình vẽ) chọn vectơ đối của một vectơ cho trước; nhiễu: vectơ
    bằng nó, vectơ ngược hướng khác độ dài, vectơ cùng độ dài không cùng phương. Theo câu cố định
    L10_C4_B8_NB041_MC_C_CD001-CD002.

    CLAUDE THEM 22/11/2026 - co Lan duyet lai.
    """
    cau = ""
    for _ in range(socau):
        H, v, ds = _c4m_nb041c()
        nguoc = (v[1], v[0])
        khac = [w for w in ds if w != nguoc]
        dap = random.choice(khac) if khac and random.random() < 0.8 else nguoc
        vv, dv = _c4_v(H, *v), _c4m_do_dai(H, v)
        ung, ly = [], {}
        for w in _c4_tat_ca_vt(H):
            if w == v or w in ds:
                continue
            ww, dw = _c4_v(H, *w), _c4m_do_dai(H, w)
            if _c4_bang(ww, vv):
                ly[w] = (0, "equals the vector $%s$ (same direction, same length)" % _vt(*v))
            elif _c4_cp(ww, vv) and not _c4_ch(ww, vv):
                ly[w] = (1, "has the opposite direction but a different length from the vector $%s$" % _vt(*v))
            elif abs(dw - dv) < 1e-7:
                ly[w] = (2, "has the same length as but is not collinear with the vector $%s$" % _vt(*v))
            else:
                continue
            ung.append(w)
        random.shuffle(ung)
        ung.sort(key=lambda w: ly[w][0])
        chon, loai = [], set()
        for w in ung:                       # mỗi kiểu nhiễu một phương án trước, rồi mới lấy thêm
            if ly[w][0] not in loai:
                chon.append(w)
                loai.add(ly[w][0])
        for w in ung:
            if len(chon) >= 3:
                break
            if w not in chon:
                chon.append(w)
        if len(chon) < 3:
            them = [w for w in _c4_tat_ca_vt(H) if w != v and w not in ds and w not in chon]
            random.shuffle(them)
            for w in them[:3 - len(chon)]:
                ly[w] = (3, "is not collinear with the vector $%s$" % _vt(*v)) if not _c4_cp(_c4_v(H, *w), vv) else \
                    (3, "has the same direction as the vector $%s$" % _vt(*v))
                chon.append(w)
        chon = chon[:3]
        debai = H["mo"] + r" Which of the following vectors is the opposite vector of the vector $%s$?" % _vt(*v)
        giai = (r"The opposite vector of $%s$ has the opposite direction and the same length as $%s$. $%s$ satisfies this." % (
            _vt(*v), _vt(*v), _vt(*dap)) + r"\\ " +
                r"\\ ".join(r"$%s$ %s." % (_vt(*w), ly[w][1]) for w in chon))
        cau += MC_SA_answer_text(debai, "$%s$" % _vt(*dap), [_lk({0: 4, 2: 5}.get(ly[w][0]), "$%s$" % _vt(*w)) for w in chon],
                                 giai, _c4_tikz(H), 0, dang)
    return cau


def L10_C4_B8_NB041_SA_C_01(socau, dang=2):
    r"""Trả lời ngắn - bản trả lời ngắn của NB041_MC_C (cùng Dang): đếm số vectơ (điểm đầu, điểm cuối thuộc các điểm
    của hình) là vectơ đối của một vectơ cho trước; lời giải liệt kê.

    CLAUDE THEM 22/11/2026 - co Lan duyet lai.
    """
    cau = ""
    for _ in range(socau):
        H, v, ds = _c4m_nb041c()
        ten = ", ".join("$%s$" % t for t in H["P"])
        debai = H["mo"] + (r" How many vectors are opposite vectors of the vector $%s$ and have their initial and terminal points among the points %s?"
                           r"" % (_vt(*v), ten))
        giai = (r"The opposite vector of $%s$ has the opposite direction and the same length as $%s$: %s. There are $%d$ vectors." % (
            _vt(*v), _vt(*v), _c4_ds_vt(ds), len(ds)))
        cau += _c4m_ans(debai, str(len(ds)), [str(x) for x in _c4_nhieu_so(len(ds), [2 * len(ds)])], giai,
                                  _c4_tikz(H), 0, dang)
    return cau


# ---------------------------------------------------------------------
# TH043_D: độ dài vectơ h.u + k.v với u vuông góc v (hình vuông, hình chữ nhật, tam giác vuông)
# ---------------------------------------------------------------------
def _c4m_th043d(dang):
    A, B, C, D = random.choice([("A", "B", "C", "D"), ("M", "N", "P", "Q")])
    if dang == 1 and random.random() < 0.5:     # hình vuông cạnh a - đáp số theo a
        while True:
            h, k = random.choice([1, 2, 3, 4, -1, -2, -3]), random.choice([1, 2, 3, 4, -1, -2, -4])
            if (abs(h), abs(k)) != (1, 1) or random.random() < 0.3:
                break
        X, Y = _vt(A, B), _vt(A, D)
        de = r"Given square $%s$ with side $a$. The length of the vector $%s$ equals" % (A + B + C + D, _bt_ij(h, k, X, Y))
        s = h * h + k * k
        dap = _c4m_tex_can(s, "a")
        ung = [_ml(4, "%da" % (abs(h) + abs(k))), _ml(80, _c4m_tex_can(abs(h * h - k * k), "a") if h * h != k * k else "0"),
               _ml(5, "%da" % s), _ml(80, _c4m_tex_can(s + 2 * abs(h * k), "a")), _c4m_tex_can(2 * s, "a"), "a", r"a\sqrt{3}",
               "4a", "3a"]
        giai = (r"Since $%s \perp %s$, the vector $%s$ is a diagonal of the rectangle whose sides are the vectors $%s$ and $%s$, with lengths $%s$ and $%s$."
                r"" % (X, Y, _bt_ij(h, k, X, Y), _bt_ij(h, 0, X, Y), _bt_ij(0, k, X, Y),
                                              _c4m_tex_can(h * h, "a"), _c4m_tex_can(k * k, "a")) + r"\\ " +
                r"By the Pythagorean theorem: $\left|%s\right| = \sqrt{%d a^2 + %d a^2} = %s$." % (
                    _bt_ij(h, k, X, Y), h * h, k * k, dap))
        return de, dap, ung, giai
    p, q, r = random.choice(BO_BA_PYTAGO4[:5])
    if random.random() < 0.5:
        p, q = q, p
    h = random.choice([x for x in (1, 2, 3, 4) if p % x == 0])
    k = random.choice([x for x in (1, 2, 3, 4) if q % x == 0])
    m, n = p // h, q // k
    h *= random.choice([1, -1])
    k *= random.choice([1, -1])
    if random.random() < 0.5:
        X, Y = _vt(A, B), _vt(A, D)
        mo = r"Given rectangle $%s$ with $%s%s = %d$, $%s%s = %d$." % (A + B + C + D, A, B, m, A, D, n)
    else:
        X, Y = _vt(A, B), _vt(A, C)
        mo = r"Given triangle $%s%s%s$ right-angled at $%s$ with $%s%s = %d$, $%s%s = %d$." % (A, B, C, A, A, B, m, A, C, n)
    bt = _bt_ij(h, k, X, Y)
    de = mo + (r" The length of vector $%s$ equals" % bt if dang == 1 else r" Find the length of the vector $%s$." % bt)
    giai = (r"Since $%s \perp %s$, the vector $%s$ is a diagonal of the rectangle whose sides are the vectors $%s$, $%s$ with lengths $%d\cdot %d = %d$ and $%d\cdot %d = %d$."
            r"" % (X, Y, bt, _bt_ij(h, 0, X, Y), _bt_ij(0, k, X, Y),
                                                                abs(h), m, p, abs(k), n, q) + r"\\ " +
            r"By the Pythagorean theorem: $\left|%s\right| = \sqrt{%d^2 + %d^2} = %d$." % (bt, p, q, r))
    ung = [_ml(4, str(p + q)), _ml(4, str(abs(p - q))), _ml(81, _c4m_tex_can(m * m + n * n)), str(r + 1), str(2 * r)]
    return de, str(r), ung, giai


def L10_C4_B9_TH043_MC_D_01(socau, dang=1):
    r"""Trắc nghiệm - độ dài vectơ $h\vec u + k\vec v$ với $\vec u \perp \vec v$ trong hình vuông cạnh $a$, hình chữ
    nhật hoặc tam giác vuông (số cụ thể): dựng hình chữ nhật rồi dùng định lí Pythagore. Theo câu cố định
    L10_C4_B9_TH043_MC_B_CD001-CD003 (ngân hàng cố định gán chữ B; trên web chữ B đã là "điểm chia đều" nên dùng D).

    CLAUDE THEM 22/11/2026 - co Lan duyet lai.
    """
    cau = ""
    for _ in range(socau):
        de, dap, ung, giai = _c4m_th043d(dang)
        cau += _c4m_ans(de, dap, _c4m_khac(dap, ung), giai, 0, 0, dang)
    return cau


def L10_C4_B9_TH043_SA_D_01(socau, dang=2):
    r"""Trả lời ngắn - bản trả lời ngắn của TH043_MC_D (cùng Dang): hình chữ nhật / tam giác vuông số cụ thể, đáp số
    nguyên (bộ ba Pythagore).

    CLAUDE THEM 22/11/2026 - co Lan duyet lai.
    """
    return L10_C4_B9_TH043_MC_D_01(socau, dang)


# ---------------------------------------------------------------------
# TH043_C: xác định điểm M thoả đẳng thức vectơ có hệ số
# ---------------------------------------------------------------------
def _c4m_th043c():
    """(kiểu, tên điểm, x, y, t): kiểu 'doan': x.MA + y.MB = 0, AM = t.AB; kiểu 'tg': x.MA + x.MB + y.MC = 0,
    I trung điểm AB, IM = t.IC."""
    while True:
        kieu = random.choice(["doan", "doan", "tg"])
        x = random.choice([1, 2, 3, -1, -2, 4])
        y = random.choice([1, 2, 3, -1, -2, -3, 4])
        if kieu == "doan" and x + y != 0 and x != y:
            return kieu, x, y, _Fr5(y, x + y)
        if kieu == "tg" and 2 * x + y != 0:
            return kieu, x, y, _Fr5(y, 2 * x + y)


def _c4m_vi_tri(t, A, B, M):
    if 0 < t < 1:
        return r"$%s$ lies on segment $%s%s$" % (M, A, B)
    if t > 1:
        return r"$%s$ lies between $%s$ and $%s$" % (B, A, M)
    return r"$%s$ lies between $%s$ and $%s$" % (A, M, B)


def _c4m_th043c_giai(kieu, x, y, t, ten):
    if kieu == "doan":
        A, B, M = ten
        bt = _bt_ij(x, y, _vt(M, A), _vt(M, B))
        return (r"Substituting $%s = %s + %s$: $%s = %s \Leftrightarrow %s = %s$" % (
            _vt(M, B), _vt(M, A), _vt(A, B), bt, _B9_0, _bt_ij(x + y, y, _vt(M, A), _vt(A, B)), _B9_0) + r" $\Leftrightarrow %s = %s%s$." % (_vt(A, M), _he5(t), _vt(A, B)) + r"\\ " +
                r"So %s and $%s%s = %s%s%s$." % (_c4m_vi_tri(t, A, B, M), A, M, _b9_ps(abs(t)) if abs(t) != 1 else "",
                                                 A, B))
    A, B, C, M, I = ten
    bt = r"%s + %s" % (_bt_ij(x, x, _vt(M, A), _vt(M, B)), _bt_ij(y, 0, _vt(M, C), "")) if y > 0 else \
        r"%s - %s" % (_bt_ij(x, x, _vt(M, A), _vt(M, B)), _bt_ij(-y, 0, _vt(M, C), ""))
    return (r"$%s$ is the midpoint of $%s%s$, so $%s + %s = 2%s$. The equality becomes $%s = %s$." % (
        I, A, B, _vt(M, A), _vt(M, B), _vt(M, I), _bt_ij(2 * x, y, _vt(M, I), _vt(M, C)), _B9_0)
            + r"\\ Substituting $%s = %s + %s$: $%s = %s \Leftrightarrow %s = %s%s$." % (
                _vt(M, C), _vt(M, I), _vt(I, C), _bt_ij(2 * x + y, y, _vt(M, I), _vt(I, C)),
                _B9_0, _vt(I, M), _he5(t), _vt(I, C)) + r"\\ " +
            r"So %s and $%s%s = %s%s%s$." % (_c4m_vi_tri(t, I, C, M), I, M, _b9_ps(abs(t)) if abs(t) != 1 else "", I, C))


def L10_C4_B9_TH043_MC_C_01(socau, dang=1):
    r"""Trắc nghiệm - xác định điểm $M$ thoả $x\vec{MA} + y\vec{MB} = \vec 0$ (đáp án $\vec{AM} = t\vec{AB}$) hoặc,
    trong tam giác với $I$ là trung điểm $AB$, $x\vec{MA} + x\vec{MB} + y\vec{MC} = \vec 0$ (đáp án
    $\vec{IM} = t\vec{IC}$); nhiễu: đổi vai hai hệ số, đổi dấu, tỉ số $y/x$. Theo câu cố định L10_C4_B9_TH043_MC_C_CD001.

    CLAUDE THEM 22/11/2026 - co Lan duyet lai.
    """
    cau = ""
    for _ in range(socau):
        kieu, x, y, t = _c4m_th043c()
        if kieu == "doan":
            A, B, M = random.choice([("A", "B", "M"), ("M", "N", "I"), ("P", "Q", "K")])
            ten, goc, dich = (A, B, M), _vt(A, M), _vt(A, B)
            debai = (r"Given segment $%s%s$ and a point $%s$ satisfying $%s = %s$. Which of the following statements is \textbf{true}?"
                     % (A, B, M, _bt_ij(x, y, _vt(M, A), _vt(M, B)), _B9_0))
            ung = [_ml(83, _Fr5(x, x + y)), _ml(80, -t), _ml(83, _Fr5(y, x)), _ml(83, 1 - t)]
        else:
            A, B, C, M, I = "A", "B", "C", "M", "I"
            ten, goc, dich = (A, B, C, M, I), _vt(I, M), _vt(I, C)
            tong = _bt_ij(x, x, _vt(M, A), _vt(M, B))
            debai = (r"Given triangle $ABC$, $I$ the midpoint of side $AB$ and a point $M$ satisfying $%s %s %s = %s$. Which of the following statements is \textbf{true}?"
                     r"" % (tong, "+" if y > 0 else "-",
                                                                 _bt_ij(abs(y), 0, _vt(M, C), ""), _B9_0))
            ung = [_ml(83, _Fr5(2 * x, 2 * x + y)), _ml(80, -t), _ml(83, _Fr5(y, 2 * x)), _ml(83, _Fr5(y, x + y) if x + y else 2 * t)]
        lam = lambda s: gan_ma.noi(s, r"$%s = %s%s$" % (goc, _he5(s), dich))
        nhieu = [lam(s) for s in _c4m_khac(t, ung + [t + 1, 2 * t, _ml(83, 1 / t), t - 1]) if s != 0][:5]
        cau += MC_SA_answer_text(debai, lam(t), nhieu, _c4m_th043c_giai(kieu, x, y, t, ten), 0, 0, dang)
    return cau


def L10_C4_B9_TH043_SA_C_01(socau, dang=2):
    r"""Trả lời ngắn - bản trả lời ngắn của TH043_MC_C (cùng Dang): cho độ dài $AB$ (hoặc $IC$), tính $AM$ / $BM$
    (hoặc $IM$).

    CLAUDE THEM 22/11/2026 - co Lan duyet lai.
    """
    cau = ""
    so = 0
    while so < socau:
        kieu, x, y, t = _c4m_th043c()
        L = t.denominator * random.randint(1, 12 // t.denominator if t.denominator <= 12 else 1)
        if kieu == "doan":
            A, B, M = random.choice([("A", "B", "M"), ("M", "N", "I"), ("P", "Q", "K")])
            hoi_b = random.random() < 0.4
            dap = abs(t - 1) * L if hoi_b else abs(t) * L
            debai = (r"Given segment $%s%s = %d$ and a point $%s$ satisfying $%s = %s$. Find the length of segment $%s%s$." % (
                A, B, L, M, _bt_ij(x, y, _vt(M, A), _vt(M, B)), _B9_0, B if hoi_b else A, M))
            giai = _c4m_th043c_giai(kieu, x, y, t, (A, B, M))
            giai += (r"\\ Therefore $%s%s = %s$." % (A, M, _b9_so(abs(t) * L, 2)) if not hoi_b else
                     r"\\ We have $%s = %s - %s = %s%s$, so $%s%s = %s$." % (
                         _vt(B, M), _vt(A, M), _vt(A, B), _he5(t - 1), _vt(A, B), B, M, _b9_so(dap, 2)))
        else:
            dap = abs(t) * L
            debai = (r"Given triangle $ABC$, $I$ the midpoint of side $AB$, $IC = %d$ and a point $M$ satisfying $%s %s %s = %s$."
                     r"Find the length of segment $IM$." % (L, _bt_ij(x, x, _vt("M", "A"), _vt("M", "B")),
                                                       "+" if y > 0 else "-", _bt_ij(abs(y), 0, _vt("M", "C"), ""),
                                                       _B9_0))
            giai = _c4m_th043c_giai(kieu, x, y, t, ("A", "B", "C", "M", "I")) + r"\\ Therefore $IM = %s$." % _b9_so(dap, 2)
        s = _b9_so(dap, 2)
        if s is None or dap == 0:
            continue
        so += 1
        nhieu = [_b9_so(u, 2) for u in (dap + 1, abs(dap - 1), 2 * dap, _ml(83, L - dap if L != 2 * dap else L + dap), _ml(83, L))]
        cau += _c4m_ans(debai, s, [u for u in nhieu if u and u != s], giai, 0, 0, dang)
    return cau


# ---------------------------------------------------------------------
# TH046_B_02: tìm tham số m để ba điểm thẳng hàng (a, b không cùng phương, không toạ độ)
# ---------------------------------------------------------------------
def L10_C4_B9_TH046_MC_B_02(socau, dang=1):
    r"""Trắc nghiệm (dang = 1) / trả lời ngắn (dang = 2, gọi từ SA_B_02) - biến thể _02 của TH046_B (cùng dạng ba điểm
    thẳng hàng, không dùng toạ độ), HỎI NGƯỢC: $\vec{AB}$, $\vec{AC}$ biểu diễn theo $\vec a$, $\vec b$ không cùng phương,
    một hệ số là tham số $m$; tìm $m$ để $A$, $B$, $C$ thẳng hàng. Kiểu bậc nhất (hệ số tỉ lệ) hoặc kiểu $m$ ở cả hai
    vectơ ($m^2 = qr$, hỏi giá trị dương). Theo câu cố định L10_C4_B9_TH046_MC_A_CD001, SA_A_CD001.

    CLAUDE THEM 22/11/2026 - co Lan duyet lai.
    """
    a, b = _B9_A, _B9_B
    cau = ""
    so = 0
    while so < socau:
        A, B, C = random.choice([("A", "B", "C"), ("M", "N", "P"), ("D", "E", "F")])
        AB, AC = _vt(A, B), _vt(A, C)
        if random.random() < 0.7:
            p, q = random.choice([1, 2, 3, -1, -2, 4]), random.choice([1, 2, 3, -1, -2, -3])
            t = random.choice([2, 3, -2, -3, 4, -1])
            o_b = random.random() < 0.5                 # tham số ở hệ số của b
            m = t * q if o_b else t * p
            ac = (r"%s + m%s" % (_bt_ij(t * p, 0, a, b), b)) if o_b else \
                (r"m%s %s %s" % (a, "+" if t * q > 0 else "-", _bt_ij(abs(t * q), 0, b, a)))
            debai = (r"Given two non-collinear vectors $%s$, $%s$ and three distinct points $%s$, $%s$, $%s$ satisfying $%s = %s$, $%s = %s$. Find $m$ such that the three points $%s$, $%s$, $%s$ are collinear."
                     r"" % (a, b, A, B, C, AB, _bt_ij(p, q, a, b),
                                                                                    AC, ac, A, B, C))
            biet = (a, t * p, p) if o_b else (b, t * q, q)
            giai = (r"$%s$, $%s$, $%s$ are collinear if and only if there is a number $k$ such that $%s = k%s = k\left(%s\right)$." % (
                A, B, C, AC, AB, _bt_ij(p, q, a, b)) + r"\\ " +
                    r"Since $%s$, $%s$ are not collinear, the corresponding coefficients are equal. Comparing the coefficients of $%s$: $%d = %s$, so $k = %d$."
                    r"" % (a, b, biet[0], biet[1], _c4m_hk(biet[2]), t) + r"\\ " +
                    r"Hence $m = %d\cdot\left(%d\right) = %d$." % (t, q if o_b else p, m))
            hoi_duong = False
        else:
            m = random.choice([2, 3, 4, 6])
            cap = [(x, m * m // x) for x in (1, 2, 3, 4, 6, 8, 9, 12) if (m * m) % x == 0 and x != m and m * m // x <= 18]
            q, r = random.choice(cap)
            ab, ac = r"m%s + %s" % (a, _bt_ij(q, 0, b, a)), r"%s + m%s" % (_bt_ij(r, 0, a, b), b)
            debai = (r"Given two non-collinear vectors $%s$, $%s$ and three distinct points $%s$, $%s$, $%s$ satisfying $%s = %s$, $%s = %s$. Find the positive value of $m$ such that the three points $%s$, $%s$, $%s$ are collinear."
                     r"" % (
                         a, b, A, B, C, AB, ab, AC, ac, A, B, C))
            giai = (r"$%s$, $%s$, $%s$ are collinear if and only if there is a number $k$ such that $%s = k%s$, that is $%s = k\left(%s\right)$."
                    % (A, B, C, AC, AB, ac, ab) + r"\\ " +
                    r"Since $%s$, $%s$ are not collinear, $%d = km$ and $m = %sk$. Hence $k = \dfrac{m}{%d}$ and $m^2 = %d$, $m = \pm %d$. The positive value is $m = %d$ (then $k = %s \ne 1$, so $%s$, $%s$ are distinct)."
                    r""
                    % (a, b, r, "" if q == 1 else q, q, q * r, m, m, _b9_ps(_Fr5(m, q)), B, C))
            hoi_duong = True
        s = _b9_so(m, dang)
        if s is None:
            continue
        so += 1
        nhieu = _b9_nhieu_k(m, dang) + ([_b9_so(m * m, dang)] if hoi_duong else [])
        cau += _c4m_ans(debai, s, nhieu, giai, 0, 0, dang)
    return cau


def L10_C4_B9_TH046_SA_B_02(socau, dang=2):
    r"""Trả lời ngắn - bản trả lời ngắn của TH046_MC_B_02 (cùng Dang, gọi lại hàm MC với dang = 2).

    CLAUDE THEM 22/11/2026 - co Lan duyet lai.
    """
    return L10_C4_B9_TH046_MC_B_02(socau, dang)


# ---------------------------------------------------------------------
# TH052_C: hai vectơ bằng nhau / cùng phương bằng toạ độ - tìm tham số
# ---------------------------------------------------------------------
def _c4m_bt_m(a, b):
    """Biểu thức a.m + b (a khác 0) viết gọn."""
    dau = "" if a == 1 else ("-" if a == -1 else str(a))
    return dau + "m" + ("" if b == 0 else (" + %d" % b if b > 0 else " - %d" % (-b)))


def _c4m_th052c(dang):
    """Trả (đề, đáp số chuỗi, nhiễu, lời giải)."""
    u, v = r"\overrightarrow{u}", r"\overrightarrow{v}"
    if random.random() < 0.6:                      # cùng phương
        while True:
            vx, vy = random.choice([1, 2, 3, -1, -2, 4]), random.choice([1, 2, 3, -1, -2, -3])
            k = random.choice([2, 3, -2, -3, -1])
            a1 = random.choice([1, 2, 3, -1, -2])
            m0 = random.choice([-4, -3, -2, -1, 1, 2, 3, 4, 5])
            b1 = k * vx - a1 * m0
            if b1 != 0 or random.random() < 0.3:
                break
        uy = k * vy
        ux_tex = _c4m_bt_m(a1, b1)
        if random.random() < 0.5:
            mo = r"In the coordinate plane $Oxy$, given two vectors $%s = \left(%s;\ %d\right)$ and $%s = \left(%d;\ %d\right)$." % (
                u, ux_tex, uy, v, vx, vy)
        else:
            mo = (r"In the coordinate plane $Oxy$, given two vectors $%s = \left(%s\right)\overrightarrow{i} %s$ and "
                  r"$%s = %s$." % (u, ux_tex, ("+ %d\\overrightarrow{j}" % uy) if uy > 0 else ("- %d\\overrightarrow{j}" % -uy)
                                    if uy != -1 else "- \\overrightarrow{j}", v, _bt_ij(vx, vy)))
            mo = mo.replace("+ 1\\overrightarrow{j}", "+ \\overrightarrow{j}")
        de = mo + r" Find $m$ such that the vectors $%s$ and $%s$ are collinear." % (u, v)
        giai = (r"$%s = \left(%d;\ %d\right) \ne %s$, so $%s$ is collinear with $%s$ if and only if there is a number $k$ such that $%s = k%s$, that is $%s = %s$ and $%d = %s$."
                r"" % (v, vx, vy, _B9_0, u, v, u, v, ux_tex, _c4m_hk(vx), uy, _c4m_hk(vy))
                + r"\\ " + r"From $%d = %s$ we get $k = %d$; substituting: $%s = %d$, so $m = %d$." % (
                    uy, _c4m_hk(vy), k, ux_tex, k * vx, m0))
        dap = m0
        ung = [_ml(80, -m0), m0 + 1, m0 - 1, _ml(80, _Fr5(-vx * k - b1, a1)), _Fr5(vx * vy - b1, a1) if True else 0]
    else:                                          # bằng nhau, hai tham số
        a1, a2 = random.choice([1, 2, -1, 3]), random.choice([1, 2, -1, -2])
        m0, n0 = random.choice([-3, -2, -1, 1, 2, 3, 4]), random.choice([-3, -2, -1, 1, 2, 3, 4])
        b1, b2 = random.randint(-5, 5), random.randint(-5, 5)
        vx, vy = a1 * m0 + b1, a2 * n0 + b2
        nt = _c4m_bt_m(a2, b2).replace("m", "n")
        de = (r"In the coordinate plane $Oxy$, given two vectors $%s = \left(%s;\ %s\right)$ and $%s = \left(%d;\ %d\right)$. "
              % (u, _c4m_bt_m(a1, b1), nt, v, vx, vy))
        giai = (r"$%s = %s$ if and only if the corresponding coordinates are equal: $%s = %d$ and $%s = %d$, so $m = %d$, $n = %d$."
                % (u, v, _c4m_bt_m(a1, b1), vx, nt, vy, m0, n0))
        if dang == 1:
            de += r"Find $m$, $n$ such that $%s = %s$." % (u, v)
            lam = lambda x, y: r"$m = %s$, $n = %s$" % (_b9_ps(x), _b9_ps(y))
            ung = [_ml(3, (n0, m0)), _ml(80, (-m0, n0)), _ml(80, (m0, -n0)), _ml(80, (_Fr5(vx + b1, a1), n0)), _ml(80, (m0, _Fr5(vy + b2, a2))),
                   (m0 + 1, n0), (m0, n0 - 1), _ml(80, (-m0, -n0))]
            return de, lam(m0, n0), [lam(*w) for w in _c4m_khac((m0, n0), ung)], giai, True
        hoi, dap = random.choice([("m + n", m0 + n0), ("m - n", m0 - n0), ("mn", m0 * n0)])
        de += r"Given $%s = %s$, find $%s$." % (u, v, hoi)
        giai += r" So $%s = %d$." % (hoi, dap)
        ung = [dap + 1, dap - 1, _ml(80, -dap), m0 + n0 + 2]
    s = _b9_so(dap, dang)
    return de, s, [x for x in (_b9_so(w, dang) for w in _c4m_khac(_Fr5(dap), [_Fr5(w) for w in ung])) if x and x != s], \
        giai, False


def L10_C4_B10_TH052_MC_C_01(socau, dang=1):
    r"""Trắc nghiệm - toạ độ: tìm tham số để hai vectơ cùng phương ($\vec v \ne \vec 0$, $\vec u = k\vec v$, toạ độ hoặc
    dạng $x\vec i + y\vec j$) hoặc để hai vectơ bằng nhau (hai tham số $m$, $n$). Theo câu cố định
    L10_C4_B10_TH052_MC_C_CD001-CD005.

    CLAUDE THEM 22/11/2026 - co Lan duyet lai.
    """
    cau = ""
    for _ in range(socau):
        de, dap, nhieu, giai, chu = _c4m_th052c(dang)
        cau += (MC_SA_answer_text if chu else MC_SA_answer_const)(de, dap, nhieu, giai, 0, 0, dang)
    return cau


def L10_C4_B10_TH052_SA_C_01(socau, dang=2):
    r"""Trả lời ngắn - bản trả lời ngắn của TH052_MC_C (cùng Dang): tìm $m$ (cùng phương) hoặc tính $m + n$, $m - n$,
    $mn$ (bằng nhau).

    CLAUDE THEM 22/11/2026 - co Lan duyet lai.
    """
    cau = ""
    so = 0
    while so < socau:
        de, dap, nhieu, giai, chu = _c4m_th052c(dang)
        if dap is None or len(dap) > 4:
            continue
        so += 1
        cau += _c4m_ans(de, dap, nhieu, giai, 0, 0, dang)
    return cau


# ---------------------------------------------------------------------
# TH052_D: phân tích một vectơ theo hai vectơ (toạ độ)
# ---------------------------------------------------------------------
def _c4m_th052d():
    while True:
        a1, a2, b1, b2 = [random.choice([-3, -2, -1, 1, 2, 3, 0]) for _ in range(4)]
        if a1 * b2 - a2 * b1 != 0:
            break
    x0, y0 = random.choice([-3, -2, -1, 1, 2, 3, 4]), random.choice([-3, -2, -1, 1, 2, 3, 4])
    c1, c2 = x0 * a1 + y0 * b1, x0 * a2 + y0 * b2
    a, b, c = _B9_A, _B9_B, r"\overrightarrow{c}"
    mo = (r"In the coordinate plane $Oxy$, given the vectors $%s = \left(%d;\ %d\right)$, $%s = \left(%d;\ %d\right)$ and "
          r"$%s = \left(%d;\ %d\right)$." % (a, a1, a2, b, b1, b2, c, c1, c2))
    giai = (r"Suppose $%s = x%s + y%s$, that is $\left(%d;\ %d\right) = \left(%s;\ %s\right)$." % (
        c, a, b, c1, c2, _c4m_tt(a1, b1), _c4m_tt(a2, b2)) + r"\\ " +
            r"Solving the system $\begin{cases} %s = %d \\ %s = %d \end{cases}$ gives $x = %d$, $y = %d$." % (
                _c4m_tt(a1, b1), c1, _c4m_tt(a2, b2), c2, x0, y0))
    return (a1, a2, b1, b2, x0, y0), mo, giai


def _c4m_tt(p, q):
    """p.x + q.y viết gọn."""
    return _bt_ij(p, q, "x", "y").replace("\\overrightarrow{0}", "0")


def L10_C4_B10_TH052_MC_D_01(socau, dang=1):
    r"""Trắc nghiệm - phân tích $\vec c$ theo hai vectơ không cùng phương $\vec a$, $\vec b$ cho bằng toạ độ:
    $\vec c = x\vec a + y\vec b$ (giải hệ hai phương trình bậc nhất). Nhiễu: đổi chỗ, đổi dấu hệ số (đã kiểm không
    trùng $\vec c$). Theo câu cố định L10_C4_B10_TH052_MC_D_CD001.

    CLAUDE THEM 22/11/2026 - co Lan duyet lai.
    """
    a, b, c = _B9_A, _B9_B, r"\overrightarrow{c}"
    cau = ""
    for _ in range(socau):
        (a1, a2, b1, b2, x0, y0), mo, giai = _c4m_th052d()
        ung = [(y0, x0, 8), (-x0, y0, 9), (x0, -y0, 9), (x0 + 1, y0, 5), (x0, y0 - 1, 5), (-x0, -y0, 9)]
        nhieu = [loi(mc, "$%s = %s$" % (c, _bt_ij(x, y, a, b))) for x, y, mc in ung
                 if (x, y) != (x0, y0) and (x * a1 + y * b1, x * a2 + y * b2) != (x0 * a1 + y0 * b1, x0 * a2 + y0 * b2)]
        nhieu = list(dict.fromkeys(nhieu))
        cau += MC_SA_answer_text(mo + r" Which of the following statements is \textbf{true}?", "$%s = %s$" % (c, _bt_ij(x0, y0, a, b)),
                                 nhieu, giai, 0, 0, dang)
    return cau


def L10_C4_B10_TH052_SA_D_01(socau, dang=2):
    r"""Trả lời ngắn - bản trả lời ngắn của TH052_MC_D (cùng Dang): biết $\vec c = x\vec a + y\vec b$, tính $x + y$,
    $x - y$ hoặc $xy$.

    CLAUDE THEM 22/11/2026 - co Lan duyet lai.
    """
    a, b, c = _B9_A, _B9_B, r"\overrightarrow{c}"
    cau = ""
    for _ in range(socau):
        (a1, a2, b1, b2, x0, y0), mo, giai = _c4m_th052d()
        hoi, dap = random.choice([("x + y", x0 + y0), ("x - y", x0 - y0), ("xy", x0 * y0)])
        de = mo + r" Suppose $%s = x%s + y%s$ where $x$, $y$ are real numbers. Find $%s$." % (c, a, b, hoi)
        cau += _c4m_ans(de, str(dap), [str(w) for w in (dap + 1, dap - 1, -dap if dap else 2, y0 - x0 + 3)],
                                  giai + r" So $%s = %d$." % (hoi, dap), 0, 0, dang)
    return cau


# ---------------------------------------------------------------------
# TH053_B: góc giữa hai vectơ, hai vectơ vuông góc (toạ độ)
# ---------------------------------------------------------------------
def _c4m_th053b(dang):
    u, v = r"\overrightarrow{u}", r"\overrightarrow{v}"
    if random.random() < 0.55:                       # số đo góc
        while True:
            p, q = random.choice([1, 2, 3, -1, -2]), random.choice([1, 2, 3, -1, -2, 0])
            goc = random.choice([45, 135, 90, 180, 45, 135])
            lam = random.choice([1, 2, 3]) if goc in (90, 180) else random.choice([1, 2])
            vx, vy = {45: (p - q, p + q), 135: (-p - q, p - q), 90: (-q, p), 180: (-p, -q)}[goc]
            vx, vy = lam * vx, lam * vy
            if (vx, vy) != (0, 0):
                break
        tich = p * vx + q * vy
        n1, n2 = p * p + q * q, vx * vx + vy * vy
        assert abs(math.degrees(math.acos(tich / math.sqrt(n1 * n2))) - goc) < 1e-6
        de = (r"In the coordinate plane $Oxy$, given two vectors $%s = \left(%d;\ %d\right)$ and $%s = \left(%d;\ %d\right)$. "
              % (u, p, q, v, vx, vy) + (r"The angle between the vectors $%s$ and $%s$ equals" % (u, v) if dang == 1 else
                                         r"Find the measure of the angle between the vectors $%s$ and $%s$ (in degrees)." % (u, v)))
        cosin = {45: r"\dfrac{\sqrt{2}}{2}", 135: r"-\dfrac{\sqrt{2}}{2}", 90: "0", 180: "-1"}[goc]
        giai = (r"$%s\cdot %s = \left(%d\right)\cdot\left(%d\right) + \left(%d\right)\cdot\left(%d\right) = %d$; $\left|%s\right| = \sqrt{%d}$, "
                r"$\left|%s\right| = \sqrt{%d}$." % (u, v, p, vx, q, vy, tich, u, n1, v, n2) + r"\\ " +
                r"$\cos\left(%s, %s\right) = \dfrac{%d}{\sqrt{%d}\cdot\sqrt{%d}} = %s$, so the angle between the two vectors equals "
                r"$%d^{\circ}$." % (u, v, tich, n1, n2, cosin, goc))
        if dang == 1:
            ung = {45: [_ml(80, 135), _ml(89, 60), _ml(89, 30)], 135: [_ml(80, 45), _ml(89, 120), _ml(89, 150)], 90: [_ml(89, 0), _ml(89, 60), _ml(89, 120)], 180: [_ml(80, 0), _ml(89, 90), _ml(89, 135)]}[goc]
            return de, r"%d^{\circ}" % goc, [r"%d^{\circ}" % g for g in ung], giai
        return de, str(goc), [str(g) for g in dict.fromkeys((180 - goc, 60, 30, 120, 150, 0)) if g != goc], giai
    while True:                                     # vuông góc: tìm m
        a = random.choice([1, 2, 3, -1, -2])
        d = random.choice([1, 2, 3, -1, -2, -3])
        s = random.choice([-3, -2, -1, 1, 2, 3])
        m0, c = a * s, -s * d                       # a.c + m0.d = 0
        if c != 0:
            break
    if random.random() < 0.5:
        ut, tich_tex = r"\left(%d;\ m\right)" % a, r"%d\cdot\left(%d\right) + m\cdot\left(%d\right)" % (a, c, d)
        de = (r"In the coordinate plane $Oxy$, given two vectors $%s = %s$ and $%s = \left(%d;\ %d\right)$. Find $m$ such that "
              r"$%s \perp %s$." % (u, ut, v, c, d, u, v))
        pt = r"%s = 0" % _c4m_bt_m(d, a * c)
    else:
        de = (r"In the coordinate plane $Oxy$, given two vectors $%s = %s$ and $%s = m\overrightarrow{i} %s$. Find $m$ such that "
              r"$%s \perp %s$." % (v, _bt_ij(c, a), u, ("+ %d\\overrightarrow{j}" % d if d > 0 else "- %d\\overrightarrow{j}"
                                                          % -d).replace(" 1\\overrightarrow", " \\overrightarrow"), u, v))
        tich_tex = r"m\cdot\left(%d\right) + %d\cdot\left(%d\right)" % (c, d, a)
        m0, pt = _Fr5(-d * a, c), None
        if m0.denominator != 1:
            return _c4m_th053b(dang)
        m0 = int(m0)
        pt = r"%s = 0" % _c4m_bt_m(c, d * a)
    giai = (r"$%s \perp %s \Leftrightarrow %s\cdot %s = 0 \Leftrightarrow %s = 0 \Leftrightarrow %s \Leftrightarrow m = %d$."
            % (u, v, u, v, tich_tex, pt, m0))
    s_ = _b9_so(m0, dang)
    return de, s_, _b9_nhieu_k(m0, dang), giai


def L10_C4_B10_TH053_MC_B_01(socau, dang=1):
    r"""Trắc nghiệm - toạ độ: góc giữa hai vectơ ($45^\circ$, $90^\circ$, $135^\circ$, $180^\circ$ - dựng bằng phép quay
    nên số nguyên) hoặc tìm $m$ để hai vectơ vuông góc (tích vô hướng bằng 0). Theo câu cố định
    L10_C4_B10_TH053_MC_B_CD001-CD003.

    CLAUDE THEM 22/11/2026 - co Lan duyet lai.
    """
    cau = ""
    for _ in range(socau):
        de, dap, nhieu, giai = _c4m_th053b(dang)
        cau += _c4m_ans(de, dap, nhieu, giai, 0, 0, dang)
    return cau


def L10_C4_B10_TH053_SA_B_01(socau, dang=2):
    r"""Trả lời ngắn - bản trả lời ngắn của TH053_MC_B (cùng Dang, gọi lại hàm MC với dang = 2): số đo góc (độ) hoặc
    giá trị $m$.

    CLAUDE THEM 22/11/2026 - co Lan duyet lai.
    """
    return L10_C4_B10_TH053_MC_B_01(socau, dang)


# ---------------------------------------------------------------------
# VD054_C (NGOÀI YCCĐ): điểm M trên trục Ox làm MA + MB hoặc |MA + MB| nhỏ nhất
# ---------------------------------------------------------------------
def _c4m_vd054c():
    """Trả dict: kieu ('tong_do_dai' | 'do_dai_tong'), A, B, x (hoành độ M), gtnn (với kiểu 2), giai."""
    if random.random() < 0.6:
        while True:
            m = random.randint(-4, 4)
            u = random.choice([1, 2, 3, 4]) * random.choice([1, -1])
            v = random.choice([1, 2, 3, 4]) * random.choice([1, -1])
            lam = random.choice([1, 2, 3, _Fr5(1, 2)])
            if (lam * u).denominator == 1 and (lam * v).denominator == 1:
                break
        A = (m - u, v)
        Bp = (m + int(lam * u), -int(lam * v))                  # B' đối xứng của B (nếu cùng phía) - thẳng hàng A, M, B'
        cung_phia = random.random() < 0.6
        B = (Bp[0], -Bp[1]) if cung_phia else Bp
        # kiểm: M(m; 0) thuộc đoạn AB'
        assert (m - A[0]) * (Bp[1] - A[1]) - (0 - A[1]) * (Bp[0] - A[0]) == 0
        if cung_phia:
            giai = (r"$A$, $B$ have ordinates of the same sign, so they lie on the same side of the axis $Ox$. Let $B'%s$ be the reflection of $B$ across $Ox$; then $MB = MB'$ for every $M \in Ox$, so $MA + MB = MA + MB' \ge AB'$; equality holds when $M$ is the intersection of segment $AB'$ with $Ox$ ($A$, $B'$ lie on opposite sides of $Ox$)."
                    r""
                    r"" % _toado(*Bp))
            Q = Bp
        else:
            giai = (r"$A$, $B$ have ordinates of opposite signs, so they lie on opposite sides of the axis $Ox$. For every $M \in Ox$: $MA + MB \ge AB$; equality holds when $M$ is the intersection of segment $AB$ with $Ox$."
                    r"")
            Q = B
        giai += (r"\\ $M(x;\ 0)$ lies on the line through $A$ and $%s$ when $\overrightarrow{AM} = \left(x %s;\ %d\right)$ is collinear with $\overrightarrow{A%s} = %s$: $\left(x %s\right)\cdot\left(%d\right) = %d\cdot\left(%d\right)$, so $x = %d$."
                 r""
                 r"" % ("B'" if cung_phia else "B", ("- %d" % A[0]) if A[0] >= 0 else ("+ %d" % -A[0]),
                                       -A[1], "B'" if cung_phia else "B", _toado(Q[0] - A[0], Q[1] - A[1]),
                                       ("- %d" % A[0]) if A[0] >= 0 else ("+ %d" % -A[0]), Q[1] - A[1], -A[1],
                                       Q[0] - A[0], m))
        return dict(kieu="tong_do_dai", A=A, B=B, x=m, giai=giai, sai=[_ml(5, _Fr5(A[0] + B[0], 2)), _ml(5, A[0]), _ml(5, B[0])])
    while True:
        A = (random.randint(-5, 5), random.choice([1, 2, 3, 4, -1, -2, -3]))
        B = (A[0] + 2 * random.randint(-3, 3), random.choice([1, 2, 3, 4, 5, -1, -2]))
        if A[1] + B[1] != 0 and A != B:
            break
    xi, yi = _Fr5(A[0] + B[0], 2), _Fr5(A[1] + B[1], 2)
    giai = (r"Let $I$ be the midpoint of $AB$: $I%s$. For every $M$: $\overrightarrow{MA} + \overrightarrow{MB} = 2\overrightarrow{MI}$, so $\left|\overrightarrow{MA} + \overrightarrow{MB}\right| = 2MI$."
            r"" % _c4m_tex_vt_so(xi, yi)
            + r"\\ Since $M \in Ox$, $MI$ is smallest when $M$ is the projection of $I$ onto $Ox$, that is $M%s$; then $MI = %s$ and the minimum value is $2\cdot %s = %d$."
              r"" % (_c4m_tex_vt_so(xi, 0), _b9_ps(abs(yi)), _b9_ps(abs(yi)),
                                                          abs(A[1] + B[1])))
    return dict(kieu="do_dai_tong", A=A, B=B, x=int(xi), gtnn=abs(A[1] + B[1]), giai=giai,
                sai=[_ml(5, A[0]), _ml(5, B[0]), 0, xi + 1])


def L10_C4_B10_VD054_MC_C_01(socau, dang=1):
    r"""Trắc nghiệm - LUYỆN TẬP THÊM (ngoài YCCĐ): tìm $M$ trên trục $Ox$ để $MA + MB$ nhỏ nhất ($A$, $B$ cùng phía thì lấy
    đối xứng; tìm giao điểm bằng hai vectơ cùng phương) hoặc $\left|\vec{MA} + \vec{MB}\right|$ nhỏ nhất (trung điểm,
    hình chiếu). Theo câu cố định L10_C4_B10_VD054_MC_C_CD001-CD002.

    CLAUDE THEM 22/11/2026 - co Lan duyet lai.
    """
    cau = ""
    for _ in range(socau):
        d = _c4m_vd054c()
        bt = "MA + MB" if d["kieu"] == "tong_do_dai" else r"\left|\overrightarrow{MA} + \overrightarrow{MB}\right|"
        debai = (r"In the coordinate plane $Oxy$, given two points $A%s$, $B%s$. The point $M$ on the axis $Ox$ such that $%s$ is smallest has coordinates"
                 r"" % (_toado(*d["A"]), _toado(*d["B"]), bt))
        dap = r"\left(%s;\ 0\right)" % _b9_ps(d["x"])
        nhieu = [gan_ma.noi(w, r"\left(%s;\ 0\right)" % _b9_ps(w)) for w in _c4m_khac(_Fr5(d["x"]), [_Fr5(w) for w in d["sai"]] +
                 [_Fr5(d["x"] + 1), _Fr5(d["x"] - 1), _Fr5(-d["x"]) if d["x"] else _Fr5(2)])][:4]
        cau += _c4m_ans(debai, dap, nhieu, d["giai"], 0, 0, dang)
    return cau


def L10_C4_B10_VD054_SA_C_01(socau, dang=2):
    r"""Trả lời ngắn - bản trả lời ngắn của VD054_MC_C (cùng Dang): hoành độ của $M$ ($MA + MB$ nhỏ nhất) hoặc giá trị
    nhỏ nhất của $\left|\vec{MA} + \vec{MB}\right|$. LUYỆN TẬP THÊM.

    CLAUDE THEM 22/11/2026 - co Lan duyet lai.
    """
    cau = ""
    for _ in range(socau):
        d = _c4m_vd054c()
        if d["kieu"] == "tong_do_dai":
            de = (r"In the coordinate plane $Oxy$, given two points $A%s$, $B%s$. The point $M(x;\ 0)$ on the axis $Ox$ is such that $MA + MB$ is smallest. Find $x$."
                  r"" % (_toado(*d["A"]), _toado(*d["B"])))
            dap = d["x"]
        else:
            de = (r"In the coordinate plane $Oxy$, given two points $A%s$, $B%s$. The point $M$ varies on the axis $Ox$. Find the minimum value of $\left|\overrightarrow{MA} + \overrightarrow{MB}\right|$."
                  r"" % (_toado(*d["A"]), _toado(*d["B"])))
            dap = d["gtnn"]
        cau += _c4m_ans(de, str(dap), [str(w) for w in (dap + 1, dap - 1, -dap if dap else 3, 2 * dap + 1)],
                                  d["giai"], 0, 0, dang)
    return cau


# ---------------------------------------------------------------------
# VD054_SA_A: bản trả lời ngắn của VD054_MC_A (tam giác vuông xác định bằng toạ độ) - diện tích
# ---------------------------------------------------------------------
def L10_C4_B10_VD054_SA_A_01(socau, dang=2):
    r"""Trả lời ngắn - bản trả lời ngắn của VD054_MC_A (cùng Dang "Bài toán hình học phẳng giải bằng toạ độ"): ba điểm
    tạo tam giác vuông tại $A$ ($\vec{AB}\cdot\vec{AC} = 0$, có thể vuông cân); tính diện tích tam giác $ABC$.
    Theo câu cố định L10_C4_B10_VD054_SA_A_CD001-CD007 (các câu ấy đa dạng; ở đây giữ đúng dạng của MC_A).

    CLAUDE THEM 22/11/2026 - co Lan duyet lai.
    """
    cau = ""
    so = 0
    while so < socau:
        u, v = random.choice([1, 2, 3, 4, -1, -2, -3]), random.choice([1, 2, 3, 4, -1, -2])
        k = random.choice([1, 2, 3, -1, -2])
        if (abs(k) * (u * u + v * v)) % 2:
            continue
        xa, ya = random.randint(-4, 4), random.randint(-4, 4)
        B, C = (xa + u, ya + v), (xa - k * v, ya + k * u)
        S = abs(k) * (u * u + v * v) // 2
        if len(str(S)) > 4:
            continue
        so += 1
        de = (r"In the coordinate plane $Oxy$, given three points $A%s$, $B%s$, $C%s$. Find the area of triangle $ABC$."
              % (_toado(xa, ya), _toado(*B), _toado(*C)))
        giai = (r"$\overrightarrow{AB} = %s$, $\overrightarrow{AC} = %s$; $\overrightarrow{AB}\cdot\overrightarrow{AC} = "
                r"\left(%d\right)\cdot\left(%d\right) + \left(%d\right)\cdot\left(%d\right) = 0$, so triangle $ABC$ is right-angled at $A$." % (
                    _toado(u, v), _toado(-k * v, k * u), u, -k * v, v, k * u) + r"\\ " +
                r"$AB = \sqrt{%d}$, $AC = \sqrt{%d}$, so $S_{ABC} = \dfrac{1}{2}AB\cdot AC = \dfrac{1}{2}\sqrt{%d}\cdot"
                r"\sqrt{%d} = %d$." % (u * u + v * v, k * k * (u * u + v * v), u * u + v * v, k * k * (u * u + v * v), S))
        cau += _c4m_ans(de, str(S), [str(w) for w in (2 * S, S + 1, abs(k) * (u * u + v * v) * 2, S - 1)],
                                  giai, 0, 0, dang)
    return cau


# ---------------------------------------------------------------------
# VD060_E: công của lực A = F.d = |F|.|d|.cos(F, d)
# ---------------------------------------------------------------------
_C4M_BOI_CANH_CONG = [
    "A person pulls a crate along a horizontal floor with a rope",
    "A mine cart is pulled along a straight track with a cable",
    "A student pulls a wheeled suitcase across a station platform by its handle",
    "A buffalo pulls a plow across a field",
    "A tugboat pulls a barge along a straight stretch of river with a cable",
    "A person pulls a sled across flat snow with a rope",
]


def _c4m_vd060e(dang):
    canh = random.choice(_C4M_BOI_CANH_CONG)
    kieu = random.choice(["cong", "cong", "quang_duong", "hai_luc"])
    if kieu == "cong":
        g = random.choice([30, 45, 60, 0])
        F = random.choice(range(20, 160, 10))
        d = random.choice([x for x in range(5, 80, 5) if F * x <= 9999])
        coef = F * d
        exact = {0: (coef, str(coef)), 60: (coef / 2, str(coef // 2) if coef % 2 == 0 else r"\dfrac{%d}{2}" % coef),
                 45: (coef * math.sqrt(2) / 2, r"%s\sqrt{2}" % _b9_ps(_Fr5(coef, 2))),
                 30: (coef * math.sqrt(3) / 2, r"%s\sqrt{3}" % _b9_ps(_Fr5(coef, 2)))}[g]
        goc_tex = (r"in the same direction as the displacement" if g == 0 else
                   r"making an angle of $%d^{\circ}$ with the displacement" % g)
        de = (canh + r". Assume the pulling force $\overrightarrow{F}$ has magnitude $%d$ N, %s, and the object moves $%d$ m. Calculate the work done by the force $\overrightarrow{F}$"
              r"" % (F, goc_tex, d))
        cosg = {0: "1", 60: r"\dfrac{1}{2}", 45: r"\dfrac{\sqrt{2}}{2}", 30: r"\dfrac{\sqrt{3}}{2}"}[g]
        giai = (r"Work of the force: $A = \overrightarrow{F}\cdot\overrightarrow{d} = \left|\overrightarrow{F}\right|\cdot"
                r"\left|\overrightarrow{d}\right|\cdot\cos\left(\overrightarrow{F}, \overrightarrow{d}\right) = %d\cdot %d"
                r"\cdot %s = %s$ (J)" % (F, d, cosg, exact[1]))
        if dang == 1:
            de += r"."
            sai = [_ml(6, str(coef)), _ml(89, exact[1].replace(r"\sqrt{2}", r"\sqrt{3}") if g == 45 else
                   (exact[1].replace(r"\sqrt{3}", "") if g == 30 else r"%s\sqrt{3}" % _b9_ps(_Fr5(coef, 2)))),
                   _ml(89, _b9_ps(_Fr5(coef, 2)) if g != 60 else r"%s\sqrt{3}" % _b9_ps(_Fr5(coef, 2))),
                   str(2 * coef)]
            return de, exact[1] + r"\text{ J}", [s + r"\text{ J}" for s in _c4m_khac(exact[1], sai)], giai + "."
        lt = "" if g in (0, 60) else r" (round the result to the nearest whole number)"
        de += r" (unit: J)%s." % lt
        val = round(exact[0])
        giai += (r" $\approx %d$ (J)." % val) if lt else "."
        return de, str(val), [str(w) for w in (coef, round(coef / 2), val + 10, round(coef * 0.87)) if w != val], giai
    if kieu == "quang_duong":
        F = random.choice(range(20, 160, 10))
        d = random.choice(range(5, 60, 5))
        A_ = F * d // 2
        de = (canh + r". Assume the pulling force $\overrightarrow{F}$ has magnitude $%d$ N, makes an angle of $60^{\circ}$ with the displacement, and does $%d$ J of work. How many meters did the object move"
              r"" % (F, A_))
        giai = (r"$A = \left|\overrightarrow{F}\right|\cdot d\cdot\cos 60^{\circ}$, so $%d = %d\cdot d\cdot\dfrac{1}{2}$, hence $d = \dfrac{2\cdot %d}{%d} = %d$ (m)."
                r"" % (A_, F, A_, F, d))
        de += "?" if dang != 1 else "?"
        return de, str(d), [str(w) for w in (d // 2 if d % 2 == 0 else d + 5, 2 * d, d + 10, A_ // F)], giai
    F1 = random.choice(range(10, 60, 10))
    F2 = random.choice(range(20, 100, 20))
    d = random.choice([x for x in range(10, 110, 10) if (F1 + F2 / 2) * x <= 9999])
    A_ = int((F1 + F2 // 2) * d)
    de = (r"Two people pull a mine cart along a straight horizontal track. Suppose the first person pulls with a force $\overrightarrow{F_1}$ of magnitude $%d$ N in the same direction as the displacement, and the second person pulls with a force $\overrightarrow{F_2}$ of magnitude $%d$ N making an angle of $60^{\circ}$ with the displacement. Find the total work done by the two forces when the cart moves $%d$ m%s"
          r""
          r""
          r"" % (F1, F2, d, " (unit: J)." if dang != 1 else "."))
    giai = (r"$A_1 = %d\cdot %d\cdot\cos 0^{\circ} = %d$ (J); $A_2 = %d\cdot %d\cdot\cos 60^{\circ} = %d$ (J)." % (
        F1, d, F1 * d, F2, d, F2 * d // 2) + r"\\ Total work $A = A_1 + A_2 = %d$ (J)." % A_)
    sai = [_ml(6, (F1 + F2) * d), _ml(7, F1 * d), F2 * d // 2 + F1 * d // 2, A_ + F2 * d // 2]
    if dang == 1:
        return de, str(A_) + r"\text{ J}", [str(w) + r"\text{ J}" for w in _c4m_khac(A_, sai)], giai
    return de, str(A_), [str(w) for w in _c4m_khac(A_, sai)], giai


def L10_C4_B11_VD060_MC_E_01(socau, dang=1):
    r"""Trắc nghiệm - công của lực $A = \vec F\cdot\vec d = |\vec F|\cdot|\vec d|\cdot\cos(\vec F, \vec d)$ trong bối cảnh
    thực tế (kéo thùng hàng, xe goòng, vali, cày, sà lan, xe trượt tuyết; mọi số liệu "giả sử"): tính công, tính quãng
    đường khi biết công, tổng công của hai lực. Theo câu cố định L10_C4_B11_VD060_MC_E_CD001, SA_E_CD001-CD003.

    CLAUDE THEM 22/11/2026 - co Lan duyet lai.
    """
    cau = ""
    for _ in range(socau):
        de, dap, nhieu, giai = _c4m_vd060e(dang)
        cau += _c4m_ans(de, dap, nhieu, giai, 0, 0, dang)
    return cau


def L10_C4_B11_VD060_SA_E_01(socau, dang=2):
    r"""Trả lời ngắn - bản trả lời ngắn của VD060_MC_E (cùng Dang, gọi lại hàm MC với dang = 2); công có căn thức thì
    làm tròn đến hàng đơn vị, mọi đáp số tối đa 4 chữ số.

    CLAUDE THEM 22/11/2026 - co Lan duyet lai.
    """
    return L10_C4_B11_VD060_MC_E_01(socau, dang)


# ---------------------------------------------------------------------
# VD060_F: tổng hợp vectơ phân cực của phân tử (mọi số liệu "giả sử")
# ---------------------------------------------------------------------
def L10_C4_B11_VD060_MC_F_01(socau, dang=1):
    r"""Trắc nghiệm (dang = 1) / trả lời ngắn (dang = 2, gọi từ SA_F) - phân tử dạng AB$_2$ hình chữ V: hai vectơ phân
    cực cùng độ lớn $\mu$, hợp nhau góc $\theta$ (giả sử); độ lớn vectơ tổng
    $|\vec\mu_1 + \vec\mu_2| = \sqrt{2\mu^2(1 + \cos\theta)}$ (bình phương vô hướng). Trắc nghiệm có thêm kiểu phân tử
    AB$_3$ phẳng (ba vectơ đôi một $120^\circ$, tổng bằng $\vec 0$). Không nêu tên phân tử thật để không khẳng định số
    liệu hoá học chưa kiểm chứng. Theo câu cố định L10_C4_B11_VD060_SA_F_CD001.

    CLAUDE THEM 22/11/2026 - co Lan duyet lai.
    """
    cau = ""
    for _ in range(socau):
        mu = _Fr5(random.choice([10, 12, 14, 15, 16, 18, 20, 24, 25, 30]), 10)
        mt = _xx4(float(mu), 2)
        if dang == 1 and random.random() < 0.2:
            de = (r"Suppose an AB$_3$-type molecule has a planar structure, with atom A at the center and the three A--B bonds making angles of $120^{\circ}$ with each other. The polarity of each bond is represented by the vectors $\vec{\mu}_1$, $\vec{\mu}_2$, $\vec{\mu}_3$ of equal magnitude $%s$ D, directed from A toward each B atom. The magnitude of the vector $\vec{\mu}_1 + \vec{\mu}_2 + \vec{\mu}_3$ equals"
                  r""
                  r""
                  r"" % mt)
            giai = (r"Three vectors of equal magnitude making angles of $120^{\circ}$ with each other: construct an equilateral triangle centered at A whose three vertices are the tips of the three vectors; then A is both the center and the centroid, so $\vec{\mu}_1 + \vec{\mu}_2 + \vec{\mu}_3 = \vec{0}$ (the molecule is nonpolar). The magnitude is $0$ D."
                    r""
                    r"")
            cau += _c4m_ans(de, r"0\text{ D}", [_ml(1, r"%s\text{ D}" % _xx4(float(3 * mu), 2)),
                                                          r"%s\text{ D}" % mt, r"%s\sqrt{3}\text{ D}" % mt], giai, 0, 0, dang)
            continue
        th = random.choice([60, 90, 120, 100, 110, 150] if dang != 1 else [60, 90, 120])
        val = math.sqrt(2 * float(mu) ** 2 * (1 + math.cos(math.radians(th))))
        de = (r"Suppose an AB$_2$-type molecule has a V shape, with the angle between the two A--B bonds equal to $%d^{\circ}$. The polarity of each bond is represented by the vectors $\vec{\mu}_1$, $\vec{\mu}_2$ of equal magnitude $%s$ D, directed from A toward each B atom; the polarity of the molecule is represented by $\vec{\mu} = \vec{\mu}_1 + \vec{\mu}_2$. "
              r""
              r""
              % (th, mt))
        giai = (r"$\left|\vec{\mu}\right|^2 = \left(\vec{\mu}_1 + \vec{\mu}_2\right)^2 = \mu_1^2 + \mu_2^2 + 2\vec{\mu}_1\cdot"
                r"\vec{\mu}_2 = 2\cdot %s^2\left(1 + \cos %d^{\circ}\right)$." % (mt, th))
        if dang == 1:
            de += r"The magnitude of $\vec{\mu}$ equals"
            dap = {60: r"%s\sqrt{3}" % mt, 90: r"%s\sqrt{2}" % mt, 120: mt}[th]
            giai += r" Hence $\left|\vec{\mu}\right| = %s$ (D)." % dap
            sai = [_ml(1, _xx4(float(2 * mu), 2)), _ml(89, r"%s\sqrt{2}" % mt), _ml(89, r"%s\sqrt{3}" % mt), mt,
                   _xx4(float(mu) / 2, 2)]
            cau += _c4m_ans(de, dap + r"\text{ D}", [s + r"\text{ D}" for s in _c4m_khac(dap, sai)], giai, 0, 0,
                                      dang)
            continue
        de += r"Find the magnitude of $\vec{\mu}$ in units of D (round the result to the nearest hundredth)."
        s = _xx4(val, 2)
        giai += r" Hence $\left|\vec{\mu}\right| \approx %s$ (D)." % s.replace(",", "{,}")
        cau += _c4m_ans(de, s, [_xx4(val + 0.1, 2), _xx4(2 * float(mu), 2), _xx4(float(mu), 2), _xx4(val / 2, 2)],
                                  giai, 0, 0, dang)
    return cau


def L10_C4_B11_VD060_SA_F_01(socau, dang=2):
    r"""Trả lời ngắn - bản trả lời ngắn của VD060_MC_F (cùng Dang, gọi lại hàm MC với dang = 2): góc liên kết bất kì,
    làm tròn đến hàng phần trăm.

    CLAUDE THEM 22/11/2026 - co Lan duyet lai.
    """
    return L10_C4_B11_VD060_MC_F_01(socau, dang)


# ---------------------------------------------------------------------
# VD061_B: đẳng thức vectơ mức vận dụng (trọng tâm G, trực tâm H, tâm ngoại tiếp O; hình chiếu trong tam giác đều)
# ---------------------------------------------------------------------
def _c4m_tam_ngoai_tiep(A, B, C):
    """Tâm đường tròn ngoại tiếp (số phức)."""
    ax, ay, bx, by, cx, cy = A.real, A.imag, B.real, B.imag, C.real, C.imag
    d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    ux = ((ax * ax + ay * ay) * (by - cy) + (bx * bx + by * by) * (cy - ay) + (cx * cx + cy * cy) * (ay - by)) / d
    uy = ((ax * ax + ay * ay) * (cx - bx) + (bx * bx + by * by) * (ax - cx) + (cx * cx + cy * cy) * (bx - ax)) / d
    return complex(ux, uy)


def _c4m_vd061b_kho():
    v, n = _b5_vt, _b5_nhan
    A, B, C, G, H, O, I = "A", "B", "C", "G", "H", "O", "I"
    oa = _b5_cong(v(O, A), v(O, B), v(O, C))
    ha = _b5_cong(v(H, A), v(H, B), v(H, C))
    cap = [(oa, v(O, H)), (v(G, H), n(-2, v(G, O))), (v(O, H), n(3, v(O, G))), (ha, n(2, v(H, O))),
           (v(A, H), n(2, v(O, I))), (_b5_cong(v(O, B), v(O, C)), n(2, v(O, I))),
           (oa, _B5_0), (v(G, H), n(2, v(G, O))), (v(O, H), n(2, v(O, G))), (ha, _B5_0), (ha, v(H, O)),
           (v(A, H), v(O, I)), (_b5_cong(v(O, B), v(O, C)), v(O, I))]

    def rb(E):
        E[O] = _c4m_tam_ngoai_tiep(E[A], E[B], E[C])
        E[G] = (E[A] + E[B] + E[C]) / 3
        E[H] = E[A] + E[B] + E[C] - 2 * E[O]
        E[I] = (E[B] + E[C]) / 2
    envs = []
    while len(envs) < 3:                      # tam giác không suy biến, không đều, không vuông
        E = _b5_env_diem([A, B, C], rb, 1)[0]
        a, b, c = abs(E[B] - E[C]), abs(E[C] - E[A]), abs(E[A] - E[B])
        if min(a, b, c) > 2 and max(abs(a - b), abs(b - c), abs(c - a)) > 0.5 and abs((E[B] - E[A]).real * (
                E[C] - E[A]).real + (E[B] - E[A]).imag * (E[C] - E[A]).imag) > 1:
            envs.append(E)
    dung, sai = _c4s_phan_loai(cap, envs, [A, B, C, G, H, O, I])
    return dung, sai


def L10_C4_B11_VD061_MC_B_01(socau, dang=1):
    r"""Trắc nghiệm - đẳng thức vectơ mức vận dụng. Kiểu 1: tam giác có trọng tâm $G$, trực tâm $H$, tâm đường tròn
    ngoại tiếp $O$ (hệ thức Euler $\vec{OA} + \vec{OB} + \vec{OC} = \vec{OH}$, $\vec{GH} = -2\vec{GO}$,
    $\vec{AH} = 2\vec{OI}$...), chân trị TÍNH bằng toạ độ; kiểu 2: tam giác đều tâm $O$, hình chiếu $D$, $E$, $F$ của
    điểm $M$ trong tam giác lên ba cạnh: $\vec{MD} + \vec{ME} + \vec{MF} = \dfrac{3}{2}\vec{MO}$. Theo câu cố định
    L10_C4_B11_VD061_MC_B_CD001-CD002.

    CLAUDE THEM 22/11/2026 - co Lan duyet lai.
    """
    cau = ""
    for _ in range(socau):
        if random.random() < 0.7:
            dung, sai = _c4m_vd061b_kho()
            d, s3 = _b9_chon_mc(dung, sai)
            co_I = any("I" in x[0] for x in [d] + s3)
            debai = (r"Given triangle $ABC$ (not equilateral, not right) with centroid $G$, orthocenter $H$ and circumcenter $O$%s. Which of the following statements is \textbf{true}?"
                     r"" % (r"; $I$ is the midpoint of side $BC$" if co_I else ""))
            giai = (r"Let $I$ be the midpoint of $BC$ and $A'$ the reflection of $A$ across $O$. In quadrilateral $BHCA'$, $BH \parallel A'C$ (both perpendicular to $AC$) and $CH \parallel A'B$, so it is a parallelogram and $I$ is the midpoint of $HA'$; hence $\overrightarrow{AH} = 2\overrightarrow{OI} = \overrightarrow{OB} + \overrightarrow{OC}$, so $\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} = \overrightarrow{OH}$. Since $\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} = 3\overrightarrow{OG}$, we get "
                    r""
                    r""
                    r""
                    r""
                    r"$\overrightarrow{OH} = 3\overrightarrow{OG}$.\\ " + _b9_giai_mc(d, s3))
            cau += MC_SA_answer_text(debai, d[0], [x[0] for x in s3], giai, 0, 0, dang)
            continue
        D, E_, F = random.choice([("D", "E", "F"), ("H", "K", "L"), ("P", "Q", "R")])
        # kiểm số: tam giác đều, M ngẫu nhiên trong tam giác
        A0, B0, C0 = complex(0, 0), complex(4, 0), complex(2, 2 * math.sqrt(3))
        M0 = (A0 + B0 + C0) / 3 + complex(random.uniform(-0.4, 0.4), random.uniform(-0.4, 0.4))
        O0 = (A0 + B0 + C0) / 3

        def chieu(P, X, Y):
            t = ((P - X).real * (Y - X).real + (P - X).imag * (Y - X).imag) / abs(Y - X) ** 2
            return X + t * (Y - X)
        tong = chieu(M0, B0, C0) + chieu(M0, C0, A0) + chieu(M0, A0, B0) - 3 * M0
        assert abs(tong - 1.5 * (O0 - M0)) < 1e-9
        he = [_Fr5(3, 2), _Fr5(1), _Fr5(1, 2), _Fr5(3), _Fr5(2, 3), _Fr5(2)]
        lam = lambda k: r"$\overrightarrow{M%s} + \overrightarrow{M%s} + \overrightarrow{M%s} = %s\overrightarrow{MO}$" % (
            D, E_, F, _he5(k))
        debai = (r"Given an equilateral triangle $ABC$ with center $O$ and an arbitrary point $M$ inside the triangle. Let $%s$, $%s$, $%s$ be the projections of $M$ onto the sides $BC$, $CA$, $AB$ respectively. Which of the following relations is \textbf{true}?"
                 r"" % (D, E_, F))
        giai = (r"Through $M$ draw lines parallel to the three sides, cutting the sides to form three small equilateral triangles with common vertex $M$, where $%s$, $%s$, $%s$ are the midpoints of their bases. For example on $BC$ there are $A_1$, $A_2$, so $\overrightarrow{M%s} = \dfrac{1}{2}\left(\overrightarrow{MA_1} + \overrightarrow{MA_2}\right)$; adding the three equalities and pairing the vectors by the parallelogram rule gives "
                r""
                r""
                r""
                r"$\overrightarrow{M%s} + \overrightarrow{M%s} + \overrightarrow{M%s} = \dfrac{1}{2}\left(\overrightarrow{MA} + "
                r"\overrightarrow{MB} + \overrightarrow{MC}\right) = \dfrac{1}{2}\cdot 3\overrightarrow{MO} = "
                r"\dfrac{3}{2}\overrightarrow{MO}$." % (D, E_, F, D, D, E_, F))
        cau += MC_SA_answer_text(debai, lam(he[0]), [lam(k) for k in random.sample(he[1:], 3)], giai, 0, 0, dang)
    return cau


def L10_C4_B11_VD061_SA_B_01(socau, dang=2):
    r"""Trả lời ngắn - bản trả lời ngắn của VD061_MC_B (cùng Dang): bốn đẳng thức về $G$, $H$, $O$ (kiểu 1), đếm số
    đẳng thức đúng (sai); câu dẫn chỉ nêu $I$ khi có dùng.

    CLAUDE THEM 22/11/2026 - co Lan duyet lai.
    """
    cau = ""
    for _ in range(socau):
        dung, sai = _c4m_vd061b_kho()
        mo = lambda cac: (r"Given triangle $ABC$ (not equilateral, not right) with centroid $G$, orthocenter $H$ and circumcenter $O$%s."
                          r"" % (r"; $I$ is the midpoint of side $BC$" if _b9_co_diem(cac, "I") else ""))
        giai_mo = (r"Let $I$ be the midpoint of $BC$. We have $\overrightarrow{AH} = 2\overrightarrow{OI} = \overrightarrow{OB} + \overrightarrow{OC}$ (quadrilateral $BHCA'$ is a parallelogram, $A'$ is the reflection of $A$ across $O$), so "
                   r""
                   r"$\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} = \overrightarrow{OH} = "
                   r"3\overrightarrow{OG}$.\\ ")
        cau += _b9_dem(mo, dung, sai, dang, giai_mo=giai_mo)
    return cau


# ---------------------------------------------------------------------
# VD061_C (NGOÀI YCCĐ): tập hợp điểm M thoả MA^2 + MB^2 = k hoặc MA.MB = k (vectơ) - đường tròn tâm I
# ---------------------------------------------------------------------
def _c4m_vd061c():
    while True:
        L = random.choice([2, 4, 6, 8, 10])
        R = random.randint(1, 7)
        kieu = random.choice(["tong_bp", "vo_huong"])
        k = 2 * R * R + L * L // 2 if kieu == "tong_bp" else R * R - L * L // 4
        if kieu == "tong_bp" or k != 0:
            break
    if kieu == "tong_bp":
        dk = r"MA^2 + MB^2 = %d" % k
        giai = (r"Let $I$ be the midpoint of $AB$ ($IA = IB = %d$, $\overrightarrow{IA} + \overrightarrow{IB} = "
                r"\overrightarrow{0}$). $MA^2 + MB^2 = \left(\overrightarrow{MI} + \overrightarrow{IA}\right)^2 + "
                r"\left(\overrightarrow{MI} + \overrightarrow{IB}\right)^2 = 2MI^2 + IA^2 + IB^2 + 2\overrightarrow{MI}\cdot"
                r"\left(\overrightarrow{IA} + \overrightarrow{IB}\right) = 2MI^2 + %d$." % (L // 2, L * L // 2) + r"\\ " +
                r"Hence $2MI^2 + %d = %d \Leftrightarrow MI^2 = %d \Leftrightarrow MI = %d$." % (L * L // 2, k, R * R, R))
    else:
        dk = r"\overrightarrow{MA}\cdot\overrightarrow{MB} = %d" % k
        giai = (r"Let $I$ be the midpoint of $AB$; then $\overrightarrow{IB} = -\overrightarrow{IA}$, $IA = %d$. "
                r"$\overrightarrow{MA}\cdot\overrightarrow{MB} = \left(\overrightarrow{MI} + \overrightarrow{IA}\right)\cdot"
                r"\left(\overrightarrow{MI} - \overrightarrow{IA}\right) = MI^2 - IA^2 = MI^2 - %d$." % (L // 2, L * L // 4)
                + r"\\ Hence $MI^2 - %d = %d \Leftrightarrow MI^2 = %d \Leftrightarrow MI = %d$." % (L * L // 4, k, R * R, R))
    giai += r" The locus of the point $M$ is the circle with center $I$ (the midpoint of $AB$) and radius $%d$." % R
    return L, R, k, kieu, dk, giai


def L10_C4_B11_VD061_MC_C_01(socau, dang=1):
    r"""Trắc nghiệm - LUYỆN TẬP THÊM (ngoài YCCĐ): đoạn $AB$ cho độ dài; tập hợp điểm $M$ thoả $MA^2 + MB^2 = k$ hoặc
    $\vec{MA}\cdot\vec{MB} = k$ là đường tròn tâm $I$ (trung điểm $AB$); nhiễu: sai bán kính ($R^2$, $\sqrt k$), sai tâm,
    đường trung trực. Theo câu cố định L10_C4_B11_VD061_MC_C_CD001-CD002.

    CLAUDE THEM 22/11/2026 - co Lan duyet lai.
    """
    cau = ""
    for _ in range(socau):
        L, R, k, kieu, dk, giai = _c4m_vd061c()
        lam = lambda tam, r: r"Circle with center %s and radius $%s$" % (tam, r)
        I_ = r"$I$ (the midpoint of $AB$)"
        dap = lam(I_, str(R))
        sai = [_ml(5, lam(I_, str(R * R)) if R > 1 else lam(I_, str(R + 1))),
               lam(I_, _c4m_tex_can(abs(k))) if abs(k) != R * R else lam(I_, str(2 * R)),
               _ml(4, lam("$A$", str(R))), _ml(4, r"The perpendicular bisector of segment $AB$"), lam(I_, _b9_ps(_Fr5(R, 2)))]
        debai = r"Given segment $AB = %d$. The set of points $M$ satisfying $%s$ is" % (L, dk)
        cau += MC_SA_answer_text(debai, dap, _c4m_khac(dap, sai), giai, 0, 0, dang)
    return cau


def L10_C4_B11_VD061_SA_C_01(socau, dang=2):
    r"""Trả lời ngắn - bản trả lời ngắn của VD061_MC_C (cùng Dang): tính bán kính đường tròn tập hợp điểm. LUYỆN TẬP
    THÊM.

    CLAUDE THEM 22/11/2026 - co Lan duyet lai.
    """
    cau = ""
    for _ in range(socau):
        L, R, k, kieu, dk, giai = _c4m_vd061c()
        de = (r"Given segment $AB = %d$. Suppose the set of points $M$ satisfying $%s$ is a circle. Find the radius of that circle."
              r"" % (L, dk))
        cau += _c4m_ans(de, str(R), [str(w) for w in (R * R, R + 1, 2 * R, L)], giai, 0, 0, dang)
    return cau


# ---------------------------------------------------------------------
# VD061_D (NGOÀI YCCĐ): M trên trục Ox - giá trị nhỏ nhất của MA^2 + MB^2 hoặc |x.MA + y.MB| (x khác y)
# ---------------------------------------------------------------------
def _c4m_vd061d():
    if random.random() < 0.5:
        while True:
            A = (random.randint(-5, 5), random.choice([1, 2, 3, 4, -1, -2, -3]))
            B = (A[0] + 2 * random.randint(-3, 3), random.choice([1, 2, 3, -1, -2, -3, 5]))
            if A != B and A[1] + B[1] != 0:
                break
        xi, yi = _Fr5(A[0] + B[0], 2), _Fr5(A[1] + B[1], 2)
        ab2 = (A[0] - B[0]) ** 2 + (A[1] - B[1]) ** 2
        gtnn = 2 * yi * yi + _Fr5(ab2, 2)
        bt = "MA^2 + MB^2"
        giai = (r"Let $I%s$ be the midpoint of $AB$. $MA^2 + MB^2 = \left(\overrightarrow{MI} + \overrightarrow{IA}\right)^2 + \left(\overrightarrow{MI} + \overrightarrow{IB}\right)^2 = 2MI^2 + \dfrac{AB^2}{2}$ (since $\overrightarrow{IA} + \overrightarrow{IB} = \overrightarrow{0}$), with $AB^2 = %d$."
                r""
                r"" % (
                    _c4m_tex_vt_so(xi, yi), ab2) + r"\\ " +
                r"Since $M \in Ox$, $MI \ge %s$ (the distance from $I$ to $Ox$), with equality when $M%s$. The minimum value is "
                r"$2\cdot\left(%s\right)^2 + \dfrac{%d}{2} = %s$." % (_b9_ps(abs(yi)), _c4m_tex_vt_so(xi, 0), _b9_ps(abs(yi)),
                                                                     ab2, _b9_ps(gtnn)))
        return A, B, bt, gtnn, xi, giai, [_Fr5(ab2, 2), ab2, gtnn + 1, 2 * yi * yi]
    while True:
        x, y = random.sample([1, 2, 3, -1, -2], 2)
        if x + y == 0:
            continue
        A = (random.randint(-4, 4), random.choice([1, 2, 3, -1, -2]))
        B = (random.randint(-4, 4), random.choice([1, 2, 3, 4, -1, -3]))
        xk = _Fr5(x * A[0] + y * B[0], x + y)
        tung = x * A[1] + y * B[1]
        if tung != 0 and A != B and xk.denominator == 1:
            break
    yk = _Fr5(tung, x + y)
    bt = r"\left|%s\right|" % _bt_ij(x, y, _vt("M", "A"), _vt("M", "B"))
    gtnn = abs(tung)
    giai = (r"Let $K$ be the point satisfying $%s = \overrightarrow{0}$: $K = %s$. Then $%s = %s$ for every $M$ (inserting the point $K$ into the two vectors)."
            r"" % (_bt_ij(x, y, _vt("K", "A"), _vt("K", "B")), _c4m_tex_vt_so(xk, yk),
                             _bt_ij(x, y, _vt("M", "A"), _vt("M", "B")), _bt_ij(x + y, 0, _vt("M", "K"), "")) + r"\\ " +
            r"So $%s = %d\cdot MK \ge %d\cdot %s = %d$ (the distance from $K$ to $Ox$ is $%s$), with equality when $M%s$." % (
                bt, abs(x + y), abs(x + y), _b9_ps(abs(yk)), gtnn, _b9_ps(abs(yk)), _c4m_tex_vt_so(xk, 0)))
    return A, B, bt, _Fr5(gtnn), xk, giai, [abs(x * A[1]) + abs(y * B[1]), _Fr5(gtnn, abs(x + y)), gtnn + 1,
                                            abs(A[1] + B[1])]


def L10_C4_B11_VD061_MC_D_01(socau, dang=1):
    r"""Trắc nghiệm (dang = 1) / trả lời ngắn (dang = 2, gọi từ SA_D) - LUYỆN TẬP THÊM (ngoài YCCĐ): $M$ thay đổi trên
    trục $Ox$; giá trị nhỏ nhất của $MA^2 + MB^2$ (trung điểm $I$, $2MI^2 + AB^2/2$) hoặc của
    $\left|x\vec{MA} + y\vec{MB}\right|$, $x \ne y$ (điểm tỉ cự $K$). Khác VD054_C (ở đó là $MA + MB$ và
    $\left|\vec{MA} + \vec{MB}\right|$). Theo câu cố định L10_C4_B11_VD061_SA_D_CD001-CD002.

    CLAUDE THEM 22/11/2026 - co Lan duyet lai.
    """
    cau = ""
    so = 0
    while so < socau:
        A, B, bt, gtnn, xm, giai, sai = _c4m_vd061d()
        s = _b9_so(gtnn, dang)
        if s is None:
            continue
        so += 1
        de = (r"In the coordinate plane $Oxy$, given two points $A%s$, $B%s$. The point $M$ varies on the axis $Ox$. The minimum value of $%s$ %s"
              r"" % (_toado(*A), _toado(*B), bt, "equal to" if dang == 1 else "is equal to what?"))
        nhieu = [x for x in (_b9_so(w, dang) for w in _c4m_khac(gtnn, [_Fr5(w) for w in sai])) if x and x != s]
        cau += _c4m_ans(de, s, nhieu, giai, 0, 0, dang)
    return cau


def L10_C4_B11_VD061_SA_D_01(socau, dang=2):
    r"""Trả lời ngắn - bản trả lời ngắn của VD061_MC_D (cùng Dang, gọi lại hàm MC với dang = 2). LUYỆN TẬP THÊM.

    CLAUDE THEM 22/11/2026 - co Lan duyet lai.
    """
    return L10_C4_B11_VD061_MC_D_01(socau, dang)


def _can_rut_gon4(n):
    r"""Viết $\sqrt{n}$ (n nguyên dương) ở dạng rút gọn: $k\sqrt{m}$, $\sqrt{m}$ hoặc số nguyên."""
    k, m = 1, n
    for f in range(int(math.isqrt(n)), 1, -1):
        if n % (f * f) == 0:
            k, m = f, n // (f * f)
            break
    if m == 1:
        return str(k)
    return (r"%d\sqrt{%d}" % (k, m)) if k > 1 else (r"\sqrt{%d}" % m)


def L10_C4_TH051_TH052_TL_A_01(socau, dong=1):
    r"""Tự luận hai ý: a) toạ độ và độ dài vectơ AB (TH051); b) điểm M thuộc trục hoành để A, B, M thẳng hàng (TH052).

    CLAUDE THEM 20/12/2026 - co Lan duyet lai. Moi lan chay: A, M, he so k doi; B = A + k.AM nen luon co M nguyen.
    """
    gt = []
    thu = 0
    while len(gt) < socau and thu < 500:
        thu += 1
        xa, ya = random.randint(-4, 4), random.choice([-4, -3, -2, -1, 1, 2, 3, 4])
        xm = random.randint(-4, 5)
        k = random.choice([-2, -1, 2, 3])
        if xm == xa:
            continue
        xb, yb = xa + k * (xm - xa), ya * (1 - k)
        if abs(xb) > 9 or abs(yb) > 9 or (xb, yb) == (xa, ya):
            continue
        w = (xa, ya, xb, yb, xm)
        if w not in gt:
            gt.append(w)

    cau = ""
    for xa, ya, xb, yb, xm in gt:
        u, v = xb - xa, yb - ya
        debai = (r"In the coordinate plane $Oxy$, consider two points $A%s$ and $B%s$."
                 % (_toado(xa, ya), _toado(xb, yb)))
        hoi_a = r"Find the coordinates of the vector $%s$ and the length of segment $AB$." % _vt("A", "B")
        ab = _can_rut_gon4(u * u + v * v)
        giai_a = (r"$%s = (%d - %s;\ %d - %s) = %s$."
                  % (_vt("A", "B"), xb, ("(%d)" % xa if xa < 0 else str(xa)), yb,
                     ("(%d)" % ya if ya < 0 else str(ya)), _toado(u, v)) + "\\\\\n"
                  r"$AB = \sqrt{\left(%d\right)^2 + \left(%d\right)^2} = \sqrt{%d} = %s$."
                  % (u, v, u * u + v * v, ab))
        hoi_b = r"Find the coordinates of the point $M$ on the x-axis such that the three points $A$, $B$, $M$ are collinear."
        giai_b = (r"$M$ lies on the x-axis, so $M(x;\ 0)$, hence $%s = (x - %s;\ %d)$."
                  % (_vt("A", "M"), ("(%d)" % xa if xa < 0 else str(xa)), -ya) + "\\\\\n"
                  r"$A$, $B$, $M$ are collinear $\Leftrightarrow$ $%s$ is parallel to $%s$ "
                  r"$\Leftrightarrow (x - %s)\cdot(%d) - (%d)\cdot(%d) = 0$."
                  % (_vt("A", "M"), _vt("A", "B"), ("(%d)" % xa if xa < 0 else str(xa)),
                     v, -ya, u) + "\\\\\n"
                  r"Solving gives $x = %d$. Hence $M%s$." % (xm, _toado(xm, 0)))
        assert (xm - xa) * v - (-ya) * u == 0
        ds_abcd = [(hoi_a, r"AB = %s" % ab, giai_a),
                   (hoi_b, r"M%s" % _toado(xm, 0), giai_b)]
        cau += TL_answer_text(debai, ds_abcd, 0, 0, dong)
    return cau


def L10_C4_TH058_VD061_TL_A_01(socau, dong=1):
    r"""Tự luận hai ý, tam giác đều cạnh a, trọng tâm G: a) tổng ba tích vô hướng GA.GB+GB.GC+GC.GA (TH058); b) giá trị nhỏ nhất của tổng ba tích MA.MB+MB.MC+MC.MA và vị trí M (VD061, câu chốt).

    CLAUDE THEM 20/12/2026 - co Lan duyet lai. Moi lan chay doi canh a. Bien the _02: hinh chu nhat.
    """
    gt = random.sample(range(3, 11), min(socau, 8))
    while len(gt) < socau:
        gt.append(random.randint(3, 10))
    cau = ""
    for a in gt:
        ga2 = a * a / 3.0
        s = -a * a / 2.0
        debai = (r"Consider an equilateral triangle $ABC$ with side length $%d$ and centroid $G$." % a)
        hoi_a = (r"Compute $%s \cdot %s + %s \cdot %s + %s \cdot %s$."
                 % (_vt("G", "A"), _vt("G", "B"), _vt("G", "B"), _vt("G", "C"), _vt("G", "C"), _vt("G", "A")))
        giai_a = (r"$GA = GB = GC = \dfrac{%d}{\sqrt3}$ so $GA^2 = GB^2 = GC^2 = \dfrac{%d}{3}$." % (a, a * a) + "\\\\\n"
                  r"Since $G$ is the centroid, $%s + %s + %s = \overrightarrow{0}$. Squaring both sides: "
                  r"$GA^2 + GB^2 + GC^2 + 2S = 0$ where $S$ is the required sum." % (_vt("G", "A"), _vt("G", "B"), _vt("G", "C")) + "\\\\\n"
                  r"$GA^2 + GB^2 + GC^2 = %d$ so $S = -\dfrac{%d}{2} = %s$." % (a * a, a * a, _xx4(s)))
        hoi_b = (r"As the point $M$ varies, find the minimum value of $T = %s \cdot %s + %s \cdot %s + %s \cdot %s$. "
                 r"At which position of $M$ is it attained?"
                 % (_vt("M", "A"), _vt("M", "B"), _vt("M", "B"), _vt("M", "C"), _vt("M", "C"), _vt("M", "A")))
        giai_b = (r"Inserting $G$: $%s \cdot %s = (%s + %s)(%s + %s)$ and similarly for the other two products." % (
                      _vt("M", "A"), _vt("M", "B"), _vt("M", "G"), _vt("G", "A"), _vt("M", "G"), _vt("G", "B")) + "\\\\\n"
                  r"Adding the three products and using $%s + %s + %s = \overrightarrow{0}$ gives $T = 3MG^2 + S = 3MG^2 - \dfrac{%d}{2}$." % (
                      _vt("G", "A"), _vt("G", "B"), _vt("G", "C"), a * a) + "\\\\\n"
                  r"Since $MG^2 \ge 0$, we have $T \ge %s$. Equality ``$=$'' holds when $M \equiv G$. Hence $T_{\min} = %s$ when $M$ is the centroid $G$."
                  % (_xx4(s), _xx4(s)))
        ds_abcd = [(hoi_a, r"S = %s" % _xx4(s), giai_a),
                   (hoi_b, r"T_{\min} = %s" % _xx4(s), giai_b)]
        cau += TL_answer_text(debai, ds_abcd, 0, 0, dong)
    return cau


def L10_C4_TH058_VD061_TL_A_02(socau, dong=1):
    r"""Biến thể 02 (khác lời dẫn): hình chữ nhật ABCD tâm O. a) OA.OC (TH058); b) giá trị nhỏ nhất của MA.MC + MB.MD và vị trí M (VD061, câu chốt).

    CLAUDE THEM 20/12/2026 - co Lan duyet lai.
    """
    bo = [(3, 4), (4, 3), (6, 8), (8, 6), (5, 12), (12, 5), (9, 12), (8, 15)]
    gt = random.sample(bo, min(socau, len(bo)))
    while len(gt) < socau:
        gt.append(random.choice(bo))
    cau = ""
    for p, q in gt:
        d2 = p * p + q * q
        d = int(math.isqrt(d2))
        assert d * d == d2
        debai = (r"Consider a rectangle $ABCD$ with $AB = %d$, $AD = %d$ and center $O$." % (p, q))
        hoi_a = r"Compute $%s \cdot %s$." % (_vt("O", "A"), _vt("O", "C"))
        giai_a = (r"$AC = \sqrt{%d^2 + %d^2} = %d$ so $OA = OC = \dfrac{%d}{2}$." % (p, q, d, d) + "\\\\\n"
                  r"$%s$ and $%s$ are opposite vectors, so $%s \cdot %s = -OA^2 = -\dfrac{%d}{4} = %s$."
                  % (_vt("O", "A"), _vt("O", "C"), _vt("O", "A"), _vt("O", "C"), d2, _xx4(-d2 / 4.0)))
        hoi_b = (r"As the point $M$ varies, find the minimum value of $T = %s \cdot %s + %s \cdot %s$. "
                 r"At which position of $M$ is it attained?"
                 % (_vt("M", "A"), _vt("M", "C"), _vt("M", "B"), _vt("M", "D")))
        giai_b = (r"Inserting $O$: $%s \cdot %s = (%s + %s)(%s + %s) = MO^2 + %s\cdot(%s + %s) + %s \cdot %s = MO^2 - \dfrac{%d}{4}$."
                  % (_vt("M", "A"), _vt("M", "C"), _vt("M", "O"), _vt("O", "A"), _vt("M", "O"), _vt("O", "C"),
                     _vt("M", "O"), _vt("O", "A"), _vt("O", "C"), _vt("O", "A"), _vt("O", "C"), d2) + "\\\\\n"
                  r"Similarly $%s \cdot %s = MO^2 - \dfrac{%d}{4}$ (since $OB = OD = \dfrac{%d}{2}$)." % (
                      _vt("M", "B"), _vt("M", "D"), d2, d) + "\\\\\n"
                  r"Hence $T = 2MO^2 - \dfrac{%d}{2} \ge %s$. Equality ``$=$'' holds when $M \equiv O$. Hence $T_{\min} = %s$ when $M$ is the center $O$."
                  % (d2, _xx4(-d2 / 2.0), _xx4(-d2 / 2.0)))
        ds_abcd = [(hoi_a, r"%s" % _xx4(-d2 / 4.0), giai_a),
                   (hoi_b, r"T_{\min} = %s" % _xx4(-d2 / 2.0), giai_b)]
        cau += TL_answer_text(debai, ds_abcd, 0, 0, dong)
    return cau



# ---- cuối tệp: gắn đơn vị cho từng hàm sinh câu (loi() dùng để đổi mã cũ -> mới). Không thêm mã nguồn phía dưới dòng này. ----
for _ten in [n for n, v in list(globals().items()) if _re.match(r"L10_C4_B\d+_(?:NB|TH|VDC|VD)\d{3}", n) and callable(v)
             and n not in _HAM_MA_MOI]:
	globals()[_ten] = _gan_don_vi(_ten, globals()[_ten])


# ----- MÃ LỖI (cô Lan 29/12/2026): xem gan_ma.py, bảng data/ma_loi/L10_C4.json -----
gan_ma.ap_dung(globals(), r"^L10_C4_.*_\d\d$")


# ----- CLAUDE 29/12/2026 (co Lan): doi cau dan ngau nhien ngay trong ID, xem cach_hoi_chung.py -----
from cach_hoi_chung import ap_dung_chung

ap_dung_chung(globals(), r"^L10_C4_.*_\d\d$")
