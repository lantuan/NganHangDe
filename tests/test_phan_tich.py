"""Phân tích sau chấm bài (quy tắc cố định, không AI) - 02/12/2026."""
import sys
from pathlib import Path

GOC = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(GOC))

from app.services import phan_tich_service as PT  # noqa: E402


def mc(mnl, dung, ma_loi=None, ngoai=False):
    return {"loai_cau": "MC", "ma_nang_luc": mnl, "dung_sai_hoac_diem": dung, "ma_loi": ma_loi, "ngoai_yccd": ngoai}


def test_tach_ma():
    assert PT.tach_ma_nang_luc("L10_C4_B7_TH037") == ("L10_C4_B7_037", "TH")
    assert PT.tach_ma_nang_luc("L10_C4_B8_VDC040") == ("L10_C4_B8_040", "VDC")
    assert PT.tach_ma_nang_luc("L10_C4_TF_A") is None
    assert PT.tach_ma_loi("L10_C4_B7_TH037.01") == ("L10_C4_B7_TH037", "01")


def test_tf_tach_theo_y_va_dung_don_vi_rieng():
    c = {"loai_cau": "TF", "ma_nang_luc": None, "chi_tiet_tung_y": {"a": True, "b": False, "c": True, "d": False},
         "don_vi_y": {"a": "L10_C4_B7_NB038", "b": "L10_C4_B8_TH040", "c": "L10_C4_B8_VD040", "d": "L10_C4_B8_VDC040"},
         "ma_loi": {"b": "L10_C4_B8_TH040.00", "d": "L10_C4_B8_VDC040.99"}}
    ev = PT.tach_su_kien([c, {"loai_cau": "TL"}, mc(None, True)])
    assert [(e["don_vi"], e["muc"], e["dung"]) for e in ev] == [
        ("L10_C4_B7_038", "NB", True), ("L10_C4_B8_040", "TH", False), ("L10_C4_B8_040", "VD", True), ("L10_C4_B8_040", "VDC", False)]
    assert ev[1]["ma_loi"] == "L10_C4_B8_TH040.00" and ev[0]["ma_loi"] is None


def test_nguong_va_toi_thieu():
    ev = PT.tach_su_kien([mc("L10_C4_B7_TH037", False, "L10_C4_B7_TH037.01")] * 2)
    assert PT.phan_tich_hoc_sinh(ev)["don_vi"][0]["nhom"] == "chua_du_du_lieu"          # 2 < 3 sự kiện
    nhom = lambda d, s: PT.phan_tich_hoc_sinh(PT.tach_su_kien([mc("L10_C4_B7_TH037", True)] * d + [mc("L10_C4_B7_TH037", False)] * s))["don_vi"][0]["nhom"]
    assert nhom(1, 3) == "yeu" and nhom(2, 2) == "can_cung_co" and nhom(3, 1) == "vung" and nhom(3, 0) == "vung"


def test_lan_gan_nhat_nang_hon_va_ngoai_yccd_khong_tinh_yeu():
    cu = [mc("L10_C4_B7_TH037", False)] * 3
    moi = [mc("L10_C4_B7_TH037", True)] * 3
    ev = PT.tach_su_kien(moi, 0) + PT.tach_su_kien(cu, 1)
    d = PT.phan_tich_hoc_sinh(ev)["don_vi"][0]
    assert d["ti_le"] > 0.5 and d["nhom"] != "yeu"                                      # tiến bộ -> hết yếu
    ev = PT.tach_su_kien([mc("L10_C4_B7_TH037", False, ngoai=True)] * 4)
    d = PT.phan_tich_hoc_sinh(ev)["don_vi"][0]
    assert d["nhom"] == "chua_du_du_lieu" and d["chi_ngoai_yccd"] is True


def test_ma_loi_hay_gap_lay_cach_sua_tu_bang():
    ev = PT.tach_su_kien([mc("L10_C4_B7_TH037", False, "L10_C4_B7_TH037.01")] * 3 + [mc("L10_C4_B7_TH037", False, "L10_C4_B7_TH037.00")])
    d = PT.phan_tich_hoc_sinh(ev)["don_vi"][0]
    assert d["nhom"] == "yeu" and d["ma_loi_hay_gap"][0]["ma"] == "L10_C4_B7_TH037.01" and d["ma_loi_hay_gap"][0]["cach_sua"]
    assert d["ma_loi_hay_gap"][1]["cach_sua"] is None                                  # .00 không có trong bảng


