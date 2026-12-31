ポケットモンスター金 追加機能パッチ　ソース（Ver.1.8.1）
==============================================

このフォルダで python3 build.py を 実行すると、Ver.1.8.1 の ROM が できます。
  ・kin.gbc（通常版）　CRC32 01E374FD
  ・kin60.gbc（60fps版）CRC32 423031DA
  ・kin251.gbc（251ひき そろう版の 通常版）　CRC32 80C0BE44
  ・kin251_60.gbc（251ひき そろう版の 60fps版）CRC32 E305DB67
    251ひき そろう版：野生（src/wild251_gold.asm）・ショップ（src/masterball251.asm）・ずかんの 文字（src/dexinfo251_gold.asm）を
    かえて、src/edition251_gold.asm を 足す（build.py の FILES251）。ふつうの 版の ROM は かわらない。
    ・野生：その 版で 出ない ポケモンを、ほかの 2つの 版と 同じ マップ・枠・レベルに（朝・昼に 足して 夜は 元の まま など）。
      tools/wild251_jp.py で、data/251/かえる枠_金.txt を src/wild_gold.asm（殿堂入りの 前の 書きかえ）と 日本版の 表に あてて 作る
      （日本版の 金は ヒメグマ・リングマ と ゴマゾウ・ドンファン が 英語版と 逆 なので 入れかえて 読む）。
    ・つうしん しんかの 10ぴきは Lv37 で しんか（ヤドンは おうじゃのしるし を もたせて Lv37 で ヤドキング、なしなら ヤドラン）。
    ・ウツギ はかせの けんきゅうじょで 3びき とも もらえる（えらんだ 1ぴき だけ きのみ）。
    ・まえの 版の セーブデータ（1ぴき もらった あと）でも、ウツギ はかせに はなしかけると のこりの 2ひきを くれる。
    ・殿堂入りの あと：アルフの いせきの けんきゅうじょで オムナイト・カブト（Lv30）、シロガネやまの おくに ミュウツー（Lv70）、
      グレンじまに ミュウ（Lv50）。しるしは wEdFlags（$d7a3）。
    ・コガネデパート 4F で しんかの いし 6つ・おうじゃのしるし を 2100円で 売る。
  （Ver.1.8.1 で 直した もの（クリスタル追加機能パッチ Ver.1.8.1 の 分）：
    ・ボックスへ おくった ポケモンの もちもの（元の ゲームの バグ）：GivePoke（$03:$6591 の 12バイト）を GB_BoxItem（SRAM を
      開いて wCurItem を いつも sBoxMon1Item に）。前の 戦闘の 相手の もちものに なって いた。src/giftbox.asm
    ・そらをとぶ の アイコン：src/follow_fly.inc（$23:$4bc3・$4c0f・$4c1b → バンク$7d）。手持ちと 同じ 色を OBJ パレット7 に、
      連れ歩きの 白い したじき（Fw_LoadMask）を 後ろに。hCGBPalUpdate は 立てない（Fw_OwnPalHW・Fw_OwnPalQuiet）。
      はじめの フレームは OAM を パレット7 に してから 色を 書く（VBlank を まつ 間に 前の OAM が 写って 1コマ オレンジに なった）。
    ・カモネギの 連れ歩きの 横・後ろの 色：tools/follow_gen.py の PIXFIX（gfxdata/follow_icon/082.2bpp・mask.bin）。
    ・マップに いる ポケモンの アイコンの 穴：穴を 色1 で うめた 絵（gfxdata/follow_icon/npcmon.bin、バンク$7c）を
      Fw_NpcMonSprite が 読む。251ひき版の ミュウツー・ミュウも（edition251_gold.asm の ED_NPCMON_FILL）。
    ・251ひき版の ミュウツー・ミュウが 上下に 向きを かえる：F1_Bounce（バンク1 $7fe3 に うつした）で $34・$44 も 2コマに。
    ・金では 起きない もの：テッポウオ（44ばんどうろは もともと テッポウオの 釣り）・つながりで 入った あとの 歩く 人の 絵
      （142組の うち 歩いて 入れる 117組で、マップの 歩く 人の 絵が ぜんぶ 止まり・歩き とも 正しかった。env/test/gold/t_conn_all.py）。
    Ver.1.8.0 の リリースは 通常版 6E06C143・60fps版 91FCCA4A・251ひき D0BE0041・251ひき 60fps 8F7E8AED）
  （Ver.1.8.0 で 足した もの（クリスタル追加機能パッチ Ver.1.8.0 と 同じ）：
    ・src/giftbox.asm：手持ちが いっぱいでも、もらえる ポケモンを いまの ボックスへ（ボックスも 30匹 なら 元の とおり もらえない）。
      「readvar VAR_PARTYCOUNT / ifequal PARTY_LENGTH」（1c 01 06 06 lo hi）の 6バイトを farsjump に して、
      バンク$4b の スタブで GB_RoomCheck（0 手持ち・1 ボックス・2 どちらも いっぱい）。マサキの 家の イーブイ（$13:$4969）、
      コガネの ゲームコーナーの 景品 6つ（$13:$5dc1〜$5eda。銀の 3つも）、スリバチやまの バルキー（$22:$5864）、
      タマムシの 景品 3つ（$27:$755f〜$75b1）。シャッキー（$2d:$7614 の special GiveShuckle / iffalse）は ボックスなら
      givepoke（きのみ・シャッキー・マニア）の あとで ID を マニア（$0206）・もちものを きのみに、きょう もらった しるし。
      そのまま：キキョウの トゲピーの タマゴ（$22:$6856）・35ばんどうろの ゲートの オニスズメ（$22:$6deb）。
    Ver.1.7.0 の リリースは 通常版 A0C6BFEF・60fps版 FF063543・251ひき C06EB641・251ひき 60fps 3F94BD48）
  （Ver.1.7.0 で 足した もの・直した もの（クリスタル追加機能パッチ Ver.1.6.1・1.7.0 の 分）：
    ・src/follow_npcmon.inc（新しい 機能）：マップに いる ポケモンの 絵の 人（39ばんどうろの ミルタンク・いかりのみずうみの 赤い
      ギャラドス・ワタルの カイリュー・ロケット団アジトの マルマイン・やけたとうの 3匹・ホウオウ・ルギア など 53人・37種類）を、
      その ポケモンの 連れ歩きの アイコン（絵と 色）に。表は tools/npcmon_gen.py が pokegold の maps から 作る（src/npcmon_data.inc）。
      マップを 読む とき（Fw_MapLoad）に スプライトを $a3〜 に・色を その ポケモンの 色に（PAL_NPC_EMOTE の 影は そのまま）、
      Fw_Prepare の はじめで wUsedSprites に 足す（いっぱい なら 使わない 組を けす）、GetMonSprite（$05:$4000 → $05:$5567）で
      連れ歩きの 絵を かえす。止まって いる・はねる 動き（$01:$4488）は 連れ歩きと 同じ 2コマ。白黒では 元の まま。
    ・人の タイル番号：Fw_LoadUsedSpritesGFX の さいごで Fw_RefreshTiles（並びが かわって、メニューの あとに ロケット団アジト
      地下2階の カイリューが 人の 絵に なって いた）。Fw_RefreshTiles は 表に ない 絵を とばし、hMapObjectIndex を もどす。
    ・follow の ついて いく 側には 歩く 動き（$08〜$37）だけ（ApplyMovementToFollower $01:$5467 を cp $38 / ret nc に。
      主人公の ふきだしの 間 連れ歩きが きえて いた）。
    ・スクリプトで 主人公が 動いた あと 2マス 以上 はなれて いたら、主人公の 場所に おきなおす（Fw_Update .resync）。
    ・状態異常の 色：レベルアップの のうりょくの わく（$0f:$6eb0・$6ec6 → SC_LevelBoxOpen・Close）の 間は ふつうの 色に
      （とくぼうの 数字が 出なかった）。リュックから もどって ボールを 投げる 間 状態異常の 文字が くずれて いたのを 直す
      （ますが 空白でも 状態異常なら バンク1。バンク1 の $7f を 白に）。VRAM の バンク1 を 使う 間は 割りこみを とめる。
    Ver.1.6.1 の リリースは 通常版 E13AB119・60fps版 C1124704・251ひき FFB8F1BE・251ひき 60fps 6F2E4A57）
  （Ver.1.6.1 で かえた もの：
    ・せっていを 2ページに した（src/clockopt_gold.asm）。1ページめ は 元の 7つ と とけい、2ページめ に かいふく。
      カーソルが ページを こえたら（下・上・まわりこみ）わくの 中を かきなおす（Options_CheckPage。
      1ページめ は 元の 開いた ときと 同じ 処理を バンク$39 に farcall して かく）。右下に「1／2」「2／2」。
      今の ページは wClockSub（$de37）の ビット7。
    Ver.1.6.0 の リリースは 通常版 F7B01A15・60fps版 7ADD371D・251ひき F16D232F・251ひき 60fps AB2DE961）
  （Ver.1.6.0 で 足した もの：
    ・src/pcheal.asm：ポケモンセンターで 回復した あと（ことわった とき・ポケルスの とき も）主人公が 下を むく。
      A ボタンを 連打しても ジョーイさんに また 話しかけない。ジョーイさんの スクリプト（バンク$36:$408a）の
      $40bc（回復の アニメ）・$40f8（おわり）・$4100（ポケルスの おわり）を farsjump で バンク$4b:$4400 へ。
    ・せってい（src/clockopt_gold.asm）の いちばん下に「かいふく ふつう／はやい」。はやい なら 回復の アニメ（ボールを 機械に
      のせる・曲）を はぶいて 回復の 音だけ。しるしは wOptions2（$d1b0）の ビット3。
    Ver.1.5.2 の リリースは 通常版 3BCC0B7D・60fps版 FE03E35A・251ひき 2DC0CEFD・251ひき 60fps 7CEE43F8）
  （Ver.1.5.2 で かえた もの：
    ・src/nobillcall.asm：ボックスが いっぱいに なった ときの マサキからの 電話を かけて こない ように した
      （PokeBallEffect .SendToPC の set BATTLERESULT_BOX_FULL, [hl] を nop に。自動で 次の ボックスに 切りかえる ので）。
    Ver.1.5.1 の リリースは 通常版 5ED0CE0A・60fps版 0446F4D2・251ひき E4AD16F0・251ひき 60fps AA8665C5）
  （Ver.1.5.1 で 直した もの：
    ・イベントの follow（人が 先頭で 主人公が ついて いく）でも、Bダッシュの とき 連れ歩きの 予定（wFollowMovementQueue）を
      はやい 歩きに かえる 処理（Fw_FastQueue）が 動きうる 形 だった（クリスタルの キキョウシティの せんせいの バグと 同じ しくみ）。
      スクリプトの 間（wScriptMode ≠ 0）と 人が 先頭の follow（wObjectFollow_Leader ≠ 0）では なにも しない ように した
      （src/follow_gold_update.inc）。Fw_NextMove は もとから 連れ歩き（スプライト $e2）の ときだけ 速さを かえて いる。
    ・手持ちで 連れ歩きを やめて（SELECT）メニューを とじると、持って いない ピカチュウが 出て、マップが かわるまで のこった。
      Fw_GetSprite が 連れ歩く ポケモンが いない とき ピカチュウ（24）に して いた → 前に 読んだ 絵の まま に。
      ボールに もどる アニメで Fw_GetLead が Fw_Index の carry で ボールの 絵を かえさず、アニメが おわらなかった → ボールは いつも かえす。
      色も 前に 使った 色の まま（wFwLastColors $d78d〜$d790）。（src/follow_gold.asm）
    ・つよさの 画面の 個体値で、のうりょくが 100 より 大きいと 百の くらいの 数字が のこった（のうりょくは x 15〜17。
      けすのを x 16 から して いた）→ x 15〜18 を けして x 17〜18 に 出す（src/dvview.asm）。
    Ver.1.5.0 の リリースは 通常版 9E772173・60fps版 C04909A5・251ひき 1B1835A6・251ひき 60fps D4E14548）
  （Ver.1.5.0 で 足した・直した もの：
    ・src/tmshop.asm：1回しか もらえない わざマシン 32こを タマムシデパート 3F で 買える（メニューで 3つの 店に わける。
      表は src/masterball.asm の GetMart の フックから TmShopMart）。
    ・src/daycareout.asm：タマゴが みつかった ときの そだてやの おじいさんを 外の 道（10, 15）に 立たせる。
    ・src/eggfast.asm：タマゴが うまれるまでの 歩数を 半分（128歩 ごとに へる）。src/eggsteps.asm の 計算も 128歩 ごとに。
    ・連れ歩きの 後ろ・横の 色：スイクン・ポッポ の 色の あて方を 手で きめた（tools/follow_gen.py の WALK_SWAP_FIX）。
    Ver.1.4.0 の リリースは 通常版 5DB51AED・60fps版 26DD595B・251ひき 4D0166B5・251ひき 60fps FE6A42BC）
  （Ver.1.4.0 で 足した・直した もの：
    ・251ひき そろう版（上）を 足した。
    ・場所の 名前の 札が 出て いる 間に となりの マップへ 歩いて 入ると、札が しばらく 白く なった。
      wMSState の ビット6 を「wBGPals2 の パレット7 も 札の 色に した」しるし に して、札を 出す とき・MapSign_Init・
      ApplyMapPalettes の 行（割りこみを 止めて 呼ぶ）で wBGPals2 の パレット7 を 札の 色に、Hide で wBGPals1 から もどす。
      札の 絵は $45:$6f00 に うつした（src/mapsign.asm）
    Ver.1.3.3 の リリースは 通常版 D4AF6B5B・60fps版 F22C69C6）
  （Ver.1.3.3 で 直した もの：
    ・場所の 名前の 札が 消える とき、1フレーム だけ 白く 出る ことが あった（パレット7 を 先に もどして いた）。
      札（ウィンドウ）を 先に 消して、札の 行（LY 112〜143）を かいて いない ときに もどす（src/mapsign.asm の MapSign_Hide）
    Ver.1.3.2 の リリースは 通常版 ED41E1F6・60fps版 D2516C02）
  （Ver.1.3.2 で 直した もの：
    ・殿堂入りの あとの フリーザー・サンダー・ファイヤーが 出なかった（連れ歩きの マップオブジェクト〔人の 数＋2 の 番号〕と
      同じ 番号に 書いて いて、連れ歩きに 上書き されて いた）。鳥の 番号を その つぎに した（src/legends.asm）
    Ver.1.3.1 の リリースは 通常版 EDF43780・60fps版 B0041D37）
  （Ver.1.3.1 で 直した もの：
    ・手持ちの 画面の ★の 場所を かえた。状態異常の 文字と かさなって「ねむり」が こわれて いた。
      色ちがいの ★は「ＨＰ：」の 上（src/partyshiny.asm）、連れ歩きの 赤い ★は HP の 数字の 右（src/follow_gold_update.inc）、
      その ますの 色は src/statuscolor_gold.asm の .marks
    Ver.1.3.0 の リリースは 通常版 7A2908AB・60fps版 867FDB62）
  （Ver.1.3.0 で 足した もの：
    ・場所の名前の札を クリスタルと 同じに した
    ・全ポケモンの 連れ歩き（src/follow_gold.asm。金銀連れ歩きキットから。話しかけると 会話・ピカチュウは 表情の 絵、
      手持ちの 画面の SELECT で 連れ歩く ポケモンを えらぶ、ボールの 出入り、Bダッシュ）
    ・相手の HP の わくの 線を 数字の 下に（src/enemyhp_gold.asm）
    ・クリスタル追加機能キットの 51〜57：16この バッジの あとの 四天王・ワタル・ライバル（src/league.asm）、
      景品の わざマシンの わざの 名前（src/prizetm_gold.asm）、サファリの 歩数・ボールの 表示（src/safari/safari.asm）、
      そだてやで 今の レベル（src/daycarehint.asm）、状態異常・PP の 色（src/statuscolor_gold.asm）、
      ずかんの タイプ・種族値・進化の ページ（src/dexinfo_gold.asm）
    ・スタートメニューの ならび：ずかん・ポケモン・リュック・ポケギア・パソコン・主人公・レポート・せってい
    ・むしとり大会で パソコンへ おくる とき、いまの ボックスが いっぱい なら 次の あいて いる ボックスへ おくる
      （「○○を ボックス２に おくりました！」。src/contestpc.asm。戦いの 中なので SRAM から SRAM へ 1バイトずつ 写す）
    ・人が 多い 所で 重いのを 直した：フィールドの ボールの 色は その人の OAM を 書きおえた あとで まとめて なおす
      （src/fieldcolors.asm の FC_END_HOOK）、60fps の まん中の 位置の 計算と もどす 所を call なしで（src/fps60.asm）、
      連れ歩きの 白い 下じきは OAM が いっぱい なら さがさない（src/follow_gold_vram.inc）
    前の Ver.1.2.1 は 通常版 282A970B・60fps版 25F5129D）

