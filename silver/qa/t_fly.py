"""そらをとぶ の アイコンの 色と 透け（Ver.1.8.1）。python3 qa/t_fly.py <rom> <しるし> <種類> [色ちがい]
   ヨシノシティの 外で 1匹めを その ポケモン（わざ そらをとぶ）に して、メニューから そらをとぶ → ワカバタウンへ。録画 /tmp/fly_<しるし>.rgb"""
from lib import *
import sys
sys.path.insert(0, os.path.join(HARNESS, 'python'))
from gbtools import unique_sheet
rom, tag, sp = sys.argv[1], sys.argv[2], int(sys.argv[3])
shiny = len(sys.argv) > 4
g = start(rom); go(g, 26, 3, 2); g.wait(60)
g.poke(0xd9e9, sp); g.poke(0xd9f0, sp); g.pokes(0xd9f0 + 2, [19, 0, 0, 0])      # そらをとぶ だけ
if shiny: g.pokes(0xd9f0 + 0x15, [0xaa, 0xaa])                               # 色ちがいの 個体値
g.pokes(0xd56f, [0xff, 0xff]); g.pokes(0xd9b4, [0xff] * 4)                   # バッジ・行った 町
g.wait(30)
g.press('S', 4, 40)                                   # メニューの 1つめ ＝ ポケモン（ずかん なし）
g.press('A', 4, 80); g.press('A', 4, 40); g.press('A', 4, 80)   # 1匹め → そらをとぶ → 地図
g.rec(f'/tmp/fly_{tag}'); g.press('A', 4, 10)
g.wait(int(os.environ.get("FLYWAIT", "420"))); g.stop()
print('map', g.peek(0xd9c6, 2)); g.close()
unique_sheet(f'/tmp/fly_{tag}.rgb', f'/tmp/fly_{tag}.png', cols=12)
