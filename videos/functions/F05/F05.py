# -*- coding: utf-8 -*-
"""F05 · הרכבת פונקציות — video script (build: tools/video/vid.py F05).

Source: courses/functions/C05.js (lesson + goal). Exam anchor: original בסגנון מבחן (bank={}): f(x) = 2x+1 and g(x) = x^3 on R,
compute both compositions, decide invertibility of g∘f and find its inverse f^-1 ∘ g^-1. No bank item is about composition
(topic 'functions' has none), so no bank id is solved here.
Not used on purpose: the C05 quiz items (f = 2x+3 and g = x^2-1 at 2 in both orders, "g∘f injective", "g∘f onto" with the
lesson's f:{1} -> {1,2}, and (g∘f)^-1 for x+5 and 3x) and the lesson's x+1 / x^2 pair.
Worked examples (new): f(x) = 3x-1, g(x) = x^2+2 at x = 2 (27 versus 17); a finite composition table {1,2,3,4} -> {a,b,c}
-> {0,1}; f:{1,2} -> {a,b,c}, g:{a,b,c} -> {0,1} with g∘f injective and onto while f is not onto and g is not injective;
f:{1,2,3} -> {a,b}, g:{a,b} -> {0,1} with g∘f onto while f is not injective; f(x) = 2x+1, g(x) = x-4 for the inverse.
The two implications (g∘f injective => f injective, g∘f onto => g onto) are verified over all small functions.
"""
import sympy as sp
from vid import P, Scene, Video, show, hide
import stage as st
import w_functions as w
import w_induction as wi

x, y = sp.symbols("x y")

# ---------------------------------------------------------------- f(x) = 3x-1, g(x) = x^2+2
f1 = lambda t: 3 * t - 1
g1 = lambda t: t * t + 2
assert g1(f1(2)) == 27 and f1(g1(2)) == 17 and f1(2) == 5
assert sp.expand(g1(f1(x))) == 9 * x ** 2 - 6 * x + 3 and sp.expand(f1(g1(x))) == 3 * x ** 2 + 5
assert sp.expand(g1(f1(x)) - f1(g1(x))) != 0

# ---------------------------------------------------------------- finite composition table
A4, B3, C2 = [1, 2, 3, 4], ["a", "b", "c"], [0, 1]
FF = {1: "b", 2: "a", 3: "c", 4: "a"}
GG = {"a": 1, "b": 0, "c": 1}
H = w.compose(GG, FF)
assert H == {1: 0, 2: 1, 3: 1, 4: 1} and w.image(H) == {0, 1}

# ---------------------------------------------------------------- the two implications, over all small functions
for na, nb, nc in ((2, 3, 2), (3, 2, 2), (2, 3, 3), (3, 3, 2)):
    A, B, C = list(range(na)), list(range(nb)), list(range(nc))
    for f in w.functions(A, B):
        for g in w.functions(B, C):
            h = w.compose(g, f)
            if w.injective(h):
                assert w.injective(f)
            if w.surjective(h, C):
                assert w.surjective(g, C)
# the picture: g∘f injective and onto, f not onto, g not injective
F2 = {1: "a", 2: "b"}
G2 = {"a": 0, "b": 1, "c": 0}
H2 = w.compose(G2, F2)
assert w.injective(H2) and w.surjective(H2, [0, 1]) and not w.surjective(F2, B3) and not w.injective(G2)
# the picture: g∘f onto, f not injective
F3 = {1: "a", 2: "a", 3: "b"}
G3 = {"a": 0, "b": 1}
H3 = w.compose(G3, F3)
assert w.surjective(H3, [0, 1]) and not w.injective(F3) and w.bijective(G3, [0, 1])

# ---------------------------------------------------------------- inverse of a composition: f(x) = 2x+1, g(x) = x-4
f2 = 2 * x + 1
g2 = x - 4
comp = sp.expand(g2.subs(x, f2))
assert comp == 2 * x - 3
inv = sp.solve(sp.Eq(y, comp), x)[0]
assert sp.simplify(inv - (y + 3) / 2) == 0
f2i = lambda t: (t - 1) / 2
g2i = lambda t: t + 4
assert sp.simplify(f2i(g2i(y)) - (y + 3) / 2) == 0              # f^-1 ∘ g^-1
assert sp.simplify(g2i(f2i(y)) - (y + 7) / 2) == 0              # the wrong order is different
assert sp.simplify(g2i(f2i(y)) - (y + 3) / 2) != 0

