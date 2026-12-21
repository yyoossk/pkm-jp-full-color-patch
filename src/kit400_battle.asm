; ピカチュウフルカラー Ver.4.00 のキット「戦闘の直し」（1〜6）を青に合わせたもの。
;  1) こおり → ほのお を「こうかは いまひとつ」（×1/2）に。青の相性の表（0F:675D〜）にも「どく → むし ×1」の行（0F:67E4。×1 は書かなくても同じ）が
;     残っているので、そこを書きかえる（表の大きさは変わらない）。
;  2) 相手（トレーナー・野生）が使うわざを、ターンのはじめ（自分がメニューで えらぶ前）に決める。
;     元は、自分が道具を使った・入れかえたあとに決めるので、ねむり・まひを道具で治したすぐあとに、また同じわざを使われる。通信対戦では元のまま。
;  3) 状態異常を道具で治したとき、場に出ているポケモンの能力値を、能力の上げ下げの段階とバッジの分を入れて計算しなおす。相手が道具で治したときも。
;  4) なんでもなおし・かいふくのくすりで「こんらん」も治す（『金・銀』と同じ）。こんらんだけのときも使える。相手が使ったときも治す。
;  5) 相手が入れかえても、それまでに相手のそのポケモンと戦った手持ちに経験値が入る（相手の手持ちのデータの「おやの ID」に戦った手持ちを残す）。
;  6) がくしゅうそうちで みんなに分ける経験値の文は「〇〇たちは　がくしゅうそうちで／〇〇　けいけんちを　もらった！」の1回だけ出す。
;  7) 状態異常のときにレベルが上がると、能力値の箱の字（HUD の状態異常の所にかかった字）が状態異常の色になるのを直す。
;     HUD の色をつけ直す処理（キットの 13:5506。画面の字から状態異常の名前をさがして色をつける）を、箱を出したあとと閉じたあとにも呼ぶ。
; 青の番地：MainInBattleLoop 0F:4267、StartBattle 0F:4119、EnemySendOut 0F:49F3、FaintEnemyPokemon の GainExperience 0F:467D、
;  ItemUseMedicine 03:5C00〜（151匹そろう版は +3）、AICureStatus 0E:6B88、GainExperience 15:524F（GainedText 15:54B2）。

INCLUDE "charmap.inc"

IF HAS_KIT400

DEF wPlayerMonNumber EQU $CC2F
DEF wBoostExpByExpAll EQU $CC5B
DEF wPartyFoughtCurrentEnemyFlags EQU $CCF5
DEF wCurItem EQU $CF78
DEF wEnemyMonPartyPos EQU $CFCF
DEF wUsedItemOnWhichPokemon EQU $CF01
DEF wBattleMonHP EQU $CFFC
DEF wBattleMonStatus EQU $CFFF
DEF wIsInBattle EQU $D034
DEF wPartyGainExpFlags EQU $D035
DEF wPlayerBattleStatus1 EQU $D03F
DEF wPlayerBattleStatus3 EQU $D041
DEF wEnemyBattleStatus1 EQU $D044
DEF wPartyMenuTypeOrMessageID EQU $D05A
DEF wCalculateWhoseStats EQU $D0E3
DEF wLinkState EQU $D0F0
DEF wEnemyMon1 EQU $D823
DEF LINK_STATE_BATTLING EQU 4
DEF PARTY_LENGTH EQU 6
DEF PARTYMON_STRUCT_LENGTH EQU 44
DEF MON_OTID EQU 12
DEF KitFoughtOff EQU MON_OTID
DEF CONFUSED EQU 7
DEF BADLY_POISONED EQU 0
DEF FULL_RESTORE EQU $10
DEF FULL_HEAL EQU $34
DEF FULL_HEAL_MSG EQU $F6

DEF SelectEnemyMove EQU $56A4          ; 0F
DEF CalculateModifiedStats EQU $7088   ; 0F
DEF ApplyBadgeStatBoosts EQU $7108     ; 0F
DEF GainExperience EQU $524F           ; 15
DEF GainedText EQU $54B2               ; 15
DEF WithExpAllText EQU $54CD           ; 15（「　がくしゅうそうちで」→ 経験値の文）

