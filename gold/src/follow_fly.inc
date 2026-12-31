;---------------------------------------------------------------------
; そらをとぶ の アニメの アイコン（FlyFromAnim・FlyToAnim。follow_gold.asm から INCLUDE。クリスタル 追加機能パッチ Ver.1.8.1 と 同じ）
; 絵は 手持ちと 同じ 1匹ごとの アイコンなのに、色が 元の 決まった 色（PAL_OW_RED ＝ オレンジ・はだ色）の まま で、
; 手持ちの 画面では 白に 見える 穴（外と つながって いない 色0）から 背景が 透けて いた（ストライクの かま など）。
; ・色：手持ちと 同じ 色（ふつう／色ちがい）を 7本目（連れ歩きの 色）に 書き、アイコンの 4枚の パレットを 7 に。
; ・穴：連れ歩きと 同じ 白い したじき（mask.bin。Fw_LoadMask で 連れ歩きの したじきの タイル wFwMaskTile に 読む。正面の
;   止まり ＝ タイル M〜M+3、歩き ＝ M+$80〜M+$83）を、アイコンの 後ろに 白（OBJ パレット5）で かさねる
;   （wFwMaskTile ＝ 0 の マップでは したじき なし）。
; ・とんだ あと（FlyToAnim の おわり）は、7本目と 連れ歩きの したじきを 先頭の ポケモンに もどす
;   （FlyFromAnim の あとは マップが かわるので 読みなおされる）。
; 金：FlyFromAnim の ループ $23:$4bc3・FlyToAnim の ループ $23:$4c0f の call FlyFunction_FrameTimer（$4c65）、
;     FlyToAnim の おわりの call .RestorePlayerSprite_DespawnLeaves（$4c1b → $4c1f）を 差しかえ口に。本体は バンク $7d。
DEF FLY_BANK            EQU $7d
DEF FLY_TILE            EQU $84       ; FIELDMOVE_FLY（アイコンの 絵 8タイル）
DEF FLY_wCurPartyMon    EQU $cfff
DEF FLY_wCurSpriteOAMAddr EQU $c5bd
DEF FLY_wJumptableIndex EQU $ce57
DEF FLY_wPartySpecies   EQU $d9e9
DEF FLY_wPartyMon1DVs   EQU $da05

SECTION "fly frame hook from", ROMX[$4bc3], BANK[$23]
	call Fly_FrameStub
SECTION "fly frame hook to", ROMX[$4c0f], BANK[$23]
	call Fly_FrameStub
SECTION "fly end hook to", ROMX[$4c1b], BANK[$23]
	call Fly_EndStub
SECTION "fly stubs", ROMX[$7fd0], BANK[$23]
Fly_FrameStub:
	call $4c65                        ; FlyFunction_FrameTimer
	fw_farcall FLY_BANK, Fw_FlyFrame
	ret
Fly_EndStub:
	call $4c1f                        ; .RestorePlayerSprite_DespawnLeaves
	fw_farcall FLY_BANK, Fw_FlyEnd
	ret

SECTION "follow fly", ROMX[$4000], BANK[FLY_BANK]
; まい フレーム（DoNextFrameForAllSprites と FlyFunction_FrameTimer の あと、DelayFrame の 前）
Fw_FlyFrame:
	call Fw_FlyNoCGB
	ret c
	; はじめの 1回だけ 色と したじきを 読む（wJumptableIndex の ビット0 を しるしに。FlyFunction_InitGFX が 0 に し、
	; アニメの ループは ビット7（おわり）しか 見ない）
	;   したじきの 絵を 読む 間（VRAM へ 何フレームか かかる）も 色は かわって いる ように、先に 色と パレットを かえてから 読む
	ld hl, FLY_wJumptableIndex
	bit 0, [hl]
	jr nz, .oam
	set 0, [hl]
	call .nomask                      ; パレット7 に（色を 書く とき VBlank を まつので、その 前に OAM を かえて おく）
	call Fw_FlyPal
	jp Fw_FlyMask