# ---------------------------------------------------------------- exam (original): f(x) = 2x+1, g(x) = x^3 on R
f3 = lambda t: 2 * t + 1
g3 = lambda t: t ** 3
assert g3(f3(1)) == 27 and f3(g3(1)) == 3
assert sp.expand(g3(f3(x))) == 8 * x ** 3 + 12 * x ** 2 + 6 * x + 1 and sp.expand(f3(g3(x))) == 2 * x ** 3 + 1
# both are bijections of R (strictly increasing), g∘f has the inverse (cbrt(y) - 1) / 2 = f^-1(g^-1(y))
import numpy as np
for t in np.linspace(-20, 20, 801):
    assert np.isclose(((np.cbrt(g3(f3(t))) - 1) / 2), t)
    assert np.isclose(f3((np.cbrt(t) - 1) / 2) ** 3, t)
assert not np.isclose((np.cbrt(5.0)) / 2 - 1, (np.cbrt(5.0) - 1) / 2)       # the wrong order differs

# ---------------------------------------------------------------- figures
FL = w.flow("fl", [("v", "$x=2$"), ("f", "$f$"), ("v", "$5$"), ("g", "$g$"), ("v", "$27$")])
FLB = w.flow("fb", [("v", "$x=2$"), ("g", "$g$"), ("v", "$6$"), ("f", "$f$"), ("v", "$17$")])
FL = FL.replace('class="fn-box g h"', 'class="fn-box f h"')
FLB = FLB.replace('class="fn-box g h"', 'class="fn-box f h"')
TAB = w.vtable("tb", ["$x$", "$f(x)$", "$g(f(x))$"], [(f"${k}$", f"${FF[k]}$", f"${H[k]}$") for k in A4])
MF = w.mapping("mf", [1, 2], B3, sorted(F2.items()), w=480, step=70)
MG = w.mapping("mg", B3, [0, 1], sorted(G2.items()), w=480, step=70, names=("B", "C"))
MF3 = w.mapping("mf3", [1, 2, 3], ["a", "b"], sorted(F3.items()), w=480, step=70)
MG3 = w.mapping("mg3", ["a", "b"], [0, 1], sorted(G3.items()), w=480, step=70, names=("B", "C"))
PAIR1 = f'<div class="fn-row" id="pr1">{MF}{MG}</div>'
PAIR2 = f'<div class="fn-row h" id="pr2">{MF3}{MG3}</div>'
PI = wi.lines("pi", [("1", "נניח", "f(x_1)=f(x_2)"), ("2", "מפעילים $g$", "g(f(x_1))=g(f(x_2))"),
                     ("3", "הגדרת הרכבה", "(g\\circ f)(x_1)=(g\\circ f)(x_2)"), ("4", "$g\\circ f$ חח\"ע", "x_1=x_2")])
PO = wi.lines("po", [("1", "יהי", "c\\in C"), ("2", "$g\\circ f$ על", "g(f(a))=c"),
                     ("3", "נסמן", "b=f(a)\\in B"), ("4", "לכן", "g(b)=c")])
INV = wi.lines("iv", [("1", "מרכיבים", "(g\\circ f)(x)=(2x+1)-4=2x-3"), ("2", "מבודדים", "y=2x-3\\ \\Rightarrow\\ x=\\dfrac{y+3}{2}"),
                      ("3", "$g^{-1}(y)$", "y+4"), ("4", "$f^{-1}(t)$", "\\dfrac{t-1}{2}"),
                      ("5", "$f^{-1}\\circ g^{-1}$", "\\dfrac{(y+4)-1}{2}=\\dfrac{y+3}{2}")])
EX = wi.lines("ex", [("1", "$g\\circ f$", "g(f(x))=(2x+1)^3"), ("2", "$f\\circ g$", "f(g(x))=2x^3+1"),
                     ("3", "ב-$x=1$", "27\\ne3"),
                     ("4", "ההפוכה", "(g\\circ f)^{-1}=f^{-1}\\circ g^{-1}"),
                     ("5", "מחשבים", "y\\ \\mapsto\\ \\dfrac{\\sqrt[3]{y}-1}{2}")])

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד להרכיב פונקציות."),
    P("נראה באיזה סדר מחשבים, מה אפשר להסיק מהרכבה חד-חד-ערכית או על, ומה ההפוכה של הרכבה."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">F05 · פונקציות</div><h1>הרכבת פונקציות</h1>'
         '<p>לחשב הרכבה בסדר הנכון, ולהסיק מהרכבה חד-חד-ערכית או על משהו על הפונקציות שמרכיבות אותה.</p>',
    layout="title")

