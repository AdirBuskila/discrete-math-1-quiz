# -*- coding: utf-8 -*-
"""F08 · בוס: שאלות מבחן אמיתיות בפונקציות — video script (build: tools/video/vid.py F08).

Boss walkthrough of three exam-style parts. Source: courses/functions/C08.js (lesson + goal; boss: true).
 A. original בסגנון מבחן (bank={} for this part): f(x) = (2x-1)/(x+3) on R \\ {-3}: injective (cross-multiplying gives
    7*x1 = 7*x2), not onto R (the value 2 has no preimage), onto R \\ {2} with the inverse (3y+1)/(2-y).
 B. 19S-A-Q1e: define "onto" and count the onto f:{1..5} -> {1..5} with f({1,2}) = {1,2} (equal finite sets: onto =
    invertible, 2! * 3! = 12). Not a quiz item (vid.py checks this id against every guided quiz and boss).
 C. original בסגנון מבחן: f:{1..6} -> {1..8}, how many are injective and how many are not (8*7*6*5*4*3 = 20160, 8^6 - 20160).
Not used on purpose: the six boss items (18A-A-Q1a, 23A-A-Q1c, 23A-B-Q1c, 26A-A-Q5b, 26A-A-Q4b, 19A-A-Q4c) and every other
quiz item of the course; 22A-A-Q7b / 22A-B-Q7b are content twins of the C03 / C04 quiz items and 19S-A-Q4c is F06's anchor.
Everything below is checked with sympy or by brute force.
"""
import itertools
import math
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_functions as w
import w_induction as wi
import w_counting as wc

# ---------------------------------------------------------------- part A: f(x) = (2x-1)/(x+3) on R \ {-3}
x, x1, x2, y = sp.symbols("x x1 x2 y")
f = lambda t: (2 * t - 1) / (t + 3)
assert sp.expand((2 * x1 - 1) * (x2 + 3) - (2 * x2 - 1) * (x1 + 3)) == 7 * x1 - 7 * x2
assert sp.solve(sp.Eq(f(x), 2), x) == []                                   # 2 has no preimage
inv = (3 * y + 1) / (2 - y)
assert sp.simplify(f(inv) - y) == 0 and sp.simplify(inv.subs(y, f(x)) - x) == 0
assert sp.solve(sp.Eq(inv, -3), y) == []                                   # the preimage is never -3 (it is in the domain)
assert sp.solve(sp.Eq(y, f(x)), x) == [(3 * y + 1) / (2 - y)] or sp.simplify(sp.solve(sp.Eq(y, f(x)), x)[0] - inv) == 0
# numeric: never attains 2, attains other values
vals = {sp.Rational(f(sp.Rational(k, 2))) for k in range(-200, 201) if k != -6}
assert 2 not in vals and len(vals) == 400

# ---------------------------------------------------------------- part B: 19S-A-Q1e
Q = BANK["19S-A-Q1e"]
S5 = list(range(1, 6))
cntB = sum(1 for g in w.functions(S5, S5) if w.surjective(g, S5) and {g[1], g[2]} == {1, 2})
assert cntB == 12 == math.factorial(2) * math.factorial(3)
assert all(w.injective(g) for g in w.functions(S5, S5) if w.surjective(g, S5))   # equal finite sets
assert sum(1 for g in w.functions(S5, S5) if w.surjective(g, S5)) == 120          # all onto functions: 5!
assert sum(1 for g in w.functions(S5, S5) if w.surjective(g, S5) and {g[1], g[2]} == {1, 2}
           and {g[3], g[4], g[5]} == {3, 4, 5}) == 12                              # f(A-X) = A-X is forced

# ---------------------------------------------------------------- part C: {1..6} -> {1..8}
D6, C8 = list(range(1, 7)), list(range(1, 9))
allC = sum(1 for _ in w.functions(D6, C8))
injC = sum(1 for g in w.functions(D6, C8) if w.injective(g))
assert allC == 8 ** 6 == 262144 and injC == 8 * 7 * 6 * 5 * 4 * 3 == 20160 == math.perm(8, 6)
assert allC - injC == 241984

