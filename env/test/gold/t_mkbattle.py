# t_lv.py・t_ball.py の 前に：{r}_bt.state（29ばんどうろ・どくの ヒノアラシ Lv30・つぎの レベルの 少し 前・ひのこ・モンスターボール 10こ）と
# {r}_inbattle.state（野生の コラッタ Lv2 との 戦闘の はじめ）を 作る。例：python3 t_mkbattle.py k1
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from h import *
r=sys.argv[1]
g=newgame(f'{r}.gbc',f'{r}_ng.state')
givepoke(g,'CYNDAQUIL',30)
script(g,[0x1f,5,10,0x90]); g.wait(60)            # モンスターボール ×10
warp(g,'ROUTE_29',30,8); g.wait(60)
g.poke(0xda10,8)                                   # 1匹目：どく
e=24290; g.poke(0xd9f8,e>>16); g.poke(0xd9f9,(e>>8)&255); g.poke(0xd9fa,e&255)   # Lv31 の 少し 前
g.poke(0xd9f2,52); g.poke(0xda07,25)               # わざ1：ひのこ
g.save_state(f'{r}_bt.state')
script(g,[0x5c,MON['RATTATA'],2,0x5e,0x5f,0x90]); g.wait(200)
for i in range(6): g.press('A',4,30)
g.save_state(f'{r}_inbattle.state'); g.close()
print('OK', f'{r}_bt.state', f'{r}_inbattle.state')
