# -*- coding: utf-8 -*-
"""Relation widgets for the relations videos (R01..R07): a relation matrix, a digraph, equivalence classes (blocks of
chips) and a Hasse diagram. Plus a tiny brute-force toolkit (refl/sym/trans/anti, classes, partitions) that the
scripts use to assert every verdict they show.

SVG never contains TeX: labels are plain text. Every class is prefixed rl-. An element `a` appears in ids as key(a)
("-1" -> "m1"), so ids stay valid CSS selectors.

Ids (hidden at start unless noted):
  matrix(pfx, elems, on, extra):
     {pfx}-d-<a>-<b>  the dot of pair (a,b): VISIBLE for pairs in `on`, hidden for pairs in `extra` (shown later,
                      drawn in the "added" colour)
     {pfx}-h-<a>-<b>  a ring around cell (a,b)        {pfx}-x-<a>-<b>  a red dashed "missing" frame on cell (a,b)
     {pfx}-diag       a band over the diagonal         {pfx}-blk-<i>    a frame around block i (blocks=[[..],..],
                      elements of a block must be consecutive in elems)
  digraph(pfx, elems, on, extra, miss):
     {pfx}-e-<a>-<b>  arrow a->b (a loop when a == b): VISIBLE for `on`, hidden for `extra`
     {pfx}-eh-<a>-<b> the same arrow highlighted       {pfx}-m-<a>-<b>  a red dashed arrow for a pair in `miss`
     {pfx}-n-<a>      a ring around node a
  classes(pfx, blocks, names): {pfx}-b-<i> block i (a box of chips, with an optional name above it)
  hasse(pfx, levels, covers): {pfx}-n-<a> ring around node a, {pfx}-l-<a>-<b> a highlighted cover line (all hidden;
     the diagram itself is visible)
"""
import itertools
import math
import html as _html


def key(a):
    return str(a).replace("-", "m").replace(" ", "")


# ---------------------------------------------------------------- brute-force toolkit
def refl(R, A):
    return all((a, a) in R for a in A)


def sym(R):
    return all((b, a) in R for a, b in R)


def trans(R):
    return all((a, d) in R for a, b in R for c, d in R if b == c)


def anti(R):
    return all(a == b for a, b in R if (b, a) in R)


def equiv(R, A):
    return refl(R, A) and sym(R) and trans(R)


def broken_chains(R):
    """[(a,b,c)] with (a,b),(b,c) in R but (a,c) not in R"""
    return sorted({(a, b, d) for a, b in R for c, d in R if b == c and (a, d) not in R})


def klass(R, a, A):
    return frozenset(b for b in A if (a, b) in R)


def quotient(R, A):
    return {klass(R, a, A) for a in A}


def rel_of(blocks):
    return {(x, y) for b in blocks for x in b for y in b}


def closure(R, A):
    """the smallest equivalence relation on A that contains R"""
    S = set(R) | {(a, a) for a in A} | {(b, a) for a, b in R}
    while True:
        T = S | {(a, d) for a, b in S for c, d in S if b == c}
        if T == S:
            return S
        S = T


def partitions(s):
    s = list(s)
    if not s:
        yield []
        return
    first, rest = s[0], s[1:]
    for p in partitions(rest):
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]
        yield [[first]] + p


def is_partition(family, A):
    blocks = [set(b) for b in family]
    return (all(blocks) and all(not (x & y) for x, y in itertools.combinations(blocks, 2))
            and set().union(*blocks) == set(A))


def all_relations(A):
    pairs = [(a, b) for a in A for b in A]
    for bits in range(1 << len(pairs)):
        yield {p for i, p in enumerate(pairs) if bits >> i & 1}


