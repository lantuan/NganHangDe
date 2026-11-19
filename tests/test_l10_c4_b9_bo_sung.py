# -*- coding: utf-8 -*-
"""Chuong 4 lop 10 - Bai 9 bo sung 19/11/2026 (co Lan duyet ke hoach: NB 043/044/045/047/048 ngoai YCCD, TH chu B
043-048 khong dung toa do, viet lai TH048_SA_A).

Moi dap so duoc TINH LAI DOC LAP tu chinh van ban de bai bang tests/_tinh_tex.py, thu tren toa do NGAU NHIEN cua test
(trung diem / trong tam dung tu de). Khong dung lai ham sinh de.
"""
import importlib.util
import random
import re
import sys
from pathlib import Path

import pytest

GOC = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(GOC / "data" / "python_bank"))
sys.path.insert(0, str(GOC / "tests"))
from _tinh_tex import V, bang, so, tinh  # noqa: E402

_spec = importlib.util.spec_from_file_location("L10_C4_b9_bo_sung", GOC / "data" / "python_bank" / "toan10" / "L10_C4.py")
M = importlib.util.module_from_spec(_spec)
sys.modules["L10_C4_b9_bo_sung"] = M
_spec.loader.exec_module(M)

SO_LAN = 200
P = "L10_C4_B9_"


def _bat(ten, seed, dang=None, ham="MC_SA_answer_const"):
    """(debai, dapso, dsnhieu, giai, hinh) truyen vao MC_SA_answer_const / MC_SA_answer_text."""
    cap = []
    goc = getattr(M, ham)
    setattr(M, ham, lambda debai, dap, nhieu, giai, hinh=0, *a, **k: cap.append((debai, str(dap), list(nhieu), giai, hinh)) or "")
    try:
        random.seed(seed)
        f = getattr(M, P + ten)
        f(1) if dang is None else f(1, dang=dang)
    finally:
        setattr(M, ham, goc)
    assert len(cap) == 1, ten
    return cap[0]


def _muc(debai):
    return [m.group(1).strip() for m in re.finditer(r"\\\\ \d\. (.+?)(?=\\\\ \d\. |$)", debai)]


def _nn(ten):
    return {t: V(random.uniform(-9, 9), random.uniform(-9, 9)) for t in ten}


def _dem_kiem(debai, dap, chan_tri, chu_sai=r"\textbf{sai}"):
    ds = _muc(debai)
    assert len(ds) == 4 and len(set(ds)) == 4, debai
    tri = [chan_tri(x) for x in ds]
    so_dung = sum(tri)
    assert 1 <= so_dung <= 3, (debai, tri)
    hoi_dung = chu_sai not in debai
    assert dap == str(so_dung if hoi_dung else 4 - so_dung), (debai, tri)


def _so_tex(dap):
    """Đáp số k: '0,5' (trả lời ngắn) hoặc '-\\dfrac{3}{2}' (trắc nghiệm)."""
    return tinh(dap) if "dfrac" in dap else so(dap)


def _k_hoi(debai):
    return re.search(r"Tìm số thực \$k\$ sao cho \$(.+?) = k(.+?)\$", debai).groups()


def _ti_so(X, Y, cac_P):
    ks = []
    for E in cac_P:
        x, y = tinh(X, P=E), tinh(Y, P=E)
        y = y if isinstance(y, V) else V(0, 0)
        x = x if isinstance(x, V) else V(0, 0)
        k = (x * y) / (y * y)
        assert bang(x, k * y), (X, Y)
        ks.append(k)
    assert max(ks) - min(ks) < 1e-7
    return ks[0]


# ------------------------------------------------------------------ câu tìm k
@pytest.mark.parametrize("dang", [1, 2])
def test_th043b_diem_chia_deu(dang):
    for s in range(SO_LAN):
        debai, dap, nhieu, _, hinh = _bat("TH043_MC_B_01", s, dang)
        assert hinh and "tikzpicture" in hinh
        chuoi = re.search(r"sao cho \$([A-Z =]+)\$", debai).group(1).split(" = ")
        ten = [chuoi[0][0]] + [c[1] for c in chuoi]
        X, Y = _k_hoi(debai)
        vt = lambda t: re.fullmatch(r"\\overrightarrow\{([A-Z])([A-Z])\}", t).groups()
        (x1, y1), (z1, t1) = vt(X), vt(Y)
        k = (ten.index(y1) - ten.index(x1)) / (ten.index(t1) - ten.index(z1))
        assert abs(_so_tex(dap) - k) < 1e-9, debai
        assert dap not in nhieu
        if dang == 2:
            assert len(dap) <= 4


