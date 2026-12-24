import os as _os, sys as _sys
HERE=_os.path.dirname(_os.path.abspath(__file__)); GREEN=_os.path.dirname(_os.path.dirname(HERE))
_sys.path.insert(0, _os.path.join(GREEN,'devenv','harness','python'))
import sys
from gr import GR
from PIL import Image
OUT=_os.path.join(GREEN,'out')+'/'
ED={'f':'ポケットモンスター緑フルカラー','s':'ポケットモンスター緑初代グラフィックフルカラー',
    'f6':'ポケットモンスター緑フルカラー_60fps','s6':'ポケットモンスター緑初代グラフィックフルカラー_60fps',
    'fx':'ポケットモンスター緑フルカラー_151匹そろう版','sx':'ポケットモンスター緑初代グラフィックフルカラー_151匹そろう版',
    'fx6':'ポケットモンスター緑フルカラー_151匹そろう版_60fps','sx6':'ポケットモンスター緑初代グラフィックフルカラー_151匹そろう版_60fps'}
import os
def rom(k):
    d=os.environ.get('ROMDIR',OUT)
    return d+ED[k]+'.gbc'
# 緑の RAM
wPartyCount=0xd123; wPartyMon1=0xd12b; PML=0x2c
wNumBagItems=0xd2a1; wObtainedBadges=0xd2d5
wCurOpponent=0xd036; wTrainerNo=0xd03a; wIsInBattle=0xd034
wBattleMonHP=0xcffc; wBattleMonStatus=0xcfff; wBattleMonStats=0xd00a
wPlayerBattleStatus1=0xd03f; wEnemyBattleStatus1=0xd044
wEnemyMonHP=0xcfcd
def shotim(g,path=None):
    path=path or f'st/_s{os.getpid()}.png'
    g.shot(path); return Image.open(path).copy()
def sheet(ims,out,cols=8):
    W=Image.new('RGB',(168*cols,152*((len(ims)+cols-1)//cols)),'white')
    for i,im in enumerate(ims): W.paste(im,((i%cols)*168,(i//cols)*152))
    W.save(out)
def mon(sp, lv, hp, mhp, moves, pps, stats, status=0):
    b=[0]*PML
    b[0]=sp; b[1]=hp>>8; b[2]=hp&255; b[3]=lv; b[4]=status; b[5]=0x17; b[6]=0x17
    for i,m in enumerate(moves): b[8+i]=m
    b[0x0c]=0x12; b[0x0d]=0x34
    e=lv**3; b[0x0e]=e>>16; b[0x0f]=(e>>8)&255; b[0x10]=e&255
    b[0x1b]=0xaa; b[0x1c]=0xaa
    for i,p in enumerate(pps): b[0x1d+i]=p
    b[0x21]=lv; b[0x22]=mhp>>8; b[0x23]=mhp&255
    for i,s in enumerate(stats): b[0x24+2*i]=s>>8; b[0x25+2*i]=s&255
    return b
def set_party(g, mons):
    g.poke(wPartyCount,len(mons))
    for i,m in enumerate(mons): g.poke(wPartyCount+1+i,m[0])
    g.poke(wPartyCount+1+len(mons),0xff)
    for i,m in enumerate(mons): g.pokes(wPartyMon1+PML*i,m)
def start(k,badges=True):
    g=GR(rom(k),state=_os.path.join(HERE,'st','room.st')); g.wait(5)
    if badges: g.poke(wObtainedBadges,0xff)
    return g
def trainer_battle(g, cls, no=1, presses=30):
    g.poke(wCurOpponent,0xc8+cls); g.poke(wTrainerNo,no)
    for i in range(100):
        if g.peek(wIsInBattle)[0]: break
        g.wait(10)
    for i in range(presses): g.press('B',4,20)
wTrainerClass=0xd018; wAICount=0xccdf; wEnemyMonPartyPos=0xcfcf; wEnemyPartyCount=0xd81b
wEnemyMonType=0xcfd1; wEnemyMonMoves=0xcfd4; wEnemyMonPP=0xcfe5; wEnemyMonMaxHP=0xcfdb
wPlayerMonNumber=0xcc2f; wPlayerMonStatMods=0xcd1a; wEnemyMonStatMods=0xcd2e
wPlayerMoney=0xd2cb; wItemQuantity=0xcf7d; wMaxItemQuantity=0xcf7e
def menu_up(g):
    t=bytes(g.peek(0xc3a0+20*12,120))
    return bytes([0xc0,0xc0,0xb6,0xb3]) in t
def tag(): return 'prev' if os.environ.get('ROMDIR') else 'new'
def to_menu(g,n=150):
    for i in range(n):
        if menu_up(g): return True
        g.press('A',4,20)
    return False
import re as _re
CM={}
for _l in open(_os.path.join(GREEN,'patches','charmap.asm'),encoding='utf-8'):
    _m=_re.match(r'\s*charmap "(.+?)",\s*\$([0-9a-fA-F]+)',_l)
    if _m and _m.group(1) not in CM: CM[_m.group(1)]=int(_m.group(2),16)
def enc(s): return [CM[c] for c in s]
def set_nick(g,i,name):
    b=enc(name)+[0x50]; b=b+[0x50]*(6-len(b)); g.pokes(0xd257+6*i,b[:6])
# WRAM $D000-$DFFF は いつも バンク1 で 読み書きする（連れ歩きの 版は バンク7 を 使う ため）
_peek=GR.peek; _poke=GR.poke
def _p(s,a,n=1):
    if 0xd000<=a<0xe000: return s.wpeek(1,a,n)
    return _peek(s,a,n)
def _w(s,a,v):
    if 0xd000<=a<0xe000: s.cmd(f'wpoke {0x10000+a:x} {v}')
    else: _poke(s,a,v)
GR.peek=_p; GR.poke=_w
