"""Bản tiếng Anh của bảng mã lỗi (ten / mo_ta / cach_sua) và tên đơn vị kiến thức - CLAUDE THEM 13/12/2026, cô Lan duyệt lại.

Từ điển cắt đoạn của i18n_service không dịch được câu có công thức $...$ (cắt ở dấu $), nên mã lỗi dịch NGUYÊN CÂU ở đây,
tra theo khoá "<chương>_<bài>_<đơn vị>.<NN>" (vd "L10_C2_B3_022.01"; mục cũ của L10_C4: "B8_040.01") hoặc mã chung "80".."98". Tệp: data/i18n/ma_loi_en.json
(công thức giữ nguyên từ bảng tiếng Việt). Mã chưa có bản dịch giữ tiếng Việt. Không gọi AI."""
import json
import re
from functools import lru_cache
from pathlib import Path

TEP = Path(__file__).resolve().parents[2] / "data" / "i18n" / "ma_loi_en.json"
_RE_MA = re.compile(r"^(L\d+_C\d+_B\d+_(?:NB|TH|VDC|VD)?\d+[A-Z]?)\.(\d{2})$")


@lru_cache(maxsize=1)
def _bang() -> dict:
    try:
        return json.loads(TEP.read_text(encoding="utf-8"))
    except Exception:
        return {}


def khoa_ma_loi(ma: str | None) -> str | None:
    """'L10_C4_B8_NB040.01' -> 'B8_040.01'; '86' hoặc '...NB040.86' -> '86' (mã chung)."""
    if not ma:
        return None
    m = _RE_MA.match(ma)
    if not m and re.fullmatch(r"\d{2}", ma):
        return ma
    if not m:
        return None
    nn = m.group(2)
    if nn in ("97", "98") or 80 <= int(nn) <= 96:
        return nn
    unit = re.sub(r"_(?:NB|TH|VDC|VD)(?=\d)", "_", m.group(1))          # bỏ mức: B8_NB040 -> B8_040
    day_du = unit + "." + nn                    # 30/12/2026: số bài, số đơn vị lớp 10 và lớp 11 trùng nhau (B10_050) nên tra kèm chương
    if day_du in _bang() or not unit.startswith("L10_C4_"):
        return day_du
    return re.sub(r"^L\d+_C\d+_", "", unit) + "." + nn             # các mục dịch từ 13/12/2026 (chỉ chương 4 lớp 10) còn dùng khoá ngắn


def dich_noi_dung_ma(khoa: str | None) -> dict | None:
    return _bang().get(khoa) if khoa else None


def ten_don_vi_en(don_vi: str) -> str | None:
    return (_bang().get("_don_vi") or {}).get(don_vi)


def dich_phan_hoi(obj, ngon_ngu: str):
    """Đi qua phản hồi JSON; dict nào có "ma" (mã lỗi đầy đủ) cùng ten/mo_ta/cach_sua thì thay bằng bản tiếng Anh nếu có."""
    if ngon_ngu != "en":
        return obj
    if isinstance(obj, dict):
        ma = obj.get("ma")
        if isinstance(ma, str) and any(k in obj for k in ("ten", "mo_ta", "cach_sua")):
            en = dich_noi_dung_ma(khoa_ma_loi(ma))
            if en:
                obj = {**obj, **{k: en[k] for k in ("ten", "mo_ta", "cach_sua") if k in obj and en.get(k)}}
        return {k: dich_phan_hoi(v, ngon_ngu) for k, v in obj.items()}
    if isinstance(obj, list):
        return [dich_phan_hoi(v, ngon_ngu) for v in obj]
    return obj
