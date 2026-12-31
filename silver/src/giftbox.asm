; もらえる ポケモンを、手持ちが いっぱいでも ボックスへ … 銀（日本版）。クリスタル 追加機能パッチ Ver.1.8.0 の 機能を 銀に した もの
;   元の ゲームは、ポケモンを くれる 人の 多くが「手持ちが いっぱい」なら くれなかった
;   （readvar VAR_PARTYCOUNT / ifequal PARTY_LENGTH, .いっぱい ＝ 1c 01 06 06 lo hi）。givepoke は 手持ちが いっぱいなら
;   ボックスへ おくる しくみが もともと あるので、手持ちと ボックスの 両方が いっぱいの ときだけ くれないように する。
;   ・readvar（2バイト）＋ ifequal（4バイト）の 6バイトを farsjump ＋ 2バイト（通らない）に して、こちらで
;     GB_RoomCheck（0 ＝ 手持ちに 入る、1 ＝ ボックスに 入る、2 ＝ どちらも いっぱい）を 見る。
;   ・シャッキー（マニアの 家の ツボツボ）：special GiveShuckle は 手持ちにしか 入れないので、手持ちが いっぱいなら
;     givepoke（もちもの きのみ・ニックネーム「シャッキー」・おや「マニア」）で ボックスへ。おやの ID を マニアの ID に して、
;     返す ときの しらべ（ReturnShuckie）で マニアの ツボツボと 分かるように する。
;   ・元の まま：タマゴ（キキョウの ポケモンセンターの トゲピー。giveegg $22:$6856）と、35ばんどうろの ゲートの ランディの
;     オニスズメ（$22:$6deb。手紙は 手持ちの ポケモンに 書く）。ミニリュウ（りゅうのほこら）・ふしぎなタマゴは 銀に ない。
;   場所は ROM の「1c 01 06 06」の あとに givepoke（$2d）が ある 所（13か所。上の 2つを のぞく 11か所）と、
;   マニアの 家の「special GiveShuckle（$4a）/ iffalse」（$2d:$7614）。
; 日本版の スクリプト命令： farsjump $04, ifequal $06, iffalse $08, callasm $0e, special $0f, givepoke $2d

DEF GB_BANK          EQU $48
DEF GB_wPartyCount   EQU $d9e8
DEF GB_wScriptVar    EQU $d165
DEF GB_OpenSRAM      EQU $309d
DEF GB_CloseSRAM     EQU $30ad
DEF GB_sBoxCount     EQU $ad10      ; SRAM バンク1（いまの ボックス）
DEF GB_sBoxMon1Item  EQU $ad31
DEF GB_sBoxMon1ID    EQU $ad36
DEF GB_BOX_SIZE      EQU 30
DEF GB_wDailyFlags1  EQU $d92e      ; ビット5 ＝ きょう シャッキーを もらった
DEF GB_wCurItem      EQU $cffc

; readvar / ifequal の 所（6バイト）を こちらへ
MACRO gb_site ; 名前, バンク, readvar の 場所, いっぱいの ときの 場所, 番号（スタブの 場所 $7b00＋番号×16）
SECTION "giftbox site \1", ROMX[\3], BANK[\2]
	db $04, GB_BANK
	dw GB_Stub_\1
	db $00, $00
SECTION "giftbox stub \1", ROMX[$7b00 + \5 * 16], BANK[GB_BANK]
GB_Stub_\1:
	db $0e, GB_BANK
	dw GB_RoomCheck                  ; callasm
	db $06, 2
	dw .full\@                       ; ifequal 2
	db $04, \2
	dw \3 + 6                        ; farsjump 元の つづき
.full\@
	db $04, \2
	dw \4                            ; farsjump 元の「いっぱい」
ENDM

	gb_site Eevee,    $13, $4969, $4984, 0   ; コガネの マサキの 家の イーブイ
	gb_site GPrize1,  $13, $5dc1, $5d4a, 1   ; コガネの ゲームコーナーの 景品（ケーシィ）
	gb_site GPrize2,  $13, $5dea, $5d4a, 2   ; （アーボ）
	gb_site GPrize3,  $13, $5e13, $5d4a, 3   ; （ミニリュウ）
	gb_site GPrize4,  $13, $5e88, $5d4a, 4   ; 銀の 景品（ケーシィ）
	gb_site GPrize5,  $13, $5eb1, $5d4a, 5   ; （サンド）
	gb_site GPrize6,  $13, $5eda, $5d4a, 6   ; （ミニリュウ）
	gb_site Tyrogue,  $22, $5864, $587f, 7   ; スリバチやまの カラテおうの バルキー
	gb_site CPrize1,  $27, $755f, $74ec, 8   ; タマムシの ゲームコーナーの 景品（バリヤード）
	gb_site CPrize2,  $27, $7588, $74ec, 9   ; （イーブイ）
	gb_site CPrize3,  $27, $75b1, $74ec, 10  ; （ポリゴン）

