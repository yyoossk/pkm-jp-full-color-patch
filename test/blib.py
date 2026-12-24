import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from h import *
W=dict(wPartyCount=0xD123,wPartySpecies=0xD124,wPartyMon1=0xD12B,wPartyMonOT=0xD233,wPartyMonNicks=0xD257,
 wCurOpponent=0xD036,wTrainerNo=0xD03A,wIsInBattle=0xD034,wCurEnemyLevel=0xD0EC,
 wEnemyMonMoves=0xCFD4,wEnemyMonPP=0xCFE5,wEnemyMonHP=0xCFCD,wEnemyMonMaxHP=0xCFDB,wEnemyMonStatus=0xCFD0,
 wBattleMonHP=0xCFFC,wBattleMonStatus=0xCFFF,wBattleMonSpeed=0xD010,wEnemySelectedMove=0xCCDD,wEnemyUsedMove=0xCCF2,
 wEnemyMoveListIndex=0xCCE2,wNumBagItems=0xD2A1,wObtainedBadges=0xD2D5,wPlayerMonStatMods=0xCD1A,wEnemyMonStatMods=0xCD2E,
 wPlayerMonUnmodifiedSpeed=0xCD16,wPlayerConfusedCounter=0xD048,wAICount=0xCCDF,wPlayerMonNumber=0xCC2F,
 wEnemyMonPartyPos=0xCFCF,wPlayerBattleStatus1=0xD03F,wEnemyBattleStatus1=0xD044,wPlayerDisabledMove=0xD04A,wPlayerDisabledMoveNumber=0xCCEE,
 wEnemyPartyCount=0xD81B,wPlayerMoney=0xD2CE,wTileMap=0xC3A0)
W['wPartyMon1Exp']=W['wPartyMon1']+14; W['wPartyMon2Exp']=W['wPartyMon1']+44+14; W['wPartyMon1Status']=W['wPartyMon1']+4
PK=dict(PIKACHU=0x54,RATTATA=0xA5,CHARMANDER=0xB0,SQUIRTLE=0xB1,BULBASAUR=0x99,PIDGEY=0x24,SPEAROW=0x05)
MV=dict(SPLASH=0x96,GROWL=0x2D,THUNDER_WAVE=0x56,TACKLE=0x21,SWIFT=0x81,ICE_BEAM=0x3A,THUNDERSHOCK=0x54)
IT=dict(FULL_RESTORE=0x10,FULL_HEAL=0x34,PARLYZ_HEAL=0x0F,POTION=0x14,EXP_ALL=0x4B)
TYPES={0x54:(0x17,0x17),0xA5:(0,0),0xB0:(0x14,0x14),0xB1:(0x15,0x15)}
def mon(sp,lv,hp,maxhp,moves,pps,stats=(50,50,50,50),exp=None,status=0):
    if exp is None: exp=lv**3
    b=[0]*44; b[0]=sp; b[1],b[2]=hp>>8,hp&255; b[3]=lv; b[4]=status; t=TYPES.get(sp,(0,0)); b[5],b[6]=t; b[7]=190
    for i,m in enumerate((moves+[0,0,0,0])[:4]): b[8+i]=m
    b[12],b[13]=0x12,0x34; b[14],b[15],b[16]=exp>>16,(exp>>8)&255,exp&255
    b[27],b[28]=0xAA,0xAA
    for i,p in enumerate((pps+[0,0,0,0])[:4]): b[29+i]=p
    b[33]=lv; b[34],b[35]=maxhp>>8,maxhp&255
    for i,s in enumerate(stats): b[36+i*2],b[37+i*2]=s>>8,s&255
    return b
def set_party(g,mons):
    g.poke(W['wPartyCount'],len(mons))
    for i,m in enumerate(mons):
        g.poke(W['wPartySpecies']+i,m[0]); g.pokes(W['wPartyMon1']+44*i,m)
        g.pokes(W['wPartyMonNicks']+6*i,[0x86,0x87,0x88,0x50,0x50,0x50]); g.pokes(W['wPartyMonOT']+6*i,[0x80,0x81,0x82,0x50,0x50,0x50])
    g.poke(W['wPartySpecies']+len(mons),0xFF)
def start(rom,state='route.st'):
    g=GR(rom,state=state); g.wait(10); return g
def wild_battle(g,sp,lv):
    g.poke(W['wCurEnemyLevel'],lv); g.poke(W['wCurOpponent'],sp)
    for i in range(300):
        if g.peek(W['wIsInBattle'])[0]: break
        g.wait(5)
    for i in range(150):
        if menu_up(g): break
        g.press('A',4,20)
def trainer_battle(g,cls,no=1):
    g.poke(W['wTrainerNo'],no); g.poke(W['wCurOpponent'],cls)
    for i in range(300):
        if g.peek(W['wIsInBattle'])[0]: break
        g.wait(5)
    for i in range(200):
        if menu_up(g): break
        g.press('A',4,20)
MENU=None
def menu_up(g):
    t=g.peek(W['wTileMap']+20*14+9,4)   # 「たたかう」の行
    return MENU is not None and t==MENU
