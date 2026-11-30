# -*- coding: utf-8 -*-
"""F06 · ספירת פונקציות עם תנאים — video script (build: tools/video/vid.py F06).

Source: courses/functions/C06.js (lesson + goal). Exam anchor: 19S-A-Q4c (injective f:{1,2,3,4} -> {1..6} with
f({1,2}) = {1,2}: 2! * P(4,2) = 24). The condition f(X) = X does not force f(A-X) = A-X here (f is not invertible), but
injectivity does, because 1 and 2 are taken. No guided quiz or boss uses this id.
Not used on purpose: the C06 quiz items (27-6 = 21 for {1,2,3}, invertible f({1,2,3}) = {1,2,3} on 8 elements, f(1) = 1 on
5 elements, injective with f(1) = 5), the lesson's f({1,2}) = {1,2} on {1..6}, the boss items 18B-A-Q4b (7 elements),
19A-A-Q4c (10 elements) and 19A-B-Q4a (10^10 - 10!), and 19S-A-Q4a (6^4, a C01 quiz item).
Worked examples (new): not injective {1,2,3} -> {1..7}: 7^3 - 7*6*5 = 133; invertible f on {1..9} with f({1,2,3,4}) =
{1,2,3,4}: 4! * 5! = 2880 (and the wrong "f(x) = x on X" count 120); injective {1,2,3} -> {1..7} with f(1) even: 3*6*5 = 90.
All counts are brute-forced.
"""
import itertools
import math
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_functions as w
import w_counting as wc

# ---------------------------------------------------------------- not injective: {1,2,3} -> {1..7}
D3, C7 = [1, 2, 3], list(range(1, 8))
allf = list(w.functions(D3, C7))
assert len(allf) == 7 ** 3 == 343
ninj = sum(1 for f in allf if w.injective(f))
assert ninj == 7 * 6 * 5 == 210 == w.inj_count(3, 7)
assert sum(1 for f in allf if not w.injective(f)) == 343 - 210 == 133

# ---------------------------------------------------------------- invertible on {1..9} with f({1,2,3,4}) = {1,2,3,4}
A9, X4 = list(range(1, 10)), {1, 2, 3, 4}
perm_ok = sum(1 for p in itertools.permutations(A9) if set(p[:4]) == X4)
assert perm_ok == math.factorial(4) * math.factorial(5) == 2880
assert all((set(p[:4]) == X4) == (set(p[4:]) == set(range(5, 10))) for p in itertools.permutations(A9))

# not invertible: f(X) = X does not force f(A-X) = A-X
S3 = [1, 2, 3]
const = {1: 1, 2: 1, 3: 1}
assert w.image(const, [1]) == {1} and w.image(const, [2, 3]) == {1} != {2, 3}

# ---------------------------------------------------------------- injective {1,2,3} -> {1..7} with f(1) even
c90 = sum(1 for f in allf if w.injective(f) and f[1] % 2 == 0)
assert c90 == 3 * 6 * 5 == 90

# ---------------------------------------------------------------- exam 19S-A-Q4c
Q = BANK["19S-A-Q4c"]
A4, B6 = [1, 2, 3, 4], list(range(1, 7))
cnt = sum(1 for f in w.functions(A4, B6) if w.injective(f) and {f[1], f[2]} == {1, 2})
assert cnt == 24 == 2 * (4 * 3)
# without the injectivity f(3), f(4) could use 1 and 2 as well
cnt_noinj = sum(1 for f in w.functions(A4, B6) if {f[1], f[2]} == {1, 2})
assert cnt_noinj == 2 * 6 * 6 == 72

# ---------------------------------------------------------------- figures
CH9 = wc.chips("ch", [str(i) for i in A9], caption="$A=\\{1,\\dots,9\\}$")
SL1 = wc.slots("s1", ["24", "120"], labels=["$4!$", "$5!$"], result="$24\\cdot120=2880$")
SL2 = wc.slots("s2", ["3", "6", "5"], labels=["$f(1)$", "$f(2)$", "$f(3)$"], result="$3\\cdot6\\cdot5=90$")
SL3 = wc.slots("s3", ["2", "4", "3"], labels=["$f(1),f(2)$", "$f(3)$", "$f(4)$"], result="$2\\cdot4\\cdot3=24$")
CHX = wc.chips("cx", ["1", "2", "3", "4", "5", "6"], caption="הערכים האפשריים")

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נספור פונקציות שמקיימות תנאי."),
    P("נספור פונקציות שאינן חד-חד-ערכיות, פונקציות הפיכות שמעבירות קבוצה לעצמה, ופונקציות חד-חד-ערכיות עם אילוץ."),
    P("ובסוף נפתור שאלה אמיתית ממבחן.", hold=0.4),
], stage='<div class="kicker">F06 · פונקציות</div><h1>ספירת פונקציות עם תנאים</h1>'
         '<p>שלוש נוסחאות, וכמה טכניקות: משלימים, מפרקים לשתי קבוצות, ובוחרים קודם את האיבר המוגבל.</p>',
    layout="title")

