"""テスト用（作り直し）：T(tag, rom, state) … tp・face・P・s・done・ev"""
import sys, os
sys.path.insert(0, '/home/claude/sameboy-harness/python')
from gr import GR
from PIL import Image
ST = os.environ.get('GST', '/tmp/wt/st_new.st')
class T:
    def __init__(s, tag, rom='/home/claude/work/out/gold_full.gbc', state=None):
        s.tag = tag; s.g = GR(rom, state=state or ST); s.n = 0
    def tp(s, grp, num, x, y, wait=90):
        g = s.g
        g.poke(0xD9C6, grp); g.poke(0xD9C7, num); g.poke(0xD9C8, y); g.poke(0xD9C9, x)
        g.poke(0xFFA1, 0xF1); g.poke(0xD14B, 1)
        g.wait(wait)
    def P(s, k, n=6, w=20): s.g.press(k, n, w)
    def face(s, d):
        s.g.down(d); s.g.wait(2); s.g.up(d); s.g.wait(12)
    def s_(s): pass
    def s(s, name=None):
        p = name or os.environ.get('TOUT','/tmp/w131')+'/%s_%02d.png' % (s.tag, s.n); s.n += 1
        s.g.shot(p); return p
    def ev(s, n, on=True):
        a, b = flag(n); v = s.g.peek(a)[0]; s.g.poke(a, (v | b) if on else (v & ~b))
    def isev(s, n):
        a, b = flag(n); return bool(s.g.peek(a)[0] & b)
    def done(s, k=0):
        s.g.shot(os.environ.get('TOUT','/tmp/w131')+'/%s.png' % s.tag); s.g.close()
def flag(n):
    if n < 0x800: return 0xD7AA + (n >> 3), 1 << (n & 7)
    if n >= 0x998: k = n - 0x998; return 0xD790 + (k >> 3), 1 << (k & 7)
    k = n - 0x800; return 0xD70D + (k >> 3), 1 << (k & 7)
