"""報告の 直し（第135・136弾。phase_zzzzzzzzz_k134 の あと。クリスタル版 カントー＆ジョウトの キットから。銀で 起きる ものだけ）
 デパート（教える 処理は phase_zzzz_tutor の KT_Dept2F・KT_Dept3F・KT_Girl_n）
  1 2F の わざマシン うりば：初代と 中身が 同じ わざマシン32 だけ 売る（ほかの 8つは 店員が その場で 教える。覚えた ときだけ 払う）。
    3F の 店員は わざマシン18 を わたさず カウンターを 教える。屋上の 女の子は 飲み物の おれいに れいとうビーム／いわなだれ／
    トライアタックを 教える（わざマシンの 説明の 文が 次の 飲み物の 文まで 読んで いた）。
 人・ポケモンの 絵
  2 サント・アンヌ号 2F 客室の 紳士：カビゴンを 見せる 前に 図鑑の「見た」を つける（SetSeenMon $3530）。
  3 かくとう道場の からておうと 4人：SPRITE_POKEFAN_M → SPRITE_BLACK_BELT。
  4 タマムシの 旅館（26,123）の ベンチの こども：タイル $25/$35（タイルセット 41）が 文の 窓の 色（パレット 7）を 使って いた
    → 使って いない パレット 3 に、旅館の パレット 7 の 色を（LoadMapPals の 屋内の 出口で タイルセット 41 だけ）。
  5 連れ歩きの ギャラドス：正面の 止まり・歩きを 連れ歩きの 絵（130_gyarados）の 正面に（したじきも 作りなおす）。
 色
  6 屋根の 色（BG パレット 6）：マップの グループで 決まり、町の 境目で 建物の 色が 変わった（10・11番道路、ヤマブキの ゲート）。
    → 表で 決める：5〜8番道路は ゲートの どちら側かで その側の 町の 色、11番道路は x=30 から シオン、10番道路（北）は
    y=36 から シオン。10・11番道路は 境の 2列に 座標イベント（色を 読み直す）。
  7 タマムシマンション 屋上の 茶色の 点：タイル $4E（タイルセット 50）の パレット 5 → 3。
  8 デパート 屋上の 机：天板の 真ん中が 床の タイル $37（青）→ 空きタイル $5A に 写して 茶（パレット 5）。ブロック $1D/$2D/$31。
 タマムシ
  9 マンション 屋上の 部屋：黒板（つうしんケーブルの 使いかた・メニュー）と 机の ノート（わざマシンの パンフレット）。
    イーブイ：「<PLAYER>は イーブイを てにいれた！」。もらう ポケモンの ニックネームの 問いから「もらった」を 外す。
 10 旅館：ポケモンセンターの 名残の PC の イベント (13,3) を 消す。
 11 ゲームコーナー：赤の 隠しコイン 12 か所（9 か所を 足す。フラグ $A40〜$A48）。台は 横からだけ 遊べる
    （(12,15) は 下から コイン）。案内の 人：エリカに 勝った あとは 赤の ような 文の あと メガドレインを 教える
    （タマムシジムの 中の 案内の 人は 出さない。phase_zzzz_tutor）。ジムの 案内の 人の 問いは「みらいの チャンピオン！」。
 ロケット団の アジト
 12 隠しアイテム：B1F ポイントアップ (21,15)・B3F きんのたま (27,17)・B4F いいキズぐすり (25,1)（フラグ $A49〜$A4B）。
    矢印パネル：1マス ごとに 下・左・上・右 と 向きを 変えながら 運ぶ。サカキ戦の あと：暗転して サカキが 消え、明るく もどる。
 13 （第136弾）アジトの サカキ：イワーク Lv25・サイホーン Lv24・ペルシアン Lv29（ピカチュウ版）。
 14 （第136弾）トキワの もり：ピカチュウ版の 2人（ミニスカート (2,41)・むしとりしょうねん (13,17)。フラグ $A4C/$A4D）。
 マップの スクリプトの バンクが いっぱいの ものは バンクを 写して（$A3 ＝ $7A の 写し、$A4 ＝ $69 の 写し）その マップだけ 写しに。"""
import os, sys, re, importlib
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(H, 'tools')); sys.path.insert(0, os.path.join(H, 'phases'))
from gsc import fo
import asmpatch
TU = importlib.import_module('phase_zzzz_tutor')
KIT = os.path.join(H, 'build', 'kit')

CODE = 0xA1                     # この 弾の スクリプト・処理
COPY7A, COPY69 = 0xA3, 0xA4     # スクリプトの バンクの 写し
GFXB = 0xA9                     # デパート 屋上の タイルの 絵
W_MAP_GROUP, W_MAP_NUMBER, W_YCOORD, W_XCOORD = 0xD9C6, 0xD9C7, 0xD9C8, 0xD9C9
W_TILESET, W_TIMEOFDAYPAL = 0xD074, 0xD55B
ROOF_PALS = (0x02, 0x7934)
SET_SEEN = 0x3530
CERULEAN, VERMILION, LAVENDER, CELADON, SAFFRON = 7, 12, 18, 21, 25
X, Y = 0, 0x80
ROOF_SPLITS = [((12, 2), X | 30, VERMILION, LAVENDER),       # 11番道路
               ((25, 1), Y | 31, CERULEAN, SAFFRON),         # 5番道路（ゲートの 戸 y 29 / 33）
               ((12, 1), Y | 4, SAFFRON, VERMILION),         # 6番道路（y 1 / 7）
               ((21, 1), X | 15, CELADON, SAFFRON),          # 7番道路（x 11 / 18）
               ((18, 1), X | 4, SAFFRON, LAVENDER),          # 8番道路（x 1 / 8）
               ((7, 14), Y | 36, CERULEAN, LAVENDER)]        # 10番道路（北）
