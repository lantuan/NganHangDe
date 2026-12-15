#!/usr/bin/env python3
"""Cai goi 2: Lop -> Phan tich hoc sinh. Chay o thu muc goc NganHangDe:  python3 goi_phan_tich_hs/ap_dung.py
(can da cai goi 1 truoc). Xong:  bash scripts/day.sh web.   Tep bi ghi de duoc sao luu .bak_goi2. Khong dung toi GitHub / VPS."""
import shutil, sys
from pathlib import Path
Q = Path(__file__).resolve().parent
R = Path.cwd()
if not (R / "app" / "routers").is_dir():
    sys.exit("Hay chay o thu muc goc NganHangDe (noi co thu muc app/).")
pt = R / "app/templates/teacher/phan_tich_lop.html"
if not pt.exists():
    sys.exit("Chua co goi 1 (thieu phan_tich_lop.html). Cai goi_phan_tich_lop truoc.")
for rel in ["app/routers/phan_tich.py", "app/services/phan_tich_hs_service.py", "app/templates/teacher/phan_tich_hs.html"]:
    d = R / rel
    if d.exists():
        shutil.copy2(d, str(d) + ".bak_goi2")
    d.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(Q / rel, d)
    print("  da cai:", rel)
h = R / "app/services/history_service.py"
txt = h.read_text(encoding="utf-8")
if "def lay_lich_su_day_du" in txt:
    print("  history_service.py: da co ham moi, bo qua")
else:
    shutil.copy2(h, str(h) + ".bak_goi2")
    h.write_text(txt.rstrip("\n") + "\n" + (Q / "history_them.txt").read_text(encoding="utf-8"), encoding="utf-8")
    print("  da them 3 ham vao app/services/history_service.py")
print("XONG. Tiep theo:  bash scripts/day.sh web")