def test_lop_va_goi_y_gv():
    sai = PT.phan_tich_hoc_sinh(PT.tach_su_kien([mc("L10_C4_B7_TH037", False, "L10_C4_B7_TH037.01")] * 4))
    dung = PT.phan_tich_hoc_sinh(PT.tach_su_kien([mc("L10_C4_B7_TH037", True)] * 4))
    tk = PT.thong_ke_lop({"s1": sai, "s2": sai, "s3": dung}, {"s1": "An", "s2": "Bình", "s3": "Chi"})
    d = tk["don_vi"][0]
    assert d["so_hs_yeu"] == 2 and d["hs_can_chu_y"] == ["An", "Bình"] and d["ma_loi_pho_bien"][0]["so_hs"] == 2
    goi_y = PT.goi_y_giao_vien(tk)
    assert len(goi_y) == 1 and "2/3" in goi_y[0] and "Cộng độ dài hai cạnh" in goi_y[0]


def test_ke_hoach_luyen_tap_tong_dung_va_ty_le():
    ev = []
    for dv, d, s in (("037", 0, 4), ("038", 2, 2), ("039", 4, 0)):
        ev += PT.tach_su_kien([mc(f"L10_C4_B7_TH{dv}", True)] * d + [mc(f"L10_C4_B7_TH{dv}", False)] * s)
    pt = PT.phan_tich_hoc_sinh(ev)
    for n in (1, 5, 10, 20):
        kh = PT.ke_hoach_luyen_tap(pt, n, "L10_C4")
        assert sum(x["so_cau"] for x in kh) == n
    kh = PT.ke_hoach_luyen_tap(pt, 20, "L10_C4")
    theo = {x["nhom"]: sum(y["so_cau"] for y in kh if y["nhom"] == x["nhom"]) for x in kh}
    assert theo == {"yeu": 12, "can_cung_co": 5, "vung": 3}
    assert PT.ke_hoach_luyen_tap(pt, 10, "L11_C1") == []


# ---------- hạn mức + route (không gọi Supabase/AI thật) ----------
import os  # noqa: E402

os.environ.setdefault("SUPABASE_URL", "http://localhost")
os.environ.setdefault("SUPABASE_KEY", "x")
import pytest  # noqa: E402
from app.services import han_muc_service as HM  # noqa: E402


def test_han_muc_khong_doc_duoc_bang_thi_khoa_ai_nhung_van_cho_luyen_tap(monkeypatch):
    monkeypatch.setattr(HM, "lay_luot", lambda u, loai, gv: {"da_dung": 0, "gioi_han": 3, "con_lai": 3, "doc_duoc": False})
    assert HM.duoc_phep("u", "hoi_ai", False)[0] is False
    assert HM.duoc_phep("u", "luyen_tap", False)[0] is True


def test_han_muc_het_luot_thi_chan(monkeypatch):
    monkeypatch.setattr(HM, "lay_luot", lambda u, loai, gv: {"da_dung": 3, "gioi_han": 3, "con_lai": 0, "doc_duoc": True})
    assert HM.duoc_phep("u", "hoi_ai", False)[0] is False and HM.duoc_phep("u", "luyen_tap", True)[0] is False


