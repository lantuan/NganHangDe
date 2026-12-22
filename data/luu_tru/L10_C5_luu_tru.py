"""Hàm BỎ KHỎI ngân hàng L10_C5 (cô Lan 22/12/2026) - chỉ lưu, không chạy.

VD070_MC_A, VD070_SA_A: đếm dòng sai trong bảng tổng (cô Lan: "đề này quá dở").
VD070_TL_A: tự luận dùng cùng bảng tổng.
VD078_MC_A_01, VD078_SA_A_01, VD078_SA_A_02, VD078_TL_A_01, VD084_MC_A_01, VD084_SA_A_01: bản cũ hỏi giá trị ngoại lệ duy nhất, hoặc ghi sẵn giá trị ngoại lệ trên biểu đồ hộp.
"""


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
                 r"Có bao nhiêu %s có số liệu \textbf{không chính xác}?" % bc[4])
        cauTN += MC_SA_answer_text(debai, dung, nhieu, _giai_bang_tong(bc, dong, sai), 0, 0, dang)
    return cauTN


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
                 r"Có bao nhiêu %s có số liệu không chính xác?" % bc[4])
        dap = str(len(sai))
        nhieu = [str(x) for x in range(0, 6) if x != len(sai)][:3]
        cau += MC_SA_answer_text(debai, dap, nhieu, _giai_bang_tong(bc, dong, sai), 0, 0, 2)
    return cau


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
        debai = (r"Biểu đồ hộp sau mô tả một mẫu số liệu. Giá trị nào là "
                 r"\textbf{giá trị ngoại lệ} của mẫu?")
        giai = (r"Đọc trên biểu đồ hộp: $Q_1 = %s$, $Q_2 = %s$, $Q_3 = %s$."
                % (_xx5(q1), _xx5(q2), _xx5(q3)) +
                "\\\\\n"
                r"Khoảng tứ phân vị $\Delta_Q = Q_3 - Q_1 = %s - %s = %s$."
                % (_xx5(q3), _xx5(q1), _xx5(delta)) +
                "\\\\\n"
                r"Giá trị $x$ là ngoại lệ khi "
                r"$x < Q_1 - 1{,}5\Delta_Q$ hoặc $x > Q_3 + 1{,}5\Delta_Q$."
                "\\\\\n"
                r"$Q_1 - 1{,}5\Delta_Q = %s$; $Q_3 + 1{,}5\Delta_Q = %s$."
                % (_xx5(duoi), _xx5(tren)) +
                "\\\\\n"
                r"Chỉ có $%s > %s$ nên $%s$ là giá trị ngoại lệ; $%s$ và "
                r"$%s$ vẫn nằm trong khoảng cho phép."
                % (_xx5(ngoai), _xx5(tren), _xx5(ngoai), _xx5(nho),
                   _xx5(lon)))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, hinh, 0, dang)
    return cauTN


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
        debai = (r"Biểu đồ hộp bên mô tả một mẫu số liệu. Tìm giá trị ngoại "
                 r"lệ của mẫu.")
        giai = (r"Đọc trên biểu đồ: $Q_1 = %s$, $Q_3 = %s$ nên "
                r"$\Delta_Q = %s$." % (_xx5(q1), _xx5(q3), _xx5(delta)) +
                "\\\\\n"
                r"Ngưỡng trên $Q_3 + 1{,}5\Delta_Q = %s$; ngưỡng dưới "
                r"$Q_1 - 1{,}5\Delta_Q = %s$."
                % (_xx5(q3 + 1.5 * delta), _xx5(q1 - 1.5 * delta)) +
                "\\\\\n"
                r"Chỉ có $%s$ vượt ngưỡng trên nên đó là giá trị ngoại lệ."
                % _xx5(ngoai))
        nhieu = _ba_nhieu5(_xx5(ngoai), [_xx5(lon), _xx5(nho), _xx5(q3)],
                           buoc=lambda t: _xx5(ngoai + t))
        cau += MC_SA_answer_text(debai, _xx5(ngoai), nhieu, giai, hinh, 0, 2)
    return cau


