#!/bin/bash
# 作業用の 環境を 作る（Linux）。W（環境変数 PKM_WORK、ない ときは ~/pkmwork）に 道具を そろえる。
#   ./env/setup.sh [ROM の zip か .gbc ...]
#   ・rgbds v1.0.4（ROM を 組む。build.py に RGBDS=W/rgbds/ を わたす）
#   ・pret/pokegold・pokecrystal（英語版の 逆アセンブル。マップ・定数を 読む 道具 と テストで 使う）
#   ・SameBoy ハーネス（リポジトリの tools/sameboy-harness。画面なしで ROM を 動かして 確かめる。銀と 同じ もの）
#   ・元の ROM：引数の zip か .gbc を W/rom に 入れる（ROM は GitHub には 入れない）
set -e
E="$(cd "$(dirname "$0")" && pwd)"
W="${PKM_WORK:-$HOME/pkmwork}"
mkdir -p "$W/rom" "$W/o"
cd "$W"
if [ ! -x rgbds/rgbasm ]; then
  [ -d rgbds ] || git clone -q --depth 1 -b v1.0.4 https://github.com/gbdev/rgbds.git rgbds
  (cd rgbds && make -j"$(nproc)" rgbasm rgblink rgbfix rgbgfx >/dev/null)
fi
[ -d pokegold ] || git clone -q --depth 1 https://github.com/pret/pokegold.git pokegold
[ -d pokecrystal ] || git clone -q --depth 1 https://github.com/pret/pokecrystal.git pokecrystal   # クリスタル（tools/npcmon_gen.py など）
"$E/../tools/sameboy-harness/setup.sh" >/dev/null
for f in "$@"; do
  case "$f" in
    *.zip) unzip -o -q "$f" -d "$W/rom" ;;
    *) cp "$f" "$W/rom/" ;;
  esac
done
python3 -c "import PIL, numpy" 2>/dev/null || pip install -q pillow numpy --break-system-packages
echo "OK: $W に 用意しました"
echo "  ROM を 組む：cd gold && cp \"$W/rom/<後期版>.gbc\" base.gbc && RGBDS=$W/rgbds/ python3 build.py"
ls "$W/rom"
