# -*- coding: utf-8 -*-
"""Counting widgets for the counting videos (K01..K09). Every CSS class is prefixed kt- (w_counting.css), so the
other courses' widgets are untouched (all widgets/*.css load into every video of the app). SVG never contains TeX.

  slots(pfx, vals, labels=None, fixed=(), result=None, caption=None)
      a row of boxes, one per position (product rule). ids: {pfx}-v{i} value in box i (hidden), {pfx}-t{i} the "·"
      after box i (hidden), {pfx}-eq result line (hidden), {pfx}-cap caption (visible). fixed: boxes drawn in accent.
  chips(pfx, items, caption=None)
      the elements of a set as chips. ids: {pfx}-in-{i} "in" mark (hidden), {pfx}-out-{i} "out" mark (hidden),
      {pfx}-fr-{i} "free" mark (hidden), {pfx}-cap caption (visible).
  blocks(pfx, groups, result=None, caption=None)
      objects in a row; a group of more than one element is one glued block. ids: {pfx}-g{i} (hidden), {pfx}-eq.
  terms(pfx, items, result=None)
      a left-to-right line of terms ($TeX$ or text) shown one by one. ids: {pfx}-i{k} (hidden), {pfx}-eq.
  stars(pfx, rows)
      stars-and-bars rows. rows: [(pattern, note_html)] with pattern a string of '*' and '|'.
      ids: {pfx}-r{i} the row (hidden), {pfx}-k{i} its note (hidden).
  table(pfx, rows, head)   a small table, ids {pfx}-r{i} per row (hidden).
  venn3(pfx, names, values, w=None)
      three circles A, B, C; values {region: text}, regions a b c ab ac bc abc. ids {pfx}-{region} (hidden).
"""
import html as _html


def esc(s):
    return _html.escape(str(s), quote=True)


def slots(pfx, vals, labels=None, fixed=(), result=None, caption=None):
    labels = labels if labels is not None else [str(i + 1) for i in range(len(vals))]
    o = ['<div class="kt-wrap">']
    if caption:
        o.append(f'<div class="kt-cap" id="{pfx}-cap">{caption}</div>')
    o.append(f'<div class="kt-slots" id="{pfx}">')
    for i, (v, lab) in enumerate(zip(vals, labels)):
        cls = "kt-box fix" if i in fixed else "kt-box"
        o.append(f'<div class="kt-slot"><span class="kt-pos">{lab}</span>'
                 f'<div class="{cls}"><span id="{pfx}-v{i}" class="h">{v}</span></div></div>')
        if i < len(vals) - 1:
            o.append(f'<span id="{pfx}-t{i}" class="kt-op h">·</span>')
    o.append("</div>")
    if result:
        o.append(f'<div class="kt-eq h" id="{pfx}-eq">{result}</div>')
    o.append("</div>")
    return "".join(o)


def chips(pfx, items, caption=None):
    o = ['<div class="kt-wrap">']
    if caption:
        o.append(f'<div class="kt-cap" id="{pfx}-cap">{caption}</div>')
    o.append(f'<div class="kt-chips" id="{pfx}">')
    for i, x in enumerate(items):
        o.append(f'<span class="kt-chip"><i id="{pfx}-in-{i}" class="kt-in h"></i><i id="{pfx}-out-{i}" class="kt-out h"></i>'
                 f'<i id="{pfx}-fr-{i}" class="kt-fr h"></i><b>{esc(x)}</b></span>')
    o.append("</div></div>")
    return "".join(o)


def blocks(pfx, groups, result=None, caption=None):
    o = ['<div class="kt-wrap">']
    if caption:
        o.append(f'<div class="kt-cap" id="{pfx}-cap">{caption}</div>')
    o.append(f'<div class="kt-objs" id="{pfx}">')
    for i, g in enumerate(groups):
        cls = "kt-obj blk" if len(g) > 1 else "kt-obj"
        o.append(f'<div class="{cls} h" id="{pfx}-g{i}">' + "".join(f'<span class="kt-c">{esc(x)}</span>' for x in g)
                 + "</div>")
    o.append("</div>")
    if result:
        o.append(f'<div class="kt-eq h" id="{pfx}-eq">{result}</div>')
    o.append("</div>")
    return "".join(o)


def terms(pfx, items, result=None):
    o = [f'<div class="kt-terms" id="{pfx}">']
    o += [f'<span class="kt-term h" id="{pfx}-i{k}">{t}</span>' for k, t in enumerate(items)]
    o.append("</div>")
    if result:
        o.append(f'<div class="kt-eq h" id="{pfx}-eq">{result}</div>')
    return '<div class="kt-wrap">' + "".join(o) + "</div>"


def stars(pfx, rows):
    o = [f'<div class="kt-sb" id="{pfx}">']
    for i, (pat, note) in enumerate(rows):
        cells = "".join('<span class="kt-star">★</span>' if ch == "*" else '<span class="kt-bar"></span>' for ch in pat)
        nt = f'<span class="kt-note h" id="{pfx}-k{i}">{note}</span>' if note else ""
        o.append(f'<div class="kt-sbrow h" id="{pfx}-r{i}"><span class="kt-sbcells">{cells}</span>{nt}</div>')
    o.append("</div>")
    return "".join(o)


def table(pfx, rows, head):
    th = "".join(f"<th>{h}</th>" for h in head)
    tr = "".join(f'<tr id="{pfx}-r{i}" class="h">' + "".join(f"<td>{c}</td>" for c in r) + "</tr>"
                 for i, r in enumerate(rows))
    return f'<table class="kt-tab" id="{pfx}"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>'


_V3 = dict(size=(720, 560), circles={"A": (280, 200, 160), "B": (440, 200, 160), "C": (360, 345, 160)},
           names={"A": (110, 52), "B": (610, 52), "C": (360, 548)},
           regions={"a": (215, 165), "b": (505, 165), "c": (360, 430), "ab": (360, 135), "ac": (285, 300),
                    "bc": (435, 300), "abc": (360, 245)})


def venn3(pfx, names, values, w=None):
    W, H = _V3["size"]
    w = w or W
    o = [f'<svg class="kt-venn" id="{pfx}" viewBox="0 0 {W} {H}" width="{w}" height="{round(w * H / W)}">']
    for k, (x, y, r) in _V3["circles"].items():
        o.append(f'<circle id="{pfx}-c{k}" class="kt-vc v{k}" cx="{x}" cy="{y}" r="{r}"/>')
    for k, (x, y) in _V3["names"].items():
        if k in names:
            o.append(f'<text class="kt-vn" x="{x}" y="{y}" text-anchor="middle">{esc(names[k])}</text>')
    for k, (x, y) in _V3["regions"].items():
        if k in values:
            o.append(f'<text id="{pfx}-{k}" class="kt-vt h" x="{x}" y="{y}" text-anchor="middle" '
                     f'dominant-baseline="middle">{esc(values[k])}</text>')
    o.append("</svg>")
    return "".join(o)
