r"""
CN_GradeAnswer (buoc chuan bi) — trich dap an tu latex_block co san,
KHONG can sua tung ham sinh cau trong ngan hang de (data/python_bank).

Dua vao cac macro dung chung do math_type.py tao ra (MC_SA_answer_text /
MC_SA_answer_const):
- \choice{...}{...}{...}{...} : cau trac nghiem 4 phuong an. Dap an dung
  duoc danh dau bang \True ngay dau noi dung, TRUOC khi 4 phuong an bi
  xao tron thu tu (random.shuffle) — nen \True luon di theo dung dap an
  bat ke no roi vao vi tri A/B/C/D nao.
- \shortans{...} hoac \shortans[N]{...} : cau tra loi ngan. Noi dung ben
  trong DA la dap an thuan (math_type.py da tu .replace("\True","") truoc
  khi ghep vao \shortans, xem MC_SA_answer_text).
- \loigiai{...} : loi giai chi tiet — dung lam ngu canh cham cau tu luan
  (CHV_Grader) va hien thi lai cho hoc sinh sau khi cham.
- \choiceTFn[N] hoac \choiceTFt, theo sau la 4 khoi {...} (a/b/c/d) : cau
  Dung/Sai. Moi khoi la 1 menh de doc lap, dung/sai rieng biet, danh dau
  bang \True o dau noi dung y HET nhu \choice (xem TF_baitoan_du /
  phatbieu_giai trong math_type.py — da kiem chung tren generator that
  L10_C1_TF_A_01 trong data/python_bank/toan10/L10_C1.py). Co the co 1-4
  y \True trong 4 y (khong bat buoc dung 1 y dung nhu \choice).
"""
import re


class AnswerParseError(Exception):
    pass


def _tim_khoi_dong(text: str, vi_tri_mo: int) -> tuple[str, int]:
    r"""
    vi_tri_mo phai tro dung vao ky tu '{'. Dem ngoac { } long nhau (vi noi
    dung LaTeX ben trong, vd \frac{a}{b}, co the co nhieu cap {} long nhau)
    de tim dung dau '}' dong khop voi dau '{' mo dau.
    Tra ve (noi_dung_ben_trong_khong_ke_ngoac, vi_tri_ngay_sau_dau_dong).
    """
    if vi_tri_mo >= len(text) or text[vi_tri_mo] != "{":
        raise AnswerParseError(f"Vi tri {vi_tri_mo} khong phai ky tu '{{'")
    do_sau = 0
    i = vi_tri_mo
    while i < len(text):
        if text[i] == "{":
            do_sau += 1
        elif text[i] == "}":
            do_sau -= 1
            if do_sau == 0:
                return text[vi_tri_mo + 1:i], i + 1
        i += 1
    raise AnswerParseError("Ngoac { } khong can bang, khong tim duoc dau dong khop")


_RE_KHOA_LOI = re.compile(r"\\khoaloi\{([A-Za-z0-9_.]+)\}[ \t]*")
_RE_NN = re.compile(r"^\d{2}$")


def tach_khoa_loi(noi_dung: str) -> tuple[str, str | None]:
    r"""
    02/12/2026 (docs/31): phuong an nhieu (MC) / y sai (TF) co the mang macro an \khoaloi{KHOA}
    (math_type.loi / gan_loi). Tra ve (noi_dung_da_bo_macro, khoa hoac None).
    """
    m = _RE_KHOA_LOI.search(noi_dung)
    if not m:
        return noi_dung, None
    return (noi_dung[:m.start()] + noi_dung[m.end():]).strip(), m.group(1)


def _chuan_hoa_so_sanh_sa(text: str | None) -> str:
    r"""Chuan hoa de so cau tra loi hoc sinh voi gia tri nhieu: them \dfrac{a}{b} -> a/b, bo \left \right."""
    t = str(text or "")
    t = re.sub(r"\\[dt]?frac\{([^{}]*)\}\{([^{}]*)\}", r"\1/\2", t)
    t = t.replace("\\left", "").replace("\\right", "")
    return chuan_hoa_dap_an_ngan(t)


