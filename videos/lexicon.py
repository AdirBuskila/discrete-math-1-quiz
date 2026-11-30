# -*- coding: utf-8 -*-
"""Pronunciation lexicon for the בדידה 1 videos (induction, relations, number theory, counting): the shared machinery
(tools/video/lexicon_base.py) plus the subject's own terms. TeX is spoken token by token (TEX_TOKENS, longest first);
a span with any token outside the table is refused, and the script must give P(..., say=...) — the usual case for
real formulas (sums with dots, fractions, binomials, congruences with long sides, induction steps).
Per-course additions go in videos/lex_<course>.py (WORDS, HOMOPHONES, TEX_TOKENS), merged below.
Latin letters in say= text are misread by the voice: write them in Hebrew letters (אֶן, קֵיי, פִּי, אֶם).
Unlike automata/probability, a run of 0/1 digits is a NUMBER here ($10$ is "10", not "אחת אפס").
"""
import re
from lexicon_base import *          # noqa: F401,F403
from lexicon_base import WORDS, SYMBOL, base_tex_say

# meaning-flipping mishearings to flag in the STT report: {what the recognizer wrote: what was said}
HOMOPHONES = {"שלא": "שלו", "הקלה": "הכלה", "לו": "לא", "מחלקת": "מחלקה"}

TEX_TOKENS = {
    r"\infty": "אינסוף", r"\to": "ל", r"\rightarrow": "ל", r"\Rightarrow": "גורר", r"\iff": "אם ורק אם",
    r"\Leftrightarrow": "אם ורק אם",
    r"\in": "שייך ל", r"\notin": "לא שייך ל", r"\ne": "שונה מ", r"\neq": "שונה מ",
    r"=": "שווה", r"<": "קטן מ", r">": "גדול מ", r"\le": "קטן או שווה ל", r"\leq": "קטן או שווה ל",
    r"\ge": "גדול או שווה ל", r"\geq": "גדול או שווה ל", r"\cdot": "כפול", r"\times": "כפול", r"+": "ועוד", r"-": "פחות",
    r",": ",", r"^2": "בריבוע", r"^3": "בשלישית", r"^n": "בחזקת אֶן", r"^k": "בחזקת קֵיי", r"!": "עצרת",
    # number theory
    r"\mid": "מחלק את", r"\nmid": "לא מחלק את", r"\equiv": "שקול ל", r"\pmod": "מודולו", r"\bmod": "מודולו",
    r"\gcd": "המחלק המשותף המקסימלי של", r"\varphi": "פִי", r"\phi": "פִי",
    # sets, logic, relations
    r"\cap": "חיתוך", r"\cup": "איחוד", r"\subseteq": "מוכלת ב", r"\subset": "מוכלת ב", r"\setminus": "פחות",
    r"\forall": "לכל", r"\exists": "קיים", r"\neg": "לא", r"\land": "וגם", r"\lor": "או",
    r"\mathbb{N}": "המספרים הטבעיים", r"\mathbb{Z}": "המספרים השלמים",
    "x": "אִקְס", "y": "וַואי", "z": "זֶד", "n": "אֶן", "k": "קֵיי", "m": "אֶם", "r": "אָר", "t": "טִי",
    "a": "אֵיי", "b": "בִּי", "c": "סִי", "d": "דִּי", "f": "אֶף", "g": "גִ'י", "p": "פִּי", "q": "קְיוּ",
    "A": "אֵיי", "B": "בִּי", "P": "פִּי", "R": "אָר", "S": "אֶס",
}
import importlib, pathlib
for _f in sorted(pathlib.Path(__file__).parent.glob("lex_*.py")):   # per-course additions: lex_induction.py, …
    _m = importlib.import_module(_f.stem)
    WORDS.update(getattr(_m, "WORDS", {}))
    HOMOPHONES.update(getattr(_m, "HOMOPHONES", {}))
    TEX_TOKENS.update(getattr(_m, "TEX_TOKENS", {}))
for d, s in DIGIT.items():                       # noqa: F405
    TEX_TOKENS[d] = s
_TOK = sorted(TEX_TOKENS, key=len, reverse=True)


def _spell(t):
    """speak a TeX span token by token; None if a token is unknown"""
    t = t.replace(r"\,", " ").replace(r"\ ", " ").replace(r"\mathrm", "").replace(r"\text", "")
    out, i = [], 0
    t = re.sub(r"\\overline\{([^{}]+)\}", r"⟨overline⟩{\1}", t)
    while i < len(t):
        c = t[i]
        if c in " {}":
            i += 1
            continue
        if t.startswith("⟨overline⟩", i):
            out.append("המשלים של")
            i += len("⟨overline⟩")
            continue
        m = re.match(r"_\{?(\d+)\}?", t[i:])
        if m:                                    # a_1, x_0: the index as a number word
            out.append(" ".join(DIGIT[d] for d in m.group(1)))   # noqa: F405
            i += m.end()
            continue
        if c == "(" and out and re.fullmatch(r"[A-Za-z]", t[i - 1] if i else ""):   # P(k), f(x): "של"
            out.append("של")
            i += 1
            continue
        if c == "(":                             # 2(k+1): ambiguous by ear, the script gives say= ("בסוגריים")
            return None
        if c == ")":
            i += 1
            continue
        m = re.match(r"\d+(?:\.\d+)?", t[i:])
        if m and len(m.group(0)) > 1:            # 12, 100: as a number (the voice reads numerals well), not digit by digit
            out.append(m.group(0))
            i += m.end()
            continue
        hit = next((k for k in _TOK if t.startswith(k, i)), None)
        if hit is None:
            return None
        out.append(TEX_TOKENS[hit])
        i += len(hit)
    s = " ".join(out).replace(" ,", ",")
    s = re.sub(r"(^|\s)([לבמ])\s+", r"\1\2", s)      # "שייך ל" + "אָר": one word, not the letter's name
    return re.sub(r"\s+", " ", s).strip() or None


def tex_say(tex):
    t = tex.strip()
    if re.fullmatch(r"\d+", t.replace(" ", "")):
        return t.replace(" ", "")               # a number: the TTS reads numerals well
    return _spell(t)