# ---------------------------------------------------------------- matrix
def matrix(pfx, elems, on=(), extra=(), cell=68, blocks=None, row_name="x", col_name="y"):
    """a |A|x|A| grid: row a, column b holds a dot when (a,b) is in the relation"""
    on, extra = set(on), set(extra)
    n = len(elems)
    lab = 52
    W = lab + n * cell + 8
    H = lab + n * cell + 8
    o = [f'<svg class="rl-mat" id="{pfx}" viewBox="0 0 {W} {H}" width="{W}" height="{H}" direction="ltr">']
    o.append(f'<text x="{lab / 2 - 4}" y="{lab / 2 + 4}" class="rl-ax">{row_name}\\{col_name}</text>')
    for i, a in enumerate(elems):
        o.append(f'<text x="{lab + i * cell + cell / 2}" y="{lab - 14}" class="rl-hd">{_html.escape(str(a))}</text>')
        o.append(f'<text x="{lab / 2}" y="{lab + i * cell + cell / 2 + 11}" class="rl-hd">{_html.escape(str(a))}</text>')
    for i in range(n):
        for j in range(n):
            o.append(f'<rect x="{lab + j * cell}" y="{lab + i * cell}" width="{cell}" height="{cell}" class="rl-cell"/>')
    d = n * cell
    o.append(f'<path id="{pfx}-diag" class="rl-diag h" d="M{lab},{lab} L{lab + cell},{lab} L{lab + d},{lab + d - cell} '
             f'L{lab + d},{lab + d} L{lab + d - cell},{lab + d} L{lab},{lab + cell} z"/>')
    for bi, b in enumerate(blocks or []):
        i0 = elems.index(b[0])
        s = len(b)
        o.append(f'<rect id="{pfx}-blk-{bi}" x="{lab + i0 * cell + 3}" y="{lab + i0 * cell + 3}" width="{s * cell - 6}" '
                 f'height="{s * cell - 6}" rx="8" class="rl-blk h"/>')
    for i, a in enumerate(elems):
        for j, b in enumerate(elems):
            cx, cy = lab + j * cell + cell / 2, lab + i * cell + cell / 2
            ka, kb = key(a), key(b)
            if (a, b) in on or (a, b) in extra:
                cls = "rl-dot" + (" rl-add h" if (a, b) not in on else "")
                o.append(f'<circle id="{pfx}-d-{ka}-{kb}" cx="{cx}" cy="{cy}" r="{cell * .24:.1f}" class="{cls}"/>')
            o.append(f'<rect id="{pfx}-h-{ka}-{kb}" x="{cx - cell / 2 + 4}" y="{cy - cell / 2 + 4}" width="{cell - 8}" '
                     f'height="{cell - 8}" rx="9" class="rl-ring h"/>')
            o.append(f'<rect id="{pfx}-x-{ka}-{kb}" x="{cx - cell / 2 + 6}" y="{cy - cell / 2 + 6}" width="{cell - 12}" '
                     f'height="{cell - 12}" rx="8" class="rl-miss h"/>')
    o.append("</svg>")
    return "".join(o)


# ---------------------------------------------------------------- digraph
NR = 34


def _u(dx, dy):
    L = math.hypot(dx, dy) or 1.0
    return dx / L, dy / L


def _head(x, y, ux, uy, cls, size=20):
    bx, by = x - ux * size, y - uy * size
    px, py = -uy * size * .5, ux * size * .5
    return f'<path d="M{x:.1f},{y:.1f} L{bx + px:.1f},{by + py:.1f} L{bx - px:.1f},{by - py:.1f} z" class="{cls}"/>'


def _arrow(pa, pb, center, loop, bend, line_cls, head_cls):
    if loop:
        vx, vy = _u(pa[0] - center[0], pa[1] - center[1])
        if (vx, vy) == (0.0, 0.0):
            vx, vy = 0.0, -1.0
        rot = lambda deg, r: (pa[0] + r * (vx * math.cos(math.radians(deg)) - vy * math.sin(math.radians(deg))),
                              pa[1] + r * (vx * math.sin(math.radians(deg)) + vy * math.cos(math.radians(deg))))
        p0, p3 = rot(32, NR), rot(-32, NR)
        c1, c2 = rot(40, NR + 82), rot(-40, NR + 82)
        ux, uy = _u(p3[0] - c2[0], p3[1] - c2[1])
        return (f'<path d="M{p0[0]:.1f},{p0[1]:.1f} C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} '
                f'{p3[0] - ux * 14:.1f},{p3[1] - uy * 14:.1f}" class="{line_cls}"/>' + _head(p3[0], p3[1], ux, uy, head_cls))
    dx, dy = pb[0] - pa[0], pb[1] - pa[1]
    ux, uy = _u(dx, dy)
    mx, my = (pa[0] + pb[0]) / 2, (pa[1] + pb[1]) / 2
    c = (mx - uy * bend, my + ux * bend)
    s = (pa[0] + _u(c[0] - pa[0], c[1] - pa[1])[0] * NR, pa[1] + _u(c[0] - pa[0], c[1] - pa[1])[1] * NR)
    e = (pb[0] + _u(c[0] - pb[0], c[1] - pb[1])[0] * (NR + 3), pb[1] + _u(c[0] - pb[0], c[1] - pb[1])[1] * (NR + 3))
    hx, hy = _u(e[0] - c[0], e[1] - c[1])
    return (f'<path d="M{s[0]:.1f},{s[1]:.1f} Q{c[0]:.1f},{c[1]:.1f} {e[0] - hx * 14:.1f},{e[1] - hy * 14:.1f}" '
            f'class="{line_cls}"/>' + _head(e[0], e[1], hx, hy, head_cls))