def trich_ma_loi_shortans(latex_block: str) -> dict[str, str]:
    r"""
    Cau tra loi ngan: cac dong an \khoaloiSA{gia tri nhieu}{KHOA} (math_type._dong_khoa_SA).
    Tra ve {gia_tri_da_chuan_hoa: KHOA}; gia tri duoc chuan hoa bang chuan_hoa_dap_an_ngan de so voi
    cau tra loi cua hoc sinh. Khong co -> {}.
    """
    kq: dict[str, str] = {}
    for m in re.finditer(r"\\khoaloiSA", latex_block):
        i = m.end()
        try:
            gia_tri, i = _tim_khoi_dong(latex_block, i)
            khoa, _ = _tim_khoi_dong(latex_block, i)
        except AnswerParseError:
            continue
        kq.setdefault(_chuan_hoa_so_sanh_sa(gia_tri), khoa.strip())
    return kq


def xac_dinh_ma_loi_sa(latex_block: str, tra_loi_hoc_sinh: str | None) -> str | None:
    """Cau SA sai -> khoa loi neu cau tra loi trung mot nhieu da biet, khong trung -> '00', bo trong -> '99'."""
    ts = _chuan_hoa_so_sanh_sa(tra_loi_hoc_sinh)
    if not ts:
        return "99"
    return trich_ma_loi_shortans(latex_block).get(ts, "00")


def _tim_tat_ca_khoi_lien_tiep(text: str, tu: int) -> list[str]:
    """Tu vi tri `tu`, doc lien tiep cac khoi {...} (bo qua khoang trang,
    xuong dong giua cac khoi). Dung lai ngay khi gap ky tu khong phai '{'."""
    ket_qua = []
    i = tu
    while i < len(text):
        while i < len(text) and text[i] in " \t\r\n":
            i += 1
        if i >= len(text) or text[i] != "{":
            break
        noi_dung, i = _tim_khoi_dong(text, i)
        ket_qua.append(noi_dung)
    return ket_qua


def _tim_vi_tri_sau_lenh(text: str, ten_lenh: str) -> int | None:
    r"""
    Tim vi tri ngay sau 1 ten lenh LaTeX (vd tim \choice nhung KHONG duoc
    khop nham vao \choiceTF, \choiceTFn...). Tra ve None neu khong co.
    """
    pattern = re.compile(re.escape(ten_lenh) + r"(?![A-Za-z])")
    m = pattern.search(text)
    if not m:
        return None
    return m.end()


def trich_dap_an_choice(latex_block: str) -> dict | None:
    r"""
    Trich dap an cho cau trac nghiem 4 phuong an (\choice{..}{..}{..}{..}).
    Tra ve {"dap_an_dung": "A"|"B"|"C"|"D", "phuong_an": {"A":.., "B":.., ...}}
    hoac None neu latex_block nay khong co \choice (vd la cau SA/TL/TF).
    """
    vi_tri = _tim_vi_tri_sau_lenh(latex_block, r"\choice")
    if vi_tri is None:
        return None
    khoi = _tim_tat_ca_khoi_lien_tiep(latex_block, vi_tri)
    if len(khoi) != 4:
        raise AnswerParseError(
            f"\\choice phai co dung 4 phuong an, tim duoc {len(khoi)}: {khoi}"
        )
    nhan = ["A", "B", "C", "D"]
    phuong_an = {}
    ma_loi = {}
    dap_an_dung = None
    for ky_hieu, noi_dung in zip(nhan, khoi):
        sach, khoa = tach_khoa_loi(noi_dung.strip())
        if sach.startswith(r"\True"):
            dap_an_dung = ky_hieu
            sach = sach[len(r"\True"):].strip()
        elif khoa:
            ma_loi[ky_hieu] = khoa      # khoa theo chu SAU KHI XAO (khoa di theo chinh phuong an nhieu)
        phuong_an[ky_hieu] = sach
    if dap_an_dung is None:
        raise AnswerParseError("Khong tim thay \\True trong 4 phuong an cua \\choice")
    return {"dap_an_dung": dap_an_dung, "phuong_an": phuong_an, "ma_loi": ma_loi}


def trich_dap_an_shortans(latex_block: str) -> str | None:
    r"""
    Trich dap an cho cau tra loi ngan (\shortans{..} hoac \shortans[N]{..}).
    Tra ve chuoi dap an (da la text thuan) hoac None neu khong co \shortans.
    """
    m = re.search(r"\\shortans(?:\[[^\]]*\])?", latex_block)
    if not m:
        return None
    vi_tri = m.end()
    while vi_tri < len(latex_block) and latex_block[vi_tri] in " \t\r\n":
        vi_tri += 1
    if vi_tri >= len(latex_block) or latex_block[vi_tri] != "{":
        raise AnswerParseError("\\shortans khong co khoi {..} dap an theo sau")
    noi_dung, _ = _tim_khoi_dong(latex_block, vi_tri)
    return noi_dung.strip()