idea = Scene("idea", "שלוש הנוסחאות", [
    P("מתחילים מהנוסחאות הבסיסיות. תחום עם $k$ איברים, וטווח עם $n$ איברים.",
      say="מתחילים מהנוסחאות הבסיסיות. תחום עם קֵיי איברים, וטווח עם אֶן איברים.", do=show("n-1")),
    P("כל הפונקציות: לכל איבר בתחום, $n$ ערכים. בסך הכול $n$ בחזקת $k$.",
      say="כל הפונקציות: לכל איבר בתחום, אֶן ערכים. בסך הכול אֶן בחזקת קֵיי.", do=show("n-2")),
    P("החד-חד-ערכיות: ערך אחד פחות בכל בחירה. $n$ כפול $n$ פחות אחת, וכן הלאה, $k$ גורמים.",
      say="החד-חד-ערכיות: ערך אחד פחות בכל בחירה. אֶן כפול אֶן פחות אחת, וכן הלאה, קֵיי גורמים.", do=show("n-3")),
    P("ההפיכות מקבוצה לעצמה הן פשוט תמורות: $k$ עצרת.",
      say="ההפיכות מקבוצה לעצמה הן פשוט תמורות: קֵיי עצרת.", do=show("n-4")),
    P("ואחרי שיש נוסחאות, הכל תלוי באיך מתרגמים את התנאי לחלוקה.", hold=0.4),
], stage='<div class="fn-stack">'
         '<div id="n-1" class="fn-med h">$|A|=k,\\qquad |B|=n$</div>'
         '<div id="n-2" class="fn-big h">כל הפונקציות: $n^k$</div>'
         '<div id="n-3" class="fn-big h">חח"ע: $n(n-1)\\cdots(n-k+1)$</div>'
         '<div id="n-4" class="fn-big h">הפיכות $A\\to A$: $k!$</div></div>',
   panel=st.card("p-1", "rule", "🔑 תנאי: מתרגמים לבחירות בלתי תלויות"))
idea.panel = idea.panel.replace('id="p-1" class="card rule h"', 'id="p-1" class="card rule"')

neg = Scene("neg", "לא חד-חד-ערכית", [
    P("כמה פונקציות מקבוצה של שלושה איברים אל הקבוצה אחת עד שבע אינן חד-חד-ערכיות?", do=show("a-1")),
    P("לספור ישירות קשה: שני איברים יכולים להתנגש בכמה דרכים. לכן סופרים את המשלים.", do=show("a-c1")),
    P("כל הפונקציות: שבע בחזקת שלוש, שלוש מאות ארבעים ושלוש.", do=show("a-2")),
    P("החד-חד-ערכיות: שבע כפול שש כפול חמש, מאתיים ועשר.", do=show("a-3")),
    P("הפרש: שלוש מאות ארבעים ושלוש פחות מאתיים ועשר, מאה שלושים ושלוש.", do=show("a-4"), hold=0.4),
    P("המלכודת: לשכוח שהחד-חד-ערכיות הן חלק מהכול, ולחשב רק אחת מהן.", do=show("a-c2"), hold=0.4),
], stage='<div class="fn-stack">'
         '<div id="a-1" class="fn-chip h">$\\{1,2,3\\}\\to\\{1,\\dots,7\\}$, לא חח"ע</div>'
         '<div id="a-2" class="fn-big h">$7^3=343$</div>'
         '<div id="a-3" class="fn-big h">$7\\cdot6\\cdot5=210$</div>'
         '<div id="a-4" class="fn-big h">$343-210=133$</div></div>',
   panel=st.card("a-c1", "rule", "🔑 לא חח\"ע = הכול <b>פחות</b> החח\"ע")
         + st.card("a-c2", "trap", "⚠️ החח\"ע מוכלות בכל הפונקציות"))
neg.stage = neg.stage.replace('<div id="a-1" class="fn-chip h">$\\{1,2,3\\}\\to\\{1,\\dots,7\\}$',
                              '<div id="a-1" class="fn-chip h">$\\{1,2,3\\}\\to\\{1,\\dots,7\\}$')

