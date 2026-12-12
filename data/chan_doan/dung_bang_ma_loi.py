# -*- coding: utf-8 -*-
"""Dựng data/ma_loi/L10_C4.json và L11_C4.json: MỌI đơn vị kiến thức của chương IV.
Mã của đơn vị = mã đã dùng trong đề chẩn đoán (giữ nguyên số thứ tự) + mã bổ sung (ma_loi_bo_sung_*.py), NN từ 01 liên tục.
Chạy: python3 data/chan_doan/dung_bang_ma_loi.py   (chạy lại bao nhiêu lần cũng ra cùng kết quả). CLAUDE THEM 12/12/2026."""
import importlib.util, json, re
from pathlib import Path

THU_MUC = Path(__file__).resolve().parent
GOC = THU_MUC.parent.parent


def nap(ten):
    spec = importlib.util.spec_from_file_location(ten, THU_MUC / f"{ten}.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def don_vi_chuong(chuong):
    """{'037': {'bai': '7', 'ten': YCCĐ, 'ma_nang_luc': [...]}} theo data/curriculum (thứ tự xuất hiện)."""
    lop = chuong.split("_")[0][1:]
    kq = {}
    for x in json.load(open(GOC / "data" / "curriculum" / f"toan{lop}" / f"{chuong}.json", encoding="utf-8")):
        m = re.fullmatch(r"L\d+_C\d+_B(\d+)_(NB|TH|VDC|VD)(\d+)", x["id"])
        d = kq.setdefault(m.group(3), {"bai": m.group(1), "ten": x["content"], "ma_nang_luc": []})
        d["ma_nang_luc"].append(x["id"])
    return kq


def dung(chuong, de_ten, bs_ten):
    xd = nap("xay_dung"); de = nap(de_ten); bs = nap(bs_ten).EXTRA
    goc = xd.bang_json_don_vi(de)                 # mã của đề chẩn đoán
    cu = json.load(open(GOC / "data" / "ma_loi" / f"{chuong}.json", encoding="utf-8"))
    kq = {"_meta": cu["_meta"]}
    dv = don_vi_chuong(chuong)
    for nnn, info in dv.items():
        key = f"{chuong}_B{info['bai']}_{nnn}"
        ma = dict((goc.get(key) or {}).get("ma") or {})
        for loai, ten, mo_ta, cach_sua in bs.get(nnn, []):
            nn = f"{len(ma) + 1:02d}"
            ma[nn] = {"loai": loai, "ten": ten, "mo_ta": mo_ta, "cach_sua": cach_sua, "bai_bo_tro": [], "ngoai_yccd": False}
        kq[key] = {"trang_thai": "da_ma_hoa" if ma else "chua_ma_hoa",
                   "ten_don_vi": f"Đơn vị {nnn} (Bài {info['bai']}): {info['ten']}",
                   "ma_nang_luc": info["ma_nang_luc"], "ma": ma}
    # công thức LaTeX (cong_thuc_latex.py) đè lên chữ thường
    ct = nap("cong_thuc_latex"); dau = (ct.L10 if chuong.startswith("L10") else ct.L11)
    for kd, truong in dau.items():
        nnn, nn = kd.split(".")
        key = next(k for k in kq if k != "_meta" and k.endswith("_" + nnn))
        assert nn in kq[key]["ma"], ("không có mã", kd)
        for f, v in truong.items():
            kq[key]["ma"][nn][f] = ct.mo_rong(v)
    thua = [k for k in goc if k not in kq]
    assert not thua, ("đơn vị của đề không có trong chương trình", thua)
    (GOC / "data" / "ma_loi" / f"{chuong}.json").write_text(json.dumps(kq, ensure_ascii=False, indent=1), encoding="utf-8")
    if chuong == "L10_C4":                       # lỗi chung dùng chung cho mọi chương: chỉ áp một lần
        pc = GOC / "data" / "ma_loi" / "CHUNG_TOAN.json"; cj = json.load(open(pc, encoding="utf-8"))
        for nn, truong in nap("cong_thuc_latex").CHUNG.items():
            for f, v in truong.items():
                cj[nn][f] = nap("cong_thuc_latex").mo_rong(v)
        pc.write_text(json.dumps(cj, ensure_ascii=False, indent=1), encoding="utf-8")
    return len(dv), sum(len(v["ma"]) for k, v in kq.items() if k != "_meta")


if __name__ == "__main__":
    for ch, de, bs in (("L10_C4", "de_L10_C4", "ma_loi_bo_sung_L10_C4"), ("L11_C4", "de_L11_C4", "ma_loi_bo_sung_L11_C4")):
        print(ch, "đơn vị / mã:", dung(ch, de, bs))
