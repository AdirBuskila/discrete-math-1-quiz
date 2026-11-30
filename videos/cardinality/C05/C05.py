# -*- coding: utf-8 -*-
"""C05 · האלכסון של קנטור ומשפט קנטור — video script (build: tools/video/vid.py C05).

Source: courses/cardinality/C05.js (lesson + goal). Exam anchor: original בסגנון מבחן (bank={}): (a) refute |Q×Q| = |(0,1)|;
(b) f(n)={k : k<n} from N to P(N): the diagonal set D and why it is not in the image. The only bank item on this topic that
no quiz uses is covered by the quizzes (18B-A-Q1b is a C05 quiz item), so none is solved here.
Not used on purpose: the digits 3,7,1 with the 5/4 rule (C05-Q1), A={1,2,3} with f(1)={1,2}, f(2)=∅, f(3)={1,3} (C05-Q2),
|Q∩[0,1]| vs |[0,1]| (C05-Q4), |Q∩(-1,1)| vs |R| (boss/lesson), the claim "|P(N)|=|N| since both are infinite" in the quiz's words.
Worked examples (new): seven real numbers (pi-3, e-2, sqrt2-1, 1/7, 1/3, ln2, sqrt3-1), the rule 1->2 else 1; A={1,2,3,4} with
f(1)={2,3}, f(2)={1,2,4}, f(3)=∅, f(4)={1,4}, D={1,3}; |N×N| vs |P(N)| (countable against uncountable).
Every digit, every set and every verdict is computed or asserted.
"""
from itertools import product
from mpmath import mp, mpf, pi, e, sqrt, log, floor
from vid import P, Scene, Video, show, hide
import stage as st
import w_cardinality as w

mp.dps = 40

# ---------------------------------------------------------------- numbers (verified)
NUMS = [("\\pi-3", pi - 3), ("e-2", e - 2), ("\\sqrt2-1", sqrt(2) - 1), ("\\tfrac17", mpf(1) / 7),
        ("\\tfrac13", mpf(1) / 3), ("\\ln2", log(2)), ("\\sqrt3-1", sqrt(3) - 1)]
ND = 7                                                            # digits shown per number
DIG = []
for _, v in NUMS:
    s = mp.nstr(v, 20, strip_zeros=False)[2:2 + ND]
    DIG.append([int(c) for c in s])
assert DIG[0] == [1, 4, 1, 5, 9, 2, 6]                            # 0.1415926...
assert DIG[1] == [7, 1, 8, 2, 8, 1, 8]                            # 0.7182818...
assert DIG[2] == [4, 1, 4, 2, 1, 3, 5]                            # 0.4142135...
assert DIG[3] == [1, 4, 2, 8, 5, 7, 1]                            # 0.1428571...
assert DIG[4] == [3, 3, 3, 3, 3, 3, 3]
assert DIG[5] == [6, 9, 3, 1, 4, 7, 1]                            # 0.6931471...
assert DIG[6] == [7, 3, 2, 0, 5, 0, 8]                            # 0.7320508...
DG = [DIG[i][i] for i in range(7)]
assert DG == [1, 1, 4, 8, 3, 7, 8]
rule = lambda d: 2 if d == 1 else 1                               # never 0 or 9
Y = [rule(d) for d in DG]
assert Y == [2, 2, 1, 1, 1, 1, 1]
assert all(Y[i] != DIG[i][i] and Y[i] not in (0, 9) for i in range(7))      # y differs from x_n in digit n

# Cantor's theorem on A = {1,2,3,4}
A4 = [1, 2, 3, 4]
FS = {1: {2, 3}, 2: {1, 2, 4}, 3: set(), 4: {1, 4}}
MEM = [[1 if a in FS[r] else 0 for a in A4] for r in A4]
assert MEM == [[0, 1, 1, 0], [1, 1, 0, 1], [0, 0, 0, 0], [1, 0, 0, 1]]
DSET = {a for a in A4 if a not in FS[a]}
assert DSET == {1, 3}
assert all(DSET != FS[a] for a in A4)                             # D is not in the image
assert [1 if a in DSET else 0 for a in A4] == [1 - MEM[i][i] for i in range(4)]     # D = the flipped diagonal
# |P(A)| > |A| for a finite A: 16 > 4, and the singletons give an injection A -> P(A)
assert 2 ** len(A4) == 16 and len({frozenset({a}) for a in A4}) == 4

