"""
GIÁO VIÊN TỰ ĐƯA ĐỀ LÊN BẰNG FILE EXCEL (CLAUDE THEM 12/12/2026 - cô Lan duyệt lại). Không dùng AI.

Cô tải file mẫu (đã có bảng mã lỗi của chương), điền đề: mỗi câu một dòng, mỗi phương án sai ghi MÃ LỖI (hoặc để trống),
rồi tải lên. Hệ thống kiểm tra từng ô (đơn vị, mã lỗi có trong bảng chương), nếu đúng thì tạo đề trong "Đề đã tạo" với tệp đáp án
cùng định dạng đề sinh từ ngân hàng -> giao cho lớp, làm bài, chấm, phân tích dùng nguyên không sửa.

Cách ghi mã lỗi trong ô:  "037.02" (đơn vị 037, lỗi số 02) · "86" (lỗi chung .80-.96, .98, .99, .00) · hoặc mã đầy đủ.
Chương hiện hỗ trợ: các chương có bảng trong data/ma_loi (nay: L10_C4, L11_C4).
"""
import io
import json
import re
import uuid
from pathlib import Path

from app.core.supabase import supabase_admin as supabase
from app.services import history_service

GOC = Path(__file__).resolve().parent.parent.parent
THU_MUC_DE = GOC / "data" / "de_tai_len"
CHUONG_HO_TRO = ("L10_C4", "L11_C4")
_RE_MNL = re.compile(r"L\d+_C\d+_B(\d+)_(?:NB|TH|VDC|VD)(\d+)")
_RE_DV = re.compile(r"(?:B\d+_)?(\d{3})")
_DAU_DUNG = {"Đ", "ĐÚNG", "DUNG", "D", "TRUE", "1", "T"}
_DAU_SAI = {"S", "SAI", "FALSE", "0", "F"}


def _json(duong):
    return json.loads(Path(duong).read_text(encoding="utf-8"))


def _don_vi(chuong: str) -> dict:
    """{'037': {'bai': '7', 'ma_nang_luc': 'L10_C4_B7_NB037'}} theo chương trình."""
    lop = chuong.split("_")[0][1:]
    kq = {}
    for x in _json(GOC / "data" / "curriculum" / f"toan{lop}" / f"{chuong}.json"):
        m = _RE_MNL.fullmatch(x["id"])
        if m:
            kq.setdefault(m.group(2), {"bai": m.group(1), "ma_nang_luc": x["id"]})
    return kq


def _bang(chuong: str) -> dict:
    return _json(GOC / "data" / "ma_loi" / f"{chuong}.json")


def _ma_chung() -> dict:
    return {k: v for k, v in _json(GOC / "data" / "ma_loi" / "CHUNG_TOAN.json").items() if not k.startswith("_")}


def _chuan_ma(gia_tri, chuong: str, dv: dict, bang: dict, chung: dict):
    """Ô mã lỗi -> (khoá lưu vào đáp án, None) hoặc (None, thông báo lỗi). Ô trống -> ('', None)."""
    s = str(gia_tri or "").strip()
    if not s:
        return "", None
    if re.fullmatch(r"\d{2}", s):
        if s in ("00", "97", "98", "99") or s in chung:
            return s, None
        return None, f"mã chung .{s} chưa có trong bảng (có .80–.90, .98, .99, .00)"
    m = re.fullmatch(r"(?:B\d+_)?(\d{3})\.(\d{2})", s)
    if m:
        nnn, nn = m.groups()
        if nnn not in dv:
            return None, f"đơn vị {nnn} không có trong chương {chuong}"
        key = f"{chuong}_B{dv[nnn]['bai']}_{nnn}"
        if nn not in (bang.get(key, {}).get("ma") or {}):
            return None, f"đơn vị {nnn} không có mã .{nn}"
        mnl = dv[nnn]["ma_nang_luc"]
        return f"{mnl}.{nn}", None
    m = re.fullmatch(r"(L\d+_C\d+_B\d+_(?:NB|TH|VDC|VD)(\d{3}))\.(\d{2})", s)
    if m and m.group(2) in dv and m.group(3) in (bang.get(f"{chuong}_B{dv[m.group(2)]['bai']}_{m.group(2)}", {}).get("ma") or {}):
        return s, None
    return None, f"không hiểu mã “{s}” (ghi dạng 037.02 hoặc 86)"


