"""はじめから → オーキドの 話 → 名前 → 自分の 部屋 で 歩ける ところ まで A を 押して 進め、qa/room.st を 作る。
   python3 qa/mkroom.py t.gbc   （silver/ の 中で。できた ROM なら どれでも よい）
   名前は 「アアアアア」 に なる（テストでは lib.setup が ゴールド に 書きかえる）。"""
import os, sys
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
from lib import GR, ROOM
g = GR(sys.argv[1])
g.wait(600)
for i in range(1500):
    if g.peek(0xd9c6, 2) == [24, 7] and g.peek(0xd151)[0] == 0:   # PLAYERS_HOUSE_2F、スクリプトが おわった
        g.wait(120); break
    g.press('A' if i % 3 else 'S', 4, 16)
else:
    sys.exit('部屋まで 進めませんでした')
g.save_state(ROOM); print('できた:', ROOM, g.peek(0xd9c6, 4)); g.close()
