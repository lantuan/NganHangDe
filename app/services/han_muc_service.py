"""
Khoá số lần/ngày cho "Hỏi thêm AI" và "Luyện tập tiếp" (cô Lan 02/12/2026: "khoá mỗi lần hỏi của GV, số lần ra đề của GV
và học sinh để tránh mất thêm token và tiền"). Bảng public.phan_tich_luot (sql/25_phan_tich_luot.sql).

Quy tắc AN TOÀN: không đọc được bảng (chưa chạy SQL, lỗi mạng) -> KHÔNG cho gọi AI (mất tiền là hỏng nặng hơn không có
nhận xét AI); riêng "luyen_tap" (chỉ tính bằng code, không tốn token) thì vẫn cho chạy nhưng ghi log.
"""
from datetime import datetime, timezone, timedelta

from app.core import config
from app.core.supabase import supabase_admin as supabase

MUI_GIO_VN = timezone(timedelta(hours=7))
LOAI_HOP_LE = ("hoi_ai", "luyen_tap")


def gioi_han_mac_dinh(loai: str, la_giao_vien: bool) -> int:
    return {
        ("hoi_ai", False): config.HOI_AI_HS_MOI_NGAY, ("hoi_ai", True): config.HOI_AI_GV_MOI_NGAY,
        ("luyen_tap", False): config.LUYEN_TAP_HS_MOI_NGAY, ("luyen_tap", True): config.LUYEN_TAP_GV_MOI_NGAY,
    }[(loai, la_giao_vien)]


def _ngay() -> str:
    return datetime.now(MUI_GIO_VN).date().isoformat()


def lay_luot(user_id: str, loai: str, la_giao_vien: bool) -> dict:
    """{da_dung, gioi_han, con_lai, doc_duoc}. doc_duoc=False khi không đọc được bảng."""
    if loai not in LOAI_HOP_LE:
        raise ValueError(loai)
    da_dung, gioi_han, doc_duoc = 0, gioi_han_mac_dinh(loai, la_giao_vien), True
    try:
        kq = (supabase.table("phan_tich_luot").select("so_luot, gioi_han")
              .eq("user_id", user_id).eq("ngay", _ngay()).eq("loai", loai).execute())
        if kq.data:
            da_dung = int(kq.data[0].get("so_luot") or 0)
            if kq.data[0].get("gioi_han") is not None:
                gioi_han = int(kq.data[0]["gioi_han"])
    except Exception as e:
        print("LOI DOC phan_tich_luot (da chay sql/25_phan_tich_luot.sql chua?):", e)
        doc_duoc = False
    return {"da_dung": da_dung, "gioi_han": gioi_han, "con_lai": max(0, gioi_han - da_dung), "doc_duoc": doc_duoc}


def duoc_phep(user_id: str, loai: str, la_giao_vien: bool) -> tuple[bool, dict]:
    """(được phép?, thông tin lượt). hoi_ai: không đọc được bảng -> KHÔNG được phép."""
    t = lay_luot(user_id, loai, la_giao_vien)
    if not t["doc_duoc"]:
        return loai == "luyen_tap", t
    return t["con_lai"] > 0, t


def tru_luot(user_id: str, loai: str, la_giao_vien: bool) -> None:
    """Cộng 1 lượt SAU KHI việc đã thành công (lỗi mạng/AI không làm mất lượt)."""
    t = lay_luot(user_id, loai, la_giao_vien)
    try:
        supabase.table("phan_tich_luot").upsert(
            {"user_id": user_id, "ngay": _ngay(), "loai": loai, "so_luot": t["da_dung"] + 1,
             "updated_at": datetime.now(timezone.utc).isoformat()},
            on_conflict="user_id,ngay,loai").execute()
    except Exception as e:
        print("LOI TRU LUOT phan_tich_luot:", e)
