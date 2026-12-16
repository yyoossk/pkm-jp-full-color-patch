; 第142弾：そらをとぶの 地図と 飛ぶ 場面の ポケモンの アイコン（手持ちの アイコン）は 白を 透明で 描くので、
; 目など 白い 所から 後ろ（地図・地面）が 見えて いた。連れ歩きと 同じ したじき（連れ歩きの 正面の したじき）を
; アイコンの タイルの となりに 読みこみ、毎コマ スプライトを 描いた あとで アイコンの OAM を 1つずつ 後ろに 写し、
; したじきの タイルと OBJ パレット 5（連れ歩きの したじきと 同じ PAL_OW_EMOTE、色1 が 白）に する。
; 地図では パレット 5 の 色1 を 白に する（フィールドでは もとから 白）。キットの asm/flyunder.asm を 銀に。

DEF hCGBPalUpdate     EQU $FFE7
DEF wOBPals1          EQU $C240
DEF wOBPals2          EQU $C2C0
DEF wTempIconSpecies  EQU $D143
DEF wCurSpriteOAMAddr EQU $C5BD
DEF wShadowOAM        EQU $C300
DEF Request2bpp       EQU $0DE7
DEF wRequested2bpp    EQU $CE5B
DEF DelayFrame        EQU $032E
DEF FW_MASK           EQU $57
DEF FU_REQ            EQU $7FE0          ; したじきの バンク $57〜$5C の 後ろ（phase k142 が 置く）
DEF UPAL              EQU 5

SECTION "flyunder", ROMX[CODEM], BANK[BANKM]

FU_FlyInit::
	jp FU_FlyInit_
FU_MapInit::
	jp FU_MapInit_
FU_MapFrame::
	jp FU_MapFrame_
FU_FlyFrame::
	jp FU_FlyFrame_

FU_FlyInit_:
	ld a, BANK_P135
	ld hl, P135_FLY
	rst $08
	ld hl, $8000 + $8C * 16          ; アイコンは $84
	jr FU_Load

FU_MapInit_:
	push bc
	ld a, BANK_P135
	ld hl, P135_MAP
	rst $08
	ld hl, $8000 + $18 * 16          ; アイコンは $08、主人公は $10
	call FU_Load
	pop bc
	ret

FU_Load:
	ld a, [wTempIconSpecies]
	and a
	ret z
	cp 252
	ret nc
	dec a
	ld e, 0
.div
	cp 42
	jr c, .got
	sub 42
	inc e
	jr .div
.got
	push hl
	push de
	ld l, a
	ld h, 0
rept 7
	add hl, hl
endr
	ld d, h
	ld e, l
	add hl, hl
	add hl, de                       ; r * 384
	ld de, $4000
	add hl, de
	ld d, h
	ld e, l
	pop bc
	ld a, FW_MASK
	add c
	ld b, a
	pop hl
	push bc
	push de
	push hl
	call FU_Req                      ; 止まり（正面）：アイコンの 1コマめ
	pop hl
	ld de, 4 * 16
	add hl, de
	pop de
	ld a, e
	add 3 * 64
	ld e, a
	jr nc, .nc
	inc d
.nc
	pop bc                           ; 歩き（正面2）：2コマめ
; 銀の Request2bpp は 1コマ 待つ だけで、VBlank で 送り終わる 前に もどると、その あと 今の バンクから 送られて しまう。
; したじきの バンク（b）の 後ろの FU_REQ（$7FE0）で 頼んで、送り終わるまで その バンクの まま 待つ。
FU_Req:
	ld a, b
	ld b, h
	ld c, l
	ld hl, FU_REQ
	rst $08
	ret

FU_MapFrame_:
	ld a, $23
	ld hl, PLAY_ANIMS
	rst $08
	call FU_Pal
	ld de, ($08 << 8) | $10
	jr FU_Frame

FU_FlyFrame_:
	ld a, $23
	ld hl, NEXT_FRAME
	rst $08
	ld de, ($84 << 8) | $08
FU_Frame:
	ld a, [wCurSpriteOAMAddr]
	ld c, a
	ld b, a
	ld hl, wShadowOAM
.loop
	ld a, l
	cp c
	jr nc, .done
	push hl
	inc hl
	inc hl
	ld a, [hl]
	sub d
	cp 8
	jr nc, .next
	ld a, b
	cp 40 * 4
	jr nc, .next
	pop hl
	push hl
	push de
	ld e, b
	ld d, HIGH(wShadowOAM)
	ld a, [hli]
	ld [de], a
	inc de
	ld a, [hli]
	ld [de], a
	inc de
	ld a, [hli]
	pop bc
	push bc
	add c
	ld [de], a
	inc de
	ld a, [hl]
	and $F0
	or UPAL
	ld [de], a
	inc de
	pop bc
	ld a, e
	ld e, c
	ld d, b
	ld b, a
	ld a, [wCurSpriteOAMAddr]
	ld c, a
.next
	pop hl
	ld a, l
	add 4
	ld l, a
	jr .loop
.done
	ld a, b
	ld [wCurSpriteOAMAddr], a
	ret

; 地図：OBJ パレット UPAL の 色1 を 白に（ほかの 処理が 書きかえたら また）
FU_Pal:
	push de
	ld hl, wOBPals2 + UPAL * 8 + 2
	ld a, [hli]
	and [hl]
	inc a
	cp $80
	jr z, .ok
	ld hl, wOBPals1 + UPAL * 8 + 2
	call .white
	ld hl, wOBPals2 + UPAL * 8 + 2
	call .white
	ld a, 1
	ldh [hCGBPalUpdate], a
.ok
	pop de
	ret
.white
	ld a, $FF
	ld [hli], a
	ld [hl], $7F
	ret
FU_End:
	ASSERT FU_End - FU_FlyInit <= SIZE
