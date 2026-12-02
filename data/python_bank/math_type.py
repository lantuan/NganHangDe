import random
from sympy import symbols, S, pi, sqrt, diff, integrate,sin,cos,gamma,simplify,latex,expand,apart,gcd,log,vector
from sympy.physics.vector import vlatex
from sympy.abc import x, y, z
from sympy import*
import os,codecs,re
from sympy.solvers.solveset import linsolve #Giải hệ phương trình tuyến tính


# #########====================================================
TF_dothi_khong=lambda debai,text_choice,giai:f'''\\begin{{ex}}%%[?]\n{debai}\n{text_choice}\n\\loigiai{{\n\\begin{{itemchoice}}\n\\itemch {giai[0]}\n\\itemch {giai[1]}\n\\itemch {giai[2]}\n\\itemch {giai[3]}\n\\end{{itemchoice}}\n}}\n\\end{{ex}}\n'''
TF_dothi_giai=lambda debai,text_choice,giai,dothi_giai:f'''\\begin{{ex}}%%[?]\n{debai}\n{text_choice}\n\\loigiai{{\n\\immini[thm]{{\n\\begin{{itemchoice}}\n\\itemch {giai[0]}\n\\itemch {giai[1]}\n\\itemch {giai[2]}\n\\itemch {giai[3]}\n\\end{{itemchoice}}\n}}\n{{\n{dothi_giai}\n}}\n}}\n\\end{{ex}}\n'''
TF_dothi_de=lambda debai,text_choice,giai,dothi_de:f'''\\begin{{ex}}%%[?]\n\\immini[thm]{{\n{debai}\n{text_choice}\n}}{{\n{dothi_de}\n}}\n\\loigiai{{\n\\begin{{itemchoice}}\t\n\\itemch {giai[0]}\t\n\\itemch {giai[1]}\t\n\\itemch {giai[2]}\t\n\\itemch {giai[3]}\n\\end{{itemchoice}}\n}}\n\\end{{ex}}\n'''
TF_dothi_de_giai=lambda debai,text_choice,giai,dothi_de,dothi_giai:f'''\\begin{{ex}}%%[?]\n\\immini[thm]{{\n{debai}\n{text_choice}\n}}{{\n{dothi_de}\n}}\n\\loigiai{{\n\\immini[thm]{{\n\\begin{{itemchoice}}\n\\itemch {giai[0]}\n\\itemch {giai[1]}\n\\itemch {giai[2]}\n\\itemch {giai[3]}\n\\end{{itemchoice}}\n}}\n{{\n{dothi_giai}\n}}\n}}\n\\end{{ex}}\n'''
# ##############################################
def phatbieu_giai(ds_abcd,socot):###Dùng cho câu TRUE FALSE mà đồ thị thay đổi nét vẽ, phối hợp với hàm TF_baitoan
	cau_a,cau_b,cau_c,cau_d=[random.choice(ds_abcd[i]) for i in range(len(ds_abcd))]
	while "True" not in cau_a[0] and "True" not in cau_b[0] and "True" not in cau_c[0] and "True" not in cau_d[0]:
		cau_a,cau_b,cau_c,cau_d=[random.choice(ds_abcd[i]) for i in range(len(ds_abcd))]
	cau=[cau_a[0],cau_b[0],cau_c[0],cau_d[0]]
	# SUA: \choiceTFn[N] KHONG TON TAI trong data/config/ex_test.sty (chi co
	# \choiceTFt duoc dinh nghia that su) - dung \choiceTFn lam LaTeX bo qua
	# lenh khong xac dinh roi in cac khoi {...} thanh 1 doan van chay lien,
	# mat het dinh dang Dung/Sai khi xuat PDF (socot mac dinh la 4 nen loi
	# nay xay ra o TAT CA cau TF khi ra PDF - xem 16_CHANGELOG Version 2.27).
	# Luon dung \choiceTFt (macro duy nhat co that), bo tham so socot cu.
	text_choice='\\choiceTFt'
	for i in range(len(cau)):
		text_choice=text_choice+cau[i]+"\n"
	giai=[cau_a[1],cau_b[1],cau_c[1],cau_d[1]]
	return text_choice,giai
