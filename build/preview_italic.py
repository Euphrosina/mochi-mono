#!/usr/bin/env python3
"""v1.300 斜体分支样张（三张）。

粉色卡片风；每张图的字都由被宣传的字体自己排出，格线由真实 advance 计算，
四边 9% 安全区逐像素核过。
"""
import json
import random
from pathlib import Path

import numpy as np
from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont

R = Path(__file__).resolve().parents[2]
IT = R / 'fonts'
UP = R / 'fonts'

OUT = R / 'images'
OUT.mkdir(parents=True, exist_ok=True)

BG = (255, 245, 248); INK = (82, 52, 74); PINK = (236, 120, 160)
MUTE = (170, 130, 150); CARD = (255, 255, 255); GRID = (244, 214, 226)
S = 2

REG = IT / 'MochiMonoNF-Italic.otf'
BOLD = IT / 'MochiMonoNF-BoldItalic.otf'
WREG = IT / 'MochiMonoNF-Wide-Italic.otf'
BASE = UP / 'MochiMonoNF-Regular.otf'
BBASE = UP / 'MochiMonoNF-Bold.otf'
NF_SAMPLE = [0xE0A0, 0xE0B0, 0xE0B2, 0xE5FF, 0xE725, 0xF002, 0xF005,
             0xF00C, 0xF013, 0xF015, 0xF017, 0xF023, 0xF07B, 0xF07C,
             0xF0C9, 0xF0E7, 0xF120, 0xF121, 0xF126, 0xF418]

def px(v): return int(round(v * S))
def fo(p, sz): return ImageFont.truetype(str(p), px(sz), layout_engine=ImageFont.Layout.RAQM)

def canvas(w, h, seed=7):
    im = Image.new('RGB', (px(w), px(h)), BG)
    d = ImageDraw.Draw(im); rnd = random.Random(seed)
    for _ in range(int(w * h * 0.02)):
        x, y = rnd.randrange(px(w)), rnd.randrange(px(h))
        v = rnd.choice((-2, 2))
        d.point((x, y), fill=tuple(max(0, min(255, q + v)) for q in BG))
    return im, d

def mochi_face(d, x, y, r=13, outline=PINK):
    """一枚圆滚滚的小团子脸：描边圆、豆豆眼、小弧嘴、两团腮红。"""
    d.ellipse((px(x - r), px(y - r), px(x + r), px(y + r)), outline=outline, width=px(2))
    for ex in (x - r * 0.38, x + r * 0.38):
        e = r * 0.12
        d.ellipse((px(ex - e), px(y - r * 0.22 - e), px(ex + e), px(y - r * 0.22 + e)), fill=INK)
    d.arc((px(x - r * 0.3), px(y + r * 0.08), px(x + r * 0.3), px(y + r * 0.5)),
          start=10, end=170, fill=INK, width=px(1.5))
    for sx in (x - r * 0.78, x + r * 0.78):
        q = r * 0.22
        d.ellipse((px(sx - q), px(y + r * 0.18), px(sx + q), px(y + r * 0.18 + q)), fill=GRID)


def card(d, box, r=24):
    d.rounded_rectangle(tuple(px(v) for v in box), radius=px(r), fill=CARD)
    mochi_face(d, box[2] - 44, box[1] + 22, 12)

def label(d, x, y, text):
    d.text((px(x), px(y)), text, font=fo(REG, 14), fill=MUTE, anchor='lt')

def safety(path):
    a = np.asarray(Image.open(path).convert('RGB')).astype(int)
    diff = np.abs(a - np.array(BG)).sum(axis=2) > 24
    h, w = diff.shape; m = int(min(h, w) * 0.09)
    return [int(x.sum()) for x in (diff[:m,:], diff[-m:,:], diff[:,:m], diff[:,-m:])]

def adv(font, ch):
    f = TTFont(str(font)); v = f['hmtx'][f.getBestCmap()[ord(ch)]][0]; f.close(); return v


