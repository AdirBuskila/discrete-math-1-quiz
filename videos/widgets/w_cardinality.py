# -*- coding: utf-8 -*-
"""Cardinality widgets for the cardinality videos (C01..C06). Every class is prefixed cd-. SVG text is plain Unicode
(never TeX); HTML cells may carry $TeX$. All values are computed in the script that calls them, never typed here.

Ids (all hidden at start unless noted; show()/hide() them from a phrase):
  match(pfx, top, bottom, arrows):  {pfx}-a<k> arrow k (top i -> bottom j), {pfx}-nb<j> a red ring on bottom item j
                                    (no preimage); items are visible
  seq(pfx, items):                  {pfx}-c<i> cell i (index above, value inside), {pfx}-k<i> a ring on cell i
  grid(pfx, n):                     lattice N x N up to the diagonal m+n=n-1; {pfx}-d<s> diagonal band s,
                                    {pfx}-hp<m>-<k> a lit dot, {pfx}-w<s> the path of diagonal s and the step to s+1
  numline(pfx, lo, hi, rows):       {pfx}-<row id> one row of intervals (a row's intervals are drawn together)
  stretch(pfx, a, b, samples):      (0,1) above, (a,b) below; {pfx}-s<k> the connector of sample k
  nest(pfx, levels):                nested boxes, outer first; {pfx}-r<k> the frame of level k, {pfx}-l<k> its label
  diag(pfx, rows, diag, newrow):    a table whose diagonal cells get a ring {pfx}-g<i}; {pfx}-c<i>-<j> cells,
                                    {pfx}-y<j> the cells of the new row (built from the flipped diagonal), {pfx}-yl its label
"""
import html as _html
from fractions import Fraction

esc = lambda s: _html.escape(str(s), quote=True)


# ------------------------------------------------------------------------------------------------ pairing of two rows
def match(pfx, top, bottom, arrows, top_name="", bottom_name="", w=1000, h=330):
    """top, bottom: item labels (plain text, '⋯' allowed as a last item). arrows: [(i, j)] top item i -> bottom item j"""
    def xs(n):
        return [70 + k * (w - 160) / max(1, n - 1) for k in range(n)]
    xt, xb = xs(len(top)), xs(len(bottom))
    yt, yb, bw, bh = 74, 262, 74, 56
    o = [f'<svg class="cd-svg" id="{pfx}" viewBox="0 0 {w} {h}" width="{w}" height="{h}" direction="ltr">',
         '<defs>', f'<marker id="{pfx}-ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" '
                   f'orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#2dd4bf"/></marker></defs>']
    for k, (i, j) in enumerate(arrows):
        o.append(f'<line id="{pfx}-a{k}" class="cd-arrow h" x1="{xt[i]:.1f}" y1="{yt + bh / 2 + 4}" x2="{xb[j]:.1f}" '
                 f'y2="{yb - bh / 2 - 8}" marker-end="url(#{pfx}-ah)"/>')
    for row, ys, nm in ((top, yt, top_name), (bottom, yb, bottom_name)):
        xx = xt if row is top else xb
        for k, t in enumerate(row):
            if t == "⋯":
                o.append(f'<text x="{xx[k]:.1f}" y="{ys + 12}" class="cd-dots">⋯</text>')
            else:
                o.append(f'<rect x="{xx[k] - bw / 2:.1f}" y="{ys - bh / 2}" width="{bw}" height="{bh}" rx="12" class="cd-box"/>'
                         f'<text x="{xx[k]:.1f}" y="{ys + 11}" class="cd-it">{esc(t)}</text>')
        if nm:
            o.append(f'<text x="2" y="{ys - 44 if row is top else ys + 62}" class="cd-nm">{esc(nm)}</text>')
    for j, t in enumerate(bottom):
        o.append(f'<rect id="{pfx}-nb{j}" x="{xb[j] - bw / 2 - 6:.1f}" y="{yb - bh / 2 - 6}" width="{bw + 12}" height="{bh + 12}" '
                 f'rx="16" class="cd-badring h"/>')
    o.append("</svg>")
    return "".join(o)


