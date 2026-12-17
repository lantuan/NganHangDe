"""
"Luyện tập tiếp" (bước 5 quy trình học tập, docs/31) - CLAUDE THEM 02/12/2026, cô Lan duyệt lại.

Học sinh vừa kiểm tra một chương, bấm "Luyện tập tiếp": đề sinh từ PHỔ KIẾN THỨC SAI của em trong CHÍNH chương đó.
Toàn bộ bằng quy tắc cố định (phan_tich_service.ke_hoach_luyen_tap) rồi chọn hàm sinh có thật trong ngân hàng:
  - chỉ lấy câu MC/SA (tự chấm được), đúng đơn vị + mức kế hoạch cần;
  - ưu tiên dạng (bai_bo_tro trong data/ma_loi) sinh ra đúng phương án nhiễu ứng với mã lỗi em hay mắc;
  - tránh dạng em vừa làm ở các lần gần nhất (da_lam), hết lựa chọn mới dùng lại;
  - đơn vị thiếu câu ở mức cần thì hạ xuống mức thấp hơn / đơn vị yếu khác (vẫn đủ số câu nếu ngân hàng còn).
Trả danh_sach_id đúng khuôn select_questions (generator_id, chuong_so, loai_cau, muc_do, loai, dang).
"""
import random
import re

from app.services import phan_tich_service
from app.services.mapping_service import PYTHON_BANK_DIR, load_mapping, phan_loai_cau

_MUC_HA_DAN = {"VDC": ["VDC", "VD", "TH", "NB"], "VD": ["VD", "TH", "NB"], "TH": ["TH", "NB"], "NB": ["NB"]}
_RE_HAM = re.compile(r"^def (L\d+_[A-Za-z0-9_]+?)_\d{2}\s*\(", re.M)


def _ham_co_san(lop: int, chuong_so: int) -> set[str]:
    f = PYTHON_BANK_DIR / f"toan{lop}" / f"L{lop}_C{chuong_so}.py"
    return set(_RE_HAM.findall(f.read_text(encoding="utf-8"))) if f.exists() else set()


def _bai_uu_tien(ma_loi_list: list[str]) -> set[str]:
    """Các ID dạng (bai_bo_tro) sinh phương án nhiễu ứng với những mã lỗi này."""
    kq = set()
    for ma in ma_loi_list:
        m = phan_tich_service.tra_ma_loi(ma)
        if m:
            kq |= set(m.get("bai_bo_tro") or [])
    return kq


def chon_cau_luyen_tap(lop: int, chuong_so: int, ke_hoach: list[dict], da_lam: set[str] | None = None,
                       rng: random.Random | None = None) -> list[dict]:
    """ke_hoach: kết quả phan_tich_service.ke_hoach_luyen_tap. da_lam: tập ID dạng (mapping id) đã làm gần đây."""
    rng = rng or random
    da_lam = set(da_lam or ())
    mapping = [it for it in load_mapping(lop, chuong_so) if phan_loai_cau(it) in ("trac_nghiem", "tra_loi_ngan")]
    co_ham = _ham_co_san(lop, chuong_so)
    mapping = [it for it in mapping if it["id"] in co_ham]
    ket_qua, da_chon = [], set()

    def ung_vien(don_vi, muc):
        out = []
        for it in mapping:
            cur = re.sub(r"_(?:MC|SA|TL)_[A-Z]$", "", it["id"])
            t = phan_tich_service.tach_ma_nang_luc(cur)
            if t and t[0] == don_vi and t[1] == muc:
                out.append(it)
        return out

    for muc_kh in ke_hoach:
        uu_tien = _bai_uu_tien(muc_kh.get("ma_loi_uu_tien") or [])
        can = muc_kh["so_cau"]
        for muc in _MUC_HA_DAN.get(muc_kh["muc"], ["NB"]):
            if can <= 0:
                break
            ds = [it for it in ung_vien(muc_kh["don_vi"], muc) if it["id"] not in da_chon]
            moi = [it for it in ds if it["id"] not in da_lam]
            for nhom in ([it for it in moi if it["id"] in uu_tien], [it for it in moi if it["id"] not in uu_tien],
                         [it for it in ds if it["id"] in da_lam]):          # cuối cùng mới lặp lại dạng đã làm
                rng.shuffle(nhom)
                for it in nhom:
                    if can <= 0:
                        break
                    ket_qua.append({"generator_id": it["id"], "chuong_so": chuong_so, "loai_cau": phan_loai_cau(it),
                                    "muc_do": it["muc_do"], "loai": it.get("Loai"), "dang": it.get("Dang")})
                    da_chon.add(it["id"])
                    can -= 1
    # BÙ CÂU THIẾU (16/12/2026, cô Lan: đề luyện tập 20 câu cho đủ để đánh giá): đơn vị yếu có ít dạng trong ngân hàng
    # thì kế hoạch không đủ số câu. Lấy thêm dạng CHƯA CHỌN trong cùng chương: đơn vị có trong kế hoạch trước, dạng chưa
    # làm gần đây trước, mức thấp trước. Hết dạng thì thôi (không lặp lại một dạng trong cùng đề).
    thieu = sum(k["so_cau"] for k in ke_hoach) - len(ket_qua)
    if thieu > 0:
        trong_kh = {k["don_vi"] for k in ke_hoach}
        thu_tu_muc = {"NB": 0, "TH": 1, "VD": 2, "VDC": 3}
        con_lai = []
        for it in mapping:
            if it["id"] in da_chon:
                continue
            t = phan_tich_service.tach_ma_nang_luc(re.sub(r"_(?:MC|SA|TL)_[A-Z]$", "", it["id"]))
            if not t:
                continue
            con_lai.append(((0 if t[0] in trong_kh else 1, 1 if it["id"] in da_lam else 0, thu_tu_muc.get(t[1], 4)), it))
        rng.shuffle(con_lai)
        con_lai.sort(key=lambda x: x[0])
        for _, it in con_lai[:thieu]:
            ket_qua.append({"generator_id": it["id"], "chuong_so": chuong_so, "loai_cau": phan_loai_cau(it),
                            "muc_do": it["muc_do"], "loai": it.get("Loai"), "dang": it.get("Dang")})
            da_chon.add(it["id"])
    # Xếp theo PHẦN của đề (trắc nghiệm trước, trả lời ngắn sau) như đề thật; sort ổn định nên thứ tự các đơn vị giữ nguyên.
    # CLAUDE THEM 12/12/2026 - cô Lan duyệt lại (trước đây phần III có thể đứng trước phần I).
    thu_tu_phan = {"trac_nghiem": 0, "dung_sai": 1, "tra_loi_ngan": 2}
    ket_qua.sort(key=lambda c: thu_tu_phan.get(c["loai_cau"], 3))
    return ket_qua