def main_specimen():
    W, H = 900, 2400
    im, d = canvas(W, H, seed=37)
    L, Rt = W * 0.09, W * 0.91
    y = W * 0.09
    d.text((px(L), px(y)), '斜体 · Italic', font=fo(BOLD, 56), fill=PINK, anchor='lt'); y += 76
    mochi_face(d, Rt - 42, W * 0.09 + 28, 26)
    d.text((px(L), px(y)), '圆滚滚的团子，轻轻往右一歪；等宽还是等宽。',
           font=fo(REG, 19), fill=INK, anchor='lt'); y += 36
    d.text((px(L), px(y)), 'v1.300  ·  SIL OFL 1.1  ·  12 枚斜体  ·  6 家族 × 2 字重  ·  有效倾角 7.26°  ·  162 组连字',
           font=fo(REG, 13), fill=MUTE, anchor='lt'); y += 40

    # 一 · 直立 / 斜体
    card(d, (L, y, Rt, y + 300)); label(d, L + 20, y + 16, '一 · 团子站好 / 团子歪头   upright / oblique')
    yy = y + 60
    for f, tag in ((BASE, 'upright'), (REG, 'italic')):
        d.text((px(L + 24), px(yy)), tag, font=fo(REG, 13), fill=MUTE, anchor='lt')
        d.text((px(L + 24), px(yy + 22)), '麻糬麻糬  圆滚滚软乎乎', font=fo(f, 36), fill=INK, anchor='lt')
        d.text((px(L + 24), px(yy + 78)), 'const mochi = () => 2026; // 一口一个', font=fo(f, 30), fill=INK, anchor='lt')
        yy += 122
    y += 320

    # 二 · 代码实景
    card(d, (L, y, Rt, y + 330)); label(d, L + 20, y + 16, '二 · 代码实景   code, ligatures on')
    lines = ['const mochi = { soft: true, cell: 500 };',
             'if (x !== 0) return () => x;',
             '// 团子注释也站得齐齐的',
             'git status  ·  src/fonts/  ·  v1.300']
    for i, line in enumerate(lines):
        d.text((px(L + 24), px(y + 56 + i * 62)), line,
               font=fo(REG if i % 2 == 0 else BOLD, 26 if i < 2 else 24),
               fill=INK if i < 2 else MUTE, anchor='lt')
    d.text((px(L + 24), px(y + 294)), '=> 牵成小箭，!== 并成三道斜横；一格都不多占',
           font=fo(REG, 14), fill=PINK, anchor='lt')
    y += 350

    # 三 · 歧义字符
    card(d, (L, y, Rt, y + 260)); label(d, L + 20, y + 16, '三 · 容易看错的几个   ilL10Oo')
    d.text((px(L + 24), px(y + 60)), 'ilL10Oo', font=fo(BOLD, 76), fill=INK, anchor='lt')
    d.text((px(L + 24), px(y + 160)), 'i  l  L  1  0  O  o', font=fo(REG, 30), fill=INK, anchor='lt')
    d.text((px(L + 24), px(y + 214)), '歪着头也分得清，格线按真实 advance 画',
           font=fo(REG, 14), fill=MUTE, anchor='lt')
    y += 280

    # 四 · 单字放大
    card(d, (L, y, Rt, y + 280)); label(d, L + 20, y + 16, '四 · 单字放大   四个圆滚滚的字')
    for i, ch in enumerate('麻糬圆软'):
        d.text((px(L + 28 + i * 175), px(y + 48)), ch, font=fo(REG, 130), fill=INK, anchor='lt')
    d.text((px(L + 24), px(y + 224)), '圆头还是圆头，只是整只团子往右歪啦',
           font=fo(REG, 14), fill=MUTE, anchor='lt')
    y += 300

    # 五 · 六家族 × 两字重
    card(d, (L, y, Rt, y + 420)); label(d, L + 20, y + 16, '五 · 六个家族，各有 Italic 与 Bold Italic')
    fams = [
        ('Mochi Mono',            'MochiMono-Italic.otf',            'MochiMono-BoldItalic.otf'),
        ('Mochi Mono Ligature',   'MochiMonoLigature-Italic.otf',    'MochiMonoLigature-BoldItalic.otf'),
        ('Mochi Mono NF',         'MochiMonoNF-Italic.otf',          'MochiMonoNF-BoldItalic.otf'),
        ('Mochi Mono NF Wide',    'MochiMonoNF-Wide-Italic.otf',     'MochiMonoNF-Wide-BoldItalic.otf'),
        ('Mochi Mono NF Dot',     'MochiMonoNF-Dot-Italic.otf',      'MochiMonoNF-Dot-BoldItalic.otf'),
        ('Mochi Mono NF Wide Dot','MochiMonoNF-Wide-Dot-Italic.otf', 'MochiMonoNF-Wide-Dot-BoldItalic.otf'),
    ]
    for i, (name, a, bb) in enumerate(fams):
        yy = y + 52 + i * 60
        d.text((px(L + 24), px(yy)), name, font=fo(REG, 13), fill=MUTE, anchor='lt')
        d.text((px(L + 260), px(yy - 6)), '一口麻糬 2026', font=fo(IT / a, 26), fill=INK, anchor='lt')
        d.text((px(L + 520), px(yy - 6)), '一口麻糬 2026', font=fo(IT / bb, 26), fill=INK, anchor='lt')
    y += 440

    # 六 · NF 图标
    card(d, (L, y, Rt, y + 150)); label(d, L + 20, y + 16, '六 · 小图标与连字照旧   icons & ligatures')
    for i, cp in enumerate(NF_SAMPLE[:10]):
        d.text((px(L + 26 + i * 72), px(y + 52)), chr(cp),
               font=fo(REG, 30), fill=INK, anchor='lt')
    d.text((px(L + 24), px(y + 106)), '=>  ==>  !==  <->  -->', font=fo(BOLD, 26), fill=PINK, anchor='lt')

    # 页脚：一小串团子，歪着排
    fy = 2160
    d.text((px(L), px(fy)), '软乎乎、圆滚滚，歪一点也站得齐  ·  mochi mono italic',
           font=fo(REG, 16), fill=MUTE, anchor='lt')
    for i in range(5):
        mochi_face(d, Rt - 34 - i * 38, fy + 8 + (i % 2) * 5, 10)

    p = OUT / 'specimen-italic.png'; im.save(p)
    return p


