; 戦闘の 直しと 追加・個数の 10ずつ（ピカチュウフルカラー Ver.4.00 の キットを 緑の 番地で 入れた もの）
;  1) こおり → ほのお を「こうかは いまひとつ」（×1/2）に。相性の 表の「どく → むし ×1」の 行（×1 は 書かなくても 同じ）を 書きかえる。
;  2) 相手（トレーナー・野生）が 使う わざを、ターンの はじめ（自分が メニューで えらぶ 前）に 決める。
;     元は 自分が 道具を 使った・入れかえた あとに 決めるので、ねむり・まひを 道具で 治した すぐ あとに、また 同じ わざを 使われる。
;     通信対戦では 元の まま（相手の 決めかたは 通信の やりとりなので）。
;  3) 状態異常を 道具で 治した とき、場に 出て いる ポケモンの 能力値を、段階と バッジの 分を 入れて 計算しなおす。
;     相手が 道具で 治した ときも、相手の 能力値を 計算しなおす。
;  4) なんでもなおし・かいふくのくすりで「こんらん」も 治す（こんらん だけの ときも 使える。相手が 使った ときも 治す）。
;  5) 相手が 入れかえても、それまでに 相手の その ポケモンと 戦った 手持ちに 経験値が 入る。
;     相手の 手持ちの データの「おやの ID」（戦闘では 使わない）に、その ポケモンと 戦った 手持ちを 残す。
;  6) がくしゅうそうちで みんなに 分ける 経験値は「〇〇たちは がくしゅうそうちで ／ 〇〇 けいけんちを もらった！」の 1回だけ 出す。
;  7) 状態異常の ときに レベルが 上がると、能力値の 箱の 字（HUD の 状態異常の 所に かかった 字）が 状態異常の 色に なるのを 直す。
;     HUD の 色を つけ直す 処理（37:48AF）を、箱を 出した あとと 閉じた あとにも 呼ぶ。
;  8) 個数を えらぶ とき（お店・すてる・パソコン など）、十字キーの 左右で 10ずつ（右 ＋10・左 −10）。上下は 今までどおり。
;
; ・緑の Bankswitch（$3500）は、飛ぶ 前に bc を こわす（ピカチュウと ちがう）。なので「どの 場合か」は 入口を 分けて わたす。
; ・新しい 処理は バンク $23（8つの 版とも 空き）に 置く。ホームの すきま（$0035・$0061）に バンク $23 を 呼ぶ 入口を 置く。

DEF Bankswitch_B   EQU $3500
DEF PrintText_B    EQU $3b59
DEF wLinkState     EQU $d0f0
DEF LINK_BATTLING  EQU 4
DEF wIsInBattle_B  EQU $d034
DEF wCurItem_B     EQU $cf78
DEF wUsedItemOnWhichPokemon EQU $cf01
DEF wPlayerMonNumber EQU $cc2f
DEF wPartyMenuTypeOrMessageID EQU $d05a
DEF wBattleMonHP_B EQU $cffc
DEF wBattleMonStatus_B EQU $cfff
DEF wPlayerBattleStatus1_B EQU $d03f
DEF wPlayerBattleStatus2_B EQU $d040
DEF wPlayerBattleStatus3_B EQU $d041
DEF wEnemyBattleStatus1_B EQU $d044
DEF wCalculateWhoseStats EQU $d0e3
DEF wFirstMonsNotOutYet EQU $d0e2
DEF wActionResultOrTookBattleTurn EQU $cd65
DEF wPartyGainExpFlags EQU $d035
DEF wPartyFoughtCurrentEnemyFlags EQU $ccf5
DEF wEnemyMonPartyPos EQU $cfcf
DEF wEnemyMon1_B   EQU $d823
DEF wBoostExpByExpAll EQU $cc5b
DEF wItemQuantity_B EQU $cf7d
DEF wMaxItemQuantity_B EQU $cf7e
DEF hJoyPressed_B  EQU $ffb3
DEF MON_OTID_B     EQU $0c
DEF PARTYMON_LEN_B EQU $2c
DEF AddNTimes_B    EQU $39b1
DEF JoypadLowSensitivity_B EQU $3759
DEF SaveScreenTilesToBuffer1_B EQU $3641
DEF LoadScreenTilesFromBuffer1_B EQU $364d
DEF WaitForTextScrollButtonPress_B EQU $378e
DEF FULL_RESTORE_B EQU $10
DEF FULL_HEAL_B    EQU $34
DEF FULL_HEAL_MSG_B EQU $f6
DEF CONFUSED_B     EQU 7
DEF SelectEnemyMove_B EQU $56ac ; 0F
DEF CalculateModifiedStats_B EQU $7085 ; 0F
DEF ApplyBadgeStatBoosts_B EQU $7105 ; 0F
DEF ItemUseNoEffect_B EQU $679d ; 03
DEF GainExperience_B EQU $79d6 ; 15
DEF GainedText_B   EQU $7c39 ; 15
DEF PrintStatsBox_B EQU $64a0 ; 04
DEF KitHudColor_B  EQU $48af ; 37 HUD の 状態異常の 色を つけ直す
DEF MED_DONE_HEALING EQU $5e5f ; 03 ItemUseMedicine.doneHealing
DEF MED_DONE       EQU $5ec3 ; 03 ItemUseMedicine.done
DEF MED_HEAL_HP    EQU $5c9b ; 03 ItemUseMedicine.healHP（A の すぐ うしろ）
DEF MED_HPBAR      EQU $5e4c ; 03 ItemUseMedicine.calculateHPBarCoords（B の すぐ うしろ）

