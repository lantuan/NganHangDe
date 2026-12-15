import shutil, sys
from pathlib import Path
Q = Path(__file__).resolve().parent; R = Path.cwd()
if not (R / "app" / "routers").is_dir():
    sys.exit("Chay o thu muc goc NganHangDe.")
for rel in ["app/templates/teacher/phan_tich_lop.html", "app/templates/teacher/phan_tich_hs.html"]:
    d = R / rel
    if d.exists():
        shutil.copy2(d, str(d) + ".bak_mau")
    shutil.copy2(Q / rel, d)
    print("  da cai:", rel)
print("XONG. Tiep theo:  bash scripts/day.sh web   roi bam Cmd+Shift+R tren trinh duyet")
