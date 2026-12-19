"""
Lớp -> Năng lực từng chương (19/12/2026, cô Lan duyệt). QUY TẮC CỐ ĐỊNH, không AI.

Khác "Phân tích lớp" (chỉ một đề chẩn đoán / một bài giao): trang này gộp MỌI lần làm của cả lớp, kể cả em tự bấm
"Luyện tập tiếp" (không có bài giao), rồi xếp nhóm Yếu / Cần củng cố / Vững cho TỪNG CHƯƠNG và từng đơn vị kiến thức.
Dùng lại phan_tich_hs_service.tong_hop (cùng ngưỡng với trang Phân tích học sinh và nút "Củng cố" của học sinh)
nên số liệu khớp hai nơi. Không đổi dữ liệu, không gọi AI.

  phan_loai_nguon(de_ids)           : {de_id: 'chan_doan' | 'luyen_tap' | 'khac'}
  tinh(rows, nguon_de, chuong, nguon): rows = history_service.lay_thong_ke_nang_luc(khoi, lop) (mới nhất trước)
"""
import json
from collections import defaultdict

from app.services import phan_tich_hs_service

NHOM = ("yeu", "can_cung_co", "vung")
NGUON_HOP_LE = ("tat_ca", "luyen_tap", "chan_doan")


def phan_loai_nguon(de_ids) -> dict:
    """Đề chẩn đoán (blueprint.chan_doan) / đề luyện tập (loai_he_so = LuyenTap) / còn lại. Lỗi đọc -> {} (coi là 'khac')."""
    from app.services import history_service      # nạp muộn: hàm tính (tinh) không cần kết nối Supabase
    kq = {}
    de_ids = [d for d in set(de_ids) if d]
    for i in range(0, len(de_ids), 100):
        try:
            ds = (history_service.supabase.table("de_da_sinh").select("id, loai_he_so, blueprint")
                  .in_("id", de_ids[i:i + 100]).execute()).data or []
        except Exception as e:
            print("LOI LAY NGUON DE:", e)
            continue
        for d in ds:
            bp = d.get("blueprint")
            if isinstance(bp, str):
                try:
                    bp = json.loads(bp)
                except Exception:
                    bp = None
            if isinstance(bp, dict) and bp.get("chan_doan"):
                kq[d["id"]] = "chan_doan"
            elif d.get("loai_he_so") == "LuyenTap" or (isinstance(bp, dict) and bp.get("luyen_tap_tiep")):
                kq[d["id"]] = "luyen_tap"
            else:
                kq[d["id"]] = "khac"
    return kq


def _ngay(s):
    return (s or "")[:10]


def _tb(ds):
    ds = [x for x in ds if x is not None]
    return round(sum(ds) / len(ds), 3) if ds else None


