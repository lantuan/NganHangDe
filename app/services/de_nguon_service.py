r"""
ĐƯA ĐỀ LÊN QUA WORD / LATEX (ex_test) - CLAUDE THEM 14/12/2026, cô Lan duyệt lại. Không dùng AI.

Luồng: Word hoặc LaTeX -> đề giữ ở dạng LaTeX (ex_test, đáp án \True) -> file Excel "phiếu gắn mã lỗi" (chỉ để cô biết câu nào,
điền Đơn vị + Mã lỗi) -> tải phiếu lên: hệ thống CHÈN mã lỗi vào LaTeX bằng \khoaloi{...} (đúng khuôn đề do Python sinh),
đọc lại bằng chính answer_parser_service (bộ đọc của ngân hàng đề) -> đề trong "Đề đã tạo" có tệp .tex + tệp đáp án có mã lỗi.

WORD
  Phần I : chữ cái phương án đúng (A. / B. / C. / D.) được GẠCH CHÂN hoặc ĐỔI MÀU (chỉ cần chữ cái, không cần cả nội dung).
  Phần II: ý đúng thì chữ a) / b) / c) / d) gạch chân hoặc đổi màu; ý sai để nguyên (không màu, không gạch).
  Nếu Word không đánh dấu nào, vẫn dùng mục ĐÁP ÁN cuối đề như trước.
LATEX (gói ex_test)
  \\begin{ex} ... \\choice {A}{B}{\\True C}{D} ... \\end{ex}            trắc nghiệm, \\True đặt trước phương án đúng
  \\begin{ex} ... \\choiceTF {a}{\\True b}{c}{\\True d} ... \\end{ex}    đúng/sai, \\True đặt trước ý đúng
"""
import io
import re
import zipfile
from pathlib import Path

MARK = "XZDUNGZX"          # cờ tạm chèn vào chữ cái được đánh dấu trước khi pandoc đọc Word
_RE_RUN = re.compile(r"<w:r(?:\s[^>]*)?>.*?</w:r>", re.S)
_RE_T = re.compile(r"(<w:t(?:\s[^>]*)?>)(.*?)(</w:t>)", re.S)
_RE_MAU = re.compile(r'<w:color\s+w:val="([0-9A-Fa-f]{6}|auto)"')
_MAU_BO_QUA = {"000000", "FFFFFF", "AUTO"}


def _run_noi_bat(run: str) -> bool:
    """Run có gạch chân, tô sáng hoặc màu chữ khác đen/trắng."""
    pr = re.search(r"<w:rPr>.*?</w:rPr>", run, re.S)
    if not pr:
        return False
    p = pr.group(0)
    u = re.search(r'<w:u(?:\s+w:val="([^"]*)")?', p)
    if u and (u.group(1) or "single") != "none":
        return True
    if "<w:highlight" in p and 'w:val="none"' not in re.search(r"<w:highlight[^>]*>", p).group(0):
        return True
    m = _RE_MAU.search(p)
    return bool(m and m.group(1).upper() not in _MAU_BO_QUA)


def danh_dau_dap_an_docx(noi_dung: bytes) -> bytes:
    """Chèn cờ MARK vào trước chữ cái phương án (A. B. C. D. / a) b) c) d)) đang gạch chân hoặc đổi màu."""
    try:
        zin = zipfile.ZipFile(io.BytesIO(noi_dung))
        xml = zin.read("word/document.xml").decode("utf-8")
    except Exception:
        return noi_dung                      # không đọc được cấu trúc: để pandoc xử lý như cũ
    runs = list(_RE_RUN.finditer(xml))
    text = [("".join(t[1] for t in _RE_T.findall(r.group(0)))) for r in runs]
    thay = []                                # (vị trí đầu, vị trí cuối, run mới)
    for i, r in enumerate(runs):
        t = text[i]
        mo = re.match(r"\s*([A-Da-d])(?=[.)])", t)
        if not mo and re.match(r"\s*[A-Da-d]\s*$", t) and i + 1 < len(runs) and re.match(r"\s*[.)]", text[i + 1]):
            mo = True                        # chữ cái nằm một run riêng, dấu . hoặc ) ở run kế tiếp
        if not mo or not _run_noi_bat(r.group(0)):
            continue
        moi = _RE_T.sub(lambda m: m.group(1) + MARK + m.group(2) + m.group(3), r.group(0), count=1)
        thay.append((r.start(), r.end(), moi))
    for a, b, moi in reversed(thay):
        xml = xml[:a] + moi + xml[b:]
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zout:
        for it in zin.infolist():
            data = xml.encode("utf-8") if it.filename == "word/document.xml" else zin.read(it.filename)
            zout.writestr(it, data)
    return out.getvalue()


