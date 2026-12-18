"""Cai goi 'Quan tri' (18/12/2026). Chay o thu muc goc NganHangDe:  python3 goi_quan_tri/ap_dung.py
- Chep 4 tep moi/thay the (co .bak_quan_tri neu tep da co).
- Sua deps.py, main.py, teacher.py bang diff (git apply). Chay lai lan 2 thi bo qua phan da sua.
- Sua docs (CHANGELOG + docs/21) bang diff; loi thi chi bao, khong dung."""
import shutil, subprocess, sys
from pathlib import Path
Q = Path(__file__).resolve().parent; R = Path.cwd()
if not (R / "app" / "routers").is_dir():
    sys.exit("Chay o thu muc goc NganHangDe.")
for rel in ["app/routers/quan_tri.py", "app/templates/teacher/lop.html", "app/templates/teacher/lop_hoc_sinh.html",
            "tests/test_quan_tri.py", "scripts/sql/2026_12_18_quan_tri.sql"]:
    d = R / rel
    d.parent.mkdir(parents=True, exist_ok=True)
    if d.exists():
        shutil.copy2(d, str(d) + ".bak_quan_tri")
    shutil.copy2(Q / rel, d)
    print("  da chep:", rel)
for ten, bat_buoc in [("code_quan_tri.diff", True), ("docs_quan_tri.diff", False)]:
    kiem = subprocess.run(["git", "apply", "--check", str(Q / ten)], cwd=R, capture_output=True, text=True)
    if kiem.returncode == 0:
        subprocess.run(["git", "apply", str(Q / ten)], cwd=R, check=True)
        print("  da sua bang", ten)
    else:
        daco = subprocess.run(["git", "apply", "--check", "-R", str(Q / ten)], cwd=R, capture_output=True, text=True)
        if daco.returncode == 0:
            print("  da ap dung truoc do:", ten)
        else:
            print(("LOI " if bat_buoc else "CANH BAO ") + ten + ": khong khop file hien tai ->\n" + kiem.stderr)
            if bat_buoc:
                sys.exit(1)
print("XONG. Buoc tiep: (1) chay SQL scripts/sql/2026_12_18_quan_tri.sql tren Supabase  (2) bash scripts/day.sh web  (3) dang xuat/dang nhap lai, vao /gv/lop")
