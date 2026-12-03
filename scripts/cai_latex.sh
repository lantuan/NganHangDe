#!/usr/bin/env bash
# Kiểm tra + cài các gói LaTeX mà ex_test.sty cần (VPS Ubuntu hoặc Mac MacTeX).
# Dùng:  bash scripts/cai_latex.sh          (chỉ kiểm tra)
#        bash scripts/cai_latex.sh --cai    (kiểm tra rồi cài phần thiếu)
cd "$(dirname "$0")/.." || exit 1
PK=$(grep -hoE "\\\\(usepackage|RequirePackage)(\[[^]]*\])?\{[^}]*\}" data/config/ex_test.sty \
     | sed -E 's/.*\{(.*)\}/\1/' | tr ',' '\n' | tr -d ' ' | sort -u)
THIEU=""
for p in $PK; do
  if kpsewhich "$p.sty" >/dev/null 2>&1; then echo "OK     $p"; else echo "THIẾU  $p"; THIEU="$THIEU $p"; fi
done
[ -z "$THIEU" ] && { echo "Đủ gói."; exit 0; }
[ "$1" = "--cai" ] || { echo "Thiếu:$THIEU  -> chạy lại với --cai"; exit 1; }
if command -v apt-get >/dev/null; then          # Ubuntu (VPS)
  sudo apt-get update
  sudo apt-get install -y texlive-xetex texlive-latex-extra texlive-fonts-extra \
       texlive-lang-other texlive-science texlive-pictures texlive-plain-generic
else                                            # Mac (MacTeX/BasicTeX)
  sudo tlmgr update --self
  sudo tlmgr install $THIEU fontawesome vietnam tcolorbox pgf xpatch xstring xtab paracol probsoln answers cntformats
fi
echo "--- Kiểm tra lại ---"; bash "$0"
