# -*- coding: utf-8 -*-
"""Báo cáo các hàm sinh câu MC/SA/TF CHƯA có khóa lỗi (docs/31, bước D) và khóa lỗi chưa có trong data/ma_loi.

Cách dùng:  python3 scripts/bao_cao_khoa_loi.py L10_C4
Tĩnh: đọc mã nguồn data/python_bank/toan<lop>/<chương>.py, không chạy hàm sinh câu.
 - hàm MC/SA (tên có _MC_ hoặc _SA_) cần có loi( / gan_loi( hoặc gọi hàm phụ có dùng chúng;
 - hàm TF cần gan_loi(.
Khóa gặp trong mã (chuỗi HOA_HOA trong loi("...")/("..","KHOA")) mà chưa có trong data/ma_loi/<chương>.json -> báo.
"""
import ast
import json
import re
import sys
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent


def main(chuong: str):
    lop = chuong.split("_")[0][1:]
    nguon = GOC / "data" / "python_bank" / f"toan{lop}" / f"{chuong}.py"
    text = nguon.read_text(encoding="utf-8")
    cay = ast.parse(text)
    ham = {n.name: n for n in cay.body if isinstance(n, ast.FunctionDef)}
    dong = text.splitlines()

    def doan(n):
        return "\n".join(dong[n.lineno - 1:n.end_lineno])

    bang = GOC / "data" / "ma_loi" / f"{chuong}.json"
    da_khai_bao = set()
    if bang.exists():
        for k, v in json.loads(bang.read_text(encoding="utf-8")).items():
            if not k.startswith("_"):
                da_khai_bao |= set(v.get("ma", {}))
    mau_khoa = "|".join(sorted(k for k in da_khai_bao if k not in ("00", "99"))) or "(?!)"

    def dung_khoa(n, thay=None, sau=0):
        """Hàm có dùng loi(/gan_loi(/_c4_nhieu( hoặc gọi (trực tiếp) hàm phụ _xxx có dùng chúng."""
        s = doan(n)
        if re.search(r"\b(loi|gan_loi|y_sai|y_dung)\(|, (%s)\)" % mau_khoa, s):
            return True
        if sau >= 2:
            return False
        for g in re.findall(r"\b(_[A-Za-z0-9_]+)\(", s):
            if g in ham and g != n.name and dung_khoa(ham[g], sau=sau + 1):
                return True
        return False

    loai_ham = [(t, n) for t, n in ham.items() if re.match(r"L\d+_C\d+.*_(MC|SA|TF)_", t) or re.match(r"L\d+_C\d+_TF_", t)]
    co, chua = [], []
    for t, n in loai_ham:
        (co if dung_khoa(n) else chua).append(t)

    khoa_trong_ma = set(re.findall(r"\bloi\((\d+),", text)) | set(re.findall(r"\"(\d{2})\"\)", text))
    print(f"{chuong}: {len(loai_ham)} hàm MC/SA/TF - CÓ khóa lỗi: {len(co)}, CHƯA: {len(chua)}")
    if co:
        print("  Có khóa:", ", ".join(sorted(co)))
    # CLAUDE THEM 02/12/2026: khóa số 1..98 so theo giá trị (mã đơn vị ghi "01"); 98 là mã chung trong _meta.ma_chung
    chung = set()
    if bang.exists():
        chung = set(((json.loads(bang.read_text(encoding="utf-8")).get("_meta") or {}).get("ma_chung") or {}))
    khai = {int(x) for x in da_khai_bao if x.isdigit()} | {int(x) for x in chung if x.isdigit()}
    thieu = sorted((k for k in khoa_trong_ma if (int(k) not in khai if k.isdigit() else k not in da_khai_bao)),
                   key=lambda x: (not x.isdigit(), int(x) if x.isdigit() else 0, x))
    if thieu and da_khai_bao:
        print("  Khóa dùng trong mã nhưng chưa có trong data/ma_loi:", ", ".join(thieu))
    print("  CHƯA có khóa:")
    for t in sorted(chua):
        print("   -", t)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "L10_C4")
