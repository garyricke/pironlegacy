#!/bin/zsh
# Rebuild fact-sheet.html from coach.html and print it to Theriault-press-kit-fact-sheet-DRAFT.pdf.
set -u
cd "${0:A:h}"
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
OUT="Theriault-press-kit-fact-sheet-DRAFT.pdf"
python3 fact-sheet.py
rm -f "$OUT"
"$CHROME" --headless=new --disable-gpu --no-pdf-header-footer --virtual-time-budget=15000 \
  --user-data-dir="$(mktemp -d)" --print-to-pdf="$PWD/$OUT" "file://$PWD/fact-sheet.html" >/dev/null 2>&1 &
pid=$! i=0
while (( i < 60 )); do [[ -s "$OUT" ]] && sleep 1 && break; sleep 1; (( i++ )); done
kill $pid 2>/dev/null; wait $pid 2>/dev/null
[[ -s "$OUT" ]] && echo "ok $OUT" || echo "FAILED"
