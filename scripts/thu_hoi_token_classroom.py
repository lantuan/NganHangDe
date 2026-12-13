#!/usr/bin/env python3
"""Thu hoi (revoke) moi refresh_token Google Classroom dang luu trong database.

Dung khi khong tim thay ung dung trong myaccount.google.com/connections, hoac
khi can coi token cu la da lo (xem docs/22_BAO_MAT_RLS.md muc 4).

Mac dinh CHI DEM (khong thu hoi gi). Them --thu-hoi de thu hoi that:
  1. Goi https://oauth2.googleapis.com/revoke cho tung token (token cu het hieu luc ngay).
  2. Xoa dong token do khoi database (token da chet, giao vien ket noi lai la co token moi).

Khong in token ra man hinh. Chay o thu muc goc project tren VPS:
  venv/bin/python3 scripts/thu_hoi_token_classroom.py            # xem truoc
  venv/bin/python3 scripts/thu_hoi_token_classroom.py --thu-hoi  # thu hoi that
"""
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from app.core.supabase import supabase_admin as supabase  # noqa: E402  (service_role)

REVOKE_URL = "https://oauth2.googleapis.com/revoke"


def thu_hoi(token: str) -> str:
    """Tra ve 'ok' neu Google thu hoi duoc, 'da_het' neu token da het han/da bi thu hoi, 'loi: ...' neu khac."""
    data = urllib.parse.urlencode({"token": token}).encode()
    req = urllib.request.Request(REVOKE_URL, data=data, headers={"Content-Type": "application/x-www-form-urlencoded"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return "ok" if r.status == 200 else f"loi: HTTP {r.status}"
    except urllib.error.HTTPError as e:
        # 400 invalid_token: token da het han hoac da bi thu hoi truoc do
        return "da_het" if e.code == 400 else f"loi: HTTP {e.code}"
    except Exception as e:  # mang, DNS...
        return f"loi: {type(e).__name__}"


def main():
    that = "--thu-hoi" in sys.argv
    dong = []
    try:
        for r in supabase.table("classroom_oauth_gv").select("user_id,refresh_token,email_google").execute().data or []:
            dong.append(("classroom_oauth_gv", "user_id", r["user_id"], r.get("refresh_token"), r.get("email_google")))
    except Exception as e:
        print("Khong doc duoc classroom_oauth_gv:", type(e).__name__)
    try:
        for r in supabase.table("classroom_oauth").select("id,refresh_token").execute().data or []:
            dong.append(("classroom_oauth", "id", r["id"], r.get("refresh_token"), None))
    except Exception as e:
        print("Khong doc duoc classroom_oauth:", type(e).__name__)

    co_token = [d for d in dong if d[3]]
    print(f"[{'THU HOI THAT' if that else 'XEM TRUOC - chua thu hoi'}] {len(co_token)} token trong database")
    loi = 0
    for bang, cot, gia_tri, token, email in co_token:
        nhan = f"{bang} {cot}={gia_tri}" + (f" ({email})" if email else "")
        if not that:
            print("  -", nhan)
            continue
        kq = thu_hoi(token)
        print("  -", nhan, "->", kq)
        if kq in ("ok", "da_het"):
            supabase.table(bang).delete().eq(cot, gia_tri).execute()
        else:
            loi += 1
    if that:
        print("Xong." if not loi else f"Con {loi} token chua thu hoi duoc - chay lai sau.")
        print("Giao vien vao /gv/classroom/connect de cap quyen lai.")


if __name__ == "__main__":
    main()