DEF MED_HEAL_HP      EQU $5CC1 + MED_OFS ; ItemUseMedicine.healHP
DEF MED_CALC_COORDS  EQU $5E72 + MED_OFS ; .calculateHPBarCoords
DEF MED_DONE_HEALING EQU $5E85 + MED_OFS ; .doneHealing
DEF MED_DONE         EQU $5EE7 + MED_OFS ; .done

; ---------------------------------------------------------------- 1) こおり → ほのお
SECTION "相性：こおり→ほのお", ROMX[$67E4], BANK[$0F]
	db $19, $14, $05 ; ICE, FIRE, NOT_VERY_EFFECTIVE（元: POISON, BUG, EFFECTIVE）

; ---------------------------------------------------------------- 2) 相手のわざを先に決める
SECTION "相手のわざ：ターンのはじめ", ROMX[$427A], BANK[$0F]
	call KitPreSelectEnemyMove ; 元: call SaveScreenTilesToBuffer1
SECTION "相手のわざ：メニューのあと（通信だけ）", ROMX[$42D6], BANK[$0F]
	call KitPostSelectEnemyMove ; 元: call SelectEnemyMove

; 0F:563A〜56A3 は使われていないあき（106バイト）
SECTION "バンク0F のあき", ROMX[$563A], BANK[$0F]
KitPreSelectEnemyMove:
	call SaveScreenTilesToBuffer1
	ld a, [wLinkState]
	cp LINK_STATE_BATTLING
	ret z
	jp SelectEnemyMove
KitPostSelectEnemyMove:
	ld a, [wLinkState]
	cp LINK_STATE_BATTLING
	jp z, SelectEnemyMove
	ret
; 5)
KitClearFoughtT:
	ld b, BANK(KitClearFought)
	ld hl, KitClearFought
	call Bankswitch
	xor a
	ret
KitSaveFoughtT:
	ld b, BANK(KitSaveFought)
	ld hl, KitSaveFought
	call Bankswitch
	ld hl, wPartyGainExpFlags
	xor a
	ld [hl], a
	ret
	assert @ <= SelectEnemyMove

; ---------------------------------------------------------------- 3) 4) 道具で治す（ItemUseMedicine）
; A: 状態異常を治し、場に出ているポケモンだったとき（元: 手持ちの能力値を写す・predef DoubleOrHalveSelectedStats）。21バイト
SECTION "道具：状態異常を治した（場のポケモン）", ROMX[$5CAC + MED_OFS], BANK[$03]
	ld hl, KitMedA
KitMedEntry: ; hl = KitMedA / KitMedC（青の Bankswitch は bc をこわすので、どの場合かは呼ぶ先でわける）
	ld b, BANK(KitMed)
	call Bankswitch
	jp c, MED_DONE_HEALING
	jp MED_DONE
	ds MED_HEAL_HP - @, 0
; B: HP を治すくすりで、場に出ているポケモンだったとき（元: HP を写す・かいふくのくすりなら状態異常を消す）。19バイト
SECTION "道具：HP を治した（場のポケモン）", ROMX[$5E5F + MED_OFS], BANK[$03]
	push de
	ld d, h
	ld e, l ; 手持ちの HP
	ld b, BANK(KitMed)
	ld hl, KitMedB
	call Bankswitch
	pop de
	ds MED_CALC_COORDS - @, 0
; C: こうかがない（元: call ItemUseNoEffect / jp .done）
SECTION "道具：こうかがない", ROMX[$5E7F + MED_OFS], BANK[$03]
	ld hl, KitMedC
	jp KitMedEntry
	ds MED_DONE_HEALING - @, 0

FreeBankA
KitMed:
KitMedA: ; A: 状態異常を治した
	ld a, [wIsInBattle]
	and a
	jr z, .doneA
	ld a, [wCurItem]
	cp FULL_HEAL
	call z, KitCurePlayerConfusion
	call KitRecalcPlayerStats
.doneA
	scf
	ret

