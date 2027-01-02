"""Đa dạng LỜI VĂN của câu hỏi (cô Lan 29/12/2026): cùng số liệu, cùng đáp án, khác cách hỏi.

Mỗi tệp chương khai báo ở cuối tệp:
  CACH_HOI = [[mẫu gốc, cách 2, cách 3, ...], ...]   @1, @2... là một công thức $...$ hoặc một số.
  BOI_CANH = [(biểu thức tên hàm, [[(từ gốc, từ thay), ...], ...]), ...]   đổi tên người, đồ vật trong cả câu.
rồi gọi  ap_dung(globals(), r"^L10_C6_.*_\\d\\d$", CACH_HOI, BOI_CANH).

Chỉ đổi chữ ở phần đề (trước \\loigiai), không đụng phương án A, B, C, D và số liệu.
Bản Anh dùng cùng thứ tự luật nên cùng hạt giống thì hai bản cùng số liệu.
Tắt để kiểm tra toán trên lời văn gốc:  cach_hoi.BAT = False
"""
import functools
import random
import re

BAT = True
_O = r"(\$[^$]*\$|\d+(?:,\d+)?)"


@functools.lru_cache(maxsize=None)          # 01/01/2027: tệp chương được nạp lại ở mỗi câu, không dựng lại hàng trăm biểu thức
def _bieu_thuc(mau):
    """Mẫu có @1, @2... -> biểu thức chính quy; khoảng trắng nào cũng khớp."""
    kq, co = [], set()
    for p in re.split(r"(@\d)", mau):
        if not re.fullmatch(r"@\d", p):
            kq.append(r"\s+".join(re.escape(x) for x in re.split(r"\s+", p)))
        elif p in co:                       # @1 lặp lại: phải đúng công thức đã gặp
            kq.append("(?P=o%s)" % p[1])
        else:
            co.add(p)
            kq.append("(?P<o%s>%s)" % (p[1], _O[1:-1]))
    return re.compile("".join(kq))


def dich_luat(cach_hoi):
    return [(_bieu_thuc(d[0]), d) for d in cach_hoi]


def _doi_de(de, luat):
    tim, che = [], [False] * len(de)
    for bt, ds in luat:
        for m in bt.finditer(de):
            a, b = m.span()
            if any(che[a:b]) or (a and de[a - 1].isalnum()) or (b < len(de) and de[b].isalnum()):
                continue
            che[a:b] = [True] * (b - a)
            tim.append((a, b, m, ds))
    # rút theo thứ tự luật (giống nhau ở bản Việt và bản Anh), rồi thay từ cuối lên đầu
    thay = []
    for a, b, m, ds in tim:
        i = random.randrange(len(ds))
        if i:
            thay.append((a, b, re.sub(r"@(\d)", lambda k: m.group("o" + k.group(1)), ds[i])))
    for a, b, chu in sorted(thay, reverse=True):
        de = de[:a] + chu + de[b:]
    return de


def _la_phat_bieu(d):
    """Luật chỉ có cách viết trần thuật (không có câu hỏi "...?", câu lệnh "Viết ... ." chen vào phát biểu Đúng/Sai)."""
    return not any(x.rstrip()[-1:] in ".?:" for x in d)


def _doi_boi_canh(cau, ten, boi_canh):
    for ham, cac_cach in boi_canh:
        goc = cac_cach[0][0][0]
        if not re.search(ham, ten) or not re.search(r"\b(?:%s|%s)" % (
                re.escape(goc), re.escape(goc[0].upper() + goc[1:])), cau):
            continue
        for tu, moi in cac_cach[random.randrange(len(cac_cach))]:
            if tu != moi:
                cau = re.sub(r"\b%s" % re.escape(tu), lambda m: moi, cau)
                cau = re.sub(r"\b%s" % re.escape(tu[0].upper() + tu[1:]), lambda m: moi[0].upper() + moi[1:], cau)
    return cau


def doi_cach_hoi(s, ten, luat, boi_canh=()):
    """Đổi lời văn từng câu trong chuỗi LaTeX s do hàm `ten` sinh ra."""
    if not BAT or not isinstance(s, str):
        return s
    kq = []
    for cau in re.split(r"(?=\\begin\{(?:ex|bt)\})", s):
        k = re.search(r"\\(?:choice(?![a-zA-Z])|shortans|loigiai)", cau)
        k = k.start() if k else len(cau)
        t = cau.find(r"\choiceTF")
        if 0 <= t < k:      # Đúng/Sai: câu dẫn dùng mọi luật; bốn phát biểu chỉ dùng luật mà mọi cách viết vẫn là phát biểu
            de = _doi_de(cau[:t], luat) + _doi_de(cau[t:k], [x for x in luat if _la_phat_bieu(x[1])])
        else:
            de = _doi_de(cau[:k], luat)
        kq.append(_doi_boi_canh(de + cau[k:], ten, boi_canh))
    return "".join(kq)


def ap_dung(kho, mau_ten, cach_hoi, boi_canh=()):
    luat = dich_luat(cach_hoi)

    def boc(ten, ham):
        @functools.wraps(ham)
        def moi(*a, **k):
            return doi_cach_hoi(ham(*a, **k), ten, luat, boi_canh)
        return moi

    for ten, ham in list(kho.items()):
        if re.match(mau_ten, ten) and callable(ham):
            kho[ten] = boc(ten, ham)


def mot_cach(t):
    """"cách 1 || cách 2 || ..." -> lấy ngẫu nhiên một cách viết (BAT = False: luôn lấy cách 1)."""
    ds = t.split(" || ")
    i = random.randrange(len(ds))
    return ds[i if BAT else 0]
