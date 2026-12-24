クリスタル追加機能パッチの テスト（env/test/crystal）
================================================================================

1. 環境を 作る（新しい 作業場所で 1回）
   ./env/setup.sh "Pocket Monsters - Crystal Version (Japan).zip"
     … W（PKM_WORK、なければ ~/pkmwork）に rgbds 1.0.4・pret の pokegold・pokecrystal を 入れ、tools/sameboy-harness を 組む
   export PATH=$W/rgbds:$PATH
   crystal/base.gbc に 元の ROM（ポケットモンスター クリスタルバージョン、CRC32 270C4ECC。W/rom に ある）を 置く（GitHub には 入れない）
   ・ハーネスは リポジトリの tools/sameboy-harness（環境変数 HARNESS で かえられる）
   ・テストの ファイル（ステート・画像・テスト用 ROM）は 環境変数 TESTOUT（なければ W/o/crystal）

2. ビルド
   cd crystal && python3 build.py OUT.gbc $(cat buildlist.txt)   … 通常版（60fps版は 後ろに src/fps60.asm、251匹そろう版は buildlist251.txt）
   python3 env/release/crystal_release.py OUTDIR                 … 4つの 版の ROM・ips・リリース用 zip（OUTDIR/zp を env/release/mkzip.py で）と CRC32・SHA-1

3. テスト用の ROM
   python3 env/test/crystal/mktest.py $W/o/crystal/vt.gbc [251] [60]
   スタートメニューの「パソコン」で $7c:$7800 の スクリプト（testscript.asm）を 動かす ROM。
   h.py の mkrom / go が その 場所に スクリプトを 書いて、パソコンを えらんで 動かす。
   スクリプトの 命令の 番号は 英語版 金銀と 同じ（クリスタルの 番号では ない）：
     givepoke $2d 種類,レベル,道具,0 ／ warp $3c グループ,マップ,x,y ／ setevent $33・clearevent $32 番号（2バイト）／
     setflag $36 番号（2バイト。バッジ $1b〜$2a）／ giveitem $1f 道具,個数 ／ setmapscene $12 グループ,マップ,シーン ／
     showemote $74 ふきだし,人,フレーム ／ farjump $04 バンク,アドレス（2バイト）／ loadwildmon $5c 種類,レベル ／
     startbattle $5e ／ reloadmapafterbattle $5f ／ end $90
   マップの 番号：日本版は 英語版クリスタルの グループ − 2 が 多い（ワカバタウン (24,4)、キキョウシティ (10,5)、
     マダツボミのとう 3階 (3,3)、やけたとう 地下1階 (3,14)、39ばんどうろ (1,13)、いかりのみずうみ (9,6)、43ばんどうろ (9,5)、
     こおりのぬけみち 地下1階 (3,62)）。わからない ときは t_warp.py で 写真を とって 確かめる。
   イベントの 番号は 英語版と ちがう ことが ある（赤い ギャラドス $0751、やけたとうの わざマシン $0657 など。
     wMapObjects（$d711、16バイトずつ）の +12 に その 人の 番号が 入って いる）。
   パソコンの 本当の スクリプト（PCScript $2f:$4192）は farjump $04,$2f,$92,$41 で 動かせる。

4. テストの 手順（ステートは その ROM で 作った もの しか 使えない。ROM を 作りなおしたら 作りなおす）
   python3 env/test/crystal/intro.py ROM intro_n           … 新しい ゲームの はじめ（名前は「ア」）まで
   python3 env/test/crystal/room.py ROM intro_n room_n     … 自分の 部屋で 動ける ところまで
   ROOM=room_n python3 env/test/crystal/t_*.py ROM ...     … 下の テスト（ROOM は 使う ステートの 名前）
   ・t_warp.py ROM グループ マップ x y        … ワープして 人の 一覧と 写真
   ・t_sprites.py ROM 名前 グループ マップ x y … 人の 絵の 表（wUsedSprites）に たりない 絵が ないか・人の タイル番号（tilecheck）
   ・t_pc.py ROM 名前 グループ マップ x y キー … パソコン（どうぐを あずける など）の 前後で 絵と タイル番号
   ・t_battle.py ROM 名前 グループ マップ x y  … メニューと 戦闘の あとの タイル番号
   ・t_levelup.py ROM 名前                      … どくの ヒノアラシが レベルアップ（のうりょくの わく）
   ・t_ball.py ROM 名前 キー                    … どくで モンスターボールを 投げる（ミュウツー Lv5）
   ・t_route27.py ROM 名前 キー                 … 27ばんどうろの「カントーへの 第一歩」の おじさん
   h.py の 道具：go（スクリプトを 動かす）・setup（ポケモン 2匹 → スクリプト）・walk・nav・surf・bike・startmenu・
     tilecheck（人の オブジェクトの +2 と wUsedSprites の タイルが 同じか）・objs（人の 一覧）・shot・sheet。
   アドレス（日本版）：wObjectStructs $d4c9（WRAM バンク1、$28 バイトずつ）・wUsedSprites $d185・wMapObjects $d711・
     手持ち $dc9d（数）／$dca5（1匹め）・wRepelEffect $dc67・wPlayerState $d950・タイルマップ $c4a0・wAttrmap $cdcd・
     wBattleMode $d25e。

5. 気を つける こと
   ・テスト用 ROM は「パソコン」が テスト用に なって いる ので、本物の パソコンを 試す ときは farjump で 呼ぶ。
   ・ステートを ほかの ROM で 読むと、戦闘の 画面が くずれる など 本当で ない バグが 出る。
   ・同じ 名前の テスト用 ROM を 同時に 作らない（名前が ぶつかる）。並列で 動かす ときは 名前を かえる。
