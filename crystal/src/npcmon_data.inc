; 人の ポケモン（マップの ポケモンの 絵の 人）を 連れ歩きの アイコンに する 表（tools/npcmon_gen.py が pokecrystal の maps の object_event から 作る）
; NpcMonTable：スプライト, x＋4, y＋4, 絵の 番号（NpcMonSlots の 何番め。NPCMON_SPRITE＋番号 が 新しい スプライト）
NpcMonTable:
	db $96,  9,  9,  0 ; BlackthornDragonSpeechHouse DRATINI
	db $8d, 31, 15,  1 ; CeladonCity POLIWRATH
	db $82,  6, 10,  2 ; CeladonMansion1F MEOWTH
	db $8f,  7,  8,  3 ; CeladonMansion1F CLEFAIRY
	db $82,  8,  8,  4 ; CeladonMansion1F NIDORAN_F
	db $8c,  7,  9,  5 ; CeruleanPoliceStation DIGLETT
	db $9d,  9,  6,  6 ; CeruleanTradeSpeechHouse KANGASKHAN
	db $87,  9, 10,  7 ; CeruleanTradeSpeechHouse ZUBAT
	db $9e,  9, 10,  8 ; CharcoalKiln FARFETCH_D
	db $8f, 10, 10,  9 ; CopycatsHouse1F BLISSEY
	db $9e, 10,  8, 10 ; CopycatsHouse2F DODRIO
	db $9d, 10, 12, 11 ; DanceTheater RHYDON
	db $9a, 11, 11, 12 ; GoldenrodDeptStoreB1F MACHOKE
	db $91,  4, 13, 13 ; IndigoPlateauPokecenter1F ABRA
	db $a0, 22, 26, 14 ; LakeOfRage GYARADOS
	db $4f,  7, 10, 15 ; MahoganyMart1F DRAGONITE
	db $9d, 11,  8, 16 ; MrFujisHouse PSYDUCK
	db $82,  9,  9, 17 ; MrFujisHouse NIDORINO
	db $9e,  5,  7, 18 ; MrFujisHouse PIDGEY
	db $82, 30, 44, 19 ; NationalPark PERSIAN
	db $9d, 10,  8, 11 ; OlivineHouseBeta RHYDON
	db $82,  8,  9, 20 ; PewterNidoranSpeechHouse NIDORAN_M
	db $94,  5,  7, 21 ; PewterPokecenter1F JIGGLYPUFF
	db $85, 11,  7, 22 ; PokemonFanClub BAYLEEF
	db $94, 16,  5, 21 ; RadioTower2F JIGGLYPUFF
	db $82, 16, 11,  2 ; RadioTower4F MEOWTH
	db $9e, 10,  9, 23 ; Route28SteelWingHouse FEAROW
	db $8b, 13,  8, 24 ; Route34IlexForestGate BUTTERFREE
	db $99,  7, 16, 25 ; Route39 MILTANK
	db $99, 10, 15, 25 ; Route39 MILTANK
	db $99,  8, 19, 25 ; Route39 MILTANK
	db $99, 12, 17, 25 ; Route39 MILTANK
	db $99,  7,  7, 25 ; Route39Barn MILTANK
	db $4f, 13, 17, 15 ; TeamRocketBaseB2F DRAGONITE
	db $9b, 11,  9, 26 ; TeamRocketBaseB2F ELECTRODE
	db $9b, 11, 11, 26 ; TeamRocketBaseB2F ELECTRODE
	db $9b, 11, 13, 26 ; TeamRocketBaseB2F ELECTRODE
	db $9b, 26,  9, 26 ; TeamRocketBaseB2F ELECTRODE
	db $9b, 26, 11, 26 ; TeamRocketBaseB2F ELECTRODE
	db $9b, 26, 13, 26 ; TeamRocketBaseB2F ELECTRODE
	db $9e, 11,  6, 27 ; TeamRocketBaseB3F MURKROW
	db $a2, 13,  9, 28 ; TinTowerRoof HO_OH
	db $53, 15, 35, 29 ; UnionCaveB2F LAPRAS
	db $9a, 30, 11, 30 ; VermilionCity MACHOP
	db $9e,  9,  6, 31 ; ViridianNicknameSpeechHouse SPEAROW
	db $82, 10,  7, 32 ; ViridianNicknameSpeechHouse RATTATA
	db $a1, 13,  9, 33 ; WhirlIslandLugiaChamber LUGIA
	db 0
; NpcMonSlots：種類, 色（PAL_OW_*。FollowerPals の 上4ビット、赤い ギャラドスは 色ちがいの 色）
NpcMonSlots:
	db 147, 1 ; DRATINI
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
	db 149, 0 ; DRAGONITE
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
	db 131, 1 ; LAPRAS
	db  66, 3 ; MACHOP
	db  21, 3 ; SPEAROW
	db  19, 4 ; RATTATA
	db 249, 1 ; LUGIA
DEF NPCMON_COUNT EQU 34
