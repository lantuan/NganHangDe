# -*- coding: utf-8 -*-
"""Lớp -> Bảng mã lỗi (30/12/2026): trang chỉ cho giáo viên; bảng đủ mã như data/ma_loi; tra một mã ra đúng tên, cách sửa."""
import json
import re
import sys
from pathlib import Path

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

GOC = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(GOC))
from app.routers import phan_tich as R  # noqa: E402
from app.services import bang_ma_loi_service as B  # noqa: E402

CHUONG = [c["chuong"] for c in B.cac_chuong()]


@pytest.fixture
def web(monkeypatch):
    monkeypatch.chdir(GOC)
    monkeypatch.setattr(R, "get_current_user", lambda r: None)
    monkeypatch.setattr(R, "yeu_cau_giao_vien", lambda r, u=None: None)
    a = FastAPI()
    a.include_router(R.router)
    return TestClient(a)


@pytest.mark.parametrize("c", CHUONG)
def test_bang_du_ma(web, c):
    goc = json.loads((GOC / "data" / "ma_loi" / (c + ".json")).read_text(encoding="utf-8"))
    d = web.get("/gv/lop/ma-loi/data", params={"chuong": c}).json()
    co = {(x["don_vi"], m["nn"]): m for x in d["don_vi"] for m in x["ma"]}
    can = {(dv, nn): m for dv, v in goc.items() if not dv.startswith("_") for nn, m in (v.get("ma") or {}).items() if not m.get("ngung") and not m.get("gop_vao")}
    assert set(co) == set(can)
    assert all(co[k]["ten"] == can[k]["ten"] and co[k]["cach_sua"] == can[k]["cach_sua"] for k in can)
    assert {"00", "80", "91", "95", "97", "98", "99"} <= {m["nn"] for m in d["chung"]}


@pytest.mark.parametrize("c", CHUONG)
def test_tra_tung_ma(c):
    goc = json.loads((GOC / "data" / "ma_loi" / (c + ".json")).read_text(encoding="utf-8"))
    for dv, v in goc.items():
        for nn, m in ({} if dv.startswith("_") else v.get("ma") or {}).items():
            for mnl in v["ma_nang_luc"]:
                k = B.tra_mot_ma(mnl + "." + nn)
                assert k["don_vi"] == dv and (m.get("ngung") or m.get("gop_vao") or k["ten"] == m["ten"])


def test_ma_chung_va_ma_la(web):
    assert "điều kiện" in B.tra_mot_ma("L10_C6_B15_NB087.91")["ten"]
    for nn in ("00", "97", "98", "99"):
        assert B.tra_mot_ma("L10_C4_B7_TH037." + nn)["ten"]
    assert web.get("/gv/lop/ma-loi/mot", params={"ma": "linh tinh"}).status_code == 404
    r = web.get("/gv/lop/ma-loi/mot", params={"ma": "L10_C4_B8_NB040.01"}).json()
    assert r["success"] and r["ten"] and r["chu"]["cach_sua"] == "Cách sửa"


def test_trang(web):
    t = web.get("/gv/lop/ma-loi", params={"ma": "L10_C6_B15_NB087.01"}).text
    assert re.search(r'value="L10_C6" selected', t) and 'const MA_MO = "L10_C6_B15_NB087.01"' in t
    assert "Bảng mã lỗi</a>" in t
    t = web.get("/gv/lop/ma-loi", params={"ma": '"><script>x'}).text
    assert "<script>x" not in t


def test_khach_khong_xem_duoc(monkeypatch):
    from app.core import deps
    monkeypatch.setattr(R, "get_current_user", lambda r: None)
    monkeypatch.setattr(deps, "lay_vai_tro", lambda r, u=None: "khach")
    a = FastAPI()
    a.include_router(R.router)
    w = TestClient(a, follow_redirects=False)
    for u in ("/gv/lop/ma-loi", "/gv/lop/ma-loi/data?chuong=L10_C4", "/gv/lop/ma-loi/mot?ma=L10_C4_B8_NB040.01"):
        assert w.get(u).status_code == 303


def test_cac_trang_phan_tich_bam_duoc_vao_ma():
    for f in ("nang_luc_chuong", "phan_tich_lop", "phan_tich_hs"):
        s = (GOC / "app/templates/teacher" / (f + ".html")).read_text(encoding="utf-8")
        assert "js/ma_loi.js" in s and "MaLoi.the(" in s and "student/mathjax.html" in s


VIET = re.compile("[ăâđêôơưáàảãạấầẩẫậắằẳẵặéèẻẽẹếềểễệíìỉĩịóòỏõọốồổỗộớờởỡợúùủũụứừửữựýỳỷỹỵ]", re.I)


@pytest.mark.parametrize("c", CHUONG)
def test_trang_tieng_anh_khong_con_chu_viet(web, c):
    """30/12/2026, cô Lan: "lỗi nửa tiếng Anh nửa tiếng Việt". Công thức trong bản dịch phải lấy đúng từ bản Việt."""
    web.cookies.set("lang", "en")
    d = web.get("/gv/lop/ma-loi/data", params={"chuong": c}).json()
    vi = {(x["don_vi"], m["nn"]): m for x in B.bang_chuong(c)["don_vi"] for m in x["ma"]}
    for x in d["don_vi"]:
        assert not VIET.search(x["ten"]), x["don_vi"]
        for m in x["ma"]:
            chu = " ".join(m[k] for k in ("ten", "mo_ta", "cach_sua", "ten_loai"))
            assert not VIET.search(chu), (x["don_vi"], m["nn"], chu)
            so = lambda s: set(re.findall(r"\\dfrac\{[^$]*?\}\{[^$]*?\}|\\sqrt\{[^$]*?\}", s))
            goc = vi[(x["don_vi"], m["nn"])]
            assert so(m["cach_sua"]) == so(goc["cach_sua"]), (x["don_vi"], m["nn"])
    assert not VIET.search(json.dumps(d["chung"], ensure_ascii=False))


def test_lop_10_va_lop_11_khong_lan_ban_dich():
    a, b = B.tra_mot_ma("L10_C4_B10_TH050.01", "en"), B.tra_mot_ma("L11_C4_B10_TH050.01", "en")
    assert a["ten"] != b["ten"] and "plane" in b["ten"].lower()


def test_trang_muc_lop_dich_het_giao_dien():
    """Mọi chữ Việt trong các trang mục Lớp đều có trong từ điển giao diện."""
    sys.path.insert(0, str(GOC / "scripts"))
    import i18n_trich_chuoi as T
    td = json.loads((GOC / "data" / "i18n" / "en_ui.json").read_text(encoding="utf-8"))
    for f in ("lop", "phan_tich_lop", "nang_luc_chuong", "phan_tich_hs", "ma_loi"):
        s = (GOC / "app/templates/teacher" / (f + ".html")).read_text(encoding="utf-8")
        for bt in (r"<!--.*?-->", r"(?m)^\s*//.*$", r"(?<![:\"'])//[^\n]*", r"/\*.*?\*/", r"\{#\s.*?#\}"):
            s = re.sub(bt, "", s, flags=re.S if "*?" in bt else 0)
        assert [d for d in T.trich_tu_van_ban(s) if d not in td] == [], f
