"""
Phân tích sau chấm bài (docs/31, bước 4-5 quy trình học tập) - CLAUDE THEM 02/12/2026, cô Lan duyệt lại.

TOÀN BỘ là QUY TẮC CỐ ĐỊNH, không gọi AI, không tốn token:
  - tach_su_kien:      chi_tiet_bai_lam (exam_history) -> danh sách sự kiện (đơn vị, mức, đúng/sai, mã lỗi); TF tách theo ý.
  - phan_tich_hoc_sinh: tỉ lệ đúng theo đơn vị kiến thức x mức -> Yếu / Cần củng cố / Vững / Chưa đủ dữ liệu.
  - thong_ke_lop:      gộp nhiều học sinh -> đơn vị yếu của lớp, mã lỗi phổ biến, học sinh cần chú ý.
  - goi_y_giao_vien:   nhận xét cho GVBM bằng mẫu câu cố định (cách sửa lấy từ data/ma_loi).
  - ke_hoach_luyen_tap: chia số câu "Luyện tập tiếp" theo đơn vị (60% yếu / 25% cần củng cố / 15% vững).
Ngưỡng do cô Lan chốt: Yếu < 50%, Cần củng cố 50-75%, Vững >= 75%; mỗi đơn vị cần >= 3 sự kiện mới kết luận.
"""
import json
import re
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path

NGUONG_YEU = 0.5
NGUONG_VUNG = 0.75
TOI_THIEU_SU_KIEN = 3
HE_SO_CU = 0.7          # lần làm càng cũ càng ít trọng số: 1, 0.7, 0.49, ...
# Mã lỗi chung .98 "Đọc đề chưa kĩ" (CLAUDE THEM 02/12/2026 - cô Lan duyệt lại; docs/31): không thuộc đơn vị kiến thức nào
# mà thuộc năng lực giao tiếp toán học / phẩm chất trách nhiệm. Tính SAI khi chấm, nhưng KHÔNG tính vào tỉ lệ đúng của đơn vị
# (không làm đơn vị bị xếp Yếu / Cần củng cố) và không vào "lỗi hay gặp"; báo riêng là "thói quen ẩu".
MA_DOC_DE = "98"
# Bỏ trống bất thường (CLAUDE THEM 17/12/2026, cô Lan duyệt): một lần làm bỏ trống >= 25% số mục hoặc >= 4 mục liên tiếp
# (thường do hết giờ / sự cố / nguyên nhân ngoại cảnh) thì KHÔNG dùng để xếp nhóm năng lực; báo riêng để giáo viên rà soát.
MA_BO_TRONG = "99"
NGUONG_BO_TRONG_TY_LE = 0.25
NGUONG_BO_TRONG_LIEN_TIEP = 4
MA_HIEM = "97"      # đã phân loại nhưng hiếm gặp (mã ngưng) - KHÁC 00 (chưa phân loại)
NGUONG_AU_SO_CAU_MOT_BAI = 2       # >= 2 câu .98 trong MỘT lần làm bài
NGUONG_AU_TY_LE_SAI = 1 / 3        # hoặc .98 chiếm >= 1/3 số câu sai
GOI_Y_DOC_DE = "Đọc kĩ yêu cầu của đề, gạch chân các từ khoá (đúng / sai / không / khác vectơ đã cho) trước khi chọn đáp án."
TY_LE_LUYEN_TAP = {"yeu": 0.60, "can_cung_co": 0.25, "vung": 0.15}
MUC_THU_TU = ["NB", "TH", "VD", "VDC"]

_RE_MNL = re.compile(r"^(L\d+_C\d+_B\d+)_(NB|TH|VDC|VD)(\d+[A-Z]?)$")
GOC = Path(__file__).resolve().parents[2]


def tach_ma_nang_luc(mnl: str | None) -> tuple[str, str] | None:
    """'L10_C4_B7_TH037' -> ('L10_C4_B7_037', 'TH'). Không đúng khuôn -> None."""
    m = _RE_MNL.match(mnl or "")
    return (f"{m.group(1)}_{m.group(3)}", m.group(2)) if m else None


