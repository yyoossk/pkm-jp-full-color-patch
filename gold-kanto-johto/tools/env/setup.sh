#!/bin/bash
# 金 カントー＆ジョウトの 作業環境を 一から 作る（作業用の コンテナが かわった とき）。
# つかいかた：ROM（README.txt の 表）を 1つの フォルダに 入れて
#   ROMS=/そのフォルダ bash setup.sh
# すでに ある ものは とばす。さいごに gold_full を 組んで、作業メモの 最後の 版と CRC が 同じか 見る。
set -e
ROMS=${ROMS:?ROM の フォルダを ROMS= で わたす}
H=/home/claude
REPO=$H/repo                                   # yyoossk/pkm-jp-full-color-patch（gold-kanto-johto ブランチ）
MOD=$H/yyoossk/crystal-satoshi-mod             # yyoossk/crystal-satoshi-mod
W=$H/work
T=$REPO/gold-kanto-johto/tools
crc() { python3 -c "import zlib,sys;print('%08X'%zlib.crc32(open(sys.argv[1],'rb').read()))" "$1"; }
need() { # need ファイル名 CRC
  f="$ROMS/$1"; [ -f "$f" ] || { echo "ない：$f"; exit 1; }
  [ "$(crc "$f")" = "$2" ] || { echo "CRC が ちがう：$f（$(crc "$f")、$2 の はず）"; exit 1; }
}
need crystal.gbc 270C4ECC
need aka.gb      13652705
need kin_early.gbc 524478D4
need kin_late.gbc  4EF7F2A5
need crystal_kj.gbc A844BDEB
need akafc.gbc 52621D3F
need pkfc.gbc  60C018DB

