r"""Đa dạng CÂU DẪN dùng chung cho các chương cũ (cô Lan 29/12/2026: "rà soát lại cả những chương trước, tạo thêm
biến thể câu dẫn khác nhau để chọn random ngay trong ID").

Cuối tệp chương:   ap_dung_chung(globals(), r"^L10_C1_.*_\d\d$")
Hai lớp: bảng mẫu câu viết tay (mau_cau.py) xét trước, rồi tới các luật chung dưới đây.
Mỗi luật là (biểu thức chính quy, các cách viết tương đương). Chỉ đổi lời hỏi thường gặp (Cho..., Tính..., Tìm...,
Khẳng định nào sau đây...) ở phần đề, KHÔNG đụng công thức, số liệu, hình vẽ, phương án, lời giải, phần dẫn lịch sử.
Dùng bộ sinh ngẫu nhiên riêng nên số liệu của câu không đổi. Tệp nằm trong python_bank_en thì dùng luật tiếng Anh.
Tắt để kiểm tra toán trên lời văn gốc:  cach_hoi_chung.BAT = False
"""
import functools
import random
import re

import mau_cau

BAT = True
P = r"\x00\d+\x01"                                     # một công thức, hình, bảng, câu trích (đã che đi)
S = r"(?:^|(?<=[.?!:] )|(?<=[.?!:]\n)|(?<=\\\\)|(?<=\\\\\n)|(?<=\\\\ )|(?<=\\item )|(?<=\{ )|(?<=\{\n)|(?<=\n\n))"      # đầu câu
_CHE = re.compile(r"\\begin\{(tikzpicture|tabular|tabularx|array)\}.*?\\end\{\1\}|``.*?''|\\SA\[\d+\]\{(?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*\}"
                  r"|\$\$.*?\$\$|\$[^$]*\$|(?<!\\)%[^\n]*", re.S)


def _hoa(s):
    return s[:1].upper() + s[1:]


def _thuong(s):
    return s[:1].lower() + s[1:]


N = (r"(?:cặp tập hợp|tập hợp|mệnh đề|khẳng định|phát biểu|công thức|đẳng thức|hệ thức|bất phương trình|hệ bất phương trình"
     r"|phương trình|tình huống|số liệu|vectơ|điểm|hình|câu|hệ|số)")
VAT = (r"(?:hai |ba |bốn |các )?(?:tam giác|tứ giác|hình|tập hợp|tập con|bất phương trình|hệ bất phương trình|mệnh đề|góc|vectơ"
       r"|điểm|số gần đúng|số đúng|mẫu số liệu|biểu thức|số)\b")


