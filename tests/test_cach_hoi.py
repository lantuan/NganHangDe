"""Đa dạng lời văn (cô Lan 29/12/2026): đổi cách hỏi nhưng KHÔNG đổi số liệu, phương án, đáp án; Việt và Anh đi cùng nhau."""
import importlib.util
import os
import random
import re
import sys
from pathlib import Path

import pytest

GOC = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(GOC / "data" / "python_bank"))
import cach_hoi  # noqa: E402

LAN = int(os.environ.get("CH_LAN", "25"))
CHUONG = sorted(p.stem for p in (GOC / "data/python_bank").glob("toan*/L*_C*.py") if "\nCACH_HOI = [" in p.read_text(encoding="utf-8"))
_KHO = {}


def nap(bank, stem):
    k = (bank, stem)
    if k not in _KHO:
        p = GOC / "data" / bank / ("toan" + stem.split("_")[0][1:]) / (stem + ".py")
        sp = importlib.util.spec_from_file_location("%s_%s_ch" % (stem, bank), p)
        m = importlib.util.module_from_spec(sp)
        sys.modules[sp.name] = m
        sp.loader.exec_module(m)
        _KHO[k] = m
    return _KHO[k]


def cac_ham(stem):
    return sorted(x for x in dir(nap("python_bank", stem)) if re.match(r"%s_.*_\d\d$" % stem, x))


def goi(bank, stem, ten, hat, bat, monkeypatch):
    monkeypatch.setattr(cach_hoi, "BAT", bat)
    random.seed(hat)
    s = getattr(nap(bank, stem), ten)(1)
    return s, random.getstate()


def toan(s):
    s = re.sub(r"\\text\{[^{}]*\}", "", s)
    return sorted(re.sub(r"(?<=\d),(?=\d)", ".", x).replace(" ", "") for x in re.findall(r"\$(.*?)\$", s, re.S))


def tach(s):
    m = re.search(r"\\(?:choice(?![a-zA-Z])|shortans|loigiai)", s)
    return s[:m.start()], s[m.start():]


def khung(s):
    return re.sub(r"\s+", " ", re.sub(r"\$[^$]*\$|\d+(?:[.,]\d+)?", "#", re.sub(r"\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}|%[^\n]*", "", tach(s)[0], flags=re.S)))


@pytest.mark.parametrize("stem", CHUONG)
@pytest.mark.parametrize("bank", ["python_bank", "python_bank_en"])
def test_luat_hop_le(stem, bank):
    v = nap(bank, stem).CACH_HOI
    assert len(v) == len(nap("python_bank", stem).CACH_HOI)
    for ds, goc in zip(v, nap("python_bank", stem).CACH_HOI):
        assert len(ds) == len(goc) >= 3 and len(set(ds)) >= 3, ds
        co = set(re.findall(r"@\d", ds[0]))
        for x in ds:
            assert set(re.findall(r"@\d", x)) <= co, x
            assert x == x.strip() and "  " not in x, x


@pytest.mark.parametrize("ten", [(s, t) for s in CHUONG for t in cac_ham(s)], ids=lambda t: t[1])
def test_doi_loi_khong_doi_toan(ten, monkeypatch):
    stem, ham = ten
    thay = set()
    for i in range(LAN):
        goc, _ = goi("python_bank", stem, ham, i, False, monkeypatch)
        moi, tt = goi("python_bank", stem, ham, i, True, monkeypatch)
        anh, ta = goi("python_bank_en", stem, ham, i, True, monkeypatch)
        assert "@" not in tach(moi)[0] and "@" not in tach(anh)[0]
        # phần phương án, đáp án, lời giải: số liệu y hệt
        assert toan(tach(goc)[1]) == toan(tach(moi)[1])
        assert goc.count("\\True") == moi.count("\\True") == anh.count("\\True")
        # phần đề: không thêm số liệu mới ngoài $x$, $Oy$... có sẵn trong luật
        them = [x for x in toan(tach(moi)[0]) if x not in toan(tach(goc)[0])]
        if "_TF_" in ham:                     # phát biểu Đúng/Sai: chỉ dùng số đã có trong phát biểu gốc (và 0, 2 của "= 0", x^2)
            so = set(re.findall(r"\d+", tach(goc)[0])) | {"0", "2"}
            assert all(set(re.findall(r"\d+", x)) <= so for x in them), them
        else:
            assert all(not re.search(r"\d", x.replace("x^2", "")) for x in them), them
        assert tt == ta, "bản Việt và Anh rút khác nhau: %s | %s" % (khung(moi), khung(anh))
        thay.add(khung(moi))
    assert len(thay) >= 3, thay
