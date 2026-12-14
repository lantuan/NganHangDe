#!/usr/bin/env python3
"""
Tạo tài khoản học sinh cho cả lớp từ file Excel danh sách (K12online).

Đặt tại scripts/. Đọc data/chan_doan/lop_10C3B/DanhSachHocSinh.xlsx
(cần .env có khóa service_role). Chạy từ thư mục gốc NganHangDe:
    python3 scripts/tao_tai_khoan_lop.py            # xem trước, KHÔNG tạo
    python3 scripts/tao_tai_khoan_lop.py --run      # tạo thật
    python3 scripts/tao_tai_khoan_lop.py --run --dong-bo-mk  # đặt lại mật khẩu theo CSV đã sửa
    python3 scripts/tao_tai_khoan_lop.py --run --mk-chung='Abc@123'  # một mật khẩu chung cho cả lớp

Quy ước: tên đăng nhập  = STT(2 chữ số)_hovatenkhongdau_c3b (chữ thường)   vd 01_nguyenngophuonganh_c3b
         email (riêng)  = tên đăng nhập + @gmail.com
Kết quả: data/chan_doan/lop_10C3B/tai_khoan_10C3B.csv (họ tên, email, mật khẩu) -> đưa cho học sinh.
Chạy lại nhiều lần an toàn: tài khoản đã có thì bỏ qua, giữ nguyên mật khẩu cũ.
"""
import csv, os, re, secrets, sys, unicodedata
from pathlib import Path
import openpyxl

BASE_DIR = Path(__file__).resolve().parent.parent      # thư mục gốc NganHangDe
sys.path.insert(0, str(BASE_DIR))                      # để import được app.*
DIR = BASE_DIR / "data" / "chan_doan" / "lop_10C3B"    # nơi để file lớp 10C3B

KHOI, LOP, SUFFIX = "10", "C3B", "C3B"
OUT = DIR / "tai_khoan_10C3B.csv"


def khong_dau(s: str) -> str:
    s = s.replace("đ", "d").replace("Đ", "D")
    return "".join(c for c in unicodedata.normalize("NFD", s)
                   if unicodedata.category(c) != "Mn")


def ten_dang_nhap(stt: int, ho_ten: str) -> str:
    ten = "".join(w.capitalize() for w in re.split(r"\s+", khong_dau(ho_ten).strip()))
    return f"{stt:02d}_{ten}_{SUFFIX}".lower()   # chữ thường, trùng phần trước @ của email


def mat_khau() -> str:
    # 8 ký tự, bỏ các ký tự dễ nhầm (0/O, 1/l/I)
    kt = "abcdefghjkmnpqrstuvwxyzABCDEFGHJKLMNPQRSTUVWXYZ23456789"
    return "".join(secrets.choice(kt) for _ in range(8))


def doc_danh_sach(path):
    ws = openpyxl.load_workbook(path).active
    ds = []
    for r in ws.iter_rows(min_row=2, values_only=True):
        if r[0] is None or not r[1]:
            continue
        ds.append({"stt": int(r[0]), "ho_ten": str(r[1]).strip(),
                   "ngay_sinh": str(r[3] or "").strip(), "k12": r[2]})
    for h in ds:
        h["ten_dn"] = ten_dang_nhap(h["stt"], h["ho_ten"])
        h["email"] = h["ten_dn"] + "@gmail.com"
    return ds


def doc_cu():
    if not os.path.exists(OUT):
        return {}
    with open(OUT, encoding="utf-8-sig") as f:
        return {r["email"]: r for r in csv.DictReader(f)}


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    path = args[0] if args else DIR / "DanhSachHocSinh.xlsx"
    chay = "--run" in sys.argv
    dong_bo = "--dong-bo-mk" in sys.argv   # đặt lại mật khẩu trên Supabase theo file CSV
    chung = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--mk-chung=")), "")
    dong_bo = dong_bo or bool(chung)       # --mk-chung="..." : đặt MỘT mật khẩu chung cho cả lớp
    ds = doc_danh_sach(path)
    cu = doc_cu()
    if not chay:
        for h in ds:
            print(f'{h["stt"]:>2}  {h["ho_ten"]:<26} {h["email"]}')
        print(f"\n{len(ds)} học sinh. Thêm --run để tạo thật.")
        return

    from app.core.supabase import supabase_admin
    # email -> id của các tài khoản đã tồn tại
    da_co, trang = {}, 1
    while True:
        us = supabase_admin.auth.admin.list_users(page=trang, per_page=200)
        if not us:
            break
        for u in us:
            da_co[(u.email or "").lower()] = u.id
        if len(us) < 200:
            break
        trang += 1

    ket_qua = []
    for h in ds:
        e = h["email"]
        mk = chung or cu.get(e, {}).get("mat_khau", "")
        if e in da_co:
            uid, moi = da_co[e], False
            if dong_bo and mk and mk != "(đã có từ trước)":
                supabase_admin.auth.admin.update_user_by_id(uid, {"password": mk})
                print("ĐỔI MK  ", e)
        else:
            mk = mk or mat_khau()
            u = supabase_admin.auth.admin.create_user({
                "email": e, "password": mk,
                "email_confirm": True,          # không gửi mail xác nhận
                "user_metadata": {"fullname": h["ho_ten"], "vai_tro": "hoc_sinh"},
            })
            uid, moi = u.user.id, True
        # ghi hồ sơ (trigger handle_new_user đã tạo dòng, ở đây chỉnh cho chắc)
        supabase_admin.table("profiles").update({
            "ho_ten": h["ho_ten"], "vai_tro": "hoc_sinh",
            "khoi": KHOI, "lop": LOP,
        }).eq("id", uid).execute()
        ket_qua.append({"stt": h["stt"], "ho_ten": h["ho_ten"],
                        "ngay_sinh": h["ngay_sinh"], "email": e,
                        "mat_khau": mk if mk else "(đã có từ trước)",
                        "user_id": uid})
        print(("TẠO MỚI " if moi else "ĐÃ CÓ   "), e)

    with open(OUT, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(ket_qua[0].keys()))
        w.writeheader(); w.writerows(ket_qua)
    print(f"\nXong {len(ket_qua)} tài khoản -> {OUT}")


if __name__ == "__main__":
    main()
