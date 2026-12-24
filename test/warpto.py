import sys, os; sys.path.insert(0,'.')
from h import *
def warp(rom, dest, wid=0, st='room.st'):
    g=GR(rom,state=st); g.wait(5)
    g.poke(0xD32E+2,wid); g.poke(0xD32E+3,dest)
    goto(g,6,1); walk(g,'R',1); g.wait(150)
    return g
