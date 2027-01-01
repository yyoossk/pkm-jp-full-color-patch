"""第151弾：トレーナーカードの カントーの バッジの 画面から 閉じる"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from talk import T
from t1h import sheet
arr = int(sys.argv[1]); seq = sys.argv[2]; tag = sys.argv[3]
t = T('tc' + tag); g = t.g; ps = []
g.poke(0xD570, 0xFF); g.poke(0xD56F, 0xFF if arr else 0)
t.ev(0x34C, bool(arr))
t.tp(24, 4, 10, 10, 120); ps.append(t.s())
for k in seq:
    if k == 'w': g.wait(60); ps.append(t.s()); continue
    g.down(k); g.wait(8); g.up(k); g.wait(40); ps.append(t.s())
for k in 'DDUU':
    g.down(k); g.wait(16); g.up(k); g.wait(8)
ps.append(t.s())
print(g.peek(0xFFA3)[0])
sheet(ps, '/tmp/w151/tc_%s.png' % tag); t.done()