def _luat_viet():
    def nao_sau(m):
        n = m[1]
        return [m[0], "%s nào sau đây " % _hoa(n), "Trong các %s dưới đây, %s nào " % (n, n), "Trong những %s sau đây, %s nào " % (n, n)]

    def nao_dau(m):
        n = _thuong(m[1])
        return [m[0], "Trong các %s sau, %s nào " % (n, n), "Trong các %s dưới đây, %s nào " % (n, n), "Trong những %s sau đây, %s nào " % (n, n)]

    def dem(m):
        n = m[1]
        return [m[0], "Trong các %s dưới đây, có bao nhiêu %s " % (n, n), "Trong số các %s sau, có bao nhiêu %s " % (n, n),
                "Trong những %s sau đây, có bao nhiêu %s " % (n, n)]

    def xet(m):
        n = m[1]
        return [m[0], "Mỗi %s sau đây đúng hay sai?" % n, "Hãy cho biết mỗi %s sau đúng hay sai." % n,
                "Trong các %s sau, %s nào đúng, %s nào sai?" % (n, n, n), "Xét tính đúng, sai của từng %s dưới đây." % n]

    def tinh_ct(m, che):
        ct, lam = m[1], m[2] or ""
        g = che[int(ct[1:-1])]
        ra = [m[0], "Hãy tính %s%s." % (ct, lam)]
        if "=" not in g and "," not in g and not re.search(r"\\cap|\\cup|\\setminus|C_", g) and ("cdot" in g or not re.search(r"\\overrightarrow|\\vec", g)):
            ra += ["%s bằng bao nhiêu%s?" % (ct, lam), "Hỏi %s bằng bao nhiêu%s?" % (ct, lam)]
        return ra

    def tinh_dl(m):
        x, lam = m[1], m[2] or ""
        ra = [m[0], "Hãy tính %s%s." % (x, lam), "Tìm %s%s." % (x, lam)]
        if not re.search(r"\b(?:và|các|mỗi|theo|rồi|từ đó)\b|=|;|,", x):
            ra += ["%s bằng bao nhiêu%s?" % (_hoa(x), lam), "Hỏi %s bằng bao nhiêu%s?" % (x, lam)]
        return ra

    khong_xet = lambda ds: lambda m, che, ca: [m[0]] + [x for x in ds(m) if not (("Xét" in x or "xét" in x) and re.search(r"[Xx]ét ", ca))]
    return [
        (S + r"Trong các (%s) (?:sau đây|sau|dưới đây), \1 nào " % N, nao_sau),
        (S + r"(%s) nào (?:sau|dưới) đây " % N.replace("(?:", "(?:(?i:", 1).replace(")", "))", 1), nao_dau),
        (S + r"Trong các (%s) sau, có bao nhiêu \1 " % N, dem),
        (S + r"Xét tính đúng,? sai của (?:các|mỗi) (%s) sau[.:]" % N, xet),
        (S + r"Cho mẫu số liệu(?: sau)?:", lambda m: [m[0], "Một mẫu số liệu được ghi lại như sau:", "Các giá trị của một mẫu số liệu như sau:", "Xét mẫu số liệu sau:"]),
        (S + r"Cho tam giác (%s) có ((?:%s|,| |và)+)\." % (P, P),
         khong_xet(lambda m: ["Xét tam giác %s có %s." % (m[1], m[2]), "Tam giác %s có %s." % (m[1], m[2]), "Biết tam giác %s có %s." % (m[1], m[2])])),
        (S + r"Cho góc (%s) thoả mãn ((?:%s|,| |và)+)\." % (P, P),
         khong_xet(lambda m: ["Xét góc %s thoả mãn %s." % (m[1], m[2]), "Góc %s thoả mãn %s." % (m[1], m[2]), "Biết góc %s thoả mãn %s." % (m[1], m[2])])),
        (S + r"Trong mặt phẳng toạ độ (%s), cho " % P,
         khong_xet(lambda m: ["Trong mặt phẳng với hệ toạ độ %s, cho " % m[1], "Trên mặt phẳng toạ độ %s, cho " % m[1], "Trong mặt phẳng toạ độ %s, xét " % m[1]])),
        (S + r"Cho (?=%s)" % VAT, khong_xet(lambda m: ["Xét "])),
        (S + r"Tính (%s)( \(làm tròn[^)]*\))?\.(?=\s*(?:$|\}|\\|\Z))" % P, tinh_ct),
        (S + r"Tính ((?:độ dài|diện tích|bán kính|số đo|chu vi|khoảng cách|giá trị|chiều cao|độ lớn)(?:[^.?()\\{}\x00]|%s)*?)( \([^)]*\))?\.(?!\d)" % P, tinh_dl),
        (S + r"Tìm (?=[a-zđ\x00])", lambda m: ["Tìm ", "Hãy tìm ", "Xác định "]),
        (S + r"(?:Có tất cả bao nhiêu|Có bao nhiêu) ", lambda m: [m[0], "Có bao nhiêu ", "Có tất cả bao nhiêu ", "Hỏi có bao nhiêu "]),
        (S + r"Biết (?=%s|tứ phân vị|miền|mỗi|một|góc|điểm|tam giác)" % P, lambda m: [m[0], "Biết rằng ", "Cho biết "]),
        (r"(?<=\. )(Giá trị của (?:biểu thức )?%s|Độ dài (?:cạnh|đoạn thẳng) %s|Số đo góc %s|Diện tích (?:của )?(?:tam giác|hình) %s"
         r"|Góc giữa hai vectơ %s và %s|Tập hợp %s|Tỉ số %s) (bằng|là)(?=\s*(?:\}|\Z))" % ((P,) * 8),
         lambda m: [m[0], "Khi đó, %s %s" % (_thuong(m[1]), m[2]), "Ta có %s %s" % (_thuong(m[1]), m[2])]),
        (S + r"Gọi (?=%s(?:, %s| và %s)* (?:lần lượt )?là (?:trung điểm|hình chiếu|đường|giao điểm|chân|điểm đối xứng|số|tập hợp))" % (P, P, P),
         lambda m: ["Gọi ", "Kí hiệu "]),
        (S + r"Để ((?:[^.?,:\x00]|%s)*?) thì ((?:[^.?:\x00]|%s)*)\?" % (P, P), lambda m: [m[0], "%s để %s?" % (_hoa(m[2]), m[1]), "Hỏi %s để %s?" % (m[2], m[1])]),
        (S + r"(?:Hãy phát|Phát) biểu (?=mệnh đề)", lambda m: [m[0], "Phát biểu ", "Hãy phát biểu ", "Nêu "]),
        (S + r"(Viết|Liệt kê|Lập) (?=[a-zđ\x00])(?![^.?]*ta được)", lambda m: [m[0], "Hãy %s " % _thuong(m[1]), "Em hãy %s " % _thuong(m[1])]),
        (S + r"Dùng máy tính cầm tay, tính (%s) và làm tròn" % P, lambda m: [m[0], "Sử dụng máy tính cầm tay, tính %s rồi làm tròn" % m[1], "Tính %s bằng máy tính cầm tay và làm tròn" % m[1]]),
        (r" với (%s) là tham số( thực)?\." % P, lambda m: [m[0], " (%s là tham số%s)." % (m[1], m[2] or ""), ", trong đó %s là tham số%s." % (m[1], m[2] or "")]),
        (r"như hình vẽ bên(?=[.,])", lambda m: [m[0], "như trong hình bên", "như hình bên"]),
        (r" \(hình vẽ\)(?=[.,])", lambda m: [m[0], " (xem hình vẽ)", " như trong hình vẽ"]),
        (S + r"Hình bên là ", lambda m: ["Hình bên là ", "Hình vẽ bên là "]),
        (S + r"Tính (?=(?:tổng|xác suất|thể tích|vận tốc|gia tốc|đạo hàm|số|hệ số|li độ|độ cao|độ lệch chuẩn|góc|nồng độ|công|thời gian|tỉ số|phương sai|khối lượng)\b)",
         lambda m: ["Tính ", "Hãy tính ", "Tìm "]),
        (r" là bao nhiêu\?", lambda m: [" là bao nhiêu?", " bằng bao nhiêu?"]),
        # 01/01/2027 (cô Lan): TỪNG TÌNH HUỐNG phải có nhiều câu dẫn - luật dự phòng cho câu hỏi chưa khớp luật nào ở trên
        (S + r"(Biểu thức|Biến cố|Kết luận|Cặp số|Cặp lực|Số đặc trưng|Hoạt động|Cách viết) nào (?:sau|dưới) đây ", nao_dau),
        (S + r"Hỏi (?=[^\W\d_]|\x00)([^?\x02]*\b(?:bao nhiêu|mấy|nào|gì|bao xa)\b[^?\x02]*)\?", lambda m: [m[0], "%s?" % _hoa(m[1]), "Hãy cho biết %s." % m[1]]),
        (S + r"Từ các chữ số ([^?\x02]*?),? (?:có thể )?lập được bao nhiêu ([^?\x02]*)\?",
         lambda m: [m[0], "Từ các chữ số %s, có thể lập được bao nhiêu %s?" % (m[1], m[2]), "Hỏi từ các chữ số %s, lập được bao nhiêu %s?" % (m[1], m[2]),
                    "Với các chữ số %s, lập được tất cả bao nhiêu %s?" % (m[1], m[2])]),
        (S + r"((?:Có thể|Cần|Trong|Quán|Cửa hàng|Quầy|Bảng|Sơ đồ|Góc|Tốc độ|Diện tích|Khoảng|Giá trị|Chiều cao|Bình phương|Vật|Bạn|Mỗi|Một|Độ dài|Nhà mạng|Biến cố|Số đo|Tam giác|Nếu|Từ)(?= )"
         r"[^?.\x02]*\bbao nhiêu\b[^?\x02]*)\?", lambda m: [m[0], "Hỏi %s?" % _thuong(m[1]), "Hãy cho biết %s." % _thuong(m[1])]),
        (r"(?<=\. )((?:Số|Hệ số|Xác suất|Chiều cao|Khoảng cách|Diện tích|Độ dài|Biến cố đối|Không gian mẫu) [^?.:\x02]*) (bằng|là)(?=\s*(?:\}|\Z))",
         lambda m: [m[0], "Khi đó, %s %s" % (_thuong(m[1]), m[2]), "Như vậy, %s %s" % (_thuong(m[1]), m[2])]),
        (S + r"Hãy ước tính ", lambda m: ["Hãy ước tính ", "Em hãy ước tính ", "Ước tính "]),
        (r"\bhãy ước tính ", lambda m: ["hãy ước tính ", "em hãy ước tính ", "hãy tính gần đúng "]),
        (r"\bhãy tìm sai số ", lambda m: ["hãy tìm sai số ", "em hãy tính sai số ", "hãy xác định sai số "]),
        (S + r"Dùng (hai|ba) số hạng đầu tiên trong khai triển của (%s), ta được" % P,
         lambda m: [m[0], "Lấy %s số hạng đầu tiên trong khai triển của %s, ta được" % (m[1], m[2]), "Khi dùng %s số hạng đầu tiên trong khai triển của %s, ta được" % (m[1], m[2])]),
        (r"(?<![^\s{}\x01])(?<![a-zđà-ỹ,;] )(Tính|Tìm) (?=[a-zđ\x00\\])", lambda m: [m[0], "Hãy %s " % _thuong(m[1]), "Em hãy %s " % _thuong(m[1])]),
        (S + r"Hãy (tính|tìm) ", lambda m: [m[0], "%s " % _hoa(m[1]), "Em hãy %s " % m[1]]),
    ]


