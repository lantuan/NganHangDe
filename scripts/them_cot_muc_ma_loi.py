"""
Thêm vào bảng mã lỗi cột "gap_o_muc" (NB/TH/VD/VDC) cho từng mã: mức nào có hàm sinh đề gắn khoá đó.
Quét các hàm <chương>.py (chạy nhiều hạt giống, đọc macro ẩn \\khoaloi{NN} / \\khoaloiSA{..}{NN}).
Dùng:  python3 scripts/them_cot_muc_ma_loi.py L10_C4 [số hạt giống=6]
Chỉ THÊM khoá "gap_o_muc" (+ "gap_o_ham" số hàm); không đổi nội dung/đánh số mã.
"""
import importlib.util, json, random, re, sys
from pathlib import Path
GOC = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(GOC))
for p in GOC.glob("data/python_bank"): sys.path.insert(0, str(p))
mt = next(GOC.rglob("math_type.py")); sys.path.insert(0, str(mt.parent))

def main(chuong, so_hat=6):
    f = next((GOC / "data" / "python_bank").glob("toan*/%s.py" % chuong))
    sp = importlib.util.spec_from_file_location("B", f); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    gap = {}      # (don_vi, NN) -> {mức: số hàm}
    pat = re.compile(r"^%s_B(\d+)_(NB|TH|VDC|VD)(\d{3})_" % chuong)
    re_k = re.compile(r"\\khoaloi(?:SA)?(?:\{[^{}]*\})?\{([A-Za-z0-9_.]+)\}")
    for ten in sorted(dir(m)):
        mm = pat.match(ten)
        if not mm: continue
        dv = "%s_B%s_%s" % (chuong, mm.group(1), mm.group(3)); muc = mm.group(2)
        thay = set()
        for dang in (1, 2):
            for hat in range(so_hat):
                random.seed(hat)
                try:
                    out = getattr(m, ten)(2, dang)
                except Exception:
                    break
                for k in re_k.findall(out or ""):
                    thay.add(k.rsplit(".", 1)[-1])
        for nn in thay:
            gap.setdefault((dv, nn), {}).setdefault(muc, 0)
            gap[(dv, nn)][muc] += 1
    fj = GOC / "data" / "ma_loi" / ("%s.json" % chuong)
    j = json.loads(fj.read_text(encoding="utf-8")); dem = 0
    for dv, u in j.items():
        if dv.startswith("_"): continue
        for nn, mc in (u.get("ma") or {}).items():
            g = gap.get((dv, nn), {})
            mc["gap_o_muc"] = [x for x in ("NB", "TH", "VD", "VDC") if x in g]
            mc["gap_o_ham"] = sum(g.values()); dem += 1
    fj.write_text(json.dumps(j, ensure_ascii=False, indent=1), encoding="utf-8")
    print(chuong, "cập nhật", dem, "mã;", sum(1 for k in gap), "(đơn vị, NN) có hàm gắn khoá")

if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 6)
