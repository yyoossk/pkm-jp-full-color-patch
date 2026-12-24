#!/bin/bash
# ピカチュウ Ver.4.00 のキットの全版テスト（3本ずつ同時に流す）。test/ で動かす。結果は results.txt
cd "$(dirname "$0")"
V="full_kin full_kin_60 full_sho full_sho_60 all151_kin all151_kin_60 all151_sho all151_sho_60"
for v in $V; do [ -f st/$v.st ] || python3 mkst.py ../out/$v.gbc $v & done; wait
rm -f jobs.txt
for v in $V; do
  for t in icefire "aitiming 16" aicure expall expswitch qty; do echo "python3 k4.py $v $t" >> jobs.txt; done
  for c in a b c d e f; do echo "python3 k4.py $v medicine $c" >> jobs.txt; done
  echo "python3 lvbox5.py $v" >> jobs.txt
  case $v in *kin*) echo "python3 npcv.py $v 80:0:UUU 95:0:UU B0:0:UUU 5A:0:UU 3A:0:UUUL 97:0:UU 37:0:UU 07:0: 06:0: 03:0: 05:0: 0A:0: 17:2: 1B:0: 53:0: BC:0: B3:0: 5D:0: 2C:0: AF:0: E3:0: A2:0: C2:0: 66:0: 68:0:" >> jobs.txt; echo "python3 npct.py $v" >> jobs.txt;; esac
done
cat jobs.txt | xargs -P3 -I{} sh -c '{} 2>&1 | tail -3' > results.txt
echo "おわり：results.txt（out/ に写真）"
