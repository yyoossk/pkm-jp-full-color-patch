from h import *
from strong import strong
import sys
rom, scen, npar, nbox, out = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
p = H(rom=rom); g = p.g
strong(g, species_list=[1 + i for i in range(npar)])
g.poke(0xD56F, 0xFF); g.poke(0xD570, 0xFF)
def box(n):
    g.poke(0x0000, 0x0A); g.poke(0x4000, 1)
    g.poke(0xAD10, n)
    for i in range(n): g.poke(0xAD11 + i, 0x10 + i)
    g.poke(0xAD11 + n, 0xFF)
    g.poke(0x0000, 0)
def boxinfo():
    g.poke(0x0000, 0x0A); g.poke(0x4000, 1)
    n = g.peek(0xAD10)[0]; sp = g.peek(0xAD11, 31); last = g.peek(0xAD30 + 32 * max(n - 1, 0), 32)
    nick = g.peek(0xB1A4 + 6 * max(n - 1, 0), 6)
    g.poke(0x0000, 0); return n, sp[:n + 1], last[:2], last[31], nick
box(nbox)
import os
if os.environ.get('OTITEM'):
    for k in range(6): g.poke(0xDCCE+48*k+1, 0xC8)
if scen == 'egg':
    p.flag(0x700, False)
    G, M, y, x, f = 10, 10, 4, 4, 'U'
elif scen == 'dc':
    g.poke(0xDBD4, 0xC1)
    g.poke(0xDC3C, 0x98); g.poke(0xDC5B, 5); g.poke(0xDC3C + 27, 5); g.poke(0xDC3C + 2, 0x21)
    for i, b in enumerate([0x8f, 0x9d, 0x09, 0x50, 0x50, 0x50]): g.poke(0xDC30 + i, b)
    G, M, y, x, f = 11, 1, 16, 10, 'U'
elif scen == 'prize':
    g.poke(0xD56D, 0x27); g.poke(0xD56E, 0x0F); g.poke(0xD5D4, 1); g.poke(0xD5D5, 0x36); g.poke(0xD5D6, 0xFF)
    for k in range(0xD5AA, 0xD5AA): pass
    G, M, y, x, f = 11, 19, 3, 18, 'U'
elif scen == 'kprize':
    g.poke(0xD56D, 0x27); g.poke(0xD56E, 0x0F); g.poke(0xD5D4, 1); g.poke(0xD5D5, 0x36); g.poke(0xD5D6, 0xFF)
    G, M, y, x, f = 21, 20, 2, 4, 'U'
elif scen == 'elm':
    p.flag(0x1A, False); p.flag(0x640, False)
    G, M, y, x, f = 24, 5, 4, 6, 'U'
elif scen == 'fossil':
    p.flag(0x845); G, M, y, x, f = 26, 54, 3, 5, 'U'
p.warp(G, M, y, x); g.wait(30); p.snap()
g.press(f, 2, 10); p.snap(); g.press('A', 4, 4)
for i in range(int(sys.argv[6]) if len(sys.argv) > 6 else 90):
    g.wait(6); p.snap()
    if i % 6 == 5: g.press('A', 4, 2)
g.poke(0x0000,0x0A); g.poke(0x4000,1); bi=g.peek(0xAD30,2); g.poke(0x0000,0)
print('box1 species/item', bi)
print(scen, npar, nbox, 'party', g.peek(0xD9E8, 8), 'box', boxinfo(), 'slot6', g.peek(0xD9F0 + 5 * 48, 2), g.peek(0xDB34 + 30, 6))
p.sheet(out, W=12); p.close()
