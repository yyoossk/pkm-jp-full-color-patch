import os, sys
SK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys, os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'sameboy-harness','python'))
from gr import GR
from PIL import Image
ROM=os.path.join(SK,'build','銀カントー＆ジョウト.gbc')
ST=os.path.join(os.path.dirname(os.path.abspath(__file__)),'work','ng1.st')
class H:
    def __init__(s, rom=ROM, state=ST):
        s.g=GR(os.path.abspath(rom), state=state); s.ims=[]
    def pos(s): return tuple(s.g.peek(0xD9C6,4))
    def warp(s, G, M, y, x, wait=120):
        g=s.g
        for a,v in ((0xD9C6,G),(0xD9C7,M),(0xD9C8,y),(0xD9C9,x),(0xCF20,0xFF),(0xFFA1,0xF1),(0xD14B,1)): g.poke(a,v)
        g.wait(wait)
    def flag(s, f, on=True):
        a = (0xD60D if f>=0x800 else 0xD7AA) + f//8
        v=s.g.peek(a,1)[0]; s.g.poke(a, (v|(1<<(f&7))) if on else (v&~(1<<(f&7))))
    def isflag(s,f):
        a = (0xD60D if f>=0x800 else 0xD7AA) + f//8
        return bool(s.g.peek(a,1)[0]&(1<<(f&7)))
    def snap(s):
        fn='/tmp/_s%d.png'%os.getpid(); s.g.shot(fn); im=Image.open(fn).copy(); s.ims.append(im); return im
    def step(s, k, n=1):
        for i in range(n):
            s.g.down(k); s.g.wait(14); s.g.up(k); s.g.wait(6)
    def run(s, n=60, every=4, press=None, pe=12):
        for i in range(n):
            s.g.wait(every); s.snap()
            if press and i%pe==pe-1: s.g.press(press,4,2)
    def sheet(s, out, W=10):
        ims=s.ims
        if not ims: return
        sh=Image.new('RGB',(160*W,144*((len(ims)+W-1)//W)))
        for k,im in enumerate(ims): sh.paste(im,((k%W)*160,(k//W)*144))
        sh.save(out); s.ims=[]
    def close(s): s.g.close()
