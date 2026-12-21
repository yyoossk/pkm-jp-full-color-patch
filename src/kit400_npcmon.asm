; 町や家にいるポケモン（タマムシマンションのニャース、フジ老人の家のコダック、ハナダのヤドラン など）を、
; 連れ歩きと同じ絵（その種類の絵。正面は手持ちのアイコンと同じ絵）で出す。ピカチュウフルカラー Ver.4.00 のキットを青に合わせたもの。
; 元の青では、かいじゅう・とり・ようせい・パウワウ の絵を、いろいろな種類に使い回していた。連れ歩きの絵がある版（金銀グラフィック版）だけ。
;  ・絵: InitMapSprites（05:785B。部屋に入ったとき・文を閉じたあと・戦闘のあとなど）を呼ぶ所（ROM0 の4か所）をこの処理に向け、
;    元の処理のあとに、表にある人の VRAM の場所（wSpriteStateData2 + $0E。止まり $8000 + (場所−1)×12タイル、歩き +$800、
;    4タイルの絵は 11 → タイル $78、12 → $7C）に、その種類の連れ歩きの絵を書く。止まりは文字を出していないときだけ（元と同じ）。
;    白い所は透明のまま（クリスタルの NPC と同じ。連れ歩きのような白い下じきは重ねない）。
;  ・同じ部屋に同じ絵の番号のちがう種類がいるとき（タマムシマンション 1F のニャースとニドラン♀ など）は、片方の絵の番号を、
;    その部屋で使っていない絵の番号にかえる（部屋に入ったとき、はじめの位置で見分ける）。
;  ・色: NPC の色を決める所（20:521A。OAM の1枚ずつに、絵の番号の表 20:531C → 8 なら NPC の番号で 0〜3）で、
;    表にある人は、決めた色（OBJ パレット 0 赤・1 青・2 緑・3 茶）にする。人ごとの色は WRAM バンク7 の $D800〜（人の番号ごと）に置く。

IF HAS_KIT400 && HAS_FOLLOW

DEF wFontLoaded EQU $CFAB
DEF wCurMap EQU $D2DD
DEF FW_GFX_BANK EQU $36          ; 連れ歩きの絵（src/follow.asm）: 1バンクに 42匹、1匹 24タイル（止まり 12・歩き 12）
DEF InitMapSprites EQU $785B     ; 05
DEF NpcPalFromTable EQU $6506    ; 20: 絵の番号の表の値（8 なら NPC の番号で決める）
DEF W7_NpcPal EQU $D800          ; WRAM バンク7：人の番号ごとの色（0 = 元のまま、1〜 = OBJ パレット + 1）
DEF W7_NpcPalMark EQU $D810      ; $5A,$A5 なら W7_NpcPal を使う

; ---------------------------------------------------------------- フック
SECTION "町のポケモン：InitMapSprites 1", ROM0[IMSFar0]
	ld b, BANK(KitIMS)           ; 元: ld b, $05 / ld hl, InitMapSprites
	ld hl, KitIMS
SECTION "町のポケモン：InitMapSprites 2", ROM0[IMSFar1]
	ld b, BANK(KitIMS)
	ld hl, KitIMS
SECTION "町のポケモン：InitMapSprites 3", ROM0[IMSFar2]
	ld b, BANK(KitIMS)
	ld hl, KitIMS
SECTION "町のポケモン：文のあと", ROM0[IMSText]
	ld b, BANK(KitIMS)           ; 元: ld a, $05 / ldh [hLoadedROMBank], a / ld [$2000], a / call InitMapSprites
	ld hl, KitIMS
	call Bankswitch
	ds 2, 0
SECTION "町のポケモン：色の入口", ROMX[$522F], BANK[$20]
	call KitNpcPalHook           ; 元: call NpcPalFromTable

