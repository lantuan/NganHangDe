"""
Bảng đánh giá lần làm bài của một lớp - CLAUDE THEM 14/12/2026, cô Lan duyệt lại.

Toàn bộ là QUY TẮC CỐ ĐỊNH (không AI): đọc exam_history đã chấm, trả 4 bảng:
  1. theo_hoc_sinh : mỗi học sinh một dòng (điểm, số ý đúng, đơn vị yếu, lỗi hay gặp, nên ôn).
  2. theo_cau      : mỗi câu (TF: mỗi ý) một dòng (tỉ lệ đúng, đáp án sai nhiều nhất, lỗi phổ biến).
  3. theo_don_vi   : mỗi đơn vị kiến thức một dòng (tỉ lệ đúng, số bạn yếu, tên các bạn, lỗi gốc).
  4. ma_tran       : học sinh x đơn vị, mỗi ô "đúng/tổng" kèm nhóm màu.
Dùng lại phan_tich_service (tách sự kiện, ngưỡng Yếu < 50%, Cần củng cố < 75%) nên số liệu khớp trang Phân tích lớp.
Lần chọn: "1" = lần làm đầu tiên của mỗi học sinh (đề đang xét), "moi" = lần làm gần nhất.
"""
from collections import Counter, defaultdict

from app.services import phan_tich_service as P

NGUONG_YEU, NGUONG_VUNG = P.NGUONG_YEU, P.NGUONG_VUNG
TOI_DA_COT_LOI = 12      # ma trận mã lỗi chỉ lấy 12 mã lỗi gặp nhiều nhất để bảng không quá rộng


def _nhom(dung: int, tong: int) -> str:
    if tong <= 0:
        return "trong"
    t = dung / tong
    return "yeu" if t < NGUONG_YEU else ("can_cung_co" if t < NGUONG_VUNG else "vung")


def _ten_ma(ma: str | None) -> str:
    if not ma:
        return ""
    if ma.endswith(".99"):
        return "Bỏ trống"
    if ma.endswith(".00"):
        return "Chưa phân loại"
    return ((P.tra_ma_loi(ma) or {}).get("ten")) or ""


def _chon_de(rows: list[dict], de_id: str | None) -> str | None:
    if de_id:
        return de_id
    dem = defaultdict(set)
    for r in rows:
        if r.get("de_thi_id"):
            dem[r["de_thi_id"]].add(r["student_id"])
    return max(dem, key=lambda k: len(dem[k])) if dem else None


def _mot_lan_moi_hoc_sinh(rows: list[dict], de_id: str, lan: str) -> list[dict]:
    theo = defaultdict(list)
    for r in rows:
        if r.get("de_thi_id") == de_id:
            theo[r["student_id"]].append(r)
    kq = []
    for ds in theo.values():
        ds.sort(key=lambda r: r.get("created_at") or "")
        kq.append(ds[0] if lan != "moi" else ds[-1])
    return kq


def _muc_cau(c: dict) -> list[dict]:
    """Một câu của chi_tiet_bai_lam -> các 'mục' đánh giá: MC/SA 1 mục, TF 4 mục (mỗi ý)."""
    loai = c.get("loai_cau")
    stt = c.get("so_thu_tu")
    if loai in ("MC", "SA"):
        if not isinstance(c.get("dung_sai_hoac_diem"), bool):
            return []
        ma = c.get("ma_loi") if isinstance(c.get("ma_loi"), str) else None
        dap = c.get("dap_an_hoc_sinh")
        return [{"nhan": str(stt), "stt": stt, "y": "", "loai": loai, "mnl": c.get("ma_nang_luc"),
                 "dung": c["dung_sai_hoac_diem"], "ma_loi": ma,
                 "tra_loi": (str(dap).strip().upper() if dap not in (None, "") else "(bỏ trống)"),
                 "dap_an": str(c.get("dap_an_dung") or "")}]
    if loai == "TF":
        tung_y = c.get("chi_tiet_tung_y") or {}
        dv_y = c.get("don_vi_y") or {}
        ml_y = c.get("ma_loi") if isinstance(c.get("ma_loi"), dict) else {}
        tl = c.get("dap_an_hoc_sinh") if isinstance(c.get("dap_an_hoc_sinh"), dict) else {}
        dd = c.get("dap_an_dung") if isinstance(c.get("dap_an_dung"), dict) else {}

        def ds(v):
            return "(bỏ trống)" if v is None else ("Đ" if v else "S")
        return [{"nhan": f"{stt}{y}", "stt": stt, "y": y, "loai": "TF", "mnl": dv_y.get(y) or c.get("ma_nang_luc"),
                 "dung": bool(d), "ma_loi": ml_y.get(y), "tra_loi": ds(tl.get(y)),
                 "dap_an": "Đ" if dd.get(y) else "S"} for y, d in tung_y.items()]
    return []