def tach_ma_loi(ma_loi: str | None) -> tuple[str, str] | None:
    """'L10_C4_B7_TH037.01' -> ('L10_C4_B7_TH037', '01')."""
    if not ma_loi or "." not in ma_loi:
        return None
    mnl, nn = ma_loi.rsplit(".", 1)
    return mnl, nn


def _la_doc_de(ma_loi: str | None) -> bool:
    """Mã lỗi kết thúc bằng .98 (đọc đề chưa kĩ)."""
    t = tach_ma_loi(ma_loi)
    return bool(t) and t[1] == MA_DOC_DE


def tach_su_kien(chi_tiet: list[dict] | None, lan_lam: int = 0, thoi_gian: str | None = None) -> list[dict]:
    """
    chi_tiet = exam_history.chi_tiet_bai_lam của MỘT lần làm. lan_lam = số lần làm SAU lần này (0 = lần gần nhất).
    Mỗi câu MC/SA là 1 sự kiện; mỗi ý TF là 1 sự kiện (đơn vị lấy từ don_vi_y, thiếu thì dùng ma_nang_luc của câu).
    Câu không có mã năng lực (chưa gắn đơn vị) bị bỏ qua; câu tự luận (không tự chấm) bị bỏ qua.
    """
    kq = []
    for c in chi_tiet or []:
        loai = c.get("loai_cau")
        if loai in ("MC", "SA"):
            if not isinstance(c.get("dung_sai_hoac_diem"), bool):
                continue
            ds = [(c.get("ma_nang_luc"), c["dung_sai_hoac_diem"], c.get("ma_loi"))]
        elif loai == "TF":
            tung_y = c.get("chi_tiet_tung_y") or {}
            don_vi_y = c.get("don_vi_y") or {}
            ma_loi_y = c.get("ma_loi") if isinstance(c.get("ma_loi"), dict) else {}
            ds = [(don_vi_y.get(y) or c.get("ma_nang_luc"), bool(d), ma_loi_y.get(y)) for y, d in tung_y.items()]
        else:
            continue
        for mnl, dung, ma_loi in ds:
            t = tach_ma_nang_luc(mnl)
            if not t:
                continue
            kq.append({
                "don_vi": t[0], "muc": t[1], "ma_nang_luc": mnl, "dung": bool(dung),
                "ma_loi": None if dung else chuan_ma_loi(ma_loi), "ngoai_yccd": bool(c.get("ngoai_yccd")),
                "doc_de": (not dung) and _la_doc_de(ma_loi),
                "lan_lam": lan_lam, "thoi_gian": thoi_gian,
            })
    return kq


def _la_bo_trong(e: dict) -> bool:
    t = tach_ma_loi(e.get("ma_loi"))
    return (not e["dung"]) and bool(t) and t[1] == MA_BO_TRONG


def danh_gia_bo_trong(su_kien_mot_lan: list[dict]) -> dict:
    """Một lần làm: {tong, so_trong, chuoi_max, bat_thuong, so_dung_phan_da_lam, so_da_lam}. Sự kiện theo thứ tự câu."""
    tong = len(su_kien_mot_lan)
    chuoi = max_chuoi = so_trong = 0
    for e in su_kien_mot_lan:
        if _la_bo_trong(e):
            so_trong += 1
            chuoi += 1
            max_chuoi = max(max_chuoi, chuoi)
        else:
            chuoi = 0
    da_lam = [e for e in su_kien_mot_lan if not _la_bo_trong(e)]
    bat_thuong = tong > 0 and (so_trong / tong >= NGUONG_BO_TRONG_TY_LE or max_chuoi >= NGUONG_BO_TRONG_LIEN_TIEP)
    return {"tong": tong, "so_trong": so_trong, "chuoi_max": max_chuoi, "bat_thuong": bat_thuong,
            "so_da_lam": len(da_lam), "so_dung_phan_da_lam": sum(1 for e in da_lam if e["dung"])}


