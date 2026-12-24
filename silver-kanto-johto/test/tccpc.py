from h import *
p=H(); g=p.g
for x in (0,1):
    p.warp(25,12,2,x); g.wait(30); g.press('U',2,10); g.press('A',4,40); p.snap(); g.press('A',4,60); p.snap(); g.press('B',4,60); g.press('B',4,60)
p.sheet('ccpc.png',W=4); p.close()
