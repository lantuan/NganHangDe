# -*- coding: utf-8 -*-
"""Mã lỗi theo ID Python (docs/31, 02/12/2026): khóa lỗi đi theo phương án nhiễu, không lệch khi xáo A/B/C/D,
không lọt vào đề/PDF/Word/web; câu cũ không có khóa vẫn chạy như trước."""
import json
import random
import re
import sys
from pathlib import Path

import pytest

GOC = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(GOC))
sys.path.insert(0, str(GOC / "data" / "python_bank"))
import math_type as mt  # noqa: E402
from app.services import answer_parser_service as P  # noqa: E402
from app.services import ma_loi_service as ML  # noqa: E402


def test_khoa_khong_hop_le_bi_chan():
    for xau in ("cong", "CONG_HAI", "1", "001", "00", "99", 0, 99, 100, "", None, True):
        with pytest.raises(mt.CauHongError):
            mt.loi(xau, "$1$")


def test_nhieu_co_khoa_van_la_str_thuong():
    x = mt.loi(1, "$7$")
    assert x == "$7$" and isinstance(x, str) and "$7$" in ["$7$"] and x.khoa == "01"


@pytest.mark.parametrize("seed", range(60))
def test_mc_khoa_di_theo_dung_phuong_an_sau_xao(seed):
    random.seed(seed)
    nh = [mt.loi(1, "$1$"), ("$2$", 2), "$3$"]
    r = P.trich_dap_an(mt.MC_SA_answer_text("De", "$9$", nh, "gl", 0, 0, 1))
    pa = r["phuong_an"]
    chu = {v: k for k, v in pa.items()}
    assert pa[r["dap_an_dung"]] == "$9$"
    assert r["ma_loi"] == {chu["$1$"]: "01", chu["$2$"]: "02"}      # "$3$" khong khoa -> khong co mat
    assert "khoaloi" not in r["de_bai"] and all("khoaloi" not in v for v in pa.values())


def test_mc_const_va_nhieu_trung_uu_tien_cai_co_khoa():
    random.seed(1)
    r = P.trich_dap_an(mt.MC_SA_answer_const("De", 9, ["1", mt.loi("01", "1"), 2, 3], "gl", 0, 0, 1))
    assert list(r["ma_loi"].values()) in (["01"], []) and len(r["phuong_an"]) == 4
    # nhieu "1" xuat hien hai lan: neu duoc chon thi PHAI mang khoa
    for k, v in r["phuong_an"].items():
        if v == "$ 1$" or v == "$1$":
            assert r["ma_loi"].get(k) == "01"


def test_sa_khoa_loi_so_voi_cau_tra_loi_hoc_sinh():
    random.seed(2)
    b = mt.MC_SA_answer_text("De", "$13$", [mt.loi("01", "$7$"), ("$\\dfrac{1}{2}$", "02"), "$5$"], "gl", 0, 0, 2)
    r = P.trich_dap_an(b)
    assert r["dap_an_dung"] == "$13$" and "khoaloi" not in r["de_bai"]
    assert P.xac_dinh_ma_loi_sa(b, " 7 ") == "01"
    assert P.xac_dinh_ma_loi_sa(b, "1/2") == "02"
    assert P.xac_dinh_ma_loi_sa(b, "5") == "00" and P.xac_dinh_ma_loi_sa(b, "99") == "00"
    assert P.xac_dinh_ma_loi_sa(b, "") == "99" and P.xac_dinh_ma_loi_sa(b, None) == "99"


def test_tf_chi_y_sai_moi_co_khoa():
    random.seed(3)
    ds = [[("{\\True ydung%d}" % i, "g"), (mt.gan_loi(i + 1, "{ysai%d}" % i), "g")] for i in range(4)]
    for _ in range(20):
        r = P.trich_dap_an(mt.TF_baitoan_du("De", ds, 0, 0, 1))
        assert "khoaloi" not in " ".join(r["phat_bieu"].values())
        for y, dung in r["dap_an_dung"].items():
            assert (y in r["ma_loi"]) == (not dung)
    with pytest.raises(mt.CauHongError):
        mt.gan_loi(1, "{\\True ydung}")


def test_cau_khong_khoa_chay_nhu_cu():
    random.seed(4)
    r = P.trich_dap_an(mt.MC_SA_answer_text("De", "$9$", ["$1$", "$2$", "$3$"], "gl", 0, 0, 1))
    assert r["ma_loi"] == {} and len(r["phuong_an"]) == 4
    assert P.trich_dap_an(mt.MC_SA_answer_text("De", "$9$", ["$1$", "$2$", "$3$"], "gl", 0, 0, 2))["ma_loi_sa"] == {}


