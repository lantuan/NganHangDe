"""Lớp -> Năng lực từng chương (19/12/2026): gộp mọi lần làm kể cả tự luyện tập; Excel giữ họ tên đầy đủ."""
import io
import sys
from pathlib import Path

GOC = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(GOC))

from openpyxl import load_workbook  # noqa: E402

from app.services import nang_luc_chuong_service as N  # noqa: E402
from app.services import xuat_excel_service as X  # noqa: E402


def mc(mnl, dung):
    return {"loai_cau": "MC", "ma_nang_luc": mnl, "dung_sai_hoac_diem": dung, "ma_loi": None if dung else mnl + ".01", "ngoai_yccd": False}


def lan(sid, ten, de, dung_list, ngay, bai_giao=None, mnl="L10_C4_B7_TH037"):
    return {"student_id": sid, "ho_ten": ten, "khoi": "10", "lop": "C3B", "diem": 5, "de_thi_id": de, "bai_giao_id": bai_giao,
            "created_at": ngay, "chi_tiet_bai_lam": [mc(mnl, d) for d in dung_list]}


ROWS = [  # mới nhất trước
    lan("s1", "Nguyễn Văn A", "luyen1", [True, True, True, False], "2026-12-18T09:00:00"),
    lan("s1", "Nguyễn Văn A", "cd", [False, False, False, True], "2026-12-10T09:00:00"),
    lan("s2", "Trần Thị B", "cd", [True, True, True, True], "2026-12-10T09:00:00"),
]
NGUON = {"cd": "chan_doan", "luyen1": "luyen_tap"}


def test_gop_ca_luyen_tap():
    kq = N.tinh(ROWS, NGUON)
    assert kq["so_hs"] == 2 and kq["so_hs_luyen_tap"] == 1 and kq["so_lan_luyen_tap"] == 1
    a = next(h for h in kq["hoc_sinh"] if h["student_id"] == "s1")
    assert a["so_lan_chan_doan"] == 1 and a["so_lan_luyen_tap"] == 1 and a["luyen_gan_nhat"] == "2026-12-18"
    assert kq["chuong"] == "L10_C4"
    assert kq["theo_chuong"][0]["so_hs"] == 2
    assert sum(kq["theo_chuong"][0][k] for k in ("yeu", "can_cung_co", "vung")) == 2


def test_loc_chi_luyen_tap_va_chi_chan_doan():
    lt = N.tinh(ROWS, NGUON, nguon="luyen_tap")
    assert [h["ho_ten"] for h in lt["hoc_sinh"] if h["theo_chuong"]] == ["Nguyễn Văn A"]
    cd = N.tinh(ROWS, NGUON, nguon="chan_doan")
    a = next(h for h in cd["hoc_sinh"] if h["student_id"] == "s1")
    assert a["theo_chuong"]["L10_C4"]["so_tong"] == 4          # chỉ đề chẩn đoán, không lẫn luyện tập


def test_khong_co_du_lieu():
    assert N.tinh([], {})["co_du_lieu"] is False


def test_excel_giu_ho_ten_day_du():
    kq = N.tinh(ROWS, NGUON)
    wb = load_workbook(io.BytesIO(X.nang_luc_chuong_xlsx(kq, "10", "C3B")))
    assert wb.sheetnames == ["1 Theo chương", "2 Đơn vị", "3 Từng học sinh"]
    ten = [c.value for c in wb["3 Từng học sinh"]["B"]]
    assert "Nguyễn Văn A" in ten and "Trần Thị B" in ten


def test_du_si_so_va_xep_theo_stt():
    ds = [{"id": "s1", "ho_ten": "Nguyễn Văn A", "khoi": "10", "lop": "C3B"}, {"id": "s2", "ho_ten": "Trần Thị B", "khoi": "10", "lop": "C3B"},
          {"id": "s3", "ho_ten": "Lê Văn C", "khoi": "10", "lop": "C3B"}]
    kq = N.tinh(ROWS, NGUON, danh_sach=ds, stt={"s1": 2, "s2": 1, "s3": 3})
    assert [h["stt"] for h in kq["hoc_sinh"]] == [1, 2, 3]
    assert kq["si_so"] == 3 and kq["so_hs"] == 2           # em s3 chưa làm: có dòng, ô trống
    wb = load_workbook(io.BytesIO(X.nang_luc_chuong_xlsx(kq, "10", "C3B")))
    ws = wb["3 Từng học sinh"]
    stt = [c.value for c in ws["A"]][4:]
    assert stt == [1, 2, 3] and [c.value for c in ws["B"]][4:][2] == "Lê Văn C"