# ------------------------------------------------------------------------------------------------ a list with positions
def seq(pfx, items, first=0, visible=False, maxw=1040):
    """items: HTML/TeX strings. Cell i has the position label first+i above it."""
    cells = "".join(
        f'<div class="cd-cell{"" if visible else " h"}" id="{pfx}-c{i}"><span class="cd-ix">{first + i}</span>'
        f'<span class="cd-v">{t}</span><i class="cd-ringc h" id="{pfx}-k{i}"></i></div>' for i, t in enumerate(items))
    return f'<div class="cd-seq" id="{pfx}" style="max-width:{maxw}px">{cells}</div>'


# ------------------------------------------------------------------------------------------------ N x N, by diagonals
def grid(pfx, n=5, step=104, show_points=True):
    """pairs (m, k) with m + k <= n-1; m to the right, k up. Diagonal s = the pairs with m + k = s, walked m = 0..s
    (down and to the right); the path goes on from the end of diagonal s to the start of diagonal s+1."""
    pad, lab = 70, 40
    W = pad + (n - 1) * step + 60
    H = pad + (n - 1) * step + 60
    X = lambda m: pad + m * step
    Y = lambda k: H - pad - k * step
    o = [f'<svg class="cd-svg" id="{pfx}" viewBox="0 0 {W} {H}" width="{W}" height="{H}" direction="ltr">',
         '<defs>', f'<marker id="{pfx}-ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" '
                   f'orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#fbbf24"/></marker></defs>',
         f'<text x="{W - 34}" y="{Y(0) + 46}" class="cd-nm">m</text>', f'<text x="14" y="{lab}" class="cd-nm">k</text>']
    for s in range(n):
        o.append(f'<line id="{pfx}-d{s}" class="cd-band h" x1="{X(0) - 16}" y1="{Y(s) - 16}" x2="{X(s) + 16}" y2="{Y(0) + 16}"/>')
    pts = [[(m, s - m) for m in range(s + 1)] for s in range(n)]
    for s in range(n):
        for (m, k) in pts[s]:
            o.append(f'<circle cx="{X(m)}" cy="{Y(k)}" r="9" class="cd-dot"/>')
            o.append(f'<circle id="{pfx}-hp{m}-{k}" cx="{X(m)}" cy="{Y(k)}" r="15" class="cd-hot h"/>')
    for s in range(n):
        seg = list(pts[s]) + ([pts[s + 1][0]] if s + 1 < n else [])
        d = " ".join(f'{"M" if i == 0 else "L"}{X(m)},{Y(k)}' for i, (m, k) in enumerate(seg))
        if len(seg) > 1:
            o.append(f'<path id="{pfx}-w{s}" d="{d}" class="cd-path h" marker-end="url(#{pfx}-ah)"/>')
        else:
            o.append(f'<path id="{pfx}-w{s}" d="M0,0" class="cd-path h"/>')
    for m in range(n):
        o.append(f'<text x="{X(m)}" y="{Y(0) + 46}" class="cd-tk">{m}</text>')
    for k in range(n):
        o.append(f'<text x="{X(0) - 36}" y="{Y(k) + 9}" class="cd-tk">{k}</text>')
    o.append("</svg>")
    return "".join(o), pts


# ------------------------------------------------------------------------------------------------ number lines
def _fmt(v):
    v = Fraction(v)
    return str(v.numerator) if v.denominator == 1 else f"{float(v):g}"