# ####===Đồ thị nào không có thì nhập số 0
TF_baitoan=lambda debai,text_choice,giai,dothi_de,dothi_giai:TF_dothi_khong(debai,text_choice,giai) if (dothi_de==0 and dothi_giai==0) else TF_dothi_de(debai,text_choice,giai,dothi_de) if (dothi_de!=0 and dothi_giai==0) else TF_dothi_giai(debai,text_choice,giai,dothi_giai) if (dothi_de==0 and dothi_giai!=0) else TF_dothi_de_giai(debai,text_choice,giai,dothi_de,dothi_giai)
# ======================================================
# Dùng def này cho bài toán không có đồ thị hoặc đồ thị giữ nguyên (không đổi nét vẽ).
# ####===Đồ thị nào không có thì nhập số 0
def TF_baitoan_du(debai,ds_abcd,dothi_de,dothi_giai,socot):
	cau_a,cau_b,cau_c,cau_d=[random.choice(ds_abcd[i]) for i in range(len(ds_abcd))]
	while "True" not in cau_a[0] and "True" not in cau_b[0] and "True" not in cau_c[0] and "True" not in cau_d[0]:
		cau_a,cau_b,cau_c,cau_d=[random.choice(ds_abcd[i]) for i in range(len(ds_abcd))]
	cau=[cau_a[0],cau_b[0],cau_c[0],cau_d[0]]
	# SUA: \choiceTFn[N] KHONG TON TAI trong data/config/ex_test.sty (chi co
	# \choiceTFt duoc dinh nghia that su) - dung \choiceTFn lam LaTeX bo qua
	# lenh khong xac dinh roi in cac khoi {...} thanh 1 doan van chay lien,
	# mat het dinh dang Dung/Sai khi xuat PDF (socot mac dinh la 4 nen loi
	# nay xay ra o TAT CA cau TF khi ra PDF - xem 16_CHANGELOG Version 2.27).
	# Luon dung \choiceTFt (macro duy nhat co that), bo tham so socot cu.
	text_choice='\\choiceTFt'
	for i in range(len(cau)):
		text_choice=text_choice+cau[i]+"\n"
	giai=[cau_a[1],cau_b[1],cau_c[1],cau_d[1]]
	return TF_dothi_khong(debai,text_choice,giai) if (dothi_de==0 and dothi_giai==0) else TF_dothi_de(debai,text_choice,giai,dothi_de) if (dothi_de!=0 and dothi_giai==0) else TF_dothi_giai(debai,text_choice,giai,dothi_giai) if (dothi_de==0 and dothi_giai!=0) else TF_dothi_de_giai(debai,text_choice,giai,dothi_de,dothi_giai)
# ===========================================================================================
# QUY ƯỚC BẮT BUỘC VỀ LOẠI CÂU (chốt 27/09/2026)
#
#   Trả lời ngắn (TLN, dang=2 hoặc 3): MỘT câu hỏi -> MỘT đáp án.
#                                      KHÔNG được chia ý a), b).
#   Tự luận (TL):                      phải có TỪ HAI Ý trở lên.
#
# Hai hàm dưới đây chặn ngay lúc viết hàm sinh câu hỏi, để không lọt vào đề.
# Tầng khoá thứ hai nằm ở app/services/generator_service.py, kiểm theo TÊN HÀM
# (có _SA_ hay _TL_) nên dù ai viết kiểu gì cũng không lách được.
# ===========================================================================================
class CauHongError(ValueError):
	"""Cau sinh ra khong dung duoc - bo rap de se BAO THIEU chu khong vo de.

	Moi loi "cau nay hong nhung de van phai ra" deu ke thua lop nay, de
	exam_assembler_service chi phai bat MOT loai loi.
	"""


class LoaiCauSaiError(CauHongError):
	"""Câu sinh ra không đúng loại mà TÊN HÀM đã hứa.

	Kế thừa ValueError để hàm cũ nào đang bắt ValueError vẫn bắt được, nhưng
	có tên riêng để lúc ra đề phân biệt được: đây là câu SAI LOẠI (bỏ qua,
	báo thiếu) chứ không phải hàm tính toán bị lỗi số liệu (phải dừng).
	"""


