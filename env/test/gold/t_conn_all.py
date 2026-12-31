# つながり（142組）を 歩いて またいで、その マップの 歩く 人の 絵（止まり・歩き）が VRAM に 正しく あるか
#   python3 t_conn_all.py W/k3.gbc 0 2 と 1 2 を 同時に（W/o/conn_*.json）
# つながり（歩いて となりの マップへ）の あと、歩く 人の 絵（止まり・歩きの コマ）が VRAM に 正しく あるか
import sys, re, json, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from h import *
rom=sys.argv[1]; part=int(sys.argv[2]); nparts=int(sys.argv[3])

dims={}
for l in open(PG+'/constants/map_constants.asm'):
    m=re.match(r'\s*map_const (\w+),\s*(\d+),\s*(\d+)',l)
    if m: dims[m.group(1)]=(int(m.group(2)),int(m.group(3)))
conns=[]; cur=None
for l in open(PG+'/data/maps/attributes.asm'):
    m=re.match(r'\s*map_attributes (\w+), (\w+),',l)
    if m: cur=m.group(2); continue
    m=re.match(r'\s*connection (\w+), (\w+), (\w+), (-?\d+)',l)
    if m and cur: conns.append((cur,m.group(1),m.group(3),int(m.group(4))))
conns=conns[part::nparts]
R=open(rom,'rb').read()
def spr_info(s):
    o=5*0x4000+0x47b0-0x4000+(s-1)*6
    p=R[o]|R[o+1]<<8; size=R[o+2]; bank=R[o+3]; typ=R[o+4]
    return p,size,bank,typ
def check(g):
    us=g.peek(0xd04f,24); tab={us[i*2]:us[i*2+1] for i in range(12) if us[i*2]}
    bad=[]
    for k in range(1,16):
        mo=g.peek(0xd438+k*16,16)
        s=mo[1]; mv=mo[4]
        if not s or s>=0x66 or mv==1: continue   # ポケモン・連れ歩き・人の ポケモン・STILL は とばす
        p,size,bank,typ=spr_info(s)
        if typ!=0 or size!=12*16: continue
        if s not in tab: bad.append((k,hex(s),'not loaded')); continue
        T=tab[s]
        rom_off=bank*0x4000+p-0x4000
        stand=R[rom_off:rom_off+12*16]; walk=R[rom_off+12*16:rom_off+24*16]
        v1=bytes(g.vpeek(0,0x8000+T*16,12*16)); v2=bytes(g.vpeek(0,0x8000+((T+0x80)&0xff)*16,12*16))
        if v1!=stand or v2!=walk: bad.append((k,hex(s),hex(T),'stand' if v1!=stand else '','walk' if v2!=walk else ''))
    return bad
res=[]
for a,d,b,off in conns:
    if a not in MAPS or b not in MAPS: continue
    wa,ha=dims[a]; wb,hb=dims[b]
    # A の 座標で 交わる 所の まん中（off は ブロック。歩数 ＝ ブロック×2）
    if d in ('east','west'):
        lo=max(0,2*off); hi=min(2*ha,2*(off+hb))
        x=2*wa-1 if d=='east' else 0; y=lo; key='R' if d=='east' else 'L'; along=0x0c
    else:
        lo=max(0,2*off); hi=min(2*wa,2*(off+wb))
        y=2*ha-1 if d=='south' else 0; x=lo; key='D' if d=='south' else 'U'; along=0x0f
    g=GR(rom,state=rom.replace('.gbc','_ng.state'))
    givepoke(g,'CYNDAQUIL',20)
    warp(g,a,x,y); g.wait(60)
    g.poke(0xd758,along); g.poke(0xd759,0x47)
    for t in range(hi-lo):
        g.down(key); g.wait(24); g.up(key); g.wait(4)
        if tuple(g.peek(0xd9c6,2))==MAPS[b]: break
        script(g,[0x68,0,0x58,0xd7,0x90]); g.wait(24)
    g.wait(90)
    now=tuple(g.peek(0xd9c6,2)); ok=now==MAPS[b]
    bad=check(g)
    res.append((a,d,b,ok,bad)); print(a,d,b,'reached' if ok else 'NOT', bad, flush=True)
    g.close()
json.dump(res,open(f'{W}/o/conn_{part}.json','w'))
