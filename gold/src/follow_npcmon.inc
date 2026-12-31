; 人の ポケモン（マップに いる ポケモンの 絵の 人。ミルタンク・ワタルの カイリュー・赤い ギャラドス・ルギア・ホウオウ など）を、
; その ポケモンの 連れ歩きの アイコン（絵と 色）に する（follow_gold.asm から INCLUDE。クリスタル追加機能パッチ Ver.1.7.0 と 同じ）。
; 元の ゲームは 手持ちの アイコンを 使い回して いる（タウロス＝ミルタンク、ファイヤー＝鳥、やけたとうの 3匹は ガーディ など）。
;   ・マップを 読んだ とき（Fw_MapLoad）、wMapObjects の 人の スプライト・場所が 表（NpcMonTable）に あれば、
;     スプライトを NPCMON_SPRITE＋表の 番号（$a3〜。使われて いない 番号）に、色を その ポケモンの 色に する
;     （色が PAL_NPC_EMOTE の 人＝やけたとうの はじめに 見える 影 は 色を かえない）
;   ・GetMonSprite で NPCMON_SPRITE〜 の 絵は、表の ポケモンの 連れ歩きの アイコン（12タイル・歩く 絵）を かえす
;   ・外の マップは グループごとの 決まった 表で 絵を 決める ので、wUsedSprites に 足す（Fw_Prepare の はじめ）
;   ・止まって いる 動き（STAND）と はねる 動き（BOUNCE）は、連れ歩きと 同じ 16フレームごとの 2コマ
; 表は tools/npcmon_gen.py が pokegold の maps から 作る（src/npcmon_data.inc）。
; カラーの ゲームボーイ だけ（白黒では 元の まま）。

INCLUDE "src/npcmon_data.inc"
	ASSERT NPCMON_SPRITE + NPCMON_COUNT <= $e0
	ASSERT NpcMonFillEnd - NPCMON_FILL_ADDR == (NPCMON_COUNT + 2) * 384   ; ＋ 251匹版の ミュウツー・ミュウ（ED_NPCMON_FILL）

DEF NPCMON_EMOTE EQU $d0          ; PAL_NPC_EMOTE（MAPOBJ_COLOR の 上4ビット）

Fw_NpcMons:
	call Fw_NoCGB
	ret c
	ld hl, wMapObjects + $10          ; 1番め（0 は 主人公）
	ld c, 15
.obj
	push bc
	push hl
	inc hl
	ld a, [hli]                       ; スプライト
	and a
	jr z, .next
	ld b, a
	ld a, [hli]                       ; y＋4
	ld e, a
	ld d, [hl]                        ; x＋4
	ld hl, NpcMonTable
.find
	ld a, [hl]
	and a
	jr z, .next                       ; 表に ない
	cp b
	jr nz, .skip
	inc hl
	ld a, [hli]
	dec hl
	dec hl
	cp d
	jr nz, .skip
	inc hl
	inc hl
	ld a, [hl]
	dec hl
	dec hl
	cp e
	jr z, .found
.skip
	inc hl
	inc hl
	inc hl
	inc hl
	jr .find
.found
	inc hl
	inc hl
	inc hl
	ld a, [hl]                        ; 絵の 番号
	ld c, a
	ld hl, NpcMonSlots + 1
	add a
	add l
	ld l, a
	ld a, 0
	adc h
	ld h, a
	ld a, c
	add NPCMON_SPRITE
	ld c, a
	ld a, [hl]                        ; 色（PAL_OW_*）
	add 8                             ; PAL_NPC_*
	swap a
	ld e, a
	pop hl                            ; マップの 人
	push hl
	inc hl
	ld [hl], c                        ; スプライト ＝ NPCMON_SPRITE＋番号
	ld a, MAPOBJ_COLOR_TYPE - 1
	add l
	ld l, a
	ld a, 0
	adc h
	ld h, a                           ; ＋8（色・種類）
	ld a, [hl]
	and $f0
	cp NPCMON_EMOTE
	jr z, .next                       ; 影の 色は そのまま
	ld a, [hl]
	and $0f
	or e
	ld [hl], a
.next
	pop hl
	ld de, $10
	add hl, de
	pop bc
	dec c
	jr nz, .obj
	ret

; wUsedSprites（1〜9 の 組）に 人の ポケモン（NPCMON_SPRITE〜）の 絵を 足す
; （いっぱい なら この マップの 人が 使わない 組を けして あける。外の マップの 表には 元の 絵（タウロス など）が ある）
Fw_NpcMonAdd:
	ld hl, wMapObjects + $10 + MAPOBJ_SPRITE
	ld c, 15
.obj
	ld a, [hl]
	sub NPCMON_SPRITE
	cp NPCMON_COUNT
	jr nc, .next
	push hl
	push bc
	ld a, [hl]
	call .add
	pop bc
	pop hl
.next
	ld de, $10
	add hl, de
	dec c
	jr nz, .obj
	ret
.add
	ld e, a
	ld c, 1
.find
	call Fw_EntryAddr
	ld a, [hl]
	cp e
	ret z                             ; もう ある
	and a
	jr z, .put
	inc c
	ld a, c
	cp 10
	jr c, .find
	push de
	call Fw_FindRemovable
	pop de
	ret c                             ; あけられない
	push de
	call Fw_RemoveEntry
	pop de
	ld c, 9
	call Fw_EntryAddr
.put
	ld [hl], e
	ret

; 連れ歩かない とき（手持ちが いない）：人の ポケモンの 絵（12タイル）で $78 を こえる なら 使わない 組を けす
Fw_NpcMonFit:
	call Fw_TotalLen
	cp FW_SPRITE_LIMIT + 1
	ret c
	call Fw_FindRemovable
	ret c
	call Fw_RemoveEntry
	jr Fw_NpcMonFit

; GetMonSprite から（e ＝ NPCMON_SPRITE〜）：de ＝ 絵、b ＝ バンク、c ＝ 12、carry
; 絵は 連れ歩きの 絵の あな（白い したじき mask.bin の 所）を 色1 で うめた もの（NPCMON_FILL_BANK、NpcMonSlots の 順に
; 384バイト。tools/follow_gen.py → gfxdata/follow_icon/npcmon.bin）。マップに いる ポケモンには 連れ歩きの 白い したじきを
; かさねられない（したじきの VRAM は 連れ歩き 1匹ぶん）ので、あなから 後ろ（うずまきじまの 暗い 水辺 など）が すけて いた
Fw_NpcMonSprite:
	ld a, e
	sub NPCMON_SPRITE
	cp NPCMON_COUNT
	jr c, .ok
	xor a
.ok
	ld l, a
	ld h, 0
	ld e, l
	ld d, h
	add hl, hl
	add hl, de                        ; 3 × 番号
	add hl, hl
	add hl, hl
	add hl, hl
	add hl, hl
	add hl, hl
	add hl, hl
	add hl, hl                        ; 384 × 番号
	ld de, NPCMON_FILL_ADDR
	add hl, de
	ld e, l
	ld d, h
	ld b, NPCMON_FILL_BANK
	ld c, 12
	scf
	ret

; 人の ポケモンの 止まって いる ときの 動き：連れ歩きと 同じに 16フレームごとに 2コマ（止まり・歩き）を かえる
Fw_NpcMonIdle:
	ld hl, OBJ_SPRITE_Y_OFFSET
	add hl, bc
	ld [hl], 0
	ld hl, OBJ_STEP_FRAME
	add hl, bc
	inc [hl]
	ld a, [hl]
	swap a
	and 1
	jp Fw_Facing
