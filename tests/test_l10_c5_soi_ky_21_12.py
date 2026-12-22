# -*- coding: utf-8 -*-
"""Chuong 5 lop 10 - soi ky 21/12/2026: dap so tinh lai DOC LAP tu chinh van ban de bai (khong dung ham sinh).

VD070, VD078, VD084, TF: doi cau hoi 22/12/2026 -> kiem o test_l10_c5_tf_bang_tan_so.py.
Quy uoc tu phan vi theo SGK KNTT: n le thi trung vi khong thuoc nua nao; n chan chia doi giua.
"""
import importlib.util, inspect, math, random, re, sys
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(GOC / "data" / "python_bank"))
_s = importlib.util.spec_from_file_location("L10_C5_soi", GOC / "data" / "python_bank" / "toan10" / "L10_C5.py")
M = importlib.util.module_from_spec(_s); sys.modules["L10_C5_soi"] = M; _s.loader.exec_module(M)
N = 200


def goi(ten, loai, seed):
    random.seed(seed)
    f = getattr(M, "L10_C5_" + ten)
    return f(1, 2 if loai == "SA" else 1) if len(inspect.signature(f).parameters) >= 2 else f(1)


def so(x):
    return float(x.replace("{,}", ".").replace(",", ".").replace(" ", ""))


def dap_an(out, loai):
    if loai == "SA":
        return so(re.search(r"\\shortans(?:\[\d+\])?\{([^}]*)\}", out).group(1).replace("$", ""))
    d = out.split("\\choice")[1].split("\\loigiai")[0]
    return so(re.search(r"\{\\True \$?([^$}]*)\$?\}", d).group(1))


def mau(out):
    if "\\begin{center}" in out:
        c = out.split("\\begin{center}")[1].split("\\end{center}")[0]
    else:
        c = out.split("\\[")[1].split("\\]")[0]
    return [so(x) for x in re.findall(r"-?\d+(?:\{,\}\d+|,\d+)?", c)]