def test_hoi_them_chi_tru_luot_khi_ai_tra_loi_thanh_cong(monkeypatch):
    from app.routers import phan_tich as R
    from types import SimpleNamespace
    da_tru = []
    monkeypatch.setattr(R, "get_current_user", lambda req: SimpleNamespace(id="u1"))
    monkeypatch.setattr(R.profile_service, "la_giao_vien", lambda uid: False)
    monkeypatch.setattr(R, "_phan_tich_cua_hoc_sinh", lambda uid, ch: PT.phan_tich_hoc_sinh(PT.tach_su_kien([mc("L10_C4_B7_TH037", False)] * 4)))
    monkeypatch.setattr(R.han_muc_service, "duoc_phep", lambda u, l, g: (True, {"gioi_han": 3}))
    monkeypatch.setattr(R.han_muc_service, "tru_luot", lambda u, l, g: da_tru.append(l))
    monkeypatch.setattr(R.han_muc_service, "lay_luot", lambda u, l, g: {"con_lai": 2})
    req = R.HoiThemRequest(pham_vi="hoc_sinh", chuong="L10_C4")
    monkeypatch.setattr(R, "_goi_dien_dat", lambda dt, vb: "Diễn đạt lại")
    assert R.hoi_them_endpoint(None, req)["tra_loi"] == "Diễn đạt lại" and da_tru == ["hoi_ai"]
    da_tru.clear()

    def hong(dt, vb):
        raise R.HTTPException(502, "x")
    monkeypatch.setattr(R, "_goi_dien_dat", hong)
    with pytest.raises(R.HTTPException):
        R.hoi_them_endpoint(None, req)
    assert da_tru == []                                                                # AI lỗi: không mất lượt
    monkeypatch.setattr(R.han_muc_service, "duoc_phep", lambda u, l, g: (False, {"gioi_han": 3}))
    assert R.hoi_them_endpoint(None, req)["success"] is False and da_tru == []          # hết lượt: không gọi AI


def test_hoc_sinh_khong_xem_duoc_thong_ke_lop(monkeypatch):
    from app.routers import phan_tich as R
    from types import SimpleNamespace
    monkeypatch.setattr(R, "get_current_user", lambda req: SimpleNamespace(id="u1"))
    monkeypatch.setattr(R.profile_service, "la_giao_vien", lambda uid: False)
    with pytest.raises(R.HTTPException) as e:
        R.hoi_them_endpoint(None, R.HoiThemRequest(pham_vi="lop"))
    assert e.value.status_code == 403


# ---------------------------------------------------------------- mã lỗi chung .98 (đọc đề chưa kĩ) - 02/12/2026
def _ev(don_vi_mnl, dung, ma_loi=None, lan=0):
    e = PT.tach_su_kien([mc(don_vi_mnl, dung, ma_loi)], lan_lam=lan)[0]
    return e


def test_tra_ma_loi_98_la_ma_chung_khong_thuoc_don_vi():
    t = PT.tra_ma_loi("L10_C4_B8_TH040.98")
    assert t and t["ten"].startswith("Đọc đề chưa kĩ") and "Trách nhiệm" in t["pham_chat"]
    assert PT.tra_ma_loi("L10_C4_B7_NB038.98") == t              # cùng một mã chung cho mọi đơn vị


def test_98_tinh_sai_nhung_khong_keo_don_vi_xuong_yeu_va_khong_vao_loi_hay_gap():
    mnl = "L10_C4_B8_TH040"
    ev = [_ev(mnl, True) for _ in range(3)] + [_ev(mnl, False, mnl + ".98") for _ in range(3)]
    assert all(e["doc_de"] for e in ev[3:]) and not any(e["doc_de"] for e in ev[:3])
    pt = PT.phan_tich_hoc_sinh(ev)
    d = pt["don_vi"][0]
    assert d["nhom"] == "vung" and d["ti_le"] == 1.0 and d["so_su_kien"] == 3 and d["ma_loi_hay_gap"] == []
    assert pt["tong"] == {"so_su_kien": 6, "so_dung": 3}          # vẫn là 3 câu sai khi chấm
    assert pt["doc_de"]["so_cau"] == 3 and pt["doc_de"]["co_thoi_quen_au"] is True
    assert "gạch chân" in pt["doc_de"]["goi_y"]


def test_thoi_quen_au_nguong():
    mnl = "L10_C4_B7_NB038"
    sai_khac = [_ev(mnl, False, mnl + ".01", lan=0) for _ in range(5)]
    # 1 câu .98 giữa 5 câu sai khác: chưa là thói quen
    assert PT.thoi_quen_au(sai_khac + [_ev(mnl, False, mnl + ".98")])["co_thoi_quen_au"] is False
    # 2 câu .98 trong CÙNG một lần làm
    assert PT.thoi_quen_au(sai_khac + [_ev(mnl, False, mnl + ".98") for _ in range(2)])["co_thoi_quen_au"] is True
    # mỗi lần 1 câu nhưng .98 chiếm >= 1/3 số câu sai
    hai = [_ev(mnl, False, mnl + ".98", lan=0), _ev(mnl, False, mnl + ".98", lan=1)] + \
          [_ev(mnl, False, mnl + ".01", lan=0) for _ in range(4)]
    assert PT.thoi_quen_au(hai)["co_thoi_quen_au"] is True
    assert PT.thoi_quen_au([_ev(mnl, True)])["co_thoi_quen_au"] is False


