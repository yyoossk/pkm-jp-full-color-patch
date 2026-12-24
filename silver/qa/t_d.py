from lib import *
import sys
rom,tag=sys.argv[1:3]
g=start(rom); go(g,26,3,2); g.wait(30)
g.poke(0xd9f0+0x20,0x08); g.pokes(0xd56f,[0xff,0xff])
e=51**3-1; g.pokes(0xd9f0+8,[e>>16&255,e>>8&255,e&255])
g.pokes(0xd5ef,[1,5,20,0xff]); wild(g,129,5)
wait_menu(g); g.press('A',4,40); g.press('A',4,10)
c0=g.peek(0xc3a9)[0]; n=0
for i in range(400):
    g.wait(5)
    t=g.peek(0xc3a0+9,1)[0]
    if t!=c0 and g.peek(0xc3a0+20*8+9,1)[0]!=g.peek(0xc3a0+20*8+10,1)[0] and n==0:
        pass
    if g.peek(0xc3a0+20*11+19)[0] in (0x7e,0x7d,0x79,0x7a,0x7b,0x7c) and g.peek(0xc3a0+9)[0]==0x79:
        g.wait(30); print('vram',g.vpeek(1,0x9900,20),g.vpeek(1,0x9d00,20)); g.shot(f'/tmp/d_{tag}_box.png'); print('box',i, g.peek(0xc3a0+160,20), g.peek(0xcccd+160,20)); g.press('A',4,40); g.shot(f'/tmp/d_{tag}_after.png'); print(g.peek(0xc3a0+160,20), g.peek(0xcccd+160,20)); break
    if i%8==7: g.press('A',4,0)
g.close()
