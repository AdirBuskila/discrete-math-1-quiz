# -*- coding: utf-8 -*-
"""Function widgets for the functions videos (F01..F08). Every CSS class is prefixed fn- (w_functions.css). SVG never
contains TeX (plain labels); HTML parts may hold $TeX$ (rendered by the engine). Everything shown is computed by the
caller (or asserted through the toolkit below); this file only draws.

Toolkit (functions are dicts {x: f(x)}): functions(A,B), is_function(R,A,B), image(f,X), injective(f),
surjective(f,B), bijective(f,B), inverse(f), compose(g,f), onto_count(n,m), inj_count(k,n).

Widgets, ids hidden at start unless noted:
  mapping(pfx, A, B, pairs, hidden=(), w=560, step=72, names=("A","B")):  two columns (A left, B right) and an arrow for every pair.
      {pfx}-e-<i>-<j>   arrow from A[i] to B[j]: visible, except the pairs in `hidden` (shown later)
      {pfx}-eh-<i>-<j>  the same arrow in teal           {pfx}-ex-<i>-<j>  the same arrow in red (dashed)
      {pfx}-n{a|b}-<i>  gold ring on a node (a = domain, b = codomain)
      {pfx}-g{a|b}-<i>  teal filled ring                 {pfx}-r{a|b}-<i>  red ring (a node with a problem)
      {pfx}-im          a teal frame around the codomain column (the image is shown by g-rings on the nodes)
  vtable(pfx, head, rows):  a table of values; row i is {pfx}-r<i> (hidden), a gold bar {pfx}-h<i> inside it (hidden)
  flow(pfx, items):  x -> [f] -> u -> [g] -> v. items: [(kind, html)] kind 'v' (value) or 'f' (a function box);
      {pfx}-i<k> the item, {pfx}-a<k> the arrow before item k (k >= 1)
  curves(pfx, series, lo, hi, ymax, cross=None): growth curves. series: [(name, fn, colour_index 0..3)];
      {pfx}-c-<name> the curve, {pfx}-x the vertical line at n = cross, {pfx}-l-<name> a legend chip is made by the caller
  steps(pfx, rows): numbered text rows (html), ids {pfx}-<i>
"""
import itertools
import math
import html as _html


def esc(s):
    return _html.escape(str(s), quote=True)


# ---------------------------------------------------------------- brute-force toolkit
def functions(A, B):
    A, B = list(A), list(B)
    for vals in itertools.product(B, repeat=len(A)):
        yield dict(zip(A, vals))


def is_function(R, A, B):
    R = set(R)
    return (all(a in A and b in B for a, b in R)
            and all(sum(1 for (a, _) in R if a == x) == 1 for x in A))


def image(f, X=None):
    X = list(f) if X is None else X
    return {f[x] for x in X}


def injective(f):
    return len(set(f.values())) == len(f)


def surjective(f, B):
    return set(f.values()) == set(B)


def bijective(f, B):
    return injective(f) and surjective(f, B)


def inverse(f):
    assert injective(f)
    return {v: k for k, v in f.items()}


def compose(g, f):
    return {x: g[f[x]] for x in f}


def onto_count(n, m):
    """number of onto functions from an n-set to an m-set, by inclusion-exclusion (the scripts compare it to brute force)"""
    return sum((-1) ** i * math.comb(m, i) * (m - i) ** n for i in range(m + 1))


def inj_count(k, n):
    return math.perm(n, k) if k <= n else 0


# ---------------------------------------------------------------- arrow diagram
def _lbl(x):
    return esc(x)


def mapping(pfx, A, B, pairs, hidden=(), w=560, step=72, names=("A", "B")):
    A, B = list(A), list(B)
    n = max(len(A), len(B))
    top = 74
    H = top + n * step + 6
    xa, xb, r = 112, w - 112, 27

    def ya(i, m):
        off = (n - m) * step / 2
        return top + off + i * step + step / 2

    o = [f'<svg class="fn-map" id="{pfx}" viewBox="0 0 {w} {H}" width="{w}" height="{H}" direction="ltr">',
         '<defs>'
         f'<marker id="{pfx}-ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#c9cdf0"/></marker>'
         f'<marker id="{pfx}-ahh" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#2dd4bf"/></marker>'
         f'<marker id="{pfx}-ahx" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#fb7185"/></marker>'
         '</defs>']
    for x, name, m in ((xa, names[0], len(A)), (xb, names[1], len(B))):
        y0 = ya(0, m) - step / 2 + 6
        y1 = ya(m - 1, m) + step / 2 - 6
        o.append(f'<rect x="{x - 56}" y="{y0}" width="112" height="{y1 - y0}" rx="40" class="fn-set"/>')
        o.append(f'<text x="{x}" y="42" class="fn-cap">{name}</text>')
    o.append(f'<rect id="{pfx}-im" x="{xb - 60}" y="{ya(0, len(B)) - step / 2 + 2}" width="120" height="{(len(B)) * step - 4}" rx="42" class="fn-imf h"/>')
    ia = {a: i for i, a in enumerate(A)}
    ib = {b: j for j, b in enumerate(B)}
    seen = set()
    for a, b in pairs:
        assert a in ia and b in ib, (a, b)
        i, j = ia[a], ib[b]
        x1, y1 = xa + r + 3, ya(i, len(A))
        x2, y2 = xb - r - 5, ya(j, len(B))
        d = f'M{x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f}'
        cls = "fn-e h" if (a, b) in set(hidden) else "fn-e"
        o.append(f'<path id="{pfx}-e-{i}-{j}" d="{d}" class="{cls}" marker-end="url(#{pfx}-ah)"/>')
        o.append(f'<path id="{pfx}-eh-{i}-{j}" d="{d}" class="fn-eh h" marker-end="url(#{pfx}-ahh)"/>')
        o.append(f'<path id="{pfx}-ex-{i}-{j}" d="{d}" class="fn-ex h" marker-end="url(#{pfx}-ahx)"/>')
        seen.add((i, j))
    for side, X, x, xs in (("a", A, xa, len(A)), ("b", B, xb, len(B))):
        for i, v in enumerate(X):
            y = ya(i, xs)
            o.append(f'<circle id="{pfx}-g{side}-{i}" cx="{x}" cy="{y}" r="{r + 7}" class="fn-g h"/>')
            o.append(f'<circle id="{pfx}-r{side}-{i}" cx="{x}" cy="{y}" r="{r + 7}" class="fn-rr h"/>')
            o.append(f'<circle id="{pfx}-n{side}-{i}" cx="{x}" cy="{y}" r="{r + 7}" class="fn-ring h"/>')
            o.append(f'<circle cx="{x}" cy="{y}" r="{r}" class="fn-node"/>'
                     f'<text x="{x}" y="{y + 11}" class="fn-nl">{_lbl(v)}</text>')
    o.append("</svg>")
    return "".join(o)