def _don_vi_o(gia_tri, dv: dict, chuong: str):
    m = _RE_DV.search(str(gia_tri or ""))
    if not m or m.group(1) not in dv:
        return None
    return dv[m.group(1)]["ma_nang_luc"]


def _hinh(gia_tri) -> list:
    return [x.strip() for x in str(gia_tri or "").split(",") if re.fullmatch(r"[0-9a-f]{20}", x.strip())]


def _bool(gia_tri):
    s = str(gia_tri or "").strip().upper()
    return True if s in _DAU_DUNG else False if s in _DAU_SAI else None


# ---------------------------------------------------------------- FILE MẪU
def tao_mau(chuong: str, de: dict | None = None) -> bytes:
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment
    if chuong not in CHUONG_HO_TRO:
        raise ValueError("Chương chưa hỗ trợ")
    dv, bang, chung = _don_vi(chuong), _bang(chuong), _ma_chung()
    wb = Workbook()
    dam, nen = Font(bold=True), PatternFill("solid", fgColor="E8EEF9")

    def tieu_de(ws, cot, rong):
        ws.append(cot)
        for i, c in enumerate(ws[1], 1):
            c.font, c.fill = dam, nen
            ws.column_dimensions[c.column_letter].width = rong[i - 1]
            c.alignment = Alignment(wrap_text=True, vertical="top")

    ws = wb.active; ws.title = "Thông tin"
    ws.append(["Tiêu đề đề", (de or {}).get("tieu_de") or f"Đề kiểm tra chương IV ({chuong[:3]})"])
    ws.append(["Chương", chuong])
    ws.append([])
    ws.append(["Cách điền", "Mỗi câu một dòng. Công thức viết LaTeX trong $...$. Đáp án MC: A/B/C/D. Đúng/Sai: Đ hoặc S."])
    ws.append(["Mã lỗi", "Mỗi phương án SAI ghi một mã: 037.02 (đơn vị 037, lỗi 02, xem sheet “Bảng mã lỗi”) hoặc 86 (lỗi chung). Để trống nếu không muốn gắn."])
    ws.append(["Đơn vị", "Đơn vị kiến thức của câu: ghi 3 số, vd 040. Câu Đúng/Sai: mỗi ý ghi đơn vị riêng."])
    ws.column_dimensions["A"].width = 14; ws.column_dimensions["B"].width = 100
    for r in ws.iter_rows(min_row=1, max_row=6):
        r[0].font = dam

    ws = wb.create_sheet("Trắc nghiệm")
    tieu_de(ws, ["Câu", "Đề bài", "A", "B", "C", "D", "Đáp án", "Đơn vị", "Mã lỗi A", "Mã lỗi B", "Mã lỗi C", "Mã lỗi D", "Lời giải", "Hình"],
            [6, 60, 22, 22, 22, 22, 9, 9, 11, 11, 11, 11, 50, 14])
    if de is not None:
        pass
    elif chuong == "L10_C4":
        ws.append([1, "Cho hình bình hành $ABCD$. Vectơ $\\overrightarrow{AB}+\\overrightarrow{AD}$ bằng", "$\\overrightarrow{AC}$", "$\\overrightarrow{BD}$",
                   "$\\overrightarrow{CA}$", "$\\overrightarrow{DB}$", "A", "040", "", "040.01", "040.01", "040.01", "Quy tắc hình bình hành."])
    else:
        ws.append([1, "Hai mặt phẳng phân biệt có điểm chung thì giao nhau theo", "một điểm", "một đường thẳng", "hai điểm", "một mặt phẳng", "B", "048",
                   "048.03", "", "048.03", "048.03", "Giao của hai mặt phẳng phân biệt là một đường thẳng."])

    ws = wb.create_sheet("Đúng-Sai")
    tieu_de(ws, ["Câu", "Đề bài (câu dẫn)", "Ý", "Phát biểu", "Đ/S", "Đơn vị", "Mã lỗi", "Lời giải", "Hình"], [6, 60, 5, 60, 7, 9, 11, 40, 14])
    if de is not None:
        vang = PatternFill("solid", fgColor="FFF4C2")
        wmc, wtf = wb["Trắc nghiệm"], ws
        for c in de["mc"]:
            o = c["ops"]
            wmc.append([c["n"], c["de_bai"], o.get("A", ""), o.get("B", ""), o.get("C", ""), o.get("D", ""), c.get("dap", ""), "",
                        "", "", "", "", "", ",".join(c["hinh"])])
            for col in (8, 9, 10, 11, 12):
                wmc.cell(wmc.max_row, col).fill = vang
        for c in de["tf"]:
            for i, y in enumerate("abcd"):
                pb, d = c["y"].get(y, ("", None))
                wtf.append([c["n"], c["de_bai"] if i == 0 else "", y, pb, "Đ" if d is True else "S" if d is False else "", "", "", "",
                            ",".join(c["hinh"]) if i == 0 else ""])
                for col in (6, 7):
                    wtf.cell(wtf.max_row, col).fill = vang

    ws = wb.create_sheet("Bảng mã lỗi")
    tieu_de(ws, ["Ghi trong ô", "Loại", "Tên lỗi", "Sai gì", "Cách sửa"], [14, 7, 40, 70, 70])
    for key, v in bang.items():
        if key == "_meta":
            continue
        nnn = key.rsplit("_", 1)[1]
        ws.append([f"— {nnn}: {v['ten_don_vi']}"])
        ws.cell(ws.max_row, 1).font = dam
        for nn, m in v["ma"].items():
            if m.get("gop_vao") or m.get("ngung"):          # mã đã gộp: ghi mã cũ vẫn nhận, nhưng không in ra bảng
                continue
            ws.append([f"{nnn}.{nn}", m["loai"], m["ten"], m["mo_ta"], m["cach_sua"]])
    ws.append(["— Lỗi chung (mọi chương)"]); ws.cell(ws.max_row, 1).font = dam
    for nn, m in sorted(chung.items()):
        if chuong not in m["chi_chuong"] if m.get("chi_chuong") else m.get("gop_vao"):
            continue
        ws.append([nn, m["loai"], m["ten"], m["mo_ta"], m["cach_sua"]])
    ws.append(["98", "", "Đọc đề chưa kĩ", "Không tính vào đơn vị kiến thức, báo là thói quen ẩu.", ""])
    ws.append(["99", "", "Bỏ trống", "Hệ thống tự gán khi học sinh bỏ trống.", ""])
    ws.append(["00", "", "Sai chưa phân loại", "Dùng khi phương án sai không thuộc mã nào.", ""])
    buf = io.BytesIO(); wb.save(buf)
    return buf.getvalue()