# ---------------------------------------------------------------- figures
INJ = wi.lines("in", [("1", "נניח", "\\dfrac{2x_1-1}{x_1+3}=\\dfrac{2x_2-1}{x_2+3}"),
                      ("2", "מכפילים", "(2x_1-1)(x_2+3)=(2x_2-1)(x_1+3)"),
                      ("3", "פותחים", "2x_1x_2+6x_1-x_2-3=2x_1x_2+6x_2-x_1-3"),
                      ("4", "מצמצמים", "7x_1=7x_2"),
                      ("5", "לכן", "x_1=x_2")])
ONT = wi.lines("on", [("1", "נחפש מקור ל-$2$", "\\dfrac{2x-1}{x+3}=2"),
                      ("2", "מכפילים", "2x-1=2x+6"),
                      ("3", "מקבלים", "-1=6"),
                      ("4", "לכן", "2\\notin f(A)")])
IMG = wi.lines("im", [("1", "יהי $y\\ne2$", "y=\\dfrac{2x-1}{x+3}"),
                      ("2", "מכפילים", "y(x+3)=2x-1"),
                      ("3", "מבודדים", "x(y-2)=-1-3y"),
                      ("4", "המקור", "x=\\dfrac{3y+1}{2-y}"),
                      ("5", "ההפוכה", "f^{-1}(y)=\\dfrac{3y+1}{2-y}")])
SL = wc.slots("sl", ["2", "6"], labels=["$S_{\\{1,2\\}}$", "$S_{\\{3,4,5\\}}$"], result="$2!\\cdot3!=12$")
SL = SL.replace("$S_{\\{1,2\\}}$", "על $\\{1,2\\}$").replace("$S_{\\{3,4,5\\}}$", "על $\\{3,4,5\\}$")
SC = wc.slots("sc", ["8", "7", "6", "5", "4", "3"], labels=[f"$f({i})$" for i in range(1, 7)],
              result="$8\\cdot7\\cdot6\\cdot5\\cdot4\\cdot3=20160$")

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("זו רמת הבוס של הפונקציות. נפתור שאלות בסגנון המבחנים."),
    P("נראה הוכחת חד-חד-ערכיות, בדיקת על ובחירת טווח, הפיכה, וגם שני תרגילי ספירה."),
    P("בכל שאלה נסמן את הדרך ואת המלכודת.", hold=0.4),
], stage='<div class="kicker">F08 · פונקציות · בוס</div><h1>בוס: שאלות מבחן בפונקציות</h1>'
         '<p>הגדרות, הוכחת חד-חד-ערכיות ועל, הפיכות, וספירת פונקציות: שלוש שאלות מלאות.</p>', layout="title")

plan = Scene("plan", "הדרך", [
    P("לפני שמתחילים, הדרך. כל שאלה בפונקציות מתחילה מהגדרה.", do=show("p-1")),
    P("חד-חד-ערכית: מניחים ערכים שווים ומגיעים לאיברים שווים.", do=show("p-2")),
    P("על: לוקחים ערך כללי ומציגים מקור בתחום, או מראים ערך אחד בלי מקור.", do=show("p-3")),
    P("הפיכה: חד-חד-ערכית וגם על, והטווח הוא התמונה.", do=show("p-4")),
    P("ובספירה: מתרגמים את התנאי לבחירות, ומשלימים כשצריך.", do=show("p-5"), hold=0.4),
], stage='<div class="fn-stack">'
         '<div id="p-1" class="fn-chip h">קודם ההגדרה, אחר כך החישוב</div>'
         '<div id="p-2" class="fn-chip h">חח"ע: $f(x_1)=f(x_2)\\Rightarrow x_1=x_2$</div>'
         '<div id="p-3" class="fn-chip h">על: לכל $b$ יש $a$ עם $f(a)=b$</div>'
         '<div id="p-4" class="fn-chip h">הפיכה = חח"ע + על</div>'
         '<div id="p-5" class="fn-chip h">ספירה: בחירות בלתי תלויות, משלימים</div></div>',
   panel=st.card("pl-c", "rule", "🔑 לכתוב את ההגדרה <b>לפני</b> שמחשבים"))