ROOF_COORDS = [((7, 14), 'y', 36), ((12, 2), 'x', 30)]
FL_COINS = list(range(0xA40, 0xA49))
FL_HIDDEN = {(26, 19): (21, 15, 0x3E, 0xA49), (26, 21): (27, 17, 0x24, 0xA4A), (26, 22): (25, 1, 0x11, 0xA4B)}
FL_FOREST = (0xA4C, 0xA4D)
RED_COINS = [(0, 8, 10), (1, 16, 10), (3, 11, 20), (3, 14, 10), (4, 12, 10), (9, 12, 20), (9, 15, 10), (16, 14, 10),
             (10, 16, 10), (11, 7, 40), (15, 8, 100), (12, 15, 10)]
GAME_CORNER, ROOF_HOUSE, HOTEL, DOJO, FOREST = (21, 19), (26, 135), (26, 123), (25, 3), (26, 82)
HIDEOUT = [(26, 19), (26, 20), (26, 21), (26, 22)]
RAINBOW_BADGE = 0x25
KID_PAL = bytes.fromhex('1f477f622e010000')   # 第137弾：はだ（人の 絵の はだ）・ベンチの ピンク・茶・黒（前は 顔が 白かった）
SPIN = (0, 2, 1, 3)
# ピカチュウ版の トキワの もりの 2人の 文（ピカチュウ版の ROM から。キットの p136_yellow.py）
PK_TEXTS = [(bytes.fromhex('00c8b47fc8b44fb1c5c07f418590ae827fd3dfc3d9e657'), bytes.fromhex('00b3bf33bce2e3e7e658'),
             bytes.fromhex('00badec5c67fbb26bcc3d37f418590ae824f2ede2ede7fd0c2b6d7c5b2c955b7dfc47fbabac6ca7fb2c5b2c9d6e757')),
            (bytes.fromhex('00bbb2b7e2b3c97f5ddd7fd22bbd4f3eb8c67fb6c3d9b6c5e657'), bytes.fromhex('00567fbedfb6b84f86ad8f41e3b6d77fbf30c3c0c9c658'),
             bytes.fromhex('00b6c0b8c37fbab329b77f33b7d94f93a5ab8da6dfc37fbbb2bab330d6e757'))]
# (クラス, 名前, 絵, x, y, 動き, 見る 距離, 手持ち)
FOREST_NEW = [('LASS', 'アヤ', 0x24, 2, 41, 0x06, 0, [(6, 29), (6, 32)]),
              ('BUG_CATCHER', 'タロウ', 0x27, 13, 17, 0x09, 4, [(8, 10), (8, 11)])]


def r16(rom, o): return rom[o] | rom[o + 1] << 8
def w16(v): return bytes([v & 0xFF, v >> 8])
def tail(rom, b):
    s = rom[fo(b, 0x4000):fo(b, 0x8000)]; i = 0x3FFF
    while i >= 0 and s[i] == 0: i -= 1
    return 0x4000 + i + 1


class Bank:
    """マップの スクリプトの バンクの 空き：写しなら 使って いる 所 以外、そうで なければ 後ろの 空き"""
    def __init__(s, rom, b, maps=None):
        s.rom, s.b = rom, b
        if maps is None:
            s.used = [(fo(b, 0x4000), fo(b, tail(rom, b)) + 16)]
        else:
            s.used = []
            for (G, M) in maps:
                h, ao = TU.header(rom, G, M); sp, ep = r16(rom, ao + 7), r16(rom, ao + 9)
                s.used += TU.used_ranges(rom, b, sp, TU.read_events(rom, b, ep))
    def put(s, data):
        while True:
            o = TU.find_gap(s.used, s.b, len(data) + 2) + 1
            if not any(s.rom[o - 1:o + len(data) + 1]): break
            s.used.append((o - 1, o + len(data) + 1))        # 使って いる のに 知らなかった 所（あとから 置いた データ）
        s.rom[o:o + len(data)] = data; s.used.append((o, o + len(data)))
        return 0x4000 + o % 0x4000


def copy_bank(rom, src, dst, maps):
    assert not any(rom[fo(dst, 0x4000):fo(dst, 0x8000)])
    rom[fo(dst, 0x4000):fo(dst, 0x8000)] = rom[fo(src, 0x4000):fo(src, 0x8000)]
    for (G, M) in maps:
        h, ao = TU.header(rom, G, M); assert rom[ao + 6] == src, (G, M, hex(rom[ao + 6])); rom[ao + 6] = dst
    bk = Bank(rom, dst, maps)
    # 写しの 中で この マップたちが 使って いない 所は 0 に（空きを 見つけやすく）
    lo = fo(dst, 0x4000); occ = bytearray(0x4000)
    for s_, e_ in bk.used:
        for i in range(max(s_ - 8, lo), min(e_ + 8, lo + 0x4000)): occ[i - lo] = 1
    for i in range(0x4000):
        if not occ[i]: rom[lo + i] = 0
    return bk


def events(rom, G, M):
    h, ao = TU.header(rom, G, M); b = rom[ao + 6]
    return ao, b, TU.read_events(rom, b, r16(rom, ao + 9))


def set_events(rom, G, M, ev, bk, inplace=False):
    ao, b, old = events(rom, G, M); assert b == bk.b
    data = TU.build_events(ev)
    if inplace:
        s, e = old['range']; assert len(data) <= e - s
        rom[s:e] = data + bytes(e - s - len(data)); return
    a = bk.put(data); rom[ao + 9:ao + 11] = w16(a)


