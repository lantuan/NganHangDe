r"""GẮN MÃ LỖI cho phương án nhiễu mà không đổi cách sinh câu (cô Lan 29/12/2026: "bật mã lỗi, gắn vào ID python").

Trong hàm sinh câu, bọc giá trị ứng với một lỗi:   _ml(81, a + b)      -> trả lại đúng a + b, đồng thời ghi nhớ mã 81.
Giá trị đi qua khâu lọc, làm tròn, viết LaTeX như cũ. Khi câu được dựng (MC_SA_answer_text, MC_SA_answer_const,
TF_baitoan_du), mỗi phương án nhiễu được so với các giá trị đã ghi nhớ: khớp đúng MỘT mã thì gắn mã đó (math_type.loi);
khớp hai mã khác nhau, hoặc không khớp, thì để trống (hệ thống chấm .00). Phương án đã có mã sẵn thì giữ nguyên.

Cuối tệp chương:   gan_ma.ap_dung(globals(), r"^L10_C5_.*_\d\d$")
Đơn vị kiến thức của từng ý câu Đúng/Sai: data/ma_loi/don_vi_y.json  {"L10_C5_TF_A_01": [ý a, ý b, ý c, ý d]};
ý hỏi nhiều đơn vị thì viết [[từ khoá Việt|Anh, mã năng lực], ...], xét lần lượt.
Mã 01-79: bảng data/ma_loi/<chương>.json; 80-96: lỗi chung data/ma_loi/CHUNG_TOAN.json; 98: đọc đề chưa kĩ.
Tắt:  gan_ma.BAT = False
"""
import functools
import json
import math
import re
import sys
import threading
from pathlib import Path

import math_type as _M

BAT = True
_NHO = threading.local()
_SAN = {}                       # mã của các danh sách viết sẵn ngoài hàm, theo tệp chương
_SO = r"-?\d+(?:[.,]\d+)?"


def _kho():
    if not hasattr(_NHO, "d"):
        _NHO.d = {}
    return _NHO.d


def ml(ma, gia_tri, gom=False):
    """Ghi nhớ giá trị nhiễu ứng với mã lỗi, trả lại nguyên giá trị. Ghi theo chỗ gọi: lần gọi sau ở cùng chỗ thay lần trước
    (câu bị bỏ, sinh lại); gom=True (gọi trong vòng lặp) hoặc phát biểu dài thì giữ mọi giá trị.
    Danh sách viết sẵn ngoài hàm: ghi nhớ lâu dài cho cả tệp chương, chỉ so nguyên văn."""
    if BAT and ma:
        f = sys._getframe(1)
        if f.f_locals is f.f_globals:
            _SAN.setdefault(id(f.f_globals), {}).setdefault(_chuan(gia_tri), set()).add("%02d" % int(ma))
        else:
            rieng = str(gia_tri) if gom or (isinstance(gia_tri, str) and len(gia_tri) > 12) else None
            _kho()[(f.f_code, f.f_lasti, rieng)] = (ma, gia_tri)
    return gia_tri


def _bang(a, b):
    x, y = _la_so(a), _la_so(b)
    return type(a) is type(b) and a == b if x is None or y is None else abs(x - y) < 1e-9


def noi(goc, moi):
    """moi là cách viết khác của giá trị đã ghi nhớ goc (ví dụ bộ hệ số -> phương trình): cho moi mang cùng mã."""
    if BAT:
        ma = {m for m, v in _kho().values() if _bang(v, goc)}
        if len(ma) == 1:
            _kho()[("noi", str(moi))] = (ma.pop(), moi)
        elif ma:                                  # hai lỗi cho cùng một kết quả: không gắn mã
            for m in ma:
                _kho()[("noi", str(moi), m)] = (m, moi)
    return moi


def _chuan(s):
    s = re.sub(r"\\True|\\khoaloi\{[^{}]*\}|\\(?:left|right|displaystyle|,|;|!|:)(?![a-zA-Z])", "", str(s))
    s = s.replace("{,}", ",").replace("$", "").strip()
    while s.startswith("{") and s.endswith("}"):
        s = s[1:-1].strip()
    return re.sub(r"\s+", "", s).rstrip(".")


def _so(s):
    """(giá trị thực, số chữ số thập phân) của một số viết bằng LaTeX; None nếu không phải một số."""
    don = re.fullmatch(r"\s*\$([^$]*)\$[^$\\\d]*", str(s))              # "$12$ kg" -> 12
    t = (don.group(1) if don else str(s)).replace("$", "").replace("{,}", ",").replace(r"\left", "").replace(r"\right", "")
    t = re.sub(r"^\s*[A-Za-z]\s*=\s*", "", t)                                 # "m = 3" -> 3
    t = re.sub(r"\\text\{[^{}]*\}|\\mathrm\{[^{}]*\}|\^\{?\\circ\}?|\\%|\\[ ,;!:]|~", " ", t)
    t = re.sub(r"\\, ?|(?<=\d) (?=\d{3}\b)", "", t.replace(r"\,", "")).strip().rstrip(".")
    if re.fullmatch(_SO, t):
        x = t.replace(",", ".")
        return float(x), len(x.split(".")[1]) if "." in x else 0
    t = re.sub(r"\\[dt]?frac", "#", t).replace(r"\pi", "(3.141592653589793)").replace(r"\cdot", "*")
    for _ in range(6):
        cu = t
        t = re.sub(r"\\sqrt\{([^{}]*)\}", r"(sqrt(\1))", t)
        t = re.sub(r"#\{([^{}]*)\}\{([^{}]*)\}", r"((\1)/(\2))", t)
        t = re.sub(r"\\sqrt(\d)", r"(sqrt(\1))", t)
        t = re.sub(r"#(\d)(\d)", r"((\1)/(\2))", t)
        if t == cu:
            break
    t = re.sub(r"(?<![a-z])a(?:\^\{?[23]\}?)?(?![a-z])", "(1)", t).replace(",", ".")
    t = re.sub(r"(?<=[\d)])\s*(?=\(|sqrt)", "*", re.sub(r"\s+", "", t))
    if not t or re.sub(r"sqrt|[\d.()+\-*/]", "", t):
        return None
    try:
        return float(eval(t, {"__builtins__": {}}, {"sqrt": math.sqrt})), None
    except Exception:
        return None


