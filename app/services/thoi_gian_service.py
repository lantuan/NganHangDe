"""
Thời gian làm bài - phần đọc/ghi cơ sở dữ liệu (bảng luot_lam_bai). Quy tắc nằm ở thoi_gian_logic.py.
Mọi lỗi ở đây KHÔNG được làm hỏng việc làm bài: hàm trả None/False và trang làm bài chỉ không hiện đồng hồ.
"""
from datetime import datetime, timezone

from app.core.supabase import supabase_admin as supabase
from app.services import bai_giao_service, history_service
from app.services import thoi_gian_logic as tg
from app.services.bai_giao_logic import doc_thoi_gian


def _goc_phut(de: dict, user_id: str) -> int:
    """Thời gian gốc của đề với học sinh này: ghi đè của bài giao > chẩn đoán > hệ số > mặc định."""
    ghi_de = None
    cac_bai = bai_giao_service.lay_cac_bai_theo_de(de["id"])
    if cac_bai:
        khoi, lop = bai_giao_service.lop_cua_hoc_sinh(user_id)
        bai = next((b for b in cac_bai if (b["khoi"], b["lop"]) == (str(khoi), lop)), None) or cac_bai[0]
        ghi_de = bai.get("thoi_gian_phut")
    bp = de.get("blueprint")
    la_chan_doan = isinstance(bp, dict) and bool(bp.get("chan_doan"))
    return tg.thoi_gian_goc_phut(de.get("loai_he_so"), la_chan_doan, ghi_de)


def _luot_cuoi(user_id: str, de_id: str) -> dict | None:
    kq = (supabase.table("luot_lam_bai").select("*").eq("student_id", user_id).eq("de_id", de_id)
          .order("bat_dau", desc=True).limit(1).execute())
    d = (kq.data or [None])[0]
    if d:
        d["han_nop"] = doc_thoi_gian(d.get("han_nop"))
    return d


def _tra_ve(luot: dict, giay_con_lai: int, thong_bao: str = "", thong_bao_en: str = "") -> dict:
    return {"luot_id": luot["id"], "giay_con_lai": giay_con_lai, "goc_phut": luot.get("thoi_gian_goc_phut"),
            "may_chu_luc_ms": int(datetime.now(timezone.utc).timestamp() * 1000), "thong_bao": thong_bao,
            "thong_bao_en": thong_bao_en}


def bat_dau_luot(user_id: str, de_id: str) -> dict | None:
    """Gọi khi học sinh mở trang làm bài. Trả thông tin lượt (giây còn lại tính ở server) hoặc None nếu lỗi."""
    try:
        de = history_service.lay_de_theo_id(de_id)
        if de is None:
            return None
        goc = _goc_phut(de, user_id)
        bay_gio = datetime.now(timezone.utc)
        cu = _luot_cuoi(user_id, de_id)
        qd = tg.quyet_dinh_luot(cu, goc, bay_gio)
        if qd["hanh_dong"] == "tiep_tuc":
            return _tra_ve(cu, qd["con_lai_giay"], "")
        tt = qd["thoi_gian"]
        if qd["hanh_dong"] == "tao_lai":
            supabase.table("luot_lam_bai").update(
                {"trang_thai": "bi_gian_doan", "con_lai_luc_ngat_giay": qd["con_lai_giay"]}).eq("id", cu["id"]).execute()
        bai_id = None
        for b in bai_giao_service.lay_cac_bai_theo_de(de_id):
            khoi, lop = bai_giao_service.lop_cua_hoc_sinh(user_id)
            if (b["khoi"], b["lop"]) == (str(khoi), lop):
                bai_id = b["id"]
                break
        dong = {"student_id": user_id, "de_id": de_id, "bai_giao_id": bai_id, "thoi_gian_goc_phut": goc,
                "bat_dau": bay_gio.isoformat(), "han_nop": tg.han_nop_luot(bay_gio, tt["giay"]).isoformat(),
                "cong_them": tt["cong_them"]}
        moi = supabase.table("luot_lam_bai").insert(dong).execute().data[0]
        return _tra_ve(moi, tt["giay"], tt["thong_bao"], tt.get("thong_bao_en", ""))
    except Exception as e:
        print("LOI BAT DAU LUOT LAM BAI:", e)
        return None


def con_lai(user_id: str, luot_id: str) -> dict | None:
    """Đồng bộ lại đồng hồ với server (trình duyệt gọi mỗi phút)."""
    try:
        kq = supabase.table("luot_lam_bai").select("*").eq("id", luot_id).eq("student_id", user_id).limit(1).execute()
        d = (kq.data or [None])[0]
        if not d:
            return None
        return _tra_ve(d, tg.giay_con_lai(doc_thoi_gian(d.get("han_nop")), datetime.now(timezone.utc)))
    except Exception as e:
        print("LOI DOC LUOT LAM BAI:", e)
        return None


def danh_dau_da_nop(user_id: str, de_id: str) -> bool:
    """Gọi sau khi chấm xong: lượt mới nhất đang làm của (học sinh, đề) -> da_nop."""
    try:
        cu = _luot_cuoi(user_id, de_id)
        if not cu or cu.get("trang_thai") == "da_nop":
            return False
        supabase.table("luot_lam_bai").update(
            {"trang_thai": "da_nop", "nop_luc": datetime.now(timezone.utc).isoformat()}).eq("id", cu["id"]).execute()
        return True
    except Exception as e:
        print("LOI DANH DAU DA NOP:", e)
        return False
