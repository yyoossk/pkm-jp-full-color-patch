# 日本語の ファイル名が こわれない zip（UTF-8 の しるし つき）
import sys, os, zipfile
zp, src, root = sys.argv[1:4]
with zipfile.ZipFile(zp,'w',zipfile.ZIP_DEFLATED) as z:
    for d,_,fs in sorted(os.walk(src)):
        rel=os.path.relpath(d,src); arcd=root+'/' if rel=='.' else os.path.join(root,rel)+'/'
        zd=zipfile.ZipInfo(arcd, date_time=(2026,12,22,0,0,0)); zd.flag_bits|=0x800; zd.external_attr=0o40755<<16|0x10
        z.writestr(zd, b'')
        for f in sorted(fs):
            p=os.path.join(d,f); arc=os.path.join(root, os.path.relpath(p,src))
            zi=zipfile.ZipInfo(arc, date_time=(2026,12,22,0,0,0)); zi.flag_bits|=0x800; zi.compress_type=zipfile.ZIP_DEFLATED
            z.writestr(zi, open(p,'rb').read())