# CLAUDE THEM 29/09/2026 - VD070 (co Lan: "la dang van dung. vay khong hoi
# kieu so nao, ma phai la co bao nhieu so"). Bang nhieu dong, moi dong co
# hai thanh phan va cot tong; MOT SO dong tong bi ghi sai - hoc sinh phai
# kiem tra tung dong moi dem duoc.
_BOI_CANH_TONG = [
    ("Bảng sau ghi số học sinh nam, nữ và sĩ số của các lớp khối 10:",
     ("Lớp", "Nam", "Nữ", "Sĩ số"), ["10A1", "10A2", "10A3", "10A4", "10A5", "10A6"],
     (14, 24), "lớp", "sĩ số"),
    ("Bảng sau ghi số sản phẩm đạt chuẩn, không đạt chuẩn và tổng số sản phẩm "
     "của các tổ trong một ngày:",
     ("Tổ", "Đạt", "Không đạt", "Tổng"), ["Tổ 1", "Tổ 2", "Tổ 3", "Tổ 4", "Tổ 5", "Tổ 6"],
     (40, 70), "tổ", "tổng số sản phẩm"),
    ("Bảng sau ghi số vé người lớn, vé trẻ em và tổng số vé một rạp chiếu phim "
     "bán được trong các ngày:",
     ("Ngày", "Người lớn", "Trẻ em", "Tổng"), ["Thứ Hai", "Thứ Ba", "Thứ Tư",
                                             "Thứ Năm", "Thứ Sáu", "Thứ Bảy"],
     (60, 150), "ngày", "tổng số vé"),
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
    return (r"Với mỗi %s, cột ``%s'' phải bằng tổng hai cột ``%s'' và ``%s''."
            % (don_vi, cot[3], cot[1], cot[2]) +
            "\\\\\n" + r"Kiểm tra từng dòng: " + kiem + "." +
            "\\\\\n" +
            r"Các %s ghi sai: %s. Vậy có $%d$ %s có số liệu không chính xác."
            % (don_vi, ", ".join(ten[k] for k in sai), len(sai), don_vi))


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
                 "\n" + r"Biết rằng hai cột ``%s'' và ``%s'' được ghi đúng." % (cot[1], cot[2]))
        hoi_a = r"Có bao nhiêu %s có số liệu không chính xác? Đó là những %s nào?" % (don_vi, don_vi)
        giai_a = _giai_bang_tong(bc, hang, sai)
        hoi_b = (r"Nếu cộng cột ``%s'' như trong bảng thì được bao nhiêu? Tính lại "
                 r"%s đúng của cả bảng." % (cot[3], tong_ten))
        giai_b = (r"Cộng cột ``%s'' như trong bảng: $%s = %d$." %
                  (cot[3], " + ".join(str(t) for _a, _b, t in hang), tong_ghi) +
                  "\\\\\n" +
                  r"Vì hai cột ``%s'', ``%s'' đúng nên %s đúng là "
                  r"$%d + %d = %d$." % (cot[1], cot[2], tong_ten,
                                        sum(a for a, _b, _t in hang),
                                        sum(b for _a, b, _t in hang), tong_dung) +
                  "\\\\\n" +
                  r"Số liệu trong bảng lệch $%d$ so với thực tế." % abs(tong_ghi - tong_dung))
        ds_abcd = [(hoi_a, r"%d" % len(sai), giai_a),
                   (hoi_b, r"%d" % tong_dung, giai_b)]
        cauTN += TL_answer_text(debai, ds_abcd, 0, 0, dong)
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
        debai = (r"Cho mẫu số liệu đã sắp xếp theo thứ tự không giảm:"
                 "\\\\\n" + r"\begin{center}" + _bang(Z) + r"\end{center}" +
                 "\n" + r"Giá trị nào của mẫu là \textbf{giá trị ngoại lệ}?")
        giai = (r"$Q_1 = %s$, $Q_3 = %s$ nên "
                r"$\Delta_Q = %s - %s = %s$."
                % (_xx5(q1), _xx5(q3), _xx5(q3), _xx5(q1), _xx5(delta)) +
                "\\\\\n"
                r"Ngưỡng dưới: $Q_1 - 1{,}5\Delta_Q = %s$; ngưỡng trên: "
                r"$Q_3 + 1{,}5\Delta_Q = %s$." % (_xx5(duoi), _xx5(tren)) +
                "\\\\\n"
                r"Số liệu nằm ngoài hai ngưỡng ấy là giá trị ngoại lệ: "
                r"$%s$." % ", ".join(_xx5(x) for x in ngoai) +
                "\\\\\n"
                r"Các số liệu còn lại đều nằm trong đoạn "
                r"$\left[%s;\ %s\right]$." % (_xx5(duoi), _xx5(tren)))
        cauTN += MC_SA_answer_text(debai, dung, nhieu, giai, 0, 0, dang)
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
        debai = (r"Cho mẫu số liệu đã sắp xếp theo thứ tự không giảm:"
                 "\\\\\n" + r"\begin{center}" + _bang(Z) + r"\end{center}" +
                 "\n" + r"Tìm giá trị ngoại lệ của mẫu số liệu.")
        giai = (r"$Q_1 = %s$, $Q_3 = %s$, $\Delta_Q = %s$."
                % (_xx5(q1), _xx5(q3), _xx5(delta)) +
                "\\\\\n"
                r"Ngưỡng dưới $%s$, ngưỡng trên $%s$."
                % (_xx5(duoi), _xx5(tren)) +
                "\\\\\n"
                r"Chỉ có $%s$ nằm ngoài hai ngưỡng nên đó là giá trị ngoại "
                r"lệ." % _xx5(kq))
        nhieu = _ba_nhieu5(_xx5(kq), [_xx5(max(x for x in Z if x != kq)),
                                      _xx5(min(Z)), _xx5(q3)],
                           buoc=lambda t: _xx5(kq + t))
        cau += MC_SA_answer_text(debai, _xx5(kq), nhieu, giai, 0, 0, 2)
    return cau


