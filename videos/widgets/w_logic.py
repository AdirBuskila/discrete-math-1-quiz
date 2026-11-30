# -*- coding: utf-8 -*-
"""Logic widgets for the logic videos (L01..L08): a truth table whose every value is computed here by brute force
over all assignments (never typed by hand). SVG/TeX-free values: T and F are plain text. Every class is prefixed lg-.

Ids (all hidden at start unless noted):
  tt(pfx, names, cols):  {pfx}-h<j> header of column j, {pfx}-<i>-<j> the cell of row i, column j (rows i = 0..2^n-1 in
                         the order TT..T, …, FF..F; columns j = 0.. are the variables, then the computed columns).
                         Variable columns are VISIBLE; computed columns (header and cells) start hidden.
                         {pfx}-hi<i> a teal band over row i, {pfx}-bad<i> a red band over row i,
                         {pfx}-mk-<i>-<j> a ring on one cell, {pfx}-note<i> a short note at the end of row i
  rows(names):           every assignment, as dicts {name: bool}, in the table order
"""
import itertools


def rows(names):
    return [dict(zip(names, v)) for v in itertools.product([True, False], repeat=len(names))]


def values(names, fn):
    """the column of fn over every row, in the table order"""
    return [bool(fn(e)) for e in rows(names)]


def tt(pfx, names, cols, widths=None, notes=None, cls="", show_cols=()):
    """names: variable names (TeX), cols: [(header_tex, fn(env) -> bool)], widths: px per column (variables first).
    notes: {row: html} (hidden notes, shown with {pfx}-note<i>). show_cols: computed column indices visible at start."""
    R = rows(names)
    heads = [n for n in names] + [h for h, _ in cols]
    vals = [[e[n] for n in names] + [bool(f(e)) for _, f in cols] for e in R]
    nv = len(names)
    widths = widths or [74] * nv + [max(120, 19 * len(h.replace("\\", "").replace(" ", "")) // 1) for h, _ in cols]
    notes = notes or {}
    tmpl = " ".join(f"{w}px" for w in widths)
    out = [f'<div class="lg-tt {cls}" id="{pfx}" style="--cols:{tmpl}">']
    hc = []
    for j, h in enumerate(heads):
        hid = "" if (j < nv or j in show_cols) else " h"
        hc.append(f'<span class="lg-th{hid}" id="{pfx}-h{j}">${h}$</span>')
    out.append(f'<div class="lg-tr lg-head">{"".join(hc)}</div>')
    for i, row in enumerate(vals):
        cells = []
        for j, v in enumerate(row):
            hid = "" if (j < nv or j in show_cols) else " h"
            cells.append(f'<span class="lg-td {"t" if v else "f"}{" var" if j < nv else ""}{hid}" id="{pfx}-{i}-{j}">'
                         f'{"T" if v else "F"}<i class="lg-mk h" id="{pfx}-mk-{i}-{j}"></i></span>')
        note = f'<span class="lg-note h" id="{pfx}-note{i}">{notes[i]}</span>' if i in notes else ""
        out.append(f'<div class="lg-tr"><i class="lg-band h" id="{pfx}-hi{i}"></i><i class="lg-band bad h" id="{pfx}-bad{i}"></i>'
                   f'{"".join(cells)}{note}</div>')
    out.append("</div>")
    return "".join(out)