; 20:521A から1枚ずつ呼ばれる。de = 絵の番号の表、b = 旗（そのまま）、hl は使わない、c は使ってよい
; 答え: nz = a の色を使う、z = NPC の番号で決める（元の NpcPalFromTable と同じ）
SECTION "町のポケモン：色", ROMX[$7F00], BANK[$20]
KitNpcPalHook:
	push de
	ldh a, [$FF8F] ; 人の番号 × 16
	swap a
	and $0F
	ld e, a
	ld d, HIGH(W7_NpcPal)
	ldh a, [rSVBK]
	ld c, a
	ld a, 7
	ldh [rSVBK], a
	ld a, [W7_NpcPalMark]
	cp $5A
	jr nz, .none
	ld a, [W7_NpcPalMark + 1]
	cp $A5
	jr nz, .none
	ld a, [de]
	jr .got
.none
	xor a
.got
	ld e, a
	ld a, c
	ldh [rSVBK], a
	ld a, e
	pop de
	and a
	jp z, NpcPalFromTable
	dec a
	cp 8 ; nz
	ret

; ---------------------------------------------------------------- 本体
FreeBankA
KitIMS:
	call KitNpcRemap
	ld b, $05
	ld hl, InitMapSprites
	call Bankswitch
	; fallthrough

; 人（1〜15）を見て、表にある種類なら色を決め、絵を書く
KitNpcLoad:
	ld c, 0
	xor a
	call KitSetPal ; 主人公は元のまま
	inc c
.loop
	ld a, c
	swap a
	ld l, a
	ld h, $C1
	ld a, [hl] ; 絵の番号
	and a
	jr z, .none
	ld b, a
	push bc
	call KitNpcFind
	pop bc
	jr nc, .none
	ld a, [hli]
	ld e, a ; ずかん番号
	ld a, [hl]
	inc a ; 色 + 1（$FF = 元のまま → 0）
	push de
	call KitSetPal
	pop de
	ld a, c
	swap a
	or $0E
	ld l, a
	ld h, $C2
	ld a, [hl] ; VRAM の場所
	push bc
	call KitNpcCopy
	pop bc
	jr .next
.none
	xor a
	call KitSetPal
.next
	inc c
	ld a, c
	cp 16
	jr nz, .loop
	; しるし
	ldh a, [rSVBK]
	ld c, a
	ld a, 7
	ldh [rSVBK], a
	ld a, $5A
	ld [W7_NpcPalMark], a
	ld a, $A5
	ld [W7_NpcPalMark + 1], a
	ld a, c
	ldh [rSVBK], a
	ret

; c = 人の番号、a = 値 → WRAM バンク7 の W7_NpcPal + c（call・push はしない）
KitSetPal:
	ld e, a
	ld l, c
	ld h, HIGH(W7_NpcPal)
	ldh a, [rSVBK]
	ld d, a
	ld a, 7
	ldh [rSVBK], a
	ld [hl], e
	ld a, d
	ldh [rSVBK], a
	ret

; a = VRAM の場所（2〜12）、e = ずかん番号
KitNpcCopy:
	ld d, a
	ld a, e
	dec a
	ld b, FW_GFX_BANK
.bank
	cp 42
	jr c, .inBank
	sub 42
	inc b
	jr .bank
.inBank
	push de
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
	ld de, $4000
	add hl, de ; hl = 絵
	pop de     ; d = VRAM の場所
	ld a, d
	cp 11
	jr nc, .fourTiles
	cp 2
	ret c
	; de = $8000 + (場所 − 1) × $C0
	push hl
	dec a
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
	add hl, hl ; ×$C0
	ld de, $8000
	add hl, de
	ld d, h
	ld e, l    ; de = VRAM
	pop hl     ; hl = 絵
	ld a, [wFontLoaded]
	bit 0, a
	jr nz, .walkLCDOn
	; 止まり（12タイル）
	push bc
	push de
	push hl
	ld a, b
	ld bc, 12 * 16
	call FarCopyData2
	pop hl
	pop de
	pop bc
	; 歩き（+$800）
	ld a, d
	add HIGH($800)
	ld d, a
	push bc
	ld bc, 12 * 16
	add hl, bc
	pop bc
	ld a, b
	ld bc, 12 * 16
	jp FarCopyData2
