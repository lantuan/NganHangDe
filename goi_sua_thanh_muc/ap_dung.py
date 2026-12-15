import shutil, sys
from pathlib import Path
Q = Path(__file__).resolve().parent; R = Path.cwd()
if not (R / "app" / "routers").is_dir():
    sys.exit("Chay o thu muc goc NganHangDe.")
for rel in ["app/templates/teacher/_base_gv.html", "app/templates/teacher/lop.html"]:
    d = R / rel
    if d.exists():
        shutil.copy2(d, str(d) + ".bak_goi2b")
    shutil.copy2(Q / rel, d)
    print("  da cai:", rel)
print("XONG. Tiep theo:  bash scripts/day.sh web   roi bam Cmd+Shift+R tren trinh duyet")
