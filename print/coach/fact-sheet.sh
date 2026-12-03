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
# media copy (Cloudinary-hosted, linked from the media email): print to ./media/
mkdir -p media; M="media/Theriault-Piron-fact-sheet.pdf"; rm -f "$M"
"$CHROME" --headless=new --disable-gpu --no-pdf-header-footer --virtual-time-budget=15000 \
  --user-data-dir="$(mktemp -d)" --print-to-pdf="$PWD/$M" "file://$PWD/fact-sheet-media.html" >/dev/null 2>&1 &
pid=$! i=0
while (( i < 60 )); do [[ -s "$M" ]] && sleep 1 && break; sleep 1; (( i++ )); done
kill $pid 2>/dev/null; wait $pid 2>/dev/null
[[ -s "$M" ]] && echo "ok $M" || echo "FAILED $M"
