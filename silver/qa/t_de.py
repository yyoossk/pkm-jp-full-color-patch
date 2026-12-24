from lib import *
import sys
rom,tag,mode=sys.argv[1:4]
g=start(rom); go(g,26,3,2); g.wait(30)
g.poke(0xd9f0+0x20,0x08); g.pokes(0xd56f,[0xff,0xff])
if mode=='lv':
    e=51**3-1; g.pokes(0xd9f0+8,[e>>16&255,e>>8&255,e&255])
g.pokes(0xd5ef,[1,5,20,0xff])
wild(g,129,5) if mode=='lv' else wild(g,249,70)
print('menu',wait_menu(g)); g.wait(10); g.shot(f'/tmp/de_{tag}_{mode}_menu.png')
if mode=='lv':
    g.press('A',4,40); g.press('A',4,10)
    g.rec(f'/tmp/de_{tag}_{mode}')
    for i in range(60):
        g.wait(10)
        if i%4==3: g.press('A',4,0)
    g.stop()
else:
    # ボールを 2回（リュック → ボールの ポケット → つかう）。モンスターボール を 99こ
    g.rec(f'/tmp/de_{tag}_{mode}')
    for k in range(2):
        g.press('R',4,20); g.press('A',4,150); g.press('R',4,40); g.press('A',4,40); g.press('A',4,10)
        for i in range(40):
            g.wait(10)
            if 0xed in bytes(g.peek(0xc3a0+20*12,20*6)): break
    g.stop()
g.close()
