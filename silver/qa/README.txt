銀の 作業用の 環境（組み立てと テスト）

■ 組み立て（silver/ の 中で）
  ./b.sh        … 通常版 t.gbc・60fps版 t60.gbc を 同時に 組み立てて CRC32 を 出す
  ./b.sh 251    … 251匹そろう版 e.gbc・e60.gbc も
  いる もの：rgbds 1.0.4（PATH に ない ときは export RGBDS=<rgbds の フォルダ>/）、Python 3、
  silver/base.gbc（銀 後期版 0AEA5383）。リリースの IPS は 初版も 当てられる ように
  silver/gin0.gbc（銀 初版 BE1B928A）も おいて python3 mkips.py t.gbc 通常版.ips base.gbc gin0.gbc

■ テストの 道具（SameBoy ハーネス：リポジトリの tools/sameboy-harness）
  1. tools/sameboy-harness/setup.sh build   … SameBoy・rgbds を 取って きて bin/gbrec を 作る（1回）
     （ほかの 場所に ある ときは export SAMEBOY_HARNESS=<その フォルダ>）
  2. pip install pillow numpy --break-system-packages
  3. silver/ の 中で python3 qa/mkroom.py t.gbc   … はじめから 自分の 部屋まで 進めた ステート qa/room.st を 作る
     （ステート・ROM は git に 入れない。ROM を 作りなおしたら 作りなおす）
  4. python3 qa/t_walk.py t.gbc  など

■ qa/lib.py（どの テストも 使う）
  start(rom)            room.st から はじめ、主人公の 名前を ゴールド、手持ちを ピカチュウ Lv50・ワニノコ Lv50・
                        チコリータ Lv30（ニックネーム なし）に する
  go(g, グループ, マップ, ワープ番号)  部屋の 階段を その マップの ワープに かえて 歩いて 入る（マップの 番号は pret/pokegold の
                        constants/map_constants.asm の 順。例：go(g,26,3,2) は ヨシノシティの ポケモンセンターの 前）
  script(g, バイト列)   $d740 に スクリプトを 書いて 動かす（例：[0x74,0,0,15, 0x90] ＝ showemote・end）
  pos・step・goto・fwpos（連れ歩きの 場所）・wild（やせいの 戦闘）・wait_menu（戦闘の メニューまで）
  h.sheet(ファイル, 出力, cols, scale)  画面写真を 並べた 1枚の 画像

■ テスト（どれも python3 qa/<名前>.py <rom> <しるし>。写真は /tmp に）
  t_walk.py  ヨシノで 16歩 あるいて 主人公と 連れ歩きの 場所を 出す（2つの ROM で くらべる）
  t_b.py     イベントの「！」・じしんの あと 連れ歩きが ついて くるか
  t_c.py     スクリプトで 主人公を 動かした あとの 連れ歩きの 場所
  t_d.py・t_d2.py・t_d3.py  どくの ピカチュウの レベルアップの わく（とくぼうの 数字・色）
  t_de.py・t_e.py  どくで ボールを 投げる 間の 状態異常の 文字
  t_f.py・t_f2.py・t_shots.py  マップに いる ポケモンの 絵（39ばんどうろ・牧場・いかりのみずうみ など）
  t_go.py・t_w.py・t_w2.py  ワープ・やせいの 戦闘の 確かめ