# ---------------------------------------------------------------- value table
def vtable(pfx, head, rows, widths=None):
    th = "".join(f"<th>{h}</th>" for h in head)
    tr = []
    for i, r in enumerate(rows):
        tds = "".join(f"<td>{c}</td>" for c in r)
        tr.append(f'<tr id="{pfx}-r{i}" class="h">{tds}</tr>')
    return (f'<table class="fn-tab" id="{pfx}" dir="ltr"><thead><tr>{th}</tr></thead><tbody>{"".join(tr)}</tbody></table>')


def vtable_h(pfx, head, rows, hi=()):
    """like vtable, plus a gold bar over the rows in `hi`: {pfx}-h<i> (rows are 58px, the header 60px: see the css)"""
    th = "".join(f"<th>{h}</th>" for h in head)
    tr = []
    for i, r in enumerate(rows):
        tds = "".join(f"<td>{c}</td>" for c in r)
        tr.append(f'<tr id="{pfx}-r{i}" class="h">{tds}</tr>')
    bars = "".join(f'<i id="{pfx}-h{i}" class="fn-bar h" style="top:{60 + i * 58 + 2}px;height:54px"></i>' for i in hi)
    return (f'<div class="fn-tw"><table class="fn-tab" id="{pfx}" dir="ltr"><thead><tr>{th}</tr></thead>'
            f'<tbody>{"".join(tr)}</tbody></table>{bars}</div>')


# ---------------------------------------------------------------- flow x -> f -> u -> g -> v
def flow(pfx, items):
    o = [f'<div class="fn-flow" id="{pfx}" dir="ltr">']
    for k, (kind, h) in enumerate(items):
        if k:
            o.append(f'<span id="{pfx}-a{k}" class="fn-arr h">&#8594;</span>')
        o.append(f'<span id="{pfx}-i{k}" class="fn-box {kind} h">{h}</span>')
    o.append("</div>")
    return "".join(o)


def steps(pfx, rows):
    o = [f'<div class="fn-steps" id="{pfx}">']
    for i, h in enumerate(rows):
        o.append(f'<div id="{pfx}-{i}" class="fn-step h"><span class="fn-sn">{i + 1}</span><span class="fn-st">{h}</span></div>')
    o.append("</div>")
    return "".join(o)


# ---------------------------------------------------------------- growth curves
def curves(pfx, series, lo, hi, ymax, cross=None, W=760, H=470):
    L, Rr, T, Bm = 70, 20, 20, 52
    pw, ph = W - L - Rr, H - T - Bm
    sx = lambda n: L + (n - lo) / (hi - lo) * pw
    sy = lambda v: T + ph - min(v, ymax) / ymax * ph
    o = [f'<svg class="fn-cur" id="{pfx}" viewBox="0 0 {W} {H}" width="{W}" height="{H}" direction="ltr">',
         f'<rect x="{L}" y="{T}" width="{pw}" height="{ph}" class="fn-plot"/>']
    for n in range(lo, hi + 1, 2 if hi - lo > 8 else 1):
        o.append(f'<text x="{sx(n):.1f}" y="{H - 16}" class="fn-tk">{n}</text>')
    for v in range(0, ymax + 1, max(1, ymax // 4)):
        o.append(f'<text x="{L - 10}" y="{sy(v) + 8:.1f}" class="fn-tk r">{v}</text>'
                 f'<path d="M{L},{sy(v):.1f} L{L + pw},{sy(v):.1f}" class="fn-grid"/>')
    for name, fn, ci in series:
        pts = []
        for n in range(lo, hi + 1):
            v = fn(n)
            pts.append(f"{sx(n):.1f},{sy(v):.1f}")
            if v >= ymax:
                break
        o.append(f'<polyline id="{pfx}-c-{name}" points="{" ".join(pts)}" class="fn-cv c{ci} h"/>')
    if cross is not None:
        o.append(f'<path id="{pfx}-x" d="M{sx(cross):.1f},{T} L{sx(cross):.1f},{T + ph}" class="fn-cross h"/>')
    o.append("</svg>")
    return "".join(o)