def test_macro_rong_co_trong_sty_va_word_bo_macro():
    for f in ("ex_test.sty", "ex_test_en.sty"):
        t = (GOC / "data" / "config" / f).read_text(encoding="utf-8")
        assert r"\providecommand{\khoaloi}[1]{}" in t and r"\providecommand{\khoaloiSA}[2]{}" in t
    from app.services import word_service
    b = mt.MC_SA_answer_text("De", "$13$", [mt.loi("01", "$7$"), "$1$", "$5$"], "gl", 0, 0, 2)
    sach = word_service._lam_sach(b, None, [])
    assert "khoaloi" not in sach and "01" not in sach


def test_truong_loi_mc_sa_tf():
    mc = {"generator_id": "L10_C4_B7_TH037_MC_A_01", "ma_loi": {"A": "01"}, "ngoai_yccd": True}
    assert ML.truong_loi(mc, "MC", "A", False)["ma_loi"] == "L10_C4_B7_TH037.01"
    assert ML.truong_loi(mc, "MC", "C", False)["ma_loi"] == "L10_C4_B7_TH037.00"
    assert ML.truong_loi(mc, "MC", "", False)["ma_loi"] == "L10_C4_B7_TH037.99"
    t = ML.truong_loi(mc, "MC", "B", True)
    assert t["ma_loi"] is None and t["ma_nang_luc"] == "L10_C4_B7_TH037" and t["ngoai_yccd"] is True
    tf = {"generator_id": "L10_C4_B7_TH037_TF_A_01", "ma_loi": {"b": "03"}, "dap_an_dung": {"a": True, "b": False, "c": False, "d": True}}
    ma = ML.truong_loi(tf, "TF", {"a": "dung", "b": "dung", "c": "dung", "d": ""}, {"a": True, "b": False, "c": False, "d": False})["ma_loi"]
    assert ma == {"b": "L10_C4_B7_TH037.03", "c": "L10_C4_B7_TH037.00", "d": "L10_C4_B7_TH037.99"}
    assert ML.ma_nang_luc_tu_id("L10_C4_TF_C_01") is None


def test_khoa_trong_l10_c4_deu_co_trong_bang_ma_loi():
    import importlib.util
    spec = importlib.util.spec_from_file_location("L10_C4_ml", GOC / "data" / "python_bank" / "toan10" / "L10_C4.py")
    M = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(M)
    bang = json.loads((GOC / "data" / "ma_loi" / "L10_C4.json").read_text(encoding="utf-8"))["L10_C4_B7_037"]["ma"]
    gap = set()
    for seed in range(80):
        for fn in (M.L10_C4_B7_TH037_MC_A_01, M.L10_C4_B7_TH037_SA_A_01):
            random.seed(seed)
            b = fn(1)
            gap |= set(re.findall(r"\\khoaloi(?:SA)?\{[^\n]*?\}\{?(\d{2})\}", b)) | set(re.findall(r"\\khoaloi\{(\d{2})\}", b))
    gap = {k for k in gap if int(k) < 80 and int(k) != 98}      # 80-96: lỗi chung của toán (CHUNG_TOAN.json), 98: đọc đề
    assert gap <= set(bang), gap - set(bang)     # 13/12/2026: mã trong hàm đã đổi sang bảng mới
    for k, v in bang.items():
        assert {"loai", "ten", "mo_ta", "cach_sua", "bai_bo_tro", "ngoai_yccd"} <= set(v), k


def test_tf_y_dung_y_sai_mang_don_vi_rieng_tung_y():
    ds = [
        [(mt.y_dung("L10_C4_B7_NB037", "{\\True a1}"), "g"), (mt.y_sai("L10_C4_B7_NB037", 1, "{a2}"), "g")],
        [(mt.y_dung("L10_C4_B7_TH037", "{\\True b1}"), "g"), (mt.y_sai("L10_C4_B7_TH037", 2, "{b2}"), "g")],
        [(mt.y_dung("L10_C4_B8_VD040", "{\\True c1}"), "g"), (mt.y_sai("L10_C4_B8_VD040", 0, "{c2}"), "g")],
        [(mt.y_dung("L10_C4_B9_VDC045", "{\\True d1}"), "g"), (mt.y_sai("L10_C4_B9_VDC045", 1, "{d2}"), "g")],
    ]
    mac = ["L10_C4_B7_NB037", "L10_C4_B7_TH037", "L10_C4_B8_VD040", "L10_C4_B9_VDC045"]
    for seed in range(20):
        random.seed(seed)
        r = P.trich_dap_an(mt.TF_baitoan_du("De", ds, 0, 0, 1))
        assert r["don_vi_y"] == dict(zip("abcd", mac))                      # ý đúng lẫn sai đều có đơn vị
        assert all("khoaloi" not in v for v in r["phat_bieu"].values())
        for y, dung in r["dap_an_dung"].items():
            assert (y in r["ma_loi"]) == (not dung)
    cau = {"generator_id": "L10_C4_TF_A_01", "dap_an_dung": {"a": False, "b": True, "c": False, "d": True},
           "don_vi_y": dict(zip("abcd", mac)), "ma_loi": {"a": mac[0] + ".01", "c": mac[2] + ".00"}}
    tl = {"a": "dung", "b": "sai", "c": "", "d": "dung"}
    out = ML.truong_loi(cau, "TF", tl, {"a": False, "b": False, "c": False, "d": True})
    assert out["ma_loi"] == {"a": "L10_C4_B7_NB037.01", "b": "L10_C4_B7_TH037.00", "c": "L10_C4_B8_VD040.99"}
    assert out["don_vi_y"] == dict(zip("abcd", mac)) and out["ket_qua_y"]["d"] is True


