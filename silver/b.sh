#!/bin/bash
# 組み立て（t：通常版・t60：60fps版、引数 251 で 251匹そろう版 e・e60 も）。silver/ の 中で ./b.sh [251]
# 2つずつ 同時に 組み立て、できた ROM の CRC32 を 出す（組み立て方.txt の 値と くらべる）。ログは /tmp/b_*.log
rm -f t.gbc t60.gbc e.gbc e60.gbc
export POKEGOLD=pokegold/   # RGBDS（rgbds の フォルダ/）は PATH に なければ 先に export
python3 build.py t.gbc $(cat buildlist.txt) > /tmp/b_t.log 2>&1 &
python3 build.py t60.gbc src/fps60.asm $(cat buildlist.txt) > /tmp/b_t60.log 2>&1 &
wait
if [ "$1" = 251 ]; then
python3 build.py e.gbc $(cat buildlist251.txt) > /tmp/b_e.log 2>&1 &
python3 build.py e60.gbc src/fps60.asm $(cat buildlist251.txt) > /tmp/b_e60.log 2>&1 &
wait
fi
python3 - "$1" <<'P'
import zlib,sys
for f in ['t','t60']+(['e','e60'] if sys.argv[1:]==['251'] else []):
    try: print(f+'.gbc','%08X'%zlib.crc32(open(f+'.gbc','rb').read()))
    except Exception as e: print(f,'ERROR',open('/tmp/b_%s.log'%f).read()[-800:])
P
