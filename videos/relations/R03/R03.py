# -*- coding: utf-8 -*-
"""R03 · חלוקות וגודל היחס — video script (build: tools/video/vid.py R03).

Source: courses/relations/C03.js (lesson + goal). Exam anchor: 19A-A-Q3b (A = {1..n}, n > 7, A/R = {B,C,D},
|B| = 2, |C| = 3: compute |R|), an open question no guided quiz uses.
Not used on purpose: 19A-B-Q3b (pairs that contain a, by cases: its case |[a]| = 4 gives 7, the C03 quiz answer
2s-1 with s = 4), 19A-A-Q1c (number of equivalence relations on {1,2,3}: answers the C03 quiz "exactly two classes"),
the C03 quiz data (the four families on {1..5}, blocks 3,3,1 on 7 -> 19, |[a]| = 4 -> 7, {1,2,3},{4,5},{6} -> 8 pairs
with x≠y, the overlapping family on {1,2,3,4}) and the boss item 23A-A-Q2c ({1},{2,3,4},{5,6} -> 14).
We never show the 2s-1 count or the "pairs with x≠y" count.
Worked examples (new): three families on {1..6} (no cover / overlap / a partition); blocks 4,2,1 on {1..7} -> |R| = 21
drawn as squares on the diagonal of the matrix. All verdicts and counts are computed below.
"""
import itertools
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_relations as w
import w_induction as wi

# ---------------------------------------------------------------- example 1: which family is a partition (verified)
A6 = [1, 2, 3, 4, 5, 6]
F1 = [[1, 4], [2, 5], [3]]
F2 = [[1, 4], [2, 5, 6], [3, 4]]
F3 = [[1, 4], [2, 5, 6], [3]]
assert not w.is_partition(F1, A6) and set().union(*map(set, F1)) == set(A6) - {6}
assert all(F1) and all(not (set(x) & set(y)) for x, y in itertools.combinations(F1, 2))      # only the cover fails
assert not w.is_partition(F2, A6) and set(F2[1]) | set(F2[0]) | set(F2[2]) == set(A6) and set(F2[0]) & set(F2[2]) == {4}
assert w.is_partition(F3, A6) and w.equiv(w.rel_of(F3), A6) and w.quotient(w.rel_of(F3), A6) == {frozenset(b) for b in F3}
# "exactly one" equivalence relation: the only one whose classes are F3
assert sum(1 for p in w.partitions(A6) if {frozenset(b) for b in p} == {frozenset(b) for b in F3}) == 1

# ---------------------------------------------------------------- example 2: blocks 4,2,1 on {1..7} (verified)
A7 = list(range(1, 8))
BL = [[1, 2, 3, 4], [5, 6], [7]]
R7 = w.rel_of(BL)
assert w.equiv(R7, A7) and len(R7) == 21 == 4**2 + 2**2 + 1**2 and 4 + 2 + 1 == 7
assert len(w.rel_of([BL[0]])) == 16 and len(w.rel_of([BL[1]])) == 4 and w.rel_of([BL[2]]) == {(7, 7)}

# ---------------------------------------------------------------- exam 19A-A-Q3b (verified)
Q = BANK["19A-A-Q3b"]
assert "|B|=2" in Q["question"] and "|C|=3" in Q["question"] and "4+9+(n-5)^2" in Q["solution"]
assert Q.get("correctId") is None
for n in range(8, 30):
    A = list(range(1, n + 1))
    for B in itertools.islice(itertools.combinations(A, 2), 6):
        rest = [a for a in A if a not in B]
        for C in itertools.islice(itertools.combinations(rest, 3), 4):
            D = [a for a in rest if a not in C]
            assert len(D) == n - 5 >= 3                                   # n > 7: D is never empty
            R = w.rel_of([list(B), list(C), D])
            assert w.equiv(R, A) and len(R) == 4 + 9 + (n - 5)**2
            assert len(R) != n
assert 4 + 9 + (10 - 5)**2 == 38
CHK = [[1, 2], [3, 4, 5], [6, 7, 8, 9, 10]]
assert len(w.rel_of(CHK)) == 38

# ---------------------------------------------------------------- figures
def fam(pfx, F):
    return w.classes(pfx, F, hidden=False)