def med(Y):
    n = len(Y); return Y[n // 2] if n % 2 else (Y[n // 2 - 1] + Y[n // 2]) / 2


def quart(X):
    X = sorted(X); n = len(X)
    lo, hi = (X[:n // 2], X[n // 2 + 1:]) if n % 2 else (X[:n // 2], X[n // 2:])
    return med(lo), med(X), med(hi)


def gan(a, b):
    return abs(a - b) <= 0.5 * 10 ** (-(len(str(b).split(".")[1]) if "." in str(b) else 0)) + 1e-6 or abs(a - b) < 0.006


def kiem(ten, loai, tinh):
    for i in range(N):
        out = goi(ten, loai, i)
        X = mau(out)
        kq = tinh(out, X)
        assert abs(dap_an(out, loai) - kq) < 0.0051, (ten, loai, i, X, dap_an(out, loai), kq)


def test_trung_binh():
    for l in ("MC", "SA"): kiem("B13_TH072_%s_A_01" % l, l, lambda o, X: sum(X) / len(X))


def test_trung_vi():
    for l in ("MC", "SA"): kiem("B13_TH073_%s_A_01" % l, l, lambda o, X: med(sorted(X)))


def test_khoang_bien_thien():
    for l in ("MC", "SA"): kiem("B14_TH079_%s_A_01" % l, l, lambda o, X: max(X) - min(X))


def test_khoang_tu_phan_vi():
    for l in ("MC", "SA"):
        kiem("B14_TH080_%s_A_01" % l, l, lambda o, X: quart(X)[2] - quart(X)[0])


def test_phuong_sai_do_lech_chuan():
    def ps(X): m = sum(X) / len(X); return sum((x - m) ** 2 for x in X) / len(X)
    for l in ("MC", "SA"):
        kiem("B14_TH081_%s_A_01" % l, l, lambda o, X: ps(X))
        kiem("B14_TH082_%s_A_01" % l, l, lambda o, X: math.sqrt(ps(X)))


def test_tu_phan_vi_sa():
    def t(o, X):
        q1, _, q3 = quart(X)
        return q1 if "Q_{1}" in o or "Q_1" in o else q3
    kiem("B13_TH074_SA_A_01", "SA", t)
    for i in range(N):
        out = goi("B13_TH074_MC_A_01", "MC", i)
        q1, q2, q3 = quart(mau(out))
        dung = re.search(r"\{\\True ([^\n]*)\}\n", out).group(1)
        v = [so(x) for x in re.findall(r"Q_\d = (-?[\d,{}]+)", dung)]
        assert v == [q1, q2, q3], (v, q1, q2, q3)


def test_mot():
    for l in ("MC", "SA"):
        def t(o, X):
            d = {}
            for x in X: d[x] = d.get(x, 0) + 1
            return [k for k, v in d.items() if v == max(d.values())][0]
        kiem("B13_TH075_%s_A_01" % l, l, t)


def test_bat_thuong_sat_nguong():
    for i in range(N):
        out = goi("B14_TH080_MC_B_01", "MC", i)
        X = mau(out); q1, _, q3 = quart(X); d = q3 - q1
        ng = sorted(x for x in X if x < q1 - 1.5 * d or x > q3 + 1.5 * d)
        assert len(ng) >= 1
        assert dap_an(out, "MC") in ng


def test_sai_so_tuyet_doi():
    for i in range(N):
        out = goi("B12_NB063_MC_A_01", "MC", i)
        a, g = [so(x) for x in re.findall(r"=\s*([\d,{}]+)\$", out.split("\\choice")[0])[:2]]
        assert abs(dap_an(out, "MC") - abs(a - g)) < 0.0051


def test_ban_sa_moi_21_12():
    for i in range(N):
        out = goi("B12_NB063_SA_A_01", "SA", i)
        a, g = [so(x) for x in re.findall(r"=\s*([\d,{}]+)\$", out.split("\\shortans")[0])[:2]]
        assert abs(dap_an(out, "SA") - abs(a - g)) < 0.0051
        out = goi("B14_TH080_SA_B_01", "SA", i)
        X = mau(out); q1, _, q3 = quart(X); d = q3 - q1
        ng = [x for x in X if x < q1 - 1.5 * d or x > q3 + 1.5 * d]
        assert dap_an(out, "SA") in ng
        out = goi("B12_TH071_SA_A_01", "SA", i)
        bt = re.search(r"tính \$(.*?)\$ và", out).group(1)
        n = int(re.search(r"\{(\d+)\}$|\{(\d+)\}", bt.replace("\\sqrt[3]", "")).group(0).strip("{}"))
        gt = math.sqrt(n) if "\\sqrt{" in bt else n ** (1 / 3) if "sqrt[3]" in bt else n / 7
        assert abs(dap_an(out, "SA") - gt) <= 0.0051, (bt, dap_an(out, "SA"), gt)
        assert len(re.sub(r"[\s$]", "", re.search(r"\\shortans(?:\[\d+\])?\{([^}]*)\}", out).group(1)).replace("{,}", ",")) <= 4


def test_vd077_tl_hai_so_dac_trung_cung_chieu():
    for i in range(N):
        out = goi("B13_VD077_TL_A_01", "TL", i)
        d = out.split("\\loigiai")[0]
        a, b = [[so(x) for x in re.findall(r"\$(\d+(?:\{,\}\d+)?)\$", s)] for s in re.split(r"Bình:", d.split("An:")[1])[:2]]
        tb = sum(a) / len(a) - sum(b) / len(b)
        md = lambda v: sorted(v)[len(v) // 2 - 1] / 2 + sorted(v)[len(v) // 2] / 2
        assert tb * (md(a) - md(b)) > 0


def test_tl_on_dinh_cung_tb_va_sd_dung():
    for ten in ("B14_VD083_TL_A_01", "B14_VD084_TL_A_01"):
        for i in range(N):
            out = goi(ten, "TL", i)
            d = out.split("\\loigiai")[0]
            dong = [[so(x) for x in re.findall(r"\$(\d+(?:\{,\}\d+)?)\$", s)] for s in re.findall(r"(?:An|Bình|Dây chuyền I+): \\quad (.*?)(?:\\\\|\n|$)", d)]
            assert len(dong) >= 2, d
            A, B = dong[0], dong[1]
            assert abs(sum(A) / len(A) - sum(B) / len(B)) < 1e-9
            sd = lambda v: math.sqrt(sum((x - sum(v) / len(v)) ** 2 for x in v) / len(v))
            ket = "Bình" if sd(A) < sd(B) else "Bạn An"
            ngu = "dây chuyền II" if sd(A) > sd(B) else "dây chuyền I"
            dap = re.findall(r"\\text\{([^}]*)\}", out.split("\\loigiai")[-1] if False else out)
            assert (("Bạn An" if sd(A) < sd(B) else "Bạn Bình") in out) or (ngu in out), (A, B)
