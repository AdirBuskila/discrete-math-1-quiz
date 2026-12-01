# -*- coding: utf-8 -*-
"""K04 · פונקציות, יחסים וסדרות עולות — video script (build: tools/video/vid.py K04).

Source: courses/counting/C04.js (lesson + goal). Exam anchor: 19S-A-Q4b (strictly decreasing f:{1,2,3,4}→{1,...,6}:
C(6,4) = 15), which no guided quiz uses. Not used on purpose: every C04 quiz item (functions {1,2,3}→{1..5}, relations
on {1..4}, strictly increasing {1,2,3}→{1..7}, relations on {1,2,3} with |R| <= 2, relations on {1,2,3} that are not
functions), the lesson example (increasing {1,2}→{1..4}), 19A-A-Q4a (relations that are not functions: the C04-Q5
method on other numbers) and the boss item 19A-B-Q4b. The plan's f:{1..4}→{1..3} was dropped: 3^4 = 81 is the
C01-Q1 computation (words of length 4 over 3 letters).
Worked examples (new): f:{1,2,3}→{1,2,3,4} (4^3 = 64); relations on {1,2} (2^4 = 16, exactly two pairs: C(4,2) = 6);
strictly increasing f:{1,2,3}→{1,...,5} (C(5,3) = 10) versus one-to-one (5·4·3 = 60 = 10·3!). Every count is
brute-forced with itertools and asserted.
"""
import math
from itertools import combinations, product
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_counting as w

# ---------------------------------------------------------------- numbers (brute force)
F = list(product(range(1, 5), repeat=3))                     # f = (f(1), f(2), f(3))
assert len(F) == 4**3 == 64

AA = list(product((1, 2), repeat=2))
assert AA == [(1, 1), (1, 2), (2, 1), (2, 2)]
rels = [set(c) for r in range(5) for c in combinations(AA, r)]
assert len(rels) == 2**4 == 16
two = [R for R in rels if len(R) == 2]
assert len(two) == math.comb(4, 2) == 6

G = list(product(range(1, 6), repeat=3))
inc = [f for f in G if f[0] < f[1] < f[2]]
inj = [f for f in G if len(set(f)) == 3]
assert len(inc) == math.comb(5, 3) == 10 and len(inj) == 5 * 4 * 3 == 60 == 10 * math.factorial(3)
assert sorted(tuple(sorted(f)) for f in inc) == sorted(combinations(range(1, 6), 3))   # image set <-> function
assert (2, 3, 5) in inc and len([f for f in inj if set(f) == {2, 3, 5}]) == 6

# exam 19S-A-Q4b: strictly decreasing f:{1,2,3,4}→{1,...,6}
Q = BANK["19S-A-Q4b"]
assert "=15" in Q["solution"] and Q.get("correctId") is None
H = list(product(range(1, 7), repeat=4))
dec = [f for f in H if f[0] > f[1] > f[2] > f[3]]
assert len(dec) == math.comb(6, 4) == math.comb(6, 2) == 15
assert len([f for f in H if len(set(f)) == 4]) == 6 * 5 * 4 * 3 == 360 and len(H) == 6**4 == 1296   # the traps

# ---------------------------------------------------------------- figures
FN = w.slots("fn", ["4", "4", "4"], labels=["$f(1)$", "$f(2)$", "$f(3)$"], result="$4\\cdot4\\cdot4=4^3=64$",
             caption="$f:\\{1,2,3\\}\\to\\{1,2,3,4\\}$")
PAIRS = w.chips("pr", ["(1,1)", "(1,2)", "(2,1)", "(2,2)"], caption="$A\\times A$, &nbsp; $A=\\{1,2\\}$")
INC = w.table("ic", [["$\\{1,2,3\\}$", "$1,2,3$"], ["$\\{1,2,4\\}$", "$1,2,4$"], ["$\\{2,3,5\\}$", "$2,3,5$"],
                     ["$\\dots$", "$\\dots$"]],
              ["קבוצת התמונות", "$f(1),f(2),f(3)$"])
DEC = w.slots("dc", ["$6$", "$5$", "$3$", "$1$"], labels=["$f(1)$", "$f(2)$", "$f(3)$", "$f(4)$"],
              caption="למשל $\\{1,3,5,6\\}$ בסדר יורד")

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>$F$ היא קבוצת כל הפונקציות '
        '<span class="nobr">$f:\\{1,2,3,4\\}\\to\\{1,2,3,4,5,6\\}$</span>. כמה פונקציות מ-$F$ הן יורדות ממש?</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נשתמש בכפל ובבחירה כדי לספור עצמים מתמטיים."),
    P("פונקציות, יחסים, ופונקציות עולות ממש."),
    P("ובסוף נפתור שאלה אמיתית ממבחן.", hold=0.4),
], stage='<div class="kicker">K04 · ספירה וסכומים</div><h1>פונקציות, יחסים וסדרות עולות</h1>'
         '<p>פונקציה היא בחירה של תמונה לכל איבר, יחס הוא תת-קבוצה של זוגות, ופונקציה עולה ממש היא קבוצה.</p>',
   layout="title")