def test_lop_bao_rieng_hoc_sinh_thoi_quen_au():
    mnl = "L10_C4_B8_TH040"
    au = PT.phan_tich_hoc_sinh([_ev(mnl, True) for _ in range(3)] + [_ev(mnl, False, mnl + ".98") for _ in range(2)])
    khong = PT.phan_tich_hoc_sinh([_ev(mnl, True) for _ in range(3)])
    tk = PT.thong_ke_lop({"s1": au, "s2": khong}, {"s1": "An", "s2": "Bình"})
    assert tk["hs_thoi_quen_au"] == ["An"]
    assert any("Thói quen ẩu" in x and "An" in x for x in PT.goi_y_giao_vien(tk))


def test_ma_loi_khong_gap_de_xuat_bo_sau_30_lan():
    ev = [{"don_vi": "L10_C4_B7_038", "dung": False, "ma_loi": "L10_C4_B7_NB038.01"} for _ in range(30)]
    kq = PT.ma_loi_khong_gap(ev)["L10_C4_B7_038"]
    assert kq["mac"] == {"01": 30} and "01" not in kq["bo"] and "02" in kq["bo"]
    assert PT.ma_loi_khong_gap(ev[:29])["L10_C4_B7_038"]["bo"] == []      # chưa đủ 30 lần thì chưa bỏ


def test_ma_ngung_doi_thanh_97_khong_lan_voi_00(monkeypatch):
    bang = {"L10_C4_B7_038": {"ma": {"01": {"ten": "a"}, "02": {"ten": "b", "ngung": True}}}}
    monkeypatch.setattr(PT, "_bang_ma_loi_chuong", lambda c: bang)
    assert PT.chuan_ma_loi("L10_C4_B7_NB038.02") == "L10_C4_B7_NB038.97"
    assert PT.chuan_ma_loi("L10_C4_B7_NB038.01") == "L10_C4_B7_NB038.01"
    assert PT.chuan_ma_loi("L10_C4_B7_NB038.00") == "L10_C4_B7_NB038.00"



# --- Bỏ trống bất thường (17/12/2026, cô Lan duyệt): >= 25% số mục hoặc >= 4 mục liên tiếp ---
def _lan(dung_sai):
    """dung_sai: chuỗi 'D' (đúng), 'S' (sai), 'T' (bỏ trống) theo thứ tự câu."""
    ct = []
    for k in dung_sai:
        if k == "D":
            ct.append(mc("L10_C4_B7_TH037", True))
        elif k == "S":
            ct.append(mc("L10_C4_B7_TH037", False, "L10_C4_B7_TH037.01"))
        else:
            ct.append(mc("L10_C4_B7_TH037", False, "L10_C4_B7_TH037.99"))
    return {"chi_tiet_bai_lam": ct, "created_at": "2026-12-07"}


def test_bo_trong_rai_rac_khong_bi_co():
    bc = []
    ev = PT.su_kien_tu_lich_su([_lan("DDDDDDDDDT" * 3 + "DD")], bc)
    assert bc == [] and len(ev) == 32


def test_bo_trong_chuoi_lien_tiep_bi_co():
    bc = []
    ev = PT.su_kien_tu_lich_su([_lan("D" * 10 + "TTTT" + "D" * 20)], bc)      # 4 mục liên tiếp, 4/34 < 25%
    assert ev == [] and bc[0]["chuoi_max"] == 4 and bc[0]["bat_thuong"]


def test_bo_trong_ty_le_bi_co_va_phan_da_lam():
    bc = []
    ev = PT.su_kien_tu_lich_su([_lan("DTDTDTDTDTDTDDDDDD")], bc)               # 6/18 = 33% nhưng không có chuỗi
    assert ev == [] and bc[0]["so_trong"] == 6 and bc[0]["so_da_lam"] == 12 and bc[0]["so_dung_phan_da_lam"] == 12


def test_lan_bi_co_khong_anh_huong_lan_khac():
    bc = []
    ev = PT.su_kien_tu_lich_su([_lan("D" * 8), _lan("DDDD" + "T" * 12)], bc)
    assert len(ev) == 8 and bc[0]["lan_lam"] == 1
