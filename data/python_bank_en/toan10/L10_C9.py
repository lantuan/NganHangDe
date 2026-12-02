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
def L10_C9_B27_TH154_MC_A_01(socau,dang=1):
	gt = []
	dem = len(gt)
	while dem < socau:
		tung_xu = np.randint(3, 5)
		SN = np.choice(["tails", "heads"])
		trang_thai = np.choice(["consecutively", "simultaneously"])

		v = [tung_xu, SN, trang_thai]
		if v not in gt:
			gt.append(v)
			dem += 1

	cauTN = ''
	for v in gt:
		tung_xu, SN, trang_thai = v[0], v[1], v[2]

		if v[2] == "consecutively":
			debai = f"""Toss a fair coin {v[0]} times consecutively. Let $E$ be the event: ``All faces are {v[1]}''. Find the probability of event $E$."""
		else:
			debai = f"""Toss {v[0]} fair coins simultaneously. Let $E$ be the event: ``All faces are {v[1]}''. Find the probability of event $E$."""

		dapso = f"""P(E)= \\dfrac{{1}}{{ { 2 ** v[0]} }}"""

		nhieu1 = f"""P(E) = \\dfrac{{1}}{{ {dc.calculate_permutations(int(v[0]),int(v[0]))}  }}"""
		nhieu2 = f"""P(E) = \\dfrac{{1}}{{ {v[0]} }}"""
		nhieu3 = f"""P(E) = \\dfrac{{1}}{{ {dc.calculate_coefficient(int(v[0]),2)} }}"""

		# Gom vào danh sách
		dsnhieu = [nhieu1, nhieu2, nhieu3]

		# Đảm bảo các phần tử trong dsnhieu là khác nhau
		i = 1
		while len(set(dsnhieu)) < len(dsnhieu):
			seen = set()
			for idx in range(len(dsnhieu)):
				if dsnhieu[idx] in seen:
					# Nếu trùng, sửa mẫu số để khác đi bằng cách cộng thêm i
					# Lấy mẫu số hiện tại từ chuỗi latex
					match = re.search(r'\{1\}\{\s*(\d+)\s*\}', dsnhieu[idx])
					if match:
						value = int(match.group(1)) + i
						dsnhieu[idx] = f"""P(E) = \\dfrac{{1}}{{ {value} }}"""
				seen.add(dsnhieu[idx])
			i += 1

		if v[2] == "consecutively":
			giai = f"""
				A coin toss has two possible outcomes: tails or heads. So when a coin is tossed ${v[0]}$ times consecutively, $n(\\Omega) = 2^{v[0]}$.\\ \\\\
				For all faces to be {v[1]}, there is only 1 case. Hence, the required probability is $P(E) = \\dfrac{{1}}{{ 2^{v[0]} }}$.
			   """
		else:
			giai = f"""
				A coin toss has two possible outcomes: tails or heads. So for ${v[0]}$ coins, $n(\\Omega) = 2^{v[0]}$.\\ \\\\
				For all faces to be {v[1]}, there is only 1 case. Hence, the required probability is $P(E) = \\dfrac{{1}}{{ 2^{v[0]} }}$.
			   """

		# Câu này không có hình vẽ nên chỉ cần gọi 1 hàm dưới đây để sinh code tex
		cauTN += MC_SA_answer_const(debai, dapso, dsnhieu, giai, 0, 0, dang)  # Đồ thị phần nào không có thì nhập 0, nếu có thì nhập tên đồ thị vào đúng vị trí của nó
	return cauTN
# ###==== Cách dùng: socau=4, dang = 0 tự luận, dạng = 1 trắc nghiệm
# print(K10_9_TN_1_H(socau,dang))
# ##############################################


# ---- Lap so tu cac chu so, chon so, xac suat tich le ----
# (tên cũ của cô: K10_9_TN_2_VD)
def L10_C9_B27_VD155_MC_A_01(socau,dang=1):
	gt = []
	dem = len(gt)
	while dem < socau:
		len_nums = np.randint(5,8)
		Nums = [1, 2, 3, 4, 5, 6, 7, 8, 9]

		while True:
			nums = random.sample(Nums, len_nums)
			num_odd = len([x for x in nums if x % 2 == 1])
			num_even = len(nums) - num_odd
			if abs(num_odd - num_even) <= 1:  # Chênh lệch giữa số lẻ và chẵn không quá 1
				break

		nums.sort()

		chu_so = np.choice(['three', "four"])
		chon = np.choice(['two', 'three'])

		lam_tron = np.choice(["tens", "hundredths"])

		v = [len_nums, nums, chu_so, chon, lam_tron]
		if v not in gt:
			gt.append(v)
			dem += 1

	cauTN = ''

	for v in gt:
		len_nums, nums, chu_so, chon, lam_tron = v[0], v[1], v[2], v[3], v[4]

		if v[2] == 'three':
			num_chu_so = 3
		else:
			num_chu_so = 4

		if v[3] == 'two':
			num_chon = 2
		else:
			num_chon = 3

		if v[4] == "tens":
			num_lam_tron = 1
		else:
			num_lam_tron = 2

		odd_count = sum(1 for n in nums if n % 2 == 1)
		len_odd_count = odd_count * dc.calculate_permutations(v[0]-1,num_chu_so-1)

		debai = f"""From the digits {", ".join(str(num) for num in v[1])}, form numbers with {num_chu_so} distinct digits. 
			Choose {v[3]} numbers from the numbers with {v[2]} digits. 
			Find the probability that the product of the {v[3]} chosen numbers is odd. (Round to the nearest {v[4]})"""
		dapso = f"""{round(dc.calculate_coefficient(len_odd_count, num_chon)/dc.calculate_coefficient(dc.calculate_permutations(v[0], num_chu_so), num_chon), num_lam_tron)}"""

		dapso = float(dapso)
		Sai_so = [round(i * 0.01, 2) for i in range(-50, 51) if i != 0]  # sai số từ -0.5 đến 0.5, bỏ 0

		# Lọc ra các sai số thỏa điều kiện khi cộng vào dapso sẽ ra giá trị nằm trong [0.2, 0.8]
		Sai_so_hop_le = [x for x in Sai_so if 0.2 <= (dapso + x) <= 0.8]

		# Chọn 3 sai số ngẫu nhiên từ danh sách hợp lệ
		if len(Sai_so_hop_le) >= 3:
			sai_so = random.sample(Sai_so_hop_le, 3)
		else:
			raise ValueError("Not enough valid error values to create distractor options")

		# Tạo các đáp án nhiễu
		nhieu1 = f"{round(dapso + sai_so[0], 4)}".replace(".", ".")
		nhieu2 = f"{round(dapso + sai_so[1], 4)}".replace(".", ".")
		nhieu3 = f"{round(dapso + sai_so[2], 4)}".replace(".", ".")

		dapso = f"{round(dapso, 4)}".replace(".", ".")

		# Gom vào danh sách
		dsnhieu = [nhieu1, nhieu2, nhieu3]

		giai = f"""
			The number of numbers with {v[2]} distinct digits is $A_{v[0]}^{num_chu_so} = {dc.calculate_permutations(v[0], num_chu_so)}$.\\\\
			So the number of elements of the sample space is 
			$n(\\Omega) = C_{dc.calculate_permutations(v[0], num_chu_so)}^{num_chon} = {dc.calculate_coefficient(dc.calculate_permutations(v[0], num_chu_so), num_chon)}$.\\\\
			Among them, the number of odd numbers is ${odd_count} \\times A_{v[0]-1}^{num_chu_so - 1} = {len_odd_count}$.\\\\
			For the product of the chosen numbers to be odd, all chosen numbers must be odd. So the number of ways to choose is\\\\
			$C_{{ {len_odd_count} }}^{{ {num_chon} }} = {dc.calculate_coefficient(len_odd_count, num_chon)}$.\\\\
			Hence, the required probability is $\\dfrac{{ {dc.calculate_coefficient(len_odd_count, num_chon)} }}{{ {dc.calculate_coefficient(dc.calculate_permutations(v[0], num_chu_so), num_chon)} }}
			\\approx {dapso}$.
		   """

		# Câu này không có hình vẽ nên chỉ cần gọi 1 hàm dưới đây để sinh code tex
		cauTN += MC_SA_answer_const(debai, dapso, dsnhieu, giai, 0, 0, dang)  # Đồ thị phần nào không có thì nhập 0, nếu có thì nhập tên đồ thị vào đúng vị trí của nó
	return cauTN
# ###==== Cách dùng: socau=4
# print(K10_9_TN_1_H(socau,dang))
# ##############################################


