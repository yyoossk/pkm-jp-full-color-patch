import sys
from PIL import Image
rom=open(sys.argv[1],'rb').read(); out=sys.argv[2]
sps=[int(x) for x in sys.argv[3].split(',')]
def unpack(d):
    px=[[0]*16 for _ in range(16)]
    for t in range(4):
        tx,ty=(t%2),(t//2)
        for r in range(8):
            lo=d[t*16+2*r]; hi=d[t*16+2*r+1]
            for x in range(8): px[ty*8+r][tx*8+x]=((lo>>(7-x))&1)|(((hi>>(7-x))&1)<<1)
    return px
col={0:(255,255,255),1:(255,170,80),2:(200,60,60),3:(0,0,0)}
im=Image.new('RGB',(6*18,len(sps)*18),(80,80,200))
for r,sp in enumerate(sps):
    idx=sp-1; o=(0x50+idx//42)*0x4000+(idx%42)*384; m=(0x57+idx//42)*0x4000+(idx%42)*384
    for f in range(6):
        px=unpack(rom[o+f*64:o+f*64+64]); mk=unpack(rom[m+f*64:m+f*64+64])
        for y in range(16):
            for x in range(16):
                c=col[px[y][x]]
                if px[y][x]==0 and not mk[y][x]&1: c=(0,200,200)
                im.putpixel((f*18+x,r*18+y),c)
im.resize((im.width*6,im.height*6),Image.NEAREST).save(out)
