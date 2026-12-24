; テスト用（env/test/crystal/mktest.py）：スタートメニューの パソコンで $7c:$7800 の スクリプトを 動かす（中身は テストの とき 書きかえる）
SECTION "test script", ROMX[$7800], BANK[$7c]
	db $90
	ds 255, $90
