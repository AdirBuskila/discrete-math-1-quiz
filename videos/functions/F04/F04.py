# -*- coding: utf-8 -*-
"""F04 · פונקציה הפיכה והפונקציה ההפוכה — video script (build: tools/video/vid.py F04).

Source: courses/functions/C04.js (lesson + goal). Exam anchor: 19A-B-Q1e (define "onto", then count the onto functions
{1,2,3} -> {1,2,3}: equal finite sets, so onto = injective = invertible, 3! = 6). No guided quiz uses this id.
Not used on purpose: the C04 quiz items ((x-4)/2, x+3 / 3x / x^2 / (x,x), lcm(2,k) on {1,3,4,5,9}, {1,2,3} -> {a,b,c} with
f(1)=b), the lesson example 3x-6 and the 2x trap, the boss items 25A-A-Q1c (lcm(3,k)) and 22A-B-Q3b (k^2 mod 6 + lcm), and
19S-A-Q1e (onto with f({1,2}) = {1,2}), which the boss video F08 solves.
Worked examples (new): f(x) = (2x+3)/5 on R and its inverse (5y-3)/2 with both compositions checked; k^2 mod 11 on
k = 1..10 (every value twice), a domain {1..5} that makes it invertible and f^-1 on the image {1,3,4,5,9}; n+2 on N -> N
(injective, not onto, no inverse); onto = injective = invertible for equal finite sets.
Everything below is computed or checked by brute force / sympy.
"""
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_functions as w
import w_induction as wi

# ---------------------------------------------------------------- picture: a bijection and its inverse (verified)
A4, B4 = [1, 2, 3, 4], ["a", "b", "c", "d"]
F4 = {1: "c", 2: "a", 3: "d", 4: "b"}
assert w.bijective(F4, B4)
FINV = w.inverse(F4)
assert FINV == {"c": 1, "a": 2, "d": 3, "b": 4} and all(FINV[F4[x]] == x for x in A4) and all(F4[FINV[y]] == y for y in B4)

# ---------------------------------------------------------------- f(x) = (2x+3)/5 and f^-1(y) = (5y-3)/2
x, y = sp.symbols("x y")
f = (2 * x + 3) / 5
sol = sp.solve(sp.Eq(y, f), x)
assert sol == [(5 * y - 3) / 2]
finv = lambda t: (5 * t - 3) / 2
assert sp.simplify(f.subs(x, finv(y)) - y) == 0 and sp.simplify(finv(f) - x) == 0
# the wrong "inverse" that only undoes one operation
assert sp.simplify(f.subs(x, (y - 3) / 2) - y) != 0

# ---------------------------------------------------------------- k^2 mod 11 on k = 1..10: every value twice
K = {k: k * k % 11 for k in range(1, 11)}
assert [K[k] for k in range(1, 11)] == [1, 4, 9, 5, 3, 3, 5, 9, 4, 1]
assert not w.injective(K) and all(K[k] == K[11 - k] for k in range(1, 11))
KD = {k: K[k] for k in range(1, 6)}
assert w.injective(KD) and w.image(KD) == {1, 3, 4, 5, 9}
KINV = w.inverse(KD)
assert KINV == {1: 1, 4: 2, 9: 3, 5: 4, 3: 5} and KINV[5] == 4

# ---------------------------------------------------------------- n + 2 on N -> N: injective, not onto, no inverse
NN = range(0, 100)
assert len({n + 2 for n in NN}) == 100 and 0 not in {n + 2 for n in NN} and 1 not in {n + 2 for n in NN}

# ---------------------------------------------------------------- equal finite sets: onto <=> injective <=> invertible
for n in (1, 2, 3, 4):
    S = list(range(1, n + 1))
    for g in w.functions(S, S):
        assert w.injective(g) == w.surjective(g, S) == w.bijective(g, S)