def trich_dap_an_tf(latex_block: str) -> dict | None:
    r"""
    Trich dap an cho cau Dung/Sai (\choiceTFn[N]{..}{..}{..}{..} hoac
    \choiceTFt{..}{..}{..}{..}). 4 khoi tuong ung 4 y a/b/c/d, moi khoi
    danh dau dung bang \True o dau noi dung (giong het \choice), NHUNG
    khac \choice o cho: co the co 1 den 4 y \True trong 4 y (khong bat
    buoc dung 1 dap an dung nhu MC).

    Tra ve:
    {
        "dap_an_dung": {"a": True/False, "b": ..., "c": ..., "d": ...},
        "phat_bieu": {"a": "...", "b": "...", "c": "...", "d": "..."}
    }
    hoac None neu latex_block nay khong co \choiceTFn/\choiceTFt (vd la
    cau MC/SA/TL).
    """
    m = re.search(r"\\choiceTFn\[[1-4]\]|\\choiceTFt", latex_block)
    if not m:
        return None
    vi_tri = m.end()
    khoi = _tim_tat_ca_khoi_lien_tiep(latex_block, vi_tri)
    if len(khoi) != 4:
        raise AnswerParseError(
            f"\\choiceTFn/\\choiceTFt phai co dung 4 y a/b/c/d, tim duoc {len(khoi)}: {khoi}"
        )
    nhan = ["a", "b", "c", "d"]
    dap_an_dung = {}
    phat_bieu = {}
    ma_loi = {}
    don_vi_y = {}   # {y: ma_nang_luc co muc} tu math_type.y_dung / y_sai (y nao khong gan thi khong co)
    for ky_hieu, noi_dung in zip(nhan, khoi):
        sach, khoa = tach_khoa_loi(noi_dung.strip())
        dung = sach.startswith(r"\True")
        if dung:
            sach = sach[len(r"\True"):].strip()
        if khoa:
            if "." in khoa:                       # y_sai: <ma nang luc>.<NN>
                don_vi_y[ky_hieu] = khoa.rsplit(".", 1)[0]
                if not dung:
                    ma_loi[ky_hieu] = khoa        # ma day du
            elif _RE_NN.match(khoa):              # gan_loi cu: chi NN
                if not dung:
                    ma_loi[ky_hieu] = khoa
            else:                                 # y_dung: chi co don vi
                don_vi_y[ky_hieu] = khoa
        dap_an_dung[ky_hieu] = dung
        phat_bieu[ky_hieu] = sach
    return {"dap_an_dung": dap_an_dung, "phat_bieu": phat_bieu, "ma_loi": ma_loi, "don_vi_y": don_vi_y}


def _xoa_khoi_dap_an_an(text: str, ten_lenh: str) -> str:
    r"""XOA moi khoi `ten_lenh[..]{..}` (vd \SA[4]{..}, \shortans{..})
    con SOT LAI trong de bai - truong hop nhieu y
    ngan nam long trong 1 \begin{listEX}...\end{listEX} (xem
    TL_answer_const/TL_answer_text trong data/python_bank/math_type.py),
    khac voi truong hop 1 \shortans duy nhat lam dap an ca cau (truong
    hop do da bi cat truoc boi _MOC_BAT_DAU_DAP_AN, khong con toi day).
    Tranh lo dap an ra man hinh truoc khi hoc sinh nop bai.

    SUA 29/09/2026 - co Lan chot: truoc day thay bang chuoi "......" cho
    giong o dien dap an trong file PDF. Nhung tren web cau tu luan hoc
    sinh lam ra GIAY, khong go vao dau ca, nen day cham chi lam de bai
    roi rac: "Tinh so do goc ACB. ...... - Tinh khoang cach ...".
    Nay xoa han; moi y van xuong dong rieng vi \begin{listEX} da duoc
    doi thanh danh sach HTML (xem xuLyDanhSach trong lam_bai.html)."""
    ket_qua = []
    pattern = re.compile(re.escape(ten_lenh) + r"(?![A-Za-z])(?:\[[^\]]*\])?")
    i = 0
    while True:
        m = pattern.search(text, i)
        if not m:
            ket_qua.append(text[i:])
            break
        ket_qua.append(text[i:m.start()])
        vi_tri = m.end()
        while vi_tri < len(text) and text[vi_tri] in " \t\r\n":
            vi_tri += 1
        if vi_tri >= len(text) or text[vi_tri] != "{":
            # Khong co khoi {..} theo sau (bat thuong) - giu nguyen text
            # nhu cu, tranh vong lap vo han.
            ket_qua.append(text[m.start():vi_tri])
            i = vi_tri
            continue
        _, i = _tim_khoi_dong(text, vi_tri)
        # KHONG chen gi ca - xem ghi chu o dau ham.
    return "".join(ket_qua)


