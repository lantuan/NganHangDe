"""
Mã học sinh dùng trong file Excel - CLAUDE THEM 15/12/2026, cô Lan duyệt lại.
Mã = <khối><lớp>_<STT theo danh sách lớp>, ví dụ 10C3B_03. STT lấy từ tên đăng nhập kiểu "03_nguyenvana_c3b@gmail.com"
(do scripts/tao_tai_khoan_lop.py tạo, STT đúng danh sách lớp). Tài khoản cũ không theo kiểu này thì giữ họ tên, không đoán.
"""
import re
import time

from app.core.supabase import supabase_admin as supabase

_RE = re.compile(r"^(\d{1,3})_[^@]*@")
_cache = {"t": 0.0, "email": {}}


def _bang_email() -> dict:
    if time.time() - _cache["t"] < 300 and _cache["email"]:
        return _cache["email"]
    kq, trang = {}, 1
    try:
        while True:
            us = supabase.auth.admin.list_users(page=trang, per_page=200)
            us = us if isinstance(us, list) else getattr(us, "users", [])
            for u in us:
                kq[str(u.id)] = (u.email or "").lower()
            if len(us) < 200:
                break
            trang += 1
        _cache.update(t=time.time(), email=kq)
    except Exception as e:
        print("LOI LAY EMAIL DE TAO MA HOC SINH:", e)
    return _cache["email"]


def ma_cua(student_id: str, khoi: str = "", lop: str = "") -> str | None:
    m = _RE.match(_bang_email().get(str(student_id), ""))
    if not m:
        return None
    return f"{khoi or ''}{(lop or '').upper()}_{int(m.group(1)):02d}"


def bang_ma(hoc_sinh: list[dict], khoi: str = "", lop: str = "") -> dict:
    """hoc_sinh: list có 'student_id' và 'ho_ten' -> {ho_ten: mã} (chỉ những em có mã)."""
    kq = {}
    for h in hoc_sinh:
        c = ma_cua(h.get("student_id") or h.get("id"), khoi, lop)
        if c:
            kq[h["ho_ten"]] = c
    return kq
