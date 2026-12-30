# -*- coding: utf-8 -*-
"""L10_C8_B24_NB131/132/133 (cô Lan 29/12/2026): không hỏi "bài toán nào là..."; hỏi công thức hoặc cho số cụ thể,
phương án để nguyên 5!, A_5^3, C_5^3. Tính lại độc lập: đúng một phương án bằng đáp số, bốn phương án khác giá trị."""
import importlib.util
import random
import re
import sys
from math import comb, factorial, perm
from pathlib import Path

import pytest

GOC = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(GOC / "data" / "python_bank"))


def bo_ma_loi(m):
    """Test này chỉ xét nội dung toán: tắt macro ẩn mã lỗi (mã lỗi kiểm ở test_ma_loi_l10_c8_c9.py)."""
    m.loi, m.y_dung, m.y_sai = (lambda k, x: x), (lambda d, x: x), (lambda d, k, x: x)
    m.CHU_PAC = {k: (d, [str(x) for x in n]) for k, (d, n) in m.CHU_PAC.items()}      # bảng hằng đã gắn mã lúc nạp tệp
    return m


def nap(b):
    sp = importlib.util.spec_from_file_location("c8nb_" + b, GOC / "data" / b / "toan10" / "L10_C8.py")
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return bo_ma_loi(m)


M = {b: nap(b) for b in ("python_bank", "python_bank_en")}


def gia_tri(s, n=None, k=None):
    s = s.strip("$ ").replace(r"\cdot", "*")
    s = re.sub(r"\\dfrac\{(.*)\}\{(.*)\}$", r"(\1)/(\2)", s)
    if n is not None:
        s = re.sub(r"\bn\(", "n*(", s)
        s = re.sub(r"n", str(n), s)
        s = re.sub(r"k", str(k), s)
    s = re.sub(r"A_\{(\d+)\}\^\{(\d+)\}", r"perm(\1,\2)", s)
    s = re.sub(r"C_\{(\d+)\}\^\{(\d+)\}", r"comb(\1,\2)", s)
    s = re.sub(r"\((\d+)-(\d+)\)!", r"factorial(\1-\2)", s)
    s = re.sub(r"(\d+)!", r"factorial(\1)", s)
    s = re.sub(r"\)factorial", ")*factorial", s)
    s = re.sub(r"\^\{(\d+)\}", r"**\1", s)
    return eval(s, {"perm": perm, "comb": comb, "factorial": factorial})


@pytest.mark.parametrize("b", list(M))
@pytest.mark.parametrize("ma,loai", [("131", "P"), ("132", "A"), ("133", "C")])
def test_dung_mot_dap_an(b, ma, loai):
    f, de_khac = getattr(M[b], "L10_C8_B24_NB%s_MC_A_01" % ma), set()
    for s in range(400):
        random.seed(s)
        t = f(1)
        de = t[:t.index("\\choice")].split("\n", 1)[1]
        assert "bài toán" not in de
        pa = re.findall(r"^(?:\\choice)?\{(\\True )?(\$.*\$)\}$", t, re.M)
        assert len(pa) == 4 and sum(bool(x) for x, _ in pa) == 1, t
        so = [int(x) for x in re.findall(r"\$([1-9]\d*)\$", de)]
        chu = not so or "$n$" in de or "A_n^k" in de or "C_n^k" in de
        n, k = (7, 3) if chu else (max(so), min(so))
        if not chu and loai != "P":
            assert 2 <= k < n
        dap = {"P": factorial(n), "A": perm(n, k), "C": comb(n, k)}[loai]
        gt = [gia_tri(x, *((n, k) if chu else ())) for _, x in pa]
        assert len(set(gt)) == 4, t
        assert [g == dap for g in gt] == [bool(x) for x, _ in pa], t
        assert all("!" in x or "_" in x or "^" in x or "n(" in x for _, x in pa)      # không phương án nào đã tính ra số
        de_khac.add(re.sub(r"\$\d+\$", "#", de))
    assert len(de_khac) >= 14


@pytest.mark.parametrize("ma", ["131", "132", "133"])
def test_nhieu_cau_khong_trung(ma):
    random.seed(1)
    t = getattr(M["python_bank"], "L10_C8_B24_NB%s_MC_A_01" % ma)(10)
    assert t.count("\\begin{ex}") == 10


@pytest.mark.parametrize("b", list(M))
@pytest.mark.parametrize("ma,cong", [("125", True), ("126", False)])
def test_quy_tac_dem(b, ma, cong):
    """TH125, TH126: biểu thức đếm chưa tính; tính lại từ các số trong đề."""
    f = getattr(M[b], "L10_C8_B23_TH%s_MC_A_01" % ma)
    for s in range(300):
        random.seed(s)
        t = f(1)
        de = t[:t.index("\\choice")]
        so = [int(x) for x in re.findall(r"\$(\d+)\$", de)]
        assert len(so) in (2, 3)
        dap = sum(so) if cong else so[0] * so[1] * (so[2] if len(so) == 3 else 1)
        pa = re.findall(r"^(?:\\choice)?\{(\\True )?(\$.*\$)\}$", t, re.M)
        gt = [gia_tri(x) for _, x in pa]
        assert len(pa) == 4 and len(set(gt)) == 4, t
        assert [g == dap for g in gt] == [bool(x) for x, _ in pa], t
        assert not any(re.fullmatch(r"\$\d+\$", x) for _, x in pa)