# 1. リポジトリ
[ -d $REPO/.git ] || git clone -b gold-kanto-johto https://github.com/yyoossk/pkm-jp-full-color-patch $REPO
[ -d $MOD/.git ]  || { mkdir -p $H/yyoossk; git clone https://github.com/yyoossk/crystal-satoshi-mod $MOD; }

# 2. RGBDS 1.0.4（$H/rgbds-src に rgbasm など）
if [ ! -x $H/rgbds-src/rgbasm ]; then
  git clone -q https://github.com/gbdev/rgbds $H/rgbds-src
  (cd $H/rgbds-src && git checkout -q v1.0.4 && make -j2 rgbasm rgblink rgbfix rgbgfx >/dev/null)
fi
export PATH=$H/rgbds-src:$PATH

# 3. pret（作業メモの 先頭の コミット）
mkdir -p $W/mod/ref
for p in "pokecrystal 3c813b0" "pokered c5d8f2b" "pokeyellow ca1e8ba" "pokegold f2cde36"; do
  set -- $p
  [ -d $W/mod/ref/$1 ] || { git clone -q https://github.com/pret/$1 $W/mod/ref/$1; git -C $W/mod/ref/$1 checkout -q $2; }
done
[ -f $W/mod/ref/pokered/gfx/tilesets/gym.2bpp ] || rgbgfx -c dmg=e4 -o $W/mod/ref/pokered/gfx/tilesets/gym.2bpp $W/mod/ref/pokered/gfx/tilesets/gym.png

# 4. SameBoy ハーネス（ソースは env/sameboy-harness。GitHub から SameBoy と rgbds 0.9.4 を とって 組む）
if [ ! -x $H/sameboy-harness/bin/gbrec ]; then
  mkdir -p $H/sameboy-harness; cp -r $T/env/sameboy-harness/* $H/sameboy-harness/
  chmod +x $H/sameboy-harness/setup.sh; $H/sameboy-harness/setup.sh build
fi

# 5. 置き場
mkdir -p $W/ref/akafc $W/out $H/roms /tmp/wt /tmp/w131 /tmp/w142
ln -sfn $T $W/scripts; ln -sfn $REPO/gold $W/goldsrc; ln -sfn $W/mod/ref/pokegold $W/ref_pokegold
ln -sfn "$MOD/kitfx/クリスタル追加機能キット（全機能・60fps・バグ修正）" /tmp/kfx
cp --update=none "$ROMS/crystal.gbc" "$H/roms/Pocket Monsters - Crystal Version (Japan).gbc"
cp --update=none $ROMS/kin_early.gbc $ROMS/kin_late.gbc $ROMS/crystal_kj.gbc $W/ref/
cp --update=none $ROMS/akafc.gbc $ROMS/pkfc.gbc $W/ref/akafc/
cp --update=none $T/env/derived/rammaps.pkl $T/env/derived/crystal_jp.sym $W/ref/
cp --update=none $W/ref/kin_late.gbc $REPO/gold/base.gbc     # gold_kit.py の 元（コミット しない）

# 6. kj2：MOD の 24efc74^ の 木に、build_phase110.py だけ 128b4f3 の もの（トレーナーの 名前を かえる 前）
K2=$H/yyoossk/csm110
if [ ! -d $K2 ]; then
  git -C $MOD worktree add -q $K2 24efc74^
  git -C $K2 checkout -q 128b4f3 -- tools/build_phase110.py
  mkdir -p $K2/crystal $K2/aka $K2/akafc $K2/pkfc
  cp "$ROMS/crystal.gbc" "$K2/crystal/Pocket Monsters - Crystal Version (Japan).gbc"
  cp "$ROMS/aka.gb" "$K2/aka/Pocket Monsters - Aka (Japan) (SGB Enhanced).gb"
  cp "$ROMS/aka.gb" $K2/akafc/akafc.gbc                                   # 第102弾は 赤の 曲 だけ 読む
  python3 -c "open('$K2/pkfc/pkfc.gbc','wb').write(bytes(0x100000))"      # 0 で うめた ダミー
  ln -sfn $W/mod/ref $K2/ref; ln -sfn $H/sameboy-harness $K2/sameboy-harness
fi
export PYTHONPATH=$H/sameboy-harness/python
[ -f $W/ref/crystal_kj2.gbc ] || (cd $T/kj2 && MODROOT=$K2 sh make_kj2.sh $W/ref/crystal_kj.gbc $W/ref/crystal_kj2.gbc)

# 7. kj3〜kj7（MODROOT ＝ k123root：crystal・aka・pkfc・akafc・ref・sameboy-harness）
KR=$H/k123root
if [ ! -d $KR ]; then
  mkdir -p $KR/crystal $KR/aka $KR/pkfc $KR/akafc
  cp "$ROMS/crystal.gbc" "$KR/crystal/Pocket Monsters - Crystal Version (Japan).gbc"
  cp "$ROMS/aka.gb" "$KR/aka/Pocket Monsters - Aka (Japan) (SGB Enhanced).gb"
  cp $ROMS/pkfc.gbc $KR/pkfc/pkfc.gbc; cp $ROMS/akafc.gbc $KR/akafc/akafc.gbc
  ln -sfn $W/mod/ref $KR/ref; ln -sfn $H/sameboy-harness $KR/sameboy-harness
fi
for k in 3 4 5 6 7; do
  [ -f $W/ref/crystal_kj$k.gbc ] || (cd $T/kj$k && MODROOT=$KR sh make_kj$k.sh)
done

# 8. 追加機能パッチの 金（kin64）と 金 カントー＆ジョウト
[ -f $W/ref/kin64.gbc ] || (cd $T && python3 gold_kit.py)
cd $W && python3 scripts/gold_full.py > /tmp/bfull.log 2>&1
echo "gold_full：$(crc $W/out/gold_full.gbc)（ROM の CRC。作業メモの 最後の 版の『組んだ ROM』と くらべる）"
for k in 2 3 4 5 6 7; do echo "crystal_kj$k：$(crc $W/ref/crystal_kj$k.gbc)"; done
echo "kin64：$(crc $W/ref/kin64.gbc)"

# 9. テストの はじめの ステート（研究所で 自由に なった 所）
if [ ! -f /tmp/wt/st_new.st ]; then
  (cd $T/check && for s in 0 1 2 3 4; do python3 walk_stages.py g $s; done) && cp /tmp/wt/st_g_4.st /tmp/wt/st_new.st
fi
echo できた