# ================================================================ アセンブリ（バンク CODE）
def asm_program(rom, ctx, info):
    S = ['INCLUDE "includes.asm"', 'INCLUDE "src/jp_all_silver.inc"', 'INCLUDE "src/charmap_jp.inc"',
         'SECTION "k135 table", ROMX[$4000], BANK[$%02X]' % CODE]
    names = ['K_Gent', 'K_RG', 'K_RoofReload', 'K_IndoorPal', 'K_BB', 'K_Note', 'K_Eevee', 'K_GCGuide', 'K_M1215', 'K_GioFade',
             'K_FlyIcon', 'K_FlyRestore', 'K_FlyMapPals']
    names += ['K_Coin_%d' % i for i in range(len(info['coins']))]
    S.append('\tdw ' + ', '.join(names))
    S.append('SECTION "k135", ROMX[$4100], BANK[$%02X]' % CODE)
    rt = TU.rtxt
    # ---- 2 客室の 紳士
    g = info['gent']
    S.append('K_Gent:\n\tfaceplayer\n\topentext\n\tdb $4B, $61\n\tdw $%04X\n\twaitbutton\n\tdb $4B, $61\n\tdw $%04X' % g)
    S.append('\tcallasm K_SeenSnorlax\n\tpokepic $8F\n\tcry $8F\n\twaitbutton\n\tclosepokepic\n\tclosetext\n\tend')
    S.append('K_SeenSnorlax:\n\tld a, $8E\n\tcall $%04X\n\tret' % SET_SEEN)
    # ---- 6 屋根の グループ（b ＝ グループ。bank 2 から farcall）
    S.append('''K_RG:
	ld a, [$%04X]
	ld b, a
	ld a, [$%04X]
	ld c, a
	ld hl, K_RoofTable
.lp
	ld a, [hli]
	cp $FF
	ret z
	cp b
	ld a, [hli]
	jr nz, .s1
	cp c
	jr nz, .s1
	ld a, [hli]
	ld d, a
	ld a, [$%04X]
	bit 7, d
	jr z, .x
	ld a, [$%04X]
.x
	res 7, d
	cp d
	jr c, .lo
	inc hl
.lo
	ld b, [hl]
	ret
.s1
	inc hl
	inc hl
	inc hl
	jr .lp''' % (W_MAP_GROUP, W_MAP_NUMBER, W_XCOORD, W_YCOORD))
    S.append('K_RoofTable:')
    for (gm, sp, lo, hi) in ROOF_SPLITS: S.append('\tdb %d, %d, $%02X, %d, %d' % (gm[0], gm[1], sp, lo, hi))
    S.append('\tdb $FF')
    # 座標イベントから：屋根の 色を 読み直して すぐ 見せる
    S.append('''K_RoofReload:
	call K_RG
	ld l, b
	ld h, 0
	add hl, hl
	add hl, hl
	add hl, hl
	ld de, K_RoofPals
	add hl, de
	ld a, [$%04X]
	and 3
	cp 2
	jr c, .day
	inc hl
	inc hl
	inc hl
	inc hl
.day
	push hl
	ld de, $C232
	ld c, 4
.c1
	ld a, [hli]
	ld [de], a
	inc de
	dec c
	jr nz, .c1
	pop hl
	ld de, $C2B2
	ld c, 4
.c2
	ld a, [hli]
	ld [de], a
	inc de
	dec c
	jr nz, .c2
	call $032E
	ld a, 1
	ldh [$FFE7], a
	ret''' % W_TIMEOFDAYPAL)
    rp = fo(*ROOF_PALS)
    S.append('K_RoofPals:\n\tdb ' + ', '.join('$%02X' % x for x in rom[rp:rp + 8 * 27]))
    # ---- 4 屋内：タイルセット 41 は パレット 3 に 旅館の パレット 7 の 色
    S.append('''K_IndoorPal:
	ld a, [$%04X]
	cp 41
	ret nz
	ld hl, .pal
	ld de, $C218
	ld c, 8
.l
	ld a, [hli]
	ld [de], a
	inc de
	dec c
	jr nz, .l
	ret
.pal
	db %s''' % (W_TILESET, ', '.join('$%02X' % x for x in KID_PAL)))
    # ---- 9 黒板・ノート・イーブイ
    S.append('K_BB:\n\topentext\n\twritetext KB_intro\n.l\n\twritetext KB_which\n\tloadmenu KB_menu\n\tverticalmenu\n\tclosewindow')
    for j in range(3): S.append('\tifequal %d, .s%d' % (j + 1, j))
    S.append('\tclosetext\n\tend')
    for j in range(3): S.append('.s%d\n\twritetext KB_%d\n\tsjump .l' % (j, j + 1))
    S.append(TU.menu('KB_menu', ['ケーブルで　あそぶには', 'コロシアム', 'トレード　センター', 'よむ　の　やめる']))
    S.append('KB_intro:\n' + rt('こくばんに　なにか　かいてある<……><PARA>トレーナー　ひっけん！<L>つうしんケーブルの　つかいかた！', 0x58))
    S.append('KB_which:\n' + rt('どれを　よみますか？'))
    S.append('KB_1:\n' + rt('ゲームボーイを　ケーブルで<L>つないだら<PARA>ポケモンセンターの　2かいの<L>うけつけに　はなしかけよう！', 0x58))
    S.append('KB_2:\n' + rt('コロシアムでは　ともだちと<L>ポケモンしょうぶが　できる！', 0x58))
    S.append('KB_3:\n' + rt('トレード　センターでは<L>ポケモンを　こうかん　できる！', 0x58))
    S.append('K_Note:\n\tjumptext KN_t')
    S.append('KN_t:\n' + rt('わざマシンの　パンフレットだ<……><PARA>わざマシンは　ぜんぶで<L>50しゅるい！<PARA>なんど　でも　つかえる<L>ひでんマシンも<CONT>ぜんぶで　7しゅるい　あるよ！<PARA>シルフ　カンパニー'))
    e = info['eevee']
    S.append('K_Eevee:\n\topentext\n\twritetext KE_got\n\tplaysound SFX_CAUGHT_MON\n\twaitsfx\n\tpromptbutton')
    S.append('\tdb farscall_command, $%02X\n\tdw $%04X\n\tiffalse .full\n\tclosetext' % e['give'])
    S.append('\tdb farsjump_command, $%02X\n\tdw $%04X' % e['after'])
    S.append('.full\n\tdb farsjump_command, $%02X\n\tdw $%04X' % e['full'])
    S.append('KE_got:\n' + rt('<P>は　イーブイを<L>てにいれた！', 0x50) + ', $50')
    # ---- 11 ゲームコーナー
    gc = info['gc']
    S.append('K_GCGuide:\n\tdb checkflag_command\n\tdw $%04X\n\tiffalse .pre' % RAINBOW_BADGE)
    S.append('\tfaceplayer\n\topentext\n\twritetext KG_post\n\tpromptbutton\n\twritetext KG_ask')
    S.append('\tdb farscall_command, $FC\n\tdw $%04X\n\tend' % ctx['kt_celadon_teach'])
    S.append('.pre\n\tdb farsjump_command, $%02X\n\tdw $%04X' % gc['pre'])
    S.append('KG_post:\n' + rt('ここの　けいひんじょ　では<L>コインと　めずらしい　ポケモンを<CONT>こうかん　して　くれるんだ！<PARA>'
                               'でも　おれ<L>ぜんぜん　かてないんだよなー！'))
    S.append('KG_ask:\n' + rt('みらいの　チャンピオン！<L>メガドレインを　おぼえさせるかい？'))
    for i, (x, y, c, fl) in enumerate(info['coins']):
        S.append('K_Coin_%d:\n\tcheckevent $%04X\n\tiftrue .e\n\topentext\n\tcheckitem COIN_CASE\n\tiffalse K_NoCase' % (i, fl))
        S.append('\tgivecoins %d\n\tsetevent $%04X\n\twritetext .t\n\twaitbutton\n\tclosetext\n.e\n\tend' % (c, fl))
        S.append('.t\n' + rt('<P>は　コインを<L>%dまい　みつけた！' % c))
    S.append('K_NoCase:\n\tdb $4B, $%02X\n\tdw $%04X\n\twaitbutton\n\tclosetext\n\tend' % gc['nocase'])
    S.append('K_M1215:\n\treadvar VAR_FACING\n\tifequal UP, K_Coin_%d\n\tifequal RIGHT, .slot\n\tend' % gc['c1215'])
    S.append('.slot\n\tdb farsjump_command, $%02X\n\tdw $%04X' % gc['slot'])
    # ---- 12 サカキ
    # 金銀の special：47 FadeOutToBlack・49 FadeInFromBlack・50 ReloadSpritesNoPalettes（クリスタルと 番号が ちがう）
    S.append('K_GioFade:\n\tclosetext\n\tdb special_command\n\tdw 47\n\tdb special_command\n\tdw 50')
    S.append('\tdisappear 2\n\tsetevent $%04X\n\tappear 9\n\tpause 15\n\tdb special_command\n\tdw 49\n\tend' % info['gio_flag'])
    # ---- そらをとぶ：地図の アイコン（OBJ パレット 1）と 飛ぶ ポケモン（OBJ パレット 0）を そのポケモンの 色（Minis の 表 $42:$4000）
    S.append("""K_IconPal:
	push de
	ld l, a
	ld h, 0
	add hl, hl
	add hl, hl
	add hl, hl
	ld bc, $4000
	add hl, bc
	push hl
	ld a, [$CFFF]
	ld hl, $D9F0 + 21
	ld bc, 48
	and a
	jr z, .d
.m
	add hl, bc
	dec a
	jr nz, .m
.d
	ld a, [hli]
	ld b, a
	ld a, [hl]
	pop hl
	cp $AA
	jr nz, .n
	ld a, b
	and $0F
	cp $0A
	jr nz, .n
	bit 5, b
	jr z, .n
	inc hl
	inc hl
	inc hl
	inc hl
.n
	ld a, $42
	call $30E4
	ld c, a
	inc hl
	ld a, $42
	call $30E4
	ld b, a
	inc hl
	ld a, $42
	call $30E4
	ld e, a
	inc hl
	ld a, $42
	call $30E4
	ld d, a
	pop hl
	ld a, $FF
	ld [hli], a
	ld a, $7F
	ld [hli], a
	ld a, c
	ld [hli], a
	ld a, b
	ld [hli], a
	ld a, e
	ld [hli], a
	ld a, d
	ld [hli], a
	xor a
	ld [hli], a
	ld [hl], a
	ret
K_Copy8:
	ld c, 8
.l
	ld a, [hli]
	ld [de], a
	inc de
	dec c
	jr nz, .l
	ret
K_FlyIcon:
	ld a, $23
	ld hl, $669A
	rst $08
	call $032E
	ld hl, $C240
	ld de, $C8F0
	call K_Copy8
	ld a, [$D143]
	ld de, $C240
	call K_IconPal
	ld a, [$D143]
	ld de, $C2C0
	call K_IconPal
	ld a, 1
	ldh [$FFE7], a
	ret
K_FlyRestore:
	ld hl, $C8F0
	ld de, $C240
	call K_Copy8
	ld hl, $C8F0
	ld de, $C2C0
	call K_Copy8
	call $032E
	ld a, 1
	ldh [$FFE7], a
	ret
K_FlyMapPals:
	ld b, 2
	call $34E5
	ld a, [$CF22]
	ld c, a
	ld a, [$CF23]
	ld b, a
	ld hl, $000F
	add hl, bc
	ld [hl], $81
	ld a, [$D143]
	ld de, $C248
	call K_IconPal
	jp $34A8""")
    src = '\n'.join(S) + '\n'
    asmpatch.overlay(rom, src, inc=[os.path.join(KIT, 'pokegold'), KIT], cwd=KIT)
    t = fo(CODE, 0x4000)
    return {n: r16(rom, t + 2 * i) for i, n in enumerate(names)}


