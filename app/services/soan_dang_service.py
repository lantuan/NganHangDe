"""LỜI NHẮN SOẠN DẠNG cho Gemini (cô Lan 28/12/2026) - thay Gem "Soạn dạng" đã bị Google ngừng từ 17/12/2026.

Trang /gv/gui-dang: giáo viên chọn bài + loại câu, dán đề, bấm MỘT nút -> trình duyệt chép lời nhắn này rồi mở
Gemini; giáo viên dán vào, lấy PHIẾU + CODE đem về gửi duyệt. Web KHÔNG gọi AI (không tốn lượt nào).

Nguồn (chỉ ĐỌC): docs/gem_soan_dang/{chi_dan_gem.md, chuan_ham_sinh.md, ham_mau.py} và danh mục ID lấy TRỰC TIẾP từ
data/ qua scripts/xuat_tai_lieu_gem.py, nên thêm dạng mới vào ngân hàng là lời nhắn tự có, không phải xuất lại.
Chỉ gửi phần danh mục của bài đã chọn để lời nhắn đủ ngắn.
"""
import importlib.util
import re
from functools import lru_cache
from pathlib import Path

GOC = Path(__file__).resolve().parents[2]
TAI_LIEU = GOC / "docs" / "gem_soan_dang"
LOP = (10, 11, 12)
LOAI_CAU = {"MC_SA": "Trắc nghiệm và trả lời ngắn", "TF": "Đúng/Sai", "TL": "Tự luận"}
_PHAN_MAU = {"MC_SA": (1, 2), "TF": (3,), "TL": (4,)}         # số thứ tự hàm mẫu trong ham_mau.py

MAU_PHIEU = """PHIẾU GỬI DUYỆT
- Hàm: L10_C3_B6_TH032_MC_X_01, L10_C3_B6_TH032_SA_X_01
- Đơn vị kiến thức: L10_C3_B6_TH032 (Hiểu) - Giải thích được các hệ thức lượng cơ bản trong tam giác: định lí côsin
- Loại: Dạng mới
- Dạng (mô tả cho Mapping): Biết hai cạnh và góc xen giữa của tam giác, tính cạnh thứ ba
- Bối cảnh: không
- Ngoài YCCĐ: không
- Bài gốc của giáo viên: Tam giác ABC có AB = 5, AC = 8, góc A = 60 độ. Tính BC."""


@lru_cache(maxsize=1)
def _bo_xuat():
    sp = importlib.util.spec_from_file_location("xuat_tai_lieu_gem", GOC / "scripts" / "xuat_tai_lieu_gem.py")
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


@lru_cache(maxsize=len(LOP))
def _danh_muc(lop: int) -> tuple:
    """((số chương, tên chương, {số bài: (tên bài, các dòng)}, dòng Đúng/Sai, dòng tự luận nhiều đơn vị), ...)"""
    kq = []
    for khoi in re.split(r"(?m)^(?=## Chương )", _bo_xuat().xuat_lop(lop))[1:]:
        m = re.match(r"## Chương (\d+)\. (.*)", khoi)
        bai, tf, tl = {}, [], []
        for phan in re.split(r"(?m)^(?=### )", khoi)[1:]:
            dau, _, than = phan.partition("\n")
            dong = [d for d in than.split("\n") if d.strip()]
            b = re.match(r"### Bài (\d+)\. (.*)", dau)
            if b:                                                    # một bài có thể nằm ở hai chỗ (lớp 11 chương 8)
                bai.setdefault(int(b.group(1)), (b.group(2).strip(), []))[1].extend(dong)
            elif dau.startswith("### Đúng/Sai"):
                tf += dong
            elif dau.startswith("### Tự luận"):
                tl += dong
        kq.append((int(m.group(1)), m.group(2).strip(), bai, tf, tl))
    return tuple(kq)