perm = Scene("perm", "הפיכה עם תנאי", [
    P("עכשיו פונקציות הפיכות מהקבוצה אחת עד תשע אל עצמה, שמקיימות: התמונה של אחת עד ארבע היא אחת עד ארבע.",
      say="עכשיו פונקציות הפיכות מהקבוצה אחת עד תשע אל עצמה, שמקיימות: התמונה של הקבוצה אחת עד ארבע היא הקבוצה אחת עד ארבע.",
      do=show("ch-cap")),
    P("ארבעת האיברים הראשונים עוברים בינם לבין עצמם.", do=show(*[f"ch-in-{i}" for i in range(4)])),
    P("וגם: כי הפונקציה חד-חד-ערכית, ארבעת המקומות האלה כבר תפוסים. חמשת האחרים חייבים להישאר בחמישה האחרים.",
      do=show(*[f"ch-fr-{i}" for i in range(4, 9)])),
    P("לכן סופרים בנפרד ומכפילים: על ארבעת הראשונים יש ארבע עצרת, עשרים וארבע.", do=show("s1-v0")),
    P("ועל חמשת האחרים חמש עצרת, מאה ועשרים.", do=show("s1-t0", "s1-v1")),
    P("מכפילים: אלפיים שמונה מאות ושמונים.", do=show("s1-eq"), hold=0.4),
], stage=f'<div class="fn-stack">{CH9}{SL1}</div>',
   panel=st.card("pm-c1", "rule", "🔑 הפיכה עם $f(X)=X$: $|X|!\\cdot|A-X|!$")
         + st.card("pm-c2", "ex", "$X\\to X$ בהתאמה, וגם $A-X\\to A-X$"))
perm.panel = perm.panel.replace('id="pm-c1" class="card rule h"', 'id="pm-c1" class="card rule"').replace('id="pm-c2" class="card ex h"', 'id="pm-c2" class="card ex"')

trap = Scene("trap", "שתי מלכודות", [
    P("מלכודת ראשונה: $f(X)=X$ לא אומר שכל איבר נשאר במקומו.", do=show("t-c1")),
    P("האיברים יכולים להתחלף ביניהם בתוך $X$. לכן ארבע עצרת, ולא אחת.", do=show("t-1")),
    P("אם כל איבר ב-$X$ היה נשאר במקומו, היו רק חמש עצרת פונקציות: מאה ועשרים.", do=show("t-2")),
    P("מלכודת שנייה: בפונקציה שאינה הפיכה, התנאי לא מכריח את השאר להישאר בשאר.", do=show("t-c2")),
    P("דוגמה: הפונקציה הקבועה אחת על אחת, שתיים, שלוש. התמונה של $\\{1\\}$ היא $\\{1\\}$.",
      say="דוגמה: הפונקציה הקבועה אחת על הקבוצה אחת, שתיים, שלוש. התמונה של הקבוצה אחת היא הקבוצה אחת.",
      do=show("t-3")),
    P("אבל שתיים ושלוש לא נשארים בין עצמם: הם הולכים לאחת.", do=show("t-4")),
    P("ולכן בלי הפיכות, צריך להסתכל על התנאי מחדש.", do=show("t-c3"), hold=0.4),
], stage='<div class="fn-stack">'
         '<div id="t-1" class="fn-big h">$4!=24$ ולא $1$</div>'
         '<div id="t-2" class="fn-big h">$f(x)=x$ ב-$X$: $5!=120$ בלבד</div>'
         '<div id="t-3" class="fn-chip h">$f\\equiv1$: $f(\\{1\\})=\\{1\\}$</div>'
         '<div id="t-4" class="fn-chip bad h">$f(\\{2,3\\})=\\{1\\}\\ne\\{2,3\\}$</div></div>',
   panel=st.card("t-c1", "trap", "⚠️ $f(X)=X$ אינו $f(x)=x$")
         + st.card("t-c2", "trap", "⚠️ אם $f$ לא הפיכה, אין הכרח ש-$f(A-X)=A-X$")
         + st.card("t-c3", "rule", "🔑 סופרים לפי מה שהתנאי באמת קובע"))

cons = Scene("cons", "חח\"ע עם אילוץ", [
    P("עוד טכניקה: חד-חד-ערכית עם אילוץ על איבר אחד. כמה מהקבוצה של שלושה אל אחת עד שבע, כש-$f(1)$ זוגי?",
      say="עוד טכניקה: חד-חד-ערכית עם אילוץ על איבר אחד. כמה פונקציות מהקבוצה של שלושה איברים אל אחת עד שבע, כש-אף של אחת זוגי?"),
    P("בוחרים קודם את האיבר המוגבל. $f(1)$ יכול להיות שתיים, ארבע או שש: שלוש אפשרויות.", do=show("s2-v0"),
      say="בוחרים קודם את האיבר המוגבל. אף של אחת יכול להיות שתיים, ארבע או שש: שלוש אפשרויות."),
    P("אחר כך שאר האיברים בלי הגבלה, אבל לא ערך שכבר נלקח. לשני נשארו שישה.", do=show("s2-t0", "s2-v1")),
    P("ולשלישי נשארו חמישה.", do=show("s2-t1", "s2-v2")),
    P("שלוש כפול שש כפול חמש: תשעים.", do=show("s2-eq")),
    P("הסדר חשוב: אם מתחילים מהאיבר החופשי, כבר לא ברור כמה אפשרויות נשארות לאיבר המוגבל.", do=show("c-c1"), hold=0.4),
], stage=f'<div class="fn-stack">{SL2}</div>',
   panel=st.card("c-c1", "trap", "⚠️ קודם האיבר <b>המוגבל</b>, אחר כך השאר")
         + st.card("c-c2", "rule", "🔑 חח\"ע: כל בחירה מורידה ערך מהטווח"))
