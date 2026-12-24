# リリース用の ファイルを 作る：4つの 版の ROM・ips・リリース用 zip（日本語の ファイル名が こわれない）と、CRC32・SHA-1 の 表示
#   python3 env/release/crystal_release.py OUTDIR
# base.gbc（元の ROM。CRC32 270C4ECC）を crystal の フォルダに 置いて おく。rgbds（rgbasm など）が PATH に いる。
import sys, os, subprocess, zlib, hashlib, zipfile
E = os.path.dirname(os.path.abspath(__file__))
here = os.path.join(E, '..', '..', 'crystal'); os.chdir(here)
out = os.path.abspath(sys.argv[1]); os.makedirs(out, exist_ok=True)
P = 'ポケットモンスター クリスタル 追加機能パッチ'
eds = [('通常版', 'ポケットモンスター クリスタル 追加機能', 'buildlist.txt', []),
       ('60fps版', 'ポケットモンスター クリスタル 追加機能 60fps', 'buildlist.txt', ['src/fps60.asm']),
       ('251匹そろう版', 'ポケットモンスター クリスタル 251匹そろう版', 'buildlist251.txt', []),
       ('251匹そろう版 60fps', 'ポケットモンスター クリスタル 251匹そろう版 60fps', 'buildlist251.txt', ['src/fps60.asm'])]
procs = []
for folder, name, lst, extra in eds:
    rom = f'{out}/{name}.gbc'
    procs.append(subprocess.Popen(['python3', 'build.py', rom] + open(lst).read().split() + extra,
                                  env=dict(os.environ, OBJDIR=f'{out}/obj_{len(procs)}')))   # 同時に 組むので obj を わける
assert all(p.wait() == 0 for p in procs)
import shutil
zp = f'{out}/zp'; shutil.rmtree(zp, ignore_errors=True)
for folder, name, lst, extra in eds:
    rom = f'{out}/{name}.gbc'; os.makedirs(f'{zp}/{folder}')
    subprocess.run(['python3', 'mkips.py', 'base.gbc', rom, f'{zp}/{folder}/{name}.ips'], check=True)
    d = open(rom, 'rb').read()
    print(f'{folder}\t{zlib.crc32(d):08X}\t{hashlib.sha1(d).hexdigest()}')
subprocess.run(['python3', f'{E}/mkzip.py', f'{out}/{P}.zip', zp, P], check=True)
print('zip:', f'{out}/{P}.zip')