def tach_dau(body: str) -> tuple[str, list]:
    r"""Gỡ cờ MARK và \\underline{} khỏi một câu (đã ở dạng LaTeX do pandoc sinh). Trả (nội dung sạch, các chữ cái đã đánh dấu)."""
    dau = re.findall(MARK + r"([A-Da-d])", body)
    body = body.replace(MARK, "")
    body = re.sub(r"\\(?:ul|uline|underline|hl)\{([^{}]*)\}", r"\1", body)
    return body, dau


# ---------------------------------------------------------------- LATEX (ex_test)
GOC = Path(__file__).resolve().parent.parent.parent
THU_MUC_TAM = GOC / "data" / "de_tai_len" / "tam"      # đề đang chờ cô gắn mã lỗi
THU_MUC_DE = GOC / "data" / "de_tai_len"
_RE_TOKEN = re.compile(r"[0-9a-f]{32}")
_RE_TF = re.compile(r"\\choiceTF[A-Za-z]*(?![A-Za-z])(?:\[[^\]]*\])?")


def _nhom(s: str, i: int):
    """Đọc nhóm {...} cân ngoặc bắt đầu từ s[i] (bỏ khoảng trắng đầu). Trả (nội dung, vị trí sau nhóm, vị trí đầu nội dung)."""
    n = len(s)
    while i < n and s[i] in " \t\r\n":
        i += 1
    if i >= n or s[i] != "{":
        return None, i, i
    d, j = 0, i
    while j < n:
        c = s[j]
        if c == "\\":
            j += 2
            continue
        if c == "{":
            d += 1
        elif c == "}":
            d -= 1
            if d == 0:
                return s[i + 1:j], j + 1, i + 1
        j += 1
    return None, i, i


def _bo_tuy_chon(s: str, i: int) -> int:
    while i < len(s) and s[i] in " \t\r\n":
        i += 1
    if i < len(s) and s[i] == "[":
        j = s.find("]", i)
        if j > 0:
            return j + 1
    return i


def _sach(t: str) -> str:
    t = re.sub(r"\\True\b\s*", "", t)
    t = re.sub(r"\\khoaloi\{[^}]*\}\s*", "", t)
    t = re.sub(r"\\\\\s*$", "", t.strip(), flags=re.M)
    return re.sub(r"[ \t]*\n[ \t]*", " ", t).strip()


def _bo_lenh(s: str, ten: str) -> str:
    while True:
        m = re.search(r"\\" + ten + r"(?![A-Za-z])", s)
        if not m:
            return s
        _, j, _ = _nhom(s, m.end())
        s = s[:m.start()] + s[max(j, m.end()):]


def _cau_dan(s: str, canh_bao: list, so: str) -> str:
    r"""Phần đề trước \\choice, dạng chữ để hiện trong phiếu (hình vẽ không hiện trong phiếu, nhưng VẪN nằm trong LaTeX)."""
    m = re.search(r"\\immini", s)
    if m:
        k = _bo_tuy_chon(s, m.end())
        de, k, _ = _nhom(s, k)
        if de is not None:
            s = s[:m.start()] + de + s[k:]
    s = re.sub(r"\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}", "[hình]", s, flags=re.S)
    s = re.sub(r"\\includegraphics(?:\[[^\]]*\])?\{[^}]*\}", "[hình]", s)
    s = re.sub(r"\\hinhweb\{[^}]*\}\s*", "[hình] ", s)
    return _sach(_bo_lenh(s, "loigiai"))


def _vi_tri_nhom(blk: str, m):
    """Bốn nhóm phương án sau lệnh m: [(đầu nội dung, cuối nội dung)]."""
    k = _bo_tuy_chon(blk, m.end())
    kq = []
    for _ in range(4):
        g, k2, dau = _nhom(blk, k)
        if g is None:
            break
        kq.append((dau, dau + len(g)))
        k = k2
    return kq


