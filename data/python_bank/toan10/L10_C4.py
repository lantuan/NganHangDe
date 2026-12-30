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
            dung = r"$%s$ và $%s$ cùng hướng" % (_vt(A, B), _vt(D, C))
            nhieu = [loi(1, r"$%s$ và $%s$ cùng hướng" % (_vt(A, B), _vt(C, D))),
                     loi(2, r"$%s$ và $%s$ cùng phương" % (_vt(A, B), _vt(A, D))),
                     loi(2, r"$%s$ và $%s$ cùng phương" % (_vt(A, C), _vt(B, D))),
                     loi(1, r"$%s$ và $%s$ cùng hướng" % (_vt(B, A), _vt(D, C)))]
            ly_do = (r"Vì $%s%s%s%s$ là hình bình hành nên $%s$ song song và "
                     r"bằng $%s$, hơn nữa hai vectơ $%s$ và $%s$ chỉ về cùng "
                     r"một phía nên chúng \textbf{cùng hướng}."
                     % (A, B, C, D, A + B, D + C, _vt(A, B), _vt(D, C)))
        else:
            dung = r"$%s$ và $%s$ cùng hướng" % (_vt(A, D), _vt(B, C))
            nhieu = [loi(1, r"$%s$ và $%s$ cùng hướng" % (_vt(A, D), _vt(C, B))),
                     loi(2, r"$%s$ và $%s$ cùng phương" % (_vt(A, D), _vt(A, B))),
                     loi(2, r"$%s$ và $%s$ cùng phương" % (_vt(A, C), _vt(B, D))),
                     loi(1, r"$%s$ và $%s$ cùng hướng" % (_vt(D, A), _vt(B, C)))]
            ly_do = (r"Vì $%s%s%s%s$ là hình bình hành nên $%s$ song song và "
                     r"bằng $%s$; hai vectơ $%s$ và $%s$ chỉ về cùng một phía "
                     r"nên chúng \textbf{cùng hướng}."
                     % (A, B, C, D, A + D, B + C, _vt(A, D), _vt(B, C)))

        debai = (r"Cho hình bình hành $%s$ như hình vẽ. Khẳng định nào sau "
                 r"đây \textbf{đúng}?" % ten)
        giai = (r"Hai vectơ \textbf{cùng phương} khi giá của chúng song song "
                r"hoặc trùng nhau; trong các vectơ cùng phương, hai vectơ "
                r"\textbf{cùng hướng} khi chúng chỉ về cùng một phía."
                "\\\\\n" + ly_do +
                "\\\\\n"
                r"Hai đường chéo $%s$ và $%s$ cắt nhau nên $%s$ và $%s$ "
                r"không cùng phương." % (A + C, B + D, _vt(A, C), _vt(B, D)))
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

        debai = (r"Cho hình chữ nhật $%s$, với $%s$, $%s$ lần lượt là trung "
                 r"điểm của cạnh $%s$ và $%s$ (xem hình vẽ). Trong các khẳng "
                 r"định sau, khẳng định nào \textbf{sai}?"
                 % (ten, M, N, A + B, C + D))
        giai = (r"Hai vectơ bằng nhau khi chúng \textbf{cùng hướng} và "
                r"\textbf{cùng độ dài}."
                "\\\\\n"
                r"$%s$ hướng từ dưới lên, còn $%s$ hướng từ trên xuống: hai "
                r"vectơ này \textbf{ngược hướng} (chúng là hai vectơ đối "
                r"nhau), nên $%s = %s$ là khẳng định sai."
                % (_vt(D, A), _vt(M, N), _vt(D, A), _vt(M, N)) +
                "\\\\\n"
                r"Ba khẳng định còn lại đều đúng: $%s$ và $%s$ cùng hướng và "
                r"cùng độ dài (đều bằng nửa cạnh $%s$); $%s$ và $%s$ cùng "
                r"hướng, cùng độ dài; $%s$ và $%s$ cùng hướng, cùng độ dài."
                % (_vt(M, B), _vt(N, C), A + B, _vt(A, B), _vt(D, C),
                   _vt(M, A), _vt(C, N)))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, hinh, 0, dang)
    return cauTN


def L10_C4_B7_TH039_MC_A_01(socau, dang=1):
    """Biểu thị một đại lượng thực tiễn bằng vectơ.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    LA_VECTO = [
        "Vận tốc của một chiếc thuyền đang chạy",
        "Lực kéo tác dụng lên một thùng hàng",
        "Độ dịch chuyển của một vật từ vị trí này sang vị trí khác",
        "Gia tốc của một vật đang chuyển động",
    ]
    KHONG_VECTO = [
        "Nhiệt độ của không khí trong phòng",
        "Khối lượng của một bao gạo",
        "Thời gian chạy hết quãng đường",
        "Diện tích của một mảnh vườn",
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
        debai = (r"Trong các đại lượng sau, đại lượng nào là đại lượng "
                 r"\textbf{vectơ}, tức là cần cả độ lớn lẫn hướng để mô tả?")
        giai = (r"Đại lượng vectơ là đại lượng phải mô tả bằng \textbf{cả độ "
                r"lớn và hướng}; đại lượng vô hướng chỉ cần độ lớn."
                "\\\\\n"
                r"``%s'' cần chỉ rõ hướng mới xác định được nên là đại lượng "
                r"vectơ." % LA_VECTO[i] +
                "\\\\\n"
                r"Nhiệt độ, khối lượng, thời gian, diện tích chỉ cần một số "
                r"đo nên là các đại lượng vô hướng.")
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
        debai = (r"Với ba điểm $%s$, $%s$, $%s$ bất kì, khẳng định nào sau "
                 r"đây \textbf{đúng}?" % (X, Y, Z))
        giai = (r"Quy tắc ba điểm: với ba điểm bất kì, vectơ có điểm đầu là "
                r"điểm thứ nhất và điểm cuối là điểm thứ ba bằng tổng hai "
                r"vectơ nối qua điểm ở giữa:"
                "\\\\\n"
                r"$%s + %s = %s$." % (_vt(X, Y), _vt(Y, Z), _vt(X, Z)) +
                "\\\\\n"
                r"Điều cốt lõi là điểm cuối của vectơ thứ nhất phải trùng "
                r"điểm đầu của vectơ thứ hai (ở đây là điểm $%s$)." % Y)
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
        debai = (r"Cho hình bình hành $%s$ như hình vẽ. Tổng "
                 r"$%s + %s$ bằng vectơ nào sau đây?"
                 % (ten, _vt(A, B), _vt(A, D)))
        giai = (r"Quy tắc hình bình hành: nếu $%s%s%s%s$ là hình bình hành "
                r"thì tổng hai vectơ xuất phát từ cùng đỉnh $%s$ là vectơ "
                r"đường chéo cũng xuất phát từ $%s$:" % (A, B, C, D, A, A) +
                "\\\\\n"
                r"$%s + %s = %s$." % (_vt(A, B), _vt(A, D), _vt(A, C)) +
                "\\\\\n"
                r"Có thể kiểm lại bằng quy tắc ba điểm: $%s = %s$ nên "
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
        debai = (r"Với ba điểm $%s$, $%s$, $%s$ bất kì, hiệu $%s - %s$ bằng "
                 r"vectơ nào sau đây?" % (O, X, Y, _vt(O, X), _vt(O, Y)))
        giai = (r"Quy tắc trừ (quy tắc hiệu): hai vectơ có \textbf{chung "
                r"điểm đầu} thì hiệu của chúng là vectơ nối hai điểm cuối, "
                r"hướng từ điểm cuối của vectơ bị trừ về điểm cuối của vectơ "
                r"đứng trước:"
                "\\\\\n"
                r"$%s - %s = %s$." % (_vt(O, X), _vt(O, Y), _vt(Y, X)) +
                "\\\\\n"
                r"Kiểm lại bằng quy tắc ba điểm: "
                r"$%s + %s = %s$ nên $%s = %s - %s$."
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
        debai = (r"Cho hình vuông $%s$, gọi $%s$ là giao điểm của hai đường "
                 r"chéo (xem hình vẽ). Trong các khẳng định sau, khẳng định "
                 r"nào \textbf{đúng}?" % (ten, O))
        giai = (r"Hai đường chéo của hình vuông cắt nhau tại trung điểm mỗi "
                r"đường, nên $%s$ là trung điểm của $%s$." % (O, A + C) +
                "\\\\\n"
                r"Suy ra $%s$ và $%s$ là hai vectơ \textbf{đối nhau} (cùng độ "
                r"dài, ngược hướng), do đó $%s + %s = \overrightarrow{0}$."
                % (_vt(O, A), _vt(O, C), _vt(O, A), _vt(O, C)) +
                "\\\\\n"
                r"Các khẳng định còn lại đều sai: $%s$ và $%s$ không cùng "
                r"phương; $%s + %s = %s \ne \overrightarrow{0}$; còn "
                r"$%s + %s + %s = 2%s \ne \overrightarrow{0}$ vì "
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
         r"tính chất \textbf{giao hoán} của phép cộng vectơ"),
        (r"$\left(%s + %s\right) + %s = %s + \left(%s + %s\right)$"
         % (a, b, c, a, b, c),
         r"tính chất \textbf{kết hợp} của phép cộng vectơ"),
        (r"$%s + %s = %s$" % (a, kh, a),
         r"vectơ-không là phần tử \textbf{trung hoà} của phép cộng vectơ"),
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
        debai = (r"Cho ba vectơ $%s$, $%s$, $%s$ tuỳ ý. Khẳng định nào sau "
                 r"đây \textbf{đúng}?" % (a, b, c))
        giai = (r"Khẳng định $%s$ chính là %s."
                % (dung.strip("$"), ten_tc) +
                "\\\\\n"
                r"Các khẳng định còn lại đều sai. Chú ý $%s - %s$ và "
                r"$%s - %s$ là hai vectơ \textbf{đối nhau} chứ không bằng "
                r"nhau, và $%s + %s = %s$ chứ không phải $%s$."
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
        huong = "cùng hướng" if k > 0 else "ngược hướng"
        huong_sai = "ngược hướng" if k > 0 else "cùng hướng"
        dung = (r"$%d%s$ %s với $%s$ và có độ dài bằng $%d\left|%s\right|$"
                % (k, a, huong, a, abs(k), a))
        nhieu = [
            loi(2, r"$%d%s$ %s với $%s$ và có độ dài bằng $%d\left|%s\right|$"
                % (k, a, huong_sai, a, abs(k), a)),
            loi(3, r"$%d%s$ %s với $%s$ và có độ dài bằng $%d\left|%s\right|$"
                % (k, a, huong, a, abs(k) + 1, a)),
            loi(2, r"$%d%s$ %s với $%s$ và có độ dài bằng $\left|%s\right|$"
                % (k, a, huong_sai, a, a)),
        ]
        debai = (r"Cho vectơ $%s \ne \overrightarrow{0}$. Khẳng định nào sau "
                 r"đây \textbf{đúng}?" % a)
        giai = (r"Với số thực $k \ne 0$ và vectơ $%s \ne \overrightarrow{0}$, "
                r"vectơ $k%s$ có:" % (a, a) +
                "\\\\\n"
                r"$\bullet$ \textbf{hướng}: cùng hướng với $%s$ nếu $k > 0$, "
                r"ngược hướng với $%s$ nếu $k < 0$;" % (a, a) +
                "\\\\\n"
                r"$\bullet$ \textbf{độ dài}: "
                r"$\left|k%s\right| = \left|k\right|\cdot\left|%s\right|$."
                % (a, a) +
                "\\\\\n"
                r"Ở đây $k = %d$ nên $%d%s$ %s với $%s$ và có độ dài "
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
         r"phép nhân một số với một vectơ \textbf{phân phối} đối với phép "
         r"cộng vectơ"),
        (r"$\left(k + l\right)%s = k%s + l%s$" % (a, a, a),
         r"phép nhân một số với một vectơ \textbf{phân phối} đối với phép "
         r"cộng số"),
        (r"$k\left(l%s\right) = \left(kl\right)%s$" % (a, a),
         r"tính chất \textbf{kết hợp} của phép nhân số với vectơ"),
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
        debai = (r"Cho hai vectơ $%s$, $%s$ và hai số thực $k$, $l$. Khẳng "
                 r"định nào sau đây \textbf{đúng}?" % (a, b))
        giai = (r"Khẳng định $%s$ chính là %s." % (dung.strip("$"), ten_tc) +
                "\\\\\n"
                r"Các khẳng định còn lại sai vì bỏ sót thừa số $k$ ở một số "
                r"hạng, hoặc nhầm phép cộng số thành phép nhân số, hoặc "
                r"không đổi dấu khi nhân vào hiệu.")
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
            dung = (r"Tồn tại số thực $k$ sao cho $%s = k%s$" % (b, a))
            nhieu = [loi(1, r"Tồn tại số thực $k > 0$ sao cho $%s = k%s$" % (b, a)),
                     loi(3, r"$\left|%s\right| = \left|%s\right|$" % (a, b)),
                     loi(4, r"$%s + %s = %s$" % (a, b, kh)),
                     loi(1, r"Tồn tại số thực $k$ sao cho $%s = k%s$ và $k > 1$" % (b, a))]
            debai = (r"Cho vectơ $%s \ne %s$ và vectơ $%s$ tuỳ ý. Hai vectơ $%s$ "
                     r"và $%s$ cùng phương khi và chỉ khi điều kiện nào sau đây "
                     r"được thoả mãn?" % (a, kh, b, a, b))
            giai = (r"Điều kiện cùng phương: với $%s \ne %s$, hai vectơ $%s$ và "
                    r"$%s$ cùng phương khi và chỉ khi tồn tại số thực $k$ sao cho "
                    r"$%s = k%s$." % (a, kh, a, b, b, a) +
                    "\\\\\n"
                    r"Không được đòi $k > 0$: khi $k < 0$ hai vectơ ngược hướng "
                    r"nhưng \textbf{vẫn cùng phương}. Cũng không được đòi $k > 1$."
                    "\\\\\n"
                    r"Điều kiện $\left|%s\right| = \left|%s\right|$ chỉ nói về độ "
                    r"dài, không nói gì về phương; còn $%s + %s = %s$ là điều "
                    r"kiện để hai vectơ \textbf{đối nhau}, chặt hơn hẳn."
                    % (a, b, a, b, kh))
            cauTN += MC_SA_answer_text(debai, dung, list(nhieu), giai, 0, 0, dang)
        else:
            dung_ds, sai_ds = _b9_nb045_kho()
            d, s3 = _b9_chon_mc(dung_ds, sai_ds)
            debai = (r"Cho vectơ $%s \ne %s$ và vectơ $%s = k%s$ với $k$ là một số thực. Khẳng định nào sau đây "
                     r"\textbf{đúng}?" % (a, kh, b, a))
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
        debai = (r"Trong mặt phẳng toạ độ $Oxy$, cho ba điểm "
                 r"$A%s$, $B%s$, $C%s$. Khẳng định nào sau đây \textbf{đúng}, "
                 r"từ đó suy ra ba điểm $A$, $B$, $C$ thẳng hàng?"
                 % (_toado(xa, ya), _toado(xb, yb), _toado(xc, yc)))
        giai = (r"$%s = %s$ và $%s = %s$."
                % (_vt("A", "B"), _toado(xb - xa, yb - ya),
                   _vt("A", "C"), _toado(xc - xa, yc - ya)) +
                "\\\\\n"
                r"Nhận thấy $%s = %d\cdot %s$ và $%s = %d\cdot %s$ nên "
                r"$%s = %d\,%s$."
                % (_xx4(xb - xa), k, _xx4(xc - xa),
                   _xx4(yb - ya), k, _xx4(yc - ya),
                   _vt("A", "B"), k, _vt("A", "C")) +
                "\\\\\n"
                r"Hai vectơ $%s$, $%s$ cùng phương và có chung điểm đầu $A$ "
                r"nên ba điểm $A$, $B$, $C$ thẳng hàng."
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

        debai = (r"Trong mặt phẳng toạ độ $Oxy$, cho ba điểm "
                 r"$A%s$, $B%s$, $C%s$."
                 % (_toado(xa, ya), _toado(xb, yb), _toado(xc, yc)))

        hoi_a = r"Tìm toạ độ của hai vectơ $%s$ và $%s$." % (
            _vt("A", "B"), _vt("A", "C"))
        giai_a = (r"Toạ độ vectơ bằng toạ độ điểm cuối trừ toạ độ điểm đầu:"
                  "\\\\\n"
                  r"$%s = %s$; $%s = %s$."
                  % (_vt("A", "B"), _toado(xb - xa, yb - ya),
                     _vt("A", "C"), _toado(xc - xa, yc - ya)))

        hoi_b = r"Chứng minh ba điểm $A$, $B$, $C$ thẳng hàng."
        giai_b = (r"Ta thấy $%s = %d\,%s$ vì $%s = %d\cdot %s$ và "
                  r"$%s = %d\cdot %s$."
                  % (_vt("A", "B"), k, _vt("A", "C"),
                     _xx4(xb - xa), k, _xx4(xc - xa),
                     _xx4(yb - ya), k, _xx4(yc - ya)) +
                  "\\\\\n"
                  r"Vậy $%s$ và $%s$ cùng phương, lại có chung điểm đầu $A$, "
                  r"nên ba điểm $A$, $B$, $C$ thẳng hàng."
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
            them = (r"Vì $%s$ là trung điểm $%s$ nên $%s$ và $%s$ là hai "
                    r"vectơ đối nhau, do đó $%s + %s = %s$."
                    % (I, A + B, _vt(I, A), _vt(I, B),
                       _vt(I, A), _vt(I, B), kh))
        else:
            dung = r"$%s + %s = 2%s$" % (_vt(M, A), _vt(M, B), _vt(M, I))
            nhieu = [_ml(2, r"$%s + %s = %s$" % (_vt(M, A), _vt(M, B), _vt(M, I))),
                     _ml(2, r"$%s + %s = 3%s$" % (_vt(M, A), _vt(M, B), _vt(M, I))),
                     _ml(2, r"$%s + %s = 2%s$" % (_vt(M, A), _vt(M, B), _vt(A, B)))]
            them = (r"Với điểm $%s$ bất kì: $%s = %s + %s$ và "
                    r"$%s = %s + %s$." % (M, _vt(M, A), _vt(M, I), _vt(I, A),
                                          _vt(M, B), _vt(M, I), _vt(I, B)) +
                    "\\\\\n"
                    r"Cộng lại: $%s + %s = 2%s + \left(%s + %s\right) "
                    r"= 2%s + %s = 2%s$."
                    % (_vt(M, A), _vt(M, B), _vt(M, I), _vt(I, A), _vt(I, B),
                       _vt(M, I), kh, _vt(M, I)))

        debai = (r"Cho $%s$ là trung điểm của đoạn thẳng $%s$ và $%s$ là một "
                 r"điểm bất kì. Khẳng định nào sau đây \textbf{đúng}?"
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
            giai = (r"Tính chất trọng tâm: $%s$ là trọng tâm tam giác $%s$ "
                    r"khi và chỉ khi $%s + %s + %s = %s$."
                    % (G, ten, _vt(G, A), _vt(G, B), _vt(G, C), kh) +
                    "\\\\\n"
                    r"Thật vậy, gọi $%s$ là trung điểm $%s$ thì "
                    r"$%s + %s = 2%s$, mà $%s = -2%s$ (vì $%s$ nằm trên "
                    r"$%s$ với $%s = 2%s$), nên tổng ba vectơ bằng $%s$."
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
            giai = (r"Trọng tâm $%s$ nằm trên trung tuyến $%s$ và chia trung "
                    r"tuyến theo tỉ lệ $%s = \dfrac{2}{3}%s$, "
                    r"$%s = \dfrac{1}{3}%s$." % (G, A + I, _vt(A, G),
                                                 _vt(A, I), _vt(G, I),
                                                 _vt(A, I)) +
                    "\\\\\n"
                    r"Do đó $\left|%s\right| = 2\left|%s\right| = "
                    r"2\left|%s\right|$."
                    % (_vt(A, G), _vt(G, I), _vt(I, G)) +
                    "\\\\\n"
                    r"Các khẳng định còn lại sai: $\left|%s\right| = "
                    r"\dfrac{3}{2}\left|%s\right|$ chứ không phải gấp $3$; "
                    r"$\left|%s\right| = 2\left|%s\right|$ chứ không bằng "
                    r"nhau; và $\left|%s\right| = 3\left|%s\right|$."
                    % (_vt(A, I), _vt(A, G), _vt(G, A), _vt(G, I),
                       _vt(I, A), _vt(I, G)))

        debai = (r"Cho tam giác $%s$ có trọng tâm $%s$; gọi $%s$ là trung "
                 r"điểm của cạnh $%s$ (xem hình vẽ). Khẳng định nào sau đây "
                 r"\textbf{đúng}?" % (ten, G, I, B + C))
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
            s = r"Cho tam giác $%s%s%s$ có trọng tâm $%s$" % (A, B, C, G)
            if _b9_co_diem(cac, I):
                s += r", $%s$ là trung điểm của cạnh $%s%s$" % (I, B, C)
            if _b9_co_diem(cac, M):
                s += r" và $%s$ là một điểm bất kì" % M
            return s + "."
        giai_mo = (r"$%s$ là trọng tâm nên $%s + %s + %s = %s$ và $%s + %s + %s = 3%s$ với mọi điểm $%s$; $%s$ thuộc "
                   r"trung tuyến $%s%s$ ($%s$ là trung điểm $%s%s$), nằm giữa $%s$, $%s$ và $%s%s = 2%s%s$.\\ "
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
        debai = (r"Trong mặt phẳng toạ độ $Oxy$ với hai vectơ đơn vị $%s$, "
                 r"$%s$, cho vectơ $%s = %s$. Khẳng định nào sau "
                 r"đây \textbf{đúng}?" % (i, j, u, _bt_ij(p, q)))
        giai = (r"Nếu $%s = x%s + y%s$ thì cặp số $\left(x;\ y\right)$ gọi "
                r"là \textbf{toạ độ} của $%s$, viết $%s = \left(x;\ y\right)$."
                % (u, i, j, u, u) +
                "\\\\\n"
                r"Ở đây hệ số của $%s$ là $%d$ và hệ số của $%s$ là $%d$, nên "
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
        debai = (r"Trong mặt phẳng toạ độ $Oxy$ với hai vectơ đơn vị $%s$, $%s$, "
                 r"cho vectơ $%s = %s$. Khẳng định nào sau đây \textbf{đúng}?"
                 % (i, j, vt, _toado(p, q)))
        giai = (r"Theo định nghĩa, $%s = \left(x;\ y\right)$ khi và chỉ khi "
                r"$%s = x%s + y%s$: hoành độ là hệ số của $%s$, tung độ là "
                r"hệ số của $%s$." % (vt, vt, i, j, i, j) +
                "\\\\\n"
                r"Vì $%s = %s$ nên $%s = %s$." % (vt, _toado(p, q), vt, _bt_ij(p, q)))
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
        debai = (r"Trong mặt phẳng toạ độ $Oxy$ với hai vectơ đơn vị $%s$, $%s$, "
                 r"toạ độ của vectơ $%s = %s$ là" % (i, j, vt, bieu_dien))
        if kieu == "dao":
            them = (r"Viết lại theo đúng thứ tự: $%s = %s$ (thứ tự các hạng tử "
                    r"trong tổng không quan trọng)." % (vt, _bt_ij(x, y)))
        elif kieu == "chi_i":
            them = (r"Không có hạng tử chứa $%s$, tức là hệ số của $%s$ bằng "
                    r"$0$: $%s = %s$." % (j, j, vt, _bt_ij(x, 0) + " + 0" + j))
        else:
            them = (r"Không có hạng tử chứa $%s$, tức là hệ số của $%s$ bằng "
                    r"$0$: $%s = 0%s %s %s$." % (i, i, vt, i, "+" if y > 0 else "-", _bt_ij(0, abs(y))))
        giai = (r"Toạ độ của vectơ: hoành độ là hệ số của $%s$, tung độ là hệ "
                r"số của $%s$." % (i, j) +
                "\\\\\n" + them +
                "\\\\\n"
                r"Vậy $%s = %s$." % (vt, _toado(x, y)))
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
        debai = (r"Trong mặt phẳng toạ độ $Oxy$, cho hai điểm $A%s$ và $B%s$. "
                 r"Toạ độ của vectơ $%s$ là"
                 % (_toado(xa, ya), _toado(xb, yb), _vt("A", "B")))
        giai = (r"Toạ độ của vectơ bằng toạ độ điểm cuối trừ toạ độ điểm đầu:"
                "\\\\\n"
                r"$%s = \left(x_B - x_A;\ y_B - y_A\right) = "
                r"\left(%d - \left(%d\right);\ %d - \left(%d\right)\right) "
                r"= %s$."
                % (_vt("A", "B"), xb, xa, yb, ya, _toado(u, v)) +
                "\\\\\n"
                r"Chú ý $%s = %s$ là vectơ \textbf{đối}, không được nhầm."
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
        debai = (r"Trong mặt phẳng toạ độ $Oxy$, cho ba điểm $A%s$, $B%s$, "
                 r"$C%s$. Tìm \textbf{hoành độ} của điểm $D$ sao cho $ABCD$ "
                 r"là hình bình hành."
                 % (_toado(xa, ya), _toado(xb, yb), _toado(xc, yc)))
        giai = (r"$ABCD$ là hình bình hành khi và chỉ khi $%s = %s$."
                % (_vt("A", "B"), _vt("D", "C")) +
                "\\\\\n"
                r"$%s = %s$; $%s = \left(%d - x_D;\ %d - y_D\right)$."
                % (_vt("A", "B"), _toado(xb - xa, yb - ya),
                   _vt("D", "C"), xc, yc) +
                "\\\\\n"
                r"Cho hai toạ độ bằng nhau: $%d - x_D = %d$ nên "
                r"$x_D = %d$; tương tự $y_D = %d$."
                % (xc, xb - xa, xd, yd) +
                "\\\\\n"
                r"Vậy $D%s$, hoành độ của $D$ bằng $%d$."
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
        debai = (r"Trong mặt phẳng toạ độ $Oxy$, cho hai điểm $A%s$ và $B%s$. "
                 r"Độ dài của vectơ $%s$ bằng"
                 % (_toado(xa, ya), _toado(xb, yb), _vt("A", "B")))
        giai = (r"$%s = %s$." % (_vt("A", "B"), _toado(u, v)) +
                "\\\\\n"
                r"Nếu $%s = \left(x;\ y\right)$ thì "
                r"$\left|%s\right| = \sqrt{x^2 + y^2}$."
                % (r"\overrightarrow{u}", r"\overrightarrow{u}") +
                "\\\\\n"
                r"Do đó $\left|%s\right| = \sqrt{\left(%d\right)^2 + "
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
        debai = (r"Trong mặt phẳng toạ độ $Oxy$, cho hai điểm $A%s$ và $B%s$. "
                 r"Tính độ dài đoạn thẳng $AB$."
                 % (_toado(xa, ya), _toado(xb, yb)))
        giai = (r"$AB = \left|%s\right|$ với $%s = %s$."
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
        debai = (r"Trong mặt phẳng toạ độ $Oxy$, cho hai vectơ $%s = %s$ và "
                 r"$%s = %s$. Toạ độ của vectơ $%d%s %s %s%s$ là"
                 % (u, _toado(a1, a2), v, _toado(b1, b2), m, u, dau,
                    he_so_n, v))
        giai = (r"Nhân một số với vectơ thì nhân vào \textbf{từng} toạ độ; "
                r"cộng hai vectơ thì cộng \textbf{từng} toạ độ tương ứng."
                "\\\\\n"
                r"$%d%s = %s$; $%s%s%s = %s$."
                % (m, u, _toado(m * a1, m * a2), dau, he_so_n, v,
                   _toado(n * b1, n * b2)) +
                "\\\\\n"
                r"Cộng theo từng toạ độ: $%s$." % _toado(c1, c2))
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
        debai = (r"Trong mặt phẳng toạ độ $Oxy$, cho hai vectơ $%s = %s$ và "
                 r"$%s = %s$. Tìm \textbf{hoành độ} của vectơ $%d%s - %s$."
                 % (u, _toado(a1, a2), v, _toado(b1, b2), m, u, v))
        giai = (r"$%d%s = %s$." % (m, u, _toado(m * a1, m * a2)) +
                "\\\\\n"
                r"$%d%s - %s = \left(%d - \left(%d\right);\ "
                r"%d - \left(%d\right)\right) = %s$."
                % (m, u, v, m * a1, b1, m * a2, b2,
                   _toado(c1, m * a2 - b2)) +
                "\\\\\n"
                r"Vậy hoành độ cần tìm là $%d$." % c1)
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
        debai = (r"Trong mặt phẳng toạ độ $Oxy$, cho hai vectơ $%s = %s$ và "
                 r"$%s = %s$. Tích vô hướng $%s \cdot %s$ bằng"
                 % (u, _toado(a1, a2), v, _toado(b1, b2), u, v))
        giai = (r"Nếu $%s = \left(x_1;\ y_1\right)$ và "
                r"$%s = \left(x_2;\ y_2\right)$ thì "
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
        debai = (r"Trong mặt phẳng toạ độ $Oxy$, cho ba điểm $A%s$, $B%s$, "
                 r"$C%s$. Tính tích vô hướng $%s \cdot %s$."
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
        dung = r"Tam giác vuông cân tại $A$"
        nhieu = [loi(1, r"Tam giác vuông tại $A$ nhưng không cân"),
                 loi(2, r"Tam giác cân tại $A$ nhưng không vuông"),
                 loi(3, r"Tam giác đều"), loi(4, r"Tam giác tù tại $A$")]
        # AB va AC cung do dai nen vuong can
        debai = (r"Trong mặt phẳng toạ độ $Oxy$, cho ba điểm $A%s$, $B%s$, "
                 r"$C%s$. Tam giác $ABC$ là tam giác gì?"
                 % (_toado(xa, ya), _toado(xb, yb), _toado(xc, yc)))
        giai = (r"$%s = %s$; $%s = %s$."
                % (_vt("A", "B"), _toado(u, v),
                   _vt("A", "C"), _toado(-v, u)) +
                "\\\\\n"
                r"Tích vô hướng: $%s \cdot %s = \left(%d\right)\cdot"
                r"\left(%d\right) + \left(%d\right)\cdot\left(%d\right) = 0$ "
                r"nên $%s \perp %s$, tam giác vuông tại $A$."
                % (_vt("A", "B"), _vt("A", "C"), u, -v, v, u,
                   _vt("A", "B"), _vt("A", "C")) +
                "\\\\\n"
                r"Độ dài: $AB = \sqrt{%d} = AC$ nên tam giác còn cân tại $A$."
                % (u * u + v * v) +
                "\\\\\n"
                r"Vậy tam giác $ABC$ vuông cân tại $A$.")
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

        debai = (r"Trong mặt phẳng toạ độ $Oxy$, cho ba điểm $A%s$, $B%s$, "
                 r"$C%s$." % (_toado(xa, ya), _toado(xb, yb),
                              _toado(xc, yc)))

        hoi_a = r"Tìm toạ độ của hai vectơ $%s$ và $%s$." % (
            _vt("A", "B"), _vt("A", "C"))
        giai_a = (r"$%s = %s$; $%s = %s$."
                  % (_vt("A", "B"), _toado(u, v),
                     _vt("A", "C"), _toado(-v, u)))

        hoi_b = r"Chứng minh tam giác $ABC$ vuông tại $A$."
        giai_b = (r"$%s \cdot %s = \left(%d\right)\left(%d\right) + "
                  r"\left(%d\right)\left(%d\right) = 0$."
                  % (_vt("A", "B"), _vt("A", "C"), u, -v, v, u) +
                  "\\\\\n"
                  r"Tích vô hướng bằng $0$ nên $%s \perp %s$, tức là tam "
                  r"giác $ABC$ vuông tại $A$."
                  % (_vt("A", "B"), _vt("A", "C")))

        hoi_c = r"Tính diện tích tam giác $ABC$."
        giai_c = (r"$AB = \sqrt{\left(%d\right)^2 + \left(%d\right)^2} = %d$ "
                  r"và $AC = %d$ (tính tương tự)." % (u, v, r, r) +
                  "\\\\\n"
                  r"Tam giác vuông tại $A$ nên "
                  r"$S = \dfrac{1}{2}\cdot AB \cdot AC = "
                  r"\dfrac{1}{2}\cdot %d \cdot %d = %s$ (đơn vị diện tích)."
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
        debai = (r"Một ca nô xuất phát từ vị trí $A%s$ trên mặt phẳng toạ độ "
                 r"$Oxy$ (đơn vị trên mỗi trục là ki-lô-mét) và chuyển động "
                 r"thẳng đều với vectơ vận tốc $\overrightarrow{v} = %s$ "
                 r"(đơn vị: km/h). Sau $%d$ giờ, ca nô ở vị trí nào?"
                 % (_toado(x0, y0), _toado(vx, vy), t))
        giai = (r"Chuyển động thẳng đều nên độ dịch chuyển sau $%d$ giờ là "
                r"$%d\overrightarrow{v} = %s$."
                % (t, t, _toado(t * vx, t * vy)) +
                "\\\\\n"
                r"Gọi $B$ là vị trí sau $%d$ giờ thì $%s = %d\overrightarrow{v}$, "
                r"nên toạ độ của $B$ bằng toạ độ của $A$ cộng với độ dịch "
                r"chuyển:" % (t, _vt("A", "B"), t) +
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
        debai = (r"Trong mặt phẳng toạ độ $Oxy$, cho tam giác $ABC$ với "
                 r"$A%s$, $B%s$, $C%s$. Diện tích tam giác $ABC$ bằng"
                 % (_toado(xa, ya), _toado(xb, yb), _toado(xc, yc)))
        giai = (r"$%s = %s$; $%s = %s$."
                % (_vt("A", "B"), _toado(u1, u2),
                   _vt("A", "C"), _toado(v1, v2)) +
                "\\\\\n"
                r"Với $%s = \left(x_1;\ y_1\right)$, $%s = "
                r"\left(x_2;\ y_2\right)$ thì diện tích tam giác bằng"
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

        debai = (r"Trong mặt phẳng toạ độ $Oxy$, cho tam giác $ABC$ với "
                 r"$A%s$, $B%s$, $C%s$."
                 % (_toado(xa, ya), _toado(xb, yb), _toado(xc, yc)))

        hoi_a = r"Tính độ dài hai cạnh $AB$ và $AC$."
        giai_a = (r"$%s = %s$ nên $AB = \sqrt{\left(%d\right)^2 + "
                  r"\left(%d\right)^2} = %d$."
                  % (_vt("A", "B"), _toado(u, v), u, v, r) +
                  "\\\\\n"
                  r"$%s = %s$ nên $AC = \sqrt{\left(%d\right)^2 + "
                  r"\left(%d\right)^2} = %d$."
                  % (_vt("A", "C"), _toado(-v, u), -v, u, r))

        hoi_b = r"Tính số đo góc $\widehat{BAC}$."
        giai_b = (r"$\cos\widehat{BAC} = \dfrac{%s \cdot %s}"
                  r"{\left|%s\right|\cdot\left|%s\right|} = "
                  r"\dfrac{0}{%d\cdot %d} = 0$."
                  % (_vt("A", "B"), _vt("A", "C"), _vt("A", "B"),
                     _vt("A", "C"), r, r) +
                  "\\\\\n"
                  r"Vậy $\widehat{BAC} = 90^{\circ}$.")

        hoi_c = r"Tính diện tích tam giác $ABC$."
        giai_c = (r"Tam giác vuông tại $A$ nên "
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
        return r"$%s$, $%s$, $%s$ thẳng hàng và $%s$ nằm giữa nên góc bằng $180^{\circ}$" % (P, Q, R, Q)
    if g == 0:
        return r"hai vectơ cùng hướng nên góc bằng $0^{\circ}$"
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
        return (r"Hai vectơ $%s$ và $%s$ có chung điểm đầu $%s$ nên góc giữa "
                r"chúng là góc tạo bởi hai tia $%s%s$, $%s%s$: %s."
                % (u, v, v1[0], v1[0], v1[1], v2[0], v2[1],
                   _goc_ten(v1[1], v1[0], v2[1], g)))
    if g in (0, 180):
        return (r"Hai vectơ $%s$ và $%s$ %s nên góc giữa chúng bằng $%d^{\circ}$."
                % (u, v, r"\textbf{cùng hướng}" if g == 0 else r"\textbf{ngược hướng}", g))
    if v1[1] == v2[1]:
        X = v1[1]
        return (r"Hai vectơ chung \textbf{điểm cuối} $%s$. Đổi hướng cả hai vectơ "
                r"thì góc giữa chúng không đổi: góc giữa $%s$, $%s$ bằng góc "
                r"giữa $%s$, $%s$ - hai vectơ này chung điểm đầu $%s$."
                % (X, u, v, _vt(X, v1[0]), _vt(X, v2[0]), X) +
                "\\\\\n" + r"Do đó góc cần tìm: %s." % _goc_ten(v1[0], X, v2[0], g))
    if v1[1] == v2[0] or v2[1] == v1[0]:
        # noi duoi: doi huong vecto ket thuc tai diem chung
        if v1[1] == v2[0]:
            X, w1, w2 = v1[1], (v1[1], v1[0]), v2
        else:
            X, w1, w2 = v1[0], v1, (v2[1], v2[0])
        g2 = 180 - g
        doi = u if w1 != v1 else v
        return (r"Hai vectơ chưa chung điểm đầu. Đổi hướng $%s$ (được một vectơ "
                r"có điểm đầu $%s$) thì góc giữa hai vectơ đổi thành phần bù của nó."
                % (doi, X) + "\\\\\n" +
                r"Góc giữa $%s$ và $%s$ là %s, nên góc cần tìm bằng "
                r"$180^{\circ} - %d^{\circ} = %d^{\circ}$."
                % (_vt(*w1), _vt(*w2), _goc_ten(w1[1], X, w2[1], g2), g2, g))
    w, gg = cung_phuong_tu(v1[0], v2)
    if w:
        gw = _goc2(TD, v1, w)
        return (r"Hai vectơ chưa chung điểm đầu. Vectơ $%s$ %s với $%s$ (chung "
                r"điểm đầu $%s$ với $%s$)" % (v, "cùng hướng" if gg == 0 else "ngược hướng",
                                              _vt(*w), v1[0], u) +
                (r" nên góc cần tìm bằng góc giữa $%s$, $%s$: %s."
                 % (u, _vt(*w), _goc_ten(v1[1], v1[0], w[1], g)) if gg == 0 else
                 r" nên góc cần tìm bằng $180^{\circ}$ trừ góc giữa $%s$, $%s$, "
                 r"tức là $180^{\circ} - %d^{\circ} = %d^{\circ}$." % (u, _vt(*w), gw, g)))
    w, gg = cung_phuong_tu(v2[0], v1)
    if w:
        gw = _goc2(TD, w, v2)
        return (r"Hai vectơ chưa chung điểm đầu. Vectơ $%s$ %s với $%s$ (chung "
                r"điểm đầu $%s$ với $%s$)" % (u, "cùng hướng" if gg == 0 else "ngược hướng",
                                              _vt(*w), v2[0], v) +
                (r" nên góc cần tìm bằng góc giữa $%s$, $%s$: %s."
                 % (_vt(*w), v, _goc_ten(w[1], v2[0], v2[1], g)) if gg == 0 else
                 r" nên góc cần tìm bằng $180^{\circ}$ trừ góc giữa $%s$, $%s$, "
                 r"tức là $180^{\circ} - %d^{\circ} = %d^{\circ}$." % (_vt(*w), v, gw, g)))
    if g == 90:
        return (r"Hai đường thẳng $%s%s$ và $%s%s$ vuông góc với nhau nên góc giữa "
                r"hai vectơ $%s$, $%s$ bằng $90^{\circ}$." % (v1[0], v1[1], v2[0], v2[1], u, v))
    if _sau:
        # thay v2 bang vecto cung huong co ten khac roi giai lai
        for Y in diem:
            for Z in diem:
                w = (Y, Z)
                if Y == Z or w == v2 or _goc2(TD, v2, w) != 0:
                    continue
                phu = _loi_giai_goc(TD, v1, w, g, _sau=False)
                if "dời" not in phu:
                    return (r"Vectơ $%s$ cùng hướng với $%s$ nên góc giữa $%s$, $%s$ "
                            r"bằng góc giữa $%s$, $%s$." % (v, _vt(*w), u, v, u, _vt(*w)) +
                            "\\\\\n" + phu)
    return (r"Hai vectơ chưa chung điểm đầu: dời $%s$ về điểm đầu $%s$ rồi đọc "
            r"góc tạo thành, được $%d^{\circ}$." % (v, v1[0], g))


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
        debai = (r"Cho %s như hình vẽ. Góc giữa hai vectơ $%s$ và $%s$ bằng"
                 % (ten_hinh, _vt(*v1), _vt(*v2)))
        giai = _loi_giai_goc(TD, v1, v2, g)
        if tra_loi_ngan:
            debai = (r"Cho %s như hình vẽ. Góc giữa hai vectơ $%s$ và $%s$ bằng bao nhiêu độ?"
                     % (ten_hinh, _vt(*v1), _vt(*v2)))
            cauTN += MC_SA_answer_const(debai, str(g), [_ml(1 if x in uu_tien else 0, str(x), True) for x in (uu_tien + con)[:3]], giai, hinh, 0, dang)
            continue
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, hinh, 0, dang)
    return cauTN


_TEN_TG = r"tam giác đều $ABC$ có $H$ là trung điểm của $BC$"
_TEN_HV = r"hình vuông $ABCD$ có $O$ là giao điểm hai đường chéo"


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
            debai = (r"Cho hai vectơ $%s$, $%s$ khác vectơ $\overrightarrow{0}$ "
                     r"thoả mãn $%s = %d%s$. Góc giữa hai vectơ $%s$ và $%s$ bằng"
                     % (a, b, a, t, b, a, b))
            giai = (r"Vì $%s = %d%s$ với $%d %s 0$ nên $%s$ và $%s$ "
                    % (a, t, b, t, ">" if t > 0 else "<", a, b) +
                    (r"\textbf{cùng hướng}" if t > 0 else r"\textbf{ngược hướng}") +
                    r", do đó góc giữa chúng bằng $%d^{\circ}$." % g)
        else:
            v1, v2 = CAP_TD[t]
            h1 = VI_TRI[v1[1]] - VI_TRI[v1[0]]
            h2 = VI_TRI[v2[1]] - VI_TRI[v2[0]]
            g = 0 if h1 * h2 > 0 else 180
            debai = (r"Cho đoạn thẳng $AB$ có trung điểm $M$. Góc giữa hai vectơ "
                     r"$%s$ và $%s$ bằng" % (_vt(*v1), _vt(*v2)))
            giai = (r"Hai vectơ chung điểm đầu $%s$; ba điểm $A$, $M$, $B$ thẳng "
                    r"hàng nên $%s$ và $%s$ " % (v1[0], _vt(*v1), _vt(*v2)) +
                    (r"\textbf{cùng hướng}" if g == 0 else r"\textbf{ngược hướng}") +
                    r", do đó góc giữa chúng bằng $%d^{\circ}$." % g)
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
        debai = (r"Cho hai vectơ $%s$, $%s$ có $\left|%s\right| = %d$, "
                 r"$\left|%s\right| = %d$ và góc giữa chúng bằng "
                 r"$%d^{\circ}$. Tính $%s \cdot %s$."
                 % (a, b, a, p, b, q, goc, a, b))
        giai = (r"Định nghĩa tích vô hướng:"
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
        debai = (r"Cho hai vectơ $%s$, $%s$ có $\left|%s\right| = %d$, "
                 r"$\left|%s\right| = %d$ và góc giữa chúng bằng "
                 r"$%d^{\circ}$. Tính $%s \cdot %s$."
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
         r"tích vô hướng có tính \textbf{giao hoán}"),
        (r"$%s \cdot \left(%s + %s\right) = %s \cdot %s + %s \cdot %s$"
         % (a, b, c, a, b, a, c),
         r"tích vô hướng \textbf{phân phối} đối với phép cộng vectơ"),
        (r"$%s \cdot %s = \left|%s\right|^{2}$" % (a, a, a),
         r"bình phương vô hướng của một vectơ bằng bình phương độ dài của nó"),
    ]
    SAI = [
        loi(1, r"$%s \cdot %s = -\,%s \cdot %s$" % (a, b, b, a)),
        loi(2, r"$%s \cdot \left(%s + %s\right) = %s \cdot %s \cdot %s$"
            % (a, b, c, a, b, c)),
        loi(3, r"$%s \cdot %s = \left|%s\right|$" % (a, a, a)),
        loi(4, r"$%s \cdot %s = 0$ thì $%s = \overrightarrow{0}$ hoặc "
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
        debai = (r"Cho ba vectơ $%s$, $%s$, $%s$ tuỳ ý. Khẳng định nào sau "
                 r"đây \textbf{đúng}?" % (a, b, c))
        giai = (r"Khẳng định $%s$ chính là %s." % (dung.strip("$"), ten_tc) +
                "\\\\\n"
                r"Đặc biệt lưu ý khẳng định ``$%s \cdot %s = 0$ thì $%s$ hoặc "
                r"$%s$ bằng $\overrightarrow{0}$'' là \textbf{sai}: tích vô "
                r"hướng bằng $0$ còn xảy ra khi hai vectơ \textbf{vuông góc} "
                r"với nhau." % (a, b, a, b))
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
        debai = (r"Trên mặt phẳng, chất điểm $A$ chịu tác dụng của ba lực "
                 r"$\overrightarrow{F_1}$, $\overrightarrow{F_2}$, "
                 r"$\overrightarrow{F_3}$ và ở trạng thái cân bằng. Biết "
                 r"$\left|\overrightarrow{F_1}\right| = %d\ \text{N}$, "
                 r"$\left|\overrightarrow{F_2}\right| = %d\ \text{N}$ và góc "
                 r"giữa hai vectơ $\overrightarrow{F_1}$, "
                 r"$\overrightarrow{F_2}$ bằng $60^{\circ}$. Tính độ lớn của "
                 r"lực $\overrightarrow{F_3}$." % (p, q))
        giai = (r"Chất điểm cân bằng nên $\overrightarrow{F_1} + "
                r"\overrightarrow{F_2} + \overrightarrow{F_3} = "
                r"\overrightarrow{0}$, suy ra $\overrightarrow{F_3} = "
                r"-\left(\overrightarrow{F_1} + \overrightarrow{F_2}\right)$ "
                r"và do đó $\left|\overrightarrow{F_3}\right| = "
                r"\left|\overrightarrow{F_1} + \overrightarrow{F_2}\right|$."
                "\\\\\n"
                r"Bình phương vô hướng:"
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
                r"Vậy $\left|\overrightarrow{F_3}\right| = \sqrt{%d} = "
                r"%d\ \text{N}$." % (k * k, k))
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

        debai = (r"Một chất điểm $A$ chịu tác dụng của ba lực "
                 r"$\overrightarrow{F_1}$, $\overrightarrow{F_2}$, "
                 r"$\overrightarrow{F_3}$ và ở trạng thái cân bằng. Biết "
                 r"$\left|\overrightarrow{F_1}\right| = %d\ \text{N}$, "
                 r"$\left|\overrightarrow{F_2}\right| = %d\ \text{N}$ và góc "
                 r"giữa $\overrightarrow{F_1}$, $\overrightarrow{F_2}$ bằng "
                 r"$60^{\circ}$." % (p, q))

        hoi_a = (r"Tính tích vô hướng $\overrightarrow{F_1} \cdot "
                 r"\overrightarrow{F_2}$.")
        giai_a = (r"$\overrightarrow{F_1} \cdot \overrightarrow{F_2} = "
                  r"\left|\overrightarrow{F_1}\right|\cdot"
                  r"\left|\overrightarrow{F_2}\right|\cdot\cos 60^{\circ} = "
                  r"%d\cdot %d\cdot\dfrac{1}{2} = %s$." % (p, q, tich_tex))

        hoi_b = (r"Chứng tỏ rằng $\overrightarrow{F_3} = "
                 r"-\left(\overrightarrow{F_1} + "
                 r"\overrightarrow{F_2}\right)$.")
        giai_b = (r"Chất điểm ở trạng thái cân bằng nghĩa là tổng các lực "
                  r"tác dụng lên nó bằng vectơ-không:"
                  "\\\\\n"
                  r"$\overrightarrow{F_1} + \overrightarrow{F_2} + "
                  r"\overrightarrow{F_3} = \overrightarrow{0}$."
                  "\\\\\n"
                  r"Chuyển vế: $\overrightarrow{F_3} = "
                  r"-\left(\overrightarrow{F_1} + "
                  r"\overrightarrow{F_2}\right)$.")

        hoi_c = (r"Tính độ lớn của lực $\overrightarrow{F_3}$.")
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
                  r"Vậy $\left|\overrightarrow{F_3}\right| = \sqrt{%d} = "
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

        debai = (r"Cho tam giác $ABC$ và điểm $M$ nằm trên cạnh $BC$ sao cho "
                 r"$%s = %s\,%s$ (xem hình vẽ). Hãy phân tích $%s$ theo hai "
                 r"vectơ $%s$ và $%s$."
                 % (_vt("B", "M"), _ps(tu, mau), _vt("B", "C"),
                    _vt("A", "M"), _vt("A", "B"), _vt("A", "C")))
        giai = (r"Dùng quy tắc ba điểm: $%s = %s + %s$."
                % (_vt("A", "M"), _vt("A", "B"), _vt("B", "M")) +
                "\\\\\n"
                r"Mà $%s = %s\,%s$ và $%s = %s - %s$, nên"
                % (_vt("B", "M"), _ps(tu, mau), _vt("B", "C"),
                   _vt("B", "C"), _vt("A", "C"), _vt("A", "B")) +
                "\\\\\n"
                r"$%s = %s + %s\left(%s - %s\right) = "
                r"\left(1 - %s\right)%s + %s\,%s$."
                % (_vt("A", "M"), _vt("A", "B"), _ps(tu, mau),
                   _vt("A", "C"), _vt("A", "B"), _ps(tu, mau),
                   _vt("A", "B"), _ps(tu, mau), _vt("A", "C")) +
                "\\\\\n"
                r"Vậy $%s = %s\,%s + %s\,%s$."
                % (_vt("A", "M"), hs_ab, _vt("A", "B"),
                   hs_ac, _vt("A", "C")) +
                "\\\\\n"
                r"Chú ý tổng hai hệ số luôn bằng $1$ vì $M$ nằm trên đường "
                r"thẳng $BC$.")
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

        debai = (r"Cho tam giác $%s$ có trọng tâm $%s$; gọi $%s$ là trung "
                 r"điểm của cạnh $%s$ (xem hình vẽ)." % (ten, G, I, B + C))

        hoi_a = r"Chứng minh $%s + %s = 2%s$." % (_vt(A, B), _vt(A, C),
                                                  _vt(A, I))
        giai_a = (r"Vì $%s$ là trung điểm $%s$ nên $%s + %s = %s$." %
                  (I, B + C, _vt(I, B), _vt(I, C), kh) +
                  "\\\\\n"
                  r"Dùng quy tắc ba điểm: $%s = %s + %s$ và $%s = %s + %s$."
                  % (_vt(A, B), _vt(A, I), _vt(I, B),
                     _vt(A, C), _vt(A, I), _vt(I, C)) +
                  "\\\\\n"
                  r"Cộng lại: $%s + %s = 2%s + \left(%s + %s\right) = 2%s$."
                  % (_vt(A, B), _vt(A, C), _vt(A, I), _vt(I, B),
                     _vt(I, C), _vt(A, I)))

        hoi_b = r"Chứng minh $%s = \dfrac{1}{3}\left(%s + %s\right)$." % (
            _vt(A, G), _vt(A, B), _vt(A, C))
        giai_b = (r"Trọng tâm $%s$ nằm trên trung tuyến $%s$ với "
                  r"$%s = \dfrac{2}{3}%s$." % (G, A + I, _vt(A, G), _vt(A, I)) +
                  "\\\\\n"
                  r"Theo ý trên $%s = \dfrac{1}{2}\left(%s + %s\right)$, nên"
                  % (_vt(A, I), _vt(A, B), _vt(A, C)) +
                  "\\\\\n"
                  r"$%s = \dfrac{2}{3}\cdot\dfrac{1}{2}\left(%s + %s\right) "
                  r"= \dfrac{1}{3}\left(%s + %s\right)$."
                  % (_vt(A, G), _vt(A, B), _vt(A, C),
                     _vt(A, B), _vt(A, C)))

        hoi_c = r"Chứng minh $%s + %s + %s = %s$." % (
            _vt(G, A), _vt(G, B), _vt(G, C), kh)
        giai_c = (r"Từ ý b) ta có $%s = \dfrac{1}{3}\left(%s + %s\right)$, "
                  r"tức là $3%s = %s + %s$."
                  % (_vt(A, G), _vt(A, B), _vt(A, C),
                     _vt(A, G), _vt(A, B), _vt(A, C)) +
                  "\\\\\n"
                  r"Mặt khác $%s = %s + %s$ và $%s = %s + %s$."
                  % (_vt(A, B), _vt(A, G), _vt(G, B),
                     _vt(A, C), _vt(A, G), _vt(G, C)) +
                  "\\\\\n"
                  r"Thay vào: $3%s = 2%s + %s + %s$, suy ra "
                  r"$%s = %s + %s$."
                  % (_vt(A, G), _vt(A, G), _vt(G, B), _vt(G, C),
                     _vt(A, G), _vt(G, B), _vt(G, C)) +
                  "\\\\\n"
                  r"Mà $%s = -%s$, nên $%s + %s + %s = %s$."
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

def _tf_pool(ma, ds):
    r"""Một ý Đúng/Sai gồm nhiều phương án (CLAUDE THEM 03/12/2026 - cô Lan duyệt lại).
    ds: [(dung, noi_dung_latex, loi_giai, nn, kiem)]; kiem() tính lại bằng số, phải khớp `dung`.
    Bắt buộc >= 3 phương án ĐÚNG và >= 3 SAI (quy tắc cô Lan 01/12/2026); ý sai gắn mã lỗi NN của đơn vị."""
    n_d = sum(1 for x in ds if x[0])
    if n_d < 3 or len(ds) - n_d < 3:
        raise CauHongError("_tf_pool: moi y can >= 3 dung va >= 3 sai (co %d dung, %d sai)" % (n_d, len(ds) - n_d))
    out = []
    for dung, nd, giai, nn, kiem in ds:
        if bool(kiem()) != bool(dung):
            raise CauHongError("_tf_pool: khang dinh khong khop dap an: %r" % nd[:50])
        if dung:
            out.append((y_dung(ma, r"{\True %s}" % nd), "Đúng. " + giai))
        else:
            out.append((y_sai(ma, _ma_tf(ma, nn), r"{%s}" % nd), "Sai. " + giai))
    return out


def L10_C4_TF_A_01(socau, socot=1):
    r"""Đúng/Sai - hình bình hành tâm O: vectơ bằng nhau, vectơ-không, tổng hai vectơ, độ dài của tổng.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    CLAUDE VIET LAI 03/12/2026 (cô Lan duyệt lại): mỗi ý >= 3 đúng + >= 3 sai, ý sai gắn mã lỗi theo bảng đơn vị;
    chân trị mỗi khẳng định được tính lại bằng toạ độ hình (không tin khai báo).
    a) NB038 vectơ bằng nhau; b) TH040 tổng hai vectơ; c) VD040 tâm O; d) VDC040 độ dài của tổng.
    """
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
        debai = (r"Cho hình bình hành $%s$ có hai đường chéo cắt nhau tại "
                 r"$%s$ (xem hình vẽ)." % (ten, O))

        # --- toạ độ đúng của hình để tự kiểm chân trị
        P = {A: (1.0, 2.2), B: (4.6, 2.2), C: (3.6, 0.0), D: (0.0, 0.0), O: (2.3, 1.1)}
        V = lambda X, Y: (P[Y][0] - P[X][0], P[Y][1] - P[X][1])
        cong = lambda u, w: (u[0] + w[0], u[1] + w[1])
        bang = lambda u, w: abs(u[0] - w[0]) < 1e-9 and abs(u[1] - w[1]) < 1e-9
        dai = lambda u: math.hypot(u[0], u[1])
        gan = lambda x, y: abs(x - y) < 1e-9
        v = _vt
        mo = lambda x: r"\left|%s\right|" % x
        zero = (0.0, 0.0)

        ds_a = [
            (True, r"$%s = %s$" % (v(A, B), v(D, C)),
             r"$%s$ và $%s$ là hai cạnh đối của hình bình hành nên song song, bằng nhau và cùng hướng." % (A + B, D + C),
             0, lambda: bang(V(A, B), V(D, C))),
            (True, r"$%s = %s$" % (v(A, D), v(B, C)),
             r"$%s$ và $%s$ là hai cạnh đối nên cùng hướng và cùng độ dài." % (A + D, B + C),
             0, lambda: bang(V(A, D), V(B, C))),
            (True, r"$%s = %s$" % (v(A, O), v(O, C)),
             r"$%s$ là trung điểm của $%s$ nên hai vectơ cùng hướng và cùng độ dài." % (O, A + C),
             0, lambda: bang(V(A, O), V(O, C))),
            (True, r"$%s = %s$" % (v(B, O), v(O, D)),
             r"$%s$ là trung điểm của $%s$ nên hai vectơ cùng hướng và cùng độ dài." % (O, B + D),
             0, lambda: bang(V(B, O), V(O, D))),
            (True, r"$%s = 0$" % mo(kh),
             r"Độ dài của vectơ-không bằng $0$.", 0, lambda: True),
            (False, r"$%s = %s$" % (v(A, B), v(C, D)),
             r"$%s$ và $%s$ cùng độ dài nhưng \textbf{ngược hướng}, chúng là hai vectơ đối nhau." % (v(A, B), v(C, D)),
             1, lambda: bang(V(A, B), V(C, D))),
            (False, r"$%s = %s$" % (v(A, O), v(A, C)),
             r"$%s$ và $%s$ cùng hướng nhưng $%s$ chỉ bằng một nửa $%s$ nên không bằng nhau." % (v(A, O), v(A, C), v(A, O), v(A, C)),
             3, lambda: bang(V(A, O), V(A, C))),
            (False, r"$%s = 1$" % mo(kh),
             r"Vectơ-không có độ dài bằng $0$, không phải $1$.", 4, lambda: gan(0.0, 1.0)),
            (False, r"$%s = %s$" % (mo(v(A, C)), mo(v(B, D))),
             r"Hai đường chéo của hình bình hành nói chung \textbf{không} bằng nhau (chỉ bằng nhau khi là hình chữ nhật).",
             10, lambda: gan(dai(V(A, C)), dai(V(B, D)))),
        ]
        ds_b = [
            (True, r"$%s + %s = %s$" % (v(A, B), v(A, D), v(A, C)),
             r"Đây là quy tắc hình bình hành: tổng hai vectơ chung điểm đầu $%s$ là vectơ đường chéo xuất phát từ $%s$." % (A, A),
             0, lambda: bang(cong(V(A, B), V(A, D)), V(A, C))),
            (True, r"$%s + %s = %s$" % (v(A, B), v(B, C), v(A, C)),
             r"Quy tắc ba điểm: điểm cuối của vectơ thứ nhất là điểm đầu của vectơ thứ hai.",
             0, lambda: bang(cong(V(A, B), V(B, C)), V(A, C))),
            (True, r"$%s + %s = %s$" % (v(D, A), v(D, C), v(D, B)),
             r"Quy tắc hình bình hành cho hai vectơ chung điểm đầu $%s$." % D,
             0, lambda: bang(cong(V(D, A), V(D, C)), V(D, B))),
            (True, r"$%s + %s = %s$" % (v(B, A), v(B, C), v(B, D)),
             r"Quy tắc hình bình hành cho hai vectơ chung điểm đầu $%s$." % B,
             0, lambda: bang(cong(V(B, A), V(B, C)), V(B, D))),
            (False, r"$%s + %s = %s$" % (v(A, B), v(A, D), v(B, D)),
             r"$%s$ là vectơ \textbf{hiệu} $%s - %s$; tổng là đường chéo $%s$ xuất phát từ $%s$." % (v(B, D), v(A, D), v(A, B), v(A, C), A),
             3, lambda: bang(cong(V(A, B), V(A, D)), V(B, D))),
            (False, r"$%s + %s = %s$" % (v(A, B), v(B, C), v(C, A)),
             r"Kết quả bị \textbf{đảo chiều}: tổng đúng là $%s$, không phải $%s$." % (v(A, C), v(C, A)),
             2, lambda: bang(cong(V(A, B), V(B, C)), V(C, A))),
            (False, r"$%s + %s = %s$" % (v(A, B), v(C, D), v(A, C)),
             r"Hai vectơ này không chung điểm đầu, không áp dụng được quy tắc hình bình hành; thực ra $%s = %s$ nên tổng bằng $%s$." % (v(C, D), r"-" + v(A, B), kh),
             5, lambda: bang(cong(V(A, B), V(C, D)), V(A, C))),
            (False, r"$%s + %s = %s$" % (v(A, B), v(A, D), kh),
             r"$%s$ và $%s$ không đối nhau nên tổng khác vectơ-không; tổng bằng $%s$." % (v(A, B), v(A, D), v(A, C)),
             6, lambda: bang(cong(V(A, B), V(A, D)), zero)),
            (False, r"$%s + %s = %s$" % (v(A, B), v(C, B), v(A, C)),
             r"Hai vectơ không nối tiếp nhau (chung điểm cuối $%s$) nên không dùng quy tắc ba điểm được." % B,
             1, lambda: bang(cong(V(A, B), V(C, B)), V(A, C))),
        ]
        ds_c = [
            (True, r"$%s + %s = %s$" % (v(O, A), v(O, C), kh),
             r"$%s$ là trung điểm của $%s$ nên $%s$ và $%s$ là hai vectơ đối nhau." % (O, A + C, v(O, A), v(O, C)),
             0, lambda: bang(cong(V(O, A), V(O, C)), zero)),
            (True, r"$%s + %s = %s$" % (v(O, B), v(O, D), kh),
             r"$%s$ là trung điểm của $%s$ nên $%s$ và $%s$ là hai vectơ đối nhau." % (O, B + D, v(O, B), v(O, D)),
             0, lambda: bang(cong(V(O, B), V(O, D)), zero)),
            (True, r"$%s + %s = 2%s$" % (v(A, B), v(A, D), v(A, O)),
             r"$%s + %s = %s$ (quy tắc hình bình hành) và $%s = 2%s$ vì $%s$ là trung điểm $%s$." % (v(A, B), v(A, D), v(A, C), v(A, C), v(A, O), O, A + C),
             0, lambda: bang(cong(V(A, B), V(A, D)), (2 * V(A, O)[0], 2 * V(A, O)[1]))),
            (True, r"$%s + %s + %s + %s = %s$" % (v(O, A), v(O, B), v(O, C), v(O, D), kh),
             r"Nhóm $(%s + %s) + (%s + %s)$, mỗi nhóm bằng vectơ-không." % (v(O, A), v(O, C), v(O, B), v(O, D)),
             0, lambda: bang(cong(cong(V(O, A), V(O, B)), cong(V(O, C), V(O, D))), zero)),
            (False, r"$%s + %s = %s$" % (v(O, A), v(O, B), kh),
             r"$%s$ là trung điểm của $%s$ chứ không phải của $%s$ nên $%s$ và $%s$ không đối nhau." % (O, A + C, A + B, v(O, A), v(O, B)),
             6, lambda: bang(cong(V(O, A), V(O, B)), zero)),
            (False, r"$%s + %s = %s$" % (v(A, B), v(A, D), v(A, O)),
             r"Tổng bằng $%s = 2%s$, \textbf{gấp đôi} $%s$." % (v(A, C), v(A, O), v(A, O)),
             9, lambda: bang(cong(V(A, B), V(A, D)), V(A, O))),
            (False, r"$%s + %s = 2%s$" % (v(A, B), v(A, D), v(O, A)),
             r"$%s$ và $%s$ \textbf{ngược hướng}: tổng đúng là $2%s$." % (v(A, C), v(O, A), v(A, O)),
             2, lambda: bang(cong(V(A, B), V(A, D)), (2 * V(O, A)[0], 2 * V(O, A)[1]))),
            (False, r"$%s + %s = 2%s$" % (v(A, B), v(A, D), v(A, C)),
             r"Tổng bằng $%s$, không phải $2%s$." % (v(A, C), v(A, C)),
             9, lambda: bang(cong(V(A, B), V(A, D)), (2 * V(A, C)[0], 2 * V(A, C)[1]))),
        ]
        ds_d = [
            (True, r"$%s = %s$" % (mo(v(A, B) + " + " + v(A, D)), A + C),
             r"$%s + %s = %s$ nên độ dài của tổng là độ dài đoạn $%s$." % (v(A, B), v(A, D), v(A, C), A + C),
             0, lambda: gan(dai(cong(V(A, B), V(A, D))), dai(V(A, C)))),
            (True, r"$%s = 2%s$" % (mo(v(A, B) + " + " + v(A, D)), A + O),
             r"$%s = %s$ và $%s = 2%s$ vì $%s$ là trung điểm $%s$." % (v(A, B) + " + " + v(A, D), v(A, C), A + C, A + O, O, A + C),
             0, lambda: gan(dai(cong(V(A, B), V(A, D))), 2 * dai(V(A, O)))),
            (True, r"$%s = 0$" % mo(v(O, A) + " + " + v(O, B) + " + " + v(O, C) + " + " + v(O, D)),
             r"Hai cặp vectơ đối nhau nên tổng bằng $%s$, độ dài bằng $0$." % kh,
             0, lambda: True),
            (True, r"$%s = 0$" % mo(v(A, B) + " + " + v(C, D)),
             r"$%s = %s$ nên $%s + %s = %s$." % (v(C, D), r"-" + v(A, B), v(A, B), v(C, D), kh),
             0, lambda: gan(dai(cong(V(A, B), V(C, D))), 0.0)),
            (False, r"$%s = %s + %s$" % (mo(v(A, B) + " + " + v(A, D)), A + B, A + D),
             r"Độ dài của tổng nói chung \textbf{nhỏ hơn} tổng hai độ dài: $%s = %s$ còn $%s + %s$ lớn hơn $%s$ (bất đẳng thức tam giác)." % (mo(v(A, B) + " + " + v(A, D)), A + C, A + B, A + D, A + C),
             7, lambda: gan(dai(cong(V(A, B), V(A, D))), dai(V(A, B)) + dai(V(A, D)))),
            (False, r"$%s = %s$" % (mo(v(A, B) + " + " + v(A, D)), B + D),
             r"$%s$ là độ dài đường chéo \textbf{kia}; tổng bằng $%s$." % (B + D, A + C),
             3, lambda: gan(dai(cong(V(A, B), V(A, D))), dai(V(B, D)))),
            (False, r"$%s = %s$" % (mo(v(A, B) + " + " + v(A, D)), A + O),
             r"Tổng bằng $%s = 2%s$, \textbf{gấp đôi} $%s$." % (A + C, A + O, A + O),
             9, lambda: gan(dai(cong(V(A, B), V(A, D))), dai(V(A, O)))),
        ]
        ds_abcd = (_tf_pool(MA_A, ds_a), _tf_pool(MA_B, ds_b), _tf_pool(MA_C, ds_c), _tf_pool(MA_D, ds_d))
        cauTF += TF_baitoan_du(debai, ds_abcd, hinh, 0, socot)
    return cauTF


def L10_C4_TF_B_01(socau, socot=1):
    r"""Đúng/Sai - vectơ trong mặt phẳng toạ độ; tích vô hướng; nhận dạng tam giác.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    CLAUDE VIET LAI 03/12/2026 (cô Lan duyệt lại): mỗi ý >= 3 đúng + >= 3 sai, ý sai gắn mã lỗi; chân trị tính lại bằng toạ độ.
    Mã 054.05-054.08 là MÃ MỚI do Claude đề xuất (CHỜ cô Lan duyệt, xem data/ma_loi/L10_C4.json).
    """
    gt = []
    while len(gt) < socau:
        p, q, r = random.choice(BO_BA_PYTAGO4[:4])
        xa, ya = random.randint(-3, 3), random.randint(-3, 3)
        sx, sy = random.choice([1, -1]), random.choice([1, -1])
        w = (xa, ya, sx * p, sy * q, r)
        if w not in gt:
            gt.append(w)

    MA_A, MA_B, MA_C, MA_D = ("L10_C4_B10_NB049", "L10_C4_B10_TH051", "L10_C4_B10_VD054", "L10_C4_B10_VDC054")
    cauTF = ''
    for xa, ya, u, v, r in gt:
        xb, yb = xa + u, ya + v
        xc, yc = xa - v, ya + u          # AC vuông góc AB, cùng độ dài
        S = r * r / 2.0
        debai = (r"Trong mặt phẳng toạ độ $Oxy$, cho ba điểm $A%s$, $B%s$, "
                 r"$C%s$." % (_toado(xa, ya), _toado(xb, yb), _toado(xc, yc)))
        A, B, C = (xa, ya), (xb, yb), (xc, yc)
        vec = lambda X, Y: (Y[0] - X[0], Y[1] - X[1])
        gan = lambda x, y: abs(x - y) < 1e-9
        lt = lambda a, b: tuple(a) == tuple(b)
        AB, AC, BC, BA = vec(A, B), vec(A, C), vec(B, C), vec(B, A)
        dd = lambda x: math.hypot(*x)
        vo = lambda a, b: a[0] * b[0] + a[1] * b[1]
        r2 = r"%d\sqrt{2}"
        tdo = lambda a, b: _toado(a, b)

        ds_a = [
            (True, r"$%s = %s$" % (_vt("A", "B"), tdo(u, v)),
             r"Toạ độ vectơ bằng toạ độ điểm cuối trừ toạ độ điểm đầu: $%s = \left(%d - \left(%d\right);\ %d - \left(%d\right)\right) = %s$." % (_vt("A", "B"), xb, xa, yb, ya, tdo(u, v)),
             0, lambda: lt(AB, (u, v))),
            (True, r"$%s = %s$" % (_vt("A", "C"), tdo(-v, u)),
             r"$%s = \left(%d - \left(%d\right);\ %d - \left(%d\right)\right) = %s$." % (_vt("A", "C"), xc, xa, yc, ya, tdo(-v, u)),
             0, lambda: lt(AC, (-v, u))),
            (True, r"$%s = %s$" % (_vt("B", "A"), tdo(-u, -v)),
             r"$%s$ là vectơ đối của $%s$ nên toạ độ đổi dấu." % (_vt("B", "A"), _vt("A", "B")),
             0, lambda: lt(BA, (-u, -v))),
            (True, r"$%s = %s$" % (_vt("B", "C"), tdo(-v - u, u - v)),
             r"$%s = \left(%d - \left(%d\right);\ %d - \left(%d\right)\right) = %s$." % (_vt("B", "C"), xc, xb, yc, yb, tdo(-v - u, u - v)),
             0, lambda: lt(BC, (-v - u, u - v))),
            (False, r"$%s = %s$" % (_vt("A", "B"), tdo(-u, -v)),
             r"$%s$ mới là vectơ $%s$; lấy điểm đầu trừ điểm cuối là ngược." % (tdo(-u, -v), _vt("B", "A")),
             4, lambda: lt(AB, (-u, -v))),
            (False, r"$%s = %s$" % (_vt("A", "B"), tdo(v, u)),
             r"Hoành độ là $x_B - x_A = %d$, tung độ là $y_B - y_A = %d$; không được đảo thứ tự." % (u, v),
             1, lambda: lt(AB, (v, u))),
            (False, r"$%s = %s$" % (_vt("A", "B"), tdo(-u, v)),
             r"Hoành độ đúng là $x_B - x_A = %d$, sai dấu ở hoành độ." % u,
             2, lambda: lt(AB, (-u, v))),
            (False, r"$%s = %s$" % (_vt("A", "B"), tdo(u, -v)),
             r"Tung độ đúng là $y_B - y_A = %d$, sai dấu ở tung độ." % v,
             3, lambda: lt(AB, (u, -v))),
        ]
        ds_b = [
            (True, r"$AB = %d$" % r,
             r"$AB = \sqrt{\left(%d\right)^2 + \left(%d\right)^2} = \sqrt{%d} = %d$." % (u, v, u * u + v * v, r),
             0, lambda: gan(dd(AB), r)),
            (True, r"$AC = %d$" % r,
             r"$AC = \sqrt{\left(%d\right)^2 + \left(%d\right)^2} = \sqrt{%d} = %d$." % (-v, u, u * u + v * v, r),
             0, lambda: gan(dd(AC), r)),
            (True, r"$BC = %s$" % (r2 % r),
             r"$BC = \sqrt{\left(%d\right)^2 + \left(%d\right)^2} = \sqrt{%d} = %s$." % (-v - u, u - v, 2 * r * r, r2 % r),
             0, lambda: gan(dd(BC), r * math.sqrt(2))),
            (True, r"$AB^2 = %d$" % (r * r),
             r"$AB^2 = \left(%d\right)^2 + \left(%d\right)^2 = %d$." % (u, v, r * r),
             0, lambda: gan(dd(AB) ** 2, r * r)),
            (False, r"$AB = %d$" % (abs(u) + abs(v)),
             r"$%d$ là tổng hai toạ độ chứ không phải độ dài; $AB = \sqrt{%d} = %d$." % (abs(u) + abs(v), u * u + v * v, r),
             2, lambda: gan(dd(AB), abs(u) + abs(v))),
            (False, r"$AB = %d$" % (u * u + v * v),
             r"$%d$ là $AB^2$; còn phải \textbf{lấy căn}: $AB = \sqrt{%d} = %d$." % (u * u + v * v, u * u + v * v, r),
             1, lambda: gan(dd(AB), u * u + v * v)),
            (False, r"$AB = %d$" % abs(abs(u) - abs(v)),
             r"Độ dài không phải hiệu hai giá trị tuyệt đối của toạ độ; $AB = \sqrt{%d} = %d$." % (u * u + v * v, r),
             3, lambda: gan(dd(AB), abs(abs(u) - abs(v)))),
            (False, r"$AB = %d$" % (r + 1),
             r"Tính lại: $AB = \sqrt{%d} = %d$, không phải $%d$." % (u * u + v * v, r, r + 1),
             4, lambda: gan(dd(AB), r + 1)),
            (False, r"$BC = %d$" % (2 * r),
             r"$BC = \sqrt{%d} = %s$, không phải $%d$." % (2 * r * r, r2 % r, 2 * r),
             4, lambda: gan(dd(BC), 2 * r)),
        ]
        ds_c = [
            (True, r"Tam giác $ABC$ vuông tại $A$",
             r"$%s \cdot %s = \left(%d\right)\left(%d\right) + \left(%d\right)\left(%d\right) = 0$ nên $AB \perp AC$." % (_vt("A", "B"), _vt("A", "C"), u, -v, v, u),
             0, lambda: vo(AB, AC) == 0),
            (True, r"Tam giác $ABC$ cân tại $A$",
             r"$AB = AC = %d$." % r, 0, lambda: gan(dd(AB), dd(AC))),
            (True, r"Tam giác $ABC$ vuông cân tại $A$",
             r"Có $AB \perp AC$ và $AB = AC = %d$." % r, 0, lambda: vo(AB, AC) == 0 and gan(dd(AB), dd(AC))),
            (True, r"$%s \cdot %s = 0$" % (_vt("A", "B"), _vt("A", "C")),
             r"$%d \cdot (%d) + %d \cdot %d = 0$." % (u, -v, v, u), 0, lambda: vo(AB, AC) == 0),
            (False, r"Tam giác $ABC$ vuông tại $A$ nhưng \textbf{không} cân",
             r"Vì $AB = AC = %d$ nên tam giác còn \textbf{cân} tại $A$ (vuông cân)." % r,
             1, lambda: vo(AB, AC) == 0 and not gan(dd(AB), dd(AC))),
            (False, r"Tam giác $ABC$ cân tại $A$ nhưng \textbf{không} vuông",
             r"$%s \cdot %s = 0$ nên tam giác còn \textbf{vuông} tại $A$." % (_vt("A", "B"), _vt("A", "C")),
             2, lambda: gan(dd(AB), dd(AC)) and not vo(AB, AC) == 0),
            (False, r"Tam giác $ABC$ là tam giác đều",
             r"$AB = AC = %d$ nhưng $BC = %s \ne %d$ nên không đều." % (r, r2 % r, r),
             3, lambda: gan(dd(AB), dd(BC)) and gan(dd(AB), dd(AC))),
            (False, r"Góc $A$ của tam giác $ABC$ là góc tù",
             r"$%s \cdot %s = 0$ nên góc $A$ là góc \textbf{vuông}." % (_vt("A", "B"), _vt("A", "C")),
             4, lambda: vo(AB, AC) < 0),
        ]
        ds_d = [
            (True, r"Diện tích tam giác $ABC$ bằng $%s$" % _xx4(S),
             r"Tam giác vuông tại $A$ nên $S = \dfrac{1}{2}\cdot AB\cdot AC = \dfrac{1}{2}\cdot %d\cdot %d = %s$." % (r, r, _xx4(S)),
             0, lambda: gan(abs(AB[0] * AC[1] - AB[1] * AC[0]) / 2.0, S)),
            (True, r"Chu vi tam giác $ABC$ bằng $%d\left(2 + \sqrt{2}\right)$" % r,
             r"$AB + AC + BC = %d + %d + %s$." % (r, r, r2 % r),
             0, lambda: gan(dd(AB) + dd(AC) + dd(BC), r * (2 + math.sqrt(2)))),
            (True, r"Bán kính đường tròn ngoại tiếp tam giác $ABC$ bằng $\dfrac{%s}{2}$" % (r2 % r),
             r"Tam giác vuông tại $A$ nên bán kính ngoại tiếp bằng một nửa cạnh huyền $BC = %s$." % (r2 % r),
             0, lambda: gan(dd(BC) / 2, r * math.sqrt(2) / 2)),
            (True, r"Đường cao kẻ từ $A$ của tam giác $ABC$ bằng $\dfrac{%s}{2}$" % (r2 % r),
             r"Tam giác vuông cân tại $A$ nên đường cao ứng với cạnh huyền bằng nửa cạnh huyền: $\dfrac{%s}{2}$." % (r2 % r),
             0, lambda: gan(2 * S / dd(BC), r * math.sqrt(2) / 2)),
            (False, r"Diện tích tam giác $ABC$ bằng $%d$" % (r * r),
             r"$%d$ là tích $AB\cdot AC$; diện tích tam giác vuông bằng \textbf{một nửa} tích hai cạnh góc vuông, tức $%s$." % (r * r, _xx4(S)),
             5, lambda: gan(S, r * r)),
            (False, r"Diện tích tam giác $ABC$ bằng $\dfrac{%d\sqrt{2}}{2}$" % (r * r),
             r"Đã lấy cạnh huyền $BC$ làm cạnh góc vuông; $S = \dfrac{1}{2}\cdot AB\cdot AC = %s$." % _xx4(S),
             6, lambda: gan(S, r * r * math.sqrt(2) / 2)),
            (False, r"Bán kính đường tròn ngoại tiếp tam giác $ABC$ bằng $%s$" % (r2 % r),
             r"Bán kính bằng \textbf{một nửa} cạnh huyền: $\dfrac{%s}{2}$, không phải $%s$." % (r2 % r, r2 % r),
             7, lambda: gan(dd(BC) / 2, r * math.sqrt(2))),
            (False, r"Chu vi tam giác $ABC$ bằng $%d$" % (3 * r),
             r"Cạnh huyền $BC = %s$ lớn hơn cạnh góc vuông, không bằng $%d$; chu vi là $%d\left(2 + \sqrt{2}\right)$." % (r2 % r, r, r),
             8, lambda: gan(dd(AB) + dd(AC) + dd(BC), 3 * r)),
        ]
        ds_abcd = (_tf_pool(MA_A, ds_a), _tf_pool(MA_B, ds_b), _tf_pool(MA_C, ds_c), _tf_pool(MA_D, ds_d))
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
        debai = (r"Trong mặt phẳng toạ độ $Oxy$, cho tam giác $DBC$ với "
                 r"$D%s$, $B%s$, $C%s$. Gọi $A$ là trung điểm của $BC$. "
                 r"Tính độ dài trung tuyến $DA$."
                 % (_toado(xd, yd), _toado(xb, yb), _toado(xc, yc)))
        giai = (r"Trung điểm $A$ của $BC$ có toạ độ "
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
        debai = (r"Một ca nô xuất phát từ vị trí $A%s$ trên mặt phẳng toạ độ "
                 r"$Oxy$ (đơn vị trên mỗi trục là ki-lô-mét) và chuyển động "
                 r"thẳng đều với vectơ vận tốc $\overrightarrow{v} = %s$ "
                 r"(đơn vị: km/h). Tìm \textbf{hoành độ} vị trí của ca nô "
                 r"sau $%d$ giờ." % (_toado(x0, y0), _toado(vx, vy), t))
        giai = (r"Độ dịch chuyển sau $%d$ giờ là $%d\overrightarrow{v} = %s$."
                % (t, t, _toado(t * vx, t * vy)) +
                "\\\\\n"
                r"Hoành độ vị trí mới: $%d + %d\cdot\left(%d\right) = %d$."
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
        debai = (r"Trong mặt phẳng toạ độ $Oxy$, cho tam giác $ABC$ với "
                 r"$A%s$, $B%s$, $C%s$. Tính diện tích tam giác $ABC$."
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
        debai = (r"Chất điểm $A$ chịu tác dụng của ba lực "
                 r"$\overrightarrow{F_1}$, $\overrightarrow{F_2}$, "
                 r"$\overrightarrow{F_3}$ và ở trạng thái cân bằng. Biết "
                 r"$\left|\overrightarrow{F_1}\right| = %d\ \text{N}$, "
                 r"$\left|\overrightarrow{F_2}\right| = %d\ \text{N}$, góc "
                 r"giữa $\overrightarrow{F_1}$ và $\overrightarrow{F_2}$ "
                 r"bằng $60^{\circ}$. Tính $\left|\overrightarrow{F_3}\right|$ "
                 r"(đơn vị: N)." % (p, q))
        giai = (r"Cân bằng nên $\overrightarrow{F_3} = "
                r"-\left(\overrightarrow{F_1} + \overrightarrow{F_2}\right)$, "
                r"do đó $\left|\overrightarrow{F_3}\right| = "
                r"\left|\overrightarrow{F_1} + \overrightarrow{F_2}\right|$."
                "\\\\\n"
                r"$\left|\overrightarrow{F_1} + \overrightarrow{F_2}\right|^2 "
                r"= %d^2 + %d^2 + 2\cdot %d\cdot %d\cdot\cos 60^{\circ} = %d$."
                % (p, q, p, q, p * p + q * q + p * q) +
                "\\\\\n"
                r"Vậy $\left|\overrightarrow{F_3}\right| = \sqrt{%d} = %d$."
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
    BO = [("trung điểm của cạnh $BC$", "M", 2,
           r"$M$ là trung điểm $BC$ nên $\overrightarrow{AM} = "
           r"\dfrac{1}{2}\left(\overrightarrow{AB} + "
           r"\overrightarrow{AC}\right)$."),
          ("trọng tâm của tam giác $ABC$", "G", 3,
           r"$G$ là trọng tâm nên $\overrightarrow{AG} = "
           r"\dfrac{2}{3}\overrightarrow{AI}$ với $I$ là trung điểm $BC$; "
           r"mà $\overrightarrow{AI} = \dfrac{1}{2}\left(\overrightarrow{AB} "
           r"+ \overrightarrow{AC}\right)$, nên $\overrightarrow{AG} = "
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
        debai = (r"Cho tam giác $ABC$ và điểm $%s$ là %s. Biết "
                 r"$\overrightarrow{A%s} = \dfrac{1}{n}\left("
                 r"\overrightarrow{AB} + \overrightarrow{AC}\right)$. "
                 r"Tìm số nguyên dương $n$." % (ten, mo_ta, ten))
        giai = ly_do + "\\\\\n" + r"Vậy $n = %d$." % kq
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

        debai = (r"Trên mặt phẳng toạ độ $Oxy$ (đơn vị trên mỗi trục là "
                 r"ki-lô-mét), một ca nô xuất phát từ vị trí $A%s$ và chuyển "
                 r"động thẳng đều với vectơ vận tốc $\overrightarrow{v} = %s$ "
                 r"(đơn vị: km/h)." % (_toado(x0, y0), _toado(vx, vy)))

        hoi_a = r"Tính tốc độ của ca nô."
        giai_a = (r"Tốc độ là độ lớn của vectơ vận tốc:"
                  "\\\\\n"
                  r"$\left|\overrightarrow{v}\right| = "
                  r"\sqrt{\left(%d\right)^2 + \left(%d\right)^2} = "
                  r"\sqrt{%d} = %d$ (km/h)."
                  % (vx, vy, vx * vx + vy * vy, r))

        hoi_b = r"Tìm toạ độ vị trí $B$ của ca nô sau $%d$ giờ." % t
        giai_b = (r"Chuyển động thẳng đều nên độ dịch chuyển sau $%d$ giờ là "
                  r"$%s = %d\overrightarrow{v} = %s$."
                  % (t, _vt("A", "B"), t, _toado(t * vx, t * vy)) +
                  "\\\\\n"
                  r"Toạ độ $B$ bằng toạ độ $A$ cộng độ dịch chuyển:"
                  "\\\\\n"
                  r"$B\left(%d + %d;\ %d + %d\right) = B%s$."
                  % (x0, t * vx, y0, t * vy, _toado(x1, y1)))

        hoi_c = r"Tính quãng đường ca nô đi được sau $%d$ giờ." % t
        giai_c = (r"Ca nô chạy thẳng đều nên quãng đường bằng tốc độ nhân "
                  r"thời gian:"
                  "\\\\\n"
                  r"$s = %d \cdot %d = %d$ (km)." % (r, t, r * t) +
                  "\\\\\n"
                  r"Kiểm tra lại bằng độ dài $AB$: "
                  r"$AB = \sqrt{\left(%d\right)^2 + \left(%d\right)^2} = %d$ "
                  r"(km), đúng bằng kết quả trên."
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
        ten_hinh = {"hbh": "hình bình hành", "hcn": "hình chữ nhật", "thoi": "hình thoi", "vuong": "hình vuông"}[kieu]
        return dict(kieu=kieu, P=P, canh=[(A, B), (B, C), (C, D), (D, A), (A, C), (B, D)], tam=o,
                    mo=r"Cho %s $%s$ có hai đường chéo cắt nhau tại $%s$ (xem hình vẽ)." % (ten_hinh, ten, o),
                    da_giac=list(ten))
    if kieu == "luc_giac":
        ten = "ABCDEF"
        P = {ten[i]: (2 * math.cos(math.pi / 3 * i), 2 * math.sin(math.pi / 3 * i)) for i in range(6)}
        P["O"] = (0.0, 0.0)
        canh = [(ten[i], ten[(i + 1) % 6]) for i in range(6)] + [("A", "D"), ("B", "E"), ("C", "F")]
        return dict(kieu=kieu, P=P, canh=canh, tam="O", da_giac=list(ten),
                    mo=r"Cho lục giác đều $ABCDEF$ có tâm $O$ (xem hình vẽ).")
    if kieu == "tg_trung_diem":
        A, B, C = "ABC"
        M, N, Q = random.choice([("M", "N", "P"), ("D", "E", "F"), ("I", "J", "K")])
        P = {A: (1.4, 3.0), B: (0.0, 0.0), C: (4.8, 0.0)}
        tb = lambda X, Y: ((P[X][0] + P[Y][0]) / 2, (P[X][1] + P[Y][1]) / 2)
        P[M], P[N], P[Q] = tb(B, C), tb(C, A), tb(A, B)
        return dict(kieu=kieu, P=P, canh=[(A, B), (B, C), (C, A), (M, N), (N, Q), (Q, M)], tam=None, da_giac=[A, B, C],
                    mo=r"Cho tam giác $ABC$ có $%s$, $%s$, $%s$ lần lượt là trung điểm của các cạnh $BC$, $CA$, $AB$ "
                       r"(xem hình vẽ)." % (M, N, Q))
    if kieu == "thang":
        ten = random.choice(["ABCD", "MNPQ"])
        A, B, C, D = ten
        E = "I" if ten == "ABCD" else "E"
        P = {A: (1.0, 2.2), B: (3.2, 2.2), C: (4.4, 0.0), D: (0.0, 0.0), E: (2.2, 0.0)}
        return dict(kieu=kieu, P=P, canh=[(A, B), (B, C), (C, D), (D, A), (A, E), (B, E)], tam=None, da_giac=[A, B, C, D],
                    mo=r"Cho hình thang $%s$ có hai đáy $%s$, $%s$ với $%s = 2%s$; $%s$ là trung điểm của $%s$ (xem hình vẽ)."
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


_C4_TEN_QH = {"cung_phuong": "cùng phương", "cung_huong": "cùng hướng", "nguoc_huong": "ngược hướng", "bang": "bằng"}


def _c4_ly_qh(H, v, qh, ds):
    """Lời giải liệt kê."""
    vv = _vt(*v)
    if qh == "bang":
        dau = r"Các vectơ bằng $%s$ phải cùng hướng và cùng độ dài với $%s$" % (vv, vv)
    elif qh == "cung_phuong":
        dau = (r"Các vectơ cùng phương với $%s$ có giá song song hoặc trùng với đường thẳng $%s$"
               % (vv, v[0] + v[1]))
    else:
        dau = (r"Các vectơ %s với $%s$ phải cùng phương với $%s$ (giá song song hoặc trùng với $%s$) và chỉ về %s phía"
               % (_C4_TEN_QH[qh], vv, vv, v[0] + v[1], "cùng" if qh == "cung_huong" else "ngược"))
    return dau + r": %s. Có $%d$ vectơ." % (_c4_ds_vt(ds) if ds else "không có", len(ds))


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
            for qh, gt in (("cùng hướng", ch), ("ngược hướng", cp and not ch), ("cùng phương", cp),
                           ("không cùng phương", not cp)):
                ra.append((r"$%s$ và $%s$ %s" % (_vt(*u), _vt(*w), qh), gt, u, w, cp, ch))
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
            mo_ta = ("cùng hướng" if p[5] else "ngược hướng") if p[4] else "không cùng phương (giá cắt nhau)"
            ly.append(r"$%s$ và $%s$ %s nên khẳng định ``%s'' %s." % (_vt(*u), _vt(*w), mo_ta, p[0], "đúng" if p[1] else "sai"))
        debai = H["mo"] + r" Khẳng định nào sau đây %s?" % (r"\textbf{đúng}" if hoi_dung else r"\textbf{sai}")
        giai = (r"Hai vectơ cùng phương khi giá của chúng song song hoặc trùng nhau; hai vectơ cùng phương thì cùng hướng "
                r"hoặc ngược hướng.\\ " + r"\\ ".join(ly))
        cau += MC_SA_answer_text(debai, chon[0][0], [loi(4 if p[4] else 2, p[0]) if hoi_dung else loi(98, p[0]) for p in chon[1:4]], giai, _c4_tikz(H), 0, dang)
    return cau


# ---------------------------------------------------------------------
# NB037_MC_B / SA_A: đếm số vectơ khác vectơ-không tạo từ n điểm
# ---------------------------------------------------------------------
def _c4_dem_diem():
    """(đề, đáp số, lời giải, nhiễu): n điểm phân biệt -> n(n - 1) vectơ; có điểm đầu cố định -> n - 1."""
    kieu = random.randint(0, 2)
    if kieu == 0:
        k = random.choice([3, 4, 5, 6])
        ten = {3: "tam giác $ABC$", 4: "tứ giác $ABCD$", 5: "ngũ giác $ABCDE$", 6: "lục giác $ABCDEF$"}[k]
        dinh = "ABCDEF"[:k]
        de = (r"Cho %s. Có bao nhiêu vectơ khác vectơ-không có điểm đầu và điểm cuối là các đỉnh của %s?"
              % (ten, "tam giác" if k == 3 else "tứ giác" if k == 4 else "ngũ giác" if k == 5 else "lục giác"))
        dap = k * (k - 1)
        ly = (r"Mỗi vectơ khác vectơ-không được xác định bởi một cặp điểm đầu, điểm cuối khác nhau (có thứ tự). Điểm đầu có "
              r"$%d$ cách chọn, điểm cuối có $%d$ cách chọn nên có $%d \cdot %d = %d$ vectơ" % (k, k - 1, k, k - 1, dap))
        if k <= 4:
            ly += ": " + _c4_ds_vt([(X, Y) for X in dinh for Y in dinh if X != Y])
        return de, dap, ly + ".", [_ml(5, k * (k - 1) // 2), _ml(5, k), _ml(5, k * k), _ml(5, 2 * k)]
    if kieu == 1:
        k = random.choice([4, 5, 6, 7])
        ten = ", ".join("$%s$" % c for c in "ABCDEFG"[:k])
        X = random.choice("ABCDEFG"[:k])
        dau = random.random() < 0.5
        de = (r"Cho $%d$ điểm phân biệt %s. Có bao nhiêu vectơ khác vectơ-không có %s là $%s$ và điểm %s là một trong các "
              r"điểm đã cho?" % (k, ten, "điểm đầu" if dau else "điểm cuối", X, "cuối" if dau else "đầu"))
        dap = k - 1
        khac = [c for c in "ABCDEFG"[:k] if c != X]
        ly = (r"Điểm %s phải khác $%s$ (vectơ khác vectơ-không) nên có $%d$ vectơ: %s."
              % ("cuối" if dau else "đầu", X, dap, _c4_ds_vt([(X, Y) if dau else (Y, X) for Y in khac])))
        return de, dap, ly, [_ml(5, k), _ml(5, 2 * (k - 1)), _ml(5, k * (k - 1))]
    k = random.choice([3, 4, 5])
    de = (r"Cho $%d$ điểm phân biệt, trong đó không có ba điểm nào thẳng hàng. Có bao nhiêu vectơ khác vectơ-không có "
          r"điểm đầu và điểm cuối thuộc các điểm đã cho?" % k)
    dap = k * (k - 1)
    ly = (r"Mỗi cặp hai điểm phân biệt $X$, $Y$ cho đúng hai vectơ $\overrightarrow{XY}$ và $\overrightarrow{YX}$. Có $%d$ "
          r"cặp điểm nên có $2 \cdot %d = %d$ vectơ." % (k * (k - 1) // 2, k * (k - 1) // 2, dap))
    return de, dap, ly, [_ml(5, k * (k - 1) // 2), _ml(5, k * k), _ml(5, 2 * k)]


def L10_C4_B7_NB037_MC_B_01(socau, dang=1):
    r"""Đếm số vectơ khác vectơ-không có điểm đầu, điểm cuối thuộc $n$ điểm cho trước (các đỉnh của đa giác, $n$ điểm
    không có ba điểm thẳng hàng; hoặc cố định điểm đầu / điểm cuối). Lời giải liệt kê khi $n \le 4$.

    CLAUDE THEM 01/10/2026 - theo phan dang 1, MC 12, 14, 15, TL 4 tai lieu CĐ day them "Khai niem vecto". Co Lan duyet lai.
    """
    cau = ""
    for _ in range(socau):
        de, dap, ly, ung = _c4_dem_diem()
        cau += MC_SA_answer_text(de, "$%d$" % dap, [loi(5, "$%d$" % x) for x in _c4_nhieu_so(dap, ung)], ly, 0, 0, dang)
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
        hoi = random.choice(["cùng hướng", "ngược hướng"])
        kt = (lambda c: c[3]) if hoi == "cùng hướng" else (lambda c: c[2] and not c[3])
        cp = [c for c in ds if c[2]]
        kcp = [c for c in ds if not c[2]]
        for _lan in range(200):
            # ba cặp cùng phương (dễ nhầm hướng) và một cặp không cùng phương; đáp số từ 1 đến 3
            chon = random.sample(cp, 3) + random.sample(kcp, 1)
            random.shuffle(chon)
            if 1 <= sum(1 for c in chon if kt(c)) <= 3:
                break
        dap = sum(1 for c in chon if kt(c))
        dong = r"\\ ".join(r"%d) $%s$ và $%s$" % (i + 1, _vt(*c[0]), _vt(*c[1])) for i, c in enumerate(chon))
        de = H["mo"] + r" Cho bốn cặp vectơ: \\ " + dong + r"\\ Có bao nhiêu cặp vectơ %s?" % hoi
        ly = []
        for i, c in enumerate(chon):
            mo_ta = ("cùng hướng" if c[3] else "ngược hướng") if c[2] else "không cùng phương (giá cắt nhau)"
            ly.append(r"Cặp %d: $%s$ và $%s$ %s." % (i + 1, _vt(*c[0]), _vt(*c[1]), mo_ta))
        ly = r"\\ ".join(ly) + r"\\ Vậy có $%d$ cặp vectơ %s." % (dap, hoi)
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
    de = (H["mo"] + r" Có bao nhiêu vectơ khác vectơ $%s$, %s $%s$ và có điểm đầu, điểm cuối là hai trong các điểm %s?"
          % (_vt(*v), "bằng vectơ" if qh == "bang" else _C4_TEN_QH[qh] + " với", _vt(*v), ten_diem))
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
        cau += MC_SA_answer_text(de, "$%d$" % dap, [loi(5, "$%d$" % x) for x in _c4_nhieu_so(dap, ung)], ly, _c4_tikz(H), 0, dang)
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
    (r"Vectơ là một đoạn thẳng có hướng", True, "đó là định nghĩa vectơ"),
    (r"Vectơ $\overrightarrow{AB}$ có điểm đầu là $A$, điểm cuối là $B$", True, "theo kí hiệu vectơ"),
    (r"Độ dài của vectơ $\overrightarrow{AB}$ bằng độ dài đoạn thẳng $AB$", True, "theo định nghĩa độ dài vectơ"),
    (r"Hai vectơ $\overrightarrow{AB}$ và $\overrightarrow{BA}$ có cùng độ dài", True, "cả hai đều bằng $AB$"),
    (r"Giá của vectơ $\overrightarrow{AB}$ là đường thẳng $AB$", True, "giá là đường thẳng đi qua điểm đầu và điểm cuối"),
    (r"Hai vectơ cùng phương thì cùng hướng hoặc ngược hướng", True, "đó là nhận xét trong SGK"),
    (r"Hai vectơ cùng hướng thì cùng phương", True, "cùng hướng được xét trong hai vectơ cùng phương"),
    (r"Hai vectơ $\overrightarrow{AB}$ và $\overrightarrow{BA}$ ngược hướng", True, "hai vectơ có cùng giá, chỉ về hai phía ngược nhau"),
    (r"Ba điểm phân biệt $A$, $B$, $C$ thẳng hàng khi và chỉ khi $\overrightarrow{AB}$ và $\overrightarrow{AC}$ cùng phương", True,
     "hai vectơ có chung điểm đầu $A$ nên cùng phương khi và chỉ khi có cùng giá"),
    (r"Nếu $\overrightarrow{a}$, $\overrightarrow{b}$ cùng hướng với $\overrightarrow{c}$ (đều khác $\overrightarrow{0}$) thì "
     r"$\overrightarrow{a}$ cùng hướng với $\overrightarrow{b}$", True, "quan hệ cùng hướng có tính bắc cầu đối với các vectơ khác vectơ-không"),
    (r"Hai vectơ cùng phương thì cùng hướng", False, "chúng có thể ngược hướng, chẳng hạn $\\overrightarrow{AB}$ và $\\overrightarrow{BA}$"),
    (r"Hai vectơ có cùng độ dài thì cùng phương", False, "độ dài không cho biết phương, chẳng hạn hai cạnh kề của hình vuông"),
    (r"Hai vectơ cùng phương thì có cùng giá", False, "giá của chúng có thể chỉ song song"),
    (r"Hai vectơ $\overrightarrow{AB}$ và $\overrightarrow{BA}$ cùng hướng", False, "chúng ngược hướng"),
    (r"Hai vectơ ngược hướng thì không cùng phương", False, "ngược hướng chỉ xét với hai vectơ cùng phương"),
    (r"Độ dài của vectơ $\overrightarrow{AB}$ khác độ dài của vectơ $\overrightarrow{BA}$", False, "cả hai đều bằng $AB$"),
    (r"Vectơ là một đoạn thẳng", False, "vectơ là đoạn thẳng CÓ HƯỚNG (phải chỉ rõ điểm đầu, điểm cuối)"),
    (r"Hai vectơ cùng phương với một vectơ thứ ba (khác $\overrightarrow{0}$) thì cùng hướng", False,
     "chúng chỉ cùng phương, có thể ngược hướng"),
    (r"Ba điểm $A$, $B$, $C$ phân biệt thẳng hàng khi và chỉ khi $\overrightarrow{AB}$ và $\overrightarrow{AC}$ cùng hướng", False,
     "nếu $A$ nằm giữa $B$ và $C$ thì hai vectơ ngược hướng mà ba điểm vẫn thẳng hàng"),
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
    debai = debai_mo + r" Khẳng định nào sau đây %s?" % (r"\textbf{đúng}" if hoi else r"\textbf{sai}")
    giai = giai_mo + r"\\ ".join(r"``%s'' là khẳng định %s vì %s." % (kho[i][0], "đúng" if kho[i][1] else "sai", kho[i][2])
                                 for i in d + s)
    nh = [_lk((khoa(kho[i][0]) if khoa else None) if hoi else (98 if ma98 else None), kho[i][0]) for i in s]
    return _MC_khong_cham(debai, kho[d[0]][0], nh, giai, 0, 0, dang)


# Mã lỗi (bảng MỚI, đơn vị 037) cho các khẳng định SAI của kho _C4_KN_NB037 (13/12/2026, cô Lan duyệt lại).
_KHOA_KN_NB037 = {
    r"Hai vectơ cùng phương thì cùng hướng": 4,
    r"Hai vectơ có cùng độ dài thì cùng phương": 2,
    r"Hai vectơ cùng phương thì có cùng giá": 2,
    r"Hai vectơ $\overrightarrow{AB}$ và $\overrightarrow{BA}$ cùng hướng": 1,
    r"Hai vectơ ngược hướng thì không cùng phương": 4,
    r"Độ dài của vectơ $\overrightarrow{AB}$ khác độ dài của vectơ $\overrightarrow{BA}$": 1,
    r"Hai vectơ cùng phương với một vectơ thứ ba (khác $\overrightarrow{0}$) thì cùng hướng": 4,
    r"Ba điểm $A$, $B$, $C$ phân biệt thẳng hàng khi và chỉ khi $\overrightarrow{AB}$ và $\overrightarrow{AC}$ cùng hướng": 4,
}


def L10_C4_B7_NB037_MC_D_01(socau, dang=1):
    r"""Khẳng định đúng (sai) về khái niệm vectơ, giá, độ dài, cùng phương, cùng hướng, ngược hướng; kho 19 khẳng
    định lấy xoay vòng.

    CLAUDE THEM 01/10/2026 - theo MC 1, 2, 5, 11, TL 13 tai lieu CĐ day them "Khai niem vecto" (MC 1 tai lieu co hai
    phuong an dung). Co Lan duyet lai.
    """
    cau = ""
    for _ in range(socau):
        cau += _c4_mc_kho(_C4_KN_NB037, "c4_kn_nb037", dang, "", "", khoa=_KHOA_KN_NB037.get, ma98=True)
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
        de = (r"Cho các khẳng định sau: \\ " + r"\\ ".join(r"%d) %s;" % (k + 1, _C4_KN_NB037[i][0]) for k, i in enumerate(chon))
              + r"\\ Có bao nhiêu khẳng định đúng?")
        ly = r"\\ ".join(r"Khẳng định %d %s vì %s." % (k + 1, "đúng" if _C4_KN_NB037[i][1] else "sai", _C4_KN_NB037[i][2])
                           for k, i in enumerate(chon)) + r"\\ Vậy có $%d$ khẳng định đúng." % dap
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
        mo = r"Cho hình chữ nhật $%s$ tâm $%s$ có $%s = %s$, $%s = %s$." % ("".join(H["da_giac"]), O, A + B, _c4_tx(p), A + D, _c4_tx(q))
        v, L = random.choice([((A, C), cheo), ((B, D), cheo), ((O, A), cheo / 2), ((C, O), cheo / 2), ((D, B), cheo)])
        ly = (r"$%s = %s = \sqrt{%s^{2} + %s^{2}} = %s$ (định lí Pythagore)" % (A + C, B + D, _c4_ng(p), _c4_ng(q), _c4_tx(cheo))
              + ("" if O not in v else r", $%s$ là trung điểm của đường chéo nên $%s = \dfrac{%s}{2} = %s$" % (O, v[0] + v[1], A + C, _c4_tx(cheo / 2))))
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
        mo = r"Cho hình vuông $%s$ tâm $%s$ có cạnh bằng $%s$." % ("".join(H["da_giac"]), O, _c4_tx(a))
        cheo = a * _sq4(2)
        v, L = random.choice([((A, C), cheo), ((D, B), cheo), ((O, B), cheo / 2), ((A, O), cheo / 2), ((C, D), a)])
        ly = r"$%s = %s\sqrt{2}$ (đường chéo hình vuông)" % (A + C, _c4_tx(a))
        if O in v:
            ly += r", $%s$ là trung điểm của đường chéo nên $%s = \dfrac{%s}{2} = %s$" % (O, v[0] + v[1], A + C, _c4_tx(cheo / 2))
        elif v == (C, D):
            ly = r"$%s = %s$ (cạnh hình vuông)" % (C + D, _c4_tx(a))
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
            mo = r"Cho hình thoi $%s$ tâm $%s$ có $%s = %d$, $%s = %d$." % ("".join(H["da_giac"]), O, A + C, d1, B + D, d2)
            canh = _sq4((d1 / _R4(2)) ** 2 + (d2 / _R4(2)) ** 2)
            v, L = random.choice([((A, B), canh), ((C, D), canh), ((O, A), _R4(d1, 2)), ((B, O), _R4(d2, 2))])
            ly = (r"Hai đường chéo vuông góc tại trung điểm $%s$: $%s = %s$, $%s = %s$; $%s = \sqrt{%s^{2} + %s^{2}} = %s$"
                  % (O, O + A, _c4_tx(_R4(d1, 2)), O + B, _c4_tx(_R4(d2, 2)), A + B, _c4_tx(_R4(d1, 2)), _c4_tx(_R4(d2, 2)), _c4_tx(canh)))
            return mo, v, L, ly, [_ml(90, d1), _ml(90, d2), _ml(90, _R4(d1 + d2, 2))], H
        r3 = math.sqrt(3)
        H["P"].update({A: (0, 1.2), B: (1.2 * r3, 0), C: (2.4 * r3, 1.2), D: (1.2 * r3, 2.4), O: (1.2 * r3, 1.2)})
        mo = (r"Cho hình thoi $%s$ tâm $%s$ có cạnh bằng $%s$ và $\widehat{%s} = 60^{\circ}$."
              % ("".join(H["da_giac"]), O, _c4_tx(a), B + A + D))
        v, L = random.choice([((B, D), a), ((A, C), a * _sq4(3)), ((O, A), a * _sq4(3) / 2), ((D, O), a / 2)])
        ly = (r"Tam giác $%s$ cân tại $%s$ có góc $60^{\circ}$ nên đều: $%s = %s$. $%s$ là đường cao của tam giác đều cạnh $%s$ "
              r"nên $%s = \dfrac{%s\sqrt{3}}{2}$, $%s = 2%s = %s\sqrt{3}$" % (A + B + D, A, B + D, _c4_tx(a), A + O, _c4_tx(a), A + O,
                                                                              _c4_tx(a), A + C, A + O, _c4_tx(a)))
        return mo, v, L, ly, [_ml(90, a), _ml(90, a * _sq4(3)), _ml(90, a * _sq4(3) / 2), _ml(90, a / 2), _ml(90, a * _sq4(2))], H
    if kieu == "luc_giac":
        H = _c4_hinh("luc_giac")
        mo = r"Cho lục giác đều $ABCDEF$ tâm $O$ có cạnh bằng $%s$." % _c4_tx(a)
        v, L = random.choice([(("A", "D"), 2 * a), (("B", "E"), 2 * a), (("O", "C"), a), (("A", "C"), a * _sq4(3)),
                              (("F", "B"), a * _sq4(3)), (("E", "O"), a)])
        ly = (r"Lục giác đều được chia thành sáu tam giác đều cạnh $%s$ chung đỉnh $O$ nên $OA = OB = \ldots = %s$, "
              r"$AD = BE = CF = 2 \cdot %s$; $AC = BD = \ldots = 2 \cdot \dfrac{%s\sqrt{3}}{2} = %s\sqrt{3}$ (gấp đôi đường cao tam "
              r"giác đều)" % (_c4_tx(a), _c4_tx(a), _c4_tx(a), _c4_tx(a), _c4_tx(a)))
        return mo, v, L, ly, [_ml(90, a), _ml(90, 2 * a), _ml(90, a * _sq4(3)), _ml(90, a * _sq4(3) / 2), _ml(90, a * _sq4(2))], H
    H = _c4_hinh("tg_trung_diem")
    M, N, Q = [t for t in H["P"] if t not in "ABC"]
    r3 = math.sqrt(3)
    H["P"].update({"A": (2.2, 2.2 * r3), "B": (0, 0), "C": (4.4, 0), M: (2.2, 0), N: (3.3, 1.1 * r3), Q: (1.1, 1.1 * r3)})
    mo = (r"Cho tam giác đều $ABC$ có cạnh bằng $%s$; $%s$, $%s$, $%s$ lần lượt là trung điểm của $BC$, $CA$, $AB$."
          % (_c4_tx(a), M, N, Q))
    v, L = random.choice([(("A", M), a * _sq4(3) / 2), ((N, "B"), a * _sq4(3) / 2), ((M, N), a / 2), ((Q, "B"), a / 2)])
    ly = (r"Đường trung tuyến của tam giác đều cũng là đường cao, có độ dài $\dfrac{%s\sqrt{3}}{2}$; đoạn nối hai trung điểm "
          r"(đường trung bình) và nửa cạnh đều bằng $\dfrac{%s}{2}$" % (_c4_tx(a), _c4_tx(a)))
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
        debai = mo + r" Độ dài của vectơ $%s$ bằng" % _vt(*v)
        giai = ly.replace(r"\frac", r"\dfrac") + r".\\ Vậy $\left|%s\right| = %s = %s$." % (_vt(*v), v[0] + v[1], dap.strip("$"))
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
        debai = mo + r" Tính độ dài của vectơ $%s$%s." % (_vt(*v), "" if chinh_xac else " (làm tròn kết quả đến hàng phần mười)")
        giai = ly + r".\\ Vậy $\left|%s\right| = %s %s %s$." % (_vt(*v), _c4_tx(L), "=" if chinh_xac else r"\approx", s)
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
                    dung.append((u, w, "cùng hướng và cùng độ dài"))
                elif cung_do and _c4_cp(a, b):
                    sai.append((u, w, "ngược hướng"))
                elif _c4_ch(a, b):
                    sai.append((u, w, "cùng hướng nhưng khác độ dài"))
                elif cung_do and not _c4_cp(a, b):
                    sai.append((u, w, "cùng độ dài nhưng không cùng phương"))
        hoi = random.random() < 0.55
        A_, B_ = (dung, sai) if hoi else (sai, dung)
        if not A_ or len(B_) < 3:
            continue
        random.shuffle(A_)
        random.shuffle(B_)
        chon = [A_[0]] + B_[:3]
        so += 1
        tex = lambda c: r"$%s = %s$" % (_vt(*c[0]), _vt(*c[1]))
        debai = H["mo"] + r" Đẳng thức nào sau đây %s?" % (r"\textbf{đúng}" if hoi else r"\textbf{sai}")
        giai = (r"Hai vectơ bằng nhau khi chúng cùng hướng và có cùng độ dài.\\ "
                + r"\\ ".join(r"$%s$ và $%s$ %s nên %s %s." % (_vt(*c[0]), _vt(*c[1]), c[2], tex(c), "đúng" if c in dung else "sai")
                              for c in chon))
        ma_qh = {"ngược hướng": 1, "cùng độ dài nhưng không cùng phương": 2, "cùng hướng nhưng khác độ dài": 3}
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
    (r"Hai vectơ bằng nhau thì có cùng độ dài", True, "hai vectơ bằng nhau là hai vectơ cùng hướng và cùng độ dài"),
    (r"Hai vectơ bằng nhau thì cùng hướng", True, "theo định nghĩa hai vectơ bằng nhau"),
    (r"Hai vectơ bằng nhau thì cùng phương", True, "chúng cùng hướng nên cùng phương"),
    (r"Vectơ-không là vectơ có điểm đầu và điểm cuối trùng nhau", True, "đó là định nghĩa vectơ-không"),
    (r"Vectơ-không có độ dài bằng $0$", True, "$\\left|\\overrightarrow{AA}\\right| = 0$"),
    (r"Vectơ-không cùng phương, cùng hướng với mọi vectơ", True, "đó là quy ước trong SGK"),
    (r"$\overrightarrow{AA} = \overrightarrow{BB}$ với mọi điểm $A$, $B$", True, "mọi vectơ-không đều bằng nhau và kí hiệu là $\\overrightarrow{0}$"),
    (r"Nếu $\overrightarrow{a} = \overrightarrow{b}$ và $\overrightarrow{b} = \overrightarrow{c}$ thì $\overrightarrow{a} = \overrightarrow{c}$", True,
     "ba vectơ cùng hướng và cùng độ dài"),
    (r"Tứ giác $ABCD$ là hình bình hành khi và chỉ khi $\overrightarrow{AB} = \overrightarrow{DC}$ ($A$, $B$, $C$, $D$ không thẳng hàng)", True,
     "$\\overrightarrow{AB} = \\overrightarrow{DC}$ nghĩa là $AB \\parallel DC$, $AB = DC$ và cùng hướng"),
    (r"Hai vectơ có cùng độ dài thì bằng nhau", False, "chúng còn phải cùng hướng"),
    (r"Hai vectơ cùng phương và có cùng độ dài thì bằng nhau", False, "chúng có thể ngược hướng, chẳng hạn $\\overrightarrow{AB}$ và $\\overrightarrow{BA}$"),
    (r"Hai vectơ cùng hướng thì bằng nhau", False, "chúng còn phải có cùng độ dài"),
    (r"$\overrightarrow{AB} = \overrightarrow{BA}$ với mọi điểm $A$, $B$", False, "khi $A \\ne B$ hai vectơ ngược hướng"),
    (r"Vectơ-không không cùng phương với vectơ nào", False, "vectơ-không cùng phương với mọi vectơ"),
    (r"Độ dài của vectơ-không bằng $1$", False, "độ dài vectơ-không bằng $0$"),
    (r"$\overrightarrow{AB} = \overrightarrow{CD}$ khi và chỉ khi $AB = CD$", False, "$AB = CD$ chỉ cho biết hai vectơ cùng độ dài"),
    (r"Nếu $\overrightarrow{AB} = \overrightarrow{CD}$ thì $A$, $B$, $C$, $D$ là bốn đỉnh của hình bình hành $ABCD$", False,
     "khi đó $ABDC$ (hoặc bốn điểm thẳng hàng) mới đúng, không phải $ABCD$"),
    (r"Nếu $\overrightarrow{AB} = \overrightarrow{AC}$ thì $B$ khác $C$", False, "hai vectơ chung điểm đầu bằng nhau thì $B \\equiv C$"),
]


_KHOA_KN_NB038 = [      # (tien to phat bieu SAI, ma loi 038) - CLAUDE THEM 02/12/2026, co Lan duyet lai
    ("Hai vectơ có cùng độ dài thì bằng nhau", 2),
    ("Hai vectơ cùng phương và có cùng độ dài thì bằng nhau", 1),
    ("Hai vectơ cùng hướng thì bằng nhau", 3),
    (r"$\overrightarrow{AB} = \overrightarrow{BA}$ với mọi", 1),
    ("Vectơ-không không cùng phương", 4),
    ("Độ dài của vectơ-không bằng $1$", 4),
    (r"$\overrightarrow{AB} = \overrightarrow{CD}$ khi và chỉ khi", 2),
    (r"Nếu $\overrightarrow{AB} = \overrightarrow{CD}$ thì $A$, $B$, $C$, $D$ là bốn đỉnh", 9),
    (r"Nếu $\overrightarrow{AB} = \overrightarrow{AC}$ thì $B$ khác $C$", 9),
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
        pa_d = r"$%s$ là hình bình hành" % dung
        nhieu = [loi(9, r"$%s$ là hình bình hành" % o) for o in sai] + [loi(9, r"$%s$ là trung điểm của $%s$" % (T, X + Z))]
        debai = (r"Cho ba điểm $%s$, $%s$, $%s$ không thẳng hàng và điểm $%s$ thoả mãn $%s = %s$. Khẳng định nào sau đây đúng?"
                 % (X, Y, Z, T, _vt(p1, p2), _vt(q1, q2)))
        giai = (r"$%s = %s$ nên hai đoạn $%s$, $%s$ song song (ba điểm không thẳng hàng), bằng nhau và hai vectơ cùng hướng. "
                r"Do đó tứ giác $%s$ (đi theo thứ tự $%s \to %s \to %s \to %s$) là hình bình hành: hai cạnh đối $%s$ và $%s$ song song, "
                r"bằng nhau." % (_vt(p1, p2), _vt(q1, q2), p1 + p2, q1 + q2, dung, *dung, dung[0] + dung[1], dung[3] + dung[2]))
        cau += _MC_khong_cham(debai, pa_d, nhieu, giai, 0, 0, dang)
    return cau


# ---------------------------------------------------------------------
# TH039: biểu diễn đại lượng thực tiễn bằng vectơ
# ---------------------------------------------------------------------
_C4_HUONG = {(1, 0): "đông", (-1, 0): "tây", (0, 1): "bắc", (0, -1): "nam",
             (1, 1): "đông bắc", (-1, 1): "tây bắc", (1, -1): "đông nam", (-1, -1): "tây nam"}


def _c4_luoi(ds, nhan, rong=10, cao=6, la_ban=False):
    """Lưới ô vuông với các mũi tên ds = [(x0, y0, dx, dy)] và nhãn."""
    out = ["\\begin{tikzpicture}[>=stealth,x=0.5cm,y=0.5cm,scale=1]",
           "\\draw[gray!50, very thin] (0,0) grid[step=1] (%d,%d);" % (rong, cao)]
    for (x0, y0, dx, dy), t in zip(ds, nhan):
        out.append("\\draw[->, very thick] (%d,%d) -- (%d,%d) node[midway, %s]{\\footnotesize $%s$};"
                   % (x0, y0, x0 + dx, y0 + dy, "above" if dy == 0 else "right", t))
    if la_ban:
        out.append("\\draw[->] (%d,%d) -- (%d,%d) node[above]{\\scriptsize Bắc};" % (rong + 2, cao - 3, rong + 2, cao - 1))
        out.append("\\draw[->] (%d,%d) -- (%d,%d) node[right]{\\scriptsize Đông};" % (rong + 2, cao - 3, rong + 4, cao - 3))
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
        hoi = random.choice(["cùng hướng", "ngược hướng", "bằng nhau"])
        goc = random.choice([(1, 0), (0, 1), (1, 1), (1, -1)])
        k1 = random.randint(2, 3)
        k2 = k1 if hoi == "bằng nhau" else random.choice([k for k in (1, 2, 3) if k != k1] if hoi == "cùng hướng" else [1, 2, 3])
        s2 = -1 if hoi == "ngược hướng" else 1
        v1 = (goc[0] * k1, goc[1] * k1)
        v2 = (s2 * goc[0] * k2, s2 * goc[1] * k2)
        khac = [d for d in _C4_HUONG if d != goc and d != (-goc[0], -goc[1])]
        d3, d4 = random.sample(khac, 2)
        v3 = (d3[0] * random.randint(1, 3), d3[1] * random.randint(1, 3))
        v4 = (d4[0] * random.randint(1, 3), d4[1] * random.randint(1, 3))
        if hoi != "bằng nhau":
            v3 = (goc[0] * (-s2) * random.randint(1, 3), goc[1] * (-s2) * random.randint(1, 3)) if random.random() < .5 else v3
        V = [v1, v2, v3, v4]
        random.shuffle(V)
        ten = [r"\overrightarrow{F_{%d}}" % (i + 1) for i in range(4)]
        def qh(a, b):
            if _c4_bang(a, b):
                return "bằng nhau"
            if _c4_ch(a, b):
                return "cùng hướng"
            if _c4_cp(a, b):
                return "ngược hướng"
            return "không cùng phương"
        cap = list(itertools.combinations(range(4), 2))
        dung = [c for c in cap if qh(V[c[0]], V[c[1]]) == hoi or (hoi == "cùng hướng" and qh(V[c[0]], V[c[1]]) == "bằng nhau")]
        if len(dung) != 1:
            continue
        sai = [c for c in cap if c not in dung]
        random.shuffle(sai)
        try:
            ds = _c4_dat_mui_ten(V)
        except ValueError:
            continue
        so += 1
        tx = lambda c: r"$%s$ và $%s$" % (ten[c[0]], ten[c[1]])
        debai = (r"Các lực $%s$ tác dụng lên các vật được biểu diễn bằng các vectơ trên lưới ô vuông như hình vẽ. Cặp lực nào "
                 r"sau đây \textbf{%s}?" % ("$, $".join(ten), hoi))
        giai = r"\\ ".join(r"%s %s." % (tx(c), qh(V[c[0]], V[c[1]]) if qh(V[c[0]], V[c[1]]) != "không cùng phương" else
                                        "không cùng phương (giá cắt nhau)") for c in dung + sai[:3])
        giai = r"Đọc hướng và độ dài các vectơ trên lưới:\\ " + giai
        def _ma_cap(c):         # 02/12/2026: ma loi 039 cua cap sai
            a_, b_ = V[c[0]], V[c[1]]
            q_ = qh(a_, b_)
            if q_ == "không cùng phương":
                return 5
            if hoi == "bằng nhau":
                if q_ == "cùng hướng":
                    return 4
                if q_ == "ngược hướng":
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
        vat = random.choice(["một chiếc thuyền", "một cơn bão", "một chiếc ô tô", "một đàn chim", "một chiếc máy bay"])
        debai = (r"Trên lưới ô vuông (xem hình, phía trên là hướng bắc, bên phải là hướng đông), mỗi cạnh ô vuông ứng với "
                 r"$10$ km/h. Vectơ nào biểu diễn vận tốc của %s đang di chuyển theo hướng %s với tốc độ $%d$ km/h?"
                 % (vat, _C4_HUONG[huong], 10 * k))
        giai = (r"Vectơ cần tìm chỉ về hướng %s và có độ dài $%d$ cạnh ô (ứng với $%d$ km/h): đó là $%s$.\\ $%s$ đúng hướng nhưng "
                r"dài $%d$ ô; $%s$ dài $%d$ ô nhưng chỉ về hướng %s; $%s$ dài $%d$ ô nhưng chỉ về hướng %s."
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
        mo = (r"Một dòng sông chảy thẳng với vận tốc dòng nước là $\overrightarrow{v_n}$ ($%d$ km/h). Thuyền $A$ đi xuôi dòng, thuyền $B$ "
              r"đi ngược dòng, thuyền $C$ đi xuôi dòng; vận tốc của các thuyền lần lượt là $\overrightarrow{v_A}$, $\overrightarrow{v_B}$, "
              r"$\overrightarrow{v_C}$ với độ lớn $%d$ km/h, $%d$ km/h, $%d$ km/h." % (vn, a, a, b))
        X = [(r"$\overrightarrow{v_A}$ cùng hướng với $\overrightarrow{v_n}$", True, "thuyền $A$ đi xuôi dòng"),
             (r"$\overrightarrow{v_B}$ ngược hướng với $\overrightarrow{v_n}$", True, "thuyền $B$ đi ngược dòng"),
             (r"$\overrightarrow{v_A}$ và $\overrightarrow{v_B}$ cùng phương", True, "cả hai cùng chuyển động dọc theo dòng sông"),
             (r"$\overrightarrow{v_A}$ và $\overrightarrow{v_C}$ cùng hướng", True, "hai thuyền đều đi xuôi dòng"),
             (r"$\overrightarrow{v_A} = \overrightarrow{v_B}$", False, "hai vectơ có cùng độ lớn nhưng ngược hướng"),
             (r"$\overrightarrow{v_A} = \overrightarrow{v_C}$", False, "hai vectơ cùng hướng nhưng khác độ lớn ($%d \\ne %d$)" % (a, b)),
             (r"$\overrightarrow{v_B}$ cùng hướng với $\overrightarrow{v_n}$", False, "thuyền $B$ đi ngược dòng"),
             (r"$\overrightarrow{v_A}$ và $\overrightarrow{v_B}$ cùng hướng", False, "một thuyền xuôi dòng, một thuyền ngược dòng")]
        return mo, X
    mo = (r"Trên một đoạn đường thẳng theo hướng bắc - nam, xe $A$ chạy về phía bắc với tốc độ $%d$ km/h, xe $B$ chạy về phía nam "
          r"với tốc độ $%d$ km/h, xe $C$ chạy về phía bắc với tốc độ $%d$ km/h. Gọi $\overrightarrow{v_A}$, $\overrightarrow{v_B}$, "
          r"$\overrightarrow{v_C}$ là vectơ vận tốc của ba xe." % (a * 3, a * 3, b * 3))
    X = [(r"$\overrightarrow{v_A}$ và $\overrightarrow{v_B}$ ngược hướng", True, "hai xe chạy theo hai hướng ngược nhau trên cùng một đường"),
         (r"$\overrightarrow{v_A}$ và $\overrightarrow{v_C}$ cùng hướng", True, "hai xe cùng chạy về phía bắc"),
         (r"$\overrightarrow{v_B}$ và $\overrightarrow{v_C}$ cùng phương", True, "các xe chuyển động trên cùng một đường thẳng"),
         (r"$\left|\overrightarrow{v_A}\right| = \left|\overrightarrow{v_B}\right|$", True, "hai xe có cùng tốc độ $%d$ km/h" % (a * 3)),
         (r"$\overrightarrow{v_A} = \overrightarrow{v_B}$", False, "hai vectơ cùng độ lớn nhưng ngược hướng"),
         (r"$\overrightarrow{v_A} = \overrightarrow{v_C}$", False, "hai vectơ cùng hướng nhưng khác độ lớn"),
         (r"$\overrightarrow{v_B}$ và $\overrightarrow{v_C}$ cùng hướng", False, "xe $B$ chạy về phía nam, xe $C$ chạy về phía bắc"),
         (r"$\overrightarrow{v_A}$ và $\overrightarrow{v_B}$ không cùng phương", False, "hai xe chạy trên cùng một đường thẳng")]
    return mo, X


_KHOA_SONG = {          # khang dinh SAI -> ma loi 039 (02/12/2026, co Lan duyet lai)
    r"$\overrightarrow{v_A} = \overrightarrow{v_B}$": 3,
    r"$\overrightarrow{v_A} = \overrightarrow{v_C}$": 4,
    r"$\overrightarrow{v_B}$ cùng hướng với $\overrightarrow{v_n}$": 2,
    r"$\overrightarrow{v_A}$ và $\overrightarrow{v_B}$ cùng hướng": 2,
    r"$\overrightarrow{v_B}$ và $\overrightarrow{v_C}$ cùng hướng": 2,
    r"$\overrightarrow{v_A}$ và $\overrightarrow{v_B}$ không cùng phương": 5,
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
        debai = mo + r" Khẳng định nào sau đây %s?" % (r"\textbf{đúng}" if hoi else r"\textbf{sai}")
        giai = r"\\ ".join(r"%s là khẳng định %s vì %s." % (x[0], "đúng" if x[1] else "sai", x[2]) for x in [d] + s)
        cau += _MC_khong_cham(debai, d[0], [_lk(_KHOA_SONG.get(x[0]) if hoi else 98, x[0]) for x in s], giai, 0, 0, dang)
    return cau


# ---------------------------------------------------------------------
# TỰ LUẬN HAI ĐƠN VỊ
# ---------------------------------------------------------------------
def _c4_tl_ds(ds):
    return r",\ ".join(_vt(*w) for w in ds) if ds else r"\text{không có}"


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
        de = H["mo"] + r" Xét các vectơ khác vectơ $%s$ có điểm đầu, điểm cuối là hai trong các điểm %s." % (
            _vt(*v), ", ".join("$%s$" % t for t in H["P"]))
        ds = [(r"Tìm các vectơ cùng hướng với vectơ $%s$." % _vt(*v), _c4_tl_ds(ch), _c4_ly_qh(H, v, "cung_huong", ch)),
              (r"Tìm các vectơ bằng vectơ $%s$." % _vt(*v), _c4_tl_ds(bg),
               _c4_ly_qh(H, v, "bang", bg) + r" (Trong các vectơ cùng hướng ở câu a), chỉ giữ các vectơ có độ dài bằng $%s$.)" % (v[0] + v[1]))]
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
        de = (r"Bốn lực $%s$ được biểu diễn bằng các vectơ trên lưới ô vuông như hình bên (phía trên là hướng bắc, bên phải là "
              r"hướng đông); mỗi cạnh ô vuông ứng với $10$ N." % "$, $".join(ten))
        ys = [(r"Tìm các lực cùng hướng, các lực ngược hướng với $%s$." % ten[0],
               _c4_tl_dap4(r"cùng hướng: $%s$; ngược hướng: $%s$" % (r",\ ".join(ch) or r"\text{không có}", r",\ ".join(ng) or r"\text{không có}")),
               r"Các lực cùng phương với $%s$ là các lực có giá nằm ngang%s. Trong đó cùng hướng: $%s$; ngược hướng: $%s$."
               % (ten[0], "" if V[0][1] == 0 else "" , r",\ ".join(ch) or r"\text{không có}", r",\ ".join(ng) or r"\text{không có}")
               if V[0][1] == 0 else
               r"Các lực cùng phương với $%s$ là các lực có giá thẳng đứng. Trong đó cùng hướng: $%s$; ngược hướng: $%s$."
               % (ten[0], r",\ ".join(ch) or r"\text{không có}", r",\ ".join(ng) or r"\text{không có}")),
              (r"Tính độ lớn và nêu hướng của mỗi lực.",
               _c4_tl_dap4("; ".join(r"$\left|%s\right| = %d$ N (%s)" % (ten[i], 10 * do[i], hg[i]) for i in range(4))),
               r"Đếm số cạnh ô của mỗi vectơ rồi nhân với $10$ N: " +
               "; ".join(r"$%s$ dài $%d$ ô, hướng %s nên $\left|%s\right| = %d$ N" % (ten[i], do[i], hg[i], ten[i], 10 * do[i]) for i in range(4))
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
            return r"hai vế cùng bằng $%s$" % gl
        if gl != l.tex:
            return r"vế trái bằng $%s$, đúng bằng vế phải" % gl
        if gr != r.tex:
            return r"vế phải bằng $%s$, đúng bằng vế trái" % gr
        return r"$%s$ và $%s$ cùng hướng và cùng độ dài" % (l.tex, r.tex)
    trai = (r"vế trái bằng $%s$" % gl) if gl != l.tex else (r"vế trái là $%s$" % gl)
    phai = (r"vế phải bằng $%s$" % gr) if gr != r.tex else (r"vế phải là $%s$" % gr)
    return trai + ", còn " + phai + "; hai vectơ này khác nhau"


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
    tu = r"\textbf{đúng}" if hoi_dung else r"\textbf{sai}"
    debai = (mo + r" Trong các khẳng định sau, có bao nhiêu khẳng định %s?\\ " % tu
             + r"\\ ".join("%d. %s" % (i + 1, x[0]) for i, (x, _) in enumerate(ds)))
    giai = giai_mo + r"\\ ".join(r"%d. %s là khẳng định %s vì %s." % (i + 1, x[0], "đúng" if d else "sai", x[1])
                                for i, (x, d) in enumerate(ds))
    giai += r"\\ Vậy có $%d$ khẳng định %s." % (dap, tu)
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
        mo = r"Cho bốn điểm $%s$, $%s$, $%s$, $%s$ bất kì." % tuple(sorted([X, Y, Z, T]))
        giai_mo = (r"Quy tắc ba điểm: với ba điểm $%s$, $%s$, $%s$ bất kì, $%s + %s = %s$.\\ "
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
        giai_mo = (r"Quy tắc hình bình hành: nếu $%s$ là hình bình hành thì $%s + %s = %s$.\\ "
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
        mo = r"Cho ba điểm $%s$, $%s$, $%s$ bất kì." % tuple(sorted([X, Y, Z]))
        giai_mo = (r"Quy tắc trừ: với ba điểm $%s$, $%s$, $%s$ bất kì, $%s - %s = %s$.\\ "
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
                    ly = r"$%s$ và $%s$ là hai vectơ đối nhau (cùng độ dài, ngược hướng)" % (_vt(*u), _vt(*w))
                elif abs(a - b) < 1e-9:
                    ly = r"$%s$ và $%s$ cùng hướng nên không phải hai vectơ đối nhau" % (_vt(*u), _vt(*w))
                else:
                    ly = r"$%s$ và $%s$ không cùng phương nên không phải hai vectơ đối nhau" % (_vt(*u), _vt(*w))
                tex = random.choice([r"$%s + %s = \overrightarrow{0}$" % (_vt(*u), _vt(*w)),
                                     r"$%s = -%s$" % (_vt(*u), _vt(*w))])
                (dung if abs(a + b) < 1e-9 else sai).append((tex, ly))
        dung.append((r"$%s + %s + %s + %s = \overrightarrow{0}$" % tuple(_vt(O, X) for X in (A, B, C, D)),
                     r"$%s + %s = \overrightarrow{0}$ và $%s + %s = \overrightarrow{0}$ ($%s$ là trung điểm của mỗi "
                     r"đường chéo)" % (_vt(O, A), _vt(O, C), _vt(O, B), _vt(O, D), O)))
        giai_mo = (r"Hai vectơ đối nhau là hai vectơ cùng độ dài, ngược hướng; $\vec u + \vec w = \overrightarrow{0}$ "
                   r"khi và chỉ khi $\vec u = -\vec w$.\\ ")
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
        mo = r"Cho ba vectơ $%s$, $%s$, $%s$ tuỳ ý." % tuple(r"\overrightarrow{%s}" % t for t in tu)
        giai_mo = (r"Phép cộng vectơ có tính chất giao hoán, kết hợp; $\vec a + \overrightarrow{0} = \vec a$, "
                   r"$\vec a + \left(-\vec a\right) = \overrightarrow{0}$; nhóm các vectơ giống nhau để rút gọn mỗi vế.\\ ")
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
            debai = (r"Cho vectơ $%s$ có $\left|%s\right| = %d$. Độ dài của vectơ $%s%s$ bằng bao nhiêu?"
                     % (a, a, m, kt, a))
            giai = (r"$\left|%s%s\right| = \left|%s\right|\cdot\left|%s\right| = %s\cdot %d = %s$."
                    % (kt, a, kt, a, _xx4(float(abs(k)), 2), m, _xx4(float(n), 2)))
            ung = [_ml(2, m), _ml(1, float(k) * m), _ml(2, n + m), _ml(2, abs(n - m)), 2 * n]
        else:
            dap = _Fr5(m)
            debai = (r"Cho hai vectơ $%s$, $%s$ thoả mãn $%s = %s%s$ và $\left|%s\right| = %s$. Tính $\left|%s\right|$."
                     % (a, b, b, kt, a, b, _xx4(float(n), 2), a))
            giai = (r"$\left|%s\right| = \left|%s\right|\cdot\left|%s\right| = %s\left|%s\right|$ nên "
                    r"$\left|%s\right| = %s : %s = %d$."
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
        mo = r"Cho hai vectơ $\overrightarrow{a}$, $\overrightarrow{b}$ tuỳ ý."
        giai_mo = (r"Với hai số $k$, $l$ và hai vectơ $\vec a$, $\vec b$: $k\left(\vec a + \vec b\right) = k\vec a + "
                   r"k\vec b$; $\left(k + l\right)\vec a = k\vec a + l\vec a$; $k\left(l\vec a\right) = \left(kl\right)\vec a$."
                   r"\\ ")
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
        debai = (r"Trong mặt phẳng toạ độ $Oxy$, cho ba điểm $A%s$, $B%s$, $C%s$. Tìm số thực $k$ sao cho "
                 r"$\overrightarrow{AB} = k\overrightarrow{AC}$." % (_toado(xa, ya), _toado(xb, yb), _toado(xc, yc)))
        giai = (r"$\overrightarrow{AB} = %s$, $\overrightarrow{AC} = %s$. Vì $%s = %s\cdot\left(%d\right)$ và "
                r"$%s = %s\cdot\left(%d\right)$ nên $\overrightarrow{AB} = %s\overrightarrow{AC}$, tức là $k = %s$ (ba "
                r"điểm $A$, $B$, $C$ thẳng hàng)."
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
        mo = r"Cho $%s$ là trung điểm của đoạn thẳng $%s$ và $%s$ là một điểm bất kì." % (J, X + Y, N)
        giai_mo = (r"$%s$ là trung điểm của $%s$ nên $%s + %s = \overrightarrow{0}$ và với mọi điểm $%s$: $%s + %s = "
                   r"2%s$.\\ " % (J, X + Y, _vt(J, X), _vt(J, Y), N, _vt(N, X), _vt(N, Y), _vt(N, J)))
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
                    dung.append((tex, r"$%s$ và $%s$ cùng hướng và cùng độ dài" % (_vt(*u), _vt(*w))))
                elif cung_do and _c4_cp(a, b):
                    sai.append((tex, r"$%s$ và $%s$ ngược hướng" % (_vt(*u), _vt(*w))))
                elif _c4_ch(a, b):
                    sai.append((tex, r"$%s$ và $%s$ cùng hướng nhưng khác độ dài" % (_vt(*u), _vt(*w))))
                elif cung_do and not _c4_cp(a, b):
                    sai.append((tex, r"$%s$ và $%s$ cùng độ dài nhưng không cùng phương" % (_vt(*u), _vt(*w))))
        if len(dung) < 3 or len(sai) < 3:
            continue
        so += 1
        cau += _c4s_dem(H["mo"], dung, sai, dang, _c4_tikz(H),
                        r"Hai vectơ bằng nhau khi chúng cùng hướng và có cùng độ dài.\\ ")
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
         r"tích vô hướng có tính chất giao hoán"),
        (r"$%s\cdot\left(%s + %s\right) = %s\cdot %s + %s\cdot %s$" % (a, b, c, a, b, a, c),
         lambda A, B, C: (d(A, B + C), d(A, B) + d(A, C)), r"tích vô hướng có tính chất phân phối đối với phép cộng vectơ"),
        (r"$%s\cdot\left(%s - %s\right) = %s\cdot %s - %s\cdot %s$" % (a, b, c, a, b, a, c),
         lambda A, B, C: (d(A, B - C), d(A, B) - d(A, C)), r"tích vô hướng có tính chất phân phối đối với phép trừ vectơ"),
        (r"$\left(%d%s\right)\cdot %s = %d\left(%s\cdot %s\right)$" % (k, a, b, k, a, b),
         lambda A, B, C: (d(k * A, B), k * d(A, B)), r"$\left(k\vec a\right)\cdot\vec b = k\left(\vec a\cdot\vec b\right)$"),
        (r"$%s^{2} = \left|%s\right|^{2}$" % (a, a), lambda A, B, C: (d(A, A), abs(A) ** 2),
         r"bình phương vô hướng của một vectơ bằng bình phương độ dài của nó"),
        (r"$\left(%s + %s\right)\cdot\left(%s - %s\right) = \left|%s\right|^{2} - \left|%s\right|^{2}$" % (a, b, a, b, a, b),
         lambda A, B, C: (d(A + B, A - B), abs(A) ** 2 - abs(B) ** 2),
         r"khai triển vế trái được $\vec a^{2} - \vec a\cdot\vec b + \vec b\cdot\vec a - \vec b^{2} = \left|\vec a\right|^{2} - "
         r"\left|\vec b\right|^{2}$"),
        (r"$%s\cdot %s = -%s\cdot %s$" % (a, b, b, a), lambda A, B, C: (d(A, B), -d(B, A)),
         r"$\vec a\cdot\vec b = \vec b\cdot\vec a$, hai vế chỉ bằng nhau khi $\vec a\cdot\vec b = 0$"),
        (r"$%s\cdot\left(%s - %s\right) = %s\cdot %s + %s\cdot %s$" % (a, b, c, a, b, a, c),
         lambda A, B, C: (d(A, B - C), d(A, B) + d(A, C)), r"đúng ra $\vec a\cdot\left(\vec b - \vec c\right) = "
                                                            r"\vec a\cdot\vec b - \vec a\cdot\vec c$"),
        (r"$\left(%d%s\right)\cdot\left(%d%s\right) = %d\left(%s\cdot %s\right)$" % (k, a, k, b, k, a, b),
         lambda A, B, C: (d(k * A, k * B), k * d(A, B)), r"vế trái bằng $%d\left(\vec a\cdot\vec b\right)$" % (k * k)),
        (r"$%s^{2} = \left|%s\right|$" % (a, a), lambda A, B, C: (d(A, A), abs(A)),
         r"$\vec a^{2} = \left|\vec a\right|^{2}$ chứ không phải $\left|\vec a\right|$"),
        (r"$\left(%s + %s\right)\cdot\left(%s - %s\right) = \left|%s\right|^{2} + \left|%s\right|^{2}$" % (a, b, a, b, a, b),
         lambda A, B, C: (d(A + B, A - B), abs(A) ** 2 + abs(B) ** 2),
         r"vế trái bằng $\left|\vec a\right|^{2} - \left|\vec b\right|^{2}$"),
        (r"$%s\cdot %s = \left|%s\right|\cdot\left|%s\right|$" % (a, b, a, b), lambda A, B, C: (d(A, B), abs(A) * abs(B)),
         r"$\vec a\cdot\vec b = \left|\vec a\right|\cdot\left|\vec b\right|\cdot\cos\left(\vec a, \vec b\right)$, chỉ bằng "
         r"$\left|\vec a\right|\cdot\left|\vec b\right|$ khi hai vectơ cùng hướng"),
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
        mo = r"Cho ba vectơ $\overrightarrow{a}$, $\overrightarrow{b}$, $\overrightarrow{c}$ tuỳ ý."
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
            hoi = "hoành độ" if kieu == "ij_hd" else "tung độ"
            dap = x if kieu == "ij_hd" else y
            debai = (r"Trong mặt phẳng toạ độ $Oxy$ với hai vectơ đơn vị $\overrightarrow{i}$, $\overrightarrow{j}$, cho "
                     r"vectơ $%s = %s$. Tìm \textbf{%s} của vectơ $%s$." % (u, _bt_ij(x, y), hoi, u))
            giai = r"$%s = %s$ nên $%s = %s$, %s của $%s$ bằng $%d$." % (u, _bt_ij(x, y), u, _toado(x, y), hoi, u, dap)
        else:
            dap = x if kieu == "td_m" else y
            debai = (r"Trong mặt phẳng toạ độ $Oxy$ với hai vectơ đơn vị $\overrightarrow{i}$, $\overrightarrow{j}$, cho "
                     r"vectơ $%s = %s$. Biết $%s = m\overrightarrow{i} + n\overrightarrow{j}$. Tìm $%s$."
                     % (u, _toado(x, y), u, "m" if kieu == "td_m" else "n"))
            giai = (r"$%s = %s$ nghĩa là $%s = %s$, nên $m = %d$, $n = %d$." % (u, _toado(x, y), u, _bt_ij(x, y), x, y))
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
        w = tuple(random.randint(-6, 6) for _ in range(4)) + (random.choice(["hoành độ", "tung độ"]),)
        if w[:2] != w[2:4] and w not in gt:
            gt.append(w)
    cau = ""
    for xa, ya, xb, yb, hoi in gt:
        dx, dy = xb - xa, yb - ya
        dap = dx if hoi == "hoành độ" else dy
        debai = (r"Trong mặt phẳng toạ độ $Oxy$, cho hai điểm $A%s$ và $B%s$. Tìm \textbf{%s} của vectơ "
                 r"$\overrightarrow{AB}$." % (_toado(xa, ya), _toado(xb, yb), hoi))
        giai = (r"$\overrightarrow{AB} = \left(x_B - x_A;\ y_B - y_A\right) = \left(%d - \left(%d\right);\ %d - \left(%d\right)"
                r"\right) = %s$. Vậy %s của $\overrightarrow{AB}$ bằng $%d$." % (xb, xa, yb, ya, _toado(dx, dy), hoi, dap))
        ung = [_ml(1, (xa - xb) if hoi == "hoành độ" else (ya - yb)), _ml(1, (xa + xb) if hoi == "hoành độ" else (ya + yb)),
               _ml(5, dy if hoi == "hoành độ" else dx), dap + 1, dap - 1, dap + 2]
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
        (r"Vectơ là một đoạn thẳng", "có hướng",
         [_ml(6, "có hướng dương và hướng âm"), _ml(6, "có hai đầu mút"), _ml(6, "có độ dài bằng $1$"), _ml(6, "nằm ngang")],
         "Vectơ là một đoạn thẳng có hướng, nghĩa là trong hai điểm mút đã chỉ rõ điểm nào là điểm đầu, điểm nào là điểm cuối."),
        (r"Giá của vectơ $%s$ ($%s \ne %s$) là" % (xy, X, Y), r"đường thẳng $%s$" % (X + Y),
         [_ml(6, r"đoạn thẳng $%s$" % (X + Y)), _ml(3, r"độ dài đoạn thẳng $%s$" % (X + Y)), _ml(6, r"tia $%s$" % (X + Y)), _ml(6, r"điểm $%s$" % Y)],
         r"Đường thẳng đi qua điểm đầu và điểm cuối của một vectơ gọi là giá của vectơ đó; giá của $%s$ là đường thẳng $%s$." % (xy, X + Y)),
        (r"Độ dài của vectơ $%s$ là" % xy, r"độ dài đoạn thẳng $%s$" % (X + Y),
         [_ml(6, r"đường thẳng $%s$" % (X + Y)), _ml(6, r"tia $%s$" % (Y + X)), _ml(3, r"vectơ $%s$" % yx), _ml(6, r"số $1$")],
         r"Độ dài của vectơ là khoảng cách giữa điểm đầu và điểm cuối: $\left|%s\right| = %s$." % (xy, X + Y)),
        (r"Hai vectơ được gọi là cùng phương nếu", "giá của chúng song song hoặc trùng nhau",
         [_ml(2, "chúng có cùng độ dài"), _ml(2, "giá của chúng vuông góc với nhau"), _ml(2, "chúng có chung điểm đầu"), _ml(2, "giá của chúng cắt nhau")],
         "Theo định nghĩa: hai vectơ cùng phương nếu giá của chúng song song hoặc trùng nhau."),
        (r"Hai vectơ cùng phương thì", "chúng cùng hướng hoặc ngược hướng",
         [_ml(2, "chúng luôn cùng hướng"), _ml(2, "chúng có cùng độ dài"), _ml(2, "chúng bằng nhau"), _ml(2, "giá của chúng luôn trùng nhau")],
         "Nếu hai vectơ cùng phương thì chúng chỉ có thể cùng hướng hoặc ngược hướng."),
        (r"Hai vectơ cùng hướng thì", "chúng cùng phương",
         [_ml(2, "chúng bằng nhau"), _ml(2, "chúng có cùng độ dài"), _ml(2, "giá của chúng vuông góc"), _ml(2, "chúng có chung điểm cuối")],
         "Hai vectơ cùng hướng trước hết phải cùng phương (giá song song hoặc trùng nhau)."),
        (r"Vectơ-không là vectơ", "có điểm đầu và điểm cuối trùng nhau",
         [_ml(6, "có độ dài bằng $1$"), _ml(6, "không có giá"), _ml(6, "có điểm đầu là gốc toạ độ"), _ml(6, "không cùng phương với vectơ nào")],
         r"Vectơ có điểm đầu và điểm cuối trùng nhau gọi là vectơ-không, kí hiệu $\overrightarrow{0}$."),
        (r"Ba điểm phân biệt $%s$, $%s$, $%s$ thẳng hàng khi và chỉ khi hai vectơ $%s$ và $%s$" % (X, Y, Z, xy, _vt(X, Z)),
         "cùng phương",
         ["cùng hướng", "ngược hướng", "có cùng độ dài", "bằng nhau"],
         r"$%s$, $%s$, $%s$ thẳng hàng khi và chỉ khi $%s$ và $%s$ có giá trùng nhau, tức là cùng phương (có thể cùng hướng hoặc ngược hướng)."
         % (X, Y, Z, xy, _vt(X, Z))),
        (r"Hai vectơ $%s$ và $%s$" % (xy, yx), "có cùng độ dài và ngược hướng",
         ["bằng nhau", "cùng hướng", "có độ dài khác nhau", "không cùng phương"],
         r"$%s$ và $%s$ có chung giá $%s$, cùng độ dài $%s$ nhưng hướng ngược nhau." % (xy, yx, X + Y, X + Y)),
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
            de = r"Vectơ có điểm đầu $%s$ và điểm cuối $%s$ được kí hiệu là" % (X, Y)
            dung = "$%s$" % _vt(X, Y)
            sai = ["$%s$" % (X + Y), loi(1, "$%s$" % _vt(Y, X)), loi(3, r"$\left|%s\right|$" % _vt(X, Y))]
            ly = r"Vectơ có điểm đầu $%s$, điểm cuối $%s$ được kí hiệu là $%s$." % (X, Y, _vt(X, Y))
        elif kieu in ("dau", "cuoi"):
            de = r"Điểm %s của vectơ $%s$ là" % ("đầu" if kieu == "dau" else "cuối", _vt(X, Y))
            dung = "điểm $%s$" % (X if kieu == "dau" else Y)
            sai = [loi(1, "điểm $%s$" % (Y if kieu == "dau" else X)), "trung điểm của đoạn thẳng $%s$" % (X + Y),
                   "đường thẳng $%s$" % (X + Y)]
            ly = r"Vectơ $%s$ có điểm đầu là $%s$, điểm cuối là $%s$." % (_vt(X, Y), X, Y)
        else:
            de = r"Độ dài của vectơ $%s$ được kí hiệu là" % _vt(X, Y)
            dung = r"$\left|%s\right|$" % _vt(X, Y)
            sai = [loi(3, "$%s$" % _vt(X, Y)), loi(3, "$%s$" % _vt(Y, X)), loi(3, r"$-%s$" % _vt(X, Y))]
            ly = r"Độ dài của vectơ $%s$ kí hiệu là $\left|%s\right|$, và $\left|%s\right| = %s$." % (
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
        mo = r"Cho ba điểm $%s$, $%s$, $%s$ thẳng hàng theo thứ tự đó (điểm $%s$ nằm giữa $%s$ và $%s$)." % (
            ten[0], ten[1], ten[2], ten[1], ten[0], ten[2])
    else:
        mo = r"Cho bốn điểm $%s$, $%s$, $%s$, $%s$ phân biệt, thẳng hàng theo thứ tự đó." % tuple(ten)
    return ten, mo, cap


def _b7_ly_cap(u, w, cung, ten):
    huong = lambda v: "từ $%s$ đến $%s$" % v
    return (r"$%s$ và $%s$ cùng nằm trên đường thẳng chứa các điểm, $%s$ có hướng %s, $%s$ có hướng %s nên chúng %s."
            % (_vt(*u), _vt(*w), _vt(*u), huong(u), _vt(*w), huong(w), "cùng hướng" if cung else "ngược hướng"))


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
        fmt = lambda c: r"$%s$ và $%s$" % (_vt(*c[0]), _vt(*c[1]))
        de = mo + r" Cặp vectơ nào sau đây %s?" % ("cùng hướng" if hoi_cung else "ngược hướng")
        ly = r"Các vectơ đều có giá là đường thẳng chứa các điểm nên cùng phương; xét hướng: " + _b7_ly_cap(d[0], d[1], d[2], ten)
        cau += MC_SA_answer_text(de, fmt(d), [loi(4, fmt(c)) for c in sai], ly, 0, 0, dang)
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
        hoi = "cùng hướng" if hoi_cung else "ngược hướng"
        dong = r"\\ ".join(r"%d) $%s$ và $%s$" % (i + 1, _vt(*c[0]), _vt(*c[1])) for i, c in enumerate(chon))
        de = mo + r" Cho bốn cặp vectơ: \\ " + dong + r"\\ Có bao nhiêu cặp vectơ %s?" % hoi
        ly = (r"Các vectơ đều cùng phương (giá là đường thẳng chứa các điểm); chỉ cần so hướng:\\ "
              + r"\\ ".join(r"Cặp %d: %s" % (i + 1, "cùng hướng" if c[2] else "ngược hướng") for i, c in enumerate(chon))
              + r".\\ Vậy có $%d$ cặp vectơ %s." % (k, hoi))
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
         r"$%s = %s$ khi và chỉ khi $%s$ cùng hướng với $%s$ và $%s = %s$: từ $%s$ chỉ có đúng một điểm $%s$ như vậy."
         % (ab, cd, cd, ab, C + D, A + B, C, D), False),
        (r"$%s = %s$" % (_vt(D, C), ab), 1,
         r"$%s = %s$ thì $%s = %s$, tức $%s$ là điểm duy nhất sao cho vectơ từ $%s$ đến $%s$ bằng $%s$: có đúng một điểm."
         % (_vt(D, C), ab, cd, ba, D, C, D, ba), False),
        (r"$\left|%s\right| = \left|%s\right|$" % (ab, cd), "vô số",
         r"$\left|%s\right| = \left|%s\right| \Leftrightarrow %s = %s$: tập hợp các điểm $%s$ là đường tròn tâm $%s$, bán kính $%s$, nên có vô số điểm."
         % (ab, cd, C + D, A + B, D, C, A + B), False),
        (r"$%s$ cùng phương với $%s$ ($%s \ne %s$)" % (cd, ab, D, C), "vô số",
         r"$%s$ cùng phương với $%s$ khi $%s$ thuộc đường thẳng qua $%s$ song song (hoặc trùng) với đường thẳng $%s$, khác $%s$: có vô số điểm."
         % (cd, ab, D, C, A + B, C), False),
        (r"$%s$ cùng phương với $%s$ và $\left|%s\right| = \left|%s\right|$" % (cd, ab, cd, ab), 2,
         r"$%s$ thuộc đường thẳng qua $%s$ cùng phương với $%s$ và $%s = %s$: có hai điểm, đối xứng nhau qua $%s$ (một điểm cho $%s$ cùng hướng, một điểm cho $%s$ ngược hướng với $%s$)."
         % (D, C, ab, C + D, A + B, C, cd, cd, ab), False),
        (r"$%s$ cùng phương với $%s$ và $\left|%s\right| = %d\left|%s\right|$" % (cd, ab, cd, k, ab), 2,
         r"$%s$ thuộc đường thẳng qua $%s$ cùng phương với $%s$ và $%s = %d%s$: có hai điểm, đối xứng nhau qua $%s$."
         % (D, C, ab, C + D, k, A + B, C), False),
        (r"$%s$ cùng hướng với $%s$ và $\left|%s\right| = %d\left|%s\right|$" % (cd, ab, cd, k, ab), 1,
         r"Trên đường thẳng qua $%s$ cùng phương với $%s$, chỉ có một điểm $%s$ để $%s$ cùng hướng với $%s$ và $%s = %d%s$."
         % (C, ab, D, cd, ab, C + D, k, A + B), False),
        (r"$%s$ ngược hướng với $%s$ và $\left|%s\right| = \left|%s\right|$" % (cd, ab, cd, ab), 1,
         r"Khi đó $%s = %s$: chỉ có đúng một điểm $%s$." % (cd, ba, D), False),
        (r"$%s$ cùng phương với $%s$ và $%s$ thuộc đường thẳng $%s$" % (cd, ab, D, A + B), 0,
         r"$%s$ cùng phương với $%s$ thì $%s$ thuộc đường thẳng qua $%s$ song song với $%s$; đường thẳng này không cắt đường thẳng $%s$ (vì $%s$ không thuộc $%s$). Vậy không có điểm nào."
         % (cd, ab, D, C, A + B, A + B, C, A + B), True),
        (r"$%s = %s$" % (_vt(D, A), _vt(D, B)), 0,
         r"$%s = %s$ thì $%s$ trùng $%s$, trái giả thiết $%s \ne %s$. Vậy không có điểm nào." % (_vt(D, A), _vt(D, B), A, B, A, B), False),
        (r"$%s = %s$" % (_vt(A, D), _vt(D, B)), 1,
         r"$%s = %s$ khi và chỉ khi $%s$ là trung điểm của đoạn thẳng $%s$: có đúng một điểm." % (_vt(A, D), _vt(D, B), D, A + B), False),
        (r"$\left|%s\right| = \left|%s\right|$" % (_vt(D, A), _vt(D, B)), "vô số",
         r"$%s = %s$: $%s$ thuộc đường trung trực của đoạn thẳng $%s$, có vô số điểm." % (D + A, D + B, D, A + B), False),
    ]
    dk, so, ly, can_ngoai = random.choice(ds)
    if can_ngoai:
        mo = (r"Cho hai điểm phân biệt $%s$, $%s$ và điểm $%s$ không thuộc đường thẳng $%s$. Có bao nhiêu điểm $%s$ thoả mãn %s?"
              % (A, B, C, A + B, D, dk))
    elif C in dk.replace(D, ""):
        mo = r"Cho hai điểm phân biệt $%s$, $%s$ và điểm $%s$. Có bao nhiêu điểm $%s$ thoả mãn %s?" % (A, B, C, D, dk)
    else:
        mo = r"Cho hai điểm phân biệt $%s$, $%s$. Có bao nhiêu điểm $%s$ thoả mãn %s?" % (A, B, D, dk)
    return mo, so, ly


def L10_C4_B7_NB037_MC_F_01(socau, dang=1):
    r"""Đếm số điểm $D$ thoả một điều kiện về vectơ: bằng nhau, cùng độ dài (đường tròn, trung trực), cùng phương,
    cùng phương và cùng độ dài, vectơ-không... Đáp án trong $\{$vô số; $0$; $1$; $2\}$. Theo câu mẫu cô Lan gửi
    ($\left|\overrightarrow{AB}\right| = \left|\overrightarrow{CD}\right|$: vô số).

    CLAUDE THEM 16/10/2026 - co Lan duyet ke hoach; co Lan duyet lai."""
    cau = ""
    for _ in range(socau):
        mo, so, ly = _b7_dieu_kien_D()
        tat_ca = ["Vô số", "$0$", "$1$", "$2$"]
        dung = "Vô số" if so == "vô số" else "$%d$" % so
        cau += MC_SA_answer_text(mo, dung, [x for x in tat_ca if x != dung], ly, 0, 0, dang)
    return cau


def L10_C4_B7_NB037_SA_F_01(socau, dang=2):
    r"""Trả lời ngắn cùng dạng NB037_MC_F: chỉ dùng điều kiện có HỮU HẠN điểm $D$ ($0$, $1$ hoặc $2$).

    CLAUDE THEM 16/10/2026 - co Lan duyet lai."""
    cau = ""
    for _ in range(socau):
        while True:
            mo, so, ly = _b7_dieu_kien_D()
            if so != "vô số":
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

# Mã lỗi NN theo nội dung ý SAI (CLAUDE GAN 03/12/2026, cô Lan duyệt): chuỗi \\choiceTFt -> NN. Không có -> .00
_TFC_NN = {}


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
        H["mo"] = r"Cho lục giác đều $%s$ tâm $%s$, cạnh $a$ (xem hình vẽ)." % (doi, tam)
        H["ly_do"] = r"lục giác đều cạnh $a$ ghép từ sáu tam giác đều cạnh $a$ chung đỉnh $%s$" % tam
        H["ly_do_dai"] = (r"lục giác đều cạnh $a$: cạnh và đoạn nối tâm với đỉnh bằng $a$, đường chéo ngắn bằng $a\sqrt{3}$, "
                          r"đường chéo qua tâm bằng $2a$")
    elif kieu == "hbh":
        H["mo"] = r"Cho hình bình hành $%s$ tâm $%s$ (xem hình vẽ)." % ("".join(H["da_giac"]), H["tam"])
        H["ly_do"] = "các cạnh đối của hình bình hành song song và bằng nhau, tâm là trung điểm của hai đường chéo"
    else:
        H["ly_do"] = "tính chất trung điểm và đường trung bình của tam giác: đường trung bình song song và bằng nửa cạnh thứ ba"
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

    def dong(phat, dung, ly, nn=0):
        """phat: phát biểu đã có $...$ (chữ ở ngoài $). nn: mã lỗi NN (CLAUDE GAN 03/12/2026) nếu là ý SAI, 0 = .00."""
        if nn and not dung:
            _TFC_NN[r"{%s}" % phat] = nn
        return (r"{\True %s}" % phat if dung else r"{%s}" % phat, ("Đúng. " if dung else "Sai. ") + ly)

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
                              r"$%s$ và $%s$ cùng hướng và cùng độ dài nên bằng nhau (%s)." % (vt(u), vt(w), H["ly_do"])))
            elif cung_do_dai or cung:
                a.append(dong(r"$%s = %s$" % (vt(u), vt(w)), False,
                              r"$%s$ và $%s$ %s nên không bằng nhau." % (vt(u), vt(w), "ngược hướng" if not cung else "có độ dài khác nhau"), nn=(1 if not cung else 3)))
            if not set(u) & set(w):
                hoi = random.choice(["cùng hướng", "ngược hướng"])
                a.append(dong(r"$%s$ và $%s$ %s" % (vt(u), vt(w), hoi), cung == (hoi == "cùng hướng"),
                              r"$%s$ và $%s$ cùng phương và %s (%s)." % (vt(u), vt(w), "cùng hướng" if cung else "ngược hướng", H["ly_do"]), nn=12))

    # ---------------- b) TH: cung phuong (khong tam thuong), vecto doi, ti so do dai
    b = []
    for i, u in enumerate(vts):
        for w in vts[i + 1:]:
            if set(u) & set(w):
                continue
            cp = _tfc_cp(V[u], V[w])
            b.append(dong(r"$%s$ và $%s$ cùng phương" % (vt(u), vt(w)), cp,
                          (r"Giá của $%s$ và $%s$ song song hoặc trùng nhau nên hai vectơ cùng phương." if cp else
                           r"Giá của $%s$ và $%s$ cắt nhau nên hai vectơ không cùng phương.") % (vt(u), vt(w)), nn=6))
            if cp:
                doi = _tfc_bang(V[u], (-V[w][0], -V[w][1]))
                b.append(dong(r"$%s$ và $%s$ là hai vectơ đối nhau" % (vt(u), vt(w)), doi,
                              (r"$%s$ và $%s$ ngược hướng, cùng độ dài nên là hai vectơ đối nhau (%s)." if doi else
                               r"$%s$ và $%s$ không ngược hướng hoặc không cùng độ dài nên không phải hai vectơ đối nhau.")
                              % ((vt(u), vt(w), H["ly_do"]) if doi else (vt(u), vt(w))), nn=7))
                r = _tfc_dai(V[u]) / _tfc_dai(V[w])
                for k in (0.5, 2):
                    if abs(r - k) < 1e-9:
                        b.append(dong(r"$\left|%s\right| = %s\left|%s\right|$" % (vt(u), _tfc_k(k), vt(w)), True,
                                      r"$%s = %s%s$ (%s)." % ("".join(u), _tfc_k(k), "".join(w), H["ly_do"])))
                        sai_k = 2 if k == 0.5 else 0.5
                        b.append(dong(r"$\left|%s\right| = %s\left|%s\right|$" % (vt(u), _tfc_k(sai_k), vt(w)), False,
                                      r"Thực ra $%s = %s%s$ (%s)." % ("".join(u), _tfc_k(k), "".join(w), H["ly_do"]), nn=8))
    if lg:
        for u in vts:
            d = _tfc_dai(V[u]) / don_vi
            that = "a" if abs(d - 1) < 1e-9 else (r"a\sqrt{3}" if abs(d - math.sqrt(3)) < 1e-9 else "2a")
            for c in ("a", r"a\sqrt{3}", "2a"):
                b.append(dong(r"$\left|%s\right| = %s$" % (vt(u), c), c == that,
                              r"$\left|%s\right| = %s = %s$ (%s)." % (vt(u), "".join(u), that, H["ly_do_dai"]), nn=9))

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
                buoc = (r"Vì $%s %s %s$ nên $%s = %s + %s = %s$ (quy tắc ba điểm)."
                        % (("-" + vt(v)) if phep == "-" else vt(v), "=", vt(t), bt, vt(u), vt(t),
                           vt(cuoi) if cuoi[0] != cuoi[1] else r"\overrightarrow{0}"))
                buoc_dung = buoc
                if ket != (vt(cuoi) if cuoi[0] != cuoi[1] else r"\overrightarrow{0}"):
                    buoc_dung += r" Mà $%s = %s$ (%s)." % (vt(cuoi), ket, H["ly_do"])
                c.append(dong(r"$%s = %s$" % (bt, ket), True, buoc_dung))
                # sai: nguoc chieu / doi phep tinh
                sai_z = (-z[0], -z[1])
                sai = ten_vt(sai_z) if _tfc_dai(z) > 1e-9 else None
                if sai:
                    c.append(dong(r"$%s = %s$" % (bt, sai), False, buoc + r" Không phải $%s$." % sai, nn=2))
                z2 = (V[u][0] - V[v][0], V[u][1] - V[v][1]) if phep == "+" else (V[u][0] + V[v][0], V[u][1] + V[v][1])
                sai2 = ten_vt(z2)
                if sai2 and not _tfc_bang(z2, z):
                    c.append(dong(r"$%s = %s$" % (bt, sai2), False, buoc + r" Không phải $%s$." % sai2, nn=19))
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
                                       buoc + r" Do đó $\left|%s\right| = %s = %s$ (%s)." % (bt, "".join(cuoi), that, H["ly_do_dai"]), nn=9))
                else:
                    for w in vts:
                        if set(w) == set(cuoi) or not _tfc_cp(V[w], z):
                            continue
                        r = L / _tfc_dai(V[w])
                        for k in (0.5, 2):
                            if abs(r - k) < 1e-9:
                                ly = buoc + r" Do đó $\left|%s\right| = %s = %s%s$ (%s)." % (bt, "".join(cuoi), _tfc_k(k), "".join(w), H["ly_do"])
                                d_.append(dong(r"$\left|%s\right| = %s\left|%s\right|$" % (bt, _tfc_k(k), vt(w)), True, ly))
                                d_.append(dong(r"$\left|%s\right| = %s\left|%s\right|$" % (bt, _tfc_k(2 if k == 0.5 else 0.5), vt(w)),
                                               False, ly, nn=9))
                    # |u + v| = |w| voi w bang hoac doi z (khac ten): dung; voi w cung phuong khac do dai: sai
                    for w in vts:
                        if set(w) == set(cuoi) or not _tfc_cp(V[w], z):
                            continue
                        bang_dd = abs(_tfc_dai(V[w]) - L) < 1e-9
                        ly = buoc + r" Do đó $\left|%s\right| = %s$, %s $%s$ (%s)." % (
                            bt, "".join(cuoi), "bằng" if bang_dd else "khác", "".join(w), H["ly_do"])
                        d_.append(dong(r"$\left|%s\right| = \left|%s\right|$" % (bt, vt(w)), bang_dd, ly, nn=9))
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
        kho = [[(y_dung(ma, t) if r"\True" in t else y_sai(ma, _ma_tf(ma, _TFC_NN.get(t, 0)), t), g) for t, g in y] for ma, y in zip(ma_y, kho)]
        debai = H["mo"] + " Xét tính đúng sai của các khẳng định sau:"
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
    "tau_bien_dong": ("Trên biển Đông, một tàu chuyển động đều", "tàu", [15, 18, 20, 24, 25, 30]),
    "ca_no_tren_ho": ("Trên một hồ nước rộng, một ca nô chuyển động đều", "ca nô", [20, 24, 30, 36, 40]),
    "may_bay": ("Một máy bay bay thẳng đều", "máy bay", [600, 640, 720, 800, 840]),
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
        tg, doi = r"$%d$ giờ" % (t_ph // 60), ""
        t_tex = "%d" % (t_ph // 60)
    else:
        tg = (r"$%d$ giờ $%d$ phút" % (t_ph // 60, t_ph % 60)) if t_ph > 60 else r"$%d$ phút" % t_ph
        t_tex = _vd039_so(t_ph / 60)
        doi = r"Đổi %s $= %s$ giờ. " % (tg, t_tex)
    de = (r"%s từ vị trí $A$ theo hướng %s với vận tốc $%d$ km/h. Sau %s, %s đến được vị trí $B$."
          % (mo, _vd039_huong(d1, goc, d2), v, tg, ten))
    ve = (doi + r"Vectơ vận tốc có hướng %s và độ lớn $%d$ km/h, nên vectơ độ dời $\overrightarrow{AB}$ cùng hướng với "
          r"vectơ vận tốc và có độ dài $AB = %d\cdot %s = %s$ (km).\\ "
          r"Vectơ $\overrightarrow{BA}$ ngược hướng với $\overrightarrow{AB}$: đổi $\mathrm{%s}$ thành $\mathrm{%s}$, $\mathrm{%s}$ "
          r"thành $\mathrm{%s}$, giữ nguyên góc $%d^\circ$. Vậy $A$ ở hướng %s so với $B$."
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
        de += r" Hỏi $A$ cách $B$ bao nhiêu kilômét và ở hướng nào so với $B$?"
        p = lambda kc, hh: r"$%s$ km, hướng %s" % (_vd039_so(kc), _vd039_huong(*hh))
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
        de += r" Hỏi $A$ cách $B$ bao nhiêu kilômét?"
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
    "chim": r"Một vật $A$ được thả vào một cốc chất lỏng, chìm hoàn toàn và nằm yên dưới đáy cốc.",
    "lo_lung": r"Một vật $A$ được thả vào một cốc chất lỏng và nằm lơ lửng, chìm hoàn toàn trong chất lỏng.",
    "noi": r"Một vật $A$ đang chìm hoàn toàn trong một cốc chất lỏng và đang nổi lên.",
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
        de = (_VD039B_TINH_HUONG[th] + r" Hình bên biểu diễn lực đẩy Archimedes $\overrightarrow{F}$ và trọng lực "
              r"$\overrightarrow{P}$ tác động lên vật $A$ (độ dài vectơ tỉ lệ với độ lớn của lực). Gọi $d_A$, $d_\ell$ lần lượt là "
              r"trọng lượng riêng của vật $A$ và của chất lỏng. Tỉ số $\dfrac{%s}{%s}$ bằng"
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
        giai = (r"Vật $A$ chìm hoàn toàn nên thể tích chất lỏng bị chiếm chỗ bằng thể tích $V$ của vật: "
                r"$\left|\overrightarrow{F}\right| = d_\ell V$, $\left|\overrightarrow{P}\right| = d_A V$.\\ "
                r"Trên hình, $\overrightarrow{F}$ dài $%d$ ô, $\overrightarrow{P}$ dài $%d$ ô nên "
                r"$\dfrac{d_A}{d_\ell} = \dfrac{\left|\overrightarrow{P}\right|}{\left|\overrightarrow{F}\right|} = %s$"
                % (F, P, _vd039b_ps(P, F)))
        giai += (r", do đó $\dfrac{d_\ell}{d_A} = %s$." % _vd039b_ps(F, P)) if hoi_nguoc else "."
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
        de = (_VD039B_TINH_HUONG[th] + r" Hình nào sau đây biểu diễn đúng lực đẩy Archimedes $\overrightarrow{F}$ và trọng "
              r"lực $\overrightarrow{P}$ tác động lên vật $A$ (độ dài vectơ tỉ lệ với độ lớn của lực)?")
        ly = {"chim": r"vật chìm xuống đáy nên trọng lực lớn hơn lực đẩy: $\left|\overrightarrow{P}\right| > \left|\overrightarrow{F}\right|$",
              "lo_lung": r"vật lơ lửng nên hai lực cân bằng: $\left|\overrightarrow{P}\right| = \left|\overrightarrow{F}\right|$",
              "noi": r"vật đang nổi lên nên lực đẩy lớn hơn trọng lực: $\left|\overrightarrow{F}\right| > \left|\overrightarrow{P}\right|$"}[th]
        giai = (r"Trọng lực $\overrightarrow{P}$ hướng thẳng đứng xuống dưới, lực đẩy Archimedes $\overrightarrow{F}$ hướng thẳng "
                r"đứng lên trên (hai vectơ ngược hướng, cùng giá thẳng đứng); " + ly
                + r". Chỉ một hình thoả mãn cả hướng và quan hệ độ dài.")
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
        de = (_VD039B_TINH_HUONG[th] + r" Hình bên biểu diễn lực đẩy Archimedes $\overrightarrow{F}$ và trọng lực "
              r"$\overrightarrow{P}$ tác động lên vật $A$ (độ dài vectơ tỉ lệ với độ lớn của lực). Gọi $d_A$, $d_\ell$ lần lượt là "
              r"trọng lượng riêng của vật $A$ và của chất lỏng. Tính tỉ số $\dfrac{%s}{%s}$ (viết dưới dạng số thập phân)."
              % ((r"d_\ell", "d_A") if nguoc else ("d_A", r"d_\ell")))
        v = F / P if nguoc else P / F
        dap = ("%g" % v).replace(".", ",")
        giai = (r"Vật $A$ chìm hoàn toàn nên $\left|\overrightarrow{F}\right| = d_\ell V$, $\left|\overrightarrow{P}\right| = d_A V$ "
                r"($V$ là thể tích vật). Trên hình, $\overrightarrow{F}$ dài $%d$ ô, $\overrightarrow{P}$ dài $%d$ ô nên "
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
            ly = (r"Theo quy tắc ba điểm: $%s = %s$, đúng với \emph{mọi} vị trí của $%s$, $%s$, $%s$."
                  % (ve.tex, trai.tex, U, V, W))
        else:
            ly = (r"Theo quy tắc ba điểm: $%s + %s = %s$; phép cộng vectơ có tính chất giao hoán nên $%s = %s$, "
                  r"đúng với \emph{mọi} vị trí của $%s$, $%s$, $%s$."
                  % (_vt(U, W), _vt(W, V), trai.tex, ve.tex, trai.tex, U, V, W))
    else:
        ly = (r"Theo quy tắc trừ (hai vectơ chung điểm đầu $%s$): $%s = %s$, đúng với \emph{mọi} vị trí của "
              r"$%s$, $%s$, $%s$." % (a[0], ve.tex, trai.tex, U, V, W))
    ly += (r"\\ Các khẳng định còn lại sai vì: "
           + "; ".join(r"$%s = %s \ne %s$" % (n[1].tex, n[3], trai.tex) for n in nhieu) + ".")
    debai = (r"Cho ba điểm $%s$, $%s$, $%s$ phân biệt bất kì. Khẳng định nào sau đây luôn đúng?"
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
        giai = (r"Áp dụng quy tắc hình bình hành tại đỉnh $%s$: hai cạnh xuất phát từ $%s$ là $%s$, $%s$, đường chéo "
                r"xuất phát từ $%s$ là $%s$, nên $%s + %s = %s$."
                % (X, X, _vt(X, U), _vt(X, W), X, phai.tex, _vt(X, U), _vt(X, W), phai.tex))
        giai += (r"\\ Các khẳng định còn lại sai vì: "
                 + "; ".join(r"$%s = %s \ne %s$" % (l.tex, _b5_rut_diem(l, envs, _b5_cap_trong(l), ten), phai.tex)
                             for _, l in nhieu) + ".")
        debai = r"Cho hình bình hành $%s$. Khẳng định nào sau đây đúng?" % "".join(ten)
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
    muc, q = ("hàng phần trăm", "0.01") if x < 10 else ("hàng phần mười", "0.1")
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
            mo = r"Cho hình vuông $%s$ cạnh $%s$" % (ten, _b8_tex(p))
        elif kieu == "hcn":
            if not so:
                p, q = random.choice([(_A8, 2 * _A8), (2 * _A8, _A8), (_A8, _A8 * r3), (_A8 * r3, _A8), (3 * _A8, 4 * _A8),
                                      (4 * _A8, 3 * _A8)])
            else:
                p, q = random.choice([(3, 4), (4, 3), (6, 8), (8, 6), (5, 12)] + [tuple(random.sample(range(2, 10), 2))] * 3)
            P = {A: (0, 0), B: (p, 0), C: (p, q), D: (0, q)}
            mo = r"Cho hình chữ nhật $%s$ có $%s = %s$, $%s = %s$" % (ten, A + B, _b8_tex(p), A + D, _b8_tex(q))
        else:
            p = _A8 if not so else random.randint(2, 9)
            q = p
            P = {A: (0, 0), B: (p, 0), D: (p / _sp8.Integer(2), p * r3 / 2)}
            P[C] = (P[B][0] + P[D][0], P[B][1] + P[D][1])
            mo = r"Cho hình thoi $%s$ cạnh $%s$ có $\widehat{%s} = 60^\circ$" % (ten, _b8_tex(p), B + A + D)
        O = "O" if "O" not in ten else "I"
        P[O] = ((P[A][0] + P[C][0]) / 2, (P[A][1] + P[C][1]) / 2)
        H.update(dinh=list(ten), O=O, P=P,
                 mo=lambda co_O, mo=mo, O=O: mo + ((r" và hai đường chéo cắt nhau tại $%s$." % O) if co_O else "."))
        L = {}
        for X, Y, d in ((A, B, p), (B, C, q), (C, D, p), (D, A, q)):
            L[frozenset((X, Y))] = (d, None)
        if kieu in ("vuong", "hcn"):
            cheo = _sp8.sqrt(p ** 2 + q ** 2)
            for X, Y, Z in ((A, B, C), (B, C, D)):
                L[frozenset((X, Z))] = (cheo, r"$%s = \sqrt{%s^2 + %s^2} = \sqrt{%s + %s} = %s$ (định lí Pythagore trong "
                                               r"tam giác $%s$ vuông tại $%s$)"
                                        % (X + Z, X + Y, Y + Z, _b8_tex(_sp8.expand(L[frozenset((X, Y))][0] ** 2)),
                                           _b8_tex(_sp8.expand(L[frozenset((Y, Z))][0] ** 2)), _b8_tex(cheo), X + Y + Z, Y))
            for X in ten:
                L[frozenset((O, X))] = (cheo / 2, r"$%s$ là trung điểm của hai đường chéo nên $%s = \dfrac{1}{2}%s = %s$"
                                        % (O, O + X, A + C if X in (A, C) else B + D, _b8_tex(cheo / 2)))
        else:
            L[frozenset((B, D))] = (p, r"tam giác $%s$ có $%s = %s$ và $\widehat{%s} = 60^\circ$ nên là tam giác đều, "
                                       r"$%s = %s$" % (A + B + D, A + B, A + D, B + A + D, B + D, _b8_tex(p)))
            L[frozenset((A, C))] = (p * r3, r"$%s$ là trung điểm của $%s$ và $%s$ vuông góc $%s$ nên $%s = 2%s = "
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
        mo = r"Cho tam giác đều $%s$ cạnh $%s$." % (ten, _b8_tex(p))
    else:
        if not so:
            p, q = random.choice([(_A8, _A8 * r3), (_A8 * r3, _A8), (3 * _A8, 4 * _A8), (4 * _A8, 3 * _A8), (_A8, 2 * _A8),
                                  (2 * _A8, _A8)])
        else:
            p, q = random.choice([(6, 8), (8, 6), (3, 4), (5, 12), (12, 5)] + [tuple(random.sample(range(2, 10), 2))] * 3)
        P = {A: (0, 0), B: (p, 0), C: (0, q)}
        bc = _sp8.sqrt(p ** 2 + q ** 2)
        L = {frozenset((A, B)): (p, None), frozenset((A, C)): (q, None),
             frozenset((B, C)): (bc, r"$%s = \sqrt{%s^2 + %s^2} = \sqrt{%s + %s} = %s$ (định lí Pythagore)"
                                 % (B + C, A + B, A + C, _b8_tex(_sp8.expand(p ** 2)), _b8_tex(_sp8.expand(q ** 2)),
                                    _b8_tex(bc)))}
        mo = r"Cho tam giác $%s$ vuông tại $%s$ có $%s = %s$, $%s = %s$." % (ten, A, A + B, _b8_tex(p), A + C, _b8_tex(q))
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
                    ly = r"$%s + %s = %s$ (quy tắc ba điểm)" % (_vt(*u), _vt(*v), _vt(P_, S))
                elif P_ == R:
                    wv = _b8_vec(H, R, S)
                    T = _b8_tim(H, (Q, wv), diem)
                    if T and T != P_:
                        kq, nhom = (P_, T), "hbh"
                        ly = (r"$%s%s%s%s$ là hình bình hành nên $%s + %s = %s$ (quy tắc hình bình hành)"
                              % (P_, Q, T, S, _vt(*u), _vt(*v), _vt(P_, T)))
                if kq is None and Q != R and P_ != R:
                    T = _b8_tim(H, (Q, _b8_vec(H, R, S)), diem)
                    if T and T != P_:
                        kq, nhom = (P_, T), "thay"
                        ly = (r"$%s = %s$ nên $%s + %s = %s + %s = %s$"
                              % (_vt(*v), _vt(Q, T), _vt(*u), _vt(*v), _vt(*u), _vt(Q, T), _vt(P_, T)))
            else:
                if P_ == R and Q != S:
                    kq, nhom = (S, Q), "tru"
                    ly = r"$%s - %s = %s$ (quy tắc trừ)" % (_vt(*u), _vt(*v), _vt(S, Q))
                elif Q == S and P_ != R:
                    kq, nhom = (P_, R), "doi"
                    ly = (r"$%s - %s = %s + %s = %s$ (vectơ đối, quy tắc ba điểm)"
                          % (_vt(*u), _vt(*v), _vt(*u), _vt(S, R), _vt(P_, R)))
                elif P_ != R:
                    T = _b8_tim(H, (P_, _b8_vec(H, R, S)), diem)
                    if T and T != Q:
                        kq, nhom = (T, Q), "thay"
                        ly = (r"$%s = %s$ nên $%s - %s = %s - %s = %s$ (quy tắc trừ)"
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
                        ly = r"Ta có $%s = " % bt_goc
                        if phep == "-":
                            ly += r"%s + %s = " % (_vt(*d1), _vt(*e2))
                        ly += (r"\left(%s + %s\right) + \left(%s + %s\right) = %s + %s$ (vì $%s + %s = \overrightarrow{0}$). "
                               r"Hai vectơ $%s$, $%s$ bằng nhau (hai cạnh đối của hình bình hành) nên "
                               r"$\left|%s + %s\right| = 2%s$"
                               % (_vt(d1[0], Y), _vt(Y, d1[1]), _vt(e2[0], Z), _vt(Z, e2[1]), _vt(*w1), _vt(*w2),
                                  _vt(Y, d1[1]), _vt(Z, e2[1]), _vt(*w1), _vt(*w2), _vt(*w1), _vt(*w2),
                                  w1[0] + w1[1]))
                        dd, ly_dd = H["L"][frozenset(w1)]
                        ly = (ly[:-1] + r" = %s$" % _b8_tex(2 * dd)) if ly_dd is None else (ly + r", mà %s" % ly_dd)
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
                ly = (r"Gọi $%s$ là trung điểm của $%s$, dựng hình bình hành $%s%s%s%s$ thì $%s + %s = %s$ (quy tắc hình "
                      r"bình hành) và $%s$ là trung điểm của $%s$. Tam giác đều cạnh $%s$ có đường trung tuyến "
                      r"$%s = %s$ nên $%s = 2%s = %s$"
                      % (M, Y + Z, X, Y, T, Z, _vt(X, Y), _vt(X, Z), _vt(X, T), M, X + T, _b8_tex(H["canh"]), X + M,
                         _b8_tex(H["canh"] * _sp8.sqrt(3) / 2), X + T, X + M, _b8_tex(d)))
            else:
                d = H["L"][frozenset((B, C))][0]
                ly = (r"Dựng hình chữ nhật $%s%s%s%s$ thì $%s + %s = %s$ (quy tắc hình bình hành) và $%s = %s$ (hai "
                      r"đường chéo của hình chữ nhật bằng nhau). Mà %s"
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
    giai = (ly if not kq else r"Ta có %s" % ly) + "."
    if ly_dd:
        giai += r"\\ Mà %s." % ly_dd
    giai += r"\\ Do đó $\left|%s\right| = %s$." % (bt, _b8_tex(d))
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
        debai = mo + r" Độ dài của vectơ $%s$ bằng" % bt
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
        debai = mo + r" Tính $\left|%s\right|$%s." % (bt, (r" (làm tròn kết quả đến %s)" % muc) if muc else "")
        if muc:
            giai += r" Vậy $\left|%s\right| \approx %s$." % (bt, dap)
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
        quan_he = r"hai lực $%s$, $%s$ cùng phương, cùng chiều" % (F1, F2)
    elif g == 180:
        quan_he = r"hai lực $%s$, $%s$ cùng phương, ngược chiều" % (F1, F2)
    else:
        quan_he = r"góc giữa hai vectơ $%s$, $%s$ bằng $%d^\circ$" % (F1, F2, g)
    dap, tron = _b8_luc_so(R)
    lam_tron = r" (làm tròn kết quả đến hàng phần mười)" if tron else ""
    if can_bang:
        debai = (r"Một vật đứng yên dưới tác dụng của ba lực $%s$, $%s$, $%s$, trong đó %s và %s. Tính độ lớn của lực "
                 r"$%s$%s." % (F1, F2, F3, so, quan_he, F3, lam_tron))
        giai = (r"Vật đứng yên (cân bằng) nên $%s + %s + %s = \overrightarrow{0}$, suy ra $%s = -\left(%s + %s\right)$, "
                r"do đó $%s = \left|%s + %s\right|$.\\ " % (F1, F2, F3, F3, F1, F2, do(F3), F1, F2))
        hoi = do(F3)
    else:
        debai = (r"Hai lực $%s$, $%s$ cùng tác dụng vào một vật, trong đó %s và %s. Tính độ lớn hợp lực "
                 r"$%s + %s$%s." % (F1, F2, so, quan_he, F1, F2, lam_tron))
        giai, hoi = "", r"\left|%s + %s\right|" % (F1, F2)
    tong = r"\left|%s + %s\right|" % (F1, F2)
    if g == 0:
        giai += r"Hai lực cùng hướng nên $%s = %d + %d = %d\ \text{N}$." % (tong, p, q, p + q)
    elif g == 180:
        giai += (r"Hai lực ngược hướng nên $%s = \left|%d - %d\right| = %d\ \text{N}$%s." % (tong, p, q, abs(p - q),
                 r" (hai lực đối nhau, hợp lực bằng $\overrightarrow{0}$)" if p == q else ""))
    else:
        R2 = _sp8.nsimplify(R ** 2)
        giai += (r"Đặt $\overrightarrow{OA} = %s$, $\overrightarrow{OB} = %s$ và dựng hình bình hành $OACB$ thì "
                 r"$%s + %s = \overrightarrow{OC}$ (quy tắc hình bình hành). Tam giác $OAC$ có $OA = %d$, $AC = OB = %d$, "
                 r"$\widehat{OAC} = 180^\circ - %d^\circ = %d^\circ$. Theo định lí côsin:\\ "
                 r"$OC^2 = OA^2 + AC^2 - 2\cdot OA\cdot AC\cdot\cos\widehat{OAC} = %d^2 + %d^2 - 2\cdot %d\cdot %d\cdot\cos %d^\circ "
                 r"= %s$.\\ " % (F1, F2, F1, F2, p, q, g, 180 - g, p, q, p, q, 180 - g, _b8_tex(R2)))
        if tron:
            giai += r"Vậy $%s = OC = \sqrt{%s} \approx %s\ \text{N}$." % (tong, _b8_tex(R2), dap)
        else:
            giai += r"Vậy $%s = OC = \sqrt{%s} = %s\ \text{N}$." % (tong, _b8_tex(R2), dap)
    if can_bang:
        giai += r"\\ Vậy $%s %s %s\ \text{N}$." % (hoi, r"\approx" if tron else "=", dap)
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
        debai = debai[:-1] + r" (đơn vị: N)."
        d = float(dap.replace(",", "."))
        du = [_xx4(d + k, 1) for k in (1, -1, 2, -2, 3, 5) if d + k > 0]
        cau += MC_SA_answer_const(debai, dap, ds + du, giai, 0, 0, dang)
    return cau


# ---------------------------------------------------------------------
# B11_VD060_B (vận tốc thực = tổng hai vectơ vận tốc) và VD060_C (hợp lực trong bối cảnh thực tế). Bài toán thực tế
# tách riêng chữ C với VD060_A (không thực tế) theo ý cô Lan 16/10/2026.
# ---------------------------------------------------------------------
_B8_MUC = {0: "hàng đơn vị", 1: "hàng phần mười", 2: "hàng phần trăm"}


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
        gi = (r"Vì $%s \perp %s$ nên hình bình hành dựng trên hai vectơ này là hình chữ nhật, do đó "
              r"$%s = \sqrt{%s^2 + %s^2} = \sqrt{%s}" % (u, w, tong, _b8_so(p), _b8_so(q), _b8_so(p * p + q * q)))
    else:
        R2 = _sp8.sympify(p ** 2 + q ** 2 + 2 * p * q * _sp8.cos(_sp8.pi * g / 180))
        gt = _b8_tex(R2) if R2.is_Rational or g in (30, 45, 60, 120, 135, 150) else r"\approx %s" % _b8_tron(R2, 2)
        gi = (r"Đặt $\overrightarrow{OA} = %s$, $\overrightarrow{OB} = %s$ và dựng hình bình hành $OACB$ thì "
              r"$%s + %s = \overrightarrow{OC}$ (quy tắc hình bình hành). Tam giác $OAC$ có $OA = %s$, $AC = OB = %s$, "
              r"$\widehat{OAC} = 180^\circ - %d^\circ = %d^\circ$. Theo định lí côsin:\\ "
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
            huong = r"mũi ca nô luôn hướng vuông góc với bờ"
        elif g < 90:
            huong = r"mũi ca nô luôn hướng chếch xuôi dòng, hợp với hướng dòng nước một góc $%d^\circ$" % g
        else:
            huong = r"mũi ca nô luôn hướng chếch ngược dòng, hợp với hướng dòng nước một góc $%d^\circ$" % g
        de = (r"Một ca nô chạy qua một khúc sông thẳng, %s. Vận tốc riêng của ca nô (so với dòng nước) có độ lớn $%d$ "
              r"km/h, dòng nước chảy song song với bờ với vận tốc $%d$ km/h." % (huong, p, q))
        dv, so_le = "km/h", 1
        hoi_qd = random.random() < 0.4
        ten = r"ca nô"
    elif bc == "nguoi_boi_qua_song":
        p = _sp8.Rational(random.choice([10, 12, 13, 14, 15, 16, 18, 20]), 10)
        q = _sp8.Rational(random.choice([4, 5, 6, 7, 8, 9]), 10)
        g = 90
        de = (r"Một người bơi qua một con sông, luôn bơi theo hướng vuông góc với bờ với vận tốc riêng (so với dòng "
              r"nước) có độ lớn $%s$ m/s; dòng nước chảy song song với bờ với vận tốc $%s$ m/s." % (_b8_so(p), _b8_so(q)))
        dv, so_le, ten = "m/s", 2, r"người đó"
    else:
        p, q = random.randint(8, 20), random.randint(2, 8)
        g, gio = random.choice([(90, "hướng Bắc"), (90, "hướng Nam"), (45, "hướng Đông Bắc"), (135, "hướng Tây Bắc"),
                                (45, "hướng Đông Nam"), (135, "hướng Tây Nam")])
        de = (r"Một flycam bay theo hướng Đông với vận tốc riêng (so với không khí) có độ lớn $%d$ m/s; gió thổi theo "
              r"%s với vận tốc $%d$ m/s." % (p, gio, q))
        dv, so_le, ten = "m/s", 1, r"flycam"
    R = _b8_tong_hai(p, q, g)
    giai = (r"Gọi $%s$ là vận tốc riêng, $%s$ là vận tốc của %s; vận tốc thực tế là $\vec v = %s + %s$, "
            r"góc giữa $%s$ và $%s$ bằng $%d^\circ$.\\ "
            % (v1, v2, "dòng nước" if bc != "flycam_gap_gio" else "gió", v1, v2, v1, v2, g))
    if hoi_qd:
        t = random.choice([(15, _sp8.Rational(1, 4)), (20, _sp8.Rational(1, 3)), (30, _sp8.Rational(1, 2)),
                           (45, _sp8.Rational(3, 4)), (90, _sp8.Rational(3, 2))])
        hoi = r"Tính quãng đường thực tế ca nô đi được sau $%d$ phút" % t[0]
        dap = _b8_tron(R * t[1], 1)
        giai += _b8_giai_tong(v1, v2, p, q, g, dv, _b8_tron(R, 3), _b8_can_tron(R, 3))
        giai += (r"\\ Ca nô chuyển động thẳng đều với tốc độ $\left|\vec v\right|$ nên sau $%d$ phút $= %s$ giờ đi được "
                 r"$s = \left|\vec v\right|\cdot %s \approx %s$ (km)." % (t[0], _b8_tex(t[1]), _b8_tex(t[1]), dap))
        giai = giai if _b8_can_tron(R * t[1], 1) else giai.replace(r"\approx %s$ (km)" % dap, r"= %s$ (km)" % dap)
        nhieu = _b8_nhieu_tong(p * t[1], q * t[1], g, 1, dap)
        return de, hoi, dap, 1, nhieu, giai, "km", _b8_can_tron(R * t[1], 1)
    hoi = r"Tính tốc độ thực tế của %s" % ten
    dap = _b8_tron(R, so_le)
    giai += _b8_giai_tong(v1, v2, p, q, g, dv, dap, _b8_can_tron(R, so_le))
    return de, hoi, dap, so_le, _b8_nhieu_tong(p, q, g, so_le, dap), giai, dv, _b8_can_tron(R, so_le)


def _b8_cau_thuc_te(sinh, dang, mc):
    cau = ""
    for _ in range(1):
        de, hoi, dap, so_le, nhieu, giai, dv, tron = sinh()
        lam_tron = (r"làm tròn kết quả đến %s" % _B8_MUC[so_le]) if tron else ""
        if mc:
            debai = de + " " + hoi + ((r" (%s)." % lam_tron) if tron else ".")
            fm = lambda t: r"$%s$ %s" % (t, dv)
            return MC_SA_answer_text(debai, fm(dap), [fm(t) for t in nhieu[:3]], giai, 0, 0, dang)
        debai = de + " " + hoi + r" (đơn vị: %s%s)." % (dv, ("; " + lam_tron) if tron else "")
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
        de = (r"Hai người đứng trên bờ cùng kéo một con thuyền bằng hai sợi dây với các lực $%s$, $%s$ có độ lớn lần lượt "
              r"là $%d$ N và $%d$ N, góc giữa hai lực bằng $%d^\circ$." % (F1, F2, p, q, g))
        can, vat = "lực cản của nước", "con thuyền"
    elif bc == "tau_keo_sa_lan":
        p, q, dv = random.randint(20, 90), random.randint(20, 90), "kN"
        de = (r"Hai tàu kéo cùng kéo một sà lan bằng hai dây cáp với các lực $%s$, $%s$ có độ lớn lần lượt là $%d$ kN và "
              r"$%d$ kN, góc giữa hai dây cáp bằng $%d^\circ$." % (F1, F2, p, q, g))
        can, vat = "lực cản của nước", "sà lan"
    else:
        p, q, dv = random.randint(50, 200), random.randint(50, 200), "N"
        de = (r"Hai công nhân kéo một kiện hàng trên mặt sàn nằm ngang bằng hai sợi dây với các lực $%s$, $%s$ (song "
              r"song với mặt sàn) có độ lớn lần lượt là $%d$ N và $%d$ N, góc giữa hai lực bằng $%d^\circ$." % (F1, F2, p, q, g))
        can, vat = "lực ma sát", "kiện hàng"
    R = _b8_tong_hai(p, q, g)
    dap = _b8_tron(R, 0)
    giai = _b8_giai_tong(F1, F2, p, q, g, dv, dap, _b8_can_tron(R, 0))
    if deu:
        de += (r" Biết %s chuyển động thẳng đều theo hướng của hợp lực và %s (ngược hướng chuyển động) cân bằng "
               r"với hợp lực hai lực kéo." % (vat, can))
        hoi = r"Tính độ lớn của %s" % can
        giai = (r"Vật chuyển động thẳng đều nên %s $\overrightarrow{F_c}$ cân bằng với hợp lực: "
                r"$\overrightarrow{F_c} = -\left(%s + %s\right)$, do đó $\left|\overrightarrow{F_c}\right| = "
                r"\left|%s + %s\right|$.\\ " % (can, F1, F2, F1, F2)) + giai
    else:
        hoi = r"Tính độ lớn hợp lực của hai lực kéo tác dụng lên %s" % vat
        giai = r"Hợp lực là $\vec F = %s + %s$.\\ " % (F1, F2) + giai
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
        phu = {"O": r"hai đường chéo cắt nhau tại $O$"}
        trung = {"O": [(A, C), (B, D)]}
        return dict(kieu="hbh", ten=ten, dinh=list(ten), diem=list(ten) + ["O"], E=envs, phu=phu, trung=trung,
                    mo=lambda dung: r"Cho hình bình hành $%s$%s." % (ten, (" có " + phu["O"]) if "O" in dung else ""))
    ten = random.choice(["ABC", "DEF", "PQR"])
    A, B, C = ten
    _, Y, Z = random.sample(ten, 3) if False else (None,) + tuple(random.sample([B, C, A], 2))
    envs = []
    for _ in range(3):
        E = {t: complex(random.uniform(-9, 9), random.uniform(-9, 9)) for t in ten}
        E["G"] = (E[A] + E[B] + E[C]) / 3
        E["I"] = (E[Y] + E[Z]) / 2
        envs.append(E)
    phu = {"G": r"trọng tâm $G$", "I": r"$I$ là trung điểm của cạnh $%s$" % "".join(sorted(Y + Z))}
    trung = {"I": [(Y, Z)]}

    def mo(dung):
        k = [x for x in ("G", "I") if x in dung]
        if not k:
            return r"Cho tam giác $%s$." % ten
        if k[0] == "G":
            return r"Cho tam giác $%s$ có %s%s." % (ten, phu["G"], (", " + phu["I"]) if len(k) > 1 else "")
        return r"Cho tam giác $%s$, %s." % (ten, phu["I"])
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
                    return r"$%s$ là trung điểm của $%s$" % (c, X + Y)
    return r"$%s$ là hình bình hành" % H["ten"]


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
        return [(1,) + w], r"$%s = %s$ (vì %s)" % (_vt(*w), _vt(U, V), _b8h_ly_bang(H, w, u))
    if k == "doi":
        return [(-1, V, U)], None
    dinh = [t for t in H["dinh"] if t not in u]                    # hai đỉnh còn lại
    if U == "G":                                                   # GA = BG + CG
        hang = [(1, dinh[0], "G"), (1, dinh[1], "G")]
    else:                                                          # AG = GB + GC
        hang = [(1, "G", dinh[0]), (1, "G", dinh[1])]
    return hang, (r"$%s + %s = %s$ (vì $G$ là trọng tâm nên $\overrightarrow{G%s} + \overrightarrow{G%s} + "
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
        return r"Ta có " + "; ".join(buoc) + r". Do đó " + gi
    return r"Viết vectơ đối thành dấu cộng rồi dùng quy tắc ba điểm: " + gi


def _b8_tap_hop(kieu):
    """kieu 'trung_truc' (dạng A_01) hoặc 'duong_tron' (A_02). -> (debai đầu, dk tex, dap, nhieu, giai_a, dap_a, giai_b)."""
    H = _b8h_hinh()
    tt = lambda X, Y: r"đường trung trực của đoạn thẳng $%s$" % "".join(sorted((X, Y))) if X != Y else None
    tron = lambda T, r: r"đường tròn tâm $%s$, bán kính bằng $%s$" % (T, r)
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
        ung = [_ml(5, tt(X1, X2)), _ml(5, tt(P, X2) if X2 != Q else tt(X1, Q)), _ml(5, r"đường thẳng $%s$" % "".join(sorted((P, Q)))),
               _ml(5, r"đường tròn đường kính $%s$" % "".join(sorted((P, Q))))]
        giai_a = _b8h_giai(t1, b1, c1, _vt("M", P)) + r"\\ " + _b8h_giai(t2, b2, c2, _vt("M", Q))
        dap_a = r"%s = %s,\ %s = %s" % (t1, _vt("M", P), t2, _vt("M", Q))
        giai_b = (r"Điều kiện trở thành $\left|%s\right| = \left|%s\right|$, tức là $M%s = M%s$: $M$ cách đều hai điểm "
                  r"$%s$, $%s$. Vậy tập hợp các điểm $M$ là %s." % (_vt("M", P), _vt("M", Q), P, Q, P, Q, dap))
        dung = set(t1 + t2)
    else:
        while True:
            P = random.choice(diem)
            Z, W = random.sample(H["dinh"], 2)                    # bán kính là một cạnh / đường chéo của hình
            t1, b1, c1, h1 = _b8h_bieu_thuc(H, "M", P, True)
            X1 = h1[0][1]
            if random.random() < 0.4:                              # |MW - MZ| = ZW (quy tắc trừ)
                t2 = r"%s - %s" % (_vt("M", W), _vt("M", Z))
                g2 = r"$%s = %s$ (quy tắc trừ)" % (t2, _vt(Z, W))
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
        ung = [_ml(5, tron(X1, r)), _ml(5, r"đường tròn đường kính $%s$" % r), _ml(5, tt(P, X1)),
               _ml(5, tron(P, ban_kinh_sai) if ban_kinh_sai and set(ban_kinh_sai) != set(r) else tron(P, r[0] + P)
               if r[0] != P else None)]
        giai_a = _b8h_giai(t1, b1, c1, _vt("M", P)) + r"\\ " + g2 + r", nên $\left|%s\right| = %s$." % (t2, r)
        dap_a = r"%s = %s,\ \left|%s\right| = %s" % (t1, _vt("M", P), t2, r)
        giai_b = (r"Điều kiện trở thành $M%s = %s$ ($%s$ là độ dài không đổi). Vậy tập hợp các điểm $M$ là %s."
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
        debai = mo + r" Tập hợp các điểm $M$ thoả mãn $%s$ là" % dk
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
        hoi_a = r"Rút gọn các biểu thức vectơ trong đẳng thức $%s$." % dk
        hoi_b = r"Tìm tập hợp các điểm $M$ thoả mãn $%s$." % dk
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


_B8NB_QT = ["quy tắc ba điểm", "quy tắc hình bình hành", "quy tắc trừ", "tính chất giao hoán của phép cộng vectơ"]


def _b8nb_dien_tong():
    """Kho điền khuyết về tổng hai vectơ. -> [(câu dẫn, đáp án, [nhiễu], lời giải)]."""
    X, Y, Z, T, a, b, c = _b8nb_ten()
    v = _vt
    return [
        (r"Cho hai vectơ $%s$, $%s$. Lấy một điểm $%s$ tuỳ ý, vẽ $%s = %s$ và $%s = %s$. Khi đó vectơ $%s + %s$ là"
         % (a, b, X, v(X, Y), a, v(Y, Z), b, a, b), "$%s$" % v(X, Z), ["$%s$" % v(Z, X), "$%s$" % v(Y, X), "$%s$" % v(Z, Y)],
         r"Theo định nghĩa tổng hai vectơ: vẽ $%s = %s$, $%s = %s$ thì $%s + %s = %s$." % (v(X, Y), a, v(Y, Z), b, a, b,
                                                                                    v(X, Z))),
        (r"Với ba điểm $%s$, $%s$, $%s$ bất kì, đẳng thức $%s + %s = %s$ được gọi là" % (X, Y, Z, v(X, Y), v(Y, Z), v(X, Z)),
         _B8NB_QT[0], _B8NB_QT[1:], r"Đẳng thức $%s + %s = %s$ là quy tắc ba điểm." % (v(X, Y), v(Y, Z), v(X, Z))),
        (r"Cho hình bình hành $%s$. Đẳng thức $%s + %s = %s$ được gọi là" % (X + Y + Z + T, v(X, Y), v(X, T), v(X, Z)),
         _B8NB_QT[1], [_B8NB_QT[0], _B8NB_QT[2], _B8NB_QT[3]],
         r"Với hình bình hành $%s$: $%s + %s = %s$ là quy tắc hình bình hành." % (X + Y + Z + T, v(X, Y), v(X, T), v(X, Z))),
        (r"Cho hình bình hành $%s$. Theo quy tắc hình bình hành, $%s + %s$ bằng" % (X + Y + Z + T, v(X, Y), v(X, T)),
         "$%s$" % v(X, Z), ["$%s$" % v(Y, T), "$%s$" % v(T, Y), "$%s$" % v(Z, X)],
         r"Quy tắc hình bình hành: tổng hai vectơ cạnh xuất phát từ đỉnh $%s$ là vectơ đường chéo xuất phát từ $%s$: "
         r"$%s + %s = %s$." % (X, X, v(X, Y), v(X, T), v(X, Z))),
        (r"Theo quy tắc ba điểm, với ba điểm $%s$, $%s$, $%s$ bất kì, $%s + %s$ bằng" % (X, Y, Z, v(X, Y), v(Y, Z)),
         "$%s$" % v(X, Z), ["$%s$" % v(Z, X), "$%s$" % v(Y, Y), "$%s$" % v(X, Y)],
         r"Quy tắc ba điểm: $%s + %s = %s$." % (v(X, Y), v(Y, Z), v(X, Z))),
        (r"Với mọi vectơ $%s$, tổng $%s + \overrightarrow{0}$ bằng" % (a, a), "$%s$" % a,
         [r"$\overrightarrow{0}$", "$-%s$" % a, "$%s + %s$" % (a, a)],
         r"Vectơ-không cộng với vectơ nào cũng bằng chính vectơ đó: $%s + \overrightarrow{0} = %s$." % (a, a)),
        (r"Với điểm $%s$ bất kì, vectơ $%s$ là" % (X, v(X, X)), r"vectơ-không",
         [r"vectơ đối của $%s$" % v(X, Y), r"vectơ có độ dài bằng $1$", r"không phải là vectơ"],
         r"Vectơ có điểm đầu và điểm cuối trùng nhau là vectơ-không: $%s = \overrightarrow{0}$." % v(X, X)),
    ]


def _b8nb_dien_hieu():
    X, Y, Z, T, a, b, c = _b8nb_ten()
    v = _vt
    return [
        (r"Vectơ đối của vectơ $%s$ là" % v(X, Y), "$%s$" % v(Y, X),
         ["$%s$" % v(X, Y), r"$\overrightarrow{0}$", "$-%s$" % v(Y, X)],
         r"Vectơ đối của $%s$ là vectơ cùng độ dài, ngược hướng, tức là $%s$: $-%s = %s$." % (v(X, Y), v(Y, X), v(X, Y),
                                                                                        v(Y, X))),
        (r"Vectơ đối của vectơ-không là", "vectơ-không",
         ["không tồn tại", r"mọi vectơ khác $\overrightarrow{0}$", r"vectơ có độ dài bằng $1$"],
         r"Vectơ đối của $\overrightarrow{0}$ là $\overrightarrow{0}$."),
        (r"Hai vectơ đối nhau là hai vectơ", "có cùng độ dài và ngược hướng",
         ["có cùng độ dài và cùng hướng", "ngược hướng", "có cùng độ dài"],
         r"Vectơ đối của $\vec a$ là vectơ cùng độ dài và ngược hướng với $\vec a$."),
        (r"Cho hai vectơ $%s$, $%s$. Hiệu $%s - %s$ là" % (a, b, a, b), r"$%s + \left(-%s\right)$" % (a, b),
         [r"$%s + \left(-%s\right)$" % (b, a), r"$-%s - %s$" % (a, b), r"$%s + %s$" % (a, b)],
         r"Theo định nghĩa: $%s - %s = %s + \left(-%s\right)$ (cộng với vectơ đối của $%s$)." % (a, b, a, b, b)),
        (r"Với ba điểm $%s$, $%s$, $%s$ bất kì, đẳng thức $%s - %s = %s$ được gọi là" % (Z, X, Y, v(Z, Y), v(Z, X), v(X, Y)),
         _B8NB_QT[2], [_B8NB_QT[0], _B8NB_QT[1], _B8NB_QT[3]],
         r"Hai vectơ chung điểm đầu $%s$: $%s - %s = %s$ là quy tắc trừ." % (Z, v(Z, Y), v(Z, X), v(X, Y))),
        (r"Với mọi vectơ $%s$, tổng $%s + \left(-%s\right)$ bằng" % (a, a, a), r"$\overrightarrow{0}$",
         ["$%s$" % a, "$-%s$" % a, "$%s + %s$" % (a, a)],
         r"Tổng của một vectơ với vectơ đối của nó bằng vectơ-không: $%s + \left(-%s\right) = \overrightarrow{0}$." % (a, a)),
        (r"Nếu $%s + %s = \overrightarrow{0}$ thì" % (a, b), r"$%s$ là vectơ đối của $%s$" % (b, a),
         [r"$%s = %s$" % (a, b), r"$%s$ và $%s$ cùng hướng" % (a, b), r"$%s = \overrightarrow{0}$" % a],
         r"$%s + %s = \overrightarrow{0}$ khi và chỉ khi $%s = -%s$, tức $%s$ là vectơ đối của $%s$." % (a, b, b, a, b, a)),
    ]


def _b8nb_dien_tinh_chat():
    X, Y, Z, T, a, b, c = _b8nb_ten()
    TEN = [_ml(4, "tính chất giao hoán"), _ml(4, "tính chất kết hợp"), _ml(4, "tính chất của vectơ-không"), _ml(4, "quy tắc ba điểm")]
    dang_thuc = [r"$%s + %s = %s + %s$" % (a, b, b, a),
                 r"$\left(%s + %s\right) + %s = %s + \left(%s + %s\right)$" % (a, b, c, a, b, c),
                 r"$%s + \overrightarrow{0} = \overrightarrow{0} + %s = %s$" % (a, a, a)]
    ra = []
    for i in range(3):
        ra.append((r"Với các vectơ $%s$, $%s$, $%s$ bất kì, đẳng thức %s thể hiện" % (a, b, c, dang_thuc[i]),
                   TEN[i] + " của phép cộng vectơ" if i < 2 else TEN[i],
                   [_lk(1 if (i < 2 and j < 2) else 2, t + (" của phép cộng vectơ" if j < 2 else ""))
                    for j, t in enumerate(TEN) if j != i],
                   r"%s là %s." % (dang_thuc[i], TEN[i] + (" của phép cộng vectơ" if i < 2 else ""))))
        sai = [_lk(1 if (i < 2 and j < 2) else 2, dang_thuc[j]) for j in range(3) if j != i] + [
            _lk(3 + i, [r"$%s + %s = %s - %s$" % (a, b, b, a), r"$\left(%s + %s\right) + %s = %s + \left(%s - %s\right)$" % (a, b, c, a, b, c),
                        r"$%s + \overrightarrow{0} = \overrightarrow{0}$" % a][i])]
        ra.append((r"Với các vectơ $%s$, $%s$, $%s$ bất kì, %s của phép cộng vectơ được viết là"
                   % (a, b, c, TEN[i] if i < 2 else "tính chất cộng với vectơ-không"), dang_thuc[i], sai,
                   r"%s là %s." % (dang_thuc[i], TEN[i] + (" của phép cộng vectơ" if i < 2 else ""))))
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
        (r"Với ba điểm $%s$, $%s$, $%s$ bất kì, $%s + %s = %s$" % (X, Y, Z, v(X, Y), v(Y, Z), v(X, Z)), True, "đó là quy tắc ba điểm"),
        (r"Nếu $%s$ là hình bình hành thì $%s + %s = %s$" % (h, v(X, Y), v(X, T), v(X, Z)), True, "đó là quy tắc hình bình hành"),
        (r"Với mọi vectơ $%s$, $%s + \overrightarrow{0} = %s$" % (a, a, a), True, "cộng với vectơ-không không làm thay đổi vectơ"),
        (r"Với mọi vectơ $%s$, $%s$: $%s + %s = %s + %s$" % (a, b, a, b, b, a), True, "phép cộng vectơ có tính chất giao hoán"),
        (r"Tổng của hai vectơ là một vectơ", True, "theo định nghĩa, tổng hai vectơ là một vectơ"),
        (r"Với hai điểm $%s$, $%s$ bất kì, $%s + %s = \overrightarrow{0}$" % (X, Y, v(X, Y), v(Y, X)), True,
         r"theo quy tắc ba điểm $%s + %s = %s = \overrightarrow{0}$" % (v(X, Y), v(Y, X), v(X, X))),
        (r"Với ba điểm $%s$, $%s$, $%s$ bất kì, $%s + %s = %s$" % (X, Y, Z, v(X, Y), v(Y, Z), v(Z, X)), False,
         r"theo quy tắc ba điểm $%s + %s = %s$, không phải $%s$" % (v(X, Y), v(Y, Z), v(X, Z), v(Z, X))),
        (r"Với ba điểm $%s$, $%s$, $%s$ bất kì, $%s + %s = %s$" % (X, Y, Z, v(X, Y), v(X, Z), v(Y, Z)), False,
         "quy tắc ba điểm cần điểm cuối của vectơ thứ nhất trùng điểm đầu của vectơ thứ hai"),
        (r"Nếu $%s$ là hình bình hành thì $%s + %s = %s$" % (h, v(X, Y), v(X, T), v(Y, T)), False,
         r"theo quy tắc hình bình hành $%s + %s = %s$" % (v(X, Y), v(X, T), v(X, Z))),
        (r"Với mọi vectơ $%s$, $%s + \overrightarrow{0} = \overrightarrow{0}$" % (a, a), False,
         r"$%s + \overrightarrow{0} = %s$" % (a, a)),
        (r"Với mọi vectơ $%s$, $%s$: $\left|%s + %s\right| = \left|%s\right| + \left|%s\right|$" % (a, b, a, b, a, b), False,
         "chỉ đúng khi hai vectơ cùng hướng (hoặc có một vectơ là vectơ-không)"),
        (r"Tổng của hai vectơ là một số", False, "tổng của hai vectơ là một vectơ"),
    ]


def _b8nb_kd_hieu():
    X, Y, Z, T, a, b, c = _b8nb_ten()
    v = _vt
    return [
        (r"Vectơ đối của $%s$ là $%s$" % (v(X, Y), v(Y, X)), True, "hai vectơ này cùng độ dài, ngược hướng"),
        (r"Vectơ đối của vectơ-không là vectơ-không", True, r"$-\overrightarrow{0} = \overrightarrow{0}$"),
        (r"Với mọi vectơ $%s$, $%s$: $%s - %s = %s + \left(-%s\right)$" % (a, b, a, b, a, b), True, "đó là định nghĩa hiệu hai vectơ"),
        (r"Với ba điểm $%s$, $%s$, $%s$ bất kì, $%s - %s = %s$" % (Z, X, Y, v(Z, Y), v(Z, X), v(X, Y)), True, "đó là quy tắc trừ"),
        (r"Hai vectơ đối nhau thì có cùng độ dài", True, "vectơ đối cùng độ dài, ngược hướng với vectơ đã cho"),
        (r"Với mọi vectơ $%s$, $%s + \left(-%s\right) = \overrightarrow{0}$" % (a, a, a), True, "tổng của một vectơ với vectơ đối của nó bằng vectơ-không"),
        (r"Vectơ đối của $%s$ là $%s$" % (v(X, Y), v(X, Y)), False, r"vectơ đối của $%s$ là $%s$" % (v(X, Y), v(Y, X))),
        (r"Hai vectơ đối nhau thì cùng hướng", False, "hai vectơ đối nhau ngược hướng"),
        (r"Với mọi vectơ $%s$, $%s$: $%s - %s = %s - %s$" % (a, b, a, b, b, a), False,
         r"$%s - %s$ và $%s - %s$ là hai vectơ đối nhau" % (a, b, b, a)),
        (r"Với ba điểm $%s$, $%s$, $%s$ bất kì, $%s - %s = %s$" % (Z, X, Y, v(Z, Y), v(Z, X), v(Y, X)), False,
         r"theo quy tắc trừ $%s - %s = %s$" % (v(Z, Y), v(Z, X), v(X, Y))),
        (r"Vectơ-không không có vectơ đối", False, "vectơ đối của vectơ-không là vectơ-không"),
        (r"Hai vectơ có cùng độ dài thì đối nhau", False, "còn phải ngược hướng"),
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
        debai = r"Khẳng định nào sau đây %s?" % (r"\textbf{đúng}" if hoi else r"\textbf{sai}")
        giai = r"\\ ".join(r"``%s'' là khẳng định %s vì %s." % (x[0], "đúng" if x[1] else "sai", x[2]) for x in [d] + s)
        cau += MC_SA_answer_text(debai, d[0], [_lk(ma_txt.get(x[0]) if hoi else 98, x[0]) for x in s], giai, 0, 0, dang)
    return cau


def _b8nb_sa_kd(kho, socau, dang):
    cau = ""
    for _ in range(socau):
        ds = kho()
        so_dung = random.choice([1, 2, 2, 3])
        chon = random.sample([x for x in ds if x[1]], so_dung) + random.sample([x for x in ds if not x[1]], 4 - so_dung)
        random.shuffle(chon)
        de = (r"Cho các khẳng định sau: \\ " + r"\\ ".join(r"%d) %s;" % (k + 1, x[0]) for k, x in enumerate(chon))
              + r"\\ Có bao nhiêu khẳng định đúng?")
        ly = r"\\ ".join(r"Khẳng định %d %s vì %s." % (k + 1, "đúng" if x[1] else "sai", x[2]) for k, x in enumerate(chon))
        ly += r"\\ Vậy có $%d$ khẳng định đúng." % so_dung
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
    mo = (r"Hình bên biểu diễn hai lực $%s$, $%s$ cùng tác động lên một vật (đặt tại $O$), góc giữa hai lực bằng "
          r"$%d^\circ$, $\left|%s\right| = %d$ N, $\left|%s\right| = %d$ N." % (F1, F2, g, F1, p, F2, q))
    if hoi == "tong":
        cau_hoi = r"Tính độ lớn của hợp lực $%s + %s$" % (F1, F2)
    elif hoi == "can_bang":
        cau_hoi = r"Cần tác động thêm lực $%s$ có độ lớn bằng bao nhiêu để vật đứng yên" % F3
    else:
        cau_hoi = r"Tính độ lớn của vectơ $%s - %s$" % (F1, F2)
    if hoi == "hieu":
        giai = (r"Đặt $\overrightarrow{OA} = %s$, $\overrightarrow{OB} = %s$ thì $%s - %s = \overrightarrow{OA} - "
                r"\overrightarrow{OB} = \overrightarrow{BA}$ (quy tắc trừ). Tam giác $OAB$ có $OA = %d$, $OB = %d$, "
                r"$\widehat{AOB} = %d^\circ$. Theo định lí côsin:\\ $AB^2 = %d^2 + %d^2 - 2\cdot %d\cdot %d\cdot\cos %d^\circ = %s$."
                % (F1, F2, F1, F2, p, q, g, p, q, p, q, g, _b8_tex(R2)))
        tong = r"\left|%s - %s\right| = AB" % (F1, F2)
    else:
        giai = (r"Đặt $\overrightarrow{OA} = %s$, $\overrightarrow{OB} = %s$ và dựng hình bình hành $OACB$ thì "
                r"$%s + %s = \overrightarrow{OC}$ (quy tắc hình bình hành). Tam giác $OAC$ có $OA = %d$, $AC = OB = %d$, "
                r"$\widehat{OAC} = 180^\circ - %d^\circ = %d^\circ$. Theo định lí côsin:\\ "
                r"$OC^2 = %d^2 + %d^2 - 2\cdot %d\cdot %d\cdot\cos %d^\circ = %s$."
                % (F1, F2, F1, F2, p, q, g, 180 - g, p, q, p, q, 180 - g, _b8_tex(R2)))
        tong = r"\left|%s + %s\right| = OC" % (F1, F2)
        if hoi == "can_bang":
            giai = (r"Vật đứng yên khi $%s + %s + %s = \overrightarrow{0}$, tức $%s = -\left(%s + %s\right)$, nên "
                    r"$\left|%s\right| = \left|%s + %s\right|$.\\ " % (F1, F2, F3, F3, F1, F2, F3, F1, F2)) + giai
    hinh = _b8_hinh_hai_luc(p, q, g, random.choice([0, 0, 10, 20, -15]))
    sai_dau = _sp8.sqrt(_sp8.sympify(p * p + q * q - 2 * dau * p * q * cos))
    ung = [sai_dau, p + q, abs(p - q), _sp8.sqrt(p * p + q * q), R2] + [_sp8.sqrt(R2 + k) for k in (2, -2, 4, 1, 3) if R2 + k > 0]
    ung_ma = [10, 7, 8, 11, 12] + [None] * (len(ung) - 5)       # 02/12/2026: ma loi 040, co Lan duyet lai
    cham = "?" if hoi == "can_bang" else "."
    if mc:
        dap = _b8_tex(R)
        giai += r"\\ Vậy độ lớn cần tìm là $%s = \sqrt{%s}%s$ N." % (tong, _b8_tex(R2),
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
    giai += r"\\ Vậy độ lớn cần tìm là $%s = \sqrt{%s} %s %s$ (N)." % (tong, _b8_tex(R2), r"\approx" if muc else "=", dap)
    lam = (r" (đơn vị: N; làm tròn kết quả đến %s)" % muc) if muc else r" (đơn vị: N)"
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
        vat, nguoi = "khẩu pháo", random.choice([80, 90, 100, 120, 150])
        mo = (r"Bộ đội kéo một khẩu pháo có trọng lượng $%s$ N lên một con dốc nghiêng $%d^\circ$ so với phương nằm ngang "
              r"(xem hình). Coi khẩu pháo chịu ba lực: trọng lực $\overrightarrow{P}$, phản lực $\overrightarrow{w}$ của "
              r"mặt dốc (vuông góc với mặt dốc) và lực kéo $\overrightarrow{F}$ (theo phương dốc, hướng lên đỉnh dốc); "
              r"kéo được khẩu pháo khi $\left|\overrightarrow{F}\right|$ không nhỏ hơn độ lớn cần thiết để "
              r"$\overrightarrow{F} + \overrightarrow{P} + \overrightarrow{w} = \overrightarrow{0}$."
              % (_b8_ngan_cach(P), a))
        hoi = random.choice(["nguoi", "nguoi", "luc_kn", "phan_luc_kn"])
    elif bc == "keo_xe_hang_len_doc":
        P = random.randint(30, 90) * 100                                     # N
        vat, nguoi = "xe chở hàng", random.choice([150, 180, 200, 250])
        mo = (r"Một nhóm công nhân kéo một xe chở hàng có trọng lượng $%s$ N lên một con dốc nghiêng $%d^\circ$ so với "
              r"phương nằm ngang (xem hình). Coi xe chịu ba lực: trọng lực $\overrightarrow{P}$, phản lực "
              r"$\overrightarrow{w}$ của mặt dốc (vuông góc với mặt dốc) và lực kéo $\overrightarrow{F}$ (theo phương "
              r"dốc, hướng lên đỉnh dốc); kéo được xe khi $\left|\overrightarrow{F}\right|$ không nhỏ hơn độ lớn cần thiết "
              r"để $\overrightarrow{F} + \overrightarrow{P} + \overrightarrow{w} = \overrightarrow{0}$." % (_b8_ngan_cach(P), a))
        hoi = random.choice(["nguoi", "nguoi", "luc_n", "phan_luc_n"])
    else:
        P = random.randint(20, 95) * 100
        vat, nguoi = "khúc gỗ", None
        mo = (r"Một tời kéo một khúc gỗ có trọng lượng $%s$ N lên một mặt dốc nghiêng $%d^\circ$ so với phương nằm ngang "
              r"(xem hình). Coi khúc gỗ chịu ba lực: trọng lực $\overrightarrow{P}$, phản lực $\overrightarrow{w}$ của mặt "
              r"dốc (vuông góc với mặt dốc) và lực kéo $\overrightarrow{F}$ của dây tời (theo phương dốc, hướng lên đỉnh "
              r"dốc), khúc gỗ chuyển động đều nên $\overrightarrow{F} + \overrightarrow{P} + \overrightarrow{w} = "
              r"\overrightarrow{0}$." % (_b8_ngan_cach(P), a))
        hoi = random.choice(["luc_n", "phan_luc_n"])
    Fk = P * _sp8.sin(r)
    Wk = P * _sp8.cos(r)
    giai = (r"Đặt $\overrightarrow{OA} = \overrightarrow{P}$ (thẳng đứng, hướng xuống) và dựng $\overrightarrow{AC} = "
            r"\overrightarrow{w}$ thì $\overrightarrow{P} + \overrightarrow{w} = \overrightarrow{OC}$ (quy tắc ba điểm), "
            r"$\overrightarrow{OC}$ nằm dọc mặt dốc hướng xuống. Tam giác $OAC$ vuông tại $C$ có $OA = %s$, "
            r"$\widehat{OAC} = %d^\circ$ (góc có cạnh tương ứng vuông góc với góc nghiêng của dốc), nên "
            r"$OC = OA\sin %d^\circ$, $AC = OA\cos %d^\circ$.\\ "
            r"Từ $\overrightarrow{F} + \overrightarrow{P} + \overrightarrow{w} = \overrightarrow{0}$ suy ra "
            r"$\overrightarrow{F} = -\overrightarrow{OC}$, do đó $\left|\overrightarrow{F}\right| = %s\sin %d^\circ "
            r"\approx %s$ (N) và $\left|\overrightarrow{w}\right| = %s\cos %d^\circ \approx %s$ (N)."
            % (_b8_ngan_cach(P), a, a, a, _b8_ngan_cach(P), a, _b8_tron(Fk, 1), _b8_ngan_cach(P), a, _b8_tron(Wk, 1)))
    if hoi == "nguoi":
        n = int(_sp8.ceiling(Fk / nguoi))
        cau_hoi = (r"Nếu lực kéo của mỗi người bằng $%d$ N thì cần tối thiểu bao nhiêu người để kéo được %s lên dốc"
                   % (nguoi, vat))
        giai += (r"\\ Cần $k$ người với $%d k \ge %s$, tức $k \ge %s$. Vậy cần tối thiểu $%d$ người."
                 % (nguoi, _b8_tron(Fk, 1), _b8_tron(Fk / nguoi, 2), n))
        dap = str(n)
        ung = [_ml(6, int(_sp8.ceiling(Wk / nguoi))), n - 1, _ml(8, int(_sp8.ceiling(P / nguoi))), _ml(6, int(_sp8.ceiling(P * _sp8.tan(r) / nguoi))),
               n + 1, int(_sp8.ceiling(Fk / nguoi / 2))]
        nhieu = [str(x) for x in ung]
        ma_t = {t: m for t, m in reversed(list(zip(nhieu, (13, 15, 14, 14, None, 16))))}      # 02/12/2026, co Lan duyet lai
        don_vi, lam = "người", ""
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
            cau_hoi = r"Tính độ lớn tối thiểu của lực kéo $\overrightarrow{F}$"
        else:
            cau_hoi = r"Tính độ lớn phản lực $\overrightarrow{w}$ của mặt dốc"
        if kn:
            giai += r"\\ Đổi ra kilôniutơn: $%s$ kN." % dap
        lam = r"làm tròn kết quả đến %s" % _B8_MUC[so_le]
    hinh = _b8_hinh_doc(a)
    nhieu = [x for x in dict.fromkeys(nhieu) if x != dap and float(x.replace(",", ".")) > 0]
    if mc:
        fm = lambda t: r"$%s$ %s" % (t, don_vi)
        return (mo + " " + cau_hoi + ((r" (%s)" % lam) if lam else "") + ("?" if hoi == "nguoi" else "."), fm(dap),
                [_lk(ma_t.get(t), fm(t)) for t in nhieu[:3]],
                giai, hinh)
    if don_vi == "người":
        de = mo + " " + cau_hoi + "?"
    else:
        de = mo + " " + cau_hoi + r" (đơn vị: %s; %s)." % (don_vi, lam)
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

_DBP_MO_VAO = (r"Trong chiến dịch Điện Biên Phủ (1954), bộ đội ta kéo pháo bằng tay vào trận địa qua núi cao, vực sâu; có "
               r"những đoạn đường dốc $40^\circ$ đến $50^\circ$, ban đầu mỗi khẩu pháo được giao $30$ người kéo.")
_DBP_MO_RA = (r"Trong chiến dịch Điện Biên Phủ (1954), khi chuyển sang phương châm ``đánh chắc, tiến chắc'', bộ đội ta lại "
              r"kéo pháo ra khỏi trận địa, có đoạn phải ghìm pháo lao xuống dốc $50^\circ$ đến $60^\circ$; đêm "
              r"$1/2/1954$, khi kéo pháo xuống dốc Chuối, dây tời bị đứt, Khẩu đội trưởng Tô Vĩnh Diện đã hy sinh để "
              r"cứu pháo.")
_DBP_BA_LUC = (r"Coi khẩu pháo chịu ba lực: trọng lực $\overrightarrow{P}$, phản lực $\overrightarrow{w}$ của mặt dốc (vuông "
               r"góc với mặt dốc) và lực $\overrightarrow{F}$ của dây")


def _dbp_khoi_luong():
    """Khối lượng (kg) và trọng lượng (N, g = 9,8, làm tròn) của khẩu pháo."""
    m = random.randint(200, 250) * 10
    return m, int(_Dec8(str(m * 9.8)).quantize(_Dec8(1), rounding=_HU8))


def _dbp_so(n):
    return _b8_ngan_cach(n)


def _dbp_giai_tam_giac(P, a, Fk_tex):
    """Lời giải chung: dây song song mặt dốc -> |F| = |P| sin a (tam giác lực vuông)."""
    return (r"Đặt $\overrightarrow{OA} = \overrightarrow{P}$ (thẳng đứng, hướng xuống), dựng $\overrightarrow{AC} = "
            r"\overrightarrow{w}$ thì $\overrightarrow{P} + \overrightarrow{w} = \overrightarrow{OC}$ nằm dọc mặt dốc. Từ "
            r"$\overrightarrow{F} + \overrightarrow{P} + \overrightarrow{w} = \overrightarrow{0}$ suy ra $\overrightarrow{F} "
            r"= -\overrightarrow{OC}$. Tam giác $OAC$ vuông tại $C$, $\widehat{OAC} = %d^\circ$ (góc có cạnh tương ứng "
            r"vuông góc với góc nghiêng của dốc), nên $\left|\overrightarrow{F}\right| = OC = %s\sin %d^\circ \approx %s$ "
            r"(N)." % (a, _dbp_so(P), a, Fk_tex))


def _dbp_02(mc):
    """Kéo pháo vào, dây song song mặt dốc: phải bổ sung tối thiểu bao nhiêu người so với 30 người ban đầu."""
    a = random.choice([30, 35, 40, 45, 50])
    m, P = _dbp_khoi_luong()
    f = random.choice([80, 100, 120])
    r = _sp8.pi * a / 180
    Fk = P * _sp8.sin(r)
    n = int(_sp8.ceiling(Fk / f))
    them = n - 30
    de = (_DBP_MO_VAO + " " + r"Xét một khẩu lựu pháo 105 ly có khối lượng $%s$ kg (trọng lượng $%s$ N) được kéo đều lên "
          r"một đoạn dốc nghiêng $%d^\circ$ so với phương nằm ngang (xem hình). " % (_dbp_so(m), _dbp_so(P), a)
          + _DBP_BA_LUC + r" kéo (song song với mặt dốc, hướng lên đỉnh dốc) với $\overrightarrow{F} + \overrightarrow{P} + "
          r"\overrightarrow{w} = \overrightarrow{0}$. Giả sử mỗi người kéo được một lực $%d$ N. Hỏi so với $30$ người ban "
          r"đầu, phải bổ sung tối thiểu bao nhiêu người để kéo được khẩu pháo" % f)
    giai = (_dbp_giai_tam_giac(P, a, _b8_tron(Fk, 1)) +
            r"\\ Cần $k$ người với $%d k \ge %s$, tức $k \ge %s$, nên cần tối thiểu $%d$ người. Vậy phải bổ sung tối thiểu "
            r"$%d - 30 = %d$ người." % (f, _b8_tron(Fk, 1), _b8_tron(Fk / f, 2), n, n, them))
    ung = [_ml(6, int(_sp8.ceiling(P * _sp8.cos(r) / f)) - 30), _ml(7, n), them - 1, _ml(8, int(_sp8.ceiling(P / f)) - 30),
           _ml(6, int(_sp8.ceiling(P * _sp8.tan(r) / f)) - 30), them + 1]
    ma_ = (13, 17, 15, 14, 14, 15)       # 02/12/2026: 17 = quen tru so nguoi ban dau (40)
    return de + "?", str(them), [_lk(m, str(x)) for x, m in zip(ung, ma_) if x > 0], giai, _b8_hinh_doc(a), "người"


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
    de = (_DBP_MO_VAO + " " + r"Xét một khẩu lựu pháo 105 ly có trọng lượng $%s$ N được kéo đều lên một đoạn dốc nghiêng "
          r"$%d^\circ$ so với phương nằm ngang; giả sử dây kéo vắt lên cao nên hợp với mặt dốc một góc $%d^\circ$ (xem "
          r"hình). " % (_dbp_so(P), a, b)
          + _DBP_BA_LUC + r" kéo, với $\overrightarrow{F} + \overrightarrow{P} + \overrightarrow{w} = \overrightarrow{0}$. "
          r"Giả sử mỗi người kéo được một lực $%d$ N theo phương của dây. Cần tối thiểu bao nhiêu người để kéo được khẩu "
          r"pháo" % f)
    giai = (r"Đặt $\overrightarrow{OA} = \overrightarrow{P}$, $\overrightarrow{AC} = \overrightarrow{w}$, $\overrightarrow{CO} "
            r"= \overrightarrow{F}$ (ba lực có tổng bằng $\overrightarrow{0}$ nên tạo thành tam giác $OAC$). "
            r"$\widehat{OAC} = %d^\circ$ (góc giữa phương thẳng đứng và phương vuông góc với mặt dốc); $\overrightarrow{w}$ "
            r"vuông góc với mặt dốc, dây hợp với mặt dốc góc $%d^\circ$ nên $\widehat{ACO} = 90^\circ + %d^\circ = %d^\circ$.\\ "
            r"Theo định lí sin: $\dfrac{OC}{\sin\widehat{OAC}} = \dfrac{OA}{\sin\widehat{ACO}}$, do đó "
            r"$\left|\overrightarrow{F}\right| = \dfrac{%s\sin %d^\circ}{\sin %d^\circ} = \dfrac{%s\sin %d^\circ}{\cos %d^\circ} "
            r"\approx %s$ (N) (vì $\sin %d^\circ = \sin %d^\circ = \cos %d^\circ$, hai góc bù nhau).\\ "
            r"Cần $k$ người với $%d k \ge %s$, tức $k \ge %s$. Vậy cần tối thiểu $%d$ người."
            % (a, b, b, 90 + b, _dbp_so(P), a, 90 + b, _dbp_so(P), a, b, _b8_tron(Fk, 1), 90 + b, 90 - b, b, f,
               _b8_tron(Fk, 1), _b8_tron(Fk / f, 2), n))
    sai = [_ml(9, P * _sp8.sin(r)), _ml(6, P * _sp8.sin(r) * _sp8.cos(rb)), P * _sp8.sin(r + rb), _ml(6, P * _sp8.cos(r) / _sp8.cos(rb))]
    ung = [int(_sp8.ceiling(x / f)) for x in sai] + [n + 1, n - 1]
    ma_ = (None, None, None, 13, None, 15)
    return de + "?", str(n), [_lk(m, str(x)) for x, m in zip(ung, ma_) if x > 0], giai, _b8_hinh_doc(a, b), "người"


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
    mo = (_DBP_MO_RA + " " + r"Xét một khẩu pháo có trọng lượng $%s$ N được hạ xuống đều trên một đoạn dốc nghiêng $%d^\circ$ "
          r"so với phương nằm ngang (xem hình). " % (_dbp_so(P), a)
          + _DBP_BA_LUC + r" ghìm (gồm các sợi dây song song với mặt dốc, hướng lên đỉnh dốc, chia đều lực), với "
          r"$\overrightarrow{F} + \overrightarrow{P} + \overrightarrow{w} = \overrightarrow{0}$.")
    giai = _dbp_giai_tam_giac(P, a, _b8_tron(Fk, 1))
    hinh = _b8_hinh_doc(a)
    if hoi == "so_day":
        de = mo + (r" Giả sử mỗi sợi dây chịu được lực căng tối đa $%s$ N. Cần tối thiểu bao nhiêu sợi dây để ghìm được "
                   r"khẩu pháo?" % _dbp_so(T0))
        giai += (r"\\ Với $k$ sợi dây, mỗi sợi chịu $\dfrac{%s}{k}$ (N). Cần $\dfrac{%s}{k} \le %s$, tức $k \ge %s$. Vậy cần "
                 r"tối thiểu $%d$ sợi dây." % (_b8_tron(Fk, 1), _b8_tron(Fk, 1), _dbp_so(T0), _b8_tron(Fk / T0, 2), k_min))
        ung = [_ml(6, int(_sp8.ceiling(P * _sp8.cos(r) / T0))), k_min + 1, k_min - 1, _ml(8, int(_sp8.ceiling(P / T0))),
               _ml(6, int(_sp8.ceiling(P * _sp8.tan(r) / T0)))]
        ma_ = (13, None, 15, 14, 14)
        return de, str(k_min), [_lk(m, str(x)) for x, m in zip(ung, ma_) if x > 0], giai, hinh, "sợi dây"
    k = k_min + random.choice([1, 2])
    T = Fk / (k - 1)
    de = mo + (r" Giả sử khẩu pháo được ghìm bằng $%d$ sợi dây thì một sợi bị đứt. Để giữ khẩu pháo không lao xuống, mỗi "
               r"sợi dây còn lại phải chịu lực căng bao nhiêu niutơn (làm tròn kết quả đến hàng đơn vị)?" % k)
    dap = _b8_tron(T, 0)
    giai += (r"\\ Khi một sợi đứt, $%d$ sợi còn lại chia đều lực $\left|\overrightarrow{F}\right|$, mỗi sợi chịu "
             r"$\dfrac{%s}{%d} \approx %s$ (N)." % (k - 1, _b8_tron(Fk, 1), k - 1, dap))
    ung = [_b8_tron(Fk / k, 0), _ml(6, _b8_tron(P * _sp8.cos(r) / (k - 1), 0)), _ml(8, _b8_tron(P / (k - 1), 0)), _b8_tron(Fk / (k - 2), 0)
           if k > 2 else _b8_tron(Fk, 0)]
    ung = [_lk(m, t) for t, m in zip(ung, (None, 13, 14, None))]
    return de, dap, ung, giai, hinh, "N"


_DBP_BIEN = {"02": _dbp_02, "03": _dbp_03, "04": _dbp_04}


def _dbp_mc(bien, socau, dang):
    cau = ""
    for _ in range(socau):
        de, dap, nhieu, giai, hinh, dv = _DBP_BIEN[bien](True)
        fm = (lambda t: r"$%s^\circ$" % t) if dv == "độ" else (lambda t: r"$%s$ %s" % (t, dv))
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

_DBP_MO_DAY = (r"Trong chiến dịch Điện Biên Phủ (1954), để kéo những khẩu pháo nặng hàng tấn, bộ đội ta dùng từ $80$ đến "
               r"$100$ người đứng thành $4$ hàng dây phía trước, kết hợp với tời quay tay kéo nhích từng đoạn.")
_DBP_MO_CUA = (r"Trong chiến dịch Điện Biên Phủ (1954), sau những ngày đầu kéo pháo, bộ đội ta mở rộng thêm cua cho đoạn "
               r"đường kéo, hạ bớt độ dốc.")
_DBP_MO_BAY_TOI = (r"Trong chiến dịch Điện Biên Phủ (1954), khi kéo pháo ra, ở Dốc Bảy Tời (dài tới $7$ tời, mỗi tời dài "
                   r"$50$ m) bộ đội ta lại từ từ nhả dây dòng pháo xuống.")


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
    de = (_DBP_MO_DAY + " " + r"Xét một khẩu lựu pháo 105 ly có trọng lượng $%s$ N được kéo đều lên một đoạn dốc nghiêng "
          r"$%d^\circ$ so với phương nằm ngang. " % (_dbp_so(P), a) + _DBP_BA_LUC +
          r" kéo (hướng lên đỉnh dốc theo phương dốc), với $\overrightarrow{F} + \overrightarrow{P} + \overrightarrow{w} = "
          r"\overrightarrow{0}$. Giả sử đoạn đường hẹp nên bộ đội chia thành hai nhóm có số người bằng nhau, kéo bằng hai "
          r"dây $\overrightarrow{F_1}$, $\overrightarrow{F_2}$ cùng nằm trên mặt dốc, đối xứng nhau qua phương dốc và hợp "
          r"với nhau một góc $%d^\circ$ (xem hình), $\overrightarrow{F} = \overrightarrow{F_1} + \overrightarrow{F_2}$; mỗi "
          r"người kéo được một lực $%d$ N theo phương dây. Cần tối thiểu tổng cộng bao nhiêu người ở hai nhóm" % (t, f))
    giai = (_dbp_giai_tam_giac(P, a, _b8_tron(Fk, 1)) +
            r"\\ Mỗi nhóm $k$ người thì $\left|\overrightarrow{F_1}\right| = \left|\overrightarrow{F_2}\right| = %dk$. Dựng "
            r"hình bình hành (hình thoi) có hai cạnh là $\overrightarrow{F_1}$, $\overrightarrow{F_2}$, góc kề còn lại bằng "
            r"$180^\circ - %d^\circ$; theo định lí côsin: $\left|\overrightarrow{F}\right|^2 = (%dk)^2 + (%dk)^2 - "
            r"2(%dk)^2\cos\left(180^\circ - %d^\circ\right) = 2(%dk)^2\left(1 + \cos %d^\circ\right)$, nên "
            r"$\left|\overrightarrow{F}\right| = %dk\sqrt{2 + 2\cos %d^\circ} \approx %s k$.\\ "
            r"Cần $%s k \ge %s$, tức $k \ge %s$, nên mỗi nhóm tối thiểu $%d$ người. Vậy cần tối thiểu tổng cộng $%d$ người."
            % (f, t, f, f, f, t, f, t, f, t, _b8_tron(f * he, 2), _b8_tron(f * he, 2), _b8_tron(Fk, 1),
               _b8_tron(Fk / (f * he), 2), k, tong))
    sai = [_ml(9, 2 * int(_sp8.ceiling(Fk / (2 * f)))), k, 2 * int(_sp8.ceiling(Fk / (f * _sp8.sqrt(2 - 2 * _sp8.cos(rt))))),
           _ml(8, 2 * int(_sp8.ceiling(P / (f * he)))), tong + 2, 2 * int(_sp8.ceiling(Fk / (f * he * _sp8.cos(rt / 2))))]
    ma_ = (7, None, 10, 14, None, None)
    return (de + "?", str(tong), [_lk(m, str(x)) for x, m in zip(sai, ma_) if x > 0], giai,
            _b8_hinh_hai_luc(1, 1, t, 90 - t / 2), "người")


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
        de = (_DBP_MO_CUA + " " + r"Xét một khẩu lựu pháo 105 ly có trọng lượng $%s$ N được kéo đều lên dốc. " % _dbp_so(P)
              + _DBP_BA_LUC + r" kéo (song song với mặt dốc, hướng lên đỉnh dốc), với $\overrightarrow{F} + "
              r"\overrightarrow{P} + \overrightarrow{w} = \overrightarrow{0}$; mỗi người kéo được một lực $%d$ N. Giả sử "
              r"đoạn đường cũ dốc $%d^\circ$, đoạn đường mới dốc $%d^\circ$ so với phương nằm ngang. Đi đường mới thì số "
              r"người tối thiểu cần để kéo khẩu pháo ít hơn đường cũ bao nhiêu người" % (f, a1, a2))
        giai = (r"Như bài kéo pháo lên dốc nghiêng $\alpha$: tam giác lực vuông cho $\left|\overrightarrow{F}\right| = %s\sin"
                r"\alpha$ (N), nên số người tối thiểu là số nguyên nhỏ nhất không nhỏ hơn $\dfrac{%s\sin\alpha}{%d}$.\\ "
                r"Đường cũ: $\dfrac{%s\sin %d^\circ}{%d} \approx %s$, cần $%d$ người. Đường mới: $\dfrac{%s\sin %d^\circ}{%d} "
                r"\approx %s$, cần $%d$ người. Vậy ít hơn $%d - %d = %d$ người."
                % (_dbp_so(P), _dbp_so(P), f, _dbp_so(P), a1, f, _b8_tron(P * _sp8.sin(_sp8.pi * a1 / 180) / f, 2),
                   n1, _dbp_so(P), a2, f, _b8_tron(P * _sp8.sin(_sp8.pi * a2 / 180) / f, 2), n2, n1, n2, n1 - n2))
        sai = [_ml(7, n2), _ml(7, n1), _ml(6, int(_sp8.ceiling(P * (_sp8.cos(_sp8.pi * a2 / 180) - _sp8.cos(_sp8.pi * a1 / 180)) / f))),
               n1 - n2 + 1, n1 - n2 - 1, int(_sp8.ceiling(P * _sp8.sin(_sp8.pi * (a1 - a2) / 180) / f))]
        ma_ = (None, None, 13, None, None, None)
        return de + "?", str(n1 - n2), [_lk(m, str(x)) for x, m in zip(sai, ma_) if x > 0], giai, 0, "người"
    while True:
        k = random.choice([100, 110, 120, 130, 140, 150, 160])
        s = _sp8.Rational(k * f, P)
        if _sp8.Rational(1, 3) < s < _sp8.Rational(4, 5):
            break
    g = math.degrees(math.asin(float(s)))
    gmax = int(math.floor(g + 1e-12))
    de = (_DBP_MO_CUA + " " + r"Xét một khẩu lựu pháo 105 ly có trọng lượng $%s$ N được kéo đều lên một đoạn dốc nghiêng "
          r"$\alpha$ so với phương nằm ngang. " % _dbp_so(P) + _DBP_BA_LUC +
          r" kéo (song song với mặt dốc, hướng lên đỉnh dốc), với $\overrightarrow{F} + \overrightarrow{P} + "
          r"\overrightarrow{w} = \overrightarrow{0}$. Giả sử một khẩu đội chỉ có $%d$ người, mỗi người kéo được một lực "
          r"$%d$ N. Góc dốc $\alpha$ lớn nhất (số nguyên độ) của đoạn đường mà khẩu đội kéo được khẩu pháo là bao nhiêu độ"
          % (k, f))
    giai = (r"Tam giác lực vuông cho $\left|\overrightarrow{F}\right| = %s\sin\alpha$ (N). Kéo được khi $%d\cdot %d \ge "
            r"%s\sin\alpha$, tức $\sin\alpha \le \dfrac{%s}{%s} \approx %s$. Dùng máy tính cầm tay: $\alpha \le %s^\circ$. "
            r"Vậy góc dốc lớn nhất (số nguyên độ) là $%d^\circ$."
            % (_dbp_so(P), k, f, _dbp_so(P), _dbp_so(k * f), _dbp_so(P), _b8_tron(s, 4), _b8_tron(g, 2), gmax))
    c = math.degrees(math.acos(float(s)))
    sai = [int(math.floor(c)), gmax + 1, int(round(math.degrees(math.atan(float(s))))), gmax - 1]
    ma_ = (13, None, None, None)
    return de + "?", str(gmax), [_lk(m, str(x)) for x, m in zip(sai, ma_) if 0 < x < 90], giai, 0, "độ"


def _dbp_cong(mc):
    """Công khi hạ pháo (B11): độ dời dọc dốc xuống; góc (P, d) = 90 - a -> A_P = P.d.sin a > 0; góc (F, d) = 180 ->
    A_F = -|F|.d < 0 (đơn vị MJ, làm tròn hàng phần mười)."""
    a = random.choice([30, 35, 40, 45, 50, 55, 60])
    m, P = _dbp_khoi_luong()
    d = 350
    r = _sp8.pi * a / 180
    hoi = random.choice(["trong_luc", "luc_ghim"])
    AP = P * d * _sp8.sin(r) / 10 ** 6
    de = (_DBP_MO_BAY_TOI + " " + r"Giả sử một khẩu pháo có trọng lượng $%s$ N được hạ xuống đều hết đoạn dốc dài $%d$ m, "
          r"nghiêng $%d^\circ$ so với phương nằm ngang (xem hình). " % (_dbp_so(P), d, a) + _DBP_BA_LUC +
          r" ghìm (song song với mặt dốc, hướng lên đỉnh dốc), với $\overrightarrow{F} + \overrightarrow{P} + "
          r"\overrightarrow{w} = \overrightarrow{0}$; vectơ độ dời $\overrightarrow{d}$ hướng xuống chân dốc, "
          r"$\left|\overrightarrow{d}\right| = %d$ m. " % d)
    goc_P = (r"Góc giữa $\overrightarrow{P}$ (thẳng đứng, hướng xuống) và $\overrightarrow{d}$ (dọc dốc, hướng xuống) bằng "
             r"$90^\circ - %d^\circ = %d^\circ$." % (a, 90 - a))
    if hoi == "trong_luc":
        de += r"Tính công $A = \overrightarrow{P}\cdot\overrightarrow{d}$ của trọng lực (đơn vị: MJ, $1$ MJ $= 10^6$ J; " \
              r"làm tròn kết quả đến hàng phần mười)."
        dap = _b8_tron(AP, 1)
        giai = (goc_P + r" Do đó $A = \left|\overrightarrow{P}\right|\cdot\left|\overrightarrow{d}\right|\cdot\cos %d^\circ "
                r"= %s\cdot %d\cdot\cos %d^\circ \approx %s$ (J) $\approx %s$ MJ."
                % (90 - a, _dbp_so(P), d, 90 - a, _b8_tron(AP * 10 ** 6, 0), dap))
        sai = [_ml(6, _b8_tron(P * d * _sp8.cos(r) / 10 ** 6, 1)), _ml(80, _b8_tron(-AP, 1)), _ml(6, _b8_tron(_sp8.sympify(P) * d / 10 ** 6, 1)),
               _b8_tron(AP / 2, 1), _ml(6, _b8_tron(P * d * _sp8.tan(r) / 10 ** 6, 1))]
    else:
        de += r"Tính công $A = \overrightarrow{F}\cdot\overrightarrow{d}$ của lực ghìm (đơn vị: MJ, $1$ MJ $= 10^6$ J; " \
              r"làm tròn kết quả đến hàng phần mười)."
        dap = _b8_tron(-AP, 1)
        giai = (_dbp_giai_tam_giac(P, a, _b8_tron(P * _sp8.sin(r), 1)) +
                r"\\ $\overrightarrow{F}$ hướng lên đỉnh dốc, $\overrightarrow{d}$ hướng xuống chân dốc nên góc giữa chúng "
                r"bằng $180^\circ$. Do đó $A = \left|\overrightarrow{F}\right|\cdot\left|\overrightarrow{d}\right|\cdot\cos "
                r"180^\circ = -%s\sin %d^\circ\cdot %d \approx %s$ (J) $\approx %s$ MJ."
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
        de = (r"Trong chiến dịch Điện Biên Phủ (1954), bộ đội ta kéo pháo bằng tay vượt những con dốc dài như Dốc Bảy Tời "
              r"(dài tới $7$ tời, mỗi tời dài $50$ m). Xét một khẩu lựu pháo 105 ly có trọng lượng $%s$ N được kéo đều lên "
              r"một đoạn dốc dài $%d$ m, nghiêng $%d^\circ$ so với phương nằm ngang (giả sử). " % (_dbp_so(P), d, a)
              + _DBP_BA_LUC + r" kéo, với $\overrightarrow{F} + \overrightarrow{P} + \overrightarrow{w} = "
              r"\overrightarrow{0}$.")
        hoi_a = (r"Giả sử dây kéo song song với mặt dốc và mỗi người kéo được một lực $%d$ N. Cần tối thiểu bao nhiêu người "
                 r"để kéo được khẩu pháo?" % f)
        giai_a = (_dbp_giai_tam_giac(P, a, _b8_tron(Fk, 1)) +
                  r"\\ Cần $k$ người với $%d k \ge %s$, tức $k \ge %s$. Vậy cần tối thiểu $%d$ người."
                  % (f, _b8_tron(Fk, 1), _b8_tron(Fk / f, 2), n))
        hoi_b = (r"Giả sử dây kéo vắt lên cao, hợp với mặt dốc một góc $%d^\circ$. Tính công của lực kéo "
                 r"$\overrightarrow{F}$ khi kéo khẩu pháo hết đoạn dốc trên (đơn vị: kJ, làm tròn kết quả đến hàng đơn vị)."
                 % b)
        giai_b = (r"Ba lực tạo thành tam giác $OAC$ ($\overrightarrow{OA} = \overrightarrow{P}$, $\overrightarrow{AC} = "
                  r"\overrightarrow{w}$, $\overrightarrow{CO} = \overrightarrow{F}$) có $\widehat{OAC} = %d^\circ$, "
                  r"$\widehat{ACO} = 90^\circ + %d^\circ$. Theo định lí sin, $\left|\overrightarrow{F}\right| = "
                  r"\dfrac{%s\sin %d^\circ}{\sin\left(90^\circ + %d^\circ\right)} = \dfrac{%s\sin %d^\circ}{\cos %d^\circ} "
                  r"\approx %s$ (N) (hai góc bù nhau: $\sin\left(90^\circ + %d^\circ\right) = \sin\left(90^\circ - %d^\circ\right) "
                  r"= \cos %d^\circ$).\\ "
                  r"Vectơ độ dời $\overrightarrow{d}$ dọc mặt dốc, $\left|\overrightarrow{d}\right| = %d$ m, góc giữa "
                  r"$\overrightarrow{F}$ và $\overrightarrow{d}$ bằng $%d^\circ$, nên công $A = \overrightarrow{F}\cdot"
                  r"\overrightarrow{d} = \left|\overrightarrow{F}\right|\cdot %d\cdot\cos %d^\circ = %s\sin %d^\circ\cdot %d "
                  r"\approx %s$ (J) $\approx %s$ kJ.\\ "
                  r"(Nhận xét: công không phụ thuộc góc $%d^\circ$ của dây.)"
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
        return "bằng nhau"
    if _c4_ch(a, b):
        return "cùng hướng"
    if _c4_cp(a, b):
        return "ngược hướng"
    return "không cùng phương"


def L10_C4_B7_TH039_SA_B_01(socau, dang=2):
    r"""Trả lời ngắn - cùng Dang với TH039_MC_B: bốn lực $\overrightarrow{F_1}, \ldots, \overrightarrow{F_4}$ trên lưới ô
    vuông; đếm số cặp lực cùng hướng / ngược hướng / bằng nhau / cùng phương. Python xét bằng toạ độ.

    CLAUDE THEM 17/10/2026 - co Lan duyet; co Lan duyet lai."""
    import itertools
    cau = ""
    so = 0
    while so < socau:
        hoi = random.choice(["cùng hướng", "ngược hướng", "bằng nhau", "cùng phương"])
        goc = random.sample([(1, 0), (0, 1), (1, 1), (1, -1)], 2)
        V = []
        for _ in range(4):
            g = random.choice(goc + [random.choice(list(_C4_HUONG))])
            s = random.choice([1, -1])
            k = random.randint(1, 3)
            V.append((s * g[0] * k, s * g[1] * k))
        cap = list(itertools.combinations(range(4), 2))
        qh = {c: _c4_qh_luc(V[c[0]], V[c[1]]) for c in cap}
        if hoi == "cùng hướng":
            dem = [c for c in cap if qh[c] in ("cùng hướng", "bằng nhau")]
        elif hoi == "cùng phương":
            dem = [c for c in cap if qh[c] != "không cùng phương"]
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
        tx = lambda c: r"$%s$ và $%s$" % (ten[c[0]], ten[c[1]])
        cau_hoi = {"cùng hướng": r"Có bao nhiêu cặp lực (không kể thứ tự) \textbf{cùng hướng}?",
                   "ngược hướng": r"Có bao nhiêu cặp lực (không kể thứ tự) \textbf{ngược hướng}?",
                   "bằng nhau": r"Có bao nhiêu cặp lực (không kể thứ tự) \textbf{bằng nhau}?",
                   "cùng phương": r"Có bao nhiêu cặp lực (không kể thứ tự) \textbf{cùng phương}?"}[hoi]
        ket = {"cùng hướng": r"\\ Vậy có $%d$ cặp lực cùng hướng (kể cả cặp bằng nhau).",
               "ngược hướng": r"\\ Vậy có $%d$ cặp lực ngược hướng.",
               "bằng nhau": r"\\ Vậy có $%d$ cặp lực bằng nhau.",
               "cùng phương": r"\\ Vậy có $%d$ cặp lực cùng phương (cùng hướng hoặc ngược hướng)."}[hoi]
        debai = (r"Các lực $%s$ tác dụng lên các vật được biểu diễn bằng các vectơ trên lưới ô vuông như hình vẽ. "
                 % "$, $".join(ten)) + cau_hoi
        giai = (r"Đọc hướng và độ dài các vectơ trên lưới, xét đủ $6$ cặp:\\ "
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
        vat, vat_ngan = random.choice([("một chiếc thuyền", "chiếc thuyền"), ("một cơn bão", "cơn bão"),
                                       ("một chiếc ô tô", "chiếc ô tô"), ("một đàn chim", "đàn chim"),
                                       ("một chiếc máy bay", "chiếc máy bay")])
        if cheo:
            gt = 10 * k * math.sqrt(2)
            dap = str(int(_Dec8(str(gt)).quantize(_Dec8(1), rounding=_HU8)))
            ly = (r"Vectơ chỉ hướng %s là $%s$, là đường chéo của hình vuông cạnh $%d$ ô nên dài $%d\sqrt{2}$ cạnh ô. "
                  r"Tốc độ là $%d\sqrt{2}\cdot 10 = %d\sqrt{2} \approx %s$ (km/h)." % (_C4_HUONG[huong], vi, k, k, k, 10 * k, dap))
            lam = r" (làm tròn kết quả đến hàng đơn vị)"
        else:
            dap = str(10 * k)
            ly = r"Vectơ chỉ hướng %s là $%s$, dài $%d$ cạnh ô nên tốc độ là $%d\cdot 10 = %s$ (km/h)." % (
                _C4_HUONG[huong], vi, k, k, dap)
            lam = ""
        debai = (r"Trên lưới ô vuông (xem hình, phía trên là hướng bắc, bên phải là hướng đông), mỗi cạnh ô vuông ứng với "
                 r"$10$ km/h. Một trong các vectơ trên hình biểu diễn vận tốc của %s đang di chuyển theo hướng %s. Tốc độ "
                 r"của %s là bao nhiêu kilômét trên giờ%s?" % (vat, _C4_HUONG[huong], vat_ngan, lam))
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
        de = (mo + r" Cho các khẳng định sau: \\ " + r"\\ ".join(r"%d) %s;" % (k + 1, x[0]) for k, x in enumerate(chon))
              + r"\\ Có bao nhiêu khẳng định đúng?")
        ly = r"\\ ".join(r"Khẳng định %d %s vì %s." % (k + 1, "đúng" if x[1] else "sai", x[2]) for k, x in enumerate(chon))
        ly += r"\\ Vậy có $%d$ khẳng định đúng." % so_dung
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


def _b9_giai_mc(d, sai, nhan=("là khẳng định đúng", "là khẳng định sai")):
    return (r"%s %s vì %s." % (d[0], nhan[0], d[1]) + r"\\ " +
            r"\\ ".join(r"%s %s vì %s." % (x[0], nhan[1], x[1]) for x in sai))


_B9_HOI_KD = (r"Trong các khẳng định sau, có bao nhiêu khẳng định \textbf{đúng}?",
              r"Trong các khẳng định sau, có bao nhiêu khẳng định \textbf{sai}?",
              "là khẳng định đúng", "là khẳng định sai", "khẳng định đúng", "khẳng định sai")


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
    giai = giai_mo + r"\\ ".join(r"%d. %s %s vì %s." % (i + 1, x[0], hoi[2] if d else hoi[3], x[1])
                                for i, (x, d) in enumerate(ds))
    giai += r"\\ Vậy có $%d$ %s." % (dap, hoi[4] if hoi_dung else hoi[5])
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
        (r"Vectơ $%d%s$ cùng hướng với vectơ $%s$" % (p, a, a), r"$%d > 0$" % p, "duong"),
        (r"Vectơ $-%d%s$ ngược hướng với vectơ $%s$" % (q, a, a), r"$-%d < 0$" % q, "am"),
        (r"$\left|-%d%s\right| = %d\left|%s\right|$" % (r, a, r, a),
         r"$\left|k%s\right| = \left|k\right|\cdot\left|%s\right|$ và $\left|-%d\right| = %d$" % (a, a, r, r), "do_dai"),
        (r"$\left|\dfrac{1}{%d}%s\right| = \dfrac{1}{%d}\left|%s\right|$" % (s, a, s, a),
         r"$\left|k%s\right| = \left|k\right|\cdot\left|%s\right|$ với $k = \dfrac{1}{%d}$" % (a, a, s), "phan"),
        (r"$0%s = %s$" % (a, o), r"tích của số $0$ với mọi vectơ là vectơ-không", "khong"),
        (r"Hai vectơ $%s$ và $-%d%s$ cùng phương" % (a, q, a),
         r"hai vectơ này ngược hướng, mà hai vectơ ngược hướng thì cùng phương", "phuong"),
        (r"$\left(-1\right)%s$ là vectơ đối của vectơ $%s$" % (a, a), r"$\left(-1\right)%s = -%s$" % (a, a), "doi"),
    ]
    sai = [
        (r"Vectơ $-%d%s$ cùng hướng với vectơ $%s$" % (p, a, a), r"$-%d < 0$ nên hai vectơ ngược hướng" % p, "duong"),
        (r"Vectơ $%d%s$ ngược hướng với vectơ $%s$" % (q, a, a), r"$%d > 0$ nên hai vectơ cùng hướng" % q, "am"),
        (r"$\left|-%d%s\right| = -%d\left|%s\right|$" % (r, a, r, a),
         r"độ dài không thể âm; đúng là $\left|-%d%s\right| = %d\left|%s\right|$" % (r, a, r, a), "do_dai"),
        (r"$\left|\dfrac{1}{%d}%s\right| = %d\left|%s\right|$" % (s, a, s, a),
         r"đúng là $\left|\dfrac{1}{%d}%s\right| = \dfrac{1}{%d}\left|%s\right|$" % (s, a, s, a), "phan"),
        (r"Vectơ $%d%s$ có độ dài bằng độ dài vectơ $%s$" % (p, a, a),
         r"$\left|%d%s\right| = %d\left|%s\right|$ và $\left|%s\right| \ne 0$" % (p, a, p, a, a), "bang"),
        (r"Hai vectơ $%s$ và $-%d%s$ không cùng phương" % (a, q, a),
         r"hai vectơ này ngược hướng, mà hai vectơ ngược hướng thì cùng phương", "phuong"),
        (r"$\left(-1\right)%s = %s$" % (a, a), r"$\left(-1\right)%s = -%s$ và $-%s \ne %s$ (vì $%s \ne %s$)"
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
        mo = r"Cho vectơ $%s \ne %s$." % (a, _B9_0)
        giai_mo = (r"Với $k \ne 0$: vectơ $k%s$ cùng hướng với $%s$ nếu $k > 0$, ngược hướng với $%s$ nếu $k < 0$ và "
                   r"$\left|k%s\right| = \left|k\right|\cdot\left|%s\right|$; còn $0%s = %s$.\\ "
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
         lambda k, l, A, B: k * A + k * B, "k(a+b)", "phép nhân số với vectơ phân phối đối với phép cộng vectơ", ""),
        (r"k\left(%s + %s\right)" % (a, b), r"k%s + %s" % (a, b), lambda k, l, A, B: k * (A + B),
         lambda k, l, A, B: k * A + B, "k(a+b)", "", r"đúng là $k\left(%s + %s\right) = k%s + k%s$" % (a, b, a, b)),
        (r"k\left(%s - %s\right)" % (a, b), r"k%s - k%s" % (a, b), lambda k, l, A, B: k * (A - B),
         lambda k, l, A, B: k * A - k * B, "k(a-b)", "phép nhân số với vectơ phân phối đối với phép trừ vectơ", ""),
        (r"k\left(%s - %s\right)" % (a, b), r"k%s + k%s" % (a, b), lambda k, l, A, B: k * (A - B),
         lambda k, l, A, B: k * A + k * B, "k(a-b)", "", r"đúng là $k\left(%s - %s\right) = k%s - k%s$" % (a, b, a, b)),
        (r"\left(k + l\right)%s" % a, r"k%s + l%s" % (a, a), lambda k, l, A, B: (k + l) * A,
         lambda k, l, A, B: k * A + l * A, "(k+l)a", "phép nhân số với vectơ phân phối đối với phép cộng số", ""),
        (r"\left(k + l\right)%s" % a, r"\left(kl\right)%s" % a, lambda k, l, A, B: (k + l) * A,
         lambda k, l, A, B: k * l * A, "(k+l)a", "", r"đúng là $\left(k + l\right)%s = k%s + l%s$" % (a, a, a)),
        (r"\left(k - l\right)%s" % a, r"k%s - l%s" % (a, a), lambda k, l, A, B: (k - l) * A,
         lambda k, l, A, B: k * A - l * A, "(k-l)a", "phép nhân số với vectơ phân phối đối với phép trừ số", ""),
        (r"\left(k - l\right)%s" % a, r"k%s + l%s" % (a, a), lambda k, l, A, B: (k - l) * A,
         lambda k, l, A, B: k * A + l * A, "(k-l)a", "", r"đúng là $\left(k - l\right)%s = k%s - l%s$" % (a, a, a)),
        (r"k\left(l%s\right)" % a, r"\left(kl\right)%s" % a, lambda k, l, A, B: k * (l * A),
         lambda k, l, A, B: k * l * A, "k(la)", "đây là tính chất kết hợp", ""),
        (r"k\left(l%s\right)" % a, r"\left(k + l\right)%s" % a, lambda k, l, A, B: k * (l * A),
         lambda k, l, A, B: (k + l) * A, "k(la)", "", r"đúng là $k\left(l%s\right) = \left(kl\right)%s$" % (a, a)),
        (r"1%s" % a, a, lambda k, l, A, B: A, lambda k, l, A, B: A, "1a", r"$1\overrightarrow{a} = \overrightarrow{a}$ "
         r"với mọi vectơ $\overrightarrow{a}$", ""),
        (r"\left(-1\right)%s" % a, r"-%s" % a, lambda k, l, A, B: -A, lambda k, l, A, B: -A, "(-1)a",
         r"$\left(-1\right)%s$ là vectơ đối của $%s$" % (a, a), ""),
        (r"\left(-1\right)%s" % a, a, lambda k, l, A, B: -A, lambda k, l, A, B: A, "(-1)a", "",
         r"$\left(-1\right)%s = -%s$, khác $%s$ khi $%s \ne %s$" % (a, a, a, a, o)),
        (r"k%s" % o, o, lambda k, l, A, B: 0, lambda k, l, A, B: 0, "k0", r"$k%s = %s$ với mọi số thực $k$" % (o, o), ""),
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
    hoi = (r"Trong các đẳng thức sau, có bao nhiêu đẳng thức \textbf{luôn đúng}?",
           r"Trong các đẳng thức sau, có bao nhiêu đẳng thức \textbf{không phải luôn đúng}?",
           "luôn đúng", "không phải luôn đúng", "đẳng thức luôn đúng", "đẳng thức không phải luôn đúng")
    cau = ""
    for _ in range(socau):
        dung, sai = _b9_nb044_kho()
        mo = r"Cho hai vectơ $%s$, $%s$ và hai số thực $k$, $l$ tuỳ ý." % (_B9_A, _B9_B)
        cau += _b9_dem(mo, dung, sai, dang, hoi)
    return cau


# ---------------------------------------------------------------------
# NB045: điều kiện hai vectơ cùng phương, b = k.a - NGOÀI YCCĐ
# ---------------------------------------------------------------------
def _b9_nb045_kho():
    """Kho khẳng định về $\\vec b = k\\vec a$ ($\\vec a \\ne \\vec 0$): cùng phương, cùng / ngược hướng, độ dài."""
    a, b, o = _B9_A, _B9_B, _B9_0
    p = random.choice([2, 3, 4, 5])
    dl = "theo định nghĩa tích của một số với một vectơ"
    dung = [
        (r"Hai vectơ $%s$ và $%s$ cùng phương" % (a, b),
         r"với $%s \ne %s$, hai vectơ $%s$, $%s$ cùng phương khi và chỉ khi có số $k$ để $%s = k%s$" % (a, o, a, b, b, a),
         "phuong"),
        (r"Nếu $k > 0$ thì $%s$ cùng hướng với $%s$" % (b, a), dl, "duong"),
        (r"Nếu $k < 0$ thì $%s$ ngược hướng với $%s$" % (b, a), dl, "am"),
        (r"$\left|%s\right| = \left|k\right|\cdot\left|%s\right|$" % (b, a), dl, "do_dai"),
        (r"Nếu $k = -1$ thì $%s$ và $%s$ là hai vectơ đối nhau" % (a, b), r"khi đó $%s = -%s$" % (b, a), "doi"),
        (r"Nếu $k = %d$ thì $\left|%s\right| = %d\left|%s\right|$" % (p, b, p, a),
         r"$\left|%s\right| = \left|%d\right|\cdot\left|%s\right|$" % (b, p, a), "gap"),
        (r"Nếu $k = 0$ thì $%s = %s$" % (b, o), r"$0%s = %s$" % (a, o), "khong"),
    ]
    sai = [
        (r"Hai vectơ $%s$ và $%s$ chỉ cùng phương khi $k > 0$" % (a, b),
         r"khi $k < 0$ hai vectơ ngược hướng nhưng vẫn cùng phương", "phuong"),
        (r"Nếu $k > 0$ thì $%s$ ngược hướng với $%s$" % (b, a), r"$k > 0$ thì hai vectơ cùng hướng", "duong"),
        (r"Nếu $k < 0$ thì $%s$ cùng hướng với $%s$" % (b, a), r"$k < 0$ thì hai vectơ ngược hướng", "am"),
        (r"$\left|%s\right| = k\left|%s\right|$" % (b, a),
         r"khi $k < 0$ vế phải âm; đúng là $\left|%s\right| = \left|k\right|\cdot\left|%s\right|$" % (b, a), "do_dai"),
        (r"Nếu $k = -1$ thì $%s = %s$" % (b, a), r"khi đó $%s = -%s$, mà $%s \ne %s$" % (b, a, a, o), "doi"),
        (r"Nếu $k = %d$ thì $\left|%s\right| = %d\left|%s\right|$" % (p, a, p, b),
         r"đúng là $\left|%s\right| = %d\left|%s\right|$" % (b, p, a), "gap"),
        (r"$\left|%s\right| = \left|%s\right|$ với mọi số thực $k$" % (b, a),
         r"$\left|%s\right| = \left|k\right|\cdot\left|%s\right|$, chỉ bằng $\left|%s\right|$ khi $k = 1$ hoặc $k = -1$"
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
        mo = r"Cho vectơ $%s \ne %s$ và vectơ $%s = k%s$ với $k$ là một số thực." % (_B9_A, _B9_0, _B9_B, _B9_A)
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
            tex += r" với mọi điểm $%s$" % M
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
         r"$%s$, $%s$ là hai vectơ đối nhau: $%s$ nằm giữa $%s$, $%s$ và $%s%s = %s%s$" % (IA, IB, I, A, B, I, A, I, B)),
        (v(A, I), v(I, B), True, r"$%s$ nằm giữa $%s$, $%s$ (hai vectơ cùng hướng) và $%s%s = %s%s$" % (I, A, B, A, I, I, B)),
        (v(A, B), _b5_nhan(2, v(A, I)), True, r"$%s$ thuộc tia $%s%s$ và $%s%s = \dfrac{1}{2}%s%s$" % (I, A, B, A, I, A, B)),
        (v(I, B), _b5_nhan(_Fr5(1, 2), v(A, B)), True,
         r"$%s$ thuộc đoạn $%s%s$ và $%s%s = \dfrac{1}{2}%s%s$" % (I, A, B, I, B, A, B)),
        (_b5_cong(v(M, A), v(M, B)), _b5_nhan(2, v(M, I)), True,
         r"lấy $%s$ trùng $%s$ được $%s + %s = %s$, tức là $%s$ là trung điểm; ngược lại, trung điểm thoả đẳng thức "
         r"này với mọi điểm $%s$" % (M, I, IA, IB, _B9_0, I, M)),
        (v(I, A), v(I, B), False, r"$%s = %s$ kéo theo $%s$ trùng $%s$, trái giả thiết" % (IA, IB, A, B)),
        (_b5_cong(v(I, A), v(I, B)), v(A, B), False,
         r"khi $%s$ là trung điểm thì $%s + %s = %s \ne %s$" % (I, IA, IB, _B9_0, AB)),
        (v(A, B), _b5_nhan(2, v(I, A)), False,
         r"đẳng thức này cho $%s = -\dfrac{1}{2}%s$: $%s$ nằm ngoài đoạn $%s%s$" % (AI, AB, I, A, B)),
        (_b5_cong(v(M, A), v(M, B)), v(M, I), False,
         r"khi $%s$ là trung điểm thì $%s + %s = 2%s$" % (I, _vt(M, A), _vt(M, B), MI)),
        (_b5_tru(v(I, A), v(I, B)), _B5_0, False,
         r"$%s - %s = %s \ne %s$ với mọi điểm $%s$" % (IA, IB, _vt(B, A), _B9_0, I)),
    ]
    thu_cong = [(r"$%s%s = %s%s$" % (I, A, I, B), False,
                 r"mọi điểm thuộc đường trung trực của đoạn $%s%s$ đều có $%s%s = %s%s$" % (A, B, I, A, I, B), "do_dai")]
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
        (_b5_cong(v(G, A), v(G, B), v(G, C)), _B5_0, True, "đây là tính chất trọng tâm của tam giác"),
        (_b5_cong(v(M, A), v(M, B), v(M, C)), _b5_nhan(3, v(M, G)), True,
         r"lấy $%s$ trùng $%s$ được $%s + %s + %s = %s$; ngược lại, trọng tâm thoả đẳng thức này với mọi điểm $%s$"
         % (M, G, GA, _vt(G, B), _vt(G, C), _B9_0, M)),
        (v(A, G), _b5_nhan(_Fr5(2, 3), v(A, I)), True,
         r"$%s$ thuộc trung tuyến $%s%s$ và $%s%s = \dfrac{2}{3}%s%s$" % (G, A, I, A, G, A, I)),
        (v(G, A), _b5_nhan(-2, v(G, I)), True,
         r"$%s$ nằm giữa $%s$, $%s$ (hai vectơ ngược hướng) và $%s%s = 2%s%s$, tức là $%s%s = \dfrac{2}{3}%s%s$"
         % (G, A, I, G, A, G, I, A, G, A, I)),
        (v(A, G), _b5_nhan(2, v(G, I)), True,
         r"$%s$ nằm giữa $%s$, $%s$ và $%s%s = 2%s%s$, tức là $%s%s = \dfrac{2}{3}%s%s$" % (G, A, I, A, G, G, I, A, G, A, I)),
        (v(A, I), _b5_nhan(3, v(G, I)), True,
         r"$%s$ thuộc đoạn $%s%s$ và $%s%s = \dfrac{1}{3}%s%s$" % (G, A, I, G, I, A, I)),
        (_b5_cong(v(G, A), v(G, B)), v(G, C), False,
         r"khi $%s$ là trọng tâm thì $%s + %s = -%s$" % (G, GA, _vt(G, B), _vt(G, C))),
        (v(A, G), _b5_nhan(_Fr5(1, 3), v(A, I)), False, r"trọng tâm có $%s = \dfrac{2}{3}%s$" % (AG, AI)),
        (v(G, A), _b5_nhan(2, v(G, I)), False,
         r"trọng tâm có $%s = -2%s$ (hai vectơ ngược hướng)" % (GA, GI)),
        (_b5_cong(v(M, A), v(M, B), v(M, C)), v(M, G), False,
         r"khi $%s$ là trọng tâm thì $%s + %s + %s = 3%s$" % (G, _vt(M, A), _vt(M, B), _vt(M, C), _vt(M, G))),
        (v(A, I), _b5_nhan(3, v(I, G)), False, r"trọng tâm có $%s = 3%s$ (cùng hướng $%s$)" % (AI, GI, AI)),
        (v(A, G), _b5_nhan(_Fr5(2, 3), v(A, B)), False,
         r"điểm thoả đẳng thức này nằm trên cạnh $%s%s$, không phải trọng tâm" % (A, B)),
    ]
    thu_cong = [(r"$%s%s = %s%s = %s%s$" % (G, A, G, B, G, C), False,
                 r"điểm cách đều ba đỉnh là tâm đường tròn ngoại tiếp, nói chung không phải trọng tâm", "do_dai")]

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
        debai = (r"Cho hai điểm phân biệt $%s$, $%s$. Điều kiện cần và đủ để điểm $%s$ là trung điểm của đoạn thẳng "
                 r"$%s%s$ là" % (A, B, I, A, B))
        giai = _b9_giai_mc(d, s3, ("là điều kiện cần và đủ", "không là điều kiện cần và đủ"))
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
        hoi = (r"Trong các điều kiện sau, có bao nhiêu điều kiện \textbf{là} điều kiện cần và đủ để $%s$ là trung điểm "
               r"của đoạn thẳng %s?" % (I, doan),
               r"Trong các điều kiện sau, có bao nhiêu điều kiện \textbf{không là} điều kiện cần và đủ để $%s$ là "
               r"trung điểm của đoạn thẳng %s?" % (I, doan),
               "là điều kiện cần và đủ", "không là điều kiện cần và đủ",
               "điều kiện là điều kiện cần và đủ", "điều kiện không là điều kiện cần và đủ")
        mo = r"Cho hai điểm phân biệt $%s$, $%s$ và một điểm $%s$." % (A, B, I)
        cau += _b9_dem(mo, dung, sai, dang, hoi)
    return cau


def _b9_mo_tam_giac(ten, I, cac_tex, them=""):
    """Câu dẫn tam giác: chỉ nêu trung điểm I của cạnh đối khi I có mặt trong các mục."""
    A, B, C = ten
    mo = r"Cho tam giác $%s%s%s$%s" % (A, B, C, them)
    if _b9_co_diem(cac_tex, I):
        mo += r", $%s$ là trung điểm của cạnh $%s%s$" % (I, B, C)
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
                 r" Điều kiện cần và đủ để điểm $%s$ là trọng tâm của tam giác $%s%s%s$ là" % (G, A, B, C))
        giai = _b9_giai_mc(d, s3, ("là điều kiện cần và đủ", "không là điều kiện cần và đủ"))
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
        hoi = (r"Trong các điều kiện sau, có bao nhiêu điều kiện \textbf{là} điều kiện cần và đủ để điểm $%s$ là trọng "
               r"tâm của tam giác %s?" % (G, tg),
               r"Trong các điều kiện sau, có bao nhiêu điều kiện \textbf{không là} điều kiện cần và đủ để điểm $%s$ là "
               r"trọng tâm của tam giác %s?" % (G, tg),
               "là điều kiện cần và đủ", "không là điều kiện cần và đủ",
               "điều kiện là điều kiện cần và đủ", "điều kiện không là điều kiện cần và đủ")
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
        debai = (r"Trên đoạn thẳng $%s%s$ lấy các điểm %s sao cho $%s$ (như hình vẽ). Tìm số thực $k$ sao cho "
                 r"$%s = k%s$." % (dau, cuoi, diem, bang, _vt(X, Y), _vt(Z, T)))
        huong = "cùng hướng" if k > 0 else "ngược hướng"
        dd = lambda c: "d" if c == 1 else "%dd" % c
        giai = (r"Gọi $d$ là độ dài mỗi đoạn nhỏ ($%s = d$). Khi đó $%s%s = %s$ và $%s%s = %s$."
                % (bang, X, Y, dd(abs(y - x)), Z, T, dd(abs(t - z))) + r"\\ " +
                r"Hai vectơ $%s$ và $%s$ %s nên $%s = %s%s$, tức là $k = %s$."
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
        debai = (r"Cho hai vectơ $%s$, $%s$ tuỳ ý. Đẳng thức nào sau đây \textbf{đúng}?" % (_B9_A, _B9_B))
        giai = _b9_giai_mc(d, s3, ("đúng", "sai"))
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
        debai = (r"Cho hai vectơ $%s$, $%s$ và vectơ $\overrightarrow{u} = %s$. Khẳng định nào sau đây \textbf{đúng}?"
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
        debai = (r"Cho hai vectơ $%s$, $%s$ không cùng phương và vectơ $\overrightarrow{u} = %s$. Biết "
                 r"$\overrightarrow{u} = m%s + n%s$ với $m$, $n$ là các số thực. Tính $%s$."
                 % (a, b, u, a, b, hoi))
        giai2 = giai + r"\\ Suy ra $m = %d$, $n = %d$ nên $%s = %d$." % (m, n, hoi, dap)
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
        debai = (r"Cho hai vectơ $%s$, $%s$ không cùng phương và $\overrightarrow{u} = %s$. Vectơ nào sau đây cùng "
                 r"phương với vectơ $\overrightarrow{u}$?" % (a, b, u))
        giai = (r"$%s = %d\left(%s\right) = %d\overrightarrow{u}$ nên vectơ này cùng phương với $\overrightarrow{u}$."
                % (_bt_ij(*dung, a, b), t, u, t) + r"\\ " +
                r"Với các vectơ còn lại, hai hệ số của $%s$ và $%s$ không tỉ lệ với $%d$ và $%d$; vì $%s$, $%s$ không "
                r"cùng phương nên chúng không viết được thành $t\overrightarrow{u}$, tức là không cùng phương với "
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
            so_sanh = r"so sánh hệ số của $%s$: $%d = %d t$ nên $t = %d$" % (b, biet, q, t)
            ket = r"$m = %d\cdot\left(%d\right) = %d$" % (t, p, dap)
        else:
            dap, biet = t * q, t * p
            v = r"%s + m%s" % (_bt_ij(biet, 0, a, b), b)
            so_sanh = r"so sánh hệ số của $%s$: $%d = %d t$ nên $t = %d$" % (a, biet, p, t)
            ket = r"$m = %d\cdot\left(%d\right) = %d$" % (t, q, dap)
        debai = (r"Cho hai vectơ $%s$, $%s$ không cùng phương. Tìm số thực $m$ để hai vectơ $\overrightarrow{u} = %s$ "
                 r"và $\overrightarrow{v} = %s$ cùng phương." % (a, b, u, v))
        giai = (r"Vì $%s$, $%s$ không cùng phương nên $\overrightarrow{u} \ne %s$; $\overrightarrow{v}$ cùng phương với "
                r"$\overrightarrow{u}$ khi và chỉ khi có số $t$ để $\overrightarrow{v} = t\overrightarrow{u} = "
                r"t\left(%s\right)$." % (a, b, _B9_0, u) + r"\\ " +
                r"Vì $%s$, $%s$ không cùng phương nên hệ số tương ứng bằng nhau; %s, suy ra %s." % (a, b, so_sanh, ket))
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
            debai = (r"Cho hai vectơ $%s$, $%s$ không cùng phương và ba điểm $%s$, $%s$, $%s$ thoả mãn $%s = %s$, "
                     r"$%s = %s$. Tìm số thực $k$ sao cho $%s = k%s$."
                     % (a, b, A, B, C, AB, _bt_ij(p, q, a, b), AC, _bt_ij(int(t * p), int(t * q), a, b), X, Y))
            giai = (r"Ta có $%s = %s = %s\left(%s\right) = %s%s$." % (AC, _bt_ij(int(t * p), int(t * q), a, b),
                                                                    _b9_ps(t), _bt_ij(p, q, a, b), _he5(t), AB))
            if nguoc:
                giai += r" Suy ra $%s = %s%s$." % (AB, _he5(k), AC)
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
            debai = (r"Cho ba điểm phân biệt $%s$, $%s$, $%s$ thoả mãn $%s = %s$. Tìm số thực $k$ sao cho $%s = k%s$."
                     % (A, B, C, _bt_ij(x, y, AB, AC), _B9_0, X, Y))
            if nguoc:
                giai = r"Từ $%s = %s$ suy ra $%s%s = %s%s$, do đó $%s = %s%s$." % (
                    _bt_ij(x, y, AB, AC), _B9_0, _he5(y), AC, _he5(-x), AB, AC, _he5(k), AB)
            else:
                giai = r"Từ $%s = %s$ suy ra $%s%s = %s%s$, do đó $%s = %s%s$." % (
                    _bt_ij(x, y, AB, AC), _B9_0, _he5(x), AB, _he5(-y), AC, AB, _he5(k), AC)
        so += 1
        giai += (r"\\ Vậy $k = %s$. Hai vectơ $%s$, $%s$ cùng phương và có chung điểm đầu $%s$ nên ba điểm $%s$, $%s$, "
                 r"$%s$ thẳng hàng." % (_b9_so(k, dang), AB, AC, A, A, B, C))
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
    huong = "cùng hướng" if k > 0 else "ngược hướng"
    tl = (r"\left|%s\right| = \left|%s\right|" % (X, Y) if abs(k) == 1 else
          r"\left|%s\right| = %s\left|%s\right|" % (X, _b9_ps(abs(k)), Y))
    return nen + r"\\ " + r"Hai vectơ $%s$ và $%s$ %s và $%s$ nên $%s = %s%s$." % (X, Y, huong, tl, X, _he5(k), Y)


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
        debai = (r"Cho $%s$ là trung điểm của đoạn thẳng $%s%s$%s. Tìm số thực $k$ sao cho $%s = k%s$."
                 % (I, A, B, r" và $%s$ là một điểm bất kì" % M if co_M else "", X.tex, Y.tex))
        if co_M:
            giai = (r"Vì $%s$ là trung điểm của $%s%s$ nên với mọi điểm $%s$: $%s = 2%s = -2%s$."
                    % (I, A, B, M, X.tex, _vt(M, I), _vt(I, M)) + r"\\ Vậy $%s = %s%s$." % (X.tex, _he5(k), Y.tex))
        else:
            giai = _b9_giai_thang_hang(X.tex, Y.tex, k, r"Vì $%s$ là trung điểm của $%s%s$ nên $%s%s = %s%s = "
                                       r"\dfrac{1}{2}%s%s$." % (I, A, B, A, I, I, B, A, B))
        giai += r"\\ Vậy $k = %s$." % _b9_so(k, dang)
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
        debai = (r"Cho tam giác $%s%s%s$ có trọng tâm $%s$%s%s. Tìm số thực $k$ sao cho $%s = k%s$."
                 % (A, B, C, G, r", $%s$ là trung điểm của cạnh $%s%s$" % (I, B, C) if co_I else "",
                    r" và $%s$ là một điểm bất kì" % M if co_M else "", X.tex, Y.tex))
        trung_tuyen = (r"Trọng tâm $%s$ thuộc trung tuyến $%s%s$, nằm giữa $%s$ và $%s$, với $%s%s = \dfrac{2}{3}%s%s$, "
                       r"$%s%s = \dfrac{1}{3}%s%s$." % (G, A, I, A, I, A, G, A, I, G, I, A, I))
        if X is tm:
            giai = (r"Với mọi điểm $%s$: $%s = 3%s = -3%s$ (tính chất trọng tâm)." % (M, tm.tex, _vt(M, G), _vt(G, M)))
        elif X is gbc:
            giai = (r"$%s$ là trung điểm của $%s%s$ nên $%s = 2%s$; lại có $%s = 2%s$ (vì $%s%s = 2%s%s$, $%s$ nằm "
                    r"giữa $%s$, $%s$)." % (I, B, C, gbc.tex, _vt(G, I), _vt(A, G), _vt(G, I), A, G, G, I, G, A, I))
        elif X is abc:
            giai = (r"$%s$ là trung điểm của $%s%s$ nên $%s = 2%s$; lại có $%s = \dfrac{3}{2}%s$ nên $%s = 3%s$."
                    % (I, B, C, abc.tex, _vt(A, I), _vt(A, I), _vt(A, G), abc.tex, _vt(A, G)))
        else:
            giai = _b9_giai_thang_hang(X.tex, Y.tex, k, trung_tuyen)
        if X.loai != "don":
            giai += r"\\ Do đó $%s = %s%s$." % (X.tex, _he5(k), Y.tex)
        giai += r"\\ Vậy $k = %s$." % _b9_so(k, dang)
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
    hinh = random.choice([("tam giác", "ABC"), ("tứ giác", "ABCD"), ("tứ giác", "MNPQ"), ("ngũ giác", "ABCDE"),
                          ("lục giác", "ABCDEF"), ("diem", None), ("diem", None)])
    if hinh[0] == "diem":
        n = random.randint(3, 9)
        mo, noi = r"Cho $%d$ điểm phân biệt." % n, "các điểm đã cho"
    else:
        n = len(hinh[1])
        mo, noi = r"Cho %s $%s$." % hinh, r"các đỉnh của %s" % hinh[0]
    if random.random() < 0.55:
        dap = n
        hoi = r"vectơ-không có điểm đầu và điểm cuối là %s" % noi
        giai = (r"Vectơ-không là vectơ có điểm đầu và điểm cuối trùng nhau, nên mỗi điểm cho đúng một vectơ-không. "
                r"Có $%d$ điểm nên có $%d$ vectơ-không." % (n, n))
    else:
        dap = n * n
        hoi = r"vectơ (kể cả vectơ-không) có điểm đầu và điểm cuối là %s" % noi
        giai = (r"Với mỗi điểm đầu (có $%d$ cách chọn), điểm cuối là một trong $%d$ điểm (nếu trùng điểm đầu thì được "
                r"vectơ-không). Số vectơ là $%d\cdot %d = %d$." % (n, n, n, n, dap))
    de = mo + (r" Số %s là" % hoi if dang == 1 else r" Có bao nhiêu %s?" % hoi)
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
    dung += [(r"Tứ giác $%s$ là hình bình hành" % tg, r"$%s$ với $%s$, $%s$, $%s$, $%s$ là bốn đỉnh của tứ giác" % (
        gtex, A, B, C, D), "hbh"),
             (r"Hai đoạn thẳng $%s%s$ và $%s%s$ cắt nhau tại trung điểm của mỗi đoạn" % (A, C, B, D),
              r"$%s$ là hình bình hành nên hai đường chéo cắt nhau tại trung điểm mỗi đường" % tg, "trung_diem"),
             (r"$%s%s = %s%s$" % (A, B, C, D), r"hai cạnh đối của hình bình hành bằng nhau", "do_dai_ab")]
    sai += [(r"Tứ giác $%s$ là hình chữ nhật" % tg, r"giả thiết chỉ cho biết $%s$ là hình bình hành, chưa chắc có góc vuông"
             % tg, "hcn"),
            (r"Tứ giác $%s$ là hình thoi" % tg, r"hình bình hành chưa chắc có bốn cạnh bằng nhau", "thoi"),
            (r"$%s%s = %s%s$" % (A, C, B, D), r"hai đường chéo của hình bình hành nói chung không bằng nhau", "do_dai_ac")]
    return (A, B, C, D), gtex, dung, sai


_C4M_HOI_LUON = (r"Trong các khẳng định sau, có bao nhiêu khẳng định \textbf{luôn đúng}?",
                 r"Trong các khẳng định sau, có bao nhiêu khẳng định \textbf{không phải luôn đúng}?",
                 "luôn đúng", "không phải luôn đúng", "khẳng định luôn đúng", "khẳng định không phải luôn đúng")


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
            debai = r"Cho tứ giác $%s$ thoả mãn $%s$. Khẳng định nào sau đây \textbf{luôn đúng}?" % (tg, gtex)
            cau += MC_SA_answer_text(debai, d[0], [_lk(10 if x[2] in ("hcn", "thoi", "do_dai_ac") else None, x[0]) for x in s3], _b9_giai_mc(d, s3, ("luôn đúng", "không phải "
                                     "luôn đúng")), 0, 0, dang)
        else:
            them = random.choice([
                ("", "Hình bình hành", "chỉ có hai vectơ bằng nhau nên mới suy ra được hình bình hành"),
                (r" và $%s%s = %s%s$" % (A, B, A, D), "Hình thoi", r"hình bình hành có hai cạnh kề $%s%s = %s%s$ là hình "
                 r"thoi" % (A, B, A, D)),
                (r" và $%s%s = %s%s$" % (A, C, B, D), "Hình chữ nhật", r"hình bình hành có hai đường chéo bằng nhau là "
                 r"hình chữ nhật"),
                (r", $%s%s = %s%s$ và $%s%s = %s%s$" % (A, B, A, D, A, C, B, D), "Hình vuông",
                 r"hình bình hành vừa có hai cạnh kề bằng nhau (hình thoi) vừa có hai đường chéo bằng nhau (hình chữ nhật) "
                 r"là hình vuông")])
            debai = r"Cho tứ giác $%s$ thoả mãn $%s$%s. Tứ giác $%s$ là hình gì?" % (tg, gtex, them[0], tg)
            giai = (r"$%s$ nên $%s$ là hình bình hành; %s. Vậy $%s$ là %s." % (gtex, tg, them[2], tg, them[1].lower()))
            nhieu = [x for x in ("Hình bình hành", "Hình thoi", "Hình chữ nhật", "Hình vuông", "Hình thang cân")
                     if x != them[1]]
            rank = {"Hình bình hành": 1, "Hình thoi": 2, "Hình chữ nhật": 2, "Hình vuông": 3}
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
        mo = r"Cho tứ giác $%s$ thoả mãn $%s$." % (A + B + C + D, gtex)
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
                ly[w] = (0, "bằng vectơ $%s$ (cùng hướng, cùng độ dài)" % _vt(*v))
            elif _c4_cp(ww, vv) and not _c4_ch(ww, vv):
                ly[w] = (1, "ngược hướng nhưng khác độ dài với vectơ $%s$" % _vt(*v))
            elif abs(dw - dv) < 1e-7:
                ly[w] = (2, "cùng độ dài nhưng không cùng phương với vectơ $%s$" % _vt(*v))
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
                ly[w] = (3, "không cùng phương với vectơ $%s$" % _vt(*v)) if not _c4_cp(_c4_v(H, *w), vv) else \
                    (3, "cùng hướng với vectơ $%s$" % _vt(*v))
                chon.append(w)
        chon = chon[:3]
        debai = H["mo"] + r" Vectơ nào sau đây là vectơ đối của vectơ $%s$?" % _vt(*v)
        giai = (r"Vectơ đối của $%s$ là vectơ ngược hướng và cùng độ dài với $%s$. $%s$ thoả mãn điều đó." % (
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
        debai = H["mo"] + (r" Có bao nhiêu vectơ là vectơ đối của vectơ $%s$ và có điểm đầu, điểm cuối là hai trong các "
                           r"điểm %s?" % (_vt(*v), ten))
        giai = (r"Vectơ đối của $%s$ là vectơ ngược hướng và cùng độ dài với $%s$: %s. Có $%d$ vectơ." % (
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
        de = r"Cho hình vuông $%s$ cạnh $a$. Độ dài của vectơ $%s$ bằng" % (A + B + C + D, _bt_ij(h, k, X, Y))
        s = h * h + k * k
        dap = _c4m_tex_can(s, "a")
        ung = [_ml(4, "%da" % (abs(h) + abs(k))), _ml(80, _c4m_tex_can(abs(h * h - k * k), "a") if h * h != k * k else "0"),
               _ml(5, "%da" % s), _ml(80, _c4m_tex_can(s + 2 * abs(h * k), "a")), _c4m_tex_can(2 * s, "a"), "a", r"a\sqrt{3}",
               "4a", "3a"]
        giai = (r"Vì $%s \perp %s$ nên vectơ $%s$ là đường chéo của hình chữ nhật có hai cạnh là các vectơ $%s$ và $%s$, "
                r"có độ dài $%s$ và $%s$." % (X, Y, _bt_ij(h, k, X, Y), _bt_ij(h, 0, X, Y), _bt_ij(0, k, X, Y),
                                              _c4m_tex_can(h * h, "a"), _c4m_tex_can(k * k, "a")) + r"\\ " +
                r"Theo định lí Pythagore: $\left|%s\right| = \sqrt{%d a^2 + %d a^2} = %s$." % (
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
        mo = r"Cho hình chữ nhật $%s$ có $%s%s = %d$, $%s%s = %d$." % (A + B + C + D, A, B, m, A, D, n)
    else:
        X, Y = _vt(A, B), _vt(A, C)
        mo = r"Cho tam giác $%s%s%s$ vuông tại $%s$ có $%s%s = %d$, $%s%s = %d$." % (A, B, C, A, A, B, m, A, C, n)
    bt = _bt_ij(h, k, X, Y)
    de = mo + (r" Độ dài của vectơ $%s$ bằng" % bt if dang == 1 else r" Tính độ dài của vectơ $%s$." % bt)
    giai = (r"Vì $%s \perp %s$ nên vectơ $%s$ là đường chéo của hình chữ nhật có hai cạnh là các vectơ $%s$, $%s$ với "
            r"độ dài $%d\cdot %d = %d$ và $%d\cdot %d = %d$." % (X, Y, bt, _bt_ij(h, 0, X, Y), _bt_ij(0, k, X, Y),
                                                                abs(h), m, p, abs(k), n, q) + r"\\ " +
            r"Theo định lí Pythagore: $\left|%s\right| = \sqrt{%d^2 + %d^2} = %d$." % (bt, p, q, r))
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
        return r"$%s$ thuộc đoạn thẳng $%s%s$" % (M, A, B)
    if t > 1:
        return r"$%s$ nằm giữa $%s$ và $%s$" % (B, A, M)
    return r"$%s$ nằm giữa $%s$ và $%s$" % (A, M, B)


def _c4m_th043c_giai(kieu, x, y, t, ten):
    if kieu == "doan":
        A, B, M = ten
        bt = _bt_ij(x, y, _vt(M, A), _vt(M, B))
        return (r"Thay $%s = %s + %s$: $%s = %s \Leftrightarrow %s = %s$" % (
            _vt(M, B), _vt(M, A), _vt(A, B), bt, _B9_0, _bt_ij(x + y, y, _vt(M, A), _vt(A, B)), _B9_0) + r" $\Leftrightarrow %s = %s%s$." % (_vt(A, M), _he5(t), _vt(A, B)) + r"\\ " +
                r"Vậy %s và $%s%s = %s%s%s$." % (_c4m_vi_tri(t, A, B, M), A, M, _b9_ps(abs(t)) if abs(t) != 1 else "",
                                                 A, B))
    A, B, C, M, I = ten
    bt = r"%s + %s" % (_bt_ij(x, x, _vt(M, A), _vt(M, B)), _bt_ij(y, 0, _vt(M, C), "")) if y > 0 else \
        r"%s - %s" % (_bt_ij(x, x, _vt(M, A), _vt(M, B)), _bt_ij(-y, 0, _vt(M, C), ""))
    return (r"$%s$ là trung điểm của $%s%s$ nên $%s + %s = 2%s$. Đẳng thức trở thành $%s = %s$." % (
        I, A, B, _vt(M, A), _vt(M, B), _vt(M, I), _bt_ij(2 * x, y, _vt(M, I), _vt(M, C)), _B9_0)
            + r"\\ Thay $%s = %s + %s$: $%s = %s \Leftrightarrow %s = %s%s$." % (
                _vt(M, C), _vt(M, I), _vt(I, C), _bt_ij(2 * x + y, y, _vt(M, I), _vt(I, C)),
                _B9_0, _vt(I, M), _he5(t), _vt(I, C)) + r"\\ " +
            r"Vậy %s và $%s%s = %s%s%s$." % (_c4m_vi_tri(t, I, C, M), I, M, _b9_ps(abs(t)) if abs(t) != 1 else "", I, C))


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
            debai = (r"Cho đoạn thẳng $%s%s$ và điểm $%s$ thoả mãn $%s = %s$. Khẳng định nào sau đây \textbf{đúng}?"
                     % (A, B, M, _bt_ij(x, y, _vt(M, A), _vt(M, B)), _B9_0))
            ung = [_ml(83, _Fr5(x, x + y)), _ml(80, -t), _ml(83, _Fr5(y, x)), _ml(83, 1 - t)]
        else:
            A, B, C, M, I = "A", "B", "C", "M", "I"
            ten, goc, dich = (A, B, C, M, I), _vt(I, M), _vt(I, C)
            tong = _bt_ij(x, x, _vt(M, A), _vt(M, B))
            debai = (r"Cho tam giác $ABC$, $I$ là trung điểm của cạnh $AB$ và điểm $M$ thoả mãn $%s %s %s = %s$. "
                     r"Khẳng định nào sau đây \textbf{đúng}?" % (tong, "+" if y > 0 else "-",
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
            debai = (r"Cho đoạn thẳng $%s%s = %d$ và điểm $%s$ thoả mãn $%s = %s$. Tính độ dài đoạn thẳng $%s%s$." % (
                A, B, L, M, _bt_ij(x, y, _vt(M, A), _vt(M, B)), _B9_0, B if hoi_b else A, M))
            giai = _c4m_th043c_giai(kieu, x, y, t, (A, B, M))
            giai += (r"\\ Do đó $%s%s = %s$." % (A, M, _b9_so(abs(t) * L, 2)) if not hoi_b else
                     r"\\ Ta có $%s = %s - %s = %s%s$ nên $%s%s = %s$." % (
                         _vt(B, M), _vt(A, M), _vt(A, B), _he5(t - 1), _vt(A, B), B, M, _b9_so(dap, 2)))
        else:
            dap = abs(t) * L
            debai = (r"Cho tam giác $ABC$, $I$ là trung điểm của cạnh $AB$, $IC = %d$ và điểm $M$ thoả mãn $%s %s %s = %s$."
                     r" Tính độ dài đoạn thẳng $IM$." % (L, _bt_ij(x, x, _vt("M", "A"), _vt("M", "B")),
                                                       "+" if y > 0 else "-", _bt_ij(abs(y), 0, _vt("M", "C"), ""),
                                                       _B9_0))
            giai = _c4m_th043c_giai(kieu, x, y, t, ("A", "B", "C", "M", "I")) + r"\\ Do đó $IM = %s$." % _b9_so(dap, 2)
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
            debai = (r"Cho hai vectơ $%s$, $%s$ không cùng phương và ba điểm phân biệt $%s$, $%s$, $%s$ thoả mãn $%s = %s$, "
                     r"$%s = %s$. Tìm $m$ để ba điểm $%s$, $%s$, $%s$ thẳng hàng." % (a, b, A, B, C, AB, _bt_ij(p, q, a, b),
                                                                                    AC, ac, A, B, C))
            biet = (a, t * p, p) if o_b else (b, t * q, q)
            giai = (r"$%s$, $%s$, $%s$ thẳng hàng khi và chỉ khi có số $k$ để $%s = k%s = k\left(%s\right)$." % (
                A, B, C, AC, AB, _bt_ij(p, q, a, b)) + r"\\ " +
                    r"Vì $%s$, $%s$ không cùng phương nên hệ số tương ứng bằng nhau. So sánh hệ số của $%s$: $%d = %s$, "
                    r"nên $k = %d$." % (a, b, biet[0], biet[1], _c4m_hk(biet[2]), t) + r"\\ " +
                    r"Suy ra $m = %d\cdot\left(%d\right) = %d$." % (t, q if o_b else p, m))
            hoi_duong = False
        else:
            m = random.choice([2, 3, 4, 6])
            cap = [(x, m * m // x) for x in (1, 2, 3, 4, 6, 8, 9, 12) if (m * m) % x == 0 and x != m and m * m // x <= 18]
            q, r = random.choice(cap)
            ab, ac = r"m%s + %s" % (a, _bt_ij(q, 0, b, a)), r"%s + m%s" % (_bt_ij(r, 0, a, b), b)
            debai = (r"Cho hai vectơ $%s$, $%s$ không cùng phương và ba điểm phân biệt $%s$, $%s$, $%s$ thoả mãn $%s = %s$, "
                     r"$%s = %s$. Tìm giá trị dương của $m$ để ba điểm $%s$, $%s$, $%s$ thẳng hàng." % (
                         a, b, A, B, C, AB, ab, AC, ac, A, B, C))
            giai = (r"$%s$, $%s$, $%s$ thẳng hàng khi và chỉ khi có số $k$ để $%s = k%s$, tức là $%s = k\left(%s\right)$."
                    % (A, B, C, AC, AB, ac, ab) + r"\\ " +
                    r"Vì $%s$, $%s$ không cùng phương nên $%d = km$ và $m = %sk$. Suy ra $k = \dfrac{m}{%d}$ và "
                    r"$m^2 = %d$, $m = \pm %d$. Giá trị dương là $m = %d$ (khi đó $k = %s \ne 1$ nên $%s$, $%s$ phân biệt)."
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
            mo = r"Trong mặt phẳng toạ độ $Oxy$, cho hai vectơ $%s = \left(%s;\ %d\right)$ và $%s = \left(%d;\ %d\right)$." % (
                u, ux_tex, uy, v, vx, vy)
        else:
            mo = (r"Trong mặt phẳng toạ độ $Oxy$, cho hai vectơ $%s = \left(%s\right)\overrightarrow{i} %s$ và "
                  r"$%s = %s$." % (u, ux_tex, ("+ %d\\overrightarrow{j}" % uy) if uy > 0 else ("- %d\\overrightarrow{j}" % -uy)
                                    if uy != -1 else "- \\overrightarrow{j}", v, _bt_ij(vx, vy)))
            mo = mo.replace("+ 1\\overrightarrow{j}", "+ \\overrightarrow{j}")
        de = mo + r" Tìm $m$ để hai vectơ $%s$ và $%s$ cùng phương." % (u, v)
        giai = (r"$%s = \left(%d;\ %d\right) \ne %s$ nên $%s$ cùng phương với $%s$ khi và chỉ khi có số $k$ để $%s = k%s$, "
                r"tức là $%s = %s$ và $%d = %s$." % (v, vx, vy, _B9_0, u, v, u, v, ux_tex, _c4m_hk(vx), uy, _c4m_hk(vy))
                + r"\\ " + r"Từ $%d = %s$ được $k = %d$; thay vào: $%s = %d$, suy ra $m = %d$." % (
                    uy, _c4m_hk(vy), k, ux_tex, k * vx, m0))
        dap = m0
        ung = [_ml(80, -m0), m0 + 1, m0 - 1, _ml(80, _Fr5(-vx * k - b1, a1)), _Fr5(vx * vy - b1, a1) if True else 0]
    else:                                          # bằng nhau, hai tham số
        a1, a2 = random.choice([1, 2, -1, 3]), random.choice([1, 2, -1, -2])
        m0, n0 = random.choice([-3, -2, -1, 1, 2, 3, 4]), random.choice([-3, -2, -1, 1, 2, 3, 4])
        b1, b2 = random.randint(-5, 5), random.randint(-5, 5)
        vx, vy = a1 * m0 + b1, a2 * n0 + b2
        nt = _c4m_bt_m(a2, b2).replace("m", "n")
        de = (r"Trong mặt phẳng toạ độ $Oxy$, cho hai vectơ $%s = \left(%s;\ %s\right)$ và $%s = \left(%d;\ %d\right)$. "
              % (u, _c4m_bt_m(a1, b1), nt, v, vx, vy))
        giai = (r"$%s = %s$ khi và chỉ khi hai toạ độ tương ứng bằng nhau: $%s = %d$ và $%s = %d$, nên $m = %d$, $n = %d$."
                % (u, v, _c4m_bt_m(a1, b1), vx, nt, vy, m0, n0))
        if dang == 1:
            de += r"Tìm $m$, $n$ để $%s = %s$." % (u, v)
            lam = lambda x, y: r"$m = %s$, $n = %s$" % (_b9_ps(x), _b9_ps(y))
            ung = [_ml(3, (n0, m0)), _ml(80, (-m0, n0)), _ml(80, (m0, -n0)), _ml(80, (_Fr5(vx + b1, a1), n0)), _ml(80, (m0, _Fr5(vy + b2, a2))),
                   (m0 + 1, n0), (m0, n0 - 1), _ml(80, (-m0, -n0))]
            return de, lam(m0, n0), [lam(*w) for w in _c4m_khac((m0, n0), ung)], giai, True
        hoi, dap = random.choice([("m + n", m0 + n0), ("m - n", m0 - n0), ("mn", m0 * n0)])
        de += r"Biết $%s = %s$, tính $%s$." % (u, v, hoi)
        giai += r" Vậy $%s = %d$." % (hoi, dap)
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
    mo = (r"Trong mặt phẳng toạ độ $Oxy$, cho các vectơ $%s = \left(%d;\ %d\right)$, $%s = \left(%d;\ %d\right)$ và "
          r"$%s = \left(%d;\ %d\right)$." % (a, a1, a2, b, b1, b2, c, c1, c2))
    giai = (r"Giả sử $%s = x%s + y%s$, tức là $\left(%d;\ %d\right) = \left(%s;\ %s\right)$." % (
        c, a, b, c1, c2, _c4m_tt(a1, b1), _c4m_tt(a2, b2)) + r"\\ " +
            r"Giải hệ $\begin{cases} %s = %d \\ %s = %d \end{cases}$ được $x = %d$, $y = %d$." % (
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
        cau += MC_SA_answer_text(mo + r" Khẳng định nào sau đây \textbf{đúng}?", "$%s = %s$" % (c, _bt_ij(x0, y0, a, b)),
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
        de = mo + r" Biết $%s = x%s + y%s$ với $x$, $y$ là các số thực. Tính $%s$." % (c, a, b, hoi)
        cau += _c4m_ans(de, str(dap), [str(w) for w in (dap + 1, dap - 1, -dap if dap else 2, y0 - x0 + 3)],
                                  giai + r" Vậy $%s = %d$." % (hoi, dap), 0, 0, dang)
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
        de = (r"Trong mặt phẳng toạ độ $Oxy$, cho hai vectơ $%s = \left(%d;\ %d\right)$ và $%s = \left(%d;\ %d\right)$. "
              % (u, p, q, v, vx, vy) + (r"Góc giữa hai vectơ $%s$ và $%s$ bằng" % (u, v) if dang == 1 else
                                         r"Tính số đo góc giữa hai vectơ $%s$ và $%s$ (đơn vị: độ)." % (u, v)))
        cosin = {45: r"\dfrac{\sqrt{2}}{2}", 135: r"-\dfrac{\sqrt{2}}{2}", 90: "0", 180: "-1"}[goc]
        giai = (r"$%s\cdot %s = \left(%d\right)\cdot\left(%d\right) + \left(%d\right)\cdot\left(%d\right) = %d$; $\left|%s\right| = \sqrt{%d}$, "
                r"$\left|%s\right| = \sqrt{%d}$." % (u, v, p, vx, q, vy, tich, u, n1, v, n2) + r"\\ " +
                r"$\cos\left(%s, %s\right) = \dfrac{%d}{\sqrt{%d}\cdot\sqrt{%d}} = %s$ nên góc giữa hai vectơ bằng "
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
        de = (r"Trong mặt phẳng toạ độ $Oxy$, cho hai vectơ $%s = %s$ và $%s = \left(%d;\ %d\right)$. Tìm $m$ để "
              r"$%s \perp %s$." % (u, ut, v, c, d, u, v))
        pt = r"%s = 0" % _c4m_bt_m(d, a * c)
    else:
        de = (r"Trong mặt phẳng toạ độ $Oxy$, cho hai vectơ $%s = %s$ và $%s = m\overrightarrow{i} %s$. Tìm $m$ để "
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
            giai = (r"$A$, $B$ có tung độ cùng dấu nên nằm cùng phía đối với trục $Ox$. Gọi $B'%s$ là điểm đối xứng với $B$ "
                    r"qua $Ox$ thì $MB = MB'$ với mọi $M \in Ox$, nên $MA + MB = MA + MB' \ge AB'$; dấu bằng xảy ra khi $M$ "
                    r"là giao điểm của đoạn $AB'$ với $Ox$ ($A$, $B'$ nằm khác phía đối với $Ox$)." % _toado(*Bp))
            Q = Bp
        else:
            giai = (r"$A$, $B$ có tung độ trái dấu nên nằm khác phía đối với trục $Ox$. Với mọi $M \in Ox$: $MA + MB \ge AB$; "
                    r"dấu bằng xảy ra khi $M$ là giao điểm của đoạn $AB$ với $Ox$.")
            Q = B
        giai += (r"\\ $M(x;\ 0)$ thuộc đường thẳng nối $A$ và $%s$ khi $\overrightarrow{AM} = \left(x %s;\ %d\right)$ cùng "
                 r"phương với $\overrightarrow{A%s} = %s$: $\left(x %s\right)\cdot\left(%d\right) = %d\cdot\left(%d\right)$, "
                 r"suy ra $x = %d$." % ("B'" if cung_phia else "B", ("- %d" % A[0]) if A[0] >= 0 else ("+ %d" % -A[0]),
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
    giai = (r"Gọi $I$ là trung điểm của $AB$: $I%s$. Với mọi $M$: $\overrightarrow{MA} + \overrightarrow{MB} = "
            r"2\overrightarrow{MI}$, nên $\left|\overrightarrow{MA} + \overrightarrow{MB}\right| = 2MI$." % _c4m_tex_vt_so(xi, yi)
            + r"\\ $M \in Ox$ nên $MI$ nhỏ nhất khi $M$ là hình chiếu của $I$ trên $Ox$, tức là $M%s$; khi đó $MI = %s$ và "
              r"giá trị nhỏ nhất là $2\cdot %s = %d$." % (_c4m_tex_vt_so(xi, 0), _b9_ps(abs(yi)), _b9_ps(abs(yi)),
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
        debai = (r"Trong mặt phẳng toạ độ $Oxy$, cho hai điểm $A%s$, $B%s$. Điểm $M$ thuộc trục $Ox$ sao cho $%s$ nhỏ "
                 r"nhất có toạ độ là" % (_toado(*d["A"]), _toado(*d["B"]), bt))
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
            de = (r"Trong mặt phẳng toạ độ $Oxy$, cho hai điểm $A%s$, $B%s$. Điểm $M(x;\ 0)$ thuộc trục $Ox$ sao cho "
                  r"$MA + MB$ nhỏ nhất. Tìm $x$." % (_toado(*d["A"]), _toado(*d["B"])))
            dap = d["x"]
        else:
            de = (r"Trong mặt phẳng toạ độ $Oxy$, cho hai điểm $A%s$, $B%s$. Điểm $M$ thay đổi trên trục $Ox$. Tìm giá trị "
                  r"nhỏ nhất của $\left|\overrightarrow{MA} + \overrightarrow{MB}\right|$." % (_toado(*d["A"]), _toado(*d["B"])))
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
        de = (r"Trong mặt phẳng toạ độ $Oxy$, cho ba điểm $A%s$, $B%s$, $C%s$. Tính diện tích tam giác $ABC$."
              % (_toado(xa, ya), _toado(*B), _toado(*C)))
        giai = (r"$\overrightarrow{AB} = %s$, $\overrightarrow{AC} = %s$; $\overrightarrow{AB}\cdot\overrightarrow{AC} = "
                r"\left(%d\right)\cdot\left(%d\right) + \left(%d\right)\cdot\left(%d\right) = 0$ nên tam giác $ABC$ vuông tại $A$." % (
                    _toado(u, v), _toado(-k * v, k * u), u, -k * v, v, k * u) + r"\\ " +
                r"$AB = \sqrt{%d}$, $AC = \sqrt{%d}$, nên $S_{ABC} = \dfrac{1}{2}AB\cdot AC = \dfrac{1}{2}\sqrt{%d}\cdot"
                r"\sqrt{%d} = %d$." % (u * u + v * v, k * k * (u * u + v * v), u * u + v * v, k * k * (u * u + v * v), S))
        cau += _c4m_ans(de, str(S), [str(w) for w in (2 * S, S + 1, abs(k) * (u * u + v * v) * 2, S - 1)],
                                  giai, 0, 0, dang)
    return cau


# ---------------------------------------------------------------------
# VD060_E: công của lực A = F.d = |F|.|d|.cos(F, d)
# ---------------------------------------------------------------------
_C4M_BOI_CANH_CONG = [
    "Một người kéo một thùng hàng trượt trên mặt sàn nằm ngang bằng một sợi dây",
    "Một chiếc xe goòng được kéo trên đường ray thẳng bằng một sợi dây cáp",
    "Một bạn học sinh kéo chiếc vali có bánh xe trên sân ga bằng tay cầm",
    "Một con trâu kéo chiếc cày trên thửa ruộng",
    "Một chiếc tàu kéo kéo sà lan đi trên đoạn sông thẳng bằng dây cáp",
    "Một người kéo chiếc xe trượt tuyết trên mặt tuyết phẳng bằng một sợi dây",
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
        goc_tex = (r"cùng hướng với hướng dịch chuyển" if g == 0 else
                   r"hợp với hướng dịch chuyển một góc $%d^{\circ}$" % g)
        de = (canh + r". Giả sử lực kéo $\overrightarrow{F}$ có độ lớn $%d$ N, %s và vật dịch chuyển được $%d$ m. Tính công "
              r"sinh bởi lực $\overrightarrow{F}$" % (F, goc_tex, d))
        cosg = {0: "1", 60: r"\dfrac{1}{2}", 45: r"\dfrac{\sqrt{2}}{2}", 30: r"\dfrac{\sqrt{3}}{2}"}[g]
        giai = (r"Công của lực: $A = \overrightarrow{F}\cdot\overrightarrow{d} = \left|\overrightarrow{F}\right|\cdot"
                r"\left|\overrightarrow{d}\right|\cdot\cos\left(\overrightarrow{F}, \overrightarrow{d}\right) = %d\cdot %d"
                r"\cdot %s = %s$ (J)" % (F, d, cosg, exact[1]))
        if dang == 1:
            de += r"."
            sai = [_ml(6, str(coef)), _ml(89, exact[1].replace(r"\sqrt{2}", r"\sqrt{3}") if g == 45 else
                   (exact[1].replace(r"\sqrt{3}", "") if g == 30 else r"%s\sqrt{3}" % _b9_ps(_Fr5(coef, 2)))),
                   _ml(89, _b9_ps(_Fr5(coef, 2)) if g != 60 else r"%s\sqrt{3}" % _b9_ps(_Fr5(coef, 2))),
                   str(2 * coef)]
            return de, exact[1] + r"\text{ J}", [s + r"\text{ J}" for s in _c4m_khac(exact[1], sai)], giai + "."
        lt = "" if g in (0, 60) else r" (làm tròn kết quả đến hàng đơn vị)"
        de += r" (đơn vị: J)%s." % lt
        val = round(exact[0])
        giai += (r" $\approx %d$ (J)." % val) if lt else "."
        return de, str(val), [str(w) for w in (coef, round(coef / 2), val + 10, round(coef * 0.87)) if w != val], giai
    if kieu == "quang_duong":
        F = random.choice(range(20, 160, 10))
        d = random.choice(range(5, 60, 5))
        A_ = F * d // 2
        de = (canh + r". Giả sử lực kéo $\overrightarrow{F}$ có độ lớn $%d$ N, hợp với hướng dịch chuyển một góc "
              r"$60^{\circ}$ và sinh công $%d$ J. Vật đã dịch chuyển được quãng đường bao nhiêu mét" % (F, A_))
        giai = (r"$A = \left|\overrightarrow{F}\right|\cdot d\cdot\cos 60^{\circ}$ nên $%d = %d\cdot d\cdot\dfrac{1}{2}$, "
                r"suy ra $d = \dfrac{2\cdot %d}{%d} = %d$ (m)." % (A_, F, A_, F, d))
        de += "?" if dang != 1 else "?"
        return de, str(d), [str(w) for w in (d // 2 if d % 2 == 0 else d + 5, 2 * d, d + 10, A_ // F)], giai
    F1 = random.choice(range(10, 60, 10))
    F2 = random.choice(range(20, 100, 20))
    d = random.choice([x for x in range(10, 110, 10) if (F1 + F2 / 2) * x <= 9999])
    A_ = int((F1 + F2 // 2) * d)
    de = (r"Hai người cùng kéo một chiếc xe goòng trên đường ray thẳng nằm ngang. Giả sử người thứ nhất kéo bằng lực "
          r"$\overrightarrow{F_1}$ có độ lớn $%d$ N cùng hướng với hướng dịch chuyển, người thứ hai kéo bằng lực "
          r"$\overrightarrow{F_2}$ có độ lớn $%d$ N hợp với hướng dịch chuyển một góc $60^{\circ}$. Tính tổng công sinh bởi "
          r"hai lực khi xe dịch chuyển được $%d$ m%s" % (F1, F2, d, " (đơn vị: J)." if dang != 1 else "."))
    giai = (r"$A_1 = %d\cdot %d\cdot\cos 0^{\circ} = %d$ (J); $A_2 = %d\cdot %d\cdot\cos 60^{\circ} = %d$ (J)." % (
        F1, d, F1 * d, F2, d, F2 * d // 2) + r"\\ Tổng công $A = A_1 + A_2 = %d$ (J)." % A_)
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
            de = (r"Giả sử một phân tử dạng AB$_3$ có cấu tạo phẳng, nguyên tử A ở tâm, ba liên kết A--B đôi một hợp với nhau "
                  r"góc $120^{\circ}$. Sự phân cực của mỗi liên kết được biểu diễn bằng các vectơ $\vec{\mu}_1$, $\vec{\mu}_2$, "
                  r"$\vec{\mu}_3$ cùng độ lớn $%s$ D, hướng từ A về mỗi nguyên tử B. Độ lớn của vectơ "
                  r"$\vec{\mu}_1 + \vec{\mu}_2 + \vec{\mu}_3$ bằng" % mt)
            giai = (r"Ba vectơ cùng độ lớn, đôi một hợp góc $120^{\circ}$: dựng tam giác đều có tâm là A và ba đỉnh là ngọn ba "
                    r"vectơ thì A vừa là tâm vừa là trọng tâm, nên $\vec{\mu}_1 + \vec{\mu}_2 + \vec{\mu}_3 = \vec{0}$ "
                    r"(phân tử không phân cực). Độ lớn bằng $0$ D.")
            cau += _c4m_ans(de, r"0\text{ D}", [_ml(1, r"%s\text{ D}" % _xx4(float(3 * mu), 2)),
                                                          r"%s\text{ D}" % mt, r"%s\sqrt{3}\text{ D}" % mt], giai, 0, 0, dang)
            continue
        th = random.choice([60, 90, 120, 100, 110, 150] if dang != 1 else [60, 90, 120])
        val = math.sqrt(2 * float(mu) ** 2 * (1 + math.cos(math.radians(th))))
        de = (r"Giả sử một phân tử dạng AB$_2$ có cấu tạo hình chữ V, góc giữa hai liên kết A--B bằng $%d^{\circ}$. Sự phân "
              r"cực của mỗi liên kết được biểu diễn bằng các vectơ $\vec{\mu}_1$, $\vec{\mu}_2$ cùng độ lớn $%s$ D, hướng từ "
              r"A về mỗi nguyên tử B; độ phân cực của phân tử được biểu diễn bằng $\vec{\mu} = \vec{\mu}_1 + \vec{\mu}_2$. "
              % (th, mt))
        giai = (r"$\left|\vec{\mu}\right|^2 = \left(\vec{\mu}_1 + \vec{\mu}_2\right)^2 = \mu_1^2 + \mu_2^2 + 2\vec{\mu}_1\cdot"
                r"\vec{\mu}_2 = 2\cdot %s^2\left(1 + \cos %d^{\circ}\right)$." % (mt, th))
        if dang == 1:
            de += r"Độ lớn của $\vec{\mu}$ bằng"
            dap = {60: r"%s\sqrt{3}" % mt, 90: r"%s\sqrt{2}" % mt, 120: mt}[th]
            giai += r" Suy ra $\left|\vec{\mu}\right| = %s$ (D)." % dap
            sai = [_ml(1, _xx4(float(2 * mu), 2)), _ml(89, r"%s\sqrt{2}" % mt), _ml(89, r"%s\sqrt{3}" % mt), mt,
                   _xx4(float(mu) / 2, 2)]
            cau += _c4m_ans(de, dap + r"\text{ D}", [s + r"\text{ D}" for s in _c4m_khac(dap, sai)], giai, 0, 0,
                                      dang)
            continue
        de += r"Tính độ lớn của $\vec{\mu}$ theo đơn vị D (làm tròn kết quả đến hàng phần trăm)."
        s = _xx4(val, 2)
        giai += r" Suy ra $\left|\vec{\mu}\right| \approx %s$ (D)." % s.replace(",", "{,}")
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
            debai = (r"Cho tam giác $ABC$ (không đều, không vuông) có trọng tâm $G$, trực tâm $H$ và tâm đường tròn ngoại "
                     r"tiếp $O$%s. Khẳng định nào sau đây \textbf{đúng}?" % (r"; $I$ là trung điểm của cạnh $BC$" if co_I else ""))
            giai = (r"Gọi $I$ là trung điểm $BC$, $A'$ là điểm đối xứng với $A$ qua $O$. Tứ giác $BHCA'$ có $BH \parallel A'C$ "
                    r"(cùng vuông góc $AC$), $CH \parallel A'B$ nên là hình bình hành, $I$ là trung điểm $HA'$; do đó "
                    r"$\overrightarrow{AH} = 2\overrightarrow{OI} = \overrightarrow{OB} + \overrightarrow{OC}$, suy ra "
                    r"$\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} = \overrightarrow{OH}$. Mà "
                    r"$\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} = 3\overrightarrow{OG}$ nên "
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
        debai = (r"Cho tam giác đều $ABC$ có tâm $O$ và $M$ là một điểm bất kì nằm trong tam giác. Gọi $%s$, $%s$, $%s$ lần "
                 r"lượt là hình chiếu của $M$ trên các cạnh $BC$, $CA$, $AB$. Hệ thức nào sau đây \textbf{đúng}?" % (D, E_, F))
        giai = (r"Qua $M$ kẻ các đường thẳng song song với ba cạnh, cắt các cạnh tạo thành ba tam giác đều nhỏ có chung đỉnh "
                r"$M$, với $%s$, $%s$, $%s$ là trung điểm cạnh đáy của chúng. Chẳng hạn trên $BC$ có $A_1$, $A_2$ thì "
                r"$\overrightarrow{M%s} = \dfrac{1}{2}\left(\overrightarrow{MA_1} + \overrightarrow{MA_2}\right)$; cộng ba "
                r"đẳng thức và ghép từng cặp vectơ theo quy tắc hình bình hành được "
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
        mo = lambda cac: (r"Cho tam giác $ABC$ (không đều, không vuông) có trọng tâm $G$, trực tâm $H$ và tâm đường tròn "
                          r"ngoại tiếp $O$%s." % (r"; $I$ là trung điểm của cạnh $BC$" if _b9_co_diem(cac, "I") else ""))
        giai_mo = (r"Gọi $I$ là trung điểm $BC$. Ta có $\overrightarrow{AH} = 2\overrightarrow{OI} = \overrightarrow{OB} + "
                   r"\overrightarrow{OC}$ (tứ giác $BHCA'$ là hình bình hành, $A'$ đối xứng với $A$ qua $O$), nên "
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
        giai = (r"Gọi $I$ là trung điểm của $AB$ ($IA = IB = %d$, $\overrightarrow{IA} + \overrightarrow{IB} = "
                r"\overrightarrow{0}$). $MA^2 + MB^2 = \left(\overrightarrow{MI} + \overrightarrow{IA}\right)^2 + "
                r"\left(\overrightarrow{MI} + \overrightarrow{IB}\right)^2 = 2MI^2 + IA^2 + IB^2 + 2\overrightarrow{MI}\cdot"
                r"\left(\overrightarrow{IA} + \overrightarrow{IB}\right) = 2MI^2 + %d$." % (L // 2, L * L // 2) + r"\\ " +
                r"Do đó $2MI^2 + %d = %d \Leftrightarrow MI^2 = %d \Leftrightarrow MI = %d$." % (L * L // 2, k, R * R, R))
    else:
        dk = r"\overrightarrow{MA}\cdot\overrightarrow{MB} = %d" % k
        giai = (r"Gọi $I$ là trung điểm của $AB$ thì $\overrightarrow{IB} = -\overrightarrow{IA}$, $IA = %d$. "
                r"$\overrightarrow{MA}\cdot\overrightarrow{MB} = \left(\overrightarrow{MI} + \overrightarrow{IA}\right)\cdot"
                r"\left(\overrightarrow{MI} - \overrightarrow{IA}\right) = MI^2 - IA^2 = MI^2 - %d$." % (L // 2, L * L // 4)
                + r"\\ Do đó $MI^2 - %d = %d \Leftrightarrow MI^2 = %d \Leftrightarrow MI = %d$." % (L * L // 4, k, R * R, R))
    giai += r" Tập hợp điểm $M$ là đường tròn tâm $I$ (trung điểm $AB$), bán kính $%d$." % R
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
        lam = lambda tam, r: r"Đường tròn tâm %s, bán kính $%s$" % (tam, r)
        I_ = r"$I$ (trung điểm $AB$)"
        dap = lam(I_, str(R))
        sai = [_ml(5, lam(I_, str(R * R)) if R > 1 else lam(I_, str(R + 1))),
               lam(I_, _c4m_tex_can(abs(k))) if abs(k) != R * R else lam(I_, str(2 * R)),
               _ml(4, lam("$A$", str(R))), _ml(4, r"Đường trung trực của đoạn thẳng $AB$"), lam(I_, _b9_ps(_Fr5(R, 2)))]
        debai = r"Cho đoạn thẳng $AB = %d$. Tập hợp các điểm $M$ thoả mãn $%s$ là" % (L, dk)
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
        de = (r"Cho đoạn thẳng $AB = %d$. Biết tập hợp các điểm $M$ thoả mãn $%s$ là một đường tròn. Tính bán kính của "
              r"đường tròn đó." % (L, dk))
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
        giai = (r"Gọi $I%s$ là trung điểm $AB$. $MA^2 + MB^2 = \left(\overrightarrow{MI} + \overrightarrow{IA}\right)^2 + "
                r"\left(\overrightarrow{MI} + \overrightarrow{IB}\right)^2 = 2MI^2 + \dfrac{AB^2}{2}$ (vì "
                r"$\overrightarrow{IA} + \overrightarrow{IB} = \overrightarrow{0}$), với $AB^2 = %d$." % (
                    _c4m_tex_vt_so(xi, yi), ab2) + r"\\ " +
                r"$M \in Ox$ nên $MI \ge %s$ (khoảng cách từ $I$ đến $Ox$), dấu bằng khi $M%s$. Giá trị nhỏ nhất là "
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
    giai = (r"Gọi $K$ là điểm thoả mãn $%s = \overrightarrow{0}$: $K = %s$. Khi đó $%s = %s$ với mọi $M$ (chèn điểm $K$ vào "
            r"hai vectơ)." % (_bt_ij(x, y, _vt("K", "A"), _vt("K", "B")), _c4m_tex_vt_so(xk, yk),
                             _bt_ij(x, y, _vt("M", "A"), _vt("M", "B")), _bt_ij(x + y, 0, _vt("M", "K"), "")) + r"\\ " +
            r"Nên $%s = %d\cdot MK \ge %d\cdot %s = %d$ (khoảng cách từ $K$ đến $Ox$ là $%s$), dấu bằng khi $M%s$." % (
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
        de = (r"Trong mặt phẳng toạ độ $Oxy$, cho hai điểm $A%s$, $B%s$. Điểm $M$ thay đổi trên trục $Ox$. Giá trị nhỏ nhất "
              r"của $%s$ %s" % (_toado(*A), _toado(*B), bt, "bằng" if dang == 1 else "bằng bao nhiêu?"))
        nhieu = [x for x in (_b9_so(w, dang) for w in _c4m_khac(gtnn, [_Fr5(w) for w in sai])) if x and x != s]
        cau += _c4m_ans(de, s, nhieu, giai, 0, 0, dang)
    return cau


def L10_C4_B11_VD061_SA_D_01(socau, dang=2):
    r"""Trả lời ngắn - bản trả lời ngắn của VD061_MC_D (cùng Dang, gọi lại hàm MC với dang = 2). LUYỆN TẬP THÊM.

    CLAUDE THEM 22/11/2026 - co Lan duyet lai.
    """
    return L10_C4_B11_VD061_MC_D_01(socau, dang)


# -*- coding: utf-8 -*-
# L10_C4: bien the _02 tham so hoa tu NGAN HANG DE CO DINH (CLAUDE THEM 09/12/2026 - co Lan duyet lai).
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


# ====================== L10_C4: bien the _02 (tham so hoa tu Ngan hang de co dinh) ======================
# Moi ham la bien the _02 cua dang cung ten (da co _01). Moi lan goi doi so lieu/loai hinh, cung do kho voi cau goc.
# CLAUDE THEM 09/12/2026 - co Lan duyet lai.


def _cd10_c4_th040_sa():
    k = random.choice([1, 2, 3, 4, 5])
    canh = "\\sqrt{2}" if k == 1 else "%d\\sqrt{2}" % k
    debai = (r"Cho hình vuông $ABCD$ có độ dài cạnh bằng $%s$. Tính $\left|\overrightarrow{AB}+\overrightarrow{AC}+\overrightarrow{AD}\right|$." % canh)
    giai = (r"Ta có $\overrightarrow{AB}+\overrightarrow{AC}+\overrightarrow{AD}=(\overrightarrow{AB}+\overrightarrow{AD})+\overrightarrow{AC}=\overrightarrow{AC}+\overrightarrow{AC}=2\overrightarrow{AC}$.\\" "\n"
            r"Hình vuông cạnh $%s$ có $AC=%s\cdot\sqrt{2}=%d$.\\" "\n"
            r"Vậy $\left|\overrightarrow{AB}+\overrightarrow{AC}+\overrightarrow{AD}\right|=2AC=%d$." % (canh, canh, 2 * k, 4 * k))
    return debai, str(4 * k), [_ml(1, str(2 * k)), str(3 * k), str(8 * k), str(6 * k)], giai, {"k": k}


def L10_C4_B8_TH040_SA_C_02(socau, dang=2):
    r"""Độ dài vectơ tổng AB+AC+AD của hình vuông cạnh $k\sqrt2$ (k=1..5). Đáp số 4k. Biến thể _02 từ câu cố định
    L10_C4_B8_TH040_SA_C_CD002. CLAUDE THEM 09/12/2026 - co Lan duyet lai."""
    cau = ""
    for _ in range(socau):
        debai, dap, nhieu, giai, _p = _cd10_c4_th040_sa()
        cau += MC_SA_answer_const(debai, dap, nhieu, giai, 0, 0, dang)
    return cau


_CD10_TH040_GOC = {   # goc BAD: (BD theo a, HD theo a, nhieu)
    45: ("a", "\\dfrac{a\\sqrt{5}}{2}", ["\\dfrac{a\\sqrt{3}}{2}", "a\\sqrt{5}", "\\dfrac{a\\sqrt{2}}{2}", "\\dfrac{3a}{2}"], 1, 4),
    60: ("a\\sqrt{3}", "\\dfrac{a\\sqrt{13}}{2}", ["\\dfrac{a\\sqrt{10}}{2}", "\\dfrac{a\\sqrt{7}}{2}", "2a", "\\dfrac{a\\sqrt{15}}{2}"], 3, 4),
    30: ("\\dfrac{a\\sqrt{3}}{3}", "\\dfrac{a\\sqrt{21}}{6}", ["\\dfrac{a\\sqrt{21}}{3}", "\\dfrac{a\\sqrt{7}}{2}", "\\dfrac{a\\sqrt{3}}{3}", "\\dfrac{2a}{3}"], 1, 3),
}


def L10_C4_B8_TH040_MC_C_02(socau, dang=1):
    r"""Hình bình hành ABCD, AB=a, AB vuông BD, góc BAD = 30/45/60 độ; E,F trung điểm BD, AD; độ dài BE+AF = HD
    (H trung điểm AB). Biến thể _02 từ câu cố định L10_C4_B8_TH040_MC_C_CD004. CLAUDE THEM 09/12/2026 - co Lan duyet lai."""
    cau = ""
    for _ in range(socau):
        g = random.choice([30, 45, 60])
        bd, hd, nhieu, _a, _b = _CD10_TH040_GOC[g]
        debai = (r"Cho hình bình hành $ABCD$ có $AB=a$, $AB\perp BD$, $\widehat{BAD}=%d^\circ$. Gọi $E$, $F$ lần lượt là trung điểm của $BD$, $AD$. "
                 r"Độ dài véc-tơ $\overrightarrow{BE}+\overrightarrow{AF}$ là" % g)
        giai = (r"Gọi $H$ là trung điểm $AB$.\\" "\n"
                r"Ta có $\overrightarrow{BE}=\overrightarrow{ED}$, $\overrightarrow{AF}=\overrightarrow{HE}$ nên $\overrightarrow{BE}+\overrightarrow{AF}=\overrightarrow{HE}+\overrightarrow{ED}=\overrightarrow{HD}$.\\" "\n"
                r"Suy ra $\left|\overrightarrow{BE}+\overrightarrow{AF}\right|=HD$.\\" "\n"
                r"Tam giác $ABD$ vuông tại $B$ nên $BD=AB\tan %d^\circ=%s$.\\" "\n"
                r"$HD=\sqrt{HB^2+BD^2}=\sqrt{\left(\dfrac{a}{2}\right)^2+BD^2}=%s$." % (g, bd, hd))
        cau += MC_SA_answer_text(debai, "$%s$" % hd, ["$%s$" % n for n in nhieu], giai, 0, 0, dang)
    return cau


def _cd10_a3(num, den):
    g = _cdmath.gcd(num, den)
    num, den = num // g, den // g
    t = ("" if num == 1 else str(num)) + "a\\sqrt{3}"
    return t if den == 1 else "\\dfrac{%s}{%d}" % (t, den)


def L10_C4_B9_TH048_MC_A_02(socau, dang=1):
    r"""Tam giác đều cạnh $c\,a$ (c=2..6), G trọng tâm: $|\vec{GA}+\vec{GC}|=GB=\dfrac{c a\sqrt3}{3}$. Biến thể _02 từ câu cố định
    L10_C4_B9_TH048_MC_A_CD010. CLAUDE THEM 09/12/2026 - co Lan duyet lai."""
    cau = ""
    for _ in range(socau):
        c = random.choice([2, 3, 4, 5, 6])
        canh = "a" if c == 1 else "%da" % c
        debai = (r"Cho tam giác đều $ABC$ cạnh $%s$. Gọi $I$ là trung điểm $AC$, $G$ là trọng tâm tam giác $ABC$. "
                 r"Độ dài vectơ tổng $\vec{GA}+\vec{GC}$ là" % canh)
        dap = _cd10_a3(c, 3)
        giai = (r"Vì $G$ là trọng tâm $\Delta ABC$ nên $\vec{GA}+\vec{GB}+\vec{GC}=\vec{0}\Rightarrow \vec{GA}+\vec{GC}=-\vec{GB}$." "\n"
                r"Suy ra $|\vec{GA}+\vec{GC}|=|-\vec{GB}|=GB$." "\n"
                r"Đường trung tuyến của tam giác đều cạnh $%s$ dài $m=\dfrac{%s\sqrt{3}}{2}=%s$." "\n"
                r"Khoảng cách từ trọng tâm đến đỉnh là $GB=\dfrac{2}{3}m=%s$." % (canh, canh, _cd10_a3(c, 2), dap))
        nhieu = [_ml(3, _cd10_a3(c, 6)), _ml(3, _cd10_a3(c, 2)), _cd10_a3(2 * c, 1), _cd10_a3(c, 1)]
        cau += MC_SA_answer_text(debai, "$%s$" % dap, ["$%s$" % n for n in nhieu], giai, 0, 0, dang)
    return cau


def _cd10_c4_th052():
    while True:
        x1 = random.choice([-4, -3, -2, -1, 1, 2, 3, 4, 5])
        y1 = random.randint(-5, 6)
        x2 = random.randint(-5, 5)
        y2 = random.randint(-5, 7)
        if x2 in (0, x1) or y2 == y1:
            continue
        dx, dy = x2 - x1, y2 - y1
        yy = _CdFr(y1) - _CdFr(x1 * dy, dx)
        if yy.denominator <= 6 and yy not in (y1, y2):
            break
    debai = (r"Cho $A(%d;%d)$, $B(%d;%d)$. Tìm tọa độ điểm $M$ thuộc trục $Oy$ sao cho ba điểm $A$, $B$, $M$ thẳng hàng?" % (x1, y1, x2, y2))
    sh = "y%+d" % (-y1)
    giai = (r"Vì $M$ thuộc trục $Oy$ nên $M(0;y)$." "\n"
            r"Suy ra $\overrightarrow{AB}=(%d;%d)$, $\overrightarrow{AM}=(%d;%s)$.\\" "\n"
            r"Để ba điểm $A$, $B$, $M$ thẳng hàng thì $\dfrac{%d}{%d}=\dfrac{%s}{%d}$ $\Leftrightarrow y=%s$.\\" "\n"
            r"Vậy $%s$." % (dx, dy, -x1, sh, -x1, dx, sh, dy, _cd10_ph(yy), _cd10_pt("M", 0, yy)))
    x0 = _CdFr(x1) - _CdFr(y1 * dx, dy)
    nhieu = [_ml(80, _cd10_pt("M", 0, _CdFr(y1) + _CdFr(x1 * dy, dx))), _ml(5, _cd10_pt("M", x0, 0)), _cd10_pt("M", 0, _CdFr(y1 + y2, 2)),
             _cd10_pt("M", 0, yy + 1), _cd10_pt("M", 0, yy - 1)]
    return debai, _cd10_pt("M", 0, yy), nhieu, giai, {"A": (x1, y1), "B": (x2, y2), "y": yy}


def L10_C4_B10_TH052_MC_B_02(socau, dang=1):
    r"""Tìm M thuộc Oy để A, B, M thẳng hàng (A, B ngẫu nhiên). Biến thể _02 từ câu cố định L10_C4_B10_TH052_MC_B_CD001.
    CLAUDE THEM 09/12/2026 - co Lan duyet lai."""
    cau = ""
    for _ in range(socau):
        debai, dap, nhieu, giai, _p = _cd10_c4_th052()
        cau += MC_SA_answer_text(debai, "$%s$" % dap, ["$%s$" % n for n in nhieu], giai, 0, 0, dang)
    return cau


def _cd10_c4_th058_tg():
    p, q = random.choice([(1, 2), (1, 3), (2, 3), (1, 4), (2, 4), (3, 4), (2, 5), (3, 5)])
    h = random.choice([2, 4, 6])
    kq = _CdFr(q * (p + q), 2)
    debai = (r"Cho hình thang $ABCD$ vuông tại $A$ và $B$, biết $AD=%sa$, $BC=%sa$ và cạnh $AB=%da$. Gọi $I, J$ lần lượt là trung điểm của $AB, CD$. "
             r"Khi đó $\vec{AC}\cdot\vec{IJ}$ bằng bao nhiêu?" % ("" if p == 1 else p, q, h))
    giai = (r"Chọn hệ trục tọa độ $Oxy$ sao cho $A(0;0)$, $B(%s;0)$, $D(0;%s)$, $C(%s;%s)$." "\n"
            r"Tọa độ trung điểm $I$ của $AB$: $I\left(%s;0\right)$." "\n"
            r"Tọa độ trung điểm $J$ của $CD$: $J\left(%s;%s\right)$." "\n"
            r"Ta có $\vec{AC}=(%s;%s)$ và $\vec{IJ}=\left(0;%s\right)$." "\n"
            r"Tích vô hướng: $\vec{AC}\cdot\vec{IJ}=%s\cdot 0+%s\cdot %s=%s$."
            % (_cd10_ha(h), _cd10_ha(p), _cd10_ha(h), _cd10_ha(q), _cd10_ha(_CdFr(h, 2)), _cd10_ha(_CdFr(h, 2)), _cd10_ha(_CdFr(p + q, 2)),
               _cd10_ha(h), _cd10_ha(q), _cd10_ha(_CdFr(p + q, 2)), _cd10_ha(h), _cd10_ha(q), _cd10_ha(_CdFr(p + q, 2)), _cd10_a2(kq)))
    nhieu = [_cd10_a2(kq - p), _ml(1, _cd10_a2(q * (p + q))), _ml(1, _cd10_a2(_CdFr(p * (p + q), 2))), _ml(1, _cd10_a2(_CdFr(h * q, 2))), _cd10_a2(kq + 1)]
    return debai, _cd10_a2(kq), nhieu, giai, {"p": p, "q": q, "h": h}


_CD10_TH058_DEU = [
    # (de, dap, nhieu, giai)
    (r"Cho tam giác đều $ABC$ có cạnh bằng $a$. Tính tích vô hướng $\vec{AB}\cdot\vec{AC}$.", r"\vec{AB}\cdot\vec{AC}=\dfrac{a^2}{2}",
     [r"\vec{AB}\cdot\vec{AC}=-\dfrac{a^2\sqrt{3}}{2}", r"\vec{AB}\cdot\vec{AC}=-\dfrac{a^2}{2}", r"\vec{AB}\cdot\vec{AC}=2a^2", r"\vec{AB}\cdot\vec{AC}=\dfrac{a^2\sqrt{3}}{2}"],
     r"Góc $(\vec{AB},\vec{AC})$ là góc $\widehat{A}$ nên bằng $60^\circ$.\\" "\n" r"Do đó $\vec{AB}\cdot\vec{AC}=AB\cdot AC\cdot\cos 60^\circ=a\cdot a\cdot\dfrac{1}{2}=\dfrac{a^2}{2}$."),
    (r"Cho tam giác đều $ABC$ có cạnh bằng $a$. Tính tích vô hướng $\vec{AB}\cdot\vec{BC}$.", r"\vec{AB}\cdot\vec{BC}=-\dfrac{a^2}{2}",
     [r"\vec{AB}\cdot\vec{BC}=\dfrac{a^2}{2}", r"\vec{AB}\cdot\vec{BC}=-\dfrac{a^2\sqrt{3}}{2}", r"\vec{AB}\cdot\vec{BC}=a^2", r"\vec{AB}\cdot\vec{BC}=\dfrac{a^2\sqrt{3}}{2}"],
     r"Góc $(\vec{AB},\vec{BC})$ là góc ngoài tại $B$ nên bằng $120^\circ$.\\" "\n" r"Do đó $\vec{AB}\cdot\vec{BC}=a\cdot a\cdot\cos 120^\circ=-\dfrac{a^2}{2}$."),
    (r"Cho hình vuông $ABCD$ có cạnh bằng $a$. Tính tích vô hướng $\vec{AB}\cdot\vec{AC}$.", r"\vec{AB}\cdot\vec{AC}=a^2",
     [r"\vec{AB}\cdot\vec{AC}=a^2\sqrt{2}", r"\vec{AB}\cdot\vec{AC}=\dfrac{a^2}{2}", r"\vec{AB}\cdot\vec{AC}=0", r"\vec{AB}\cdot\vec{AC}=2a^2"],
     r"Góc $(\vec{AB},\vec{AC})=\widehat{BAC}=45^\circ$ và $AC=a\sqrt{2}$.\\" "\n" r"Do đó $\vec{AB}\cdot\vec{AC}=a\cdot a\sqrt{2}\cdot\cos 45^\circ=a^2$."),
    (r"Cho hình vuông $ABCD$ có cạnh bằng $a$. Tính tích vô hướng $\vec{AC}\cdot\vec{BD}$.", r"\vec{AC}\cdot\vec{BD}=0",
     [r"\vec{AC}\cdot\vec{BD}=a^2", r"\vec{AC}\cdot\vec{BD}=2a^2", r"\vec{AC}\cdot\vec{BD}=-a^2", r"\vec{AC}\cdot\vec{BD}=a^2\sqrt{2}"],
     r"Hai đường chéo của hình vuông vuông góc với nhau nên $\vec{AC}\perp\vec{BD}$.\\" "\n" r"Do đó $\vec{AC}\cdot\vec{BD}=0$."),
]


def L10_C4_B11_TH058_MC_A_02(socau, dang=1):
    r"""Tích vô hướng: tam giác đều, hình vuông (AB.AC, AB.BC, AC.BD) hoặc hình thang vuông (AC.IJ, AD, BC, AB ngẫu nhiên).
    Biến thể _02 từ câu cố định L10_C4_B11_TH058_MC_A_CD020, _CD026. CLAUDE THEM 09/12/2026 - co Lan duyet lai."""
    cau = ""
    for _ in range(socau):
        if random.random() < 0.5:
            debai, dap, nhieu, giai, _p = _cd10_c4_th058_tg()
            cau += MC_SA_answer_text(debai, "$%s$" % dap, ["$%s$" % n for n in nhieu], giai, 0, 0, dang)
        else:
            debai, dap, nhieu, giai = random.choice(_CD10_TH058_DEU)
            cau += MC_SA_answer_text(debai, "$%s$" % dap, ["$%s$" % n for n in nhieu], giai, 0, 0, dang)
    return cau


def _cd10_c4_th058_sa():
    ds = []
    for m, n in [(2, 1), (1, 1), (1, 2), (3, 1), (1, 3)]:
        for c in range(2, 9):
            v = _CdFr(m, m + n) * _CdFr(3 * c * c, 4)
            if _cd10_sa4(v) is not None:
                ds.append((m, n, c, v))
    m, n, c, v = random.choice(ds)
    hs = lambda t: "" if t == 1 else str(t)
    debai = (r"Cho hình thoi $ABCD$ tâm $O$ có cạnh bằng $%d$ và $\widehat{ABD}=60^{\circ}$. Gọi $I$ là điểm thỏa mãn $%s\overrightarrow{IC}+%s\overrightarrow{ID}=\overrightarrow{0}$. "
             r"Tính tích vô hướng $\overrightarrow{AO}\cdot\overrightarrow{BI}$." % (c, hs(m), hs(n)))
    giai = (r"Hình thoi $ABCD$ có cạnh $%d$ và $\widehat{ABD}=60^{\circ}$ nên $ABD$, $BCD$ là các tam giác đều cạnh $%d$, $AO=\dfrac{%d\sqrt{3}}{2}$, $AO\perp BD$.\\" "\n"
            r"Từ $%s\overrightarrow{IC}+%s\overrightarrow{ID}=\overrightarrow{0}$ suy ra $\overrightarrow{DI}=\dfrac{%d}{%d}\overrightarrow{DC}=\dfrac{%d}{%d}\overrightarrow{AB}$.\\" "\n"
            r"Ta có $\overrightarrow{AO}\cdot\overrightarrow{BI}=\overrightarrow{AO}\cdot(\overrightarrow{BD}+\overrightarrow{DI})=\overrightarrow{AO}\cdot\overrightarrow{DI}=\dfrac{%d}{%d}\overrightarrow{AO}\cdot\overrightarrow{AB}$.\\" "\n"
            r"Mà $\overrightarrow{AO}\cdot\overrightarrow{AB}=\dfrac{%d\sqrt{3}}{2}\cdot %d\cdot\cos 30^{\circ}=\dfrac{%d}{4}$.\\" "\n"
            r"Vậy $\overrightarrow{AO}\cdot\overrightarrow{BI}=%s$."
            % (c, c, c, hs(m), hs(n), m, m + n, m, m + n, m, m + n, c, c, 3 * c * c, _cd10_ph(v)))
    cand = [v * 2, v / 2, _CdFr(c * c), _CdFr(3 * c * c, 4), v + 1, v - 1, v * 3]
    nhieu = [s for s in (_cd10_sa4(t) for t in cand) if s]
    return debai, _cd10_sa4(v), nhieu + [str(i) for i in range(1, 30)], giai, {"m": m, "n": n, "c": c, "v": v}


def L10_C4_B11_TH058_SA_A_02(socau, dang=2):
    r"""Hình thoi tâm O cạnh c, góc ABD 60 độ, m·IC + n·ID = 0: tính AO·BI = m/(m+n)·3c²/4 (đáp số ≤ 4 ký tự).
    Biến thể _02 từ câu cố định L10_C4_B11_TH058_SA_A_CD006. CLAUDE THEM 09/12/2026 - co Lan duyet lai."""
    cau = ""
    for _ in range(socau):
        debai, dap, nhieu, giai, _p = _cd10_c4_th058_sa()
        cau += MC_SA_answer_const(debai, dap, nhieu, giai, 0, 0, dang)
    return cau


_TH058_TL = [  # (k = AM/AL, cách nói tỉ lệ, các độ dài L của cạnh chứa M cho k nguyên)
    (_Fr5(1, 4), r"$M{E}=3MA$", (8, 12)), (_Fr5(3, 4), r"$MA=3M{E}$", (8, 12)), (_Fr5(1, 2), r"$M$ là trung điểm của đoạn", (8, 12)),
    (_Fr5(1, 3), r"$M{E}=2MA$", (12,)), (_Fr5(2, 3), r"$MA=2M{E}$", (12,)),
]


def L10_C4_B11_TH058_SA_A_03(socau, dang=2):
    r"""Tam giác $ABC$ biết hai cạnh và góc xen giữa; $M$ thuộc một cạnh cho trước tỉ lệ; tính $\overrightarrow{BM}\cdot\overrightarrow{AC}$
    ($M \in AC$) hoặc $\overrightarrow{CM}\cdot\overrightarrow{AB}$ ($M \in AB$): chuyển $\overrightarrow{BM}=\overrightarrow{BA}+\overrightarrow{AM}$, cả ba đoạn
    đã biết độ dài và góc (mức Hiểu). Đáp số nguyên (có thể âm, tối đa 4 ký tự).

    CLAUDE THEM 22/12/2026 - co Lan duyet lai (cau Phan III de CK1 Toan 10 chuyen)."""
    cau = ""
    for _ in range(socau):
        k, ts, Ls = random.choice(_TH058_TL)
        L = random.choice(Ls)                     # cạnh chứa M
        w = random.choice([3, 4, 5, 6, 7])        # cạnh còn lại
        goc = random.choice([60, 120])
        cosA = _Fr5(1, 2) if goc == 60 else _Fr5(-1, 2)
        tren_ac = random.random() < 0.5
        if tren_ac:   # M thuộc AC (AC = L, AB = w), tính BM.AC
            ab, ac, q, canh, pt, moc = w, L, "BM", "AC", "AC", "B"
            ve = r"\overrightarrow{BM}\cdot\overrightarrow{AC}"
            tach = r"\overrightarrow{BM} = \overrightarrow{BA} + \overrightarrow{AM}"
            h1, h2 = r"\overrightarrow{BA}\cdot\overrightarrow{AC}", r"\overrightarrow{AM}\cdot\overrightarrow{AC}"
        else:         # M thuộc AB (AB = L, AC = w), tính CM.AB
            ab, ac, q, canh, pt, moc = L, w, "CM", "AB", "AB", "C"
            ve = r"\overrightarrow{CM}\cdot\overrightarrow{AB}"
            tach = r"\overrightarrow{CM} = \overrightarrow{CA} + \overrightarrow{AM}"
            h1, h2 = r"\overrightarrow{CA}\cdot\overrightarrow{AB}", r"\overrightarrow{AM}\cdot\overrightarrow{AB}"
        tichAB_AC = ab * ac * cosA                # AB.AC
        t1 = -tichAB_AC                           # (BA.AC) hoặc (CA.AB) = - AB.AC
        t2 = k * L * L                            # AM.(canh chứa M) = k.L^2
        kq = t1 + t2
        assert kq.denominator == 1
        kq = int(kq)
        ts = ts.replace("{E}", "C" if tren_ac else "B")
        if "trung điểm" in ts:
            gt_m = r"$M$ là trung điểm của đoạn $%s$" % canh
            vec_am = r"\overrightarrow{AM} = \dfrac{1}{2}\overrightarrow{%s}" % canh
        else:
            gt_m = r"Điểm $M$ thuộc đoạn $%s$ sao cho %s" % (canh, ts)
            gt_m = gt_m.replace("Điểm $M$ thuộc đoạn $%s$ sao cho " % canh, "Điểm $M$ thuộc đoạn $%s$ sao cho " % canh)
            kn = str(k)
            vec_am = r"\overrightarrow{AM} = %s\overrightarrow{%s}" % (r"\dfrac{%d}{%d}" % (k.numerator, k.denominator), canh)
        debai = (r"Cho tam giác $ABC$ có $AB=%d$, $AC=%d$, $\widehat{BAC}=%d^\circ$. %s. Tính $%s$." % (ab, ac, goc, gt_m, ve))
        giai = (r"%s nên $%s$ và $AM = %s$.\\ " % ("Vì $M$ thuộc đoạn $%s$" % canh, vec_am, _Fr5(k * L).__str__())
                + r"Ta có $%s$ nên $%s = %s + %s$.\\ " % (tach, ve, h1, h2)
                + r"Góc giữa hai vectơ của số hạng đầu bằng $%d^\circ$ nên $%s = %d\cdot%d\cdot\cos %d^\circ = %d$.\\ "
                % (180 - goc, h1, ab, ac, 180 - goc, int(t1))
                + r"$\overrightarrow{AM}$ cùng hướng $\overrightarrow{%s}$ nên $%s = %s\cdot %d = %d$.\\ " % (canh, h2, _Fr5(k * L).__str__(), L, int(t2))
                + r"Vậy $%s = %d %s %d = %d$." % (ve, int(t1), "+" if t2 >= 0 else "-", abs(int(t2)), kq))
        ung = [_ml(5, str(int(t1))), _ml(5, str(int(t2))), _ml(80, str(int(-t1 + t2))), _ml(80, str(-kq)), _ml(5, str(int(tichAB_AC))), str(int(t2 - tichAB_AC) if False else kq + 2)]
        nhieu = _ba_nhieu4(str(kq), ung, buoc=lambda t: str(kq + 3 * t))
        cau += MC_SA_answer_const(debai, str(kq), nhieu, giai, 0, 0, dang)
    return cau


_VD061E_TL = [(3, 4), (2, 3), (1, 2), (3, 2), (2, 5), (1, 3), (4, 3), (5, 3)]   # BM : MC = k : l


def L10_C4_B11_VD061_SA_E_01(socau, dang=2):
    r"""Vận dụng - tam giác $ABC$ biết hai cạnh và góc xen giữa, $M$ thuộc cạnh $BC$ chia theo tỉ lệ $MB:MC=k:l$; tính $\overrightarrow{AM}\cdot\overrightarrow{BC}$.
    Phải phân tích $\overrightarrow{AM}$ theo $\overrightarrow{AB}, \overrightarrow{AC}$ rồi khai triển (mức Vận dụng). Đáp số nguyên.

    CLAUDE THEM 22/12/2026 - tu cau co Lan loai khoi de CK1 Toan 10 chuyen (vi la cau van dung); co Lan duyet lai."""
    cau = ""
    for _ in range(socau):
        for _lan in range(500):
            k, l = random.choice(_VD061E_TL)
            c, b = random.choice([3, 4, 5, 6, 7]), random.choice([4, 6, 7, 8, 9])
            goc = random.choice([60, 120])
            ab_ac = _Fr5(c * b, 2) if goc == 60 else _Fr5(-c * b, 2)
            kq = (-l * c * c + k * b * b + (l - k) * ab_ac) / (k + l)       # AM.BC, AM = (l.AB + k.AC)/(k+l)
            if kq.denominator == 1 and 0 < abs(kq) < 1000 and c != b:
                break
        kq = int(kq)
        tong = k + l
        debai = (r"Cho tam giác $ABC$ có $AB=%d$, $AC=%d$, $\widehat{BAC}=%d^\circ$. Điểm $M$ thuộc đoạn $BC$ sao cho $%dMC=%dMB$. Tính $\overrightarrow{AM}\cdot\overrightarrow{BC}$."
                 % (c, b, goc, k, l) if False else
                 r"Cho tam giác $ABC$ có $AB=%d$, $AC=%d$, $\widehat{BAC}=%d^\circ$. Điểm $M$ thuộc đoạn $BC$ sao cho $%dMB=%dMC$. Tính $\overrightarrow{AM}\cdot\overrightarrow{BC}$."
                 % (c, b, goc, l, k))
        giai = (r"$%dMB=%dMC$ nên $\overrightarrow{BM}=\dfrac{%d}{%d}\overrightarrow{BC}$, do đó $\overrightarrow{AM}=\dfrac{%d}{%d}\overrightarrow{AB}+\dfrac{%d}{%d}\overrightarrow{AC}$.\\ "
                % (l, k, k, tong, l, tong, k, tong)
                + r"$\overrightarrow{AB}\cdot\overrightarrow{AC}=%d\cdot%d\cdot\cos %d^\circ=%d$.\\ " % (c, b, goc, int(ab_ac))
                + r"$\overrightarrow{AM}\cdot\overrightarrow{BC}=\dfrac{1}{%d}\left(%d\overrightarrow{AB}+%d\overrightarrow{AC}\right)\left(\overrightarrow{AC}-\overrightarrow{AB}\right)"
                  r"=\dfrac{1}{%d}\left(-%d\cdot%d+%d\cdot%d+(%d-%d)\cdot(%d)\right)=%d$."
                % (tong, l, k, tong, l, c * c, k, b * b, l, k, int(ab_ac), kq))
        ung = [_ml(80, str(-kq)), str(kq + 1), str(kq - 1), _ml(6, str(kq * tong)), _ml(2, str(int(ab_ac)))]
        nhieu = _ba_nhieu4(str(kq), ung, buoc=lambda t: str(kq + 3 * t))
        cau += MC_SA_answer_const(debai, str(kq), nhieu, giai, 0, 0, dang)
    return cau


def _cd10_c4_th059():
    while True:
        p, q = random.choice([(1, 2), (2, 2), (2, 3), (3, 2), (1, 3), (3, 3), (2, 4), (3, 4)])
        r = random.randint(abs(p - 2 * q) + 1, p + 2 * q - 1)
        d = _CdFr(r * r - p * p - 4 * q * q, 4)          # a.b
        v = 9 * p * p - 6 * d + q * q
        if v > 0:
            break
    debai = (r"Cho $\left|\overrightarrow{a}\right|=%d$, $\left|\overrightarrow{b}\right|=%d$, $\left|\overrightarrow{a}+2\overrightarrow{b}\right|=%d$. Tìm $\left|3\overrightarrow{a}-\overrightarrow{b}\right|$." % (p, q, r))
    giai = (r"Ta có $\left|\overrightarrow{a}+2\overrightarrow{b}\right|^2=\left|\overrightarrow{a}\right|^2+4\overrightarrow{a}\overrightarrow{b}+4\left|\overrightarrow{b}\right|^2$. Suy ra" "\n"
            r"\[\overrightarrow{a}\overrightarrow{b}=\dfrac{1}{4}\left(%d^2-%d^2-4\cdot %d^2\right)=%s.\]" "\n"
            r"Khi đó $\left|3\overrightarrow{a}-\overrightarrow{b}\right|^2=9\left|\overrightarrow{a}\right|^2-6\overrightarrow{a}\overrightarrow{b}+\left|\overrightarrow{b}\right|^2=9\cdot %d-6\cdot\left(%s\right)+%d=%s$." "\n"
            r"Vậy $\left|3\overrightarrow{a}-\overrightarrow{b}\right|=%s$."
            % (r, p, q, _cd10_ph(d), p * p, _cd10_ph(d), q * q, _cd10_ph(v), _cd10_can(v)))
    cand = [_ml(6, _cd10_ph(v)), _ml(5, str(3 * p + q)), _ml(5, str(abs(3 * p - q)))]
    w = 9 * p * p + 6 * d + q * q
    if w > 0:
        cand.append(_cd10_can(w))
    cand += [_cd10_can(v + k) for k in (1, 2, 3, 5)]
    return debai, _cd10_can(v), cand, giai, {"p": p, "q": q, "r": r, "v": v}


def L10_C4_B11_TH059_MC_A_02(socau, dang=1):
    r"""|a|=p, |b|=q, |a+2b|=r (r nguyên) -> tìm |3a-b| (có căn). Biến thể _02 từ câu cố định L10_C4_B11_TH059_MC_A_CD003.
    CLAUDE THEM 09/12/2026 - co Lan duyet lai."""
    cau = ""
    for _ in range(socau):
        debai, dap, nhieu, giai, _p = _cd10_c4_th059()
        cau += MC_SA_answer_text(debai, "$%s$" % dap, ["$%s$" % n for n in nhieu], giai, 0, 0, dang)
    return cau


_CD10_VD061 = [   # (n,m) cho I: n·IA + m·IC − m·ID = 0 (AI = m/n AB); (v,u) cho J: v·JA + u·JC − u·JB = 0 (AJ = u/v AD)
    ((3, 2), (1, 2)), ((4, 3), (2, 3)), ((5, 3), (1, 3)), ((6, 5), (4, 5)),
]


def _cd10_c4_vd061():
    (n, m), (v, u) = random.choice(_CD10_VD061)
    s, t = _CdFr(m, n), _CdFr(u, v)
    k = 2 * s / (2 * s - 1)
    hs = lambda t_: "" if t_ == 1 else str(t_)
    debai = (r"Cho hình bình hành $ABCD$ tâm $O$. Lấy các điểm $I$, $J$ sao cho $%s\overrightarrow{IA}+%s\overrightarrow{IC}-%s\overrightarrow{ID}=\overrightarrow{0}$, "
             r"$%s\overrightarrow{JA}-%s\overrightarrow{JB}+%s\overrightarrow{JC}=\overrightarrow{0}$. Nếu $\overrightarrow{IJ}=k\overrightarrow{IO}$ thì giá trị của $k$ bằng bao nhiêu?"
             % (n, m, m, hs(v), u, u))
    giai = (r"Từ $%d\overrightarrow{IA}+%d(\overrightarrow{IC}-\overrightarrow{ID})=\overrightarrow{0}$ ta có $%d\overrightarrow{IA}+%d\overrightarrow{DC}=\overrightarrow{0}$, mà $\overrightarrow{DC}=\overrightarrow{AB}$ nên $\overrightarrow{AI}=%s\overrightarrow{AB}$.\\" "\n"
            r"Từ $%s\overrightarrow{JA}+%d(\overrightarrow{JC}-\overrightarrow{JB})=\overrightarrow{0}$ ta có $%s\overrightarrow{JA}+%d\overrightarrow{BC}=\overrightarrow{0}$, mà $\overrightarrow{BC}=\overrightarrow{AD}$ nên $\overrightarrow{AJ}=%s\overrightarrow{AD}$.\\" "\n"
            r"Ta có $\overrightarrow{AO}=\dfrac{1}{2}\overrightarrow{AB}+\dfrac{1}{2}\overrightarrow{AD}$. Khi đó" "\n"
            r"\[\overrightarrow{IJ}=\overrightarrow{AJ}-\overrightarrow{AI}=-%s\overrightarrow{AB}+%s\overrightarrow{AD},\qquad \overrightarrow{IO}=\overrightarrow{AO}-\overrightarrow{AI}=%s\overrightarrow{AB}+\dfrac{1}{2}\overrightarrow{AD}.\]" "\n"
            r"So sánh hệ số của $\overrightarrow{AB}$: $k=\dfrac{-%s}{%s}=%s$ (hệ số của $\overrightarrow{AD}$: $k=\dfrac{%s}{1/2}=%s$ - trùng khớp)."
            % (n, m, n, m, _cd10_ph(s), hs(v), u, hs(v), u, _cd10_ph(t),
               _cd10_ph(s), _cd10_ph(t), _cd10_ph(_CdFr(1, 2) - s),
               _cd10_ph(s), _cd10_ph(_CdFr(1, 2) - s), _cd10_ph(k), _cd10_ph(t), _cd10_ph(2 * t)))
    return debai, _cd10_sa4(k), None, giai, {"s": s, "t": t, "k": k}


def L10_C4_B11_VD061_SA_A_02(socau, dang=2):
    r"""Hình bình hành ABCD tâm O, AI = s·AB, AJ = t·AD (cho bằng đẳng thức vectơ), IJ = k·IO với k = 2s/(2s-1)
    (4 bộ số: k = 4; 3; 6; 2,5). Biến thể _02 từ câu cố định L10_C4_B11_VD061_SA_A_CD003. CLAUDE THEM 09/12/2026 - co Lan duyet lai."""
    cau = ""
    for _ in range(socau):
        debai, dap, _n, giai, p = _cd10_c4_vd061()
        k = p["k"]
        cand = [k + 1, k - 1, k * 2, k / 2, -k, k + 2]
        nhieu = [s for s in (_cd10_sa4(t) for t in cand) if s and s != dap] + [str(i) for i in range(1, 12)]
        cau += MC_SA_answer_const(debai, dap, nhieu, giai, 0, 0, dang)
    return cau


# ---- cuối tệp: gắn đơn vị cho từng hàm sinh câu (loi() dùng để đổi mã cũ -> mới). Không thêm mã nguồn phía dưới dòng này. ----
for _ten in [n for n, v in list(globals().items()) if _re.match(r"L10_C4_B\d+_(?:NB|TH|VDC|VD)\d{3}", n) and callable(v)
             and n not in _HAM_MA_MOI]:
	globals()[_ten] = _gan_don_vi(_ten, globals()[_ten])


# =====================================================================
# 22/12/2026 - L10_C4_TF_E: DUNG/SAI hinh chu nhat ABCD (AD = a, AB = 2a), M, N la trung diem AB, CD, E = BN cat AD (co Lan
# gui mau 22/12/2026, lay lam cau Phan II de CK1 Toan 10 chuyen). Bon y TANG DAN: a) NB vecto bang / doi / boi nhau (Bai 9);
# b) TH phan tich vecto qua hai vecto khong cung phuong (Bai 9); c) TH tich vo huong hai vecto KHONG chung goc, goc 45 do hoac
# 135 do (Bai 11); d) VD toa do (goc A, Ox = AB, don vi a): tim diem F de tu giac la hinh binh hanh (F khong nam tren
# truc, khong thanh hinh dac biet) HOAC toa do truc tam cua tam giac KHONG vuong (Bai 10).
# Moi y co kho >= 3 phat bieu dung, >= 3 phat bieu sai; chan tri DO PYTHON TINH tu toa do (phan so chinh xac), khong go tay.
# CLAUDE THEM 22/12/2026 - co Lan gui mau; co Lan duyet lai.
# =====================================================================
from fractions import Fraction as _FrD

_TFD_P = {"A": (0, 0), "B": (2, 0), "C": (2, 1), "D": (0, 1), "M": (1, 0), "N": (1, 1), "E": (0, 2)}
_TFD_MA = ("L10_C4_B9_NB043", "L10_C4_B9_TH043", "L10_C4_B11_TH058", "L10_C4_B10_VD054")
_TFD_TEN = list(_TFD_P)
_TFD_VT = [(X, Y) for X in _TFD_TEN for Y in _TFD_TEN if X != Y]
_TFD_BASE = [("A", "B"), ("A", "D"), ("A", "M"), ("A", "E"), ("A", "N"), ("M", "C"), ("M", "N"), ("B", "N")]


def _tfd_v(w):
    X, Y = w
    return (_FrD(_TFD_P[Y][0] - _TFD_P[X][0]), _FrD(_TFD_P[Y][1] - _TFD_P[X][1]))


def _tfd_vt(w):
    return r"\overrightarrow{%s%s}" % w


def _tfd_so(x):
    x = _FrD(x)
    if x.denominator == 1:
        return "%d" % x.numerator
    return r"%s\dfrac{%d}{%d}" % ("-" if x < 0 else "", abs(x.numerator), x.denominator)


def _tfd_hs(k, vec):
    r"""Hệ số k nhân vectơ (đã có \overrightarrow): 1 -> bỏ, -1 -> dấu trừ."""
    k = _FrD(k)
    if k == 1:
        return vec
    if k == -1:
        return "-" + vec
    return _tfd_so(k) + vec


def _tfd_ka(x):
    """Hệ số đứng trước a, a^2, ...: 1 -> '', -1 -> '-'."""
    x = _FrD(x)
    return "" if x == 1 else ("-" if x == -1 else _tfd_so(x))


def _tfd_ngoac(x):
    x = _FrD(x)
    return "(%s)" % _tfd_so(x) if x < 0 else _tfd_so(x)


def _tfd_toa(p):
    return "(%s;%s)" % (_tfd_so(p[0]), _tfd_so(p[1]))


def _tfd_cheo(u, v):
    return u[0] * v[1] - u[1] * v[0]


def _tfd_dot(u, v):
    return u[0] * v[0] + u[1] * v[1]


def _tfd_can(n):
    n = int(n)
    r = int(math.isqrt(n))
    return "%d" % r if r * r == n else r"\sqrt{%d}" % n


def _tfd_dong(phat, dung, ly, ma=0):
    return (r"{\True %s}" % phat if dung else loi_moi(ma, r"{%s}" % phat) if ma else r"{%s}" % phat, ("Đúng. " if dung else "Sai. ") + ly)


def _tfd_ya():
    """a) NB: u = k v (cùng phương, khác đoạn, không phải hai chiều của cùng một đoạn)."""
    ds = []
    for i, u in enumerate(_TFD_VT):
        for w in _TFD_VT[i + 1:]:
            if set(u) == set(w):
                continue
            U, W = _tfd_v(u), _tfd_v(w)
            if _tfd_cheo(U, W) != 0:
                continue
            k = (U[0] / W[0]) if W[0] != 0 else (U[1] / W[1])
            if abs(k) not in (1, 2, _FrD(1, 2)):
                continue
            ly = r"Chọn hệ trục $Oxy$ có $O\equiv A$, $B$ thuộc tia $Ox$, đơn vị $a$: $%s=%s$, $%s=%s$, nên $%s=%s%s$." % (
                _tfd_vt(u), _tfd_toa(U), _tfd_vt(w), _tfd_toa(W), _tfd_vt(u), "" if k == 1 else ("-" if k == -1 else _tfd_so(k)), _tfd_vt(w))
            ds.append(_tfd_dong("$%s=%s$" % (_tfd_vt(u), _tfd_hs(k, _tfd_vt(w))), True, ly))
            for kk in (-k, 2 * k, k / 2):
                if kk != k:
                    ds.append(_tfd_dong("$%s=%s$" % (_tfd_vt(u), _tfd_hs(kk, _tfd_vt(w))), False,
                                        ly + r" Hệ số đúng là $%s$." % _tfd_so(k), 80 if kk == -k else 83))
    return ds


def _tfd_yb():
    """b) TH: W = x U + y V (U, V không cùng phương)."""
    hs = (-2, -1, 1, 2)
    ds = []
    ten_w = {}
    for w in _TFD_VT:
        ten_w.setdefault(_tfd_v(w), []).append(w)
    for i, u in enumerate(_TFD_BASE):
        for v in _TFD_BASE[i + 1:]:
            U, V = _tfd_v(u), _tfd_v(v)
            if _tfd_cheo(U, V) == 0:
                continue
            for x in hs:
                for y in hs:
                    S = (x * U[0] + y * V[0], x * U[1] + y * V[1])
                    for w in ten_w.get(S, []):
                        if w in (u, v) or set(w) == set(u) or set(w) == set(v):
                            continue

                        def ve(xx, yy):
                            t2 = _tfd_hs(abs(yy), _tfd_vt(v))
                            return "%s %s %s" % (_tfd_hs(xx, _tfd_vt(u)), "+" if yy > 0 else "-", t2)
                        ly = (r"Chọn hệ trục $Oxy$ có $O\equiv A$, $B$ thuộc tia $Ox$, đơn vị $a$: $%s=%s$, $%s=%s$, $%s=%s$. Ta có $%s\cdot%s+%s\cdot%s=%s$, nên đẳng thức đúng khi hệ số của $%s$ là $%s$ và của $%s$ là $%s$."
                              % (_tfd_vt(u), _tfd_toa(U), _tfd_vt(v), _tfd_toa(V), _tfd_vt(w), _tfd_toa(S),
                                 _tfd_ngoac(x), _tfd_toa(U), _tfd_ngoac(y), _tfd_toa(V), _tfd_toa(S), _tfd_vt(u), _tfd_so(x), _tfd_vt(v), _tfd_so(y)))
                        ds.append(_tfd_dong("$%s=%s$" % (_tfd_vt(w), ve(x, y)), True, ly))
                        for xx, yy in ((-x, y), (x, -y), (2 * x if abs(x) == 1 else x // 2 or x, y)):
                            if (xx, yy) != (x, y) and xx != 0:
                                T = (xx * U[0] + yy * V[0], xx * U[1] + yy * V[1])
                                if T != S:
                                    ds.append(_tfd_dong("$%s=%s$" % (_tfd_vt(w), ve(xx, yy)), False, ly, 80 if (abs(xx), abs(yy)) == (abs(x), abs(y)) else 2))
    return ds


def _tfd_yc():
    """c) TH: tích vô hướng hai vectơ KHÔNG chung gốc, góc 45° hoặc 135°."""
    ds = []
    for u in _TFD_VT:
        for w in _TFD_VT:
            if u == w or u[0] == w[0] or set(u) == set(w):
                continue
            U, W = _tfd_v(u), _tfd_v(w)
            du = _tfd_dot(U, U)
            dw = _tfd_dot(W, W)
            t = _tfd_dot(U, W)
            if t == 0 or 2 * t * t != du * dw:
                continue
            goc = 45 if t > 0 else 135
            ly = (r"Chọn hệ trục $Oxy$ có $O\equiv A$, $B$ thuộc tia $Ox$, đơn vị $a$: $%s=%s$, $%s=%s$, nên $\left|%s\right|=%sa$, $\left|%s\right|=%sa$ và góc giữa hai vectơ bằng $%d^\circ$. "
                  r"Vậy $%s\cdot%s=%sa\cdot%sa\cdot\cos%d^\circ=%sa^2$."
                  % (_tfd_vt(u), _tfd_toa(U), _tfd_vt(w), _tfd_toa(W), _tfd_vt(u), _tfd_can(du), _tfd_vt(w), _tfd_can(dw), goc,
                     _tfd_vt(u), _tfd_vt(w), _tfd_can(du), _tfd_can(dw), goc, _tfd_ka(t)))
            ds.append(_tfd_dong(r"$%s\cdot%s=%sa^2$" % (_tfd_vt(u), _tfd_vt(w), _tfd_ka(t)), True, ly))
            for kk in (-t, 2 * t, t / 2):
                if kk != t:
                    ds.append(_tfd_dong(r"$%s\cdot%s=%sa^2$" % (_tfd_vt(u), _tfd_vt(w), _tfd_ka(kk)), False, ly, 4 if kk == -t else 1))
    return ds


def _tfd_giai2(a1, b1, c1, a2, b2, c2):
    d = a1 * b2 - a2 * b1
    return ((c1 * b2 - c2 * b1) / d, (a1 * c2 - a2 * c1) / d)


def _tfd_yd():
    """d) VD (giải tích hoá): khoảng cách từ trực tâm của tam giác KHÔNG vuông tới một đường thẳng song song / trùng với trục toạ độ.
    Đề không cho sẵn hệ trục và không có hình: học sinh phải TỰ chọn hệ trục, tìm toạ độ trực tâm rồi lấy toạ độ ra khoảng cách.
    Loại: trực tâm nằm trên trục, khoảng cách bằng 0 (nằm trên đường thẳng), tam giác vuông."""
    P = {k: (_FrD(x), _FrD(y)) for k, (x, y) in _TFD_P.items()}
    # đường thẳng song song trục (tên gọi trong hình): (trục cố định, hằng số)
    DUONG = {"AB": ("y", _FrD(0)), "CD": ("y", _FrD(1)), "AE": ("x", _FrD(0)), "BC": ("x", _FrD(2)), "MN": ("x", _FrD(1))}
    ds = []
    for i, p in enumerate(_TFD_TEN):
        for j in range(i + 1, 7):
            for k in range(j + 1, 7):
                q, r = _TFD_TEN[j], _TFD_TEN[k]
                A_, B_, C_ = P[p], P[q], P[r]
                u, v, w = (B_[0] - A_[0], B_[1] - A_[1]), (C_[0] - A_[0], C_[1] - A_[1]), (C_[0] - B_[0], C_[1] - B_[1])
                if _tfd_cheo(u, v) == 0 or _tfd_dot(u, v) == 0 or _tfd_dot((-u[0], -u[1]), w) == 0 or _tfd_dot((-v[0], -v[1]), (-w[0], -w[1])) == 0:
                    continue
                a1, b1 = B_[0] - C_[0], B_[1] - C_[1]
                c1 = a1 * A_[0] + b1 * A_[1]
                a2, b2 = A_[0] - C_[0], A_[1] - C_[1]
                c2 = a2 * B_[0] + b2 * B_[1]
                H = _tfd_giai2(a1, b1, c1, a2, b2, c2)
                if H[0] == 0 or H[1] == 0 or H in P.values() or max(H[0].denominator, H[1].denominator) > 3:
                    continue
                nhan = p + q + r
                for ten, (truc, c) in DUONG.items():
                    h = H[1] if truc == "y" else H[0]
                    kc = abs(h - c)
                    if kc == 0:
                        continue
                    ly = (r"Chọn hệ trục $Oxy$ có $O\equiv A$, $B$ thuộc tia $Ox$, $C$ thuộc góc phần tư thứ nhất, đơn vị $a$: $%s%s$, $%s%s$, $%s%s$; tam giác không vuông. "
                          r"Trực tâm $H(x;y)$ thoả $\overrightarrow{%sH}\cdot\overrightarrow{%s%s}=0$ và $\overrightarrow{%sH}\cdot\overrightarrow{%s%s}=0$, suy ra $H%s$. "
                          r"Đường thẳng $%s$ có phương trình $%s=%s$ nên khoảng cách từ $H$ đến $%s$ bằng $|%s-%s|=%s$ (đơn vị $a$)."
                          % (p, _tfd_toa(A_), q, _tfd_toa(B_), r, _tfd_toa(C_), p, r, q, q, r, p, _tfd_toa(H),
                             ten, truc, _tfd_so(c), ten, _tfd_so(h), _tfd_so(c), _tfd_so(kc)))
                    cau = r"Khoảng cách từ trực tâm của tam giác $%s$ đến đường thẳng $%s$ bằng $%sa$"
                    ds.append(_tfd_dong(cau % (nhan, ten, _tfd_ka(kc)), True, ly))
                    sai_ = {abs(h + c), abs(H[0] if truc == "y" else H[1]), kc + 1, kc * 2, abs(h)}
                    for s_ in sai_:
                        if s_ != kc and s_ > 0:
                            ds.append(_tfd_dong(cau % (nhan, ten, _tfd_ka(s_)), False, ly, 6 if s_ == abs(H[0] if truc == "y" else H[1]) else 0))
    return ds


def _tfd_tikz():
    return "\n".join([
        r"\begin{tikzpicture}[>=stealth,x=1cm,y=1cm,thick,scale=0.9]",
        r"\coordinate (A) at (0,0); \coordinate (B) at (4,0); \coordinate (C) at (4,2); \coordinate (D) at (0,2);",
        r"\coordinate (M) at (2,0); \coordinate (N) at (2,2); \coordinate (E) at (0,4);",
        r"\draw (A)--(B)--(C)--(D)--cycle; \draw (D)--(E); \draw (B)--(E); \draw (M)--(N);",
        r"\foreach \P/\pos in {A/below left,B/below right,C/right,D/left,M/below,N/above right,E/above}{\fill[black] (\P) circle[radius=1.4pt] node[\pos]{\footnotesize $\P$};}",
        r"\end{tikzpicture}"])


_TFD_KHO = None


def _tfd_kho():
    global _TFD_KHO
    if _TFD_KHO is None:
        _TFD_KHO = [_tfd_ya(), _tfd_yb(), _tfd_yc(), _tfd_yd()]
    return _TFD_KHO


def L10_C4_TF_E_01(socau, socot=1):
    r"""Đúng/Sai hình chữ nhật $ABCD$ ($AD=a$, $AB=2a$), $M$, $N$ trung điểm $AB$, $CD$, $E=BN\cap AD$.
    a) NB $\vec u=k\vec v$; b) TH phân tích vectơ; c) TH tích vô hướng (không chung gốc, góc $45^\circ$/$135^\circ$);
    d) VD giải tích hoá: khoảng cách từ trực tâm tam giác không vuông đến đường thẳng song song/trùng trục toạ độ (đề không cho hệ trục, không có hình). Chân trị do Python tính từ toạ độ.

    CLAUDE THEM 22/12/2026 - co Lan gui mau; co Lan duyet lai."""
    cauTF = ""
    debai = (r"Cho hình chữ nhật $ABCD$ có $AD=a$, $AB=2a$. Gọi $M$, $N$ lần lượt là trung điểm của $AB$ và $CD$; đường thẳng $BN$ cắt đường thẳng $AD$ tại $E$. "
             r"Xét tính đúng sai của các khẳng định sau:")
    for _ in range(socau):
        kho = []
        for ma, y in zip(_TFD_MA, _tfd_kho()):
            dung, sai = [x for x in y if r"\True" in x[0]], [x for x in y if r"\True" not in x[0]]
            dung = list({t: (t, l) for t, l in dung}.values())
            sai = list({t: (t, l) for t, l in sai}.values())
            random.shuffle(dung)
            random.shuffle(sai)
            kho.append([(y_dung(ma, t), l) for t, l in dung[:4]] + [(y_sai(ma, getattr(t, "khoa", 0), t), l) for t, l in sai[:4]])
        cauTF += TF_baitoan_du(debai, kho, 0, 0, socot)
    return cauTF


# =====================================================================
# CLAUDE THEM 20/12/2026 - co Lan duyet lai (tu bo de on tap CKI Toan 10)
# Tu luan hai y, hai don vi kien thuc cung chuong 4 (TH051+TH052; TH058+VD061)
# =====================================================================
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
        debai = (r"Trong mặt phẳng toạ độ $Oxy$, cho hai điểm $A%s$ và $B%s$."
                 % (_toado(xa, ya), _toado(xb, yb)))
        hoi_a = r"Tìm toạ độ của vectơ $%s$ và tính độ dài đoạn thẳng $AB$." % _vt("A", "B")
        ab = _can_rut_gon4(u * u + v * v)
        giai_a = (r"$%s = (%d - %s;\ %d - %s) = %s$."
                  % (_vt("A", "B"), xb, ("(%d)" % xa if xa < 0 else str(xa)), yb,
                     ("(%d)" % ya if ya < 0 else str(ya)), _toado(u, v)) + "\\\\\n"
                  r"$AB = \sqrt{\left(%d\right)^2 + \left(%d\right)^2} = \sqrt{%d} = %s$."
                  % (u, v, u * u + v * v, ab))
        hoi_b = r"Tìm toạ độ điểm $M$ thuộc trục hoành sao cho ba điểm $A$, $B$, $M$ thẳng hàng."
        giai_b = (r"$M$ thuộc trục hoành nên $M(x;\ 0)$, suy ra $%s = (x - %s;\ %d)$."
                  % (_vt("A", "M"), ("(%d)" % xa if xa < 0 else str(xa)), -ya) + "\\\\\n"
                  r"$A$, $B$, $M$ thẳng hàng $\Leftrightarrow$ $%s$ cùng phương $%s$ "
                  r"$\Leftrightarrow (x - %s)\cdot(%d) - (%d)\cdot(%d) = 0$."
                  % (_vt("A", "M"), _vt("A", "B"), ("(%d)" % xa if xa < 0 else str(xa)),
                     v, -ya, u) + "\\\\\n"
                  r"Giải ra $x = %d$. Vậy $M%s$." % (xm, _toado(xm, 0)))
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
        debai = (r"Cho tam giác đều $ABC$ có cạnh bằng $%d$ và $G$ là trọng tâm tam giác." % a)
        hoi_a = (r"Tính $%s \cdot %s + %s \cdot %s + %s \cdot %s$."
                 % (_vt("G", "A"), _vt("G", "B"), _vt("G", "B"), _vt("G", "C"), _vt("G", "C"), _vt("G", "A")))
        giai_a = (r"$GA = GB = GC = \dfrac{%d}{\sqrt3}$ nên $GA^2 = GB^2 = GC^2 = \dfrac{%d}{3}$." % (a, a * a) + "\\\\\n"
                  r"Vì $G$ là trọng tâm nên $%s + %s + %s = \overrightarrow{0}$. Bình phương hai vế: "
                  r"$GA^2 + GB^2 + GC^2 + 2S = 0$ với $S$ là tổng cần tính." % (_vt("G", "A"), _vt("G", "B"), _vt("G", "C")) + "\\\\\n"
                  r"$GA^2 + GB^2 + GC^2 = %d$ nên $S = -\dfrac{%d}{2} = %s$." % (a * a, a * a, _xx4(s)))
        hoi_b = (r"Với điểm $M$ thay đổi, tìm giá trị nhỏ nhất của $T = %s \cdot %s + %s \cdot %s + %s \cdot %s$. "
                 r"Giá trị đó đạt được khi $M$ ở vị trí nào?"
                 % (_vt("M", "A"), _vt("M", "B"), _vt("M", "B"), _vt("M", "C"), _vt("M", "C"), _vt("M", "A")))
        giai_b = (r"Chèn $G$: $%s \cdot %s = (%s + %s)(%s + %s)$ và tương tự cho hai tích còn lại." % (
                      _vt("M", "A"), _vt("M", "B"), _vt("M", "G"), _vt("G", "A"), _vt("M", "G"), _vt("G", "B")) + "\\\\\n"
                  r"Cộng ba tích và dùng $%s + %s + %s = \overrightarrow{0}$ được $T = 3MG^2 + S = 3MG^2 - \dfrac{%d}{2}$." % (
                      _vt("G", "A"), _vt("G", "B"), _vt("G", "C"), a * a) + "\\\\\n"
                  r"Vì $MG^2 \ge 0$ nên $T \ge %s$. Dấu ``$=$'' xảy ra khi $M \equiv G$. Vậy $T_{\min} = %s$ khi $M$ trùng trọng tâm $G$."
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
        debai = (r"Cho hình chữ nhật $ABCD$ có $AB = %d$, $AD = %d$ và tâm $O$." % (p, q))
        hoi_a = r"Tính $%s \cdot %s$." % (_vt("O", "A"), _vt("O", "C"))
        giai_a = (r"$AC = \sqrt{%d^2 + %d^2} = %d$ nên $OA = OC = \dfrac{%d}{2}$." % (p, q, d, d) + "\\\\\n"
                  r"$%s$ và $%s$ là hai vectơ đối nhau nên $%s \cdot %s = -OA^2 = -\dfrac{%d}{4} = %s$."
                  % (_vt("O", "A"), _vt("O", "C"), _vt("O", "A"), _vt("O", "C"), d2, _xx4(-d2 / 4.0)))
        hoi_b = (r"Với điểm $M$ thay đổi, tìm giá trị nhỏ nhất của $T = %s \cdot %s + %s \cdot %s$. "
                 r"Giá trị đó đạt được khi $M$ ở vị trí nào?"
                 % (_vt("M", "A"), _vt("M", "C"), _vt("M", "B"), _vt("M", "D")))
        giai_b = (r"Chèn $O$: $%s \cdot %s = (%s + %s)(%s + %s) = MO^2 + %s\cdot(%s + %s) + %s \cdot %s = MO^2 - \dfrac{%d}{4}$."
                  % (_vt("M", "A"), _vt("M", "C"), _vt("M", "O"), _vt("O", "A"), _vt("M", "O"), _vt("O", "C"),
                     _vt("M", "O"), _vt("O", "A"), _vt("O", "C"), _vt("O", "A"), _vt("O", "C"), d2) + "\\\\\n"
                  r"Tương tự $%s \cdot %s = MO^2 - \dfrac{%d}{4}$ (vì $OB = OD = \dfrac{%d}{2}$)." % (
                      _vt("M", "B"), _vt("M", "D"), d2, d) + "\\\\\n"
                  r"Vậy $T = 2MO^2 - \dfrac{%d}{2} \ge %s$. Dấu ``$=$'' xảy ra khi $M \equiv O$. Vậy $T_{\min} = %s$ khi $M$ là tâm $O$."
                  % (d2, _xx4(-d2 / 2.0), _xx4(-d2 / 2.0)))
        ds_abcd = [(hoi_a, r"%s" % _xx4(-d2 / 4.0), giai_a),
                   (hoi_b, r"T_{\min} = %s" % _xx4(-d2 / 2.0), giai_b)]
        cau += TL_answer_text(debai, ds_abcd, 0, 0, dong)
    return cau


# =====================================================================
# 22/12/2026 - hai dang lay tu de CK1 Toan 10 (ma tran 1.1, chung toan khoi): TF_F, VD061_TL_B
# CLAUDE THEM 22/12/2026 - co Lan duyet lai.
# =====================================================================
# Hình chữ nhật ABCD: AB = p, AD = q. Vectơ viết theo cơ sở (AB, AD) bằng phân số chính xác.
_TFF_P = {"A": (0, 0), "B": (1, 0), "C": (1, 1), "D": (0, 1), "O": (_FrD(1, 2), _FrD(1, 2))}
# (cạnh chứa trung điểm M, toạ độ M, cạnh đáy XY của tam giác MXY, chữ số chỉ cạnh vuông góc với đáy: 0 = AB, 1 = AD, cạnh chứa N)
_TFF_CANH = [("BC", (1, _FrD(1, 2)), "AD", 0, "CD"), ("CD", (_FrD(1, 2), 1), "AB", 1, "BC")]
_TFF_KT = [(4, 2), (6, 4), (8, 4), (8, 6), (9, 6), (10, 8), (12, 6), (12, 8), (4, 5), (6, 8), (6, 9), (8, 10), (4, 8), (10, 12)]


def _tff_v(P, w):
    return (_FrD(P[w[1]][0] - P[w[0]][0]), _FrD(P[w[1]][1] - P[w[0]][1]))


def _tff_cung_phuong(P, diem, ngoai=()):
    r"""Các phát biểu $\vec u = k\vec w$ với $u$, $w$ nối các điểm thẳng hàng trong `diem` (thêm các đoạn song song `ngoai`)."""
    vt = [(x, y) for x in diem for y in diem if x != y] + list(ngoai)
    ds = []
    for u in vt:
        for w in vt:
            if set(u) == set(w):
                continue
            U, W = _tff_v(P, u), _tff_v(P, w)
            k = U[0] / W[0] if W[0] != 0 else U[1] / W[1]
            dau = u if abs(k) >= 1 else w
            cuoi = w if abs(k) >= 1 else u
            lan = abs(k) if abs(k) >= 1 else 1 / abs(k)
            ly = (r"$%s$ và $%s$ %s hướng, $%s%s=%s%s%s$ nên $%s=%s$."
                  % (_tfd_vt(u), _tfd_vt(w), "cùng" if k > 0 else "ngược", dau[0], dau[1], "" if lan == 1 else "%d" % lan, cuoi[0], cuoi[1],
                     _tfd_vt(u), _tfd_hs(k, _tfd_vt(w))))
            ds.append(_tfd_dong("$%s=%s$" % (_tfd_vt(u), _tfd_hs(k, _tfd_vt(w))), True, ly))
            for kk in {-k, 1 / k, -1 / k} - {k}:
                ds.append(_tfd_dong("$%s=%s$" % (_tfd_vt(u), _tfd_hs(kk, _tfd_vt(w))), False, ly, 1 if kk == -k else 83))
    return ds


def _tff_trung_diem(P, bo):
    r"""Hệ thức trung điểm: $\vec{IX}+\vec{IY}=\vec 0$ và $\vec{SX}+\vec{SY}=2\vec{SI}$ (I là trung điểm XY, S là điểm khác)."""
    ds = []
    for I, X, Y, cac_S in bo:
        ly0 = r"$%s$ là trung điểm của $%s%s$ nên $%s+%s=\vec 0$." % (I, X, Y, _tfd_vt((I, X)), _tfd_vt((I, Y)))
        ds.append(_tfd_dong(r"$%s+%s=\vec 0$" % (_tfd_vt((I, X)), _tfd_vt((I, Y))), True, ly0))
        ds.append(_tfd_dong(r"$%s=%s$" % (_tfd_vt((I, X)), _tfd_vt((I, Y))), False, ly0 + r" Hai vectơ này đối nhau, không bằng nhau.", 3))
        for S in cac_S:
            ve = r"%s+%s" % (_tfd_vt((S, X)), _tfd_vt((S, Y)))
            ly = r"$%s$ là trung điểm của $%s%s$ nên $%s=2%s$." % (I, X, Y, ve, _tfd_vt((S, I)))
            ds.append(_tfd_dong("$%s=2%s$" % (ve, _tfd_vt((S, I))), True, ly))
            for sai in (_tfd_vt((S, I)), "2" + _tfd_vt((I, S))):
                ds.append(_tfd_dong("$%s=%s$" % (ve, sai), False, ly, 2 if sai[0] != "2" else 80))
    return ds


def _tff_tich(P, p, q):
    r"""b) TH: $\vec u\cdot\vec w$, $u$ là vectơ cạnh, $w$ là vectơ đường chéo hoặc nối đỉnh với M; phân tích $w$ theo hai cạnh vuông góc."""
    ds = []
    canh = {("A", "B"): 0, ("B", "A"): 0, ("D", "C"): 0, ("C", "D"): 0, ("A", "D"): 1, ("D", "A"): 1, ("B", "C"): 1, ("C", "B"): 1}
    ten = [r"\overrightarrow{AB}", r"\overrightarrow{AD}"]
    dai = (p, q)
    for u, i in canh.items():
        for cuoi in "ABCDOM":
            w = (u[0], cuoi)
            if cuoi == u[0]:
                continue
            U, W = _tff_v(P, u), _tff_v(P, w)
            if W[0] == 0 or W[1] == 0:
                continue                                    # w cùng phương với một cạnh: quá dễ
            t = U[i] * W[i] * dai[i] ** 2
            t2 = W[1 - i] * dai[1 - i] ** 2                 # nhầm sang cạnh kia
            tich = _FrD(dai[i] ** 2) * (W[0] ** 2 * p * p + W[1] ** 2 * q * q)      # quên nhân cos
            if t.denominator != 1 or tich.denominator not in (1, 4):
                continue
            n4 = int(4 * tich)
            phan = "%s %s %s" % (_tfd_hs(W[0], ten[0]), "+" if W[1] > 0 else "-", _tfd_hs(abs(W[1]), ten[1]))
            ly = (r"Ta có $%s=%s$ và $\overrightarrow{AB}\cdot\overrightarrow{AD}=0$ nên $%s\cdot%s=%s%s^2=%s$."
                  % (_tfd_vt(w), phan, _tfd_vt(u), _tfd_vt(w), _tfd_ka(U[i] * W[i]), "AB" if i == 0 else "AD", _tfd_so(t)))
            cau = r"$%s\cdot%s=%%s$" % (_tfd_vt(u), _tfd_vt(w))
            ds.append(_tfd_dong(cau % _tfd_so(t), True, ly))
            sai = {_tfd_so(-t), _tfd_so(t2)} | {_tfd_so(2 * t)}
            if n4 % 4 == 0:
                sai.add(_can_rut_gon4(n4 // 4))
            for s in sorted(sai - {_tfd_so(t)}):
                ds.append(_tfd_dong(cau % s, False, ly, 80 if s == _tfd_so(-t) else 1))
    return ds


def _tff_toa_do(P, p, q, ca):
    r"""c) VD: học sinh tự gắn hệ trục; góc của tam giác $MXY$, điểm $N$ trên cạnh để hai đoạn vuông góc."""
    canh_m, m, day, i, canh_n = ca
    X, Y = day
    s, t = (p, q) if i == 0 else (q, p)                    # s: cạnh vuông góc với đáy XY, t = XY
    he = (r"Chọn hệ trục $Oxy$ có gốc trùng với $A$, tia $Ox$ trùng tia $AB$, tia $Oy$ trùng tia $AD$. Khi đó "
          r"$A(0;0)$, $B(%d;0)$, $C(%d;%d)$, $D(0;%d)$, $M(%s;%s)$.\\ " % (p, p, q, q, _tfd_so(m[0] * p), _tfd_so(m[1] * q)))
    td = {k: (v[0] * p, v[1] * q) for k, v in P.items()}
    a = (td[X][0] - td["M"][0], td[X][1] - td["M"][1])
    b = (td[Y][0] - td["M"][0], td[Y][1] - td["M"][1])
    dot, mm = _tfd_dot(a, b), _tfd_dot(a, a)
    cos = _FrD(dot) / mm
    goc = r"\widehat{%sM%s}" % (X, Y)
    ly_cos = (he + r"$%s=%s$, $%s=%s$ nên $%s\cdot%s=%s$, $M%s=M%s=\sqrt{%s}$.\\ Vậy $\cos%s=\dfrac{%s\cdot%s}{M%s\cdot M%s}=%s$"
              % (_tfd_vt(("M", X)), _tfd_toa(a), _tfd_vt(("M", Y)), _tfd_toa(b), _tfd_vt(("M", X)), _tfd_vt(("M", Y)), _tfd_so(dot), X, Y,
                 _tfd_so(mm), goc, _tfd_vt(("M", X)), _tfd_vt(("M", Y)), X, Y, _tfd_so(cos)))
    ds = [_tfd_dong(r"$\cos%s=%s$" % (goc, _tfd_so(cos)), True, ly_cos + "."),
          _tfd_dong(r"Tam giác $%sM%s$ có góc $M$ là góc nhọn" % (X, Y), True, ly_cos + r" $>0$ nên góc $M$ nhọn."),
          _tfd_dong(r"Tam giác $%sM%s$ có góc $M$ là góc tù" % (X, Y), False, ly_cos + r" $>0$ nên góc $M$ nhọn.", 2)]
    s2, t2 = _FrD(s) ** 2, _FrD(t) ** 2
    for c in {(s2 - t2 / 4) / (s2 + t2), (t2 - s2 / 4) / (t2 + s2 / 4), -cos}:       # nhầm độ dài MX; nhầm hai cạnh; sai dấu
        if c not in (cos, 0) and abs(c) < 1:
            ds.append(_tfd_dong(r"$\cos%s=%s$" % (goc, _tfd_so(c)), False, ly_cos + ".", 80 if c == -cos else 90))
    # N thuộc cạnh canh_n (chung đỉnh C với cạnh chứa M), AN vuông góc với đường thẳng nối M với đỉnh còn lại của cạnh ấy
    E = "D" if canh_n == "CD" else "B"
    d = t2 / (2 * s)                                       # EN = t^2/(2s)
    CN = s - d
    N = (d, _FrD(q)) if canh_n == "CD" else (_FrD(p), d)
    em = (td["M"][0] - td[E][0], td["M"][1] - td[E][1])
    assert _tfd_dot(N, em) == 0 and 0 < d < s
    an = r"\overrightarrow{AN}=(x;%d)" % q if canh_n == "CD" else r"\overrightarrow{AN}=(%d;y)" % p
    ly_n = (he + r"$N$ thuộc cạnh $%s$ nên $%s$; $\overrightarrow{%sM}=%s$.\\ $AN\perp %sM\Leftrightarrow\overrightarrow{AN}\cdot\overrightarrow{%sM}=0$, suy ra $N%s$. Vậy $%sN=%s$, $CN=%s$."
            % (canh_n, an, E, _tfd_toa(em), E, E, _tfd_toa(N), E, _tfd_so(d), _tfd_so(CN)))
    for doan, dung, sai in ((E + "N", d, {2 * d, CN, d / 2}), ("CN", CN, {d, s - 2 * d, s - d / 2})):
        cau = r"Điểm $N$ thuộc cạnh $%s$ sao cho $AN\perp %sM$ thì $%s=%%s$" % (canh_n, E, doan)
        ds.append(_tfd_dong(cau % _tfd_so(dung), True, ly_n))
        for v in sai:
            if v != dung and 0 < v < s:
                ds.append(_tfd_dong(cau % _tfd_so(v), False, ly_n, 4 if v == (CN if dung == d else d) else 0))
    return ds


def _tff_vdc(P, p, q, ca):
    r"""d) VDC: nhiều bước, tự gắn hệ trục - giá trị nhỏ nhất của tích vô hướng khi điểm chạy trên cạnh, bán kính đường tròn ngoại tiếp,
    chân đường vuông góc."""
    canh_m, m, day, i, canh_n = ca
    X, Y = day
    s, t = (p, q) if i == 0 else (q, p)
    td = {k: (_FrD(v[0]) * p, _FrD(v[1]) * q) for k, v in P.items()}
    he = (r"Chọn hệ trục $Oxy$ có gốc trùng với $A$, tia $Ox$ trùng tia $AB$, tia $Oy$ trùng tia $AD$. Khi đó "
          r"$A(0;0)$, $B(%d;0)$, $C(%d;%d)$, $D(0;%d)$, $M(%s;%s)$.\\ " % (p, p, q, q, _tfd_so(td["M"][0]), _tfd_so(td["M"][1])))
    ds = []
    # 1) P chạy trên một cạnh, tìm giá trị nhỏ nhất của PU.PV (U, V không nằm trên cạnh đó)
    for canh, truc, hang in (("AB", 0, 0), ("CD", 0, q), ("AD", 1, 0), ("BC", 1, p)):
        for a in range(5):
            for b in range(a + 1, 6):
                U, V = "ABCDOM"[a], "ABCDOM"[b]
                u, v = td[U], td[V]
                h = (u[1 - truc] - hang) * (v[1 - truc] - hang)
                lech = (u[truc] - v[truc]) ** 2 / 4
                if h == 0 or lech == 0:
                    continue
                nn = h - lech
                giua = (u[truc] + v[truc]) / 2
                bien = "x" if truc == 0 else "y"
                toa_p = "(x;%s)" % _tfd_so(hang) if truc == 0 else "(%s;y)" % _tfd_so(hang)
                tong, tich = u[truc] + v[truc], u[truc] * v[truc] + h
                bt = "%s^2-%s%s" % (bien, _tfd_ka(tong), bien) + ("" if tich == 0 else (" + " if tich > 0 else " - ") + _tfd_so(abs(tich)))
                ly = (he + r"$P$ thuộc cạnh $%s$ nên $P%s$. Ta có $\overrightarrow{P%s}\cdot\overrightarrow{P%s}=%s=\left(%s-%s\right)^2%s%s$.\\ "
                      r"Giá trị nhỏ nhất bằng $%s$, đạt được khi $%s=%s$ (thoả mãn $P$ thuộc cạnh $%s$)."
                      % (canh, toa_p, U, V, bt, bien, _tfd_so(giua), "+" if nn >= 0 else "-", _tfd_so(abs(nn)), _tfd_so(nn), bien, _tfd_so(giua), canh))
                cau = r"Khi điểm $P$ thay đổi trên cạnh $%s$, giá trị nhỏ nhất của $\overrightarrow{P%s}\cdot\overrightarrow{P%s}$ bằng $%%s$" % (canh, U, V)
                ds.append(("min", _tfd_dong(cau % _tfd_so(nn), True, ly)))
                for sai in {h, h + lech, -lech} - {nn}:
                    ds.append(("min", _tfd_dong(cau % _tfd_so(sai), False, ly)))
    # 2) bán kính đường tròn ngoại tiếp tam giác MXY (cân tại M)
    mm = _FrD(s) ** 2 + _FrD(t) ** 2 / 4
    R = mm / (2 * s)
    ly = (he + r"Gọi $I$ là tâm đường tròn ngoại tiếp tam giác $%sM%s$. Vì $M%s=M%s$ nên $I$ thuộc đường trung trực của $%s%s$. "
          r"Giải $IM^2=I%s^2$ ta được $IM=\dfrac{M%s^2}{2\cdot%d}=\dfrac{%s}{%d}=%s$." % (X, Y, X, Y, X, Y, X, X, s, _tfd_so(mm), 2 * s, _tfd_so(R)))
    cau = r"Bán kính đường tròn ngoại tiếp tam giác $%sM%s$ bằng $%%s$" % (X, Y)
    ds.append(("R", _tfd_dong(cau % _tfd_so(R), True, ly)))
    for sai in {2 * R, mm / s / 4, _FrD(s) / 2, (_FrD(s) ** 2 + t * t) / (2 * s)} - {R}:
        ds.append(("R", _tfd_dong(cau % _tfd_so(sai), False, ly)))
    # 3) H là hình chiếu vuông góc của A trên đường thẳng EM (E là đỉnh còn lại của cạnh đáy)
    E = Y
    k = 2 * _FrD(t) ** 2 / (4 * _FrD(s) ** 2 + t * t)
    em = (td["M"][0] - td[E][0], td["M"][1] - td[E][1])
    H = (td[E][0] + k * em[0], td[E][1] + k * em[1])
    assert _tfd_dot(H, em) == 0
    ly = (he + r"$\overrightarrow{%sM}=%s$. Đặt $\overrightarrow{%sH}=k\overrightarrow{%sM}$ thì $\overrightarrow{AH}=\overrightarrow{A%s}+k\overrightarrow{%sM}$.\\ "
          r"$AH\perp %sM\Leftrightarrow\overrightarrow{A%s}\cdot\overrightarrow{%sM}+k\,%sM^2=0\Leftrightarrow%s+%sk=0\Leftrightarrow k=%s$."
          % (E, _tfd_toa(em), E, E, E, E, E, E, E, E, _tfd_so(_tfd_dot(td[E], em)), _tfd_so(_tfd_dot(em, em)), _tfd_so(k)))
    cau = r"Gọi $H$ là hình chiếu vuông góc của $A$ trên đường thẳng $%sM$ thì $\overrightarrow{%sH}=%%s$" % (E, E)
    ve = r"\overrightarrow{%sM}" % E
    ds.append(("H", _tfd_dong(cau % _tfd_hs(k, ve), True, ly)))
    for sai in {1 - k, k / 2, _FrD(t) ** 2 / (_FrD(s) ** 2 + t * t)} - {k}:
        if sai > 0:
            ds.append(("H", _tfd_dong(cau % _tfd_hs(sai, ve), False, ly)))
    # mỗi câu lấy vài phát biểu loại 1 (rất nhiều) cùng loại 2, 3 để ba loại xuất hiện ngang nhau
    ra = [x for ten, x in ds if ten != "min"]
    for co in (True, False):
        ra += random.sample([x for ten, x in ds if ten == "min" and (r"\True" in x[0]) == co], 2)
    return ra


def _tff_kho(p, q, ca):
    """Bốn kho phát biểu [(mã đơn vị, phát biểu, lời giải)], tăng dần NB, TH, VD, VDC."""
    P = dict(_TFF_P, M=ca[1])
    X, Y = ca[0]
    song = [("A", "D"), ("D", "A")] if ca[0] == "BC" else [("A", "B"), ("B", "A")]
    xa = [c for c in "ABCD" if c not in ca[0]]
    ya = _tff_cung_phuong(P, (X, Y, "M"), song) + _tff_cung_phuong(P, ("A", "O", "C")) + _tff_cung_phuong(P, ("B", "O", "D"))
    td = _tff_trung_diem(P, [("O", "A", "C", "BD"), ("O", "B", "D", "AC"), ("M", X, Y, xa + ["O"])])
    nhan = lambda ma, ds: [(ma, t, l) for t, l in ds]
    return (nhan("L10_C4_B9_NB043", ya), nhan("L10_C4_B9_TH047", td) + nhan("L10_C4_B11_TH058", _tff_tich(P, p, q)),
            nhan("L10_C4_B10_VD056", _tff_toa_do(P, p, q, ca)), nhan("L10_C4_B10_VD054", _tff_vdc(P, p, q, ca)))


def L10_C4_TF_F_01(socau, socot=1):
    r"""Đúng/Sai hình chữ nhật $ABCD$ tâm $O$, biết hai cạnh, $M$ là trung điểm của $BC$ hoặc $CD$ (đề không cho hệ trục, không có hình).
    a) NB $\vec u=k\vec v$; b) TH hệ thức trung điểm, tích vô hướng; c) VD tự gắn hệ trục: góc của tam giác, điểm $N$ để hai đoạn vuông góc;
    d) VDC giá trị nhỏ nhất của tích vô hướng, bán kính đường tròn ngoại tiếp, hình chiếu. Chân trị do Python tính.

    CLAUDE THEM 22/12/2026 - theo cau 1 Phan II de CK1 Toan 10 (co Lan chot: luyen tap kho hon thi, giu bac NB, TH, VD, VDC); co Lan duyet lai."""
    gt, cauTF = [], ""
    while len(gt) < socau:
        (p, q), ca = random.choice(_TFF_KT), random.choice(_TFF_CANH)
        s, t = (p, q) if ca[3] == 0 else (q, p)
        if t * t >= 2 * s * s or ((p, q), ca[0]) in [(g[0], g[1][0]) for g in gt] and len(gt) < 15:
            continue                                       # N phải nằm trên cạnh
        gt.append(((p, q), ca))
    for (p, q), ca in gt:
        ya, yb, yc, yd = _tff_kho(p, q, ca)
        kho = []
        for y in (ya,    # a) NB - bài 9: hai vectơ cùng phương
                  yb,    # b) TH - bài 9, 11: hệ thức trung điểm, tích vô hướng
                  yc,    # c) VD - bài 10: góc của tam giác, điểm N để hai đoạn vuông góc
                  yd):   # d) VDC - giá trị nhỏ nhất, đường tròn ngoại tiếp, hình chiếu
            dung = list({t: (ma, t, l) for ma, t, l in y if r"\True" in t}.values())
            sai = list({t: (ma, t, l) for ma, t, l in y if r"\True" not in t}.values())
            random.shuffle(dung)
            random.shuffle(sai)
            kho.append([(y_dung(ma, t), l) for ma, t, l in dung[:4]] + [(y_sai(ma, getattr(t, "khoa", 0), t), l) for ma, t, l in sai[:4]])
        debai = (r"Cho hình chữ nhật $ABCD$ có tâm $O$, $AB=%d$, $AD=%d$. Gọi $M$ là trung điểm của cạnh $%s$. "
                 r"Xét tính đúng sai của các khẳng định sau:" % (p, q, ca[0]))
        cauTF += TF_baitoan_du(debai, kho, 0, 0, socot)
    return cauTF


# ---------------- VD061_TL_B: hai lối đi vuông góc trong khu đất hình tam giác ----------------
_TLB_BC = [(r"Một công viên", r"Công viên"), (r"Một khu vườn", r"Khu vườn"), (r"Một khu du lịch sinh thái", r"Khu du lịch"),
           (r"Khuôn viên của một trường học", r"Khuôn viên")]


def _tlb_bo():
    r"""(c, b, góc A, AN): AB = c, AC = b (m), M trung điểm BC, N thuộc cạnh AC, BN vuông góc AM; AN là bội của 10."""
    ra = []
    for goc in (60, 120):
        for c in range(200, 1000, 100):
            for b in range(200, 1000, 100):
                if b == c:
                    continue
                tich = _FrD(c * b, 2 if goc == 60 else -2)
                an = _FrD(b) * (c * c + tich) / (b * b + tich) if b * b + tich != 0 else _FrD(0)
                if an.denominator == 1 and an % 10 == 0 and _FrD(3, 20) * b <= an <= _FrD(17, 20) * b:
                    ra.append((c, b, goc, int(an)))
    return ra


def _tlb_ng(n):
    """1234567 -> 1\\,234\\,567 (cách viết số nguyên lớn trong lời giải)."""
    s = "%d" % abs(n)
    k = []
    while s:
        k.insert(0, s[-3:])
        s = s[:-3]
    return ("-" if n < 0 else "") + r"\,".join(k)


def _tlb_hinh(c, b, goc, an):
    f = 5.0 / max(b, c)
    x, y = c * f * math.cos(math.radians(goc)), c * f * math.sin(math.radians(goc))
    mx, my = (x + b * f) / 2, y / 2
    return ("\\begin{tikzpicture}[line join=round,line cap=round,font=\\footnotesize]\n"
            "\\coordinate (A) at (0,0); \\coordinate (C) at (%.2f,0); \\coordinate (B) at (%.2f,%.2f);\n"
            "\\coordinate (M) at (%.2f,%.2f); \\coordinate (N) at (%.2f,0);\n"
            "\\draw (A)--(B)--(C)--cycle (A)--(M) (B)--(N);\n"
            "\\foreach \\P/\\g in {A/below,B/above,C/below,M/above right,N/below} \\fill (\\P) circle (1.3pt) node[\\g] {$\\P$};\n"
            "\\end{tikzpicture}" % (b * f, x, y, mx, my, an * f))


def _tlb_chung(c, b, goc):
    """Đoạn lời giải tính AB.AC và AM."""
    t = c * b // 2 * (1 if goc == 60 else -1)
    am4 = c * c + b * b + 2 * t
    assert am4 % 4 == 0
    am2 = am4 // 4
    am = math.sqrt(am2)
    giai = (r"$\overrightarrow{AB}\cdot\overrightarrow{AC}=%d\cdot%d\cdot\cos%d^\circ=%s$.\\ " % (c, b, goc, _tlb_ng(t)) +
            r"$M$ là trung điểm của $BC$ nên $\overrightarrow{AM}=\dfrac{1}{2}\left(\overrightarrow{AB}+\overrightarrow{AC}\right)$.\\ "
            r"$AM^2=\dfrac{1}{4}\left(AB^2+AC^2+2\overrightarrow{AB}\cdot\overrightarrow{AC}\right)=%s$, suy ra $AM=%s%s$ (m)."
            % (_tlb_ng(am2), _can_rut_gon4(am2), "" if math.isqrt(am2) ** 2 == am2 else r"\approx%d" % round(am)))
    return t, am, giai


def _tlb_chon(socau, dk=lambda *a: True):
    bo = [w for w in _tlb_bo() if dk(*w)]
    ra = random.sample(bo, min(socau, len(bo)))
    while len(ra) < socau:
        ra.append(random.choice(bo))
    return ra


def _tlb_xa(x):
    return abs(x - math.floor(x) - 0.5) > 0.06


def L10_C4_B11_VD061_TL_B_01(socau, dong=1):
    r"""Tự luận thực tế: khu đất hình tam giác $ABC$ biết $AB$, $AC$, góc $A$; $M$ là trung điểm $BC$. a) tính lối đi $AM$;
    b) tìm $N$ trên cạnh $AC$ để $BN\perp AM$ (tính $AN$).

    CLAUDE THEM 22/12/2026 - theo bai 2 tu luan de CK1 Toan 10 (muc VD, phuc hop); co Lan duyet lai."""
    cau = ""
    for c, b, goc, an in _tlb_chon(socau, lambda c, b, g, n: _tlb_xa(_tlb_chung(c, b, g)[1])):
        t, am, giai_a = _tlb_chung(c, b, goc)
        dan, ten = random.choice(_TLB_BC)
        debai = (r"%s có dạng hình tam giác $ABC$ với $AB=%d$ m, $AC=%d$ m và $\widehat{BAC}=%d^\circ$. %s đã có một lối đi thẳng $AM$ với $M$ "
                 r"là trung điểm của $BC$. Người ta muốn làm thêm một lối đi thẳng từ $B$ đến điểm $N$ trên cạnh $AC$ sao cho hai lối đi $BN$ và $AM$ vuông góc với nhau."
                 % (dan, c, b, goc, ten))
        k = _FrD(an, b)
        giai_b = (r"$N$ thuộc cạnh $AC$ nên $\overrightarrow{AN}=k\overrightarrow{AC}$ với $0\le k\le1$, suy ra $\overrightarrow{BN}=k\overrightarrow{AC}-\overrightarrow{AB}$.\\ "
                  r"$BN\perp AM\Leftrightarrow\left(k\overrightarrow{AC}-\overrightarrow{AB}\right)\cdot\left(\overrightarrow{AB}+\overrightarrow{AC}\right)=0"
                  r"\Leftrightarrow k\left(\overrightarrow{AB}\cdot\overrightarrow{AC}+AC^2\right)=AB^2+\overrightarrow{AB}\cdot\overrightarrow{AC}$.\\ "
                  r"Hay $%s\,k=%s$, do đó $k=%s$ (thoả mãn). Vậy $AN=%s\cdot%d=%d$ (m)."
                  % (_tlb_ng(t + b * b), _tlb_ng(c * c + t), _tfd_so(k), _tfd_so(k), b, an))
        ds = [(r"Tính độ dài lối đi $AM$ (làm tròn kết quả đến hàng đơn vị của mét).", r"%d" % round(am), giai_a),
              (r"Điểm $N$ phải cách $A$ bao nhiêu mét?", r"%d" % an, giai_b)]
        cau += TL_answer_text(debai, ds, 0, _tlb_hinh(c, b, goc, an), dong)
    return cau


def L10_C4_B11_VD061_TL_B_02(socau, dong=1):
    r"""Biến thể 02 (hỏi ngược): cho sẵn $AN$. a) chứng minh $BN\perp AM$; b) tính độ dài lối đi $BN$.

    CLAUDE THEM 22/12/2026 - co Lan duyet lai."""
    def bn2(c, b, goc, an):
        return c * c + an * an - (1 if goc == 60 else -1) * c * an
    cau = ""
    for c, b, goc, an in _tlb_chon(socau, lambda *w: _tlb_xa(math.sqrt(bn2(*w)))):
        t = c * b // 2 * (1 if goc == 60 else -1)
        k, w2 = _FrD(an, b), bn2(c, b, goc, an)
        dan, ten = random.choice(_TLB_BC)
        debai = (r"%s có dạng hình tam giác $ABC$ với $AB=%d$ m, $AC=%d$ m và $\widehat{BAC}=%d^\circ$. %s có hai lối đi thẳng: lối đi $AM$ với $M$ "
                 r"là trung điểm của $BC$ và lối đi $BN$ với $N$ thuộc cạnh $AC$, $AN=%d$ m." % (dan, c, b, goc, ten, an))
        giai_a = (r"$\overrightarrow{AB}\cdot\overrightarrow{AC}=%d\cdot%d\cdot\cos%d^\circ=%s$.\\ " % (c, b, goc, _tlb_ng(t)) +
                  r"$\overrightarrow{AM}=\dfrac{1}{2}\left(\overrightarrow{AB}+\overrightarrow{AC}\right)$; $\overrightarrow{BN}=\overrightarrow{AN}-\overrightarrow{AB}=%s\overrightarrow{AC}-\overrightarrow{AB}$.\\ "
                  r"$2\overrightarrow{AM}\cdot\overrightarrow{BN}=%s\left(\overrightarrow{AB}\cdot\overrightarrow{AC}+AC^2\right)-AB^2-\overrightarrow{AB}\cdot\overrightarrow{AC}=%s-%s=0$. Vậy $BN\perp AM$."
                  % (_tfd_so(k), _tfd_so(k), _tlb_ng(int(k * (t + b * b))), _tlb_ng(c * c + t)))
        giai_b = (r"$BN^2=\left(\overrightarrow{AN}-\overrightarrow{AB}\right)^2=AN^2+AB^2-2AN\cdot AB\cdot\cos%d^\circ=%s$.\\ Vậy $BN=%s%s$ (m)."
                  % (goc, _tlb_ng(w2), _can_rut_gon4(w2), "" if math.isqrt(w2) ** 2 == w2 else r"\approx%d" % round(math.sqrt(w2))))
        ds = [(r"Chứng minh rằng hai lối đi $AM$ và $BN$ vuông góc với nhau.", r"\overrightarrow{AM}\cdot\overrightarrow{BN}=0", giai_a),
              (r"Tính độ dài lối đi $BN$ (làm tròn kết quả đến hàng đơn vị của mét).", r"%d" % round(math.sqrt(w2)), giai_b)]
        cau += TL_answer_text(debai, ds, 0, _tlb_hinh(c, b, goc, an), dong)
    return cau


# ----- MÃ LỖI (cô Lan 29/12/2026): xem gan_ma.py, bảng data/ma_loi/L10_C4.json -----
gan_ma.ap_dung(globals(), r"^L10_C4_.*_\d\d$")


# ----- CLAUDE 29/12/2026 (co Lan): doi cau dan ngau nhien ngay trong ID, xem cach_hoi_chung.py -----
from cach_hoi_chung import ap_dung_chung

ap_dung_chung(globals(), r"^L10_C4_.*_\d\d$")