funcs = Scene("funcs", "פונקציות", [
    P("כמה פונקציות יש מהקבוצה אחת, שתיים, שלוש, לקבוצה אחת עד ארבע?", do=show("fn-cap")),
    P("פונקציה נקבעת כשבוחרים תמונה לכל איבר בתחום. לתמונה של אחת יש ארבע אפשרויות.", do=show("fn-v0")),
    P("וגם לתמונה של שתיים ולתמונה של שלוש, בלי תלות במה שנבחר קודם. מותר שתמונות יחזרו.",
      do=show("fn-v1", "fn-v2")),
    P("עקרון הכפל: ארבע בשלישית, 64 פונקציות.", do=show("fn-t0", "fn-t1", "fn-eq", "f-c")),
    P("הכלל: גודל הטווח, בחזקת גודל התחום. הבסיס הוא מספר האפשרויות, והמעריך הוא מספר הבחירות.", do=show("f-t"),
      hold=0.3),
], stage=f'<div class="kt-stack">{FN.replace("kt-cap", "kt-cap h", 1)}</div>',
   panel=st.card("f-c", "rule", "🔑 מספר הפונקציות $f:A\\to B$ הוא $|B|^{|A|}$")
         + st.card("f-t", "trap", "⚠️ לא להפוך: הבסיס הוא הטווח, המעריך הוא התחום"))

rel = Scene("rel", "יחסים", [
    P("יחס על $A$ הוא תת-קבוצה כלשהי של $A\\times A$, קבוצת כל הזוגות הסדורים.",
      say="יחס על אֵיי הוא תת קבוצה כלשהי של אֵיי כפול אֵיי, קבוצת כל הזוגות הסדורים."),
    P("ניקח את $A$ עם שני איברים, אחת ושתיים. יש ארבעה זוגות סדורים.", do=show("pr-cap"),
      say="ניקח את אֵיי עם שני איברים, אחת ושתיים. יש ארבעה זוגות סדורים."),
    P("כל זוג נכנס ליחס או לא: שתיים בחזקת ארבע, שש עשרה יחסים.", do=show("pr-fr-0", "pr-fr-1", "pr-fr-2", "pr-fr-3", "y-1")),
    P("ויחסים עם בדיוק שני זוגות: בוחרים שניים מתוך ארבעה, שש אפשרויות. למשל הזוגות אחת אחת ושתיים אחת.",
      do=hide("pr-fr-0", "pr-fr-2") + show("pr-in-0", "pr-in-2", "y-2")),
    P("באופן כללי: ב-$A\\times A$ יש $|A|^2$ זוגות. לכן $2^{|A|^2}$ יחסים, ומקדם בינומי ליחסים בגודל נתון.",
      do=show("y-c"),
      say="באופן כללי: באֵיי כפול אֵיי יש גודל אֵיי בריבוע זוגות. לכן שתיים בחזקת גודל אֵיי בריבוע יחסים, "
          "ומקדם בינומי ליחסים בגודל נתון.", hold=0.3),
], stage=f'<div class="kt-stack" style="gap:30px">{PAIRS.replace("kt-cap", "kt-cap h", 1)}'
         '<div id="y-1" class="kt-eq h">$2^4=16$</div><div id="y-2" class="kt-eq h">$\\binom42=6$</div></div>',
   panel=st.card("y-c", "rule", "🔑 יחסים על $A$: $2^{|A|^2}$. &nbsp;בגודל $k$ בדיוק: $\\binom{|A|^2}{k}$"))

