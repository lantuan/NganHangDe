"""
NHẬP KẾT QUẢ LẦN 1 (đề chẩn đoán L10 chương IV, làm trên K12online ngày 07/12/2026) VÀO NGANHANGDE.

Mỗi học sinh được chấm bằng CHÍNH hàm chấm của web (POST /api/exam/grade, chạy trong tiến trình này),
nên điểm, mã lỗi, chi tiết từng câu do web sinh ra; trang phân tích và "luyện tập tiếp" dùng được ngay.
Không dùng AI. Không đổi mã nguồn web.

Đặt tại scripts/. Cần: data/chan_doan/lop_10C3B/ket_qua_lan1.csv  (bảng lựa chọn chép từ ảnh K12online)
                       data/chan_doan/lop_10C3B/tai_khoan_10C3B.csv (do tao_tai_khoan_lop.py tạo)
Chạy từ thư mục gốc NganHangDe:
    python3 scripts/nhap_ket_qua_lan1.py            # XEM TRƯỚC: chấm thử, in bảng đối chiếu, KHÔNG lưu
    python3 scripts/nhap_ket_qua_lan1.py --run      # chấm và LƯU vào exam_history (bỏ qua bạn đã có kết quả)
Kết quả đối chiếu: data/chan_doan/lop_10C3B/doi_chieu_lan1.csv
"""
import csv
import sys
import unicodedata
from datetime import datetime, timedelta, timezone
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))
DIR = BASE_DIR / "data" / "chan_doan" / "lop_10C3B"
CHUONG = "L10_C4"                                   # đề chẩn đoán lớp 10 chương IV
NGAY_LAM = datetime(2026, 12, 7, 8, 0, tzinfo=timezone(timedelta(hours=7)))   # ghi làm ngày làm bài thật
SO_MC = 18                                          # câu 1-18 trắc nghiệm; 19-22 là 4 câu Đúng/Sai


def chuan(s):
    """Khóa so khớp họ tên: bỏ dấu, thường, gộp khoảng trắng."""
    s = unicodedata.normalize("NFD", (s or "").replace("đ", "d").replace("Đ", "D"))
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return " ".join(s.lower().split())


def bai_lam(r):
    """Một dòng CSV -> danh sách bai_lam theo đúng định dạng web nhận."""
    kq = []
    for i in range(1, SO_MC + 1):
        v = (r.get(f"C{i}") or "").strip().upper()
        kq.append({"so_thu_tu": i, "cau_tra_loi": v or None})
    for q in range(1, 5):
        y = {}
        for k in "abcd":
            v = (r.get(f"P2_{q}{k}") or "").strip().upper()
            y[k] = True if v == "D" else False if v == "S" else None   # D = Đúng, S = Sai, trống = bỏ
        kq.append({"so_thu_tu": SO_MC + q, "cau_tra_loi": y})
    return kq


