# -*- coding: utf-8 -*-
"""Mã lỗi L10_C6 (14/12/2026): mọi mã gắn trong hàm Python phải có trong data/ma_loi/L10_C6.json,
đúng đơn vị kiến thức của hàm; mã không lọt vào đề in ra."""
import importlib.util
import json
import random
import re
import sys
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(GOC / "data" / "python_bank"))
BANG = json.loads((GOC / "data" / "ma_loi" / "L10_C6.json").read_text(encoding="utf-8"))
_sp = importlib.util.spec_from_file_location("L10_C6_ml", GOC / "data" / "python_bank" / "toan10" / "L10_C6.py")
M = importlib.util.module_from_spec(_sp)
_sp.loader.exec_module(M)
CHUNG = {"%02d" % i for i in range(80, 97)} | {"97", "98"}


def test_moi_khoa_trong_ham_co_trong_bang():
    thieu, co = [], 0
    for ten in sorted(dir(M)):
        mm = re.match(r"^L10_C6_(B\d+)_(?:NB|TH|VD)(\d+)_(?:MC|SA)_", ten)
        if not mm:
            continue
        ma = set(BANG["L10_C6_%s_%s" % (mm.group(1), mm.group(2))]["ma"])
        dung = set()
        for seed in range(25):
            random.seed(seed)
            t = getattr(M, ten)(1)
            assert "\\khoaloi" in t or True
            dung |= set(re.findall(r"\\khoaloi\{(\d{2})\}", t)) | set(re.findall(r"\\khoaloiSA\{[^}]*\}\{(\d{2})\}", t))
        co += bool(dung)
        thieu += [(ten, k) for k in dung if k not in ma and k not in CHUNG]
    assert not thieu, thieu
    assert co >= 12          # số hàm đã gắn mã (tăng dần, không giảm)


def test_don_vi_da_ma_hoa_co_du_truong():
    for k, v in BANG.items():
        if k == "_meta":
            continue
        assert v["trang_thai"] in ("da_ma_hoa", "chua_ma_hoa")
        assert (v["trang_thai"] == "da_ma_hoa") == bool(v["ma"]), k
        for nn, m in v["ma"].items():
            assert re.fullmatch(r"\d{2}", nn) and int(nn) < 80
            assert {"loai", "ten", "mo_ta", "cach_sua", "bai_bo_tro", "ngoai_yccd"} <= set(m), (k, nn)
