# -*- coding: utf-8 -*-
"""S02 · פעולות על קבוצות ודיאגרמת ון — video script (build: tools/video/vid.py S02).

Source: courses/sets/C02.js (lesson + goal). Exam anchor: original בסגנון מבחן (two claims for all A,B: (A∪B)-B=A and
AΔ(A∩B)=A-B, decided on Venn regions, the false one with a counterexample), bank={}. The bank has no operations-only item
outside the quiz (19S-A-Q1b is a C02 quiz item).
Not used on purpose: every C02 quiz item (|AΔB| for 1..10 against the evens to 20, (A∪B)^c for the evens and the multiples
of 3 up to 20, "in A or B but not both" with (A∪B)-(A∩B), AΔA and AΔ∅) and the lesson example (U={1..8}, A={1,2,3,4}, B={3,4,5,6}).
Worked examples (new): U={1..10}, A = the primes, B = the odd numbers; the regions of A-(A-B)=A∩B, A∪(B-A)=A∪B and
the non-identity (A-B)∪B=A. Every set and every region below is computed by brute force.
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_sets as w

# ---------------------------------------------------------------- numbers (verified)
U = set(range(1, 11))
A = {2, 3, 5, 7}
B = {1, 3, 5, 7, 9}
OPS = {  # name: (python value, regions as flags (inA, inB))
    "un": (A | B, lambda a, b: a or b), "in": (A & B, lambda a, b: a and b), "d1": (A - B, lambda a, b: a and not b),
    "d2": (B - A, lambda a, b: b and not a), "cA": (U - A, lambda a, b: not a),
    "sy": (A ^ B, lambda a, b: a != b), "co": (U - (A | B), lambda a, b: not (a or b))}
for k, (val, fn) in OPS.items():       # the set computed directly equals the union of the Venn regions it covers
    regs = w.region_of(fn)
    cell = {"10": A - B, "11": A & B, "01": B - A, "00": U - A - B}
    assert set().union(*[cell[r] for r in regs]) == val, k
assert A | B == {1, 2, 3, 5, 7, 9} and A & B == {3, 5, 7} and A - B == {2} and B - A == {1, 9}
assert U - A == {1, 4, 6, 8, 9, 10} and A ^ B == {1, 2, 9} and U - (A | B) == {4, 6, 8, 10}
ELEMS = {"10": ["2"], "11": ["3", "5", "7"], "01": ["1", "9"], "00": ["4", "6", "8", "10"]}
assert {s: sorted(map(int, v)) for s, v in ELEMS.items()} == {"10": sorted(A - B), "11": sorted(A & B), "01": sorted(B - A),
                                                             "00": sorted(U - A - B)}

# identities by regions (all subsets of a small universe confirm every verdict)
R = w.region_of
assert R(lambda a, b: a and not (a and not b)) == R(lambda a, b: a and b) == ["11"]                 # A-(A-B) = A∩B
assert R(lambda a, b: a or (b and not a)) == R(lambda a, b: a or b) == ["01", "10", "11"]          # A∪(B-A) = A∪B
assert R(lambda a, b: (a and not b) or b) == ["01", "10", "11"] and R(lambda a, b: a) == ["10", "11"]   # (A-B)∪B != A
import itertools
sub = [set(c) for k in range(4) for c in itertools.combinations([1, 2, 3], k)]
for X in sub:
    for Y in sub:
        assert X - (X - Y) == X & Y and X | (Y - X) == X | Y
assert any((X - Y) | Y != X for X in sub for Y in sub)

# exam: (A∪B)-B = A  is false; AΔ(A∩B) = A-B  is true
assert R(lambda a, b: (a or b) and not b) == ["10"] and R(lambda a, b: a) == ["10", "11"]
assert R(lambda a, b: a != (a and b)) == ["10"] == R(lambda a, b: a and not b)
X1, Y1 = {1, 2}, {2}
assert (X1 | Y1) - Y1 == {1} and {1} != X1
for X in sub:
    for Y in sub:
        assert X ^ (X & Y) == X - Y
assert any((X | Y) - Y != X for X in sub for Y in sub)


# ---------------------------------------------------------------- figures
def go(cur, new, pfx="v"):
    """show/hide the teal regions so that exactly `new` are visible"""
    cur, new = set(cur), set(new)
    return hide(*[f"{pfx}-r-{s}" for s in sorted(cur - new)]) + show(*[f"{pfx}-r-{s}" for s in sorted(new - cur)])


V1 = w.venn("v", ("A", "B"), elems=ELEMS)
swap = lambda i, a, b: (f'<div class="swap" style="--swap-h:70px"><div id="{i}a" class="st-cap2 st-big" style="font-size:38px">{a}</div>'
                        f'<div id="{i}b" class="h st-cap2 st-big" style="font-size:38px">{b}</div></div>')
CMP = lambda p, size: w.venn(p, ("A", "B"), size=size)
SZ = (500, 340)
REG = ('<div class="st-row" style="align-items:flex-start;gap:30px"><div class="st-col">' + CMP("u", SZ) + '</div>'
       '<div class="st-col">' + CMP("w", SZ) + '</div></div>')
REG += ('<div class="st-row" style="gap:30px;align-items:flex-start"><div style="width:500px">'
        + '<div class="swap" style="--swap-h:70px"><div id="ua" class="st-big">$A-(A-B)$</div>'
          '<div id="ub" class="h st-big">$A\\cup(B-A)$</div><div id="uc" class="h st-big">$(A-B)\\cup B$</div></div></div>'
        '<div style="width:500px"><div class="swap" style="--swap-h:70px"><div id="wa" class="st-big">$A\\cap B$</div>'
        '<div id="wb" class="h st-big">$A\\cup B$</div><div id="wc" class="h st-big">$A$</div></div></div></div>')
REG = '<div class="st-col" style="gap:14px">' + REG + '</div>'

STEM1 = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>יהיו $A,B$ קבוצות. האם לכל $A,B$ מתקיים '
         '<span class="nobr">$(A\\cup B)-B=A$</span>? נמקו, ובטענה שקרית תנו דוגמה נגדית.</div>')
STEM2 = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>האם לכל $A,B$ מתקיים '
         '<span class="nobr">$A\\,\\Delta\\,(A\\cap B)=A-B$</span>? נמקו.</div>')
EX1 = ('<div class="st-row" style="align-items:flex-start;gap:30px"><div class="st-col">' + w.venn("p", ("A", "B"), size=SZ) +
       '<div class="st-big">$(A\\cup B)-B$</div></div><div class="st-col">' + w.venn("q", ("A", "B"), size=SZ) +
       '<div class="st-big">$A$</div></div></div>')
EX2 = ('<div class="st-row" style="align-items:flex-start;gap:30px"><div class="st-col">' + w.venn("s", ("A", "B"), size=SZ) +
       '<div class="swap" style="--swap-h:70px"><div id="sa" class="st-big">$A$</div><div id="sb" class="h st-big">$A\\cap B$</div>'
       '<div id="sc" class="h st-big">$A\\,\\Delta\\,(A\\cap B)$</div></div></div>'
       '<div class="st-col">' + w.venn("t", ("A", "B"), size=SZ) + '<div class="st-big">$A-B$</div></div></div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נחשב איחוד, חיתוך, הפרש, משלים והפרש סימטרי, ונראה כל אחד מהם בדיאגרמת ון."),
    P("נלמד לקרוא ביטוי על קבוצות כאזורים בציור, ולבדוק בעזרתם אם שני ביטויים שווים."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">S02 · קבוצות וקבוצת חזקה</div><h1>פעולות על קבוצות ודיאגרמת ון</h1>'
         '<p>איחוד, חיתוך, הפרש, משלים והפרש סימטרי, כאזורים בציור.</p>', layout="title")

state = []
ops = Scene("ops", "חישוב והאזורים", [
    P("נעבוד בעולם של המספרים מאחת עד עשר. $A$ היא הראשוניים, ו-$B$ היא האי-זוגיים.",
      say="נעבוד בעולם של המספרים מאחת עד עשר. אֵיי היא הראשוניים, ובִּי היא האי-זוגיים.", do=show("o-c0")),
    P("הדיאגרמה מחלקת את העולם לארבעה אזורים: רק $A$, שתיהן, רק $B$, ואף אחת מהן.",
      say="הדיאגרמה מחלקת את העולם לארבעה אזורים: רק אֵיי, שתיהן, רק בִּי, ואף אחת מהן."),
    P("איחוד: כל מי שנמצא לפחות באחת. שלושה אזורים, והאיברים הם אחת, שתיים, שלוש, חמש, שבע, תשע.",
      do=go([], ["10", "11", "01"]) + show("o-un"),
      say="איחוד: כל מי שנמצא לפחות באחת. שלושה אזורים, והאיברים הם אחת, שתיים, שלוש, חמש, שבע, תשע."),
    P("חיתוך: רק מי שבשתיהן. האזור האמצעי, שלוש, חמש ושבע.", do=go(["10", "11", "01"], ["11"]) + show("o-in"),
      say="חיתוך: רק מי שבשתיהן. האזור האמצעי: שלוש, חמש ושבע."),
    P("הפרש: $A-B$ הוא מי שב-$A$ ולא ב-$B$. האזור ״רק $A$״: המספר שתיים.", do=go(["11"], ["10"]) + show("o-d1"),
      say="הפרש: אֵיי פחות בִּי הוא מי שבאֵיי ולא בבִּי. האזור רק אֵיי: המספר שתיים."),
    P("וההפרש ההפוך $B-A$ הוא אזור אחר לגמרי: אחת ותשע.", do=go(["10"], ["01"]) + show("o-d2", "o-t"),
      say="וההפרש ההפוך, בִּי פחות אֵיי, הוא אזור אחר לגמרי: אחת ותשע."),
    P("משלים: $A^c$ הוא כל העולם שמחוץ ל-$A$. שני האזורים שבלי $A$.", do=go(["01"], ["01", "00"]) + show("o-cA"),
      say="משלים: המשלים של אֵיי הוא כל העולם שמחוץ לאֵיי. שני האזורים שבלי אֵיי."),
    P("הפרש סימטרי: מי שבדיוק באחת משתי הקבוצות. האזורים ״רק $A$״ ו״רק $B$״.", do=go(["01", "00"], ["10", "01"]) + show("o-sy"),
      say="הפרש סימטרי: מי שבדיוק באחת משתי הקבוצות. האזורים רק אֵיי ורק בִּי: אחת, שתיים, תשע."),
    P("ולבסוף משלים של איחוד: רק מה שבחוץ, ארבע, שש, שמונה, עשר.", do=go(["10", "01"], ["00"]) + show("o-co"),
      say="ולבסוף משלים של האיחוד: רק מה שבחוץ. ארבע, שש, שמונה, עשר.", hold=0.4),
], stage='<div class="st-col">' + V1 + '</div>',
   panel=st.card("o-c0", "plain", "$U=\\{1,\\dots,10\\}$<br>$A=\\{2,3,5,7\\},\\ B=\\{1,3,5,7,9\\}$")
         + st.card("o-un", "plain", "$A\\cup B=\\{1,2,3,5,7,9\\}$")
         + st.card("o-in", "plain", "$A\\cap B=\\{3,5,7\\}$")
         + st.card("o-d1", "plain", "$A-B=\\{2\\}$")
         + st.card("o-d2", "plain", "$B-A=\\{1,9\\}$")
         + st.card("o-t", "trap", "⚠️ $A-B\\ne B-A$")
         + st.card("o-cA", "plain", "$A^c=\\{1,4,6,8,9,10\\}$")
         + st.card("o-sy", "plain", "$A\\,\\Delta\\,B=\\{1,2,9\\}$")
         + st.card("o-co", "plain", "$(A\\cup B)^c=\\{4,6,8,10\\}$"))
import re
ops.panel = re.sub(r'(<div id="[^"]+" class="card [a-z]+ h")', lambda m: m.group(1) + ' style="font-size:28px;padding:6px 14px"', ops.panel)
# the panel is tall: keep it compact

reg = Scene("reg", "בודקים שוויון באזורים", [
    P("איך בודקים אם שני ביטויים שווים? מציירים כל אחד, ורואים אם הם מכסים את אותם אזורים.",
      do=show("g-c1")),
    P("נתחיל ב-$A-(A-B)$. קודם $A-B$ הוא האזור ״רק $A$״, ואותו מוציאים מ-$A$.", do=show("u-r-11"),
      say="נתחיל באֵיי פחות, בסוגריים, אֵיי פחות בִּי. קודם אֵיי פחות בִּי הוא האזור רק אֵיי, ואותו מוציאים מאֵיי. נשאר האזור האמצעי."),
    P("וחיתוך $A\\cap B$ הוא האזור האמצעי. אותו אזור, ולכן שני הביטויים שווים.", do=show("w-r-11", "g-c2"),
      say="וחיתוך אֵיי ובִּי הוא האזור האמצעי. אותו אזור, ולכן שני הביטויים שווים."),
    P("עכשיו $A\\cup(B-A)$. אל $A$ מוסיפים את ״רק $B$״, ומקבלים את כל האיחוד.", do=hide("u-r-11", "w-r-11", "ua", "wa") + show("ub", "wb", "u-r-10", "u-r-11", "u-r-01"),
      say="עכשיו אֵיי איחוד, בסוגריים, בִּי פחות אֵיי. אל אֵיי מוסיפים את האזור רק בִּי, ומקבלים את כל האיחוד."),
    P("וזה בדיוק האיחוד $A\\cup B$. שוב אותם אזורים.", do=show("w-r-10", "w-r-11", "w-r-01"),
      say="וזה בדיוק האיחוד של אֵיי ובִּי. שוב אותם אזורים."),
    P("ולבסוף ביטוי שנראה סביר: $(A-B)\\cup B$ מול $A$.", do=hide("u-r-10", "u-r-11", "u-r-01", "w-r-10", "w-r-11", "w-r-01", "ub", "wb") + show("uc", "wc"),
      say="ולבסוף ביטוי שנראה סביר: אֵיי פחות בִּי, איחוד בִּי, מול אֵיי."),
    P("אל ״רק $A$״ מוסיפים את כל $B$, ולכן מקבלים את כל האיחוד.", do=show("u-r-10", "u-r-11", "u-r-01"),
      say="אל האזור רק אֵיי מוסיפים את כל בִּי, ולכן מקבלים את כל האיחוד."),
    P("אבל $A$ לבד היא שני אזורים בלבד. האזור ״רק $B$״ חסר, ולכן הביטויים שונים.", do=show("w-r-10", "w-r-11", "w-x-01", "g-c3"),
      say="אבל אֵיי לבד היא שני אזורים בלבד. האזור רק בִּי חסר, ולכן הביטויים שונים.", hold=0.4),
], stage=REG,
   panel=st.card("g-c1", "rule", "🔑 שני ביטויים שווים אם הם מכסים <b>אותם אזורים</b>")
         + st.card("g-c2", "plain", "$A-(A-B)=A\\cap B$ ✓")
         + st.card("g-c3", "trap", "⚠️ $(A-B)\\cup B\\ne A$: חסר האזור ״רק $B$״"))

exam1 = Scene("exam1", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן. האם לכל שתי קבוצות מתקיים $(A\\cup B)-B=A$?",
      say="שאלה בסגנון מבחן. האם לכל שתי קבוצות מתקיים: איחוד אֵיי ובִּי, פחות בִּי, שווה לאֵיי?"),
    P("משמאל $(A\\cup B)-B$. מהאיחוד מוציאים את כל $B$, וכך נשאר רק האזור ״רק $A$״.", do=show("p-r-10", "x-c1"),
      say="משמאל איחוד אֵיי ובִּי פחות בִּי. מהאיחוד מוציאים את כל בִּי, וכך נשאר רק האזור רק אֵיי."),
    P("מימין $A$ כולה: האזור ״רק $A$״ וגם האזור האמצעי.", do=show("q-r-10", "q-r-11"),
      say="מימין אֵיי כולה: האזור רק אֵיי וגם האזור האמצעי."),
    P("האזור האמצעי נמצא בצד אחד ולא בשני. לכן הטענה שקרית, ונחפש דוגמה נגדית.", do=show("q-x-11", "x-c2")),
    P("ניקח $A=\\{1,2\\}$ ו-$B=\\{2\\}$. האיחוד הוא $\\{1,2\\}$, ואחרי שמוציאים את $B$ נשאר $\\{1\\}$.",
      say="ניקח אֵיי שהיא אחת ושתיים, ובִּי שהיא שתיים בלבד. האיחוד הוא אחת ושתיים, ואחרי שמוציאים את בִּי נשארת רק אחת.",
      do=show("x-c3")),
    P("אבל $A$ היא $\\{1,2\\}$. הקבוצות שונות. המלכודת: לחשוב שהוצאת $B$ משאירה את כל $A$.",
      say="אבל אֵיי היא אחת ושתיים. הקבוצות שונות. המלכודת: לחשוב שהוצאת בִּי משאירה את כל אֵיי, גם את החלק המשותף.", hold=0.4),
], stage=EX1,
   panel=STEM1 + st.card("x-c1", "plain", "$(A\\cup B)-B=A-B$")
         + st.card("x-c2", "rule", "🔑 אזור שחסר בצד אחד: <b>שקר</b>")
         + st.card("x-c3", "ex", "$A=\\{1,2\\},\\ B=\\{2\\}$: $\\{1\\}\\ne\\{1,2\\}$"))

exam2 = Scene("exam2", "שאלה בסגנון מבחן: סעיף ב", [
    P("עכשיו סעיף ב: האם $A\\,\\Delta\\,(A\\cap B)=A-B$ לכל $A,B$?",
      say="עכשיו סעיף ב: האם אֵיי, הפרש סימטרי, עם החיתוך של אֵיי ובִּי, שווה לאֵיי פחות בִּי, לכל אֵיי ובִּי?"),
    P("מתחילים מ-$A$: שני האזורים שלה.", do=show("s-r-10", "s-r-11")),
    P("החיתוך $A\\cap B$ הוא האזור האמצעי בלבד, והוא כולו בתוך $A$.", do=hide("sa") + show("sb"),
      say="החיתוך של אֵיי ובִּי הוא האזור האמצעי בלבד, והוא כולו בתוך אֵיי."),
    P("הפרש סימטרי מוציא את מה שבשתיהן ומשאיר מה שבדיוק באחת. האזור האמצעי יוצא, ונשאר ״רק $A$״.",
      do=hide("sb", "s-r-11") + show("sc", "e-c1"),
      say="הפרש סימטרי מוציא את מה שבשתיהן ומשאיר מה שבדיוק באחת. האזור האמצעי יוצא, ונשאר רק אֵיי."),
    P("וגם $A-B$ הוא ״רק $A$״. אותו אזור, ולכן הטענה נכונה.", do=show("t-r-10", "e-c2"),
      say="וגם אֵיי פחות בִּי הוא רק אֵיי. אותו אזור, ולכן הטענה נכונה."),
    P("ובדיוק למה? כי $A\\cap B\\subseteq A$, ולכן הפרש סימטרי איתה פשוט מוריד אותה מ-$A$.", do=show("e-c3"),
      say="ובדיוק למה? כי החיתוך מוכל באֵיי, ולכן הפרש סימטרי איתו פשוט מוריד אותו מאֵיי.", hold=0.4),
], stage=EX2,
   panel=STEM2 + st.card("e-c1", "plain", r"$A\,\Delta\,(A\cap B)$ = ״רק $A$״")
         + st.card("e-c2", "rule", "🔑 אותם אזורים: <b>נכון</b>")
         + st.card("e-c3", "trap", "⚠️ הפרש סימטרי = מחוץ לחיתוך, לא איחוד"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: איחוד הוא ״או״, חיתוך הוא ״וגם״, והפרש הוא ״בראשונה ולא בשנייה״.", do=show("r-1")),
    P("משלים הוא כל מה שבעולם מחוץ לקבוצה, והפרש סימטרי הוא בדיוק אחת משתיהן.", do=show("r-2")),
    P("בדיאגרמת ון של שתי קבוצות יש ארבעה אזורים, וכל ביטוי הוא איחוד של חלק מהם.", do=show("r-3")),
    P("שני ביטויים שווים רק אם הם מכסים בדיוק אותם אזורים. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage='<div class="st-col">' + w.venn("rv", ("A", "B"), shade=["10", "11", "01"]) + '</div>',
   panel=st.card("r-1", "rule", "🔑 $\\cup$ ״או״, $\\cap$ ״וגם״, $-$ ״ולא״")
         + st.card("r-2", "plain", "$A^c$: מחוץ ל-$A$; $\\Delta$: בדיוק באחת")
         + st.card("r-3", "rule", "🔑 ארבעה אזורים בציור")
         + st.card("r-4", "trap", "⚠️ שוויון = אותם אזורים בדיוק"))

VIDEO = Video("S02", "sets", "פעולות על קבוצות ודיאגרמת ון", [title, ops, reg, exam1, exam2, recap], bank={})