cons.panel = cons.panel.replace('id="c-c2" class="card rule h"', 'id="c-c2" class="card rule"')

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>$F$ היא קבוצת הפונקציות $f:\\{{1,2,3,4\\}}\\to\\{{1,\\dots,6\\}}$. '
        'כמה פונקציות ב-$F$ הן חד-חד-ערכיות ומקיימות $f(\\{1,2\\})=\\{1,2\\}$?</div>')
exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: פונקציות חד-חד-ערכיות מארבעה איברים אל ששה, שהתמונה של הראשונים שניים היא אחת, שתיים.",
      say="שאלה ממבחן: פונקציות חד-חד-ערכיות מארבעה איברים אל ששה, שהתמונה של שני הראשונים היא הקבוצה אחת, שתיים."),
    P("התנאי אומר שני דברים: ערכי האיברים אחת ושתיים הם בדיוק הערכים אחת ושתיים, בסדר כלשהו.",
      do=show("x-1")),
    P("אפשר לשים אותם בשתי דרכים: אחת לאחת ושתיים לשתיים, או הפוך. שתי עצרת.", do=show("x-2")),
    P("עכשיו שני האיברים האחרים. הפונקציה לא הפיכה, אבל היא חד-חד-ערכית.", do=show("x-c1")),
    P("והערכים אחת ושתיים כבר תפוסים בידי שני הראשונים. לכן הערכים שנותרו הם שלוש עד שש.", do=show("x-3")),
    P("לאיבר שלוש יש ארבע אפשרויות, ולאיבר ארבע נשארו שלוש.", do=show("x-4")),
    P("שתיים כפול ארבע כפול שלוש: עשרים וארבע.", do=show("x-5"), hold=0.3),
    P("המלכודת: לחשוב שהאיברים שלוש וארבע יכולים לקבל גם אחת ושתיים. בלי חד-חד-ערכיות היו שבעים ושניים.",
      do=show("x-t"), hold=0.5),
], stage='<div class="fn-stack">'
         '<div id="x-1" class="fn-chip h">$\\{f(1),f(2)\\}=\\{1,2\\}$</div>'
         '<div id="x-2" class="fn-big h">$2!=2$ אפשרויות</div>'
         '<div id="x-3" class="fn-chip h">$f(3),f(4)\\in\\{3,4,5,6\\}$, שונים זה מזה</div>'
         '<div id="x-4" class="fn-big h">$4\\cdot3=12$</div>'
         '<div id="x-5" class="fn-big h">$2\\cdot12=24$</div></div>',
   panel=STEM + st.card("x-c1", "ex", "אותה תמונה ל-$\\{1,2\\}$ אך $f$ לא הפיכה")
         + st.card("x-t", "trap", "⚠️ בלי חח\"ע: $2\\cdot6\\cdot6=72$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: לא חד-חד-ערכית, סופרים את הכול פחות החד-חד-ערכיות.", do=show("r-1")),
    P("הפיכה עם תמונה קבועה של קבוצה: מכפילים עצרת של כל חלק.", do=show("r-2")),
    P("חד-חד-ערכית עם אילוץ: בוחרים קודם את האיבר המוגבל, ואז ממשיכים בערכים שנותרו.", do=show("r-3")),
    P("ובכל מקרה: להפוך את התנאי לבחירות. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage='<div class="fn-stack"><div class="fn-big">$n^k,\\qquad n(n-1)\\cdots(n-k+1),\\qquad k!$</div></div>',
   panel=st.card("r-1", "rule", "🔑 לא חח\"ע: הכול <b>פחות</b> חח\"ע")
         + st.card("r-2", "plain", "$f(X)=X$ הפיכה: $|X|!\\cdot|A-X|!$")
         + st.card("r-3", "plain", "חח\"ע עם אילוץ: קודם המוגבל")
         + st.card("r-4", "trap", "⚠️ $f(X)=X$ אינו $f(x)=x$"))

VIDEO = Video("F06", "functions", "ספירת פונקציות עם תנאים", [title, idea, neg, perm, trap, cons, exam, recap],
              bank={"19S-A-Q4c": None})
