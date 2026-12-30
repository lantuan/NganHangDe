# -*- coding: utf-8 -*-
"""Bài 15 lớp 10 (Hàm số), các hàm thêm 29/12/2026: tính lại đáp án ĐỘC LẬP từ chính đề bài và hình vẽ."""
import importlib.util
import random
import re
import sys
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(GOC / "data" / "python_bank"))
_sp = importlib.util.spec_from_file_location("L10_C6_b15", GOC / "data/python_bank/toan10/L10_C6.py")
C6 = importlib.util.module_from_spec(_sp)
sys.modules[_sp.name] = C6
_sp.loader.exec_module(C6)
import cach_hoi  # noqa: E402
import pytest  # noqa: E402


@pytest.fixture(autouse=True)
def _loi_van_goc(monkeypatch):
    """Test toán đọc đề bằng mẫu câu gốc nên tắt phần đổi lời văn (đã có test_cach_hoi.py)."""
    monkeypatch.setattr(cach_hoi, "BAT", False)
B = "L10_C6_B15_"


def cau(ten, lan=250):
    """(câu dẫn, [(đúng?, phương án)], đáp số) của từng lần sinh."""
    for s in range(lan):
        random.seed(s)
        de = getattr(C6, B + ten)(1).split(r"\loigiai")[0]
        if "_SA_" in ten:
            kq = re.search(r"\\shortans\{\s*\$?(.*?)\$?\}", de).group(1).strip()
            assert len(kq) <= 4
            yield de.split(r"\shortans")[0], None, kq
        else:
            than, pa = de.split(r"\choice")
            pa = [x for x in pa.split("\n") if x.startswith("{")]
            pa = [(r"\True" in x, x[1:-1].replace(r"\True", "").strip()) for x in pa]
            assert len(pa) == 4 and len({x for _, x in pa}) == 4 and sum(d for d, _ in pa) == 1, pa
            yield than, pa, next(x for d, x in pa if d)


def so(s):
    return [int(x) for x in re.findall(r"-?\d+", s)]


def tinh(bt, x):
    """Giá trị biểu thức LaTeX đơn giản tại x."""
    bt = re.sub(r"\\left\|(.*?)\\right\|", r"abs(\1)", bt)
    bt = bt.replace("^", "**")
    bt = re.sub(r"(\d)x", r"\1*x", bt)
    return eval(bt, {"x": x, "abs": abs})


def diem_hinh(de):
    d = re.search(r"\\draw\[very thick\] (.*?);", de).group(1)
    return [tuple(int(float(v)) for v in p) for p in re.findall(r"\(([-\d.]+),([-\d.]+)\)", d)]


def test_cong_thuc_la_ham_so():
    def la_ham(ct):
        ct = ct.strip("$")
        return "y^2" not in ct and r"\left|y\right|" not in ct
    for de, pa, _ in cau("NB086_MC_A_02"):
        for dung, ct in pa:
            assert dung == (la_ham(ct) != (r"\textbf{không}" in de))


def test_tap_xac_dinh():
    for de, pa, _ in cau("NB087_MC_A_02"):
        can = re.search(r"\\sqrt\{(.*?)\}", de)
        bt = can.group(1) if can else re.search(r"\\dfrac\{\d+\}\{(.*?)\}", de).group(1)
        thuoc = {x for x in range(-40, 41) if (tinh(bt, x) >= 0 if can else tinh(bt, x) != 0)}
        for dung, p in pa:
            n = so(p)
            if "setminus" in p:
                t = set(range(-40, 41)) - {n[0]}
            elif not n:
                t = set(range(-40, 41))
            elif "+" in p:
                t = {x for x in range(-40, 41) if (x >= n[0] if r"\left[" in p else x > n[0])}
            else:
                t = {x for x in range(-40, 41) if (x <= n[0] if r"\right]" in p else x < n[0])}
            assert (t == thuoc) == dung, (de, p)
    for de, _, kq in cau("NB087_SA_A_02"):
        bt = re.search(r"\\sqrt\{(.*?)\}", de).group(1)
        assert tinh(bt, int(kq)) == 0
        assert (tinh(bt, int(kq) + 1) > 0) == (r"+\infty" in de)


def test_tap_gia_tri():
    for de, pa, _ in cau("NB087_MC_B_01"):
        y = [p[1] for p in diem_hinh(de)]
        for dung, p in pa:
            assert (so(p) == [min(y), max(y)]) == dung
    for de, _, kq in cau("NB087_SA_B_01"):
        y = [p[1] for p in diem_hinh(de)]
        assert int(kq) == max(y) - min(y) + 1


