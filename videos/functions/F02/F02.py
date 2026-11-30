# -*- coding: utf-8 -*-
"""F02 · פונקציה חד-חד-ערכית — video script (build: tools/video/vid.py F02).

Source: courses/functions/C02.js (lesson + goal). Exam anchor: original בסגנון מבחן (bank={}): define injective and
prove that f(x) = x/(x+1) on R \\ {-1} is injective (cross-multiplication, the denominators are non-zero on the domain).
The bank items on injectivity are all taken (24A-A-Q1c x^3, 26A-A-Q5b and 19A-A-Q1e are boss/quiz items, 25A-A-Q1c and
18A-A-Q1a too), so no bank id is solved here.
Not used on purpose: every C02 quiz function (3x-7, x^2+1, |x|, x(x-1), 5x+2, 2^m 3^n, 6*5*4), the lesson examples
(x+1, 3x), x^3, (x+1, 2x+5) and the counts 6*5*4 and 5*4*3.
Worked examples (new): f(x) = 2-4x on Z (proof from the definition); g(x) = x^2-4x (refutation, g(1) = g(3), and the
trap of checking only 1 and 2); h(x) = (x-2, x^2) into Z x Z (one coordinate is enough); counting injective functions
{1..4} -> {1..7} (840) and {1..5} -> {1..4} (none). Everything is checked by brute force or by sympy.
"""
import sympy as sp
from vid import P, Scene, Video, show, hide
import stage as st
import w_functions as w
import w_counting as wc
import w_induction as wi

# ---------------------------------------------------------------- picture: injective or not (verified)
A3, B4 = [1, 2, 3], ["a", "b", "c", "d"]
FI = {1: "b", 2: "d", 3: "a"}
FN = {1: "b", 2: "d", 3: "b"}
assert w.injective(FI) and not w.injective(FN) and w.image(FI) != set(B4)

# ---------------------------------------------------------------- f(x) = 2 - 4x on Z: injective
x1, x2 = sp.symbols("x1 x2")
assert sp.solve(sp.Eq(2 - 4 * x1, 2 - 4 * x2), x1) == [x2]
assert len({2 - 4 * x for x in range(-50, 51)}) == 101

# ---------------------------------------------------------------- g(x) = x^2 - 4x on Z: not injective
g = lambda x: x * x - 4 * x
GV = [(x, g(x)) for x in range(0, 5)]
assert [v for _, v in GV] == [0, -3, -4, -3, 0]
assert g(1) != g(2) and g(1) == g(3) and 1 != 3
# the identity behind it: g(a) = g(b)  <=>  (a-b)(a+b-4) = 0
a_, b_ = sp.symbols("a b")
assert sp.expand((a_ - b_) * (a_ + b_ - 4) - (g(a_) - g(b_))) == 0

# ---------------------------------------------------------------- h(x) = (x-2, x^2) into Z x Z: injective
h = lambda x: (x - 2, x * x)
assert len({h(x) for x in range(-60, 61)}) == 121
assert all((h(p)[0] == h(q)[0]) <= (p == q) for p in range(-30, 31) for q in range(-30, 31))

# ---------------------------------------------------------------- counting
assert sum(1 for f in w.functions(range(1, 5), range(1, 8)) if w.injective(f)) == 7 * 6 * 5 * 4 == 840 == w.inj_count(4, 7)
assert sum(1 for f in w.functions(range(1, 6), range(1, 5)) if w.injective(f)) == 0 == w.inj_count(5, 4)

# ---------------------------------------------------------------- exam (original): f(x) = x/(x+1) on R \ {-1}
assert sp.simplify(x1 * (x2 + 1) - x2 * (x1 + 1) - (x1 - x2)) == 0
fr = lambda x: sp.Rational(x) / (sp.Rational(x) + 1)
vals = [fr(x) for x in range(-40, 41) if x != -1]
assert len(set(vals)) == len(vals)                    # injective on a window of integers
assert all(v != 1 for v in vals)                      # (it never takes the value 1: that is the next level)

# ---------------------------------------------------------------- figures
MI = w.mapping("mi", A3, B4, sorted(FI.items()), w=520, step=64)
MN = w.mapping("mn", A3, B4, sorted(FN.items()), w=520, step=64)
SWAP = ('<div class="swap" style="--swap-h:360px">'
        f'<div id="sw1" class="h">{MI}</div><div id="sw2" class="h">{MN}</div></div>')

PROOF = wi.lines("pr", [("1", "נניח", "f(x_1)=f(x_2)"), ("2", "מציבים", "2-4x_1=2-4x_2"),
                        ("3", "מחסרים $2$", "-4x_1=-4x_2"), ("4", "מחלקים ב-$-4$", "x_1=x_2"),
                        ("5", "מסקנה", "f(x_1)=f(x_2)\\ \\Rightarrow\\ x_1=x_2")])
