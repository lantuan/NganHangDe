"""
Xuất Excel cho Phân tích lớp / Phân tích học sinh - CLAUDE THEM 15/12/2026, cô Lan duyệt lại.
Không tính lại gì cả: nhận đúng dict mà trang đang hiển thị (danh_gia_service.tinh / phan_tich_hs_service.tong_hop)
và ghi thành các sheet. Số liệu trong file = số liệu trên màn hình.
"""
import io
import re

from openpyxl import Workbook
from openpyxl.chart import BarChart, Reference
from openpyxl.chart.label import DataLabelList
from openpyxl.chart.series import DataPoint
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.properties import PageSetupProperties

_VIEN = Side(style="thin", color="9CA3AF")
_KHUNG = Border(left=_VIEN, right=_VIEN, top=_VIEN, bottom=_VIEN)
_TIEU_DE = PatternFill("solid", fgColor="DCE3F2")
_MAU = {"yeu": "FEE2E2", "can_cung_co": "FEF3C7", "vung": "DCFCE7"}
_TEN_NHOM = {"yeu": "Yếu", "can_cung_co": "Cần củng cố", "vung": "Vững", "chua_du_du_lieu": "Chưa đủ dữ liệu", "trong": "-"}


def _dv(x):
    s = str(x or "")
    return s.split("_", 2)[2] if s.count("_") >= 2 and s[:1] == "L" else s


def _ma(x):
    s = str(x or "")
    return s.split("_", 2)[2] if s.count("_") >= 2 and s[:1] == "L" else s


def _pc(x):
    return None if x is None else round(float(x), 4)


def _loi_text(ds):
    return "\n".join(f"{_ma(m.get('ma'))}" + (f" - {_khong_latex(m['ten'])}" if m.get("ten") else "") + (f" ({m['so']})" if m.get("so") else "")
                     for m in (ds or []))


def _sheet(wb, ten, tieu_de, hang, rong=None, nhom_cot=None, pc_cot=()):
    """tieu_de: list tên cột; hang: list list; nhom_cot: {chỉ số cột: list nhóm theo dòng} để tô màu; pc_cot: cột là tỉ lệ (định dạng %)."""
    ws = wb.create_sheet(ten[:31])
    ws.append(tieu_de)
    for r in hang:
        ws.append(list(r))
    for c in ws[1]:
        c.font = Font(bold=True); c.fill = _TIEU_DE; c.border = _KHUNG
        c.alignment = Alignment(wrap_text=True, vertical="center")
    for i, row in enumerate(ws.iter_rows(min_row=2), start=0):
        for j, c in enumerate(row):
            c.border = _KHUNG
            c.alignment = Alignment(wrap_text=True, vertical="top")
            if j in pc_cot and isinstance(c.value, (int, float)):
                c.number_format = "0%"
            if nhom_cot and j in nhom_cot and nhom_cot[j][i] in _MAU:
                c.fill = PatternFill("solid", fgColor=_MAU[nhom_cot[j][i]])
    for j in range(len(tieu_de)):
        dai = max([len(str(tieu_de[j]))] + [max(len(p) for p in str(r[j]).split("\n")) if r[j] is not None else 0 for r in hang] or [8])
        ws.column_dimensions[get_column_letter(j + 1)].width = min(max(dai + 3, 9), (rong or {}).get(j, 60))
    ws.freeze_panes = "B2"
    return ws


def _luu(wb):
    if "Sheet" in wb.sheetnames:
        del wb["Sheet"]
    b = io.BytesIO(); wb.save(b)
    return b.getvalue()


_MAU_DAM = {"yeu": "E0605A", "can_cung_co": "E3A23C", "vung": "4CAE74", "chua_du_du_lieu": "9CA3AF"}


def _khong_latex(t):
    t = str(t or "")
    t = re.sub(r"\\(?:overrightarrow|vec)\{([^}]*)\}", r"vectơ \1", t)
    for k, v in (("\\cdot", "·"), ("\\perp", "⊥"), ("\\Leftrightarrow", "⇔"), ("\\Rightarrow", "⇒"), ("\\ne", "≠"), ("\\leq", "≤"), ("\\geq", "≥")):
        t = t.replace(k, v)
    t = re.sub(r"\\[a-zA-Z]+", "", t)
    return t.replace("$", "").replace("{", "").replace("}", "").replace("  ", " ").strip()


def _sua_bieu_do(ch, ngang=True):
    """Tiêu đề không đè lên trục; biểu đồ ngang đảo thứ tự dòng thì đưa trục số xuống dưới."""
    if ch.title is not None:
        ch.title.overlay = False
    if ngang:
        ch.y_axis.crosses = "max"
    ch.y_axis.majorGridlines = None