; ---------------------------------------------------------------- ホームの 入口
SECTION "戦闘 直し 入口 a", ROM0[$0035]
; hl の 処理（バンク $23）を 呼んで、a = wPlayerMonNumber で もどる（EnemySendOut 用）
KitFar23PlayerMon:
	ld b, $23
	call Bankswitch_B
	ld a, [wPlayerMonNumber]
	ret
SECTION "戦闘 直し 入口 b", ROM0[$0061]
; hl の 処理（バンク $23）を 呼ぶ（旗・de・hl は 呼んだ 先の まま）
KitFar23:
	ld b, $23
	jp Bankswitch_B

; ---------------------------------------------------------------- 1) こおり → ほのお
SECTION "相性 こおり ほのお", ROMX[$67e0], BANK[$0f]
	db $19, $14, $05 ; ICE, FIRE, ×1/2（元: POISON, BUG, ×1）

; ---------------------------------------------------------------- 2) 相手の わざを 先に 決める
; MainInBattleLoop（0F:4268）の 0F:427B〜4286（元: call SaveScreenTilesToBuffer1 / xor a / ld [wFirstMonsNotOutYet], a /
;   ld a, [wPlayerBattleStatus2] / and $60）。KitPre が 同じ ことを して、旗を かえす（つぎの jr nz, .selectEnemyMove へ）。
SECTION "相手の わざ ターンの はじめ", ROMX[$427b], BANK[$0f]
	ld hl, KitPreSelectEnemyMove
	call KitFar23
	ds $4287 - @, 0
; .selectEnemyMove（0F:42D5〜42DE。元: call SelectEnemyMove / ld a, [wLinkState] / cp 4 / jr nz, .noLinkBattle）
SECTION "相手の わざ 通信の ときだけ", ROMX[$42d5], BANK[$0f]
	ld a, [wLinkState]
	cp LINK_BATTLING
	jr nz, @ + 2 + ($4317 - $42dc) ; .noLinkBattle
	call SelectEnemyMove_B
	assert @ == $42df

; ---------------------------------------------------------------- 3) 4) 道具で 治す（ItemUseMedicine）
; A: 状態異常を 治し、場に 出て いる ポケモン だった とき（03:5C86〜5C9A。元: 手持ちの 能力値を 写す・predef DoubleOrHalveSelectedStats）
SECTION "くすり A", ROMX[$5c86], BANK[$03]
	ld hl, KitMedStatusCured
KitMedEntry:
	call KitFar23
	jp c, MED_DONE_HEALING
	jp MED_DONE
KitMedEntryNoEffect:
	ld hl, KitMedNoEffect
	jr KitMedEntry
	ds MED_HEAL_HP - @, 0
; B: HP を 治す くすりで、場に 出て いる ポケモン だった とき（03:5E39〜5E4B。元: HP を 写す・かいふくのくすりなら 状態異常を 消す）
SECTION "くすり B", ROMX[$5e39], BANK[$03]
	push de
	ld d, h
	ld e, l ; 手持ちの HP
	ld hl, KitMedHPHealed
	call KitFar23
	pop de
	ds MED_HPBAR - @, 0
