# -*- coding: utf-8 -*-
"""Gộp mã lỗi lớp 10 (31/12/2026): mã cũ quy về mã gộp khi đọc; bảng chỉ hiện mã gộp; không mã nào bị xoá."""
import json
import sys
from pathlib import Path

GOC = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(GOC))
from app.services import bang_ma_loi_service as B, phan_tich_service as PT  # noqa: E402

D = GOC / "data" / "ma_loi"
CHUNG = json.loads((D / "CHUNG_TOAN.json").read_text(encoding="utf-8"))


def test_moi_ma_gop_co_dich():
    dem = 0
    for f in sorted(D.glob("L*.json")):
        for dv, v in json.loads(f.read_text(encoding="utf-8")).items():
            for nn, m in ({} if dv.startswith("_") else v["ma"]).items():
                g = m.get("gop_vao")
                if not g:
                    continue
                dem += 1
                dich = (CHUNG if int(g) >= 80 else v["ma"])[g]
                assert not dich.get("gop_vao") and not dich.get("ngung"), (dv, nn)
                mnl = v["ma_nang_luc"][0]
                assert PT.chuan_ma_loi(f"{mnl}.{nn}") == f"{mnl}.{g}"
                assert PT.tra_ma_loi(f"{mnl}.{nn}")["ten"] == dich["ten"]
    assert dem > 400


def test_vi_du_cua_co():
    q = lambda ma: PT.chuan_ma_loi(ma).rsplit(".", 1)[1]
    assert [q("L10_C4_B8_TH044." + n) for n in ("01", "02", "03")] == ["01"] * 3 or [q("L10_C4_B9_TH044." + n) for n in ("01", "02", "03")] == ["01"] * 3
    assert q("L10_C6_B15_NB087.83") == "80" and q("L10_C6_B15_NB087.88") == "86"
    assert q("L10_C6_B15_NB087.81") == "80" and q("L10_C4_B7_NB038.81") == "81"
    assert q("L10_C4_B7_NB038.98") == "98" and q("L10_C4_B7_NB038.00") == "00"


def test_ma_chung_dung_chuong():
    chung = lambda c: {m["nn"] for m in B.bang_chuong(c)["chung"]}
    assert "81" in chung("L10_C4") and "81" not in chung("L10_C6") and "89" not in chung("L10_C6")
    assert not {"82", "83", "87", "88", "90", "92", "93", "94", "96"} & chung("L10_C4")
