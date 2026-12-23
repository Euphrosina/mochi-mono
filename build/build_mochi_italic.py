#!/usr/bin/env python3
"""Mochi Mono 斜体（oblique）构建 v1.300。

对六个家族、两个档字重的 CFF 轮廓施加同一组仿射变换：
    x' = s * (x + K * y) + dx_glyph,  y' = y
即先整体右倾（shear），再按全库最紧的一枚字形统一横向收拢 s，
最后把每枚字形的墨迹重心放回自己的步进格中央，保证严格等宽不跑偏。

只改 CFF 轮廓与斜体相关的元数据；cmap、步进、GSUB/GPOS、竖排度量、
连字与 NF 图标码位一概不动。

Usage:
    python3 build_mochi_italic.py --out _mochi_italic/fonts
"""
import argparse
import json
import math
from pathlib import Path

from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.t2CharStringPen import T2CharStringPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

R = Path('/data/workspace')
K = 0.16           # 几何右倾量，atan(K) ≈ 9.1°
MARGIN = 12        # 字形在步进格内留出的左右余量
VERSION = '1.300'

# 基底 -> 斜体输出名、家族名、字重
SOURCES = [
    ('_mochi/fonts/MochiMono-Regular.otf',        'MochiMono-Italic.otf',              'Mochi Mono',              'Italic'),
    ('_mochi/fonts/MochiMono-Bold.otf',           'MochiMono-BoldItalic.otf',          'Mochi Mono',              'Bold Italic'),
    ('_mochi/fonts/MochiMonoLigature-Regular.otf','MochiMonoLigature-Italic.otf',      'Mochi Mono Ligature',     'Italic'),
    ('_mochi/fonts/MochiMonoLigature-Bold.otf',   'MochiMonoLigature-BoldItalic.otf',  'Mochi Mono Ligature',     'Bold Italic'),
    ('_mochi_out/fonts/MochiMonoNF-Regular.otf',        'MochiMonoNF-Italic.otf',            'Mochi Mono NF',           'Italic'),
    ('_mochi_out/fonts/MochiMonoNF-Bold.otf',           'MochiMonoNF-BoldItalic.otf',        'Mochi Mono NF',           'Bold Italic'),
    ('_mochi_out/fonts/MochiMonoNF-Wide-Regular.otf',   'MochiMonoNF-Wide-Italic.otf',       'Mochi Mono NF Wide',      'Italic'),
    ('_mochi_out/fonts/MochiMonoNF-Wide-Bold.otf',      'MochiMonoNF-Wide-BoldItalic.otf',   'Mochi Mono NF Wide',      'Bold Italic'),
    ('_mochi_dot/fonts/MochiMonoNF-Dot-Regular.otf',    'MochiMonoNF-Dot-Italic.otf',        'Mochi Mono NF Dot',       'Italic'),
    ('_mochi_dot/fonts/MochiMonoNF-Dot-Bold.otf',       'MochiMonoNF-Dot-BoldItalic.otf',    'Mochi Mono NF Dot',       'Bold Italic'),
    ('_mochi_dot/fonts/MochiMonoNF-Wide-Dot-Regular.otf','MochiMonoNF-Wide-Dot-Italic.otf',  'Mochi Mono NF Wide Dot',  'Italic'),
    ('_mochi_dot/fonts/MochiMonoNF-Wide-Dot-Bold.otf',   'MochiMonoNF-Wide-Dot-BoldItalic.otf','Mochi Mono NF Wide Dot', 'Bold Italic'),
]


def glyph_shear_bounds(gs, name, k):
    bp = BoundsPen(gs)
    gs[name].draw(TransformPen(bp, (1, 0, k, 1, 0, 0)))
    return bp.bounds


def glyph_bounds(gs, name):
    bp = BoundsPen(gs)
    gs[name].draw(bp)
    return bp.bounds