.nomask
	ld a, [FLY_wCurSpriteOAMAddr]
	ld c, a
	ld e, $a0                         ; したじきは まだ 足さない
	ld a, [wFwMaskTile]
	ld b, a
	jr .ok
.oam
	; したじきを 置けない（wFwMaskTile ＝ 0）ときは、足す 所を いっぱい（$a0）に して 足さない
	ld a, [FLY_wCurSpriteOAMAddr]
	ld c, a                           ; 使って いる OAM の おわり
	ld e, a                           ; したじきを 足す 所
	ld a, [wFwMaskTile]
	ld b, a
	and a
	jr nz, .ok
	ld e, $a0
.ok
	; アイコンの 4枚（タイル $84〜$8b・VRAM バンク0）を パレット7 に し、したじきを 後ろに 足す
	ld hl, $c300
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
	ld d, a                           ; 0〜7
	ld a, [hl]
	and %11111000
	or FW_OWN_PAL
	ld [hl], a                        ; パレット7（バンク0）
	ld a, e
	cp $a0
	jr nc, .next                      ; OAM が いっぱい
	; したじきの タイル：0〜3 → M＋0〜3、4〜7（歩き）→ M＋$80＋0〜3
	ld a, d
	cp 4
	jr c, .stand
	add $80 - 4
.stand
	add b
	push af
	ld a, [hl]
	and %11100000
	or 5                              ; VRAM バンク0・パレット5（白）
	ld d, a
	push hl
	dec l
	dec l
	ld a, [hld]                       ; X
	push af
	ld a, [hl]                        ; Y
	ld l, e
	ld [hli], a
	pop af
	ld [hli], a
	pop hl
	pop af
	push hl
	ld l, e
	inc l
	inc l
	ld [hli], a                       ; タイル
	ld [hl], d
	inc l
	ld e, l
	pop hl
.next
	inc l                             ; つぎの 1枚（hl は 属性の 所）
	jr .loop

; カラーの ゲームボーイで なければ carry
Fw_FlyNoCGB:
	ldh a, [hCGB_]
	and a
	ret nz
	scf
	ret

; とぶ ポケモン（wCurPartyMon）の 色 → 7本目（wOBPals1・wOBPals2）の 色1・色2・くろ
Fw_FlyPal:
	ld a, [FLY_wCurPartyMon]
	ld e, a
	ld d, 0
	ld hl, FLY_wPartySpecies
	add hl, de
	ld a, [hl]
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
	; 画面の 7本目に 書く（hCGBPalUpdate は 立てない。立てると wBGPals2 も 写り、とぶ アニメの 間は 地面の 色が かわった）
	fw_farcall FW_BANK, Fw_OwnPalHW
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

; wCurPartyMon の DVs が 色ちがい なら z（Fw_IsShiny と 同じ 計算）
Fw_FlyIsShiny:
	ld a, [FLY_wCurPartyMon]
	ld hl, FLY_wPartyMon1DVs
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

; したじき：とぶ ポケモンの mask.bin を 連れ歩きの したじきの タイルへ（Fw_LoadMask。de ＝ 絵の 番号 ＝ 種類 − 1）
Fw_FlyMask:
	ld a, [wFwMaskTile]
	and a
	ret z
	ld a, [FLY_wCurPartyMon]
	ld e, a
	ld d, 0
	ld hl, FLY_wPartySpecies
	add hl, de
	ld a, [hl]
	cp FW_EGG
	ret z
	dec a
	ld e, a
	ld d, 0
	fw_farcall FW_BANK, Fw_LoadMask
	ret

; FlyToAnim の おわり：7本目と 連れ歩きの したじきを 先頭の ポケモンに もどす
Fw_FlyEnd:
	call Fw_FlyNoCGB
	ret c
	fw_farcall FW_BANK, Fw_OwnPalQuiet
	fw_farcall FW_BANK, Fw_ReloadMask
	ret
