# -*- coding: utf-8 -*-
"""Set widgets for the sets videos (S01..S08). Every class is prefixed st-. SVG never contains TeX (plain labels);
HTML parts may hold $TeX$ (rendered by the engine). Everything shown is computed by the caller; this file only draws.

Ids (hidden at start unless noted; use show()/hide()):
  venn(pfx, names, shade, elems):  {pfx}-r-<sig> teal region, {pfx}-x-<sig> red region; sig = one 0/1 char per set
        ("10" = only the first set, "11" = both, "00" = outside both). `elems` {sig: [labels]} are VISIBLE dots/labels.
  bag(pfx, items, dups):           a set written out: {pfx}-i<k> top-level item k (visible), {pfx}-n<k> its count badge,
        {pfx}-x<k> a strike over a repeated item (k in dups)
  subsets(pfx, elems):             rows of all subsets by size: {pfx}-g<size> a whole row, {pfx}-s<mask> one chip
        (visible inside its row), {pfx}-h<mask> a ring on one chip
  choices(pfx, elems):             in/out table: {pfx}-r<mask> row (mask bit i = element i is in), {pfx}-c<i> header
  tiles(pfx, labels, kinds):       element tiles: {pfx}-k<i> colour layer (kind must/forb/free), {pfx}-b<i> caption
  pairs(pfx, rows, cols):          grid of ordered pairs: {pfx}-c<i>-<j> cell, {pfx}-hr<i> row band, {pfx}-hc<j> col band
  lattice(pfx, nx, ny):            dot grid of exponent pairs (visible): {pfx}-row<j> band, {pfx}-col<i> band,
        {pfx}-d<i>-<j> a gold ring on one dot
  lines(pfx, rows):                proof lines {pfx}-<i>: rows are (html, tag|None)
"""
import itertools
import math


# ---------------------------------------------------------------- brute-force helpers (used by the scripts' asserts)
def powerset(items):
    items = list(items)
    return [frozenset(c) for k in range(len(items) + 1) for c in itertools.combinations(items, k)]


def region_of(fn, n=2):
    """the signatures (0/1 strings) at which fn(in_flags) is true"""
    return sorted("".join("1" if f else "0" for f in fl) for fl in itertools.product([True, False], repeat=n) if fn(*fl))


# ---------------------------------------------------------------- Venn diagram
def _circle_path(cx, cy, r):
    return f"M{cx - r} {cy}a{r} {r} 0 1 0 {2 * r} 0a{r} {r} 0 1 0 {-2 * r} 0Z"


