; full_kin_60 用の場所の表（Ver.2.32 の中で、変更を当てる場所）
DEF Bankswitch EQU $3595        ; バンクを切りかえて hl を呼ぶ処理
DEF HAS_KIT_HUD EQU 1           ; 戦闘の HUD にキットの呼び出しがある
DEF HAS_PLACE_SIGN EQU 1        ; 場所の名前の看板がある
DEF Predef EQU $3DFB
DEF DelayFrames EQU $36DF
DEF JoypadLowSensitivity EQU $37D7
DEF GetItemName EQU $2F85
DEF PrintNumber EQU $3BEB
DEF HAS_FOLLOW EQU 1           ; 連れ歩き（金銀グラフィックの完全版・151匹そろう版）
DEF HandleMenuInput_ EQU $3A68
DEF PlaceUnfilledArrowMenuCursor EQU $3B78
DEF RemovePokemonStub EQU $38C5
DEF DisplayTextID EQU $289D
DEF FwTalkHookAddr EQU $3F88
DEF PrintText EQU $3BD5
DEF YesNoChoice EQU $35AB
DEF GiveItem EQU $3DBC
DEF HAS_MOVE_RELEARN EQU 1     ; わざを思い出させてくれる人がいる
DEF ListMenuGetNameAddr EQU $2CAE ; リストメニューで A：「ld a, 1 / ld [$D094], a / call GetName」
DEF GetName EQU $3711
DEF HAS_TM_MART EQU 1          ; 殿堂入りのあと、わざマシンの店で一回切りのわざマシンも売る
DEF HAS_CHANGEBOX_FIX EQU 1     ; STARTボタンの「パソコン」でボックスをかえたあとのフリーズの直し
DEF RestoreMapTextPointer EQU $3E93
DEF SetMapTextPointer EQU $3E9D
DEF TextPredefs EQU $3EB0
DEF ChangeBoxRedrawBank EQU $03  ; ChangeBox の最後に jp していた所
DEF ChangeBoxRedraw EQU $7FB3
DEF HAS_PC_ITEM_DESC EQU 1      ; パソコンの「どうぐを ひきだす」で道具の説明を出す
DEF HandleMenuInputW EQU $3A64  ; HandleMenuInput（入口）
DEF HAS_HEAL_OPT EQU 1         ; 回復のあと下を向く・せっていで回復のアニメーションをとばす
DEF Delay3 EQU $3D63
DEF PlaceMenuCursor EQU $3B22
DEF OptCursorX EQU $3B85       ; せってい：左右でカーソルの X をかえたあと
DEF HAS_KIT400 EQU 1         ; ピカチュウ Ver.4.00 のキット（戦闘の直し・個数の10ずつ・町のポケモンの絵）。scripts/find_kit400.py でさがした番地
DEF SaveScreenTilesToBuffer1 EQU $36BF
DEF WaitForTextScrollButtonPress EQU $380B
DEF LoadScreenTilesFromBuffer1 EQU $36CB
DEF AddNTimes EQU $3A2D
DEF CopyData EQU $1764
DEF FarCopyData2 EQU $1835
DEF CopyVideoData EQU $1886
DEF QtyLoop EQU $2D4A
DEF QtyA EQU $2DE5
DEF QtyB EQU $2DE7
DEF QtyNew EQU $2D7F
DEF IMSFar0 EQU $08CD
DEF IMSFar1 EQU $1297
DEF IMSFar2 EQU $3DA5
DEF IMSText EQU $2988
DEF MED_OFS EQU $0000
DEF ItemUseNoEffect EQU $67D8
