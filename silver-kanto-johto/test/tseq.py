from h import *
import sys
rom,st,out,seq=sys.argv[1:5]
p=H(rom=rom,state=st); g=p.g
for ch in seq:
    if ch!='.': g.press(ch,6,4)
    for k in range(2): g.wait(8); p.snap()
p.sheet(out,W=12); p.close()
