; 町や 家に いる ポケモン（タマムシマンションの ニャース・ピッピ、フジろうじんの 家の コダック、ポケモンだいすきクラブの パウワウ など）を、
; 連れ歩きと 同じ クリスタルの 絵（その 種類の 絵）で 出す（ピカチュウフルカラー Ver.4.00 の キットを 緑の しくみで 作った もの）。
; 元の 緑では「ポケモン」「とり」「ピッピ」「パウワウ」の 4つの 絵を いろいろな 種類に 使い回して いた。
; 連れ歩きの 絵が ある 版（金銀グラフィックの 完全版・60fps版・151匹そろう版・151匹そろう版の 60fps版）だけ。
;
;  ・絵：人の 絵を 読む 処理（InitMapSprites 05:7840。部屋に 入った とき・文を 閉じた あと・連れ歩きの 読みなおし も ここを 通る）の
;    あとに、表に ある ポケモンの 人の VRAM の 場所（$C2XE。止まり $8000＋(場所−1)×$C0、歩き ＋$800）へ、その 種類の 絵を 書く。
;    止まりの 絵は 文字を 出して いない とき（wFontLoaded の bit 0 が 0）だけ（元と 同じ）。LCD が ついて いる ときは VBlank を 待って 書く。
;    白い 所は 透明の まま（連れ歩きのような 白い 下じきは 重ねない）。4タイルの 止まった 絵（カビゴン など）は かえない。
;  ・同じ 部屋で 同じ 絵の 番号の ちがう 種類が いる とき（タマムシマンション 1F の ニャースと ニドラン♀ など）は、片方の 絵の 番号を
;    その 部屋で 使って いない 番号に かえる（はじめの 位置で 見分ける）。外の マップは 絵の 組の 中の あき（セキチクでは およぐひと）を 使う。
;  ・色：NPC の 色を 決める 所（20:521A）で、表の ポケモンなら 種類ごとに 決めた 色（OBJ パレット 0 赤・1 青・2 緑・3 茶）に する。

DEF wCurMap_N      EQU $d2dd
DEF wFontLoaded_N  EQU $cfab
DEF FarCopyData_N  EQU $028c ; a = バンク、hl = 元、de = 先、bc = バイト数（LCD が 切れて いる とき）
DEF CopyVideoData_N EQU $02dd ; b = バンク、c = タイル数、de = 元、hl = 先（VBlank を 待つ）
DEF FW_GFX_FIRST_BANK EQU $2e ; 連れ歩きの 絵（follow.asm）：$4100 から 1匹 24タイル、1バンクに 40匹
DEF NPC_PAL_SET    EQU $5243 ; 20:5243 pop de / or b / ld [de], a（a = 色）
DEF NPC_PAL_ORIG   EQU $6600 ; 20:6600 元の 色の 決めかた（a = 絵の 番号の 表の 値）

; ---------------------------------------------------------------- フック
; InitMapSprites（05:7840。元: call InitOutsideMapSprites / ret c / …）
SECTION "町の ポケモン 人の 絵を 読む 入口", ROMX[$7840], BANK[$05]
	jp KitInitMapSprites05
SECTION "町の ポケモン 人の 絵を 読む", ROMX[$7fd6], BANK[$05]
KitInitMapSprites05:
	ld hl, KitNpcRemap
	ld b, BANK(KitNpcRemap)
	call $3500
	call $7960 ; InitOutsideMapSprites（外の マップなら carry）
	jr c, .post
	call $7844 ; InitMapSprites の 家の 中の 所
.post
	ld hl, KitNpcLoad
	ld b, BANK(KitNpcLoad)
	jp $3500
; NPC の 色（20:5230。元: call $6600）
SECTION "町の ポケモン 色 呼ぶ所", ROMX[$5230], BANK[$20]
	call KitNpcPal