# ---------------------------------------------------------------- exam 19A-B-Q1e: onto functions {1,2,3} -> {1,2,3}
Q = BANK["19A-B-Q1e"]
S3 = [1, 2, 3]
ONTO = [g for g in w.functions(S3, S3) if w.surjective(g, S3)]
assert len(ONTO) == 6 and all(w.injective(g) for g in ONTO) and len(list(w.functions(S3, S3))) == 27
assert w.onto_count(3, 3) == 6

# ---------------------------------------------------------------- figures
MF = w.mapping("mf", A4, B4, sorted(F4.items()), w=520, step=70)
MI = w.mapping("mi", B4, A4, sorted(FINV.items(), key=lambda kv: kv[0]), w=520, step=70, names=("B", "A"))
SWAP = ('<div class="swap" style="--swap-h:380px">'
        f'<div id="sw1" class="h">{MF}</div><div id="sw2" class="h">{MI}</div></div>')
FORM = wi.lines("fm", [("1", "כותבים", "y=\\dfrac{2x+3}{5}"), ("2", "מכפילים ב-$5$", "5y=2x+3"),
                       ("3", "מבודדים $x$", "x=\\dfrac{5y-3}{2}"),
                       ("4", "ההפוכה", "f^{-1}(y)=\\dfrac{5y-3}{2}")])
CHK = wi.lines("ck", [("1", "בדיקה", "f\\left(f^{-1}(y)\\right)=\\dfrac{2\\cdot\\frac{5y-3}{2}+3}{5}=\\dfrac{5y}{5}=y"),
                      ("2", "וגם", "f^{-1}(f(x))=\\dfrac{5\\cdot\\frac{2x+3}{5}-3}{2}=x")])
TAB = w.vtable("kt", ["$k$", "$k^2\\bmod11$"], [(f"${k}$", f"${K[k]}$") for k in range(1, 11)])
MK = w.mapping("mk", list(range(1, 6)), [1, 3, 4, 5, 9], sorted(KD.items()), w=520, step=70)
MKI = w.mapping("mki", [1, 3, 4, 5, 9], list(range(1, 6)), sorted(KINV.items()), w=520, step=70, names=("B", "A"))
SW2 = ('<div class="swap" style="--swap-h:670px">'
       f'<div id="s1" class="h">{TAB}</div><div id="s2" class="h">{MK}</div><div id="s3" class="h">{MKI}</div></div>')
NT = wi.lines("nt", [("1", "הפונקציה", "f(n)=n+2,\\quad f:\\mathbb{N}\\to\\mathbb{N}"),
                     ("2", "חח\"ע", "n_1+2=n_2+2\\ \\Rightarrow\\ n_1=n_2"),
                     ("3", "לא על", "f(n)=0\\ \\Rightarrow\\ n=-2\\notin\\mathbb{N}"),
                     ("4", "לכן", "f^{-1}(0)=\\,?")])

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד מתי פונקציה היא הפיכה."),
    P("נראה איך מוצאים את הפונקציה ההפוכה, איך בוחרים תחום וטווח שהופכים פונקציה סופית להפיכה."),
    P("ובסוף נפתור שאלה ממבחן.", hold=0.4),
], stage='<div class="kicker">F04 · פונקציות</div><h1>פונקציה הפיכה והפונקציה ההפוכה</h1>'
         '<p>לזהות פונקציה הפיכה, למצוא את ההפוכה שלה, ולבחור תחום וטווח שהופכים פונקציה סופית להפיכה.</p>',
    layout="title")