# ---- Lap so tu nhien, chon so, xac suat ----
# (tên cũ của cô: K10_9_TN_3_VD)
def L10_C9_B27_VD155_MC_B_01(socau,dang=1):
	gt = []
	dem = len(gt)
	while dem < socau:
		len_nums = np.randint(5,8)
		Nums = [1,2,3,4,5,6,7,8,9]
		nums = random.sample(Nums, len_nums)
		nums.sort()

		chu_so = np.choice(['three', "four"])
		chon = np.choice(['two', 'three'])

		lam_tron = np.choice(["tens", "hundredths"])

		v = [len_nums, nums, chu_so, chon, lam_tron]
		if v not in gt:
			gt.append(v)
			dem += 1

	cauTN = ''

	for v in gt:
		len_nums, nums, chu_so, chon, lam_tron = v[0], v[1], v[2], v[3], v[4]

		if v[2] == 'three':
			num_chu_so = 3
		else:
			num_chu_so = 4

		if v[3] == 'two':
			num_chon = 2
		else:
			num_chon = 3

		if v[4] == "tens":
			num_lam_tron = 1
		else:
			num_lam_tron = 2

		debai = f"""From the digits {", ".join(str(num) for num in v[1])}, form natural numbers with {num_chu_so} digits. 
			Choose {v[3]} numbers from the numbers with {num_chu_so} digits. 
			Find the probability that each of the {v[3]} chosen numbers has {num_chu_so} distinct digits. (Round to the nearest {v[4]})"""
		dapso = f"""{round(dc.calculate_coefficient(dc.calculate_permutations(v[0], num_chu_so),num_chon) / dc.calculate_coefficient(len_nums ** num_chu_so, num_chon), num_lam_tron)}"""

		dapso = float(dapso)
		Sai_so = [i * 0.1 for i in range(-5, 6) if i != 0]

		# Lọc ra các sai số thỏa điều kiện khi cộng vào dapso sẽ ra giá trị nằm trong [0.2, 0.8]
		Sai_so_hop_le = [x for x in Sai_so if 0.2 <= (dapso + x) <= 0.8]

		# Chọn 3 sai số ngẫu nhiên từ danh sách hợp lệ
		if len(Sai_so_hop_le) >= 3:
			sai_so = random.sample(Sai_so_hop_le, 3)
		else:
			raise ValueError("Not enough valid error values to create distractor options")

		# Tạo các đáp án nhiễu
		nhieu1 = f"{dapso + sai_so[0]:.{num_lam_tron}f}".replace(".", ".")
		nhieu2 = f"{dapso + sai_so[1]:.{num_lam_tron}f}".replace(".", ".")
		nhieu3 = f"{dapso + sai_so[2]:.{num_lam_tron}f}".replace(".", ".")

		dapso  = f"{dapso:.{num_lam_tron}f}".replace(".", ".")

		# Gom vào danh sách
		dsnhieu = [nhieu1, nhieu2, nhieu3]

		giai = f"""
			We have $n(\\Omega) = {len_nums}^{num_chu_so} = {len_nums ** num_chu_so}$.\\\\
			The number of numbers with {v[2]} distinct digits is $A_{v[0]}^{num_chu_so} = {dc.calculate_permutations(v[0], num_chu_so)}$.\\\\
			Hence, the required probability is $\\dfrac{{ C_{{ {dc.calculate_permutations(v[0], num_chu_so)} }}^{{ {num_chon} }} }}{{ C_{{ {len_nums ** num_chu_so} }}^{{ {num_chon} }} }}
			= \\dfrac{{ {dc.calculate_coefficient(dc.calculate_permutations(v[0], num_chu_so),num_chon)} }}{{ {dc.calculate_coefficient(len_nums ** num_chu_so, num_chon)} }}
			\\approx {dapso}$.
		   """

		# Câu này không có hình vẽ nên chỉ cần gọi 1 hàm dưới đây để sinh code tex
		cauTN += MC_SA_answer_const(debai, dapso, dsnhieu, giai, 0, 0, dang)  # Đồ thị phần nào không có thì nhập 0, nếu có thì nhập tên đồ thị vào đúng vị trí của nó
	return cauTN
# ###==== Cách dùng: socau=4
# print(K10_9_TN_1_H(socau,dang))
# ##############################################


# ---- Nhan biet quan he giua hai bien co (chon hai ban truc co do) ----
# (tên cũ của cô: K10_9_TN_4_B)
def L10_C9_B26_NB144_MC_A_01(socau,dang=1):
	gt = []
	dem = len(gt)
	while dem < socau:
		Nums = [7,8,9,10,11,12]
		nums = np.choice(Nums)
		boy = np.randint(3,nums-3)
		girl = nums - boy

		v = [Nums, boy, girl]
		if v not in gt:
			gt.append(v)
			dem += 1

	cauTN = ''

	for v in gt:
		Nums, boy, girl = v[0], v[1], v[2]

		debai = f"""
			Group 1 of class 10C1A at Hung Vuong High School for the Gifted needs to choose two students for flag-duty every other session. 
			The group has {boy} boys and {girl} girls. Let $A$ be the event: ``Both chosen students are boys'', 
			and $B$ the event: ``Both chosen students are girls''. Which of the following statements is true?
		   """
		dapso = f"""A \\cap B = \\varnothing """

		# Tạo các đáp án nhiễu
		nhieu1 = f""" A = C_{{ \\Omega }}B """
		nhieu2 = f""" A \\cup B = \\Omega """
		nhieu3 = f""" \\overline{{ A }} = B """

		# Gom vào danh sách
		dsnhieu = [nhieu1, nhieu2, nhieu3]

		giai = f"""

			Choose two students from a group with ${boy}$ boys and ${girl}$ girls.\\\\

			$A$: ``both chosen students are boys''; $B$: ``both chosen students are girls''.\\\\

			$\\bullet$ An outcome cannot be both ``two boys'' and ``two girls'',

			so events $A$ and $B$ never occur together: $A \\cap B = \\varnothing$ (mutually exclusive events).\\\\

			$\\bullet$ $A \\cup B \\ne \\Omega$ because one boy and one girl can also be chosen.\\\\

			$\\bullet$ $A \\ne B$ and $A$ is not the complement of $B$, since the complement of $B$

			also contains the case of one boy and one girl.

		   """

		# Câu này không có hình vẽ nên chỉ cần gọi 1 hàm dưới đây để sinh code tex
		cauTN += MC_SA_answer_const(debai, dapso, dsnhieu, giai, 0, 0, dang)  # Đồ thị phần nào không có thì nhập 0, nếu có thì nhập tên đồ thị vào đúng vị trí của nó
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
    gt = []
    dem = len(gt)

    while dem < socau:
        lan = np.randint(5, 10)
        mat = np.randint(1, 7)

        v = [lan, mat]
        if v not in gt:
            gt.append(v)
            dem += 1

    cauTN = ''
    for v in gt:
        lan, mat = v[0], v[1]

        # Tính toán xác suất: 1 - (5/6)^lan
        # Sử dụng math.pow hoặc lũy thừa trực tiếp
        xac_suat = 1 - (5 / 6) ** lan
        dapso = str(round(xac_suat, 2)).replace('.', '.')

        # Các đáp án nhiễu
        nhieu1 = str(round((5 / 6) ** lan, 2)).replace('.', '.')
        nhieu2 = str(round((5 * lan) / (6 * lan), 2)).replace('.', '.')  # Ví dụ nhiễu
        nhieu3 = str(round(1 - (5 * lan) / (6 * lan), 2)).replace('.', '.')
        dsnhieu = [nhieu1, nhieu2, nhieu3]

        debai = f"""Roll a fair die consecutively ${lan}$ times. Find the probability that the face with ${mat}$ dots appears at least once."""

        giai = f"""
            The sample space has $n(\\Omega) = 6^{lan}$.\\\\
            For the face with ${mat}$ dots never to appear, each roll has $5$ possibilities (all faces other than ${mat}$), so there are $5^{lan}$ favorable cases for the complement event.\\\\
            The probability that the face with ${mat}$ dots never appears is $\\left(\\dfrac{{5}}{{6}}\\right)^{lan}$.\\\\
            Hence, the required probability is $1 - \\left(\\dfrac{{5}}{{6}}\\right)^{lan} \\approx {dapso}$.
           """

        cauTN += MC_SA_answer_text(debai, dapso, dsnhieu, giai, 0, 0, dang)
    return cauTN
# ###==== Cách dùng: socau=4 và socot=0

# ##############################################


# ---- Chon diem nguyen trong hinh, tinh xac suat ----
# (tên cũ của cô: K10_9_Ngan_1_VD)
def L10_C9_B27_VD155_SA_A_01(socau):
	gt=[]
	dem=len(gt)

	def count_even_numbers(x_A, x_C):
		# Tìm số lớn nhất chia hết cho 2 trong khoảng từ x_A đến x_C
		x_max = x_C // 2 * 2

		# Tìm số nhỏ nhất chia hết cho 2 trong khoảng từ x_A đến x_C
		x_min = (x_A + 1) // 2 * 2

		# Tính số phần tử chia hết cho 2 trong khoảng từ x_min đến x_max
		count = (x_max - x_min) // 2 + 1

		return count

	while dem<socau:
		xA = np.randint(-5,-1)
		yA = 0
		xB = xA
		yB = np.randint(2,5)
		xC = np.randint(2,6)
		yC = yB
		xD = xC
		yD = yA

		v = [xA, yA, xB, yB, xC, yC, xD, yD]
		if v not in gt:
			gt.append(v)
			dem+=1
	cauTF = ''
	for v in gt:
		xA, yA, xB, yB, xC, yC, xD, yD = v[0], v[1], v[2], v[3], v[4], v[5], v[6], v[7]

		kq = round((count_even_numbers(xA,xC) * count_even_numbers(yA, yC)) / ((xC - xA + 1) * (yC - yA + 1)),2)
		dapso = str(kq).replace('.', '.')

		debai = f"""In the coordinate plane $Oxy$, given $A({xA};{yA})$, $B({xB};{yB})$, $C({xC};{yC})$, $D({xD};{yD})$. Choose a random point with coordinates $(x;y)$ 
		(where $x,y$ are integers) lying inside rectangle $ABCD$ (including points on the sides).
		 Find the probability that both $x$ and $y$ are divisible by $2$."""

		giai = f"""We have $\\Omega = \\left\\lbrace (x;y), {xA}\\le x \\le {xC} , {yA}\\le y \\le {yC} \\right\\rbrace$ with $x,y \\in \\mathbb{{Z}}$.\\\\
		Hence $n\\left( \\Omega \\right) = {xC - xA + 1} \\cdot {yC - yA + 1}={(xC - xA + 1) * (yC - yA + 1)}$. \\\\
		Since $x,y$ are both divisible by $2$, $A$ has ${count_even_numbers(xA,xC)} \\cdot {count_even_numbers(yA, yC)} = {count_even_numbers(xA,xC) * count_even_numbers(yA, yC)}$ elements.\\\\
		Hence $\\mathrm{{P}}(A)=\\dfrac{{ {count_even_numbers(xA,xC) * count_even_numbers(yA, yC)} }}{{ {(xC - xA + 1) * (yC - yA + 1)}  }} = {dapso} $."""

		dsnhieu = ((count_even_numbers(xA,xC) * count_even_numbers(yA, yC)) / ((xC - xA) * (yC - yA)),
				   (count_even_numbers(xA,xC-2) * count_even_numbers(yA, yC-2)) / ((xC - xA + 1) * (yC - yA + 1)),
				   (count_even_numbers(xA,xC-2) * count_even_numbers(yA, yC-2)) / ((xC - xA) * (yC - yA)))
		cauTF+= MC_SA_answer_text(debai,dapso,dsnhieu,giai,0,0,2)
	return cauTF
