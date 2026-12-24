#!/bin/bash
# クリスタル追加機能パッチの 作業用の 環境を 作る（Linux x86_64。GitHub に とどく こと）
#   ./crystal/test/setup.sh [作る場所（なければ /home/claude）]
#   ・rgbds 1.0.4（rgbasm・rgblink・rgbfix）→ 作る場所/tools
#   ・SameBoy ハーネス（gbrec）→ 作る場所/sameboy-harness（この フォルダの sameboy-harness を 写して ビルド）
#   ・Python の Pillow・numpy
# そのあと：export PATH=作る場所/tools:$PATH、crystal に base.gbc（元の ROM。CRC32 270C4ECC）を 置く。
set -e
H="$(cd "$(dirname "$0")" && pwd)"
W="${1:-/home/claude}"
mkdir -p "$W/tools"
if ! "$W/tools/rgbasm" --version 2>/dev/null | grep -q 'v1.0.4'; then
  rm -rf "$W/tools/rgbds104"
  git clone -q --depth 1 --branch v1.0.4 https://github.com/gbdev/rgbds.git "$W/tools/rgbds104"
  (cd "$W/tools/rgbds104" && make -j"$(nproc)" rgbasm rgblink rgbfix >/dev/null)
  cp "$W/tools/rgbds104"/{rgbasm,rgblink,rgbfix} "$W/tools/"
fi
"$W/tools/rgbasm" --version
if [ ! -x "$W/sameboy-harness/bin/gbrec" ]; then
  mkdir -p "$W/sameboy-harness"
  cp -r "$H/sameboy-harness/." "$W/sameboy-harness/"
  chmod +x "$W/sameboy-harness/setup.sh"
  "$W/sameboy-harness/setup.sh" build
fi
python3 -c "import PIL, numpy" 2>/dev/null || pip install pillow numpy --break-system-packages -q
echo "OK: export PATH=$W/tools:\$PATH ／ HARNESS=$W/sameboy-harness"
