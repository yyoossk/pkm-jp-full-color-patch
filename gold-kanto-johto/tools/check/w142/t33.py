"""金銀用キット 1.8.1 の 7：つながり 全部（A に ワープ → B へ つながりで 入った ことに する → 人の 絵の 並びを 見る）"""
import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('TOUT', '/tmp/w181')
from talk import T
ROM = open(os.environ.get('ROM', '/home/claude/work/out/gold_full.gbc'), 'rb').read(); OS = 5 * 0x4000 + 0x07B0
pairs = json.load(open('/tmp/w181/pairs.json'))
lo, hi = int(sys.argv[1]), int(sys.argv[2])
def check(g):
    us = g.peek(0xD04F, 24); mo = g.peek(0xD438, 256)
    slot = {us[2 * i]: (i, us[2 * i + 1]) for i in range(12) if us[2 * i]}
    bad = []
    for k in range(1, 16):
        o = mo[16 * k:16 * k + 16]
        if o[1] == 0: continue
        spr, mv = o[1], o[4]
        if spr >= 0xE0: continue
        ln = (ROM[OS + 6 * (spr - 1) + 2] >> 4) if spr <= 0x66 else None
        s = slot.get(spr)
        if mv != 1 and ln != 4 and (s is None or s[1] >= 0x78): bad.append((k, '%02x' % spr, mv, ln, s))
    return bad
t = T('cn%d' % lo, rom=os.environ.get('ROM', '/home/claude/work/out/gold_full.gbc')); g = t.g
for (a, b), (c, d), dr, (w, h), _ in pairs[lo:hi]:
    t.tp(a, b, w, h, 60)
    g.poke(0xD9C6, c); g.poke(0xD9C7, d)
    g.poke(0xD9C8, 4); g.poke(0xD9C9, 4)
    g.poke(0xFFA1, 0xF7); g.poke(0xD14B, 1); g.wait(90)
    m = g.peek(0xD9C6, 2)
    print('%s -> %s %s' % ((a, b), (c, d), dr), 'map', m, 'BAD' if check(g) else 'ok', check(g), flush=True)
t.done()