def _luat_anh():
    lenh = ["Calculate ", "Find ", "Compute ", "Determine "]
    NA = "statements|inequalities|systems|values|expressions|formulas|relations|equalities|identities|quantities|situations|vectors|data"

    def nao_anh(m):
        n = m[1]
        ra = [m[0], "Which of the following %s " % n, "Which one of the following %s " % n, "Which of the %s below " % n]
        return ra + (["Among the following %s, which one " % n] if m[2] else [])

    def dem_anh(m):
        n = m[1] or m[2]
        return ["How many of the following %s " % n, "Among the following %s, how many " % n, "Of the following %s, how many " % n]
    return [
        (S + r"(?:Calculate|Compute) (?=the |%s)" % P, lambda m: [m[0]] + lenh),
        (S + r"(?:Find|Determine) (?=the |%s|all )" % P, lambda m: [m[0], "Find ", "Determine ", "Work out "]),
        (S + r"Given (?=(?:(?:two|three|four|the|a|an|arbitrary|distinct|non-collinear|equilateral|open) )*(?:sentence|predicate|numbers?|approximation|triangles?|sets?|angles?|vectors?|points?|quadrilateral|parallelogram|square|rectangle|inequality|system|proposition|statement|sample)\b(?:[^.,?\x00]|%s|, (?=%s))*\.(?:\s|\}|$))" % (P, P),
         lambda m: ["Given ", "Consider ", "Suppose we are given "]),
        (S + r"In the coordinate plane (%s), given " % P, lambda m: [m[0], "In the plane with coordinate system %s, given " % m[1], "In the coordinate plane %s, consider " % m[1]]),
        (S + r"(?:Which of|Among) the following (%s)(?:, which one)? (?=(is |has |can |requires )?)" % NA, nao_anh),
        (S + r"(?:How many of the following (%s) |Among the following (%s), how many (?:\2 )?)" % (NA, NA), dem_anh),
        (S + r"Which of the following (?=(?:[a-z ]+ )?is )", lambda m: [m[0], "Which one of the following "]),
        (S + r"Determine whether (?:each of )?the following statements (?:is|are) true or false[.:]",
         lambda m: [m[0], "Is each of the following statements true or false?", "State whether each of the following statements is true or false."]),
        (S + r"How many ([a-z -]+?) are there([^?\x02]*)\?", lambda m: [m[0], "In total, how many %s are there%s?" % (m[1], m[2]), "Find the number of %s%s." % (m[1], m[2])]),
        (S + r"How many (?=[a-z ]+ are there)", lambda m: ["How many ", "In total, how many "]),
        (r"as shown in the figure(?=[.,])", lambda m: [m[0], "as in the figure"]),
        (r"\((?:see figure|as shown in the figure)\)", lambda m: ["(see figure)", "(as shown in the figure)", "(see the figure)"]),
        (r"\(round(?:ed)?(?: the result)? to the nearest ([a-z ]+)\)",
         lambda m: ["(rounded to the nearest %s)" % m[1], "(round the result to the nearest %s)" % m[1], "(round your answer to the nearest %s)" % m[1]]),
        (S + r"State (?=the (?:converse|negation))", lambda m: ["State ", "Write down ", "Give "]),
        # 01/01/2027: luật dự phòng cho câu hỏi tiếng Anh chưa khớp luật nào ở trên
        (S + r"Estimate the ", lambda m: ["Estimate the ", "Give an estimate for the ", "Find an estimate for the "]),
        (S + r"In how many ways can ([^?\x02]*)\?", lambda m: [m[0], "In how many different ways can %s?" % m[1], "In total, in how many ways can %s?" % m[1]]),
        (S + r"From the digits ([^?\x02]*?), how many ((?:[a-z-]+ )*natural numbers) can be formed([^?\x02]*)\?",
         lambda m: [m[0], "How many %s can be formed from the digits %s%s?" % (m[2], m[1], m[3]), "Find how many %s can be formed from the digits %s%s." % (m[2], m[1], m[3])]),
        (S + r"How many (?!more\b|of\b|million\b|times\b)((?:(?!\b(?:does|do|did|can|must|should)\b)[^?\x02])*)\?",
         lambda m: [m[0], "In total, how many %s?" % m[1], "Find how many %s." % m[1]] if re.search(r"\b(?:have|has|are|is|contain|take|include|belong)\b", m[1]) else [m[0]]),
        (S + r"How many (?=(?:different )?[a-z]+(?: [a-z]+)? (?:does|can|do) )(?!more\b|of\b|million\b|kilom|met|cent|deg|hour|min|sec|day|year)", lambda m: ["How many ", "In total, how many "]),
        (S + r"Using the first (two|three) terms of the expansion of (%s)," % P,
         lambda m: [m[0], "If we use the first %s terms of the expansion of %s," % (m[1], m[2]), "From the first %s terms of the expansion of %s," % (m[1], m[2])]),
    ]


