# テストの道具

ROM を人の操作なしで動かして確かめるための道具です。SameBoy（正確なゲームボーイエミュレーター）を、
標準入力のコマンドで動かすハーネス（`harness/`）と、それを使うテストのスクリプトです。

## はじめに1回（作業用の環境をつくる）

```
./scripts/setup_env.sh 元の青.gb
```
RGBDS v0.9.2（`tools/rgbds/`）と、ハーネス（`test/harness/bin/gbrec`）をソースから組み、
元の青から土台（`base/`）を作って全版を組みます（GitHub に届く環境が要ります）。

## テストを流す（`test/` で）

| スクリプト | 内容 |
|---|---|
| `mkst.py ROM 名前` | 新しいゲームを始めて、主人公の部屋に立つ所のステート（`st/名前.st`）を作る |
| `warpto.py` | 部屋の階段のワープの行き先を書きかえて、好きなマップへ行く（`warp(rom, マップ, 入口, ステート)`） |
| `blib.py` | 手持ちを作る（`mon`・`set_party`）、野生・トレーナーの戦闘を始める、WRAM の番地 |
| `k4.py 版 テスト [引数]` | 戦闘の直し・個数：icefire / aitiming N / medicine a〜f / aicure / expall / expswitch / qty |
| `lvbox5.py 版` | 状態異常でレベルが上がったときの能力値の箱の色（写真） |
| `npcv.py 版 マップ:入口:歩く向き …` | 町のポケモンの VRAM の絵が、連れ歩きの絵と同じか |
| `npct.py 版` | 話しかけたあと・戦闘のあとも、町のポケモンの絵のままか |
| `npcshots.py` | 町のポケモンの、前の版との写真（`prev/` の ROM を使う） |
| `run_all.sh` | 上のテストを 8 つの版で、3本ずつ同時に流す（結果は `results.txt`、写真は `out/`） |
| `mkprev.sh 文字 版…` | くらべる用の前の版を `prev/` に作る（`src/files.txt` のその文字をふくむ行をはずして組む） |

版の名前の前に `prev_` をつけると、`prev/` の ROM で同じテストを流します（例 `python3 k4.py prev_full_kin medicine a`）。
ステート・写真・ROM は Git に入れません（`.gitignore`）。

## ハーネスのコマンド（`harness/src/gbrec.c`）

`wait N`・`press KEYS N`・`shot file.ppm`・`peek ADDR N`・`poke ADDR VAL`・`vpeek`・`wpeek`・`pals`・`oam`・
`save`/`load`（ステート）・`bsave`/`bload`（.sav）・`rec`/`stoprec`（録画）・`untilpc`・`untilmem`・`watch`・`prof` など。
Python からは `harness/python/gr.py` の `GR` クラスで使います。
