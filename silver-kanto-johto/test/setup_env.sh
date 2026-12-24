#!/bin/bash
# 銀 カントー＆ジョウトの 作業用の 環境を 作りなおす（コンテナが 入れかわった とき用）
#
#   ROM などは GitHub に 入れられないので、置き場所を 環境変数で わたす：
#     CRYSTAL=クリスタル（日本版）の ROM          CRC32 270C4ECC
#     GIN0=銀（日本版）の ROM                     CRC32 BE1B928A
#     GIN1=銀（日本版 Rev.1）の ROM               CRC32 0AEA5383
#     AKAFC=赤フルカラー（パッチを 当てた ROM）     CRC32 52621D3F
#     PIKAFC=ピカチュウフルカラー（同）            CRC32 60C018DB
#     KIT_ZIP=金銀移植キット の zip（御三家・セレビィキット などが 入って いる もの）
#   例） CRYSTAL=~/up/crystal.gbc GIN0=... GIN1=... AKAFC=... PIKAFC=... KIT_ZIP=... ./test/setup_env.sh
#
#   作る もの（ビルドが 見に 行く 場所）：
#     /home/claude/rgbds1            rgbds v1.0.4（tools/asmpatch.py）
#     /home/claude/ref/{pokecrystal,pokegold,pokered}   逆アセンブル（tools/xlat.py ほか。調べものにも 使う）
#     /home/claude/work/crystal.gbc  クリスタル、cmod.gbc ＝ test/inputs/crystal_kanto_johto.ips を 当てて 4MB に（CRC32 A844BDEB）
#     /home/claude/in/aka/{akafc,pikafc}.gbc、/home/claude/in/kit/金銀移植キット
#     roms/gin0.gbc・gin1.gbc
#     test/sameboy-harness/bin       SameBoy ハーネス（テスト用）
#     test/work/ng1.st               新しい ゲームの 主人公の 家 2F（テストの 出発点。ビルドの あとで ng1.py が 作る）
set -e
T="$(cd "$(dirname "$0")" && pwd)"; SK="$(dirname "$T")"
need() { [ -n "${!1}" ] && [ -f "${!1}" ] || { echo "× $1 の ファイルが ありません（${!1}）"; exit 1; }; }
crc() { python3 -c "import zlib,sys;print('%08X'%zlib.crc32(open(sys.argv[1],'rb').read()))" "$1"; }
chk() { [ "$(crc "$1")" = "$2" ] || { echo "× $1 の CRC32 が $2 では ありません（$(crc "$1")）"; exit 1; }; }

# 1 rgbds v1.0.4
if [ ! -x /home/claude/rgbds1/src/rgbasm ] && [ ! -x /home/claude/rgbds1/rgbasm ]; then
  git clone -q https://github.com/gbdev/rgbds.git /home/claude/rgbds1
  (cd /home/claude/rgbds1 && git checkout -q v1.0.4 && make -j"$(nproc)" >/dev/null)
  for t in rgbasm rgblink rgbfix rgbgfx; do [ -e /home/claude/rgbds1/src/$t ] || ln -s ../$t /home/claude/rgbds1/src/$t; done
fi
# 2 逆アセンブル
mkdir -p /home/claude/ref
for r in pokecrystal pokegold pokered; do
  [ -d /home/claude/ref/$r ] || git clone -q --depth 1 https://github.com/pret/$r.git /home/claude/ref/$r
done
# 3 ROM
need CRYSTAL; need GIN0; need GIN1; need AKAFC; need PIKAFC; need KIT_ZIP
chk "$CRYSTAL" 270C4ECC; chk "$GIN0" BE1B928A; chk "$GIN1" 0AEA5383; chk "$AKAFC" 52621D3F; chk "$PIKAFC" 60C018DB
mkdir -p /home/claude/work /home/claude/in/aka /home/claude/in/kit "$SK/roms"
cp "$CRYSTAL" /home/claude/work/crystal.gbc
python3 - "$T" <<'EOF'
import sys
sys.path.insert(0, sys.argv[1]); exec(open(sys.argv[1] + '/ips_check.py').read().split('for base')[0])
r = apply(open('/home/claude/work/crystal.gbc', 'rb').read(), open(sys.argv[1] + '/inputs/crystal_kanto_johto.ips', 'rb').read())
r = r + bytes(0x400000 - len(r))
open('/home/claude/work/cmod.gbc', 'wb').write(r)
EOF
chk /home/claude/work/cmod.gbc A844BDEB
cp "$GIN0" "$SK/roms/gin0.gbc"; cp "$GIN1" "$SK/roms/gin1.gbc"
cp "$AKAFC" /home/claude/in/aka/akafc.gbc; cp "$PIKAFC" /home/claude/in/aka/pikafc.gbc
rm -rf /tmp/kitzip && mkdir /tmp/kitzip && (cd /tmp/kitzip && unzip -q "$KIT_ZIP")
K="$(find /tmp/kitzip -maxdepth 3 -type d -name '金銀移植キット' | head -1)"; [ -n "$K" ] || K="$(find /tmp/kitzip -mindepth 1 -maxdepth 1 -type d | head -1)"
rm -rf /home/claude/in/kit/金銀移植キット && cp -r "$K" /home/claude/in/kit/金銀移植キット
[ -d /home/claude/in/kit/金銀移植キット/ソース/kitgs/御三家・セレビィキット ] || { echo "× キットの 中に ソース/kitgs/御三家・セレビィキット が ありません"; exit 1; }
# 4 ハーネス
"$T/sameboy-harness/setup.sh" build
# 5 ビルドして、テストの 出発点を 作る
cd "$SK" && PATH=/home/claude/rgbds1/src:$PATH python3 build.py | tail -3
mkdir -p "$T/work" && (cd "$T/work" && python3 "$T/ng1.py" >/dev/null)
echo "OK：作業用の 環境が できました（テストは cd test/work して python3 ../tsilph144.py items など）"
