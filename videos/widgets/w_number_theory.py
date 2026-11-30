# -*- coding: utf-8 -*-
"""Number-theory widgets for the number_theory videos (N01..N08). Every value drawn here is computed in Python
(pow, gcd, modular inverses), never typed by hand. SVG never contains TeX. Every class is prefixed nt-.

Ids (all hidden at start unless noted):
  lines(pfx, rows):       {pfx}-<id> one step line per row (Hebrew tag on the right + math, LTR)
  powers(pfx, a, n, K):   a table k = 1..K / a^k mod n: {pfx}-v-<k> the value in column k, {pfx}-hi-<k> a ring on
                          column k, {pfx}-one-<k> the value 1 marked (only where a^k mod n == 1)
  clock(pfx, n):          the residues 0..n-1 on a circle (VISIBLE): {pfx}-hi-<r> a ring on residue r,
                          {pfx}-arc-<r> an arc from 0 going backwards (counter-clockwise) to r, for negatives
  pairs(pfx, p):          1..p-1 in a row (VISIBLE): {pfx}-arc-<a> the arc joining a with its inverse b (a < b),
                          {pfx}-self-<a> a ring on a self-inverse number (1 and p-1)
  grid(pfx, n, cols):     1..n in a grid (VISIBLE): {pfx}-ok-<m> m coprime to n marked, {pfx}-no-<m> m dimmed
"""
import math
from math import gcd


def lines(pfx, rows, cls=""):
    """step lines, top to bottom. rows: [(id, tag_html, tex)]; an empty tag gives a continuation line.
    A tex that already contains $…$ is taken as Hebrew HTML with inline math (written right to left)."""
    out = [f'<div class="nt-lines {cls}">']
    for id_, tag, tex in rows:
        body = (f'<span class="nt-h">{tex}</span>' if "$" in tex else f'<span class="nt-m">${tex}$</span>')
        out.append(f'<div id="{pfx}-{id_}" class="nt-line h"><span class="nt-tag">{tag}</span>{body}</div>')
    out.append("</div>")
    return "".join(out)


def powers(pfx, a, n, K, label=None):
    """a^k mod n for k = 1..K, as a two-row table (LTR). Values revealed one by one."""
    vals = [pow(a, k, n) for k in range(1, K + 1)]
    label = label or f"{a}^k \\bmod {n}"
    head = "".join(f'<td><i id="{pfx}-hi-{k}" class="nt-ring h"></i>${k}$</td>' for k in range(1, K + 1))
    body = "".join(f'<td><i id="{pfx}-one-{k}" class="nt-one h"></i><span id="{pfx}-v-{k}" class="h">${v}$</span></td>'
                   if v == 1 else
                   f'<td><span id="{pfx}-v-{k}" class="h">${v}$</span></td>'
                   for k, v in zip(range(1, K + 1), vals))
    return (f'<table class="nt-pow" id="{pfx}" dir="ltr"><tr><th>$k$</th>{head}</tr>'
            f'<tr><th>${label}$</th>{body}</tr></table>')


def clock(pfx, n, R=210, size=560):
    """residues mod n on a circle, 0 at the top, increasing clockwise"""
    c = size / 2
    pos = {}
    for r in range(n):
        ang = -math.pi / 2 + 2 * math.pi * r / n
        pos[r] = (c + R * math.cos(ang), c + R * math.sin(ang))
    out = [f'<svg class="nt-clock" id="{pfx}" viewBox="0 0 {size} {size}" width="{size}" height="{size}" direction="ltr">',
           f'<circle cx="{c}" cy="{c}" r="{R}" class="nt-rim"/>']
    for r in range(1, n):                     # arcs 0 -> r going backwards (the way a negative number walks)
        steps = n - r
        a0 = -math.pi / 2
        a1 = a0 - 2 * math.pi * steps / n
        Rr = R - 58
        x0, y0 = c + Rr * math.cos(a0), c + Rr * math.sin(a0)
        x1, y1 = c + Rr * math.cos(a1), c + Rr * math.sin(a1)
        large = 1 if steps / n > 0.5 else 0
        out.append(f'<path id="{pfx}-arc-{r}" d="M{x0:.1f},{y0:.1f} A{Rr},{Rr} 0 {large} 0 {x1:.1f},{y1:.1f}" '
                   f'class="nt-arc h"/>')
    for r, (x, y) in pos.items():
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="34" class="nt-dot"/>'
                   f'<circle id="{pfx}-hi-{r}" cx="{x:.1f}" cy="{y:.1f}" r="42" class="nt-dhi h"/>'
                   f'<text x="{x:.1f}" y="{y + 12:.1f}" class="nt-num">{r}</text>')
    out.append("</svg>")
    return "".join(out)


def inverse_pairs(p):
    """{a: b} with a*b = 1 mod p and a < b; the self-inverse numbers are 1 and p-1 (p prime)"""
    pr, selfs = {}, []
    for a in range(1, p):
        b = pow(a, -1, p)
        if a == b:
            selfs.append(a)
        elif a < b:
            pr[a] = b
    return pr, selfs


def pairs(pfx, p, step=104):
    """1..p-1 in a row; an arc joins every a with its inverse mod p"""
    pr, selfs = inverse_pairs(p)
    x0, base = 60, 300
    width = x0 * 2 + step * (p - 2)
    out = [f'<svg class="nt-pairs" id="{pfx}" viewBox="0 0 {width} 380" width="{width}" height="380" direction="ltr">']
    for a, b in pr.items():
        xa, xb = x0 + step * (a - 1), x0 + step * (b - 1)
        h = 40 + 34 * (b - a)
        out.append(f'<path id="{pfx}-arc-{a}" d="M{xa},{base - 44} C{xa},{base - 44 - h} {xb},{base - 44 - h} {xb},{base - 44}" '
                   f'class="nt-parc h"/>')
    for a in range(1, p):
        x = x0 + step * (a - 1)
        out.append(f'<rect x="{x - 38}" y="{base - 38}" width="76" height="76" rx="14" class="nt-tile"/>'
                   f'<text x="{x}" y="{base + 13}" class="nt-num">{a}</text>')
        if a in selfs:
            out.append(f'<rect id="{pfx}-self-{a}" x="{x - 47}" y="{base - 47}" width="94" height="94" rx="18" class="nt-self h"/>')
    out.append("</svg>")
    return "".join(out)


def grid(pfx, n, cols=6, cell=92):
    rows = math.ceil(n / cols)
    w, h = cols * cell, rows * cell
    out = [f'<svg class="nt-grid" id="{pfx}" viewBox="0 0 {w} {h}" width="{w}" height="{h}" direction="ltr">']
    for m in range(1, n + 1):
        i, j = divmod(m - 1, cols)
        x, y = j * cell + 6, i * cell + 6
        s = cell - 12
        cls = "nt-ok" if gcd(m, n) == 1 else "nt-no"
        tag = "ok" if gcd(m, n) == 1 else "no"
        out.append(f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="12" class="nt-tile"/>'
                   f'<rect id="{pfx}-{tag}-{m}" x="{x}" y="{y}" width="{s}" height="{s}" rx="12" class="{cls} h"/>'
                   f'<text x="{x + s / 2}" y="{y + s / 2 + 12}" class="nt-num">{m}</text>')
    out.append("</svg>")
    return "".join(out)
