# テスト用の ROM を 作る（スタートメニューの「パソコン」で $7c:$7800 の スクリプトを 動かす）
#   python3 env/test/crystal/mktest.py OUT.gbc [251] [60]（どこからでも。crystal に base.gbc、rgbds 1.0.4 が PATH に）
# src/features.asm の パソコンの 呼び出しを かえた src/features_test.asm を 作り、buildlist の 代わりに 使う。
import sys, os, subprocess
here = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'crystal'))
out = os.path.abspath(sys.argv[1]); opts = sys.argv[2:]
os.makedirs(os.path.dirname(out), exist_ok=True)
os.chdir(here)
s = open('src/features.asm', encoding='utf-8').read()
a = "\tld a, PCScript_Bank\n\tld hl, PCScript\n\tcall FarQueueScript"
assert a in s, 'features.asm の パソコンの 呼び出しが 見つからない'
s = s.replace(a, "\tld a, $7c                  ; テスト用：$7c:$7800 の スクリプト\n\tld hl, $7800\n\tcall FarQueueScript")
open('src/features_test.asm', 'w', encoding='utf-8').write(s)
lst = open('buildlist251.txt' if '251' in opts else 'buildlist.txt').read().split()
lst = ['src/features_test.asm' if x == 'src/features.asm' else x for x in lst] + [os.path.join(os.path.dirname(os.path.abspath(__file__)), 'testscript.asm')]
if '60' in opts: lst.append('src/fps60.asm')
try:
    subprocess.run(['python3', 'build.py', out] + lst, check=True)
finally:
    os.remove('src/features_test.asm')
