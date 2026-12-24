#!/usr/bin/env python3
# ROM の 一部を 逆アセンブルして 見る。使い方: python3 tools/dis.py ROM BANK(16進) ADDR(16進) 命令の数
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sm83 import decode
rom = open(sys.argv[1], 'rb').read()
bank = int(sys.argv[2], 16); addr = int(sys.argv[3], 16); n = int(sys.argv[4])
def off(a): return a if a < 0x4000 else bank * 0x4000 + a - 0x4000
for _ in range(n):
    o = off(addr)
    r = decode(rom, o)
    if not r:
        print(f'{bank:02X}:{addr:04X}  {rom[o]:02x}        db ${rom[o]:02x}'); addr += 1; continue
    fmt, ln, val = r
    raw = ' '.join(f'{x:02x}' for x in rom[o:o + ln])
    s = fmt
    if val is not None:
        if 'e8' in fmt:
            t = addr + 2 + (val - 256 if val > 127 else val); s = fmt.replace('e8', f'${t:04x}')
        elif 'a16' in fmt: s = fmt.replace('a16', f'${val:04x}')
        elif 'n16' in fmt: s = fmt.replace('n16', f'${val:04x}')
        elif 'a8' in fmt: s = fmt.replace('a8', f'$ff{val:02x}')
        elif 'n8' in fmt: s = fmt.replace('n8', f'${val:02x}')
    print(f'{bank:02X}:{addr:04X}  {raw:<9} {s}')
    addr += ln
