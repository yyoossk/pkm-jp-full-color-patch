# カモネギの 連れ歩きを 4方向に 歩かせる：python3 t_farf.py k3
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from h import *
r=sys.argv[1]
g=newgame(f'{W}/{r}.gbc',f'{W}/{r}_ng.state')
givepoke(g,'FARFETCH_D',20)
warp(g,'ROUTE_29',30,10); g.wait(90)
ps=[]
for k in ['L','L','U','U','R','R','D','D']:
    g.press(k,16,10); ps.append(g.shot(f'{W}/o/farf_{r}_{len(ps)}.png'))
from PIL import Image
S=Image.new('RGB',(8*164,148),'white')
for i,p in enumerate(ps): S.paste(Image.open(p).convert('RGB'),(i*164,0))
S.crop((0,0,8*164,148)).save(f'{W}/o/farf_{r}.png')