def su_kien_tu_lich_su(cac_lan_lam: list[dict], bao_cao_bo_trong: list | None = None) -> list[dict]:
    """
    cac_lan_lam: các dòng exam_history của MỘT học sinh, MỚI NHẤT TRƯỚC (như history_service trả về);
    mỗi dòng có chi_tiet_bai_lam, created_at. Lần mới nhất có lan_lam=0.
    Lần làm bỏ trống bất thường (xem NGUONG_BO_TRONG_*) bị loại khỏi sự kiện (không xếp nhóm năng lực, không vào mã lỗi);
    thông tin của lần đó được thêm vào bao_cao_bo_trong (nếu truyền list) để hiển thị cho giáo viên.
    """
    kq = []
    for i, r in enumerate(cac_lan_lam):
        ev = tach_su_kien(r.get("chi_tiet_bai_lam"), lan_lam=i, thoi_gian=r.get("created_at"))
        dg = danh_gia_bo_trong(ev)
        if dg["bat_thuong"]:
            if bao_cao_bo_trong is not None:
                bao_cao_bo_trong.append({"lan_lam": i, "thoi_gian": r.get("created_at"), **dg})
            continue
        kq += ev
    return kq


def _bang_ma_loi_chuong(chuong: str) -> dict:
    """data/ma_loi/L10_C4.json -> {don_vi: {'ma': {NN: {...}}, ...}}; chưa có file thì {}."""
    p = GOC / "data" / "ma_loi" / f"{chuong}.json"
    if not p.exists():
        return {}
    d = json.loads(p.read_text(encoding="utf-8"))
    return {k: v for k, v in d.items() if not k.startswith("_")}


@lru_cache(maxsize=None)
def _ma_chung_chuong(chuong: str) -> dict:
    """data/ma_loi/<chương>.json -> _meta.ma_chung ({'98': {...}}); chưa có file thì {}."""
    p = GOC / "data" / "ma_loi" / f"{chuong}.json"
    if not p.exists():
        return {}
    return (json.loads(p.read_text(encoding="utf-8")).get("_meta") or {}).get("ma_chung") or {}


@lru_cache(maxsize=None)
def _ma_chung_toan() -> dict:
    """data/ma_loi/CHUNG_TOAN.json -> {'80': {...}, ...}: lỗi chung của toán (khoá 80-96), không theo lớp, chương."""
    p = GOC / "data" / "ma_loi" / "CHUNG_TOAN.json"
    if not p.exists():
        return {}
    return {k: v for k, v in json.loads(p.read_text(encoding="utf-8")).items() if not k.startswith("_")}


def la_ma_chung_toan(nn: str | None) -> bool:
    return bool(nn) and nn.isdigit() and 80 <= int(nn) <= 96


def ma_sau_gop(don_vi: str, nn: str) -> str:
    """NN cuối cùng sau khi gộp mã (31/12/2026, cô Lan: "gộp bớt mã lại"). Hàm Python và bài làm cũ vẫn mang mã chi tiết;
    bảng ghi "gop_vao": "NN" (mã khác cùng đơn vị, hoặc lỗi chung 80-96). Lỗi chung có "chi_chuong" thì chỉ giữ ở các chương đó."""
    chuong = "_".join(don_vi.split("_")[:2])
    for _ in range(4):
        chung = la_ma_chung_toan(nn)
        m = (_ma_chung_toan() if chung else (_bang_ma_loi_chuong(chuong).get(don_vi) or {}).get("ma") or {}).get(nn) or {}
        if not m.get("gop_vao") or (chung and chuong in (m.get("chi_chuong") or [])):
            break
        nn = m["gop_vao"]
    return nn


def tra_ma_loi(ma_loi_day_du: str) -> dict | None:
    """'L10_C4_B7_TH037.01' -> mục trong bảng mã lỗi (ten, cach_sua, ...) hoặc None (chưa mã hoá/00/99)."""
    t = tach_ma_loi(ma_loi_day_du)
    n = tach_ma_nang_luc(t[0]) if t else None
    if not n:
        return None
    chuong = "_".join(n[0].split("_")[:2])
    t = (t[0], ma_sau_gop(n[0], t[1]))
    if la_ma_chung_toan(t[1]):                 # .80-.96: bảng lỗi chung của toán
        return _ma_chung_toan().get(t[1])
    if t[1] == MA_DOC_DE:                      # mã chung, không nằm trong bảng của đơn vị nào
        return _ma_chung_chuong(chuong).get(MA_DOC_DE)
    if t[1] == MA_HIEM:
        return _ma_chung_chuong(chuong).get(MA_HIEM)
    m = ((_bang_ma_loi_chuong(chuong).get(n[0]) or {}).get("ma") or {}).get(t[1])
    return _ma_chung_chuong(chuong).get(MA_HIEM) if (m or {}).get("ngung") else m   # mã ngưng -> .97


