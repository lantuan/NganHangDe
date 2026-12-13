"""
GIAO BÀI CHUNG CHO CẢ LỚP (12/2026) - phần đọc/ghi cơ sở dữ liệu + giữ file đề.
Logic thuần (hạn nộp, lượt, tổng hợp, CSV) ở bai_giao_logic.py.

Nguyên tắc:
- Đề đã giao được SAO CHÉP sang data/bai_giao/<id>/ (cron cleanup_old_files không dọn thư mục này) rồi trỏ lại
  file_de sang bản sao, để trang làm bài /lam-bai/{de_id} và /api/exam/grade chạy nguyên như cũ.
- Mọi hàm đọc đều nuốt lỗi và trả rỗng/None: bảng bai_giao chưa tạo (chưa chạy SQL) thì web chạy như cũ.
- Không dùng AI.
"""
import shutil
from datetime import datetime, timezone
from pathlib import Path

from app.core.supabase import supabase_admin as supabase
from app.services import bai_giao_logic as logic

GOC = Path(__file__).resolve().parent.parent.parent
THU_MUC_BAI_GIAO = GOC / "data" / "bai_giao"
LOAI_FILE_GIU = ("dapan_json", "de", "loigiai", "tex")


class BaiGiaoError(Exception):
    pass


# ---------------------------------------------------------------- đọc
def lay_cac_bai_theo_de(de_id: str) -> list[dict]:
    """Các bài giao của một đề (một đề có thể giao cho nhiều lớp), mới nhất trước. Lỗi/chưa tạo bảng -> []."""
    try:
        kq = supabase.table("bai_giao").select("*").eq("de_id", de_id).order("tao_luc", desc=True).execute()
        return kq.data or []
    except Exception as e:
        print("LOI LAY BAI GIAO THEO DE:", e)
        return []


def lay_theo_id(bai_id: str) -> dict | None:
    try:
        kq = supabase.table("bai_giao").select("*").eq("id", bai_id).limit(1).execute()
        return (kq.data or [None])[0]
    except Exception as e:
        print("LOI LAY BAI GIAO:", e)
        return None


def lay_cua_giao_vien(gv_id: str) -> list[dict]:
    try:
        kq = supabase.table("bai_giao").select("*").eq("giao_vien_id", gv_id).order("tao_luc", desc=True).execute()
        return kq.data or []
    except Exception as e:
        print("LOI LAY BAI GIAO CUA GV:", e)
        return []


def lay_cho_lop(khoi: str, lop: str) -> list[dict]:
    try:
        kq = (supabase.table("bai_giao").select("*").eq("khoi", str(khoi)).eq("lop", str(lop))
              .order("tao_luc", desc=True).execute())
        return kq.data or []
    except Exception as e:
        print("LOI LAY BAI GIAO CHO LOP:", e)
        return []


def cac_lan_nop(bai_id: str, student_id: str | None = None) -> list[dict]:
    """Các lần nộp của bài (cả lớp, hoặc 1 học sinh)."""
    try:
        q = (supabase.table("exam_history")
             .select("student_id, diem, chi_tiet_bai_lam, created_at, lan_lam").eq("bai_giao_id", bai_id))
        if student_id:
            q = q.eq("student_id", student_id)
        return q.execute().data or []
    except Exception as e:
        print("LOI LAY CAC LAN NOP:", e)
        return []


def hoc_sinh_cua_lop(khoi: str, lop: str) -> list[dict]:
    try:
        kq = (supabase.table("profiles").select("id, ho_ten, khoi, lop")
              .eq("khoi", str(khoi)).eq("lop", str(lop)).execute())
        return [p for p in (kq.data or [])]
    except Exception as e:
        print("LOI LAY HOC SINH CUA LOP:", e)
        return []


def lop_cua_hoc_sinh(user_id: str) -> tuple[str | None, str | None]:
    try:
        kq = supabase.table("profiles").select("khoi, lop").eq("id", user_id).limit(1).execute()
        p = (kq.data or [{}])[0]
        return p.get("khoi"), p.get("lop")
    except Exception as e:
        print("LOI LAY LOP HOC SINH:", e)
        return None, None


