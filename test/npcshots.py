import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from h import *
import warpto
from PIL import Image
spots=[(0x37,0,'UU'),(0x97,0,'UU'),(0x95,0,'UU'),(0x5A,0,'UU'),(0x3A,0,'UUUL'),(0x07,0,'RR'),(0x07,4,'LLLDD'),(0x07,6,'RRRR')]
rows=[]
for k,rom in [('prev_full_kin','prev/full_kin.gbc'),('full_kin','../out/full_kin.gbc')]:
    row=[]
    for m,w,keys in spots:
        g=warpto.warp(rom,m,w,f'st/{k}.st'); g.wait(40)
        for d in keys: walk(g,d,1)
        g.wait(40); g.shot('out/s.png'); row.append(Image.open('out/s.png').copy()); g.close()
    rows.append(row)
W=Image.new('RGB',(len(spots)*164-4,2*148-4),'white')
for r,row in enumerate(rows):
    for i,im in enumerate(row): W.paste(im,(i*164,r*148))
W.save('out/npc_compare.png')
