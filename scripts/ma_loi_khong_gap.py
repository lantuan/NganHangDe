"""
Mã lỗi nào qua >= 30 lần làm câu của đơn vị mà không học sinh nào mắc -> BỎ (cô Lan 03/12/2026).
  python3 scripts/ma_loi_khong_gap.py              -> chỉ in danh sách đề xuất bỏ (an toàn)
  python3 scripts/ma_loi_khong_gap.py --ap-dung    -> đánh dấu "ngung": true (+ ngày, số lần) vào data/ma_loi/<chương>.json
  python3 scripts/ma_loi_khong_gap.py --nguong 40  -> đổi ngưỡng (mặc định 30)
Cần biến môi trường Supabase như khi chạy web (chạy trên VPS hoặc máy đã cấu hình .env).
Mã đánh dấu "ngung" KHÔNG xoá khỏi hàm sinh đề (để test và dữ liệu cũ vẫn đúng); phan_tich_service đổi mã ngưng thành <mã năng lực>.97 ("đã phân loại nhưng hiếm gặp"), KHÔNG gộp vào .00 (chưa phân loại).
Muốn bỏ hẳn: xoá khoá khỏi hàm Python rồi xoá mục trong JSON.
"""
import json, sys, time
from pathlib import Path
GOC = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(GOC))
from app.services import history_service, phan_tich_service as pt

def main():
    nguong = int(sys.argv[sys.argv.index("--nguong") + 1]) if "--nguong" in sys.argv else 30
    rows = history_service.lay_thong_ke_nang_luc()
    theo_hs = {}
    for r in rows:
        theo_hs.setdefault(r["student_id"], []).append(r)
    su_kien = []
    for ls in theo_hs.values():
        su_kien += pt.su_kien_tu_lich_su(ls)
    kq = pt.ma_loi_khong_gap(su_kien, nguong)
    tong = 0
    for dv, d in sorted(kq.items()):
        if d["bo"]:
            tong += len(d["bo"])
            print("%-22s %4d lần làm | đề xuất bỏ: %s" % (dv, d["so_lan"], ", ".join(d["bo"])))
    print("Tổng đề xuất bỏ:", tong, "| đơn vị đủ dữ liệu:", sum(1 for d in kq.values() if d["so_lan"] >= nguong), "/", len(kq))
    if "--ap-dung" in sys.argv and tong:
        for f in sorted((GOC / "data" / "ma_loi").glob("L*_C*.json")):
            j = json.loads(f.read_text(encoding="utf-8")); doi = False
            for dv, d in kq.items():
                ma = (j.get(dv) or {}).get("ma") or {}
                for nn in d["bo"]:
                    if nn in ma:
                        ma[nn]["ngung"] = True; ma[nn]["ngung_ngay"] = time.strftime("%Y-%m-%d")
                        ma[nn]["ngung_so_lan"] = d["so_lan"]; doi = True
            if doi:
                f.write_text(json.dumps(j, ensure_ascii=False, indent=2), encoding="utf-8"); print("đã ghi", f.name)

if __name__ == "__main__":
    main()
