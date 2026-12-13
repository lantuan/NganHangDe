"""
Logic THUẦN của "giao bài chung cho cả lớp" (12/2026) - không đụng cơ sở dữ liệu, không import web,
để chạy test bằng `python3 tests/test_bai_giao_logic.py`. Phần đọc/ghi nằm ở bai_giao_service.py.
"""
import csv
import io
from collections import Counter
from datetime import datetime, timedelta, timezone

MUI_GIO_VN = timezone(timedelta(hours=7))


def doc_thoi_gian(gia_tri) -> datetime | None:
    """Chuỗi ISO (Supabase: '2026-12-15T14:00:00+00:00' hoặc '...Z') hoặc datetime -> datetime có múi giờ. Lỗi -> None."""
    if not gia_tri:
        return None
    if isinstance(gia_tri, datetime):
        return gia_tri if gia_tri.tzinfo else gia_tri.replace(tzinfo=MUI_GIO_VN)
    try:
        t = datetime.fromisoformat(str(gia_tri).strip().replace("Z", "+00:00"))
    except ValueError:
        return None
    return t if t.tzinfo else t.replace(tzinfo=MUI_GIO_VN)   # giáo viên nhập giờ Việt Nam


def kiem_tra_duoc_nop(bai: dict, so_lan_da_nop: int, bay_gio: datetime) -> tuple[bool, str]:
    """Bài còn mở, chưa quá hạn, còn lượt? Lượt chỉ tính các lần ĐÃ nộp thành công (mất mạng không mất lượt)."""
    if bai.get("da_khoa"):      # giáo viên đã khoá (13/12/2026): không vào làm, không nộp được nữa
        return False, "Bài này đã hết thời gian làm bài."
    mo, han = doc_thoi_gian(bai.get("mo_luc")), doc_thoi_gian(bai.get("han_nop"))
    if mo and bay_gio < mo:
        return False, "Bài này chưa đến giờ mở."
    if han and bay_gio > han:
        return False, "Bài này đã quá hạn nộp."
    toi_da = int(bai.get("so_lan_toi_da") or 1)
    if so_lan_da_nop >= toi_da:
        return False, f"Em đã dùng hết {toi_da} lần làm của bài này."
    return True, ""


def chon_lan_tinh_diem(cac_lan: list[dict], cach: str) -> dict | None:
    """cac_lan: các lần nộp của 1 học sinh (có lan_lam, diem). 'cao_nhat' hoặc 'lan_cuoi'."""
    if not cac_lan:
        return None
    if cach == "lan_cuoi":
        return max(cac_lan, key=lambda x: (x.get("lan_lam") or 0, str(x.get("created_at") or "")))
    return max(cac_lan, key=lambda x: (float(x.get("diem") or 0), -(x.get("lan_lam") or 0)))


def ma_loi_cua_lan(chi_tiet: list[dict] | None) -> list[str]:
    """Các mã lỗi (đầy đủ) trong 1 lần nộp: MC/SA là chuỗi, TF là {ý: mã}."""
    kq = []
    for c in chi_tiet or []:
        m = c.get("ma_loi")
        if isinstance(m, str) and m:
            kq.append(m)
        elif isinstance(m, dict):
            kq.extend(v for v in m.values() if v)
    return kq


def tong_hop_lop(hoc_sinh: list[dict], lan_theo_hs: dict[str, list[dict]], cach: str) -> dict:
    """
    hoc_sinh: [{id, ho_ten, ...}] cả lớp. lan_theo_hs: {student_id: [các lần nộp]}.
    Trả: {"dong": [{id, ho_ten, so_lan, diem, da_nop}], "da_nop": n, "chua_nop": [...], "diem_tb": x, "ma_loi": Counter}
    Mã lỗi thống kê trên lần được tính điểm của mỗi em.
    """
    dong, dem_loi, tong, n = [], Counter(), 0.0, 0
    for hs in sorted(hoc_sinh, key=lambda h: (h.get("ho_ten") or "").split()[-1:] or [""]):
        lan = lan_theo_hs.get(hs["id"]) or []
        chon = chon_lan_tinh_diem(lan, cach)
        if chon is not None:
            dem_loi.update(ma_loi_cua_lan(chon.get("chi_tiet_bai_lam")))
            tong += float(chon.get("diem") or 0)
            n += 1
        dong.append({"id": hs["id"], "ho_ten": hs.get("ho_ten") or "(chưa rõ tên)", "so_lan": len(lan),
                     "diem": None if chon is None else float(chon.get("diem") or 0), "da_nop": chon is not None})
    return {"dong": dong, "da_nop": n, "chua_nop": [d["ho_ten"] for d in dong if not d["da_nop"]],
            "diem_tb": round(tong / n, 2) if n else None, "ma_loi": dem_loi}


def _chuoi_tra_loi(v) -> str:
    if isinstance(v, dict):
        return "; ".join(f"{k}:{'Đ' if x is True or str(x).lower() in ('true', 'd', 'đ', 'dung', 'đúng') else 'S'}"
                         for k, x in sorted(v.items()))
    return "" if v is None else str(v)


def xuat_csv(bai: dict, hoc_sinh: list[dict], lan_theo_hs: dict[str, list[dict]]) -> str:
    """
    CSV (mở bằng Excel; ghi kèm BOM ở nơi gọi): mỗi dòng = 1 học sinh x 1 lần nộp x 1 câu (1 ý với câu đúng/sai).
    Cột: học sinh, lớp, lần, điểm, câu, ý, lựa chọn, đúng/sai, mã năng lực, mã lỗi - đủ để đưa cho AI phân tích.
    """
    ten = {h["id"]: h.get("ho_ten") or "" for h in hoc_sinh}
    out = io.StringIO()
    w = csv.writer(out)
    w.writerow(["Học sinh", "Lớp", "Lần làm", "Điểm lần làm", "Câu", "Ý", "Loại câu", "Học sinh chọn",
                "Kết quả", "Mã năng lực", "Mã lỗi"])
    lop = f"{bai.get('khoi', '')}{bai.get('lop', '')}"
    for sid, lan_ds in lan_theo_hs.items():
        for lan in sorted(lan_ds, key=lambda x: x.get("lan_lam") or 0):
            for c in lan.get("chi_tiet_bai_lam") or []:
                chung = [ten.get(sid, sid), lop, lan.get("lan_lam") or "", lan.get("diem"), c.get("so_thu_tu")]
                if c.get("loai_cau") == "TF" and isinstance(c.get("chi_tiet_tung_y"), dict):
                    ma = c.get("ma_loi") if isinstance(c.get("ma_loi"), dict) else {}
                    dv = c.get("don_vi_y") or {}
                    tra = c.get("dap_an_hoc_sinh") if isinstance(c.get("dap_an_hoc_sinh"), dict) else {}
                    for y, dung in sorted(c["chi_tiet_tung_y"].items()):
                        w.writerow(chung + [y, "TF", _chuoi_tra_loi(tra.get(y)), "Đúng" if dung else "Sai",
                                            dv.get(y) or c.get("ma_nang_luc") or "", "" if dung else ma.get(y, "")])
                else:
                    dung = c.get("dung_sai_hoac_diem")
                    ma = c.get("ma_loi")
                    w.writerow(chung + ["", c.get("loai_cau") or "", _chuoi_tra_loi(c.get("dap_an_hoc_sinh")),
                                        "" if dung is None else ("Đúng" if dung else "Sai"),
                                        c.get("ma_nang_luc") or "", ma if isinstance(ma, str) else ""])
    return out.getvalue()