def _la_so(v):
    if isinstance(v, (bool, str)):
        return None
    try:
        kh = getattr(v, "free_symbols", None)            # độ dài theo a (sympy): lấy a = 1, như trong _so
        return float(v.subs({k: 1 for k in kh}) if kh else v)
    except Exception:
        return None


def _khop(s, v):
    """Phương án s (chuỗi LaTeX) có phải là giá trị v đã ghi nhớ không."""
    if isinstance(v, (tuple, list)):
        w = [_la_so(x) for x in v]
        co = [float(x.replace(",", ".")) for x in re.findall(_SO, str(s).replace("{,}", ","))]
        return None not in w and len(co) == len(w) and all(abs(a - b) < 1e-9 for a, b in zip(co, w))
    if _chuan(s) == _chuan(v):
        return True
    a = _so(s)
    if a is None:
        return False
    b, le = _la_so(v), None
    if b is None:
        c = _so(v)
        if c is None:
            return False
        b, le = c
    if abs(a[0] - b) < 1e-9 * max(1, abs(b)):
        return True
    n = a[1]
    return bool(n and le is None and abs(a[0] - b) <= 0.5 * 10 ** -n + 1e-9)


def _tim_ma(s):
    ma = {"%02d" % int(m) for m, v in _kho().values() if _khop(s, v)}
    if not ma:
        ma = _SAN.get(getattr(_NHO, "g", None), {}).get(_chuan(s), set()).copy()
    return ma.pop() if len(ma) == 1 else None


def _boc_mc(goc):
    @functools.wraps(goc)
    def bao(debai, dapso, dsnhieu, *a, **k):
        if BAT:
            moi = []
            for x in dsnhieu:
                m = None if getattr(x, "khoa", None) or _khop(x, dapso) else _tim_ma(x)
                moi.append(_M.loi(m, x) if m else x)
            dsnhieu = moi
            _kho().clear()
        return goc(debai, dapso, dsnhieu, *a, **k)
    bao._gan_ma = True
    return bao


def _boc_tf(goc, don_vi):
    @functools.wraps(goc)
    def bao(debai, ds_abcd, *a, **k):
        dv = don_vi.get(getattr(_NHO, "ten", None))
        if BAT and dv:
            moi = []
            for mnl_, nhom in zip(dv, ds_abcd):
                ds, mnl = [], mnl_
                for y in nhom:
                    t = str(y[0])
                    if not isinstance(mnl_, str):          # ý hỏi nhiều đơn vị: nhận theo từ khoá trong phát biểu (Việt | Anh)
                        mnl = next(m for bt, m in mnl_ if re.search(bt, t))
                    if r"\khoaloi" not in t:
                        t = _M.y_dung(mnl, t) if r"\True" in t else _M.y_sai(mnl, _tim_ma(t) or 0, t)
                    ds.append([t] + list(y[1:]))
                moi.append(ds)
            ds_abcd = moi
            _kho().clear()
        return goc(debai, ds_abcd, *a, **k)
    bao._gan_ma = True
    return bao


def _boc_ham(ten, ham, g):
    @functools.wraps(ham)
    def bao(*a, **k):
        cu, _NHO.ten = getattr(_NHO, "ten", None), ten
        _NHO.g = id(g)
        _kho().clear()
        try:
            return ham(*a, **k)
        finally:
            _NHO.ten = cu
            _kho().clear()
    return bao


def ap_dung(g, mau_ten):
    """Gọi MỘT lần ở cuối tệp chương, trước phần đổi câu dẫn."""
    tep = Path(__file__).resolve().parents[1] / "ma_loi" / "don_vi_y.json"
    don_vi_y = {t: y for t, y in json.loads(tep.read_text(encoding="utf-8")).items() if re.match(mau_ten, t)}
    for ten in ("MC_SA_answer_text", "MC_SA_answer_const"):
        if ten in g and not getattr(g[ten], "_gan_ma", False):
            g[ten] = _boc_mc(g[ten])
    if don_vi_y and "TF_baitoan_du" in g:
        g["TF_baitoan_du"] = _boc_tf(g["TF_baitoan_du"], don_vi_y)
    for ten, ham in list(g.items()):
        if callable(ham) and re.match(mau_ten, ten) and "_TL_" not in ten:
            g[ten] = _boc_ham(ten, ham, g)