idea = Scene("idea", "הרעיון", [
    P("אם $f$ מוציאה מ-$A$ אל $B$, ו-$g$ מוציאה מ-$B$ אל $C$, אפשר להפעיל אותן בזו אחר זו.",
      say="אם אף מוציאה מאיי אל בי, וגי מוציאה מבי אל סי, אפשר להפעיל אותן בזו אחר זו.", do=show("i-c1")),
    P("ההרכבה $g\\circ f$ קודם מפעילה את $f$, ואחר כך את $g$ על התוצאה.",
      say="ההרכבה גי מורכבת עם אף קודם מפעילה את אף, ואחר כך את גי על התוצאה."),
    P("ניקח $f(x)=3x-1$ ו-$g(x)=x^2+2$, ונחשב ב-$x=2$.",
      say="ניקח אף של איקס שווה שלוש איקס פחות אחת, וגי של איקס שווה איקס בריבוע ועוד שתיים, ונחשב באיקס שווה שתיים."),
    P("קודם $f$: שלוש כפול שתיים פחות אחת, חמש.", do=show("fl-i0", "fl-a1", "fl-i1", "fl-a2", "fl-i2"),
      say="קודם אף: שלוש כפול שתיים פחות אחת, חמש."),
    P("ואחר כך $g$ על החמש: חמש בריבוע ועוד שתיים, עשרים ושבע.", do=show("fl-a3", "fl-i3", "fl-a4", "fl-i4"),
      say="ואחר כך גי על החמש: חמש בריבוע ועוד שתיים, עשרים ושבע."),
    P("זה $(g\\circ f)(2)=g(f(2))=27$.", do=show("i-c2"),
      say="זה גי מורכבת עם אף, בשתיים, שווה גי של אף של שתיים, שווה עשרים ושבע."),
    P("מה קורה בסדר ההפוך? קודם $g$: שתיים בריבוע ועוד שתיים, שש.", do=hide("fl") + show("fb-i0", "fb-a1", "fb-i1", "fb-a2", "fb-i2"),
      say="מה קורה בסדר ההפוך? קודם גי: שתיים בריבוע ועוד שתיים, שש."),
    P("ואז $f$ על השש: שלוש כפול שש פחות אחת, שבע עשרה.", do=show("fb-a3", "fb-i3", "fb-a4", "fb-i4"),
      say="ואז אף על השש: שלוש כפול שש פחות אחת, שבע עשרה."),
    P("עשרים ושבע מול שבע עשרה. ההרכבה אינה חילופית.", do=show("i-c3"), hold=0.4),
], stage=f'<div class="fn-stack"><div style="position:relative;width:900px;height:200px">'
         f'<div style="position:absolute;left:0;right:0;top:20px">{FL}</div>'
         f'<div style="position:absolute;left:0;right:0;top:20px">{FLB}</div></div></div>',
   panel=st.card("i-c1", "rule", "🔑 $f:A\\to B$, $g:B\\to C$ $\\Rightarrow$ $g\\circ f:A\\to C$")
         + st.card("i-c2", "ex", "$(g\\circ f)(x)=g(f(x))$: <b>קודם $f$</b>, אחר כך $g$")
         + st.card("i-c3", "trap", "⚠️ $g\\circ f\\ne f\\circ g$: $27$ מול $17$"))