def _khoa_loai_cau_TLN(debai, dang):
	"""Chặn câu trả lời ngắn bị chia ý a), b)."""
	if dang not in (2, 3):
		return
	dau_hieu = ("\\begin{listEX}", "\\item ", "\\SA[")
	for d in dau_hieu:
		if d in str(debai):
			raise LoaiCauSaiError(
				"Câu TRẢ LỜI NGẮN không được chia ý a), b): đề bài đang chứa %r. "
				"Một câu trả lời ngắn chỉ có MỘT câu hỏi và MỘT đáp án. "
				"Muốn nhiều ý thì viết thành câu TỰ LUẬN (tên hàm có _TL_)." % d)


def _khoa_loai_cau_TL(ds_abcd):
	"""Chặn câu tự luận chỉ có một ý."""
	if len(ds_abcd) < 2:
		raise LoaiCauSaiError(
			"Câu TỰ LUẬN phải có từ HAI ý trở lên, đang chỉ có %d ý. "
			"Nếu chỉ hỏi một ý thì đó là câu TRẢ LỜI NGẮN (tên hàm có _SA_)."
			% len(ds_abcd))


# ===========================================================================================
# Hàm này dùng cho câu MC_SA mà đáp số là hằng số
# Nếu không có đồ thị thì tại vị trí đồ thị nhập số 0
class NhieuTrungError(CauHongError):
	"""Ba phuong an nhieu khong tao noi bon lua chon khac nhau."""


# ===========================================================================================
# KHÓA LỖI (02/12/2026 - docs/31_YEU_CAU_MA_LOI.md). CLAUDE THEM 02/12/2026 - cô Lan duyệt lại.
# Mỗi phương án nhiễu có thể mang một MÃ LỖI SỐ (2 chữ số) mô tả bản chất lỗi học sinh mắc khi chọn nó.
# Mã đầy đủ = <mã năng lực CÓ mức độ>.<NN>, vd L10_C4_B7_TH037.01. Đánh số 01, 02, ... RIÊNG cho từng đơn vị kiến thức
# (sang đơn vị mới đếm lại từ 01). 00 = sai chưa xác định (hệ thống tự gán), 99 = bỏ trống (hệ thống tự gán).
# Cách viết (tương thích ngược - nhiễu không có mã vẫn chạy như cũ):
#     nh = [loi(1, "$7$"), loi(2, "$1$"), "$5$"]            # str có kèm mã lỗi 01, 02
#     nh = [("$7$", 1), ...]                                 # hoặc cặp (giá_trị, mã)
# Với câu Đúng/Sai: xem y_dung()/y_sai() bên dưới. gan_loi(NN, khối) là bản cũ chỉ ghi NN (không mang đơn vị).
# Mã ghi vào LaTeX bằng macro RỖNG \khoaloi{} (MC, TF) và \khoaloiSA{giá trị}{mã} (trả lời ngắn): không in ra
# PDF/Word/web (xem data/config/ex_test.sty). Mã đi theo CHÍNH phương án nhiễu nên không lệch khi xáo chữ A/B/C/D.
_KHOA_LOI_RE = re.compile(r"^\d{2}$")
_MA_NANG_LUC_RE = re.compile(r"^L\d+_C\d+_B\d+_(?:NB|TH|VDC|VD)\d+[A-Z]?$")


class NhieuLoi(str):
	"""Chuỗi phương án nhiễu kèm khóa lỗi. So sánh/băm/in y hệt str thường nên code cũ không đổi."""
	khoa = None


def _kiem_khoa(khoa):
	"""Chuẩn hóa mã lỗi về chuỗi 2 chữ số 01..98 (nhận int hoặc '01'). 00 và 99 do hệ thống tự gán."""
	if isinstance(khoa, int) and not isinstance(khoa, bool):
		khoa = "%02d" % khoa
	if not isinstance(khoa, str) or not _KHOA_LOI_RE.match(khoa) or khoa in ("00", "99"):
		raise CauHongError(
			"Ma loi %r khong hop le: phai la so 01..98 (2 chu so, dem rieng tung don vi kien thuc); "
			"00 (sai chua xac dinh) va 99 (bo trong) do he thong tu gan, khong dung lam ma nhieu." % (khoa,))
	return khoa