@pytest.mark.parametrize("dang", [1, 2])
def test_th046b_thang_hang(dang):
    for s in range(SO_LAN):
        debai, dap, nhieu, _, _ = _bat("TH046_MC_B_01", s, dang)
        X, Y = _k_hoi(debai)
        m = re.search(r"thoả mãn \$(\\overrightarrow\{(\w)(\w)\}) = (.+?)\$, \$(\\overrightarrow\{\w\w\}) = (.+?)\$", debai)
        W = {"a": V(1, 0), "b": V(0.3, 1.7)}
        if m:      # kiểu 1: theo a, b không cùng phương
            gt = {m.group(1): tinh(m.group(4), W=W), m.group(5): tinh(m.group(6), W=W)}
            x, y = gt[X], gt[Y]
        else:      # kiểu 2: x.AB + y.AC = 0, đặt AC tuỳ ý rồi giải AB
            pt = re.search(r"thoả mãn \$(.+?) = \\overrightarrow\{0\}\$", debai).group(1)
            A, B, C = re.search(r"ba điểm phân biệt \$(\w)\$, \$(\w)\$, \$(\w)\$", debai).groups()
            E0 = {A: V(0, 0), C: V(2.0, 1.0), B: V(0, 0)}
            E1 = dict(E0, **{B: V(1, 0)})
            E2 = dict(E0, **{B: V(0, 1)})
            f0, f1, f2 = (tinh(pt, P=E) for E in (E0, E1, E2))
            # f tuyến tính theo toạ độ B: f(B) = f0 + bx(f1 - f0) + by(f2 - f0) = 0
            a1, a2 = f1 - f0, f2 - f0
            det = a1.x * a2.y - a1.y * a2.x
            bx = (-f0.x * a2.y + f0.y * a2.x) / det
            by = (-a1.x * f0.y + a1.y * f0.x) / det
            E = dict(E0, **{B: V(bx, by)})
            assert bang(tinh(pt, P=E), V(0, 0))
            x, y = tinh(X, P=E), tinh(Y, P=E)
            assert abs(E[B] - E[C]) > 1e-6          # ba điểm phân biệt
        k = (x * y) / (y * y)
        assert bang(x, k * y), debai
        assert abs(_so_tex(dap) - k) < 1e-9, debai
        assert dap not in nhieu


@pytest.mark.parametrize("dang", [1, 2])
def test_th047b_trung_diem(dang):
    for s in range(SO_LAN):
        debai, dap, nhieu, _, _ = _bat("TH047_MC_B_01", s, dang)
        I, A, B = re.match(r"Cho \$(\w)\$ là trung điểm của đoạn thẳng \$(\w)(\w)\$", debai).groups()
        mM = re.search(r"và \$(\w)\$ là một điểm bất kì", debai)
        X, Y = _k_hoi(debai)
        if mM:
            assert mM.group(1) in X + Y          # chỉ nêu M khi dùng
        cac = []
        for _ in range(3):
            E = _nn([A, B] + ([mM.group(1)] if mM else []))
            E[I] = (E[A] + E[B]) * 0.5
            cac.append(E)
        assert abs(_so_tex(dap) - _ti_so(X, Y, cac)) < 1e-9, debai
        assert dap not in nhieu


@pytest.mark.parametrize("dang", [1, 2])
def test_th048b_trong_tam(dang):
    for s in range(SO_LAN):
        debai, dap, nhieu, _, _ = _bat("TH048_MC_B_01", s, dang)
        A, B, C, G = re.match(r"Cho tam giác \$(\w)(\w)(\w)\$ có trọng tâm \$(\w)\$", debai).groups()
        mI = re.search(r"\$(\w)\$ là trung điểm của cạnh \$%s%s\$" % (B, C), debai)
        mM = re.search(r"và \$(\w)\$ là một điểm bất kì", debai)
        X, Y = _k_hoi(debai)
        for mm in (mI, mM):
            if mm:
                assert mm.group(1) in X + Y          # chỉ nêu điểm có dùng
        cac = []
        for _ in range(3):
            E = _nn([A, B, C] + ([mM.group(1)] if mM else []))
            E[G] = (E[A] + E[B] + E[C]) / 3
            if mI:
                E[mI.group(1)] = (E[B] + E[C]) * 0.5
            cac.append(E)
        assert abs(_so_tex(dap) - _ti_so(X, Y, cac)) < 1e-9, debai
        assert dap not in nhieu
        if dang == 2:
            assert len(dap) <= 4


