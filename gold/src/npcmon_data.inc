; 人の ポケモン（マップの ポケモンの 絵の 人）を 連れ歩きの アイコンに する 表（tools/npcmon_gen.py が pokegold の maps の object_event から 作る）
; NpcMonTable：スプライト, x＋4, y＋4, 絵の 番号（NpcMonSlots の 何番め。NPCMON_SPRITE＋番号 が 新しい スプライト）
NpcMonTable:
	db $96,  9,  9,  0 ; BlackthornDragonSpeechHouse DRATINI
	db $82, 14,  7,  1 ; BurnedTowerB1F RAIKOU
	db $82, 12,  8,  2 ; BurnedTowerB1F ENTEI
	db $82, 11,  6,  3 ; BurnedTowerB1F SUICUNE
	db $82, 14,  7,  1 ; BurnedTowerB1F RAIKOU
	db $82, 12,  8,  2 ; BurnedTowerB1F ENTEI
	db $82, 11,  6,  3 ; BurnedTowerB1F SUICUNE
	db $8d, 31, 15,  4 ; CeladonCity POLIWRATH
	db $82,  6, 10,  5 ; CeladonMansion1F MEOWTH
	db $8f,  7,  8,  6 ; CeladonMansion1F CLEFAIRY
	db $82,  8,  8,  7 ; CeladonMansion1F NIDORAN_F
	db $8c,  7,  9,  8 ; CeruleanPoliceStation DIGLETT
	db $9d,  9,  6,  9 ; CeruleanTradeSpeechHouse KANGASKHAN
	db $87,  9, 10, 10 ; CeruleanTradeSpeechHouse ZUBAT
	db $9e,  9, 10, 11 ; CharcoalKiln FARFETCH_D
	db $8f, 10, 10, 12 ; CopycatsHouse1F BLISSEY
	db $9e, 10,  8, 13 ; CopycatsHouse2F DODRIO
	db $9d, 10, 12, 14 ; DanceTheater RHYDON
	db $9a, 11, 11, 15 ; GoldenrodDeptStoreB1F MACHOKE
	db $91,  4, 13, 16 ; IndigoPlateauPokecenter1F ABRA
	db $a0, 22, 26, 17 ; LakeOfRage GYARADOS
	db $4f,  7, 10, 18 ; MahoganyMart1F DRAGONITE
	db $9d, 11,  8, 19 ; MrFujisHouse PSYDUCK
	db $82,  9,  9, 20 ; MrFujisHouse NIDORINO
	db $9e,  5,  7, 21 ; MrFujisHouse PIDGEY
	db $82, 30, 44, 22 ; NationalPark PERSIAN
	db $9d, 10,  8, 14 ; OlivineHouseBeta RHYDON
	db $82,  8,  9, 23 ; PewterNidoranSpeechHouse NIDORAN_M
	db $94,  5,  7, 24 ; PewterPokecenter1F JIGGLYPUFF
	db $85, 11,  7, 25 ; PokemonFanClub BAYLEEF
	db $94, 16,  5, 24 ; RadioTower2F JIGGLYPUFF
	db $82, 16, 11,  5 ; RadioTower4F MEOWTH
	db $9e, 10,  9, 26 ; Route28SteelWingHouse FEAROW
	db $8b, 13,  8, 27 ; Route34IlexForestGate BUTTERFREE
	db $99,  7, 16, 28 ; Route39 MILTANK
	db $99, 10, 15, 28 ; Route39 MILTANK
	db $99,  8, 19, 28 ; Route39 MILTANK
	db $99, 12, 17, 28 ; Route39 MILTANK
	db $99,  7,  7, 28 ; Route39Barn MILTANK
	db $4f, 13, 17, 18 ; TeamRocketBaseB2F DRAGONITE
	db $9b, 11,  9, 29 ; TeamRocketBaseB2F ELECTRODE
	db $9b, 11, 11, 29 ; TeamRocketBaseB2F ELECTRODE
	db $9b, 11, 13, 29 ; TeamRocketBaseB2F ELECTRODE
	db $9b, 26,  9, 29 ; TeamRocketBaseB2F ELECTRODE
	db $9b, 26, 11, 29 ; TeamRocketBaseB2F ELECTRODE
	db $9b, 26, 13, 29 ; TeamRocketBaseB2F ELECTRODE
	db $9e, 11,  6, 30 ; TeamRocketBaseB3F MURKROW
	db $a2, 13,  9, 31 ; TinTowerRoof HO_OH
	db $53, 15, 35, 32 ; UnionCaveB2F LAPRAS
	db $9a, 30, 11, 33 ; VermilionCity MACHOP
	db $9e,  9,  6, 34 ; ViridianNicknameSpeechHouse SPEAROW
	db $82, 10,  7, 35 ; ViridianNicknameSpeechHouse RATTATA
	db $a1, 13,  9, 36 ; WhirlIslandLugiaChamber LUGIA
	db 0
; NpcMonSlots：種類, 色（PAL_OW_*。FollowerPals の 上4ビット、赤い ギャラドスは 色ちがいの 色）
NpcMonSlots:
	db 147, $01 ; DRATINI
	db 243, $04 ; RAIKOU
	db 244, $00 ; ENTEI
	db 245, $01 ; SUICUNE
	db  62, $01 ; POLIWRATH
	db  52, $03 ; MEOWTH
	db  35, $03 ; CLEFAIRY
	db  29, $01 ; NIDORAN_F
	db  50, $03 ; DIGLETT
	db 115, $03 ; KANGASKHAN
	db  41, $01 ; ZUBAT
	db  83, $03 ; FARFETCH_D
	db 242, $00 ; BLISSEY
	db  85, $03 ; DODRIO
	db 112, $03 ; RHYDON
	db  67, $03 ; MACHOKE
	db  63, $03 ; ABRA
	db 130, $00 ; GYARADOS
	db 149, $00 ; DRAGONITE
	db  54, $03 ; PSYDUCK
	db  33, $04 ; NIDORINO
	db  16, $03 ; PIDGEY
	db  53, $03 ; PERSIAN
	db  32, $04 ; NIDORAN_M
	db  39, $00 ; JIGGLYPUFF
	db 153, $02 ; BAYLEEF
	db  22, $03 ; FEAROW
	db  12, $01 ; BUTTERFREE
	db 241, $00 ; MILTANK
	db 101, $00 ; ELECTRODE
	db 198, $01 ; MURKROW
	db 250, $00 ; HO_OH
	db 131, $01 ; LAPRAS
	db  66, $03 ; MACHOP
	db  21, $03 ; SPEAROW
	db  19, $04 ; RATTATA
	db 249, $01 ; LUGIA
DEF NPCMON_COUNT EQU 37