# exam (b): f(n) = {k : k < n}
fn = lambda n: set(range(n))
assert all(n not in fn(n) for n in range(200))                    # so D = {n : n not in f(n)} = N (checked on 0..199)
assert all(len(fn(m)) == m for m in range(200))                   # every f(m) is finite, N is not

# ---------------------------------------------------------------- figures
rows = [(f"$x_{i}=0.$", [str(d) for d in DIG[i]]) for i in range(len(NUMS))]
DEC = w.diag("dc", rows, list(range(7)), ("$y=0.$", [str(d) for d in Y]), label_w=200)
def _lab(a):
    if not FS[a]:
        return r"$f(%d)=\varnothing$" % a
    return r"$f(%d)=\{%s\}$" % (a, ",".join(map(str, sorted(FS[a]))))


mrows = [(_lab(a), ["∈" if v else "∉" for v in MEM[i]]) for i, a in enumerate(A4)]
MAT = w.diag("dp", mrows, list(range(4)), ("$D=$", ["∈" if (a in DSET) else "∉" for a in A4]),
             head=[f"${a}$" for a in A4], label_w=330, cell=84)

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נראה אחד הטיעונים היפים במתמטיקה: האלכסון של קנטור."),
    P("בעזרתו נוכיח שהממשיים אינם בני מנייה, ושלכל קבוצה יש יותר תת-קבוצות מאיברים."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">C05 · עוצמות</div><h1>האלכסון של קנטור ומשפט קנטור</h1>'
         '<p>למה יש אינסוף שגדול מאינסוף אחר.</p>', layout="title")

