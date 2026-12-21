; 個数をえらぶとき（お店で買う・売る、すてる、パソコンにあずける など）、十字キーの左右で 10 ずつ ふやす・へらす（『金・銀』と同じ）。
;  右 = ＋10（いちばん多い数をこえたら、いちばん多い数）、左 = −10（1 より少なくなったら 1）。上下は今までどおり 1 ずつ（はしで反対へ回る）。
;  ピカチュウフルカラー Ver.4.00 のキットを青に合わせたもの。
; DisplayChooseQuantityMenu のキーを読む所（ROM0 の .waitForKeyPressLoop、25バイト。番地は vars の QtyLoop）。あきがないので、
; 空きバンクの処理を呼んで、その答え（旗）で分ける。

IF HAS_KIT400

DEF hJoyPressed EQU $FFB3
DEF wItemQuantity EQU $CF7D
DEF wMaxItemQuantity EQU $CF7E

SECTION "個数：キーを読む所", ROM0[QtyLoop]
KitQtyLoop:
	ld b, BANK(KitQtyKeys)
	ld hl, KitQtyKeys
	call Bankswitch
	jr c, .ab
	jr z, KitQtyLoop ; なにも おされていない
	jr QtyNew        ; 数が かわった
.ab
	jp z, QtyA
	jp QtyB
	ds QtyLoop + 25 - @, 0 ; 元の .incrementQuantity の前まで

FreeBankA
; 答え: A = carry・zero、B = carry・nonzero、数がかわった = nc・nonzero、なにもない = nc・zero
KitQtyKeys:
	call JoypadLowSensitivity
	ldh a, [hJoyPressed]
	bit 0, a ; A
	jr nz, .a
	bit 1, a ; B
	jr nz, .b
	ld hl, wItemQuantity
	bit 6, a ; 上
	jr nz, .up
	bit 7, a ; 下
	jr nz, .down
	bit 4, a ; 右
	jr nz, .right
	bit 5, a ; 左
	jr nz, .left
	xor a
	ret
.a
	xor a
	scf
	ret
.b
	or 1
	scf
	ret
.up ; ＋1（いちばん多い数をこえたら 1）
	ld a, [wMaxItemQuantity]
	ld b, a
	ld a, [hl]
	cp b
	jr c, .inc
	xor a
.inc
	inc a
	jr .store
.down ; −1（0 になったら いちばん多い数）
	ld a, [hl]
	dec a
	jr nz, .store
	ld a, [wMaxItemQuantity]
	jr .store
.right ; ＋10
	ld a, [wMaxItemQuantity]
	ld b, a
	ld a, [hl]
	add 10
	jr c, .max
	cp b
	jr c, .store
	jr z, .store
.max
	ld a, b
	jr .store
.left ; −10
	ld a, [hl]
	sub 10
	jr c, .one
	jr nz, .store
.one
	ld a, 1
.store
	ld [hl], a
	or 1 ; nc・nonzero
	ret

ENDC