# ---------------------------------------------------------------- ĐỌC FILE
def doc_file(noi_dung: bytes):
    """Trả (tieu_de, chuong, danh_sach_dap_an, [lỗi]). Có lỗi thì không nạp."""
    from openpyxl import load_workbook
    loi = []
    try:
        wb = load_workbook(io.BytesIO(noi_dung), data_only=True)
    except Exception:
        return None, None, [], ["Không đọc được file. Hãy tải file mẫu (.xlsx) và điền vào đó."]
    for ten in ("Thông tin", "Trắc nghiệm", "Đúng-Sai"):
        if ten not in wb.sheetnames:
            return None, None, [], [f"Thiếu sheet “{ten}”. Hãy dùng file mẫu."]
    tt = {str(r[0] or "").strip(): r[1] for r in wb["Thông tin"].iter_rows(min_row=1, max_row=3, values_only=True)}
    tieu = str(tt.get("Tiêu đề đề") or "").strip()
    chuong = str(tt.get("Chương") or "").strip()
    if not tieu:
        loi.append("Thông tin: thiếu Tiêu đề đề.")
    if chuong not in CHUONG_HO_TRO:
        return tieu, chuong, [], loi + [f"Thông tin: Chương phải là một trong {', '.join(CHUONG_HO_TRO)}."]
    dv, bang, chung = _don_vi(chuong), _bang(chuong), _ma_chung()
    ds, da_co = [], set()

    for r in wb["Trắc nghiệm"].iter_rows(min_row=2, values_only=True):
        r = list(r) + [None] * (14 - len(r))
        stt, de_bai, a, b, c, d, dap, don_vi = r[:8]
        if not str(de_bai or "").strip():
            continue
        n = f"Trắc nghiệm, câu {stt}"
        if stt in da_co:
            loi.append(f"{n}: trùng số câu.")
        da_co.add(stt)
        ops = {k: str(v).strip() for k, v in zip("ABCD", (a, b, c, d)) if str(v or "").strip()}
        dap = str(dap or "").strip().upper()
        if len(ops) < 4:
            loi.append(f"{n}: thiếu phương án (cần đủ A, B, C, D).")
        if dap not in ops:
            loi.append(f"{n}: Đáp án phải là A/B/C/D.")
        mnl = _don_vi_o(don_vi, dv, chuong)
        if not mnl:
            loi.append(f"{n}: Đơn vị “{don_vi or 'để trống'}” không có trong chương {chuong} (ghi 3 số, vd 040).")
        ml = {}
        for k, o in zip("ABCD", r[8:12]):
            if k == dap:
                continue
            khoa, e = _chuan_ma(o, chuong, dv, bang, chung)
            if e:
                loi.append(f"{n}, mã lỗi {k}: {e}.")
            elif khoa:
                ml[k] = khoa
        ds.append({"loai_cau": "MC", "tmp": stt, "ma_nang_luc": mnl, "de_bai": str(de_bai).strip(), "phuong_an": ops, "dap_an_dung": dap,
                   "ma_loi": ml, "loi_giai": str(r[12] or "").strip(), "hinh": _hinh(r[13])})

    tf = {}
    for r in wb["Đúng-Sai"].iter_rows(min_row=2, values_only=True):
        r = list(r) + [None] * (9 - len(r))
        stt, de_bai, y, pb, ds_, don_vi, ma, ll = r[:8]
        if not str(pb or "").strip():
            continue
        n = f"Đúng-Sai, câu {stt} ý {y}"
        y = str(y or "").strip().lower()
        if y not in ("a", "b", "c", "d"):
            loi.append(f"{n}: Ý phải là a/b/c/d.")
            continue
        dung = _bool(ds_)
        if dung is None:
            loi.append(f"{n}: Đ/S phải là Đ hoặc S.")
        mnl = _don_vi_o(don_vi, dv, chuong)
        if not mnl:
            loi.append(f"{n}: Đơn vị “{don_vi or 'để trống'}” không có trong chương {chuong}.")
        khoa, e = _chuan_ma(ma, chuong, dv, bang, chung)
        if e:
            loi.append(f"{n}, mã lỗi: {e}.")
        c = tf.setdefault(stt, {"de_bai": str(de_bai or "").strip(), "y": {}, "ll": str(ll or "").strip(), "hinh": []})
        c["hinh"] = c["hinh"] or _hinh(r[8])
        if not c["de_bai"] and de_bai:
            c["de_bai"] = str(de_bai).strip()
        if y in c["y"]:
            loi.append(f"{n}: trùng ý.")
        c["y"][y] = (str(pb).strip(), dung, mnl, khoa)
    for stt, c in tf.items():
        if len(c["y"]) != 4:
            loi.append(f"Đúng-Sai, câu {stt}: cần đủ 4 ý a, b, c, d.")
        if not c["de_bai"]:
            loi.append(f"Đúng-Sai, câu {stt}: thiếu đề bài (câu dẫn).")
        ys = sorted(c["y"])
        mnl0 = next((c["y"][y][2] for y in ys if c["y"][y][2]), None)
        ds.append({"loai_cau": "TF", "tmp": stt, "ma_nang_luc": mnl0, "de_bai": c["de_bai"],
                   "dap_an_dung": {y: c["y"][y][1] for y in ys}, "phat_bieu": {y: c["y"][y][0] for y in ys},
                   "ma_loi": {y: c["y"][y][3] for y in ys if c["y"][y][3]},
                   "don_vi_y": {y: c["y"][y][2] for y in ys if c["y"][y][2]},
                   "ma_loi_hai_chieu": True, "loi_giai": c["ll"], "hinh": c["hinh"]})
    if not ds:
        loi.append("Chưa có câu hỏi nào (sheet Trắc nghiệm / Đúng-Sai đang trống).")
    ds.sort(key=lambda x: (x["loai_cau"] != "MC", x["tmp"] if isinstance(x["tmp"], (int, float)) else 0))
    for i, c in enumerate(ds, 1):
        c.pop("tmp", None)
        if not c.get("hinh"):
            c.pop("hinh", None)
        c.update({"so_thu_tu": i, "generator_id": f"XL_{chuong}_{c['loai_cau']}{i:02d}", "ngoai_yccd": False,
                  "co_hinh_ve": False, "hinh_tikz": []})
    return tieu, chuong, ds, loi