def loi(khoa, gia_tri):
	"""Gắn khóa lỗi cho một phương án nhiễu. Trả về str (lớp con) dùng thay chuỗi thường."""
	x = NhieuLoi(gia_tri)
	x.khoa = _kiem_khoa(khoa)
	return x


def gan_loi(khoa, khoi_tf):
	r"""Câu Đúng/Sai: gắn khóa lỗi vào ý SAI. khoi_tf dạng '{nội dung}'. Ý đúng (\True) không được gắn khóa."""
	khoa = _kiem_khoa(khoa)
	t = str(khoi_tf)
	if not t.lstrip().startswith("{"):
		raise CauHongError("gan_loi: khoi Dung/Sai phai bat dau bang '{', dang la %r" % t[:30])
	if "\\True" in t:
		raise CauHongError("gan_loi: y DUNG (\\True) khong co khoa loi, chi y SAI moi gan: %r" % t[:40])
	i = t.index("{") + 1
	return t[:i] + "\\khoaloi{%s} " % khoa + t[i:]


def _kiem_ma_nang_luc(mnl):
	if not isinstance(mnl, str) or not _MA_NANG_LUC_RE.match(mnl):
		raise CauHongError(
			"Ma nang luc %r khong dung khuon L<lop>_C<chuong>_B<bai>_<NB|TH|VD|VDC><so don vi> "
			"(vd L10_C4_B7_TH037). Don vi kien thuc phai co that trong curriculum; muc co the la bat ky." % (mnl,))
	return mnl


def _chen_dau_y(khoi_tf, macro, ten_ham):
	t = str(khoi_tf)
	if not t.lstrip().startswith("{"):
		raise CauHongError("%s: khoi Dung/Sai phai bat dau bang '{', dang la %r" % (ten_ham, t[:30]))
	i = t.index("{") + 1
	return t[:i] + "\\khoaloi{%s} " % macro + t[i:]


def y_dung(ma_nang_luc, khoi_tf):
	r"""Câu Đúng/Sai: ý ĐÚNG, gắn đơn vị + mức của ý (vd 'L10_C4_B7_TH037'). Phải chứa \True.
	Ý đúng không có mã lỗi nhưng vẫn mang đơn vị để biết HS làm tốt phần nào."""
	if "\\True" not in str(khoi_tf):
		raise CauHongError("y_dung: y DUNG phai chua \\True: %r" % str(khoi_tf)[:40])
	return _chen_dau_y(khoi_tf, _kiem_ma_nang_luc(ma_nang_luc), "y_dung")


def y_sai(ma_nang_luc, ma_loi_nn, khoi_tf):
	r"""Câu Đúng/Sai: ý SAI, gắn đơn vị + mức của ý và mã lỗi NN của đơn vị đó (HS tin ý này đúng thì mắc lỗi NN).
	Ghi vào LaTeX dạng \khoaloi{<mã năng lực>.<NN>}. NN=0 cho 'chưa xác định' (ghi 00)."""
	if "\\True" in str(khoi_tf):
		raise CauHongError("y_sai: y SAI khong duoc chua \\True: %r" % str(khoi_tf)[:40])
	mnl = _kiem_ma_nang_luc(ma_nang_luc)
	nn = "00" if ma_loi_nn in (0, "0", "00") else _kiem_khoa(ma_loi_nn)
	return _chen_dau_y(khoi_tf, "%s.%s" % (mnl, nn), "y_sai")


def _chuan_nhieu(x):
	"""Chuẩn hóa một nhiễu về str/NhieuLoi: chấp nhận cặp (giá_trị, khóa)."""
	if isinstance(x, tuple) and len(x) == 2:
		return loi(x[1], x[0])
	return x


def _khoa_cua(x):
	return getattr(x, "khoa", None)


