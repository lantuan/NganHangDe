"""
CN_TinhThangDiem - tinh thang diem 10 cho mot de thi.

Quy dinh (giao vien chot):
    - Trac nghiem nhieu lua chon (MC): 3 diem
    - Dung/Sai (TF):                   2 diem
    - Tra loi ngan (SA):               2 diem
    - Tu luan (TL):                    3 diem
    => Tong 10 diem khi de co du 4 phan.

Cach chia:
    - Diem cua MOT PHAN duoc chia DEU cho so cau co that trong de o
      phan do. Vi du de co 12 cau MC -> moi cau 3/12 = 0.25 diem.
    - Cau TF: diem cua cau duoc chia tiep DEU cho 4 y (a/b/c/d).
      Vi du de co 2 cau TF -> moi cau 2/2 = 1.0 diem -> moi y 0.25.

Thieu phan (cap nhat 13/12/2026, co Lan chot):
    - De co DU 4 dang (MC, TF, SA, TL): diem moi phan theo ty le co dinh o tren.
    - De KHONG du 4 dang: phan nao khong co thi khong ghi diem; tong van la 10 diem, chia
      DEU cho tung "don vi cau", trong do mot cau TF tinh la 4 don vi (4 y) -
      moi y bang moi cau MC/SA. Vi du 6 MC + 3 SA + 1 TF -> 10 / (6+3+4) = 0.77 diem/don vi.

Lam tron:
    Moi phep cong deu dung so THUC chua lam tron; chi lam tron 2 chu
    so thap phan o buoc cuoi (diem tung cau khi hien thi va tong diem).
    Lam nhu vay de tranh lech kieu 3 cau SA x 0.67 = 2.01 diem.
"""
import json
from pathlib import Path

from app.services.mapping_service import so_suat_tu_luan

BASE_DIR = Path(__file__).resolve().parent.parent.parent
RULES_FILE = BASE_DIR / "data" / "config" / "diem_rules.json"

CAC_LOAI_CAU = ["MC", "TF", "SA", "TL"]


class DiemRulesError(Exception):
    pass


