#!/usr/bin/env python3
"""CHI DOC (khong sua, khong xoa gi): kiem tra lop 10C3B tren Supabase - ten trung, so bai da luu.
Chay o thu muc goc du an:  python3 scripts/kiem_tra_lop.py
In ra man hinh VA ghi file data/chan_doan/lop_10C3B/kiem_tra_lop.txt (thu muc nay da bi .gitignore chan).
KHONG in mat khau, KHONG in khoa."""
import sys
from collections import Counter, defaultdict
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))
from app.core.supabase import supabase_admin as sb   # noqa: E402

KHOI, LOP = "10", "C3B"
out = []
def p(*a):
    s = " ".join(str(x) for x in a); print(s); out.append(s)

# 1) email theo id
email = {}
trang = 1
while True:
    us = sb.auth.admin.list_users(page=trang, per_page=200)
    if not us: break
    for u in us: email[u.id] = (u.email or "", str(getattr(u, "created_at", ""))[:16])
    if len(us) < 200: break
    trang += 1

# 2) ho so cua lop
hs = sb.table("profiles").select("*").eq("khoi", KHOI).eq("lop", LOP).execute().data or []
ids = {h["id"] for h in hs}

# 3) exam_history: dem theo hoc sinh
rows, tu = [], 0
while True:
    t = sb.table("exam_history").select("student_id, diem, created_at, de_thi_id, bai_giao_id").order("created_at", desc=True).range(tu, tu + 999).execute().data or []
    rows += t
    if len(t) < 1000: break
    tu += 1000
dem = Counter(r["student_id"] for r in rows)

p(f"Tong so dong exam_history trong DB: {len(rows)}; moi nhat: {(rows[0]['created_at'] if rows else '-')[:16]}; cu nhat: {(rows[-1]['created_at'] if rows else '-')[:16]}")
p(f"Dong exam_history cua hoc sinh lop {KHOI}{LOP}: {sum(dem[i] for i in ids)}")
p(f"Dong exam_history cua hoc sinh KHONG con trong profiles: {sum(v for k, v in dem.items() if k not in email)}")
p(f"So ho so lop {KHOI}{LOP}: {len(hs)}")
p("")
theo_ten = defaultdict(list)
for h in hs: theo_ten[(h.get("ho_ten") or "").strip().lower()].append(h)
p("STT | ho_ten | email | ngay tao tk | vai_tro | so bai | ghi chu")
for i, h in enumerate(sorted(hs, key=lambda h: ((h.get("ho_ten") or "").split() or [""])[-1:]), 1):
    e, ct = email.get(h["id"], ("(khong co email)", ""))
    moi = e.endswith("_c3b@gmail.com")
    gc = []
    if len(theo_ten[(h.get("ho_ten") or "").strip().lower()]) > 1: gc.append("TRUNG TEN")
    gc.append("tk moi (script)" if moi else "tk cu/tu dang ky")
    p(f"{i:>2} | {h.get('ho_ten')} | {e} | {ct} | {h.get('vai_tro')} | {dem.get(h['id'], 0)} | {', '.join(gc)}")
f = BASE_DIR / "data" / "chan_doan" / "lop_10C3B" / "kiem_tra_lop.txt"
f.write_text("\n".join(out), encoding="utf-8")
print(f"\nDa ghi: {f}")