def test_y_dung_y_sai_chan_sai_khuon():
    for f in (lambda: mt.y_dung("L10_C4_B7_TH037", "{khong True}"), lambda: mt.y_sai("L10_C4_B7_TH037", 1, "{\\True x}"),
              lambda: mt.y_sai("L10_C4_TF_A", 1, "{x}"), lambda: mt.y_sai("L10_C4_B7_TH037", 99, "{x}")):
        with pytest.raises(mt.CauHongError):
            f()


# ---------------------------------------------------------------- đơn vị 038-042 (02/12/2026): khóa dùng có trong bảng JSON
def test_khoa_loi_038_042_deu_co_trong_bang_json():
    import importlib.util
    sp = importlib.util.spec_from_file_location("L10_C4_ml", GOC / "data" / "python_bank" / "toan10" / "L10_C4.py")
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    bang = json.loads((GOC / "data" / "ma_loi" / "L10_C4.json").read_text(encoding="utf-8"))
    assert "98" in bang["_meta"]["ma_chung"]
    so_ham_co_ma, thieu = 0, []
    for ten in sorted(dir(m)):
        mm = re.match(r"^L10_C4_(B\d+)_(?:NB|TH|VD)(\d+)_(?:MC|SA)_", ten)
        if not mm or mm.group(2) not in ("038", "039", "040", "041", "042", "043", "044", "045", "046", "047", "048", "049", "050", "051", "052", "053", "054", "055", "056", "057", "058", "059", "060", "061"):
            continue
        ma = set(bang.get("L10_C4_%s_%s" % (mm.group(1), mm.group(2)), {}).get("ma", {}))
        dung = set()
        for seed in range(12):
            random.seed(seed)
            t = getattr(m, ten)(1)
            dung |= set(re.findall(r"\\khoaloi\{([^}]*)\}", t)) | set(re.findall(r"\\khoaloiSA\{[^}]*\}\{([^}]*)\}", t))
        so_ham_co_ma += bool(dung)
        thieu += [(ten, k) for k in dung if k.split(".")[-1] not in ma and k.split(".")[-1] != "98" and int(k.split(".")[-1]) < 80]   # 80-96: lỗi chung
    assert not thieu, thieu
    # 12/12/2026: mã cũ trong ngân hàng L10_C4 đã vô hiệu (loi() trả nguyên phương án) - không còn đòi số hàm có mã


# ---------------------------------------------------------------- L11_C4 (03/12/2026): khóa dùng có trong bảng JSON
def test_khoa_loi_l11_c4_deu_co_trong_bang_json():
    import importlib.util
    sp = importlib.util.spec_from_file_location("L11_C4_ml", GOC / "data" / "python_bank" / "toan11" / "L11_C4.py")
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    bang = json.loads((GOC / "data" / "ma_loi" / "L11_C4.json").read_text(encoding="utf-8"))
    co, thieu = 0, []
    for ten in sorted(dir(m)):
        mm = re.match(r"^L11_C4_(B\d+)_(?:NB|TH|VD)(\d+)_(?:MC|SA)_", ten)
        if not mm:
            continue
        ma = set(bang.get("L11_C4_%s_%s" % (mm.group(1), mm.group(2)), {}).get("ma", {}))
        dung = set()
        for seed in range(15):
            random.seed(seed)
            t = getattr(m, ten)(1)
            dung |= set(re.findall(r"\\khoaloi\{([^}]*)\}", t)) | set(re.findall(r"\\khoaloiSA\{[^}]*\}\{([^}]*)\}", t))
        co += bool(dung)
        thieu += [(ten, k) for k in dung if k.split(".")[-1] not in ma and k.split(".")[-1] != "98" and int(k.split(".")[-1]) < 80]   # 80-96: lỗi chung
    assert not thieu, thieu
    # 12/12/2026: mã cũ trong ngân hàng L11_C4 đã vô hiệu - không còn đòi số hàm có mã