; C: こうかが ない（03:5E59。元: call ItemUseNoEffect / jp .done）
SECTION "くすり C", ROMX[$5e59], BANK[$03]
	jp KitMedEntryNoEffect
	ds MED_DONE_HEALING - @, 0

; 相手が 道具で 治した とき（AICureStatus の さいご 0E:6B24。元: res 0, [hl] / ret）
SECTION "相手の くすり さいご", ROMX[$6b24], BANK[$0e]
	jp KitAICure
SECTION "相手の くすり 新しい", ROMX[$7fc6], BANK[$0e]
KitAICure:
	res 0, [hl] ; BADLY_POISONED
	ld hl, wEnemyBattleStatus1_B
	res CONFUSED_B, [hl]
	ld a, 1
	ld [wCalculateWhoseStats], a
	ld b, $0f
	ld hl, CalculateModifiedStats_B
	jp Bankswitch_B

; ---------------------------------------------------------------- 5) 相手が 入れかえても 経験値
; StartBattle（0F:411A〜4127。元: xor a / ld [wPartyGainExpFlags], a / ld [wPartyFoughtCurrentEnemyFlags], a /
;   ld [wActionResultOrTookBattleTurn], a / inc a / ld [wFirstMonsNotOutYet], a）
SECTION "経験値 戦闘の はじめ", ROMX[$411a], BANK[$0f]
	ld hl, KitClearFought
	call KitFar23
	ds $4128 - @, 0
; EnemySendOut（0F:49F3〜49FA。元: ld hl, wPartyGainExpFlags / xor a / ld [hl], a / ld a, [wPlayerMonNumber]）
SECTION "経験値 相手が 引っこめる", ROMX[$49f3], BANK[$0f]
	ld hl, KitSaveFought
	call KitFar23PlayerMon
	ds $49fb - @, 0
; FaintEnemyPokemon.giveExpToMonsThatFought（0F:467C。元: ld hl, GainExperience / ld b, $15）
SECTION "経験値 戦った 手持ち みんな", ROMX[$467c], BANK[$0f]
	ld hl, KitGainExpFought
	ld b, $23

; ---------------------------------------------------------------- 6) がくしゅうそうちの 文
; GainExperience（15:7ABF。元: ld hl, GainedText / call PrintText）
SECTION "がくしゅうそうち 文 呼ぶ所", ROMX[$7abf], BANK[$15]
	call KitExpTextStub
	ds 3, 0
SECTION "がくしゅうそうち 文 入口", ROMX[$7ff2], BANK[$15]
KitExpTextStub:
	ld b, $23
	ld hl, KitExpSel
	call Bankswitch_B
	ret z ; もう 出した（または ここで 出した）
	jp PrintText_B ; hl = GainedText（バンク $15）

; ---------------------------------------------------------------- 7) レベルアップの 能力値の 箱の 色
; GainExperience（15:7B8B〜7B9A。元: ld d, 1 / callfar PrintStatsBox / call WaitForTextScrollButtonPress / call LoadScreenTilesFromBuffer1）
SECTION "レベルアップ 箱 呼ぶ所", ROMX[$7b8b], BANK[$15]
	ld hl, KitStatsBox
	call KitFar23
	ds $7b9b - @, 0

; ---------------------------------------------------------------- 8) 個数の 10ずつ
; DisplayChooseQuantityMenu の .waitForKeyPressLoop（ホーム 00:17A9〜17C1）
SECTION "個数 キー ホーム", ROM0[$17a9]
KitQtyLoopHome:
	ld hl, KitQtyKeys
	call KitFar23
	jr c, .ab
	jr z, KitQtyLoopHome ; なにも 押されて いない
	jr @ + 2 + ($17de - $17b5) ; 数が かわった（.handleNewQuantity）
.ab
	jp z, $1844 ; A
	jp $1846 ; B
	ds $17c2 - @, 0
; バンク $33 の 同じ 処理（33:5985〜599D）
SECTION "個数 キー バンク33", ROMX[$5985], BANK[$33]
KitQtyLoop33:
	ld hl, KitQtyKeys
	call KitFar23
	jr c, .ab
	jr z, KitQtyLoop33
	jr @ + 2 + ($59ba - $5991)
.ab
	jp z, $5a16
	jp $5a1b
	ds $599e - @, 0

; ================================================================ 本体（バンク $23）
SECTION "戦闘 直し 本体", ROMX[$4000], BANK[$23]

