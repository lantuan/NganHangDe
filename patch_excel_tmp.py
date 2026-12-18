from pathlib import Path
R = Path.cwd()
p = R / "app/routers/quan_tri.py"
s = p.read_text(encoding="utf-8")
if "tai_excel" not in s:
    s = s.replace("import secrets\n", "import io\nimport secrets\nfrom urllib.parse import quote\n", 1)
    s = s.replace("from fastapi.responses import HTMLResponse, JSONResponse, RedirectResponse",
                  "from fastapi.responses import HTMLResponse, JSONResponse, RedirectResponse, Response", 1)
    s += '''

# ======================================================
# XUAT EXCEL (18/12/2026): chi gom ho ten, email, khoi, lop, dong y chia se.
# KHONG co mat khau (he thong khong luu mat khau doc duoc).
# ======================================================
def _xlsx(cac_sheet: dict) -> bytes:
    """cac_sheet: {ten_sheet: [dong profiles]} -> noi dung .xlsx"""
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment
    wb = Workbook()
    wb.remove(wb.active)
    tieu_de = ["STT", "Họ tên", "Email", "Khối", "Lớp", "Chia sẻ dữ liệu"]
    dong_y = {True: "Đã đồng ý", False: "Không đồng ý"}
    for ten, ds in cac_sheet.items():
        ws = wb.create_sheet(("".join(c for c in ten if c not in "[]:*?/\\\\") or "Sheet")[:31])
        ws.append(tieu_de)
        for c in ws[1]:
            c.font = Font(bold=True)
            c.fill = PatternFill("solid", fgColor="D9E1F2")
            c.alignment = Alignment(horizontal="center")
        for i, h in enumerate(ds, 1):
            ws.append([i, h.get("ho_ten") or "", h.get("email") or "", h.get("khoi") or "",
                       h.get("lop") or "", dong_y.get(h.get("dong_y_chia_se"), "Chưa trả lời")])
        for cot, rong in zip("ABCDEF", (6, 30, 36, 8, 10, 18)):
            ws.column_dimensions[cot].width = rong
        ws.freeze_panes = "A2"
    buf = io.BytesIO()
    wb.save(buf)
    return buf.getvalue()


def _tra_xlsx(noi_dung: bytes, ten_tep: str):
    return Response(
        content=noi_dung,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": "attachment; filename*=UTF-8''" + quote(ten_tep)},
    )


def _hoc_sinh_lop(khoi: str, lop: str) -> list:
    r = (supabase.table("profiles").select(_COT).eq("khoi", khoi).eq("lop", lop)
         .eq("vai_tro", "hoc_sinh").order("ho_ten").execute())
    return r.data or []


@router.get("/gv/lop/{khoi}/{lop}/tai-excel")
def tai_excel_lop(request: Request, khoi: str, lop: str):
    user = get_current_user(request)
    chan = yeu_cau_giao_vien(request, user)
    if chan is not None:
        return chan
    la_quan_tri = lay_vai_tro(request, user) == "quan_tri"
    if not _lop_hop_le(khoi, lop):
        return RedirectResponse("/gv/lop", status_code=303)
    if not la_quan_tri and classroom_service.lay_giao_vien_cua_lop(khoi, lop) != user.id:
        from fastapi import HTTPException
        raise HTTPException(status_code=403, detail="Ban khong phu trach lop nay.")
    try:
        ds = _hoc_sinh_lop(khoi, lop)
    except Exception as e:
        print("LOI XUAT EXCEL LOP:", e)
        ds = []
    return _tra_xlsx(_xlsx({f"{khoi}{lop}": ds}), f"DanhSach_{khoi}{lop}.xlsx")


@router.get("/gv/quan-tri/tai-excel-tat-ca")
def tai_excel_tat_ca(request: Request):
    """Moi lop mot sheet (chi lop co hoc sinh) + sheet 'Chua co lop'."""
    user = get_current_user(request)
    chan = yeu_cau_quan_tri(request, user)
    if chan is not None:
        return chan
    cac = {}
    try:
        tat_ca = (supabase.table("profiles").select(_COT).eq("vai_tro", "hoc_sinh")
                  .order("ho_ten").limit(5000).execute().data or [])
    except Exception as e:
        print("LOI XUAT EXCEL TAT CA:", e)
        tat_ca = []
    for khoi, ds_lop in DANH_SACH_LOP.items():
        for lop in ds_lop:
            ds = [h for h in tat_ca if h.get("khoi") == khoi and h.get("lop") == lop]
            if ds:
                cac[f"{khoi}{lop}"] = ds
    chua = [h for h in tat_ca if not (h.get("khoi") and h.get("lop"))]
    if chua:
        cac["Chưa có lớp"] = chua
    if not cac:
        cac["Trống"] = []
    return _tra_xlsx(_xlsx(cac), "DanhSach_TatCaLop.xlsx")


@router.get("/gv/quan-tri/tai-excel-tim")
def tai_excel_tim(request: Request, q: str = "", chua_lop: int = 0):
    user = get_current_user(request)
    chan = yeu_cau_quan_tri(request, user)
    if chan is not None:
        return chan
    q = _sach(q)
    try:
        tr = supabase.table("profiles").select(_COT)
        if chua_lop:
            tr = tr.eq("vai_tro", "hoc_sinh").or_("khoi.is.null,lop.is.null,khoi.eq.,lop.eq.")
        elif q:
            tr = tr.or_(f"email.ilike.%{q}%,ho_ten.ilike.%{q}%")
        else:
            return RedirectResponse("/gv/lop", status_code=303)
        ds = tr.order("ho_ten").limit(1000).execute().data or []
    except Exception as e:
        print("LOI XUAT EXCEL TIM:", e)
        ds = []
    return _tra_xlsx(_xlsx({"Danh sách": ds}), "DanhSach_TimKiem.xlsx")
'''
    p.write_text(s, encoding="utf-8")

