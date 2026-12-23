#!/usr/bin/env python3
"""Mochi Mono 点零分支：只改 U+0030 一个字形，在 0 的字腔中央补一枚圆点。

其余字形轮廓、步进、cmap、GSUB/GPOS、垂直度量、版权与许可字段一律不动。
基于 NF 分支四枚 OTF(name-keyed CFF)生成两枚家族、四枚字体。

Usage:
    python3 build_dotted_zero.py --src ../_mochi_out/fonts --out ../_mochi_dot/fonts
"""
import argparse
import math
import os
import sys
from pathlib import Path

from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.t2CharStringPen import T2CharStringPen
from fontTools.ttLib import TTFont

VERSION = '1.200'
KAPPA = 0.5522847498307936  # 四段三次贝塞尔拟合圆
FAMILY = {
    'MochiMonoNF': 'Mochi Mono NF Dot',
    'MochiMonoNF-Wide': 'Mochi Mono NF Wide Dot',
}
SUFFIX = {
    'MochiMonoNF': 'MochiMonoNF-Dot',
    'MochiMonoNF-Wide': 'MochiMonoNF-Wide-Dot',
}


def dot_radius(bounds, style):
    """圆点半径由 0 的字腔宽度与字重决定,与格宽无关。"""
    x0, y0, x1, y1 = bounds
    w = x1 - x0
    base = 0.115 * w                      # 约为 0 外框宽的 11.5%
    if style == 'Bold':
        base *= 1.28
    return base


def add_dot(pen, cx, cy, r):
    """逆时针补一枚实心圆点轮廓。"""
    k = KAPPA * r
    pen.moveTo((cx + r, cy))
    pen.curveTo((cx + r, cy + k), (cx + k, cy + r), (cx, cy + r))
    pen.curveTo((cx - k, cy + r), (cx - r, cy + k), (cx - r, cy))
    pen.curveTo((cx - r, cy - k), (cx - k, cy - r), (cx, cy - r))
    pen.curveTo((cx + k, cy - r), (cx + r, cy - k), (cx + r, cy))
    pen.closePath()


def build(src, out):
    f = TTFont(str(src))
    name = src.name
    stem, _, style = name[:-4].partition('-') if False else (None, None, None)
    # MochiMonoNF-Regular.otf / MochiMonoNF-Wide-Bold.otf
    body = src.stem
    for key in sorted(FAMILY, key=len, reverse=True):
        if body.startswith(key + '-'):
            style = body[len(key) + 1:]
            break
    else:
        raise SystemExit('无法识别源字体: ' + name)
    family = FAMILY[key]
    suffix = SUFFIX[key]
    cell = 600 if 'Wide' in key else 500

    top = f['CFF '].cff.topDictIndex[0]
    cm = f.getBestCmap()
    gn = cm[0x30]
    gs = f.getGlyphSet()
    width = f['hmtx'][gn][0]

    bp = BoundsPen(gs)
    gs[gn].draw(bp)
    bounds = bp.bounds
    assert bounds is not None
    cx = (bounds[0] + bounds[2]) / 2
    cy = (bounds[1] + bounds[3]) / 2
    r = dot_radius(bounds, style)

    pen = T2CharStringPen(width, gs)
    gs[gn].draw(pen)                       # 原轮廓逐点重绘,不改动
    add_dot(pen, cx, cy, r)
    new_cs = pen.getCharString(private=getattr(top, 'Private', None),
                               globalSubrs=f['CFF '].cff.GlobalSubrs)
    old_program = list(top.CharStrings[gn].program)
    top.CharStrings[gn] = new_cs

    # 只改名字,版权行(nameID 0 / 13)与许可 URL 原样留着
    ps = '%s-%s' % (suffix, style)
    full = '%s %s' % (family, style)
    names = f['name']
    for nid, val in ((1, family), (2, style), (3, '%s;%s' % (VERSION, ps)),
                     (4, full), (5, 'Version ' + VERSION), (6, ps)):
        names.setName(val, nid, 3, 1, 0x409)
        names.setName(val, nid, 1, 0, 0)

    dst = out / ('%s-%s.otf' % (suffix, style))
    f.save(str(dst))
    f.close()

    # 立刻回读核对
    g = TTFont(str(dst))
    t2 = g['CFF '].cff.topDictIndex[0]
    cm2 = g.getBestCmap()
    assert cm2[0x30] == gn
    assert g['hmtx'][gn][0] == width
    bp2 = BoundsPen(g.getGlyphSet())
    g.getGlyphSet()[gn].draw(bp2)
    assert bp2.bounds == bounds, (bp2.bounds, bounds)
    prog = list(t2.CharStrings[gn].program)
    assert prog[:len(old_program) - 1] == old_program[:-1], '原轮廓被改动'
    assert len(prog) > len(old_program), '圆点没写进去'
    g.close()
    print('  %-36s bbox %s  中心 (%.0f, %.0f)  点半径 %.1f  prog %d -> %d'
          % (dst.name, bounds, cx, cy, r, len(old_program), len(prog)), flush=True)
    return {'file': dst.name, 'source': name, 'family': family, 'style': style,
            'cell': cell, 'zero_bbox': bounds, 'dot_center': (cx, cy),
            'dot_radius': r, 'advance': width,
            'program_old': len(old_program), 'program_new': len(prog)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True)
    ap.add_argument('--out', required=True)
    a = ap.parse_args()
    src, out = Path(a.src), Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    report = []
    for p in sorted(src.glob('*.otf')):
        report.append(build(p, out))
    import json
    (out.parent / '点零台账.json').write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    print('共 %d 枚' % len(report), flush=True)


if __name__ == '__main__':
    main()
