"""Lớp -> Bảng mã lỗi (30/12/2026, cô Lan: "mã lỗi đi theo học sinh và lớp, vào kiểm tra thì coi mã lỗi là gì luôn").

Chỉ đọc data/ma_loi/*.json (cùng nguồn với trang phân tích), không AI. Chỉ dành cho giáo viên.
"""
import json
import re

from app.services import ma_loi_en, phan_tich_service

THU_MUC = phan_tich_service.GOC / "data" / "ma_loi"
TEN_CHUONG = {
    "L10_C1": "Mệnh đề và tập hợp", "L10_C2": "Bất phương trình và hệ bất phương trình bậc nhất hai ẩn",
    "L10_C3": "Hệ thức lượng trong tam giác", "L10_C4": "Vectơ",
    "L10_C5": "Các số đặc trưng của mẫu số liệu không ghép nhóm", "L10_C6": "Hàm số, đồ thị và ứng dụng",
    "L10_C7": "Phương pháp toạ độ trong mặt phẳng", "L10_C8": "Đại số tổ hợp",
    "L10_C9": "Tính xác suất theo định nghĩa cổ điển", "L11_C4": "Quan hệ song song trong không gian"}
TEN_LOAI = {"KN": "Khái niệm", "CT": "Công thức", "TT": "Quy trình giải", "TD": "Tính toán, dấu",
            "DK": "Điều kiện, trường hợp", "DC": "Đọc đề", "TB": "Trình bày"}
TEN_CHUONG_EN = {
    "L10_C1": "Statements and sets", "L10_C2": "Linear inequalities and systems in two unknowns", "L10_C3": "Trigonometry in triangles",
    "L10_C4": "Vectors", "L10_C5": "Measures for ungrouped data", "L10_C6": "Functions, graphs and applications",
    "L10_C7": "Coordinate methods in the plane", "L10_C8": "Combinatorics", "L10_C9": "Probability by the classical definition",
    "L11_C4": "Parallelism in space"}
TEN_LOAI_EN = {"KN": "Concept", "CT": "Formula", "TT": "Method", "TD": "Calculation, signs", "DK": "Conditions, cases",
               "DC": "Reading the question", "TB": "Presentation"}
MA_HE_THONG_EN = {
    "00": {"ten": "Not classified", "mo_ta": "The answer is wrong but does not match any error in the table.",
           "cach_sua": "Look at the student's work directly."},
    "97": {"ten": "Rare error", "mo_ta": "Very few students make this error, so such errors share one code.",
           "cach_sua": "Look at the student's work directly."},
    "98": {"ten": "Question not read carefully", "mo_ta": "Missing a key word in the question, such as not or false.",
           "cach_sua": "Underline what the question asks before choosing an answer."},
    "99": {"ten": "Left blank", "mo_ta": "The student did not answer this question.",
           "cach_sua": "Ask why it was left blank: no time left, or not knowing how to do it."}}
MA_HE_THONG = {
    "00": {"loai": "", "ten": "Chưa phân loại", "mo_ta": "Học sinh làm sai nhưng câu trả lời không ứng với lỗi nào trong bảng.",
           "cach_sua": "Xem trực tiếp bài làm của học sinh."},
    "97": {"loai": "", "ten": "Lỗi hiếm gặp", "mo_ta": "Lỗi rất ít học sinh mắc nên gộp chung vào một mã.",
           "cach_sua": "Xem trực tiếp bài làm của học sinh."},
    "98": {"loai": "DC", "ten": "Đọc đề chưa kĩ", "mo_ta": "Bỏ sót từ quan trọng trong câu hỏi, ví dụ từ không, từ sai.",
           "cach_sua": "Gạch chân yêu cầu của đề trước khi chọn đáp án."},
    "99": {"loai": "", "ten": "Bỏ trống", "mo_ta": "Học sinh không trả lời câu này.", "cach_sua": "Hỏi học sinh lí do bỏ trống: hết giờ hay chưa biết làm."},
}


