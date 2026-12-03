#!/bin/zsh
# Regenerate the social graphics (social.py) and screenshot each to png/NAME.png.
set -u
cd "${0:A:h}"
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
python3 social.py
mkdir -p png
while read n w h; do
  rm -f "png/$n.png"
  "$CHROME" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 \
    --virtual-time-budget=15000 --user-data-dir="$(mktemp -d)" --window-size="$w,$h" \
    --screenshot="$PWD/png/$n.png" "file://$PWD/$n.html" >/dev/null 2>&1 &
  pid=$! i=0
  while (( i < 60 )); do [[ -s "png/$n.png" ]] && sleep 1 && break; sleep 1; (( i++ )); done
  kill $pid 2>/dev/null; wait $pid 2>/dev/null
  [[ -s "png/$n.png" ]] && echo "ok $n" || echo "FAILED $n"
done < graphics.txt