fin = Scene("finite", "הרכבה על קבוצות סופיות", [
    P("בקבוצות סופיות אפשר לעקוב אחרי כל איבר. נתונה $f$ מארבעה איברים אל $a,b,c$, ואחריה $g$ אל אפס, אחת.",
      say="בקבוצות סופיות אפשר לעקוב אחרי כל איבר. נתונה אף מארבעה איברים אל אֵיי, בִּי, סִי, ואחריה גי אל אפס, אחת.",
      do=show("tb-r0", "tb-r1", "tb-r2", "tb-r3")),
    P("הערכים של $g$: מ-$a$ לאחת, מ-$b$ לאפס, מ-$c$ לאחת.", do=show("fi-c1"),
      say="הערכים של גי: מאֵיי לאחת, מבִּי לאפס, מסִי לאחת."),
    P("אחת הולך ל-$b$, ו-$b$ הולך לאפס. לכן אחת הולך לאפס.", do=show("fi-c2"),
      say="אחת הולך לבִּי, ובִּי הולך לאפס. לכן אחת הולך לאפס."),
    P("ושלושת האחרים: כולם מגיעים לאחת. אפשר גם לעקוב על המפה, חץ אחרי חץ.", do=show("fi-c3")),
    P("שימו לב: ההרכבה יכולה להיות לא חד-חד-ערכית, גם אם אחת מהן כן.", do=show("fi-c4"), hold=0.4),
], stage=f'<div class="fn-stack">{TAB}</div>',
   panel=st.card("fi-c1", "ex", "$g(a)=1,\\ g(b)=0,\\ g(c)=1$")
         + st.card("fi-c2", "ex", "$1\\mapsto b\\mapsto0$")
         + st.card("fi-c3", "plain", "$2,3,4\\mapsto1$")
         + st.card("fi-c4", "trap", "⚠️ הרכבה של שתי פונקציות עוקבת אחרי <b>כל</b> איבר"))

props = Scene("props", "מה אפשר להסיק", [
    P("עכשיו שאלה מעניינת: אם ההרכבה חד-חד-ערכית, מה זה אומר על $f$ ועל $g$?",
      say="עכשיו שאלה מעניינת: אם ההרכבה חד-חד-ערכית, מה זה אומר על אף ועל גי?", do=show("pr1")),
    P("נניח שההרכבה חד-חד-ערכית, ושהערכים של $f$ בשני איברים שווים.",
      say="נניח שההרכבה חד-חד-ערכית, ושהערכים של אף בשני איברים שווים.", do=show("pi-1")),
    P("מפעילים עליהם את $g$, ומקבלים ערכים שווים גם בהרכבה.", do=show("pi-2", "pi-3"),
      say="מפעילים עליהם את גי, ומקבלים ערכים שווים גם בהרכבה."),
    P("ההרכבה חד-חד-ערכית, ולכן האיברים שווים. כלומר $f$ חד-חד-ערכית.", do=show("pi-4", "pp-c1"),
      say="ההרכבה חד-חד-ערכית, ולכן האיברים שווים. כלומר אף חד-חד-ערכית."),
    P("והפונקציה החיצונית? $g$ שולחת גם את $a$ וגם את $c$ לאפס, ולכן היא לא חד-חד-ערכית.",
      say="והפונקציה החיצונית? בדוגמה הזו הרכבה חד-חד-ערכית, אבל גי לא חד-חד-ערכית: גי של אֵיי שווה גי של סִי.",
      do=show("mg-ex-0-0", "mg-ex-2-0")),
    P("וגם $f$ לא חייבת להיות על: ל-$c$ אף איבר לא הגיע.", do=show("mf-rb-2", "pp-c2"),
      say="וגם אף לא חייבת להיות על: לסִי אף איבר לא הגיע."),
    P("עכשיו ההרכבה על. ניקח $f$ משלושה איברים אל $a,b$, ו-$g$ מ-$a,b$ אל אפס, אחת.",
      say="עכשיו ההרכבה על. ניקח אף משלושה איברים אל אֵיי, בִּי, וגי מאֵיי, בִּי אל אפס, אחת.",
      do=hide("pr1", *[f"pi-{i}" for i in range(1, 5)]) + show("pr2", "po-1")),
    P("ההרכבה על: כל ערך סופי הוא $g$ של משהו, והמשהו הזה הוא $f$ של איבר.", do=show("po-2", "po-3", "po-4", "pp-c3"),
      say="ההרכבה על: כל ערך בסוף הוא גי של משהו, והמשהו הזה הוא אף של איבר."),
    P("לכן $g$ על. ו-$f$ כאן לא חד-חד-ערכית, ולא צריכה להיות.", do=show("mf3-ex-0-0", "mf3-ex-1-0", "pp-c4"),
      say="לכן גי על. ואף כאן לא חד-חד-ערכית, ולא צריכה להיות.", hold=0.4),
], stage=f'<div class="fn-stack"><div style="position:relative;width:1000px;height:560px">'
         f'<div style="position:absolute;left:0;top:0;width:100%">{PAIR1}'
         f'<div style="margin-top:8px">{PI}</div></div>'
         f'<div style="position:absolute;left:0;top:0;width:100%">{PAIR2}'
         f'<div style="margin-top:8px">{PO}</div></div></div></div>',
   panel=st.card("pp-c1", "rule", "🔑 $g\\circ f$ חח\"ע $\\Rightarrow$ $f$ חח\"ע")
         + st.card("pp-c2", "trap", "⚠️ אבל $g$ לא חייבת להיות חח\"ע, ו-$f$ לא חייבת להיות על")
         + st.card("pp-c3", "rule", "🔑 $g\\circ f$ על $\\Rightarrow$ $g$ על")
         + st.card("pp-c4", "trap", "⚠️ אבל $f$ לא חייבת להיות חח\"ע"))