def L10_C5_B13_VD078_SA_A_02(socau, dang=2):
    r"""Tìm giá trị ngoại lệ của mẫu 10 số (đúng một giá trị ngoại lệ, quy ước tứ phân vị KNTT). Biến thể _02 từ câu cố định
    L10_C5_B13_VD078_SA_A_CD001. CLAUDE THEM 09/12/2026 - co Lan duyet lai."""
    cau = ""
    for _ in range(socau):
        debai, dap, nhieu, giai, _p = _cd10_c5_vd078()
        cau += MC_SA_answer_const(debai, dap, nhieu + [str(i) for i in range(1, 30)], giai, 0, 0, dang)
    return cau


def _cd10_c5_vd078():
    while True:
        v = sorted(random.sample(range(-5, 70), 10))
        q1, q2, q3 = _cd10_q10(v)
        dq = q3 - q1
        lo, hi = q1 - _CdFr(3, 2) * dq, q3 + _CdFr(3, 2) * dq
        ngoai = [t for t in v if t < lo or t > hi]
        if len(ngoai) == 1 and dq > 0:
            break
    debai = ("Cho mẫu số liệu thống kê sau\n\\[ %s\\]\nTrong các giá trị của mẫu số liệu trên, hãy tìm giá trị ngoại lệ của mẫu số liệu.\\\\"
             % "".join("%d \\quad " % t for t in v)[:-7].join(["", ""]) if False else
             "Cho mẫu số liệu thống kê sau\n\\[ %s\\]\nTrong các giá trị của mẫu số liệu trên, hãy tìm giá trị ngoại lệ của mẫu số liệu.\\\\"
             % " \\quad ".join(str(t) for t in v))
    giai = (r"Từ bảng số liệu ta tìm được số trung vị $Q_2=\dfrac{%d+%d}{2}=%s$, tứ phân vị thứ nhất $Q_1=%d$, tứ phân vị thứ ba $Q_3=%d$ và khoảng tứ phân vị $\Delta_Q=%d-%d=%d$. Ta có "
            r"\[\left[Q_1-1{,}5\Delta_Q;Q_3+1{,}5\Delta_Q\right]=\left[%s;%s\right].\]" "\n"
            r"Từ đó ta có $%d$ là số liệu ngoại lệ duy nhất của mẫu số liệu."
            % (v[4], v[5], _cd10_dec(q2, 2), q1, q3, q3, q1, dq, _cd10_dec(lo, 2), _cd10_dec(hi, 2), ngoai[0]))
    nhieu = [str(t) for t in (v[0], v[-1], int(q1), int(q3), v[1], v[-2]) if t != ngoai[0]]
    return debai, str(ngoai[0]), nhieu, giai, {"v": v, "ngoai": ngoai}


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
        debai = (r"Biểu đồ hộp bên mô tả thời gian (phút) đi từ nhà đến "
                 r"trường của một nhóm học sinh.")

        hoi_a = r"Đọc ba tứ phân vị $Q_1$, $Q_2$, $Q_3$ từ biểu đồ."
        giai_a = (r"Hai cạnh của hộp cho $Q_1 = %s$ và $Q_3 = %s$; vạch "
                  r"đứng trong hộp cho $Q_2 = %s$."
                  % (_xx5(q1), _xx5(q3), _xx5(q2)))

        hoi_b = r"Tính khoảng tứ phân vị $\Delta_Q$."
        giai_b = (r"$\Delta_Q = Q_3 - Q_1 = %s - %s = %s$ (phút)."
                  % (_xx5(q3), _xx5(q1), _xx5(delta)))

        hoi_c = r"Tìm giá trị ngoại lệ của mẫu và giải thích."
        giai_c = (r"Giá trị $x$ là ngoại lệ khi "
                  r"$x < Q_1 - 1{,}5\Delta_Q$ hoặc $x > Q_3 + 1{,}5\Delta_Q$."
                  "\\\\\n"
                  r"$Q_1 - 1{,}5\Delta_Q = %s$; $Q_3 + 1{,}5\Delta_Q = %s$."
                  % (_xx5(q1 - 1.5 * delta), _xx5(q3 + 1.5 * delta)) +
                  "\\\\\n"
                  r"Điểm $%s$ nằm ngoài ngưỡng trên nên là giá trị ngoại "
                  r"lệ - có một học sinh đi mất nhiều thời gian hơn hẳn các "
                  r"bạn." % _xx5(ngoai))

        ds_abcd = [(hoi_a, r"Q_1 = %s,\ Q_2 = %s,\ Q_3 = %s"
                    % (_xx5(q1), _xx5(q2), _xx5(q3)), giai_a),
                   (hoi_b, r"\Delta_Q = %s" % _xx5(delta), giai_b),
                   (hoi_c, r"%s" % _xx5(ngoai), giai_c)]
        cauTN += TL_answer_text(debai, ds_abcd, hinh, 0, dong)
    return cauTN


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


def _cd10_q10(v):
    """n=10 da sap xep: (Q1, Q2, Q3) theo KNTT."""
    return _CdFr(v[2]), _CdFr(v[4] + v[5], 2), _CdFr(v[7])