def digraph(pfx, elems, on=(), extra=(), miss=(), pos=None, w=620, h=560, r=200):
    """nodes on a circle (or at pos={a: (x, y)}), an arrow for every pair. Two opposite pairs bend apart."""
    on, extra, miss = set(on), set(extra), set(miss)
    n = len(elems)
    cx, cy = w / 2, h / 2
    if pos is None:
        pos = {a: (cx + r * math.sin(math.radians(360 * i / n)), cy - r * math.cos(math.radians(360 * i / n)))
               for i, a in enumerate(elems)}
    allp = on | extra | miss
    o = [f'<svg class="rl-dg" id="{pfx}" viewBox="0 0 {w} {h}" width="{w}" height="{h}" direction="ltr">']
    layers = {"base": [], "hi": [], "miss": []}
    for (a, b) in sorted(allp, key=lambda p: (str(p[0]), str(p[1]))):
        loop = a == b
        bend = 34 if (b, a) in allp and not loop else 0
        ka, kb = key(a), key(b)
        if (a, b) in on or (a, b) in extra:
            hid = "" if (a, b) in on else " h"
            add = " rl-eadd" if (a, b) not in on else ""
            layers["base"].append(f'<g id="{pfx}-e-{ka}-{kb}" class="rl-e{add}{hid}">'
                                  + _arrow(pos[a], pos[b], (cx, cy), loop, bend, "rl-el", "rl-eh") + "</g>")
            layers["hi"].append(f'<g id="{pfx}-eh-{ka}-{kb}" class="rl-ehi h">'
                                + _arrow(pos[a], pos[b], (cx, cy), loop, bend, "rl-el", "rl-eh") + "</g>")
        if (a, b) in miss:
            layers["miss"].append(f'<g id="{pfx}-m-{ka}-{kb}" class="rl-emiss h">'
                                  + _arrow(pos[a], pos[b], (cx, cy), loop, bend, "rl-el", "rl-eh") + "</g>")
    o += layers["base"] + layers["miss"] + layers["hi"]
    for a in elems:
        x, y = pos[a]
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{NR}" class="rl-node"/>'
                 f'<text x="{x:.1f}" y="{y + 12:.1f}" class="rl-nl">{_html.escape(str(a))}</text>'
                 f'<circle id="{pfx}-n-{key(a)}" cx="{x:.1f}" cy="{y:.1f}" r="{NR + 9}" class="rl-nhi h"/>')
    o.append("</svg>")
    return "".join(o)


# ---------------------------------------------------------------- classes
def classes(pfx, blocks, names=None, hidden=True):
    """one box of chips per block, side by side (wrapping). names[i]: html above block i ($TeX$ allowed)"""
    names = names or [None] * len(blocks)
    o = [f'<div class="rl-classes" id="{pfx}">']
    for i, (b, nm) in enumerate(zip(blocks, names)):
        chips = "".join(f'<span class="rl-chip">{_html.escape(str(x))}</span>' for x in b)
        nm_html = f'<div class="rl-cname">{nm}</div>' if nm else ""
        o.append(f'<div id="{pfx}-b-{i}" class="rl-cls{" h" if hidden else ""}">{nm_html}'
                 f'<div class="rl-chips">{chips}</div></div>')
    o.append("</div>")
    return "".join(o)


# ---------------------------------------------------------------- Hasse diagram
def hasse(pfx, levels, covers, w=560, h=520):
    """levels: bottom-to-top lists of elements; covers: [(a,b)] a below b (a line from a up to b)"""
    pos = {}
    nl = len(levels)
    for li, lev in enumerate(levels):
        y = h - 60 - li * (h - 120) / max(1, nl - 1)
        for k, a in enumerate(lev):
            pos[a] = (w * (k + 1) / (len(lev) + 1), y)
    o = [f'<svg class="rl-hs" id="{pfx}" viewBox="0 0 {w} {h}" width="{w}" height="{h}" direction="ltr">']
    for a, b in covers:
        (x1, y1), (x2, y2) = pos[a], pos[b]
        o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" class="rl-hl"/>')
    for a, b in covers:
        (x1, y1), (x2, y2) = pos[a], pos[b]
        o.append(f'<line id="{pfx}-l-{key(a)}-{key(b)}" x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
                 f'class="rl-hlhi h"/>')
    for a, (x, y) in pos.items():
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{NR}" class="rl-node"/>'
                 f'<text x="{x:.1f}" y="{y + 12:.1f}" class="rl-nl">{_html.escape(str(a))}</text>'
                 f'<circle id="{pfx}-n-{key(a)}" cx="{x:.1f}" cy="{y:.1f}" r="{NR + 9}" class="rl-nhi h"/>')
    o.append("</svg>")
    return "".join(o)
