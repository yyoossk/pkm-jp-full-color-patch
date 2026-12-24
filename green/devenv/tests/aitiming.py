# 相手が わざを 決める 時：まひの まま はじめて まひなおし を 使う。治した ターンに また まひに された 回数
from lib import *
k,turns=sys.argv[1],int(sys.argv[2])
g=start(k)
set_party(g,[mon(0x54,50,300,300,[0x96],[30],(40,200,10,40),0x40)])  # はねる
g.pokes(wNumBagItems,[1,0x0f,99,0xff])
g.poke(wTrainerNo,1); g.poke(wCurOpponent,0xc8+2)  # むしとりしょうねん
for i in range(100):
    if g.peek(wIsInBattle)[0]: break
    g.wait(10)
to_menu(g)
TW,TK=0x56,0x21
log=[]; ims=[]
for t in range(turns):
    g.pokes(wEnemyMonMoves,[TW,TK,0,0]); g.pokes(wEnemyMonPP,[30,30,0,0])
    g.pokes(wEnemyMonHP,g.peek(wEnemyMonMaxHP,2)); g.pokes(wBattleMonHP,[1,44])
    healed=bool(g.peek(wBattleMonStatus)[0])
    if healed:
        g.press('R',4,20); g.press('A',4,50); g.press('A',4,50); g.press('A',4,80)
    else:
        g.press('L',4,20); g.press('A',4,30); g.press('A',4,60)
    for i in range(60):
        g.press('A',4,20)
        if healed and os.environ.get('SHOTS'): ims.append(shotim(g))
        if menu_up(g): break
    after=g.peek(wBattleMonStatus)[0]
    log.append(('H' if healed else '-')+(':P' if after else ':0'))
print(k,tag(),'heal-turn re-paralyzed',log.count('H:P'),'heal-turn ok',log.count('H:0'),'other',log.count('-:P'),log.count('-:0'))
g.close()
if ims: sheet(ims[:64],f'st/ait_{k}_{tag()}.png')
