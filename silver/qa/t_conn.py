"""となりの マップへ 歩いて 入った（つながり）あとの マップの ポケモンの 絵（Ver.1.8.1）
   python3 qa/t_conn.py <rom> <しるし>  …  38ばんどうろの 西の はし → 39ばんどうろ（ミルタンク）、43ばんどうろ → いかりのみずうみ（ギャラドス）"""
from lib import *
import sys
rom, tag = sys.argv[1:3]
for name, gp, mp, x, y, keys in [('r39', 1, 12, 2, 6, 'LLLL'), ('lake', 9, 5, 9, 2, 'U' * 6)]:
    g = start(rom); go(g, 26, 3, 2); g.wait(30)
    script(g, [0x3c, gp, mp, x, y, 0x90]); g.wait(200)
    for k in keys:
        step(g, k)
    g.wait(30)
    objs = [g.peek(0xd438 + 16 * i, 4) for i in range(16)]
    print(name, 'map', g.peek(0xd9c6, 2), pos(g), 'objs', [o[1] for o in objs if o[1]], 'used', g.peek(0xd04f, 24)[::2])
    g.shot(f'/tmp/conn_{tag}_{name}.png'); g.close()