FAMS = ('<div class="rl-col" style="gap:26px">'
        + "".join(f'<div id="f-{i}" class="rl-row h" style="gap:26px"><div class="rl-cap" style="min-width:60px">{i}.</div>'
                  f'{fam(f"fa{i}", F)}<div id="f-v{i}" class="verdict {"ok" if ok else "bad"} h">'
                  f'{"חלוקה ✓" if ok else "לא חלוקה ✗"}</div></div>'
                  for i, (F, ok) in enumerate([(F1, False), (F2, False), (F3, True)], 1))
        + '</div>')

M7 = w.matrix("m7", A7, extra=R7, cell=62, blocks=BL)
DOTS = [[f"m7-d-{a}-{b}" for a in blk for b in blk] for blk in BL]

LINES = wi.lines("q", [
    ("d", "$D$", r"|D|=n-(2+3)=n-5"),
    ("r", "היחס", r"R=(B\times B)\cup(C\times C)\cup(D\times D)"),
    ("s", "הגודל", r"|R|=2^2+3^2+(n-5)^2=13+(n-5)^2"),
    ("c", "בדיקה", r"n=10:\quad 4+9+25=38"),
], cls="small")
CLN = w.classes("kn", CHK, names=["$B$", "$C$", "$D$"], hidden=False)

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span><span class="nobr">$A=\\{{1,2,\\dots,n\\}}$</span>, '
        '<span class="nobr">$7<n$</span>. ל-$R$ יחס שקילות על $A$ מתקיים <span class="nobr">$A/R=\\{B,C,D\\}$</span>, '
        '<span class="nobr">$|B|=2$</span> וגם <span class="nobr">$|C|=3$</span>. חשבו את $|R|$.</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד מהי חלוקה של קבוצה, ואיך כל חלוקה בונה יחס שקילות."),
    P("נראה איך בודקים אם משפחה היא חלוקה, ואיך מחשבים כמה זוגות יש ביחס."),
    P("ובסוף נפתור שאלה אמיתית ממבחן.", hold=0.4),
], stage='<div class="kicker">R03 · יחסי שקילות וסדר</div><h1>חלוקות וגודל היחס</h1>'
         '<p>מחלוקה ליחס שקילות, ומהבלוקים למספר הזוגות $|R|$.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("**חלוקה** של $A$ היא משפחה של תתי-קבוצות, שנקראות בלוקים, שמקיימת שלושה תנאים.",
      say="חלוקה של אֵיי היא משפחה של תתי קבוצות, שנקראות בלוקים, שמקיימת שלושה תנאים."),
    P("אף בלוק אינו ריק. כל שני בלוקים שונים זרים. והאיחוד של כל הבלוקים הוא $A$.", do=show("i-c1"),
      say="אף בלוק אינו ריק. כל שני בלוקים שונים זרים. והאיחוד של כל הבלוקים הוא אֵיי."),
    P("משפט היסוד: המחלקות של יחס שקילות הן חלוקה. ולהפך, כל חלוקה קובעת יחס שקילות אחד ויחיד.", do=show("i-c2")),
    P("ביחס הזה, $x$ קשור ל-$y$ בדיוק כששניהם באותו בלוק.", do=show("i-f1"),
      say="ביחס הזה, אִקְס קשור לוַואי בדיוק כששניהם באותו בלוק."),
    P("לכן היחס הוא איחוד של מכפלות: כל בלוק כפול עצמו. והמכפלות האלה זרות זו לזו.", do=show("i-f2")),
    P("ומכאן הנוסחה: $|R|$ הוא סכום הריבועים של גדלי הבלוקים.", do=show("i-f3", "i-c3"),
      say="ומכאן הנוסחה: מספר הזוגות ביחס הוא סכום הריבועים של גדלי הבלוקים.", hold=0.4),
], stage='<div class="rl-col" style="gap:36px">'
         '<div id="i-f1" class="rl-big h" style="direction:rtl">$xRy$ אם ורק אם $x,y$ באותו בלוק</div>'
         '<div id="i-f2" class="rl-big h">$R=B_1\\times B_1\\ \\cup\\ \\dots\\ \\cup\\ B_m\\times B_m$</div>'
         '<div id="i-f3" class="rl-big h">$|R|=|B_1|^2+\\dots+|B_m|^2$</div></div>',
   panel=st.card("i-c1", "rule", "🔑 חלוקה: בלוקים לא ריקים, זרים בזוגות, והאיחוד הוא $A$")
         + st.card("i-c2", "rule", "🔑 יחס שקילות $\\Longleftrightarrow$ חלוקה, והמחלקות הן הבלוקים")
         + st.card("i-c3", "ex", "$|R|$ = סכום הריבועים של גדלי הבלוקים"))

