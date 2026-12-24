import os, sys
SK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'sameboy-harness','python'))
from gr import GR
ROM=os.path.join(SK,'build','銀カントー＆ジョウト.gbc')
g=GR(ROM)
g.wait(600)
for i in range(6): g.press('S',4,60)
g.shot('a0.png')
for i in range(3): g.press('A',4,60)
g.shot('a1.png')
g.close()