diagS = Scene("diag", "האלכסון", [
    P("בשלב הקודם ראינו הרבה קבוצות בעוצמת הרצף. עכשיו נראה שהרצף באמת גדול מאלף אפס.",
      say="בשלב הקודם ראינו הרבה קבוצות בעוצמת הרצף. עכשיו נראה שהרצף באמת גדול מאָלֶף אֶפֶס."),
    P("נניח בשלילה שאפשר לסדר את כל המספרים בקטע $(0,1)$ ברשימה אחת: $x_0,x_1,x_2$, וכן הלאה.",
      say="נניח בשלילה שאפשר לסדר את כל המספרים בקטע הפתוח מאפס עד אחת, ברשימה אחת: אִקְס אפס, אִקְס אחת, אִקְס שתיים, וכן הלאה.",
      do=show("d-c1")),
    P("כל מספר כתוב בפיתוח עשרוני. הנה תחילתה של רשימה כזו: פאי פחות שלוש, אי פחות שתיים, שורש שתיים פחות אחת, ועוד.",
      say="כל מספר כתוב בפיתוח עשרוני. הנה תחילתה של רשימה כזו: פִּי פחות שלוש, אֶה פחות שתיים, שורש שתיים פחות אחת, ועוד."),
    P("נבנה מספר $y$ שלא מופיע בשום מקום ברשימה.", do=show("dc-yl"),
      say="נבנה מספר וַואי שלא מופיע בשום מקום ברשימה."),
    P("הספרה הראשונה של $y$ תהיה שונה מהספרה הראשונה של $x_0$. הספרה הראשונה של $x_0$ היא אחת.",
      say="הספרה הראשונה של וַואי תהיה שונה מהספרה הראשונה של אִקְס אפס. הספרה הראשונה של אִקְס אפס היא אחת.",
      do=show("dc-g0")),
    P("הספרה השנייה של $y$ שונה מהספרה השנייה של $x_1$. וכן הלאה: הספרה ה-$n$ של $y$ שונה מהספרה ה-$n$ של $x_n$.",
      say="הספרה השנייה של וַואי שונה מהספרה השנייה של אִקְס אחת. וכן הלאה: הספרה במקום אֶן של וַואי שונה מהספרה במקום אֶן של אִקְס אֶן.",
      do=show("dc-g1", "dc-g2", "dc-g3", "dc-g4", "dc-g5", "dc-g6")),
    P("אלה הספרות שעל האלכסון, ומכאן השם. הכלל שלנו: אם הספרה האלכסונית היא אחת, כותבים שתיים. אחרת כותבים אחת.",
      do=show("dc-y0", "dc-y1", "dc-y2", "dc-y3", "dc-y4", "dc-y5", "dc-y6", "d-c2")),
    P("אף ספרה של $y$ אינה אפס או תשע, כי אז יהיו למספר שני פיתוחים, כמו $0.5$ ו-$0.4999\\dots$",
      say="אף ספרה של וַואי אינה אפס או תשע, כי אז יהיו למספר שני פיתוחים, כמו אפס נקודה חמש, ואפס נקודה ארבע תשע תשע תשע, בלי סוף.",
      do=show("d-t")),
    P("עכשיו: $y$ שונה מ-$x_n$ לכל $n$, כי הם נבדלים בספרה ה-$n$. לכן $y$ לא ברשימה.",
      say="עכשיו: וַואי שונה מאִקְס אֶן לכל אֶן, כי הם נבדלים בספרה במקום אֶן. לכן וַואי לא ברשימה.", do=show("d-c3")),
    P("אבל $y$ בקטע $(0,1)$, וזו סתירה להנחה שהרשימה כוללת את כולם.",
      say="אבל וַואי בקטע הפתוח מאפס עד אחת, וזו סתירה להנחה שהרשימה כוללת את כולם."),
    P("לכן $(0,1)$ אינה בת מנייה. והיא שווה בעוצמה ל-$\\mathbb{R}$, ולכן גם $\\mathbb{R}$ אינה בת מנייה: $\\aleph_0<\\mathfrak{c}$.",
      say="לכן הקטע הפתוח מאפס עד אחת אינו בן מנייה. והוא שווה בעוצמה לממשיים, ולכן גם הממשיים אינם בני מנייה: אָלֶף אֶפֶס קטן ממש מעוצמת הרצף.",
      do=show("d-c4"), hold=0.4),
], stage=f'<div class="cd-stack">{DEC}</div>',
   panel=st.card("d-c1", "plain", "רשימה של <b>כל</b> $(0,1)$ ? נניח בשלילה")
         + st.card("d-c2", "rule", "🔑 ספרה $n$ של $y$ ≠ ספרה $n$ של $x_n$")
         + st.card("d-t", "trap", "⚠️ בלי $0$ ו-$9$: אין פיתוח כפול")
         + st.card("d-c3", "plain", "$y\\ne x_n$ לכל $n$: סתירה")
         + st.card("d-c4", "ex", "$\\aleph_0<\\mathfrak{c}$"))

