from lib import *
import sys
rom,tag=sys.argv[1:3]
g=start(rom); go(g,26,3,2); g.wait(30)
g.poke(0xd9f0+0x20,0x08); g.pokes(0xd56f,[0xff,0xff])
e=51**3-1; g.pokes(0xd9f0+8,[e>>16&255,e>>8&255,e&255])
g.pokes(0xd5ef,[1,5,20,0xff]); g.wait(30); wild(g,129,5); g.wait(60); print("bm",g.peek(0xd108))
wait_menu(g); g.press('A',4,40); g.press('A',4,10)
for i in range(40):
    g.wait(30)
    if g.peek(0xc3a0+9)[0]==0x79: g.wait(40); break
    if i%2: g.press('A',4,0)
g.wait(60); g.shot(f'/tmp/d_{tag}_box.png'); print(g.pc(), g.vpeek(1,0x9900,20))
g.press('A',4,8); g.wait(12); g.shot(f'/tmp/d_{tag}_after.png'); print(g.pc(), g.vpeek(1,0x9900,20))
g.close()