# ---------------------------------------------------------------- NẠP
def nap(user_id: str, noi_dung: bytes) -> dict:
    """Trả {'de_id', 'so_cau', 'tieu_de'} hoặc ném ValueError(danh sách lỗi, mỗi dòng một lỗi)."""
    from app.services import de_nguon_service
    if de_nguon_service.la_phieu(noi_dung):   # phiếu gắn mã lỗi do web tạo từ Word/LaTeX
        return de_nguon_service.nap_phieu(user_id, noi_dung)
    tieu, chuong, ds, loi = doc_file(noi_dung)
    if loi:
        raise ValueError("\n".join(loi[:15]) + (f"\n… còn {len(loi) - 15} lỗi nữa." if len(loi) > 15 else ""))
    de_id = history_service.luu_de_da_sinh(
        user_id=user_id, conversation_id=str(uuid.uuid4()), lop=chuong[1:3], role="teacher", loai_he_so=None, ki_thi=None,
        pham_vi_chuong=chuong, blueprint={"tieu_de": tieu, "tai_len_excel": chuong})
    if not de_id:
        raise RuntimeError("Không lưu được đề (xem log máy chủ).")
    THU_MUC_DE.mkdir(parents=True, exist_ok=True)
    duong = THU_MUC_DE / f"{de_id}_dapan.json"
    duong.write_text(json.dumps(ds, ensure_ascii=False, indent=1), encoding="utf-8")
    history_service.luu_file_de(de_id, "dapan_json", str(duong))
    return {"de_id": de_id, "so_cau": len(ds), "tieu_de": tieu}


