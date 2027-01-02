# -*- coding: utf-8 -*-
"""Mã lỗi L10_C8, L10_C9 (29/12/2026): mã nào gắn trong hàm cũng có trong bảng, đúng đơn vị; bảng không có mã thừa;
mã không in ra đề; và Ý NGHĨA của mã được tính lại từ đề (giá trị mang mã phải đúng là kết quả của lỗi đó)."""
import importlib.util
import json
import os
import random
import re
import sys
from collections import defaultdict
from math import comb, factorial, perm
from pathlib import Path

import pytest

GOC = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(GOC / "data" / "python_bank"))
sys.path.insert(0, str(GOC))
from app.services import answer_parser_service as P  # noqa: E402

LAN = int(os.environ.get("CHV_LAN", 200))
BANG, M = {}, {}
for c in ("L10_C8", "L10_C9"):
    BANG[c] = json.loads((GOC / "data" / "ma_loi" / (c + ".json")).read_text(encoding="utf-8"))
    sp = importlib.util.spec_from_file_location("ml_" + c, GOC / "data/python_bank/toan10" / (c + ".py"))
    M[c] = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(M[c])
HAM = [t for c in M for t in sorted(dir(M[c])) if re.fullmatch(c + r"_\w+_\d\d", t) and "_TL_" not in t]
CHUNG = {"00", "80", "84", "98"}     # 84 hiểu sai đề, trả lời nhầm đại lượng (thêm 01/01/2027, mã lỗi chung đã có)


def goi(ten, hat):
    random.seed(hat)
    return getattr(M[ten[:6]], ten)(1)


def don_vi(ma):
    return re.sub(r"_(?:NB|TH|VDC|VD)(?=\d)", "_", ma)


@pytest.mark.parametrize("ten", HAM)
def test_ma_co_trong_bang_va_khong_in_ra(ten):
    bang, co = BANG[ten[:6]], 0
    for hat in range(LAN):
        r = P.trich_dap_an(goi(ten, hat))
        if "_TF_" in ten:
            assert set(r["don_vi_y"]) == set("abcd") and all(don_vi(v) in bang for v in r["don_vi_y"].values())
            assert all("khoaloi" not in v for v in r["phat_bieu"].values())
            for y, dung in r["dap_an_dung"].items():
                assert (y in r["ma_loi"]) == (not dung)
            cap = [x.rsplit(".", 1) for x in r["ma_loi"].values()]
        else:
            ma = r["ma_loi"] if "_MC_" in ten else r["ma_loi_sa"]
            assert "khoaloi" not in r["de_bai"] and all("khoaloi" not in v for v in (r.get("phuong_an") or {}).values())
            if "_MC_" in ten:
                assert r["dap_an_dung"] not in ma, "đáp án đúng bị gắn mã lỗi"
            else:
                assert P._chuan_hoa_so_sanh_sa(r["dap_an_dung"]) not in ma
            cap = [(re.match(r"L10_C\d_B\d+_[A-Z]+\d+", ten)[0], k) for k in ma.values()]
        for dv, k in cap:
            assert k in CHUNG or k in bang[don_vi(dv)]["ma"], (dv, k)
            co += k != "00"
    assert co > 0


def test_bang_du_truong_khong_co_ma_thua():
    dung = defaultdict(set)
    for ten in HAM:
        for hat in range(LAN + 100):
            t = goi(ten, hat)
            if "_TF_" in ten:
                for dv, k in re.findall(r"\\khoaloi\{(L10_\w+)\.(\d\d)\}", t):
                    dung[don_vi(dv)].add(k)
            else:
                dv = don_vi(re.match(r"L10_C\d_B\d+_[A-Z]+\d+", ten)[0])
                dung[dv] |= set(re.findall(r"\\khoaloi\{(\d\d)\}", t)) | set(re.findall(r"\\khoaloiSA\{[^}]*\}\{(\d\d)\}", t))
    for c, b in BANG.items():
        for dv, v in b.items():
            if dv == "_meta":
                continue
            assert v["trang_thai"] == "da_ma_hoa" and v["ma"]
            for nn, m in v["ma"].items():
                assert re.fullmatch(r"\d\d", nn) and 0 < int(nn) < 80 and m["loai"] in b["_meta"]["loai"]
                assert {"loai", "ten", "mo_ta", "cach_sua", "bai_bo_tro", "ngoai_yccd"} <= set(m)
                assert all(m[k].count("$") % 2 == 0 for k in ("ten", "mo_ta", "cach_sua")), (dv, nn)
            if LAN >= 200:
                assert set(v["ma"]) == dung[dv] - CHUNG, (dv, set(v["ma"]) ^ (dung[dv] - CHUNG))


def cac_ma(ten, hat):
    r = P.trich_dap_an(goi(ten, hat))
    if "_MC_" in ten:
        return r["de_bai"], {k: r["phuong_an"][ch] for ch, k in r["ma_loi"].items()}, r["ma_loi"], r["phuong_an"]
    return r["de_bai"], None, r["ma_loi_sa"], None