PROOF2 = wi.lines("p2", [("1", "נניח", "h(x_1)=h(x_2)"), ("2", "מציבים", "(x_1-2,\\ x_1^2)=(x_2-2,\\ x_2^2)"),
                         ("3", "רכיב ראשון", "x_1-2=x_2-2"), ("4", "מוסיפים $2$", "x_1=x_2")])
TAB = w.vtable_h("gt", ["$x$", "$g(x)=x^2-4x$"], [(f"${x}$", f"${v}$") for x, v in GV], hi=(1, 3))
SL = wc.slots("sl", ["7", "6", "5", "4"], labels=["$f(1)$", "$f(2)$", "$f(3)$", "$f(4)$"],
              result="$7\\cdot6\\cdot5\\cdot4=840$")
EXAM = wi.lines("ex", [("1", "נניח", "\\dfrac{x_1}{x_1+1}=\\dfrac{x_2}{x_2+1}"),
                       ("2", "מכפילים", "x_1(x_2+1)=x_2(x_1+1)"),
                       ("3", "פותחים", "x_1x_2+x_1=x_1x_2+x_2"),
                       ("4", "מבטלים", "x_1=x_2")])

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד מה זו פונקציה חד-חד-ערכית."),
    P("נראה איך מוכיחים אותה, איך מפריכים אותה, ואיך סופרים אותן."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">F02 · פונקציות</div><h1>פונקציה חד-חד-ערכית</h1>'
         '<p>להוכיח חד-חד-ערכיות מההגדרה, להפריך בשני איברים שונים עם אותו ערך, ולספור פונקציות כאלה.</p>',
    layout="title")

idea = Scene("idea", "הרעיון", [
    P("פונקציה היא **חד-חד-ערכית** אם איברים שונים בתחום מקבלים ערכים שונים.", do=show("sw1", "i-c1")),
    P("כאן שלושה איברים, וכל אחד מגיע לערך אחר. אין שני חיצים לאותו יעד.", do=show("mi-eh-0-1", "mi-eh-1-3", "mi-eh-2-0")),
    P("לאחד נשאר ערך שאף איבר לא הגיע אליו. זה לא פוגע בחד-חד-ערכיות.", do=show("mi-rb-2")),
    P("עכשיו פונקציה אחרת: אחת ושלוש מגיעים שניהם ל-$b$.",
      say="עכשיו פונקציה אחרת: אחת ושלוש מגיעים שניהם לבִּי.",
      do=hide("sw1") + show("sw2", "mn-ex-0-1", "mn-ex-2-1")),
    P("שני איברים שונים, אותו ערך. לכן היא לא חד-חד-ערכית.", do=show("i-c2")),
    P("אותו תנאי אפשר לכתוב הפוך: אם הערכים שווים, האיברים חייבים להיות שווים.", do=show("i-c3"), hold=0.4),
], stage=f'<div class="fn-stack">{SWAP}</div>',
   panel=st.card("i-c1", "rule", "🔑 $x_1\\ne x_2\\ \\Rightarrow\\ f(x_1)\\ne f(x_2)$")
         + st.card("i-c2", "trap", "⚠️ שני איברים שונים עם אותו ערך: <b>לא</b> חח\"ע")
         + st.card("i-c3", "rule", "🔑 שקול: $f(x_1)=f(x_2)\\ \\Rightarrow\\ x_1=x_2$"))