def stub(bk, label_addr):
    return bk.put(bytes([0x04, CODE]) + w16(label_addr))


# ================================================================
def apply(rom, ctx):
    log = ctx.setdefault('log', [])
    for b in (CODE, COPY7A, COPY69, GFXB): assert not any(rom[fo(b, 0x4000):fo(b, 0x8000)]), hex(b)
    info = {}
    mart(rom, log)

    # ---- 下ごしらえ（アセンブリに 渡す もの）
    gs = fo(0x61, 0x7FE7)
    assert rom[gs:gs + 3] == bytes([0x6A, 0x47, 0x4C]) and rom[gs + 5:gs + 7] == bytes([0x53, 0x4C]) and rom[gs + 9] == 0x55
    info['gent'] = (r16(rom, gs + 3), r16(rom, gs + 7))
    ao, b, ev = events(rom, *ROOF_HOUSE)
    (ei,) = [i for i, o in enumerate(ev['objects']) if o[0] == 0x79]
    eo = ev['objects'][ei]; es = fo(b, eo[9] | eo[10] << 8)
    assert rom[es:es + 2] == bytes([0x47, 0x13]) and rom[es + 2] == 0x01 and rom[es + 6] == 0x08 and rom[es + 9] == 0x49 and rom[es + 10] == 0x04
    info['eevee'] = dict(give=(rom[es + 3], r16(rom, es + 4)), full=(b, r16(rom, es + 7)), after=(rom[es + 11], r16(rom, es + 12)))
    ao, b, ev = events(rom, *GAME_CORNER)
    from collections import Counter
    slot = Counter(bytes(g[3:5]) for g in ev['bgs']).most_common(1)[0][0]
    sa = fo(b, r16(slot, 0)); assert rom[sa] == 0x04
    old_coins = {}
    for g in ev['bgs']:
        if bytes(g[3:5]) != slot: old_coins[(g[1], g[0])] = g
    assert {(0, 8), (1, 16), (3, 11)} <= set(old_coins), old_coins
    s0 = fo(b, r16(old_coins[(0, 8)], 3))
    assert rom[s0] == 0x31 and rom[s0 + 3] == 0x09 and rom[s0 + 6] == 0x47 and rom[s0 + 7] == 0x21 and rom[s0 + 9] == 0x08
    nb_ = fo(b, r16(rom, s0 + 10)); assert rom[nb_] == 0x4C
    (gi,) = [i for i, o in enumerate(ev['objects']) if o[0] == 0x48]
    go = ev['objects'][gi]
    coins = []; k = 0
    for x, y, c in RED_COINS:
        if (x, y) in old_coins: continue
        coins.append((x, y, c, FL_COINS[k])); k += 1
    info['coins'] = coins
    info['gc'] = dict(pre=(b, go[9] | go[10] << 8), nocase=(b, r16(rom, nb_ + 1)), slot=(rom[sa + 1], r16(rom, sa + 2)),
                      c1215=[i for i, (x, y, c, f) in enumerate(coins) if (x, y) == (12, 15)][0])
    ao, b, ev = events(rom, *HIDEOUT[3])
    (gio,) = [o for o in ev['objects'] if o[0] == 0x3F]
    gp = fo(b, gio[9] | gio[10] << 8)
    m = re.search(rb'\x49\x6d\x02\x33(..)\x6e\x09\x90', bytes(rom[gp:gp + 64]), re.S); assert m
    info['gio_flag'] = r16(m.group(1), 0); info['gio_tail'] = gp + m.start()

    L = asm_program(rom, ctx, info)

    # ---- そらをとぶの 色
    def put(b, a, old, new):
        o = fo(b, a); assert rom[o:o + len(old)] == old, (hex(b), hex(a), rom[o:o + len(old)].hex()); rom[o:o + len(new)] = new
    put(0x23, 0x4C5A, bytes.fromhex('3e23219a66cf'), bytes([0x3E, CODE, 0x21]) + w16(L['K_FlyIcon']) + b'\xcf')
    put(0x24, 0x5BB7, bytes.fromhex('0602cde534cda834'), bytes([0x3E, CODE, 0x21]) + w16(L['K_FlyMapPals']) + b'\xcf\x00\x00')
    put(0x23, 0x7FC0, bytes(11), bytes([0xCD, 0x1F, 0x4C, 0x3E, CODE, 0x21]) + w16(L['K_FlyRestore']) + b'\xcf\xc9')
    put(0x23, 0x4C1B, bytes.fromhex('cd1f4cc9'), bytes.fromhex('c3c07f00'))
    log.append('第135弾 6b：そらをとぶの 地図の アイコン（OBJ 1）・飛ぶ ポケモン（OBJ 0）を ポケモンの 色に（$%02X）' % CODE)
    # ---- 2 紳士
    rom[gs:gs + 4] = bytes([0x04, CODE]) + w16(L['K_Gent'])
    log.append('第135弾 2：客室の 紳士 → $%02X:$%04X（図鑑の 見た）' % (CODE, L['K_Gent']))
    # ---- 3 道場
    ao, b, ev = events(rom, *DOJO); n = 0
    s, e = ev['range']; p = s + 2; p += 1 + 5 * rom[p]; p += 1 + 8 * rom[p]; p += 1 + 5 * rom[p]
    for i in range(rom[p]):
        q = p + 1 + 13 * i
        if rom[q] == 0x2D: rom[q] = 0x41; n += 1
    assert n == 5, n
    log.append('第135弾 3：かくとう道場 %d 人 → SPRITE_BLACK_BELT' % n)
    # ---- 4 旅館の こども
    te = fo(0xE1, 0x4000) + 15 * 41; pm = r16(rom, te + 13)
    assert sum(1 for t in range(60) if r16(rom, fo(0xE1, 0x4000) + 15 * t + 13) == pm) == 1
    po = fo(0x93, pm)
    for t in (0x25, 0x35):
        q = po + t // 2; sh = 4 * (t & 1); assert (rom[q] >> sh) & 7 == 7
        rom[q] = (rom[q] & ~(0xF << sh) & 0xFF) | (3 << sh)
    lm = rom.find(bytes.fromhex('fa75d0fe012803fe02c0fac6d9'), fo(2, 0x4000), fo(2, 0x8000))
    assert rom[lm:lm + 13] == bytes.fromhex('fa75d0fe012803fe02c0fac6d9'), rom[lm:lm + 13].hex()
    st = fo(2, 0x7FE0); assert not any(rom[st:st + 32])
    # 7FE0：cp ROUTE / ret z / pop hl / farcall K_IndoorPal / ret（LoadMapPals から 戻る）
    rom[st:st + 11] = bytes([0xFE, 0x02, 0xC8, 0xE1, 0x3E, CODE, 0x21]) + w16(L['K_IndoorPal']) + bytes([0xCF, 0xC9])
    rom[lm + 7:lm + 10] = bytes([0xCD, 0xE0, 0x7F])
    # 7FF0：屋根の グループ（farcall K_RG / ld a, b / ret）
    rom[st + 16:st + 24] = bytes([0x3E, CODE, 0x21]) + w16(L['K_RG']) + bytes([0xCF, 0x78, 0xC9])
    rom[lm + 10:lm + 13] = bytes([0xCD, 0xF0, 0x7F])
    log.append('第135弾 4・6：LoadMapPals → 屋内 $02:$7FE0（旅館 パレット 3）・屋根の グループ $02:$7FF0 → $%02X' % CODE)
    # ---- 5 ギャラドス
    A = open(os.path.join(H, 'data', 'follow_130_gyarados.2bpp'), 'rb').read(); assert len(A) == 384
    o = (0x50 + 129 // 42) * 0x4000 + (129 % 42) * 384; mk = (0x57 + 129 // 42) * 0x4000 + (129 % 42) * 384
    assert rom[o + 64:o + 128] == A[64:128]
    for f in (0, 3):
        rom[o + 64 * f:o + 64 * (f + 1)] = A[64 * f:64 * (f + 1)]
        rom[mk + 64 * f:mk + 64 * (f + 1)] = mask(A[64 * f:64 * (f + 1)])
    log.append('第135弾 5：連れ歩きの ギャラドスの 正面（%06X）' % o)
    # ---- 6 座標イベント（10・11番道路）
    for (gm, ax, v) in ROOF_COORDS:
        ao, b, ev = events(rom, *gm); bk = Bank(rom, b)
        sa = bk.put(bytes([0x0E, CODE]) + w16(L['K_RoofReload']) + b'\x90')
        cg = TU.grid(rom, *gm)
        ok = lambda c: c in TU.PASS or (c & 0xF0) == 0x20
        n = 0
        if ax == 'y':
            for x in range(len(cg[0])):
                if ok(cg[v - 1][x]) and ok(cg[v][x]):
                    for y in (v - 1, v): ev['coords'].append(bytes([0xFF, y, x, 0]) + w16(sa) + b'\0\0'); n += 1
        else:
            for y in range(len(cg)):
                if ok(cg[y][v - 1]) and ok(cg[y][v]):
                    for x in (v - 1, v): ev['coords'].append(bytes([0xFF, y, x, 0]) + w16(sa) + b'\0\0'); n += 1
        assert n
        set_events(rom, *gm, ev, bk)
        log.append('第135弾 6：%s 屋根の 色を 読み直す 座標イベント %d こ（%s=%d/%d）' % (gm, n, ax, v - 1, v))
    # ---- 7・8 タマムシの 屋上
    setpal(rom, 50, 0x4E, 3, 5)
    mart_tables(rom, log)
    # ---- 9 マンション 屋上の 部屋
    ao, b, ev = events(rom, *ROOF_HOUSE); bk = Bank(rom, b)
    assert not ev['bgs']
    bb = stub(bk, L['K_BB']); nt = stub(bk, L['K_Note']); evs = stub(bk, L['K_Eevee'])
    ev['bgs'] = [bytes([0, 3, 1]) + w16(bb), bytes([0, 4, 1]) + w16(bb), bytes([4, 3, 0]) + w16(nt)]
    obj = bytearray(ev['objects'][ei]); obj[9:11] = w16(evs); ev['objects'][ei] = bytes(obj)
    set_events(rom, *ROOF_HOUSE, ev, bk)
    gift_nickname(rom, log)
    log.append('第135弾 9：マンション 屋上の 部屋（黒板・ノート・イーブイ）')
    # ---- 10 旅館の PC
    ao, b, ev = events(rom, *HOTEL)
    n0 = len(ev['bgs']); ev['bgs'] = [g for g in ev['bgs'] if (g[1], g[0]) != (13, 3)]; assert len(ev['bgs']) == n0 - 1
    set_events(rom, *HOTEL, ev, Bank(rom, b), inplace=True)
    log.append('第135弾 10：旅館の PC (13,3) を 消した')
    # ---- 11・12 ゲームコーナー・アジト（$7A → $A3）
    bk = copy_bank(rom, 0x7A, COPY7A, [GAME_CORNER] + HIDEOUT)
    ao, b, ev = events(rom, *GAME_CORNER)
    bgs = []
    for g in ev['bgs']:
        x, y, t = g[1], g[0], g[2]
        if bytes(g[3:5]) != slot: bgs.append(g); continue
        assert t == 0 and x in (1, 6, 7, 12, 13, 18) and 10 <= y <= 15, (x, y, t)
        if (x, y) == (12, 15): bgs.append(bytes([y, x, 0]) + w16(stub(bk, L['K_M1215']))); continue
        bgs.append(bytes([y, x, 4 if x in (1, 7, 13) else 3]) + g[3:5])
    for i, (x, y, c, fl) in enumerate(coins):
        if (x, y) != (12, 15): bgs.append(bytes([y, x, 0]) + w16(stub(bk, L['K_Coin_%d' % i])))
    ev['bgs'] = bgs
    o = bytearray(ev['objects'][gi]); o[9:11] = w16(stub(bk, L['K_GCGuide'])); ev['objects'][gi] = bytes(o)
    set_events(rom, *GAME_CORNER, ev, bk)
    log.append('第135弾 11：ゲームコーナー（コイン %d こ 足す・台は 横から・案内の 人）' % len(coins))
    for gm, (x, y, it, fl) in FL_HIDDEN.items():
        ao, b, ev = events(rom, *gm)
        ev['bgs'].append(bytes([y, x, 7]) + w16(bk.put(w16(fl) + bytes([it]))))
        set_events(rom, *gm, ev, bk)
    nsp = 0
    for gm in HIDEOUT[1:3]:
        ao, b, ev = events(rom, *gm)
        for c in ev['coords']:
            p = fo(b, c[4] | c[5] << 8)
            assert rom[p] == 0x68 and rom[p + 1] == 0 and rom[p + 4] == 0x90, rom[p:p + 5].hex()
            m_ = fo(b, r16(rom, p + 2)); e_ = rom.index(0x47, m_)
            mv = bytes(rom[m_:e_])
            # 第137弾：turn_head と slide_step の くり返しは 1マス ごとに 止まって 向きが もどった → turn_in（回りながら 歩く 速さで 1マス）
            out = bytearray()
            for i, x in enumerate(mv):
                assert 0x18 <= x <= 0x1B, hex(x)
                out.append(0x24 + (x - 0x18))
            rom[p + 2:p + 4] = w16(bk.put(bytes(out) + b'\x47')); nsp += 1
    gt = info['gio_tail'] - fo(0x7A, 0x4000) + fo(COPY7A, 0x4000)
    assert rom[gt:gt + 2] == bytes([0x49, 0x6D])
    rom[gt:gt + 4] = bytes([0x04, CODE]) + w16(L['K_GioFade'])
    log.append('第135弾 12：アジトの 隠しアイテム 3こ・矢印 %d こ・サカキの 暗転' % nsp)
    # ---- 13 サカキの 手持ち
    n = 0
    for o_ in [m.start() for m in re.finditer(re.escape(bytes([0, 25, 0x5F, 24, 0x6F, 29, 0x73, 0xFF])), rom)]:
        rom[o_ + 6] = 0x35; n += 1
    assert n >= 1
    log.append('第135弾 13：アジトの サカキ → ペルシアン Lv29（%d か所）' % n)
    # ---- 14 トキワの もり
    forest(rom, log)
    return rom


def mart(rom, log):
    old = bytes.fromhex('09e0e1c0c6e5bfc4c8d0ff')
    assert rom.count(old) == 1
    o = rom.find(old); rom[o:o + len(old)] = bytes([1, 0xE0, 0xFF]) + bytes(len(old) - 3)
    log.append('第135弾 1：デパート 2F の わざマシン：わざマシン32 だけ（%06X）' % o)


def palmap(rom, ts): return fo(0x93, r16(rom, fo(0xE1, 0x4000) + 15 * ts + 13))


def setpal(rom, ts, tile, pal, old):
    p = palmap(rom, ts) + tile // 2; sh = 4 * (tile & 1)
    assert (rom[p] >> sh) & 7 == old, (ts, hex(tile), rom[p] >> sh & 15)
    rom[p] = (rom[p] & ~(0xF << sh) & 0xFF) | (pal << sh)


def mart_tables(rom, log):
    V = importlib.import_module('phase_vgymdoor')
    ts = 35; e = fo(0xE1, 0x4000) + 15 * ts
    g = bytearray(V.unlz(rom, fo(rom[e], r16(rom, e + 1))))
    assert len(g) >= 0x5B0 and not any(g[16 * 0x5A:16 * 0x5A + 16]), len(g)
    mb = fo(rom[e + 3], r16(rom, e + 4)); cb = fo(rom[e + 6], r16(rom, e + 7)); nbk = (cb - mb) // 16
    assert 0x5A not in rom[mb:mb + 16 * nbk]
    g[16 * 0x5A:16 * 0x5A + 16] = g[16 * 0x37:16 * 0x37 + 16]
    for blk, cells in {0x1D: (5, 6, 9, 10), 0x2D: (13, 14), 0x31: (1, 2)}.items():
        for c in cells:
            assert rom[mb + 16 * blk + c] == 0x37, (hex(blk), c); rom[mb + 16 * blk + c] = 0x5A
    p = palmap(rom, ts) + 0x5A // 2; assert (rom[p] >> 0) & 7 == 5
    data = V.lz_literal(bytes(g)); assert V.unlz(data, 0) == bytes(g)
    o = fo(GFXB, 0x4000); rom[o:o + len(data)] = data
    rom[e:e + 3] = bytes([GFXB, 0x00, 0x40])
    log.append('第135弾 7・8：マンション屋上の 角 $4E → パレット 3、デパート屋上の 机 → タイル $5A（絵 $%02X:$4000）' % GFXB)


def gift_nickname(rom, log):
    from jptext import enc
    old = b'\x00' + enc('もらった　') + b'\x50\x01'
    n = 0; i = 0
    while True:
        i = rom.find(old, i)
        if i < 0: break
        tail_ = b'\x00' + enc('に') + b'\x4f' + enc('ニックネームを　つけますか？') + b'\x57'
        if rom[i + len(old) + 2:i + len(old) + 2 + len(tail_)] == tail_:
            whole = len(old) + 2 + len(tail_)
            new = b'\x01' + rom[i + len(old):i + len(old) + 2] + tail_
            rom[i:i + whole] = new + bytes(whole - len(new)); n += 1
        i += 1
    assert n >= 1
    log.append('第135弾 9：もらった ポケモンの ニックネームの 問いから「もらった」を 外した（%d か所）' % n)


def forest(rom, log):
    import xlat, phase_trainers as PT
    from jptext import enc
    Tb = xlat.Tables()
    ptr = [r16(rom, fo(0xE2, 0x595C) + 2 * i) for i in range(80)]
    free = 0x7600; assert not any(rom[fo(0xE2, free):fo(0xE2, 0x7C00)])
    pid = []
    for cname, nm, spr, x, y, mv, sight, party in FOREST_NEW:
        k = Tb.g_tc[cname]; lst = PT.parties(rom, 0xE2, ptr, k - 1, ptr)
        blob = b''.join(lst) + enc(nm) + b'\x50\x00' + b''.join(bytes([lv, sp]) for lv, sp in party) + b'\xff'
        o = fo(0xE2, free); rom[o:o + len(blob)] = blob
        rom[fo(0xE2, 0x595C) + 2 * (k - 1):fo(0xE2, 0x595C) + 2 * k] = w16(free)
        free += len(blob); pid.append((k, len(lst) + 1))
    assert free <= 0x7C00
    bk = copy_bank(rom, 0x69, COPY69, [FOREST])
    ao, b, ev = events(rom, *FOREST)
    for j, (cname, nm, spr, x, y, mv, sight, party) in enumerate(FOREST_NEW):
        seen, win, aft = PK_TEXTS[j]
        sa, wa, aa = bk.put(seen), bk.put(win), bk.put(aft)
        xa = bk.put(bytes([0x65, 0x47, 0x4C]) + w16(aa) + bytes([0x53, 0x49, 0x90]))
        ta = bk.put(w16(FL_FOREST[j]) + bytes(pid[j]) + w16(sa) + w16(wa) + b'\0\0' + w16(xa))
        ev['objects'].append(bytes([spr, y + 4, x + 4, mv, 0, 0xFF, 0xFF, 0x02, sight]) + w16(ta) + w16(0xFFFF))
    set_events(rom, *FOREST, ev, bk)
    log.append('第136弾：トキワの もり ミニスカート %s・むしとりしょうねん %s（$%02X の 写し）' % (pid[0], pid[1], COPY69))


def mask(d):
    """連れ歩きの したじき：色0 で 外から 届かない 所を 色1 に"""
    px = [[0] * 16 for _ in range(16)]
    for k, (ox, oy) in enumerate(((0, 0), (8, 0), (0, 8), (8, 8))):
        t = d[k * 16:k * 16 + 16]
        for y in range(8):
            for x in range(8): px[oy + y][ox + x] = ((t[y * 2] >> (7 - x)) & 1) | (((t[y * 2 + 1] >> (7 - x)) & 1) << 1)
    seen = set(); st = [(x, y) for x in range(16) for y in (0, 15)] + [(x, y) for y in range(16) for x in (0, 15)]
    st = [q for q in st if px[q[1]][q[0]] == 0]
    while st:
        x, y = st.pop()
        if (x, y) in seen: continue
        seen.add((x, y))
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            a, b = x + dx, y + dy
            if 0 <= a < 16 and 0 <= b < 16 and px[b][a] == 0 and (a, b) not in seen: st.append((a, b))
    mm = [[1 if (px[y][x] == 0 and (x, y) not in seen) else 0 for x in range(16)] for y in range(16)]
    out = bytearray()
    for (ox, oy) in ((0, 0), (8, 0), (0, 8), (8, 8)):
        for y in range(8):
            lo = 0
            for x in range(8): lo |= mm[oy + y][ox + x] << (7 - x)
            out += bytes([lo, 0])
    return bytes(out)
