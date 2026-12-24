# 作業用の 環境（テスト・ハーネス）

緑フルカラーの 直しや 機能を、画面なしの エミュレーターで 確かめる ための 道具です。
ROM・セーブデータ・ステートセーブ（ROM の 中身が 入る もの）は リポジトリに 入れません。下の 手順で 自分で 作ります。

## いる もの
- Linux（x86_64）、Python 3（Pillow・numpy）、gcc、git
- rgbds（v1.0.4 で 確かめた。`../tools/rgbds/` に おくか PATH に 通す。ハーネスの ブートROM を 組むのにも 使う）
- 元の ROM：ポケットモンスター緑（1.0 か 1.1）。`python3 tools/build.py <元のROM>` で `out/` に 12種類の ROM を 作って おく

## 1. ハーネス（SameBoy を 標準入力の コマンドで 動かす もの）を 組む
```
cd devenv
PATH=../tools/rgbds:$PATH ./harness/setup.sh build
```
GitHub から SameBoy（commit c458e7c）を 取ってきて、`harness/bin/gbrec`・`gblink` と ブートROM を 作ります（1分ほど）。
`harness/src/gbrec.c` には、ふつうの コマンドの ほかに `wpoke バンク*10000+番地 値`（WRAM の バンクを 決めて 書く）を 足して います。
連れ歩きの 版は WRAM の バンク7 を 使うので、テストでは $D000〜$DFFF を いつも バンク1 で 読み書き します（`tests/lib.py`）。

## 2. テストを 始める 状態を 作る
```
cd devenv/tests
python3 boot.py ../../out/ポケットモンスター緑初代グラフィックフルカラー.gbc st/room.st   # 新しい ゲームから 主人公の 部屋まで
python3 mkmart.py                                                                  # ニビの お店の 中（qty.py 用）
```
`st/` は リポジトリに 入れません。ROM を 作り直したら 作り直して ください。

## 3. テスト
`tests/` で 動かします。版は `s`（初代グラフィック）・`f`（金銀グラフィック）・`s6`・`f6`（60fps）・`sx`・`fx`（151匹）・`sx6`・`fx6`。
`ROMDIR=前の版の ROM の フォルダ/` を つけると、前の ROM で 同じ テストを 流して くらべられます（結果の 名前が `prev` に なる）。

| スクリプト | 確かめる こと |
|---|---|
| `med.py 版 a〜f` | 道具で 状態異常・こんらんを 治した ときの すばやさ・こんらん・道具の 数 |
| `aitiming.py 版 ターン数` | まひなおしで 治した ターンに、また まひに される 回数（相手の わざを 決める とき） |
| `expswitch.py 版` | 相手が 入れかえて もどした ポケモンを たおした ときの、2匹の 経験値（`DELAY=` で 乱数を ずらす） |
| `expall.py`・`expall_n.py 版` | がくしゅうそうちの 文（`_n` は ニックネームつき） |
| `icefire.py`・`icefire_n.py 版` | こおり → ほのお の 効き目 |
| `lvup.py 版 状態(16進)` | 状態異常で レベルが 上がった ときの 能力値の 箱の 色 |
| `qty.py 版 buy/sell` | 個数を 左右で 10ずつ（お店で 買う・売る） |
| `npcvram.py 版` | 町や 家の ポケモンの 絵が、連れ歩きの 絵と 同じか（VRAM を くらべる。金銀グラフィック版） |
| `npcmenu.py 版` | START メニューを 閉じて 人の 絵を 読みなおした あとも、ポケモンの 絵の ままか |
| `oamcmp.py 版` | 町や 部屋の 人の 色（OAM の パレット）を 前の ROM と くらべる |
| `warpscan.py 版 マップ,…` | マップに ワープして、人の 絵の 番号と VRAM の 場所を 出す |
| `npcshot.py 版` | ブログ用の 町の ポケモンの 画面 |
| `hudw.py`・`oamw.py` | HUD の 色・OAM の 色を 書いて いる 処理を さがす（watch の 例） |
| `matrix.sh` | 8つの 版で 上の テストを まとめて 流す（2本ずつ） |

ほかの 道具：`../tools/dis.py`（ROM の 一部を 逆アセンブルして 見る）、`../tools/mkrel.py`（リリース用の zip を 作る）。