def _doc(ten: str) -> dict:
    p = THU_MUC / (ten + ".json")
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def _muc(nn: str, m: dict) -> dict:
    return {"nn": nn, "loai": m.get("loai") or "", "ten_loai": TEN_LOAI.get(m.get("loai"), ""), "ten": m.get("ten") or "",
            "mo_ta": m.get("mo_ta") or "", "cach_sua": m.get("cach_sua") or ""}


def _dich(muc: dict, khoa: str, ngon_ngu: str) -> dict:
    if ngon_ngu != "en":
        return muc
    muc = {**muc, "ten_loai": TEN_LOAI_EN.get(muc["loai"], "")}
    en = MA_HE_THONG_EN.get(muc["nn"]) or ma_loi_en.dich_noi_dung_ma(khoa)
    return {**muc, **{k: en[k] for k in ("ten", "mo_ta", "cach_sua") if en.get(k)}} if en else muc


def cac_chuong(ngon_ngu: str = "vi") -> list[dict]:
    """Các chương đã có bảng mã, theo thứ tự lớp rồi chương."""
    ds = [p.stem for p in THU_MUC.glob("L*_C*.json") if re.fullmatch(r"L\d+_C\d+", p.stem)]
    ds.sort(key=lambda c: tuple(int(x) for x in re.findall(r"\d+", c)))
    return [{"chuong": c, "ten": (TEN_CHUONG_EN if ngon_ngu == "en" else TEN_CHUONG).get(c, "")} for c in ds]


def bang_chuong(chuong: str, ngon_ngu: str = "vi") -> dict:
    """{chuong, don_vi: [{don_vi, ten, ma: [...]}], chung: [...]}: mã riêng từng đơn vị, mã chung 80-96 và mã hệ thống."""
    don_vi = []
    for dv, v in _doc(chuong).items():
        if dv.startswith("_") or not v.get("ma"):
            continue
        ten = (ma_loi_en.ten_don_vi_en(dv) if ngon_ngu == "en" else None) or v.get("ten_don_vi") or dv
        ma = [_dich(_muc(nn, m), ma_loi_en.khoa_ma_loi(f"{dv}.{nn}"), ngon_ngu)
              for nn, m in sorted(v["ma"].items()) if not m.get("ngung") and not m.get("gop_vao")]
        don_vi.append({"don_vi": dv, "ten": ten, "ma": ma})
    chung = [_dich(_muc(nn, m), nn, ngon_ngu) for nn, m in sorted(_doc("CHUNG_TOAN").items())
             if nn.isdigit() and (chuong in m["chi_chuong"] if m.get("chi_chuong") else not m.get("gop_vao"))]
    he_thong = [_dich(_muc(nn, m), nn, ngon_ngu) for nn, m in MA_HE_THONG.items()]
    return {"chuong": chuong, "don_vi": don_vi, "chung": chung + he_thong}


def tra_mot_ma(ma: str, ngon_ngu: str = "vi") -> dict | None:
    """'L10_C4_B8_NB040.01' -> đầy đủ thông tin một mã (tên, mô tả, cách sửa, đơn vị); mã lạ -> None."""
    t = phan_tich_service.tach_ma_loi(ma)
    n = phan_tich_service.tach_ma_nang_luc(t[0]) if t else None
    if not n:
        return None
    m = phan_tich_service.tra_ma_loi(ma) or MA_HE_THONG.get(t[1])
    if not m:
        return None
    dv = n[0]
    t = (t[0], phan_tich_service.ma_sau_gop(dv, t[1]))
    ma = ".".join(t)
    chuong = "_".join(dv.split("_")[:2])
    ten_dv = (ma_loi_en.ten_don_vi_en(dv) if ngon_ngu == "en" else None) or (_doc(chuong).get(dv) or {}).get("ten_don_vi") or dv
    return {"ma": ma, "don_vi": dv, "ten_don_vi": ten_dv, **_dich(_muc(t[1], m), ma_loi_en.khoa_ma_loi(ma), ngon_ngu)}