# the two blocks share one spot: make the second block's lines start hidden together with its pair (pr2 is hidden)
props.stage = props.stage.replace('class="fn-row h" id="pr2"', 'class="fn-row h" id="pr2"')

inverse = Scene("inverse", "הפוכה של הרכבה", [
    P("ועכשיו ההפוכה של הרכבה. ניקח $f(x)=2x+1$ ו-$g(x)=x-4$.",
      say="ועכשיו ההפוכה של הרכבה. ניקח אף של איקס שווה שתיים איקס ועוד אחת, וגי של איקס שווה איקס פחות ארבע.",
      do=show("iv-1")),
    P("ההרכבה היא שתיים איקס ועוד אחת, פחות ארבע: שתיים איקס פחות שלוש.", say="ההרכבה היא שתיים איקס ועוד אחת, פחות ארבע: שתיים איקס פחות שלוש."),
    P("מבודדים: $x$ שווה $y$ ועוד שלוש, חלקי שתיים. זו ההפוכה.", do=show("iv-2"),
      say="מבודדים: איקס שווה וואי ועוד שלוש, חלקי שתיים. זו ההפוכה."),
    P("אפשר גם בלי לחשב את ההרכבה. ההפוכה של $g$ מוסיפה ארבע, וההפוכה של $f$ מחסרת אחת ומחלקת בשתיים.",
      say="אפשר גם בלי לחשב את ההרכבה. ההפוכה של גי מוסיפה ארבע, וההפוכה של אף מחסרת אחת ומחלקת בשתיים.",
      do=show("iv-3", "iv-4")),
    P("ההרכבה ההפוכה מבטלת בסדר הפוך: קודם מבטלים את $g$, ואחר כך את $f$.",
      say="ההרכבה ההפוכה מבטלת בסדר הפוך: קודם מבטלים את גי, ואחר כך את אף.", do=show("iv-5", "v-c1")),
    P("מקבלים שוב וואי ועוד שלוש, חלקי שתיים. שתי הדרכים מסכימות.", do=show("v-c2"),
      say="מקבלים שוב וואי ועוד שלוש, חלקי שתיים. שתי הדרכים מסכימות."),
    P("כמו גרביים ונעליים: לובשים גרביים ואז נעליים, ופושטים קודם נעליים.", do=show("v-c3")),
    P("המלכודת: לבטל באותו סדר. $g^{-1}\\circ f^{-1}$ נותן וואי ועוד שבע, חלקי שתיים, וזה לא נכון.",
      say="המלכודת: לבטל באותו סדר. גי הפוכה מורכבת עם אף הפוכה נותן וואי ועוד שבע, חלקי שתיים, וזה לא נכון.",
      do=show("v-c4"), hold=0.4),
], stage=f'<div class="fn-stack">{INV}</div>',
   panel=st.card("v-c1", "rule", "🔑 $(g\\circ f)^{-1}=f^{-1}\\circ g^{-1}$")
         + st.card("v-c2", "ex", "$\\dfrac{y+3}{2}$ בשתי הדרכים")
         + st.card("v-c3", "plain", "פושטים קודם את הדבר האחרון שלבשנו")
         + st.card("v-c4", "trap", "⚠️ $g^{-1}\\circ f^{-1}$ נותן $\\dfrac{y+7}{2}$"))

