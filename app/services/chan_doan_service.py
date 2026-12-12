"""
ĐỀ CHẨN ĐOÁN CHƯƠNG IV (lớp 10, lớp 11) - nạp vào "Đề đã tạo" của giáo viên để giao cho lớp (Mô hình 2).
CLAUDE THEM 12/12/2026 - cô Lan duyệt lại. Không dùng AI.

Dữ liệu đề + bảng mã lỗi nằm ở data/chan_doan/de_L10_C4.py, de_L11_C4.py; xay_dung.py dựng tệp đáp án (dapan_json) cùng
định dạng tệp đáp án của đề sinh từ ngân hàng, nên trang làm bài (/lam-bai/{id}), chấm (/api/exam/grade), giao bài, phân tích
dùng nguyên không sửa. Nạp nhiều lần không tạo trùng: đề đã có thì chỉ làm mới tệp đáp án.
"""
import importlib.util
import uuid
from pathlib import Path

from app.core.supabase import supabase_admin as supabase
from app.services import history_service

THU_MUC = Path(__file__).resolve().parent.parent.parent / "data" / "chan_doan"
DANH_SACH = [("L10_C4", "de_L10_C4"), ("L11_C4", "de_L11_C4")]


def _xay_dung():
    spec = importlib.util.spec_from_file_location("chan_doan_xay_dung", THU_MUC / "xay_dung.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def _de_da_nap(user_id: str, chuong: str) -> dict | None:
    try:
        kq = supabase.table("de_da_sinh").select("id, blueprint").eq("user_id", user_id).execute().data or []
    except Exception as e:
        print("LOI DOC DE CHAN DOAN:", e)
        return None
    return next((r for r in kq if (r.get("blueprint") or {}).get("chan_doan") == chuong), None)


def trang_thai(user_id: str) -> list[dict]:
    kq = []
    xd = _xay_dung()
    for chuong, ten in DANH_SACH:
        de = xd.nap(ten)
        dong = _de_da_nap(user_id, chuong)
        kq.append({"chuong": chuong, "tieu_de": de.TEN_DE, "khoi": de.KHOI, "so_cau": len(de.MC) + len(de.TF),
                   "de_id": dong["id"] if dong else None})
    return kq


def nap_de(user_id: str) -> list[dict]:
    """Dựng tệp đáp án và nạp (hoặc làm mới) 2 đề chẩn đoán cho giáo viên. Trả [{chuong, de_id, moi}]."""
    import json
    xd = _xay_dung()
    kq = []
    for chuong, ten in DANH_SACH:
        de = xd.nap(ten)
        duong = THU_MUC / f"{de.CHUONG}_dapan.json"
        duong.write_text(json.dumps(xd.dung_dapan(de), ensure_ascii=False, indent=1), encoding="utf-8")
        dong = _de_da_nap(user_id, chuong)
        if dong:
            supabase.table("file_de").update({"duong_dan": str(duong)}).eq("de_id", dong["id"]).eq("loai_file", "dapan_json").execute()
            kq.append({"chuong": chuong, "de_id": dong["id"], "moi": False})
            continue
        de_id = history_service.luu_de_da_sinh(
            user_id=user_id, conversation_id=str(uuid.uuid4()), lop=str(de.KHOI), role="teacher",
            loai_he_so=None, ki_thi=None, pham_vi_chuong=chuong,
            blueprint={"tieu_de": de.TEN_DE, "chan_doan": chuong})
        if not de_id:
            raise RuntimeError("Không lưu được đề chẩn đoán " + chuong + " (xem log máy chủ).")
        history_service.luu_file_de(de_id, "dapan_json", str(duong))
        kq.append({"chuong": chuong, "de_id": de_id, "moi": True})
    return kq
