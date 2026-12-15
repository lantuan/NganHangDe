# Chép biểu đồ + bảng màu mới vào repo (có sao lưu .bak)
import os, shutil, time
goc = os.path.dirname(os.path.abspath(__file__))
dich = os.getcwd()
t = time.strftime("%Y%m%d_%H%M%S")
for dg, _, fs in os.walk(goc):
    for f in fs:
        if f == "ap_dung.py": continue
        src = os.path.join(dg, f); rel = os.path.relpath(src, goc); dst = os.path.join(dich, rel)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        if os.path.exists(dst): shutil.copy2(dst, dst + ".bak_" + t)
        shutil.copy2(src, dst); print("OK", rel)

# Kiểm tra đã chép đúng bản mới chưa
kt = {"app/services/danh_gia_service.py": "phuong_an", "app/services/xuat_excel_service.py": "class _Trang", "app/routers/phan_tich.py": "xuat_excel_lop",
      "app/templates/teacher/phan_tich_hs.html": "bangChuong", "app/templates/teacher/phan_tich_lop.html": "xuatExcel"}
ok = True
for f, k in kt.items():
    co = k in open(os.path.join(dich, f), encoding="utf-8").read()
    ok &= co
    print("DUNG BAN MOI" if co else "CHUA DUNG - kiem tra lai file zip", f)
print("\n=> XONG, hay chay: bash scripts/day.sh web" if ok else "\n=> CO FILE CHUA DUNG, dung day len")
