import os, sys
SK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys
SK=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,SK+'/phases'); sys.path.insert(0,SK+'/tools'); sys.path.insert(0,SK)
import phase_zzzz_tutor as TU
from gsc import fo
ROMP=SK+'/build/銀カントー＆ジョウト.gbc'
rom=open(ROMP,'rb').read()
def r16(o): return rom[o]|rom[o+1]<<8
gt=fo(0x25,0x40ED); ptr=[r16(gt+2*i) for i in range(26)]
srt=sorted(set(ptr)); size={}
for G in range(1,27):
    p=ptr[G-1]; nxt=[q for q in srt if q>p]; size[G]=((nxt[0]-p)//9) if nxt else 140
def hdr(G,M): return TU.header(rom,G,M)
def ev(G,M):
    h,ao=hdr(G,M); return TU.read_events(rom,rom[ao+6],r16(ao+9))
def maps():
    for G in range(1,27):
        for M in range(1,size[G]+1):
            h,ao=hdr(G,M)
            if ao+11<len(rom): yield G,M,h,ao
