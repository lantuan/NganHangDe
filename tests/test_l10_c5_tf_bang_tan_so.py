"""L10_C5_TF_A_01, TF_B_01, TF_C_01, TF_D_01 (22/12/2026): Đúng/Sai cho bằng BẢNG TẦN SỐ.

Kiểm đáp án ĐỘC LẬP: đọc bảng trong đề, tự tính lại bằng Fraction, rồi so đúng/sai
của TẤT CẢ phát biểu trong bốn kho (không chỉ bốn phát biểu được rút ra đề).
"""
import collections
import importlib.util
import math
import random
import re
import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

BANK = Path(__file__).resolve().parent.parent / "data" / "python_bank"
if str(BANK) not in sys.path:
    sys.path.insert(0, str(BANK))
_sp = importlib.util.spec_from_file_location("L10_C5_tf", BANK / "toan10" / "L10_C5.py")
M = importlib.util.module_from_spec(_sp)
_sp.loader.exec_module(M)


def _so(t):
    return F(t.replace("{,}", ".").replace(",", "."))


def _tv(Z):
    n = len(Z)
    return F(Z[n // 2]) if n % 2 else F(Z[n // 2 - 1] + Z[n // 2], 2)


def _dac_trung(Z):
    Z, n = sorted(Z), len(Z)
    tb = sum(map(F, Z)) / n
    q1, q3 = _tv(Z[:n // 2]), _tv(Z[n - n // 2:])
    dem = collections.Counter(Z)
    return {"số trung bình": tb, "trung vị": _tv(Z), "mốt": F(max(dem, key=dem.get)),
            "tứ phân vị thứ nhất": q1, "tứ phân vị thứ ba": q3, "khoảng biến thiên": F(Z[-1] - Z[0]),
            "khoảng tứ phân vị": q3 - q1, "phương sai": sum((x - tb) ** 2 for x in Z) / n}


def _dung(t, Z):
    """Phát biểu t đúng hay sai với mẫu Z - tính lại từ đầu."""
    dt, n = _dac_trung(Z), len(Z)
    tb, tv, ps = dt["số trung bình"], dt["trung vị"], dt["phương sai"]
    s = math.sqrt(ps)
    so = [_so(x) for x in re.findall(r"\$(\d+(?:,\d+)?)\$", t)]
    if "bị ghi nhầm" in t:
        Y = sorted(Z)
        assert Y[-1] == so[0]
        Y[-1] = int(so[1])
        a, b = _dac_trung(Z), _dac_trung(Y)
        doi = {k: a["khoảng " + k] != b["khoảng " + k] for k in ("biến thiên", "tứ phân vị")}
        if "cả khoảng" in t:
            return set(doi.values()) == {"không thay đổi" not in t}
        k1, k2 = re.search(r"thì khoảng (.*?) thay đổi nhưng khoảng (.*?) không thay đổi", t).groups()
        return doi[k1] and not doi[k2]
    if t.startswith("Nếu gộp") and "gấp ba" in t:
        return (n * tb + 3 * n * (tb + so[0])) / (4 * n) == so[1]
    if t.startswith("Nếu gộp"):
        # dựng hẳn một mẫu thứ hai cùng cỡ rồi tính lại phương sai mẫu gộp
        tb2 = tb if "cùng số trung bình" in t else tb + so[0]
        ps2 = so[0] if "cùng số trung bình" in t else ps
        gop = (tb + tb2) / 2
        return (n * (ps + (tb - gop) ** 2) + n * (ps2 + (tb2 - gop) ** 2)) / (2 * n) == so[-1]
    if t.startswith("Nếu mỗi giá trị"):
        moi = [x + so[0] if "tăng thêm" in t else x * so[0] for x in Z]
        return _dac_trung(moi)["phương sai"] == so[1]
    if t.startswith("Mốt của mẫu số liệu là giá trị"):
        return "có tần số lớn nhất" in t
    if t.startswith("Khi sắp xếp mẫu"):
        return so == ([n // 2 + 1] if n % 2 else [n // 2, n // 2 + 1])
    if t.startswith("Tứ phân vị thứ nhất $Q_1$ là"):
        return "bên trái" in t
    if "nửa giữa" in t:
        return t.startswith("Khoảng tứ phân vị")
    if t.startswith("Nếu phương sai của một mẫu"):
        return ("càng nhỏ" in t) == ("tập trung" in t)
    if t.startswith("Nếu"):
        if "rồi cộng" in t:
            k, c = so[0], so[1]; moi = [x * k + c for x in Z]; he = k
        elif "cộng thêm" in t:
            moi, he = [x + so[0] for x in Z], 1
        elif "bớt đi" in t:
            moi, he = [x - so[0] for x in Z], 1
        elif "nhân" in t:
            moi, he = [x * so[0] for x in Z], so[0]
        else:
            moi, he = [x / so[0] for x in Z], 1 / so[0]
        duoi = t.split(" thì ", 1)[1]
        cuoi = so[-1]
        ten = next(x for x in list(dt) + ["độ lệch chuẩn"] if duoi.startswith(x + " "))
        if ten == "độ lệch chuẩn":
            v, w, ti = s, None, he          # sd mới = he * sd cũ
        else:
            v, w = dt[ten], _dac_trung(moi)[ten]
            ti = w / v if v else None
        duoi = duoi[len(ten) + 1:]
        if duoi == "không thay đổi":
            return ti == 1
        if duoi.startswith("tăng lên gấp"):
            return ti == cuoi
        if duoi.startswith("giảm đi") and duoi.endswith("lần"):
            return ti == 1 / cuoi
        if ten == "độ lệch chuẩn":
            assert he == 1
            return False                     # tăng/giảm một số đơn vị khác 0
        if duoi.startswith("tăng thêm"):
            return w - v == cuoi
        if duoi.startswith("giảm đi"):
            return v - w == cuoi
        assert duoi.startswith("mới bằng")
        return w == cuoi
    if t.startswith("Mốt"):
        return so[0] == dt["mốt"]
    if t.startswith("Trung vị của mẫu số liệu là"):
        return so == ([n // 2 + 1] if n % 2 else [n // 2, n // 2 + 1])
    if t.startswith("Số trung bình của mẫu số liệu được tính"):
        tu, mau = re.search(r"\\dfrac\{(.*)\}\{(\d+)\}", t).groups()
        return int(mau) == n and tu.count(r"\cdot") == len(set(Z)) and F(eval(tu.replace(r"\cdot", "*")), n) == tb
    if "chính là trung vị" in t:
        return t.startswith("Tứ phân vị thứ hai")
    if t.startswith("Khoảng biến thiên lớn hơn"):
        return dt["khoảng biến thiên"] - dt["khoảng tứ phân vị"] == so[0]
    for dau, ten in (("Khoảng biến thiên", "khoảng biến thiên"), ("Khoảng tứ", "khoảng tứ phân vị"), ("Phương sai", "phương sai")):
        if t.startswith(dau):
            return dt[ten] == so[0]
    if t.startswith("Độ lệch chuẩn"):
        return abs(s - float(so[0])) <= 0.005 + 1e-9
    if t.startswith("Mẫu số liệu"):
        co = any(x < dt["tứ phân vị thứ nhất"] - F(3, 2) * dt["khoảng tứ phân vị"] or
                 x > dt["tứ phân vị thứ ba"] + F(3, 2) * dt["khoảng tứ phân vị"] for x in Z)
        return co == ("không có" not in t)
    if "chênh lệch" in t:
        return abs(tb - tv) == so[0]
    if t.startswith("Số trung bình của mẫu số liệu"):
        return tb > tv if "lớn hơn" in t else tb < tv if "nhỏ hơn" in t else tb == tv
    if r"\overline{x} - s" in t:
        return sum((x - tb) ** 2 < ps for x in Z) == so[0]
    if t.startswith("Có đúng"):
        return sum(x > tb for x in Z) == so[0]
    raise AssertionError("phat bieu la: " + t)


@pytest.mark.parametrize("ham", ["L10_C5_TF_A_01", "L10_C5_TF_B_01", "L10_C5_TF_D_01"])
def test_moi_phat_bieu_dung_dap_an(ham, monkeypatch):
    kho = {}
    monkeypatch.setattr(M, "TF_baitoan_du", lambda debai, ds, *a: kho.update(de=debai, ds=ds) or "")
    da_gap = [collections.Counter() for _ in range(4)]
    for seed in range(300):
        random.seed(seed)
        getattr(M, ham)(1)
        hang = [[int(x) for x in re.findall(r"\$(\d+)\$", h)] for h in kho["de"].split(r"\hline")[1:3]]
        Z = [x for x, m in zip(*hang) for _ in range(m)]
        assert len(Z) == int(re.search(r"\$(\d+)\$", kho["de"]).group(1))
        for i, y in enumerate(kho["ds"]):
            nhan = ["\\True" in t for t, _ in y]
            assert abs(nhan.count(True) - nhan.count(False)) <= 2 and min(nhan.count(True), nhan.count(False)) >= 3
            assert len({t for t, _ in y}) == len(y)
            for (t, giai), dung in zip(y, nhan):
                t = t[1:-1].replace("\\True ", "")
                assert _dung(t, Z) == dung, (seed, kho["de"], t)
                assert giai.startswith("Đúng." if dung else "Sai.")
                da_gap[i][re.sub(r"\$[^$]*\$", "#", t), dung] += 1
    assert all(len(c) >= 6 for c in da_gap) and len(da_gap[3]) >= (8 if ham.endswith("D_01") else 40)


# ---------------------------------------------------------------------------
# 22/12/2026: đếm giá trị bất thường trên biểu đồ hộp; mẫu ban đầu ~20 giá trị chưa sắp xếp
def _q(Z):
    Z = sorted(Z)
    n = len(Z)
    return _tv(Z[:n // 2]), _tv(Z), _tv(Z[n - n // 2:])


def _dap(cau, mc):
    return _so(re.search(r"\\True \$(.*?)\$", cau).group(1) if mc else re.search(r"\\shortans\{ *(.*?)\}", cau).group(1))


@pytest.mark.parametrize("ham", ["L10_C5_B13_VD078_MC_A_01", "L10_C5_B13_VD078_SA_A_01"])
def test_dem_bat_thuong_doc_lai_tu_hinh(ham):
    dem = collections.Counter()
    for seed in range(200):
        random.seed(seed)
        cau = getattr(M, ham)(1)
        vach = [(float(x), int(v)) for x, v in re.findall(r"\\draw \(([\d.]+),0\.12\).*?\$(\d+)\$", cau)]
        (x0, v0), (x1, v1) = vach[0], vach[-1]
        Z = [round(v0 + (float(x) - x0) * (v1 - v0) / (x1 - x0)) for x in re.findall(r"\\fill \(([\d.]+),0\)", cau)]
        assert len(Z) == len(set(Z)) == int(re.search(r"mẫu gồm \$(\d+)\$", cau).group(1))
        q1, _, q3 = _q(Z)
        so = sum(x < q1 - F(3, 2) * (q3 - q1) or x > q3 + F(3, 2) * (q3 - q1) for x in Z)
        assert _dap(cau, "_MC_" in ham) == so
        dem[so] += 1
        assert ",1.1)" not in cau and "chưa vẽ hai râu" in cau   # không vẽ râu (SGK: râu dừng ở ngưỡng -> lộ đáp án)
    assert set(dem) == {1, 2, 3, 4} and max(dem.values()) < 80


@pytest.mark.parametrize("ham", ["L10_C5_B13_VD077_MC_B_01", "L10_C5_B13_VD077_SA_B_01",
                                 "L10_C5_B14_VD084_MC_B_01", "L10_C5_B14_VD084_SA_B_01"])
def test_mau_ban_dau_chua_sap_xep(ham):
    for seed in range(200):
        random.seed(seed)
        cau = getattr(M, ham)(1)
        de = cau.split(r"\loigiai")[0]
        X = [int(x) for x in re.findall(r"\$(\d+)\$", de.split(r"\hline", 1)[1].split(r"\end{tabular}")[0])]
        assert 18 <= len(X) <= 22 and X != sorted(X)
        q1, q2, q3 = _q(X)
        dung = q3 - q1 if r"\Delta_Q" in de else q1 if "$Q_1$" in de else q3 if "$Q_3$" in de else q2
        assert _dap(cau, "_MC_" in ham) == dung
        if "_SA_" in ham:
            assert len(re.search(r"\\shortans\{ *(.*?)\}", cau).group(1)) <= 4


@pytest.mark.parametrize("ham", ["L10_C5_B13_VD078_SA_A_02", "L10_C5_B14_VD084_MC_A_01", "L10_C5_B14_VD084_SA_A_01"])
def test_dem_bat_thuong_tu_bang_so_lieu(ham):
    for seed in range(200):
        random.seed(seed)
        cau = getattr(M, ham)(1)
        bang = cau.split(r"\begin{tabular}", 1)[1].split(r"\hline", 1)[1].split(r"\end{tabular}")[0]
        X = [int(x) for x in re.findall(r"\$(\d+)\$", bang)]
        q1, _, q3 = _q(X)
        assert _dap(cau, "_MC_" in ham) == sum(
            x < q1 - F(3, 2) * (q3 - q1) or x > q3 + F(3, 2) * (q3 - q1) for x in X) > 0
        assert r"\fill" not in cau


def test_tu_luan_bieu_do_hop():
    for seed in range(200):
        random.seed(seed)
        cau = M.L10_C5_B13_VD078_TL_A_01(1)
        vach = [(float(x), int(v)) for x, v in re.findall(r"\\draw \(([\d.]+),0\.12\).*?\$(\d+)\$", cau)]
        (x0, v0), (x1, v1) = vach[0], vach[-1]
        Z = [round(v0 + (float(x) - x0) * (v1 - v0) / (x1 - x0)) for x in re.findall(r"\\fill \(([\d.]+),0\)", cau)]
        q1, q2, q3 = _q(Z)
        so = sum(x < q1 - F(3, 2) * (q3 - q1) or x > q3 + F(3, 2) * (q3 - q1) for x in Z)
        assert re.findall(r"\\SA\[4\]\{\$(.*?)\$\}", cau) == [
            r"Q_1 = %s,\ Q_2 = %s,\ Q_3 = %s" % (q1, q2, q3), r"\Delta_Q = %s" % (q3 - q1), str(so)]


# ---------------------------------------------------------------------------
# 22/12/2026: TF_C - HAI mẫu cho bằng hai bảng tần số, chọn bên ổn định hơn
def _dung_hai_mau(t, M2):
    """Phát biểu t đúng hay sai với hai mẫu M2 = {tên: dãy số liệu} - tính lại từ đầu."""
    dt = {k: _dac_trung(Z) for k, Z in M2.items()}
    ten = sorted(M2, key=len, reverse=True)
    vt = sorted((m.start(), k) for k in ten for m in re.finditer(re.escape(k) + r"(?![IB])", t))
    nhac = [k for _, k in vt]
    so = [_so(x) for x in re.findall(r"\$(\d+(?:,\d+)?)\$", t)]
    kia = {ten[0]: ten[1], ten[1]: ten[0]}
    if t.startswith("Hai mẫu số liệu có số trung bình"):
        return len({x["số trung bình"] for x in dt.values()}) == 1
    if t.startswith("Số trung bình của mỗi mẫu"):
        return all(x["số trung bình"] == so[0] for x in dt.values())
    if "được tính bởi" in t:
        tu, mau = re.search(r"\\dfrac\{(.*)\}\{(\d+)\}", t).groups()
        return F(eval(tu.replace(r"\cdot", "*")), int(mau)) == dt[nhac[0]]["số trung bình"]
    if "ổn định" in t:
        if t.startswith("Mẫu số liệu về") and not _ngoai(M2[nhac[0]]):
            return False
        do = "khoảng tứ phân vị" if "khoảng tứ phân vị" in t else "phương sai"
        if "như nhau" in t:
            return dt[ten[0]][do] == dt[ten[1]][do]
        chon = nhac[-1]
        assert re.search(r"nên chọn " + chon + r" để", t)
        if "kém ổn định" in t and not dt[nhac[0]][do] > dt[kia[nhac[0]]][do]:
            return False
        return dt[chon][do] < dt[kia[chon]][do]
    if len(set(nhac)) == 2:
        k = next(k for k in ("số trung bình", "trung vị", "khoảng biến thiên") if k in t.lower())
        a, b = dt[nhac[0]][k], dt[nhac[1]][k]
        return a > b if "lớn hơn" in t else a < b if "nhỏ hơn" in t else a == b
    n = len(M2[nhac[0]])
    if t.startswith("Trung vị"):
        return so == [n // 2, n // 2 + 1]
    k = next(k for k in ("Mốt", "Khoảng biến thiên", "Khoảng tứ phân vị") if t.startswith(k))
    return dt[nhac[0]][k.lower()] == so[0]


def _ngoai(Z):
    q1, _, q3 = _q(Z)
    return {x for x in Z if x < q1 - F(3, 2) * (q3 - q1) or x > q3 + F(3, 2) * (q3 - q1)}


def test_tf_c_hai_mau(monkeypatch):
    kho, gap, boi_canh, vt_bt = {}, [collections.Counter() for _ in range(4)], set(), collections.Counter()
    monkeypatch.setattr(M, "TF_baitoan_du", lambda debai, ds, *a: kho.update(de=debai, ds=ds) or "")
    for seed in range(400):
        random.seed(seed)
        M.L10_C5_TF_C_01(1)
        bang = re.findall(r"\\hline ([^&]*?) \([^()]*\) & (.*?) \\\\ \\hline [^&]*& (.*?) \\\\ \\hline", kho["de"])
        assert len(bang) == 2
        M2 = {}
        for ten, h1, h2 in bang:
            x, m = [[int(v) for v in re.findall(r"\$(\d+)\$", h)] for h in (h1, h2)]
            assert len(x) == len(m) <= 6 and x == sorted(set(x))
            M2[ten[:1].lower() + ten[1:]] = [a for a, b in zip(x, m) for _ in range(b)]
        A, B = M2.values()
        a, b = _dac_trung(A), _dac_trung(B)
        assert len(A) == len(B) == int(re.search(r"\$(\d+)\$", kho["de"]).group(1))
        assert a["số trung bình"] == b["số trung bình"] and a["khoảng biến thiên"] == b["khoảng biến thiên"]
        assert _q(A)[0] != _q(B)[0] and _q(A)[2] != _q(B)[2]
        assert bool(_ngoai(A)) != bool(_ngoai(B))
        on = a if _ngoai(A) else b                       # mẫu có giá trị bất thường lại tập trung hơn
        assert on["khoảng tứ phân vị"] == min(a["khoảng tứ phân vị"], b["khoảng tứ phân vị"])
        assert on["phương sai"] == min(a["phương sai"], b["phương sai"]) and a["phương sai"] != b["phương sai"]
        vt_bt[bool(_ngoai(A))] += 1
        boi_canh.add(kho["de"].split("(")[0])
        for i, y in enumerate(kho["ds"]):
            nhan = ["\\True" in t for t, _ in y]
            assert min(nhan.count(True), nhan.count(False)) >= 3 and len({t for t, _ in y}) == len(y)
            for (t, giai), dung in zip(y, nhan):
                t = t[1:-1].replace("\\True ", "")
                assert _dung_hai_mau(t, M2) == dung, (seed, kho["de"], t)
                assert giai.startswith("Đúng." if dung else "Sai.")
                gap[i][re.sub(r"\$[^$]*\$", "#", t), dung] += 1
    assert len(boi_canh) == 6 and min(vt_bt.values()) > 100 and all(len(c) >= 6 for c in gap)