; 2) ターンの はじめ：画面を 残し、通信で なければ 相手の わざを 決める。旗 = wPlayerBattleStatus2 & $60
KitPreSelectEnemyMove:
	call SaveScreenTilesToBuffer1_B
	xor a
	ld [wFirstMonsNotOutYet], a
	ld a, [wLinkState]
	cp LINK_BATTLING
	jr z, .link
	ld b, $0f
	ld hl, SelectEnemyMove_B
	call Bankswitch_B
.link
	ld a, [wPlayerBattleStatus2_B]
	and $60 ; NEEDS_TO_RECHARGE・USING_RAGE
	ret

; 3) A: 状態異常を 治した（場に 出て いる）。carry で .doneHealing へ
KitMedStatusCured:
	ld a, [wIsInBattle_B]
	and a
	jr z, .done
	ld a, [wCurItem_B]
	cp FULL_HEAL_B
	call z, KitCurePlayerConfusion
	call KitRecalcPlayerStats
.done
	scf
	ret

; 3) B: de = 手持ちの HP（場に 出て いる）
KitMedHPHealed:
	ld h, d
	ld l, e
	ld a, [hli]
	ld [wBattleMonHP_B], a
	ld a, [hl]
	ld [wBattleMonHP_B + 1], a
	ld a, [wCurItem_B]
	cp FULL_RESTORE_B
	ret nz
	xor a
	ld [wBattleMonStatus_B], a
	ld hl, wPlayerBattleStatus3_B
	res 0, [hl] ; BADLY_POISONED
	ld a, [wIsInBattle_B]
	and a
	ret z
	call KitCurePlayerConfusion
	jp KitRecalcPlayerStats

; 4) C: こうかが ない。こんらん だけなら なんでもなおし・かいふくのくすりで 治す（carry で .doneHealing へ）
KitMedNoEffect:
	ld a, [wIsInBattle_B]
	and a
	jr z, .reallyNoEffect
	ld a, [wPlayerMonNumber]
	ld b, a
	ld a, [wUsedItemOnWhichPokemon]
	cp b
	jr nz, .reallyNoEffect
	ld a, [wPlayerBattleStatus1_B]
	bit CONFUSED_B, a
	jr z, .reallyNoEffect
	ld a, [wCurItem_B]
	cp FULL_HEAL_B
	jr z, .cureConfusion
	cp FULL_RESTORE_B
	jr nz, .reallyNoEffect
.cureConfusion
	ld a, FULL_HEAL_B ; 音と 文は なんでもなおし と 同じ（へらす 道具は 場所で 決まるので かわらない）
	ld [wCurItem_B], a
	call KitCurePlayerConfusion
	ld a, FULL_HEAL_MSG_B
	ld [wPartyMenuTypeOrMessageID], a
	scf
	ret
.reallyNoEffect
	ld b, $03
	ld hl, ItemUseNoEffect_B
	call Bankswitch_B
	and a
	ret

KitCurePlayerConfusion:
	ld hl, wPlayerBattleStatus1_B
	res CONFUSED_B, [hl]
	ret

; 場に 出て いる 自分の ポケモンの 能力値を、元の 能力値・段階・バッジから 計算しなおす（レベルアップの ときと 同じ）
KitRecalcPlayerStats:
	xor a
	ld [wCalculateWhoseStats], a
	ld b, $0f
	ld hl, CalculateModifiedStats_B
	call Bankswitch_B
	ld b, $0f
	ld hl, ApplyBadgeStatBoosts_B
	jp Bankswitch_B

; 5) 戦闘の はじめ：フラグを 消し、相手 6匹の「戦った 手持ち」の 記録を 0 に する（通信対戦では 使わない）
KitClearFought:
	xor a
	ld [wPartyGainExpFlags], a
	ld [wPartyFoughtCurrentEnemyFlags], a
	ld [wActionResultOrTookBattleTurn], a
	inc a
	ld [wFirstMonsNotOutYet], a
	ld a, [wLinkState]
	cp LINK_BATTLING
	ret z
	ld hl, wEnemyMon1_B + MON_OTID_B
	ld de, PARTYMON_LEN_B - 1
	ld b, 6
	xor a
.loop
	ld [hli], a
	ld [hl], a
	add hl, de
	dec b
	jr nz, .loop
	ret