KitMedB: ; B: de = 手持ちの HP
	ld h, d
	ld l, e
	ld a, [hli]
	ld [wBattleMonHP], a
	ld a, [hl]
	ld [wBattleMonHP + 1], a
	ld a, [wCurItem]
	cp FULL_RESTORE
	ret nz
	xor a
	ld [wBattleMonStatus], a
	ld hl, wPlayerBattleStatus3
	res BADLY_POISONED, [hl]
	ld a, [wIsInBattle]
	and a
	ret z
	call KitCurePlayerConfusion
	jp KitRecalcPlayerStats

KitMedC: ; C: こんらんだけなら なんでもなおし・かいふくのくすりで治す
	ld a, [wIsInBattle]
	and a
	jr z, .reallyNoEffect
	ld a, [wPlayerMonNumber]
	ld b, a
	ld a, [wUsedItemOnWhichPokemon]
	cp b
	jr nz, .reallyNoEffect
	ld a, [wPlayerBattleStatus1]
	bit CONFUSED, a
	jr z, .reallyNoEffect
	ld a, [wCurItem]
	cp FULL_HEAL
	jr z, .cureConfusion
	cp FULL_RESTORE
	jr nz, .reallyNoEffect
.cureConfusion
	ld a, FULL_HEAL ; 音と文は なんでもなおし と同じ（使った道具は場所でへらすので かわらない）
	ld [wCurItem], a
	call KitCurePlayerConfusion
	ld a, FULL_HEAL_MSG
	ld [wPartyMenuTypeOrMessageID], a
	scf
	ret
.reallyNoEffect
	ld b, $03
	ld hl, ItemUseNoEffect
	call Bankswitch
	and a
	ret

KitCurePlayerConfusion:
	ld hl, wPlayerBattleStatus1
	res CONFUSED, [hl]
	ret

; 場に出ている自分のポケモンの能力値を、元の能力値・段階・バッジから計算しなおす（レベルアップのときと同じ）
KitRecalcPlayerStats:
	xor a
	ld [wCalculateWhoseStats], a
	ld b, $0F
	ld hl, CalculateModifiedStats
	call Bankswitch
	ld b, $0F
	ld hl, ApplyBadgeStatBoosts
	jp Bankswitch

; 相手が道具（なんでもなおし・かいふくのくすり）で治したとき（AICureStatus の最後。0E:6B9C）
SECTION "相手の道具：治したあと", ROMX[$6B9C], BANK[$0E]
	jp KitAICure ; 元: res BADLY_POISONED, [hl] / ret
SECTION "相手の道具：あき", ROMX[$7DB1], BANK[$0E]
KitAICure:
	res BADLY_POISONED, [hl]
	ld hl, wEnemyBattleStatus1
	res CONFUSED, [hl]
	ld a, 1
	ld [wCalculateWhoseStats], a
	ld b, $0F
	ld hl, CalculateModifiedStats
	jp Bankswitch

; ---------------------------------------------------------------- 5) 相手が入れかえても経験値
; StartBattle（0F:4119。元: xor a / ld [wPartyGainExpFlags], a / ld [wPartyFoughtCurrentEnemyFlags], a）
SECTION "経験値：戦闘のはじめ", ROMX[$4119], BANK[$0F]
	call KitClearFoughtT
	ds 4, 0
	assert @ == $4120 ; a = 0 のまま ld [wActionResultOrTookBattleTurn], a へ
; EnemySendOut（0F:49F3。元: ld hl, wPartyGainExpFlags / xor a / ld [hl], a）
SECTION "経験値：相手が引っこめる", ROMX[$49F3], BANK[$0F]
	call KitSaveFoughtT
	ds 2, 0
	assert @ == $49F8
; FaintEnemyPokemon.giveExpToMonsThatFought（0F:467D。元: callfar GainExperience）
SECTION "経験値：戦った手持ちみんなに", ROMX[$467D], BANK[$0F]
	ld hl, KitGainExpFought
	ld b, BANK(KitGainExpFought)