def test_hinh_do_thi_ham_so():
    """Lấy mẫu đường vẽ: là đồ thị hàm số khi không có hai điểm cùng x mà khác y rõ rệt."""
    def la_ham(h):
        d = re.search(r"\\draw\[very thick,smooth\] (.*?);", h).group(1)
        if "circle" in d:
            return False
        m = re.match(r"plot\[domain=(\S+?):([\d.]+).*?\] \(\{(.*?)\},\{(.*?)\}\)", d)
        if m:
            u, v = float(m[1]), float(m[2])
            f = [lambda t, e=e: eval(e.replace(r"\x", "t"), {"t": t}) for e in (m[3], m[4])]
            P = [(f[0](u + (v - u) * i / 400), f[1](u + (v - u) * i / 400)) for i in range(401)]
        else:
            N = [tuple(map(float, p)) for p in re.findall(r"\(([-\d.]+),([-\d.]+)\)", d)]
            P = [(a[0] + (b[0] - a[0]) * i / 200, a[1] + (b[1] - a[1]) * i / 200)
                 for a, b in zip(N, N[1:]) for i in range(201)]
        x = [p[0] for p in P]
        return all(b > a for a, b in zip(x, x[1:]) if a != b)
    for de, pa, _ in cau("NB089_MC_A_01", 80):
        for dung, h in pa:
            assert dung == (la_ham(h) != (r"\textbf{không}" in de)), h


def test_diem_thuoc_do_thi():
    for de, pa, _ in cau("NB089_MC_B_01"):
        bt = re.search(r"\$y = (.*?)\$", de).group(1)
        for dung, p in pa:
            x, y = so(p)
            assert (tinh(bt, x) == y) == dung
    for de, _, kq in cau("NB089_SA_B_01"):
        assert tinh(re.search(r"\$y = (.*?)\$", de).group(1), so(de)[0]) == int(kq)


def test_bang_va_hai_cong_thuc():
    for ten in ("TH088_MC_A_02", "TH088_SA_A_02"):
        for de, _, kq in cau(ten):
            X, Y = (so(re.search(r"\$%s\$ &(.*?)\\\\" % t, de).group(1)) for t in "xy")
            u, v = so(de.split(r"\end{center}")[1])
            f = dict(zip(X, Y))
            assert f[u] + f[v] == int(kq.strip("$"))
    for ten in ("TH088_MC_A_03", "TH088_SA_A_03"):
        for de, _, kq in cau(ten):
            m = re.search(r"cases\} (.*?) & .*?x < (-?\d+) \\\\ (.*?) & ", de)
            x = so(de.split(r"\end{cases}")[1])[0]
            assert tinh(m[1] if x < int(m[2]) else m[3], x) == int(kq.strip("$"))


def _chieu(P, a, b):
    """'tang' / 'giam' / None trên khoảng (a; b) của đường gấp khúc P."""
    d = {q[1] > p[1] for p, q in zip(P, P[1:]) if p[0] < b and q[0] > a}
    return None if len(d) > 1 else ("tang" if d.pop() else "giam")


def test_dong_bien_nghich_bien():
    for de, pa, _ in cau("TH090_MC_A_02"):
        P, hoi = diem_hinh(de), "tang" if "đồng biến" in de else "giam"
        for dung, p in pa:
            assert (_chieu(P, *so(p)) == hoi) == dung
    for de, _, kq in cau("TH090_SA_A_02"):
        P, hoi = diem_hinh(de), "tang" if "đồng biến" in de else "giam"
        k = [(p[0], q[0]) for p, q in zip(P, P[1:]) if _chieu(P, p[0], q[0]) == hoi]
        assert len(k) == 1 and sum(k[0]) == int(kq)


def test_vi_tri_lon_nhat_nho_nhat():
    for ten in ("TH091_MC_A_02", "TH091_SA_A_02"):
        for de, _, kq in cau(ten):
            P = diem_hinh(de)
            y = (max if "lớn nhất" in de else min)(p[1] for p in P)
            assert [p[0] for p in P if p[1] == y] == [int(kq.strip("$"))]


def _taxi(de):
    _, t, _, B, p1, _, p2, n = so(de.split(r"\choice")[0])[:8]
    return lambda x: sum(t if k == 1 else p1 if k <= B else p2 for k in range(1, x + 1)), n, B


def test_tien_taxi():
    for ten in ("VD092_MC_A_02", "VD092_SA_A_02"):
        for de, _, kq in cau(ten):
            f, x, B = _taxi(de)
            assert x > B and f(x) == so(kq)[0]
    for ten in ("VD092_MC_B_04", "VD092_SA_B_04"):
        for de, _, kq in cau(ten):
            f, tien, B = _taxi(de)
            assert so(kq)[0] > B and f(so(kq)[0]) == tien


# 30/12/2026: đề có thêm macro ẩn mã lỗi (gan_ma.py); test này đọc nguyên văn đề nên tắt mã, mã kiểm ở test_ma_loi_l10_gan_ma.py
import gan_ma as _gan_ma  # noqa: E402
import pytest as _pytest  # noqa: E402


@_pytest.fixture(autouse=True)
def _tat_ma():
    _gan_ma.BAT = False
    yield
    _gan_ma.BAT = True
