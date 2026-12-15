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