plan.panel = plan.panel.replace('id="pl-c" class="card rule h"', 'id="pl-c" class="card rule"')

STEM_A = ('<div class="qstem"><span class="qid">בסגנון מבחן · חלק א</span>$f:\\mathbb{R}\\setminus\\{-3\\}\\to\\mathbb{R}$, '
          '$f(x)=\\dfrac{2x-1}{x+3}$. (א) הוכיחו ש-$f$ חד-חד-ערכית. (ב) האם $f$ על? '
          '(ג) מצאו טווח שבו $f$ הפיכה, ואת $f^{-1}$.</div>')
parta = Scene("a1", "חלק א: חד-חד-ערכיות", [
    P("שאלה ראשונה: שבר שבו המכנה הוא איקס ועוד שלוש, על הממשיים בלי מינוס שלוש.",
      say="שאלה ראשונה: אף של איקס שווה שתיים איקס פחות אחת, חלקי איקס ועוד שלוש, על הממשיים בלי מינוס שלוש."),
    P("סעיף א: חד-חד-ערכית. מניחים שני איברים כלליים עם אותו ערך.", do=show("in-1")),
    P("המכנים לא אפס, כי מינוס שלוש לא בתחום. לכן מכפילים בהצלבה.", do=show("in-2")),
    P("פותחים סוגריים. האיבר $2x_1x_2$ מופיע בשני האגפים, ושלוש מינוס מבטל את עצמו.", do=show("in-3"),
      say="פותחים סוגריים. האיבר שתיים איקס אחת איקס שתיים מופיע בשני האגפים, וגם מינוס שלוש מופיע בשניהם."),
    P("מה שנשאר: שבע $x_1$ שווה שבע $x_2$.", do=show("in-4"), say="מה שנשאר: שבע איקס אחת שווה שבע איקס שתיים."),
    P("מחלקים בשבע ומקבלים שוויון איברים. $f$ חד-חד-ערכית.", do=show("in-5", "a-c1"), hold=0.4),
    P("המלכודת: לשכוח לציין שהמכנה אינו אפס. בלי זה ההכפלה לא מוצדקת.", do=show("a-c2"), hold=0.4),
], stage=f'<div class="fn-stack">{INJ}</div>',
   panel=STEM_A + st.card("a-c1", "rule", "✓ חח\"ע: $7x_1=7x_2\\Rightarrow x_1=x_2$")
         + st.card("a-c2", "trap", "⚠️ מכפילים רק במכנה שאינו אפס"))