def chuan_ma_loi(ma_loi: str | None) -> str | None:
    """Mã đã ngưng (không HS nào mắc qua >=30 lần) đổi thành <mã năng lực>.97 để KHÔNG lẫn với .00 (chưa phân loại)."""
    t = tach_ma_loi(ma_loi)
    n = tach_ma_nang_luc(t[0]) if t else None
    if not n or t[1] in ("00", MA_DOC_DE, MA_HIEM, "99"):
        return ma_loi
    nn = ma_sau_gop(n[0], t[1])
    m = ((_bang_ma_loi_chuong("_".join(n[0].split("_")[:2])).get(n[0]) or {}).get("ma") or {}).get(nn)
    return f"{t[0]}.{MA_HIEM if (m or {}).get('ngung') else nn}" if nn != t[1] or (m or {}).get("ngung") else ma_loi


def _phan_loai(ti_le: float | None, so_su_kien: int) -> str:
    if ti_le is None or so_su_kien < TOI_THIEU_SU_KIEN:
        return "chua_du_du_lieu"
    if ti_le < NGUONG_YEU:
        return "yeu"
    return "can_cung_co" if ti_le < NGUONG_VUNG else "vung"


def _gop(su_kien: list[dict]) -> tuple[float | None, int]:
    """Tỉ lệ đúng có trọng số theo độ cũ; số sự kiện thô."""
    tong = sum(HE_SO_CU ** e["lan_lam"] for e in su_kien)
    if not su_kien or tong <= 0:
        return None, len(su_kien)
    dung = sum(HE_SO_CU ** e["lan_lam"] for e in su_kien if e["dung"])
    return dung / tong, len(su_kien)


def phan_tich_hoc_sinh(su_kien: list[dict]) -> dict:
    """
    Trả {"don_vi": [ {don_vi, nhom, ti_le, so_su_kien, theo_muc{NB:{ti_le,so_su_kien}}, muc_thap_nhat_con_sai,
                       ma_loi_hay_gap[{ma, so_lan, ten, cach_sua}], chi_ngoai_yccd}, ... ] (yếu trước), "tong": {...}}.
    Sự kiện 'ngoai_yccd' (luyện tập thêm ngoài yêu cầu cần đạt) không tính vào nhóm Yếu: nếu đơn vị chỉ có
    sự kiện ngoài YCCD thì ghi chi_ngoai_yccd=True, nhóm 'chua_du_du_lieu'.
    """
    theo_dv = defaultdict(list)
    for e in su_kien:
        theo_dv[e["don_vi"]].append(e)
    thu_tu = {"yeu": 0, "can_cung_co": 1, "vung": 2, "chua_du_du_lieu": 3}
    kq = []
    for dv, ds in theo_dv.items():
        chinh = [e for e in ds if not e["ngoai_yccd"] and not e.get("doc_de")]     # .98 không tính vào đơn vị
        ti_le, n = _gop(chinh)
        nhom = _phan_loai(ti_le, n)
        theo_muc, muc_sai = {}, None
        for m in MUC_THU_TU:
            sm = [e for e in chinh if e["muc"] == m]
            if sm:
                tl, nm = _gop(sm)
                theo_muc[m] = {"ti_le": round(tl, 3), "so_su_kien": nm}
                if muc_sai is None and tl < NGUONG_VUNG:
                    muc_sai = m
        dem = Counter(e["ma_loi"] for e in ds if e["ma_loi"] and not e.get("doc_de"))
        ma_hay = []
        for ma, so in dem.most_common(3):
            mo_ta = tra_ma_loi(ma) or {}
            ma_hay.append({"ma": ma, "so_lan": so, "ten": mo_ta.get("ten"), "cach_sua": mo_ta.get("cach_sua")})
        kq.append({
            "don_vi": dv, "nhom": nhom, "ti_le": None if ti_le is None else round(ti_le, 3), "so_su_kien": n,
            "theo_muc": theo_muc, "muc_thap_nhat_con_sai": muc_sai, "ma_loi_hay_gap": ma_hay,
            "chi_ngoai_yccd": bool(ds) and all(e["ngoai_yccd"] for e in ds),
        })
    kq.sort(key=lambda x: (thu_tu[x["nhom"]], x["ti_le"] if x["ti_le"] is not None else 2, x["don_vi"]))
    tong_dung = sum(1 for e in su_kien if e["dung"])
    return {"don_vi": kq, "tong": {"so_su_kien": len(su_kien), "so_dung": tong_dung}, "doc_de": thoi_quen_au(su_kien),
            "goc_loi": goc_loi(su_kien)}


