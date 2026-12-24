# リリース用の ファイルを 作る：4つの 版の ROM・ips・リリース用 zip（日本語の ファイル名が こわれない）と、CRC32・SHA-1 の 表示
#   cd crystal && python3 tools/release.py OUTDIR
# base.gbc（元の ROM。CRC32 270C4ECC）を crystal の フォルダに 置いて おく。rgbds（rgbasm など）が PATH に いる。
import sys, os, subprocess, zlib, hashlib, zipfile
here = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(here)
out = os.path.abspath(sys.argv[1]); os.makedirs(out, exist_ok=True)
P = 'ポケットモンスター クリスタル 追加機能パッチ'
eds = [('通常版', 'ポケットモンスター クリスタル 追加機能', 'buildlist.txt', []),
       ('60fps版', 'ポケットモンスター クリスタル 追加機能 60fps', 'buildlist.txt', ['src/fps60.asm']),
       ('251匹そろう版', 'ポケットモンスター クリスタル 251匹そろう版', 'buildlist251.txt', []),
       ('251匹そろう版 60fps', 'ポケットモンスター クリスタル 251匹そろう版 60fps', 'buildlist251.txt', ['src/fps60.asm'])]
procs = []
for folder, name, lst, extra in eds:
    rom = f'{out}/{name}.gbc'
    procs.append(subprocess.Popen(['python3', 'build.py', rom] + open(lst).read().split() + extra))
assert all(p.wait() == 0 for p in procs)
pairs = []
for folder, name, lst, extra in eds:
    rom = f'{out}/{name}.gbc'; ips = f'{out}/{name}.ips'
    subprocess.run(['python3', 'mkips.py', 'base.gbc', rom, ips], check=True)
    d = open(rom, 'rb').read()
    print(f'{folder}\t{zlib.crc32(d):08X}\t{hashlib.sha1(d).hexdigest()}')
    pairs += [ips, f'{P}/{folder}/{name}.ips']
subprocess.run(['python3', 'tools/mkzip.py', f'{out}/{P}.zip'] + pairs, check=True)
print('zip:', f'{out}/{P}.zip')
