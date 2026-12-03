"""Trạng thái dịch ngân hàng sang tiếng Anh — KHÔNG dùng AI, chỉ so mã nguồn với từ điển.
  python3 scripts/dich_trang_thai.py            -> in bảng + ghi data/i18n/bank/TRANG_THAI_DICH.json
  python3 scripts/dich_trang_thai.py L11_C4     -> ghi data/i18n/bank/cho_dich_L11_C4.json
                                                  (CHỈ các đoạn chưa dịch: đưa phần này cho AI dịch, rồi gộp vào en_L11_C4.json)
Đoạn "đã dịch" = có trong en_<tệp>.json (hoặc đánh dấu __GIU__). Tệp đổi nguồn -> đoạn mới tự hiện là chưa dịch."""
import json, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import dich_ngan_hang as d

def trang_thai(f):
    t = d.trich(f)                                   # {đoạn nguồn: {...}}
    td, _ = d.tai_tu_dien(f.stem)
    chua = [k for k in t if k not in td]
    return len(t), len(t) - len(chua), chua

if __name__ == "__main__":
    files = sorted(d.NGUON_DIR.glob("toan*/L*.py"))
    if len(sys.argv) > 1:
        f = next(x for x in files if x.stem == sys.argv[1])
        n, da, chua = trang_thai(f)
        out = d.TU_DIEN_DIR / ("cho_dich_%s.json" % f.stem)
        out.write_text(json.dumps({k: "" for k in chua}, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f.stem, "tổng", n, "đã", da, "chưa", len(chua), "->", out)
        sys.exit()
    kq = {}
    print("%-10s %7s %7s %7s" % ("tệp", "tổng", "đã", "chưa"))
    for f in files:
        try:
            n, da, chua = trang_thai(f)
        except Exception as e:
            print(f.stem, "lỗi", e); continue
        kq[f.stem] = {"tong": n, "da_dich": da, "chua": len(chua)}
        print("%-10s %7d %7d %7d" % (f.stem, n, da, len(chua)))
    kq["_cap_nhat"] = time.strftime("%Y-%m-%d %H:%M")
    (d.TU_DIEN_DIR / "TRANG_THAI_DICH.json").write_text(json.dumps(kq, ensure_ascii=False, indent=1), encoding="utf-8")