SECTION "giftbox code", ROMX[$7c00], BANK[GB_BANK]
; シャッキー：special GiveShuckle / iffalse .partyfull（$2d:$7614〜$7619）
GB_ShuckleStub:
	db $0e, GB_BANK
	dw GB_RoomCheck
	db $06, 0
	dw .party
	db $06, 2
	dw .full
	db $2d, $d5, $0f, $ad, $01         ; givepoke SHUCKLE, 15, BERRY, TRUE
	dw GB_ShuckleNick, GB_ShuckleOT
	db $0e, GB_BANK
	dw GB_ShuckleBox
	db $04, $2d
	dw $761a
.party
	db $0f, $4a, $00                   ; special GiveShuckle
	db $08
	dw .full
	db $04, $2d
	dw $761a
.full
	db $04, $2d
	dw $7637

GB_ShuckleNick:
	db $97, $ac, $8b, $e3, $50, $50    ; シャッキー（GiveShuckle と 同じ）
GB_ShuckleOT:
	db $9d, $95, $80, $50              ; マニア

; wScriptVar ＝ 0：手持ちに 入る、1：ボックスに 入る、2：どちらも いっぱい
GB_RoomCheck:
	ld a, [GB_wPartyCount]
	cp 6
	ld a, 0
	jr c, .set
	ld a, 1
	call GB_OpenSRAM
	ld a, [GB_sBoxCount]
	ld b, a
	call GB_CloseSRAM
	ld a, b
	cp GB_BOX_SIZE
	ld a, 1
	jr c, .set
	inc a
.set
	ld [GB_wScriptVar], a
	ret

; ボックスの 1匹め（いま おくった シャッキー）の おやの ID ＝ マニア（$0206）・もちもの きのみ、きょう もらった しるし
;   （givepoke の ボックスへ おくる ほうは、もちものを SRAM を 開かずに 書くので 入らない。ここで 書く）
GB_ShuckleBox:
	ld a, 1
	call GB_OpenSRAM
	ld a, $ad                          ; BERRY
	ld [GB_sBoxMon1Item], a
	ld hl, GB_sBoxMon1ID
	ld a, $02
	ld [hli], a
	ld [hl], $06
	call GB_CloseSRAM
	ld hl, GB_wDailyFlags1
	set 5, [hl]
	ld a, 1
	ld [GB_wScriptVar], a
	ret

SECTION "giftbox shuckle site", ROMX[$7614], BANK[$2d]
	db $04, GB_BANK
	dw GB_ShuckleStub
	db $00, $00

; givepoke で ボックスへ おくった とき の もちもの（元の ゲームの バグ。Ver.1.8.1）
;   手持ちが いっぱいの givepoke は LoadEnemyMon → SendMonIntoBox で ボックスに 入れる。wBattleMode ＝ 0 の LoadEnemyMon は
;   トレーナーの あつかいで、もちものを wOTPartyMon（前に 戦った 相手の 手持ち）から とって くる。そのあと GivePoke は
;   「wCurItem が 0 なら 書かない」うえ、書く ときも SRAM を 開いて いないので、ボックスの 1匹めの もちものが 前の 相手の
;   もちもの（わざマシン25 など）の ままに なって いた。GivePoke の
;   「ld a,[wCurItem] / and a / jr z / ld a,[wCurItem] / ld [sBoxMon1Item],a」（$03:$6591、12バイト）を FarCall に して、
;   SRAM を 開いて wCurItem（0 も）を 書く。
SECTION "giftbox givepoke item site", ROMX[$6591], BANK[$03]
	ld hl, GB_BoxItem
	ld a, GB_BANK
	rst $08                            ; FarCall
	ds 6, $00                          ; nop
SECTION "giftbox box item", ROMX[$7cc0], BANK[GB_BANK]
GB_BoxItem:
	ld a, 1
	call GB_OpenSRAM
	ld a, [GB_wCurItem]
	ld [GB_sBoxMon1Item], a
	jp GB_CloseSRAM
