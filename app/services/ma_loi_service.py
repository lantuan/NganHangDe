"""
Mã lỗi theo ID Python (docs/31_YEU_CAU_MA_LOI.md, 02/12/2026) - CLAUDE THEM 02/12/2026, cô Lan duyệt lại.

Mã lỗi đầy đủ:  <mã năng lực curriculum CÓ mức>.<NN>   vd  L10_C4_B7_TH037.01  (NN đếm riêng từng đơn vị kiến thức)
Mã chung:       <mã năng lực>.00 (sai, chưa xác định)   <mã năng lực>.99 (bỏ trống, không làm)

Chỉ dùng quy tắc thuần (không AI, không chi phí). Khóa lỗi do math_type.loi()/gan_loi() ghi vào LaTeX của chính
phương án nhiễu, answer_parser_service đọc ra (ma_loi / ma_loi_sa) và lưu trong tệp đáp án của đề.
"""
import re

from app.services.answer_parser_service import (
    chuan_hoa_dap_an_tf,
    xac_dinh_ma_loi_sa,
)

_RE_MA_NANG_LUC = re.compile(r"^(L\d+_C\d+_B\d+_(?:NB|TH|VDC|VD)\d+[A-Z]?)(?:_|$)")


def ma_nang_luc_tu_id(generator_id: str | None) -> str | None:
    """L10_C4_B7_TH037_MC_A_01 -> L10_C4_B7_TH037. Không đúng khuôn (vd L10_C4_TF_A_01) -> None."""
    m = _RE_MA_NANG_LUC.match(generator_id or "")
    return m.group(1) if m else None


def ma_day_du(ma_nang_luc: str | None, khoa: str | None) -> str | None:
    """Ghép mã lỗi đầy đủ. Câu không có mã năng lực (vd TF chung chương) dùng chính khóa."""
    if not khoa:
        return None
    if "." in khoa:          # TF: y_sai đã mang mã đầy đủ
        return khoa
    return f"{ma_nang_luc}.{khoa}" if ma_nang_luc else khoa


def truong_loi(cau: dict, loai_cau: str, tra_loi_hs, dung) -> dict:
    """
    Các trường bổ sung cho từng phần tử chi_tiet_bai_lam (không đổi trường cũ).
    cau = bản ghi đáp án đã lưu của đề; tra_loi_hs = câu trả lời thô của học sinh; dung = kết quả chấm
    (MC/SA: bool; TF: dict {y: bool}).
    Trả: generator_id, ma_nang_luc, lua_chon, ma_loi (MC/SA: chuỗi hoặc None nếu đúng; TF: {y: mã} cho từng ý sai),
    ngoai_yccd.
    """
    gid = cau.get("generator_id")
    mnl = cau.get("ma_nang_luc") or ma_nang_luc_tu_id(gid)
    kq = {
        "generator_id": gid,
        "ma_nang_luc": mnl,
        "lua_chon": tra_loi_hs,
        "ma_loi": None,
        "ngoai_yccd": bool(cau.get("ngoai_yccd")),
    }
    if loai_cau == "MC":
        if not dung:
            chu = (tra_loi_hs or "").strip().upper()
            khoa = "99" if not chu else (cau.get("ma_loi") or {}).get(chu) or "00"
            kq["ma_loi"] = ma_day_du(mnl, khoa)
    elif loai_cau == "SA":
        if not dung:
            kq["ma_loi"] = ma_day_du(mnl, xac_dinh_ma_loi_sa_tu_cau(cau, tra_loi_hs))
    elif loai_cau == "TF":
        tra = tra_loi_hs if isinstance(tra_loi_hs, dict) else {}
        khoa_y = cau.get("ma_loi") or {}
        don_vi_y = cau.get("don_vi_y") or {}
        dap_an = cau.get("dap_an_dung") or {}
        ma_y = {}
        for y, dung_y in (dung or {}).items():
            if dung_y:
                continue
            mnl_y = don_vi_y.get(y) or mnl        # mỗi ý có đơn vị + mức riêng (y_dung/y_sai)
            hs = chuan_hoa_dap_an_tf(tra.get(y))
            if hs is None:
                ma_y[y] = ma_day_du(mnl_y, "99")
            elif dap_an.get(y) is False and hs is True:
                ma_y[y] = ma_day_du(mnl_y, khoa_y.get(y) or "00")   # ý sai mà HS tin là đúng -> lỗi gắn ở ý đó
            elif cau.get("ma_loi_hai_chieu") and khoa_y.get(y):
                # CLAUDE THEM 12/12/2026 - cô Lan duyệt lại: đề chẩn đoán gắn mã cho ý ở CẢ hai hướng (ý đúng mà HS chọn
                # Sai cũng là hổng đúng kiến thức của ý đó). Chỉ bật bằng cờ ma_loi_hai_chieu trong tệp đáp án; đề cũ không đổi.
                ma_y[y] = ma_day_du(mnl_y, khoa_y[y])
            else:
                ma_y[y] = ma_day_du(mnl_y, "00")
        kq["ma_loi"] = ma_y
        kq["don_vi_y"] = {y: don_vi_y.get(y) or mnl for y in (dung or {})}
        kq["ket_qua_y"] = {y: bool(v) for y, v in (dung or {}).items()}
    return kq


def xac_dinh_ma_loi_sa_tu_cau(cau: dict, tra_loi_hs) -> str:
    """SA: so cau tra loi voi cac nhieu da biet luu trong dap an (ma_loi_sa: {gia_tri_chuan_hoa: KHOA})."""
    from app.services.answer_parser_service import _chuan_hoa_so_sanh_sa
    ts = _chuan_hoa_so_sanh_sa(tra_loi_hs)
    if not ts:
        return "99"
    return (cau.get("ma_loi_sa") or {}).get(ts, "00")
