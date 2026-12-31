; 金銀用キット Ver.1.8.1 の 直しの 3（金 カントー＆ジョウト）：そらをとぶ の アニメの アイコン（FlyFromAnim・FlyToAnim、バンク $23）
; 絵は 手持ちと 同じ 1匹ごとの アイコン（minis）なのに、色が 元の 決まった 色（オレンジ）の まま で、穴（外と つながって いない
; 色0）から 背景が 透けて いた（ストライクの かま など。金も 同じ）。
; ・色：とぶ ポケモン（wCurPartyMon）の 手持ちと 同じ 色（ふつう／色ちがい）を 7本目（連れ歩きの 色）に 書き、アイコンの 4枚を パレット7 に。
; ・穴：連れ歩きと 同じ 白い 下じき（Fw_LoadMask で とぶ ポケモンの 下じきを wFwMaskTile に。正面 止まり ＋0〜3・歩き ＋$80〜$83）を
;   アイコンの 後ろに 白（パレット5）で かさねる（wFwMaskTile ＝ 0 の マップでは 下じき なし）。
; ・着いた あと（FlyToAnim の おわり）は 7本目と 連れ歩きの 下じきを 先頭に もどす（Fw_OwnPalNow・Fw_ReloadMask）。
;   FlyFromAnim の あとは マップが かわって 読みなおされる。
; -D FLY_BASE（バンク $79 の あき）
DEF FLY_TILE            EQU $84       ; FIELDMOVE_FLY
DEF wCurPartyMon        EQU $cfff
DEF wPartySpecies       EQU $d9e9
DEF wPartyMon1          EQU $d9f0
DEF wCurSpriteOAMAddr   EQU $c5bd
DEF wJumptableIndex     EQU $ce57
DEF wFwMaskTile         EQU $d788
DEF wShadowOAM          EQU $c300
DEF FW_EGG              EQU $fd
DEF FW_OWN_PAL          EQU 7
DEF FW_wOBPals1         EQU $c240
DEF FW_wOBPals2         EQU $c2c0
DEF FW_hCGBPalUpdate2   EQU $ffe7
DEF FW_POKEPALS_BANK    EQU $7b
DEF FW_PokemonPalettes  EQU $6000
DEF FW_GetFarByte2      EQU $30e4
DEF Fw_OwnPalNow        EQU $4301     ; バンク $79（kin64.sym）
DEF Fw_LoadMask         EQU $47e5
DEF Fw_ReloadMask       EQU $4829
DEF FlyFunction_FrameTimer EQU $4c65  ; バンク $23
DEF Fly_RestorePlayerSprite EQU $4c1f

SECTION "fly frame hook from", ROMX[$4bc3], BANK[$23]
	call Fly_FrameStub
SECTION "fly frame hook to", ROMX[$4c0f], BANK[$23]
	call Fly_FrameStub
SECTION "fly end hook to", ROMX[$4c1b], BANK[$23]
	call Fly_EndStub
SECTION "fly stubs", ROMX[$7f90], BANK[$23]
Fly_FrameStub:
	call FlyFunction_FrameTimer
	ld hl, Fw_FlyFrame
	ld a, $79
	rst $08
	ret
Fly_EndStub:
	call Fly_RestorePlayerSprite
	ld hl, Fw_FlyEnd
	ld a, $79
	rst $08
	ret

SECTION "follow fly", ROMX[FLY_BASE], BANK[$79]
; まい フレーム（DoNextFrameForAllSprites の あと、DelayFrame の 前）
Fw_FlyFrame:
	; はじめの 1回だけ 色と 下じきを 読む（wJumptableIndex の ビット0。FlyFunction_InitGFX が 0 に し、ループは ビット7 だけ 見る）
	ld hl, wJumptableIndex
	bit 0, [hl]
	jr nz, .oam
	set 0, [hl]
	call Fw_FlyPal
	call Fw_FlyMask
.oam
	ld a, [wCurSpriteOAMAddr]
	ld c, a                           ; 使って いる OAM の おわり
	ld e, a                           ; 下じきを 足す 所
	ld a, [wFwMaskTile]
	and a
	jr nz, .ok
	ld e, $a0                         ; 下じき なし
.ok
	ld hl, wShadowOAM