def _dau_khoa(x):
	"""Chuỗi macro ẩn đặt đầu phương án nhiễu ('' nếu nhiễu không có khóa)."""
	k = _khoa_cua(x)
	return "\\khoaloi{%s} " % k if k else ""


def _dong_khoa_SA(nhieuda):
	"""Các dòng ẩn \\khoaloiSA{giá trị}{khóa} cho câu trả lời ngắn (rỗng nếu không nhiễu nào có khóa)."""
	return "".join("\n\\khoaloiSA{%s}{%s}" % (str(x).strip().strip("$").strip(), _khoa_cua(x))
	               for x in nhieuda if _khoa_cua(x))


def _chon_ba_nhieu(dapso, dsnhieu):
	"""Rut ba phuong an nhieu sao cho BON lua chon doi mot khac nhau.

	Truoc day cho nay la `while ... : random.sample(...)` khong co loi thoat.
	Neu nguoi viet ham dua vao mot danh sach chi co ba phan tu ma trong do co
	hai phan tu trung nhau (hoac trung dap so) thi random.sample luon tra ve
	dung ba phan tu ay - vong lap QUAY MAI KHONG DUNG, treo ca lan ra de.
	Gap that ngay 28/09/2026 o ham K10_3_3_1_1_H (treo 4/5 lan).

	Nay: thu mot so lan co han, khong duoc thi bao loi ro rang de nguoi viet
	ham sua danh sach nhieu, con hon de he thong treo im lim.

	02/12/2026: nhieu co the mang KHOA LOI (xem loi()). Hai nhieu trung gia tri thi giu mot cai,
	uu tien cai CO khoa. Thu tu/so lan goi random giu nguyen nhu truoc.
	"""
	rieng = []
	for x in dsnhieu:
		x = _chuan_nhieu(x)
		if x == dapso:
			continue
		if x not in rieng:
			rieng.append(x)
		else:
			i = rieng.index(x)
			if _khoa_cua(rieng[i]) is None and _khoa_cua(x) is not None:
				rieng[i] = x
	if len(rieng) < 3:
		raise NhieuTrungError(
			"Can BA phuong an nhieu khac nhau va khac dap so, nhung chi lap "
			"duoc %d. Dap so: %r. Danh sach nhieu dua vao: %r"
			% (len(rieng), dapso, list(dsnhieu)))
	return random.sample(rieng, 3)


def MC_SA_answer_const(debai,dapso,dsnhieu,giai,dothi_de,dothi_giai,dang):
	_khoa_loai_cau_TLN(debai,dang)
	nhieuda=_chon_ba_nhieu(dapso,dsnhieu)
	ketqua=f"{{\\True ${dapso}$}}\n"
	nhieu1=f"{{{_dau_khoa(nhieuda[0])}$ {nhieuda[0]}$}}\n"
	nhieu2=f"{{{_dau_khoa(nhieuda[1])}${nhieuda[1]}$}}\n"
	nhieu3=f"{{{_dau_khoa(nhieuda[2])}${nhieuda[2]}$}}\n"
	# Đảo đáp án trắc nghiệm
	list_choice=[ketqua,nhieu1,nhieu2,nhieu3]
	random.shuffle(list_choice)
	text_choice='\\choice'
	for i in range(len(list_choice)):
		text_choice=text_choice+list_choice[i]
	text_choice=text_choice if dang==1 else ''
	TLngan=f"\\shortans[7]{ketqua}" if dang==3 else f"\\shortans{ketqua}" if dang==2 else ""
	TLngan=TLngan.replace("\\True","")
	if TLngan:
		TLngan+=_dong_khoa_SA(nhieuda)
	MC_SA_dothi_khong=f'''\\begin{{ex}}%%[?]\n{debai}\n{text_choice}\n{TLngan}\n\\loigiai{{\n{giai}\n}}\n\\end{{ex}}\n'''
	MC_SA_dothi_de=f'''\\begin{{ex}}%%[?]\n\\immini{{\n{debai}}}\n{{{dothi_de}}}\n{text_choice}\n{TLngan}\n\\loigiai{{\n{giai}\n}}\n\\end{{ex}}\n'''
	MC_SA_dothi_giai=f'''\\begin{{ex}}%%[?]\n{debai}\n{text_choice}\n{TLngan}\n\\loigiai{{\n\\immini{{\n{giai}}}\n{{{dothi_giai}}}\n}}\n\\end{{ex}}\n'''
	MC_SA_dothi_de_giai=f'''\\begin{{ex}}%%[?]\n\\immini{{\n{debai}}}\n{{{dothi_de}}}\n{text_choice}\n{TLngan}\n\\loigiai{{\n\\immini{{\n{giai}}}\n{{{dothi_giai}}}\n}}\n\\end{{ex}}\n'''
	return MC_SA_dothi_khong if (dothi_de==0 and dothi_giai==0) else MC_SA_dothi_de if (dothi_de!=0 and dothi_giai==0) else MC_SA_dothi_giai if (dothi_de==0 and dothi_giai!=0) else MC_SA_dothi_de_giai
