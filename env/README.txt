作業用の 環境（金・銀・クリスタル などの 確かめと リリースに 使う 道具）
=====================================================================

新しい 作業場所（コンテナ）でも、これで 同じ 環境が すぐ 作れる。
ROM・セーブ・ステートは 入れない（作業用の フォルダ W に おく）。

  ./env/setup.sh 金の初期版.zip 金の後期版.zip
    W ＝ 環境変数 PKM_WORK（ない ときは ~/pkmwork）。この 中に
      rgbds/（v1.0.4）・pokegold/（pret の 英語版。定数と マップ）・rom/（元の ROM）・o/（テストの 画像）
    を 作り、tools/sameboy-harness/bin（SameBoy の ハーネス。銀と 同じ もの）を 組む。

■ SameBoy ハーネス（リポジトリの tools/sameboy-harness）
  画面なしで ROM を 動かす gbrec・gblink（2台）と、Python の GR クラス。
  ボタン・メモリの 読み書き・画面写真・録画・ステート・untilpc など（src/gbrec.c の 先頭に 一覧）。
  setup.sh build で GitHub から SameBoy（c458e7c）を 取って 組む。

■ release/
  ips.py   … OUT.gbc=PATCH.ips を ならべて 呼ぶ。元の ROM の どちら（初期版・後期版）に 当てても 同じ ROM に なる IPS を
              作り、両方に 当てて たしかめる（元の ROM は IPS_BASES、ない ときは W/rom の 金の 2つ）。
              元の ROM より 後ろは 0 で のばした ものと くらべ、さいごの バイトは かならず 書く。
  mkzip.py … mkzip.py ZIP フォルダ 中の名前。日本語の ファイル名が こわれない zip（UTF-8 の しるし つき・フォルダ つき）。
  金の リリース：gold で 4つを 組んで、
    python3 env/release/ips.py "kin.gbc=zp/通常版/ポケットモンスター金 追加機能.ips" \
      "kin60.gbc=zp/60fps版/ポケットモンスター金 追加機能 60fps.ips" \
      "kin251.gbc=zp/251ひきそろう版/通常版/ポケットモンスター金 追加機能 251ひき.ips" \
      "kin251_60.gbc=zp/251ひきそろう版/60fps版/ポケットモンスター金 追加機能 251ひき 60fps.ips"
    python3 env/release/mkzip.py "ポケットモンスター金 追加機能パッチ.zip" zp "ポケットモンスター金 追加機能パッチ"

■ test/gold/
  h.py … 金の テストの 土台（W の 中で 動かす）。
    newgame(rom, state)        … 新しい ゲームを A 連打で はじめて 主人公の へやで ステートを 作る（ある ときは 読む）
    script(g, バイト列)         … WRAM（$d740）に 書いた スクリプトを 次の フレームで 動かす
                                  （wMapReentryScriptQueueFlag $d175・バンク $d176・場所 $d177）
    warp(g, 'ROUTE_39', x, y)   … pokegold の マップの 名前で ワープ（3c グループ 番号 x y 90）
    givepoke(g, 'CYNDAQUIL', 30)… ポケモンを もらう（2d 種類 レベル 0 0 90。ニックネームは B で とばす）
    setev(g, 'EVENT_...', 0/1)  … イベントの しるし（wEventFlags $d7aa）
    tilecheck(g)                … 出て いる 人の タイル番号が wUsedSprites と あって いるか（ちがう 人の 一覧）
    sheet(画像, 出す名前)        … 画像を 並べる
    スクリプトの 命令：3c warp・2d givepoke・1f giveitem（どうぐ 数）・5c loadwildmon（種類 レベル）・5e startbattle・
      5f reloadmapafterbattle・68 applymovement（だれ 場所2バイト。動きも WRAM に 書ける）・74 showemote・90 end
  t_*.py … Ver.1.7.0 で 使った 確かめ（人の ポケモン・レベルアップの わく・ボールを 投げる 間・ふきだし・
           イベントの あとの 連れ歩き・つなぎ目）。例：python3 t_npc2.py k1 r39 ROUTE_39 8 14
           （W に k1.gbc を おいて、W の 中で 動かす。新しい ゲームの ステートは なければ 作る）
           t_item.py・t_fly.py・t_farf.py・t_mew2.py・t_conn_all.py … Ver.1.8.1 の 直し（ボックスの もちもの・そらをとぶの アイコン・
             カモネギ・251ひき版の ミュウツー・つながりで 入った あとの 歩く 人の 絵）
           t_gift.py・t_shk.py … Ver.1.8.0 の もらえる ポケモンを ボックスへ（t_gift.py k2 eevee など）
           t_lv.py・t_ball.py の 前に t_mkbattle.py k1（どくの ポケモンで 戦闘の はじめの ステートを 作る）
  ワープは どうしても 進めない ときだけ 使い、ふだんは 歩いて 確かめる。

■ クリスタル（env/test/crystal・env/release/crystal_release.py）
  env/test/crystal/README.txt を 見る。テスト用 ROM（スタートメニューの「パソコン」で $7c:$7800 の スクリプトを 動かす）を
  mktest.py で 作り、intro.py → room.py で ステートを 作って、t_*.py で 確かめる。
  リリース：python3 env/release/crystal_release.py OUTDIR（4つの 版を 組み、ips・zip・CRC32・SHA-1）。
