"""Đề đã tạo mất hết tệp thì ẩn và xoá (cô Lan 01/01/2027). Supabase giả, tệp thật trong thư mục tạm."""
from datetime import datetime, timedelta, timezone

import pytest

from app.services import history_service as h


class _KQ:
    def __init__(self, data): self.data = data


class _Q:
    def __init__(self, kho, bang): self.kho, self.bang, self.loc, self.xoa, self.khoang = kho, bang, [], False, None
    def select(self, *a, **k): return self
    def delete(self): self.xoa = True; return self
    def eq(self, c, v): self.loc.append(lambda d: d.get(c) == v); return self
    def lt(self, c, v): self.loc.append(lambda d: d[c] < v); return self
    def in_(self, c, v): self.loc.append(lambda d: d.get(c) in v); return self
    def order(self, c, desc=False): self.sx = (c, desc); return self
    def limit(self, n): self.khoang = (0, n - 1); return self
    def range(self, a, b): self.khoang = (a, b); return self

    def execute(self):
        if self.bang in self.kho.get("_hong", ()):
            raise RuntimeError("mat ket noi")
        ds = [d for d in self.kho.get(self.bang, []) if all(f(d) for f in self.loc)]
        if self.xoa:
            self.kho[self.bang] = [d for d in self.kho[self.bang] if d not in ds]
        if self.bang == "de_da_sinh":
            ds = sorted(ds, key=lambda d: d["created_at"], reverse=getattr(self, "sx", ("", False))[1])
        if self.khoang:
            ds = ds[self.khoang[0]:self.khoang[1] + 1]
        return _KQ([dict(d) for d in ds])


@pytest.fixture
def moi_truong(monkeypatch, tmp_path):
    kho = {"de_da_sinh": [], "file_de": [], "bai_giao": [], "exam_history": []}
    monkeypatch.setattr(h, "supabase", type("S", (), {"table": lambda self, b: _Q(kho, b)})())
    monkeypatch.setattr(h, "_GOC_DU_AN", tmp_path)
    monkeypatch.setattr(h, "_THU_MUC_DUOC_XOA_FILE", (tmp_path / "data",))
    for t in ("exports", "temp", "exports_en", "temp_en"):
        (tmp_path / "data" / t).mkdir(parents=True)

    def them(ma, gio=72, con=(), mat=("exports/%s.pdf", "temp/%s.tex"), gv="gv", ngoai=False):
        tao = (datetime.now(timezone.utc) - timedelta(hours=gio)).isoformat()
        kho["de_da_sinh"].append({"id": ma, "user_id": gv, "role": "teacher", "created_at": tao})
        for m in mat:
            goc = "/may/khac/data/" if ngoai else str(tmp_path / "data") + "/"
            kho["file_de"].append({"de_id": ma, "loai_file": "tex" if m.endswith("tex") else "de", "duong_dan": goc + m % ma})
        for c in con:
            (tmp_path / "data" / (c % ma)).write_text("x")
    return kho, them


def _ma(ds): return {d["id"] for d in ds}


def test_an_va_xoa_dung_de(moi_truong):
    kho, them = moi_truong
    them("mat"); them("khong_co_dong_tep", mat=())
    them("con_pdf", con=("exports/%s.pdf",)); them("con_ban_anh", con=("exports_en/%s.pdf",))
    them("moi_tao", gio=1, mat=()); them("may_khac", ngoai=True)
    them("da_lam"); kho["exam_history"].append({"id": 1, "de_thi_id": "da_lam"})
    them("dang_giao"); kho["bai_giao"].append({"id": 1, "de_id": "dang_giao"})
    them("gv_khac", gv="gv2")
    con_hien = {"con_pdf", "con_ban_anh", "moi_tao", "may_khac"}
    assert _ma(h.lay_de_cua_giao_vien("gv")) == con_hien
    assert h.don_de_mat_tep("gv", xoa_that=False) == 2 and len(kho["de_da_sinh"]) == 9
    assert h.don_de_mat_tep("gv") == 2
    assert _ma(kho["de_da_sinh"]) == con_hien | {"da_lam", "dang_giao", "gv_khac"}
    assert "mat" not in {f["de_id"] for f in kho["file_de"]}
    assert h.don_de_mat_tep() == 1                      # cron: mọi giáo viên


def test_loi_doc_bang_tep_thi_khong_xoa(moi_truong):
    kho, them = moi_truong
    them("mat"); kho["_hong"] = ("file_de",)
    assert h.don_de_mat_tep("gv") == -1 and len(kho["de_da_sinh"]) == 1


def test_de_cu_con_tep_khong_bi_de_mat_tep_che(moi_truong):
    kho, them = moi_truong
    for i in range(120):
        them("m%d" % i, gio=48)
    them("cu", gio=500, con=("exports/%s.pdf",))
    assert _ma(h.lay_de_cua_giao_vien("gv", limit=5)) == {"cu"}


def test_gio_viet_nam(moi_truong):
    kho, them = moi_truong
    them("a", con=("exports/%s.pdf",))
    for ghi in ("2026-12-31T20:05:00+00:00", "2026-12-31T20:05:00"):
        kho["de_da_sinh"][0]["created_at"] = ghi
        assert h.lay_de_cua_giao_vien("gv")[0]["tao_luc"] == "03:05 01/01/2027"