partb = Scene("a2", "חלק א: על והפיכה", [
    P("סעיף ב: האם $f$ על הממשיים? ננסה למצוא מקור לערך שתיים.", do=show("on-1")),
    P("מכפילים: שתיים $x$ פחות אחת שווה שתיים $x$ ועוד שש.", do=show("on-2"),
      say="מכפילים: שתיים איקס פחות אחת שווה שתיים איקס ועוד שש."),
    P("האיקסים מתבטלים, ונשאר מינוס אחת שווה שש. זה בלתי אפשרי.", do=show("on-3")),
    P("לכן לשתיים אין מקור, ו-$f$ לא על הממשיים.", do=show("on-4", "b-c1"), hold=0.4),
    P("סעיף ג: נבחר טווח. הטווח הוא התמונה: כל הממשיים חוץ משתיים. נוכיח.",
      do=hide(*[f"on-{i}" for i in range(1, 5)]) + show("im-1")),
    P("לוקחים ערך $y$ שונה משתיים, ומחפשים מקור.", do=show("im-2")),
    P("מבודדים את $x$: $x$ כפול $y$ פחות שתיים, שווה מינוס אחת פחות שלוש $y$.", do=show("im-3"),
      say="מבודדים את איקס: איקס כפול, בסוגריים, וואי פחות שתיים, שווה מינוס אחת פחות שלוש וואי."),
    P("מחלקים ב-$y$ פחות שתיים, שאינו אפס. מקבלים מקור מפורש.", do=show("im-4"),
      say="מחלקים בוואי פחות שתיים, שאינו אפס. מקבלים מקור מפורש."),
    P("והמקור הזה לא יכול להיות מינוס שלוש, אז הוא בתחום. לכן $f$ על כל הממשיים חוץ משתיים.", do=show("b-c2"),
      say="והמקור הזה לא יכול להיות מינוס שלוש, אז הוא בתחום. לכן אף על כל הממשיים חוץ משתיים."),
    P("חד-חד-ערכית ועל, ולכן הפיכה. והמקור הוא בדיוק ההפוכה.", do=show("im-5", "b-c3"), hold=0.4),
    P("המלכודת: להשאיר את הטווח כל הממשיים. אז $f$ לא הפיכה, כי חסר מקור לשתיים.", do=show("b-c4"), hold=0.5),
], stage=f'<div class="fn-stack"><div style="position:relative;width:1000px;height:420px">'
         f'<div style="position:absolute;left:0;top:0;width:100%">{ONT}</div>'
         f'<div style="position:absolute;left:0;top:0;width:100%">{IMG}</div></div></div>',
   panel=STEM_A + st.card("b-c1", "trap", "✗ $2$ בלי מקור: לא על $\\mathbb{R}$")
         + st.card("b-c2", "ex", "$\\dfrac{3y+1}{2-y}\\ne-3$ לכל $y$: בתחום")
         + st.card("b-c3", "rule", "🔑 $f:\\mathbb{R}\\setminus\\{-3\\}\\to\\mathbb{R}\\setminus\\{2\\}$ הפיכה")
         + st.card("b-c4", "trap", "⚠️ הטווח משנה את התשובה"))

STEM_B = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>הגדירו פונקציה על. כמה פונקציות $f:\\{{1,\\dots,5\\}}\\to\\{{1,\\dots,5\\}}$ '
          'הן על וגם מקיימות $f(\\{1,2\\})=\\{1,2\\}$?</div>')
exam = Scene("exam", "חלק ב: שאלה אמיתית", [
    P("שאלה שנייה, ממבחן אמיתי: להגדיר פונקציה על, ולספור פונקציות על עם תנאי על שני האיברים הראשונים.",
      say="שאלה שנייה, ממבחן אמיתי: להגדיר פונקציה על, ולספור פונקציות על מחמש איברים אל חמש איברים, עם תנאי על שני האיברים הראשונים."),
    P("ההגדרה: לכל ערך בטווח קיים מקור בתחום.", do=show("e-1")),
    P("התחום והטווח הם אותה קבוצה סופית. לכן פונקציה על היא גם חד-חד-ערכית, כלומר הפיכה.", do=show("e-2")),
    P("עכשיו התנאי: התמונה של אחת, שתיים היא אחת, שתיים.", do=show("e-3"),
      say="עכשיו התנאי: התמונה של הקבוצה אחת, שתיים היא הקבוצה אחת, שתיים."),
    P("כי הפונקציה חד-חד-ערכית, שלוש, ארבע וחמש חייבים להישאר בין עצמם.", do=show("e-4")),
    P("על אחת, שתיים: שתי עצרת, שתיים. על שלוש, ארבע, חמש: שלוש עצרת, שש.", do=show("sl-v0", "sl-t0", "sl-v1")),
    P("מכפילים: שנים עשר.", do=show("sl-eq"), hold=0.3),
    P("המלכודת: לענות מאה ועשרים, שזה כל התמורות. או לשכוח שהתנאי מכריח גם את השאר.", do=show("e-t"), hold=0.5),
], stage='<div class="fn-stack">'
         '<div id="e-1" class="fn-chip h">על: לכל $b$ קיים $a$ עם $f(a)=b$</div>'
         '<div id="e-2" class="fn-chip h">$|A|=|B|=5$: על $\\iff$ הפיכה</div>'
         '<div id="e-3" class="fn-chip h">$f(\\{1,2\\})=\\{1,2\\}$</div>'
         '<div id="e-4" class="fn-chip h">$\\Rightarrow\\ f(\\{3,4,5\\})=\\{3,4,5\\}$</div>'
         + SL + '</div>',
   panel=STEM_B + st.card("e-t", "trap", "⚠️ $5!=120$ סופר גם תמורות שלא מקיימות את התנאי"))