ex1 = Scene("ex1", "חלוקה או לא", [
    P("דוגמה: אילו מהמשפחות האלה הן חלוקה של הקבוצה 1 עד 6?", do=show("f-1", "f-2", "f-3"),
      say="דוגמה: אילו מהמשפחות האלה הן חלוקה של הקבוצה אחת עד שש?"),
    P("בראשונה הבלוקים לא ריקים וזרים, אבל 6 לא נמצא באף בלוק. אין כיסוי, ולכן זו לא חלוקה.", do=show("f-v1"),
      say="בראשונה הבלוקים לא ריקים וזרים, אבל שש לא נמצא באף בלוק. אין כיסוי, ולכן זו לא חלוקה."),
    P("בשנייה 4 מופיע בשני בלוקים. הבלוקים לא זרים, ולכן גם זו לא חלוקה.", do=show("f-v2"),
      say="בשנייה ארבע מופיע בשני בלוקים. הבלוקים לא זרים, ולכן גם זו לא חלוקה."),
    P("בשלישית כל מספר מ-1 עד 6 נמצא בבלוק אחד בדיוק, ואין בלוק ריק. זו חלוקה.", do=show("f-v3"),
      say="בשלישית כל מספר מאחת עד שש נמצא בבלוק אחד בדיוק, ואין בלוק ריק. זו חלוקה."),
    P("ולכן יש יחס שקילות אחד ויחיד שהמחלקות שלו הן שלושת הבלוקים האלה.", do=show("x-c1")),
    P("ושימו לב: גם בלוק ריק פוסל משפחה. כל אחד משלושת התנאים לבד מספיק כדי לפסול.", do=show("x-t"), hold=0.4),
], stage=FAMS,
   panel=st.card("x-c1", "rule", "🔑 בודקים את שלושת התנאים: לא ריק, זרים, מכסים")
         + st.card("x-t", "trap", "⚠️ חסר איבר, איבר כפול, או בלוק ריק: לא חלוקה"))

