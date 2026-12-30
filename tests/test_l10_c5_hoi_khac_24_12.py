# -*- coding: utf-8 -*-
"""Các dạng / biến thể thêm 24/12/2026 (bộ đề kiểm tra chương 5, mã 1009-1012): tính lại đáp án ĐỘC LẬP từ chính đề bài."""
import importlib.util
import random
import re
import statistics as st
import sys
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(GOC / "data" / "python_bank"))
_sp = importlib.util.spec_from_file_location("L10_C5_hoi_khac", GOC / "data/python_bank/toan10/L10_C5.py")
C5 = importlib.util.module_from_spec(_sp)
sys.modules[_sp.name] = C5
_sp.loader.exec_module(C5)
SO = r"-?\d+(?:,\d+)?"


def f(s):
    return float(s.strip().strip("$").replace(",", "."))


def cau(ten, lan=150):
    """(đề, các phương án [(đúng?, chữ)], đáp số trả lời ngắn) của từng lần sinh."""
    for s in range(lan):
        random.seed(s)
        t = getattr(C5, ten)(1)
        de = t.split(r"\loigiai")[0]
        if "_SA_" in ten:
            kq = re.search(r"\\shortans\{\s*(.*?)\}", de).group(1)
            assert len(kq) <= 4
            yield de, None, kq
        else:
            than, pa = de.split(r"\choice")
            pa = [x for x in pa.split("\n") if x.startswith("{")]
            pa = [(r"\True" in x, x[1:-1].replace(r"\True", "").strip()) for x in pa]
            assert len(pa) == 4 and len({x for _, x in pa}) == 4 and sum(d for d, _ in pa) == 1, pa
            yield than, pa, next(x for d, x in pa if d)


