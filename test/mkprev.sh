#!/bin/bash
# くらべる用の「前の版」の ROM を test/prev/ に作る。いま足した src のファイルをはずして組む。
#   ./mkprev.sh 'kit400' full_kin full_sho   … src/files.txt の行のうち kit400 をふくむ行をはずして、full_kin と full_sho を組む
set -e
cd "$(dirname "$0")/.."
pat="$1"; shift
cp src/files.txt /tmp/files.txt.bak
grep -v "$pat" /tmp/files.txt.bak > src/files.txt
python3 build.py "$@" || true
mkdir -p test/prev
for v in "$@"; do cp out/$v.gbc test/prev/; done
cp /tmp/files.txt.bak src/files.txt
python3 build.py "$@"