def _load_rules() -> dict:
    if not RULES_FILE.exists():
        raise DiemRulesError(f"Khong tim thay file quy dinh diem: {RULES_FILE}")
    with open(RULES_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def loai_cau_chuan(cau: dict) -> str:
    """Tra ve loai cau chuan hoa: MC / TF / SA / TL.

    Ban than answer_parser_service DA doc dung loai cau TF (kiem chung
    bang tests/test_answer_parser_bank.py). Ham nay giu lai lam LUOI AN
    TOAN cho cac file *_dapan.json CU sinh truoc Version 2.27 (luc do
    generator con dung \\choiceTFn[N] khong hop le nen cau TF bi luu nham
    loai_cau="TL"): neu khong chuan hoa, may cau do se bi tinh diem theo
    phan Tu luan. File dap an chi song 1 ngay (cleanup_old_files.py) nen
    co the bo ham nay sau vai thang.
    """
    loai = (cau.get("loai_cau") or "").strip().upper()
    generator_id = cau.get("generator_id") or ""
    if loai == "TF" or "_TF_" in generator_id:
        return "TF"
    if loai in CAC_LOAI_CAU:
        return loai
    return "TL"


def tinh_thang_diem(danh_sach_dap_an: list[dict]) -> dict:
    """Tinh thang diem cua de tu danh sach dap an da luu khi sinh de.

    Output:
        {
            "trong_so": {"MC": 3.0, ...},
            "theo_phan": {
                "MC": {
                    "ten": "Trac nghiem nhieu lua chon",
                    "so_cau": 12,
                    "diem_phan": 3.0,
                    "diem_moi_cau": 0.25,      # da lam tron, de hien thi
                    "diem_moi_cau_goc": 0.25,  # chua lam tron, de tinh toan
                    "diem_moi_y": None         # rieng TF moi co
                },
                ...
            },
            "diem_toi_da_tong": 10.0,      # chi tinh cac phan CO trong de
            "diem_toi_da_tu_dong": 7.0,    # MC + TF + SA (cham tu dong duoc)
            "diem_phan_tu_luan": 3.0,      # TL - hien dang xay dung
            "so_y_moi_cau_tf": 4
        }
    """
    rules = _load_rules()
    trong_so = rules["trong_so"]
    ten_phan = rules.get("ten_phan", {})
    so_y_tf = rules.get("so_y_moi_cau_tf", 4)
    lam_tron = rules.get("lam_tron", 2)

    so_cau_theo_phan = {loai: 0 for loai in CAC_LOAI_CAU}
    # Tu luan chia diem theo SUAT (y), khong theo cau: cau tu luan hai don vi
    # kien thuc (L10_C3_TH031_TH032_TL_A) chiem hai suat - doc 04 Ngoai le 3.
    so_suat_tl = 0
    for cau in danh_sach_dap_an:
        loai_c = loai_cau_chuan(cau)
        so_cau_theo_phan[loai_c] += 1
        if loai_c == "TL":
            so_suat_tl += so_suat_tu_luan(cau.get("generator_id"))

    # Du 4 dang -> trong so chot; thieu dang -> chia deu 10 diem theo "don vi cau" (TF = so_y_tf don vi, TL = so suat).
    du_4_dang = all(so_cau_theo_phan[loai] > 0 for loai in CAC_LOAI_CAU)
    if not du_4_dang:
        so_don_vi = {"MC": so_cau_theo_phan["MC"], "TF": so_cau_theo_phan["TF"] * so_y_tf,
                     "SA": so_cau_theo_phan["SA"], "TL": so_suat_tl}
        tong_don_vi = sum(so_don_vi.values())
        thang_diem = float(rules.get("thang_diem", 10))
        trong_so = {loai: (thang_diem * so_don_vi[loai] / tong_don_vi if tong_don_vi else 0.0) for loai in CAC_LOAI_CAU}

    theo_phan = {}
    diem_toi_da_tong = 0.0
    diem_toi_da_tu_dong = 0.0

    for loai in CAC_LOAI_CAU:
        so_cau = so_cau_theo_phan[loai]
        diem_phan = float(trong_so.get(loai, 0))

        if so_cau == 0:
            # De khong co phan nay -> khong cong vao diem toi da
            # (trong so co dinh, khong chia lai cho phan khac).
            theo_phan[loai] = {
                "ten": ten_phan.get(loai, loai),
                "so_cau": 0,
                "so_suat": 0,
                "diem_phan": 0.0,
                "diem_moi_cau": 0.0,
                "diem_moi_cau_goc": 0.0,
                "diem_moi_y": None,
            }
            continue

        # TL: "diem_moi_cau" la diem MOT SUAT (cau thuong = 1 suat)
        so_chia = so_suat_tl if loai == "TL" else so_cau
        diem_moi_cau_goc = diem_phan / so_chia
        theo_phan[loai] = {
            "ten": ten_phan.get(loai, loai),
            "so_cau": so_cau,
            "so_suat": so_chia,
            "diem_phan": diem_phan,
            "diem_moi_cau": round(diem_moi_cau_goc, lam_tron),
            "diem_moi_cau_goc": diem_moi_cau_goc,
            "diem_moi_y": (
                round(diem_moi_cau_goc / so_y_tf, lam_tron) if loai == "TF" else None
            ),
        }

        diem_toi_da_tong += diem_phan
        if loai != "TL":
            diem_toi_da_tu_dong += diem_phan

    return {
        "trong_so": trong_so,
        "theo_phan": theo_phan,
        "diem_toi_da_tong": round(diem_toi_da_tong, lam_tron),
        "diem_toi_da_tu_dong": round(diem_toi_da_tu_dong, lam_tron),
        "diem_phan_tu_luan": theo_phan["TL"]["diem_phan"],
        "so_y_moi_cau_tf": so_y_tf,
        "lam_tron": lam_tron,
    }


def diem_toi_da_cua_cau(thang: dict, loai: str) -> float:
    """Diem toi da cua 1 cau (da lam tron, dung de HIEN THI)."""
    return thang["theo_phan"].get(loai, {}).get("diem_moi_cau", 0.0)


def diem_toi_da_cua_cau_theo_id(thang: dict, loai: str, generator_id: str | None) -> float:
    """Diem toi da cua MOT cau cu the (da lam tron). Khac diem_toi_da_cua_cau o
    cau tu luan nhieu don vi kien thuc: cau do chiem so_suat_tu_luan() suat."""
    if loai != "TL":
        return diem_toi_da_cua_cau(thang, loai)
    goc = diem_toi_da_cua_cau_goc(thang, "TL") * so_suat_tu_luan(generator_id)
    return round(goc, thang.get("lam_tron", 2))


def diem_toi_da_cua_cau_goc(thang: dict, loai: str) -> float:
    """Diem toi da cua 1 cau (CHUA lam tron, dung de CONG DON)."""
    return thang["theo_phan"].get(loai, {}).get("diem_moi_cau_goc", 0.0)


def diem_cau_tf(thang: dict, so_y_dung: int) -> tuple[float, float]:
    """Diem cua 1 cau Dung/Sai theo so y dung.

    Tra ve (diem_goc_de_cong_don, diem_da_lam_tron_de_hien_thi).
    """
    so_y = thang.get("so_y_moi_cau_tf", 4) or 4
    goc = diem_toi_da_cua_cau_goc(thang, "TF") * so_y_dung / so_y
    return goc, round(goc, thang.get("lam_tron", 2))


def so_dep(x) -> str:
    """3.0 -> '3', 0.25 -> '0.25' (bo duoi .0 cho de doc tren man hinh)."""
    if x is None:
        return "0"
    x = float(x)
    return str(int(x)) if x == int(x) else str(round(x, 2))


def mo_ta_thang_diem(thang: dict) -> str:
    """Mot dong mo ta thang diem, dung lam ghi_chu tra ve frontend."""
    phan = []
    for loai in CAC_LOAI_CAU:
        tp = thang["theo_phan"][loai]
        if tp["so_cau"] == 0:
            continue
        if tp.get("so_suat", tp["so_cau"]) != tp["so_cau"]:
            phan.append(
                f"{tp['ten']} {so_dep(tp['diem_phan'])}đ "
                f"({tp['so_cau']} câu, {tp['so_suat']} ý × {so_dep(tp['diem_moi_cau'])}đ)"
            )
            continue
        phan.append(
            f"{tp['ten']} {so_dep(tp['diem_phan'])}đ "
            f"({tp['so_cau']} câu × {so_dep(tp['diem_moi_cau'])}đ)"
        )
    return " · ".join(phan)