# ---------------------------------------------------------------- WORD -> EXCEL (pandoc, như xuất Word ở chiều ngược lại)
def _pandoc_latex(noi_dung: bytes, thu_muc: Path) -> str:
    import shutil
    import subprocess
    if not shutil.which("pandoc"):
        raise ValueError("Máy chủ chưa cài pandoc nên chưa đọc được file Word.")
    (thu_muc / "de.docx").write_bytes(noi_dung)
    try:
        r = subprocess.run(["pandoc", "-f", "docx", "-t", "latex", "--wrap=none", f"--extract-media={thu_muc}", str(thu_muc / "de.docx")],
                           capture_output=True, timeout=90)
    except subprocess.TimeoutExpired:
        raise ValueError("Đọc file Word quá lâu.")
    if r.returncode != 0:
        raise ValueError("Không đọc được file Word (.docx).")
    return r.stdout.decode("utf-8", "replace")


def _luu_hinh(duong: str, goc: Path) -> str | None:
    import hashlib
    p = Path(duong)
    if not p.exists():
        p = goc / Path(duong).name
    if not p.exists():
        cand = list(goc.rglob(Path(duong).name))
        p = cand[0] if cand else None
    if not p or not p.exists():
        return None
    b = p.read_bytes()
    ma = hashlib.sha1(b).hexdigest()[:20]
    kho = GOC / "data" / "hinh_cache"; kho.mkdir(parents=True, exist_ok=True)
    dich = kho / f"{ma}.png"
    if not dich.exists():
        if p.suffix.lower() == ".png":
            dich.write_bytes(b)
        else:
            try:
                from PIL import Image
                Image.open(p).save(dich, "PNG")
            except Exception:
                return None
    return ma


