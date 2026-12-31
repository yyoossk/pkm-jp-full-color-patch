"""金銀用キット 1.8.1 の 7：つながりで 入った あとの 人の 絵の 並び（歩く 人が 止まりの 絵の 組に いないか）"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('TOUT', '/tmp/w181')
from talk import T
def dump(g, tag):
    us = g.peek(0xD04F, 24); mo = g.peek(0xD438, 256)
    slot = {us[2 * i]: (i, us[2 * i + 1]) for i in range(12) if us[2 * i]}
    bad = []
    for k in range(1, 16):
        o = mo[16 * k:16 * k + 16]
        if o[0] == 0xFF or o[1] == 0: continue
        spr, mv = o[1], o[4]
        s = slot.get(spr)
        if mv != 1 and (s is None or s[0] >= 10): bad.append((k, hex(spr), mv, s))
    print(tag, 'map', g.peek(0xD9C6, 2), 'used', [(hex(us[2*i]), hex(us[2*i+1])) for i in range(12)], 'BAD' if bad else 'ok', bad)
a, b, x, y, d, n = [int(v) for v in sys.argv[1:7]]
t = T('cn_%d_%d' % (a, b)); g = t.g
t.tp(a, b, x, y); g.wait(30); dump(g, 'start')
key = 'URDL'[d] if False else {0: 'D', 1: 'U', 2: 'L', 3: 'R'}[d]
for i in range(n):
    g.down(key); g.wait(16); g.up(key); g.wait(6)
g.wait(30); dump(g, 'after'); t.s('/tmp/w181/cn_%d_%d.png' % (a, b)); t.done()
