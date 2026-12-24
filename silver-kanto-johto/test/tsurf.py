from h import *
p=H(); g=p.g
p.warp(6,5,30,8)
g.poke(0xD682,4); p.warp(6,5,30,8)
p.snap(); p.step('L'); p.snap(); p.step('D'); p.snap()
print(p.pos(), g.peek(0xD682,1))
p.sheet('surf.png',W=3); p.close()