# ###==== Cách dùng: socau=4 và socot=0
# print(K10_9_Ngan_1_VD(24))
# ##############################################


# ---- Chon bi tu tui bi do va bi xanh ----
# (tên cũ của cô: K10_9_Ngan_3_VD)
def L10_C9_B27_TH151_SA_A_01(socau): ####bị lỗi xác suất rất nhỏ
	gt=[]
	dem=len(gt)

	while dem<socau:
		vienbi = np.randint(3,7)
		vienbi_chu = num2words(vienbi, lang='en')
		red = np.randint(vienbi,10)
		blue = np.randint(vienbi,10)
		while blue == red:
			blue = np.randint(vienbi,10)
		DK = ["are all red or all blue", "include both red and blue"]
		dk = np.choice(DK)
		DK.remove(dk)

		v = [vienbi, vienbi_chu, red, blue, dk, DK]
		if v not in gt:
			gt.append(v)
			dem+=1
	cauTF = ''
	for v in gt:
		vienbi, vienbi_chu, red, blue, dk, DK = v[0], v[1], v[2], v[3], v[4], v[5]

		def binomial_coefficient(n, k):
				# Hàm này tính tổ hợp chập n lấy k.
				# Haram n: Số nguyên không âm
				# param k: Số nguyên không âm
				# return: Giá trị tổ hợp chập n lấy k
			return math.factorial(n) // (math.factorial(k) * math.factorial(n - k))  # Sử dụng math.factorial()

		khonggianmau = binomial_coefficient(red+blue, vienbi)
		cungmau = binomial_coefficient(red, vienbi) + binomial_coefficient(blue, vienbi)
		khacmau = khonggianmau - cungmau

		if dk == "are all red or all blue":
			kq = round(khacmau / khonggianmau, 2)
			nhieu = round(cungmau / khonggianmau, 5)
		else:
			kq = round(cungmau / khonggianmau, 2)
			nhieu = round(khacmau / khonggianmau, 5)
		dapso = str(kq).replace('.', '.')

		debai = f"""Choose {vienbi_chu} balls at random from a bag containing ${red}$ red balls and ${blue}$ blue balls, all distinct. 
				Let $A$ be the event: ``Among the {vienbi_chu} balls, {dk}''. Find $P(\\overline{{A}})$."""

		giai = f"""The sample space has $n(\\Omega) = C_{{{blue + red}}}^{vienbi} = {khonggianmau}$. 
				$\\overline{{A}}$: ``Among the {vienbi_chu} balls, {DK[0]}''.\\ \\\\ 
				So the result is ${dapso}$.
				   """

		dsnhieu = (str(nhieu).replace('.', '.'),
				   str(round(binomial_coefficient(red, vienbi) / khonggianmau,5)).replace('.', '.'),
				   str(round(binomial_coefficient(blue, vienbi) / khonggianmau,5)).replace('.', '.'))
		cauTF+= MC_SA_answer_text(debai,dapso,dsnhieu,giai,0,0,2)
	return cauTF
# ###==== Cách dùng: socau=4 và socot=0
# print(K10_9_Ngan_3_VD(24))
# ##############################################


# ---- Gieo xuc xac, dung mot lan mat m1 va mot lan mat m2 ----
# (tên cũ của cô: K10_9_Ngan_4_VD)
def L10_C9_B27_TH154_SA_A_01(socau):
	gt=[]
	dem=len(gt)

	while dem<socau:
		lan = np.randint(5,10)
		while lan == 6:
			lan = np.randint(5,10)

		mat1 = np.randint(1,7)
		mat2 = np.randint(1,7)
		while mat1 == mat2:
			mat2 = np.randint(1,7)

		v = [lan, mat1, mat2]
		if v not in gt:
			gt.append(v)
			dem+=1
	cauTF = ''
	for v in gt:
		lan, mat1, mat2 = v[0], v[1], v[2]

		def calculate_permutations(n, k):
			"""
			Tính số chỉnh hợp chập k của n phần tử.

			Args:
				n (int): Số phần tử trong tập hợp.
				k (int): Kích thước của các chỉnh hợp.

			Returns:
				int: Số chỉnh hợp chập k của n phần tử.
			"""
			# Tính số chỉnh hợp chập k
			permutations = math.factorial(n) // math.factorial(n - k)
			return permutations

		def binomial_coefficient(n, k):
				# Hàm này tính tổ hợp chập n lấy k.
				# Haram n: Số nguyên không âm
				# param k: Số nguyên không âm
				# return: Giá trị tổ hợp chập n lấy k
			return math.factorial(n) // (math.factorial(k) * math.factorial(n - k))  # Sử dụng math.factorial()

		kq = round((calculate_permutations(lan,2) * (4 ** (lan-2)))/ (6 ** lan),2)
		dapso = str(kq).replace('.', '.')

		debai = f"""Roll a fair die consecutively ${lan}$ times. Find the probability that the face with ${mat1}$ dots appears exactly once and the face with ${mat2}$ dots appears exactly once."""

		giai = f"""The sample space has $n(\\Omega) = 6^{lan}$.\\\\
		For exactly one occurrence each of the faces with ${mat1}$ and ${mat2}$ dots, the total number of cases is $A_{lan}^2 \\cdot 4^{lan - 2} = {calculate_permutations(6,2) * 4 ** (lan-2)}$. 
		So the required probability is $\\dfrac{{ {calculate_permutations(lan,2) * 4 ** (lan-2)} }} {{ 6^{lan} }} = {dapso}$."""

		dsnhieu = (str(round((calculate_permutations(6,2) * (4 ** (lan-2))) / (6 ** lan),2)).replace('.', '.'),
				   str(round((4**(lan-2)) / (6 * lan),2)).replace('.', '.'),
				   str(round((calculate_permutations(6,2)) / (6 * lan),2)).replace('.', '.'))
		cauTF+= MC_SA_answer_text(debai,dapso,dsnhieu,giai,0,0,2)
	return cauTF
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
    """This set of numbers cannot produce enough distinct false statements - choose another set."""


def _tf9_y(dung, sai):
    """Một ý: dung/sai là danh sách (phát biểu, lời giải). Cần >= 3 mỗi loại, phát biểu không trùng nhau."""
    da, d2, s2 = set(), [], []
    for ds, ra in ((dung, d2), (sai, s2)):
        for p, g in ds:
            if p not in da:
                da.add(p)
                ra.append((p, g))
    if len(d2) < 3 or len(s2) < 3:
        raise _Tf9Lai()
    return ([(r"{\True %s}" % p, "True. " + g) for p, g in d2] +
            [(r"{%s}" % p, "False. " + g) for p, g in s2])