t = R / "app/templates/teacher/lop_hoc_sinh.html"
h = t.read_text(encoding="utf-8")
if "tai-excel" not in h:
    nut = '''<div class="mb-stack-md flex flex-wrap gap-stack-sm">
{% if khoi %}<a href="/gv/lop/{{ khoi }}/{{ lop | urlencode }}/tai-excel" class="px-stack-md py-stack-sm bg-primary-container text-on-primary-container rounded-full font-label-md">Tải Excel lớp này</a>
{% elif la_quan_tri %}<a href="/gv/quan-tri/tai-excel-tim?q={{ q | urlencode }}&chua_lop={{ 1 if chua_lop else 0 }}" class="px-stack-md py-stack-sm bg-primary-container text-on-primary-container rounded-full font-label-md">Tải Excel danh sách này</a>{% endif %}
{% if la_quan_tri %}<a href="/gv/quan-tri/tai-excel-tat-ca" class="px-stack-md py-stack-sm border border-primary-container text-primary-container rounded-full font-label-md">Tải tất cả các lớp (mỗi lớp một sheet)</a>{% endif %}
</div>

'''
    marker = '{% if la_quan_tri and not khoi %}'
    assert marker in h
    h = h.replace(marker, nut + marker, 1)
    t.write_text(h, encoding="utf-8")

l = R / "app/templates/teacher/lop.html"
x = l.read_text(encoding="utf-8")
if "tai-excel-tat-ca" not in x:
    a = '<a class="px-stack-md py-stack-sm text-primary-container font-semibold" href="/gv/quan-tri/tim?chua_lop=1">Học sinh chưa có lớp</a>'
    assert a in x
    x = x.replace(a, a + '\n<a class="px-stack-md py-stack-sm text-primary-container font-semibold" href="/gv/quan-tri/tai-excel-tat-ca">Tải Excel tất cả các lớp</a>', 1)
    l.write_text(x, encoding="utf-8")
print("OK")

# ghi so tay + sua test
c = R / "docs/16_CHANGELOG.md"
if c.exists():
    k = c.read_text(encoding="utf-8")
    if "Xuất Excel danh sách học sinh" not in k:
        dong = "- Xuất Excel danh sách học sinh (18/12/2026, CLAUDE THÊM): `GET /gv/lop/{khoi}/{lop}/tai-excel` (quản trị mọi lớp; giáo viên lớp mình phụ trách), `GET /gv/quan-tri/tai-excel-tat-ca` (mỗi lớp một sheet + sheet \"Chưa có lớp\"), `GET /gv/quan-tri/tai-excel-tim`. Cột: STT, Họ tên, Email, Khối, Lớp, Chia sẻ dữ liệu. Không có mật khẩu. File: `app/routers/quan_tri.py`.\n"
        mốc = "- Test: `tests/test_quan_tri.py`."
        if mốc in k:
            k = k.replace(mốc, dong + mốc, 1)
            c.write_text(k, encoding="utf-8")
tt = R / "tests/test_quan_tri.py"
if tt.exists():
    z = tt.read_text(encoding="utf-8").replace("assert len(cac) == 6", "assert len(cac) == 9")
    tt.write_text(z, encoding="utf-8")