cantor = Scene("cantor", "משפט קנטור", [
    P("אותו רעיון עובד לכל קבוצה. משפט קנטור: לכל קבוצה $A$ מתקיים $|A|<|P(A)|$.",
      say="אותו רעיון עובד לכל קבוצה. משפט קנטור: לכל קבוצה אֵיי, עוצמת אֵיי קטנה ממש מעוצמת קבוצת החזקה שלה.",
      do=show("c-c1")),
    P("קודם, $|A|\\le|P(A)|$: הפונקציה שמתאימה לכל איבר את היחידון שלו היא חח״ע.",
      say="קודם, עוצמת אֵיי קטנה או שווה לעוצמת קבוצת החזקה: הפונקציה שמתאימה לכל איבר את היחידון שלו היא חד חד ערכית."),
    P("נשאר להראות שאין פונקציה על. ניקח פונקציה כלשהי $f$ מ-$A$ אל $P(A)$ ונראה על דוגמה.",
      say="נשאר להראות שאין פונקציה על. ניקח פונקציה כלשהי אֶף מאֵיי אל קבוצת החזקה, ונראה על דוגמה."),
    P("$A$ היא הקבוצה $\\{1,2,3,4\\}$. לכל איבר, הפונקציה נותנת תת-קבוצה. הטבלה אומרת מי שייך אליה.",
      say="אֵיי היא הקבוצה אחת, שתיים, שלוש, ארבע. לכל איבר, הפונקציה נותנת תת-קבוצה. הטבלה אומרת מי שייך אליה.",
      do=show("dp-g0")),
    P("נסתכל על האלכסון: האם $a$ שייך ל-$f(a)$? אחת לא, שתיים כן, שלוש לא, ארבע כן.",
      say="נסתכל על האלכסון: האם אֵיי שייך לאֶף של אֵיי? אחת לא, שתיים כן, שלוש לא, ארבע כן.",
      do=show("dp-g1", "dp-g2", "dp-g3")),
    P("נבנה את $D$: האיברים שאינם שייכים לתת-קבוצה שלהם. הופכים את האלכסון.",
      say="נבנה את דִּי: האיברים שאינם שייכים לתת-קבוצה שלהם. הופכים את האלכסון.",
      do=show("dp-yl", "dp-y0", "dp-y1", "dp-y2", "dp-y3", "c-c2")),
    P("$D$ הוא $\\{1,3\\}$. הוא שונה מ-$f(a)$ לכל $a$, כי הם נבדלים בדיוק באיבר $a$ עצמו.",
      say="דִּי הוא הקבוצה אחת, שלוש. הוא שונה מאֶף של אֵיי לכל אֵיי, כי הם נבדלים בדיוק באיבר אֵיי עצמו.",
      do=show("c-c3")),
    P("זה נכון לכל פונקציה $f$, גם על קבוצה אינסופית: $D$ לא בתמונה, ולכן $f$ לא על.",
      say="זה נכון לכל פונקציה אֶף, גם על קבוצה אינסופית: דִּי לא בתמונה, ולכן אֶף לא על.", do=show("c-c4")),
    P("הנה הסיבה בקיצור. אם $D=f(a_0)$, אז $a_0\\in D$ בדיוק כש-$a_0\\notin f(a_0)=D$. זו סתירה.",
      say="הנה הסיבה בקיצור. אם דִּי שווה לאֶף של אֵיי אפס, אז אֵיי אפס שייך לדִּי בדיוק כשהוא לא שייך לאֶף של אֵיי אפס, שהיא דִּי. זו סתירה.",
      do=show("c-t")),
    P("מכאן שרשרת: $\\aleph_0<|P(\\mathbb{N})|<|P(P(\\mathbb{N}))|$, וכן הלאה, כשהעוצמה של $P(\\mathbb{N})$ היא עוצמת הרצף.",
      say="מכאן שרשרת: אָלֶף אֶפֶס קטן מעוצמת קבוצת החזקה של הטבעיים, שקטנה מעוצמת קבוצת החזקה שלה, וכן הלאה. והעוצמה של קבוצת החזקה של הטבעיים היא עוצמת הרצף.",
      do=show("c-c5"), hold=0.4),
], stage=f'<div class="cd-stack" style="gap:24px">{MAT}'
         '<div id="c-d" class="cd-big h" style="font-size:38px">$D=\\{1,3\\}$</div></div>',
   panel=st.card("c-c1", "rule", "🔑 $|A|<|P(A)|$")
         + st.card("c-c2", "plain", "$D=\\{a\\mid a\\notin f(a)\\}$")
         + st.card("c-c3", "plain", "$D\\ne f(a)$: נבדלים ב-$a$")
         + st.card("c-c4", "ex", "$D$ לא בתמונה: אין $f$ על")
         + st.card("c-t", "trap", "⚠️ $D=f(a_0)$ ⟹ $a_0\\in D\\iff a_0\\notin D$")
         + st.card("c-c5", "plain", "$\\aleph_0<\\mathfrak{c}=|P(\\mathbb{N})|<\\dots$"))