.walkLCDOn ; 文を閉じたあと（LCD がついている）：歩きだけ
	push bc
	ld bc, 12 * 16
	add hl, bc
	pop bc
	push de
	ld d, h
	ld e, l    ; de = 絵
	pop hl
	ld a, h
	add HIGH($800)
	ld h, a    ; hl = VRAM
	ld c, 12
	jp CopyVideoData
.fourTiles ; 止まっている絵（4タイル。正面の止まり）。11 → タイル $78、12 → $7C（文字を出しても こわれない所）
	ld a, [wFontLoaded]
	bit 0, a
	ret nz
	ld a, d ; VRAM の場所（11・12 だけ。外のマップで絵の組にない絵は、ほかの数になる）
	ld de, $8780
	cp 11
	jr z, .slot11
	cp 12
	ret nz
	ld de, $87C0
.slot11
	ld a, b
	ld bc, 4 * 16
	jp FarCopyData2

; b = 絵の番号 → carry: hl = 表のずかん番号の所（次の1バイトが色）
KitNpcFind:
	ld a, [wCurMap]
	ld c, a
	ld hl, KitNpcMonTable
.loop
	ld a, [hli]
	cp $ff
	jr z, .none
	cp $fe
	jr z, .anyMap
	cp c
	jr nz, .skip3
.anyMap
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

; 部屋に入ったとき: 同じ絵の番号のちがう種類を分ける（はじめの位置で見分ける）
KitNpcRemap:
	ld hl, KitNpcRemapTable
.next
	ld a, [hli]
	cp $ff
	ret z
	ld b, a
	ld a, [wCurMap]
	cp b
	jr nz, .skip
	ld a, [hli]
	ld d, a ; Y + 4
	ld a, [hli]
	ld e, a ; X + 4
	ld a, [hli]
	ld c, a ; 元の絵
	ld a, [hli]
	ld b, a ; かえる絵
	push hl
	ld hl, $C110
.sprite
	ld a, [hl]
	cp c
	jr nz, .nextSprite
	push hl
	inc h ; wSpriteStateData2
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

DEF SPRITE_MONSTER EQU $05
DEF SPRITE_BIRD EQU $09
DEF SPRITE_SWIMMER EQU $22
DEF SPRITE_FAIRY EQU $38
DEF SPRITE_SEEL EQU $3C
DEF SPRITE_SNORLAX EQU $43

MACRO npc_remap ; マップ, X, Y, 元の絵, かえる絵
	db \1, \3 + 4, \2 + 4, \4, \5
ENDM
KitNpcRemapTable:
	npc_remap $80,  4,  4, SPRITE_MONSTER, SPRITE_SEEL    ; タマムシマンション 1F：ニドラン♀（ニャースと分ける）
	npc_remap $95,  1,  3, SPRITE_MONSTER, SPRITE_SEEL    ; フジ老人の家：ニドリーノ（コダックと分ける）
	npc_remap $B0,  4,  6, SPRITE_BIRD,    SPRITE_SEEL    ; ものまねむすめの家 2F：ドードー（とりの人形と分ける）
	npc_remap $07, 30, 12, SPRITE_MONSTER, SPRITE_SWIMMER ; セキチクシティ：ヤドン（ガルーラと分ける。セキチクの絵の組の あき）
	db $ff

MACRO npc_mon ; マップ（$FE = どこでも）, 絵の番号, ずかん番号, 色（$FF = 元のまま）
	db \1, \2, \3, \4
