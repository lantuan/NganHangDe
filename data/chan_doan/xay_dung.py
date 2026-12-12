# -*- coding: utf-8 -*-
"""Dựng đề chẩn đoán (de_L10_C4.py, de_L11_C4.py) thành tệp đáp án web (dapan_json) + bảng mã lỗi.
Chạy:  python3 data/chan_doan/xay_dung.py   (ghi data/chan_doan/<chương>_dapan.json, bang_ma_loi_<chương>.md)
CLAUDE THEM 12/12/2026 - cô Lan duyệt lại. Không dùng AI."""
import hashlib, importlib.util, json, shutil
from pathlib import Path

THU_MUC = Path(__file__).resolve().parent
GOC = THU_MUC.parent.parent
KHOA_CHUNG = {"98", "99", "00", "97"}
# Lỗi chung của toán: khoá 80–90 (dùng chung mọi lớp, chương). Ký hiệu -> khoá nằm trong DEx.CHUNG.
CHUNG_TOAN = {
 "80": ("TT", "Nhầm dấu khi tính toán", "Bỏ dấu trừ, cộng thay trừ, trừ cho số âm sai.", "Viết lại phép tính với dấu ngoặc: a − (−b) = a + b. Kiểm tra dấu từng thành phần."),
 "81": ("TT", "Quên nhân hệ số", "Bỏ hệ số đứng trước vectơ (hoặc phân phối thiếu).", "k(x; y) = (kx; ky): nhân hệ số cho mọi thành phần trước khi cộng, trừ."),
 "82": ("TT", "Sai biến đổi đại số (giải hệ, tam thức bậc hai, rút gọn)", "Sai khi khai triển, giải hệ phương trình hoặc đưa tam thức về bình phương.", "Giải từng bước, thử lại nghiệm; ax² + bx + c = a(x + b/2a)² − Δ/4a."),
 "83": ("KN", "Nhầm tỉ số (lấy ngược tử – mẫu, nhầm đoạn so sánh)", "Viết ngược tỉ số độ dài khi một điểm chia đoạn thẳng; nhầm SM/MB với SM/SB.", "MA = ⅕AB ⇒ MB = ⅘AB, MA : MB = 1 : 4. Ghi lại đoạn nào so với đoạn nào trước khi thay số; kiểm tra bằng hình vẽ."),
 "84": ("DC", "Mô hình hoá bài toán thực tế sai (đọc đề, chọn hệ, đếm khoảng)", "Không chuyển được đề thực tế thành bài toán vectơ, toạ độ hoặc hình học không gian.", "Vẽ hình, đặt hệ trục, ghi giả thiết bằng vectơ; kiểm tra số khoảng chia (4 cột ⇒ 3 khoảng); mặt nước song song đáy bể thì dùng Thalès."),
 "85": ("TT", "Không dùng được bất đẳng thức Cauchy để tìm giá trị nhỏ nhất", "Không đưa được về dạng tổng hai số dương có tích không đổi.", "a + b ≥ 2√(ab) với a, b > 0, dấu \"=\" khi a = b."),
 "86": ("CT", "Sai tính chất đường trung bình", "Viết MN = BC hoặc sai tỉ lệ độ dài; không nhận ra đoạn nối hai trung điểm song song với cạnh còn lại.", "M, N trung điểm AB, AC ⇒ MN // BC và MN = ½BC (cùng hướng, độ dài bằng một nửa)."),
 "87": ("CT", "Sai tính chất trọng tâm tam giác", "Nhầm tỉ lệ 2 : 1, hoặc không suy ra song song từ tỉ lệ trên trung tuyến.", "G trọng tâm tam giác SAB, P trung điểm AB thì PG/PS = 1/3. Hai tỉ số bằng nhau trên hai cạnh chung đỉnh thì hai đoạn tương ứng song song."),
 "88": ("CT", "Sai tính chất đường phân giác trong", "Lập sai tỉ số DB : DC hoặc sai hướng của hai vectơ.", "AD là phân giác trong: DB / DC = AB / AC; D nằm giữa B, C nên DB = −(AB/AC)·DC."),
 "89": ("KN", "Nhớ sai giá trị lượng giác góc đặc biệt", "Nhầm sin với cos, hoặc sai dấu của góc tù.", "cos 30° = √3/2, cos 60° = 1/2, cos 120° = −1/2, cos 150° = −√3/2."),
 "90": ("TT", "Sai khi tính độ dài (đường chéo, trung tuyến, trọng tâm)", "Nhầm hai đường chéo, góc 60° với 120°, hoặc tỉ lệ ⅔ trung tuyến.", "Dùng định lí cosin cho đúng góc đối. CG = ⅔ trung tuyến; tam giác đều cạnh a có trung tuyến a√3/2."),
}
MA_CHUNG_DOC_DE = {"98": "Đọc đề chưa kĩ", "99": "Bỏ trống, không làm", "00": "Sai, chưa xác định nguyên nhân"}


