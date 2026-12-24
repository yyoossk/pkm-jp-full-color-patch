import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from h import *
rom=sys.argv[1]; tag=sys.argv[2]; mp=sys.argv[3]; x=int(sys.argv[4]); y=int(sys.argv[5]); item=int(sys.argv[6])
g=GR(f'{W}/{rom}.gbc',state=f'{W}/{rom}_ng.state')
givepoke(g,'CYNDAQUIL',30)
script(g,[0x1f,item,1,0x90]); g.wait(60)
warp(g,mp,x,y); g.wait(90)
ps=[g.shot(f'{W}/o/{tag}_0.png')]
g.wait(16); ps.append(g.shot(f'{W}/o/{tag}_1.png'))
g.press('S',6,40); g.press('B',6,60); ps.append(g.shot(f'{W}/o/{tag}_2.png'))
print(tag,'bad',tilecheck(g))
