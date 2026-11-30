# -*- coding: utf-8 -*-
"""R01 · שלוש התכונות — video script (build: tools/video/vid.py R01).

Source: courses/relations/C01.js (lesson + goal). Exam anchor: 18A-B-Q2b (is the union of two transitive relations
transitive? refute), an open question no guided quiz uses. Chosen instead of the plan's 22A-B-Q3c, whose proof
(reflexive + symmetric + antisymmetric => the identity) is the reasoning of the C06 quiz "equivalence and partial
order on 6 elements" and needs antisymmetry, which this level does not teach yet.
Not used on purpose: every relation of the C01 quiz (all on {1,2,3}: {(1,1),(2,2),(1,2),(2,1)}, diag+(1,2),
diag+(1,2),(2,1),(2,3),(3,2), diag+(2,3),(3,2), and the closure of {(1,2),(2,1)}), the C06 union-of-equivalences
counterexample, and the boss items. Our examples live on {1,2,3,4}; the broken chain of example 2 is 1->3->4, not the
quiz's 1->2->3.
Worked examples (new): R = diag + (1,3),(3,1),(2,4) (reflexive, transitive, not symmetric); S = (1,3),(3,1),(3,4),(4,3)
and the six pairs it lacks to be an equivalence. Every verdict is computed by brute force below.
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_relations as w

A = [1, 2, 3, 4]
DIAG = {(a, a) for a in A}

# ---------------------------------------------------------------- example 1 (verified)
R = DIAG | {(1, 3), (3, 1), (2, 4)}
assert len(R) == 7
assert w.refl(R, A) and not w.sym(R) and w.trans(R)
assert (2, 4) in R and (4, 2) not in R and (1, 3) in R and (3, 1) in R
assert [(a, b) for a, b in R if (b, a) not in R] == [(2, 4)]          # the only pair without its mirror
assert w.broken_chains(R) == []
assert (1, 1) in R and (3, 3) in R                                    # the two chains 1->3->1 and 3->1->3 close

# ---------------------------------------------------------------- example 2 (verified)
S = {(1, 3), (3, 1), (3, 4), (4, 3)}
assert w.sym(S) and not w.refl(S, A) and not w.trans(S)
assert not any((a, a) in S for a in A)                                # no loop at all
assert {(a, c) for a, b, c in w.broken_chains(S)} == {(1, 1), (3, 3), (4, 4), (1, 4), (4, 1)}
CL = w.closure(S, A)
ADD = CL - S
assert ADD == DIAG | {(1, 4), (4, 1)} and len(ADD) == 6 and len(CL) == 10
assert CL == w.rel_of([[1, 3, 4], [2]]) and w.equiv(CL, A)
# every equivalence relation on A that contains S contains all six added pairs (so none of them can be skipped)
sup = [w.rel_of(p) for p in w.partitions(A) if S <= w.rel_of(p)]
assert sup and all(CL <= E for E in sup) and min(len(E) for E in sup) == 10

# ---------------------------------------------------------------- exam 18A-B-Q2b (verified)
Q = BANK["18A-B-Q2b"]
assert r"R_2\cup R_1" in Q["question"] and "טרנזיטיב" in Q["question"] and Q.get("correctId") is None
assert r"R_1=\{(1,2)\}" in Q["solution"] and r"R_2=\{(2,1)\}" in Q["solution"]
A2 = [1, 2]
R1, R2 = {(1, 2)}, {(2, 1)}
assert w.trans(R1) and w.trans(R2)
assert not any(b == c for a, b in R1 for c, d in R1) and not any(b == c for a, b in R2 for c, d in R2)  # no chain
U = R1 | R2
assert not w.trans(U) and (1, 2, 1) in w.broken_chains(U) and (1, 1) not in U
# a "proof by one example" that the bank warns about: two transitive relations whose union happens to be transitive
assert w.trans({(1, 2)} | {(1, 1)}) and w.trans({(1, 2)}) and w.trans({(1, 1)})

# ---------------------------------------------------------------- figures
SQ = {1: (150, 150), 2: (410, 150), 3: (150, 410), 4: (410, 410)}
M0 = w.matrix("m0", A, on=R, cell=78)
G0 = w.digraph("g0", A, on=R, pos=SQ, w=560, h=560)
M1 = w.matrix("m1", A, on=R, cell=78)
G1 = w.digraph("g1", A, on=R, pos=SQ, w=560, h=560)
G2 = w.digraph("g2", A, on=S, extra=ADD, miss=DIAG | {(1, 4), (4, 1)}, pos=SQ, w=560, h=560)

P2 = {1: (150, 120), 2: (330, 120)}
GA = w.digraph("ga", A2, on=R1, pos=P2, w=440, h=230)
GB = w.digraph("gb", A2, on=R2, pos=P2, w=440, h=230)
GU = w.digraph("gu", A2, on=U, miss={(1, 1)}, pos=P2, w=440, h=230)

R_TEX = r"R=\{(1,1),(2,2),(3,3),(4,4),(1,3),(3,1),(2,4)\}"
S_TEX = r"S=\{(1,3),(3,1),(3,4),(4,3)\}"

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>הוכיחו או הפריכו: אם <span class="nobr">$\\varnothing\\ne A$</span> '
        'ו-<span class="nobr">$R_1,R_2\\subseteq A\\times A$</span> יחסים טרנזיטיביים, אז גם '
        '<span class="nobr">$R_1\\cup R_2$</span> טרנזיטיבי.</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד לבדוק שלוש תכונות של יחס: רפלקסיביות, סימטריה וטרנזיטיביות."),
    P("נראה איך מזהים כל אחת מהן בטבלה ובגרף, ואיך מפריכים תכונה עם דוגמה נגדית אחת."),
    P("ובסוף נפתור שאלה אמיתית ממבחן.", hold=0.4),
], stage='<div class="kicker">R01 · יחסי שקילות וסדר</div><h1>שלוש התכונות</h1>'
         '<p>רפלקסיבי, סימטרי וטרנזיטיבי: איך בודקים כל אחת על יחס קטן, ומתי יש לנו יחס שקילות.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("יחס על קבוצה $A$ הוא אוסף של זוגות סדורים מתוך $A\\times A$.", do=show("i-c1"),
      say="יחס על קבוצה אֵיי הוא אוסף של זוגות סדורים מתוך אֵיי כפול אֵיי."),
    P("כותבים $aRb$ כשהזוג $(a,b)$ שייך ליחס.",
      say="כותבים אֵיי אָר בִּי, כשהזוג אֵיי בִּי שייך ליחס."),
    P("אפשר לצייר יחס כטבלה: שורה $x$, עמודה $y$, ונקודה בכל משבצת שהזוג שלה ביחס.", do=show("i-m"),
      say="אפשר לצייר יחס כטבלה: שורה אִקְס, עמודה וַואי, ונקודה בכל משבצת שהזוג שלה ביחס."),
    P("או כגרף: חץ מ-$x$ ל-$y$ לכל זוג, ולולאה לכל זוג של איבר עם עצמו.", do=show("i-g"),
      say="או כגרף: חץ מאִקְס לוַואי לכל זוג, ולולאה לכל זוג של איבר עם עצמו."),
    P("**רפלקסיבי**: כל איבר של $A$ קשור לעצמו. בטבלה האלכסון מלא, ובגרף יש לולאה בכל צומת.",
      do=show("i-c2", "m0-diag"),
      say="רפלקסיבי: כל איבר של אֵיי קשור לעצמו. בטבלה האלכסון מלא, ובגרף יש לולאה בכל צומת."),
    P("**סימטרי**: אם $(a,b)$ ביחס, גם $(b,a)$ ביחס. כל חץ בא עם חץ חוזר.", do=show("i-c3") + hide("m0-diag"),
      say="סימטרי: אם הזוג אֵיי בִּי ביחס, גם הזוג בִּי אֵיי ביחס. כל חץ בא עם חץ חוזר."),
    P("**טרנזיטיבי**: אם $(a,b)$ ו-$(b,c)$ ביחס, גם $(a,c)$ ביחס. לכל שני חיצים רצופים יש קיצור ישיר.",
      do=show("i-c4"),
      say="טרנזיטיבי: אם אֵיי בִּי וגם בִּי סִי ביחס, אז גם אֵיי סִי ביחס. לכל שני חיצים רצופים יש קיצור ישיר."),
    P("ויחס שמקיים את שלוש התכונות נקרא **יחס שקילות**.", do=show("i-c5"), hold=0.4),
], stage=f'<div class="rl-row"><div id="i-m" class="h">{M0}</div><div id="i-g" class="h">{G0}</div></div>',
   panel=st.card("i-c1", "plain", "יחס על $A$: קבוצה של זוגות מתוך $A\\times A$")
         + st.card("i-c2", "rule", "🔑 <b>רפלקסיבי</b>: $(a,a)\\in R$ לכל $a\\in A$")
         + st.card("i-c3", "rule", "🔑 <b>סימטרי</b>: $(a,b)\\in R\\Rightarrow(b,a)\\in R$")
         + st.card("i-c4", "rule", "🔑 <b>טרנזיטיבי</b>: $(a,b),(b,c)\\in R\\Rightarrow(a,c)\\in R$")
         + st.card("i-c5", "ex", "שלושתן יחד: <b>יחס שקילות</b>"))

ex1 = Scene("ex1", "דוגמה", [
    P("דוגמה: על $A=\\{1,2,3,4\\}$ נתון יחס $R$ עם שבעה זוגות.", do=show("x-stem"),
      say="דוגמה: על הקבוצה אחת, שתיים, שלוש, ארבע, נתון יחס אָר עם שבעה זוגות."),
    P("רפלקסיביות: בודקים את האלכסון. ארבעת הזוגות של איבר עם עצמו נמצאים, ולכן $R$ רפלקסיבי.",
      do=show("m1-diag", "x-r"),
      say="רפלקסיביות: בודקים את האלכסון. ארבעת הזוגות של איבר עם עצמו נמצאים, ולכן אָר רפלקסיבי."),
    P("סימטריה: לכל נקודה מחוץ לאלכסון מחפשים את בת הזוג שלה, בצד השני של האלכסון.", do=hide("m1-diag")),
    P("$(1,3)$ ו-$(3,1)$ שניהם ביחס. אבל $(2,4)$ ביחס, ו-$(4,2)$ חסר.",
      do=show("m1-h-1-3", "m1-h-3-1", "m1-h-2-4", "m1-x-4-2", "g1-eh-2-4"),
      say="אחת שלוש ושלוש אחת שניהם ביחס. אבל שתיים ארבע ביחס, וארבע שתיים חסר."),
    P("דוגמה נגדית אחת מספיקה: $R$ אינו סימטרי.", do=show("x-s"),
      say="דוגמה נגדית אחת מספיקה: אָר אינו סימטרי."),
    P("טרנזיטיביות: עוברים על שרשראות. $(1,3)$ ואחריו $(3,1)$ דורשים את $(1,1)$, והוא קיים.",
      do=hide("m1-h-1-3", "m1-h-3-1", "m1-h-2-4", "m1-x-4-2", "g1-eh-2-4") + show("g1-eh-1-3", "g1-eh-3-1", "m1-h-1-1"),
      say="טרנזיטיביות: עוברים על שרשראות. אחת שלוש ואחריו שלוש אחת דורשים את אחת אחת, והוא קיים."),
    P("$(3,1)$ ואחריו $(1,3)$ דורשים את $(3,3)$, גם הוא קיים. ושרשרת שעוברת בלולאה לא דורשת זוג חדש.",
      do=hide("m1-h-1-1") + show("m1-h-3-3"),
      say="שלוש אחת ואחריו אחת שלוש דורשים את שלוש שלוש, גם הוא קיים. ושרשרת שעוברת בלולאה לא דורשת זוג חדש."),
    P("אין שרשרת שבורה, ולכן $R$ טרנזיטיבי. אבל בלי סימטריה, $R$ אינו יחס שקילות.",
      do=hide("m1-h-3-3", "g1-eh-1-3", "g1-eh-3-1") + show("x-t", "x-v"),
      say="אין שרשרת שבורה, ולכן אָר טרנזיטיבי. אבל בלי סימטריה, אָר אינו יחס שקילות.", hold=0.4),
], stage=f'<div class="rl-col"><div id="x-stem" class="rl-big h">${R_TEX}$</div><div class="rl-row">{M1}{G1}</div></div>',
   panel=st.card("x-r", "rule", "✓ רפלקסיבי: האלכסון מלא")
         + st.card("x-s", "trap", "✗ לא סימטרי: $(2,4)\\in R$ אבל $(4,2)\\notin R$")
         + st.card("x-t", "rule", "✓ טרנזיטיבי: כל שרשרת נסגרת")
         + st.card("x-v", "ex", "לכן $R$ <b>אינו</b> יחס שקילות"))

ex2 = Scene("ex2", "מה חסר", [
    P("עכשיו יחס אחר, $S$, על אותה קבוצה. אילו זוגות חסרים לו כדי להיות יחס שקילות?", do=show("y-stem"),
      say="עכשיו יחס אחר, אֶס, על אותה קבוצה. אילו זוגות חסרים לו כדי להיות יחס שקילות?"),
    P("סימטריה כבר יש: כל חץ בא עם חץ חוזר.", do=show("y-c1")),
    P("רפלקסיביות אין: אין אף לולאה. להפרכה מספיק איבר אחד בלי לולאה, וכאן חסרות ארבע.",
      do=show("g2-m-1-1", "g2-m-2-2", "g2-m-3-3", "g2-m-4-4")),
    P("טרנזיטיביות: יש מסלול מאחת לשלוש ומשלוש לארבע, אבל אין חץ ישיר מאחת לארבע. השרשרת שבורה.",
      do=show("g2-eh-1-3", "g2-eh-3-4", "g2-m-1-4", "y-c2")),
    P("ובכיוון ההפוך, ארבע לשלוש ושלוש לאחת דורשים גם את החץ מארבע לאחת.",
      do=hide("g2-eh-1-3", "g2-eh-3-4") + show("g2-eh-4-3", "g2-eh-3-1", "g2-m-4-1")),
    P("נוסיף שישה זוגות: ארבע לולאות, ואת $(1,4)$ ו-$(4,1)$. כל אחד מהם מתחייב, ואי אפשר לוותר עליו.",
      do=hide("g2-eh-4-3", "g2-eh-3-1", "g2-m-1-1", "g2-m-2-2", "g2-m-3-3", "g2-m-4-4", "g2-m-1-4", "g2-m-4-1")
         + show("g2-e-1-1", "g2-e-2-2", "g2-e-3-3", "g2-e-4-4", "g2-e-1-4", "g2-e-4-1", "y-c3"),
      say="נוסיף שישה זוגות: ארבע לולאות, ואת אחת ארבע וארבע אחת. כל אחד מהם מתחייב, ואי אפשר לוותר עליו."),
    P("עכשיו אחת, שלוש וארבע קשורים כולם זה לזה, ושתיים קשור רק לעצמו. יש לנו יחס שקילות עם עשרה זוגות.",
      do=show("y-c4"), hold=0.4),
], stage=f'<div class="rl-col"><div id="y-stem" class="rl-big h">${S_TEX}$</div>{G2}</div>',
   panel=st.card("y-c1", "rule", "✓ סימטרי")
         + st.card("y-c2", "trap", "✗ לא רפלקסיבי, ✗ לא טרנזיטיבי: $(1,3),(3,4)\\in S$ אבל $(1,4)\\notin S$")
         + st.card("y-c3", "rule", "🔑 מוסיפים: $(1,1),(2,2),(3,3),(4,4),(1,4),(4,1)$")
         + st.card("y-c4", "ex", "התוצאה: יחס שקילות, $10$ זוגות"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: אם שני יחסים הם טרנזיטיביים, האם גם האיחוד שלהם טרנזיטיבי?"),
    P("באיחוד יכולה להיווצר שרשרת חדשה: זוג מהיחס הראשון, ואחריו זוג מהיחס השני. אף אחד מהם לא חייב לסגור אותה."),
    P("אז מחפשים דוגמה נגדית קטנה: $A=\\{1,2\\}$, ביחס הראשון רק $(1,2)$, ובשני רק $(2,1)$.",
      do=show("e-a", "e-b"),
      say="אז מחפשים דוגמה נגדית קטנה: הקבוצה אחת, שתיים. ביחס הראשון רק אחת שתיים, ובשני רק שתיים אחת."),
    P("האם היחס הראשון טרנזיטיבי? שרשרת צריכה זוג שמתחיל בשתיים, ואין כזה. אין שרשרת, ולכן אין מה שייכשל.",
      do=show("e-c1")),
    P("ובאותו אופן גם היחס השני: אין בו זוג שמתחיל באחת. שניהם טרנזיטיביים."),
    P("אבל באיחוד יש שרשרת: $(1,2)$ ואחריו $(2,1)$. היא דורשת את $(1,1)$, והוא לא שם.",
      do=show("e-u", "gu-eh-1-2", "gu-eh-2-1", "gu-m-1-1"),
      say="אבל באיחוד יש שרשרת: אחת שתיים ואחריו שתיים אחת. היא דורשת את אחת אחת, והוא לא שם."),
    P("לכן האיחוד אינו טרנזיטיבי, והטענה **לא נכונה**.", do=show("e-c2"), hold=0.3),
    P("מלכודת ראשונה: למצוא שני יחסים שהאיחוד שלהם במקרה כן טרנזיטיבי, ולהסיק שהטענה נכונה. דוגמה לא מוכיחה טענה כללית.",
      do=show("e-t1")),
    P("ומלכודת שנייה: לשכוח לבדוק ששני היחסים שבדוגמה טרנזיטיביים בעצמם. בלי זה אין דוגמה נגדית.",
      do=show("e-t2"), hold=0.5),
], stage=('<div class="rl-col" style="gap:14px"><div class="rl-row">'
          f'<div id="e-a" class="rl-col h" style="gap:4px"><div class="rl-cap">$R_1$</div>{GA}</div>'
          f'<div id="e-b" class="rl-col h" style="gap:4px"><div class="rl-cap">$R_2$</div>{GB}</div></div>'
          f'<div id="e-u" class="rl-col h" style="gap:4px"><div class="rl-cap">$R_1\\cup R_2$</div>{GU}</div></div>'),
   panel=STEM
         + st.card("e-c1", "rule", "✓ $R_1$, $R_2$ טרנזיטיביים: אין בהם שרשרת")
         + st.card("e-c2", "ex", "✗ $(1,2),(2,1)\\in R_1\\cup R_2$ אבל $(1,1)\\notin R_1\\cup R_2$")
         + st.card("e-t1", "trap", "⚠️ דוגמה שבה זה עובד אינה הוכחה")
         + st.card("e-t2", "trap", "⚠️ בודקים שהיחסים בדוגמה עומדים בהנחות"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: רפלקסיבי, כל האלכסון מלא. סימטרי, לכל זוג גם ההפוך שלו.", do=show("r-1")),
    P("טרנזיטיבי: כל שרשרת של שני זוגות נסגרת בזוג הישיר.", do=show("r-2")),
    P("כדי להפריך מספיקה דוגמה נגדית אחת: איבר בלי לולאה, זוג בלי ההפוך שלו, או שרשרת שבורה.", do=show("r-3")),
    P("ושלוש התכונות יחד הן יחס שקילות. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage=f'<div class="rl-row">{w.matrix("rc", A, on=CL, cell=84)}</div>',
   panel=st.card("r-1", "rule", "🔑 רפלקסיבי: אלכסון מלא. סימטרי: זוג וההפוך שלו")
         + st.card("r-2", "rule", "🔑 טרנזיטיבי: $(a,b),(b,c)\\Rightarrow(a,c)$")
         + st.card("r-3", "trap", "⚠️ להפרכה: דוגמה נגדית אחת, קונקרטית")
         + st.card("r-4", "ex", "שלושתן יחד: יחס שקילות"))

VIDEO = Video("R01", "relations", "שלוש התכונות", [title, idea, ex1, ex2, exam, recap],
              bank={"18A-B-Q2b": None})