idea = Scene("idea", "הרעיון", [
    P("פונקציה **הפיכה** אם היא חד-חד-ערכית וגם על.", do=show("sw1", "i-c1")),
    P("אז לכל ערך בטווח יש מקור, ויש בדיוק אחד.", do=show("mf-gb-0", "mf-gb-1", "mf-gb-2", "mf-gb-3")),
    P("והפונקציה ההפוכה פשוט הופכת את כל החיצים: מכל ערך חוזרים אל המקור שלו.",
      do=hide("sw1") + show("sw2", "i-c2")),
    P("כאן $f^{-1}(a)=2$, כי $f(2)=a$.",
      say="כאן אף הפוכה של אֵיי שווה שתיים, כי אף של שתיים שווה אֵיי."),
    P("ההגדרה: $f^{-1}(b)=a$ אם ורק אם $f(a)=b$.", do=show("i-c3"),
      say="ההגדרה: אף הפוכה של בִּי שווה אֵיי, אם ורק אם אף של אֵיי שווה בִּי."),
    P("אם הפונקציה לא חד-חד-ערכית, יש ערך עם שני מקורות, ואין לנו לאן לחזור.", do=show("i-c4")),
    P("ואם היא לא על, יש ערך בלי מקור. גם אז אין הפוכה.", do=show("i-c5"), hold=0.4),
], stage=f'<div class="fn-stack">{SWAP}</div>',
   panel=st.card("i-c1", "rule", "🔑 הפיכה = חח\"ע <b>וגם</b> על")
         + st.card("i-c2", "ex", "ההפוכה: כל החיצים בכיוון ההפוך")
         + st.card("i-c3", "rule", "🔑 $f^{-1}(b)=a\\iff f(a)=b$")
         + st.card("i-c4", "trap", "⚠️ לא חח\"ע: ערך עם שני מקורות")
         + st.card("i-c5", "trap", "⚠️ לא על: ערך בלי מקור"))

formula = Scene("formula", "מוצאים הפוכה", [
    P("איך מוצאים הפוכה לנוסחה? ניקח $f(x)=\\frac{2x+3}{5}$ מהממשיים אל הממשיים.",
      say="איך מוצאים הפוכה לנוסחה? ניקח את אף של איקס, שווה שתיים איקס ועוד שלוש, חלקי חמש, מהממשיים אל הממשיים."),
    P("כותבים $y=f(x)$.", do=show("fm-1"), say="כותבים וואי שווה אף של איקס."),
    P("מבודדים את $x$. קודם מכפילים בחמש.", do=show("fm-2")),
    P("ואחר כך מחסרים שלוש ומחלקים בשתיים. זה הערך של $x$ באמצעות $y$.", do=show("fm-3"),
      say="ואחר כך מחסרים שלוש ומחלקים בשתיים. זה הערך של איקס באמצעות וואי."),
    P("עכשיו מחליפים שמות: זו הפונקציה ההפוכה.", do=show("fm-4", "f-c1")),
    P("לא לשכוח לבדוק. מציבים את ההפוכה בתוך $f$ ומקבלים בדיוק $y$.", do=show("ck-1"),
      say="לא לשכוח לבדוק. מציבים את ההפוכה בתוך אף ומקבלים בדיוק וואי."),
    P("וגם בכיוון השני: מציבים $f$ בתוך ההפוכה ומקבלים $x$.", do=show("ck-2", "f-c2"),
      say="וגם בכיוון השני: מציבים אף בתוך ההפוכה ומקבלים איקס."),
    P("המלכודת: להפוך רק פעולה אחת. אם רק מחסרים שלוש ומחלקים בשתיים, מקבלים משהו אחר.", do=show("f-c3"), hold=0.4),
], stage=f'<div class="fn-stack">{FORM}{CHK}</div>',
   panel=st.card("f-c1", "rule", "🔑 מבודדים $x$ מתוך $y=f(x)$, ומחליפים שמות")
         + st.card("f-c2", "ex", "בדיקה: $f(f^{-1}(y))=y$ וגם $f^{-1}(f(x))=x$")
         + st.card("f-c3", "trap", "⚠️ ההפוכה הופכת <b>כל</b> הפעולות, בסדר הפוך"))