; ---------------------------------------------------------------- 本体
SECTION "町の ポケモン 本体", ROMX[$6800], BANK[$20]
; 色：a = 絵の 番号の 表の 値、[$ff8f] = 人の 番号 × 16。b・hl は そのまま、de は 使って よい（あとで pop de）
KitNpcPal:
	ld e, a
	push bc
	push hl
	ldh a, [$ff8f]
	ld l, a
	ld h, $c1
	ld a, [hl] ; 絵の 番号
	call KitNpcFind
	jr nc, .orig
	inc hl
	ld a, [hl] ; 色
	pop hl
	pop bc
	pop de ; もどり先（20:5233）を すてる
	jp NPC_PAL_SET
.orig
	ld a, e
	pop hl
	pop bc
	jp NPC_PAL_ORIG

; a = 絵の 番号 → carry: hl = 表の ずかん番号の 所（次の 1バイトが 色）。bc を こわす
KitNpcFind:
	ld b, a
	ld a, [wCurMap_N]
	ld c, a
	ld hl, KitNpcMonTable
.loop
	ld a, [hli]
	cp $ff
	jr z, .none
	cp c
	jr nz, .skip3
	ld a, [hli]
	cp b
	jr nz, .skip2
	scf
	ret
.skip3
	inc hl
.skip2
	inc hl
	inc hl
	jr .loop
.none
	and a
	ret

; 人の 絵を 読んだ あと：表に ある ポケモンの 人の VRAM の 場所に、その 種類の 絵を 書く
KitNpcLoad:
	ld c, 1
.loop
	push bc
	ld a, c
	swap a
	ld l, a
	ld h, $c1
	ld a, [hl] ; 絵の 番号
	and a
	jr z, .next
	push hl
	call KitNpcFind
	ld d, h
	ld e, l
	pop hl
	jr nc, .next
	inc h
	ld a, l
	or $0e
	ld l, a
	ld a, [hl] ; VRAM の 場所（$C2XE）
	cp 2
	jr c, .next
	cp $0b
	jr nc, .next ; 4タイルの 止まった 絵は かえない
	ld b, a
	ld a, [de] ; ずかん番号
	call KitNpcCopy
.next
	pop bc
	inc c
	ld a, c
	cp $10
	jr nz, .loop
	ret

; a = ずかん番号、b = VRAM の 場所（2〜10）
KitNpcCopy:
	dec a
	ld c, FW_GFX_FIRST_BANK
.bank
	cp 40
	jr c, .inBank
	sub 40
	inc c
	jr .bank
.inBank
	push bc ; b = 場所、c = バンク
	ld l, a
	ld h, 0
	ld d, h
	ld e, l
	add hl, hl
	add hl, de ; ×3
	add hl, hl
	add hl, hl
	add hl, hl
	add hl, hl
	add hl, hl
	add hl, hl
	add hl, hl ; ×384
	ld de, $4100
	add hl, de
	ld d, h
	ld e, l ; de = 絵（止まり 12タイル・歩き 12タイル）
	pop bc
	push de
	ld a, b
	dec a
	ld l, a
	ld h, 0
	push de
	ld d, h
	ld e, l
	add hl, hl
	add hl, de ; ×3
	add hl, hl
	add hl, hl
	add hl, hl
	add hl, hl
	add hl, hl
	add hl, hl ; ×$C0
	ld de, $8000
	add hl, de ; hl = 止まりの VRAM
	pop de
	ld b, c ; b = バンク
	ld a, [wFontLoaded_N]
	bit 0, a
	jr nz, .walk
	push bc
	push hl
	call KitNpcCopy12
	pop hl
	pop bc
.walk
	pop de
	ld a, e
	add 12 * 16
	ld e, a
	jr nc, .nc
	inc d
.nc
	ld a, h
	add HIGH($800)
	ld h, a
; b = バンク、de = 元、hl = 先 に 12タイル
KitNpcCopy12:
	ldh a, [$ff40]
	bit 7, a
	jr nz, .lcdOn
	ld a, b
	push hl
	ld h, d
	ld l, e
	pop de
	ld bc, 12 * 16
	jp FarCopyData_N
.lcdOn
	ld c, 12
	jp CopyVideoData_N