def goc_loi(su_kien: list[dict]) -> dict:
    """
    Gốc lỗi: mã lỗi theo ĐƠN VỊ KIẾN THỨC (không phải mã chung .80-.99) cho biết em đang HỔNG kiến thức của đơn vị gốc của mã,
    kể cả khi câu sai nằm ở đơn vị khác (vd sai câu tích vô hướng vì nhầm quy tắc hình bình hành -> gốc B8_040).
    Trả {đơn_vị_gốc: số lần}. Mã chung (.80-.99) và sự kiện đọc đề (.98) không tính. CLAUDE THEM 12/12/2026.
    """
    dem = Counter()
    for e in su_kien:
        if e["dung"] or e.get("doc_de"):
            continue
        t = tach_ma_loi(e.get("ma_loi"))
        n = tach_ma_nang_luc(t[0]) if t else None
        if n and t[1].isdigit() and int(t[1]) < 80 and t[1] != "00":
            dem[n[0]] += 1
    return dict(dem.most_common())


def thoi_quen_au(su_kien: list[dict]) -> dict:
    """
    Thói quen ẩu (đọc đề chưa kĩ, mã .98): có khi >= 2 câu .98 trong MỘT lần làm bài, hoặc .98 chiếm >= 1/3 số câu sai.
    Trả {so_cau, so_cau_sai, co_thoi_quen_au, goi_y}. Không ảnh hưởng nhóm Yếu / Cần củng cố / Vững của các đơn vị.
    """
    sai = [e for e in su_kien if not e["dung"]]
    au = [e for e in sai if e.get("doc_de")]
    theo_lan = Counter(e["lan_lam"] for e in au)
    co = bool(au) and (max(theo_lan.values()) >= NGUONG_AU_SO_CAU_MOT_BAI or len(au) >= NGUONG_AU_TY_LE_SAI * len(sai))
    return {"so_cau": len(au), "so_cau_sai": len(sai), "co_thoi_quen_au": co, "goi_y": GOI_Y_DOC_DE if co else None}