def _ma_loi_chuan(ma: str | None, dung: bool) -> str | None:
    return None if dung else P.chuan_ma_loi(ma)


def _bo_trong(muc: list[dict]) -> dict:
    """Quy tắc bỏ trống bất thường (≥25% mục hoặc ≥4 mục liên tiếp) - dùng đúng hàm của phan_tich_service để hai trang khớp nhau."""
    return P.danh_gia_bo_trong([{"dung": bool(m["dung"]), "ma_loi": _ma_loi_chuan(m["ma_loi"], m["dung"])} for m in muc])


def tinh(rows: list[dict], de_id: str | None = None, lan: str = "1", chuong: str | None = None) -> dict:
    de_id = _chon_de(rows, de_id)
    if not de_id:
        return {"co_du_lieu": False}
    lan_lam = _mot_lan_moi_hoc_sinh(rows, de_id, lan)
    if not lan_lam:
        return {"co_du_lieu": False}

    def trong_chuong(mnl):
        return (not chuong) or bool(mnl and mnl.startswith(chuong + "_"))

    hs_ten = {r["student_id"]: r["ho_ten"] for r in lan_lam}
    theo_cau = defaultdict(lambda: {"dung": 0, "tong": 0, "sai": Counter(), "ma": Counter(), "mnl": None, "loai": "",
                                    "dap_an": "", "stt": 0, "y": ""})
    theo_dv = defaultdict(lambda: {"dung": 0, "tong": 0, "hs_yeu": [], "ma": Counter(), "hs": {}})
    ma_tran, hang_hs = {}, []
    so_lan_lam = Counter(r["student_id"] for r in rows if r.get("de_thi_id") == de_id)
    loi_lop = defaultdict(lambda: {"so": 0, "hs": set(), "dv": Counter()})      # mã lỗi -> thống kê cả lớp
    pa_hs = {}                                                                    # student_id -> {nhãn câu/ý: [lựa chọn, đúng?]}
    ten_bt = []                                                                   # tên các em bị loại vì bỏ trống bất thường
    so_bt = 0                                                                     # số lần làm bị gắn cờ bỏ trống bất thường
    ma_hs_tat_ca = {}                                                             # student_id -> Counter mã lỗi

    for r in sorted(lan_lam, key=lambda r: ((r["ho_ten"] or "").split() or [""])[-1:] + [r["ho_ten"] or ""]):
        muc = [m for c in (r.get("chi_tiet_bai_lam") or []) for m in _muc_cau(c) if trong_chuong(m["mnl"])]
        dv_hs = defaultdict(lambda: [0, 0])          # đơn vị -> [đúng, tổng]
        ma_hs = Counter()
        pa_hs[r["student_id"]] = {m["nhan"]: [m["tra_loi"], bool(m["dung"])] for m in muc}
        bt = _bo_trong(muc)
        if bt["bat_thuong"]:
            so_bt += 1
            ten_bt.append(r["ho_ten"])
        for m in ([] if bt["bat_thuong"] else muc):   # lần làm bỏ trống bất thường: không vào tỉ lệ đơn vị, mã lỗi, năng lực
            q = theo_cau[m["nhan"]]
            q.update(mnl=m["mnl"], loai=m["loai"], dap_an=m["dap_an"], stt=m["stt"], y=m["y"])
            q["tong"] += 1
            q["dung"] += 1 if m["dung"] else 0
            ma = _ma_loi_chuan(m["ma_loi"], m["dung"])
            if not m["dung"]:
                q["sai"][m["tra_loi"]] += 1
                if ma:
                    q["ma"][ma] += 1
                    ma_hs[ma] += 1
                    ll = loi_lop[ma]
                    ll["so"] += 1
                    ll["hs"].add(r["student_id"])
                    tt = P.tach_ma_nang_luc(m["mnl"])
                    if tt:
                        ll["dv"][tt[0]] += 1
            t = P.tach_ma_nang_luc(m["mnl"])
            if t:
                dv = t[0]
                dv_hs[dv][1] += 1
                dv_hs[dv][0] += 1 if m["dung"] else 0
                d = theo_dv[dv]
                d["tong"] += 1
                d["dung"] += 1 if m["dung"] else 0
                if not m["dung"] and ma:
                    d["ma"][ma] += 1
        ma_hs_tat_ca[r["student_id"]] = ma_hs
        dung_tong = sum(1 for m in muc if m["dung"])
        yeu = [dv for dv, (d, n) in dv_hs.items() if _nhom(d, n) == "yeu"]
        for dv, (d, n) in dv_hs.items():
            theo_dv[dv]["hs"][r["student_id"]] = (d, n)
            if dv in yeu:
                theo_dv[dv]["hs_yeu"].append(r["ho_ten"])
        ma_tran[r["student_id"]] = {dv: [d, n, _nhom(d, n)] for dv, (d, n) in dv_hs.items()}
        yeu_sx = sorted(yeu, key=lambda dv: dv_hs[dv][0] / dv_hs[dv][1])
        top_loi = [{"ma": ma, "so": so, "ten": _ten_ma(ma)} for ma, so in ma_hs.most_common(3)]
        hang_hs.append({
            "student_id": r["student_id"], "ho_ten": r["ho_ten"], "diem": r.get("diem"),
            "so_dung": dung_tong, "so_muc": len(muc),
            "bo_trong": {"so_trong": bt["so_trong"], "chuoi_max": bt["chuoi_max"], "bat_thuong": bt["bat_thuong"]},
            "ti_le": round(dung_tong / len(muc), 3) if muc else None,
            "don_vi_yeu": yeu_sx, "loi_hay_gap": top_loi,
            "nen_on": yeu_sx[:3] or [dv for dv, (d, n) in sorted(dv_hs.items(), key=lambda kv: kv[1][0] / max(kv[1][1], 1))
                                     if _nhom(d, n) == "can_cung_co"][:3],
            "ngay": (r.get("created_at") or "")[:10],
            "so_lan": so_lan_lam.get(r["student_id"], 1),
        })

    cau = []
    for nhan, q in sorted(theo_cau.items(), key=lambda kv: (kv[1]["stt"], kv[1]["y"])):
        sai_nhieu = q["sai"].most_common(1)
        cau.append({
            "nhan": nhan, "loai": q["loai"], "don_vi": (P.tach_ma_nang_luc(q["mnl"]) or (q["mnl"], ""))[0],
            "muc": (P.tach_ma_nang_luc(q["mnl"]) or ("", ""))[1], "dap_an": q["dap_an"],
            "so_dung": q["dung"], "so_hs": q["tong"], "ti_le": round(q["dung"] / q["tong"], 3) if q["tong"] else None,
            "nhom": _nhom(q["dung"], q["tong"]),
            "sai_nhieu_nhat": (f"{sai_nhieu[0][0]} ({sai_nhieu[0][1]} bạn)" if sai_nhieu else ""),
            "loi_pho_bien": [{"ma": ma, "so": so, "ten": _ten_ma(ma)} for ma, so in q["ma"].most_common(2)],
        })

    don_vi = []
    for dv, d in theo_dv.items():
        don_vi.append({
            "don_vi": dv, "so_dung": d["dung"], "so_muc": d["tong"], "ti_le": round(d["dung"] / d["tong"], 3),
            "nhom": _nhom(d["dung"], d["tong"]), "so_hs": len(d["hs"]), "so_hs_yeu": len(d["hs_yeu"]),
            "hs_yeu": sorted(d["hs_yeu"]),
            "loi_goc": [{"ma": ma, "so": so, "ten": _ten_ma(ma)} for ma, so in d["ma"].most_common(3)],
        })
    don_vi.sort(key=lambda x: (x["ti_le"], x["don_vi"]))

    cot = [x["don_vi"] for x in sorted(don_vi, key=lambda x: x["don_vi"])]

    # --- Mã lỗi: bảng lỗi chung của lớp + 2 ma trận (học sinh x mã lỗi, đơn vị x mã lỗi) ---
    ma_xep = sorted(loi_lop, key=lambda m: (-loi_lop[m]["so"], m))
    cot_loi = ma_xep[:TOI_DA_COT_LOI]
    loi_chung = []
    for ma in ma_xep:
        ll = loi_lop[ma]
        info = (P.tra_ma_loi(ma) or {})
        dv_chinh = ll["dv"].most_common(1)
        loi_chung.append({"ma": ma, "ten": _ten_ma(ma), "cach_sua": info.get("cach_sua") or "", "so": ll["so"],
                          "so_hs": len(ll["hs"]), "ti_le_hs": round(len(ll["hs"]) / max(len(hang_hs) - so_bt, 1), 3),
                          "don_vi": dv_chinh[0][0] if dv_chinh else ""})
    ma_tran_loi = {"cot": cot_loi, "hang": [
        {"student_id": h["student_id"], "ho_ten": h["ho_ten"],
         "o": [ma_hs_tat_ca[h["student_id"]].get(ma, 0) for ma in cot_loi]} for h in hang_hs]}
    dv_loi = {"cot": cot_loi, "hang": [
        {"don_vi": x["don_vi"], "nhom": x["nhom"],
         "o": [loi_lop[ma]["dv"].get(x["don_vi"], 0) for ma in cot_loi]} for x in don_vi]}

    # --- Định hướng ra đề: đơn vị yếu / cần củng cố, mã lỗi cần nhắm, trọng số để chia số câu ---
    dinh_huong = []
    for x in don_vi:
        if x["nhom"] not in ("yeu", "can_cung_co"):
            continue
        yeu = x["nhom"] == "yeu"
        dinh_huong.append({
            "don_vi": x["don_vi"], "nhom": x["nhom"], "ti_le": x["ti_le"],
            "so_hs_yeu": x["so_hs_yeu"], "so_hs": x["so_hs"],
            "muc_goi_y": "NB" if yeu else "TH",
            "loi_nham": x["loi_goc"],
            "trong_so": round((3 if yeu else 2) * (0.5 + x["so_hs_yeu"] / max(x["so_hs"], 1)), 3),
        })
    diem = [h["diem"] for h in hang_hs if isinstance(h["diem"], (int, float))]
    return {
        "co_du_lieu": True, "de_id": de_id, "lan": "moi" if lan == "moi" else "1", "chuong": chuong,
        "so_hs": len(hang_hs), "so_bo_trong_bat_thuong": so_bt, "ten_bo_trong_bat_thuong": ten_bt, "diem_tb": round(sum(diem) / len(diem), 2) if diem else None,
        "theo_hoc_sinh": hang_hs, "theo_cau": cau, "theo_don_vi": don_vi,
        "phuong_an": {"cot": [{"nhan": c["nhan"], "dap_an": c["dap_an"]} for c in cau],
                      "hang": [{"student_id": h["student_id"], "ho_ten": h["ho_ten"], "o": [pa_hs.get(h["student_id"], {}).get(c["nhan"]) for c in cau]}
                               for h in hang_hs]},
        "loi_chung": loi_chung, "ma_tran_loi": ma_tran_loi, "dv_loi": dv_loi, "dinh_huong": dinh_huong,
        "ma_tran": {"cot": cot, "hang": [{"ho_ten": h["ho_ten"], "o": [ma_tran[h["student_id"]].get(dv) for dv in cot]}
                                         for h in hang_hs]},
    }