def _rut_gon_immini(text: str) -> str:
    r"""Thay `\immini{TEXT}{HINH}` bang chinh TEXT - \immini la macro 2
    tham so: tham so 1 la noi dung cau hoi (chu, doc duoc), tham so 2 la
    hinh ve (thuong la \begin{tikzpicture}...) khong the render tren
    MathJax. Giu lai TEXT de hoc sinh con doc duoc de bai, bo hang hinh
    ve (co_hinh_ve flag da bao hoc sinh xem PDF de xem hinh)."""
    ket_qua = []
    pattern = re.compile(r"\\immini(?![A-Za-z])")
    i = 0
    while True:
        m = pattern.search(text, i)
        if not m:
            ket_qua.append(text[i:])
            break
        ket_qua.append(text[i:m.start()])
        vi_tri = m.end()
        while vi_tri < len(text) and text[vi_tri] in " \t\r\n":
            vi_tri += 1
        # SUA 01/10/2026 (co Lan): bo qua tham so tuy chon \immini[thm]{...}{...}
        # (cau Dung/Sai co hinh do math_type.TF_dothi_de sinh ra) - truoc day
        # "[thm]" lam ham dung lai, web hien nguyen chu "\immini[thm]{".
        if vi_tri < len(text) and text[vi_tri] == "[":
            dong = text.find("]", vi_tri)
            if dong != -1:
                vi_tri = dong + 1
                while vi_tri < len(text) and text[vi_tri] in " \t\r\n":
                    vi_tri += 1
        if vi_tri >= len(text) or text[vi_tri] != "{":
            ket_qua.append(text[m.start():vi_tri])
            i = vi_tri
            continue
        try:
            noi_dung_chu, vi_tri2 = _tim_khoi_dong(text, vi_tri)
        except AnswerParseError:
            # de bai bi cat giua \immini{...} (cau Dung/Sai: de bai dung o
            # \choiceTFt nam TRONG \immini) - bo lenh, giu phan chu con lai
            ket_qua.append(text[vi_tri + 1:])
            break
        while vi_tri2 < len(text) and text[vi_tri2] in " \t\r\n":
            vi_tri2 += 1
        if vi_tri2 < len(text) and text[vi_tri2] == "{":
            _, vi_tri2 = _tim_khoi_dong(text, vi_tri2)
        ket_qua.append(noi_dung_chu)
        i = vi_tri2
    return "".join(ket_qua)


_MOC_BAT_DAU_DAP_AN = [
    r"\\choiceTFn\[[1-4]\]",
    r"\\choiceTFt",
    r"\\shortans(?:\[[^\]]*\])?",
    r"\\choice(?![A-Za-z])",
    r"\\loigiai",
]


