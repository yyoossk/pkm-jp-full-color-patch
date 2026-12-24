import sys, os, re; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from blib import *
from PIL import Image
import blib
W.update(wEnemyMonUnmodifiedSpeed=0xCD2A,wEnemyMonSpeed=0xCFE1,wEnemyConfusedCounter=0xD04D,wItemQuantity=0xCF7D,wMaxItemQuantity=0xCF7E,wBagItems=0xD2A2)
PK.update(LAPRAS=0x13,CATERPIE=0x7B,PIDGEY=0x24)
MV.update(SPLASH=0x96)
CM={}
for l in open('../src/charmap.inc',encoding='utf-8'):
    m=re.match(r'\s*charmap\s+"(.+?)",\s*\$([0-9A-Fa-f]+)',l)
    if m and m.group(1) not in CM: CM[m.group(1)]=int(m.group(2),16)
def enc(s): return [CM[c] for c in s]
def has(g,s):
    t=g.peek(W['wTileMap'],360); p=enc(s)
    return any(t[i:i+len(p)]==p for i in range(360-len(p)))
def mu(g): return g.peek(W['wTileMap']+291,4)==[0xC0,0xC0,0xB6,0xB3]
blib.menu_up=mu
def rom(name):
    if name.startswith('prev_'): return 'prev/%s.gbc'%name[5:]
    return '../out/%s.gbc'%name
k,test=sys.argv[1],sys.argv[2]; arg=sys.argv[3] if len(sys.argv)>3 else ''
g=GR(rom(k),state=f'st/{k}.st'); g.wait(10); g.poke(W['wObtainedBadges'],0xFF)
O=f'out/{test}{arg}_{k}'; os.makedirs('out',exist_ok=True)
ims=[]
def sh():
    g.shot(O+'.s.png'); ims.append(Image.open(O+'.s.png').copy())
def until_menu(n=80):
    for i in range(n):
        if mu(g) or not g.peek(W['wIsInBattle'])[0]: return
        g.press('A',4,20)
if test=='icefire':
    set_party(g,[mon(PK['LAPRAS'],30,90,90,[MV['ICE_BEAM']],[10],stats=(60,60,60,80))])
    wild_battle(g,PK['CHARMANDER'],30)
    g.pokes(W['wEnemyMonHP'],[0,200])
    g.press('A',4,40); g.press('A',4,40); seen=False
    for i in range(40):
        g.press('A',4,15)
        sh()
        if has(g,'いまひとつ'): seen=True; break
    print(k,test,'いまひとつ' if seen else 'ふつう')
elif test=='aitiming':
    set_party(g,[mon(PK['PIKACHU'],50,300,300,[MV['SPLASH']],[30],stats=(40,200,10,40),status=0x40)])
    g.pokes(W['wNumBagItems'],[1,IT['PARLYZ_HEAL'],99,0xff])
    trainer_battle(g,0xCA,1)
    TW,TK=MV['THUNDER_WAVE'],MV['TACKLE']; log=[]
    if os.environ.get('DBG'): sh(); print('moves',g.peek(W['wEnemyMonMoves'],4),'pos',g.peek(W['wEnemyMonPartyPos'],1),g.peek(W['wBattleMonStatus'],1))
    g.pokes(W['wEnemyMonMoves'],[TW,TK,0,0]); g.pokes(W['wEnemyMonPP'],[30,30,0,0]); g.poke(W['wEnemySelectedMove'],TK); g.poke(W['wEnemyMoveListIndex'],1)
    for t in range(int(arg or 10)+1):
        g.pokes(W['wEnemyMonHP'],g.peek(W['wEnemyMonMaxHP'],2)); g.pokes(W['wBattleMonHP'],[1,44])
        g.pokes(W['wEnemyMonMoves'],[TW,TK,0,0])
        healed=bool(g.peek(W['wBattleMonStatus'])[0])
        if healed: g.press('R',4,20); g.press('A',4,50); g.press('A',4,50); g.press('A',4,80)
        else: g.press('L',4,20); g.press('A',4,30); g.press('A',4,60)
        until_menu(); used=g.peek(W['wEnemyUsedMove'])[0]
        if os.environ.get('DBG'): sh()
        if t: log.append(('H:' if healed else '-:')+('TW' if used==TW else 'TK' if used==TK else hex(used)))
        if not g.peek(W['wIsInBattle'])[0]: break
    print(k,test,'治したターンにでんじは',log.count('H:TW'),'/',sum(1 for x in log if x[0]=='H'),' '.join(log))