def test_th044b_rut_gon_sa():
    for s in range(SO_LAN):
        debai, dap, nhieu, _, _ = _bat("TH044_SA_B_01", s)
        u, hoi = re.search(r"\\overrightarrow\{u\} = (.+?)\$\. Biết .+ Tính \$(.+?)\$", debai).groups()
        m = tinh(u, W={"a": V(1, 0), "b": V(0, 1)})
        mm, nn = m.x, m.y
        dung = {"m + n": mm + nn, "m - n": mm - nn, "mn": mm * nn}[hoi]
        assert abs(so(dap) - dung) < 1e-9 and len(dap) <= 4
        assert "không cùng phương" in debai


def test_th044b_rut_gon_mc():
    W = {"a": V(1, 0), "b": V(0, 1)}
    for s in range(SO_LAN):
        debai, dap, nhieu, _, _ = _bat("TH044_MC_B_01", s, ham="MC_SA_answer_text")
        u = tinh(re.search(r"\\overrightarrow\{u\} = (.+?)\$\. Khẳng", debai).group(1), W=W)
        lay = lambda t: tinh(t.strip("$").split(" = ")[1], W=W)
        assert bang(lay(dap), u)
        assert not any(bang(lay(x), u) for x in nhieu)


def test_th045b_cung_phuong_sa():
    for s in range(SO_LAN):
        debai, dap, _, _, _ = _bat("TH045_SA_B_01", s)
        u, v = re.search(r"\\overrightarrow\{u\} = (.+?)\$ và \$\\overrightarrow\{v\} = (.+?)\$", debai).groups()
        W = {"a": V(1, 0), "b": V(0.4, 1.3)}
        uu = tinh(u, W=W)
        vv = tinh(v, W=W, m=so(dap))
        assert abs(uu.x * vv.y - uu.y * vv.x) < 1e-9, debai
        v1 = tinh(v, W=W, m=so(dap) + 1)
        assert abs(uu.x * v1.y - uu.y * v1.x) > 1e-6          # m duy nhất


def test_th045b_cung_phuong_mc():
    W = {"a": V(1, 0), "b": V(0.4, 1.3)}
    for s in range(SO_LAN):
        debai, dap, nhieu, _, _ = _bat("TH045_MC_B_01", s, ham="MC_SA_answer_text")
        u = tinh(re.search(r"\\overrightarrow\{u\} = (.+?)\$\. Vectơ", debai).group(1), W=W)
        cp = lambda t: abs(u.x * tinh(t, W=W).y - u.y * tinh(t, W=W).x) < 1e-9
        assert cp(dap) and not any(cp(x) for x in nhieu), debai


# ------------------------------------------------------------------ câu đếm / chọn có toạ độ
def _dang_thuc(muc, E):
    l, r = muc.strip("$").split(" = ", 1)
    r = r.split("$")[0]
    return bang(tinh(l, P=E), tinh(r, P=E))


def test_th048_sa_a_dem():
    for s in range(SO_LAN):
        debai, dap, _, _, _ = _bat("TH048_SA_A_01", s)
        A, B, C, G = re.match(r"Cho tam giác \$(\w)(\w)(\w)\$ có trọng tâm \$(\w)\$", debai).groups()
        mI = re.search(r"\$(\w)\$ là trung điểm của cạnh \$%s%s\$" % (B, C), debai)
        mM = re.search(r"và \$(\w)\$ là một điểm bất kì", debai)
        ds = _muc(debai)
        for mm in (mI, mM):
            if mm:
                assert any(mm.group(1) in x for x in ds)
        cac = []
        for _ in range(3):
            E = _nn([A, B, C] + ([mM.group(1)] if mM else []))
            E[G] = (E[A] + E[B] + E[C]) / 3
            if mI:
                E[mI.group(1)] = (E[B] + E[C]) * 0.5
            cac.append(E)
        _dem_kiem(debai, dap, lambda x: all(_dang_thuc(x, E) for E in cac))


def _la_cd(muc, diem, dung_cho, X, phu=None):
    """Điều kiện cần và đủ để X ở vị trí dung_cho: đúng khi X ở đó (mọi M), sai khi X ngẫu nhiên. Mục không có
    vectơ (độ dài) coi là sai - test kiểm thêm là chuỗi độ dài."""
    if r"\overrightarrow" not in muc:
        assert re.fullmatch(r"\$\w\w = \w\w( = \w\w)?\$", muc), muc
        return False
    tot = []
    for ngau in (False, True):
        kq = []
        for _ in range(3):
            E = _nn(diem + ["M", "O", "N"])
            if phu:
                phu(E)
            E[X] = V(random.uniform(-9, 9), random.uniform(-9, 9)) if ngau else dung_cho(E)
            kq.append(_dang_thuc(muc, E))
        tot.append(all(kq))
    return tot[0] and not tot[1]


