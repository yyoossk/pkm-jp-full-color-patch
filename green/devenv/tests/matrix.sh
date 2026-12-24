#!/bin/bash
cd "$(dirname "$0")"
run(){ k=$1
  python3 med.py $k a; python3 med.py $k b; python3 med.py $k e; python3 med.py $k f
  python3 aitiming.py $k 12
  python3 icefire.py $k >/dev/null
  python3 expall_n.py $k
  python3 qty.py $k buy; python3 qty.py $k sell
  python3 lvup.py $k 08 && echo "$k lvup done"
}
for pair in "s f" "s6 f6" "sx fx" "sx6 fx6"; do
  set -- $pair
  (run $1 > st/mx_$1.txt 2>&1) & (run $2 > st/mx_$2.txt 2>&1; python3 npcmenu.py $2 >> st/mx_$2.txt 2>&1) &
  wait
  echo "pair $pair done"
done
echo ALLDONE
