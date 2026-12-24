import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from h import *
import warpto
from PIL import Image
k=sys.argv[1]; rom='../out/%s.gbc'%k; R=open(rom,'rb').read()
def gfx(dex):
    i=dex-1; b=0x36+i//42; o=b*0x4000+(i%42)*384; return R[o:o+384]
G=gfx(32)
def chk(tag):
    s=g.peek(0xC20E+16,1)[0]; v=0x8000+(s-1)*0xC0
    print(k,tag,'止まり',bytes(g.vpeek(0,v,192))==G[:192],'歩き',bytes(g.vpeek(0,v+0x800,192))==G[192:],'色',g.wpeek(7,0xD800,4))
g=warpto.warp(rom,0x37,0,f'st/{k}.st'); g.wait(60)
chk('入った')
goto(g,4,6); walk(g,'U',1); g.wait(10)
ims=[]
def sh(): g.shot('out/t.png'); ims.append(Image.open('out/t.png').copy())
sh(); g.press('A',4,60); sh(); chk('話しかけた'); 
for i in range(3): g.press('B',4,40)
g.wait(60)
g.wait(30); sh(); chk('文を閉じた')
# 戦闘のあと
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from blib import mon,set_party,PK,MV,W
set_party(g,[mon(PK['PIKACHU'],20,50,50,[MV['GROWL']],[30])]); g.poke(0xD2D5,0xFF)
g.poke(W['wCurEnemyLevel'],3); g.poke(W['wCurOpponent'],PK['RATTATA'])
for i in range(60):
    g.wait(10)
    if g.peek(W['wIsInBattle'])[0]: break
for i in range(40):
    g.press('A',4,25)
    if g.peek(W['wTileMap']+291,4)==[0xC0,0xC0,0xB6,0xB3]: break
g.press('D',4,10); g.press('R',4,10); g.press('A',4,60)
for i in range(20):
    if not g.peek(W['wIsInBattle'])[0]: break
    g.press('A',4,30)
g.wait(120); sh(); chk('戦闘のあと')
g.close(); sheet(ims,'out/npct_%s.png'%k,cols=4)