def tpv(X):
    X, n = sorted(X), len(X)
    return st.median(X[:n // 2]), st.median(X), st.median(X[n - n // 2:])


def giua(de):
    return re.search(r"\\begin\{center\}(.*?)\\end\{center\}", de, re.S).group(1)


def test_sai_so_tuyet_doi_nguoc():
    for de, pa, _ in cau("L10_C5_B12_NB063_MC_A_03"):
        a, d = re.search(r"= (\d+)\$.*bằng \$(%s)\$" % SO, de, re.S).groups()
        for dung, x in pa:
            assert (abs(abs(f(a) - f(x)) - f(d)) < 1e-9) == dung


def test_tim_x_biet_tu_phan_vi():
    for de, pa, _ in cau("L10_C5_B13_TH074_MC_A_02"):
        X = re.findall(r"\$(x|\d+)\$", giua(de))
        k, q = re.search(r"Q_(\d) = (%s)" % SO, de).groups()
        for dung, x in pa:
            Y = [f(x) if v == "x" else float(v) for v in X]
            assert Y == sorted(Y)                       # nhiễu vẫn hợp thứ tự của mẫu
            assert (tpv(Y)[int(k) - 1] == f(q)) == dung


def test_do_lech_chuan_tu_tong():
    for ten in ("L10_C5_B14_TH082_MC_A_02", "L10_C5_B14_TH082_SA_A_02"):
        for de, _, kq in cau(ten):
            n = int(re.search(r"x_\{(\d+)\}", de).group(1))
            m = re.search(r"s = (\d+)\$", de)
            if m:
                assert f(kq) == n * int(m.group(1)) ** 2
            else:
                assert n * f(kq) ** 2 == int(re.search(r"= (\d+)\$\.\\end", de).group(1))


def test_nhap_sai_mot_so_lieu():
    gap = set()
    for ten in ("L10_C5_B13_VD077_MC_C_01", "L10_C5_B13_VD077_SA_C_01"):
        for de, _, kq in cau(ten):
            X = [int(v) for v in re.findall(r"\$(\d+)\$", giua(de))]
            cu, moi = map(int, re.search(r"\$(\d+)\$ thành \$(\d+)\$", de).groups())
            Y = X[:]
            Y[Y.index(cu)] = moi
            assert len(X) == 9 and X == sorted(X) and len(st.multimode(X)) == len(st.multimode(Y)) == 1
            a, b = tpv(X), tpv(Y)
            doi = [sum(X) != sum(Y), a[1] != b[1], st.mode(X) != st.mode(Y)]
            if "_SA_" in ten:
                assert int(kq) == sum(doi) + (a[0] != b[0]) + (a[2] != b[2])
            else:
                assert doi == ["trung bình" in kq, "trung vị" in kq, "mốt" in kq]
            gap.add(kq)
    assert len(gap) == 9                                # đủ 4 phương án đúng và 5 đáp số


def test_hai_bieu_do_cot():
    gap = set()
    for de, _, kq in cau("L10_C5_B14_VD083_MC_A_02"):
        P = []
        for hinh in de.split(r"\begin{scope}")[1:]:
            c = [(int(x), round(float(h) * 2)) for h, x in re.findall(r"rectangle \([\d.]+,([\d.]+)\);.*?\$(\d+)\$\}", hinh)]
            Z = [x for x, m in c for _ in range(m)]
            assert len(c) == 5 and len(Z) == 10
            P.append(Z)
        A, B = P
        assert st.mean(A) == st.mean(B) and max(A) - min(A) == max(B) - min(B)
        nho = st.pvariance(A) < st.pvariance(B)
        ben = re.search(r" ([AB]), vì \$s_A ([<>]) s_B", kq).groups()
        assert ben[1] == ("<" if nho else ">")
        assert (ben[0] == "A") == (nho == ("ổn định hơn" in de))
        gap.add(ben)
    assert len(gap) == 4


def test_dem_so_nguyen_bat_thuong():
    for ten in ("L10_C5_B13_VD078_MC_A_02", "L10_C5_B13_VD078_SA_A_03"):
        for de, _, kq in cau(ten):
            a, b = map(int, re.search(r"\\left\[(\d+); (\d+)\\right\]", de).groups())
            vach = {x: int(v) for x, v in re.findall(r"\\draw \(([\d.]+),0\.12\).*?\$(\d+)\$\}", de)}
            (x0, v0), (x1, v1) = list(vach.items())[0], list(vach.items())[-1]
            h = re.search(r"\\draw\[thick\] \(([\d.]+),0\.7\) rectangle \(([\d.]+),", de).groups()
            q1, q3 = (round(v0 + (float(t) - float(x0)) * (v1 - v0) / (float(x1) - float(x0))) for t in h)
            d = q3 - q1
            assert f(kq) == sum(1 for x in range(a, b + 1) if x < q1 - 1.5 * d or x > q3 + 1.5 * d)


def test_dem_quanh_so_trung_binh():
    for ten in ("L10_C5_B14_VD084_MC_C_01", "L10_C5_B14_VD084_SA_C_01"):
        for de, _, kq in cau(ten, 60):
            X = [int(v) for v in re.findall(r"\$(\d+)\$", giua(de))]
            assert len(X) == 20
            m, s = st.mean(X), st.pstdev(X)
            assert f(kq) == sum(1 for x in X if m - s <= x <= m + s)


def test_muc_dich_so_dac_trung():
    for _, pa, _ in cau("L10_C5_B14_NB085_MC_A_04", 40):
        assert not any(x.endswith(".") for _, x in pa)


def test_tf_a_02_doi_sang_so_diem():
    HAM = {"số trung bình": st.mean, "trung vị": st.median, "mốt": st.mode, "khoảng biến thiên": lambda Y: max(Y) - min(Y),
           "khoảng tứ phân vị": lambda Y: tpv(Y)[2] - tpv(Y)[0], "phương sai": st.pvariance}
    thay = {True: 0, False: 0}
    for s in range(300):
        random.seed(s)
        de = C5.L10_C5_TF_A_02(1).split(r"\loigiai")[0]
        bang = [[int(v) for v in re.findall(r"\$(\d+)\$", h)] for h in re.search(r"\\hline (.*?)\\end\{tabular", de, re.S).group(1).split(r"\hline")[:2]]
        X = [x for x, m in zip(*bang) for _ in range(m)]
        m = re.search(r"\{(\\True )?Ban tổ chức .*? được tặng \$(\d+)\$ điểm .*? được cộng \$(\d+)\$ điểm\. Khi đó, (.*?) của mẫu số liệu về \\textbf\{số điểm\} của \$\d+\$ học sinh bằng \$(%s)\$" % SO, de)
        Y = [int(m.group(3)) * x + int(m.group(2)) for x in X]
        dung = abs(HAM[m.group(4)](Y) - f(m.group(5))) < 1e-9
        assert dung == bool(m.group(1)), de
        thay[dung] += 1
    assert min(thay.values()) > 90


# 30/12/2026: đề có thêm macro ẩn mã lỗi (gan_ma.py); test này đọc nguyên văn đề nên tắt mã, mã kiểm ở test_ma_loi_l10_gan_ma.py
import gan_ma as _gan_ma  # noqa: E402
import pytest as _pytest  # noqa: E402


@_pytest.fixture(autouse=True)
def _tat_ma():
    _gan_ma.BAT = False
    yield
    _gan_ma.BAT = True