ex2 = Scene("ex2", "גודל היחס", [
    P("עכשיו נחשב גודל של יחס: חלוקה של 1 עד 7 לבלוקים בגדלים 4, 2 ו-1.", do=show("y-stem"),
      say="עכשיו נחשב גודל של יחס: חלוקה של אחת עד שבע לבלוקים בגדלים ארבע, שתיים ואחת."),
    P("כל זוג ביחס הוא שני איברים מאותו בלוק. בטבלה, כשהאיברים מסודרים לפי בלוקים, היחס נראה כמו ריבועים על האלכסון."),
    P("הבלוק הגדול תורם ארבע כפול ארבע, כלומר 16 זוגות.", do=show("m7-blk-0", *DOTS[0]),
      say="הבלוק הגדול תורם ארבע כפול ארבע, כלומר שש עשרה זוגות."),
    P("הבלוק של 5 ו-6 תורם ארבעה זוגות, והבלוק של 7 תורם זוג אחד: 7 עם עצמו.",
      do=show("m7-blk-1", "m7-blk-2", *DOTS[1], *DOTS[2]),
      say="הבלוק של חמש ושש תורם ארבעה זוגות, והבלוק של שבע תורם זוג אחד: שבע עם עצמו."),
    P("ביחד: $16+4+1=21$ זוגות.", do=show("y-c1"),
      say="ביחד: שש עשרה ועוד ארבע ועוד אחת, עשרים ואחד זוגות."),
    P("המלכודת: לחבר את הגדלים עצמם, ולקבל 7. זה מספר האיברים של $A$, ולא מספר הזוגות ביחס.", do=show("y-t"),
      say="המלכודת: לחבר את הגדלים עצמם, ולקבל שבע. זה מספר האיברים של אֵיי, ולא מספר הזוגות ביחס.", hold=0.4),
], stage=('<div class="rl-col" style="gap:18px"><div id="y-stem" class="rl-big h">'
          '$\\{1,2,3,4\\},\\ \\{5,6\\},\\ \\{7\\}$</div>' f'{M7}</div>'),
   panel=st.card("y-c1", "ex", "$|R|=4^2+2^2+1^2=16+4+1=21$")
         + st.card("y-t", "trap", "⚠️ $4+2+1=7$ סופר איברים, לא זוגות"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: $A$ היא המספרים מ-1 עד $n$, ו-$n$ גדול מ-7. ליחס שקילות $R$ על $A$ יש שלוש מחלקות.",
      say="שאלה ממבחן: אֵיי היא המספרים מאחת עד אֶן, ואֶן גדול משבע. ליחס שקילות אָר על אֵיי יש שלוש מחלקות."),
    P("$B$ בגודל 2, $C$ בגודל 3, ו-$D$ בלי גודל נתון. צריך לחשב את $|R|$.",
      say="בִּי בגודל שתיים, סִי בגודל שלוש, ודִּי בלי גודל נתון. צריך לחשב את מספר הזוגות ביחס."),
    P("המחלקות הן חלוקה של $A$: הן זרות ומכסות את כל $A$. לכן ב-$D$ יש את כל השאר, $n-5$ איברים.", do=show("q-d"),
      say="המחלקות הן חלוקה של אֵיי: הן זרות ומכסות את כל אֵיי. לכן בדִּי יש את כל השאר, אֶן פחות חמש איברים."),
    P("וכיוון ש-$n$ גדול מ-7, ב-$D$ יש לפחות שלושה איברים: היא לא ריקה.",
      say="וכיוון שאֶן גדול משבע, בדִּי יש לפחות שלושה איברים: היא לא ריקה."),
    P("היחס הוא איחוד של שלוש המכפלות, $B$ כפול $B$, $C$ כפול $C$ ו-$D$ כפול $D$. הן זרות, אז הגדלים מתחברים.",
      do=show("q-r"),
      say="היחס הוא איחוד של שלוש המכפלות, בִּי כפול בִּי, סִי כפול סִי ודִּי כפול דִּי. הן זרות, אז הגדלים מתחברים."),
    P("לכן $|R|=4+9+(n-5)^2$.", do=show("q-s", "e-c1"),
      say="לכן מספר הזוגות הוא ארבע ועוד תשע ועוד, בסוגריים, אֶן פחות חמש, בריבוע."),
    P("בדיקה עם $n=10$: הנוסחה נותנת $4+9+25=38$, וספירה ישירה של הזוגות נותנת אותו מספר.",
      do=show("q-c", "kn"),
      say="בדיקה עם אֶן שווה עשר: הנוסחה נותנת ארבע ועוד תשע ועוד עשרים וחמש, שלושים ושמונה, וספירה ישירה של הזוגות נותנת אותו מספר."),
    P("מלכודת: לענות $n$. היחס הוא קבוצה של זוגות, וכל מחלקה תורמת את הריבוע של הגודל שלה.", do=show("e-t1"),
      say="מלכודת: לענות אֶן. היחס הוא קבוצה של זוגות, וכל מחלקה תורמת את הריבוע של הגודל שלה."),
    P("ועוד מלכודת: לשכוח את הזוגות של איבר עם עצמו. גם הם בתוך $B$ כפול $B$.", do=show("e-t2"),
      say="ועוד מלכודת: לשכוח את הזוגות של איבר עם עצמו. גם הם בתוך בִּי כפול בִּי.", hold=0.5),
], stage=f'<div class="rl-col" style="gap:40px">{LINES}<div id="kn" class="h">{CLN}</div></div>',
   panel=STEM
         + st.card("e-c1", "ex", "$|R|=4+9+(n-5)^2$")
         + st.card("e-t1", "trap", "⚠️ $|R|\\ne n$: סופרים זוגות")
         + st.card("e-t2", "trap", "⚠️ גם $(a,a)$ נספר"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: חלוקה היא בלוקים לא ריקים, זרים, שמכסים את כל הקבוצה.", do=show("r-1")),
    P("כל חלוקה קובעת יחס שקילות יחיד, והמחלקות שלו הן הבלוקים.", do=show("r-2")),
    P("וגודל היחס הוא סכום הריבועים של גדלי הבלוקים, לא הסכום שלהם.", do=show("r-3")),
    P("נתראה ברמה הבאה.", hold=0.6),
], stage=w.matrix("rc", A7, on=R7, cell=62, blocks=BL).replace('rl-blk h"', 'rl-blk"'),
   panel=st.card("r-1", "rule", "🔑 חלוקה: לא ריקים, זרים, מכסים")
         + st.card("r-2", "rule", "🔑 חלוקה $\\Longleftrightarrow$ יחס שקילות")
         + st.card("r-3", "trap", "⚠️ $|R|=\\sum|B_i|^2$, לא $\\sum|B_i|$"))

VIDEO = Video("R03", "relations", "חלוקות וגודל היחס", [title, idea, ex1, ex2, exam, recap],
              bank={"19A-A-Q3b": None})