; 5) 相手が 今の ポケモンを 引っこめる（入れかえ・たおれた）：その ポケモンと 戦った 手持ちを 残してから、元どおり フラグを 消す
KitSaveFought:
	call KitFoughtPtr
	jr nc, .clear
	ld a, [wPartyGainExpFlags]
	or [hl]
	ld [hli], a
	ld a, [wPartyFoughtCurrentEnemyFlags]
	or [hl]
	ld [hl], a
.clear
	xor a
	ld [wPartyGainExpFlags], a
	ret

; 5) 相手の ポケモンが たおれた：前に 戦った 手持ちも 経験値を もらう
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
	ld hl, GainExperience_B
	jp Bankswitch_B

; トレーナー戦（通信で ない）なら carry、hl = 今の 相手の ポケモンの「戦った 手持ち」
KitFoughtPtr:
	ld a, [wLinkState]
	cp LINK_BATTLING
	jr z, .no
	ld a, [wIsInBattle_B]
	cp 2
	jr nz, .no
	ld a, [wEnemyMonPartyPos]
	cp 6
	jr nc, .no
	ld hl, wEnemyMon1_B + MON_OTID_B
	ld bc, PARTYMON_LEN_B
	call AddNTimes_B
	scf
	ret
.no
	and a
	ret

; 6) wBoostExpByExpAll: 0 = 戦った ポケモンの 分、1 = がくしゅうそうちの 分（まだ 出して いない）、2 = がくしゅうそうちの 分（もう 出した）
;    nz で もどれば hl = GainedText（バンク $15 で 出す）。z なら 出さない（1 の ときは ここで まとめた 文を 出す）
KitExpSel:
	ld a, [wBoostExpByExpAll]
	and a
	jr nz, .expAll
	ld hl, GainedText_B
	or 1
	ret
.expAll
	cp 1
	jr nz, .skip
	inc a
	ld [wBoostExpByExpAll], a
	ld hl, KitExpAllText
	call PrintText_B
.skip
	xor a
	ret
; GainedText ＋ WithExpAllText ＋ ExpPointsText（15:7C39・7C54・7C6C）を まとめて、「〇〇は」を「〇〇たちは」に した もの
KitExpAllText:
	db $01
	dw $cd68 ; wNameBuffer
	db $00, "たちは@"
	db $00, $7f, $26, $b8, $bc, $e1, $b3, $bf, $b3, $c1, $33, $50 ; 「　がくしゅうそうちで」
	db $00, $4f, $50
	db $09
	dw $cf45 ; wExpAmountGained
	db $24
	db $00, $7f, $b9, $b2, $b9, $de, $c1, $dd, $7f, $d3, $d7, $df, $c0, $e7, $58 ; 「　けいけんちを　もらった！」

; 7) 能力値の 箱 → HUD の 色を つけ直す → 待つ → もどす → HUD の 色を つけ直す
KitStatsBox:
	ld d, 1 ; LEVEL_UP_STATS_BOX
	ld b, $04
	ld hl, PrintStatsBox_B
	call Bankswitch_B
	call KitHudColor
	call WaitForTextScrollButtonPress_B
	call LoadScreenTilesFromBuffer1_B
KitHudColor:
	ld b, $37
	ld hl, KitHudColor_B
	jp Bankswitch_B

; 8) 答え: A = carry・zero、B = carry・nonzero、数が かわった = nc・nonzero、なにも ない = nc・zero
KitQtyKeys:
	call JoypadLowSensitivity_B
	ldh a, [hJoyPressed_B]
	bit 0, a
	jr nz, .a
	bit 1, a
	jr nz, .b
	ld hl, wItemQuantity_B
	bit 6, a
	jr nz, .up
	bit 7, a
	jr nz, .down
	bit 4, a
	jr nz, .right
	bit 5, a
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
.up ; ＋1（いちばん 多い 数を こえたら 1）
	ld a, [wMaxItemQuantity_B]
	ld b, a
	ld a, [hl]
	cp b
	jr c, .inc
	xor a
.inc
	inc a
	jr .store
.down ; −1（0 に なったら いちばん 多い 数）
	ld a, [hl]
	dec a
	jr nz, .store
	ld a, [wMaxItemQuantity_B]
	jr .store
.right ; ＋10（いちばん 多い 数で とまる）
	ld a, [wMaxItemQuantity_B]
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
.left ; −10（1 で とまる）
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