FreeBankA
KitClearFought:
	xor a
	ld [wPartyGainExpFlags], a
	ld [wPartyFoughtCurrentEnemyFlags], a
	ld a, [wLinkState]
	cp LINK_STATE_BATTLING
	ret z
	ld hl, wEnemyMon1 + KitFoughtOff
	ld de, PARTYMON_STRUCT_LENGTH - 1
	ld b, PARTY_LENGTH
	xor a
.loop
	ld [hli], a
	ld [hl], a
	add hl, de
	dec b
	jr nz, .loop
	ret

; 相手が今のポケモンを引っこめる（入れかえ・たおれた）：そのポケモンと戦った手持ちを残す
KitSaveFought:
	call KitFoughtPtr
	ret nc
	ld a, [wPartyGainExpFlags]
	or [hl]
	ld [hli], a
	ld a, [wPartyFoughtCurrentEnemyFlags]
	or [hl]
	ld [hl], a
	ret

; 相手のポケモンがたおれた：前に戦った手持ちも経験値をもらう
KitGainExpFought:
	call KitFoughtPtr
	jr nc, .go
	ld a, [wPartyGainExpFlags]
	or [hl]
	ld [wPartyGainExpFlags], a
	inc hl
	ld a, [wPartyFoughtCurrentEnemyFlags]
	or [hl]
	ld [wPartyFoughtCurrentEnemyFlags], a
.go
	ld b, $15
	ld hl, GainExperience
	jp Bankswitch

; トレーナー戦（通信でない）なら carry、hl = 今の相手のポケモンの「戦った手持ち」
KitFoughtPtr:
	ld a, [wLinkState]
	cp LINK_STATE_BATTLING
	jr z, .no
	ld a, [wIsInBattle]
	cp 2
	jr nz, .no
	ld a, [wEnemyMonPartyPos]
	cp PARTY_LENGTH
	jr nc, .no
	ld hl, wEnemyMon1 + KitFoughtOff
	ld bc, PARTYMON_STRUCT_LENGTH
	call AddNTimes
	scf
	ret
.no
	and a
	ret

; ---------------------------------------------------------------- 6) がくしゅうそうちの文
; GainExperience（15:5338。元: ld hl, GainedText / call PrintText）
SECTION "がくしゅうそうち：文の入口", ROMX[$5338], BANK[$15]
	call KitExpText
	ds 3, 0
SECTION "がくしゅうそうち：文", ROMX[$7F98], BANK[$15]
; wBoostExpByExpAll: 0 = 戦ったポケモンの分、1 = がくしゅうそうちの分（まだ出していない）、2 = がくしゅうそうちの分（もう出した）
KitExpText:
	ld hl, GainedText
	ld a, [wBoostExpByExpAll]
	and a
	jr z, .print
	dec a
	ret nz
	ld a, 2
	ld [wBoostExpByExpAll], a
	ld hl, KitExpAllText
.print
	jp PrintText
KitExpAllText:
	db $01           ; text_ram
	dw wNameBuffer
	db $00, "たちは@"  ; text
	db $08           ; text_asm
	ld hl, WithExpAllText
	ret

; ---------------------------------------------------------------- 7) レベルアップの能力値の箱の色
; GainExperience（15:5404。元: ld d, LEVEL_UP_STATS_BOX / callfar PrintStatsBox / call WaitForTextScrollButtonPress / call LoadScreenTilesFromBuffer1）
SECTION "能力値の箱：入口", ROMX[$5404], BANK[$15]
	ld hl, KitStatsBox
	ld b, BANK(KitStatsBox)
	call Bankswitch
	ds 8, 0
	assert @ == $5414
DEF PrintStatsBox EQU $5B55 ; 04
DEF KitHudColorAddr EQU KitPlayerHUDNumbers ; 13:5506 HUD の数字と状態異常の色
FreeBankA
KitStatsBox:
	ld d, 1 ; LEVEL_UP_STATS_BOX
	ld b, $04
	ld hl, PrintStatsBox
	call Bankswitch
	call KitHudColor
	call WaitForTextScrollButtonPress
	call LoadScreenTilesFromBuffer1
KitHudColor:
	ld b, KIT_BANK
	ld hl, KitHudColorAddr
	jp Bankswitch

ENDC
