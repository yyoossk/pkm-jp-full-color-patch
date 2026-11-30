"""crystal_kj7.gbc：kj6 に 第131弾の MOD 側（スクリプト）の 直しを 当てる（キットの p131_*.py を そのまま 使う）。
   4 おつきみ山の 化石の 人（p131_fossil、バンク $79 の 空きへ）
   1 みさきのこや（p131_bill、本体は バンク $74 の 空きへ。お気に入りの 一覧の 図鑑は 65:6A1C ＝ 金でも 移植ずみ）
   2(a) ハナダジムの 像（77:5EB5・5EC2 → 5ECF）
   3(a)(b)(c) 博物館の 案内人・バッジの 家の 一覧・ポケモン 16匹の faceplayer（p131_misc、バンク $64 の 空きへ。
      メラニーの 家の フシギダネ・ナゾノクサの 絵は 金の 側 gold_p131.py）
   2(b) かいぱんやろうの 見つけかた・5 わざマシンの ボールは 金の 側（gold_p131.py・gold_tutor.py）。
   （キットは 新しい バンク $8E を 使うが、金へ 移す とき バンクの わりあてが ずれるので、もとから ある バンクの 空きへ）
   使いかた：MODROOT=… python3 kj7_mod.py kj6.gbc kj7.gbc"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.modules.setdefault("mapdb", __import__("mapdb"))
from lib import *
import p131_fossil, p131_bill, p131_misc
rom = bytearray(open(sys.argv[1], 'rb').read()); log = []
ONLY = os.environ.get('K7_ONLY', 'fossil,bill,cgym,misc').split(',')
if 'fossil' in ONLY: p131_fossil.apply(rom, log)
if 'bill' in ONLY: p131_bill.apply(rom, log)
for a in ((0x5EB5, 0x5EC2) if 'cgym' in ONLY else ()):
    o = fo(0x77, a)
    assert rom[o] == 0x31 and rom[o + 1:o + 3] == bytes([0x6F, 0x07]) and rom[o + 3] == 0x08 and rom[o + 4:o + 6] == bytes([0xCF, 0x5E]), rom[o:o + 8].hex(' ')
    rom[o:o + 3] = bytes([0x03, 0xCF, 0x5E])
log.append('ハナダジムの 像：77:5EB5・5EC2 → sjump 5ECF')
if 'misc' in ONLY: p131_misc.apply(rom, log)
fix_checksum(rom); open(sys.argv[2], 'wb').write(rom); print('\n'.join(log))
