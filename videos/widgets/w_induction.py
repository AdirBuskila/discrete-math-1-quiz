# -*- coding: utf-8 -*-
"""Induction widgets for the induction videos (I01..I09): a row of dominoes (the picture of the induction principle)
and a column of proof lines (base / step / conclusion), each line revealed on its own.

SVG never contains TeX: domino labels are plain text ("P(1)"). Every class is prefixed ind-.

Ids (all hidden at start unless noted):
  dominoes(pfx, n):  {pfx}-u-<i> domino i standing (VISIBLE at start), {pfx}-f-<i> domino i fallen (leaning on the next),
                     {pfx}-hi-<i> a ring around domino i, {pfx}-push the push arrow at the first domino,
                     {pfx}-x a red cross over the push arrow ("no base"); i = 1..n
  lines(pfx, rows):  {pfx}-<id> one proof line per row (tag + math)
"""
import math
import html as _html

W, H = 50, 170          # domino size (px, SVG units)
GAP = 118               # distance between the left edges of neighbouring dominoes


def _tilt():
    """the angle at which a fallen domino leans on the next one (its top corner touches the next domino)"""
    return math.degrees(math.asin((GAP - W) / H))


def dominoes(pfx, n=8, labels=None, last_label="…"):
    """n dominoes in a row; labels[i-1] is written under domino i (default "P(i)"), the last one gets last_label."""
    labels = labels or [f"P({i})" for i in range(1, n + 1)]
    if last_label is not None:
        labels = labels[:n - 1] + [last_label]
    x0, base = 110, 240
    width = x0 + (n - 1) * GAP + W + 60
    th = _tilt()
    out = [f'<svg class="ind-dom" id="{pfx}" viewBox="0 0 {width} 320" width="{width}" height="320" direction="ltr">',
           f'<line x1="20" y1="{base}" x2="{width - 10}" y2="{base}" class="ind-floor"/>',
           f'<g id="{pfx}-push" class="h"><path d="M14,{base - 120} L{x0 - 14},{base - 120}" class="ind-arrow"/>'
           f'<path d="M{x0 - 30},{base - 134} L{x0 - 8},{base - 120} L{x0 - 30},{base - 106} z" class="ind-head"/></g>',
           f'<g id="{pfx}-x" class="h"><path d="M30,{base - 150} L{x0 - 30},{base - 90} M{x0 - 30},{base - 150} L30,{base - 90}" '
           f'class="ind-cross"/></g>']
    for i in range(1, n + 1):
        x = x0 + (i - 1) * GAP
        px, py = x + W, base                     # it falls to the right, around its bottom-right corner
        ang = th
        out.append(f'<g id="{pfx}-u-{i}"><rect x="{x}" y="{base - H}" width="{W}" height="{H}" rx="7" class="ind-d"/>'
                   f'<circle cx="{x + W / 2}" cy="{base - H * .72}" r="6" class="ind-pip"/>'
                   f'<circle cx="{x + W / 2}" cy="{base - H * .28}" r="6" class="ind-pip"/></g>')
        out.append(f'<g id="{pfx}-f-{i}" class="h" transform="rotate({ang:.2f} {px} {py})">'
                   f'<rect x="{x}" y="{base - H}" width="{W}" height="{H}" rx="7" class="ind-d fell"/>'
                   f'<circle cx="{x + W / 2}" cy="{base - H * .72}" r="6" class="ind-pip"/>'
                   f'<circle cx="{x + W / 2}" cy="{base - H * .28}" r="6" class="ind-pip"/></g>')
        out.append(f'<rect id="{pfx}-hi-{i}" x="{x - 14}" y="{base - H - 14}" width="{W + 28}" height="{H + 28}" rx="12" '
                   f'class="ind-hi h"/>')
        out.append(f'<text x="{x + W / 2}" y="{base + 46}" class="ind-lab">{_html.escape(labels[i - 1])}</text>')
    out.append("</svg>")
    return "".join(out)


def lines(pfx, rows, cls=""):
    """proof lines, top to bottom. rows: [(id, tag_html, tex)] — tag in Hebrew (right side), tex is the math (LTR).
    An empty tag gives a continuation line."""
    out = [f'<div class="ind-lines {cls}">']
    for id_, tag, tex in rows:
        t = f'<span class="ind-tag">{tag}</span>' if tag else '<span class="ind-tag"></span>'
        out.append(f'<div id="{pfx}-{id_}" class="ind-line h">{t}<span class="ind-m">${tex}$</span></div>')
    out.append("</div>")
    return "".join(out)


def shift(pfx, rows, lo, hi, cell=78):
    """rows of consecutive numbers on one number line lo..hi (each value in its own column), to show what leaves and
    what enters a sum when n grows. rows: [(rid, label_html, values)]. Ids: {pfx}-{rid} the row (hidden),
    {pfx}-{rid}-o<v> a red "leaves" mark on value v, {pfx}-{rid}-i<v> a green "enters" mark (both hidden)."""
    out = [f'<div class="ind-shift" id="{pfx}" style="--c:{cell}px">']
    for rid, label, values in rows:
        vals = set(values)
        out.append(f'<div class="ind-srow h" id="{pfx}-{rid}"><span class="ind-slab">{label}</span><span class="ind-scells">')
        for v in range(lo, hi + 1):
            if v in vals:
                out.append(f'<span class="ind-sc">{v}<i id="{pfx}-{rid}-o{v}" class="ind-mk out h"></i>'
                           f'<i id="{pfx}-{rid}-i{v}" class="ind-mk in h"></i></span>')
            else:
                out.append('<span class="ind-sc nil"></span>')
        out.append('</span></div>')
    out.append('</div>')
    return "".join(out)
