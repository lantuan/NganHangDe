"""
Lớp -> Phân tích học sinh (gói 2, 15/12/2026, cô Lan duyệt). QUY TẮC CỐ ĐỊNH, không AI. Dùng lại phan_tich_service nên
nhóm Yếu/Cần củng cố/Vững và kế hoạch ôn KHỚP với nút "Củng cố" ở chat học sinh (gói 3).

  tong_hop(rows)   : rows = các lần làm của MỘT học sinh, MỚI NHẤT TRƯỚC -> bảng năng lực (theo chương, tất cả),
                     ma trận mã lỗi của em (đơn vị x mã lỗi), định hướng ôn.
  chi_tiet_lan(row, dapan) : từng câu của MỘT lần làm: đề bài, phương án em chọn, đáp án đúng, mã lỗi.
"""
from collections import Counter, defaultdict

from app.services import phan_tich_service as P

TOI_DA_COT_LOI = 12
SO_CAU_ON = 10


def _ten_ma(ma):
    if not ma:
        return ""
    if ma.endswith(".99"):
        return "Bỏ trống"
    if ma.endswith(".00"):
        return "Chưa phân loại"
    return (P.tra_ma_loi(ma) or {}).get("ten") or ""


def _bang_don_vi(su_kien: list[dict]) -> list[dict]:
    """Mỗi đơn vị một dòng: đúng/tổng THÔ (mọi lần) + nhóm theo tỉ lệ có trọng số độ cũ (như hệ thống phân nhóm)."""
    pt = P.phan_tich_hoc_sinh(su_kien)
    tho = defaultdict(lambda: [0, 0])
    for e in su_kien:
        tho[e["don_vi"]][1] += 1
        tho[e["don_vi"]][0] += 1 if e["dung"] else 0
    return [{"don_vi": d["don_vi"], "nhom": d["nhom"], "ti_le": d["ti_le"], "so_dung": tho[d["don_vi"]][0],
             "so_tong": tho[d["don_vi"]][1], "muc_thap_nhat_con_sai": d["muc_thap_nhat_con_sai"],
             "loi": [{"ma": m["ma"], "so": m["so_lan"], "ten": m["ten"] or _ten_ma(m["ma"])} for m in d["ma_loi_hay_gap"]]}
            for d in pt["don_vi"]], pt


def tong_hop(rows: list[dict], chuong: str | None = None) -> dict:
    """rows MỚI NHẤT TRƯỚC. chuong (vd 'L10_C4') chọn bảng 'theo chương' + định hướng; mặc định chương của lần làm mới nhất."""
    bo_trong = []
    su_kien = P.su_kien_tu_lich_su(rows, bo_trong)
    if not su_kien:
        return {"co_du_lieu": False, "bo_trong_bat_thuong": bo_trong}
    cac_chuong = sorted({"_".join(e["don_vi"].split("_")[:2]) for e in su_kien})
    if not chuong or chuong not in cac_chuong:
        chuong = "_".join(su_kien[0]["don_vi"].split("_")[:2])
    sk_chuong = [e for e in su_kien if e["don_vi"].startswith(chuong + "_")]

    # Mọi chương: gộp theo chương (không tách đơn vị), lỗi gộp chung
    tat_ca = []
    for c in cac_chuong:
        sk = [e for e in su_kien if e["don_vi"].startswith(c + "_")]
        n_dung = sum(1 for e in sk if e["dung"]); n = len(sk)
        ti = n_dung / n if n else None
        nhom = "chua_du_du_lieu" if n < 3 else ("yeu" if ti < 0.5 else ("can_cung_co" if ti < 0.75 else "vung"))
        dm = Counter(e["ma_loi"] for e in sk if e["ma_loi"])
        tat_ca.append({"chuong": c, "so_dung": n_dung, "so_tong": n, "ti_le": ti, "nhom": nhom,
                       "loi": [{"ma": m, "so": k, "ten": _ten_ma(m)} for m, k in sorted(dm.items(), key=lambda kv: (-kv[1], kv[0]))[:5]]})
    theo_chuong, pt_chuong = _bang_don_vi(sk_chuong)

    # Ma trận đơn vị x mã lỗi (mọi lần làm của chương đang chọn)
    dem = defaultdict(Counter)
    tong_ma = Counter()
    for e in sk_chuong:
        if e["ma_loi"]:
            dem[e["don_vi"]][e["ma_loi"]] += 1
            tong_ma[e["ma_loi"]] += 1
    cot = [m for m, _ in sorted(tong_ma.items(), key=lambda kv: (-kv[1], kv[0]))[:TOI_DA_COT_LOI]]
    ma_tran = {"cot": cot, "ten": {m: _ten_ma(m) for m in cot},
               "hang": [{"don_vi": d["don_vi"], "nhom": d["nhom"], "o": [dem[d["don_vi"]].get(m, 0) for m in cot]}
                        for d in theo_chuong if dem.get(d["don_vi"])]}

    ke_hoach = P.ke_hoach_luyen_tap(pt_chuong, so_cau=SO_CAU_ON, chuong=chuong)
    dinh_huong = [{"don_vi": k["don_vi"], "nhom": k["nhom"], "muc": k["muc"], "so_cau": k["so_cau"],
                   "loi_nham": [{"ma": m, "ten": _ten_ma(m)} for m in k["ma_loi_uu_tien"]]} for k in ke_hoach]
    return {"co_du_lieu": True, "bo_trong_bat_thuong": bo_trong, "chuong": chuong, "cac_chuong": cac_chuong, "so_lan": len(rows),
            "tat_ca": tat_ca, "theo_chuong": theo_chuong, "ma_tran_loi": ma_tran, "dinh_huong": dinh_huong,
            "so_cau_on": SO_CAU_ON}


