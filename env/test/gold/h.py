# 金の テスト用の 道具（新しい ゲームから はじめて、WRAM に 書いた スクリプトで ワープ・ポケモン・どうぐ・戦闘）
#   W（作業用の フォルダ。環境変数 PKM_WORK、ない ときは ~/pkmwork）の 中で 動かす。setup.sh が 用意する
import sys, re, os, json
HERE = os.path.dirname(os.path.abspath(__file__))
W = os.environ.get('PKM_WORK', os.path.expanduser('~/pkmwork'))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'tools', 'sameboy-harness', 'python'))   # リポジトリの tools/sameboy-harness
from gr import GR
from PIL import Image
PG=os.path.join(W,'pokegold')
def _maps():
    d={}; g=0; n=0
    for l in open(PG+'/constants/map_constants.asm'):
        l=l.split(';')[0].strip()
        if l.startswith('newgroup'): g+=1; n=0; continue
        m=re.match(r'map_const\s+(\w+)',l)
        if m: n+=1; d[m.group(1)]=(g,n)
    return d
MAPS=_maps()
def _mons():
    d={}; n=0
    for l in open(PG+'/constants/pokemon_constants.asm'):
        w=l.split(';')[0].split()
        if len(w)>=2 and w[0]=='const': n+=1; d[w[1]]=n
        if w and w[0]=='const_def': n=0
    return d
MON=_mons()
SCR=0xd740   # スクリプトを 書く 所（連れ歩きの つなぎ目の ときだけ 使う WRAM。マップを 読んでも こわれない）
def script(g, bs):
    for i,b in enumerate(bs): g.poke(SCR+i,b)
    g.poke(0xd176,1); g.poke(0xd177,SCR&255); g.poke(0xd178,SCR>>8); g.poke(0xd175,1)
def warp(g, name, x, y, w=150):
    gr,n=MAPS[name]; script(g,[0x3c,gr,n,x,y,0x90]); g.wait(w)
def givepoke(g, mon, lv):
    script(g,[0x2d,MON[mon] if isinstance(mon,str) else mon,lv,0,0,0x90]); g.wait(60)
    for i in range(6): g.press('B',4,30)
def newgame(rom, state):
    if os.path.exists(state): return GR(rom, state=state)
    g=GR(rom); g.wait(400)
    for i in range(260): g.press('A',4,20)
    g.wait(60); g.save_state(state); return g
def sheet(paths,out,cols=6,scale=1):
    ims=[Image.open(p) for p in paths]; rows=(len(ims)+cols-1)//cols
    S=Image.new('RGB',(164*min(cols,len(ims)),148*rows),'white')
    for i,im in enumerate(ims): S.paste(im,((i%cols)*164,(i//cols)*148))
    if scale!=1: S=S.resize((S.width*scale,S.height*scale),Image.NEAREST)
    S.save(out)
def tilecheck(g):
    """出て いる 人の +2 と wUsedSprites の その 絵の タイルが 同じか"""
    us=g.peek(0xd04f,24); bad=[]
    tab={us[i*2]:us[i*2+1] for i in range(1,12) if us[i*2]}
    for k in range(1,13):
        o=g.peek(0xd1f0+k*0x28,3)
        if o[0] and o[0] in tab and o[2]!=tab[o[0]]: bad.append((k,hex(o[0]),hex(o[2]),hex(tab[o[0]])))
    return bad
def _events():
    n=0; d={}
    for l in open(PG+'/constants/event_flags.asm'):
        l2=l.split(';')[0].strip()
        if l2.startswith('const_def'): n=0; continue
        m=re.match(r'const_next\s+(\d+)',l2)
        if m: n=int(m.group(1)); continue
        if l2.startswith('const_skip'): n+=1; continue
        m=re.match(r'const\s+(\w+)',l2)
        if m: d[m.group(1)]=n; n+=1
    return d
EV=_events()
def setev(g,name,on):
    n=EV[name]; a=0xd7aa+n//8; v=g.peek(a,1)[0]
    v = v|(1<<(n%8)) if on else v&~(1<<(n%8)); g.poke(a,v)
