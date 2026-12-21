; 第144弾：手持ちの 画面で 状態異常を 治した とき、新しい 色（ApplyAttrmap）が 新しい タイル（WaitBGMap）より
; 2〜3コマ 先に 届き、その 間 古い 状態異常の タイルが もう 一方の VRAM バンクで 出て 文字が 化けて いた。
; ApplyAttrmap の 前に、色が 変わる 状態異常の ます（0・2・…・10段目の 8〜10列）だけ VRAM の タイルを 空白 $7F に する。
; （キットの asm/partycells.asm を 銀に。wAttrmap $CCCD。$7F は 両方の VRAM バンクで 空白）

DEF SC_BANK        EQU $48
DEF ApplyAttrmap   EQU $5ACB

SECTION "k144 party", ROMX[CODEM], BANK[BANKM]
PartyCellsTop::
	ld a, SC_BANK
	ld hl, StatusColor_Party
	rst $08
	call PartyCells
	ret

PartyCells:
	ld hl, PartyTable
	ld c, 6 * 3
.cell
	ld a, [hli]
	ld e, a
	ld a, [hli]
	ld d, a                     ; de ＝ wAttrmap の ます
	ld a, [de]
	ld b, a                     ; 新しい 色
	ld a, [hli]
	ld e, a
	ld a, [hli]
	ld d, a                     ; de ＝ VRAM の ます
	push hl
	di
	ld a, 1
	ldh [$ff4f], a
	call WaitHBlank
	ld a, [de]                  ; 今 VRAM に ある 色
	ld h, a
	xor a
	ldh [$ff4f], a
	ei
	ld a, h
	cp b
	jr z, .next
.blank
	di
	call WaitHBlank
	ld a, $7f
	ld [de], a
	call WaitHBlank
	ld a, [de]                  ; 読みなおす（モード3 に 当たった 書きこみは 消える）
	ei
	cp $7f
	jr nz, .blank
.next
	pop hl
	dec c
	jr nz, .cell
	ret

; h-blank の はじめ（LCD が 切れて いれば すぐ）
WaitHBlank:
	ldh a, [$ff40]
	bit 7, a
	ret z
.in3
	ldh a, [$ff41]
	and 3
	cp 3
	jr nz, .in3
.out3
	ldh a, [$ff41]
	and 3
	cp 3
	jr z, .out3
	ret

PartyTable:
FOR I, 6
FOR X, 8, 11
	dw $cccd + I * 40 + X, $9800 + I * 64 + X
ENDR
ENDR
PartyEnd:
	ASSERT PartyEnd - PartyCellsTop <= SIZE
