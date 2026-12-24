"""銀の テスト用の 道具（SameBoy ハーネスで 動かす）。qa/README.txt を 見る"""
import sys,os
QA=os.path.dirname(os.path.abspath(__file__)); SILVER=os.path.dirname(QA)
HARNESS=os.environ.get('SAMEBOY_HARNESS', os.path.join(os.path.dirname(SILVER),'tools','sameboy-harness'))
sys.path.insert(0,os.path.join(HARNESS,'python')); sys.path.insert(0,QA)
from gr import GR
from h import sheet
import re
CM={}
for l in open(os.path.join(SILVER,'src','charmap_jp.inc'),encoding='utf-8'):
    m=re.match(r'\s*charmap "(.+?)",\s*\$([0-9a-fA-F]+)',l)
    if m and m.group(1) not in CM: CM[m.group(1)]=int(m.group(2),16)
def enc(s,n=6): b=[CM[c] for c in s]+[0x50]; return (b+[0x50]*n)[:n]
ROOM=os.environ.get('QA_ROOM', os.path.join(QA,'room.st'))   # qa/mkroom.py で 作る（.st は git に 入れない）
def mon(sp,lv,moves,hp):
    d=[0]*48
    d[0]=sp; d[2:6]=moves; d[6:8]=[0x12,0x34]
    exp=lv**3; d[8:11]=[exp>>16&255,exp>>8&255,exp&255]
    d[0x15:0x17]=[0xff,0xff]; d[0x17:0x1b]=[20,20,20,20]; d[0x1b]=70; d[0x1f]=lv
    for i,v in enumerate([hp,hp]+[lv*2+10]*5): d[0x22+i*2:0x24+i*2]=[v>>8,v&255]
    return d
PARTY=[(25,50,[84,85,98,86],120),(158,50,[10,44,55,99],130),(152,30,[33,45,75,0],80)]
NAMES={25:'ピカチュウ',158:'ワニノコ',152:'チコリータ'}
def setup(g,party=PARTY,follow=True):
    g.pokes(0xd1b5,enc('ゴールド'))
    g.poke(0xd9e8,len(party)); g.pokes(0xd9e9,[p[0] for p in party]+[0xff])
    for i,p in enumerate(party):
        g.pokes(0xd9f0+48*i,mon(*p)); g.pokes(0xdb10+6*i,enc('ゴールド')); 
    nm={25:[0x41,0x85,0x90,0xae,0x82,0x50],158:None,152:None}
    for i,p in enumerate(party):
        n=NAMES.get(p[0],'ピカチュウ')
        try: g.pokes(0xdb34+6*i,enc(n))
        except KeyError: g.pokes(0xdb34+6*i,nm[25])
    if not follow: g.poke(0xd7a3,255)
def warp(g,y,x,warpno,group,mapn):
    """部屋の 階段（7,0）を 行き先 に して 歩いて 入る（ROOM から）"""
    g.pokes(0xd740,[0,7,warpno,group,mapn]); g.poke(0xd90b,1); g.pokes(0xd90c,[0x40,0xd7])
def pos(g): y,x=g.peek(0xd9c8,2); return y,x
def step(g,k,tries=4):
    y,x=pos(g)
    for t in range(tries):
        g.press(k,8,10)
        if pos(g)!=(y,x): return True
    return False
def goto(g,ty,tx,tries=60,order='yx'):
    for t in range(tries):
        y,x=pos(g)
        if (y,x)==(ty,tx): return True
        moved=False
        for ax in order:
            if ax=='x' and x!=tx: moved=step(g,'R' if tx>x else 'L',2)
            if ax=='y' and y!=ty and not moved: moved=step(g,'D' if ty>y else 'U',2)
            if moved: break
    return pos(g)==(ty,tx)
def start(rom,state=ROOM,follow=True,party=PARTY):
    g=GR(rom,state=state); setup(g,party,follow); g.wait(5); return g
def go(g,group,mapn,warpno=1):
    """部屋から 行き先へ"""
    warp(g,0,7,warpno,group,mapn); goto(g,1,7,order='xy'); g.press('U',16,4); g.wait(120)
    return g.peek(0xd9c6,4)
def script(g,data,addr=0xd740):
    g.pokes(addr,data); g.poke(0xd152,1); g.pokes(0xd153,[addr&255,addr>>8]); g.poke(0xd151,1); g.poke(0xd150,1)
def fwpos(g):
    """連れ歩きの オブジェクト（wFwSlot の 次 … 簡単に：wObjectStructs の スプライト $e2 を さがす）"""
    for i in range(1,13):
        b=0xd1f0+0x28*i
        if g.peek(b)[0]==0xe2:
            d=g.peek(b,0x28); return (d[0x11]-4,d[0x10]-4)
    return None
def tile(g,row,col,n=1): return g.peek(0xc3a0+20*row+col,n)
def wait_menu(g,maxi=200):
    for i in range(maxi):
        g.wait(10)
        t=bytes(g.peek(0xc3a0+20*12,20*6))
        if 0xed in t: return True
        if i%6==5: g.press('A',4,0)
    return False
def wild(g,sp,lv):
    script(g,[0x5c,sp,lv,0x5e,0x5f,0x90])