ENDM
DEF PAL_RED   EQU 0
DEF PAL_BLUE  EQU 1
DEF PAL_GREEN EQU 2
DEF PAL_BROWN EQU 3
KitNpcMonTable:
	npc_mon $06, SPRITE_MONSTER, 62,  PAL_BLUE  ; タマムシシティ：ニョロボン
	npc_mon $80, SPRITE_MONSTER, 52,  PAL_BROWN ; タマムシマンション 1F：ニャース
	npc_mon $80, SPRITE_FAIRY,   35,  PAL_RED   ;   ピッピ
	npc_mon $80, SPRITE_SEEL,    29,  PAL_BLUE  ;   ニドラン♀
	npc_mon $E3, SPRITE_MONSTER, 150, PAL_BLUE  ; ハナダのどうくつ B1F：ミュウツー
	npc_mon $03, SPRITE_MONSTER, 80,  PAL_RED   ; ハナダシティ：ヤドラン
	npc_mon $AF, SPRITE_FAIRY,   113, PAL_RED   ; ものまねむすめの家 1F：ラッキー
	npc_mon $B0, SPRITE_SEEL,    84,  PAL_BROWN ; ものまねむすめの家 2F：ドードー
	npc_mon $07, SPRITE_FAIRY,   113, PAL_RED   ; セキチクシティ：ラッキー
	npc_mon $07, SPRITE_MONSTER, 115, PAL_BROWN ;   ガルーラ
	npc_mon $07, SPRITE_SWIMMER, 79,  PAL_RED   ;   ヤドン
	npc_mon $07, SPRITE_SEEL,    131, PAL_BLUE  ;   ラプラス
	npc_mon $97, SPRITE_MONSTER, 104, PAL_BROWN ; シオンの家：カラカラ
	npc_mon $95, SPRITE_MONSTER, 54,  PAL_BROWN ; フジ老人の家：コダック
	npc_mon $95, SPRITE_SEEL,    33,  PAL_BLUE  ;   ニドリーノ
	npc_mon $37, SPRITE_MONSTER, 32,  PAL_BLUE  ; ニビの家：ニドラン♂
	npc_mon $3A, SPRITE_FAIRY,   39,  PAL_RED   ; ニビのポケモンセンター：プリン
	npc_mon $5A, SPRITE_FAIRY,   25,  PAL_BROWN ; ポケモンだいすきクラブ：ピカチュウ
	npc_mon $5A, SPRITE_SEEL,    86,  PAL_BLUE  ;   パウワウ
	npc_mon $53, SPRITE_BIRD,    145, PAL_BROWN ; むじんはつでんしょ：サンダー
	npc_mon $BC, SPRITE_BIRD,    22,  PAL_BROWN ; 16ばんどうろの家：オニドリル
	npc_mon $68, SPRITE_MONSTER, 67,  PAL_BLUE  ; サントアンヌ号 B1F：ゴーリキー
	npc_mon $66, SPRITE_FAIRY,   40,  PAL_RED   ; サントアンヌ号 1F：プクリン
	npc_mon $0A, SPRITE_BIRD,    18,  PAL_BROWN ; ヤマブキシティ：ピジョット
	npc_mon $B3, SPRITE_BIRD,    16,  PAL_BROWN ; ヤマブキの家：ポッポ
	npc_mon $A2, SPRITE_BIRD,    144, PAL_BLUE  ; ふたごじま B4F：フリーザー
	npc_mon $05, SPRITE_MONSTER, 66,  PAL_BLUE  ; クチバシティ：ワンリキー
	npc_mon $5D, SPRITE_BIRD,    16,  PAL_BROWN ; クチバの家：ポッポ
	npc_mon $C2, SPRITE_BIRD,    146, PAL_RED   ; チャンピオンロード 2F：ファイヤー
	npc_mon $2C, SPRITE_BIRD,    21,  PAL_BROWN ; トキワの家：オニスズメ
	npc_mon $FE, SPRITE_SNORLAX, 143, $FF       ; 12・16ばんどうろ：カビゴン（4タイル）
	db $ff

ENDC
