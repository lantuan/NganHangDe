# Ghi nhat ky vao docs/16_CHANGELOG.md + bo ma loi khoi phia hoc sinh (chi con: chuong / bai / don vi yeu).
# Chay trong thu muc repo. Co sao luu .bak_*; sua theo tung doan nen khong de len cac thay doi khac cua co.
import json, os, shutil, time
goc = os.path.dirname(os.path.abspath(__file__)); dich = os.getcwd(); t = time.strftime("%Y%m%d_%H%M%S")
def doc(p): return open(p, encoding="utf-8", newline="").read()
def ghi(p, s):
    shutil.copy2(p, p + ".bak_" + t); open(p, "w", encoding="utf-8", newline="").write(s)
ok = True
for f, old, new in json.load(open(os.path.join(goc, "thay.json"), encoding="utf-8")):
    p = os.path.join(dich, f)
    if not os.path.exists(p): print("KHONG THAY FILE", f); ok = False; continue
    s = doc(p); crlf = "\r\n" in s
    o, n = (old.replace("\n", "\r\n"), new.replace("\n", "\r\n")) if crlf else (old, new)
    if s.count(o) == 1: ghi(p, s.replace(o, n)); print("DA SUA   ", f)
    elif s.count(n) == 1: print("DA CO SAN", f)
    else: print("KHONG KHOP (file khac ban cu)", f, old[:50].replace("\n", " ")); ok = False
# nhat ky
p = os.path.join(dich, "docs", "16_CHANGELOG.md"); s = doc(p); nk = open(os.path.join(goc, "nhat_ky.md"), encoding="utf-8").read()
if "## 15–16/12/2026 — Mã lỗi" in s: print("DA CO SAN docs/16_CHANGELOG.md")
else:
    crlf = "\r\n" in s; add = "\n\n" + "=" * 79 + "\n\n" + nk
    ghi(p, s.rstrip("\r\n") + (add.replace("\n", "\r\n") if crlf else add)); print("DA GHI   docs/16_CHANGELOG.md")
# kiem tra
kt = {"app/routers/phan_tich.py": '"chi_ngoai_yccd")', "app/templates/student/hoc_luc.html": "Gom theo chương", "app/templates/chat/lam_bai.html": "_nhanDonVi"}
for f, k in kt.items():
    c = k in doc(os.path.join(dich, f)); ok &= c; print("DUNG BAN MOI" if c else "CHUA DUNG", f)
c = "Hay mắc lỗi" not in doc(os.path.join(dich, "app/templates/student/hoc_luc.html")); ok &= c; print("DUNG: hoc_luc khong con 'Hay mắc lỗi'" if c else "CHUA DUNG: hoc_luc con 'Hay mắc lỗi'")
print("\n=> XONG. Chay: bash scripts/day.sh web, roi Cmd+Shift+R" if ok else "\n=> CO MUC CHUA AP DUNG, dung day len va gui em dong KHONG KHOP")