用意するもの
  ・元の ROM：ポケットモンスター金 後期版（CRC32 4EF7F2A5）を base.gbc の 名前で このフォルダに おく
    （ROM は 入って いません）
  ・RGBDS 1.0.4（rgbasm・rgblink・rgbfix）。PATH に 入れるか、環境変数 RGBDS に その フォルダを 書く
  ・Python 3

フォルダ
  src/       追加機能・バグ修正の ソース（ファイルの 先頭に しくみの 説明）
  src/safari サファリゾーン（safari_gen.asm は ピカチュウの データから 作った もの）
  bf/        バグ修正で 使う データ
  gfxdata/   アイコン・ボールの 絵と 色、連れ歩きの 絵（follow・follow_cc・follow_icon）、ピカチュウの 表情の 絵（pikapic）
  data/      野生の ポケモンの 表
  tools/     アドレスを さがした ときの スクリプトなど（組み立てには 使わない）
  pokegold/  pret/pokegold の 定数・マクロ（includes.asm・constants・macros）
  build.py   組み立て

クレジット（連れ歩き。公開する ときは ブログ用 HTML の クレジットの 節にも 書く）
  ・連れ歩きのしくみ：Vulcandth さん、AtmaBuster さん
    （fellowship-of-the-roms/pokecrystal 「follow-mons」）
    https://github.com/fellowship-of-the-roms/pokecrystal/tree/follow-mons
  ・連れ歩きの見た目と動き（アイコンで歩く絵・色・2コマの歩き・SELECT で選ぶ・ボールのアニメ）：Pokémon Crystal Crunch（gomojoeb さん）
    https://github.com/joseph-bayer/crystal-for-friends
  ・連れ歩きのアイコンの絵とポケモンの色：Sour Crystal（SoupPotato さん）
    https://github.com/SoupPotato/sourcrystal
  ・アンノーンのアイコン：Polished Crystal（Rangi42 さん）
    https://github.com/Rangi42/polishedcrystal
  ・土台：pret/pokecrystal
    https://github.com/pret/pokecrystal
