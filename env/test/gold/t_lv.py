import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from h import *
r=sys.argv[1]
g=GR(f'{r}.gbc',state=f'{r}_inbattle.state')
ps=[]
for i in range(80):
    g.press('A',4,16)
    t=g.peek(0xc3a9,10)
    if i%6==0: ps.append(g.shot(f'o/{r}_lv{i}.png'))
    if t[0]!=0x7f and t[9]!=0x7f and g.peek(0xc3a9+20*8,1)[0] not in (0x7f,):
        g.wait(10); ps.append(g.shot(f'o/{r}_lvbox.png')); print(r,'box at',i, [hex(x) for x in t]); break
g.press('A',4,40); ps.append(g.shot(f'o/{r}_lvafter.png'))
for j in range(4):
    g.press('A',4,30); ps.append(g.shot(f'o/{r}_lvafter{j}.png'))
sheet(ps[-8:],f'o/{r}_lv.png',cols=4,scale=2)