def numline(pfx, lo, hi, rows, ticks=None, w=1000, rowh=96):
    """rows: [dict(id, name, items=[(a, b, lc, rc)], cls)], a/b None = unbounded to that side; lc/rc: closed end?
    cls: '' | 'ok' | 'bad' | 'key' (colour). A row may also carry dots=[(v, label)] (isolated points)."""
    pad = 60
    lo, hi = Fraction(lo), Fraction(hi)
    X = lambda v: pad + float(Fraction(v) - lo) / float(hi - lo) * (w - 2 * pad)
    h = rowh * len(rows) + 70
    axis_y = rowh * len(rows) + 18
    o = [f'<svg class="cd-svg" id="{pfx}" viewBox="0 0 {w} {h}" width="{w}" height="{h}" direction="ltr">']
    ticks = list(range(int(lo), int(hi) + 1)) if ticks is None else ticks
    for t in ticks:
        o.append(f'<line x1="{X(t):.1f}" y1="{axis_y - 8}" x2="{X(t):.1f}" y2="{axis_y + 8}" class="cd-axis"/>'
                 f'<text x="{X(t):.1f}" y="{axis_y + 36}" class="cd-tk">{_fmt(t)}</text>')
    o.append(f'<line x1="{pad - 30}" y1="{axis_y}" x2="{w - pad + 30}" y2="{axis_y}" class="cd-axis"/>')
    for r_i, r in enumerate(rows):
        y = rowh * r_i + rowh / 2 + 6
        cls = r.get("cls", "")
        g = [f'<g id="{pfx}-{r["id"]}" class="{"h" if r.get("hide", True) else ""}">']
        if r.get("name"):
            g.append(f'<text x="{w - 6}" y="{y - 34}" class="cd-rn {cls}" text-anchor="end">{esc(r["name"])}</text>')
        for (a, b, lc, rc) in r.get("items", []):
            xa = X(a) if a is not None else pad - 40
            xb = X(b) if b is not None else w - pad + 40
            g.append(f'<line x1="{xa:.1f}" y1="{y}" x2="{xb:.1f}" y2="{y}" class="cd-seg {cls}"/>')
            if a is None:
                g.append(f'<path d="M{xa + 4:.1f},{y} l18,-14 l0,28 z" class="cd-tip {cls}"/>')
            else:
                g.append(f'<circle cx="{xa:.1f}" cy="{y}" r="11" class="cd-end {cls}{" cl" if lc else ""}"/>')
                g.append(f'<text x="{xa:.1f}" y="{y + 40}" class="cd-ev">{_fmt(a)}</text>')
            if b is None:
                g.append(f'<path d="M{xb - 4:.1f},{y} l-18,-14 l0,28 z" class="cd-tip {cls}"/>')
            else:
                g.append(f'<circle cx="{xb:.1f}" cy="{y}" r="11" class="cd-end {cls}{" cl" if rc else ""}"/>')
                g.append(f'<text x="{xb:.1f}" y="{y + 40}" class="cd-ev">{_fmt(b)}</text>')
        for (v, lab) in r.get("dots", []):
            g.append(f'<circle cx="{X(v):.1f}" cy="{y}" r="11" class="cd-end {cls} cl"/>'
                     f'<text x="{X(v):.1f}" y="{y + 40}" class="cd-ev">{esc(lab)}</text>')
        g.append("</g>")
        o.append("".join(g))
    o.append("</svg>")
    return "".join(o)


def stretch(pfx, a, b, samples, w=1000, h=330):
    """the segment (0,1) above the segment (a,b); the map f(x) = a + (b-a)x sends every sample x to a point below.
    Fractions are exact; ends are open circles."""
    a, b = Fraction(a), Fraction(b)
    f = lambda x: a + (b - a) * Fraction(x)
    x0, x1, yt, yb = 150, 450, 70, 260
    X1 = lambda x: x0 + float(Fraction(x)) * (x1 - x0)
    X2 = lambda y: 110 + float((Fraction(y) - a) / (b - a)) * 780
    o = [f'<svg class="cd-svg" id="{pfx}" viewBox="0 0 {w} {h}" width="{w}" height="{h}" direction="ltr">',
         f'<line x1="{x0}" y1="{yt}" x2="{x1}" y2="{yt}" class="cd-seg"/>',
         f'<line x1="110" y1="{yb}" x2="890" y2="{yb}" class="cd-seg ok"/>']
    for x, yy, cls in ((0, yt, ""), (1, yt, "")):
        o.append(f'<circle cx="{X1(x):.1f}" cy="{yy}" r="11" class="cd-end"/><text x="{X1(x):.1f}" y="{yy - 22}" class="cd-ev">{x}</text>')
    for v, tx in ((a, 110), (b, 890)):
        o.append(f'<circle cx="{tx}" cy="{yb}" r="11" class="cd-end ok"/><text x="{tx}" y="{yb + 44}" class="cd-ev">{_fmt(v)}</text>')
    o.append(f'<text x="{x1 + 50}" y="{yt + 9}" class="cd-nm">(0,1)</text>')
    o.append(f'<text x="{w - 6}" y="{yb - 28}" class="cd-nm" text-anchor="end">({_fmt(a)},{_fmt(b)})</text>')
    for k, x in enumerate(samples):
        y = f(x)
        o.append(f'<line id="{pfx}-s{k}" x1="{X1(x):.1f}" y1="{yt + 12}" x2="{X2(y):.1f}" y2="{yb - 12}" class="cd-link h"/>'
                 f'<circle cx="{X1(x):.1f}" cy="{yt}" r="7" class="cd-pt h" id="{pfx}-s{k}a"/>'
                 f'<circle cx="{X2(y):.1f}" cy="{yb}" r="7" class="cd-pt h" id="{pfx}-s{k}b"/>')
    o.append("</svg>")
    return "".join(o)