_TU_DO = r"((?:[^.?:;()\\{}\x00]|\\(?:textbf|textit)\{[^{}\x00]*\}|%s)+?)" % P       # cụm chữ trong một câu
_TRONG_NGOAC = r"((?:[^()\\{}\x00]|%s)+?)" % P                 # cụm chữ trong ngoặc tròn, vd (đơn vị: cm)
_NAO = re.compile(r"nào (?:sau|dưới) đây|[wW]hich (?:of the following|one|result)|below")     # chỉ dùng được khi câu có phương án để chọn
_MAU = {}


def _lay_mau(anh):
    """Dịch bảng mẫu câu của mau_cau.py thành (biểu thức chính quy, thứ tự nhóm, các cách viết)."""
    if anh not in _MAU:
        kq = []
        for ds in mau_cau.doc(mau_cau.ANH if anh else mau_cau.VIET):
            goc, bt, nhom = ds[0], "", {}
            truoc = ""
            for manh in re.split(r"([@~]\d| )", goc):
                if manh == " ":
                    bt += r"\s+"
                elif re.fullmatch(r"[@~]\d", manh):
                    if manh in nhom:
                        bt += r"\%d" % nhom[manh]
                    else:
                        nhom[manh] = len(nhom) + 1
                        bt += "(%s)" % P if manh[0] == "@" else _TRONG_NGOAC if truoc.endswith("(") else _TU_DO
                else:
                    bt += re.escape(manh)
                truoc = manh
            bt = r"(?<![^\s{}\]])" + bt
            if goc[-1] in ".?":
                bt += r"(?=[\s}\\]|\Z)"
            elif goc[-1] != ":":                        # câu dẫn bỏ lửng, hoặc chỉ là phần đầu câu
                bt += r"(?=\s*(?:\}|\Z))" if re.search(r"(?:\bbằng|\blà|được|kết luận|\bis|equals|get|approximately|nào sau đây)$", goc) else r"(?=\s)"
            kq.append((re.compile(bt), nhom, ds))
        _MAU[anh] = kq
    return _MAU[anh]