incr = Scene("incr", "עולות ממש", [
    P("פונקציה עולה ממש: התמונה של אחת קטנה מהתמונה של שתיים, שקטנה מהתמונה של שלוש.",
      do=show("u-def")),
    P("כמה פונקציות עולות ממש יש מאחת, שתיים, שלוש, לאחת עד חמש?"),
    P("הרעיון: נסתכל על קבוצת התמונות. למשל שתיים, שלוש וחמש.", do=show("ic-r2")),
    P("יש רק דרך אחת לסדר אותן בסדר עולה, ולכן הקבוצה קובעת את הפונקציה כולה.", do=show("ic-r0", "ic-r1", "ic-r3")),
    P("וכל קבוצה של שלוש תמונות נותנת פונקציה עולה ממש אחת. לכן בוחרים שלוש מתוך חמש: עשר פונקציות.",
      do=show("u-1", "u-c")),
    P("לעומת זאת, יש 60 פונקציות חד-חד-ערכיות: לכל קבוצת תמונות שלוש עצרת סדרים, ורק אחד מהם עולה.",
      do=show("u-2", "u-t"), say="לעומת זאת, יש 60 פונקציות חד חד ערכיות: לכל קבוצת תמונות שלוש עצרת סדרים, "
                                 "ורק אחד מהם עולה.", hold=0.3),
], stage='<div class="kt-stack" style="gap:26px">'
         '<div id="u-def" class="kt-eq h">$f(1)<f(2)<f(3)$</div>'
         f'{INC}'
         '<div id="u-1" class="kt-eq h">$\\binom53=10$</div>'
         '<div id="u-2" class="kt-eq h">$5\\cdot4\\cdot3=60=10\\cdot3!$</div></div>',
   panel=st.card("u-c", "rule", "🔑 עולה ממש מ-$\\{1,\\dots,m\\}$ ל-$B$: $\\binom{|B|}{m}$. אותו דבר ליורדת ממש")
         + st.card("u-t", "trap", "⚠️ חד-חד-ערכית: $\\frac{|B|!}{(|B|-m)!}$. עולה ממש: אחת מכל $m!$ סדרים"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: כמה פונקציות מאחת עד ארבע, לאחת עד שש, הן **יורדות** ממש?"),
    P("יורדת ממש: התמונה של אחת גדולה מזו של שתיים, וכן הלאה עד ארבע.", do=show("x-def")),
    P("שוב, קבוצת התמונות היא ארבעה מספרים שונים מתוך שש. למשל אחת, שלוש, חמש ושש.", do=show("dc-cap")),
    P("בסדר יורד יש להם דרך אחת: שש, חמש, שלוש, אחת. וזו הפונקציה.", do=show("dc-v0", "dc-v1", "dc-v2", "dc-v3")),
    P("לכן מספר הפונקציות היורדות ממש הוא שש מעל ארבע, שזה כמו שש מעל שתיים: 15.", do=show("x-1", "e-c")),
    P("המלכודת: לספור את כל הפונקציות החד-חד-ערכיות, 360. אלה כל הסדרים של ארבע תמונות, ורק אחד מהם יורד.",
      do=show("e-t1")),
    P("ומלכודת נוספת: שש בחזקת ארבע, 1296. אלה כל הפונקציות, בלי שום תנאי.", do=show("e-t2"), hold=0.4),
], stage='<div class="kt-stack" style="gap:30px">'
         '<div id="x-def" class="kt-eq h">$f(1)>f(2)>f(3)>f(4)$</div>'
         f'{DEC.replace("kt-cap", "kt-cap h", 1)}'
         '<div id="x-1" class="kt-eq h">$\\binom64=\\binom62=15$</div></div>',
   panel=STEM
         + st.card("e-c", "ex", "<b>תשובה</b>: $\\binom64=15$")
         + st.card("e-t1", "trap", "⚠️ $6\\cdot5\\cdot4\\cdot3=360$: כל החד-חד-ערכיות")
         + st.card("e-t2", "trap", "⚠️ $6^4$: כל הפונקציות"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: פונקציה בוחרת תמונה לכל איבר בתחום. גודל הטווח בחזקת גודל התחום.", do=show("r-1")),
    P("יחס הוא תת-קבוצה של הזוגות: שתיים בחזקת מספר הזוגות, ומקדם בינומי לגודל נתון.", do=show("r-2")),
    P("פונקציה עולה ממש, או יורדת ממש, נקבעת על ידי קבוצת התמונות שלה. לכן זו בחירה, ולא סידור.",
      do=show("r-3")),
    P("ואל תבלבלו בינה לבין חד-חד-ערכית. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage='<div class="kt-stack"><div class="kt-big">$|B|^{|A|}$</div><div class="kt-big">$2^{|A|^2}$</div>'
         '<div class="kt-big">$\\binom{|B|}{m}$</div></div>',
   panel=st.card("r-1", "rule", "🔑 פונקציות: $|B|^{|A|}$")
         + st.card("r-2", "rule", "🔑 יחסים: $2^{|A|^2}$")
         + st.card("r-3", "rule", "🔑 עולה ממש: $\\binom{|B|}{m}$")
         + st.card("r-4", "trap", "⚠️ חד-חד-ערכית ≠ עולה ממש"))

VIDEO = Video("K04", "counting", "פונקציות, יחסים וסדרות עולות", [title, funcs, rel, incr, exam, recap],
              bank={"19S-A-Q4b": None})