def _chuan_khoi(blk: str) -> str:
    r"""\\choiceTF{..} (ex_test) -> \\choiceTFt{..} (dạng web đọc, giống đề Python sinh)."""
    return re.sub(r"\\choiceTF(?![A-Za-z])", r"\\choiceTFt", blk)


def doc_latex(noi_dung, ten_file: str = "") -> dict:
    r"""File .tex (ex_test) -> {'tieu_de','mc','tf','canh_bao'}; mỗi câu kèm 'tex' = nguyên khối \\begin{ex}..\\end{ex}."""
    tex = noi_dung.decode("utf-8", "replace") if isinstance(noi_dung, bytes) else noi_dung
    tex = re.sub(r"(?m)(?<!\\)%.*$", "", tex)
    mc, tf, canh_bao = [], [], []
    for blk in re.findall(r"\\begin\{ex\}.*?\\end\{ex\}", tex, flags=re.S):
        m_tf = _RE_TF.search(blk)
        m_mc = None if m_tf else re.search(r"\\choice(?![A-Za-z])", blk)
        m = m_tf or m_mc
        if not m:
            canh_bao.append("Có câu trả lời ngắn / tự luận - chưa hỗ trợ, đã bỏ qua."
                            if re.search(r"\\shortans", blk) else "Có câu tự luận - chưa hỗ trợ, đã bỏ qua.")
            continue
        blk = _chuan_khoi(blk)
        m = _RE_TF.search(blk) if m_tf else re.search(r"\\choice(?![A-Za-z])", blk)
        vt = _vi_tri_nhom(blk, m)
        so = f"Câu {'Đúng/Sai' if m_tf else 'trắc nghiệm'} thứ {(len(tf) if m_tf else len(mc)) + 1}"
        if len(vt) != 4:
            canh_bao.append(f"{so}: chỉ đọc được {len(vt)}/4 phương án, cô kiểm tra lại file gốc.")
        nhom = [blk[a:b] for a, b in vt]
        de_bai = _cau_dan(blk[:m.start()], canh_bao, so)
        dung = [bool(re.search(r"\\True\b", g)) for g in nhom]
        hinh = re.findall(r"\\hinhweb\{([0-9a-f]{20})\}", blk)
        if m_tf:
            tf.append({"n": len(tf) + 1, "de_bai": de_bai, "hinh": hinh, "tex": blk,
                       "y": {"abcd"[i]: (_sach(g), dung[i]) for i, g in enumerate(nhom)}})
        else:
            dap = [i for i, d in enumerate(dung) if d]
            if len(dap) != 1:
                canh_bao.append(f"{so}: có {len(dap)} phương án đánh dấu đáp án (cần đúng 1), cô điền cột Đáp án trong phiếu.")
            mc.append({"n": len(mc) + 1, "de_bai": de_bai, "hinh": hinh, "tex": blk,
                       "ops": {"ABCD"[i]: _sach(g) for i, g in enumerate(nhom)},
                       "dap": "ABCD"[dap[0]] if len(dap) == 1 else ""})
    return {"tieu_de": Path(ten_file).stem.replace("_", " ").strip(), "mc": mc, "tf": tf, "canh_bao": canh_bao}


def latex_tu_word(de: dict) -> str:
    r"""Kết quả de_excel_service.doc_word -> LaTeX ex_test (đáp án đúng = \\True)."""
    kq = []
    for c in de["mc"]:
        h = "".join(f"\\hinhweb{{{x}}}\n" for x in c.get("hinh", []))
        ops = "\n".join("{" + ("\\True " if ch == c.get("dap") else "") + c["ops"].get(ch, "") + "}" for ch in "ABCD")
        kq.append(f"\\begin{{ex}}\n{h}{c['de_bai']}\n\\choice\n{ops}\n\\end{{ex}}\n")
    for c in de["tf"]:
        h = "".join(f"\\hinhweb{{{x}}}\n" for x in c.get("hinh", []))
        ys = "\n".join("{" + ("\\True " if c["y"].get(y, ("", None))[1] is True else "") + c["y"].get(y, ("", None))[0] + "}"
                       for y in "abcd")
        kq.append(f"\\begin{{ex}}\n{h}{c['de_bai']}\n\\choiceTFt\n{ys}\n\\end{{ex}}\n")
    return "\n".join(kq)


