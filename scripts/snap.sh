#!/bin/zsh
# Rasterise an SVG/HTML to PNG with headless Chrome for visual review: snap.sh in.svg out.png [w] [h]
CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
"$CH" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1.5 \
  --window-size=${3:-1000},${4:-600} --screenshot="$2" "file://$1" >/dev/null 2>&1
