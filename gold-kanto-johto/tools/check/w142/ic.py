import sys; sys.path.insert(0,'/home/claude/repo/gold-kanto-johto/tools')
import kit_p137_icons as P
from PIL import Image
pal=[(255,255,255),(160,160,255),(255,120,80),(0,0,0)]
def img(px,mk=None):
    im=Image.new('RGB',(16,16))
    for y in range(16):
        for x in range(16):
            c=pal[px[y][x]]
            if px[y][x]==0: c=(255,255,255) if (mk and mk[y][x]) else (0,160,0)
            im.putpixel((x,y),c)
    return im
out=Image.new("RGB",(48*9,48*14),(80,80,80))
for r,(rom) in enumerate(['/home/claude/work/out/g135.gbc','/home/claude/work/out/gold_full.gbc']):
    g=open(rom,'rb').read()
    for i,sp in enumerate((6,25,26,76,137,131,130)):
        idx=sp-1; o=(0x60+idx//42)*0x4000+(idx%42)*384; m=(0x67+idx//42)*0x4000+(idx%42)*384
        mi=(0x40+sp//128)*0x4000+(sp%128)*128
        for f in range(6):
            px=P.unpack(g[o+f*64:o+(f+1)*64]); mk=P.unpack(g[m+f*64:m+(f+1)*64])
            out.paste(img(px,mk).resize((48,48),0),(f*48, (i*2+r)*48 if False else (r*7+i)*48))
        for f in range(2):
            px=P.unpack(g[mi+f*64:mi+(f+1)*64]); out.paste(img(px).resize((48,48),0),((7+f)*48,(r*7+i)*48))
out.save('/tmp/w142/icons.png')
