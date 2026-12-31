"""第149弾：もらう ポケモン・タマゴを ボックスへ（手持ち6・ボックス あき／ボックス 30／手持ちに あき）"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('TOUT', '/tmp/w149')
from talk import T
from t1h import sheet
PC, PS, PM, POT, PNK = 0xD9E8, 0xD9E9, 0xD9F0, 0xDB10, 0xDB34
def sram(g, on):
    g.poke(0x0000, 0x0A if on else 0); g.poke(0x4000, 1)
def boxn(g):
    sram(g, 1); n = g.peek(0xAD10)[0]; sp = g.peek(0xAD11, 31); sram(g, 0); return n, sp
def setbox(g, n):
    sram(g, 1); g.poke(0xAD10, n)
    for i in range(30): g.poke(0xAD11 + i, 0x19 if i < n else 0)
    g.poke(0xAD11 + n, 0xFF); sram(g, 0)
def party6(g):
    m = g.peek(PM, 48); ot = g.peek(POT, 6); nk = g.peek(PNK, 6); sp = g.peek(PS)[0]
    for i in range(1, 6):
        g.pokes(PM + 48 * i, m); g.pokes(POT + 6 * i, ot); g.pokes(PNK + 6 * i, nk)
    g.poke(PC, 6); g.pokes(PS, [sp, sp, sp, 0x10, sp, 0x19, 0xFF])
def state(t, tag):
    g = t.g; n, sp = boxn(g); return '%s 手持ち %d %s ボックス %d %s' % (tag, g.peek(PC)[0], bytes(g.peek(PS, 7)).hex(), n, bytes(sp[:n + 1]).hex())
def talk(t, ps, n, w=40, ans=''):
    g = t.g; g.press('A', 4, w); ps.append(t.s())
    for i in range(n):
        k = ans[i] if i < len(ans) else 'A'
        if k != '.': g.down(k); g.wait(14); g.up(k); g.wait(w)
        else: g.wait(w)
        ps.append(t.s())
CASES = {
 'eev': ((26, 137), (4, 2), 'D', [], []),
 'fos': ((26, 56), (5, 3), 'U', [0x848, 0x845], []),
 'bill': ((11, 6), (2, 4), 'U', [], [0x4F, 0x712]),
 'togepi': ((10, 10), (4, 4), 'U', [], [0x700, 0x2C]),
 'dc': ((11, 1), (10, 16), 'U', [], [0x6E6]),
 'elm': ((24, 5), (8, 4), 'U', [], [0x1A]),
 'lap': ((26, 31), (2, 5), 'L', [], [0x62E]),
}
name, mode = sys.argv[1], sys.argv[2]          # mode: room / box / full
reps = int(sys.argv[3]) if len(sys.argv) > 3 else 1
nA = int(sys.argv[4]) if len(sys.argv) > 4 else 12
(a, b), (x, y), d, on, off = CASES[name]
t = T('%s_%s' % (name, mode)); g = t.g; ps = []
o = g.peek(0xD1AB)[0]; g.poke(0xD1AB, (o & ~7) | 1)
if mode in ('box', 'full'): party6(g)
setbox(g, 30 if mode == 'full' else 0)
for e in on: t.ev(e, True)
for e in off: t.ev(e, False)
if os.environ.get('OTITEM'): g.poke(0xDCCF, 0xC8)
if name == 'elm': g.poke(0xD6BF, 2)
if name == 'dc':
    g.poke(0xDBD4, g.peek(0xDBD4)[0] | 0x40); m = g.peek(PM, 48); m[0] = 0x19; g.pokes(0xDC3C, m)
    g.pokes(0xDC30, [0x8f, 0x9d, 0x09, 0x50, 0x50, 0x50])
log = [state(t, 'まえ')]
for r in range(reps):
    t.tp(a, b, x, y); ps.append(t.s()); t.face(d); talk(t, ps, nA)
    for i in range(4): g.press('B', 4, 30)
    log.append(state(t, '%d回め' % (r + 1)))
for e in sorted(set(on + off + ([0x9CC, 0xA00, 0xA01] if name == 'eev' else []))): log.append('印 %03X %s' % (e, t.isev(e)))
sram(g, 1); log.append('ボックス1匹めの もちもの %02X' % g.peek(0xAD31)[0]); sram(g, 0)
sheet(ps, '/tmp/w149/S_%s_%s.png' % (name, mode)); t.done()
print('\n'.join(log))