def thong_ke_lop(phan_tich_theo_hs: dict[str, dict], ten_hs: dict[str, str] | None = None) -> dict:
    """
    phan_tich_theo_hs: {student_id: phan_tich_hoc_sinh(...)}. Trả bảng theo đơn vị:
    {don_vi, so_hs_co_du_lieu, so_hs_yeu, ti_le_hs_yeu, ti_le_dung_tb, ma_loi_pho_bien[{ma,so_hs,ti_le_hs,ten,cach_sua}], hs_can_chu_y[ten]}
    sắp xếp: đơn vị có tỉ lệ HS yếu cao nhất trước.
    """
    ten_hs = ten_hs or {}
    gom = defaultdict(lambda: {"ti_le": [], "yeu": [], "ma": defaultdict(set), "co": 0})
    goc = defaultdict(set)                     # đơn vị gốc của mã lỗi -> tập học sinh mắc
    for sid, pt in phan_tich_theo_hs.items():
        for dv_goc in (pt.get("goc_loi") or {}):
            goc[dv_goc].add(sid)
        for d in pt["don_vi"]:
            if d["nhom"] == "chua_du_du_lieu":
                continue
            g = gom[d["don_vi"]]
            g["co"] += 1
            g["ti_le"].append(d["ti_le"])
            if d["nhom"] == "yeu":
                g["yeu"].append(sid)
            for m in d["ma_loi_hay_gap"]:
                g["ma"][m["ma"]].add(sid)
    kq = []
    for dv, g in gom.items():
        ma_pb = []
        for ma, hs in sorted(g["ma"].items(), key=lambda kv: (-len(kv[1]), kv[0]))[:3]:
            mo_ta = tra_ma_loi(ma) or {}
            ma_pb.append({"ma": ma, "so_hs": len(hs), "ti_le_hs": round(len(hs) / g["co"], 3),
                          "ten": mo_ta.get("ten"), "cach_sua": mo_ta.get("cach_sua")})
        kq.append({
            "don_vi": dv, "so_hs_co_du_lieu": g["co"], "so_hs_yeu": len(g["yeu"]),
            "ti_le_hs_yeu": round(len(g["yeu"]) / g["co"], 3), "ti_le_dung_tb": round(sum(g["ti_le"]) / g["co"], 3),
            "ma_loi_pho_bien": ma_pb, "hs_can_chu_y": sorted(ten_hs.get(s, s) for s in g["yeu"]),
        })
    kq.sort(key=lambda x: (-x["ti_le_hs_yeu"], x["ti_le_dung_tb"], x["don_vi"]))
    au = sorted(ten_hs.get(sid, sid) for sid, pt in phan_tich_theo_hs.items()
                if (pt.get("doc_de") or {}).get("co_thoi_quen_au"))
    goc_lop = [{"don_vi": dv, "so_hs": len(hs), "ti_le_hs": round(len(hs) / max(len(phan_tich_theo_hs), 1), 3),
                "hs": sorted(ten_hs.get(s, s) for s in hs)}
               for dv, hs in sorted(goc.items(), key=lambda kv: (-len(kv[1]), kv[0]))]
    return {"don_vi": kq, "so_hs": len(phan_tich_theo_hs), "hs_thoi_quen_au": au, "goc_loi": goc_lop}


def goi_y_giao_vien(tk_lop: dict, so_trong_tam: int = 3) -> list[str]:
    """Nhận xét cho GVBM bằng mẫu câu cố định (không AI). Chỉ nêu đơn vị có ít nhất 1 HS yếu."""
    kq = []
    for d in [x for x in tk_lop["don_vi"] if x["so_hs_yeu"] > 0][:so_trong_tam]:
        dong = (f"Đơn vị {d['don_vi']}: {d['so_hs_yeu']}/{d['so_hs_co_du_lieu']} học sinh ở mức yếu "
                f"({round(d['ti_le_hs_yeu'] * 100)}%), tỉ lệ đúng trung bình {round(d['ti_le_dung_tb'] * 100)}%.")
        if d["ma_loi_pho_bien"]:
            m = d["ma_loi_pho_bien"][0]
            if m["ten"]:
                dong += f" Lỗi phổ biến nhất ({m['ma']}): {m['ten']} ({round(m['ti_le_hs'] * 100)}% học sinh)."
                if m["cach_sua"]:
                    dong += f" Cách bổ trợ: {m['cach_sua']}"
            else:
                dong += " Chưa có bảng mã lỗi chi tiết cho đơn vị này; nên ôn lại cả đơn vị."
        kq.append(dong)
    au = tk_lop.get("hs_thoi_quen_au") or []
    if au:
        kq.append(f"Thói quen ẩu (đọc đề chưa kĩ): {len(au)} học sinh ({', '.join(au[:8])}). "
                  f"Nhắc cả lớp: {GOI_Y_DOC_DE}")
    return kq


