"""第148弾：戦闘中に わざを 覚える（わすれさせますか？ の はい・いいえ、わすれさせる 一覧）と 状態の 字"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from talk import T
from t1h import sheet
rom = sys.argv[1]; seq = sys.argv[2]; tag = sys.argv[3]
t = T('lm' + tag, rom=rom); g = t.g; ps = []
def sh(): ps.append(t.s())
o = g.peek(0xD1AB)[0]; g.poke(0xD1AB, (o & ~7) | 1)
P = 0xD9F0
g.poke(P + 0x1F, 18); e = 4570; g.pokes(P + 8, [e >> 16, (e >> 8) & 255, e & 255]); g.pokes(P + 2, [0x21, 0x2D, 0x34, 0x2B])
t.tp(24, 3, 40, 8)
n = 0
while not g.peek(0xD108)[0] and n < 60:
    d = 'L' if n % 2 else 'R'; g.down(d); g.wait(16); g.up(d); g.wait(4); n += 1
g.wait(200)
for i in range(6): g.press('A', 4, 20)
g.wait(60)
PS = int(os.environ.get('PS', '8'))
g.poke(0xD0F1, 0); g.poke(0xD0F2, 1); g.poke(0xCB10, PS); g.poke(0xDA10, PS); g.poke(0xD0EF, int(os.environ.get('ES', '64')))
sh()
for k in seq:
    if k == 'w': g.wait(40); sh(); continue
    if k == 'x': sh(); continue
    g.down(k); g.wait(14); g.up(k); g.wait(24)
for i in range(4): g.wait(10); sh()
sheet(ps, '/tmp/w148/lm_%s.png' % tag); t.g.cmd('minsp'); print('MINSP', t.g.line()); t.done()
