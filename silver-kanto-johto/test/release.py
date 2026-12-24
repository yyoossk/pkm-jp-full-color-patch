"""リリースの 用意：ビルド済みの ips から 確認用の 値を 出し、リリース用 zip と ブログ用 HTML を 作る。

  python3 test/release.py 1.4.8 2026/12/30 なおした.txt [前の ブログ用.html]
    なおした.txt … 更新履歴に 書く 不具合（1行に 1つ。頭の「・」は いらない）
    前の ブログ用.html … 省くと /home/claude/release/ の もの
  出力：/home/claude/release/ポケットモンスター 銀 カントー＆ジョウト_リリース.zip・_ブログ用.html
    zip は 通常版／時計機能なし版 の フォルダに ips だけ（ファイル名は UTF-8、フラグ 0x800）。
    HTML は 確認用の 値（CRC32・SHA-1）を 新しく し、更新履歴の 一番上に 新しい 版を 足す。
"""
import os, sys, re, zlib, hashlib, zipfile
T = os.path.dirname(os.path.abspath(__file__)); SK = os.path.dirname(T)
exec(open(os.path.join(T, 'ips_check.py'), encoding='utf-8').read().split('for base')[0])
OUT = '/home/claude/release'
NAME = 'ポケットモンスター 銀 カントー＆ジョウト'
IPS = (('通常版', NAME + '.ips'), ('時計機能なし版', NAME + '_時計機能なし版.ips'))
TD = '<td style="border:1px solid #c9d1dc;padding:6px 8px;vertical-align:top;">'


def values():
    v = []
    for d, n in IPS:
        outs = [apply(open(os.path.join(SK, 'roms', b), 'rb').read(), open(os.path.join(SK, 'build', n), 'rb').read())
                for b in ('gin0.gbc', 'gin1.gbc')]
        assert outs[0] == outs[1], '銀と 銀 Rev.1 で ちがう ROM に なった'
        v.append(('%08X' % zlib.crc32(outs[0]), hashlib.sha1(outs[0]).hexdigest()))
    return v


def main():
    ver, date, items = sys.argv[1], sys.argv[2], [l.strip().lstrip('・') for l in open(sys.argv[3], encoding='utf-8') if l.strip()]
    src = sys.argv[4] if len(sys.argv) > 4 else os.path.join(OUT, NAME + '_ブログ用.html')
    s = open(src, encoding='utf-8').read()
    new = values()
    old_crc = re.findall(r'\b[0-9A-F]{8}\b', re.sub(r'data:image[^"]+', '', s))
    old_sha = re.findall(r'\b[0-9a-f]{40}\b', re.sub(r'data:image[^"]+', '', s))
    # 確認用の 値の 節：通常版・時計機能なし版の 順に 1つずつ 出て くる
    crc = list(dict.fromkeys(c for c in old_crc if c not in ('BE1B928A', '0AEA5383')))[:2]
    sha = list(dict.fromkeys(old_sha))[:2]
    assert len(crc) == 2 and len(sha) == 2, (crc, sha)
    for (a, b), (c, d) in zip(zip(crc, sha), new):
        s = s.replace(a, c).replace(b, d)
    m = re.search(re.escape('<tr>' + TD) + r'(\d{4}/\d\d/\d\d)</td>', s)
    row = '<tr>' + TD + date + '</td>' + TD + 'Ver.%s　不具合を直しました<br>' % ver + '<br>'.join('・' + x for x in items) + '</td></tr>'
    s = s[:m.start()] + row + s[m.start():]
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, NAME + '_ブログ用.html'), 'w', encoding='utf-8').write(s)
    y, mo, dd = (int(x) for x in date.split('/'))
    with zipfile.ZipFile(os.path.join(OUT, NAME + '_リリース.zip'), 'w', zipfile.ZIP_DEFLATED) as f:
        for d, n in IPS:
            zi = zipfile.ZipInfo(d + '/' + n, date_time=(y, mo, dd, 12, 0, 0)); zi.compress_type = zipfile.ZIP_DEFLATED
            f.writestr(zi, open(os.path.join(SK, 'build', n), 'rb').read())
    for (d, n), (c, h) in zip(IPS, new):
        print(d, c, h)


if __name__ == '__main__':
    main()
