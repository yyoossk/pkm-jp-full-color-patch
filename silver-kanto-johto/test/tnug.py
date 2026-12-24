from h import *
p=H(); g=p.g
p.warp(25,12,2,1); g.wait(30); g.press('U',2,10); g.press('A',4,40); p.snap(); g.press('A',4,60); p.snap(); g.press('A',4,60); p.snap()
print('items', g.peek(0xD5AA,4))
g.press('B',4,40); p.warp(25,12,2,0); g.wait(30); g.press('U',2,10); g.press('A',4,40); p.snap()
p.sheet('nug.png',W=4); p.close()