STEM_C = ('<div class="qstem"><span class="qid">בסגנון מבחן · חלק ג</span>כמה פונקציות $f:\\{1,\\dots,6\\}\\to\\{1,\\dots,8\\}$ '
          'חד-חד-ערכיות, וכמה אינן?</div>')
partc = Scene("c", "חלק ג: ספירה", [
    P("שאלה שלישית, קצרה: כמה פונקציות חד-חד-ערכיות מקבוצה של שישה איברים אל קבוצה של שמונה.",
      say="שאלה שלישית, קצרה: כמה פונקציות חד-חד-ערכיות מקבוצה של שישה איברים אל קבוצה של שמונה איברים, וכמה לא."),
    P("לאיבר הראשון שמונה ערכים, ולכל אחד הבא ערך אחד פחות.", do=show("sc-v0", "sc-t0", "sc-v1", "sc-t1", "sc-v2")),
    P("שמונה, שבע, שש, חמש, ארבע, שלוש.", do=show("sc-t2", "sc-v3", "sc-t3", "sc-v4", "sc-t4", "sc-v5")),
    P("המכפלה היא עשרים אלף מאה ושישים.", do=show("sc-eq")),
    P("עכשיו אלה שאינן חד-חד-ערכיות. כל הפונקציות הן שמונה בחזקת שש.", do=show("c-1")),
    P("מכל הפונקציות מורידים את החד-חד-ערכיות: מאתיים שישים ושניים אלף, פחות עשרים אלף.",
      say="מכל הפונקציות מורידים את החד-חד-ערכיות: מאתיים שישים ושניים אלף וקצת, פחות עשרים אלף ומאה ושישים.",
      do=show("c-2")),
    P("התוצאה: מאתיים ארבעים ואחד אלף ותשע מאות שמונים וארבע.", do=show("c-3"), hold=0.4),
], stage=f'<div class="fn-stack">{SC}'
         '<div id="c-1" class="fn-med h">$8^6=262144$</div>'
         '<div id="c-2" class="fn-med h">$262144-20160$</div>'
         '<div id="c-3" class="fn-big h">$=241984$</div></div>',
   panel=STEM_C + st.card("c-c", "rule", "🔑 לא חח\"ע = הכול $-$ החח\"ע"))
partc.panel = partc.panel.replace('id="c-c" class="card rule h"', 'id="c-c" class="card rule"')

recap = Scene("recap", "סיכום", [
    P("סיימנו שלוש שאלות. בכל אחת התחלנו מההגדרה.", do=show("r-1")),
    P("חד-חד-ערכית: ערכים שווים נותנים איברים שווים. על: מקור לכל ערך, או ערך אחד בלי מקור.", do=show("r-2")),
    P("הפיכה: שניהם, והטווח הוא התמונה. ועל קבוצות סופיות באותו גודל, על שקולה להפיכה.", do=show("r-3")),
    P("ובספירה: מתרגמים לבחירות, מכפילים, ומשלימים. כל הכבוד, סיימתם את הפונקציות.", do=show("r-4"), hold=0.6),
], stage='<div class="fn-stack"><div class="fn-big">$f$ הפיכה $\\iff$ חד-חד-ערכית וגם על</div></div>',
   panel=st.card("r-1", "rule", "🔑 קודם ההגדרה")
         + st.card("r-2", "plain", "חח\"ע: הוכחה כללית. על: מקור מפורש")
         + st.card("r-3", "plain", "הפיכה: הטווח הוא התמונה")
         + st.card("r-4", "trap", "⚠️ $f(X)=X$ בהפיכה: מכפלת עצרות"))

VIDEO = Video("F08", "functions", "בוס: שאלות מבחן בפונקציות", [title, plan, parta, partb, exam, partc, recap],
              bank={"19S-A-Q1e": None})
