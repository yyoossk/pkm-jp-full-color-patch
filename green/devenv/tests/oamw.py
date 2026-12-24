import os
os.environ['GBWATCHLOG']=os.path.join(os.path.dirname(os.path.abspath(__file__)),'st')+'/'+'oamw.log'
from lib import *
g=start('f')
g.poke(0xff8b,0x80); g.poke(0xd3ae,0); g.poke(0xd2e4,2); g.poke(0xd6ac,g.peek(0xd6ac)[0]|8)
g.wait(200)
o=g.peek(0xc300,64)
print(' '.join(f'{o[i]:02x}{o[i+1]:02x}{o[i+2]:02x}{o[i+3]:02x}' for i in range(0,64,4)))
g.cmd('watch c303 60'); g.wait(3); g.cmd('wflush'); g.sync(); g.close()
