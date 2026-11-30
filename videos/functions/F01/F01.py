# -*- coding: utf-8 -*-
"""F01 · מהי פונקציה: תחום, טווח ותמונה — video script (build: tools/video/vid.py F01).

Source: courses/functions/C01.js (lesson + goal). Exam anchor: original בסגנון מבחן (bank={}): how many relations
R ⊆ A×B are there, how many of them are functions (A of 4 elements, B of 3), and is a given 3-pair relation a function.
The related bank items are all taken: 19S-A-Q4a (6^4) is a C01 quiz item, 19B-Q4a (relations that are functions but not
injective) is the C06 quiz, so no bank id is solved here.
Not used on purpose: the C01 quiz items (the relations on {1,2,3} -> {4,5}, k^2 mod 5 on 1..6, 4^3, f(1)=f(2) with
four elements, 6^4) and the lesson examples ({1,2,3} -> {a,b}, the 2^3 = 8 functions).
Worked examples (new): relations on {1,2,3,4} -> {a,b,c} (two values / no value / two arrows into one value);
g(k) = 2^k mod 5 on k = 0..5 (image of {2,3} and of the whole domain, 0 is not hit); functions {1..5} -> {0,1}: 2^5.
Every verdict, image and count below is computed by brute force.
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_functions as w
import w_counting as wc

# ---------------------------------------------------------------- relations on {1,2,3,4} -> {a,b,c} (verified)
A4, B3 = [1, 2, 3, 4], ["a", "b", "c"]
F = {1: "a", 2: "c", 3: "c", 4: "a"}
R1 = [(1, "a"), (2, "a"), (2, "b"), (3, "c"), (4, "b")]          # 2 has two values
R2 = [(1, "a"), (2, "c"), (3, "b")]                             # 4 has no value
RF = sorted(F.items())
assert not w.is_function(R1, A4, B3) and not w.is_function(R2, A4, B3) and w.is_function(RF, A4, B3)
assert sum(1 for (x, _) in R1 if x == 2) == 2 and sum(1 for (x, _) in R2 if x == 4) == 0
assert w.image(F) == {"a", "c"} and not w.injective(F)

# ---------------------------------------------------------------- g(k) = 2^k mod 5, k = 0..5, codomain {0..4} (verified)
KD, KB = list(range(6)), list(range(5))
G = {k: pow(2, k, 5) for k in KD}
assert [G[k] for k in KD] == [1, 2, 4, 3, 1, 2]
assert w.image(G, [2, 3]) == {3, 4} and w.image(G) == {1, 2, 3, 4} and 0 not in w.image(G)
GP = sorted(G.items())

# ---------------------------------------------------------------- counting {1..5} -> {0,1} (verified)
assert sum(1 for _ in w.functions(range(1, 6), [0, 1])) == 2 ** 5 == 32

# ---------------------------------------------------------------- exam (original): relations vs functions
PAIRS = [(a, b) for a in A4 for b in B3]
assert len(PAIRS) == 12
nrel = nfun = 0
for mask in range(1 << 12):
    R = [PAIRS[i] for i in range(12) if mask >> i & 1]
    nrel += 1
    nfun += w.is_function(R, A4, B3)
assert nrel == 2 ** 12 == 4096 and nfun == 3 ** 4 == 81
R0 = [(1, "a"), (2, "a"), (3, "c")]
assert not w.is_function(R0, A4, B3)

# ---------------------------------------------------------------- figures
M0 = w.mapping("m0", A4, B3, RF, hidden=RF)
C1 = w.mapping("c1", A4, B3, R1)
C2 = w.mapping("c2", A4, B3, R2)
C3 = w.mapping("c3", A4, B3, RF)
MG = w.mapping("mg", KD, KB, GP, hidden=GP)
SL = wc.slots("sl", ["2"] * 5, labels=[f"$f({i})$" for i in range(1, 6)],
              result="$2\\cdot2\\cdot2\\cdot2\\cdot2=2^5=32$")

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נכיר את אחד המושגים הכי חשובים במתמטיקה: פונקציה."),
    P("נבדוק מתי יחס הוא פונקציה, נחשב תמונה, ונספור את כל הפונקציות בין שתי קבוצות."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">F01 · פונקציות</div><h1>מהי פונקציה: תחום, טווח ותמונה</h1>'
         '<p>לבדוק אם יחס הוא פונקציה, לחשב תמונה של קבוצה, ולספור פונקציות בין קבוצות סופיות.</p>', layout="title")

ARR = lambda ks: [f"m0-e-{i}-{j}" for i, j in ks]
idea = Scene("idea", "הרעיון", [
    P("**פונקציה** היא כלל שמשייך לכל איבר בקבוצה אחת איבר אחד בדיוק בקבוצה אחרת.", do=show("i-c1")),
    P("הקבוצה שמתחילים ממנה נקראת **התחום**. כאן $A$, עם ארבעה איברים.", do=show(*[f"m0-na-{i}" for i in range(4)])),
    P("הקבוצה שמגיעים אליה נקראת **הטווח**. כאן $B$, עם שלושה איברים.",
      do=hide(*[f"m0-na-{i}" for i in range(4)]) + show(*[f"m0-nb-{j}" for j in range(3)])),
    P("החצים הם הכלל: אחת הולך ל-$a$, ושתיים הולך ל-$c$.",
      say="החצים הם הכלל: אחת הולך לאֵיי, ושתיים הולך לסִי.",
      do=hide(*[f"m0-nb-{j}" for j in range(3)]) + show(*ARR([(0, 0), (1, 2)]))),
    P("שלוש הולך ל-$c$, וארבע הולך ל-$a$.", say="שלוש הולך לסִי, וארבע הולך לאֵיי.", do=show(*ARR([(2, 2), (3, 0)]))),
    P("כותבים $f(2)=c$: הערך של $f$ בשתיים הוא $c$.", say="כותבים אף של שתיים שווה סִי: הערך של אף בשתיים הוא סִי.",
      do=show("i-c2")),
    P("שימו לב: שני איברים יכולים להגיע לאותו ערך. זה מותר.", do=show("m0-eh-1-2", "m0-eh-2-2")),
    P("מה שאסור הוא איבר בלי חץ, או איבר שיוצאים ממנו שני חיצים.", do=show("i-c3")),
    P("בפונקציה, מכל איבר בתחום יוצא חץ אחד בדיוק.", hold=0.4),
], stage=f'<div class="fn-stack">{M0}</div>',
   panel=st.card("i-c1", "rule", "🔑 פונקציה $f:A\\to B$: לכל $a\\in A$ יש <b>בדיוק</b> $b\\in B$ אחד")
         + st.card("i-c2", "ex", "$f(1)=a,\\ f(2)=c,\\ f(3)=c,\\ f(4)=a$")
         + st.card("i-c3", "trap", "⚠️ מותר: שני חיצים <b>אל</b> אותו יעד. אסור: שני חיצים <b>מ</b>אותו איבר, או איבר בלי חץ"))

SW = ('<div class="swap" style="--swap-h:390px">'
      f'<div id="sw1" class="h">{C1}</div><div id="sw2" class="h">{C2}</div><div id="sw3" class="h">{C3}</div></div>')
check = Scene("check", "בודקים יחסים", [
    P("עכשיו נבדוק יחסים. השאלה: האם מכל איבר בתחום יוצא חץ אחד בדיוק?", do=show("sw1")),
    P("ביחס הראשון משתיים יוצאים שני חיצים: אחד ל-$a$, ואחד ל-$b$.",
      say="ביחס הראשון משתיים יוצאים שני חיצים: אחד לאֵיי, ואחד לבִּי.",
      do=show("c1-ex-1-0", "c1-ex-1-1", "c1-ra-1")),
    P("לשתיים אין ערך אחד, ולכן זו לא פונקציה.", do=show("k-1")),
    P("ביחס השני, מארבע לא יוצא אף חץ.", do=hide("sw1", "k-1") + show("sw2", "c2-ra-3")),
    P("לארבע אין ערך בכלל, ולכן גם זו לא פונקציה.", do=show("k-2")),
    P("ביחס השלישי, שתיים ושלוש מגיעים שניהם ל-$c$. אבל מכל אחד יוצא חץ אחד בלבד.",
      say="ביחס השלישי, שתיים ושלוש מגיעים שניהם לסִי. אבל מכל אחד יוצא חץ אחד בלבד.",
      do=hide("sw2", "k-2") + show("sw3", "c3-eh-1-2", "c3-eh-2-2")),
    P("זה בסדר: שני חיצים אל אותו יעד לא פוגעים בהגדרה. זו פונקציה.", do=show("k-3")),
    P("הבדיקה פשוטה: עוברים על איברי התחום אחד אחד, וסופרים חיצים.", hold=0.4),
], stage=f'<div class="fn-stack">{SW}</div>',
   panel=st.card("k-1", "trap", "✗ לשתיים שני ערכים: לא פונקציה")
         + st.card("k-2", "trap", "✗ לארבע אין ערך: לא פונקציה")
         + st.card("k-3", "rule", "✓ שני חיצים אל אותו יעד: מותר"))

IMG = lambda ks: [f"mg-e-{i}-{j}" for i, j in ks]
image = Scene("image", "תמונה", [
    P("מושג נוסף: **תמונה**. התמונה של קבוצת איברים היא כל הערכים שמתקבלים מהם.", do=show("im-c1")),
    P("ניקח את $g(k)=2^k \\bmod 5$ עם $k$ מאפס עד חמש, ועם טווח אפס עד ארבע.",
      say="ניקח את גִ'י של קֵיי, שווה שתיים בחזקת קֵיי מודולו חמש, עם קֵיי מאפס עד חמש, ועם טווח מאפס עד ארבע."),
    P("שתיים בחזקת אפס הוא אחת. אחר כך שתיים, ואחר כך ארבע.", do=show(*IMG([(0, 1), (1, 2), (2, 4)]))),
    P("שמונה משאיר שלוש בחלוקה בחמש. שישה עשר משאיר אחת, ושלושים ושתיים משאיר שתיים.",
      do=show(*IMG([(3, 3), (4, 1), (5, 2)]))),
    P("התמונה של שתיים ושלוש היא שלוש וארבע: רק אליהם הגענו מהם.",
      say="התמונה של הקבוצה שתיים, שלוש, היא שלוש וארבע: רק אליהם הגענו מהם.",
      do=show("mg-eh-2-4", "mg-eh-3-3", "mg-gb-3", "mg-gb-4", "im-c2")),
    P("והתמונה של כל התחום היא אחת, שתיים, שלוש וארבע.",
      do=show("mg-gb-1", "mg-gb-2", "im-c3")),
    P("לאפס לא מגיע אף חץ. התמונה היא חלק מהטווח, ולא חייבת להיות כולו.", do=show("mg-rb-0", "im-c4"), hold=0.4),
], stage=f'<div class="fn-stack">{MG}</div>',
   panel=st.card("im-c1", "rule", "🔑 תמונה של $X\\subseteq A$: כל הערכים $f(x)$ עם $x\\in X$")
         + st.card("im-c2", "ex", "$g(\\{2,3\\})=\\{3,4\\}$")
         + st.card("im-c3", "ex", "$g(A)=\\{1,2,3,4\\}$")
         + st.card("im-c4", "trap", "⚠️ $g(A)\\subseteq B$, אבל $0\\in B$ ו-$0\\notin g(A)$"))

count = Scene("count", "כמה פונקציות", [
    P("כמה פונקציות יש מהקבוצה אחת עד חמש אל הקבוצה אפס, אחת? נבנה פונקציה, איבר אחרי איבר.",
      say="כמה פונקציות יש מהקבוצה אחת עד חמש אל הקבוצה אפס, אחת? נבנה פונקציה, איבר אחרי איבר."),
    P("את $f(1)$ אפשר לבחור בשתי דרכים: אפס או אחת.", do=show("sl-v0")),
    P("גם את $f(2)$, וגם את כל האחרים. כל בחירה לא תלויה באחרות.",
      do=show("sl-t0", "sl-v1", "sl-t1", "sl-v2", "sl-t2", "sl-v3", "sl-t3", "sl-v4")),
    P("לפי כלל המכפלה: שתיים כפול שתיים, חמש פעמים. זה שתיים בחזקת חמש: שלושים ושתיים.", do=show("sl-eq")),
    P("כל פונקציה כזו היא בעצם מחרוזת של חמישה ביטים, ויש שלושים ושתיים כאלה.", do=show("n-c1")),
    P("הכלל הכללי: מספר הפונקציות הוא גודל הטווח, בחזקת גודל התחום.", do=show("n-c2")),
    P("המלכודת: להפוך. הבסיס הוא מספר הבחירות לכל איבר, והמעריך הוא מספר האיברים שבוחרים להם.",
      do=show("n-c3"), hold=0.4),
], stage=f'<div class="fn-stack">{SL}</div>',
   panel=st.card("n-c1", "ex", "$f:\\{1,\\dots,5\\}\\to\\{0,1\\}$: מחרוזת $f(1)f(2)\\cdots f(5)$")
         + st.card("n-c2", "rule", "🔑 מספר הפונקציות $f:A\\to B$ הוא $|B|^{|A|}$")
         + st.card("n-c3", "trap", "⚠️ הבסיס הוא הטווח, המעריך הוא התחום"))

STEM = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>$A=\\{1,2,3,4\\}$ ו-$B=\\{a,b,c\\}$. '
        '(א) כמה יחסים $R\\subseteq A\\times B$ יש? (ב) כמה מהם הם פונקציות מ-$A$ ל-$B$? '
        '(ג) האם $R_0=\\{(1,a),(2,a),(3,c)\\}$ פונקציה?</div>')
exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן. קבוצות עם ארבעה ושלושה איברים: כמה יחסים יש, וכמה מהם פונקציות?",
      say="שאלה בסגנון מבחן. קבוצות עם ארבעה ושלושה איברים: כמה יחסים יש ביניהן, וכמה מהם פונקציות?"),
    P("יחס הוא סתם תת-קבוצה של $A\\times B$. כמה זוגות יש בה?", do=show("x-1"),
      say="יחס הוא סתם תת-קבוצה של אֵיי כפול בִּי. כמה זוגות יש בה?"),
    P("ארבעה כפול שלושה: שנים עשר זוגות.", do=show("x-1b")),
    P("על כל זוג מחליטים: בתוך היחס, או מחוצה לו.", do=show("x-2")),
    P("שתי אפשרויות לכל אחד משנים עשר הזוגות: שתיים בחזקת שתים עשרה, ארבעת אלפים תשעים ושישה יחסים.",
      do=show("x-3")),
    P("עכשיו פונקציות. לכל אחד מארבעת האיברים בוחרים ערך אחד מבין שלושה.", do=show("x-4")),
    P("שלוש בחזקת ארבע: שמונים ואחת פונקציות.", do=show("x-5"), hold=0.3),
    P("המלכודת: להשיב ארבעת אלפים תשעים ושישה פעמיים. רוב היחסים הם לא פונקציות.", do=show("x-t")),
    P("ובסעיף האחרון: לארבע אין חץ ביחס $R_0$. לכן הוא לא פונקציה.", do=show("x-6"), hold=0.5,
      say="ובסעיף האחרון: לארבע אין חץ ביחס אָר אפס. לכן הוא לא פונקציה."),
], stage='<div class="fn-stack">'
         '<div id="x-1" class="fn-big h">$|A\\times B|=|A|\\cdot|B|$</div>'
         '<div id="x-1b" class="fn-big h">$4\\cdot3=12$</div>'
         '<div id="x-2" class="fn-chip h">כל זוג: בפנים או בחוץ</div>'
         '<div id="x-3" class="fn-big h">$2^{12}=4096$ יחסים</div>'
         '<div id="x-4" class="fn-chip h">לכל איבר ב-$A$: ערך אחד מתוך 3</div>'
         '<div id="x-5" class="fn-big h">$3^4=81$ פונקציות</div>'
         '<div id="x-6" class="fn-chip bad h">$R_0$: ל-$4$ אין ערך, לא פונקציה</div></div>',
   panel=STEM + st.card("x-t", "trap", "⚠️ פונקציות הן רק $81$ מתוך $4096$ היחסים"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: פונקציה משייכת לכל איבר בתחום ערך אחד בדיוק בטווח.", do=show("r-1")),
    P("מותר ששני איברים יגיעו לאותו ערך. אסור שאיבר יישאר בלי ערך או שיהיו לו שני ערכים.", do=show("r-2")),
    P("התמונה היא הערכים שמתקבלים בפועל, והיא חלק מהטווח.", do=show("r-3")),
    P("ומספר הפונקציות הוא גודל הטווח בחזקת גודל התחום. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage='<div class="fn-stack"><div class="fn-big">$f:A\\to B,\\qquad f(A)\\subseteq B,\\qquad |B|^{|A|}$</div></div>',
   panel=st.card("r-1", "rule", "🔑 לכל איבר בתחום: ערך אחד <b>בדיוק</b>")
         + st.card("r-2", "plain", "שני חיצים <b>אל</b> אותו יעד: מותר")
         + st.card("r-3", "plain", "תמונה $\\subseteq$ טווח, לא תמיד שווה")
         + st.card("r-4", "trap", "⚠️ $|B|^{|A|}$ ולא $|A|^{|B|}$"))

VIDEO = Video("F01", "functions", "מהי פונקציה: תחום, טווח ותמונה", [title, idea, check, image, count, exam, recap], bank={})