STEM = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>$f(x)=2x+1$ ו-$g(x)=x^3$ על $\\mathbb{R}$. '
        'חשבו את $g\\circ f$ ואת $f\\circ g$, והראו שהן שונות. האם $g\\circ f$ הפיכה? מצאו את ההפוכה.</div>')
exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: שתי פונקציות על הממשיים. מחשבים את שתי ההרכבות, ובודקים הפיכות.",
      say="שאלה בסגנון מבחן: שתי פונקציות על הממשיים, אף של איקס שווה שתיים איקס ועוד אחת, וגי של איקס שווה איקס בשלישית. מחשבים את שתי ההרכבות, ובודקים הפיכות."),
    P("$g\\circ f$: קודם $f$, אחר כך $g$. מעלים את שתיים איקס ועוד אחת בחזקת שלוש.",
      say="גי מורכבת עם אף: קודם אף, אחר כך גי. מעלים את שתיים איקס ועוד אחת בחזקת שלוש.", do=show("ex-1")),
    P("$f\\circ g$: קודם מעלים בשלישית, אחר כך כופלים בשתיים ומוסיפים אחת.",
      say="אף מורכבת עם גי: קודם מעלים בשלישית, אחר כך כופלים בשתיים ומוסיפים אחת.", do=show("ex-2")),
    P("איך נראה שהן שונות? מספיק מקום אחד. באחת, האחת נותנת עשרים ושבע, והשנייה נותנת שלוש.",
      say="איך נראה שהן שונות? מספיק מקום אחד. באחת, האחת נותנת עשרים ושבע, והשנייה נותנת שלוש.", do=show("ex-3")),
    P("עכשיו הפיכות. $f$ חד-חד-ערכית ועל, וגם $g$: שתיהן הפיכות על הממשיים.",
      say="עכשיו הפיכות. אף חד-חד-ערכית ועל, וגם גי: שתיהן הפיכות על הממשיים.", do=show("e-c1")),
    P("ולכן ההרכבה $g\\circ f$ הפיכה, וההפוכה שלה היא $f^{-1}\\circ g^{-1}$.", do=show("ex-4"),
      say="ולכן ההרכבה גי מורכבת עם אף הפיכה, וההפוכה שלה היא אף הפוכה מורכבת עם גי הפוכה."),
    P("קודם $g^{-1}$: שורש שלישי. ואז $f^{-1}$: מחסרים אחת ומחלקים בשתיים.", do=show("ex-5"),
      say="קודם גי הפוכה: שורש שלישי. ואז אף הפוכה: מחסרים אחת ומחלקים בשתיים.", hold=0.3),
    P("המלכודת: לכתוב $g^{-1}\\circ f^{-1}$, כלומר לבטל באותו סדר. צריך סדר הפוך.",
      say="המלכודת: לכתוב גי הפוכה מורכבת עם אף הפוכה, כלומר לבטל באותו סדר. צריך סדר הפוך.", do=show("e-t"), hold=0.5),
], stage=f'<div class="fn-stack">{EX}</div>',
   panel=STEM + st.card("e-c1", "rule", "🔑 הרכבה של הפיכות היא הפיכה")
         + st.card("e-t", "trap", "⚠️ מבטלים בסדר <b>הפוך</b>"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: $(g\\circ f)(x)=g(f(x))$. קודם הפנימית, אחר כך החיצונית.", do=show("r-1"),
      say="לסיכום: גי מורכבת עם אף, באיקס, שווה גי של אף של איקס. קודם הפנימית, אחר כך החיצונית."),
    P("ההרכבה אינה חילופית.", do=show("r-2")),
    P("אם ההרכבה חד-חד-ערכית, הפנימית כזו. אם ההרכבה על, החיצונית על.", do=show("r-3")),
    P("וההפוכה של הרכבה מבטלת בסדר הפוך. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage='<div class="fn-stack"><div class="fn-big">$(g\\circ f)^{-1}=f^{-1}\\circ g^{-1}$</div></div>',
   panel=st.card("r-1", "rule", "🔑 הפנימית קודם")
         + st.card("r-2", "plain", "$g\\circ f\\ne f\\circ g$")
         + st.card("r-3", "plain", "חח\"ע: הפנימית. על: החיצונית")
         + st.card("r-4", "trap", "⚠️ הפוכה: בסדר הפוך"))

VIDEO = Video("F05", "functions", "הרכבת פונקציות", [title, idea, fin, props, inverse, exam, recap], bank={})