elif test=='medicine':
    PAR=0x40
    it,hp,st,conf={'a':('PARLYZ_HEAL',30,PAR,0),'b':('FULL_RESTORE',30,PAR,0),'c':('FULL_HEAL',30,0,1),'d':('FULL_RESTORE',50,0,1),'e':('FULL_HEAL',30,PAR,1),'f':('PARLYZ_HEAL',30,0,0)}[arg]
    set_party(g,[mon(PK['PIKACHU'],20,hp,50,[MV['GROWL']],[30],stats=(40,30,60,40),status=st)])
    g.pokes(W['wNumBagItems'],[1,IT[it],5,0xff]); g.poke(W['wObtainedBadges'],1<<4|0xEF)
    wild_battle(g,PK['RATTATA'],5)
    g.poke(W['wBattleMonStatus'],st); g.poke(W['wPlayerMonStatMods']+2,8); g.pokes(W['wPlayerMonUnmodifiedSpeed'],[0,60])
    sp=60*3//2; sp+=sp//8
    g.pokes(W['wBattleMonSpeed'],[0,(sp//4) if st&PAR else sp])
    if conf: g.poke(W['wPlayerBattleStatus1'],g.peek(W['wPlayerBattleStatus1'])[0]|0x80); g.poke(W['wPlayerConfusedCounter'],4)
    g.pokes(W['wEnemyMonMoves'],[MV['SPLASH'],0,0,0]); g.poke(W['wEnemySelectedMove'],MV['SPLASH']); g.poke(W['wEnemyMoveListIndex'],0)
    before=g.peek(W['wBattleMonSpeed'],2)
    if os.environ.get('WATCH'): g.cmd('watch '+os.environ['WATCH'])
    g.press('R',4,20); g.press('A',4,50); g.press('A',4,50); g.press('A',4,80); sh()
    until_menu(40)
    spd=g.peek(W['wBattleMonSpeed'],2); n=g.peek(W['wBagItems']+1)[0] if g.peek(W['wNumBagItems'])[0] else 0
    print(k,test,arg,it,'すばやさ',before[1],'->',spd[0]*256+spd[1],'状態',hex(g.peek(W['wBattleMonStatus'])[0]),'こんらん',g.peek(W['wPlayerBattleStatus1'])[0]>>7&1,'のこり',n,'HP',g.peek(W['wBattleMonHP'],2)[1])
elif test=='aicure':
    set_party(g,[mon(PK['PIKACHU'],50,150,150,[MV['SPLASH']],[30],stats=(40,200,10,40))])
    trainer_battle(g,0xEA,1)
    us=g.peek(W['wEnemyMonUnmodifiedSpeed'],2); us=us[0]*256+us[1]
    g.poke(W['wEnemyMonStatus'],0x40); g.poke(W['wEnemyMonStatMods']+2,8)
    g.pokes(W['wEnemyMonSpeed'],[0,max(1,us*3//2//4)])
    g.poke(W['wEnemyBattleStatus1'],g.peek(W['wEnemyBattleStatus1'])[0]|0x80); g.poke(W['wEnemyConfusedCounter'],5)
    b=g.peek(W['wEnemyMonSpeed'],2)
    g.press('A',4,30); g.press('A',4,60); until_menu(40)
    a=g.peek(W['wEnemyMonSpeed'],2)
    print(k,test,'元',us,'のぞむ',us*3//2,'すばやさ',b[1],'->',a[0]*256+a[1],'状態',hex(g.peek(W['wEnemyMonStatus'])[0]),'こんらん',g.peek(W['wEnemyBattleStatus1'])[0]>>7,'AIの回数',g.peek(W['wAICount'])[0])
elif test=='expall':
    mk=lambda sp,lv,ex: mon(PK[sp],lv,60,60,[MV['TACKLE']],[30],stats=(60,60,60,60),exp=ex)
    set_party(g,[mk('PIKACHU',20,8000),mk('RATTATA',10,1000),mk('PIDGEY',10,1330),mk('CATERPIE',5,140)])
    g.pokes(W['wNumBagItems'],[1,IT['EXP_ALL'],1,0xff])
    wild_battle(g,PK['RATTATA'],30); g.pokes(W['wEnemyMonHP'],[0,1])
    g.press('A',4,30); g.press('A',4,60); n=0
    for i in range(60):
        g.press('A',4,50); sh()
        if has(g,'がくしゅうそうちで'): n+=1
        if not g.peek(W['wIsInBattle'])[0]: break
    print(k,test,'がくしゅうそうちの文',n,'コマ',len(ims))
elif test=='expswitch':
    A=mon(PK['PIKACHU'],50,300,300,[MV['SPLASH']],[30],stats=(40,200,10,40),exp=125000)
    B=mon(PK['PIKACHU'],50,300,300,[MV['SPLASH'],MV['SWIFT']],[30,30],stats=(150,200,10,150),exp=125000)
    set_party(g,[A,B]); trainer_battle(g,0xDD,1)
    g.press('D',4,20); g.press('A',4,60); g.press('D',4,20); g.press('A',4,40); g.press('A',4,60); until_menu()
    seen=[g.peek(W['wEnemyMonPartyPos'])[0]]
    def turn():
        g.press('L',4,10); g.press('U',4,10); g.press('A',4,30); g.press('A',4,60); until_menu(100)
    for t in range(60):
        g.poke(W['wAICount'],9); g.pokes(W['wBattleMonHP'],[1,44])
        pos=g.peek(W['wEnemyMonPartyPos'])[0]
        if pos!=seen[-1]: seen.append(pos)
        if len(seen)>=3 and pos==0: break
        g.pokes(W['wEnemyMonHP'],g.peek(W['wEnemyMonMaxHP'],2)); turn()
    ea=g.peek(W['wPartyMon1Exp'],3); eb=g.peek(W['wPartyMon2Exp'],3)
    g.pokes(W['wEnemyMonHP'],[0,1]); g.poke(W['wAICount'],0); g.pokes(W['wPlayerMonStatMods'],[7]*6); g.pokes(W['wEnemyMonStatMods'],[7]*6); g.poke(W['wPlayerDisabledMove'],0); g.poke(W['wPlayerDisabledMoveNumber'],0)
    g.poke(W['wPlayerBattleStatus1'],g.peek(W['wPlayerBattleStatus1'])[0]&0x7F); g.poke(W['wPlayerConfusedCounter'],0); g.pokes(W['wEnemyMonMoves'],[MV['SPLASH'],0,0,0]); g.poke(W['wEnemySelectedMove'],MV['SPLASH']); g.poke(W['wEnemyMoveListIndex'],0)
    g.press('L',4,10); g.press('U',4,10); g.press('A',4,30); g.press('D',4,12); g.press('A',4,60)
    for i in range(30):
        g.press('A',4,20)
        if os.environ.get('DBG'): sh()
        if not g.peek(W['wIsInBattle'])[0] or g.peek(W['wEnemyMonPartyPos'])[0]!=0: break
    ea2=g.peek(W['wPartyMon1Exp'],3); eb2=g.peek(W['wPartyMon2Exp'],3)
    f=lambda e:e[0]*65536+e[1]*256+e[2]
    print(k,test,'相手の並び',seen,'Aの経験値 +',f(ea2)-f(ea),'Bの経験値 +',f(eb2)-f(eb))
if test=='qty':
    import warpto
    g.close(); g=warpto.warp(rom(k),0x38,0,f'st/{k}.st')
    g.pokes(0xD2CB,[0x99,0x99,0x99])
    goto(g,2,5); g.press('L',4,20); out=[]
    def shq(tag): sh(); out.append((tag,g.peek(W['wItemQuantity'])[0]))
    for i in range(3): g.press('A',4,40)
    g.press('A',4,60); g.press('A',4,60); shq('start')
    for key in ['R','R','L','L','L','U','D','D','R','U']:
        g.press(key,4,20); shq(key)
    mx=g.peek(W['wMaxItemQuantity'])[0]
    g.press('A',4,60)
    for i in range(6): g.press('A',4,40)
    print(k,test,'いちばん多い',mx,out,'リュック',g.peek(W['wNumBagItems'],3))
g.close()
if ims: sheet(ims,O+'.png')