# =============================================================
# Hàm này dùng cho câu MC_SA mà đáp số là dạng kí tự - Bên ham bài toán để sẵn dấu f"$đáp án $" nếu là kí hiệu toán học
# Nếu không có đồ thị thì tại vị trí đồ thị nhập số 0
def MC_SA_answer_text(debai,dapso,dsnhieu,giai,dothi_de,dothi_giai,dang):
	_khoa_loai_cau_TLN(debai,dang)
	nhieuda=_chon_ba_nhieu(dapso,dsnhieu)
	ketqua=f"{{\\True {dapso}}}\n"
	nhieu1=f"{{{_dau_khoa(nhieuda[0])}{nhieuda[0]}}}\n"
	nhieu2=f"{{{_dau_khoa(nhieuda[1])}{nhieuda[1]}}}\n"
	nhieu3=f"{{{_dau_khoa(nhieuda[2])}{nhieuda[2]}}}\n"
	# Đảo đáp án trắc nghiệm
	list_choice=[ketqua,nhieu1,nhieu2,nhieu3]
	random.shuffle(list_choice)
	text_choice='\\choice'
	for i in range(len(list_choice)):
		text_choice=text_choice+list_choice[i]
	text_choice=text_choice if dang==1 else ''
	TLngan=f"\\shortans[7]{ketqua}" if dang==3 else f"\\shortans{ketqua}" if dang==2 else ""
	TLngan=TLngan.replace("\\True","")
	if TLngan:
		TLngan+=_dong_khoa_SA(nhieuda)
	MC_SA_dothi_khong=f'''\\begin{{ex}}%%[?]\n{debai}\n{text_choice}\n{TLngan}\n\\loigiai{{\n{giai}\n}}\n\\end{{ex}}\n'''
	MC_SA_dothi_de=f'''\\begin{{ex}}%%[?]\n\\immini{{\n{debai}}}\n{{{dothi_de}}}\n{text_choice}\n{TLngan}\n\\loigiai{{\n{giai}\n}}\n\\end{{ex}}\n'''
	MC_SA_dothi_giai=f'''\\begin{{ex}}%%[?]\n{debai}\n{text_choice}\n{TLngan}\n\\loigiai{{\n\\immini{{\n{giai}}}\n{{{dothi_giai}}}\n}}\n\\end{{ex}}\n'''
	MC_SA_dothi_de_giai=f'''\\begin{{ex}}%%[?]\n\\immini{{\n{debai}}}\n{{{dothi_de}}}\n{text_choice}\n{TLngan}\n\\loigiai{{\n\\immini{{\n{giai}}}\n{{{dothi_giai}}}\n}}\n\\end{{ex}}\n'''
	return MC_SA_dothi_khong if (dothi_de==0 and dothi_giai==0) else MC_SA_dothi_de if (dothi_de!=0 and dothi_giai==0) else MC_SA_dothi_giai if (dothi_de==0 and dothi_giai!=0) else MC_SA_dothi_de_giai
# #########====================================================

