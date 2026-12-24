# クリスタル追加機能パッチの テストの 道具（README.txt を 見る）
import sys, os, shutil
# SameBoy ハーネス：リポジトリの tools/sameboy-harness（env/setup.sh で 組む）。環境変数 HARNESS で かえられる
sys.path.insert(0,os.path.join(os.environ.get('HARNESS',os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..','tools','sameboy-harness')),'python'))
from gr import GR
from PIL import Image
# 作業用の ファイル（ステート・画像・テスト用 ROM）の 置き場所：環境変数 TESTOUT（なければ W/o/crystal。W ＝ PKM_WORK か ~/pkmwork）
T=os.environ.get('TESTOUT',os.path.join(os.environ.get('PKM_WORK',os.path.expanduser('~/pkmwork')),'o','crystal')).rstrip('/')+'/'
os.makedirs(T,exist_ok=True)
def shot(g,name='x'):
    p=T+'_%s_%d.png'%(name,os.getpid()); g.shot(p); im=Image.open(p).convert('RGB'); os.remove(p); return im
def big(im,s=2): return im.resize((im.width*s,im.height*s),Image.NEAREST)
def sheet(ims,path,cols=8,s=1):
    w,h=ims[0].width*s,ims[0].height*s
    o=Image.new('RGB',(w*cols,h*((len(ims)+cols-1)//cols)),'white')
    for i,im in enumerate(ims): o.paste(im.resize((w,h),Image.NEAREST),((i%cols)*w,(i//cols)*h))
    o.save(path)
def mkrom(rom,script,tag):
    d=bytearray(open(rom,'rb').read()); o=0x7c*0x4000+0x7800-0x4000
    d[o:o+len(script)]=bytes(script); p=T+'rom_%s.gbc'%tag; open(p,'wb').write(d); return p

def tilemap(g): return bytes(g.peek(0xc4a0,360))
def go(rom,script,tag,state=None):
    state=state or T+os.environ.get('ROOM','room')+'.st'
    g=GR(mkrom(rom,script,tag),state=state); g.wait(10)
    g.press('S',4,40)
    for i in range(12):
        tm=tilemap(g)
        rp=[r for r in range(18) for c in range(9,19) if tm[r*20+c]==0x99 and tm[r*20+c+1]==0x8e]
        rc=[r for r in range(18) for c in range(9,20) if tm[r*20+c]==0xed]
        if not rp or not rc: g.wait(20); continue
        if rp[0]==rc[0]: break
        g.press('D' if rc[0]<rp[0] else 'U',4,16)
    g.press('A',4,60)
    return g
def objs(g):
    s=bytes(g.wpeek(1,0xd4c9,13*0x28)); r=[]
    for i in range(13):
        o=s[i*0x28:(i+1)*0x28]
        if o[0]: r.append((i,o[0],o[1],o[0x10]-4,o[0x11]-4))
    return r
# スクリプトの 命令（日本版クリスタル＝英語版 金銀の 番号）
def givepoke(sp,lv,item=0): return [0x2d,sp,lv,item,0]
def warp(gp,mp,x,y): return [0x3c,gp,mp,x,y]
END=[0x90]

def walk(g,d,n=1):
    for i in range(n): g.down(d); g.wait(16); g.up(d); g.wait(2)
    g.wait(12)
def setup(rom,tag,extra=[]):
    g=go(rom, givepoke(155,20)+givepoke(74,15)+extra+END,tag)
    for i in range(14): g.press("B",4,30)
    g.poke(0xdc67,250)
    g.wait(60); return g

def pos(g):
    o=bytes(g.wpeek(1,0xd4c9+0x10,2)); return (o[0]-4,o[1]-4)
def mapid(g): return tuple(g.peek(0xdc7b,2))
DV={'U':(0,-1),'D':(0,1),'L':(-1,0),'R':(1,0)}
def nav(g,tx,ty,maxs=200,mp=None):
    import random
    seen={}
    last=None
    for s in range(maxs):
        x,y=pos(g)
        if (x,y)==(tx,ty) and (mp is None or mapid(g)==mp): return True
        dirs=[]
        if tx>x: dirs.append('R')
        if tx<x: dirs.append('L')
        if ty>y: dirs.append('D')
        if ty<y: dirs.append('U')
        others=[d for d in 'UDLR' if d not in dirs]
        random.shuffle(others)
        k=seen.get((x,y),0); seen[(x,y)]=k+1
        order=dirs+others
        order=order[k%len(order):]+order[:k%len(order)]
        for d in order:
            walk(g,d,1)
            if pos(g)!=(x,y) or mapid(g)!=mp and mp is not None and False: break
    return False

def startmenu(g,pat):
    g.press('S',4,40)
    for i in range(12):
        tm=tilemap(g)
        rp=[r for r in range(18) if pat in tm[r*20+12:r*20+20]]
        rc=[r for r in range(18) for c in range(12,20) if tm[r*20+c]==0xed]
        if not rp or not rc: g.wait(20); continue
        if rp[0]==rc[0]: break
        g.press('D' if rc[0]<rp[0] else 'U',4,16)
    g.press('A',4,60)
RYUKKU=bytes([0xd8,0xae,0xac,0x87])

def bike(g):
    startmenu(g,RYUKKU)
    g.press('R',4,30); g.press('R',4,30)
    g.press('A',4,40)
    ims=[shot(g)]
    g.press('A',4,80)   # つかう
    ims.append(shot(g))
    for i in range(3): g.press('B',4,30)
    return ims
POKEMON=None
def surf(g, slot=1):
    # 手持ち slot（0から）の わざ1 を なみのり に して、メニューから つかう
    base=0xdca5+0x30*slot+2
    g.poke(base,0x39)
    g.press('S',4,40)
    for i in range(6):
        tm=tilemap(g)
        if tm[2*20+13]==0xed: break
        g.press('U',4,16)
    g.press('A',4,60)      # ポケモン（一番上）
    for i in range(slot): g.press('D',4,16)
    g.press('A',4,40)
    ims=[shot(g)]
    g.press('A',4,60)
    ims.append(shot(g))
    for i in range(8): g.press('A',4,30)
    g.wait(60); ims.append(shot(g))
    return ims
BADGES=sum([[0x36,f,0] for f in range(0x1b,0x2b)],[])

def tilecheck(g):
    s=bytes(g.wpeek(1,0xd4c9,13*0x28)); u=bytes(g.peek(0xd185,64)); bad=[]
    m={u[i]:u[i+1] for i in range(2,64,2) if u[i]}
    for i in range(1,13):
        o=s[i*0x28:(i+1)*0x28]
        if o[0] and o[0] in m and o[2]!=m[o[0]]: bad.append((i,hex(o[0]),hex(o[2]),hex(m[o[0]])))
    return bad
