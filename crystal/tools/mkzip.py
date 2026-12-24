# 使い方：python3 tools/mkzip.py OUT.zip ファイル1 zipの中の名前1 ファイル2 zipの中の名前2 ...
# 日本語の ファイル名が どこで 解凍しても こわれない zip（UTF-8 の 印 0x800 つき）
import zipfile, sys
out=sys.argv[1]; pairs=sys.argv[2:]
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
    for i in range(0,len(pairs),2):
        zi=zipfile.ZipInfo(pairs[i+1],date_time=(2026,12,21,12,0,0)); zi.flag_bits|=0x800; zi.compress_type=zipfile.ZIP_DEFLATED
        z.writestr(zi,open(pairs[i],'rb').read())