def venn(pfx, names=("A", "B"), elems=None, shade=(), bad=(), size=None):
    """names: 2 or 3 set names (plain text). shade/bad: signatures drawn at start (not hidden). elems: see header."""
    n = len(names)
    if n == 2:
        W, H, r = 560, 380, 125
        C = [(215, 195), (345, 195)]
        anch = {"10": (150, 195), "11": (280, 195), "01": (410, 195), "00": (70, 330)}
        lab = [(120, 62), (440, 62)]
    else:
        W, H, r = 560, 470, 112
        C = [(222, 178), (338, 178), (280, 280)]
        anch = {"100": (170, 140), "010": (390, 140), "001": (280, 335), "110": (280, 118), "101": (222, 245),
                "011": (338, 245), "111": (280, 200), "000": (60, 430)}
        lab = [(95, 60), (465, 60), (280, 462)]
    uni = (8, 8, W - 16, H - 16)
    defs = []
    for i, (cx, cy) in enumerate(C):
        defs.append(f'<clipPath id="{pfx}-in{i}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>')
        defs.append(f'<clipPath id="{pfx}-out{i}"><path clip-rule="evenodd" d="M0 0H{W}V{H}H0Z{_circle_path(cx, cy, r)}"/></clipPath>')
    sigs = ["".join(s) for s in itertools.product("10", repeat=n)]
    sigs = [s for s in sigs]

    def region(sig, kind, hidden):
        inner = f'<rect x="{uni[0]}" y="{uni[1]}" width="{uni[2]}" height="{uni[3]}" rx="18" class="st-reg {kind}"/>'
        for i, ch in enumerate(sig):
            inner = f'<g clip-path="url(#{pfx}-{"in" if ch == "1" else "out"}{i})">{inner}</g>'
        return f'<g id="{pfx}-{"r" if kind == "ok" else "x"}-{sig}" class="{"h" if hidden else ""}">{inner}</g>'

    body = [f'<defs>{"".join(defs)}</defs>',
            f'<rect x="{uni[0]}" y="{uni[1]}" width="{uni[2]}" height="{uni[3]}" rx="18" class="st-u"/>']
    for sig in sigs:
        body.append(region(sig, "ok", sig not in shade))
    for sig in sigs:
        body.append(region(sig, "bad", sig not in bad))
    for (cx, cy) in C:
        body.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" class="st-c"/>')
    for nm, (tx, ty) in zip(names, lab):
        body.append(f'<text x="{tx}" y="{ty}" class="st-nm">{nm}</text>')
    body.append(f'<text x="{W - 30}" y="{H - 22}" class="st-nm st-um">U</text>')
    for sig, items in (elems or {}).items():
        ax, ay = anch[sig]
        k = len(items)
        cols = 1 if k <= 2 else (2 if k <= 4 else 3)
        rows = math.ceil(k / cols)
        for j, t in enumerate(items):
            cx_ = ax + (j % cols - (cols - 1) / 2) * 44
            cy_ = ay + (j // cols - (rows - 1) / 2) * 38 + 10
            body.append(f'<text x="{cx_}" y="{cy_}" class="st-el">{t}</text>')
    w, h = size or (W, H)
    return f'<svg class="st-venn" id="{pfx}" width="{w}" height="{h}" viewBox="0 0 {W} {H}">{"".join(body)}</svg>'


# ---------------------------------------------------------------- a set written out (nested items)
def _item(x):
    if isinstance(x, (list, tuple)):
        return '<span class="st-in"><span class="st-br">{</span>' + "".join(f'<span class="st-ch">{_item(y)}</span>' for y in x) \
            + '<span class="st-br">}</span></span>' if x else '<span class="st-ch">$\\varnothing$</span>'
    return x


def bag(pfx, items, dups=(), cls=""):
    """items: str (TeX like "$1$") | list (a nested set of items). Top-level item k: {pfx}-i<k>; counted ones get a badge."""
    out = [f'<div class="st-bag {cls}" id="{pfx}"><span class="st-br big">{{</span>']
    cnt = 0
    for k, it in enumerate(items):
        if isinstance(it, (list, tuple)) and not it:
            inner = "$\\varnothing$"
        elif isinstance(it, (list, tuple)):
            inner = _item(it)
        else:
            inner = it
        if k in dups:
            badge = f'<i class="st-xx h" id="{pfx}-x{k}"></i>'
        else:
            cnt += 1
            badge = f'<b class="st-n h" id="{pfx}-n{k}">{cnt}</b>'
        out.append(f'<span class="st-slot"><span class="st-ch" id="{pfx}-i{k}">{inner}</span>{badge}</span>')
    out.append('<span class="st-br big">}</span></div>')
    return "".join(out)


# ---------------------------------------------------------------- power set
def _tex_set(elems, mask):
    xs = [e for i, e in enumerate(elems) if mask >> i & 1]
    return "$\\varnothing$" if not xs else "$\\{" + ",".join(xs) + "\\}$"


def subsets(pfx, elems, hide_rows=True):
    n = len(elems)
    rows = []
    for k in range(n + 1):
        masks = [m for m in range(2 ** n) if bin(m).count("1") == k]
        chips = "".join(f'<span class="st-sc" id="{pfx}-s{m}">{_tex_set(elems, m)}<i class="st-ring h" id="{pfx}-h{m}"></i></span>'
                        for m in masks)
        rows.append(f'<div class="st-sr{" h" if hide_rows else ""}" id="{pfx}-g{k}"><span class="st-sz">{k}</span>{chips}</div>')
    return f'<div class="st-subs" id="{pfx}">{"".join(rows)}</div>'


def choices(pfx, elems):
    n = len(elems)
    heads = "".join(f'<span class="st-th" id="{pfx}-c{i}">${e}$</span>' for i, e in enumerate(elems))
    rows = []
    for m in range(2 ** n):
        cells = "".join(f'<span class="st-td {"y" if m >> i & 1 else "n"}">{"✓" if m >> i & 1 else "✗"}</span>' for i in range(n))
        rows.append(f'<div class="st-tr h" id="{pfx}-r{m}">{cells}<span class="st-rs">{_tex_set(elems, m)}</span></div>')
    return f'<div class="st-ch2" id="{pfx}" style="--n:{n}"><div class="st-tr st-hd">{heads}<span class="st-rs"></span></div>{"".join(rows)}</div>'


def tiles(pfx, labels, kinds, caps=None):
    """labels: TeX/plain per tile; kinds: 'must' | 'forb' | 'free' per tile; caps: caption per tile (default by kind)"""
    default = {"must": "חובה", "forb": "אסור", "free": "×2"}
    out = []
    for i, (l, k) in enumerate(zip(labels, kinds)):
        c = (caps[i] if caps else None) or default[k]
        out.append(f'<div class="st-tw"><div class="st-tile">{l}<i class="st-k {k} h" id="{pfx}-k{i}"></i></div>'
                   f'<span class="st-cap {k} h" id="{pfx}-b{i}">{c}</span></div>')
    return f'<div class="st-tiles" id="{pfx}">{"".join(out)}</div>'


# ---------------------------------------------------------------- Cartesian product grid
def pairs(pfx, rows, cols, swap=False):
    """rows: TeX of the first coordinate (down the side), cols: second coordinate (across). Cell (i,j) = (rows[i], cols[j])"""
    nc = len(cols)
    out = [f'<div class="st-pg" id="{pfx}" style="--nc:{nc}">']
    out.append('<span class="st-ph"></span>' + "".join(f'<span class="st-ph">${c}$</span>' for c in cols))
    for i, r in enumerate(rows):
        out.append(f'<span class="st-ph">${r}$</span>')
        for j, c in enumerate(cols):
            a, b = (c, r) if swap else (r, c)
            out.append(f'<span class="st-pc h" id="{pfx}-c{i}-{j}">$({a},{b})$</span>')
    out.append("".join(f'<i class="st-band h" id="{pfx}-hr{i}" style="top:calc(var(--rh)*{i + 1} + 8px)"></i>' for i in range(len(rows))))
    out.append("".join(f'<i class="st-band v h" id="{pfx}-hc{j}" style="left:calc(var(--cw)*{j + 1} + 8px)"></i>' for j in range(nc)))
    out.append("</div>")
    return "".join(out)


def lattice(pfx, nx, ny, xl="n", yl="m", step=44):
    """dots (i,j), i < nx across, j < ny up. {pfx}-row<j> band, {pfx}-col<i> band, {pfx}-d<i>-<j> ring"""
    pad_l, pad_b, pad_t = 62, 56, 18
    W = pad_l + nx * step + 20
    H = pad_t + ny * step + pad_b
    X = lambda i: pad_l + i * step + step / 2
    Y = lambda j: pad_t + (ny - 1 - j) * step + step / 2
    s = [f'<svg class="st-lat" id="{pfx}" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
    for j in range(ny):
        s.append(f'<rect id="{pfx}-row{j}" class="st-lb h" x="{pad_l - 4}" y="{Y(j) - step / 2 + 3}" width="{nx * step + 8}" height="{step - 6}" rx="12"/>')
    for i in range(nx):
        s.append(f'<rect id="{pfx}-col{i}" class="st-lb h" x="{X(i) - step / 2 + 3}" y="{pad_t - 4}" width="{step - 6}" height="{ny * step + 8}" rx="12"/>')
    for i in range(nx):
        for j in range(ny):
            s.append(f'<circle class="st-dot" cx="{X(i)}" cy="{Y(j)}" r="8"/>')
            s.append(f'<circle id="{pfx}-d{i}-{j}" class="st-dr h" cx="{X(i)}" cy="{Y(j)}" r="15"/>')
    for i in range(nx):
        s.append(f'<text class="st-ax" x="{X(i)}" y="{pad_t + ny * step + 26}">{i}</text>')
    for j in range(ny):
        s.append(f'<text class="st-ax" x="{pad_l - 20}" y="{Y(j) + 8}">{j}</text>')
    s.append(f'<text class="st-ax st-al" x="{W - 8}" y="{pad_t + ny * step + 50}">{xl}</text>')
    s.append(f'<text class="st-ax st-al" x="{pad_l - 20}" y="{pad_t - 2}">{yl}</text>')
    s.append("</svg>")
    return "".join(s)


# ---------------------------------------------------------------- proof lines
def lines(pfx, rows, cls=""):
    out = [f'<div class="st-lines {cls}" id="{pfx}">']
    for i, (h, tag) in enumerate(rows):
        t = f'<span class="st-tag">{tag}</span>' if tag else ""
        out.append(f'<div class="st-ln h" id="{pfx}-{i}">{t}<span class="st-lt">{h}</span></div>')
    out.append("</div>")
    return "".join(out)


def verdict_row(id_, tex, ok, why=""):
    """one claim with its verdict chip (ids: {id_} the row)"""
    mark = "✓" if ok else "✗"
    return (f'<div id="{id_}" class="st-claim h"><span class="st-cm">{tex}</span>'
            f'<span class="st-vd {"ok" if ok else "bad"}">{mark}</span>{f"<span class=st-why>{why}</span>" if why else ""}</div>')
