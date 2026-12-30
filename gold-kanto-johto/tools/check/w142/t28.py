"""第145〜147弾：カツラ・23番道路の 係・会長・食堂・受付の 勝負・所長と ケビンの 2回目"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('TOUT', '/tmp/w145')
from talk import T
from t1h import sheet
def run(nm, setup, a, b, x, y, d, n, w=40):
    t = T(nm); g = t.g; ps = []
    o = g.peek(0xD1AB)[0]; g.poke(0xD1AB, (o & ~7) | 1)
    setup(t); t.tp(a, b, x, y); ps.append(t.s())
    t.face(d); g.press('A', 4, w); ps.append(t.s())
    for i in range(n): g.press('A', 4, w); ps.append(t.s())
    sheet(ps, '/tmp/w145/%s_sheet.png' % nm); return t
def flags(*l):
    def f(t):
        for n, on in l: t.ev(n, on)
    return f
c = sys.argv[1]
if c == 'blaine_pre': run(c, flags((0x863, True), (0x44, False)), 26, 61, 3, 4, 'U', 4).done()
if c == 'blaine_no':
    t = run(c, flags((0x863, True), (0x44, True)), 26, 61, 3, 4, 'U', 4); g = t.g
    g.press('D', 4, 30); g.press('A', 4, 40); ps = [t.s()]
    for i in range(3): g.press('A', 4, 40); ps.append(t.s())
    sheet(ps, '/tmp/w145/blaine_no2.png'); t.done()
if c == 'blaine_yes': run(c, flags((0x863, True), (0x44, True)), 26, 61, 3, 4, 'U', 10, 60).done()
if c == 'guard_ok': run(c, lambda t: t.g.poke(0xD570, 0xFF), 16, 1, 10, 57, 'U', 4).done()
if c == 'guard_ng': run(c, lambda t: t.g.poke(0xD570, 0x3F), 16, 1, 10, 57, 'U', 4).done()
if c == 'fan_pre': run(c, flags((0x341, True), (0x34C, False)), 12, 7, 3, 2, 'U', 4).done()
if c == 'fan': run(c, flags((0x341, True), (0x34C, True), (0xD3, False), (0xD4, False)), 12, 7, 3, 2, 'U', 14).done()
if c == 'diner':
    t = run(c, flags((0xF9, False)), 26, 123, 6, 2, 'U', 3); g = t.g
    g.press('A', 4, 40); ps = [t.s()]; g.press('A', 4, 40); ps.append(t.s()); sheet(ps, '/tmp/w145/diner2.png'); t.done()
if c == 'recept':
    t = run(c, flags((0x44, True)), 23, 9, 8, 5, 'U', 14, 60); g = t.g
    print('battle', g.peek(0xD108)[0], 'cls', g.peek(0xD122, 2))
    for i in range(6): g.press('A', 4, 60)
    t.s('/tmp/w145/recept_b.png'); t.done()
if c == 'manager2':
    t = run(c, flags((0xCD, True), (0xDF, True)), 7, 8, 8, 5, 'U', 3); t.done()
if c == 'kevin2':
    t = run(c, flags((0x34C, True), (0xD8, True), (0x558, False)), 7, 16, 36, 8, 'R', 8, 60); t.done()
