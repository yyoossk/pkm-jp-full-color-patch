from lib import *
import sys
from gbtools import unique_sheet
rom,tag=sys.argv[1:3]
g=start(rom); go(g,26,3,2); g.wait(30)
g.poke(0xd9f0+0x20,0x08); g.pokes(0xd56f,[0xff,0xff])
e=51**3-1; g.pokes(0xd9f0+8,[e>>16&255,e>>8&255,e&255])
wild(g,129,5); wait_menu(g); g.press('A',4,40)
g.rec(f'/tmp/d3_{tag}'); g.press('A',4,10)
for i in range(60):
    g.wait(20)
    if i%2: g.press('A',4,0)
g.stop(); g.close()
unique_sheet(f'/tmp/d3_{tag}.rgb',f'/tmp/d3_{tag}.png',cols=14)
