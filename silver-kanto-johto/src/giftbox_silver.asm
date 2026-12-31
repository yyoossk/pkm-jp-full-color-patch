; Phase 149: gift Pokémon / eggs to the box when the party is full (銀：phases/phase_zzzzzzzzzzzzzzzzzzzz_k149.py)
; -D GB_BASE (bank GB_BANK), -D GB47_BASE (bank $C7); texts placed by the script: -D GB_EggSentText, -D GB47_FullText

DEF wScriptVar         EQU $D165
DEF wPartyCount        EQU $D9E8
DEF wPartySpecies      EQU $D9E9
DEF wPartyMons         EQU $D9F0
DEF wPartyMonOTs       EQU $DB10
DEF wPartyMonNicknames EQU $DB34
DEF wEggMonNickname    EQU $DC30
DEF wEggMonOT          EQU $DC36
DEF wEggMon            EQU $DC3C
; wOTPartyCount ($DCC6) and wOTPartyMon1/2 ($DCCE-): only used in battles and links
DEF wGBMark            EQU $DCC6
DEF wGBTemp            EQU $DCCE          ; 48 struct, 6 OT, 6 nickname, 1 species
DEF wGBArg             EQU $DD0B          ; 8 bytes
DEF sBoxCount          EQU $AD10
DEF sBoxSpecies        EQU $AD11
DEF sBoxMons           EQU $AD30
DEF sBoxMonOTs         EQU $B0F0
DEF sBoxMonNicknames   EQU $B1A4
DEF OpenSRAM           EQU $309D
DEF CloseSRAM          EQU $30AD
DEF CopyBytes          EQU $30D6
DEF AddNTimes          EQU $315F
DEF EGG                EQU $FD
DEF PARTY_LENGTH       EQU 6
DEF MONS_PER_BOX       EQU 30
DEF PARTYMON_LEN       EQU 48
DEF BOXMON_LEN         EQU 32
DEF NAME_LEN           EQU 6
DEF SLOT6              EQU PARTY_LENGTH - 1

DEF PrintText          EQU $0F30
DEF DelayFrames        EQU $033C

SECTION "giftbox", ROMX[GB_BASE], BANK[GB_BANK]

; wScriptVar = 1 when the party and the box are both full
GB_Full::
	xor a
	ld [wScriptVar], a
	ld a, [wPartyCount]
	cp PARTY_LENGTH
	ret c
	call GB_BoxCount
	cp MONS_PER_BOX
	ret c
	ld a, 1
	ld [wScriptVar], a
	ret

; wScriptVar = 1 when the party and the box have room for 3 more (Prof. Elm gives all three starters)
GB_Room3::
	call GB_BoxCount
	ld b, a
	ld a, MONS_PER_BOX
	sub b
	ld b, a
	ld a, [wPartyCount]
	ld c, a
	ld a, PARTY_LENGTH
	sub c
	add b
	cp 3
	ld a, 0
	jr c, .set
	inc a
.set
	ld [wScriptVar], a
	ret

; a = sBoxCount
GB_BoxCount:
	push bc
	ld a, 1
	call OpenSRAM
	ld a, [sBoxCount]
	ld b, a
	call CloseSRAM
	ld a, b
	pop bc
	ret

; the Togepi egg: before giveegg, a full party lends its 6th Pokémon to wGBTemp (the egg goes to slot 6)
GB_EggPrep::
	xor a
	ld [wGBMark], a
	ld a, [wPartyCount]
	cp PARTY_LENGTH
	ret c
	ld hl, wPartyMons + SLOT6 * PARTYMON_LEN
	ld de, wGBTemp
	ld bc, PARTYMON_LEN
	call CopyBytes
	ld hl, wPartyMonOTs + SLOT6 * NAME_LEN
	ld de, wGBTemp + PARTYMON_LEN
	ld bc, NAME_LEN
	call CopyBytes
	ld hl, wPartyMonNicknames + SLOT6 * NAME_LEN
	ld de, wGBTemp + PARTYMON_LEN + NAME_LEN
	ld bc, NAME_LEN
	call CopyBytes
	ld a, [wPartySpecies + SLOT6]
	ld [wGBTemp + PARTYMON_LEN + 2 * NAME_LEN], a
	ld a, $FF
	ld [wPartySpecies + SLOT6], a
	ld a, SLOT6
	ld [wPartyCount], a
	ld a, $A5
	ld [wGBMark], a
	ret

; after giveegg: the egg in slot 6 goes to the box, the 6th Pokémon comes back; wScriptVar = 1 (sent to the box)
GB_EggPost::
	xor a
	ld [wScriptVar], a
	ld a, [wGBMark]
	cp $A5
	ret nz
	xor a
	ld [wGBMark], a
	ld a, [wPartyCount]
	cp PARTY_LENGTH
	jr c, .back
	ld hl, wPartyMons + SLOT6 * PARTYMON_LEN
	ld de, wPartyMonNicknames + SLOT6 * NAME_LEN
	ld bc, wPartyMonOTs + SLOT6 * NAME_LEN
	ld a, [wPartySpecies + SLOT6]
	call GB_BoxAppend
	ld a, 1
	ld [wScriptVar], a