def chi_tiet_lan(row: dict, dapan: list[dict] | None) -> dict:
    """Từng câu của một lần làm. dapan = nội dung đề (dapan_json) hoặc None nếu đề đã bị dọn: khi đó vẫn có phương án em
    chọn, đáp án đúng và mã lỗi (lưu sẵn trong chi_tiet_bai_lam)."""
    from app.services.answer_parser_service import de_bai_cho_web
    goc = {c.get("so_thu_tu"): c for c in (dapan or [])}
    cau = []
    for c in row.get("chi_tiet_bai_lam") or []:
        stt = c.get("so_thu_tu")
        d = goc.get(stt) or {}
        loai = c.get("loai_cau")
        muc = {"so_thu_tu": stt, "loai": loai, "don_vi": c.get("ma_nang_luc"), "co_noi_dung": bool(d),
               "de_bai": de_bai_cho_web(d.get("de_bai")) if d else "", "co_hinh": bool(d.get("co_hinh_ve")) if d else False}
        if loai in ("MC", "SA"):
            ma = c.get("ma_loi") if isinstance(c.get("ma_loi"), str) else None
            muc.update(dung=c.get("dung_sai_hoac_diem") if isinstance(c.get("dung_sai_hoac_diem"), bool) else None,
                       tra_loi=c.get("dap_an_hoc_sinh"), dap_an=c.get("dap_an_dung"),
                       phuong_an=(d.get("phuong_an") or {}) if loai == "MC" else {},
                       ma_loi=ma, ten_loi=_ten_ma(ma) if ma else "")
        elif loai == "TF":
            ml = c.get("ma_loi") if isinstance(c.get("ma_loi"), dict) else {}
            tung_y = c.get("chi_tiet_tung_y") or {}
            tl = c.get("dap_an_hoc_sinh") if isinstance(c.get("dap_an_hoc_sinh"), dict) else {}
            dd = c.get("dap_an_dung") if isinstance(c.get("dap_an_dung"), dict) else {}
            pb = d.get("phat_bieu") or {}
            muc["y"] = [{"y": y, "dung": bool(v), "tra_loi": tl.get(y), "dap_an": dd.get(y), "phat_bieu": pb.get(y, ""),
                         "don_vi": (c.get("don_vi_y") or {}).get(y) or c.get("ma_nang_luc"),
                         "ma_loi": ml.get(y), "ten_loi": _ten_ma(ml.get(y)) if ml.get(y) else ""} for y, v in tung_y.items()]
            muc["dung"] = all(bool(v) for v in tung_y.values()) if tung_y else None
        else:
            muc.update(dung=None)
        cau.append(muc)
    cau.sort(key=lambda m: m["so_thu_tu"] if isinstance(m["so_thu_tu"], int) else 10**6)
    return {"diem": row.get("diem"), "ngay": (row.get("created_at") or "")[:16].replace("T", " "), "cau": cau,
            "con_noi_dung_de": bool(dapan)}