def global_scale(fonts):
    """只考虑原本就落在步进格内的字形，求全库统一横向量表 s。"""
    s = 1.0
    worst = None
    for p in fonts:
        f = TTFont(str(p))
        gs = f.getGlyphSet(); hm = f['hmtx'].metrics
        for n in f.getGlyphOrder():
            adv = hm.get(n, (0, 0))[0]
            if adv <= 0: continue
            b0 = glyph_bounds(gs, n)
            if not b0 or (b0[2] - b0[0]) > adv - 2 * MARGIN:
                continue           # 原本就跨格的字形（连字、Powerline 等），不替它们收窄全库
            b = glyph_shear_bounds(gs, n, K)
            if not b: continue
            ratio = (adv - 2 * MARGIN) / (b[2] - b[0])
            if ratio < s:
                s, worst = ratio, (p.name, n, adv, round(b[2] - b[0]))
        f.close()
    return min(1.0, s), worst


def build(src, dst, family, subfamily, s):
    f = TTFont(str(src))
    f.recalcTimestamp = False
    td = f['CFF '].cff.topDictIndex[0]
    charstrings = td.CharStrings
    gs = f.getGlyphSet()
    hm = f['hmtx'].metrics

    info, min_x, min_y, max_x, max_y = [], 1 << 30, 1 << 30, -1 << 30, -1 << 30
    min_lsb = 1 << 30; max_extent = -1 << 30; max_adv = 0
    for n in f.getGlyphOrder():
        adv = hm.get(n, (0, 0))[0]
        max_adv = max(max_adv, adv)
        b = glyph_shear_bounds(gs, n, K)
        if not b:
            # 空轮廓：只需保留字形名与宽度，不写轮廓
            dx = 0
            new = T2CharStringPen(adv, None).getCharString(
                private=charstrings[n].private, globalSubrs=charstrings[n].globalSubrs)
            charstrings[n] = new
            hm[n] = (adv, 0)
            continue
        dx = adv / 2 - s * (b[0] + b[2]) / 2
        pen = T2CharStringPen(adv, None)
        gs[n].draw(TransformPen(pen, (s, 0, s * K, 1, dx, 0)))
        new = pen.getCharString(private=charstrings[n].private,
                                globalSubrs=charstrings[n].globalSubrs)
        charstrings[n] = new
        x0, y0, x1, y1 = s * b[0] + dx, b[1], s * b[2] + dx, b[3]
        lsb = int(round(x0))
        hm[n] = (adv, lsb)
        min_x, min_y, max_x, max_y = min(min_x, x0), min(min_y, y0), max(max_x, x1), max(max_y, y1)
        min_lsb = min(min_lsb, lsb)
        max_extent = max(max_extent, lsb + (x1 - x0))
        info.append({'glyph': n, 'advance': adv, 'lsb': lsb})

    # 斜体元数据
    angle = math.degrees(math.atan(s * K))
    td.FontBBox = [int(min_x), int(min_y), int(max_x), int(max_y)]
    f['head'].macStyle = (f['head'].macStyle | 0x2) & ~0x0
    f['post'].italicAngle = -round(angle, 1)
    hh = f['hhea']
    hh.caretSlopeRise, hh.caretSlopeRun, hh.caretOffset = 1000, int(round(s * K * 1000)), 0
    hh.minLSB, hh.minRSB, hh.xMaxExtent = min_lsb, 0, int(max_extent)
    hh.advanceWidthMax = max_adv
    o2 = f['OS/2']
    o2.fsSelection = (o2.fsSelection & ~0x40) | 0x1

    nm = f['name']
    stem = dst.stem
    def setname(nid, val):
        nm.setName(val, nid, 3, 1, 0x409)
        nm.setName(val, nid, 1, 0, 0)
    setname(2, subfamily)
    setname(3, '%s;Mochi;%s' % (VERSION, stem))
    setname(4, '%s %s' % (family, subfamily))
    setname(5, 'Version ' + VERSION)
    setname(6, stem)

    f.save(str(dst))
    f.close()

    # 回读验收
    g = TTFont(str(dst))
    b = TTFont(str(src))
    assert len(g.getBestCmap()) == len(b.getBestCmap())
    assert all(g.getBestCmap()[c] == v for c, v in b.getBestCmap().items())
    assert all(g['hmtx'][n][0] == b['hmtx'][n][0] for n in b.getGlyphOrder())
    assert g['maxp'].numGlyphs == b['maxp'].numGlyphs
    assert set(g.getGlyphOrder()) == set(b.getGlyphOrder())
    for tag in ('GSUB', 'GPOS', 'BASE', 'VORG', 'vhea', 'vmtx'):
        if tag in b:
            assert b.getTableData(tag) == g.getTableData(tag), tag
    assert g['OS/2'].fsSelection & 0x1 and not (g['OS/2'].fsSelection & 0x40)
    assert g['head'].macStyle & 0x2
    assert abs(g['post'].italicAngle + angle) < 0.15
    assert g['hhea'].caretSlopeRun == int(round(s * K * 1000))
    # 抽 200 枚字形：把原轮廓按同一仿射变换推出 expected bbox，
    # 与新轮廓实测 bbox 比对（CFF 重编码会吃掉亚单位零长线段，允许 3 单位误差）；
    # 顺带量墨迹是否落在步进格内。
    import random
    rnd = random.Random(7)
    picked = rnd.sample(b.getGlyphOrder(), min(200, len(b.getGlyphOrder())))
    overflow = 0; bbox_mismatch = 0
    gs_b, gs_g = b.getGlyphSet(), g.getGlyphSet()
    for n in picked:
        sh = glyph_shear_bounds(gs_b, n, K)
        adv = g['hmtx'][n][0]
        bp = BoundsPen(gs_g); gs_g[n].draw(bp)
        if sh and bp.bounds:
            dx = adv / 2 - s * (sh[0] + sh[2]) / 2
            exp = (s * sh[0] + dx, sh[1], s * sh[2] + dx, sh[3])
            if max(abs(a - c) for a, c in zip(exp, bp.bounds)) > 3:
                bbox_mismatch += 1
            if bp.bounds[0] < -MARGIN - 8 or bp.bounds[2] > adv + MARGIN + 8:
                overflow += 1
    assert bbox_mismatch == 0, bbox_mismatch
    res = {'file': dst.name, 'source': src.name, 'family': family,
           'subfamily': subfamily, 'shear': K, 'scale': round(s, 5),
           'effective_angle': round(angle, 2), 'italicAngle': g['post'].italicAngle,
           'codepoints': len(g.getBestCmap()), 'glyphs': g['maxp'].numGlyphs,
           'advance_values': sorted({v[0] for v in g['hmtx'].metrics.values()}),
           'FontBBox': list(g['CFF '].cff.topDictIndex[0].FontBBox),
           'sampled_glyphs': len(picked), 'sampled_overflow': overflow,
           'bbox_mismatch': bbox_mismatch}
    g.close(); b.close()
    print('  %-42s 字形 %d | 码位 %d | 有效倾角 %.2f° | 抽样越界 %d'
          % (dst.name, res['glyphs'], res['codepoints'], angle, overflow), flush=True)
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', required=True)
    a = ap.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    fonts = [R / s[0] for s in SOURCES]
    print('计算全库统一收拢系数...', flush=True)
    s, worst = global_scale(fonts)
    print('  K=%.3f (%.1f°)  s=%.5f  有效倾角 %.2f°  最紧字形 %s'
          % (K, math.degrees(math.atan(K)), s, math.degrees(math.atan(s * K)), worst), flush=True)
    res = []
    for rel, name, fam, sub in SOURCES:
        res.append(build(R / rel, out / name, fam, sub, s))
    (out.parent / '斜体台账.json').write_text(
        json.dumps({'version': VERSION, 'shear': K, 'scale': round(s, 5),
                    'effective_angle': round(math.degrees(math.atan(s * K)), 2),
                    'fonts': res}, ensure_ascii=False, indent=2) + '\n')
    print('共 %d 枚' % len(res), flush=True)


if __name__ == '__main__':
    main()
