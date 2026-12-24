#!/bin/bash
# 作業用の環境をつくる（Linux x86_64。GitHub に届く環境）
#   1) RGBDS v0.9.2 をソースから組んで tools/rgbds/ に置く（build.py が使う）
#   2) テスト用の SameBoy ハーネス（test/harness/bin/gbrec）を組む
#   3) 元の青（Ver.1.0）から base/ の土台を作る … ./scripts/setup_env.sh 元の青.gb
set -e
R="$(cd "$(dirname "$0")/.." && pwd)"
mkdir -p "$R/tools/rgbds" "$R/tools/src"
if [ ! -x "$R/tools/rgbds/rgbasm" ]; then
  [ -d "$R/tools/src/rgbds" ] || git clone -q --depth 1 --branch v0.9.2 https://github.com/gbdev/rgbds "$R/tools/src/rgbds"
  (cd "$R/tools/src/rgbds" && make -j"$(nproc)" rgbasm rgblink rgbfix rgbgfx >/dev/null)
  cp "$R/tools/src/rgbds/"rgb{asm,link,fix,gfx} "$R/tools/rgbds/"
fi
echo "OK: RGBDS $("$R/tools/rgbds/rgbasm" --version)"
chmod +x "$R/test/harness/setup.sh"
PATH="$R/tools/rgbds:$PATH" "$R/test/harness/setup.sh" build
pip install pillow numpy --break-system-packages -q 2>/dev/null || true
if [ -n "$1" ]; then
  (cd "$R" && python3 build.py --makebase "$1" && python3 build.py)
fi