# ------------------------------------------------------------------------------------------------ nested sets
def nest(pfx, levels, w=900, h=470, inset=(40, 78)):
    """levels: [label_html or (label_html, inner_html)], outer first. Each box is inset from its parent by `inset`
    (x, y) px. Ids {pfx}-r<k> (frame), {pfx}-l<k> (label), {pfx}-t<k> (the inner text of level k, if any)."""
    ix, iy = inset
    k_last = len(levels) - 1

    def build(k, wk, hk):
        lab, inner = levels[k] if isinstance(levels[k], tuple) else (levels[k], "")
        child = build(k + 1, wk - 2 * ix, hk - iy - ix) if k < k_last else ""
        content = f'<div class="cd-nc h" id="{pfx}-t{k}">{inner}</div>' if inner else ""
        return (f'<div class="cd-nest" style="width:{wk}px;height:{hk}px;{"margin-top:%dpx;" % iy if k else ""}">'
                f'<i class="cd-nr h" id="{pfx}-r{k}"></i><span class="cd-nl h" id="{pfx}-l{k}">{lab}</span>{child}{content}</div>')
    return f'<div class="cd-nestw" id="{pfx}">{build(0, w, h)}</div>'


# ------------------------------------------------------------------------------------------------ the diagonal table
def diag(pfx, rows, diagonal, newrow, head=None, label_w=250, cell=74):
    """rows: [(label_html, [cell_html, ...])]; diagonal: the column of the ringed cell of each row (None = no ring);
    newrow: (label_html, [cell_html, ...]) under a rule, revealed cell by cell {pfx}-y<j>, label {pfx}-yl.
    head: optional [html] column headers. A last column of dots shows that the table goes on."""
    ncol = len(rows[0][1])
    tmpl = f"{label_w}px " + " ".join([f"{cell}px"] * ncol) + f" {cell}px"
    o = [f'<div class="cd-dg" id="{pfx}" style="grid-template-columns:{tmpl}">']
    if head:
        o.append('<span class="cd-dh"></span>' + "".join(f'<span class="cd-dh">{x}</span>' for x in head) + '<span class="cd-dh"></span>')
    for i, (lab, cells) in enumerate(rows):
        o.append(f'<span class="cd-dl">{lab}</span>')
        for j, c in enumerate(cells):
            ring = f'<i class="cd-ringc h" id="{pfx}-g{i}"></i>' if diagonal[i] == j else ""
            o.append(f'<span class="cd-dc" id="{pfx}-c{i}-{j}">{c}{ring}</span>')
        o.append('<span class="cd-dc dim">⋯</span>')
    lab, cells = newrow
    o.append('<span class="cd-rule"></span>')
    o.append(f'<span class="cd-dl h key" id="{pfx}-yl">{lab}</span>')
    for j, c in enumerate(cells):
        o.append(f'<span class="cd-dc new h" id="{pfx}-y{j}">{c}</span>')
    o.append('<span class="cd-dc dim">⋯</span>')
    o.append("</div>")
    return "".join(o)


def stack(*items, gap=22):
    return f'<div class="cd-stack" style="gap:{gap}px">{"".join(items)}</div>'


def chip(id_, html, cls="", size=None, hidden=True):
    st = f' style="font-size:{size}px"' if size else ""
    return f'<div id="{id_}" class="cd-chip {cls}{" h" if hidden else ""}"{st}>{html}</div>'


def big(id_, html, hidden=True, size=None):
    st = f' style="font-size:{size}px"' if size else ""
    return f'<div id="{id_}" class="cd-big{" h" if hidden else ""}"{st}>{html}</div>'
