; もらえる ポケモンを、手持ちが いっぱいでも ボックスへ … クリスタル（日本版）
;   元の ゲームは、ポケモンを くれる 人の 多くが「手持ちが いっぱい」なら くれなかった
;   （readvar VAR_PARTYCOUNT / ifequal PARTY_LENGTH, .NoRoom）。givepoke は 手持ちが いっぱいなら ボックスへ
;   おくる しくみが もともと あるので、手持ちと ボックスの 両方が いっぱいの ときだけ くれないように する。
;   ・readvar（2バイト）＋ ifequal（4バイト）の 6バイトを farsjump ＋ 2バイト（通らない）に して、
;     こちらで GB_RoomCheck（0 ＝ 手持ちに 入る、1 ＝ ボックスに 入る、2 ＝ どちらも いっぱい）を 見る。
;   ・ミニリュウ（りゅうのほこら）：あとの special GiveDratini は 手持ちの ミニリュウの わざを かえるので、
;     ボックスに おくった ときは ボックスの 1匹め（いま おくった ミニリュウ）の わざと PP を かえる。
;   ・シャッキー（マニアの 家のツボツボ）：special GiveShuckle は 手持ちにしか 入れないので、手持ちが いっぱいなら
;     givepoke（もちもの きのみ・ニックネーム「シャッキー」・おや「マニア」）で ボックスへ。おやの ID を マニアの ID に して、
;     返す ときの しらべ（ReturnShuckie）で マニアの ツボツボと 分かるように する。
;   ・givepoke で ボックスに おくった ときの もちもの：元の ゲームは「もちもの なし（0）」なら 書かず、SRAM も 開かずに
;     書いて いたので、ボックスの 1匹めの もちものが 前の 戦闘の 相手の もちもの（LoadEnemyMon が 入れた もの）の ままに
;     なって いた（カントーの 御三家・オムナイトが わざマシン25 を もって いた）。SRAM を 開いて いつも 書く（$03:$652b）。
;   ・タマゴ（トゲピー・ふしぎなタマゴ）と、手紙を もたせる ランディの オニスズメ（手紙は 手持ちの ポケモンに 書く）は 元のまま。
; 日本版の スクリプト命令： farsjump $04, ifequal $06, iffalse $08, iftrue $09, callasm $0e, special $0f,
;   givepoke $2d, checkevent $31

DEF GB_BANK          EQU $76
DEF GB_wPartyCount   EQU $dc9d
DEF GB_wScriptVar    EQU $c2dd
DEF GB_OpenSRAM      EQU $2f9d
DEF GB_CloseSRAM     EQU $2fad
DEF GB_sBoxCount     EQU $ad10      ; SRAM バンク1（いまの ボックス）
DEF GB_sBoxMon1Item  EQU $ad31
DEF GB_sBoxMon1Moves EQU $ad32
DEF GB_sBoxMon1ID    EQU $ad36
DEF GB_sBoxMon1PP    EQU $ad47
DEF GB_BOX_SIZE      EQU 30
DEF GB_wDailyFlags1  EQU $dbe4      ; ビット5 ＝ きょう シャッキーを もらった
DEF GB_wCurItem      EQU $d0c6

; readvar / ifequal の 所（6バイト）を こちらへ
MACRO gb_site ; 名前, バンク, readvar の 場所, いっぱいの ときの 場所, 番号（スタブの 場所 $7970＋番号×16）
SECTION "giftbox site \1", ROMX[\3], BANK[\2]
	db $04, GB_BANK
	dw GB_Stub_\1
	db $00, $00
SECTION "giftbox stub \1", ROMX[$7970 + \5 * 16], BANK[GB_BANK]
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

	gb_site Eevee,     $15, $4b9c, $4bb7, 0   ; マサキの 家の イーブイ
	gb_site GPrize1,   $15, $62bd, $624a, 1   ; コガネの ゲームコーナーの 景品（ケーシィ）
	gb_site GPrize2,   $15, $62e6, $624a, 2   ; （カラカラ）
	gb_site GPrize3,   $15, $630f, $624a, 3   ; （ソーナンス）
	gb_site CPrize1,   $1a, $74f2, $747f, 4   ; タマムシの 景品（ピカチュウ）
	gb_site CPrize2,   $1a, $751b, $747f, 5   ; （ポリゴン）
	gb_site CPrize3,   $1a, $7544, $747f, 6   ; （ヨーギラス）
	gb_site Tyrogue,   $1b, $5d8a, $5da5, 7   ; スリバチやまの キヨの バルキー
	gb_site Dratini,   $1c, $54e4, $5508, 8   ; りゅうのほこらの ミニリュウ

; ミニリュウ：givepoke / checkevent / special GiveDratini（$1c:$54f1〜$54fb）
SECTION "giftbox dratini site", ROMX[$54f1], BANK[$1c]
	db $04, GB_BANK
	dw GB_DratiniStub

SECTION "giftbox code", ROMX[$7880], BANK[GB_BANK]
GB_DratiniStub:
	db $2d, $93, $0f, $00, $00         ; givepoke DRATINI, 15
	db $09
	dw .box                            ; iftrue（1 ＝ ボックスに おくった）
	db $31, $c1, $00                   ; checkevent EVENT_ANSWERED_DRAGON_MASTER_QUIZ_WRONG
	db $0f, $94, $00                   ; special GiveDratini
	db $04, $1c
	dw $54fc
.box
	db $31, $c1, $00
	db $0e, GB_BANK
	dw GB_DratiniBox
	db $04, $1c
	dw $54fc

; シャッキー：special GiveShuckle / iffalse .partyfull（$19:$6577〜$657c）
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
	db $04, $19
	dw $657d
.party
	db $0f, $4b, $00                   ; special GiveShuckle
	db $08
	dw .full
	db $04, $19
	dw $657d
.full
	db $04, $19
	dw $659a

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

; ボックスの 1匹め（いま おくった ミニリュウ）の わざ・PP（wScriptVar 0 ＝ しんそく つき、1 ＝ ふつう）
GB_DratiniBox:
	ld a, [GB_wScriptVar]
	cp 2
	ret nc
	ld hl, .moves0
	and a
	jr z, .go
	ld hl, .moves1
.go
	push hl
	ld a, 1
	call GB_OpenSRAM
	pop hl
	ld de, GB_sBoxMon1Moves
	ld bc, GB_sBoxMon1PP
	ld a, 4
.loop
	push af
	ld a, [hli]
	ld [de], a
	inc de
	ld a, [hli]
	ld [bc], a
	inc bc
	pop af
	dec a
	jr nz, .loop
	jp GB_CloseSRAM
.moves0                                ; まきつく・でんじは・たつまき・しんそく
	db $23, 20, $56, 20, $ef, 20, $f5, 5
.moves1                                ; まきつく・にらみつける・でんじは・たつまき
	db $23, 20, $2b, 30, $56, 20, $ef, 20

; ボックスの 1匹め（シャッキー）の おやの ID ＝ マニア（$0206）、きょう もらった しるし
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

SECTION "giftbox shuckle site", ROMX[$6577], BANK[$19]
	db $04, GB_BANK
	dw GB_ShuckleStub
	db $00, $00

; givepoke で ボックスへ おくった とき：ボックスの 1匹めの もちもの ＝ wCurItem（なし も 書く）
SECTION "giftbox givepoke item site", ROMX[$652b], BANK[$03]
	ld hl, GB_BoxItem
	ld a, GB_BANK
	rst $08                            ; FarCall
	nop
	nop
	nop
	nop
	nop
	nop
