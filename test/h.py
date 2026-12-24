import sys, os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'harness','python'))
from gr import GR
from PIL import Image
def walk(g,d,n):
    for _ in range(n): g.down(d); g.wait(16); g.up(d); g.wait(2)
def pos(g): y,x=g.peek(0xD2E0,2); return x,y
def mapid(g): return g.peek(0xD2DD,1)[0]
def goto(g,tx,ty,maxsteps=60):
    for _ in range(maxsteps):
        x,y=pos(g)
        if (x,y)==(tx,ty): return True
        if y!=ty:
            d='U' if ty<y else 'D'; walk(g,d,1); g.wait(4)
            if pos(g)==(x,y):
                walk(g,'L' if tx<x else 'R',1); g.wait(4)
        else:
            d='L' if tx<x else 'R'; walk(g,d,1); g.wait(4)
            if pos(g)==(x,y): walk(g,'U' if ty<y else 'D',1); g.wait(4)
    return False
def sheet(ims,out,cols=8):
    W=Image.new('RGB',(168*cols,152*((len(ims)+cols-1)//cols)),'white')
    for i,im in enumerate(ims): W.paste(im,((i%cols)*168,(i//cols)*152))
    W.save(out)
