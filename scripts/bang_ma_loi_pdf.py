r"""Dựng bảng mã lỗi để ĐỌC (PDF) từ data/ma_loi/*.json, mỗi lớp một tệp:
    docs/bang_ma_loi/Bang_ma_loi_Lop10.pdf, Bang_ma_loi_Lop11.pdf, ...
Chạy lại mỗi khi sửa bảng mã:   python3 scripts/bang_ma_loi_pdf.py
Cần pdflatex; máy không có thì chỉ ghi tệp .tex. Chỉ đọc bảng mã, không sửa gì trong data/.
CLAUDE THEM 30/12/2026 (cô Lan: "tạo bảng mã lỗi kiểu này để trong ngân hàng đề luôn cho tôi đọc cho dễ").
"""
import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

GOC = Path(__file__).resolve().parents[1]
NGUON, DICH = GOC / "data" / "ma_loi", GOC / "docs" / "bang_ma_loi"
TEN_CHUONG = {
    "L10_C1": "Mệnh đề và tập hợp", "L10_C2": "Bất phương trình và hệ bất phương trình bậc nhất hai ẩn",
    "L10_C3": "Hệ thức lượng trong tam giác", "L10_C4": "Vectơ",
    "L10_C5": "Các số đặc trưng của mẫu số liệu không ghép nhóm", "L10_C6": "Hàm số, đồ thị và ứng dụng",
    "L10_C7": "Phương pháp toạ độ trong mặt phẳng", "L10_C8": "Đại số tổ hợp",
    "L10_C9": "Tính xác suất theo định nghĩa cổ điển", "L11_C4": "Quan hệ song song trong không gian"}
DAU = r"""\documentclass[11pt,a4paper]{article}
\usepackage[utf8]{vietnam}
\usepackage{amsmath,amssymb,longtable,array,booktabs}
\usepackage[top=1.5cm,bottom=1.5cm,left=1.5cm,right=1.5cm]{geometry}
\usepackage[hidelinks]{hyperref}
\renewcommand{\arraystretch}{1.2}\setlength{\parindent}{0pt}
\newcommand{\chotrong}[1]{\par\penalty-100\begingroup\dimen0=#1\dimen2=\pagegoal\advance\dimen2 by -\pagetotal
  \ifdim\dimen0>\dimen2\ifdim\dimen2>0pt\break\fi\fi\endgroup}  % còn ít chỗ thì sang trang, tránh rớt tiêu đề
\begin{document}
"""
DAU_BANG = (r"\begin{longtable}{@{}>{\bfseries}p{0.7cm}p{0.7cm}>{\raggedright\arraybackslash}p{7.2cm}"
            r">{\raggedright\arraybackslash}p{8.2cm}@{}}\toprule Mã&Loại&\textbf{Lỗi của học sinh}&\textbf{Cách sửa}\\"
            r"\midrule\endhead\bottomrule\endfoot")


def chu(s):
    """Chuỗi trong bảng mã -> LaTeX."""
    s = re.sub(r"(?<!\\)([%&#])", r"\\\1", str(s)).replace("“", "``").replace("”", "''")
    for a, b in (("⇒", r"\Rightarrow"), ("⇔", r"\Leftrightarrow")):
        s = s.replace(a, r"\ensuremath{%s}" % b)
    # luỹ thừa viết ngoài $...$ (tên đơn vị kiến thức)
    p = s.split("$")
    for i in range(0, len(p), 2):
        p[i] = re.sub(r"(\([^()]*\)|\w+)\^(\w+)", r"\\ensuremath{\1^\2}", p[i])
    return "$".join(p)


def bang(ma):
    dong = [r"%s&%s&\textbf{%s}. %s&%s\\" % (n, m["loai"], chu(m["ten"]), chu(m["mo_ta"]), chu(m["cach_sua"]))
            for n, m in sorted(ma.items()) if not m.get("gop_vao") and not m.get("ngung")]
    return DAU_BANG + "\n" + "\n".join(dong) + "\n" + r"\end{longtable}"


def soan(lop):
    chung = json.loads((NGUON / "CHUNG_TOAN.json").read_text(encoding="utf-8"))
    o = [DAU, r"\begin{center}\textbf{\Large BẢNG MÃ LỖI TOÁN %s}\end{center}" % lop,
         r"Mã đầy đủ gồm mã năng lực và hai chữ số, ví dụ \texttt{L10\_C2\_B3\_TH024.01}. "
         r"Loại lỗi: KN là khái niệm; CT là công thức; TT là quy trình giải; TD là tính toán, dấu; "
         r"DK là điều kiện, trường hợp; DC là đọc đề.\par "
         r"Mã dùng chung: 97 là lỗi hiếm gặp; 98 là đọc đề chưa kĩ; 99 là bỏ trống; 00 là sai nhưng chưa xác định được lỗi.",
         r"\tableofcontents\clearpage",
         r"\section*{Lỗi chung (80--96)}\addcontentsline{toc}{section}{Lỗi chung (80--96)}",
         bang({k: {**v, "gop_vao": None, "ten": v["ten"] + (" (chỉ ở chương " + ", ".join(TEN_CHUONG[c] for c in v["chi_chuong"]) + ")" if v.get("chi_chuong") else "")}
               for k, v in chung.items() if k.isdigit() and 80 <= int(k) <= 96
               and (not v.get("gop_vao") or any(c.startswith("L%s_" % lop) for c in v.get("chi_chuong") or []))})]
    tep = sorted(NGUON.glob("L%s_C*.json" % lop), key=lambda p: int(p.stem.split("_C")[1]))
    for p in tep:
        ten = "Chương %s. %s" % (p.stem.split("_C")[1], TEN_CHUONG.get(p.stem, ""))
        o.append(r"\clearpage\section*{%s}\addcontentsline{toc}{section}{%s}" % (ten, ten))
        for k, v in json.loads(p.read_text(encoding="utf-8")).items():
            if k == "_meta" or not v.get("ma"):
                continue
            o.append(r"\chotrong{5.5cm}\subsection*{\normalsize %s}" % chu(v["ten_don_vi"]))
            o.append(r"\textit{Mã năng lực:} \texttt{%s}" % ", ".join(v["ma_nang_luc"]).replace("_", r"\_"))
            o.append(bang(v["ma"]))
    return "\n".join(o + [r"\end{document}", ""])


def main():
    DICH.mkdir(parents=True, exist_ok=True)
    for lop in sorted({p.stem[1:3] for p in NGUON.glob("L??_C*.json")}):
        ten, tex = "Bang_ma_loi_Lop" + lop, soan(lop)
        if not shutil.which("pdflatex"):
            (DICH / (ten + ".tex")).write_text(tex, encoding="utf-8")
            print("Chưa có pdflatex, đã ghi", ten + ".tex")
            continue
        with tempfile.TemporaryDirectory() as tam:
            (Path(tam) / (ten + ".tex")).write_text(tex, encoding="utf-8")
            for _ in range(3):
                r = subprocess.run(["pdflatex", "-interaction=nonstopmode", ten + ".tex"], cwd=tam, capture_output=True)
            nk = r.stdout.decode("utf-8", "replace")
            loi = re.findall(r"^! .*", nk, re.M)
            pdf = Path(tam) / (ten + ".pdf")
            if pdf.exists() and not loi:
                shutil.copy(pdf, DICH / pdf.name)
                print("Đã dựng", DICH / pdf.name)
            else:
                print("LaTeX báo lỗi, giữ nguyên bản cũ:", loi[:5])


if __name__ == "__main__":
    main()