class _Trang:
    """Một sheet đọc từ trên xuống: tiêu đề, biểu đồ, rồi các bảng nhỏ nối tiếp nhau."""

    def __init__(self, wb, ten, tieu_de, ghi_chu=""):
        self.ws = wb.create_sheet(ten[:31])
        self.ws.sheet_view.showGridLines = False
        self.ws.page_setup.orientation = "landscape"
        self.ws.page_setup.fitToWidth = 1
        self.ws.page_setup.fitToHeight = 0
        self.ws.sheet_properties.pageSetUpPr = PageSetupProperties(fitToPage=True)
        self.ws["A1"] = tieu_de
        self.ws["A1"].font = Font(bold=True, size=14, color="1F2A44")
        if ghi_chu:
            self.ws["A2"] = ghi_chu
            self.ws["A2"].font = Font(italic=True, color="6B7280")
        self.dong = 4
        self.rong = {}

    def chu(self, dong_chu):
        self.ws.cell(self.dong, 1, dong_chu).font = Font(bold=True, size=11, color="1F2A44")
        self.dong += 1

    def bang(self, cot, hang, nhom=None, pc=(), tieu=None, gop=None, rong_gop=8):
        """Ghi bảng, trả về (dòng đầu dữ liệu, dòng cuối dữ liệu). nhom: {chỉ số cột: [nhóm theo dòng]} để tô màu."""
        ws = self.ws
        if tieu:
            self.chu(tieu)
        for j, t in enumerate(cot):
            c = ws.cell(self.dong, j + 1, t)
            c.font = Font(bold=True); c.fill = _TIEU_DE; c.border = _KHUNG
            c.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center" if j else "left")
        dau = self.dong + 1
        for i, r in enumerate(hang):
            for j, v in enumerate(r):
                c = ws.cell(dau + i, j + 1, v)
                c.border = _KHUNG
                c.alignment = Alignment(wrap_text=True, vertical="top", horizontal="center" if (j and not isinstance(v, str)) or (isinstance(v, str) and len(v) <= 6) else "left")
                if j in pc and isinstance(v, (int, float)):
                    c.number_format = "0%"
                if nhom and j in nhom and nhom[j][i] in _MAU:
                    c.fill = PatternFill("solid", fgColor=_MAU[nhom[j][i]])
        if gop is not None:                      # cột chữ dài: gộp ngang rong_gop ô, chỉnh chiều cao dòng theo độ dài chữ
            self.ws.merge_cells(start_row=self.dong, start_column=gop + 1, end_row=self.dong, end_column=gop + rong_gop)
            for i, r in enumerate(hang):
                self.ws.merge_cells(start_row=dau + i, start_column=gop + 1, end_row=dau + i, end_column=gop + rong_gop)
                dong_chu = sum(-(-len(p) // (rong_gop * 8)) or 1 for p in str(r[gop] or "").split("\n"))
                self.ws.row_dimensions[dau + i].height = max(15, 15 * dong_chu)
        for j in range(len(cot)):
            if gop is not None and j == gop:
                continue
            dai = max([len(str(cot[j]))] + [max(len(p) for p in str(r[j]).split("\n")) if r[j] is not None else 0 for r in hang])
            self.rong[j] = max(self.rong.get(j, 8), min(dai + 3, 46))
        self.dong = dau + len(hang) + 2
        return dau, dau + len(hang) - 1

    def bieu_do(self, tieu_de, dong_dau, dong_cuoi, cot_nhan=1, cot_gt=2, mau=None, phan_tram=False, chu_truc=""):
        """Biểu đồ thanh ngang lấy số liệu từ bảng vừa ghi; đặt ở dòng hiện tại và chừa chỗ cho nó."""
        n = dong_cuoi - dong_dau + 1
        if n <= 0:
            return
        ch = BarChart(); ch.type = "bar"; ch.style = 10; ch.title = tieu_de
        ch.legend = None
        ch.add_data(Reference(self.ws, min_col=cot_gt, min_row=dong_dau, max_row=dong_cuoi), titles_from_data=False)
        ch.set_categories(Reference(self.ws, min_col=cot_nhan, min_row=dong_dau, max_row=dong_cuoi))
        ch.x_axis.scaling.orientation = "maxMin"           # dòng đầu bảng nằm trên cùng
        ch.x_axis.delete = False; ch.y_axis.delete = False
        ch.y_axis.title = chu_truc or None
        if phan_tram:
            ch.y_axis.scaling.min = 0; ch.y_axis.scaling.max = 1; ch.y_axis.number_format = "0%"; ch.y_axis.majorUnit = 0.25
        ch.dataLabels = DataLabelList(); ch.dataLabels.showVal = True
        ch.dataLabels.showSerName = False; ch.dataLabels.showCatName = False; ch.dataLabels.showLegendKey = False
        sr = ch.series[0]
        sr.graphicalProperties.solidFill = "4F6DB8"
        for i in range(n):
            if mau and mau[i]:
                pt = DataPoint(idx=i); pt.graphicalProperties.solidFill = mau[i]; sr.dPt.append(pt)
        ch.gapWidth = 40
        ch.width = 24; ch.height = max(6, min(0.55 * n + 3, 16))
        self.ws.add_chart(ch, f"A{self.dong}")
        self.dong += int(ch.height * 2) + 2

    def xong(self):
        for j, w in self.rong.items():
            self.ws.column_dimensions[get_column_letter(j + 1)].width = w


def lop_xlsx(kq: dict, khoi: str = "", lop: str = "", chua_lam=None, ma: dict | None = None) -> bytes:
    """Bản đọc từ trên xuống, theo đúng 4 bước của trang web: mỗi bước một sheet, có biểu đồ rồi mới đến bảng.
    ma: {họ tên: mã lớp_STT}. Có mã thì mọi cột tên đổi thành mã, xếp theo STT; em chưa làm bài không xuất hiện."""
    ma = ma or {}
    T = lambda n: ma.get(n, n)
    ten_cot = "Mã học sinh" if ma else "Họ và tên"
    wb = Workbook()
    chua = chua_lam if chua_lam is not None else (kq.get("chua_lam") or [])
    hs = sorted(kq.get("theo_hoc_sinh") or [], key=lambda h: T(h["ho_ten"]))
    mo_ta = f"Lớp {khoi}{lop}  |  {'Lần 1' if kq.get('lan') == '1' else 'Lần mới nhất'}  |  Chương {kq.get('chuong') or 'tất cả'}  |  {kq.get('so_hs')} học sinh đã làm" \
            + ("" if ma else f", {len(chua)} chưa làm") + f"  |  Điểm trung bình {kq.get('diem_tb')}"

    # ---- 1. Ai đã làm
    t = _Trang(wb, "1 Ai đã làm", "1. Ai đã làm", mo_ta)
    d, c = t.bang([ten_cot, "Điểm", "Số lần làm", "Đúng/Tổng", "Tỉ lệ đúng", "Cần ôn (tối đa 3 đơn vị)"],
                  [[T(h["ho_ten"]), h.get("diem"), h.get("so_lan"), f'{h.get("so_dung")}/{h.get("so_muc")}', _pc(h.get("ti_le")),
                    ", ".join(_dv(x) for x in h.get("nen_on") or [])] for h in hs], pc=(4,), tieu="Bảng điểm")
    # biểu đồ chèn TRÊN bảng: đặt trước bằng cách vẽ ở dòng 4 và dời bảng xuống
    t.dong = 4
    ch = BarChart(); ch.type = "col"; ch.style = 10; ch.title = "Điểm từng học sinh"; ch.legend = None
    ch.add_data(Reference(t.ws, min_col=2, min_row=d, max_row=c), titles_from_data=False)
    ch.set_categories(Reference(t.ws, min_col=1, min_row=d, max_row=c))
    ch.x_axis.delete = False; ch.y_axis.delete = False
    ch.y_axis.scaling.min = 0; ch.y_axis.scaling.max = 10; ch.y_axis.majorUnit = 2
    ch.dataLabels = DataLabelList(); ch.dataLabels.showVal = True
    ch.dataLabels.showSerName = False; ch.dataLabels.showCatName = False; ch.dataLabels.showLegendKey = False
    sr = ch.series[0]; sr.graphicalProperties.solidFill = "4F6DB8"
    for i, h in enumerate(hs):
        dm = h.get("diem")
        pt = DataPoint(idx=i)
        pt.graphicalProperties.solidFill = "E0605A" if isinstance(dm, (int, float)) and dm < 5 else ("E3A23C" if isinstance(dm, (int, float)) and dm < 6.5 else ("C9A85C" if isinstance(dm, (int, float)) and dm < 8 else "4CAE74"))
        sr.dPt.append(pt)
    ch.width = 26; ch.height = 9
    _sua_bieu_do(ch, ngang=False)
    t.ws.add_chart(ch, "H4")
    t.xong()

    # ---- 2. Năng lực
    dv = kq.get("theo_don_vi") or []
    t = _Trang(wb, "2 Năng lực", "2. Năng lực theo đơn vị kiến thức", "Màu: đỏ = Yếu (dưới 50%), vàng = Cần củng cố (50-75%), xanh = Vững (từ 75%).")
    t.dong = 4 + int(max(7, min(0.55 * len(dv) + 3, 16)) * 2) + 2     # chừa chỗ cho biểu đồ ở đầu trang
    d, c = t.bang(["Đơn vị", "Đúng/Tổng", "Tỉ lệ đúng", "Nhóm", "HS yếu", "Các bạn yếu"],
                  [[_dv(x["don_vi"]), f'{x["so_dung"]}/{x["so_muc"]}', _pc(x["ti_le"]), _TEN_NHOM.get(x["nhom"], x["nhom"]), f'{x["so_hs_yeu"]}/{x["so_hs"]}',
                    ", ".join(sorted(T(n) for n in x.get("hs_yeu") or []))] for x in dv],
                  nhom={2: [x["nhom"] for x in dv], 3: [x["nhom"] for x in dv]}, pc=(2,), tieu="Theo từng đơn vị (yếu nhất ở trên)", gop=5)
    chd = BarChart(); chd.type = "bar"; chd.style = 10; chd.title = "Tỉ lệ đúng theo đơn vị"; chd.legend = None
    chd.add_data(Reference(t.ws, min_col=3, min_row=d, max_row=c), titles_from_data=False)
    chd.set_categories(Reference(t.ws, min_col=1, min_row=d, max_row=c))
    chd.x_axis.scaling.orientation = "maxMin"; chd.x_axis.delete = False; chd.y_axis.delete = False
    chd.y_axis.scaling.min = 0; chd.y_axis.scaling.max = 1; chd.y_axis.number_format = "0%"; chd.y_axis.majorUnit = 0.25
    chd.dataLabels = DataLabelList(); chd.dataLabels.showVal = True
    chd.dataLabels.showSerName = False; chd.dataLabels.showCatName = False; chd.dataLabels.showLegendKey = False
    for i, x in enumerate(dv):
        pt = DataPoint(idx=i); pt.graphicalProperties.solidFill = _MAU_DAM.get(x["nhom"], "9CA3AF"); chd.series[0].dPt.append(pt)
    chd.gapWidth = 40; chd.width = 22; chd.height = max(7, min(0.55 * len(dv) + 3, 16))
    _sua_bieu_do(chd)
    t.ws.add_chart(chd, "A4")
    mt = kq.get("ma_tran") or {}
    cot = mt.get("cot") or []
    hang, nhom = [], [[] for _ in cot]
    for h in sorted(mt.get("hang") or [], key=lambda h: T(h["ho_ten"])):
        r = [T(h["ho_ten"])]
        for k, o in enumerate(h["o"]):
            r.append(f"{o[0]}/{o[1]}" if o else None); nhom[k].append(o[2] if o else "")
        hang.append(r)
    t.bang([ten_cot] + [_dv(x) for x in cot], hang, nhom={k + 1: nhom[k] for k in range(len(cot))}, tieu="Từng học sinh theo đơn vị (số ý/câu đúng / tổng)")
    t.xong()

    # ---- 3. Mã lỗi
    lc = kq.get("loi_chung") or []
    t = _Trang(wb, "3 Mã lỗi", "3. Mã lỗi", "Lỗi nhiều bạn mắc nhất ở trên cùng.")
    top = lc[:10]
    t.dong = 4 + 20                                                   # chừa chỗ cho biểu đồ ở đầu trang
    d, c = t.bang(["Mã lỗi", "Số HS mắc", "Tỉ lệ HS", "Số lần", "Đơn vị", "Tên lỗi"],
                  [[_ma(x["ma"]), x["so_hs"], _pc(x["ti_le_hs"]), x["so"], _dv(x["don_vi"]), _khong_latex(x["ten"])] for x in lc], pc=(2,), tieu="Lỗi chung của cả lớp", gop=5)
    chl = BarChart(); chl.type = "bar"; chl.style = 10; chl.title = "10 mã lỗi nhiều bạn mắc nhất (số học sinh)"; chl.legend = None
    chl.add_data(Reference(t.ws, min_col=2, min_row=d, max_row=d + len(top) - 1), titles_from_data=False)
    chl.set_categories(Reference(t.ws, min_col=1, min_row=d, max_row=d + len(top) - 1))
    chl.x_axis.scaling.orientation = "maxMin"; chl.x_axis.delete = False; chl.y_axis.delete = False
    chl.dataLabels = DataLabelList(); chl.dataLabels.showVal = True
    chl.dataLabels.showSerName = False; chl.dataLabels.showCatName = False; chl.dataLabels.showLegendKey = False
    chl.series[0].graphicalProperties.solidFill = "D9566F"; chl.gapWidth = 40; chl.width = 22; chl.height = 9
    _sua_bieu_do(chl)
    t.ws.add_chart(chl, "A4")
    ml = kq.get("ma_tran_loi") or {}
    t.bang([ten_cot] + [_ma(x) for x in ml.get("cot") or []],
           [[T(h["ho_ten"])] + [v or None for v in h["o"]] for h in sorted(ml.get("hang") or [], key=lambda h: T(h["ho_ten"]))],
           tieu="Từng học sinh theo mã lỗi (số lần mắc; chỉ 12 mã gặp nhiều nhất)")
    t.bang(["Mã lỗi", "Cách sửa"], [[_ma(x["ma"]), _khong_latex(x["cach_sua"])] for x in lc if x.get("cach_sua")][:12], tieu="Cách sửa các lỗi nhiều nhất", gop=1, rong_gop=10)
    t.xong()

    # ---- 4. Định hướng ra đề
    dh = kq.get("dinh_huong") or []
    t = _Trang(wb, "4 Định hướng ra đề", "4. Định hướng ra đề giao cho lớp", "Đơn vị Yếu và Cần củng cố; trọng số càng cao càng nên ra nhiều câu.")
    d, c = t.bang(["Đơn vị", "Nhóm", "Tỉ lệ đúng", "HS yếu", "Mức nên ra", "Trọng số", "Mã lỗi cần nhắm"],
                  [[_dv(x["don_vi"]), _TEN_NHOM.get(x["nhom"], x["nhom"]), _pc(x["ti_le"]), f'{x["so_hs_yeu"]}/{x["so_hs"]}', x["muc_goi_y"], x["trong_so"],
                    _loi_text(x.get("loi_nham"))] for x in dh],
                  nhom={1: [x["nhom"] for x in dh]}, pc=(2,), gop=6, rong_gop=6)
    if dh:
        cho = BarChart(); cho.type = "bar"; cho.style = 10; cho.title = "Trọng số ra đề theo đơn vị"; cho.legend = None
        cho.add_data(Reference(t.ws, min_col=6, min_row=d, max_row=c), titles_from_data=False)
        cho.set_categories(Reference(t.ws, min_col=1, min_row=d, max_row=c))
        cho.x_axis.scaling.orientation = "maxMin"; cho.x_axis.delete = False; cho.y_axis.delete = False
        cho.dataLabels = DataLabelList(); cho.dataLabels.showVal = True
        cho.dataLabels.showSerName = False; cho.dataLabels.showCatName = False; cho.dataLabels.showLegendKey = False
        for i, x in enumerate(dh):
            pt = DataPoint(idx=i); pt.graphicalProperties.solidFill = _MAU_DAM.get(x["nhom"], "9CA3AF"); cho.series[0].dPt.append(pt)
        cho.gapWidth = 40; cho.width = 22; cho.height = max(6, min(0.6 * len(dh) + 3, 14))
        _sua_bieu_do(cho)
        t.ws.add_chart(cho, f"A{t.dong}")
    t.xong()

    # ---- Phương án học sinh chọn: cột là câu/ý, hàng là học sinh
    pa = kq.get("phuong_an") or {}
    cot_pa = pa.get("cot") or []
    hang_pa = sorted(pa.get("hang") or [], key=lambda h: T(h["ho_ten"]))
    t = _Trang(wb, "Phương án chọn", "Phương án từng học sinh chọn",
               "Ô xanh = chọn đúng, ô hồng = chọn sai. Câu nhiều lựa chọn/trả lời ngắn: ghi đáp án em chọn; câu Đúng/Sai: Đ hoặc S theo từng ý (ví dụ 5a, 5b).")
    t.ws.cell(4, 1, ten_cot)
    t.ws.cell(5, 1, "Đáp án đúng")
    t.ws.cell(6, 1, "Tỉ lệ đúng")
    for j, cc in enumerate(cot_pa):
        t.ws.cell(4, j + 2, cc["nhan"]); t.ws.cell(5, j + 2, cc["dap_an"])
        so_dung = sum(1 for h in hang_pa if h["o"][j] and h["o"][j][1]); so_hs = sum(1 for h in hang_pa if h["o"][j])
        t.ws.cell(6, j + 2, so_dung / so_hs if so_hs else None).number_format = "0%"
    for i, h in enumerate(hang_pa):
        t.ws.cell(7 + i, 1, T(h["ho_ten"]))
        for j, o in enumerate(h["o"]):
            c = t.ws.cell(7 + i, j + 2, None if not o else ("-" if o[0] == "(bỏ trống)" else o[0]))
            if o:
                c.fill = PatternFill("solid", fgColor="DCFCE7" if o[1] else "FEE2E2")
    for r in range(4, 7 + len(hang_pa)):
        for j in range(len(cot_pa) + 1):
            c = t.ws.cell(r, j + 1)
            c.border = _KHUNG; c.alignment = Alignment(horizontal="center" if j else "left")
            if r <= 6:
                c.font = Font(bold=(r in (4, 5) or j == 0)); c.fill = _TIEU_DE if r == 4 else (PatternFill("solid", fgColor="F3F4F6") if r < 7 else c.fill)
    t.ws.column_dimensions["A"].width = 16
    for j in range(len(cot_pa)):
        t.ws.column_dimensions[get_column_letter(j + 2)].width = 6.5
    t.ws.freeze_panes = "B7"
    # ---- Phụ lục: từng câu
    cau = kq.get("theo_cau") or []
    t = _Trang(wb, "Phụ lục từng câu", "Phụ lục: tỉ lệ đúng từng câu/ý", "Dùng khi cần xem câu nào cả lớp làm yếu.")
    t.bang(["Câu/ý", "Loại", "Đơn vị", "Mức", "Đáp án", "Đúng/Số HS", "Tỉ lệ đúng", "Nhóm", "Sai nhiều nhất", "Lỗi phổ biến"],
           [[c["nhan"], c["loai"], _dv(c["don_vi"]), c["muc"], c["dap_an"], f'{c["so_dung"]}/{c["so_hs"]}', _pc(c["ti_le"]), _TEN_NHOM.get(c["nhom"], c["nhom"]),
             c["sai_nhieu_nhat"], _loi_text(c.get("loi_pho_bien"))] for c in cau], nhom={6: [c["nhom"] for c in cau], 7: [c["nhom"] for c in cau]}, pc=(6,), gop=9, rong_gop=6)
    t.xong()
    return _luu(wb)


def _thanh(t, tieu, d, c, cot_nhan, cot_gt, anchor, mau=None, phan_tram=False, doc=False, rong=22):
    ch = BarChart(); ch.type = "col" if doc else "bar"; ch.style = 10; ch.title = tieu; ch.legend = None
    ch.add_data(Reference(t.ws, min_col=cot_gt, min_row=d, max_row=c), titles_from_data=False)
    ch.set_categories(Reference(t.ws, min_col=cot_nhan, min_row=d, max_row=c))
    if not doc:
        ch.x_axis.scaling.orientation = "maxMin"
    ch.x_axis.delete = False; ch.y_axis.delete = False
    if phan_tram:
        ch.y_axis.scaling.min = 0; ch.y_axis.scaling.max = 1; ch.y_axis.number_format = "0%"; ch.y_axis.majorUnit = 0.25
    ch.dataLabels = DataLabelList(); ch.dataLabels.showVal = True
    ch.dataLabels.showSerName = False; ch.dataLabels.showCatName = False; ch.dataLabels.showLegendKey = False
    ch.series[0].graphicalProperties.solidFill = "4F6DB8"
    for i, m in enumerate(mau or []):
        if m:
            pt = DataPoint(idx=i); pt.graphicalProperties.solidFill = m; ch.series[0].dPt.append(pt)
    n = c - d + 1
    ch.gapWidth = 40; ch.width = rong; ch.height = max(6, min(0.55 * n + 3, 14))
    _sua_bieu_do(ch, ngang=not doc)
    t.ws.add_chart(ch, anchor)
    return int(ch.height * 2) + 2


def hs_xlsx(kq: dict, rows: list, tieu_de_de: dict, ho_ten: str = "", lop: str = "", ma: str | None = None) -> bytes:
    """Một học sinh, 4 bước như trang web (mỗi bước một sheet, biểu đồ rồi đến bảng) + phụ lục từng câu của mọi lần làm."""
    wb = Workbook()
    ten = ma or ho_ten
    mo_ta = f"{ten}  |  Lớp {lop}  |  Chương {kq.get('chuong')}  |  {kq.get('so_lan')} lần làm"
    lan = kq.get("cac_lan") or []

    t = _Trang(wb, "1 Các lần làm", "1. Các lần làm bài", mo_ta)
    d, c = t.bang(["Lần", "Đề", "Lần của đề", "Ngày làm", "Điểm", "Đúng/Tổng câu"],
                  [[f"Lần {len(lan) - i}", x["tieu_de"], x["lan_cua_de"], x["ngay"], x["diem"], f'{x["so_cau_dung"]}/{x["so_cau"]}'] for i, x in enumerate(lan)],
                  tieu="Mới nhất ở trên")
    if lan:
        _thanh(t, "Điểm từng lần làm", d, c, 1, 5, "H4", doc=True, rong=16)
    t.xong(); t.ws.column_dimensions["B"].width = 46

    tc = kq.get("theo_chuong") or []
    ta = kq.get("tat_ca") or []
    t = _Trang(wb, "2 Năng lực", "2. Năng lực", "Màu: đỏ = Yếu (dưới 50%), vàng = Cần củng cố (50-75%), xanh = Vững (từ 75%). Mỗi đơn vị cần ít nhất 3 câu/ý mới kết luận.")
    t.dong = 4 + int(max(6, min(0.55 * len(tc) + 3, 14)) * 2) + 2
    d, c = t.bang(["Đơn vị", "Đúng/Tổng", "Tỉ lệ đúng", "Nhóm", "Mức thấp nhất còn sai", "Lỗi hay gặp"],
                  [[_dv(x["don_vi"]), f'{x["so_dung"]}/{x["so_tong"]}', _pc(x["ti_le"]), _TEN_NHOM.get(x["nhom"], x["nhom"]), x.get("muc_thap_nhat_con_sai") or "-",
                    _loi_text(x.get("loi"))] for x in tc],
                  nhom={2: [x["nhom"] for x in tc], 3: [x["nhom"] for x in tc]}, pc=(2,), tieu=f"Theo từng đơn vị, chương {kq.get('chuong')}", gop=5, rong_gop=6)
    if tc:
        _thanh(t, f"Tỉ lệ đúng theo đơn vị, chương {kq.get('chuong')}", d, c, 1, 3, "A4", mau=[_MAU_DAM.get(x["nhom"]) for x in tc], phan_tram=True)
    t.bang(["Chương", "Đúng/Tổng", "Tỉ lệ đúng", "Nhóm", "Lỗi hay gặp (gộp cả chương)"],
           [[x["chuong"], f'{x["so_dung"]}/{x["so_tong"]}', _pc(x["ti_le"]), _TEN_NHOM.get(x["nhom"], x["nhom"]), _loi_text(x.get("loi"))] for x in ta],
           nhom={2: [x["nhom"] for x in ta], 3: [x["nhom"] for x in ta]}, pc=(2,), tieu="Tổng hợp theo chương, mọi lần làm", gop=4, rong_gop=6)
    t.xong()

    m = kq.get("ma_tran_loi") or {}
    t = _Trang(wb, "3 Mã lỗi", "3. Mã lỗi", "Số lần mắc từng mã lỗi, cộng dồn mọi lần làm của chương đang xem.")
    cot = m.get("cot") or []
    tong = [sum(h["o"][i] for h in m.get("hang") or []) for i in range(len(cot))]
    t.dong = 4 + 20
    d, c = t.bang(["Mã lỗi", "Số lần mắc", "Tên lỗi"], [[_ma(x), tong[i], _khong_latex((m.get("ten") or {}).get(x, ""))] for i, x in enumerate(cot)],
                  tieu="Các mã lỗi em mắc", gop=2, rong_gop=8)
    if cot:
        _thanh(t, "Số lần mắc từng mã lỗi", d, c, 1, 2, "A4", mau=["D9566F"] * len(cot))
    t.bang(["Đơn vị"] + [_ma(x) for x in cot], [[_dv(h["don_vi"])] + [v or None for v in h["o"]] for h in m.get("hang") or []], tieu="Đơn vị × mã lỗi")
    t.xong()

    dh = kq.get("dinh_huong") or []
    t = _Trang(wb, "4 Định hướng ôn", "4. Định hướng ôn", f"Gợi ý {kq.get('so_cau_on', 10)} câu củng cố, cùng cách chọn với nút Củng cố của học sinh.")
    t.bang(["Đơn vị", "Nhóm", "Mức", "Số câu", "Mã lỗi cần nhắm"],
           [[_dv(x["don_vi"]), _TEN_NHOM.get(x["nhom"], x["nhom"]), x["muc"], x["so_cau"], _loi_text(x.get("loi_nham"))] for x in dh],
           nhom={1: [x["nhom"] for x in dh]}, gop=4, rong_gop=6)
    t.xong()

    ct_rows, so = [], {}
    for r in reversed(rows):
        so[r.get("de_thi_id")] = so.get(r.get("de_thi_id"), 0) + 1
        for c_ in r.get("chi_tiet_bai_lam") or []:
            ml = c_.get("ma_loi")
            ml_txt = ", ".join(f"{k}:{_ma(v)}" for k, v in ml.items() if v) if isinstance(ml, dict) else _ma(ml)
            tl, dd, kqc = c_.get("dap_an_hoc_sinh"), c_.get("dap_an_dung"), c_.get("dung_sai_hoac_diem")
            kqc = "Đúng" if kqc is True else "Sai" if kqc is False else kqc
            ct_rows.append([(r.get("created_at") or "")[:16].replace("T", " "), tieu_de_de.get(r.get("de_thi_id")) or "", so[r.get("de_thi_id")],
                            c_.get("so_thu_tu"), c_.get("loai_cau"), _dv(c_.get("ma_nang_luc")), kqc,
                            str(tl) if isinstance(tl, dict) else tl, str(dd) if isinstance(dd, dict) else dd, ml_txt])
    ct_rows.sort(key=lambda x: (x[0], x[3] or 0))
    t = _Trang(wb, "Phụ lục từng câu", "Phụ lục: từng câu của mọi lần làm", "Không kèm nội dung đề (đề có thể đã được dọn).")
    t.bang(["Ngày làm", "Đề", "Lần của đề", "Câu", "Loại", "Đơn vị", "Kết quả", "Em chọn", "Đáp án đúng", "Mã lỗi"], ct_rows)
    t.xong()
    return _luu(wb)


def nang_luc_chuong_xlsx(kq: dict, khoi: str = "", lop: str = "") -> bytes:
    """Lớp -> Năng lực từng chương (19/12/2026). Nhận đúng dict của nang_luc_chuong_service.tinh. GIỮ HỌ TÊN ĐẦY ĐỦ
    (cô Lan dùng nội bộ; khi đưa đi nơi khác cô tự đổi tên -> mã). Mỗi bước một sheet, biểu đồ rồi mới đến bảng."""
    wb = Workbook()
    nguon = {"tat_ca": "mọi bài làm (kể cả tự luyện tập)", "luyen_tap": "chỉ bài tự luyện tập", "chan_doan": "chỉ đề chẩn đoán"}[kq.get("nguon") or "tat_ca"]
    mo_ta = f"Lớp {khoi}{lop}  |  {nguon}  |  {kq.get('so_hs')}/{kq.get('si_so')} học sinh có bài làm, {kq.get('so_hs_luyen_tap')} em đã tự luyện tập ({kq.get('so_lan_luyen_tap')} lần)"

    # ---- 1. Theo chương
    ch = kq.get("theo_chuong") or []
    t = _Trang(wb, "1 Theo chương", "1. Năng lực từng chương", mo_ta)
    t.dong = 4 + 18
    d, c = t.bang(["Chương", "Số HS có dữ liệu", "Tỉ lệ đúng TB", "Yếu", "Cần củng cố", "Vững"],
                  [[x["chuong"], x["so_hs"], _pc(x["ti_le_tb"]), x["yeu"], x["can_cung_co"], x["vung"]] for x in ch], pc=(2,),
                  tieu="Số học sinh theo nhóm năng lực của từng chương")
    if ch:
        _thanh(t, "Tỉ lệ đúng trung bình theo chương", d, c, 1, 3, "A4", phan_tram=True, doc=True, rong=18)
    t.xong()

    # ---- 2. Đơn vị kiến thức của chương đang chọn
    dv = kq.get("don_vi") or []
    t = _Trang(wb, "2 Đơn vị", f"2. Đơn vị kiến thức - chương {kq.get('chuong') or ''}", "Đơn vị có nhiều học sinh Yếu xếp trước.")
    t.dong = 4 + (2 + int(min(0.55 * len(dv) + 3, 16) * 2))
    d, c = t.bang(["Đơn vị", "Số HS có dữ liệu", "Tỉ lệ đúng TB", "Yếu", "Cần củng cố", "Vững", "Mã lỗi hay gặp (số HS)"],
                  [[_dv(x["don_vi"]), x["so_hs"], _pc(x["ti_le_tb"]), x["yeu"], x["can_cung_co"], x["vung"],
                    "\n".join(f"{_ma(m['ma'])} - {_khong_latex(m['ten'])} ({m['so_hs']})" for m in x["loi"])] for x in dv], pc=(2,), gop=6)
    if dv:
        _thanh(t, "Tỉ lệ đúng trung bình theo đơn vị", d, c, 1, 3, "A4",
               mau=[_MAU_DAM.get("yeu" if (x["ti_le_tb"] or 0) < 0.5 else "can_cung_co" if (x["ti_le_tb"] or 0) < 0.75 else "vung") for x in dv], phan_tram=True)
    t.xong()

    # ---- 3. Từng học sinh
    cac = kq.get("cac_chuong") or []
    hang, nhom = [], [[] for _ in cac]
    for h in kq.get("hoc_sinh") or []:
        r = [h.get("stt"), h["ho_ten"], f"{h.get('khoi') or ''}{h.get('lop') or ''}", h["so_lan_chan_doan"], h["so_lan_luyen_tap"], h["luyen_gan_nhat"] or None]
        for k, cc in enumerate(cac):
            o = h["theo_chuong"].get(cc)
            r.append(f"{_TEN_NHOM.get(o['nhom'], '-')} ({round(o['ti_le'] * 100)}%)" if o and o["ti_le"] is not None and o["nhom"] != "chua_du_du_lieu" else None)
            nhom[k].append(o["nhom"] if o else "")
        hang.append(r)
    t = _Trang(wb, "3 Từng học sinh", "3. Từng học sinh", "STT theo danh sách lớp; đủ sĩ số, em chưa làm bài để trống. Nhóm năng lực theo chương cần >= 3 câu/ý; ô trống = chưa đủ dữ liệu.")
    t.bang(["STT", "Họ và tên", "Lớp", "Số lần chẩn đoán", "Số lần tự luyện tập", "Luyện tập gần nhất"] + cac, hang,
           nhom={6 + k: nhom[k] for k in range(len(cac))})
    t.xong()
    return _luu(wb)