def _tach_hinh(khoi: str, goc: Path) -> tuple[str, list]:
    ids = []
    def thay(m):
        ma = _luu_hinh(m.group(1), goc)
        if ma:
            ids.append(ma)
        return ""
    return re.sub(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]*)\}", thay, khoi), ids


def _don(t: str) -> str:
    t = re.sub(r"\\\\\s*$", "", t.strip(), flags=re.M)
    return re.sub(r"[ \t]*\n[ \t]*", " ", t).strip()


def doc_word(noi_dung: bytes, ten_file: str = "") -> dict:
    """Word -> {'tieu_de', 'mc': [...], 'tf': [...], 'canh_bao': [...]} ; công thức Word -> LaTeX $...$ bằng pandoc."""
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        goc = Path(td)
        from app.services import de_nguon_service
        tex = _pandoc_latex(de_nguon_service.danh_dau_dap_an_docx(noi_dung), goc)
        tex = tex.replace("\\(", "$").replace("\\)", "$").replace("\\[", "$").replace("\\]", "$")
        tex = re.sub(r"^\\hypertarget\{[^\n]*$", "", tex, flags=re.M)
        phan, dong, canh_bao = None, {"I": [], "II": [], "III": [], "DA": []}, []
        for ln in tex.split("\n"):
            m = re.match(r"\\(?:sub)*section\{(.*?)\}\\label", ln) or re.match(r"\\(?:sub)*section\{(.*)\}\s*$", ln)
            if m:
                h = m.group(1)
                mp = re.match(r"\s*PHẦN\s+(III|II|I)\b", h.upper())
                if mp:
                    phan = mp.group(1); continue
                if "ĐÁP ÁN" in h.upper():
                    phan = "DA"; continue
            if phan:
                dong[phan].append(ln)
        # đáp án (nếu file có)
        da = "\n".join(dong["DA"]); dap_mc, dap_tf = {}, {}
        for n, c in re.findall(r"(\d+)\s*-\s*([A-D])\b", da.split("Phần II")[0] if "Phần II" in da else da):
            dap_mc[int(n)] = c
        if "Phần II" in da:
            for n, nd in re.findall(r"câu\s*(\d+)\s*:\s*(.*?)(?=;\s*câu|\.\s*$|$)", da.split("Phần II", 1)[1], flags=re.S | re.I):
                dap_tf[int(n)] = {y: d == "Đ" for y, d in re.findall(r"([a-d])\)\s*([ĐS])", nd)}
        def cac_cau(ls):
            t = "\n".join(ls)
            kq = re.split(r"\\textbf\{Câu\s*(\d+)\.?\}\.?", t)
            return [(int(kq[i]), kq[i + 1]) for i in range(1, len(kq) - 1, 2)]
        mc = []
        for n, body in cac_cau(dong["I"]):
            body, ids = _tach_hinh(body, goc)
            body, dau = de_nguon_service.tach_dau(body)
            m = re.search(r"(?m)^\s*A\.\s", body)
            ops = {}
            if m:
                stem, phan_op = body[:m.start()], body[m.start():]
                cs = [(x.start(), x.group(1)) for x in re.finditer(r"(?m)(?:^|\s)([A-D])\.\s", phan_op)]
                vitri = {}
                for pos, ch in cs:
                    if ch not in vitri and ch == "ABCD"[len(vitri)]:
                        vitri[ch] = pos
                ks = list(vitri)
                for i, ch in enumerate(ks):
                    a = vitri[ch]; b = vitri[ks[i + 1]] if i + 1 < len(ks) else len(phan_op)
                    ops[ch] = _don(re.sub(r"^\s*[A-D]\.\s*", "", phan_op[a:b]))
            else:
                stem = body
            dd = {x.upper() for x in dau}
            if len(dd) > 1:
                canh_bao.append(f"Phần I câu {n}: có {len(dd)} phương án được đánh dấu, cô điền lại cột Đáp án trong Excel.")
            mc.append({"n": n, "de_bai": _don(stem), "ops": ops, "hinh": ids,
                       "dap": next(iter(dd)) if len(dd) == 1 else ("" if dd else dap_mc.get(n, ""))})
            if len(ops) < 4:
                canh_bao.append(f"Phần I câu {n}: chỉ tách được {len(ops)} phương án, cô kiểm tra lại trong Excel.")
        tf = []
        for n, body in cac_cau(dong["II"]):
            body, ids = _tach_hinh(body, goc)
            body, dau = de_nguon_service.tach_dau(body)
            dd_tf = {x.lower() for x in dau}
            m = re.search(r"(?m)^\s*a\)\s", body)
            y = {}
            stem = body[:m.start()] if m else body
            if m:
                ph = body[m.start():]
                vt = [(x.start(), x.group(1)) for x in re.finditer(r"(?m)(?:^|\s)([a-d])\)\s", ph)]
                seen = {}
                for pos, ch in vt:
                    if ch not in seen and ch == "abcd"[len(seen)]:
                        seen[ch] = pos
                ks = list(seen)
                for i, ch in enumerate(ks):
                    a = seen[ch]; b = seen[ks[i + 1]] if i + 1 < len(ks) else len(ph)
                    y[ch] = (_don(re.sub(r"^\s*[a-d]\)\s*", "", ph[a:b])),
                             (ch in dd_tf) if dd_tf else dap_tf.get(n, {}).get(ch))
            tf.append({"n": n, "de_bai": _don(stem), "y": y, "hinh": ids})
            if len(y) != 4:
                canh_bao.append(f"Phần II câu {n}: chỉ tách được {len(y)} ý.")
        if any(x.strip() for x in dong["III"]):
            canh_bao.append("Phần III (trả lời ngắn) chưa hỗ trợ, đã bỏ qua.")
        return {"tieu_de": Path(ten_file).stem.replace("_", " ").strip(), "mc": mc, "tf": tf, "canh_bao": canh_bao}


def word_sang_excel(noi_dung: bytes, chuong: str, ten_file: str = "") -> bytes:
    from app.services import de_nguon_service
    return de_nguon_service.word_sang_phieu(noi_dung, chuong, ten_file)


def _word_sang_excel_cu(noi_dung: bytes, chuong: str, ten_file: str = "") -> bytes:
    de = doc_word(noi_dung, ten_file)
    if not de["mc"] and not de["tf"]:
        raise ValueError("Không thấy câu nào trong file Word (cần có “PHẦN I…” và “Câu 1.”).")
    return tao_mau(chuong, de)