finite = Scene("finite", "פונקציה סופית", [
    P("עכשיו פונקציה סופית: $f(k)=k^2 \\bmod 11$ עם $k$ מאחת עד עשר.",
      say="עכשיו פונקציה סופית: אף של קֵיי שווה קֵיי בריבוע מודולו אחת עשרה, עם קֵיי מאחת עד עשר.", do=show("s1", *[f"kt-r{i}" for i in range(10)])),
    P("הערכים: אחת, ארבע, תשע, חמש, שלוש, ושוב שלוש, חמש, תשע, ארבע ואחת. כל ערך מופיע פעמיים.",
      ),
    P("לכן היא לא חד-חד-ערכית: קֵיי ואחת עשרה פחות קֵיי נותנים אותו ערך.",
      say="לכן היא לא חד-חד-ערכית: קֵיי ואחת עשרה פחות קֵיי נותנים אותו ערך."),
    P("כדי להפוך אותה להפיכה, משאירים בתחום מקור אחד לכל ערך. למשל אחת עד חמש.",
      do=hide("s1") + show("s2")),
    P("והטווח הוא קבוצת הערכים: אחת, שלוש, ארבע, חמש, תשע. אז היא גם על.",
      do=show(*[f"mk-gb-{j}" for j in range(5)])),
    P("ההפוכה פשוט הופכת את הזוגות. נשאל: מה $f^{-1}(5)$?", do=hide("s2") + show("s3"),
      say="ההפוכה פשוט הופכת את הזוגות. נשאל: מה אף הפוכה של חמש?"),
    P("הערך חמש הגיע מארבע, כי ארבע בריבוע זה שש עשרה, ובחלוקה באחת עשרה נשאר חמש.",
      do=show("mki-eh-3-3", "f2-c1")),
    P("לכן ההפוכה של חמש היא ארבע.", do=show("f2-c2"), hold=0.4),
], stage=f'<div class="fn-stack">{SW2}</div>',
   panel=st.card("f2-c1", "ex", "$4^2=16=11+5$")
         + st.card("f2-c2", "rule", "🔑 $f^{-1}(5)=4$")
         + st.card("f2-c3", "plain", "משאירים מקור <b>אחד</b> לכל ערך, והטווח הוא התמונה"))

trap = Scene("trap", "חח\"ע לא מספיק", [
    P("שימו לב: חד-חד-ערכית לבדה לא מספיקה. ניקח $f(n)=n+2$ מהטבעיים אל הטבעיים.",
      say="שימו לב: חד-חד-ערכית לבדה לא מספיקה. ניקח אף של אֶן, שווה אֶן ועוד שתיים, מהטבעיים אל הטבעיים.",
      do=show("nt-1")),
    P("היא חד-חד-ערכית: אם $n_1+2=n_2+2$ אז $n_1=n_2$.", do=show("nt-2"),
      say="היא חד-חד-ערכית: אם אֶן אחת ועוד שתיים שווה אֶן שתיים ועוד שתיים, אז אֶן אחת שווה אֶן שתיים."),
    P("אבל היא לא על: לאפס אין מקור, כי $n+2=0$ נותן $n=-2$.", do=show("nt-3"),
      say="אבל היא לא על: לאפס אין מקור, כי אֶן ועוד שתיים שווה אפס נותן אֶן שווה מינוס שתיים."),
    P("ההפוכה הייתה צריכה להחזיר את אפס אל מספר טבעי. אין כזה, ולכן אין הפוכה.", do=show("nt-4", "t-c1")),
    P("ויש מקרה נוח: כשהתחום והטווח סופיים ובאותו גודל, חד-חד-ערכית ועל שקולות.", do=show("t-c2")),
    P("אם כל ארבעה איברים מגיעים לארבעה ערכים שונים, אין ערך שנשאר בלי חץ.", do=show("t-c3"), hold=0.4),
], stage=f'<div class="fn-stack">{NT}</div>',
   panel=st.card("t-c1", "trap", "⚠️ חח\"ע בלי על: <b>לא</b> הפיכה")
         + st.card("t-c2", "rule", "🔑 $|A|=|B|<\\infty$: חח\"ע $\\iff$ על $\\iff$ הפיכה")
         + st.card("t-c3", "ex", "ארבעה ערכים שונים באיברים ארבעה: כולם נוצלו"))
