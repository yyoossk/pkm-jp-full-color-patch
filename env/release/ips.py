# どちらの 元の ROM（初期版・後期版）に 当てても 同じ ROM に なる IPS を 作る
#   python3 ips.py OUT.gbc=PATCH.ips ...   元の ROM は BASES
import sys, zlib, hashlib
#   元の ROM は 環境変数 IPS_BASES（: で 区切る）。ない ときは W/rom の 金の 初期版・後期版
import os
_W = os.environ.get('PKM_WORK', os.path.expanduser('~/pkmwork'))
BASES = os.environ['IPS_BASES'].split(':') if os.environ.get('IPS_BASES') else [
    os.path.join(_W, 'rom', 'Pocket Monsters Kin (Japan) (SGB Enhanced).gbc'),
    os.path.join(_W, 'rom', 'Pocket Monsters Kin (Japan) (Rev A) (SGB Enhanced).gbc')]
def apply(base, ips):
    d=bytearray(base); i=5
    while ips[i:i+3]!=b'EOF':
        o=int.from_bytes(ips[i:i+3],'big'); n=int.from_bytes(ips[i+3:i+5],'big'); i+=5
        if n==0:
            rn=int.from_bytes(ips[i:i+2],'big'); v=ips[i+2]; i+=3; chunk=bytes([v])*rn
        else: chunk=ips[i:i+n]; i+=n
        if len(d)<o+len(chunk): d.extend(b'\0'*(o+len(chunk)-len(d)))
        d[o:o+len(chunk)]=chunk
    return bytes(d)
def make(out, bases):
    L=len(out); diff=bytearray(L)
    for b in bases:
        for k in range(L):
            if out[k]!=(b[k] if k<len(b) else 0): diff[k]=1   # 元の ROM より 後ろは 0 で のばす（パッチを 当てる 道具と 同じ）
    diff[L-1]=1                                              # さいごの バイトは かならず 書く（大きさを あわせる）
    runs=[]; k=0
    while k<L:
        if not diff[k]: k+=1; continue
        s=k
        while k<L and diff[k]: k+=1
        if runs and s-runs[-1][1]<=5: runs[-1][1]=k        # 近い ものは まとめる
        else: runs.append([s,k])
    rec=bytearray(b'PATCH')
    for s,e in runs:
        while s<e:
            n=min(e-s,0xffff); o=s
            if o==0x454f46: o-=1; n+=1
            rec+=o.to_bytes(3,'big')+n.to_bytes(2,'big')+out[o:o+n]; s=o+n
    rec+=b'EOF'; return bytes(rec)
bases=[open(b,'rb').read() for b in BASES]
for a in sys.argv[1:]:
    src,dst=a.split('=',1); out=open(src,'rb').read(); ips=make(out,bases)
    for b in bases: assert apply(b,ips)==out, ('verify',dst)
    open(dst,'wb').write(ips)
    print(dst,len(ips),'%08X'%zlib.crc32(out),hashlib.sha1(out).hexdigest())