; 部屋に 入った とき（人の 絵を 読む 前）：同じ 絵の 番号の ちがう 種類を 分ける（はじめの 位置で 見分ける）
KitNpcRemap:
	ld hl, KitNpcRemapTable
.next
	ld a, [hli]
	cp $ff
	ret z
	ld b, a
	ld a, [wCurMap_N]
	cp b
	jr nz, .skip
	ld a, [hli]
	ld d, a ; Y + 4
	ld a, [hli]
	ld e, a ; X + 4
	ld a, [hli]
	ld c, a ; 元の 絵
	ld a, [hli]
	ld b, a ; かえる 絵
	push hl
	ld hl, $c110
.sprite
	ld a, [hl]
	cp c
	jr nz, .nextSprite
	push hl
	inc h ; $C2XX
	ld a, l
	add 4
	ld l, a
	ld a, [hli]
	cp d
	jr nz, .notThis
	ld a, [hl]
	cp e
	jr nz, .notThis
	pop hl
	ld [hl], b
	push hl
.notThis
	pop hl
.nextSprite
	ld a, l
	add $10
	ld l, a
	jr nz, .sprite
	pop hl
	jr .next
.skip
	inc hl
	inc hl
	inc hl
	inc hl
	jr .next

; マップ・絵の 番号（pret/pokered と 同じ）
DEF MAP_VERMILION_CITY EQU $05
DEF MAP_CELADON_CITY   EQU $06
DEF MAP_FUCHSIA_CITY   EQU $07
DEF MAP_SAFFRON_CITY   EQU $0a
DEF MAP_VIRIDIAN_NICKNAME_HOUSE EQU $2c
DEF MAP_PEWTER_NIDORAN_HOUSE EQU $37
DEF MAP_POWER_PLANT    EQU $53
DEF MAP_POKEMON_FAN_CLUB EQU $5a
DEF MAP_VERMILION_PIDGEY_HOUSE EQU $5d
DEF MAP_SS_ANNE_1F_ROOMS EQU $66
DEF MAP_SS_ANNE_B1F_ROOMS EQU $68
DEF MAP_CELADON_MANSION_1F EQU $80
DEF MAP_MR_FUJIS_HOUSE EQU $95
DEF MAP_LAVENDER_CUBONE_HOUSE EQU $97
DEF MAP_SEAFOAM_ISLANDS_B4F EQU $a2
DEF MAP_COPYCATS_HOUSE_2F EQU $b0
DEF MAP_SAFFRON_PIDGEY_HOUSE EQU $b3
DEF MAP_ROUTE_16_FLY_HOUSE EQU $bc
DEF MAP_VICTORY_ROAD_2F EQU $c2
DEF MAP_CERULEAN_CAVE_B1F EQU $e3
DEF SPR_MONSTER EQU $05
DEF SPR_BIRD    EQU $09
DEF SPR_SWIMMER EQU $22
DEF SPR_FAIRY   EQU $38
DEF SPR_SEEL    EQU $3c

MACRO npc_remap ; マップ, X, Y, 元の 絵, かえる 絵
	db \1, \3 + 4, \2 + 4, \4, \5
ENDM
KitNpcRemapTable:
	npc_remap MAP_CELADON_MANSION_1F, 4,  4, SPR_MONSTER, SPR_SEEL    ; ニドラン♀（ニャースと 分ける）
	npc_remap MAP_MR_FUJIS_HOUSE,     1,  3, SPR_MONSTER, SPR_SEEL    ; ニドリーノ（コダックと 分ける）
	npc_remap MAP_COPYCATS_HOUSE_2F,  4,  6, SPR_BIRD,    SPR_SEEL    ; ドードー（とりの 人形と 分ける）
	npc_remap MAP_FUCHSIA_CITY,      30, 12, SPR_MONSTER, SPR_SWIMMER ; ヤドン（ガルーラと 分ける。セキチクの 絵の 組の あき）
	db $ff

MACRO npc_mon ; マップ, 絵の 番号, ずかん番号, 色（OBJ パレット）
	db \1, \2, \3, \4