# the nt-4 row reads f^-1 : N -> N ?
STEM = ('<div class="qstem"><span class="qid">19A-B-Q1e</span>הגדירו פונקציה על. כמה פונקציות על ניתן להגדיר '
        'מהקבוצה $\\{1,2,3\\}$ לקבוצה $\\{1,2,3\\}$?</div>')
exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: להגדיר פונקציה על, ולספור כמה פונקציות על יש מהקבוצה אחת, שתיים, שלוש אל עצמה.",
      say="שאלה ממבחן: להגדיר פונקציה על, ולספור כמה פונקציות על יש מהקבוצה אחת, שתיים, שלוש אל עצמה."),
    P("ההגדרה: לכל ערך בטווח קיים מקור בתחום.", do=show("e-1")),
    P("התחום והטווח סופיים, ובאותו גודל: שלושה איברים.", do=show("e-2")),
    P("נניח שפונקציה על, ושני איברים חולקים ערך. אז התמונה כוללת לכל היותר שני ערכים.", do=show("e-3")),
    P("אבל על דורשת שלושה ערכים בתמונה. הסתירה מראה שהפונקציה חד-חד-ערכית.", do=show("e-4")),
    P("לכן כל פונקציה על כאן היא הפיכה. כלומר תמורה של שלושת האיברים.", do=show("e-5")),
    P("לאחד יש שלוש אפשרויות, לשניים נשארו שתיים, ולשלוש אחת: שלוש עצרת, שש.", do=show("e-6"), hold=0.3,
      say="לאיבר הראשון יש שלוש אפשרויות, לשני נשארו שתיים, ולשלישי אחת: שלוש עצרת, שש."),
    P("המלכודת: לענות עשרים ושבע. זה מספר כל הפונקציות, בלי הדרישה שהן על.", do=show("e-t"), hold=0.5),
], stage='<div class="fn-stack">'
         '<div id="e-1" class="fn-chip h">על: לכל $b$ קיים $a$ עם $f(a)=b$</div>'
         '<div id="e-2" class="fn-chip h">$|A|=|B|=3$</div>'
         '<div id="e-3" class="fn-chip h">שני איברים עם אותו ערך $\\Rightarrow$ $|f(A)|\\le2$</div>'
         '<div id="e-4" class="fn-chip h">אבל $f(A)=B$ דורשת $3$ ערכים: סתירה, לכן חח"ע</div>'
         '<div id="e-5" class="fn-chip h">על $\\iff$ חח"ע $\\iff$ תמורה</div>'
         '<div id="e-6" class="fn-big h">$3\\cdot2\\cdot1=3!=6$</div></div>',
   panel=STEM + st.card("e-t", "trap", "⚠️ $3^3=27$ הוא כל הפונקציות, לא רק העל"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: פונקציה הפיכה אם היא חד-חד-ערכית וגם על.", do=show("r-1")),
    P("ההפוכה מחזירה כל ערך אל המקור היחיד שלו. למציאתה מבודדים את $x$ ומחליפים שמות.",
      do=show("r-2"), say="ההפוכה מחזירה כל ערך אל המקור היחיד שלו. למציאתה מבודדים את איקס ומחליפים שמות."),
    P("בפונקציה סופית, משאירים מקור אחד לכל ערך, והטווח הוא התמונה.", do=show("r-3")),
    P("ובקבוצות סופיות באותו גודל, חד-חד-ערכית, על והפיכה הן אותו דבר. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage='<div class="fn-stack"><div class="fn-big">$f^{-1}(b)=a\\iff f(a)=b$</div></div>',
   panel=st.card("r-1", "rule", "🔑 הפיכה = חח\"ע + על")
         + st.card("r-2", "plain", "מבודדים $x$, מחליפים שמות, בודקים")
         + st.card("r-3", "plain", "סופית: מקור אחד לכל ערך")
         + st.card("r-4", "trap", "⚠️ חח\"ע בלי על: אין הפוכה"))

VIDEO = Video("F04", "functions", "פונקציה הפיכה והפונקציה ההפוכה", [title, idea, formula, finite, trap, exam, recap],
              bank={"19A-B-Q1e": None})