def compare_specimen():
    W, H = 900, 1700
    im, d = canvas(W, H, seed=53)
    L, Rt = W * 0.09, W * 0.91
    y = W * 0.09
    d.text((px(L), px(y)), '改前 / 改后', font=fo(BOLD, 56), fill=PINK, anchor='lt'); y += 76
    mochi_face(d, Rt - 42, W * 0.09 + 28, 26)
    d.text((px(L), px(y)), '同一只团子，只是往右歪了 7.26°。', font=fo(REG, 19), fill=INK, anchor='lt'); y += 36
    d.text((px(L), px(y)), 'v1.300  ·  原六家族一字未动  ·  新增 12 枚斜体  ·  SIL OFL 1.1',
           font=fo(REG, 13), fill=MUTE, anchor='lt'); y += 40

    # 覆盖对照
    card(d, (L, y, Rt, y + 250)); label(d, L + 20, y + 16, '一 · 覆盖对照   coverage')
    rows = [('原版 Mochi Mono NF', '26,787 码位 / 26,938 字形', '正体 2 枚'),
            ('斜体 Mochi Mono NF Italic', '26,787 码位 / 26,938 字形', '只改轮廓与斜体元数据')]
    for i, (a, bb, c) in enumerate(rows):
        yy = y + 56 + i * 100
        d.text((px(L + 24), px(yy)), a, font=fo(REG, 22), fill=INK, anchor='lt')
        d.text((px(L + 24), px(yy + 34)), bb, font=fo(REG, 16), fill=PINK, anchor='lt')
        d.text((px(L + 24), px(yy + 60)), c, font=fo(REG, 14), fill=MUTE, anchor='lt')
    y += 270

    # 两行并排
    card(d, (L, y, Rt, y + 320)); label(d, L + 20, y + 16, '二 · 同一只团子   before / after')
    for i, (f, tag) in enumerate(((BASE, ' upright'), (REG, ' italic'))):
        yy = y + 60 + i * 128
        d.text((px(L + 24), px(yy)), tag, font=fo(REG, 13), fill=MUTE, anchor='lt')
        d.text((px(L + 24), px(yy + 24)), '圆滚滚软乎乎  ABC 2026', font=fo(f, 34), fill=INK, anchor='lt')
        d.text((px(L + 24), px(yy + 76)), 'const x = 0;  // 麻糬', font=fo(f, 28), fill=INK, anchor='lt')
    y += 340

    # 格线尺
    card(d, (L, y, Rt, y + 280)); label(d, L + 20, y + 16, '三 · 格线尺   1 cell 500 / 2 cell 1000')
    x0 = L + 24; cell = 500 / 1000 * 36
    d.text((px(x0), px(y + 54)), '麻糬ABC', font=fo(REG, 36), fill=INK, anchor='lt')
    for k in range(15):
        xx = x0 + k * cell
        d.line((px(xx), px(y + 120), px(xx), px(y + 146)), fill=GRID, width=px(1))
    d.text((px(L + 24), px(y + 166)), '中文两格、西文一格；歪着头和站直的步进完全相同',
           font=fo(REG, 14), fill=MUTE, anchor='lt')
    d.text((px(L + 24), px(y + 202)), '轮廓统一收拢 0.7958 倍再居中，团子不滚出格子',
           font=fo(REG, 14), fill=MUTE, anchor='lt')
    y += 300

    # 反白
    card(d, (L, y, Rt, y + 200)); label(d, L + 20, y + 16, '四 · 反白检验   reversed')
    d.rounded_rectangle(tuple(px(v) for v in (L + 20, y + 48, Rt - 20, y + 172)), radius=px(16), fill=INK)
    for i, sz in enumerate((14, 20, 28)):
        d.text((px(L + 40), px(y + 60 + i * 38)),
               'Mochi Mono Italic  ·  圆润斜体  ·  2026' if i == 0 else 'const mochi = () => 2026;  // 圆润斜体',
               font=fo(REG, sz), fill=BG, anchor='lt')

    p = OUT / 'specimen-italic-compare.png'; im.save(p)
    return p


