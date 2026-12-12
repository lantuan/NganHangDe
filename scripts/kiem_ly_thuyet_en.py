#!/usr/bin/env python3
"""Kiem ban dich tieng Anh cua ly thuyet (data/ly_thuyet_en/<tep>.txt) so voi ban Viet (data/ly_thuyet/<tep>.tex).
Moi tep Anh phai: cung SO KHOI, cung SO DONG moi khoi, moi dong cung chuoi cong thuc $...$ (dau thap phan ',' -> '.' duoc phep),
khong con chu co dau tieng Viet. Chay: python3 scripts/kiem_ly_thuyet_en.py [ten_tep ...]   (khong co tham so = kiem tat ca tep Anh)
Tra ve ma khac 0 neu co loi."""
import re
import sys
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(GOC))
from app.services import ly_thuyet_service as L  # noqa: E402

THU_MUC_EN = GOC / "data" / "ly_thuyet_en"
_DAU_VIET = re.compile(r"[àáạảãâầấậẩẫăằắặẳẵèéẹẻẽêềếệểễìíịỉĩòóọỏõôồốộổỗơờớợởỡùúụủũưừứựửữỳýỵỷỹđ]", re.I)
_TOAN = re.compile(r"\$\$.+?\$\$|\$.+?\$")


def doc_tep_en(duong: Path) -> list[tuple[str, list[str]]]:
    khoi: list[tuple[str, list[str]]] = []
    for dong in duong.read_text(encoding="utf-8").split("\n"):
        if dong.startswith("### "):
            khoi.append((dong[4:], []))
        elif khoi:
            khoi[-1][1].append(dong)
    if khoi and khoi[-1][1] and khoi[-1][1][-1] == "":
        khoi[-1][1].pop()                                  # dong trong cuoi tep do ghi them
    return khoi


def _chuan(m: str) -> str:
    m = re.sub(r"\\text\{[^}]*\}", "", m)
    m = m.replace("\\left", "").replace("\\right", "").replace(" ", "").replace("{,}", ",")
    return re.sub(r"(\d),(\d)", r"\1.\2", m)


def _toan(s: str) -> list[str]:
    return [_chuan(m) for m in _TOAN.findall(s)]


def _la_day_con(vi: list[str], en: list[str]) -> bool:
    """Moi cong thuc cua ban Viet phai co mat (theo thu tu) trong ban Anh; ban Anh duoc them $x$, $y$... don le."""
    it = iter(en)
    return all(any(x == y for y in it) for x in vi)


def kiem(ten: str) -> list[str]:
    loi = []
    co_so = ten.replace(".txt", "").replace(".tex", "")
    en = doc_tep_en(THU_MUC_EN / (co_so + ".txt"))
    vi = L.cac_khoi_cua_tep(co_so + ".tex")
    if len(en) != len(vi):
        return [f"{ten}: so khoi Anh {len(en)} != Viet {len(vi)}"]
    for i, ((te, de), (tv, dv)) in enumerate(zip(en, vi)):
        if _DAU_VIET.search(te):
            loi.append(f"{ten} khoi {i}: tieu de con chu Viet: {te}")
        if len(de) != len(dv):
            loi.append(f"{ten} khoi {i} ({te}): so dong Anh {len(de)} != Viet {len(dv)}")
            continue
        for j, (a, v) in enumerate(zip(de, dv)):
            if _DAU_VIET.search(a):
                loi.append(f"{ten} khoi {i} dong {j}: con chu Viet: {a[:70]}")
            if not _la_day_con(_toan(v), _toan(a)):
                loi.append(f"{ten} khoi {i} dong {j}: cong thuc khac:\n   VI {_toan(v)}\n   EN {_toan(a)}")
            if v.startswith("• ") != a.startswith("• "):
                loi.append(f"{ten} khoi {i} dong {j}: dau gach dau dong khac nhau")
    return loi


def main(argv):
    ten_tep = argv or sorted(p.name for p in THU_MUC_EN.glob("*.txt"))
    tong = 0
    for t in ten_tep:
        for l in kiem(t):
            print(l)
            tong += 1
    print(f"{len(ten_tep)} tep, {tong} loi")
    return 1 if tong else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
