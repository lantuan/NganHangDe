"""
Xuất Excel cho Phân tích lớp / Phân tích học sinh - CLAUDE THEM 15/12/2026, cô Lan duyệt lại.
Không tính lại gì cả: nhận đúng dict mà trang đang hiển thị (danh_gia_service.tinh / phan_tich_hs_service.tong_hop)
và ghi thành các sheet. Số liệu trong file = số liệu trên màn hình.
"""
import io

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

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
    return "\n".join(f"{_ma(m.get('ma'))}" + (f" - {m['ten']}" if m.get("ten") else "") + (f" ({m['so']})" if m.get("so") else "")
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


def lop_xlsx(kq: dict, khoi: str = "", lop: str = "", chua_lam=None, ma: dict | None = None) -> bytes:
    """ma: {họ tên: mã lớp_STT}. Có mã thì mọi cột tên đổi thành mã, xếp theo STT; em chưa làm bài không xuất hiện."""
    ma = ma or {}
    T = lambda n: ma.get(n, n)
    ten_cot = "Mã học sinh" if ma else "Họ và tên"
    wb = Workbook()
    hs = sorted(kq.get("theo_hoc_sinh") or [], key=lambda h: T(h["ho_ten"]))
    chua = chua_lam if chua_lam is not None else (kq.get("chua_lam") or [])
    ghi = [["Lớp", f"{khoi} {lop}".strip()], ["Đề", kq.get("de_id")], ["Lần", "Lần 1" if kq.get("lan") == "1" else "Lần mới nhất"],
           ["Chương", kq.get("chuong") or "Tất cả"], ["Số học sinh đã làm", kq.get("so_hs")], ["Điểm trung bình", kq.get("diem_tb")],
           ["Số học sinh chưa làm", len(chua)]]
    ws = wb.create_sheet("Tổng quan")
    for r in ghi:
        ws.append(r)
    for c in ws["A"]:
        c.font = Font(bold=True)
    ws.column_dimensions["A"].width = 24; ws.column_dimensions["B"].width = 40
    if chua and not ma:
        ws.append([]); ws.append(["Chưa làm đề này:"]); ws.cell(ws.max_row, 1).font = Font(bold=True)
        for t in chua:
            ws.append([t])
    # Bước 1
    _sheet(wb, "1 Ai đã làm", ["STT", ten_cot, "Điểm", "Số lần làm", "Ngày làm", "Đúng", "Tổng ý/câu", "Tỉ lệ", "Đơn vị yếu", "Lỗi hay gặp", "Nên ôn"],
           [[int(T(h["ho_ten"])[-2:]) if ma and T(h["ho_ten"])[-2:].isdigit() else i + 1, T(h["ho_ten"]), h.get("diem"), h.get("so_lan"), h.get("ngay"), h.get("so_dung"), h.get("so_muc"), _pc(h.get("ti_le")),
             ", ".join(_dv(x) for x in h.get("don_vi_yeu") or []), _loi_text(h.get("loi_hay_gap")), ", ".join(_dv(x) for x in h.get("nen_on") or [])]
            for i, h in enumerate(hs)], {1: 32, 9: 40, 10: 60}, pc_cot=(7,))
    # Bước 2
    mt = kq.get("ma_tran") or {}
    cot = mt.get("cot") or []
    hang, nhom = [], [[] for _ in cot]
    for h in sorted(mt.get("hang") or [], key=lambda h: T(h["ho_ten"])):
        r = [T(h["ho_ten"])]
        for k, o in enumerate(h["o"]):
            r.append(f"{o[0]}/{o[1]}" if o else None); nhom[k].append(o[2] if o else "")
        hang.append(r)
    _sheet(wb, "2a Năng lực HS x đơn vị", [ten_cot] + [_dv(c) for c in cot], hang, {0: 34}, {k + 1: nhom[k] for k in range(len(cot))})
    dv = kq.get("theo_don_vi") or []
    _sheet(wb, "2b Năng lực theo đơn vị", ["Đơn vị", "Đúng", "Tổng", "Tỉ lệ", "Nhóm", "Số HS yếu", "Số HS", "Tên các bạn yếu", "Lỗi gốc"],
           [[_dv(x["don_vi"]), x["so_dung"], x["so_muc"], _pc(x["ti_le"]), _TEN_NHOM.get(x["nhom"], x["nhom"]), x["so_hs_yeu"], x["so_hs"],
             ", ".join(sorted(T(n) for n in x.get("hs_yeu") or [])), _loi_text(x.get("loi_goc"))] for x in dv], {7: 70, 8: 60},
           {3: [x["nhom"] for x in dv], 4: [x["nhom"] for x in dv]}, pc_cot=(3,))
    cau = kq.get("theo_cau") or []
    _sheet(wb, "2c Theo từng câu", ["Câu/ý", "Loại", "Đơn vị", "Mức", "Đáp án", "Đúng", "Số HS", "Tỉ lệ", "Nhóm", "Sai nhiều nhất", "Lỗi phổ biến"],
           [[c["nhan"], c["loai"], _dv(c["don_vi"]), c["muc"], c["dap_an"], c["so_dung"], c["so_hs"], _pc(c["ti_le"]), _TEN_NHOM.get(c["nhom"], c["nhom"]),
             c["sai_nhieu_nhat"], _loi_text(c.get("loi_pho_bien"))] for c in cau], {10: 30, 11: 60},
           {7: [c["nhom"] for c in cau], 8: [c["nhom"] for c in cau]}, pc_cot=(7,))
    # Bước 3
    _sheet(wb, "3a Mã lỗi chung của lớp", ["Mã lỗi", "Tên lỗi", "Đơn vị chính", "Số lần", "Số HS mắc", "Tỉ lệ HS", "Cách sửa"],
           [[_ma(x["ma"]), x["ten"], _dv(x["don_vi"]), x["so"], x["so_hs"], _pc(x["ti_le_hs"]), x["cach_sua"]] for x in kq.get("loi_chung") or []],
           {1: 50, 6: 70}, pc_cot=(5,))
    ml = kq.get("ma_tran_loi") or {}
    _sheet(wb, "3b Học sinh x mã lỗi", [ten_cot] + [_ma(c) for c in ml.get("cot") or []],
           [[T(h["ho_ten"])] + [v or None for v in h["o"]] for h in sorted(ml.get("hang") or [], key=lambda h: T(h["ho_ten"]))], {0: 34})
    dl = kq.get("dv_loi") or {}
    _sheet(wb, "3c Đơn vị x mã lỗi", ["Đơn vị"] + [_ma(c) for c in dl.get("cot") or []],
           [[_dv(h["don_vi"])] + [v or None for v in h["o"]] for h in dl.get("hang") or []])
    # Bước 4
    dh = kq.get("dinh_huong") or []
    _sheet(wb, "4 Định hướng ra đề", ["Đơn vị", "Nhóm", "Tỉ lệ đúng", "HS yếu", "HS", "Mức gợi ý", "Trọng số", "Mã lỗi cần nhắm"],
           [[_dv(x["don_vi"]), _TEN_NHOM.get(x["nhom"], x["nhom"]), _pc(x["ti_le"]), x["so_hs_yeu"], x["so_hs"], x["muc_goi_y"], x["trong_so"],
             _loi_text(x.get("loi_nham"))] for x in dh], {7: 70}, {1: [x["nhom"] for x in dh], 2: [x["nhom"] for x in dh]}, pc_cot=(2,))
    return _luu(wb)


def hs_xlsx(kq: dict, rows: list, tieu_de_de: dict, ho_ten: str = "", lop: str = "", ma: str | None = None) -> bytes:
    """kq = phan_tich_hs_service.tong_hop(...) + 'cac_lan'; rows = lịch sử đầy đủ (mới nhất trước) để ghi từng câu của MỌI lần làm."""
    wb = Workbook()
    ws = wb.create_sheet("Tổng quan")
    for r in [["Mã học sinh" if ma else "Học sinh", ma or ho_ten], ["Lớp", lop], ["Chương đang xem", kq.get("chuong")], ["Số lần làm", kq.get("so_lan")]]:
        ws.append(r)
    for c in ws["A"]:
        c.font = Font(bold=True)
    ws.column_dimensions["A"].width = 20; ws.column_dimensions["B"].width = 40
    lan = kq.get("cac_lan") or []
    _sheet(wb, "1 Các lần làm", ["STT", "Đề", "Lần của đề", "Ngày làm", "Điểm", "Đúng", "Tổng câu"],
           [[i + 1, x["tieu_de"], x["lan_cua_de"], x["ngay"], x["diem"], x["so_cau_dung"], x["so_cau"]] for i, x in enumerate(lan)], {1: 60})

    def bang_dv(ds):
        return [[_dv(x["don_vi"]), x["so_dung"], x["so_tong"], _pc(x["ti_le"]), _TEN_NHOM.get(x["nhom"], x["nhom"]), x.get("muc_thap_nhat_con_sai") or "",
                 _loi_text(x.get("loi"))] for x in ds]
    tc = kq.get("theo_chuong") or []
    _sheet(wb, "2a Năng lực theo đơn vị", ["Đơn vị", "Đúng", "Tổng", "Tỉ lệ", "Nhóm", "Mức thấp nhất còn sai", "Lỗi hay gặp"], bang_dv(tc), {6: 70},
           {3: [x["nhom"] for x in tc], 4: [x["nhom"] for x in tc]}, pc_cot=(3,))
    ta = kq.get("tat_ca") or []
    _sheet(wb, "2b Tổng hợp theo chương", ["Chương", "Đúng", "Tổng", "Tỉ lệ", "Nhóm", "Lỗi hay gặp (gộp cả chương)"],
           [[x["chuong"], x["so_dung"], x["so_tong"], _pc(x["ti_le"]), _TEN_NHOM.get(x["nhom"], x["nhom"]), _loi_text(x.get("loi"))] for x in ta], {5: 70},
           {3: [x["nhom"] for x in ta], 4: [x["nhom"] for x in ta]}, pc_cot=(3,))
    m = kq.get("ma_tran_loi") or {}
    _sheet(wb, "3a Đơn vị x mã lỗi", ["Đơn vị"] + [_ma(c) for c in m.get("cot") or []],
           [[_dv(h["don_vi"])] + [v or None for v in h["o"]] for h in m.get("hang") or []])
    ten = m.get("ten") or {}
    _sheet(wb, "3b Tên mã lỗi", ["Mã lỗi", "Tên lỗi"], [[_ma(c), ten.get(c, "")] for c in m.get("cot") or []], {1: 90})
    dh = kq.get("dinh_huong") or []
    _sheet(wb, "4 Định hướng ôn", ["Đơn vị", "Nhóm", "Mức", "Số câu", "Mã lỗi cần nhắm"],
           [[_dv(x["don_vi"]), _TEN_NHOM.get(x["nhom"], x["nhom"]), x["muc"], x["so_cau"], _loi_text(x.get("loi_nham"))] for x in dh], {4: 70},
           {1: [x["nhom"] for x in dh]})
    # Từng câu của mọi lần làm (không kèm nội dung đề: đề có thể đã bị dọn)
    ct_rows = []
    so = {}
    for r in reversed(rows):
        so[r.get("de_thi_id")] = so.get(r.get("de_thi_id"), 0) + 1
        for c in r.get("chi_tiet_bai_lam") or []:
            ml = c.get("ma_loi")
            ml_txt = ", ".join(f"{k}:{_ma(v)}" for k, v in ml.items() if v) if isinstance(ml, dict) else _ma(ml)
            tl = c.get("dap_an_hoc_sinh"); dd = c.get("dap_an_dung")
            kqc = c.get("dung_sai_hoac_diem")
            kqc = "Đúng" if kqc is True else "Sai" if kqc is False else kqc
            ct_rows.append([(r.get("created_at") or "")[:16].replace("T", " "), tieu_de_de.get(r.get("de_thi_id")) or "", so[r.get("de_thi_id")],
                            c.get("so_thu_tu"), c.get("loai_cau"), _dv(c.get("ma_nang_luc")), kqc,
                            str(tl) if isinstance(tl, dict) else tl, str(dd) if isinstance(dd, dict) else dd, ml_txt])
    ct_rows.reverse()
    ct_rows.sort(key=lambda x: (x[0], x[3] or 0), reverse=False)
    _sheet(wb, "5 Từng câu mọi lần", ["Ngày làm", "Đề", "Lần của đề", "Câu", "Loại", "Đơn vị", "Kết quả", "Em chọn", "Đáp án đúng", "Mã lỗi"], ct_rows, {1: 50, 9: 40})
    return _luu(wb)
