import os
os.environ['GBWATCHLOG']=os.path.join(os.path.dirname(os.path.abspath(__file__)),'st')+'/'+'watch.log'
from lib import *
g=start('s')
set_party(g,[mon(0x54,10,30,30,[0x21],[30],(20,20,20,20),0x40)])
g.cmd('watch d2ab 2')
trainer_battle(g,1)
g.cmd('wflush'); g.sync(); g.close()