def ket_qua_lop(bai: dict) -> dict:
    """Tổng hợp cả lớp + dữ liệu thô để xuất CSV."""
    hs = hoc_sinh_cua_lop(bai["khoi"], bai["lop"])
    lan_ds = cac_lan_nop(bai["id"])
    theo_hs: dict[str, list[dict]] = {}
    for r in lan_ds:
        theo_hs.setdefault(r["student_id"], []).append(r)
    ten_da_co = {h["id"] for h in hs}
    for sid in theo_hs:                      # em đã nộp nhưng hồ sơ không còn ở lớp này (đổi lớp): vẫn hiện
        if sid not in ten_da_co:
            hs.append({"id": sid, "ho_ten": "(đã chuyển lớp)"})
    return {"hoc_sinh": hs, "lan_theo_hs": theo_hs, **logic.tong_hop_lop(hs, theo_hs, bai["cach_tinh_diem"])}


# ---------------------------------------------------------------- khoá bài (13/12/2026)
def dat_khoa(bai_id: str, khoa: bool) -> dict:
    """Khoá / mở khoá một bài giao. Cần cột da_khoa, khoa_luc (file SQL 2026_12_13_khoa_bai_giao.sql)."""
    gia_tri = {"da_khoa": bool(khoa), "khoa_luc": datetime.now(timezone.utc).isoformat() if khoa else None}
    return supabase.table("bai_giao").update(gia_tri).eq("id", bai_id).execute().data[0]


def bai_khoa_cua_hoc_sinh(de_id: str, user_id: str) -> dict | None:
    """Đề này là bài giao ĐÃ KHOÁ cho lớp của học sinh `user_id` -> trả bài đó; ngược lại None.
    Giáo viên giao đề thì không bị chặn (tự xem lại đề). Lỗi đọc -> None (không chặn nhầm)."""
    cac_bai = lay_cac_bai_theo_de(de_id)
    if not cac_bai or any(b["giao_vien_id"] == user_id for b in cac_bai):
        return None
    khoi, lop = lop_cua_hoc_sinh(user_id)
    bai = next((b for b in cac_bai if (b["khoi"], b["lop"]) == (str(khoi), lop)), None)
    return bai if bai and bai.get("da_khoa") else None


# ---------------------------------------------------------------- giao bài
def _giao_vien_duoc_giao(gv_id: str, khoi: str, lop: str) -> bool:
    """Lớp đã gán cho giáo viên KHÁC (bảng lop_giao_vien) thì không giao được. Lớp chưa gán / bảng chưa có: cho qua."""
    try:
        kq = supabase.table("lop_giao_vien").select("user_id").eq("khoi", str(khoi)).eq("lop", str(lop)).limit(1).execute()
        if not kq.data:
            return True
        return kq.data[0]["user_id"] == gv_id
    except Exception:
        return True


