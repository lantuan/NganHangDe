# -*- coding: utf-8 -*-
"""Gắn ID mã lỗi vào các tệp lý thuyết (.tex) của cô, dưới dạng DÒNG GHI CHÚ (%) đặt ngay trước từng khối:
      % MA_LOI: L10_C4_B8_040.01 L10_C4_B8_040.03 ...
Dòng % không ảnh hưởng khi biên dịch LaTeX và bị bỏ qua khi web đọc lý thuyết. Nguồn sự thật: ma_loi_ly_thuyet.json.
Chạy lại bao nhiêu lần cũng ra cùng kết quả (xoá các dòng MA_LOI cũ rồi ghi lại).  python3 data/ly_thuyet/gan_ma_loi.py
CLAUDE THEM 12/12/2026 - cô Lan duyệt lại."""
import json
import re
import sys
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(GOC))
import types
sys.modules.setdefault("app.core.supabase", types.SimpleNamespace(supabase_admin=None))
from app.services import ly_thuyet_service as L  # noqa: E402

THU_MUC = Path(__file__).resolve().parent
bd = {k: v for k, v in json.loads((THU_MUC / "ma_loi_ly_thuyet.json").read_text(encoding="utf-8")).items() if not k.startswith("_")}
ma_loi = {}
for f in sorted((GOC / "data" / "ma_loi").glob("L*_C*.json")):          # mọi chương đã có bảng mã lỗi
    ma_loi.update({k: v for k, v in json.loads(f.read_text(encoding="utf-8")).items() if isinstance(v, dict)})

# (tệp, khối) -> danh sách "đơn_vị.NN"
gan: dict = {}
for key, cac in bd.items():
    if "." in key:
        pairs = [(key, cac)]
    else:
        pairs = [(f"{key}.{nn}", cac) for nn in (ma_loi.get(key, {}).get("ma") or {})
                 if f"{key}.{nn}" not in bd]
    for kd, c in pairs:
        for tep, i in c:
            gan.setdefault((tep, i), []).append(kd)

dau = re.compile(r"^% MA_LOI:[^\r\n]*\r?\n", re.M)
tong = 0
for tep in sorted({t for t, _ in gan}):
    duong = THU_MUC / tep
    with open(duong, encoding="utf-8", errors="ignore", newline="") as fh:     # giữ nguyên kiểu xuống dòng gốc (CRLF/LF)
        goc = fh.read()
    eol = "\r\n" if "\r\n" in goc else "\n"
    goc = dau.sub("", goc)
    khoi = L.cac_khoi_cua_tep(tep)
    chen = []                                                    # (vị trí, dòng)
    for (t, i), ds in gan.items():
        if t != tep:
            continue
        ten = khoi[i][0]
        m = re.search(r"\\subsubsection\*?\s*\{\s*" + re.escape(ten) + r"\s*\}", goc)
        if m:
            vt = goc.rfind("\n", 0, m.start()) + 1
        else:                                                    # khối đầu mục (không có \subsubsection): ngay sau \subsection lý thuyết
            mm = L._MUC_LY_THUYET.search(goc)
            vt = goc.find("\n", mm.end()) + 1
        chen.append((vt, "% MA_LOI: " + " ".join(sorted(ds)) + eol))
    for vt, dong in sorted(chen, reverse=True):
        goc = goc[:vt] + dong + goc[vt:]
        tong += 1
    with open(duong, "w", encoding="utf-8", newline="") as fh:
        fh.write(goc)
print("đã gắn", tong, "dòng MA_LOI vào", len({t for t, _ in gan}), "tệp")
