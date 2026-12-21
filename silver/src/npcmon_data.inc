; 人の ポケモン（マップの ポケモンの 絵の 人）を 連れ歩きの アイコンに する 表（tools/npcmon_gen.py が pokegold の maps の object_event から 作る）
; NpcMonTable：スプライト, x＋4, y＋4, 絵の 番号（NpcMonSlots の 何番め。NPCMON_SPRITE＋番号 が 新しい スプライト）
NpcMonTable:
	db $96,  9,  9,  0 ; BlackthornDragonSpeechHouse DRATINI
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
	db $9d, 11,  8, 18 ; MrFujisHouse PSYDUCK
	db $82,  9,  9, 19 ; MrFujisHouse NIDORINO
	db $9e,  5,  7, 20 ; MrFujisHouse PIDGEY
	db $82, 30, 44, 21 ; NationalPark PERSIAN
	db $9d, 10,  8, 14 ; OlivineHouseBeta RHYDON
	db $82,  8,  9, 22 ; PewterNidoranSpeechHouse NIDORAN_M
	db $94,  5,  7, 23 ; PewterPokecenter1F JIGGLYPUFF
	db $85, 11,  7, 24 ; PokemonFanClub BAYLEEF
	db $94, 16,  5, 23 ; RadioTower2F JIGGLYPUFF
	db $82, 16, 11,  5 ; RadioTower4F MEOWTH
	db $9e, 10,  9, 25 ; Route28SteelWingHouse FEAROW
	db $8b, 13,  8, 26 ; Route34IlexForestGate BUTTERFREE
	db $99,  7, 16, 27 ; Route39 MILTANK
	db $99, 10, 15, 27 ; Route39 MILTANK
	db $99,  8, 19, 27 ; Route39 MILTANK
	db $99, 12, 17, 27 ; Route39 MILTANK
	db $99,  7,  7, 27 ; Route39Barn MILTANK
	db $9b, 11,  9, 28 ; TeamRocketBaseB2F ELECTRODE
	db $9b, 11, 11, 28 ; TeamRocketBaseB2F ELECTRODE
	db $9b, 11, 13, 28 ; TeamRocketBaseB2F ELECTRODE
	db $9b, 26,  9, 28 ; TeamRocketBaseB2F ELECTRODE
	db $9b, 26, 11, 28 ; TeamRocketBaseB2F ELECTRODE
	db $9b, 26, 13, 28 ; TeamRocketBaseB2F ELECTRODE
	db $9e, 11,  6, 29 ; TeamRocketBaseB3F MURKROW
	db $a2, 13,  9, 30 ; TinTowerRoof HO_OH
	db $9a, 30, 11, 31 ; VermilionCity MACHOP
	db $9e,  9,  6, 32 ; ViridianNicknameSpeechHouse SPEAROW
	db $82, 10,  7, 33 ; ViridianNicknameSpeechHouse RATTATA
	db $a1, 13,  9, 34 ; WhirlIslandLugiaChamber LUGIA
	db 0
; NpcMonSlots：種類, 色（PAL_OW_*。FollowerPals の 上4ビット、赤い ギャラドスは 色ちがいの 色）
NpcMonSlots:
	db 147, 1 ; DRATINI
	db 243, 4 ; RAIKOU
	db 244, 0 ; ENTEI
	db 245, 1 ; SUICUNE
	db  62, 1 ; POLIWRATH
	db  52, 3 ; MEOWTH
	db  35, 3 ; CLEFAIRY
	db  29, 1 ; NIDORAN_F
	db  50, 3 ; DIGLETT
	db 115, 3 ; KANGASKHAN
	db  41, 1 ; ZUBAT
	db  83, 3 ; FARFETCH_D
	db 242, 0 ; BLISSEY
	db  85, 3 ; DODRIO
	db 112, 3 ; RHYDON
	db  67, 3 ; MACHOKE
	db  63, 3 ; ABRA
	db 130, 0 ; GYARADOS
	db  54, 3 ; PSYDUCK
	db  33, 4 ; NIDORINO
	db  16, 3 ; PIDGEY
	db  53, 3 ; PERSIAN
	db  32, 4 ; NIDORAN_M
	db  39, 0 ; JIGGLYPUFF
	db 153, 2 ; BAYLEEF
	db  22, 3 ; FEAROW
	db  12, 1 ; BUTTERFREE
	db 241, 0 ; MILTANK
	db 101, 0 ; ELECTRODE
	db 198, 1 ; MURKROW
	db 250, 0 ; HO_OH
	db  66, 3 ; MACHOP
	db  21, 3 ; SPEAROW
	db  19, 4 ; RATTATA
	db 249, 1 ; LUGIA
DEF NPCMON_COUNT EQU 35