def so(x):
    return int(re.sub(r"[^\d-]", "", x))


def ds_so(de):
    return [int(x) for x in re.findall(r"\$(\d+)\$", de)]


def test_y_nghia_ma_chuong_8():
    """Tính lại giá trị mang mã từ số liệu trong đề."""
    gap = defaultdict(int)

    def xet(ten, loc, cong_thuc):
        for hat in range(LAN):
            de, _, ma, pa = cac_ma(ten, hat)
            m = loc(de)
            if not m:
                continue
            for ch, k in ma.items():
                if k in cong_thuc:
                    v = so(pa[ch]) if pa else int(ch)
                    assert v in cong_thuc[k](*m), (ten, k, v, de)
                    gap[ten, k] += 1

    xet("L10_C8_B23_TH127_SA_A_01", lambda d: ds_so(re.sub(r"khối \$1\d\$", "", d))[:2], {
        "01": lambda a, b: {comb(a, 2) * comb(b, 2)}, "06": lambda a, b: {a * b}, "07": lambda a, b: {comb(a + b, 2)}})
    xet("L10_C8_B23_TH127_MC_A_01", lambda d: None if "Biết rằng" in d or len(x := [i for i in ds_so(d) if i != 1]) != 2 else x, {
        "01": lambda a, b: {a * b}, "02": lambda a, b: {b}, "03": lambda a, b: {abs(a - b)}})
    xet("L10_C8_B23_TH129_MC_A_01", lambda d: ds_so(d) if "tầng cuối cùng" in d and len(ds_so(d)) == 3 else None, {
        "01": lambda a, b, c: {a + b + c}, "02": lambda a, b, c: {a * b + c, a + b * c}})
    xet("L10_C8_B24_VD138_MC_B_01", lambda d: ds_so(d)[:1] if "đa giác lồi có" in d and "cạnh thì" in d else None, {
        "13": lambda n: {comb(n, 2)}, "14": lambda n: {n * (n - 3)}})
    xet("L10_C8_B24_TH136_MC_A_01", lambda d: [int(x) for x in re.search(r"A_\{(\d+)\}\^\{(\d+)\}", d).groups()], {
        "01": lambda n, k: {comb(n, k)}, "02": lambda n, k: {factorial(n)}})
    xet("L10_C8_B24_TH137_MC_A_01", lambda d: [int(x) for x in re.search(r"C_\{(\d+)\}\^\{(\d+)\}", d).groups()], {
        "01": lambda n, k: {perm(n, k)}, "02": lambda n, k: {factorial(n)}})

    def nhi_thuc(d):
        m = re.search(r"x\^\{(\d)\}\$ trong khai triển(?: của)? ?\$\\left\((\d) ([+-]) (\d)x\\right\)\^\{(\d)\}", d)
        return m and [int(m[5]), int(m[1]), int(m[2]), int(m[3] + m[4])]
    for ten in ("L10_C8_B25_TH139_SA_A_01", "L10_C8_B25_TH140_SA_A_01"):
        xet(ten, nhi_thuc, {
            "02": lambda n, k, a, b: {a ** (n - k) * b ** k}, "03": lambda n, k, a, b: {-comb(n, k) * a ** (n - k) * b ** k},
            "04": lambda n, k, a, b: {comb(n, k) * a ** k * b ** (n - k)}, "05": lambda n, k, a, b: {comb(n, k) * b ** k}})
    assert len(gap) >= 20 and min(gap.values()) >= 3, dict(gap)


