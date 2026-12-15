import shutil, sys
from pathlib import Path
Q = Path(__file__).resolve().parent; R = Path.cwd()
if not (R / "app" / "routers").is_dir():
    sys.exit("Chay o thu muc goc NganHangDe.")
d = R / "app/templates/teacher/khu_lam_viec.html"
shutil.copy2(d, str(d) + ".bak_goi1b")
shutil.copy2(Q / "app/templates/teacher/khu_lam_viec.html", d)
print("XONG. Tiep theo:  bash scripts/day.sh web")
