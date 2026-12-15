#!/usr/bin/env python3
"""Chuyen cac tai khoan CU (hoc sinh tu dang ky truoc day) ra khoi lop 10C3B de bang thong ke khong con ten trung.
KHONG xoa tai khoan, KHONG xoa bai da lam: chi doi lop sang "Tu do" (lop co san trong he thong). Co the hoan tac.
  python3 scripts/chuyen_tk_cu.py              # chi XEM se chuyen tai khoan nao
  python3 scripts/chuyen_tk_cu.py --run        # chuyen that (ghi san file sao luu)
  python3 scripts/chuyen_tk_cu.py --hoan-tac   # tra ve lop 10C3B tu file sao luu
Tai khoan MOI = email ket thuc bang _c3b@gmail.com (do tao_tai_khoan_lop.py tao). Moi thu con lai trong 10C3B la tai khoan cu.
Khong in mat khau."""
import csv, sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))
from app.core.supabase import supabase_admin as sb   # noqa: E402

KHOI, LOP, LOP_CU = "10", "C3B", "Tự do"
SAO_LUU = BASE_DIR / "data" / "chan_doan" / "lop_10C3B" / "tai_khoan_cu_da_chuyen.csv"
chay, hoan_tac = "--run" in sys.argv, "--hoan-tac" in sys.argv

if hoan_tac:
    if not SAO_LUU.exists():
        sys.exit("Khong co file sao luu: " + str(SAO_LUU))
    with open(SAO_LUU, encoding="utf-8-sig") as f:
        ds = list(csv.DictReader(f))
    for r in ds:
        sb.table("profiles").update({"khoi": KHOI, "lop": LOP}).eq("id", r["user_id"]).execute()
        print("TRA VE", r["ho_ten"], r["email"])
    sys.exit(f"Da tra {len(ds)} tai khoan ve lop {KHOI}{LOP}.")

email, trang = {}, 1
while True:
    us = sb.auth.admin.list_users(page=trang, per_page=200)
    if not us: break
    for u in us: email[u.id] = u.email or ""
    if len(us) < 200: break
    trang += 1
hs = sb.table("profiles").select("id, ho_ten, khoi, lop").eq("khoi", KHOI).eq("lop", LOP).execute().data or []
cu = [h for h in hs if not email.get(h["id"], "").endswith("_c3b@gmail.com")]
moi = len(hs) - len(cu)

dem = {}
tu = 0
while True:
    t = sb.table("exam_history").select("student_id").range(tu, tu + 999).execute().data or []
    for r in t: dem[r["student_id"]] = dem.get(r["student_id"], 0) + 1
    if len(t) < 1000: break
    tu += 1000

print(f"Lop {KHOI}{LOP}: {len(hs)} ho so = {moi} tai khoan moi + {len(cu)} tai khoan cu.\n")
for h in sorted(cu, key=lambda h: h.get("ho_ten") or ""):
    print(f"  {h.get('ho_ten')} | {email.get(h['id'], '?')} | {dem.get(h['id'], 0)} bai")
if moi != 35:
    print(f"\nCANH BAO: so tai khoan moi la {moi}, khong phai 35. DUNG, khong chuyen. Gui toi ket qua nay.")
    sys.exit(1)
if not chay:
    sys.exit(f"\nChua doi gi. Them --run de chuyen {len(cu)} tai khoan cu sang lop \"{LOP_CU}\" (khong mat bai da lam).")

with open(SAO_LUU, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["user_id", "ho_ten", "email", "khoi", "lop"])
    for h in cu: w.writerow([h["id"], h.get("ho_ten"), email.get(h["id"], ""), KHOI, LOP])
for h in cu:
    sb.table("profiles").update({"lop": LOP_CU}).eq("id", h["id"]).execute()
print(f"\nDa chuyen {len(cu)} tai khoan cu sang lop \"{LOP_CU}\". Sao luu: {SAO_LUU}")
print("Hoan tac neu can:  python3 scripts/chuyen_tk_cu.py --hoan-tac")