def nap(ten):
    spec = importlib.util.spec_from_file_location(ten, THU_MUC / f"{ten}.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def bang_ma(de):
    """{ký hiệu: mã đầy đủ} cho các mã theo đơn vị; NN đánh từ 01 theo thứ tự khai báo trong từng đơn vị."""
    import re
    dem, kq = {}, {}
    for sym, home, *_ in de.DON_VI:
        dv = re.sub(r"(NB|TH|VDC|VD)", "", home)          # NN đếm riêng theo ĐƠN VỊ (bỏ mức): B11_NB057 và B11_TH057 là một đơn vị
        dem[dv] = dem.get(dv, 0) + 1
        kq[sym] = f"{de.CHUONG}_{home}.{dem[dv]:02d}"
    return kq


def hinh_cau(chuong, n):
    """Ảnh hình vẽ do cô đặt tại data/chan_doan/hinh/<chương>_c<NN>.png -> chép vào kho hinh_cache, trả [mã]."""
    p = THU_MUC / "hinh" / f"{chuong}_c{n:02d}.png"
    if not p.exists():
        return []
    ma = hashlib.sha1(f"chan_doan_{chuong}_{n}".encode()).hexdigest()[:20]
    kho = GOC / "data" / "hinh_cache"; kho.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(p, kho / f"{ma}.png")
    return [ma]


def dung_dapan(de):
    new = bang_ma(de)

    def ma(sym):
        if sym in KHOA_CHUNG: return sym                    # .98 đọc đề chưa kĩ
        if sym in de.CHUNG: return de.CHUNG[sym]            # .80–.90: ghép với mã năng lực của câu khi chấm
        return new[sym]                                     # mã đầy đủ của đơn vị gốc
    ds, stt = [], 0
    for n, mnl, st, ops, ans, cd, ll in de.MC:
        stt += 1
        c = {"so_thu_tu": stt, "generator_id": f"CD_{de.CHUONG}_MC{n:02d}", "ma_nang_luc": f"{de.CHUONG}_{mnl}",
             "ngoai_yccd": False, "loai_cau": "MC", "dap_an_dung": ans, "phuong_an": ops,
             "ma_loi": {k: ma(v) for k, v in cd.items()}, "loi_giai": ll, "de_bai": st,
             "co_hinh_ve": False, "hinh_tikz": []}
        h = hinh_cau(de.CHUONG, stt)
        if h: c["hinh"] = h
        ds.append(c)
    for n, st, items in de.TF:
        stt += 1
        ds.append({"so_thu_tu": stt, "generator_id": f"CD_{de.CHUONG}_TF{n:02d}", "ma_nang_luc": f"{de.CHUONG}_{items[0][3]}",
                   "ngoai_yccd": False, "loai_cau": "TF",
                   "dap_an_dung": {y: d for y, _, d, _, _ in items}, "phat_bieu": {y: t for y, t, _, _, _ in items},
                   "ma_loi": {y: ma(s) for y, _, _, _, s in items},
                   "don_vi_y": {y: f"{de.CHUONG}_{u}" for y, _, _, u, _ in items},
                   "ma_loi_hai_chieu": True,            # chọn sai ý theo CẢ hai hướng đều gắn mã của ý (xem ma_loi_service)
                   "loi_giai": "", "de_bai": st, "co_hinh_ve": False, "hinh_tikz": []})
    return ds


def ten_ma(de, sym):
    if sym in MA_CHUNG_DOC_DE: return f".{sym} {MA_CHUNG_DOC_DE[sym]}"
    if sym in de.CHUNG: return f".{de.CHUNG[sym]} {CHUNG_TOAN[de.CHUNG[sym]][1]}"
    new = bang_ma(de)
    t = next(x for x in de.DON_VI if x[0] == sym)
    return f"{new[sym]} {t[2]}"


def bang_md(de):
    ds = dung_dapan(de)
    L = [f"# {de.TEN_DE}: bảng mã lỗi", "", "Mỗi phương án nhiễu / mỗi ý Đúng–Sai chọn sai gắn đúng một mã (lỗi khả dĩ nhất; thầy/cô có thể chỉnh).", "",
         "## Phần I – Trắc nghiệm", "", "| Câu | Đơn vị | Đáp án | A | B | C | D |", "|---|---|---|---|---|---|---|"]
    for n, mnl, st, ops, ans, cd, ll in de.MC:
        row = ["✔" if k == ans else (ten_ma(de, cd[k]).split(" ")[0] if k in cd else "—") for k in "ABCD"]
        L.append(f"| {n} | {mnl} | {ans} | " + " | ".join(row) + " |")
    L += ["", "## Phần II – Đúng/Sai (mã khi chọn sai ý, cả hai hướng)", "", "| Câu | Ý | Đáp án | Đơn vị | Mã |", "|---|---|---|---|---|"]
    for n, st, items in de.TF:
        for y, t, d, u, s in items:
            L.append(f"| {n} | {y} | {'Đ' if d else 'S'} | {u} | {ten_ma(de, s).split(' ')[0]} |")
    L += ["", "## Danh mục mã", ""]
    for sym, home, ten, mo, fix in de.DON_VI:
        L.append(f"- `{bang_ma(de)[sym]}` — {ten}")
    for k in sorted(set(de.CHUNG.values())):
        L.append(f"- `.{k}` (lỗi chung) — {CHUNG_TOAN[k][1]}")
    L += ["- `.98` đọc đề chưa kĩ · `.99` bỏ trống · `.00` sai chưa phân loại", ""]
    return "\n".join(L)


def bang_json_don_vi(de):
    """Nội dung data/ma_loi/<chương>.json cho các đơn vị có mã (các đơn vị còn lại cô để chưa mã hoá)."""
    new = bang_ma(de); don_vi = {}
    for sym, home, ten, mo, fix in de.DON_VI:
        nn = new[sym].rsplit(".", 1)[1]
        key = de.CHUONG + "_" + home.split("_")[0] + "_" + home.split("_")[1][2:]
        e = don_vi.setdefault(key, {"trang_thai": "da_ma_hoa", "ten_don_vi": "", "ma_nang_luc": [f"{de.CHUONG}_{home}"], "ma": {}})
        e["ma"][nn] = {"loai": sym[:2], "ten": ten, "mo_ta": mo, "cach_sua": fix, "bai_bo_tro": [], "ngoai_yccd": False}
    return don_vi


if __name__ == "__main__":
    for ten in ("de_L10_C4", "de_L11_C4"):
        de = nap(ten)
        ds = dung_dapan(de)
        (THU_MUC / f"{de.CHUONG}_dapan.json").write_text(json.dumps(ds, ensure_ascii=False, indent=1), encoding="utf-8")
        (THU_MUC / f"bang_ma_loi_{de.CHUONG}.md").write_text(bang_md(de), encoding="utf-8")
        print(de.CHUONG, len(ds), "câu;", len(de.DON_VI), "mã theo đơn vị;", len(set(de.CHUNG.values())), "mã chung")
