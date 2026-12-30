from h import *
from strong import strong
import sys
T = {
 # name: (G,M,y,x, face, flags)
 'wing':   (14, 2, 28, 18, 'U', [0x44]),
 'silph':  (25, 10, 12, 7, 'U', [0xB34]),
 'pewpc':  (14, 6, 3, 7, 'U', [0xB34]),
 'r14':    (17, 2, 46, 14, 'U', [0xB34]),
 'r10a':   (7, 8, 3, 7, 'U', [0xB34, 0xCD]),
 'r10b':   (7, 8, 5, 8, 'U', [0xB34, 0xCD]),
 'verm':   (12, 3, 22, 14, 'U', [0xB34]),
 'dc':     (26, 148, 4, 5, 'R', [0xB34]),
 'th':     (26, 80, 4, 5, 'R', [0xB34]),
 'roof':   (26, 135, 2, 5, 'R', [0xB34]),
 'vir':    (23, 9, 5, 8, 'U', [0x44]),
 'diner':  (26, 121, 2, 6, 'U', []),
 'kevin':  (7, 16, 8, 36, 'R', [0xB34]),
 'fan':    (12, 7, 2, 3, 'U', [0xB34]),
 'blaine': (26, 59, 4, 3, 'U', [0x44, 0x863]),
 'dcman': (26, 148, 4, 2, 'U', [0xB34]),
 'thman': (26, 80, 4, 3, 'L', [0xB34]),
 'dinerman': (26, 121, 3, 4, 'R', []),
 'blaine0': (26, 59, 4, 3, 'U', [0x863]),
}
name = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 80
noflag = len(sys.argv) > 3 and sys.argv[3] == '0'
G, M, y, x, f, fl = T[name]
p = H(); g = p.g; strong(g, species_list=[25])
g.poke(0xD56F, 0xFF); g.poke(0xD570, 0xFF)
if not noflag:
    for q in fl: p.flag(q)
if name == 'fan': p.flag(0xB29)
if os.environ.get('SRAMFF'):
    g.poke(0x0000,0x0A); g.poke(0x4000,0); [g.poke(0xAB6B+i,0xFF) for i in range(12)]; print('sram',g.peek(0xAB6B,4)); g.poke(0x0000,0)
p.warp(G, M, y, x); g.wait(30)
if name == 'roof': g.poke(0xD149, 2); p.snap()
g.press(f, 2, 10); p.snap(); g.press('A', 4, 4)
for i in range(n):
    g.wait(6); p.snap()
    if i % 6 == 5: g.press('A', 4, 2)
    if name == 'roof': g.poke(0xD149, 2)
    if name in ('vir', 'kevin', 'blaine'):
        if g.peek(0xD0F1, 2) != [0, 0] and g.peek(0xD0F1, 2)[1] > 1: g.poke(0xD0F1, 0); g.poke(0xD0F2, 1)
print(name, 'pos', p.pos(), 'items', g.peek(0xD5AA, 8), 'key', g.peek(0xD5D4, 4), 'tm07', g.peek(0xD571 + 6, 1),
      'party', g.peek(0xDA22, 7), 'D8', p.isflag(0xD8), 'kev', p.isflag(0x558), 'TH', g.peek(0xD56D, 1))
p.sheet('k145_%s%s.png' % (name, '_0' if noflag else ''), W=10); p.close()