def main():
    chay = "--run" in sys.argv
    kq_csv = DIR / "ket_qua_lan1.csv"
    tk_csv = DIR / "tai_khoan_10C3B.csv"
    for p in (kq_csv, tk_csv):
        if not p.exists():
            sys.exit(f"Thiếu file: {p}")
    hs = list(csv.DictReader(open(kq_csv, encoding="utf-8-sig")))
    tk = {chuan(r["ho_ten"]): r for r in csv.DictReader(open(tk_csv, encoding="utf-8-sig"))}

    from fastapi.testclient import TestClient
    from app.core.supabase import supabase_admin as db
    from app.main import app
    from app.services import bai_giao_service, history_service, thoi_gian_service

    # Không đánh dấu "đã nộp" trên đồng hồ làm bài: đây là kết quả nhập, không phải một lượt làm trên web.
    thoi_gian_service.danh_dau_da_nop = lambda *a, **k: False
    if not chay:    # xem trước: chấm nhưng không ghi gì vào exam_history
        history_service.luu_ket_qua_cham_bai = lambda *a, **k: None

    # Đề chẩn đoán đã nạp trong "Đề đã tạo" của giáo viên
    des = [d for d in (db.table("de_da_sinh").select("id, blueprint, created_at").execute().data or [])
           if (d.get("blueprint") or {}).get("chan_doan") == CHUONG]
    if not des:
        sys.exit("Chưa có đề chẩn đoán " + CHUONG + " trong 'Đề đã tạo'. Vào trang giáo viên, nạp đề chẩn đoán rồi chạy lại.")
    des.sort(key=lambda d: d["created_at"], reverse=True)
    de_id = des[0]["id"]
    if len(des) > 1:
        print(f"Lưu ý: có {len(des)} bản đề {CHUONG}; dùng bản mới nhất ({de_id}).")

    # Nếu đề này ĐÃ được giao cho lớp, web đòi học sinh đăng nhập thật khi nộp. Ở đây nhập hộ nên bỏ bước đó:
    # kết quả vẫn gắn vào bài giao (bai_giao_id, lan_lam) như học sinh tự nộp, để trang tổng hợp lớp đọc được.
    hien = {"uid": None}
    bai_lop = next((b for b in bai_giao_service.lay_cac_bai_theo_de(de_id)
                    if (str(b["khoi"]), b["lop"]) == ("10", "C3B")), None)

    def kiem_tra_nhap(request, de_id_):
        if not bai_lop:
            return None, None
        lan = len(bai_giao_service.cac_lan_nop(bai_lop["id"], hien["uid"])) + 1
        return {"bai_giao_id": bai_lop["id"], "user_id": hien["uid"], "lan_lam": lan}, None
    bai_giao_service.kiem_tra_truoc_khi_cham = kiem_tra_nhap
    print("Đề đã giao cho lớp 10C3B: kết quả sẽ gắn vào bài giao." if bai_lop else "Đề chưa giao cho lớp: chấm như đề thường.")

    # Đề đã nạp trên VPS nên đường dẫn tệp đáp án trong DB trỏ vào máy chủ, không có trên Mac.
    # Dùng bản cùng nội dung nằm trong thư mục dự án (data/chan_doan/L10_C4_dapan.json).
    dapan_may = BASE_DIR / "data" / "chan_doan" / f"{CHUONG}_dapan.json"
    if not dapan_may.exists():
        sys.exit(f"Thiếu tệp đáp án: {dapan_may}")
    lay_de_goc = history_service.lay_de_theo_id

    def lay_de_may(i):
        de = lay_de_goc(i)
        if de:
            de.setdefault("files", {})["dapan_json"] = str(dapan_may)
        return de
    history_service.lay_de_theo_id = lay_de_may

    client = TestClient(app)
    bang = []
    for r in hs:
        ten = r["ho_ten"]
        t = tk.get(chuan(ten))
        if not t:
            print("KHÔNG CÓ TÀI KHOẢN:", ten)
            continue
        uid = t["user_id"]
        hien["uid"] = uid
        da_co = db.table("exam_history").select("id").eq("student_id", uid).eq("de_thi_id", de_id).execute().data
        if da_co and chay:
            print("ĐÃ CÓ KẾT QUẢ, bỏ qua:", ten)
            continue
        rs = client.post("/api/exam/grade", json={"de_id": de_id, "user_id": uid, "bai_lam": bai_lam(r)})
        j = rs.json() if rs.headers.get("content-type", "").startswith("application/json") else {}
        if rs.status_code != 200 or not j.get("success"):
            print("LỖI CHẤM", ten, rs.status_code, j.get("message") or j.get("detail") or rs.text[:120])
            continue
        d = j["data"]
        diem_web = d["diem_tren_10_tam_tinh"]
        if chay:   # ghi ngày làm bài thật (ngày thi trên K12online) cho dòng vừa lưu
            moi = (db.table("exam_history").select("id").eq("student_id", uid).eq("de_thi_id", de_id)
                   .order("created_at", desc=True).limit(1).execute().data)
            if moi:
                db.table("exam_history").update({"created_at": NGAY_LAM.isoformat()}).eq("id", moi[0]["id"]).execute()
        bang.append({"ho_ten": ten, "diem_k12": r["diem_k12"], "diem_web": diem_web,
                     "so_cau_dung": d["so_cau_dung"], "tong_so_cau": d["tong_so_cau"],
                     "da_luu": "có" if chay else "chưa (xem trước)"})
        print(f'{ten:<26} K12 {r["diem_k12"]:>4}   web {diem_web:>5}   đúng {d["so_cau_dung"]}/{d["tong_so_cau"]}')

    if bang:
        out = DIR / "doi_chieu_lan1.csv"
        with open(out, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, fieldnames=list(bang[0].keys()))
            w.writeheader(); w.writerows(bang)
        print(f"\n{len(bang)} học sinh -> {out}")
    if not chay:
        print("Đây là bản xem trước, chưa lưu gì. Thêm --run để lưu.")


if __name__ == "__main__":
    main()