ENDM
DEF PAL_RED   EQU 0
DEF PAL_BLUE  EQU 1
DEF PAL_GREEN EQU 2
DEF PAL_BROWN EQU 3
KitNpcMonTable:
	npc_mon MAP_CELADON_CITY,            SPR_MONSTER, 62,  PAL_BLUE  ; ニョロボン
	npc_mon MAP_CELADON_MANSION_1F,      SPR_MONSTER, 52,  PAL_BROWN ; ニャース
	npc_mon MAP_CELADON_MANSION_1F,      SPR_FAIRY,   35,  PAL_RED   ; ピッピ
	npc_mon MAP_CELADON_MANSION_1F,      SPR_SEEL,    29,  PAL_BLUE  ; ニドラン♀
	npc_mon MAP_CERULEAN_CAVE_B1F,       SPR_MONSTER, 150, PAL_BLUE  ; ミュウツー
	npc_mon MAP_COPYCATS_HOUSE_2F,       SPR_SEEL,    84,  PAL_BROWN ; ドードー
	npc_mon MAP_FUCHSIA_CITY,            SPR_MONSTER, 115, PAL_BROWN ; ガルーラ
	npc_mon MAP_FUCHSIA_CITY,            SPR_SWIMMER, 79,  PAL_RED   ; ヤドン
	npc_mon MAP_FUCHSIA_CITY,            SPR_SEEL,    131, PAL_BLUE  ; ラプラス
	npc_mon MAP_FUCHSIA_CITY,            SPR_FAIRY,   113, PAL_RED   ; ラッキー
	npc_mon MAP_LAVENDER_CUBONE_HOUSE,   SPR_MONSTER, 104, PAL_BROWN ; カラカラ
	npc_mon MAP_MR_FUJIS_HOUSE,          SPR_MONSTER, 54,  PAL_BROWN ; コダック
	npc_mon MAP_MR_FUJIS_HOUSE,          SPR_SEEL,    33,  PAL_BLUE  ; ニドリーノ
	npc_mon MAP_PEWTER_NIDORAN_HOUSE,    SPR_MONSTER, 32,  PAL_BLUE  ; ニドラン♂
	npc_mon MAP_POKEMON_FAN_CLUB,        SPR_SEEL,    86,  PAL_BLUE  ; パウワウ
	npc_mon MAP_POKEMON_FAN_CLUB,        SPR_FAIRY,   35,  PAL_RED   ; ピッピ
	npc_mon MAP_POWER_PLANT,             SPR_BIRD,    145, PAL_BROWN ; サンダー
	npc_mon MAP_ROUTE_16_FLY_HOUSE,      SPR_BIRD,    22,  PAL_BROWN ; オニドリル
	npc_mon MAP_SS_ANNE_B1F_ROOMS,       SPR_MONSTER, 67,  PAL_BLUE  ; ゴーリキー
	npc_mon MAP_SS_ANNE_1F_ROOMS,        SPR_FAIRY,   40,  PAL_RED   ; プクリン
	npc_mon MAP_SAFFRON_CITY,            SPR_BIRD,    18,  PAL_BROWN ; ピジョット
	npc_mon MAP_SAFFRON_PIDGEY_HOUSE,    SPR_BIRD,    16,  PAL_BROWN ; ポッポ
	npc_mon MAP_SEAFOAM_ISLANDS_B4F,     SPR_BIRD,    144, PAL_BLUE  ; フリーザー
	npc_mon MAP_VERMILION_CITY,          SPR_MONSTER, 66,  PAL_BLUE  ; ワンリキー
	npc_mon MAP_VERMILION_PIDGEY_HOUSE,  SPR_BIRD,    16,  PAL_BROWN ; ポッポ
	npc_mon MAP_VICTORY_ROAD_2F,         SPR_BIRD,    146, PAL_RED   ; ファイヤー
	npc_mon MAP_VIRIDIAN_NICKNAME_HOUSE, SPR_BIRD,    21,  PAL_BROWN ; オニスズメ
	db $ff
