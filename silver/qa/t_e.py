from lib import *
import sys
rom,tag=sys.argv[1:3]
g=start(rom); go(g,26,3,2); g.wait(30)
g.poke(0xd9f0+0x20,0x08); g.pokes(0xd5ef,[1,5,20,0xff]); wild(g,249,70)
wait_menu(g); g.wait(10)
print('menu T',g.peek(0xc3a0+160+9,11),'A',g.peek(0xcccd+160+9,11),'V',g.vpeek(1,0x9909,11))
g.press('R',4,20); g.press('A',4,150); g.press('R',4,40); g.press('A',4,40); g.press('A',4,4)
for i in range(12):
    g.wait(8); print(i,'W',g.peek(0xc508+160+9,11),'T',g.peek(0xc3a0+160+9,11),'A',g.peek(0xcccd+160+9,11),'V',g.vpeek(1,0x9909,11))
g.shot(f'/tmp/e_{tag}.png'); g.close()
