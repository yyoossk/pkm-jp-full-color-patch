import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from h import *
from gbtools import frames
import numpy as np
r=sys.argv[1]
g=GR(f'{r}.gbc',state=f'{r}_inbattle.state')
for i in range(8): g.press('B',4,20)
g.press('B',4,40); g.press('R',8,30); g.press('A',4,80); g.press('R',6,40)
g.shot(f'o/{r}_bag.png')
g.rec(f'o/{r}_throw'); g.press('A',4,20); g.press('A',4,20); g.wait(400); g.stop()
fr=frames(f'o/{r}_throw.rgb')
# 状態異常の ます（16〜18, 8）→ px x 128..152, y 64..72
crops=[]; seen=[]
for i,f in enumerate(fr):
    c=f[60:76,120:160].copy()
    k=c.tobytes()
    if k not in seen: seen.append(k); crops.append((i,c))
print(r,len(crops))
W=Image.new('RGB',(44*min(len(crops),20),20*((len(crops)+19)//20)),'white')
for j,(i,c) in enumerate(crops): W.paste(Image.fromarray(c),((j%20)*44,(j//20)*20))
W.resize((W.width*3,W.height*3),Image.NEAREST).save(f'o/{r}_throwcells.png')