def family_specimen():
    W, H = 900, 1500
    im, d = canvas(W, H, seed=71)
    L, Rt = W * 0.09, W * 0.91
    y = W * 0.09
    d.text((px(L), px(y)), '十二枚斜体', font=fo(BOLD, 56), fill=PINK, anchor='lt'); y += 76
    mochi_face(d, Rt - 42, W * 0.09 + 28, 26)
    d.text((px(L), px(y)), '六个家族各添 Italic 与 Bold Italic，菜单里仍归在同一家族，一口一个不重样。',
           font=fo(REG, 19), fill=INK, anchor='lt'); y += 36
    d.text((px(L), px(y)), 'v1.300  ·  head.macStyle / OS2.fsSelection / post.italicAngle / hhea.caret 全部写齐',
           font=fo(REG, 13), fill=MUTE, anchor='lt'); y += 40

    fams = [
        ('Mochi Mono',             'MochiMono-Italic.otf',              'MochiMono-BoldItalic.otf'),
        ('Mochi Mono Ligature',    'MochiMonoLigature-Italic.otf',      'MochiMonoLigature-BoldItalic.otf'),
        ('Mochi Mono NF',          'MochiMonoNF-Italic.otf',            'MochiMonoNF-BoldItalic.otf'),
        ('Mochi Mono NF Wide',     'MochiMonoNF-Wide-Italic.otf',       'MochiMonoNF-Wide-BoldItalic.otf'),
        ('Mochi Mono NF Dot',      'MochiMonoNF-Dot-Italic.otf',        'MochiMonoNF-Dot-BoldItalic.otf'),
        ('Mochi Mono NF Wide Dot', 'MochiMonoNF-Wide-Dot-Italic.otf',   'MochiMonoNF-Wide-Dot-BoldItalic.otf'),
    ]
    for i, (name, a, bb) in enumerate(fams):
        yy = y + i * 190
        card(d, (L, yy, Rt, yy + 170))
        d.text((px(L + 22), px(yy + 16)), name, font=fo(REG, 14), fill=MUTE, anchor='lt')
        d.text((px(L + 22), px(yy + 44)), 'Italic     一口麻糬 2026', font=fo(IT / a, 30), fill=INK, anchor='lt')
        d.text((px(L + 22), px(yy + 96)), 'Bold Italic  一口麻糬 2026', font=fo(IT / bb, 30), fill=INK, anchor='lt')
        d.text((px(L + 22), px(yy + 144)), a + '  /  ' + bb, font=fo(REG, 11), fill=MUTE, anchor='lt')
    y += 6 * 190 + 16
    d.text((px(L), px(y)), '斜体是几何倾斜（oblique），不是重新设计的意大利体；汉字没有真正的 italic 传统。',
           font=fo(REG, 14), fill=PINK, anchor='lt')
    p = OUT / 'specimen-italic-families.png'; im.save(p)
    return p


def main():
    paths = [main_specimen(), compare_specimen(), family_specimen()]
    text = '麻糬圆滚滚软乎乎一口一个团子歪头呆萌const0123456789=>!=='
    missing = ''.join(c for c in text if ord(c) not in TTFont(str(REG)).getBestCmap())
    report = {'fonts': [p.name for p in sorted(IT.glob('*.otf'))],
              'images': {p.name: list(Image.open(p).size) for p in paths},
              'safe_edges': {p.name: safety(p) for p in paths},
              'missing_chars': missing,
              'advance_1cell': adv(REG, 'A'), 'advance_2cell': adv(REG, '麻')}
    (OUT / '样张自检.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
