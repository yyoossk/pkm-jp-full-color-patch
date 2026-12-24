金 カントー＆ジョウトの 作業環境（作業用の コンテナが かわった ときに 作り直す）

■ つかいかた
  1. 下の ROM を 1つの フォルダに、この 名前で 入れる（ROM は GitHub に 入れない）。
  2. ROMS=そのフォルダ bash gold-kanto-johto/tools/env/setup.sh
     （リポジトリが まだ ないときは、この ファイルを 先に 取り出して 実行する。setup.sh が リポジトリを clone する）
  3. さいごに gold_full の CRC が 出る。作業メモの 最後の 版と 同じなら 作り直し できて いる。

■ 入れる ROM（名前・CRC32）
  crystal.gbc     270C4ECC  ポケットモンスター クリスタル（日本版）
  aka.gb          13652705  ポケットモンスター 赤（日本版）
  kin_early.gbc   524478D4  ポケットモンスター 金（日本版・初期版）
  kin_late.gbc    4EF7F2A5  ポケットモンスター 金（日本版・後期版）
  crystal_kj.gbc  A844BDEB  クリスタル版 カントー＆ジョウト（金銀移植キットの 完成パッチを 当てて 4MB に 0 で うめた もの）
  akafc.gbc       52621D3F  赤フルカラー 151匹そろう版 60fps版
  pkfc.gbc        60C018DB  ピカチュウフルカラー 151匹そろう版 60fps版

■ setup.sh が する こと
  ・リポジトリ：yyoossk/pkm-jp-full-color-patch（gold-kanto-johto）→ /home/claude/repo、yyoossk/crystal-satoshi-mod → /home/claude/yyoossk/
  ・RGBDS 1.0.4 → /home/claude/rgbds-src、pret の 4つ（作業メモの コミット）→ /home/claude/work/mod/ref
  ・SameBoy ハーネス（env/sameboy-harness の ソース）→ /home/claude/sameboy-harness
  ・置き場の リンク：work/scripts → tools、work/goldsrc → gold、/tmp/kfx → MOD の 追加機能キット
  ・env/derived の rammaps.pkl（RAM の 読みかえ表）・crystal_jp.sym を work/ref へ（作るには pret を 組む 必要が あるので 保存して おく）
  ・crystal_kj2：MOD の 24efc74^ の 木（/home/claude/yyoossk/csm110）で、build_phase110.py だけ 128b4f3 の もの。
    HEAD の build_phase110.py だと トレーナーの 名前が かわって、出来上がりが 1万バイト ちがう。
  ・crystal_kj3〜7：MODROOT＝/home/claude/k123root（crystal・aka・pkfc・akafc・ref・sameboy-harness）
  ・kin64（gold_kit.py）、gold_full（out/gold_full.gbc）
  ・テストの はじめの ステート：check/walk_stages.py g 0〜4 → /tmp/wt/st_new.st（研究所で 自由に なった 所）

■ テスト（tools/check/w142。talk.py の T を 使う：tp は hMapEntryMethod $F1 で 飛ぶ。$F2 だと 主人公が 出ない）
  t4・t5：シルフの 階段（一番上の 行の ワープ）    t1：9F 看護婦・5F レポート    t6：7F シゲル
  t8・t9：タマムシの おじいさん    t10：景品    t11：サファリの 朝・昼・夜    t12：ふしぎなアメで 進化
  t13：図鑑の 進化の ページ    t14：なみのりの 色    t15：そらをとぶの 地図    t16：トレーナーカード
  t17：22番道路の ゲート    t18：セキチクの ラプラス    t19：1歩の コマ数    t20：ボールを 投げた あとの 状態の 欄
  t21・t22：手持ちで 状態を 治す    t24・t25：11F サカキ    t26：シルフの 隠し アイテム・パソコン・曲
  出入口・人と 看板：check/wt/warptest.py・talkcrash.py（BANKS= で バンクを しぼれる）

■ 組み上がりの CRC32（Ver.1.3.7 の とき。版が 上がったら 作業メモの CRC と くらべる）
  crystal_kj2 CC280E1E・kj3 E39D81D4・kj4 82246039・kj5 B99FBFDE・kj6 A08CD518・kj7 9E707DFA・kin64 AB1839A0
  gold_full（通常版）70E405D8