def danh_sach_bai() -> list:
    """Cho ô chọn bài: [{lop, chuong, ten_chuong, bai: [(mã "10-3-6", số bài, tên bài)]}]"""
    return [{"lop": lop, "chuong": c, "ten_chuong": ten,
             "bai": [("%d-%d-%d" % (lop, c, so), so, bai[so][0]) for so in sorted(bai)]}
            for lop in LOP for c, ten, bai, _tf, _tl in _danh_muc(lop) if bai]


def _doc(ten: str) -> str:
    return (TAI_LIEU / ten).read_text(encoding="utf-8").strip()


def ham_mau(loai: str) -> str:
    """Hàm mẫu đúng loại câu, cắt từ ham_mau.py (tệp này chạy được, có test)."""
    phan = re.split(r"(?m)^# -{20,}\n(?=# \d\) )", _doc("ham_mau.py").split("if __name__ ==")[0])
    theo_so = {int(p[2]): p for p in phan[1:]}
    return "\n\n".join("# " + "-" * 60 + "\n" + theo_so[i].strip() for i in _PHAN_MAU[loai])


def loi_nhan(ma_bai: str, loai: str) -> str:
    """Lời nhắn đầy đủ (chưa có đề bài; trình duyệt nối đề vào cuối). Sai mã -> ValueError."""
    m = re.fullmatch(r"(\d+)-(\d+)-(\d+)", ma_bai or "")
    if not m or loai not in LOAI_CAU or int(m.group(1)) not in LOP:
        raise ValueError("Chưa chọn đúng bài hoặc loại câu.")
    lop, chuong, so = map(int, m.groups())
    c = next((x for x in _danh_muc(lop) if x[0] == chuong and so in x[2]), None)
    if c is None:
        raise ValueError("Chưa chọn đúng bài hoặc loại câu.")
    _, ten_chuong, bai, tf, tl = c
    ten_bai, dong_bai = bai[so]
    if loai == "MC_SA":
        danh_muc = ["### Bài %d. %s" % (so, ten_bai)] + dong_bai
    else:                                      # Đúng/Sai, tự luận đặt ID theo CHƯƠNG: cần đơn vị kiến thức của cả chương
        danh_muc = []
        for s in sorted(bai):
            danh_muc += ["### Bài %d. %s" % (s, bai[s][0])]
            danh_muc += [d for d in bai[s][1] if d.startswith("- ") or (loai == "TL" and "_TL_" in d)]
        danh_muc += ["", "### %s đang có của chương" % LOAI_CAU[loai]] + ((tf if loai == "TF" else tl) or ["(chưa có)"])

    chi_dan = re.sub(r"(?s)TÀI LIỆU KÈM THEO.*?(?=CÁCH LÀM MỖI LẦN)",
                     "TÀI LIỆU nằm ngay trong tin nhắn này (đọc trước khi viết, làm đúng theo đó, không tự đặt quy tắc "
                     "mới): CHUẨN HÀM (chuan_ham_sinh.md), HÀM MẪU (ham_mau.py), DANH MỤC ID (danh_muc_ID) của phần "
                     "giáo viên đã chọn.\n\n", _doc("chi_dan_gem.md"))
    chi_dan = chi_dan.replace("(Gem thiếu tài liệu)", "(lời nhắn bị thiếu)")
    chuan = _doc("chuan_ham_sinh.md").replace('Tài liệu cho Gem "Soạn dạng". ', "")
    return "\n\n".join([
        chi_dan,
        "========== CHUẨN HÀM ==========\n" + chuan,
        "========== HÀM MẪU ==========\n```python\n" + ham_mau(loai) + "\n```",
        "========== DANH MỤC ID - Lớp %d, Chương %d. %s ==========\n%s" % (lop, chuong, ten_chuong, "\n".join(danh_muc)),
        "========== YÊU CẦU CỦA GIÁO VIÊN ==========\nLớp %d, Chương %d, Bài %d. %s. Loại câu cần viết: %s.\n"
        "Trả lời đúng khuôn: PHIẾU GỬI DUYỆT trong một khối, code Python trong một khối.\nĐề bài:"
        % (lop, chuong, so, ten_bai, LOAI_CAU[loai]),
    ]) + "\n"
