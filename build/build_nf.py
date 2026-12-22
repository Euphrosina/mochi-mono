#!/usr/bin/env python3
"""Mochi Mono NF / NF Wide branch builder.

Starts from the MochiMono-*.otf base fonts and produces new OTF families that add

  * the complete Private Use Area icon set (10,379 codepoints) from a Nerd Fonts
    patched OFL font (glyf -> CFF cubic, exact quadratic conversion), one cell wide each;
  * the 162 programming ligatures, generated with the project's own
    build_ligature.py shape code at the matching cell width;
  * a choice of two cell widths: 500 (0.5 em, the original) and 600 (0.6 em),
    with CJK always exactly two cells.

All base outlines are redrawn into name-keyed CFF charstrings; on the 0.6 build
each glyph is re-centred inside its wider cell. Vertical metrics, isFixedPitch,
Panose proportion and the original copyright/license strings are preserved.

Usage:
    python3 build_nf.py --src ../fonts --nf /path/to/AnthropicMono-Regular-CJK-NF-Full.ttf --out ../fonts-nf
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.t2CharStringPen import T2CharStringPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

import build_ligature as bl
from build_ligature import measure, uname

VERSION = "1.100"
NF_PUA = lambda cp: 0xE000 <= cp <= 0xF8FF or 0xF0000 <= cp <= 0xFFFFD


def build(src_path, style, nf_path, cell, out_dir, family, suffix):
    src = TTFont(src_path)
    nf = TTFont(nf_path)
    cmap = src.getBestCmap()
    gs = src.getGlyphSet()
    hmtx = src["hmtx"]
    nfcm = nf.getBestCmap()
    nfgl = nf["glyf"]
    nfhm = nf["hmtx"]
    nf_pua = sorted(cp for cp in nfcm if NF_PUA(cp))
    assert len(nf_pua) == 10379, len(nf_pua)
    wide = cell * 2
    shift_1 = (cell - 500) // 2
    shift_2 = (wide - 1000) // 2

    metrics = measure(src)
    t = metrics["t"]
    bl.CELL = cell

    # --- rename + copy base outlines ---------------------------------------
    old_order = src.getGlyphOrder()
    rename = {old_order[0]: ".notdef"}
    new_cmap = {}
    for cp in sorted(cmap):
        old = cmap[cp]
        if old not in rename:
            rename[old] = "uni%04X" % cp if cp <= 0xFFFF else "u%X" % cp
        new_cmap[cp] = rename[old]
    order = [".notdef"] + [rename[o] for o in old_order[1:] if o in rename]
    charstrings, advance, lsb = {}, {}, {}
    for old, new in rename.items():
        old_w = hmtx[old][0]
        dx = shift_1 if old_w == 500 else (shift_2 if old_w == 1000 else 0)
        new_w = cell if old_w == 500 else (wide if old_w == 1000 else 0)
        pen = T2CharStringPen(new_w, None)
        gs[old].draw(TransformPen(pen, (1, 0, 0, 1, dx, 0)) if dx else pen)
        charstrings[new] = pen.getCharString()
        bp = BoundsPen(gs)
        gs[old].draw(bp)
        advance[new] = new_w
        lsb[new] = (int(round(bp.bounds[0])) + dx) if bp.bounds else 0

    # --- ligatures at this cell width ---------------------------------------
    ligs = bl.build_ligatures(metrics)
    ligs.update(bl.build_more_ligatures(metrics, gs, cmap, set(ligs)))
    for seq, (gname, shape, width) in ligs.items():
        charstrings[gname] = shape.to_charstring(width)
        advance[gname], lsb[gname] = width, shape.xmin()
        order.append(gname)

    # --- complete NF icon set, glyf -> CFF ----------------------------------
    s = cell / 1220.0                     # source icon cell is 1220 @ UPM 2000
    for cp in nf_pua:
        gname = "uni%04X" % cp if cp <= 0xFFFF else "u%X" % cp
        old = nfcm[cp]
        pen = T2CharStringPen(cell, None)
        # T2CharStringPen converts TrueType quadratics to CFF cubics exactly.
        nfgl[old].draw(TransformPen(pen, (s, 0, 0, s, 0, 0)), nfgl)
        charstrings[gname] = pen.getCharString()
        advance[gname] = cell
        lsb[gname] = int(round(nfhm[old][1] * s))
        new_cmap[cp] = gname
        order.append(gname)

    # --- tables --------------------------------------------------------------
    bold = style == "Bold"
    ps = "%s-%s" % (family.replace(" ", ""), style)
    full = "%s %s" % (family, style)
    fb = FontBuilder(1000, isTTF=False)
    fb.setupGlyphOrder(order)
    fb.setupCharacterMap(new_cmap)
    fb.setupCFF(ps, {"FullName": full, "FamilyName": family, "Weight": style}, charstrings, {})
    fb.setupHorizontalMetrics({n: (advance[n], lsb[n]) for n in order})
    asc, desc = 1160, -288
    fb.setupHorizontalHeader(ascent=asc, descent=desc, lineGap=0)
    names = src["name"]
    fb.setupNameTable({
        "copyright": names.getDebugName(0),
        "familyName": family,
        "styleName": style,
        "uniqueFontIdentifier": "%s;%s" % (VERSION, ps),
        "fullName": full,
        "version": "Version " + VERSION,
        "psName": ps,
        "licenseDescription": names.getDebugName(13),
        "licenseInfoURL": names.getDebugName(14),
    })
    fb.setupOS2(
        sTypoAscender=880, sTypoDescender=-120, sTypoLineGap=asc - desc - 1000,
        usWinAscent=asc, usWinDescent=-desc,
        sxHeight=543, sCapHeight=733,
        usWeightClass=700 if bold else 400,
        achVendID="UKWN", fsType=0,
    )
    os2 = fb.font["OS/2"]
    os2.panose.bProportion = 9
    os2.fsSelection = (0x20 if bold else 0x40)
    fb.font["head"].macStyle = 1 if bold else 0
    fb.setupPost(isFixedPitch=1)

    seqs = sorted(ligs, key=lambda x: (-len(x), x))
    lines = ["languagesystem DFLT dflt;", "languagesystem latn dflt;", "lookup MOCHI_LIGS {"]
    for seq in seqs:
        lines.append("  sub %s by %s;" % (" ".join(uname(c) for c in seq), ligs[seq][0]))
    lines += ["} MOCHI_LIGS;", "feature calt { lookup MOCHI_LIGS; } calt;",
              "feature liga { lookup MOCHI_LIGS; } liga;"]
    addOpenTypeFeaturesFromString(fb.font, "\n".join(lines))

    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "%s-%s.otf" % (suffix, style))
    fb.save(out)
    print("[%s] %s | %.2f MiB | %d glyphs | %d cmap | %d ligatures | cell %d | %d NF icons"
          % (style, os.path.basename(out), os.path.getsize(out) / 1048576,
             len(order), len(new_cmap), len(ligs), cell, len(nf_pua)), flush=True)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True)
    ap.add_argument("--nf", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    for cell, family, suffix in ((500, "Mochi Mono NF", "MochiMonoNF"),
                                 (600, "Mochi Mono NF Wide", "MochiMonoNF-Wide")):
        for style in ("Regular", "Bold"):
            build(os.path.join(args.src, "MochiMono-%s.otf" % style),
                  style, args.nf, cell, args.out, family, suffix)


if __name__ == "__main__":
    main()
