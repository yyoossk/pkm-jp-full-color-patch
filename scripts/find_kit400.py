#!/usr/bin/env python3
"""ピカチュウ Ver.4.00 のキット（戦闘の直し・個数の10ずつ・町のポケモンの絵）で使う、版ごとの番地をさがして表示する"""
import re, sys
def rd(d,b,a,n=2): o=b*0x4000+(a-0x4000 if b else a); return d[o:o+n]
def w(d,b,a): return int.from_bytes(rd(d,b,a),'little')
def one(d,pat,lo=0,hi=0x4000):
    m=[x.start() for x in re.finditer(pat,d[lo:hi],re.S)]
    assert len(m)==1,(pat,m); return lo+m[0]
def run(v):
    d=open(f'base/{v}.gbc','rb').read()
    a151=v.startswith('all151'); mo=3 if a151 else 0
    o={}
    o['SaveScreenTilesToBuffer1']=w(d,0xF,0x427B)
    o['WaitForTextScrollButtonPress']=w(d,0x15,0x540F)
    o['LoadScreenTilesFromBuffer1']=w(d,0x15,0x5412)
    o['AddNTimes']=one(d,rb'\xa7\xc8\x09\x3d\x20\xfc\xc9')
    o['CopyData']=w(d,3,0x5CB7+mo)
    b5=d[5*0x4000:6*0x4000]
    o['FarCopyData2']=int.from_bytes(b5[one(b5,rb'\x78\x06\x00\xcd..\xd1\xe1')+4:][:2],'little')
    o['CopyVideoData']=int.from_bytes(b5[one(b5,rb'\xcb\x31\xcd..\xe1\xc1')+3:][:2],'little')
    q=one(d,rb'\xcd..\xf0\xb3\xcb\x47\xc2..\xcb\x4f\xc2..\xcb\x77\x20.\xcb\x7f\x20.\x18.')
    o['QtyLoop']=q; o['QtyA']=w(d,0,q+8); o['QtyB']=w(d,0,q+13)
    o['QtyNew']=q+0x19+0x1C  # .handleNewQuantity（.incrementQuantity から +$1C）
    assert rd(d,0,o['QtyNew']-4,4)==b'\xfa\x7e\xcf\x77', rd(d,0,o['QtyNew']-4,4).hex()
    sites=[m.start() for m in re.finditer(rb'\x06\x05\x21\x5b\x78\xcd',d[:0x4000])]
    assert len(sites)==3,sites
    for i,s in enumerate(sites): o[f'IMSFar{i}']=s
    o['IMSText']=one(d,rb'\x3e\x05\xe0\xb8\xea\x00\x20\xcd\x5b\x78')
    o['MED_OFS']=mo
    o['ItemUseNoEffect']=w(d,3,0x5E80+mo)
    return o
if __name__=='__main__':
    for v in sys.argv[1:]:
        o=run(v)
        print(v,' '.join(f'{k}={x:04X}' for k,x in o.items()))
