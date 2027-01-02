# -*- coding: utf-8 -*-
"""Đổi câu dẫn ở các chương cũ (cô Lan 29/12/2026): công thức, số liệu, hình, phương án, đáp án, lời giải phải giữ NGUYÊN."""
import collections
import importlib.util
import random
import re
import sys
from pathlib import Path

import numpy as np
import pytest

GOC = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(GOC / "data" / "python_bank"))
import cach_hoi_chung as C  # noqa: E402

TEP = sorted(p for b in ("python_bank", "python_bank_en") for p in (GOC / "data" / b).glob("toan*/L*_C*.py")
             if "\nap_dung_chung(" in p.read_text(encoding="utf-8"))
LAN = 8


def nap(p):
    sp = importlib.util.spec_from_file_location("chc_%s_%s" % (p.parts[-3], p.stem), p)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def gieo(s):
    random.seed(s)
    np.random.seed(s)


def tach(t):
    m = re.search(r"\\(?:choice|shortans|loigiai)", t)
    i = m.start() if m else len(t)
    return t[:i], t[i:]


def toan(s):
    return re.findall(r"\$[^$]*\$|``.*?''", re.sub(r"(?<!\\)%[^\n]*", "", s), re.S)


def test_co_du_moi_chuong():
    """Mọi chương đều có biến thể câu dẫn (chương 6, 7 lớp 10 dùng cach_hoi.py riêng)."""
    moi = {(p.parts[-3], p.stem) for b in ("python_bank", "python_bank_en") for p in (GOC / "data" / b).glob("toan*/L*_C*.py")}
    thieu = {x for x in moi - {(p.parts[-3], p.stem) for p in TEP} if x[1] not in ("L10_C6", "L10_C7")}
    assert not thieu


def test_mau_cau_du_cho_trong():
    """Mọi cách viết trong mau_cau.py phải dùng đúng các ô trống của câu gốc, để không rơi mất công thức hay dữ kiện."""
    import mau_cau
    for bang in (mau_cau.VIET, mau_cau.ANH):
        for ds in mau_cau.doc(bang):
            goc = sorted(re.findall(r"[@~]\d", ds[0]))
            for x in ds[1:]:
                assert sorted(re.findall(r"[@~]\d", x.replace("^", "~"))) == goc, (ds[0], x)


@pytest.mark.parametrize("tep", TEP, ids=lambda p: "%s-%s" % (p.parts[-3], p.stem))
def test_chi_doi_loi_dan(tep):
    m, kieu = nap(tep), collections.Counter()
    ten = [x for x in dir(m) if re.match(tep.stem + r"_.*_\d\d$", x)]
    for h in ten:
        thay = set()
        for s in range(LAN):
            gieo(s)
            try:
                f = getattr(m, h).__wrapped__
                try:
                    a = f(1)
                except TypeError:                     # vài hàm Đúng/Sai cũ bắt buộc có socot
                    a = f(1, 1)
            except ValueError:
                continue
            b = C.doi_ca_chuoi(a, random.Random(s), "python_bank_en" in str(tep))
            (da, ra), (db, rb) = tach(a), tach(b)
            assert ra == rb, h
            assert sorted(toan(da)) == sorted(toan(db)), (h, da, db)
            assert re.findall(r"\d+", da) == re.findall(r"\d+", db) or sorted(re.findall(r"\d+", da)) == sorted(re.findall(r"\d+", db)), h
            assert "\x00" not in b and "\x01" not in b and "  bằng" not in db and "Xét Xét" not in db
            assert da.count("{") == db.count("{") and da.count("}") == db.count("}"), h
            for tu in (r"\textbf{sai}", r"\textbf{không", r"\textbf{khác}", r"\textbf{đúng}"):
                assert da.count(tu) == db.count(tu), (h, tu)
            thay.add(re.sub(r"\d+", "#", re.sub(r"\$[^$]*\$", "#", db)))
        kieu[len(thay) >= 2] += 1
    if "python_bank_en" not in str(tep):
        assert kieu[True] >= 0.95 * sum(kieu.values()), kieu


def test_tat_thi_khong_doi():
    de = "Cho tam giác $ABC$ có $AB = 3$. Tính $BC$."
    assert any(C.doi_cau_dan(de, random.Random(i)) != de for i in range(20))
    assert all("$AB = 3$" in C.doi_cau_dan(de, random.Random(i)) for i in range(50))


def test_de_co_dau_cach_o_dau():
    """01/01/2027: đề mở đầu bằng dấu cách vẫn đổi được câu dẫn đầu tiên."""
    t = "\\begin{ex}%%[?]\n Khẳng định nào sau đây \\textbf{đúng}?\n\\choice{A}{B}{C}{D}\n\\loigiai{}\\end{ex}"
    assert len({C.doi_ca_chuoi(t, random.Random(i)) for i in range(30)}) >= 3


@pytest.mark.parametrize("tep", [p for p in TEP if p.parts[-3] == "python_bank"], ids=lambda p: p.stem)
def test_moi_ham_it_nhat_ba_cau_dan(tep):
    """Cô Lan 01/01/2027: hàm nào cũng phải có nhiều câu dẫn (từ 3 kiểu trở lên), không tính đổi số liệu."""
    m, it = nap(tep), []
    for h in [x for x in dir(m) if re.match(tep.stem + r"_.*_\d\d$", x)]:
        kieu = set()
        for s in range(60):
            gieo(s)
            f = getattr(m, h).__wrapped__
            try:
                a = f(1)
            except TypeError:
                a = f(1, 1)
            except ValueError:
                continue
            b = tach(C.doi_ca_chuoi(a, random.Random(s)))[0]
            kieu.add(re.sub(r"\s+", " ", re.sub(r"\d+", "#", re.sub(r"\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}|\$[^$]*\$", "#", b, flags=re.S))))
            if len(kieu) >= 3:
                break
        if len(kieu) < 3:
            it.append(h)
    assert not it, it


def test_moi_tinh_huong_chuong_8_it_nhat_ba_cau_dan():
    """Cô Lan 01/01/2027: mỗi TÌNH HUỐNG (không chỉ mỗi hàm) của các dạng bổ sung chương 8 có từ 3 cách viết câu dẫn trở lên."""
    import test_l10_c8_bo_sung_sgk_sbt_01_01 as T
    m = nap(next(p for p in TEP if p.stem == "L10_C8" and p.parts[-3] == "python_bank"))
    che, kieu = (lambda x: re.sub(r"\$[^$]*\$", "#", x)), {}
    for h in T.SO:
        for s in range(60):
            gieo(s)
            a = getattr(m, "L10_C8_" + h).__wrapped__(1)
            k = che(tach(a)[0])
            if k not in kieu:
                kieu[k] = {che(tach(C.doi_ca_chuoi(a, random.Random(i)))[0]) for i in range(40)}
    it = [k for k, v in kieu.items() if len(v) < 3]
    assert not it, it