def _tf9_xs(mo_ta, dung, sai_ds, ly):
    """Phát biểu "Xác suất để <mo_ta> bằng X": một phát biểu đúng + các phát biểu sai có giá trị KHÁC giá trị đúng."""
    mau = "The probability that %s equals $%s$"
    d = [(mau % (mo_ta, _tf9_ps(dung)), ly)]
    s = [(mau % (mo_ta, _tf9_ps(x)), ly) for x in dict.fromkeys(_Fr9(v) for v in sai_ds)
         if x != _Fr9(dung) and 0 <= x <= 1]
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
            raise RuntimeError("L10_C9_TF_A_01: cannot generate %d distinct questions" % socau)
        k = random.choice([5, 6, 8, 9, 10])          # tổng cần xét
        m = random.randint(1, 6)                     # mặt chấm cần xét
        t = random.choice([4, 5, 6, 8, 9])           # tổng "nhỏ hơn t"
        if (k, m, t) in da_co:
            continue
        dem = {s: 6 - abs(s - 7) for s in range(2, 13)}
        try:
            debai = "Two fair, homogeneous dice are rolled simultaneously. Determine whether each of the following statements is true or false:"
            # a) NB - nhận biết khái niệm: biến cố không thể, chắc chắn, biến cố đối, tính chất của xác suất
            y_a = _tf9_y(
                [("The event ``The sum of the dots is $13$'' is an impossible event",
                  "The maximum sum of dots is $6 + 6 = 12$, so the event never occurs."),
                 ("The event ``The sum of the dots does not exceed $12$'' is a certain event",
                  r"The sum of the dots always belongs to $\{2; 3; \ldots; 12\}$, so the event always occurs."),
                 ("The event ``The sum of the dots is even'' and the event ``The sum of the dots is odd'' are complementary events",
                  "Each outcome has a sum that is either even or odd, but not both."),
                 (r"For every event $A$ of the experiment, $0 \le P(A) \le 1$",
                  "This is a basic property of probability.")],
                [("The event ``The sum of the dots is $13$'' is a certain event",
                  "The maximum sum of dots is $12$, so this is an impossible event."),
                 ("The event ``The sum of the dots is greater than $1$'' is an impossible event",
                  "The minimum sum of dots is $2 > 1$, so this is a certain event."),
                 ("The event ``The sum of the dots is $7$'' and the event ``The sum of the dots is $8$'' are complementary events",
                  "These two events cannot occur together, but there are outcomes (for example, a sum of $2$) that belong to neither event, so they are not complementary events."),
                 (r"If $\overline{A}$ is the complement of $A$, then $P(\overline{A}) = P(A) - 1$",
                  r"The correct formula is $P(\overline{A}) = 1 - P(A)$.")])
            # b) TH - một bước: đếm không gian mẫu, đếm kết quả thuận lợi đơn giản
            ly_om = r"Each die has $6$ outcomes, so $n(\Omega) = 6\cdot 6 = 36$."
            y_b = _tf9_y(
                [("The sample space has $36$ elements", ly_om),
                 ("The event ``The two faces show the same number of dots'' has $6$ favorable outcomes",
                  r"The outcomes are $(1;1), (2;2), \ldots, (6;6)$."),
                 (r"The probability that the first die shows the face with $%d$ dots equals $\dfrac{1}{6}$" % m,
                  r"There are $6$ outcomes $(%d; j)$ with $j = 1, \ldots, 6$, so the probability is $\dfrac{6}{36} = \dfrac{1}{6}$." % m)],
                [("The sample space has $12$ elements", ly_om),
                 ("The sample space has $21$ elements", ly_om + " The two dice are distinguishable, so $(1;2)$ and $(2;1)$ are two different outcomes."),
                 ("The event ``The two faces show the same number of dots'' has $12$ favorable outcomes",
                  r"There are only $6$ outcomes $(1;1), (2;2), \ldots, (6;6)$."),
                 (r"The probability that the first die shows the face with $%d$ dots equals $\dfrac{1}{36}$" % m,
                  r"There are $6$ outcomes $(%d; j)$, so the probability is $\dfrac{6}{36} = \dfrac{1}{6}$." % m)])
            # c) VD - đếm kết quả thuận lợi của biến cố về tổng, tích rồi tính xác suất
            ly_k = (r"A sum of $%d$ has $%d$ favorable outcomes, so the probability is $\dfrac{%d}{36} = %s$."
                    % (k, dem[k], dem[k], _tf9_ps(_Fr9(dem[k], 36))))
            ly_le = (r"The product is odd when both faces are odd: $3\cdot 3 = 9$ outcomes, probability $\dfrac{9}{36} = \dfrac{1}{4}$; the product is even with probability $1 - \dfrac{1}{4} = \dfrac{3}{4}$.")
            y_c = _tf9_y(*_tf9_gop(
                _tf9_xs("the sum of the dots is $%d$" % k, _Fr9(dem[k], 36),
                        [_Fr9(dem.get(k + 1, 0), 36), _Fr9(dem[k], 21), _Fr9(1, 11)], ly_k),
                _tf9_xs("the product of the dots is odd", _Fr9(1, 4), [_Fr9(1, 2), _Fr9(3, 4)], ly_le),
                _tf9_xs("the product of the dots is even", _Fr9(3, 4), [_Fr9(1, 2), _Fr9(1, 4)], ly_le)))
            # d) VDC - nhiều bước: cộng nhiều trường hợp, dùng biến cố đối
            nho = sum(dem[s] for s in range(2, t))
            ly_t = (r"A sum less than $%d$ consists of the sums $2, \ldots, %d$ with $%s = %d$ outcomes, probability $%s$."
                    % (t, t - 1, " + ".join(str(dem[s]) for s in range(2, t)), nho, _tf9_ps(_Fr9(nho, 36))))
            ly_m = (r"The complement event ``neither die shows the face with $%d$ dots'' has $5\cdot 5 = 25$ outcomes, so the required probability is $1 - \dfrac{25}{36} = \dfrac{11}{36}$." % m)
            ly_3 = (r"A sum divisible by $3$ is $3, 6, 9, 12$ with $2 + 5 + 4 + 1 = 12$ outcomes, probability $\dfrac{12}{36} = \dfrac{1}{3}$.")
            y_d = _tf9_y(*_tf9_gop(
                _tf9_xs("the sum of the dots is less than $%d$" % t, _Fr9(nho, 36),
                        [_Fr9(nho + dem[t], 36), _Fr9(t - 2, 36)], ly_t),
                _tf9_xs("at least one die shows the face with $%d$ dots" % m, _Fr9(11, 36),
                        [_Fr9(1, 3), _Fr9(1, 6), _Fr9(25, 36)], ly_m),
                _tf9_xs("the sum of the dots is divisible by $3$", _Fr9(1, 3), [_Fr9(1, 4), _Fr9(11, 36)], ly_3)))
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
            raise RuntimeError("L10_C9_TF_B_01: cannot generate %d distinct questions" % socau)
        n = random.choice([6, 8, 10])
        k = random.randint(2, n - 2)                 # "đúng k chữ số 1"
        j = random.randint(2, n - 2)                 # "j chữ số 1 đứng liền nhau"
        if (n, k, j) in da_co:
            continue
        N = 2 ** n
        try:
            debai = (r"A sequence $\left(x_1, x_2, \ldots, x_{%d}\right)$, where each $x_i$ $(i = 1, 2, \ldots, %d)$ takes only the value $0$ or $1$, is called a $%d$-bit binary sequence. A $%d$-bit binary sequence is chosen at random. Determine whether each of the following statements is true or false:" % (n, n, n, n))
            # a) NB - nhận biết biến cố không thể, chắc chắn, biến cố đối
            y_a = _tf9_y(
                [("The event ``The sequence has exactly $%d$ digits equal to $1$'' is an impossible event" % (n + 1),
                  "The sequence has only $%d$ digits, so it cannot have $%d$ digits equal to $1$." % (n, n + 1)),
                 ("The event ``The sequence has at most $%d$ digits equal to $1$'' is a certain event" % n,
                  "The sequence has $%d$ digits, so the number of $1$s is always at most $%d$." % (n, n)),
                 ("The event ``The sequence has at least one digit $0$'' is the complement of the event ``The sequence consists entirely of $1$s''",
                  "A sequence either consists entirely of $1$s or has at least one $0$, but not both.")],
                [("The event ``The sequence has exactly $%d$ digits equal to $1$'' is a certain event" % (n + 1),
                  "The sequence has only $%d$ digits, so this is an impossible event." % n),
                 ("The event ``The sequence has at most $%d$ digits equal to $1$'' is an impossible event" % n,
                  "This event always occurs, so it is a certain event."),
                 ("The event ``The sequence has at least one digit $0$'' is the complement of the event ``The sequence has at least one digit $1$''",
                  r"These two events both occur for the sequence $1\,0\,0\ldots 0$; the complement of ``at least one digit $0$'' is ``consists entirely of $1$s''.")])
            # b) TH - một bước: quy tắc nhân đếm số dãy
            ly_N = "Each position has $2$ choices, so there are $2^{%d} = %d$ sequences." % (n, N)
            y_b = _tf9_y(
                [("There are $%d$ binary sequences of $%d$ bits" % (N, n), ly_N),
                 ("There is exactly $1$ sequence consisting entirely of $0$s", r"That is the sequence $0\,0\ldots 0$."),
                 ("There are $%d$ sequences with $x_1 = 1$" % (N // 2), "$x_1 = 1$, and each of the remaining positions has $2$ choices, so there are $2^{%d} = %d$ sequences."
                  % (n - 1, N // 2))],
                [("There are $%d$ binary sequences of $%d$ bits" % (2 * n, n), ly_N),
                 ("There are $%d$ binary sequences of $%d$ bits" % (n * n, n), ly_N),
                 ("There are $%d$ sequences with $x_1 = 1$" % (n - 1),
                  "$x_1 = 1$, and each of the remaining positions has $2$ choices, so there are $2^{%d} = %d$ sequences." % (n - 1, N // 2))])
            # c) VD - xác suất theo định nghĩa cổ điển, đếm bằng tổ hợp
            ck = _tf9_C(n, k)
            ly_k = (r"Choose $%d$ positions out of $%d$ positions to place the digit $1$: $C_{%d}^{%d} = %d$ sequences, probability $\dfrac{%d}{%d} = %s$." % (k, n, n, k, ck, ck, N, _tf9_ps(_Fr9(ck, N))))
            ly_dx = (r"Choose $x_1, \ldots, x_{%d}$ freely; the remaining digits are determined by symmetry: $2^{%d}$ sequences, probability $%s$." % (n // 2, n // 2, _tf9_ps(_Fr9(2 ** (n // 2), N))))
            ly_dc = r"Choose $x_1, \ldots, x_{%d}$ freely, then set $x_{%d} = x_1$: $2^{%d}$ sequences, probability $\dfrac{1}{2}$." % (n - 1, n, n - 1)
            y_c = _tf9_y(*_tf9_gop(
                _tf9_xs("the sequence has exactly $%d$ digits equal to $1$" % k, _Fr9(ck, N),
                        [_Fr9(math.perm(n, k), N), _Fr9(_tf9_C(n, k - 1), N), _Fr9(k, n)], ly_k),
                _tf9_xs("the sequence reads the same from left to right and from right to left", _Fr9(2 ** (n // 2), N),
                        [_Fr9(1, N), _Fr9(1, 2), _Fr9(n // 2, N)], ly_dx),
                _tf9_xs(r"$x_1 = x_{%d}$" % n, _Fr9(1, 2), [_Fr9(1, 4), _Fr9(2, N)], ly_dc)))
            # d) VDC - đếm có điều kiện (liền nhau, không kề nhau), biến cố đối
            ly_j = ("The $%d$ digits $1$ form a single block, which starts at one of $%d - %d + 1 = %d$ positions, probability $%s$." % (j, n, j, n - j + 1, _tf9_ps(_Fr9(n - j + 1, N))))
            kk = _tf9_C(n - 1, 2)
            ly_kk = ("There are $C_{%d}^{2} = %d$ ways to choose two positions for the two $1$s, of which $%d$ ways have the two positions adjacent, leaving $%d$ ways, probability $%s$." % (n, _tf9_C(n, 2), n - 1, kk, _tf9_ps(_Fr9(kk, N))))
            ly_1 = r"The complement event is ``the sequence consists entirely of $0$s'' (one sequence), so the probability is $1 - \dfrac{1}{%d} = %s$." % (
                N, _tf9_ps(_Fr9(N - 1, N)))
            y_d = _tf9_y(*_tf9_gop(
                _tf9_xs("the sequence has exactly $%d$ digits equal to $1$ and the $1$s are adjacent" % j, _Fr9(n - j + 1, N),
                        [_Fr9(n - j, N), _Fr9(_tf9_C(n, j), N), _Fr9(n, N)], ly_j),
                _tf9_xs("the sequence has exactly two digits equal to $1$ and these two $1$s are not adjacent", _Fr9(kk, N),
                        [_Fr9(_tf9_C(n, 2), N), _Fr9(n - 1, N)], ly_kk),
                _tf9_xs("the sequence has at least one digit $1$", _Fr9(N - 1, N), [_Fr9(1, N), _Fr9(1, 2)], ly_1)))
        except _Tf9Lai:
            continue
        da_co.add((n, k, j))
        cau += TF_baitoan_du(debai, [y_a, y_b, y_c, y_d], 0, 0, socot)
    return cau


def _tf9_banh_xe(socau, socot, k_lan):
    """Quay bánh xe k_lan lần (mỗi lần mũi tên dừng ngẫu nhiên ở một trong n vị trí như nhau, các lần độc lập)."""
    cau, da_co, lan = "", set(), 0
    CHU = {2: "two", 3: "three"}
    while len(da_co) < socau:
        lan += 1
        if lan > 500:
            raise RuntimeError("spinning wheel: cannot generate %d distinct questions" % socau)
        n = random.choice([6, 8, 10, 12])
        m = random.randint(2, n - 2)
        if (n, m) in da_co:
            continue
        k, t = k_lan, n - m
        Om = n ** k
        try:
            debai = ("The arrow of a spinning wheel in a game can stop at any of $%d$ equally likely positions; $%d$ positions award points and $%d$ positions deduct points. A player spins the wheel %s times. Determine whether each of the following statements is true or false:" % (n, m, t, CHU[k]))
            # a) NB - nhận biết phép thử ngẫu nhiên, biến cố đối, tính chất xác suất
            y_a = _tf9_y(
                [("Spinning the wheel %s times is a random experiment" % CHU[k],
                  "It is not known in advance where the arrow will stop."),
                 ("The event ``All %s spins award points'' and the event ``At least one spin deducts points'' are complementary events" % CHU[k], "Each outcome belongs to exactly one of these two events."),
                 (r"If $A$ is an event, then $P(\overline{A}) = 1 - P(A)$", "This is the probability formula for a complement event.")],
                [("Spinning the wheel %s times is not a random experiment because it is known that the wheel has $%d$ positions"
                  % (CHU[k], n), "The possible outcomes are known, but it is not known in advance which one will occur."),
                 ("The event ``All %s spins award points'' and the event ``All %s spins deduct points'' are complementary events" % (CHU[k], CHU[k]), "Outcomes with both awarded and deducted spins belong to neither event."),
                 (r"If $A$ is an event, then $P(\overline{A}) = P(A) - 1$", r"The correct formula is $P(\overline{A}) = 1 - P(A)$.")])
            # b) TH - một bước: quy tắc nhân đếm không gian mẫu và kết quả thuận lợi
            ly_om = r"Each spin has $%d$ outcomes, so $n(\Omega) = %d^{%d} = %d$." % (n, n, k, Om)
            ly_c = "Each spin has $%d$ point-awarding positions, so there are $%d^{%d} = %d$ outcomes." % (m, m, k, m ** k)
            y_b = _tf9_y(
                [("The sample space has $%d$ elements" % Om, ly_om),
                 ("The event ``All %s spins award points'' has $%d$ favorable outcomes" % (CHU[k], m ** k), ly_c),
                 ("The probability that the first spin awards points equals $%s$" % _tf9_ps(_Fr9(m, n)),
                  "On the first spin there are $%d$ point-awarding positions out of $%d$ positions." % (m, n))],
                [x for x in [("The sample space has $%d$ elements" % (k * n), ly_om),
                             ("The sample space has $%d$ elements" % math.perm(n, k), ly_om + " The spins may stop at the same position."),
                             ("The event ``All %s spins award points'' has $%d$ favorable outcomes" % (CHU[k], k * m), ly_c),
                             ("The probability that the first spin awards points equals $%s$" % _tf9_ps(_Fr9(m, Om)),
                              "On the first spin there are $%d$ point-awarding positions out of $%d$ positions, probability $%s$." % (m, n, _tf9_ps(_Fr9(m, n))))]
                 if not ("$%d$ elements" % Om in x[0]) and not ("$%d$ favorable outcomes" % m ** k in x[0])])
            # c) VD - xác suất các biến cố "đều cộng", "đều trừ", "các vị trí đôi một khác nhau"
            ly_cc = r"$P = \dfrac{%d^{%d}}{%d^{%d}} = %s$." % (m, k, n, k, _tf9_ps(_Fr9(m ** k, Om)))
            ly_tt = r"$P = \dfrac{%d^{%d}}{%d^{%d}} = %s$." % (t, k, n, k, _tf9_ps(_Fr9(t ** k, Om)))
            kn = math.perm(n, k)
            ly_kn = (r"The number of outcomes in which the spins stop at pairwise distinct positions is $A_{%d}^{%d} = %d$, so $P = \dfrac{%d}{%d} = %s$." % (n, k, kn, kn, Om, _tf9_ps(_Fr9(kn, Om))))
            y_c = _tf9_y(*_tf9_gop(
                _tf9_xs("all %s spins award points" % CHU[k], _Fr9(m ** k, Om), [_Fr9(m, n), _Fr9(k * m, Om)], ly_cc),
                _tf9_xs("all %s spins deduct points" % CHU[k], _Fr9(t ** k, Om), [_Fr9(t, n), _Fr9(k * t, Om)], ly_tt),
                _tf9_xs("the %s spins stop at %s pairwise distinct positions" % (CHU[k], CHU[k]), _Fr9(kn, Om),
                        [_Fr9(_tf9_C(n, k), Om), _Fr9(1, n)], ly_kn)))
            # d) VDC - nhiều bước: biến cố đối, đếm theo vị trí của lần trừ điểm
            ly_it = ("The complement event is ``all %s spins award points'', so $P = 1 - %s = %s$."
                     % (CHU[k], _tf9_ps(_Fr9(m ** k, Om)), _tf9_ps(1 - _Fr9(m ** k, Om))))
            mot = k * m ** (k - 1) * t
            ly_mot = (r"Choose the spin that deducts points: $%d$ ways; that spin has $%d$ positions, %s has $%d$ point-awarding positions: $%d\cdot %d\cdot %d^{%d} = %d$ outcomes, $P = %s$."
                      % (k, t, "the remaining spin" if k == 2 else "each of the other two spins", m, k, t, m, k - 1, mot,
                         _tf9_ps(_Fr9(mot, Om))))
            cung = m ** k + t ** k
            ly_cung = ("Same type means ``all award'' or ``all deduct'': $%d^{%d} + %d^{%d} = %d$ outcomes, $P = %s$."
                       % (m, k, t, k, cung, _tf9_ps(_Fr9(cung, Om))))
            y_d = _tf9_y(*_tf9_gop(
                _tf9_xs("at least one spin deducts points", 1 - _Fr9(m ** k, Om),
                        [_Fr9(t ** k, Om), _Fr9(t, n), 1 - _Fr9(m, n)], ly_it),
                _tf9_xs("exactly one spin deducts points", _Fr9(mot, Om),
                        [_Fr9(m ** (k - 1) * t, Om), _Fr9(t, n), _Fr9(k * t, Om)], ly_mot),
                _tf9_xs("all spins are of the same type (all award points or all deduct points)", _Fr9(cung, Om),
                        [_Fr9(m ** k, Om), _Fr9(cung, 2 * Om), _Fr9(2, n)], ly_cung)))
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
            raise RuntimeError("L10_C9_TF_E_01: cannot generate %d distinct questions" % socau)
        a, b, c = random.sample(range(3, 10), 3)
        if (a, b, c) in da_co:
            continue
        N = a + b + c
        Om = _tf9_C(N, 2)
        try:
            debai = ("There are $%d$ acidic solution vials, $%d$ basic solution vials and $%d$ neutral solution vials. Two vials are chosen at random simultaneously, and a piece of litmus paper is dipped into each (litmus paper turns red in acidic solutions, blue in basic solutions, and does not change color in neutral solutions). Determine whether each of the following statements is true or false:" % (a, b, c))
            # a) NB - nhận biết phép thử, không gian mẫu, biến cố chắc chắn / không thể
            y_a = _tf9_y(
                [("The sample space of an experiment is the set of all possible outcomes of the experiment",
                  "That is the definition of a sample space."),
                 ("A random experiment is an experiment whose outcome is not known in advance",
                  "That is the definition of a random experiment."),
                 ("The probability of a certain event equals $1$", "This is a basic property of probability.")],
                [("A random experiment is an experiment whose outcome is known in advance",
                  "A random experiment is an experiment whose outcome is NOT known in advance."),
                 ("The probability of an impossible event equals $1$", "The probability of an impossible event equals $0$."),
                 ("The event ``Both litmus papers turn red'' is a certain event",
                  "A vial that is not acidic can be chosen, so the event does not always occur.")])
            # b) TH - một bước: đếm bằng tổ hợp chập 2
            ly_om = r"Choose $2$ vials out of $%d$ vials: $n(\Omega) = C_{%d}^{2} = %d$." % (N, N, Om)
            y_b = _tf9_y(
                [("The sample space has $%d$ elements" % Om, ly_om),
                 ("The event ``Both litmus papers turn red'' has $%d$ favorable outcomes" % _tf9_C(a, 2),
                  "Choose $2$ vials out of $%d$ acidic vials: $C_{%d}^{2} = %d$." % (a, a, _tf9_C(a, 2))),
                 ("The event ``Neither litmus paper changes color'' has $%d$ favorable outcomes" % _tf9_C(c, 2),
                  "Choose $2$ vials out of $%d$ neutral vials: $C_{%d}^{2} = %d$." % (c, c, _tf9_C(c, 2)))],
                [("The sample space has $%d$ elements" % (N * N), ly_om),
                 ("The sample space has $%d$ elements" % (2 * N), ly_om),
                 ("The event ``Both litmus papers turn red'' has $%d$ favorable outcomes" % (a * a),
                  "Choose $2$ different vials out of $%d$ acidic vials: $C_{%d}^{2} = %d$." % (a, a, _tf9_C(a, 2))),
                 ("The event ``Neither litmus paper changes color'' has $%d$ favorable outcomes" % (2 * c),
                  "Choose $2$ vials out of $%d$ neutral vials: $C_{%d}^{2} = %d$." % (c, c, _tf9_C(c, 2)))])
            # c) VD - xác suất theo định nghĩa cổ điển
            dd, xx, kk = _tf9_C(a, 2), _tf9_C(b, 2), _tf9_C(c, 2)
            ly = lambda so, ten: r"%s: $P = \dfrac{%d}{%d} = %s$." % (ten, so, Om, _tf9_ps(_Fr9(so, Om)))
            y_c = _tf9_y(*_tf9_gop(
                _tf9_xs("both litmus papers turn red", _Fr9(dd, Om), [_Fr9(xx, Om), _Fr9(a, N), _Fr9(dd, N * N)],
                        ly(dd, "There are $C_{%d}^{2} = %d$ ways to choose two acidic vials" % (a, dd))),
                _tf9_xs("both litmus papers turn blue", _Fr9(xx, Om), [_Fr9(dd, Om), _Fr9(b, N), _Fr9(xx, N * N)],
                        ly(xx, "There are $C_{%d}^{2} = %d$ ways to choose two basic vials" % (b, xx))),
                _tf9_xs("the two litmus papers have the same color", _Fr9(dd + xx + kk, Om), [_Fr9(dd + xx, Om), _Fr9(3, N)],
                        ly(dd + xx + kk, "The colors are the same when both vials are of the same type: $%d + %d + %d = %d$ ways" % (dd, xx, kk, dd + xx + kk)))))
            # d) VDC - nhiều bước: biến cố đối, đếm hai loại khác nhau
            kd = _tf9_C(N - a, 2)
            ly_it = (r"The complement event ``no paper turns red'' (neither vial is acidic) has $C_{%d}^{2} = %d$ outcomes, so $P = 1 - \dfrac{%d}{%d} = %s$." % (N - a, kd, kd, Om, _tf9_ps(1 - _Fr9(kd, Om))))
            ly_kh = (r"The complement event is ``the two papers have the same color'' with $%d$ outcomes, so $P = 1 - \dfrac{%d}{%d} = %s$."
                     % (dd + xx + kk, dd + xx + kk, Om, _tf9_ps(1 - _Fr9(dd + xx + kk, Om))))
            ly_dx = r"Choose one acidic vial and one basic vial: $%d\cdot %d = %d$ ways, $P = %s$." % (a, b, a * b, _tf9_ps(_Fr9(a * b, Om)))
            y_d = _tf9_y(*_tf9_gop(
                _tf9_xs("at least one litmus paper turns red", 1 - _Fr9(kd, Om), [_Fr9(dd, Om), _Fr9(kd, Om), _Fr9(a, N)], ly_it),
                _tf9_xs("the two litmus papers have different colors", 1 - _Fr9(dd + xx + kk, Om),
                        [_Fr9(a * b, Om), _Fr9(dd + xx + kk, Om)], ly_kh),
                _tf9_xs("one paper turns red and one turns blue", _Fr9(a * b, Om), [_Fr9(2 * a * b, Om), _Fr9(a * b, N * N),
                                                                                 _Fr9(a + b, Om)], ly_dx)))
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
    """Nhận biết phép thử ngẫu nhiên."""
    NGAU_NHIEN = ["Roll a fair die and observe the number of dots that appears",
                  "Toss a coin and observe which face appears",
                  "Draw a card at random from a box of 10 numbered cards",
                  "Choose a student at random from the class and see whether the student is a boy or a girl"]
    KHONG = [r"Heat water to $100^{\circ}\mathrm{C}$ under normal conditions and observe whether the water boils",
             "Compute the sum of the two natural numbers $3$ and $5$",
             "Measure the length of a table with a ruler",
             "Drop a stone from a height and observe whether it falls or flies upward",
             "Add two even numbers and determine whether the result is even"]
    gt = []
    while len(gt) < socau:
        v = (_rd.randrange(len(NGAU_NHIEN)), tuple(_rd.sample(range(len(KHONG)), 3)))
        if v not in gt:
            gt.append(v)

    cauTN = ''
    for i, bo in gt:
        dung = NGAU_NHIEN[i]
        giai = (r"A random experiment is an experiment whose outcome \textbf{cannot be predicted}, although the set of all possible outcomes is known.\\ $\bullet$ ``%s'': it is not known in advance which outcome will occur, so this is a random experiment.\\ $\bullet$ The other activities all have outcomes that are \textbf{known in advance}, so they are not random experiments." % dung)
        cauTN += MC_SA_answer_text(
            r"Which of the following activities is a \textbf{random experiment}?",
            dung, [KHONG[j] for j in bo], giai, 0, 0, dang)
    return cauTN


def L10_C9_B26_NB143_MC_A_01(socau, dang=1):
    """Nhận biết không gian mẫu của một phép thử đơn giản."""
    gt = []
    while len(gt) < socau:
        v = _rd.choice(["xucxac", "dongxu", "the"])
        n = _rd.randint(5, 12)
        if (v, n) not in gt:
            gt.append((v, n))

    cauTN = ''
    for loai, n in gt:
        if loai == "xucxac":
            debai = ("Roll a fair die and observe the number of dots that appears. The sample space of the experiment is")
            dung = r"$\Omega = \left\{1; 2; 3; 4; 5; 6\right\}$"
            nhieu = [r"$\Omega = \left\{1; 2; 3; 4; 5\right\}$",
                     r"$\Omega = \left\{0; 1; 2; 3; 4; 5; 6\right\}$",
                     r"$\Omega = \left\{2; 4; 6\right\}$"]
            giai = (r"The sample space is the set of \textbf{all} possible outcomes of the experiment.\\ A die has six faces with $1$ to $6$ dots, so $\Omega = \left\{1; 2; 3; 4; 5; 6\right\}$ and $n\left(\Omega\right) = 6$.")
        elif loai == "dongxu":
            debai = ("Toss a fair coin and observe which face appears ($S$: tails, $N$: heads). The sample space of the experiment is")
            dung = r"$\Omega = \left\{S; N\right\}$"
            nhieu = [r"$\Omega = \left\{S\right\}$", r"$\Omega = \left\{N\right\}$",
                     r"$\Omega = \left\{S; N; SN\right\}$"]
            giai = (r"Tossing a coin has only two possible outcomes, tails or heads, so $\Omega = \left\{S; N\right\}$ and $n\left(\Omega\right) = 2$.")
        else:
            debai = ("A box has $%d$ cards numbered from $1$ to $%d$. A card is drawn at random. The number of elements of the sample space is" % (n, n))
            dung = r"$%d$" % n
            nhieu = [r"$%d$" % (n - 1), r"$%d$" % (n + 1), r"$%d$" % (2 * n)]
            giai = (r"Each outcome of the experiment is drawing one card, and there are $%d$ distinct cards, so $n\left(\Omega\right) = %d$." % (n, n))
        cauTN += MC_SA_answer_text(debai, dung, _ba_nhieu9(dung, nhieu), giai, 0, 0, dang)
    return cauTN


def L10_C9_B26_NB145_MC_A_01(socau, dang=1):
    """Nhận biết biến cố không thể."""
    gt = []
    while len(gt) < socau:
        m = _rd.randint(7, 12)
        if m not in gt:
            gt.append(m)

    cauTN = ''
    for m in gt:
        debai = (r"A fair die is rolled. Which of the following events is an \textbf{impossible event}?")
        dung = "``The number of dots is $%d$''" % m
        nhieu = ["``The number of dots is even''",
                 "``The number of dots is greater than $4$''",
                 "``The number of dots is less than $7$''"]
        giai = (r"An impossible event is an event that \textbf{never occurs}.\\ A die only has $1$ to $6$ dots, so ``the number of dots is $%d$'' never occurs: it is an impossible event.\\ The other events can occur (in particular, ``less than $7$'' always occurs, so it is a certain event)." % m)
        cauTN += MC_SA_answer_text(debai, dung, _ba_nhieu9(dung, nhieu), giai, 0, 0, dang)
    return cauTN


def L10_C9_B26_NB146_MC_A_01(socau, dang=1):
    """Nhận biết biến cố chắc chắn."""
    gt = []
    while len(gt) < socau:
        m = _rd.randint(7, 12)
        if m not in gt:
            gt.append(m)

    cauTN = ''
    for m in gt:
        debai = (r"A fair die is rolled. Which of the following events is a \textbf{certain event}?")
        dung = "``The number of dots is less than $%d$''" % m
        nhieu = ["``The number of dots is odd''",
                 "``The number of dots is greater than $%d$''" % m,
                 "``The number of dots is $6$''"]
        giai = (r"A certain event is an event that \textbf{always occurs} for every outcome of the experiment.\\ The number of dots on a die is only $1$ to $6$, and $6 < %d$, so ``the number of dots is less than $%d$'' is always true: it is a certain event.\\ ``Greater than $%d$'' never occurs (an impossible event), and the other two events sometimes occur and sometimes do not." % (m, m, m))
        cauTN += MC_SA_answer_text(debai, dung, _ba_nhieu9(dung, nhieu), giai, 0, 0, dang)
    return cauTN


def L10_C9_B26_NB147_MC_A_01(socau, dang=1):
    """Nhận biết biến cố đối."""
    CAP = [("the number of dots is even", "the number of dots is odd"),
           ("the number of dots is greater than $4$", "the number of dots is less than or equal to $4$"),
           ("the number of dots is $6$", "the number of dots is not $6$"),
           ("the number of dots is divisible by $3$", "the number of dots is not divisible by $3$")]
    gt = []
    while len(gt) < socau:
        i = _rd.randrange(len(CAP))
        if i not in gt:
            gt.append(i)

    cauTN = ''
    for i in gt:
        A, doi = CAP[i]
        khac = [CAP[j][0] for j in range(len(CAP)) if j != i]
        debai = (r"A fair die is rolled. Let $A$ be the event ``%s''. The complement $\overline{A}$ of $A$ is" % A)
        dung = r"``%s''" % doi
        nhieu = [r"``%s''" % t for t in khac] + ["``the number of dots is $7$''"]
        giai = (r"The complement $\overline{A}$ consists of \textbf{all} outcomes of the sample space in which $A$ does \textbf{not} occur.\\ $A$ is ``%s'', so $\overline{A}$ is ``%s''.\\ Note: $\overline{A}$ must cover the rest of the sample space, not just some other arbitrary event." % (A, doi))
        cauTN += MC_SA_answer_text(debai, dung, _ba_nhieu9(dung, nhieu), giai, 0, 0, dang)
    return cauTN


def L10_C9_B26_NB148_MC_A_01(socau, dang=1):
    """Nhận biết nguyên lí xác suất bé."""
    gt = list(range(socau))
    cauTN = ''
    for _ in gt:
        debai = (r"According to the \textbf{principle of small probability}, which of the following statements is true?")
        dung = (r"If an event has a very small probability, then in one trial that event \textbf{almost never occurs}")
        nhieu = [r"If an event has a very small probability, then that event \textbf{never} occurs",
                 r"If an event has a very small probability, then that event \textbf{certainly} occurs",
                 "If an event has a very small probability, then the probability of its complement is also very small"]
        giai = (r"Principle of small probability: if an event has a \textbf{very small} probability, then in one trial that event \textbf{almost never occurs}.\\ $\bullet$ One must not say ``never occurs'': a small probability is still different from $0$, so the event can still occur.\\ $\bullet$ If $P\left(A\right)$ is very small, then $P\left(\overline{A}\right) = 1 - P\left(A\right)$ is very \textbf{close} to $1$, not small at all.")
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C9_B26_NB149_MC_A_01(socau, dang=1):
    """Nhận biết định nghĩa cổ điển của xác suất."""
    gt = list(range(socau))
    cauTN = ''
    for _ in gt:
        debai = (r"Consider an experiment whose sample space $\Omega$ consists of finitely many \textbf{equally likely} outcomes, and let $E$ be an event. By the classical definition, the probability of event $E$ is computed by")
        dung = r"$P\left(E\right) = \dfrac{n\left(E\right)}{n\left(\Omega\right)}$"
        nhieu = [r"$P\left(E\right) = \dfrac{n\left(\Omega\right)}{n\left(E\right)}$",
                 r"$P\left(E\right) = n\left(E\right)\cdot n\left(\Omega\right)$",
                 r"$P\left(E\right) = n\left(\Omega\right) - n\left(E\right)$"]
        giai = (r"Classical definition of probability: when the outcomes of the experiment are equally likely,\\ $P\left(E\right) = \dfrac{n\left(E\right)}{n\left(\Omega\right)} = \dfrac{\text{number of outcomes favorable to } E}{\text{number of possible outcomes}}$.\\ Since $n\left(E\right) \le n\left(\Omega\right)$, we always have $0 \le P\left(E\right) \le 1$; the other formulas do not guarantee this.")
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C9_B27_NB153_MC_A_01(socau, dang=1):
    """Mô tả các tính chất cơ bản của xác suất."""
    DUNG = [r"$0 \le P\left(E\right) \le 1$ for every event $E$",
            r"$P\left(\Omega\right) = 1$",
            r"$P\left(\varnothing\right) = 0$",
            r"$P\left(\overline{E}\right) = 1 - P\left(E\right)$"]
    SAI = [r"$P\left(E\right)$ can be greater than $1$",
           r"$P\left(\Omega\right) = 0$",
           r"$P\left(\varnothing\right) = 1$",
           r"$P\left(\overline{E}\right) = P\left(E\right) - 1$",
           r"$P\left(E\right)$ can be a negative number"]
    gt = []
    while len(gt) < socau:
        v = (_rd.randrange(len(DUNG)), tuple(_rd.sample(range(len(SAI)), 3)))
        if v not in gt:
            gt.append(v)

    cauTN = ''
    for i, bo in gt:
        dung = DUNG[i]
        giai = (r"Basic properties of probability:\\ $\bullet$ $0 \le P\left(E\right) \le 1$ for every event $E$;\\ $\bullet$ $P\left(\Omega\right) = 1$ (certain event) and $P\left(\varnothing\right) = 0$ (impossible event);\\ $\bullet$ $P\left(\overline{E}\right) = 1 - P\left(E\right)$.\\ Comparing, only %s is correct." % dung)
        cauTN += MC_SA_answer_text(
            r"Which of the following statements about probability is \textbf{true}?",
            dung, [SAI[j] for j in bo], giai, 0, 0, dang)
    return cauTN


def L10_C9_B27_VD155_TL_A_01(socau, dong=1):
    """Tự luận: gieo hai con xúc xắc - mô tả không gian mẫu và tính xác suất."""
    gt = []
    while len(gt) < socau:
        tong = _rd.randint(4, 10)
        if tong not in gt:
            gt.append(tong)

    cauTN = ''
    for tong in gt:
        thuan_loi = [(i, j) for i in range(1, 7) for j in range(1, 7) if i + j == tong]
        k = len(thuan_loi)
        from math import gcd as _gcd
        g = _gcd(k, 36)
        debai = ("Two fair dice are rolled simultaneously. Let $E$ be the event ``the sum of the dots on the two dice is $%d$''." % tong)
        ds_abcd = [
            ("Find the number of elements of the sample space.", r"36",
             r"Each die has $6$ outcomes, and the two dice are rolled simultaneously, so each outcome of the experiment is a pair $\left(i; j\right)$.\\ Hence $n\left(\Omega\right) = 6\cdot 6 = 36$."),
            ("Find the probability of event $E$.",
             r"\dfrac{%d}{%d}" % (k // g, 36 // g),
             r"The outcomes favorable to $E$ are the pairs with sum $%d$:\\ $%s$, a total of $n\left(E\right) = %d$ pairs.\\ Hence $P\left(E\right) = \dfrac{n\left(E\right)}{n\left(\Omega\right)} = \dfrac{%d}{36} = \dfrac{%d}{%d}$."
             % (tong, ", ".join(r"\left(%d; %d\right)" % c for c in thuan_loi),
                k, k, k // g, 36 // g)),
        ]
        cauTN += TL_answer_text(debai, ds_abcd, 0, 0, dong)
    return cauTN


def L10_C9_B27_TH151_MC_A_01(socau, dang=1):
    """Tính xác suất của biến cố bằng định nghĩa cổ điển.

    Gieo hai con xúc xắc cân đối - thí nghiệm đơn giản nhất mà học sinh
    lập được không gian mẫu đầy đủ ($n(\\Omega)=36$), đúng mức Thông hiểu:
    chỉ cần đếm số kết quả thuận lợi rồi chia.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta
    (mapping L10_C9_B27_TH151_MC_A da co san nhung chua co ham).
    """
    def _phan_so(tu, mau):
        g = math.gcd(tu, mau)
        tu, mau = tu // g, mau // g
        if mau == 1:
            return "$%d$" % tu
        return "$\\dfrac{%d}{%d}$" % (tu, mau)

    da_ra = []
    ket_qua = ""
    while len(da_ra) < socau:
        # tong tu 3 den 11 de so ket qua thuan loi luon >= 2
        tong = random.randint(3, 11)
        if tong in da_ra:
            if len(set(range(3, 12))) <= len(da_ra):
                break
            continue
        da_ra.append(tong)

        # so cap (a;b) voi a+b = tong, 1 <= a,b <= 6
        cap = [(a, tong - a) for a in range(1, 7) if 1 <= tong - a <= 6]
        thuan_loi = len(cap)
        dapso = _phan_so(thuan_loi, 36)

        liet_ke = "; ".join("$(%d;%d)$" % (a, b) for a, b in cap)
        debai = ("Two fair, homogeneous dice are rolled simultaneously. Find the probability of event $A$: ``The sum of the dots on the two dice is $%d$''." % tong)

        giai = ("Each die has $6$ faces, so the number of possible outcomes is\\\\\n$n(\\Omega) = 6 \\cdot 6 = 36$.\\\\\nThe outcomes favorable to $A$ are: %s.\\\\\nHence $n(A) = %d$.\\\\\nTherefore $P(A) = \\dfrac{n(A)}{n(\\Omega)} = \\dfrac{%d}{36} = %s$."
                % (liet_ke, thuan_loi, thuan_loi,
                   dapso.strip("$")))

        # nhieu: dem thua/thieu mot cap, hoac chia nham cho 6 (so mat mot con)
        ung_vien = [_phan_so(thuan_loi + 1, 36),
                    _phan_so(thuan_loi - 1, 36),
                    _phan_so(thuan_loi, 6),
                    _phan_so(thuan_loi + 2, 36),
                    _phan_so(thuan_loi, 12)]
        dsnhieu = _ba_nhieu9(dapso, ung_vien,
                             buoc=lambda k: _phan_so(thuan_loi + 2 + k, 36))
        ket_qua += MC_SA_answer_text(debai, dapso, dsnhieu, giai, 0, 0, dang)
    return ket_qua


# ==========================================================
# Bốn dạng còn thiếu hàm của chương 9 (Mapping đã khai từ trước).
# CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
# ==========================================================

def _so_tp(x, n=2):
    """Số thập phân theo cách viết Việt Nam (dấu phẩy), bỏ đuôi 0 thừa."""
    s = ("%%.%df" % n) % float(x)
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return s.replace(".", ".")


def L10_C9_B26_NB143_SA_A_01(socau):
    """Số phần tử của không gian mẫu.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.
    """
    PHEP_THU = [
        ("Toss a coin {n_chu} times consecutively", lambda n: 2 ** n,
         [2, 3, 4, 5],
         r"Each toss has $2$ outcomes (tails or heads). Tossing {n_chu} times gives $n(\Omega) = 2^{{{n}}} = {kq}$."),
        ("Roll a fair die {n_chu} times", lambda n: 6 ** n,
         [1, 2],
         r"Each roll has $6$ outcomes. Rolling {n_chu} times gives $n(\Omega) = 6^{{{n}}} = {kq}$."),
    ]
    gt = []
    while len(gt) < socau:
        i = random.randrange(len(PHEP_THU))
        n = random.choice(PHEP_THU[i][2])
        if (i, n) not in gt:
            gt.append((i, n))

    cau = ""
    for i, n in gt:
        mau, tinh, _ds, mau_giai = PHEP_THU[i]
        kq = tinh(n)
        n_chu = num2words(n, lang="en")
        debai = (mau.format(n_chu=n_chu) +
                 r" and observe the results. What is the number of elements of the sample space $n(\Omega)$?")
        giai = mau_giai.format(n_chu=n_chu, n=n, kq=kq)
        # math_type luôn dựng bốn phương án rồi mới bỏ đi khi dang=2, nên
        # câu trả lời ngắn vẫn phải truyền đủ ba phương án nhiễu.
        nhieu = _ba_nhieu9(kq, [kq * 2, kq // 2, kq + n, kq - n],
                           buoc=lambda t: kq + 10 * t)
        cau += MC_SA_answer_const(debai, kq, nhieu, giai, 0, 0, 2)
    return cau


def L10_C9_B26_TH150_MC_A_01(socau, dang=1):
    r"""Mô tả không gian mẫu và biến cố khi tung đồng xu, gieo xúc xắc.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.

    Phương án nhiễu là các TẬP HỢP khác của cùng phép thử, nên chắc chắn
    chỉ có một phương án đúng.
    """
    DONG_XU = {
        "The two tosses give the same result": r"\{SS;\ NN\}",
        "The two tosses give different results": r"\{SN;\ NS\}",
        "Heads appears at least once": r"\{SN;\ NS;\ NN\}",
        "The first toss shows tails": r"\{SS;\ SN\}",
    }
    XUC_XAC = {
        "The number of dots is a prime number": r"\{2;\ 3;\ 5\}",
        "The number of dots is even": r"\{2;\ 4;\ 6\}",
        "The number of dots is greater than $4$": r"\{5;\ 6\}",
        "The number of dots is a divisor of $6$": r"\{1;\ 2;\ 3;\ 6\}",
    }

    gt = []
    while len(gt) < socau:
        loai = random.choice(["xu", "xx"])
        bang = DONG_XU if loai == "xu" else XUC_XAC
        mo_ta = random.choice(list(bang.keys()))
        if (loai, mo_ta) not in gt:
            gt.append((loai, mo_ta))

    cauTN = ""
    for loai, mo_ta in gt:
        bang = DONG_XU if loai == "xu" else XUC_XAC
        dung = "$A = %s$" % bang[mo_ta]
        nhieu = ["$A = %s$" % v for k, v in bang.items() if k != mo_ta]

        if loai == "xu":
            debai = (r"A coin is tossed twice consecutively; let $S$ denote tails and $N$ denote heads. The sample space is $\Omega = \{SS;\ SN;\ NS;\ NN\}$. Let $A$ be the event ``%s''. Which of the following statements is \textbf{true}?" % mo_ta)
            giai = (r"Listing the outcomes of $\Omega = \{SS;\ SN;\ NS;\ NN\}$ that satisfy ``%s'', we get" % mo_ta)
            nhieu.append(r"$A = \{SS;\ SN;\ NS;\ NN\}$")
        else:
            debai = (r"A fair, homogeneous die is rolled and the number of dots is observed. The sample space is $\Omega = \{1;\ 2;\ 3;\ 4;\ 5;\ 6\}$. Let $A$ be the event ``%s''. Which of the following statements is \textbf{true}?" % mo_ta)
            giai = (r"Checking each element of $\Omega = \{1;\ 2;\ 3;\ 4;\ 5;\ 6\}$ for whether it satisfies ``%s'', we get" % mo_ta)
            nhieu.append(r"$A = \{1;\ 2;\ 3;\ 4;\ 5;\ 6\}$")

        giai = giai + "\\\\\n" + dung + "."
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
    return cauTN


def L10_C9_B26_TH150_SA_A_01(socau):
    r"""Số phần tử của biến cố.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.

    Gieo hai con xúc xắc nên $n(\Omega) = 36$; học sinh phải đếm được số
    cặp $(a; b)$ thoả mãn điều kiện - đúng mức Thông hiểu.
    """
    DIEU_KIEN = [
        ("The sum of the dots on the two dice is $%d$",
         lambda s: lambda a, b: a + b == s, [5, 6, 7, 8, 9]),
        ("The sum of the dots on the two dice is divisible by $%d$",
         lambda k: lambda a, b: (a + b) % k == 0, [3, 4, 5]),
        ("The numbers of dots on the two dice differ by $%d$",
         lambda d: lambda a, b: abs(a - b) == d, [1, 2, 3]),
    ]
    gt = []
    while len(gt) < socau:
        i = random.randrange(len(DIEU_KIEN))
        t = random.choice(DIEU_KIEN[i][2])
        if (i, t) not in gt:
            gt.append((i, t))

    cau = ""
    for i, t in gt:
        mau, tao, _ds = DIEU_KIEN[i]
        kiem = tao(t)
        cap = [(a, b) for a in range(1, 7) for b in range(1, 7) if kiem(a, b)]
        kq = len(cap)
        mo_ta = mau % t

        debai = ("Two fair, homogeneous dice are rolled simultaneously. Let $A$ be the event ``%s''. Find the number of elements $n(A)$ of event $A$." % mo_ta)

        liet_ke = "; ".join("$(%d;%d)$" % (a, b) for a, b in cap)
        giai = ("Each outcome is a pair $(a; b)$ where $a$, $b$ are the numbers of dots on the first and second dice respectively, so $n(\\Omega) = 6\\cdot 6 = 36$.\\\\\nThe outcomes favorable to $A$ are: %s.\\\\\nHence $n(A) = %d$." % (liet_ke, kq))

        nhieu = _ba_nhieu9(kq, [36 - kq, kq * 2, kq + 1, kq - 1],
                           buoc=lambda t: kq + 2 * t)
        cau += MC_SA_answer_const(debai, kq, nhieu, giai, 0, 0, 2)
    return cau


def L10_C9_B27_TH152_SA_A_01(socau):
    r"""Xác suất của biến cố đối.

    CLAUDE THEM 28/09/2026 - co Lan kiem tra lai ID va mo ta.

    Số liệu chọn sao cho $P(\overline{A})$ là SỐ THẬP PHÂN HỮU HẠN: câu
    trả lời ngắn chấm bằng cách so khớp đúng chuỗi, nếu đáp số là phân số
    vô hạn tuần hoàn như $\dfrac{5}{6}$ thì học sinh làm đúng vẫn có thể
    gõ ra số khác.
    """
    BO = []
    for N in (20, 25, 40, 50):
        for k in range(3, 10):
            m = N // k                      # số bội của k trong [1; N]
            p = 1 - m / N
            if abs(p * 100 - round(p * 100)) < 1e-9 and 0 < m < N:
                BO.append((N, k, m, p))

    gt = []
    thu = 0
    while len(gt) < socau and thu < 200:
        thu += 1
        i = random.randrange(len(BO))
        if i not in gt:
            gt.append(i)

    cau = ""
    for i in gt:
        N, k, m, p = BO[i]
        debai = (r"A positive integer not exceeding $%d$ is chosen at random. Let $A$ be the event ``The chosen number is divisible by $%d$''. Find the probability of the complement event $\overline{A}$ (write the result as a decimal)." % (N, k))

        giai = (r"The sample space consists of the numbers $1;\ 2;\ \ldots;\ %d$, so $n(\Omega) = %d$." % (N, N) +
                "\\\\\nThe numbers divisible by $%d$ and not exceeding $%d$ are $%d;\\ %d;\\ \\ldots;\\ %d$, a total of $%d$ numbers, so $n(A) = %d$."
                % (k, N, k, 2 * k, m * k, m, m) +
                "\\\\\nHence $P(A) = \\dfrac{%d}{%d} = %s$."
                % (m, N, _so_tp(m / N, 3)) +
                "\\\\\nSince $\\overline{A}$ is the complement of $A$,\\\\\n$P\\left(\\overline{A}\\right) = 1 - P(A) = 1 - %s = %s$."
                % (_so_tp(m / N, 3), _so_tp(p, 3)))

        nhieu = _ba_nhieu9(_so_tp(p, 3),
                           [_so_tp(1 - p, 3), _so_tp(p / 2, 3),
                            _so_tp(m / k / N, 4), _so_tp(1 - p / 2, 3)],
                           buoc=lambda t: _so_tp(p - t / 100.0, 3))
        cau += MC_SA_answer_text(debai, _so_tp(p, 3), nhieu, giai, 0, 0, 2)
    return cau
