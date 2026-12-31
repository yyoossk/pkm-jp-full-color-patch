; もらえる ポケモンを、手持ちが いっぱいでも ボックスへ … 金（日本版）
;   （クリスタル 追加機能パッチ Ver.1.8.0 と 同じ。ソースは crystal の giftbox_crystal.asm を 手本に した）
;   元の ゲームは、ポケモンを くれる 人の 多くが「手持ちが いっぱい」なら くれなかった
;   （readvar VAR_PARTYCOUNT / ifequal PARTY_LENGTH, .NoRoom ＝ 1c 01 06 06 lo hi）。givepoke は 手持ちが いっぱいなら
;   ボックスへ おくる しくみが もともと あるので、手持ちと ボックスの 両方が いっぱいの ときだけ くれないように する。
;   ・readvar（2バイト）＋ ifequal（4バイト）の 6バイトを farsjump ＋ 2バイト（通らない）に して、
;     こちらで GB_RoomCheck（0 ＝ 手持ちに 入る、1 ＝ ボックスに 入る、2 ＝ どちらも いっぱい）を 見る。
;   ・金で この 形の 所（あとに givepoke が ある もの）：マサキの 家の イーブイ、コガネの ゲームコーナーの 景品
;     （金の ケーシィ・アーボ・ミニリュウ、銀の ケーシィ・サンド・ミニリュウ の 6つ。銀の ほうは 金では 通らないが 同じに する）、
;     スリバチやまの バルキー、タマムシの ゲームコーナーの 景品（バリヤード・イーブイ・ポリゴン）。
;   ・シャッキー（マニアの 家の ツボツボ）：special GiveShuckle は 手持ちにしか 入れないので、手持ちが いっぱいなら
;     givepoke（もちもの きのみ・ニックネーム「シャッキー」・おや「マニア」）で ボックスへ。おやの ID を マニアの ID に して、
;     返す ときの しらべ（ReturnShuckie）で マニアの ツボツボと 分かるように する。
;   ・そのまま（元の ゲームと 同じ）：キキョウの ポケモンセンターの トゲピーの タマゴ（タマゴは ボックスに おくる しくみが ない）、
;     35ばんどうろの ゲートの ランディの オニスズメ（手紙を もたせて 手持ちに 入れる）、育て屋の ひきとり、ゲームの 中の こうかん。
;   ・givepoke で ボックスに おくった ときの もちもの（元の ゲームの バグ）：元の ゲームは「もちもの なし（0）」なら 書かず、
;     書く ときも SRAM を 開いて いないので、ボックスの 1匹めの もちものが 前の 戦闘の 相手の もちもの（LoadEnemyMon が
;     wOTPartyMon から 入れた もの）の ままに なって いた（わざマシン など）。SRAM を 開いて いつも 書く（$03:$6591）。
;   ・このパッチで 足した くれる人（カントーの 御三家・251匹そろう版の 化石・ウツギ博士）は、もともと ボックスへ おくれる。
; 日本版の スクリプト命令： farsjump $04, ifequal $06, iffalse $08, callasm $0e, special $0f, givepoke $2d

DEF GB_BANK          EQU $4b
DEF GB_wPartyCount   EQU $d9e8
DEF GB_wScriptVar    EQU $d165
DEF GB_OpenSRAM      EQU $309d
DEF GB_CloseSRAM     EQU $30ad
DEF GB_sBoxCount     EQU $ad10      ; SRAM バンク1（いまの ボックス）
DEF GB_sBoxMon1Item  EQU $ad31
DEF GB_sBoxMon1ID    EQU $ad36
DEF GB_BOX_SIZE      EQU 30
DEF GB_wDailyFlags1  EQU $d92e      ; ビット5 ＝ きょう シャッキーを もらった
DEF GB_SHUCKLE       EQU $d5
DEF GB_BERRY         EQU $ad
DEF GB_SP_SHUCKLE    EQU $4a        ; special GiveShuckle
DEF GB_wCurItem      EQU $cffc

; readvar / ifequal の 所（6バイト）を こちらへ
MACRO gb_site ; 名前, バンク, readvar の 場所, いっぱいの ときの 場所, 番号（スタブの 場所 $4800＋番号×16）
SECTION "giftbox site \1", ROMX[\3], BANK[\2]
	db $04, GB_BANK
	dw GB_Stub_\1
	db $00, $00
SECTION "giftbox stub \1", ROMX[$4800 + \5 * 16], BANK[GB_BANK]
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

	gb_site Eevee,     $13, $4969, $4984, 0   ; マサキの 家の イーブイ
	gb_site GPrize1,   $13, $5dc1, $5d4a, 1   ; コガネの ゲームコーナーの 景品（金：ケーシィ）
	gb_site GPrize2,   $13, $5dea, $5d4a, 2   ; （金：アーボ）
	gb_site GPrize3,   $13, $5e13, $5d4a, 3   ; （金：ミニリュウ）
	gb_site GPrize4,   $13, $5e88, $5d4a, 4   ; （銀：ケーシィ）
	gb_site GPrize5,   $13, $5eb1, $5d4a, 5   ; （銀：サンド）
	gb_site GPrize6,   $13, $5eda, $5d4a, 6   ; （銀：ミニリュウ）
	gb_site Tyrogue,   $22, $5864, $587f, 7   ; スリバチやまの カラテおうの バルキー
	gb_site CPrize1,   $27, $755f, $74ec, 8   ; タマムシの 景品（バリヤード）
	gb_site CPrize2,   $27, $7588, $74ec, 9   ; （イーブイ）
	gb_site CPrize3,   $27, $75b1, $74ec, 10  ; （ポリゴン）

; シャッキー：special GiveShuckle / iffalse .partyfull（$2d:$7614〜$7619）
SECTION "giftbox shuckle site", ROMX[$7614], BANK[$2d]
	db $04, GB_BANK
	dw GB_ShuckleStub
	db $00, $00

SECTION "giftbox code", ROMX[$4900], BANK[GB_BANK]
GB_ShuckleStub:
	db $0e, GB_BANK
	dw GB_RoomCheck
	db $06, 0
	dw .party
	db $06, 2
	dw .full
	db $2d, GB_SHUCKLE, 15, GB_BERRY, 1  ; givepoke SHUCKLE, 15, BERRY, TRUE
	dw GB_ShuckleNick, GB_ShuckleOT
	db $0e, GB_BANK
	dw GB_ShuckleBox
	db $04, $2d
	dw $761a
.party
	db $0f, GB_SP_SHUCKLE, $00         ; special GiveShuckle（元と 同じ）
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

; ボックスの 1匹め（シャッキー）の おやの ID ＝ マニア（00518 ＝ $0206）、きょう もらった しるし
;   （もちもの きのみ は givepoke が 書く。GB_BoxItem）
GB_ShuckleBox:
	ld a, 1
	call GB_OpenSRAM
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

; givepoke で ボックスへ おくった とき：ボックスの 1匹めの もちもの ＝ wCurItem（なし も 書く）
GB_BoxItem:
	ld a, 1
	call GB_OpenSRAM
	ld a, [GB_wCurItem]
	ld [GB_sBoxMon1Item], a
	jp GB_CloseSRAM

; GivePoke の「ld a, [wCurItem] / and a / jr z / ld a, [wCurItem] / ld [sBoxMon1Item], a」（12バイト）
SECTION "giftbox givepoke item site", ROMX[$6591], BANK[$03]
	ld hl, GB_BoxItem
	ld a, GB_BANK
	rst $08                            ; FarCall
	ds 6, $00                          ; nop