refute = Scene("refute", "הפרכה", [
    P("עכשיו ננצל את זה להפרכות. נבדוק: האם $|\\mathbb{N}\\times\\mathbb{N}|=|P(\\mathbb{N})|$?",
      say="עכשיו ננצל את זה להפרכות. נבדוק: האם עוצמת מכפלת הטבעיים בטבעיים שווה לעוצמת קבוצת החזקה של הטבעיים?",
      do=show("f-1")),
    P("אגף שמאל בן מנייה, לפי האלכסונים שראינו בשלב הקודם.",
      say="אגף שמאל בן מנייה, לפי האלכסונים שראינו קודם.", do=show("f-2")),
    P("אגף ימין גדול מ-$\\aleph_0$, לפי משפט קנטור: $|\\mathbb{N}|<|P(\\mathbb{N})|$.",
      say="אגף ימין גדול מאָלֶף אֶפֶס, לפי משפט קנטור: עוצמת הטבעיים קטנה מעוצמת קבוצת החזקה שלהם.", do=show("f-3")),
    P("לכן הטענה שקרית. אי אפשר שקבוצה בת מנייה תהיה שווה בעוצמה לקבוצה שאינה בת מנייה.",
      do=show("f-4")),
    P("המלכודת: לטעון ״שתיהן אינסופיות, ולכן שוות״. אינסופיות לא אומרת אותה עוצמה.", do=show("f-t"), hold=0.4),
], stage='<div class="cd-stack" style="gap:26px">'
         '<div id="f-1" class="cd-big h" style="font-size:40px">$|\\mathbb{N}\\times\\mathbb{N}|\\overset{?}{=}|P(\\mathbb{N})|$</div>'
         '<div id="f-2" class="cd-chip h">$|\\mathbb{N}\\times\\mathbb{N}|=\\aleph_0$</div>'
         '<div id="f-3" class="cd-chip h">$|P(\\mathbb{N})|>\\aleph_0$</div>'
         '<div id="f-4" class="cd-chip bad h">שקר: לא שוות</div></div>',
   panel=st.card("f-t", "trap", "⚠️ ״שתיהן אינסופיות״ אינו נימוק לשוויון"))

# ---- exam style
EXS = ('<div class="cd-stack" style="gap:18px">'
       '<div id="e-1" class="cd-chip h" style="font-size:32px">$\\mathbb{Q}\\times\\mathbb{Q}$: בת מנייה, $\\aleph_0$</div>'
       '<div id="e-2" class="cd-chip h" style="font-size:32px">$(0,1)$: לא בת מנייה, $\\mathfrak{c}$</div>'
       '<div id="e-3" class="cd-chip bad h" style="font-size:32px">(א) שקר ✗</div>'
       '<div id="e-4" class="cd-big h" style="font-size:36px">$f(n)=\\{0,\\dots,n-1\\}$</div>'
       '<div id="e-5" class="cd-big h" style="font-size:36px">$n\\in f(n)\\iff n<n$: לעולם לא</div>'
       '<div id="e-6" class="cd-big h" style="font-size:36px">$D=\\mathbb{N}$, אבל $f(m)$ סופית</div>'
       '<div id="e-7" class="cd-chip ok h" style="font-size:32px">(ב) $D\\notin\\operatorname{Im}f$ ✓</div></div>')
STEM = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>(א) הוכיחו או הפריכו: $|\\mathbb{Q}\\times\\mathbb{Q}|=|(0,1)|$. '
        '(ב) $f:\\mathbb{N}\\to P(\\mathbb{N})$, $f(n)=\\{k\\in\\mathbb{N}\\mid k<n\\}$. מצאו את $D=\\{n\\mid n\\notin f(n)\\}$.</div>')
exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן, בשני חלקים. בחלק א׳: האם $|\\mathbb{Q}\\times\\mathbb{Q}|$ שווה ל-$|(0,1)|$?",
      say="שאלה בסגנון מבחן, בשני חלקים. בחלק אלף: האם עוצמת מכפלת הרציונליים ברציונליים שווה לעוצמת הקטע הפתוח מאפס עד אחת?"),
    P("הרציונליים בני מנייה, ולכן יש התאמה בין הטבעיים לרציונליים. מכפילים אותה בעצמה.",
      say="הרציונליים בני מנייה, ולכן יש התאמה בין הטבעיים לרציונליים. מפעילים אותה על שני הרכיבים של הזוג."),
    P("כך זוג של רציונליים מתאים לזוג של טבעיים. ולכן $\\mathbb{Q}\\times\\mathbb{Q}$ שווה בעוצמה ל-$\\mathbb{N}\\times\\mathbb{N}$, שבת מנייה.",
      say="כך זוג של רציונליים מתאים לזוג של טבעיים. ולכן מכפלת הרציונליים ברציונליים שווה בעוצמה למכפלת הטבעיים בטבעיים, שבת מנייה.",
      do=show("e-1")),
    P("מצד שני, $(0,1)$ אינה בת מנייה, לפי האלכסון של קנטור. העוצמה שלה היא עוצמת הרצף.",
      say="מצד שני, הקטע הפתוח מאפס עד אחת אינו בן מנייה, לפי האלכסון של קנטור. העוצמה שלו היא עוצמת הרצף.",
      do=show("e-2")),
    P("עוצמה בת מנייה אינה שווה לעוצמת הרצף, ולכן הטענה שקרית. לא מספיק לומר שהקבוצות צפופות או אינסופיות.",
      do=show("e-3", "x-t1")),
    P("חלק ב׳. $f(n)$ היא הקבוצה של כל המספרים שקטנים מ-$n$: אפס עד $n$ פחות אחת.",
      say="חלק בית. אֶף של אֶן היא הקבוצה של כל המספרים שקטנים מאֶן: מאפס עד אֶן פחות אחת.", do=show("e-4")),
    P("האם $n$ שייך ל-$f(n)$? רק אם $n$ קטן מ-$n$, וזה אף פעם לא קורה.",
      say="האם אֶן שייך לאֶף של אֶן? רק אם אֶן קטן מאֶן, וזה אף פעם לא קורה.", do=show("e-5")),
    P("לכן כל $n$ שייך ל-$D$. כלומר $D$ היא כל הטבעיים.",
      say="לכן כל אֶן שייך לדִּי. כלומר דִּי היא כל הטבעיים.", do=show("e-6")),
    P("והוא לא בתמונה של $f$: כל $f(m)$ סופית, ו-$\\mathbb{N}$ אינסופית. בדיוק כמו שמשפט קנטור מבטיח.",
      say="והוא לא בתמונה של אֶף: כל אֶף של אֶם היא קבוצה סופית, והטבעיים אינסופיים. בדיוק כמו שמשפט קנטור מבטיח.",
      do=show("e-7", "x-t2"), hold=0.5),
], stage=EXS, panel=STEM
        + st.card("x-t1", "trap", "⚠️ אינסופית וצפופה: לא אומר אותה עוצמה")
        + st.card("x-t2", "plain", "$D$ נקבעת לפי הכלל, לא נבחרת"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: האלכסון של קנטור בונה מספר שנבדל מכל מספר ברשימה, בספרה אחת בכל מקום.", do=show("r-1")),
    P("לכן הממשיים אינם בני מנייה, ו-$\\aleph_0<\\mathfrak{c}$.",
      say="לכן הממשיים אינם בני מנייה, ואָלֶף אֶפֶס קטן ממש מעוצמת הרצף.", do=show("r-2")),
    P("משפט קנטור: $|A|<|P(A)|$ לכל קבוצה, והקבוצה $D$ היא זו שחסרה בתמונה.",
      say="משפט קנטור: עוצמת אֵיי קטנה מעוצמת קבוצת החזקה שלה, לכל קבוצה. והקבוצה דִּי היא זו שחסרה בתמונה.", do=show("r-3")),
    P("ובהפרכה: בת מנייה מול רצף אף פעם לא שוות. נתראה בבוס.", do=show("r-4"), hold=0.6),
], stage='<div class="cd-stack"><div class="cd-big">$\\aleph_0<\\mathfrak{c}=|P(\\mathbb{N})|$</div></div>',
   panel=st.card("r-1", "rule", "🔑 האלכסון: ספרה $n$ שונה בכל מקום")
         + st.card("r-2", "plain", "$\\mathbb{R}$ לא בת מנייה")
         + st.card("r-3", "rule", "🔑 $|A|<|P(A)|$ דרך $D$")
         + st.card("r-4", "trap", "⚠️ בת מנייה ≠ רצף"))

VIDEO = Video("C05", "cardinality", "האלכסון של קנטור ומשפט קנטור",
              [title, diagS, cantor, refute, exam, recap], bank={})
