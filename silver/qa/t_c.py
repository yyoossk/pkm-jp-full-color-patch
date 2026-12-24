from lib import *
import sys
rom,tag=sys.argv[1:3]
g=start(rom); go(g,26,3,2); g.wait(30)
for k in 'DDLL': step(g,k)
step(g,'U'); g.wait(20)   # 上へ 歩いた（wPlayerStepDirection＝上）
print('before pl',pos(g),'fw',fwpos(g), 'dir',g.peek(0xd14e)[0] if False else '')
g.pokes(0xd1e7,[0xff,0xff])   # follow を はずす
# applymovement PLAYER, $d760 : step_right ×3（$0f）, step_end（$47）
g.pokes(0xd760,[0x0f,0x0f,0x0f,0x47])
script(g,[0x68,0,0x60,0xd7, 0x90])
g.wait(150); print('after pl',pos(g),'fw',fwpos(g)); g.shot(f'/tmp/c_{tag}.png')
for k in 'RR': step(g,k)
g.wait(30); print('walk pl',pos(g),'fw',fwpos(g)); g.shot(f'/tmp/c_{tag}_1.png')
g.close()
