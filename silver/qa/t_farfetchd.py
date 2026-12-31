"""カモネギを 連れ歩いて 4方向（Ver.1.8.1 の 色の 直し）。python3 qa/t_farfetchd.py <rom> <しるし>"""
from lib import *
import sys
rom, tag = sys.argv[1:3]
g = start(rom); go(g, 26, 3, 2); g.wait(30)
g.poke(0xd9e9, 83); g.poke(0xd9f0, 83)
for k in 'D': step(g, k)        # 連れ歩きを 読みなおす
g.press('S', 4, 40); g.press('B', 4, 60)
for n, k in enumerate('DDLLUURR'):
    step(g, k); g.wait(10); g.shot(f'/tmp/ff_{tag}_{n}.png')
g.close()