.loop
	ld a, l
	cp c
	ret nc
	inc l
	inc l
	ld a, [hli]                       ; タイル
	sub FLY_TILE
	cp 8
	jr nc, .next
	ld b, a                           ; 0〜7
	ld a, [hl]
	and %11111000
	or FW_OWN_PAL
	ld [hl], a                        ; パレット7（バンク0）
	and %11100000
	or 5                              ; 下じき：パレット5（白）
	ld d, a
	ld a, e
	cp $a0
	jr nc, .next                      ; OAM が いっぱい
	ld a, b
	cp 4
	jr c, .stand
	add $80 - 4                       ; 歩きの コマ → 下じきの 歩き（＋$80）
.stand
	push hl
	ld hl, wFwMaskTile
	add [hl]
	ld b, a                           ; 下じきの タイル
	pop hl
	push hl
	dec l
	dec l
	ld a, [hld]                       ; X
	ld l, e
	inc l
	ld [hl], a
	pop hl
	push hl
	dec l
	dec l
	dec l
	ld a, [hl]                        ; Y
	ld l, e
	ld [hli], a
	inc l
	ld a, b
	ld [hli], a
	ld [hl], d
	inc l
	ld e, l
	pop hl
.next
	inc l
	jr .loop

; とぶ ポケモン（wCurPartyMon）の 色 → 7本目（wOBPals1・wOBPals2）の 色1・色2・くろ
Fw_FlyPal:
	ld a, [wCurPartyMon]
	ld e, a
	ld d, 0
	ld hl, wPartySpecies
	add hl, de
	ld a, [hl]
	cp FW_EGG
	jr nz, .mon
	xor a                             ; タマゴ ＝ 0番
.mon
	ld l, a
	ld h, 0
	add hl, hl
	add hl, hl
	add hl, hl
	ld de, FW_PokemonPalettes
	add hl, de
	push hl
	call Fw_FlyIsShiny
	pop hl
	jr nz, .read
	ld de, 4
	add hl, de
.read
	call .byte
	ld c, a
	call .byte
	ld b, a
	call .byte
	ld e, a
	call .byte
	ld d, a
	ld hl, FW_wOBPals1 + FW_OWN_PAL * 8
	call .put
	ld hl, FW_wOBPals2 + FW_OWN_PAL * 8
	call .put
	ld a, 1
	ldh [FW_hCGBPalUpdate2], a
	ret
.put
	inc hl
	inc hl
	ld [hl], c
	inc hl
	ld [hl], b
	inc hl
	ld [hl], e
	inc hl
	ld [hl], d
	inc hl
	xor a
	ld [hli], a
	ld [hl], a
	ret
.byte
	ld a, FW_POKEPALS_BANK
	push hl
	push bc
	push de
	call FW_GetFarByte2
	pop de
	pop bc
	pop hl
	inc hl
	ret

; wCurPartyMon の DVs が 色ちがい なら z
Fw_FlyIsShiny:
	ld a, [wCurPartyMon]
	ld hl, wPartyMon1 + $15
	ld de, 48
	and a
	jr z, .got
.add
	add hl, de
	dec a
	jr nz, .add
.got
	ld a, [hli]
	ld c, a
	ld a, [hl]
	cp $aa
	ret nz
	ld a, c
	and $0f
	cp $0a
	ret nz
	bit 5, c
	jr z, .no
	xor a
	ret
.no
	or 1
	ret

; 下じき：とぶ ポケモンの 白い 下じき（24タイル）を wFwMaskTile に（Fw_LoadMask。de ＝ 絵の 番号 ＝ 種類 − 1）
Fw_FlyMask:
	ld a, [wFwMaskTile]
	and a
	ret z
	ld a, [wCurPartyMon]
	ld e, a
	ld d, 0
	ld hl, wPartySpecies
	add hl, de
	ld a, [hl]
	cp FW_EGG
	ret z
	dec a
	ld e, a
	ld d, 0
	jp Fw_LoadMask

; FlyToAnim の おわり：7本目と 連れ歩きの 下じきを 先頭の ポケモンに もどす
Fw_FlyEnd:
	call Fw_OwnPalNow
	jp Fw_ReloadMask
FlyEnd::
