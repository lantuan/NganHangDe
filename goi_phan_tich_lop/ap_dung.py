#!/usr/bin/env python3
"""Cai goi 1: menu moi (Ra de / Lop / Giao vien) + Lop -> Phan tich lop (4 buoc, bang ma loi, dinh huong ra de).
Chay tu thu muc goc repo:  python3 goi_phan_tich_lop/ap_dung.py   (xong thi:  bash scripts/day.sh web)
Moi tep bi ghi de duoc sao luu thanh <tep>.bak_goi1. Khong dung toi GitHub / VPS."""
import hashlib, shutil, sys
from pathlib import Path
GOC = {
 "app/services/danh_gia_service.py": "8e482b9e3d2047be9a5a91bf9e635400",
 "app/routers/phan_tich.py": "0c37b328412657730e08d3d211affa48",
 "app/templates/teacher/_base_gv.html": "563274954e0c491293ce2bd307b97954"
}
QUA = Path(__file__).resolve().parent
REPO = Path.cwd()
if not (REPO / "app" / "routers").is_dir():
    sys.exit("Hay chay lenh nay o thu muc goc NganHangDe (noi co thu muc app/).")
tep = [p for p in QUA.rglob("*") if p.is_file() and p.name != "ap_dung.py" and "app" in p.relative_to(QUA).parts[:1]]
for p in sorted(tep):
    rel = p.relative_to(QUA)
    dich = REPO / rel
    if dich.exists():
        h = hashlib.md5(dich.read_bytes()).hexdigest()
        if str(rel) in GOC and h != GOC[str(rel)]:
            print(f"  LUU Y: {rel} tren may khac ban goc khi toi lam (chi da sua tep nay?). Ban cu luu o .bak_goi1, kiem tra lai neu can.")
        shutil.copy2(dich, dich.with_name(dich.name + ".bak_goi1"))
    dich.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(p, dich)
    print("  da cai:", rel)
print("XONG. Tiep theo:  bash scripts/day.sh web")