# ---------------------------------------------------------------- PHIẾU GẮN MÃ LỖI
def _luu_tam(token: str, tieu_de: str, chuong: str, de: dict):
    import json
    THU_MUC_TAM.mkdir(parents=True, exist_ok=True)
    (THU_MUC_TAM / f"{token}.json").write_text(json.dumps(
        {"tieu_de": tieu_de, "chuong": chuong, "mc": [c["tex"] for c in de["mc"]], "tf": [c["tex"] for c in de["tf"]]},
        ensure_ascii=False), encoding="utf-8")


def _doc_tam(token: str) -> dict | None:
    import json
    p = THU_MUC_TAM / f"{token}.json"
    return json.loads(p.read_text(encoding="utf-8")) if _RE_TOKEN.fullmatch(token or "") and p.exists() else None


def them_canh_bao(xlsx: bytes, canh_bao: list) -> bytes:
    if not canh_bao:
        return xlsx
    from openpyxl import load_workbook
    wb = load_workbook(io.BytesIO(xlsx))
    ws = wb.create_sheet("Cảnh báo", 1)
    ws.column_dimensions["A"].width = 120
    ws.append(["Cô kiểm tra các chỗ sau trước khi tải phiếu lên:"])
    for c in canh_bao:
        ws.append([c])
    out = io.BytesIO(); wb.save(out)
    return out.getvalue()


def _phieu(de: dict, chuong: str, ten_file: str) -> bytes:
    import uuid
    from openpyxl import load_workbook
    from openpyxl.styles import Font
    from app.services import de_excel_service as E
    if not de["mc"] and not de["tf"]:
        raise ValueError("Không thấy câu nào (cần mục “PHẦN I/II” và “Câu 1.” trong Word, hoặc \\begin{ex} ... \\choice{..}{..}{..}{..} ... \\end{ex} trong LaTeX).")
    token = uuid.uuid4().hex
    tieu = de["tieu_de"] or Path(ten_file).stem
    _luu_tam(token, tieu, chuong, de)
    wb = load_workbook(io.BytesIO(E.tao_mau(chuong, {**de, "tieu_de": tieu})))
    ws = wb["Thông tin"]
    ws["A3"], ws["B3"] = "Mã đề tạm", token
    ws["A3"].font = Font(bold=True)
    ws["B4"] = ("Phiếu này chỉ để cô gắn ĐƠN VỊ và MÃ LỖI (ô vàng). Đề, phương án, đáp án lấy từ file Word/LaTeX đã tải lên "
                "(đề nằm ở dạng LaTeX, web chèn mã lỗi vào đó). Cột Đáp án chỉ điền khi file gốc chưa đánh dấu. "
                "Đừng xóa dòng, đừng đổi “Mã đề tạm”.")
    out = io.BytesIO(); wb.save(out)
    return them_canh_bao(out.getvalue(), de["canh_bao"])


def word_sang_phieu(noi_dung: bytes, chuong: str, ten_file: str = "") -> bytes:
    from app.services import de_excel_service as E
    w = E.doc_word(noi_dung, ten_file)
    de = doc_latex(latex_tu_word(w), ten_file)
    de["tieu_de"] = w["tieu_de"]
    de["canh_bao"] = list(w["canh_bao"]) + de["canh_bao"]
    return _phieu(de, chuong, ten_file)


def latex_sang_phieu(noi_dung: bytes, chuong: str, ten_file: str = "") -> bytes:
    return _phieu(doc_latex(noi_dung, ten_file), chuong, ten_file)


latex_sang_excel = latex_sang_phieu      # tên cũ (đường dẫn trong bai_giao.py của gói trước)


def la_phieu(xlsx: bytes) -> bool:
    return _token_phieu(xlsx) is not None


def _token_phieu(xlsx: bytes):
    from openpyxl import load_workbook
    try:
        ws = load_workbook(io.BytesIO(xlsx), data_only=True)["Thông tin"]
        for r in ws.iter_rows(min_row=1, max_row=4, values_only=True):
            if str(r[0] or "").strip() == "Mã đề tạm" and _RE_TOKEN.fullmatch(str(r[1] or "").strip()):
                return str(r[1]).strip()
    except Exception:
        pass
    return None


