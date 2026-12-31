# そらをとぶ の アイコンの 色・したじき：python3 t_fly.py k3 SCYTHER [shiny]（W/o/fly_*.png・.rgb）
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from h import *
r=sys.argv[1]; mon=sys.argv[2]; shiny=len(sys.argv)>3
g=newgame(f'{W}/{r}.gbc',f'{W}/{r}_ng.state')
givepoke(g,mon,40)
g.poke(0xd9f2,19)   # わざ1 そらをとぶ
if shiny: g.poke(0xda05,0xaa); g.poke(0xda06,0xaa)   # DVs 色ちがい（攻撃10・防御10・すばやさ10・とくしゅ10）
sc=[0x36,31,0, 0x36,64,0, 0x36,65,0, 0x36,66,0, 0x90]
script(g,sc); g.wait(30)
warp(g,'CHERRYGROVE_CITY',17,7); g.wait(90)
g.press('S',8,40); g.press('A',4,60)   # ポケモン
g.press('A',4,40)                       # 1匹め
g.shot(f'{W}/o/fly_{r}_{mon}_m.png')
g.press('A',4,90)                       # そらをとぶ
g.shot(f'{W}/o/fly_{r}_{mon}_map.png')
g.press('R',4,30); g.shot(f'{W}/o/fly_{r}_{mon}_map2.png')
g.rec(f'{W}/o/fly_{r}_{mon}'); g.press('A',4,20); g.wait(400); g.stop()
g.shot(f'{W}/o/fly_{r}_{mon}_end.png'); print(r,'end pals',g.pals()); g.save_state(f'{W}/o/flyend_{r}.state')
import numpy as np
from gbtools import frames
fr=frames(f'{W}/o/fly_{r}_{mon}.rgb')
sel=[fr[i] for i in range(0,len(fr),12)][:40]
from PIL import Image
S=Image.new('RGB',(164*10,148*((len(sel)+9)//10)),'white')
for k,f in enumerate(sel): S.paste(Image.fromarray(f),((k%10)*164,(k//10)*148))
S.save(f'{W}/o/fly_{r}_{mon}.png')
g.press('D',8,40); g.press('D',8,40); g.shot(f'{W}/o/fly_{r}_{mon}_walk.png')
