#!/bin/sh
# crystal_kj7.gbc：crystal_kj6.gbc（kj6/make_kj6.sh）に 第131弾の MOD 側を 当てた もの。gold_full.py は MODROM（ふだんは kj7）を 読む。
set -e
D=$(cd "$(dirname "$0")" && pwd)
IN=${1:-/home/claude/work/ref/crystal_kj6.gbc}; OUT=${2:-/home/claude/work/ref/crystal_kj7.gbc}
MODROOT=${MODROOT:-/home/claude/k123root} python3 $D/kj7_mod.py "$IN" "$OUT"