def tinh(rows: list[dict], nguon_de: dict, chuong: str | None = None, nguon: str = "tat_ca",
         danh_sach: list[dict] | None = None, stt: dict | None = None) -> dict:
    """danh_sach: học sinh của lớp (profiles: id, ho_ten, khoi, lop) - em chưa làm bài vẫn có dòng (để STT không lệch).
    stt: {student_id: số thứ tự theo danh sách lớp}. Xếp theo STT; em chưa có STT xếp cuối theo tên."""
    stt = stt or {}
    nguon = nguon if nguon in NGUON_HOP_LE else "tat_ca"
    theo_hs = defaultdict(list)
    for r in rows:                                     # rows mới nhất trước -> giữ thứ tự
        r = {**r, "nguon": nguon_de.get(r.get("de_thi_id"), "khac")}
        theo_hs[r["student_id"]].append(r)

    # chọn chương mặc định = chương có nhiều học sinh có dữ liệu nhất
    def lam(rs):
        return [r for r in rs if nguon == "tat_ca" or r["nguon"] == nguon]
    if not chuong:
        dem = defaultdict(int)
        for rs in theo_hs.values():
            t = phan_tich_hs_service.tong_hop(lam(rs), None)
            for c in (t.get("tat_ca") or []):
                dem[c["chuong"]] += 1
        chuong = max(dem, key=lambda c: (dem[c], c)) if dem else None

    hoc_sinh, cac_chuong = [], set()
    gom_chuong = defaultdict(lambda: {"ti_le": [], "nhom": defaultdict(int), "co": 0})
    gom_dv = defaultdict(lambda: {"ti_le": [], "nhom": defaultdict(int), "co": 0, "ma": defaultdict(set)})
    for sid, rs in theo_hs.items():
        rs_loc = lam(rs)
        t = phan_tich_hs_service.tong_hop(rs_loc, chuong) if rs_loc else {"co_du_lieu": False}
        luyen = [r for r in rs if r["nguon"] == "luyen_tap"]
        mot = {"student_id": sid, "ho_ten": rs[0]["ho_ten"], "khoi": rs[0].get("khoi"), "lop": rs[0].get("lop"),
               "so_lan_chan_doan": sum(1 for r in rs if r["nguon"] == "chan_doan"),
               "so_lan_luyen_tap": len(luyen), "so_lan_khac": sum(1 for r in rs if r["nguon"] == "khac"),
               "luyen_gan_nhat": _ngay(luyen[0].get("created_at")) if luyen else "",
               "theo_chuong": {}}
        if t.get("co_du_lieu"):
            for c in t["tat_ca"]:
                mot["theo_chuong"][c["chuong"]] = {"nhom": c["nhom"], "ti_le": c["ti_le"], "so_dung": c["so_dung"], "so_tong": c["so_tong"]}
                cac_chuong.add(c["chuong"])
                if c["nhom"] != "chua_du_du_lieu":
                    g = gom_chuong[c["chuong"]]
                    g["co"] += 1; g["ti_le"].append(c["ti_le"]); g["nhom"][c["nhom"]] += 1
            if t.get("chuong") == chuong:
                for d in t["theo_chuong"]:
                    if d["nhom"] == "chua_du_du_lieu":
                        continue
                    g = gom_dv[d["don_vi"]]
                    g["co"] += 1; g["ti_le"].append(d["ti_le"]); g["nhom"][d["nhom"]] += 1
                    for m in d["loi"]:
                        g["ma"][(m["ma"], m["ten"])].add(sid)
        hoc_sinh.append(mot)
    co_mat = {h["student_id"] for h in hoc_sinh}
    for p in danh_sach or []:                      # em chưa làm bài nào: vẫn liệt kê, các ô để trống
        if p["id"] not in co_mat:
            hoc_sinh.append({"student_id": p["id"], "ho_ten": p.get("ho_ten") or "", "khoi": p.get("khoi"), "lop": p.get("lop"),
                             "so_lan_chan_doan": 0, "so_lan_luyen_tap": 0, "so_lan_khac": 0, "luyen_gan_nhat": "", "theo_chuong": {}})
    for h in hoc_sinh:
        h["stt"] = stt.get(h["student_id"])
    hoc_sinh.sort(key=lambda h: (h["stt"] is None, h["stt"] or 0, h["ho_ten"]))

    bang_chuong = [{"chuong": c, "so_hs": gom_chuong[c]["co"], "ti_le_tb": _tb(gom_chuong[c]["ti_le"]),
                    **{n: gom_chuong[c]["nhom"].get(n, 0) for n in NHOM}} for c in sorted(cac_chuong)]
    bang_dv = []
    for dv, g in gom_dv.items():
        ma = sorted(g["ma"].items(), key=lambda kv: (-len(kv[1]), kv[0][0]))[:3]
        bang_dv.append({"don_vi": dv, "so_hs": g["co"], "ti_le_tb": _tb(g["ti_le"]),
                        **{n: g["nhom"].get(n, 0) for n in NHOM},
                        "loi": [{"ma": m, "ten": ten, "so_hs": len(s)} for (m, ten), s in ma]})
    bang_dv.sort(key=lambda x: (-x["yeu"], x["ti_le_tb"] if x["ti_le_tb"] is not None else 2, x["don_vi"]))
    return {"co_du_lieu": bool(hoc_sinh), "nguon": nguon, "chuong": chuong, "cac_chuong": sorted(cac_chuong),
            "so_hs": sum(1 for h in hoc_sinh if h["theo_chuong"] or h["so_lan_chan_doan"] or h["so_lan_luyen_tap"] or h["so_lan_khac"]), "si_so": len(hoc_sinh), "so_hs_luyen_tap": sum(1 for h in hoc_sinh if h["so_lan_luyen_tap"]),
            "so_lan_luyen_tap": sum(h["so_lan_luyen_tap"] for h in hoc_sinh),
            "theo_chuong": bang_chuong, "don_vi": bang_dv, "hoc_sinh": hoc_sinh}
