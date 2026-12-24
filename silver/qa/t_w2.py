from lib import *
import sys
rom,v=sys.argv[1],int(sys.argv[2])
g=start(rom); go(g,26,3,2); g.wait(30)
if v&1: g.poke(0xd9f0+0x20,0x08)
if v&2: g.pokes(0xd56f,[0xff,0xff])
if v&4: g.pokes(0xd5ef,[1,5,20,0xff])
if v&8: e=51**3-1; g.pokes(0xd9f0+8,[e>>16&255,e>>8&255,e&255])
g.wait(30); wild(g,129,5); g.wait(200); print(v,g.peek(0xd108), g.peek(0xd151,3))
g.close()