proof = Scene("proof", "הוכחה", [
    P("איך מוכיחים? נניח שהפונקציה היא $f(x)=2-4x$ על השלמים.",
      say="איך מוכיחים? נניח שהפונקציה היא אף של איקס, שווה שתיים פחות ארבע איקס, על השלמים."),
    P("לוקחים שני איברים **כלליים**, ומניחים שהערכים שלהם שווים.", do=show("pr-1")),
    P("מציבים את הכלל: $2-4x_1=2-4x_2$.", say="מציבים את הכלל: שתיים פחות ארבעה איקס אחת, שווה שתיים פחות ארבעה איקס שתיים.", do=show("pr-2")),
    P("מחסרים שתיים משני האגפים.", do=show("pr-3")),
    P("ומחלקים במינוס ארבע, שהוא לא אפס.", do=show("pr-4")),
    P("הגענו לשוויון האיברים. לכן הפונקציה חד-חד-ערכית.", do=show("pr-5", "p-c1"), hold=0.3),
    P("אותה שיטה עובדת גם כשהערך הוא זוג. נבדוק את $h(x)=(x-2,\\ x^2)$.",
      say="אותה שיטה עובדת גם כשהערך הוא זוג. נבדוק את ה-ה של איקס, שווה איקס פחות שתיים, ואיקס בריבוע.",
      do=hide("pr-1", "pr-2", "pr-3", "pr-4", "pr-5") + show("p2-1")),
    P("שני זוגות שווים כשהרכיבים שלהם שווים, כל רכיב לחוד.", do=show("p2-2")),
    P("הרכיב הראשון לבדו כבר נותן את התשובה: $x_1-2=x_2-2$.", say="הרכיב הראשון לבדו כבר נותן את התשובה: איקס אחת פחות שתיים שווה איקס שתיים פחות שתיים.",
      do=show("p2-3", "p2-4"), hold=0.3),
    P("מספיק רכיב אחד שקובע את האיבר. אין צורך בשני.", do=show("p-c2"), hold=0.4),
], stage=f'<div class="fn-stack"><div style="position:relative;width:960px;height:520px">'
         f'<div style="position:absolute;left:0;top:0;width:100%">{PROOF}</div>'
         f'<div style="position:absolute;left:0;top:0;width:100%">{PROOF2}</div></div></div>',
   panel=st.card("p-c1", "rule", "🔑 מניחים $f(x_1)=f(x_2)$ ומגיעים אלגברית ל-$x_1=x_2$")
         + st.card("p-c2", "ex", "אם רכיב אחד של הזוג כבר קובע את $x$, הפונקציה חח\"ע"))

refute = Scene("refute", "הפרכה", [
    P("ועכשיו הפונקציה $g(x)=x^2-4x$ על השלמים. האם היא חד-חד-ערכית?",
      say="ועכשיו הפונקציה גִ'י של איקס, שווה איקס בריבוע פחות ארבעה איקס, על השלמים. האם היא חד-חד-ערכית?",
      do=show("gt-r0", "gt-r1", "gt-r2")),
    P("נחשב כמה ערכים. ב-אפס מקבלים אפס, באחת מינוס שלוש, ובשתיים מינוס ארבע.",
      say="נחשב כמה ערכים. באפס מקבלים אפס, באחת מינוס שלוש, ובשתיים מינוס ארבע."),
    P("אחת ושתיים נתנו ערכים שונים. אבל זה לא מוכיח כלום!", do=show("g-t")),
    P("חד-חד-ערכית צריכה להתקיים לכל זוג איברים, ולא רק לזוג אחד שבדקנו.", hold=0.3),
    P("בשלוש מקבלים שוב מינוס שלוש.", do=show("gt-r3", "gt-h1", "gt-h3")),
    P("אחת ושלוש הם איברים שונים עם אותו ערך. זו הפרכה, ודוגמה אחת מספיקה.", do=show("g-c1")),
    P("איך מוצאים אותם? $g(a)=g(b)$ שקול ל-$(a-b)(a+b-4)=0$: מספיק ש-$a+b=4$.",
      say="איך מוצאים אותם? גִ'י של אֵיי שווה גִ'י של בִּי, שקול לכך ש-אֵיי פחות בִּי כפול, בסוגריים, אֵיי ועוד בִּי פחות ארבע, שווה אפס. מספיק שהסכום הוא ארבע.",
      do=show("g-c2"), hold=0.4),
], stage=f'<div class="fn-stack">{TAB}<div id="g-t" class="fn-chip bad h">$g(1)\\ne g(2)$: אבל זו לא הוכחה</div></div>',
   panel=st.card("g-c1", "rule", "🔑 הפרכה: $1\\ne3$ אבל $g(1)=g(3)=-3$")
         + st.card("g-c2", "ex", "$a+b=4$, $a\\ne b$ נותן $g(a)=g(b)$"))
refute.stage = refute.stage.replace('id="gt-r3" class="h"', 'id="gt-r3" class="h"')

count = Scene("count", "ספירה", [
    P("כמה פונקציות חד-חד-ערכיות יש מקבוצה של ארבעה איברים אל הקבוצה אחת עד שבע?"),
    P("לאיבר הראשון יש שבע אפשרויות.", do=show("sl-v0")),
    P("לשני, שש: לא מותר לקחת את הערך שכבר נלקח.", do=show("sl-t0", "sl-v1")),
    P("לשלישי חמש, ולרביעי ארבע.", do=show("sl-t1", "sl-v2", "sl-t2", "sl-v3")),
    P("שבע כפול שש כפול חמש כפול ארבע: שמונה מאות וארבעים.", do=show("sl-eq")),
    P("הנוסחה: $n$ כפול $n-1$, וכן הלאה, כמספר איברי התחום.",
      say="הנוסחה: אֶן כפול אֶן פחות אחת, וכן הלאה, כמספר איברי התחום.", do=show("c-c1")),
    P("ואם התחום גדול מהטווח? אי אפשר, כי נגמרים הערכים השונים.", do=show("c-c2")),
    P("מחמישה איברים לארבעה ערכים: אפס פונקציות חד-חד-ערכיות. זה עקרון שובך היונים.", do=show("c-c3"), hold=0.4),
], stage=f'<div class="fn-stack">{SL}</div>',
   panel=st.card("c-c1", "rule", "🔑 מ-$k$ איברים אל $n$: $n(n-1)\\cdots(n-k+1)$")
         + st.card("c-c2", "plain", "אם $k>n$, אין אף אחת")
         + st.card("c-c3", "trap", "⚠️ חמישה אל ארבעה: שניים חייבים לחלוק ערך"))