def _viet(cach, m, nhom):
    def the(k):
        if k[0][0] == "^":
            return _hoa(m[nhom["~" + k[0][1]]])
        return m[nhom[k[0]]]
    return re.sub(r"[@~^]\d", the, cach)


_LUAT = {}


def _lay_luat(anh):
    if anh not in _LUAT:
        _LUAT[anh] = [(re.compile(a), b, b.__code__.co_argcount if hasattr(b, "__code__") else 1) for a, b in (_luat_anh() if anh else _luat_viet())]
    return _LUAT[anh]


def doi_cau_dan(de, rd, anh=False, co_pa=False):
    """Đổi lời hỏi trong phần đề `de` (chưa gồm phương án, lời giải) bằng bộ ngẫu nhiên rd; co_pa: câu có phương án A, B, C, D."""
    che = []

    def cat(m):
        che.append(m[0])
        return "\x00%d\x01" % (len(che) - 1)
    s = _CHE.sub(cat, de)
    giu = []                                           # đoạn đã đổi thì mẫu và luật sau không đổi nữa

    def cat_giu(x):
        giu.append(x)
        return "\x02%d\x03" % (len(giu) - 1)
    for bt, nhom, ds in _lay_mau(anh):
        s = bt.sub(lambda m: cat_giu(_viet(rd.choice(ds if co_pa else [x for x in ds if x == ds[0] or not _NAO.search(x)]), m, nhom)), s)
    for bt, cach, so_doi in _lay_luat(anh):
        def thay(m):
            if "\x02" in m[0]:
                return m[0]
            ds = cach(m) if so_doi == 1 else cach(m, che) if so_doi == 2 else cach(m, che, s)
            x = rd.choice(list(dict.fromkeys(ds)))
            return m[0] if x == m[0] else cat_giu(x)
        s = bt.sub(thay, s)
    while "\x02" in s:
        s = re.sub(r"\x02(\d+)\x03", lambda m: giu[int(m[1])], s)
    return re.sub(r"\x00(\d+)\x01", lambda m: che[int(m[1])], s)


