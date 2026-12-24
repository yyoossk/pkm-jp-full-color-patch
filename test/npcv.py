import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from h import *
import warpto
from PIL import Image
k=sys.argv[1]; rom='../out/%s.gbc'%k
R=open(rom,'rb').read()
TAB={}
for l in open('../src/kit400_npcmon.asm',encoding='utf-8'):
    l=l.strip()
    if l.startswith('npc_mon '):
        a=[x.strip() for x in l.split(';')[0][8:].split(',')]
        sp={'SPRITE_MONSTER':5,'SPRITE_BIRD':9,'SPRITE_SWIMMER':0x22,'SPRITE_FAIRY':0x38,'SPRITE_SEEL':0x3C,'SPRITE_SNORLAX':0x43}[a[1]]
        TAB[(int(a[0][1:],16),sp)]=int(a[2])
def gfx(dex):
    i=dex-1; b=0x36+i//42; o=b*0x4000+(i%42)*384; return R[o:o+384]
ok=bad=0
for spec in sys.argv[2:]:
    m,w,steps=spec.split(':') if spec.count(':')==2 else (spec.split(':')+['0','']) [:3]
    m=int(m,16); w=int(w)
    g=warpto.warp(rom,m,w,f'st/{k}.st'); g.wait(60)
    for d in steps: walk(g,d,1)
    g.wait(30)
    for i in range(1,16):
        p=g.peek(0xC100+i*16,1)[0]; s=g.peek(0xC20E+i*16,1)[0]
        key=(m,p) if (m,p) in TAB else (0xFE,p)
        if p and key in TAB:
            G=gfx(TAB[key])
            if s<11:
                v=0x8000+(s-1)*0xC0; a=g.vpeek(0,v,192)+[]; b=g.vpeek(0,v+0x800,192)
                r=(bytes(a)==G[:192], bytes(b)==G[192:])
            else:
                v=0x8780 if s==11 else 0x87C0; r=(bytes(g.vpeek(0,v,64))==G[:64],True) if s in (11,12) else ('外',)
            pal=g.wpeek(7,0xD800+i,1)[0]
            print(k,hex(m),'人',i,'絵',hex(p),'場所',s,'ずかん',TAB[key],'止まり・歩き',r,'色+1',pal)
            if all(r): ok+=1
            else: bad+=1
    g.shot('out/nv_%s_%02x.png'%(k,m)); g.close()
print(k,'OK',ok,'NG',bad)