def trich_de_bai(latex_block: str) -> dict:
    r"""
    Trich phan "de bai" (noi dung cau hoi hien thi cho hoc sinh, TRUOC khi
    co dap an) tu 1 latex_block — dung cho trang lam bai truc tiep tren
    web (khac PDF: PDF nhung nguyen latex_block vao document, web can
    tach rieng phan de bai vi \choice/\shortans/\choiceTFn KHONG hien thi
    y nguyen, ma render lai thanh nut bam/o nhap).

    Lay tu sau "\begin{ex}" (bo qua dong "%%[?]" hoac "%%[ID ham]" neu co) den truoc lenh
    dap an dau tien gap duoc (\choice, \shortans, \choiceTFn, \choiceTFt).
    \loigiai cung duoc tinh la 1 moc chan (an toan cho ca cau TL - khong
    co choice/shortans/choiceTFn nao ca - de khong bi loi nguyen phan loi
    giai/dap an vao de bai, xem bug thuc te 17/08).

    Tra ve {"de_bai": "...", "co_hinh_ve": True/False}. co_hinh_ve=True
    nghia la de bai co nhung phan khong the ve lai bang MathJax (hinh ve
    TikZ qua \immini, \includegraphics...) — cau nay TAM THOI khong dua
    vao lam bai truc tiep tren web, chi xuat PDF nhu cu.
    """
    m = re.search(r"\\begin\{(?:ex|bt)\}", latex_block)   # bt = moi truong tu luan (13/10/2026)
    bat_dau = m.end() if m else 0

    vi_tri_dap_an = [
        mm.start() + bat_dau
        for pat in _MOC_BAT_DAU_DAP_AN
        if (mm := re.search(pat, latex_block[bat_dau:]))
    ]
    ket_thuc = min(vi_tri_dap_an) if vi_tri_dap_an else len(latex_block)

    de_bai = latex_block[bat_dau:ket_thuc]
    de_bai = re.sub(r"^\s*%%\[[^\]\n]*\]\s*\n?", "", de_bai).strip()   # %%[?] hoac %%[ID ham sinh cau]

    co_hinh_ve = bool(re.search(r"\\immini|\\includegraphics|\\begin\{tikzpicture\}", de_bai))
    # GIU LAI ma nguon hinh ve. Truoc day hinh bi vut di va cau bi danh dau
    # "web chua hien duoc" - nhung bo hinh la doi luon MUC DO cua cau (bai
    # do thi ham bac hai ma khong co do thi thi khong con la cau nhin hinh
    # doc dinh nua). Nay giu lai de dich ra anh cho web.
    #
    # SUA 29/09/2026: hinh phai tim trong CA PHAN CAU HOI (tu dau cau toi
    # truoc \loigiai), khong chi trong de_bai. Cau Dung/Sai co hinh duoc
    # math_type.TF_baitoan_du xep theo kieu
    #     \immini[thm]{ de ... \choiceTFt{a}{b}{c}{d} }{ HINH }
    # tuc HINH nam SAU \choiceTFt - ma de_bai bi cat ngay tai \choiceTFt,
    # nen moi cau Dung/Sai co hinh deu MAT HINH tren web (lop 12 chuong 6
    # la noi phat hien; cac cau hinh hoc Dung/Sai lop 11 cung dinh).
    # Hinh cua LOI GIAI nam sau \loigiai nen van khong bi lay nham.
    m_lg = re.search(r"\\loigiai", latex_block[bat_dau:])
    phan_cau_hoi = latex_block[bat_dau: bat_dau + m_lg.start()] if m_lg else latex_block[bat_dau:]
    hinh_tikz = re.findall(r"\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}", phan_cau_hoi, flags=re.S)
    co_hinh_ve = co_hinh_ve or bool(hinh_tikz)

    # Cau TL nhieu y ngan (\begin{listEX}...\item... \SA[..]{..}...\end{listEX}
    # - xem TL_answer_const/TL_answer_text) khong bi chan boi cac moc o
    # tren (vi \SA la bi danh cua \shortans nhung nam LONG trong listEX,
    # khong phai dap an duy nhat cua ca cau). Don dep de hien thi duoc,
    # khong lo tung dap an con:
    de_bai = _xoa_khoi_dap_an_an(de_bai, r"\SA")
    de_bai = _xoa_khoi_dap_an_an(de_bai, r"\shortans")
    # SUA 29/09/2026 (co Lan: "gach dau dong cac y van khong dat. Cac y
    # thi tung y la 1., 2., ... con tu luan thi cac cau la a), b)"):
    # truoc day o day xoa \begin{listEX} va doi MOI \item thanh "- " ->
    # tren web y tu luan hien "- Tim toa do...", cau trac nghiem liet ke
    # menh de (enumerate) hien "1. - P(3). - P(1/5)..." dinh mot muc.
    # Nay GIU NGUYEN moi truong danh sach; lam_bai.html (xuLyDanhSach) tu
    # danh nhan: listEX -> a), b), ...; enumerate -> 1., 2., ...;
    # itemize -> dau cham tron (giong PDF).
    de_bai = re.sub(r"\\begin\{listEXV\}", r"\\begin{listEX}", de_bai)
    de_bai = re.sub(r"\\end\{listEXV\}", r"\\end{listEX}", de_bai)
    de_bai = _rut_gon_immini(de_bai)
    de_bai = de_bai.strip()

    return {"de_bai": de_bai, "co_hinh_ve": co_hinh_ve, "hinh_tikz": hinh_tikz}


