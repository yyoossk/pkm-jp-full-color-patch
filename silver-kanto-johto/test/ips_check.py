import sys,zlib,hashlib
def apply(rom,ips):
    r=bytearray(rom); p=5
    assert ips[:5]==b'PATCH'
    while ips[p:p+3]!=b'EOF':
        o=int.from_bytes(ips[p:p+3],'big'); n=int.from_bytes(ips[p+3:p+5],'big'); p+=5
        if n==0:
            rl=int.from_bytes(ips[p:p+2],'big'); v=ips[p+2]; p+=3
            if len(r)<o+rl: r+=bytes(o+rl-len(r))
            r[o:o+rl]=bytes([v])*rl
        else:
            if len(r)<o+n: r+=bytes(o+n-len(r))
            r[o:o+n]=ips[p:p+n]; p+=n
    if len(ips)>=p+6: 
        t=int.from_bytes(ips[p+3:p+6],'big'); r=r[:t]
    return bytes(r)
for base in ('roms/gin0.gbc','roms/gin1.gbc'):
  for f in ('build/ポケットモンスター 銀 カントー＆ジョウト.ips','build/ポケットモンスター 銀 カントー＆ジョウト_時計機能なし版.ips'):
    out=apply(open(base,'rb').read(),open(f,'rb').read())
    print(base,f.split('/')[-1],'%08X'%zlib.crc32(out),hashlib.sha1(out).hexdigest(),len(out))