STEM = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>הגדירו פונקציה חד-חד-ערכית, והוכיחו ש-'
        '$f(x)=\\dfrac{x}{x+1}$ חד-חד-ערכית כפונקציה על $\\mathbb{R}\\setminus\\{-1\\}$.</div>')
exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: הגדירו חד-חד-ערכית, והוכיחו זאת עבור $\\dfrac{x}{x+1}$ על הממשיים בלי מינוס אחת.",
      say="שאלה בסגנון מבחן: הגדירו חד-חד-ערכית, והוכיחו זאת עבור איקס חלקי, איקס ועוד אחת, על הממשיים בלי מינוס אחת."),
    P("ההגדרה: לכל שני איברים, אם הערכים שלהם שווים, אז האיברים שווים.", do=show("e-d")),
    P("מניחים שני איברים כלליים בתחום, עם ערכים שווים.",
      do=show("ex-1")),
    P("איקס אחת חלקי איקס אחת ועוד אחת, שווה איקס שתיים חלקי איקס שתיים ועוד אחת."),
    P("המכנים אינם אפס, כי מינוס אחת לא בתחום. לכן מותר להכפיל בהם.", do=show("e-c1")),
    P("מכפילים בהצלבה: $x_1(x_2+1)=x_2(x_1+1)$.", say="מכפילים בהצלבה: איקס אחת כפול, בסוגריים, איקס שתיים ועוד אחת, שווה איקס שתיים כפול, בסוגריים, איקס אחת ועוד אחת.",
      do=show("ex-2")),
    P("פותחים סוגריים: האיבר $x_1x_2$ מופיע בשני האגפים.", say="פותחים סוגריים: האיבר איקס אחת איקס שתיים מופיע בשני האגפים.", do=show("ex-3")),
    P("מבטלים אותו, ונשארים עם $x_1=x_2$.", say="מבטלים אותו, ונשארים עם איקס אחת שווה איקס שתיים.", do=show("ex-4")),
    P("לכן הפונקציה חד-חד-ערכית.", do=show("e-c2"), hold=0.3),
    P("המלכודת: להציב שני מספרים, למשל אפס ושתיים, ולהכריז שזו הוכחה. צריך איברים כלליים.", do=show("e-t"), hold=0.5),
], stage=f'<div class="fn-stack">{EXAM}</div>',
   panel=STEM + st.card("e-d", "rule", "🔑 $f(x_1)=f(x_2)\\ \\Rightarrow\\ x_1=x_2$ לכל $x_1,x_2$")
         + st.card("e-c1", "ex", "$x_1+1\\ne0$ וגם $x_2+1\\ne0$")
         + st.card("e-c2", "rule", "✓ $f$ חד-חד-ערכית")
         + st.card("e-t", "trap", "⚠️ דוגמאות מספריות לא מוכיחות"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: חד-חד-ערכית אומרת שאיברים שונים מקבלים ערכים שונים.", do=show("r-1")),
    P("מוכיחים: מניחים ערכים שווים לשני איברים כלליים, ומגיעים לשוויון האיברים.", do=show("r-2")),
    P("מפריכים: מראים שני איברים שונים עם אותו ערך. דוגמה אחת מספיקה.", do=show("r-3")),
    P("וסופרים: שבע כפול שש וכן הלאה. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage='<div class="fn-stack"><div class="fn-big">$f(x_1)=f(x_2)\\ \\Longrightarrow\\ x_1=x_2$</div></div>',
   panel=st.card("r-1", "rule", "🔑 שונים $\\Rightarrow$ ערכים שונים")
         + st.card("r-2", "plain", "הוכחה: איברים <b>כלליים</b>")
         + st.card("r-3", "plain", "הפרכה: דוגמה <b>אחת</b>")
         + st.card("r-4", "trap", "⚠️ לבדוק כמה מספרים לא מוכיח"))

VIDEO = Video("F02", "functions", "פונקציה חד-חד-ערכית", [title, idea, proof, refute, count, exam, recap], bank={})
