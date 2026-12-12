"""
Logic THUẦN của thời gian làm bài (cô Lan chốt 13/12/2026, xem claude/quyet_dinh_thoi_gian_lam_bai.md) -
không đụng cơ sở dữ liệu, không import web, để chạy test bằng `python3 tests/test_thoi_gian_logic.py`.

Quy tắc:
  - Hệ số 1: 45 phút. Hệ số 2 hoặc 3: 90 phút. Đề chẩn đoán: 90 phút. Giáo viên được ghi đè khi giao bài.
  - Làm lại lượt chưa nộp (mất mạng, thoát giữa chừng):
        thời gian lượt mới = min(thời gian còn lại của lượt trước + 5 phút, thời gian gốc)
  - Lượt trước đã nộp mà còn lượt: lượt mới có đủ thời gian gốc.
Mốc bắt đầu và hạn nộp của từng lượt do SERVER giữ (bảng luot_lam_bai), không tính ở trình duyệt.
"""
from datetime import datetime, timedelta

PHUT_HE_SO_1 = 45
PHUT_HE_SO_2_3 = 90
PHUT_CHAN_DOAN = 90
PHUT_MAC_DINH = PHUT_HE_SO_1          # đề không có hệ số (tự luyện, đề lẻ) - xem ghi chú trong tài liệu quyết định
GIAY_CONG_THEM = 5 * 60               # 5 phút để học sinh đánh dấu lại các câu đã làm
PHUT_TOI_THIEU, PHUT_TOI_DA = 5, 300  # chặn giá trị giáo viên ghi đè quá vô lý


def thoi_gian_goc_phut(loai_he_so: str | None, la_chan_doan: bool = False, ghi_de_phut=None) -> int:
    """Thời gian gốc (phút) của một đề. Ưu tiên: ghi đè của giáo viên > đề chẩn đoán > hệ số > mặc định."""
    if ghi_de_phut not in (None, ""):
        try:
            p = int(ghi_de_phut)
        except (TypeError, ValueError):
            p = 0
        if PHUT_TOI_THIEU <= p <= PHUT_TOI_DA:
            return p
    if la_chan_doan:
        return PHUT_CHAN_DOAN
    if loai_he_so == "HeSo1":
        return PHUT_HE_SO_1
    if loai_he_so == "HeSo2_HeSo3":
        return PHUT_HE_SO_2_3
    return PHUT_MAC_DINH


def giay_con_lai(han_nop_luot: datetime | None, bay_gio: datetime) -> int:
    """Số giây còn lại của một lượt (không âm). Không có hạn -> 0."""
    if han_nop_luot is None:
        return 0
    return max(0, int((han_nop_luot - bay_gio).total_seconds()))


def thoi_gian_luot_moi(goc_phut: int, con_lai_giay_luot_truoc: int | None = None) -> dict:
    """
    Thời gian cho lượt sắp bắt đầu.
    con_lai_giay_luot_truoc: số giây còn lại của lượt chưa nộp bị gián đoạn; None = không có lượt như vậy.
    Trả {"giay", "cong_them", "bi_chan_boi_goc", "thong_bao"} - thong_bao rỗng khi không có gì cần giải thích.
    """
    goc_giay = int(goc_phut) * 60
    if con_lai_giay_luot_truoc is None:
        return {"giay": goc_giay, "cong_them": False, "bi_chan_boi_goc": False, "thong_bao": ""}
    cong = max(0, int(con_lai_giay_luot_truoc)) + GIAY_CONG_THEM
    giay = min(cong, goc_giay)
    return {
        "giay": giay,
        "cong_them": True,
        "bi_chan_boi_goc": cong > goc_giay,
        "thong_bao": thong_bao_lam_lai(goc_phut, con_lai_giay_luot_truoc, giay),
        "thong_bao_en": thong_bao_lam_lai_en(goc_phut, con_lai_giay_luot_truoc, giay),
    }


def _phut_giay(giay: int) -> str:
    p, s = divmod(int(giay), 60)
    return f"{p} phút {s} giây" if s else f"{p} phút"