def tao_bai_giao(gv_id: str, de_id: str, khoi: str, lop: str, tieu_de: str | None,
                 han_nop: str | None, so_lan_toi_da: int, cach_tinh_diem: str, thoi_gian_phut: int | None = None) -> dict:
    """Giao một đề đã tạo (de_da_sinh của chính giáo viên) cho một lớp. Trả dòng bai_giao; lỗi nghiệp vụ -> BaiGiaoError."""
    from app.core.lop_config import DANH_SACH_LOP
    if str(khoi) not in DANH_SACH_LOP or lop not in DANH_SACH_LOP[str(khoi)] or lop == "Tự do":
        raise BaiGiaoError("Lớp không hợp lệ.")
    if cach_tinh_diem not in ("cao_nhat", "lan_cuoi"):
        raise BaiGiaoError("Cách tính điểm không hợp lệ.")
    if not 1 <= int(so_lan_toi_da) <= 10:
        raise BaiGiaoError("Số lần làm từ 1 đến 10.")
    han = logic.doc_thoi_gian(han_nop) if han_nop else None
    if han_nop and han is None:
        raise BaiGiaoError("Hạn nộp không đọc được.")
    if han and han < datetime.now(timezone.utc):
        raise BaiGiaoError("Hạn nộp đã qua.")
    if not _giao_vien_duoc_giao(gv_id, khoi, lop):
        raise BaiGiaoError("Lớp này đang do giáo viên khác phụ trách.")

    de = supabase.table("de_da_sinh").select("*").eq("id", de_id).limit(1).execute().data
    if not de or de[0].get("user_id") != gv_id:
        raise BaiGiaoError("Không tìm thấy đề này trong danh sách đề của thầy/cô.")
    files = {f["loai_file"]: f["duong_dan"] for f in
             (supabase.table("file_de").select("*").eq("de_id", de_id).execute().data or [])}
    dapan = files.get("dapan_json")
    if not dapan or not Path(dapan).exists():
        raise BaiGiaoError("Đề này không còn tệp đáp án (đề cũ hơn 1 ngày đã bị dọn). Hãy tạo đề mới rồi giao ngay.")

    tieu = (tieu_de or (de[0].get("blueprint") or {}).get("tieu_de") or "Bài giao").strip()[:200]
    dong = {"giao_vien_id": gv_id, "de_id": de_id, "tieu_de": tieu, "khoi": str(khoi), "lop": lop,
            "han_nop": han.isoformat() if han else None, "so_lan_toi_da": int(so_lan_toi_da),
            "cach_tinh_diem": cach_tinh_diem}
    if thoi_gian_phut:   # giáo viên ghi đè thời gian làm bài (không ghi thì theo hệ số / chẩn đoán); cần cột thoi_gian_phut (file SQL 13/12)
        dong["thoi_gian_phut"] = max(5, min(300, int(thoi_gian_phut)))
    bai = supabase.table("bai_giao").insert(dong).execute().data[0]

    # Giữ file đề: sao chép rồi trỏ file_de sang bản sao. Hỏng giữa chừng thì gỡ bài giao, không để lại bài thiếu file.
    thu_muc = THU_MUC_BAI_GIAO / bai["id"]
    try:
        thu_muc.mkdir(parents=True, exist_ok=True)
        for loai in LOAI_FILE_GIU:
            nguon = files.get(loai)
            if nguon and Path(nguon).exists():
                dich = thu_muc / Path(nguon).name
                shutil.copy2(nguon, dich)
                supabase.table("file_de").update({"duong_dan": str(dich)}).eq("de_id", de_id).eq("loai_file", loai).execute()
        supabase.table("bai_giao").update({"thu_muc": str(thu_muc)}).eq("id", bai["id"]).execute()
    except Exception as e:
        print("LOI GIU FILE BAI GIAO:", e)
        for loai, cu in files.items():       # trả file_de về đường dẫn cũ
            try:
                supabase.table("file_de").update({"duong_dan": cu}).eq("de_id", de_id).eq("loai_file", loai).execute()
            except Exception:
                pass
        supabase.table("bai_giao").delete().eq("id", bai["id"]).execute()
        shutil.rmtree(thu_muc, ignore_errors=True)
        raise BaiGiaoError("Không lưu được tệp đề để giao. Xem log máy chủ.")
    return bai


# ---------------------------------------------------------------- chấm
def kiem_tra_truoc_khi_cham(request, de_id: str) -> tuple[dict | None, str | None]:
    """
    Gọi đầu /api/exam/grade. Đề KHÔNG phải bài giao -> (None, None): chấm như cũ.
    Đề là bài giao -> bắt buộc đăng nhập, đúng lớp, còn hạn, còn lượt; danh tính lấy từ phiên đăng nhập
    (không tin user_id client gửi). Trả (ngữ cảnh {bai_giao_id, user_id, lan_lam}, None) hoặc (None, thông báo lỗi).
    """
    cac_bai = lay_cac_bai_theo_de(de_id)
    if not cac_bai:
        return None, None
    from app.core.deps import get_current_user
    user = get_current_user(request)
    if user is None:
        return None, "Phiên đăng nhập đã hết. Em đăng nhập lại rồi nộp lại nhé (bài làm vẫn còn trên trang)."
    if any(b["giao_vien_id"] == user.id for b in cac_bai):   # giáo viên tự thử đề: chấm bình thường, không tính vào bài giao
        return None, None
    khoi, lop = lop_cua_hoc_sinh(user.id)
    bai = next((b for b in cac_bai if (b["khoi"], b["lop"]) == (str(khoi), lop)), None)
    if bai is None:
        return None, "Bài này được giao cho lớp khác."
    da_nop = len(cac_lan_nop(bai["id"], user.id))
    ok, loi = logic.kiem_tra_duoc_nop(bai, da_nop, datetime.now(timezone.utc))
    if not ok:
        return None, loi
    return {"bai_giao_id": bai["id"], "user_id": user.id, "lan_lam": da_nop + 1}, None