def test_y_nghia_ma_chuong_9():
    tong = 0
    for hat in range(LAN):
        de, _, ma, pa = cac_ma("L10_C9_B26_NB149_MC_A_01", hat)
        s = ds_so(de) or [int(x) for x in re.findall(r"= (\d+)", de)]
        if len(s) == 2:
            om, t = s
            for ch, k in ma.items():
                a, b = map(int, re.search(r"dfrac\{(\d+)\}\{(\d+)\}", pa[ch]).groups())
                assert (a, b) == {"01": (om, t), "04": (om - t, om), "05": (1, om)}[k]
                tong += 1
        # biến cố đối trên xúc xắc: mã 01 rời với A, mã 02 giao với A
        de, _, ma, pa = cac_ma("L10_C9_B26_TH150_MC_A_01", hat)
        tap = lambda x: set(re.search(r"\\\{(.*)\\\}", x)[1].replace(" ", "").split(";")) - {""}
        om = tap(re.search(r"Omega = (\\\{.*?\\\})", de)[1])
        dung = [x for ch, x in pa.items() if ch not in ma]
        for ch, k in ma.items():
            la_doi = tap(pa[ch]) == om - tap(dung[0])
            assert (k == "08") == la_doi
        tong += 1
    assert tong > LAN
    # NB147: phân loại lại 12 cặp bằng cách liệt kê
    import inspect
    nguon = inspect.getsource(inspect.unwrap(M["L10_C9"].L10_C9_B26_NB147_MC_A_01))
    cap = eval(nguon[nguon.index("CAP = [") + 6:nguon.index("\n    ]\n") + 6].strip())
    XX = [(a, b) for a in range(1, 7) for b in range(1, 7)]
    X1, S3, H = list(range(1, 7)), [(i & 1, i >> 1 & 1, i >> 2 & 1) for i in range(8)], range(4)
    D = {   # điều kiện viết lại độc lập
        "Số chấm xuất hiện là số chẵn": lambda v: v % 2 == 0, "Số chấm xuất hiện là số lẻ": lambda v: v % 2, "Số chấm xuất hiện là số nguyên tố": lambda v: v in (2, 3, 5),
        "Số chấm xuất hiện nhỏ hơn hoặc bằng $4$": lambda v: v <= 4, "Số chấm xuất hiện lớn hơn hoặc bằng $4$": lambda v: v >= 4, "Số chấm xuất hiện khác $6$": lambda v: v != 6,
        "Số chấm xuất hiện chia hết cho $3$": lambda v: v % 3 == 0, "Số chấm xuất hiện không chia hết cho $3$": lambda v: v % 3, "Số chấm xuất hiện chia hết cho $2$": lambda v: v % 2 == 0,
        "Có ít nhất một lần xuất hiện mặt sấp": lambda w: 1 in w, "Cả ba lần đều xuất hiện mặt ngửa": lambda w: 1 not in w, "Có ít nhất một lần xuất hiện mặt ngửa": lambda w: 0 in w,
        "Cả ba lần đều xuất hiện mặt sấp": lambda w: 0 not in w, "Có đúng một lần xuất hiện mặt ngửa": lambda w: w.count(0) == 1,
        "Hai viên bi lấy ra cùng màu": lambda d: d != 1, "Hai viên bi lấy ra khác màu": lambda d: d == 1, "Hai viên bi lấy ra đều màu xanh": lambda d: d == 0, "Hai viên bi lấy ra đều màu đỏ": lambda d: d == 2,
        "Có ít nhất một viên bi đỏ được lấy ra": lambda d: d >= 1, "Có ít nhất một viên bi xanh được lấy ra": lambda d: d <= 1, "Có đúng một viên bi đỏ được lấy ra": lambda d: d == 1,
        "Cả ba học sinh được chọn đều là nam": lambda n: n == 0, "Có ít nhất một học sinh nữ được chọn": lambda n: n >= 1, "Cả ba học sinh được chọn đều là nữ": lambda n: n == 3,
        "Có đúng một học sinh nữ được chọn": lambda n: n == 1, "Có ít nhất một học sinh nam được chọn": lambda n: n <= 2, "Có nhiều nhất một học sinh nữ được chọn": lambda n: n <= 1,
        "Có ít nhất hai học sinh nữ được chọn": lambda n: n >= 2, "Có đúng hai học sinh nữ được chọn": lambda n: n == 2,
        "Tích số chấm xuất hiện là số lẻ": lambda c: c[0] * c[1] % 2, "Có ít nhất một con xúc xắc xuất hiện mặt có số chấm chẵn": lambda c: c[0] % 2 == 0 or c[1] % 2 == 0,
        "Cả hai con xúc xắc đều xuất hiện mặt có số chấm chẵn": lambda c: c[0] % 2 == 0 and c[1] % 2 == 0, "Cả hai con xúc xắc đều xuất hiện mặt có số chấm lẻ": lambda c: c[0] % 2 and c[1] % 2,
        "Có ít nhất một con xúc xắc xuất hiện mặt có số chấm lẻ": lambda c: c[0] % 2 or c[1] % 2,
        "Tổng số chấm xuất hiện không vượt quá $9$": lambda c: sum(c) <= 9, "Tổng số chấm xuất hiện không nhỏ hơn $9$": lambda c: sum(c) >= 9}

    def dk(p):
        if p in D:
            return D[p]
        m = re.fullmatch(r"(Tổng số|Số) chấm xuất hiện (bằng|lớn hơn|nhỏ hơn) \$(\d+)\$", p)
        gt = (lambda c: sum(c)) if m[1] != "Số" else (lambda v: v)
        n = int(m[3])
        return {"bằng": lambda v: gt(v) == n, "lớn hơn": lambda v: gt(v) > n, "nhỏ hơn": lambda v: gt(v) < n}[m[2]]
    assert len(cap) == 12
    for phep, A, doi, sai in cap:
        om = X1 if "một con xúc xắc" in phep else S3 if "đồng xu" in phep else range(3) if "viên bi" in phep else H if "học sinh" in phep else XX
        a = {x for x in om if dk(A)(x)}
        assert {x for x in om if dk(doi)(x)} == set(om) - a
        for p, k in sai:
            b = {x for x in om if dk(p)(x)}
            assert b != set(om) - a and k == (2 if a & b else 1), (A, p, k)