def trich_loi_giai(latex_block: str) -> str | None:
    r"""Trich noi dung trong \loigiai{...}. Tra ve None neu khong co."""
    vi_tri = _tim_vi_tri_sau_lenh(latex_block, r"\loigiai")
    if vi_tri is None:
        return None
    while vi_tri < len(latex_block) and latex_block[vi_tri] in " \t\r\n":
        vi_tri += 1
    if vi_tri >= len(latex_block) or latex_block[vi_tri] != "{":
        return None
    noi_dung, _ = _tim_khoi_dong(latex_block, vi_tri)
    # GIU NGUYEN (ke ca hinh TikZ): word_service dung truong nay de ve hinh loi
    # giai vao file Word. Ban cho web: loi_giai_cho_web() ben duoi.
    return noi_dung.strip()


def loi_giai_cho_web(loi_giai: str | None, lang: str = "vi") -> str | None:
    r"""Loi giai dua len WEB (SUA 01/10/2026, co Lan): \immini[thm]{CHU}{HINH} -> CHU;
    hinh TikZ con lai -> "(Hình vẽ: xem bản PDF)" (MathJax khong ve duoc TikZ).
    Chi dung o tang hien thi web - PDF va Word van dung loi giai nguyen ban."""
    if not loi_giai:
        return loi_giai
    t = _rut_gon_immini(loi_giai)
    return re.sub(r"\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}",
                  "(Figure: see the PDF version)" if lang == "en" else "(Hình vẽ: xem bản PDF)", t, flags=re.S)


def de_bai_cho_web(de_bai: str | None) -> str:
    r"""De bai dua len TRANG LAM BAI (cô Lan 22/10/2026, câu có ảnh bản đồ thật L10_C3_B6_VD036_MC_J_02): hinh TikZ
    nam NGAY TRONG de bai (khong boc \immini, vd \begin{center}<hinh>\end{center} giua phan dan va cau hoi) da duoc
    dich ra anh rieng (truong "hinh") - bo ma TikZ khoi chu de khong in ra nguyen van, bo luon khoi center rong con
    lai. PDF va Word van dung de bai nguyen ban."""
    if not de_bai:
        return de_bai or ""
    t = re.sub(r"\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}", "", de_bai, flags=re.S)
    t = re.sub(r"\\begin\{center\}\s*\\end\{center\}", "", t)
    return re.sub(r"\n{3,}", "\n\n", t).strip()


def chuan_hoa_dap_an_ngan(text: str | None) -> str:
    """
    Chuan hoa 1 chuoi dap an ngan (SA) de so sanh linh hoat giua dap an
    dung (trich tu latex_block) va dap an hoc sinh go tay: bo khoang
    trang dau/cuoi, bo dau $ (ky hieu cong thuc LaTeX), bo hoa/thuong,
    bo het khoang trang o giua.

    SUA 21/10/2026 (co Lan: "dong nhat cac truong, khong de mau thuan"): dau
    thap phan coi CHAM va PHAY nhu nhau (ngan hang viet "$-5,5$", phieu tra loi
    cua Bo co cot dau phay, mo hinh doc phieu / hoc sinh go tay co the ra "-5.5");
    "{,}" (dau phay trong LaTeX) cung la phay; dau tru Unicode "−" la "-".
    Dung chung cho cham tren web (/grade) va cham bang anh phieu (grade_photo_service).
    """
    if not text:
        return ""
    t = str(text).strip().strip("$").replace(" ", "").lower()
    return t.replace("{,}", ",").replace(".", ",").replace("−", "-")


def chuan_hoa_dap_an_tf(gia_tri) -> bool | None:
    """
    Chuan hoa 1 dap an TF hoc sinh gui len (tu Frontend, JSON) ve dung
    kieu bool de so sanh voi dap_an_dung (dict a/b/c/d -> True/False).
    Chap nhan: bool, "true"/"false", "dung"/"sai", "d"/"s", 1/0.
    Tra ve None neu khong nhan dien duoc (coi la chua tra loi).
    """
    if isinstance(gia_tri, bool):
        return gia_tri
    if gia_tri is None:
        return None
    if isinstance(gia_tri, (int, float)):
        return bool(gia_tri)
    text = str(gia_tri).strip().lower()
    if text in ("true", "dung", "đúng", "d", "1", "correct"):
        return True
    if text in ("false", "sai", "s", "0", "incorrect"):
        return False
    return None