def ke_hoach_luyen_tap(pt: dict, so_cau: int = 10, chuong: str | None = None) -> list[dict]:
    """
    Chia so_cau câu luyện tập theo đơn vị trong một chương (chuong='L10_C4' để lọc; None = mọi đơn vị có trong pt).
    Trả [{don_vi, so_cau, muc, ma_loi_uu_tien[...]}] - muc là mức thấp nhất HS còn sai (mặc định NB).
    Tổng số câu luôn đúng bằng so_cau (nếu có ít nhất một đơn vị). Đơn vị chưa đủ dữ liệu coi như 'vung' mức thấp:
    chỉ dùng bù phần dư khi các nhóm kia thiếu đơn vị.
    """
    ds = [d for d in pt["don_vi"] if not chuong or d["don_vi"].startswith(chuong + "_")]
    if not ds or so_cau <= 0:
        return []
    nhom = {k: [d for d in ds if d["nhom"] == k] for k in ("yeu", "can_cung_co", "vung")}
    # Nhóm rỗng thì phần của nó chia lại cho các nhóm còn lại theo tỉ lệ.
    ty = {k: v for k, v in TY_LE_LUYEN_TAP.items() if nhom[k]}
    if not ty:
        nhom["vung"] = [d for d in ds if d["nhom"] == "chua_du_du_lieu"] or ds
        ty = {"vung": 1.0}
    tong_ty = sum(ty.values())
    chi_tieu = {k: so_cau * v / tong_ty for k, v in ty.items()}
    so = {k: int(x) for k, x in chi_tieu.items()}
    du = so_cau - sum(so.values())
    for k in sorted(chi_tieu, key=lambda k: chi_tieu[k] - so[k], reverse=True)[:du]:
        so[k] += 1
    kq = []
    for k, n in so.items():
        dsk = nhom[k]
        for i in range(n):                       # vòng tròn qua các đơn vị của nhóm, đơn vị yếu hơn đứng trước
            d = dsk[i % len(dsk)]
            kq.append({"don_vi": d["don_vi"], "nhom": k, "muc": d["muc_thap_nhat_con_sai"] or "NB",
                       "ma_loi_uu_tien": [m["ma"] for m in d["ma_loi_hay_gap"]]})
    gop = defaultdict(lambda: {"so_cau": 0})
    for x in kq:
        key = (x["don_vi"], x["muc"])
        g = gop[key]
        g.update(don_vi=x["don_vi"], nhom=x["nhom"], muc=x["muc"], ma_loi_uu_tien=x["ma_loi_uu_tien"])
        g["so_cau"] += 1
    return sorted(gop.values(), key=lambda g: ({"yeu": 0, "can_cung_co": 1}.get(g["nhom"], 2), g["don_vi"], g["muc"]))


def ma_loi_khong_gap(su_kien: list[dict], nguong: int = 30) -> dict:
    """
    CLAUDE THEM 03/12/2026 - quy tắc cô Lan: một mã lỗi mà qua >= `nguong` lần làm câu thuộc đơn vị đó
    không học sinh nào mắc thì BỎ (đề xuất bỏ). su_kien: sự kiện của MỌI học sinh (như su_kien_tu_lich_su).
    Trả {đơn_vị: {"so_lan": số sự kiện của đơn vị, "mac": {NN: số lần mắc}, "bo": [NN chưa từng mắc khi so_lan >= nguong]}};
    chỉ xét NN có trong bảng mã lỗi của đơn vị (00 / 98 / 99 là mã chung, không bao giờ bỏ).
    """
    dem: dict[str, dict] = {}
    for e in su_kien:
        d = dem.setdefault(e["don_vi"], {"so_lan": 0, "mac": {}})
        d["so_lan"] += 1
        t = tach_ma_loi(e.get("ma_loi"))
        if t and not e.get("dung"):
            nn = ma_sau_gop(e["don_vi"], t[1])
            d["mac"][nn] = d["mac"].get(nn, 0) + 1
    kq = {}
    for dv, d in dem.items():
        chuong = "_".join(dv.split("_")[:2])
        bang = ((_bang_ma_loi_chuong(chuong).get(dv) or {}).get("ma") or {})
        bo = []
        if d["so_lan"] >= nguong:
            bo = sorted(nn for nn, m in bang.items()
                        if nn not in ("00", "97", "98", "99") and not m.get("ngung") and not m.get("gop_vao") and d["mac"].get(nn, 0) == 0)
        kq[dv] = {"so_lan": d["so_lan"], "mac": d["mac"], "bo": bo}
    return kq