def _min_sec_en(giay: int) -> str:
    p, s = divmod(int(giay), 60)
    return f"{p} min {s} s" if s else f"{p} min"


def thong_bao_lam_lai_en(goc_phut: int, con_lai_giay_luot_truoc: int, giay_moi: int) -> str:
    """Ban tieng Anh cua thong_bao_lam_lai (trang English khong duoc lan chu Viet)."""
    goc_giay = int(goc_phut) * 60
    dau = (f"Your previous attempt was not submitted and had {_min_sec_en(max(0, con_lai_giay_luot_truoc))} left. "
           f"The system adds 5 minutes so you can re-mark the questions you already answered.")
    if giay_moi >= goc_giay and max(0, con_lai_giay_luot_truoc) + GIAY_CONG_THEM > goc_giay:
        return f"{dau} The total exceeds the original time limit, so this attempt has only {_min_sec_en(goc_giay)} (the original time of the test)."
    return f"{dau} This attempt has {_min_sec_en(giay_moi)} (not more than the {_min_sec_en(goc_giay)} of the test)."


def thong_bao_lam_lai(goc_phut: int, con_lai_giay_luot_truoc: int, giay_moi: int) -> str:
    """Lời giải thích cho học sinh vì sao lượt này có thời gian như vậy."""
    goc_giay = int(goc_phut) * 60
    dau = (f"Lượt trước của em chưa nộp và còn {_phut_giay(max(0, con_lai_giay_luot_truoc))}. "
           f"Hệ thống cộng thêm 5 phút để em đánh dấu lại các câu đã làm.")
    if giay_moi >= goc_giay and max(0, con_lai_giay_luot_truoc) + GIAY_CONG_THEM > goc_giay:
        return f"{dau} Tổng vượt thời gian gốc nên lượt này chỉ có {_phut_giay(goc_giay)} (bằng thời gian gốc của bài)."
    return f"{dau} Lượt này có {_phut_giay(giay_moi)} (không vượt quá {_phut_giay(goc_giay)} của bài)."


def han_nop_luot(bat_dau: datetime, giay: int) -> datetime:
    """Hạn nộp của một lượt = lúc bắt đầu + số giây được cấp."""
    return bat_dau + timedelta(seconds=int(giay))


def quyet_dinh_luot(luot_cuoi: dict | None, goc_phut: int, bay_gio: datetime) -> dict:
    """
    Khi học sinh mở trang làm bài: tạo lượt mới hay dùng lại lượt đang dở?
    luot_cuoi: lượt MỚI NHẤT của (học sinh, đề): {han_nop (datetime), trang_thai, cong_them} hoặc None.
    Trả {"hanh_dong": "tao" | "tao_lai" | "tiep_tuc", "thoi_gian": {...} | None, "con_lai_giay": int | None}.
      - "tao": lượt đầu, hoặc lượt trước đã nộp  -> đủ thời gian gốc.
      - "tao_lai": lượt trước chưa nộp, lần đầu quay lại -> min(còn lại + 5 phút, gốc), có thông báo.
      - "tiep_tuc": lượt trước đã được cộng 5 phút rồi -> giữ nguyên hạn nộp cũ (chặn tải lại trang nhiều lần để kéo dài giờ).
        Nếu hạn đã qua thì còn lại = 0, trang sẽ tự nộp bài ngay.
    """
    if luot_cuoi is None or luot_cuoi.get("trang_thai") == "da_nop":
        return {"hanh_dong": "tao", "thoi_gian": thoi_gian_luot_moi(goc_phut), "con_lai_giay": None}
    con_lai = giay_con_lai(luot_cuoi.get("han_nop"), bay_gio)
    if luot_cuoi.get("cong_them"):
        return {"hanh_dong": "tiep_tuc", "thoi_gian": None, "con_lai_giay": con_lai}
    return {"hanh_dong": "tao_lai", "thoi_gian": thoi_gian_luot_moi(goc_phut, con_lai), "con_lai_giay": con_lai}