.back
	ld hl, wGBTemp
	ld de, wPartyMons + SLOT6 * PARTYMON_LEN
	ld bc, PARTYMON_LEN
	call CopyBytes
	ld hl, wGBTemp + PARTYMON_LEN
	ld de, wPartyMonOTs + SLOT6 * NAME_LEN
	ld bc, NAME_LEN
	call CopyBytes
	ld hl, wGBTemp + PARTYMON_LEN + NAME_LEN
	ld de, wPartyMonNicknames + SLOT6 * NAME_LEN
	ld bc, NAME_LEN
	call CopyBytes
	ld a, [wGBTemp + PARTYMON_LEN + 2 * NAME_LEN]
	ld [wPartySpecies + SLOT6], a
	ld a, $FF
	ld [wPartySpecies + PARTY_LENGTH], a
	ld a, PARTY_LENGTH
	ld [wPartyCount], a
	ret

; the box's next slot <- a species, hl struct (32 bytes), de nickname, bc OT
GB_BoxAppend:
	ld [wGBArg], a
	ld a, l
	ld [wGBArg + 1], a
	ld a, h
	ld [wGBArg + 2], a
	ld a, e
	ld [wGBArg + 3], a
	ld a, d
	ld [wGBArg + 4], a
	ld a, c
	ld [wGBArg + 5], a
	ld a, b
	ld [wGBArg + 6], a
	ld a, 1
	call OpenSRAM
	ld a, [sBoxCount]
	ld [wGBArg + 7], a
	ld c, a
	ld b, 0
	ld hl, sBoxSpecies
	add hl, bc
	ld a, [wGBArg]
	ld [hli], a
	ld [hl], $FF
	ld hl, sBoxMons
	ld bc, BOXMON_LEN
	ld a, [wGBArg + 7]
	call AddNTimes
	ld d, h
	ld e, l
	ld a, [wGBArg + 1]
	ld l, a
	ld a, [wGBArg + 2]
	ld h, a
	ld bc, BOXMON_LEN
	call CopyBytes
	ld hl, sBoxMonOTs
	ld bc, NAME_LEN
	ld a, [wGBArg + 7]
	call AddNTimes
	ld d, h
	ld e, l
	ld a, [wGBArg + 5]
	ld l, a
	ld a, [wGBArg + 6]
	ld h, a
	ld bc, NAME_LEN
	call CopyBytes
	ld hl, sBoxMonNicknames
	ld bc, NAME_LEN
	ld a, [wGBArg + 7]
	call AddNTimes
	ld d, h
	ld e, l
	ld a, [wGBArg + 3]
	ld l, a
	ld a, [wGBArg + 4]
	ld h, a
	ld bc, NAME_LEN
	call CopyBytes
	ld hl, sBoxCount
	inc [hl]
	jp CloseSRAM

; the Day-Care egg (farcalled from 05:71D0 in place of "party full? / call DayCare_GiveEgg"): carry = no room
GB_DayCareGive::
	xor a
	ld [wGBMark], a
	ld a, [wPartyCount]
	cp PARTY_LENGTH
	jr nc, .full
	ld a, $05
	ld hl, $72CA                ; DayCare_GiveEgg
	rst $08
	and a
	ret
.full
	call GB_BoxCount
	cp MONS_PER_BOX
	ccf
	ret c
	ld hl, wEggMon
	ld de, wEggMonNickname
	ld bc, wEggMonOT
	ld a, EGG
	call GB_BoxAppend
	ld a, $A6
	ld [wGBMark], a
	and a
	ret

; farcalled from 05:71EE in place of "ld c, 120 / call DelayFrames / ld hl, TakeGoodCareOfEggText"
GB_DayCareMsg::
	ld c, 120
	call DelayFrames
	ld a, [wGBMark]
	cp $A6
	jr nz, .done
	xor a
	ld [wGBMark], a
	ld hl, GB_EggSentText
	call PrintText
.done
	ld hl, $728B                ; TakeGoodCareOfEggText
	ret

; callasm: 「タマゴは マサキの ところへ てんそうされた！」
GB_PrintEggSent::
	ld hl, GB_EggSentText
	jp PrintText

GB_End::


SECTION "giftbox 47", ROMX[GB47_BASE], BANK[$C7]
; phases 57 / 58: the MOD's "givepoke result" routine (C7:736C / C7:75FC) jumps here:
; wScriptVar 0 / 1 (party / box) -> 1, 2 (no room: 「てもちも ボックスも いっぱいで うけとれない！」) -> 0
GB47_Given::
	ld a, [wScriptVar]
	cp 2
	jr z, .fail
	ld a, 1
	ld [wScriptVar], a
	ret
.fail
	ld hl, GB47_FullText
	call PrintText
	xor a
	ld [wScriptVar], a
	ret

GB47_End::
