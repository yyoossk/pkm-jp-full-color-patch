銀 カントー＆ジョウトの 作業用の 環境（テストの 道具・環境の 作りなおし・リリース）

■ 環境を 作りなおす（コンテナが 入れかわった とき）
  ROM と キットは GitHub に 入れて いないので、置き場所を わたして 実行する：
    CRYSTAL=クリスタル.gbc GIN0=銀.gbc GIN1=銀Rev1.gbc AKAFC=赤フルカラー.gbc PIKAFC=ピカチュウフルカラー.gbc \
    KIT_ZIP=金銀移植キット.zip  ./test/setup_env.sh
  （それぞれの CRC32 は setup_env.sh の 頭に 書いて ある。クリスタル版 カントー＆ジョウトの パッチは inputs/ に 入って いる）
  rgbds v1.0.4・逆アセンブル（pret の pokecrystal・pokegold・pokered）・SameBoy ハーネスは GitHub から 取って 作る。
  最後に ビルドして、テストの 出発点 work/ng1.st（新しい ゲームの 主人公の 家 2F）を 作る。

■ テスト（SameBoy ハーネスで 実際に 動かす）
  cd test/work して 実行（画像は そこに できる）。どれも build/銀カントー＆ジョウト.gbc を 使う。
  h.py      … H クラス：warp（マップ・座標へ）・flag／isflag（イベントの フラグ）・step・snap・sheet（写真の 一覧）
  strong.py … 手持ちを 強く する（種類・わざ・レベル）。戦闘の テストで 使う
  sv.py     … ROM の マップの 表（hdr・ev（イベント）・maps）
  t*.py     … 項目ごとの テスト（第142〜144弾：tsilph144・tcc2・tball・tcure・tspeed・tdt・tfly2・trival・tdojo・tng など）
  ips_check.py … ips を 当てて CRC32・SHA-1 を 出す
  よく 使う WRAM・フラグの 番地は 作業メモ.txt（第142弾・第144弾の 所）。

■ リリース
  python3 test/release.py 1.4.8 2026/12/30 なおした.txt
  → /home/claude/release/ に リリース用 zip（通常版／時計機能なし版、ips のみ）と ブログ用 HTML（確認用の 値・更新履歴を 更新）。
