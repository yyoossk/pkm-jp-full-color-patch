"""251匹そろう版の シロガネやまの ミュウツー（白い 所の 透け・向き）。python3 qa/t_mewtwo.py <rom> <しるし>"""
from lib import *
import sys
rom, tag = sys.argv[1:3]
g = start(rom); go(g, 26, 3, 2); g.wait(30)
a = 0xd7aa + 0x44 // 8; g.poke(a, g.peek(a)[0] | 1 << (0x44 % 8))    # 殿堂入り
script(g, [0x3c, 3, 68, 12, 11, 0x90]); g.wait(250)
for i in range(6):
    g.shot(f'/tmp/mt_{tag}_{i}.png'); g.wait(23)
g.close()
