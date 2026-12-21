; 第144弾（金）：クリスタル版の asm/partycells.asm を 金の wAttrmap（$cccd）に。もとの 説明：
; the party menu's status cells (x 8..10 of rows 0, 2, .. 10) whose attribute is about to change
; (_CGB_PartyMenu's end, before ApplyAttrmap) get the blank tile $7F in VRAM first.  ApplyAttrmap sends the
; attributes a few frames before WaitBGMap sends the new tiles: in between the old status tiles were shown with
; the new attribute (the other VRAM bank) - garbled glyphs for 2-3 frames after a status was cured.
; Tile $7F is blank in both VRAM banks.

SECTION "p144 party", ROMX[CODEM], BANK[BANKM]
PartyCells::
	ld hl, PartyTable
	ld c, 6 * 3
.cell
	ld a, [hli]
	ld e, a
	ld a, [hli]
	ld d, a                     ; de = wAttrmap cell
	ld a, [de]
	ld b, a                     ; the new attribute
	ld a, [hli]
	ld e, a
	ld a, [hli]
	ld d, a                     ; de = the VRAM cell
	push hl
	di
	ld a, 1
	ldh [$ff4f], a
	call WaitHBlank
	ld a, [de]                  ; the attribute in VRAM now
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
	ld a, [de]                  ; read back: a write that hit mode 3 is lost
	ei
	cp $7f
	jr nz, .blank
.next
	pop hl
	dec c
	jr nz, .cell
	ret

; the start of an h-blank (at once when the LCD is off)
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
