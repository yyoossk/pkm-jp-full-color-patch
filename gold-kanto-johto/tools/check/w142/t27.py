"""第145〜147弾：足した 人（かくれる・出る・話す）"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('TOUT', '/tmp/w145')
from talk import T
from t1h import sheet
CASES = [  # 名前, (grp,num), 立つ (x,y), 向き, (出す 印), A の 回数
    ('wing', (14, 2), (18, 28), 'U', 0x44, 8),
    ('upgrade', (25, 10), (7, 12), 'U', 0x34C, 8),
    ('trade4', (14, 6), (7, 3), 'U', 0x34C, 4),
    ('trade5', (17, 2), (14, 46), 'U', 0x34C, 4),
    ('trade6', (7, 8), (7, 3), 'U', 0x34C, 4),
    ('manager', (7, 8), (8, 5), 'U', 0xCD, 12),
    ('hpup', (12, 3), (14, 22), 'U', 0x34C, 6),
    ('cleanse', (26, 150), (6, 5), 'U', 0x34C, 6),
    ('nugget', (26, 82), (6, 5), 'U', 0x34C, 6),
    ('tm03', (26, 137), (6, 3), 'U', 0x34C, 6),
    ('recept', (23, 9), (8, 5), 'U', 0x44, 8),
    ('kevin', (7, 16), (36, 8), 'R', 0x34C, 10),
]
only = sys.argv[1:]
for nm, (a, b), (x, y), d, ev, n in CASES:
    if only and nm not in only: continue
    t = T(nm); g = t.g; ps = []
    o = g.peek(0xD1AB)[0]; g.poke(0xD1AB, (o & ~7) | 1)
    t.ev(ev, False); t.tp(a, b, x, y); ps.append(t.s())
    t.ev(ev, True); t.tp(a, b, x, y); ps.append(t.s())
    t.face(d); g.press('A', 4, 40); ps.append(t.s())
    for i in range(n): g.press('A', 4, 40); ps.append(t.s())
    sheet(ps, '/tmp/w145/%s_sheet.png' % nm); t.done()
    print(nm, 'ok')