_TIKZ = re.compile(r"\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}", re.S)


def _tach_hinh_khoi_chu(noi: str) -> tuple[str, list[str]]:
    r"""Tach hinh TikZ ra khoi noi dung mot phuong an / mot y.

    SUA 30/09/2026 (co Lan: "cac hinh nay o moi phuong an chon. nhung gio ko ra
    theo phuong an duoc"): cau "Hinh nao bieu dien mien nghiem" co HINH LA
    PHUONG AN. Truoc day ma TikZ nam nguyen trong chu phuong an -> web hien
    "Unknown environment 'tikzpicture'", con hinh bi don len phan de bai.
    Nay tach rieng de dich ra anh va dat dung vao o A/B/C/D. Ham sinh cu co
    boc them { } quanh hinh -> bo luon cap ngoac rong con sot.
    """
    hinh = _TIKZ.findall(noi or "")
    if not hinh:
        return noi, []
    chu = _TIKZ.sub("", noi)
    while True:
        moi = re.sub(r"\{\s*\}", "", chu)
        if moi == chu:
            break
        chu = moi
    return chu.strip(), hinh


def _bo_hinh_da_nam_trong(hinh_de: list[str], cac_noi: list[str]) -> list[str]:
    tat_ca = "\n".join(cac_noi)
    return [h for h in hinh_de if h not in tat_ca]


def trich_dap_an(latex_block: str) -> dict:
    r"""
    Ham tong hop dung cho 1 latex_block (1 cau hoi) — tu nhan dien loai cau:
    - Co \choiceTFn/\choiceTFt -> TF (dung/sai 4 y doc lap) — kiem tra
      TRUOC \choice vi \choiceTFn cung chua chu "choice" (dung negative
      lookahead trong trich_dap_an_choice de khong khop nham, nhung kiem
      tra TF truoc van an toan hon va ro rang hon ve thu tu uu tien).
    - Co \choice  -> MC (trac nghiem 4 phuong an)
    - Co \shortans -> SA (tra loi ngan)
    - Khong co ca 3 -> TL (tu luan)
    """
    de_bai = trich_de_bai(latex_block)

    tf = trich_dap_an_tf(latex_block)
    if tf is not None:
        phat_bieu, hinh_y = {}, {}
        for k, v in tf["phat_bieu"].items():
            phat_bieu[k], h = _tach_hinh_khoi_chu(v)
            if h:
                hinh_y[k] = h[0]
        kq = {
            "loai_cau": "TF",
            "dap_an_dung": tf["dap_an_dung"],
            "phat_bieu": phat_bieu,
            "ma_loi": tf["ma_loi"],
            "don_vi_y": tf["don_vi_y"],
            "loi_giai": trich_loi_giai(latex_block),
            **de_bai,
        }
        if hinh_y:
            kq["hinh_phat_bieu_tikz"] = hinh_y
            kq["hinh_tikz"] = _bo_hinh_da_nam_trong(de_bai["hinh_tikz"], list(tf["phat_bieu"].values()))
        return kq
    choice = trich_dap_an_choice(latex_block)
    if choice is not None:
        phuong_an, hinh_pa = {}, {}
        for k, v in choice["phuong_an"].items():
            phuong_an[k], h = _tach_hinh_khoi_chu(v)
            if h:
                hinh_pa[k] = h[0]
        kq = {
            "loai_cau": "MC",
            "dap_an_dung": choice["dap_an_dung"],
            "phuong_an": phuong_an,
            "ma_loi": choice["ma_loi"],
            "loi_giai": trich_loi_giai(latex_block),
            **de_bai,
        }
        if hinh_pa:
            kq["hinh_phuong_an_tikz"] = hinh_pa
            kq["hinh_tikz"] = _bo_hinh_da_nam_trong(de_bai["hinh_tikz"], list(choice["phuong_an"].values()))
        return kq
    shortans = trich_dap_an_shortans(latex_block)
    if shortans is not None:
        return {
            "loai_cau": "SA",
            "dap_an_dung": shortans,
            "ma_loi_sa": trich_ma_loi_shortans(latex_block),
            "loi_giai": trich_loi_giai(latex_block),
            **de_bai,
        }
    return {
        "loai_cau": "TL",
        "dap_an_dung": None,
        "loi_giai": trich_loi_giai(latex_block),
        **de_bai,
    }