YEU_CAU = ["", "", "Mỗi phát biểu sau đây đúng hay sai?", "Xét tính đúng, sai của các phát biểu sau.", "Hãy cho biết mỗi phát biểu sau đúng hay sai.",
           "Trong các phát biểu sau, phát biểu nào đúng, phát biểu nào sai?"]
YEU_CAU_ANH = ["", "", "Is each of the following statements true or false?", "State whether each of the following statements is true or false.",
               "Determine whether each statement below is true or false."]


def them_yeu_cau(de, rd, anh):
    """Câu Đúng/Sai chưa có lời yêu cầu thì có thể thêm một lời, chọn ngẫu nhiên."""
    if re.search(r"true or false|statements?|[đĐ]úng(?: hay|,| và|/) ?sai|[pP]hát biểu|[kK]hẳng định|[mM]ệnh đề" , _CHE.sub("", de)):
        return de
    yc = rd.choice(YEU_CAU_ANH if anh else YEU_CAU)
    return de.rstrip() + "\n" + yc + "\n" if yc else de


def doi_ca_chuoi(t, rd, anh=False):
    """Đổi câu dẫn của từng câu trong chuỗi LaTeX t; phần từ phương án trở đi giữ nguyên."""
    kq = []
    for cau in re.split(r"(?=\\begin\{(?:ex|bt)\})", t):
        dau = re.match(r"\\begin\{(?:ex|bt)\}[^\n]*\n", cau)
        i = dau.end() if dau else 0
        i += len(cau[i:]) - len(cau[i:].lstrip())      # đề có dấu cách ở đầu: vẫn phải đổi được câu đầu tiên (01/01/2027)
        e = re.search(r"\\(?:choice|shortans|loigiai|True)", cau)
        co_pa = bool(e) and bool(re.match(r"\\choice(?!TF)", cau[e.start():]))
        dung_sai = bool(e) and cau.startswith("\\choiceTF", e.start())
        e = e.start() if e else (len(cau) if dau else 0)
        if e <= i:
            kq.append(cau)
            continue
        de = doi_cau_dan(cau[i:e], rd, anh, co_pa)
        kq.append(cau[:i] + (them_yeu_cau(de, rd, anh) if dung_sai else de) + cau[e:])
    return "".join(kq)


def ap_dung_chung(kho, mau_ten):
    anh = "python_bank_en" in str(kho.get("__file__", ""))

    def boc(ham):
        @functools.wraps(ham)
        def moi(*a, **k):
            t = ham(*a, **k)
            if not BAT or not isinstance(t, str):
                return t
            return doi_ca_chuoi(t, random.Random(random.getrandbits(32)), anh)
        return moi

    for ten, ham in list(kho.items()):
        if re.match(mau_ten, ten) and callable(ham):
            kho[ten] = boc(ham)