def _chen_nhom(blk: str, m, sua: dict) -> str:
    r"""sua = {chỉ số nhóm: (khoa hoặc None, bắt buộc có \\True?)}; chèn \\khoaloi{khoa} ngay sau '{' như math_type.gan_loi."""
    vt = _vi_tri_nhom(blk, m)
    for i in sorted(sua, reverse=True):
        khoa, dat_true = sua[i]
        a, b = vt[i]
        nd = blk[a:b]
        if khoa:
            nd = re.sub(r"\\khoaloi\{[^}]*\}[ \t]*", "", nd)
        if dat_true and not re.search(r"\\True\b", nd):
            nd = "\\True " + nd.lstrip()
        if khoa:
            nd = f"\\khoaloi{{{khoa}}} " + nd.lstrip()
        blk = blk[:a] + nd + blk[b:]
    return blk


def nap_phieu(user_id: str, xlsx: bytes) -> dict:
    """Phiếu đã gắn mã lỗi -> chèn vào LaTeX -> đọc bằng answer_parser_service -> lưu đề. Lỗi: ném ValueError (mỗi dòng một lỗi)."""
    import json
    import uuid
    from openpyxl import load_workbook
    from app.services import answer_parser_service as P
    from app.services import de_excel_service as E
    from app.services import history_service, latex_service
    token = _token_phieu(xlsx)
    tam = _doc_tam(token)
    if not tam:
        raise ValueError("Phiếu này đã quá hạn hoặc không phải phiếu do web tạo. Cô tải lại file Word/LaTeX để nhận phiếu mới.")
    chuong, tieu = tam["chuong"], tam["tieu_de"]
    dv, bang, chung = E._don_vi(chuong), E._bang(chuong), E._ma_chung()
    wb = load_workbook(io.BytesIO(xlsx), data_only=True)
    loi = []

    def so(x):
        try:
            return int(float(x))
        except Exception:
            return None

    hang_mc = {so(r[0]): list(r) + [None] * 14 for r in wb["Trắc nghiệm"].iter_rows(min_row=2, values_only=True) if so(r[0])}
    hang_tf = {(so(r[0]), str(r[2] or "").strip().lower()): list(r) + [None] * 9
               for r in wb["Đúng-Sai"].iter_rows(min_row=2, values_only=True) if so(r[0])}

    khoi = []        # (loai, nội dung LaTeX đã chèn mã, mã năng lực, thông tin thêm)
    for n, blk in enumerate(tam["mc"], 1):
        t = f"Trắc nghiệm, câu {n}"
        r = hang_mc.get(n)
        if not r:
            loi.append(f"{t}: thiếu dòng trong phiếu (đừng xóa dòng).")
            continue
        m = re.search(r"\\choice(?![A-Za-z])", blk)
        nhom = [blk[a:b] for a, b in _vi_tri_nhom(blk, m)]
        dap_tex = [("ABCD"[i]) for i, g in enumerate(nhom) if re.search(r"\\True\b", g)]
        dap_xl = str(r[6] or "").strip().upper()
        if len(dap_tex) == 1:
            dap = dap_tex[0]
            if dap_xl and dap_xl != dap:
                loi.append(f"{t}: đáp án trong phiếu ({dap_xl}) khác đáp án đánh dấu trong file gốc ({dap}). Sửa một trong hai cho khớp.")
        elif dap_xl in ("A", "B", "C", "D") and not dap_tex:
            dap = dap_xl
        else:
            loi.append(f"{t}: chưa có đáp án đúng (file gốc chưa đánh dấu, cột Đáp án trong phiếu chưa điền A/B/C/D).")
            continue
        mnl = E._don_vi_o(r[7], dv, chuong)
        if not mnl:
            loi.append(f"{t}: Đơn vị “{r[7] or 'để trống'}” không có trong chương {chuong} (ghi 3 số, vd 040).")
        sua = {"ABCD".index(dap): (None, True)}
        for i, ch in enumerate("ABCD"):
            if ch == dap:
                continue
            khoa, e = E._chuan_ma(r[8 + i], chuong, dv, bang, chung)
            if e:
                loi.append(f"{t}, mã lỗi {ch}: {e}.")
            elif khoa:
                sua[i] = (khoa, False)
        khoi.append(("MC", _chen_nhom(blk, m, sua), mnl, {}))

    for n, blk in enumerate(tam["tf"], 1):
        t = f"Đúng-Sai, câu {n}"
        m = _RE_TF.search(blk)
        nhom = [blk[a:b] for a, b in _vi_tri_nhom(blk, m)]
        dung_tex = [bool(re.search(r"\\True\b", g)) for g in nhom]
        sua, ma_loi, don_vi_y = {}, {}, {}
        for i, y in enumerate("abcd"):
            r = hang_tf.get((n, y))
            if not r:
                loi.append(f"{t} ý {y}: thiếu dòng trong phiếu (đừng xóa dòng).")
                continue
            ds = E._bool(r[4])
            if any(dung_tex):
                if ds is not None and ds != dung_tex[i]:
                    loi.append(f"{t} ý {y}: Đ/S trong phiếu khác đánh dấu trong file gốc. Sửa một trong hai cho khớp.")
                dung = dung_tex[i]
            elif ds is not None:
                dung = ds
            else:
                dung = False       # file gốc không đánh dấu ý nào đúng và phiếu để trống: coi là Sai
            mnl_y = E._don_vi_o(r[5], dv, chuong)
            if not mnl_y:
                loi.append(f"{t} ý {y}: Đơn vị “{r[5] or 'để trống'}” không có trong chương {chuong}.")
                continue
            khoa, e = E._chuan_ma(r[6], chuong, dv, bang, chung)
            if e:
                loi.append(f"{t} ý {y}, mã lỗi: {e}.")
                continue
            if khoa:
                full = khoa if "." in khoa else f"{mnl_y}.{khoa}"
                ma_loi[y] = full
            else:
                full = mnl_y
            don_vi_y[y] = mnl_y
            sua[i] = (full, dung)
        if len(sua) == 4:
            khoi.append(("TF", _chen_nhom(blk, m, sua), next(iter(don_vi_y.values())),
                         {"ma_loi": ma_loi, "don_vi_y": don_vi_y}))
    if loi:
        raise ValueError("\n".join(loi[:15]) + (f"\n… còn {len(loi) - 15} lỗi nữa." if len(loi) > 15 else ""))

    ds = []
    for i, (loai, blk, mnl, them) in enumerate(khoi, 1):
        try:
            c = P.trich_dap_an(blk)
        except P.AnswerParseError as e:
            raise ValueError(f"{'Trắc nghiệm' if loai == 'MC' else 'Đúng-Sai'}: web chưa đọc được câu này: {e}")
        hinh = re.findall(r"\\hinhweb\{([0-9a-f]{20})\}", blk)
        c["de_bai"] = re.sub(r"\\hinhweb\{[^}]*\}\s*", "", c.get("de_bai") or "").strip()
        c.update({"so_thu_tu": i, "generator_id": f"XL_{chuong}_{loai}{i:02d}", "ma_nang_luc": mnl, "ngoai_yccd": False})
        if loai == "TF":
            c["ma_loi"], c["don_vi_y"], c["ma_loi_hai_chieu"] = them["ma_loi"], them["don_vi_y"], True
        if hinh:
            c["hinh"] = hinh
        ds.append(c)

    noi_dung = "\\providecommand{\\hinhweb}[1]{}\n\n" + "\n".join(b for _, b, _, _ in khoi).replace("\\hinhweb", "\\hinhweb")
    tex = latex_service.build_latex_document(tieu, noi_dung, lop=int(chuong[1:3]), role="teacher")
    de_id = history_service.luu_de_da_sinh(
        user_id=user_id, conversation_id=str(uuid.uuid4()), lop=chuong[1:3], role="teacher", loai_he_so=None, ki_thi=None,
        pham_vi_chuong=chuong, blueprint={"tieu_de": tieu, "tai_len_latex": chuong})
    if not de_id:
        raise RuntimeError("Không lưu được đề (xem log máy chủ).")
    THU_MUC_DE.mkdir(parents=True, exist_ok=True)
    f_dapan = THU_MUC_DE / f"{de_id}_dapan.json"
    f_dapan.write_text(json.dumps(ds, ensure_ascii=False, indent=1), encoding="utf-8")
    f_tex = THU_MUC_DE / f"{de_id}.tex"
    f_tex.write_text(tex, encoding="utf-8")
    history_service.luu_file_de(de_id, "dapan_json", str(f_dapan))
    history_service.luu_file_de(de_id, "tex", str(f_tex))
    return {"de_id": de_id, "so_cau": len(ds), "tieu_de": tieu}