def test_nb047_dieu_kien_trung_diem():
    for s in range(SO_LAN):
        debai, dap, _, _, _ = _bat("NB047_SA_A_01", s)
        A, B, I = re.match(r"Cho hai điểm phân biệt \$(\w)\$, \$(\w)\$ và một điểm \$(\w)\$", debai).groups()
        _dem_kiem(debai, dap, lambda x: _la_cd(x, [A, B], lambda E: (E[A] + E[B]) * 0.5, I), r"\textbf{không là}")
        debai, dap, nhieu, _, _ = _bat("NB047_MC_A_01", s, ham="MC_SA_answer_text")
        A, B, I = re.search(r"phân biệt \$(\w)\$, \$(\w)\$\. Điều kiện cần và đủ để điểm \$(\w)\$", debai).groups()
        f = lambda x: _la_cd(x, [A, B], lambda E: (E[A] + E[B]) * 0.5, I)
        assert f(dap) and not any(f(x) for x in nhieu), (debai, dap, nhieu)


def test_nb048_dieu_kien_trong_tam():
    for s in range(SO_LAN):
        for ten, ham in (("NB048_SA_A_01", "MC_SA_answer_const"), ("NB048_MC_A_01", "MC_SA_answer_text")):
            debai, dap, nhieu, _, _ = _bat(ten, s, ham=ham)
            A, B, C = re.match(r"Cho tam giác \$(\w)(\w)(\w)\$", debai).groups()
            G = re.search(r"điểm \$(\w)\$ là trọng tâm", debai).group(1)
            mI = re.search(r"\$(\w)\$ là trung điểm của cạnh \$%s%s\$" % (B, C), debai)
            ds = _muc(debai) if ham == "MC_SA_answer_const" else [dap] + nhieu
            if mI:
                assert any(re.search(r"\{%s\w\}|\{\w%s\}" % (mI.group(1), mI.group(1)), x) for x in ds)
            I = mI.group(1) if mI else "Z"

            def phu(E, I=I, B=B, C=C):
                E[I] = (E[B] + E[C]) * 0.5
            f = lambda x: _la_cd(x, [A, B, C], lambda E: (E[A] + E[B] + E[C]) / 3, G, phu)
            if ham == "MC_SA_answer_const":
                _dem_kiem(debai, dap, f, r"\textbf{không là}")
            else:
                assert f(dap) and not any(f(x) for x in nhieu), (debai, dap, nhieu)


# ------------------------------------------------------------------ câu đếm bằng lời: đáp số khớp lời giải
@pytest.mark.parametrize("ten", ["NB043_SA_A_01", "NB044_SA_A_01", "NB045_SA_A_01"])
def test_dem_bang_loi(ten):
    for s in range(SO_LAN):
        debai, dap, _, giai, _ = _bat(ten, s)
        ds = _muc(debai)
        assert len(ds) == 4 and len(set(ds)) == 4
        dung = len(re.findall(r"(?<!không phải )(luôn đúng|là khẳng định đúng) vì", giai))
        assert 1 <= dung <= 3, giai
        hoi_dung = r"\textbf{sai}" not in debai and r"\textbf{không phải luôn đúng}" not in debai
        assert dap == str(dung if hoi_dung else 4 - dung)


def test_nb044_chan_tri_tinh_lai():
    """NB044: đẳng thức chữ k, l - tính lại bằng số ngẫu nhiên."""
    for s in range(SO_LAN):
        debai, dap, _, _, _ = _bat("NB044_SA_A_01", s)

        def dung(x):
            l, r = x.strip("$").split(" = ")
            return all(bang(tinh(l, k=k, l=ll, W=W), tinh(r, k=k, l=ll, W=W))
                       for k, ll, W in [(random.uniform(-5, 5), random.uniform(-5, 5),
                                         {"a": V(random.uniform(-5, 5), 1.3), "b": V(-0.7, random.uniform(-5, 5))})
                                        for _ in range(3)])
        _dem_kiem(debai, dap, dung, r"\textbf{không phải luôn đúng}")


@pytest.mark.parametrize("ten", ["NB043_MC_A_01", "NB044_MC_A_01", "NB045_MC_A_01", "TH043_MC_A_01", "TH044_MC_A_01"])
def test_mc_chay_va_khong_trung(ten):
    for s in range(60):
        random.seed(s)
        out = getattr(M, P + ten)(1)
        assert out.count(r"\True") == 1 and r"\choice" in out