def TL_answer_const(debai,ds_abcd,dothi_de,dothi_giai,dong):##
	_khoa_loai_cau_TL(ds_abcd)
	hoi_item=f"\\begin{{listEX}}[{dong}]\n"
	for j in range(len(ds_abcd)):
		hoi_item+=f"\\item {ds_abcd[j][0]} \\SA[4]{{${vlatex(ds_abcd[j][1])}$}}\n"
	hoi_item+=f"\\end{{listEX}}\n"
	giai_item=f"\\begin{{listEX}}[1]\n"
	for j in range(len(ds_abcd)):
		giai_item+=f"\\item {ds_abcd[j][2]}\n"
	giai_item+=f"\\end{{listEX}}\n"
	TL_dothi_not=f'''\\begin{{ex}}%%[?]\n{debai} \n{hoi_item}\n \\loigiai{{\n{giai_item}\n}}\n\\end{{ex}}\n'''
	TL_dothi_de=f'''\\begin{{ex}}%%[?]\n\\immini{{\n{debai} \n{hoi_item}\n}}{{\n{dothi_de}\n}} \\loigiai{{\n{giai_item}\n}}\n\\end{{ex}}\n'''
	TL_dothi_giai=f'''\\begin{{ex}}%%[?]\n{debai} \n{hoi_item}\n \\loigiai{{\n\\immini{{\n{giai_item}\n}}{{\n{dothi_giai}\n}}\n}}\n\\end{{ex}}\n'''
	TL_dothi_de_giai=f'''\\begin{{ex}}%%[?]\n\\immini{{\n{debai}\n{hoi_item}\n}}{{\n{dothi_de}\n}}\n \\loigiai{{\n\\immini{{\n{giai_item}\n}}{{\n{dothi_giai}\n}}\n}}\n\\end{{ex}}\n'''
	return TL_dothi_not if (dothi_de==0 and dothi_giai==0) else TL_dothi_de if (dothi_de!=0 and dothi_giai==0) else TL_dothi_giai if (dothi_de==0 and dothi_giai!=0) else TL_dothi_de_giai
# #########====================================================
def TL_answer_text(debai,ds_abcd,dothi_de,dothi_giai,dong):##
	_khoa_loai_cau_TL(ds_abcd)
	hoi_item=f"\\begin{{listEX}}[{dong}]\n"
	for j in range(len(ds_abcd)):
		hoi_item+=f"\\item {ds_abcd[j][0]} \\SA[4]{{${ds_abcd[j][1]}$}}\n"
	hoi_item+=f"\\end{{listEX}}\n"
	giai_item=f"\\begin{{listEX}}[1]\n"
	for j in range(len(ds_abcd)):
		giai_item+=f"\\item {ds_abcd[j][2]}\n"
	giai_item+=f"\\end{{listEX}}\n"
	TL_dothi_not=f'''\\begin{{ex}}%%[?]\n{debai} \n{hoi_item}\n \\loigiai{{\n{giai_item}\n}}\n\\end{{ex}}\n'''
	TL_dothi_de=f'''\\begin{{ex}}%%[?]\n\\immini{{\n{debai} \n{hoi_item}\n}}{{\n{dothi_de}\n}} \\loigiai{{\n{giai_item}\n}}\n\\end{{ex}}\n'''
	TL_dothi_giai=f'''\\begin{{ex}}%%[?]\n{debai} \n{hoi_item}\n \\loigiai{{\n\\immini{{\n{giai_item}\n}}{{\n{dothi_giai}\n}}\n}}\n\\end{{ex}}\n'''
	TL_dothi_de_giai=f'''\\begin{{ex}}%%[?]\n\\immini{{\n{debai}\n{hoi_item}\n}}{{\n{dothi_de}\n}}\n \\loigiai{{\n\\immini{{\n{giai_item}\n}}{{\n{dothi_giai}\n}}\n}}\n\\end{{ex}}\n'''
	return TL_dothi_not if (dothi_de==0 and dothi_giai==0) else TL_dothi_de if (dothi_de!=0 and dothi_giai==0) else TL_dothi_giai if (dothi_de==0 and dothi_giai!=0) else TL_dothi_de_giai
# =======================================================
