#!/usr/bin/env python3
# リリース用の zip を 作る。版ごとに 1つの IPS（1.0・1.1 の どちらの 元の ROM に 当てても 同じ ROM に なる）。
# 使い方: python3 tools/mkrel.py バージョン 1.0の元のROM 1.1の元のROM [出す フォルダ]
#   例: python3 tools/mkrel.py 1.14.0 midori10.gb midori11.gb rel
#   先に python3 tools/build.py で out/ に 12種類の ROM を 作って おく。
#   zip の 中は フォルダ分けした IPS だけ。日本語の ファイル名が こわれないように UTF-8 の 印を つける。
import os, sys, zipfile, zlib
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); import ips
VER, A_PATH, B_PATH = sys.argv[1], sys.argv[2], sys.argv[3]
DEST = sys.argv[4] if len(sys.argv) > 4 else 'rel'
OUT = os.path.join(os.path.dirname(HERE), 'out')
A = open(A_PATH, 'rb').read(); B = open(B_PATH, 'rb').read()
assert zlib.crc32(A) == 0xBAEACD2B, '1.0 の 元の ROM が ちがう'
assert zlib.crc32(B) == 0x37AE8DC4, '1.1 の 元の ROM が ちがう'
TOP = 'ポケットモンスター緑フルカラー'
LAYOUT = [
    ('1_完全版/初代グラフィック版', '初代グラフィックフルカラー'),
    ('1_完全版/金銀グラフィック版', 'フルカラー'),
    ('2_カラー化のみ/初代グラフィック版', '初代グラフィックフルカラー_カラー化のみ'),
    ('2_カラー化のみ/金銀グラフィック版', 'フルカラー_カラー化のみ'),
    ('3_60fps版/1_完全版/初代グラフィック版', '初代グラフィックフルカラー_60fps'),
    ('3_60fps版/1_完全版/金銀グラフィック版', 'フルカラー_60fps'),
    ('3_60fps版/2_カラー化のみ/初代グラフィック版', '初代グラフィックフルカラー_カラー化のみ_60fps'),
    ('3_60fps版/2_カラー化のみ/金銀グラフィック版', 'フルカラー_カラー化のみ_60fps'),
    ('4_151匹そろう版/60fps版/初代グラフィック版', '初代グラフィックフルカラー_151匹そろう版_60fps'),
    ('4_151匹そろう版/60fps版/金銀グラフィック版', 'フルカラー_151匹そろう版_60fps'),
    ('4_151匹そろう版/初代グラフィック版', '初代グラフィックフルカラー_151匹そろう版'),
    ('4_151匹そろう版/金銀グラフィック版', 'フルカラー_151匹そろう版'),
]
def same(i, rom): return i < len(A) and A[i] == rom[i] and B[i] == rom[i]
def mk(rom):
    # 1.0 か 1.1 の どちらかで ちがう バイトを すべて 書く
    out = bytearray(b'PATCH'); i = 0
    while i < len(rom):
        if same(i, rom): i += 1; continue
        j = i
        while j < len(rom) and j - i < 0xffff and not (same(j, rom) and (j + 1 >= len(rom) or same(j + 1, rom))): j += 1
        st = i
        if st == 0x454f46: st -= 1 # "EOF" と まちがえない
        out += st.to_bytes(3, 'big') + (j - st).to_bytes(2, 'big') + rom[st:j]; i = j
    out += b'EOF'; return bytes(out)
os.makedirs(DEST, exist_ok=True)
zp = os.path.join(DEST, TOP + '_Ver.%s.zip' % VER)
with zipfile.ZipFile(zp, 'w', zipfile.ZIP_DEFLATED) as z:
    for folder, ed in LAYOUT:
        rom = open(os.path.join(OUT, 'ポケットモンスター緑' + ed + '.gbc'), 'rb').read()
        p = mk(rom)
        assert ips.apply(A, p) == rom and ips.apply(B, p) == rom, ed
        name = f'{TOP}/{folder}/ポケットモンスター緑{ed}.ips'
        z.writestr(name, p)
        print('%08X' % zlib.crc32(rom), len(p), name)
z = zipfile.ZipFile(zp)
assert all(i.flag_bits & 0x800 for i in z.infolist())
print(zp, len(z.namelist()), 'ファイル')
