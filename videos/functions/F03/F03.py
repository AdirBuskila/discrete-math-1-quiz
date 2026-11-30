# -*- coding: utf-8 -*-
"""F03 · פונקציה על — video script (build: tools/video/vid.py F03).

Source: courses/functions/C03.js (lesson + goal). Exam anchor: original בסגנון מבחן (bank={}): f(a,b) = 5a+3b on Z x Z is
onto Z (explicit preimage (2c, -3c)), while g(a,b) = 4a+6b is not (always even, 1 has no preimage).
The bank items on "onto" are all taken: 25A-B-Q1c / 26A-A-Q4b (gcd(12,x)) and 23A-B-Q1c are quiz/boss items, 22A-A-Q3b is a
quiz item and 22A-A-Q7b is its version twin, 19A-B-Q1e and 19S-A-Q1e count onto functions (F04 and F08 use them).
Not used on purpose: the C03 quiz functions (7-x, 3x, x^2, 2x+1, gcd(18,x), 2^m 3^n into N*, onto {1,2,3} -> {a,b}), the
lesson examples (x+4, 2x, gcd(k,4)) and every gcd(12,.) / gcd(18,.) example.
Worked examples (new): {1,2,3,4} -> {a,b,c} onto and not onto; f(x) = x^3+1 on R (proof with an explicit preimage);
f(n) = n-3 on N -> Z (a solution outside the domain is no preimage); h(k) = k^2 mod 8, k = 0..7, onto exactly its image.
Everything is checked by brute force on windows or by sympy.
"""
import numpy as np
from vid import P, Scene, Video, show, hide
import stage as st
import w_functions as w
import w_induction as wi

# ---------------------------------------------------------------- picture: onto or not (verified)
A4, B3 = [1, 2, 3, 4], ["a", "b", "c"]
FO = {1: "b", 2: "a", 3: "c", 4: "a"}
FN = {1: "b", 2: "a", 3: "b", 4: "a"}
assert w.surjective(FO, B3) and not w.surjective(FN, B3) and w.image(FN) == {"a", "b"}
# fewer elements than the codomain: never onto
assert not any(w.surjective(f, B3) for f in w.functions([1, 2], B3))

# ---------------------------------------------------------------- f(x) = x^3 + 1 on R is onto
for b in np.linspace(-500, 500, 2001):
    a = np.cbrt(b - 1)
    assert np.isclose(a ** 3 + 1, b)

# ---------------------------------------------------------------- f(n) = n - 3, N = {0,1,2,...} -> Z
N_WIN = range(0, 200)
img = {n - 3 for n in N_WIN}
assert -5 not in img and -3 in img and img == set(range(-3, 197))
assert (-5) + 3 == -2 and -2 < 0                    # the solution of n - 3 = -5 is n = -2, outside N

# ---------------------------------------------------------------- h(k) = k^2 mod 8, k = 0..7
H = {k: k * k % 8 for k in range(8)}
assert [H[k] for k in range(8)] == [0, 1, 4, 1, 0, 1, 4, 1]
assert w.image(H) == {0, 1, 4} and w.surjective(H, [0, 1, 4]) and not w.surjective(H, [0, 1, 2, 3, 4])

# ---------------------------------------------------------------- exam (original): 5a+3b onto Z, 4a+6b not onto Z
assert all(5 * (2 * c) + 3 * (-3 * c) == c for c in range(-200, 201))
assert {5 * a + 3 * b for a in range(-12, 13) for b in range(-12, 13)} >= set(range(-20, 21))
assert all((4 * a + 6 * b) % 2 == 0 for a in range(-30, 31) for b in range(-30, 31))
assert 1 not in {4 * a + 6 * b for a in range(-60, 61) for b in range(-60, 61)}

# ---------------------------------------------------------------- figures
MO = w.mapping("mo", A4, B3, sorted(FO.items()), w=520, step=70)
MN = w.mapping("mn", A4, B3, sorted(FN.items()), w=520, step=70)
SWAP = ('<div class="swap" style="--swap-h:380px">'
        f'<div id="sw1" class="h">{MO}</div><div id="sw2" class="h">{MN}</div></div>')
PROOF = wi.lines("pr", [("1", "יהי", "b\\in\\mathbb{R}"), ("2", "מחפשים", "f(a)=b\\ \\Longleftrightarrow\\ a^3+1=b"),
                        ("3", "פותרים", "a=\\sqrt[3]{b-1}"), ("4", "בדיקה", "a\\in\\mathbb{R}"),
                        ("5", "מסקנה", "f(a)=\\left(\\sqrt[3]{b-1}\\right)^3+1=b")])
NZ = wi.lines("nz", [("1", "יהי", "b=-5\\in\\mathbb{Z}"), ("2", "פותרים", "n-3=-5\\ \\Rightarrow\\ n=-2"),
                     ("3", "בדיקה", "n=-2\\notin\\mathbb{N}")])
HT = w.vtable("ht", ["$k$", "$h(k)=k^2\\bmod 8$"], [(f"${k}$", f"${H[k]}$") for k in range(8)])
EX = wi.lines("ex", [("1", "יהי", "c\\in\\mathbb{Z}"), ("2", "מציבים", "f(2c,\\,-3c)=5\\cdot2c+3\\cdot(-3c)"),
                     ("3", "מחשבים", "=10c-9c=c"), ("4", "מקור", "(2c,\\,-3c)\\in\\mathbb{Z}\\times\\mathbb{Z}")])
EX2 = wi.lines("e2", [("1", "מנסחים", "g(a,b)=4a+6b=2(2a+3b)"), ("2", "תמיד זוגי", "g(a,b)\\equiv0\\pmod 2"),
                      ("3", "לכן", "g(a,b)\\ne1")])

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד מה זו פונקציה על."),
    P("נראה איך מוכיחים שפונקציה היא על, איך מפריכים, ואיך בוחרים טווח שמתאים לפונקציה."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">F03 · פונקציות</div><h1>פונקציה על</h1>'
         '<p>להוכיח שפונקציה על בעזרת מקור מפורש, להפריך בערך בלי מקור, ולבחור טווח שהופך אותה לעל.</p>',
    layout="title")

idea = Scene("idea", "הרעיון", [
    P("פונקציה היא **על** אם כל איבר בטווח מקבל לפחות חץ אחד.", do=show("sw1", "i-c1")),
    P("כאן ארבעה איברים בתחום, ושלושה בטווח. לכל אחד משלושת הערכים מגיע חץ.",
      do=show("mo-gb-0", "mo-gb-1", "mo-gb-2")),
    P("זה בסדר ששני איברים מגיעים לאותו ערך. הדרישה היא רק שאף ערך לא יישאר בחוץ.", do=show("mo-eh-1-0", "mo-eh-3-0")),
    P("עכשיו פונקציה אחרת: אף חץ לא מגיע ל-$c$.", say="עכשיו פונקציה אחרת: אף חץ לא מגיע לסִי.",
      do=hide("sw1") + show("sw2", "mn-rb-2")),
    P("ל-$c$ אין מקור, ולכן הפונקציה לא על.", say="לסִי אין מקור, ולכן הפונקציה לא על.", do=show("i-c2")),
    P("במילים אחרות: התמונה של התחום היא כל הטווח.", do=show("i-c3")),
    P("ושימו לב: אם בתחום יש פחות איברים מבטווח, הפונקציה אף פעם לא על. אין מספיק חיצים.", do=show("i-c4"), hold=0.4),
], stage=f'<div class="fn-stack">{SWAP}</div>',
   panel=st.card("i-c1", "rule", "🔑 על: לכל $b\\in B$ קיים $a\\in A$ עם $f(a)=b$")
         + st.card("i-c2", "trap", "⚠️ ערך אחד בלי מקור: <b>לא</b> על")
         + st.card("i-c3", "plain", "שקול: $f(A)=B$")
         + st.card("i-c4", "ex", "$|A|<|B|$ $\\Rightarrow$ $f$ אינה על"))

proof = Scene("proof", "הוכחה", [
    P("איך מוכיחים? נבדוק את $f(x)=x^3+1$ מהממשיים אל הממשיים.",
      say="איך מוכיחים? נבדוק את אף של איקס, שווה איקס בשלישית ועוד אחת, מהממשיים אל הממשיים."),
    P("לוקחים ערך **כללי** $b$ בטווח.", do=show("pr-1"),
      say="לוקחים ערך כללי בִּי בטווח."),
    P("ומחפשים מקור: איבר $a$ שמקיים $f(a)=b$, כלומר $a^3+1=b$.", do=show("pr-2"),
      say="ומחפשים מקור: איבר אֵיי שמקיים אף של אֵיי שווה בִּי, כלומר אֵיי בשלישית ועוד אחת שווה בִּי."),
    P("פותרים: $a$ הוא השורש השלישי של $b$ פחות אחת.", do=show("pr-3"),
      say="פותרים: אֵיי הוא השורש השלישי של בִּי פחות אחת."),
    P("ועכשיו הבדיקה שרבים שוכחים: האם $a$ שייך לתחום? כאן כן, לכל ממשי יש שורש שלישי.", do=show("pr-4"),
      say="ועכשיו הבדיקה שרבים שוכחים: האם אֵיי שייך לתחום? כאן כן, לכל ממשי יש שורש שלישי."),
    P("מציבים בחזרה ומקבלים בדיוק $b$. לכל ערך יש מקור, ולכן הפונקציה על.", do=show("pr-5", "p-c1"),
      say="מציבים בחזרה ומקבלים בדיוק בִּי. לכל ערך יש מקור, ולכן הפונקציה על.", hold=0.4),
], stage=f'<div class="fn-stack">{PROOF}</div>',
   panel=st.card("p-c1", "rule", "🔑 מציגים מקור מפורש ובודקים שהוא <b>בתחום</b>"))

trap = Scene("trap", "פתרון מחוץ לתחום", [
    P("עכשיו דוגמה שבה הבדיקה הזו קובעת הכול: $f(n)=n-3$, מהטבעיים אל השלמים.",
      say="עכשיו דוגמה שבה הבדיקה הזו קובעת הכול: אף של אֶן, שווה אֶן פחות שלוש, מהטבעיים אל השלמים."),
    P("ניקח את $b=-5$. המשוואה $n-3=-5$ נותנת $n=-2$.", do=show("nz-1", "nz-2"),
      say="ניקח את בִּי שווה מינוס חמש. המשוואה אֶן פחות שלוש שווה מינוס חמש נותנת אֶן שווה מינוס שתיים."),
    P("אבל מינוס שתיים הוא לא מספר טבעי. הוא מחוץ לתחום.", do=show("nz-3")),
    P("פתרון של המשוואה שיוצא מחוץ לתחום אינו מקור. לכן לא על.", do=show("t-c1")),
    P("מה כן מתקבל? כל מספר מ-מינוס שלוש ומעלה, כי הטבעיים מתחילים באפס.",
      say="מה כן מתקבל? כל מספר ממינוס שלוש ומעלה, כי הטבעיים מתחילים באפס.", do=show("t-c2")),
    P("אם נשנה את הטווח לשלמים מ-מינוס שלוש והלאה, אותה פונקציה כן תהיה על.",
      say="אם נשנה את הטווח לשלמים ממינוס שלוש והלאה, אותה פונקציה כן תהיה על.", do=show("t-c3"), hold=0.4),
], stage=f'<div class="fn-stack">{NZ}</div>',
   panel=st.card("t-c1", "trap", "⚠️ פתרון שלא שייך לתחום אינו מקור")
         + st.card("t-c2", "ex", "$f(\\mathbb{N})=\\{-3,-2,-1,0,\\dots\\}$")
         + st.card("t-c3", "rule", "🔑 הטווח הוא בדיוק התמונה $f(A)$"))

rng = Scene("range", "בוחרים טווח", [
    P("ולפעמים השאלה הפוכה: מצאו טווח שבו הפונקציה על. הטווח צריך להיות בדיוק התמונה.", do=show("g-c1")),
    P("ניקח $h(k)=k^2 \\bmod 8$ עם $k$ מאפס עד שבע.",
      say="ניקח ה של קֵיי, שווה קֵיי בריבוע מודולו שמונה, עם קֵיי מאפס עד שבע.", do=show("ht-r0", "ht-r1")),
    P("מחשבים את שמונת הערכים: אפס, אחת, ארבע, אחת, אפס, אחת, ארבע, אחת.",
      do=show(*[f"ht-r{k}" for k in range(2, 8)])),
    P("רק שלושה ערכים שונים מופיעים: אפס, אחת וארבע.", do=show("g-c2")),
    P("לכן עם הטווח אפס, אחת, ארבע, הפונקציה על. כל ערך בו מתקבל.", do=show("g-c3")),
    P("ואם נוסיף לטווח גם את שתיים? אין $k$ שנותן שתיים, והפונקציה כבר לא על.",
      say="ואם נוסיף לטווח גם את שתיים? אין קֵיי שנותן שתיים, והפונקציה כבר לא על.", do=show("g-c4"), hold=0.4),
], stage=f'<div class="fn-stack">{HT}</div>',
   panel=st.card("g-c1", "rule", "🔑 $f$ על בדיוק כשהטווח הוא $f(A)$")
         + st.card("g-c2", "ex", "$h(A)=\\{0,1,4\\}$")
         + st.card("g-c3", "plain", "$h:A\\to\\{0,1,4\\}$ על")
         + st.card("g-c4", "trap", "⚠️ הטווח $\\{0,1,2,4\\}$: ל-$2$ אין מקור"))

STEM = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>$f,g:\\mathbb{Z}\\times\\mathbb{Z}\\to\\mathbb{Z}$ מוגדרות '
        '$f(a,b)=5a+3b$ ו-$g(a,b)=4a+6b$. הגדירו פונקציה על, ובדקו אם $f$ על ואם $g$ על.</div>')
exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: שתי פונקציות מזוגות שלמים אל השלמים. אחת מהן על, והשנייה לא.",
      say="שאלה בסגנון מבחן: שתי פונקציות מזוגות של שלמים אל השלמים. אחת מהן על, והשנייה לא."),
    P("ההגדרה: לכל ערך בטווח קיים מקור בתחום.", do=show("e-d")),
    P("נתחיל ב-$f$. ניקח שלם כללי $c$, ונחפש זוג שנותן אותו.", do=show("ex-1"),
      say="נתחיל באף. ניקח שלם כללי סִי, ונחפש זוג שנותן אותו."),
    P("הרעיון: חמש כפול שתיים, פחות שלוש כפול שלוש, נותן אחת. אז ניקח זוג עם הכפולות האלה של $c$.",
      say="הרעיון: חמש כפול שתיים, פחות שלוש כפול שלוש, נותן אחת. אז ניקח זוג עם הכפולות האלה של סִי.",
      do=show("e-c1")),
    P("מציבים את הזוג: חמש כפול שתיים סִי, ועוד שלוש כפול מינוס שלוש סִי.", do=show("ex-2"),
      say="מציבים את הזוג: חמש כפול שתיים סִי, ועוד שלוש כפול מינוס שלוש סִי."),
    P("עשר סִי פחות תשע סִי הוא בדיוק סִי. והזוג בתחום, כי שני מרכיביו שלמים.", do=show("ex-3", "ex-4"), hold=0.3,
      say="עשר סִי פחות תשע סִי הוא בדיוק סִי. והזוג בתחום, כי שני מרכיביו שלמים."),
    P("לכן $f$ על.", say="לכן אף על.", do=show("e-ok")),
    P("עכשיו $g$: ארבע אֵיי ועוד שש בִּי הם תמיד שתיים כפול שלם. כלומר זוגי.", do=show("e2-1", "e2-2"),
      say="עכשיו ג'י: ארבע אֵיי ועוד שש בִּי הם תמיד שתיים כפול שלם. כלומר זוגי."),
    P("לכן ל-אחת אין מקור, ו-$g$ לא על.", say="לכן לאחת אין מקור, וגִ'י לא על.", do=show("e2-3", "e-bad"), hold=0.3),
    P("המלכודת: לחשוב שאם כמה זוגות עובדים אז זה על. כאן אחד, שלם אחד בלי מקור, מפיל את הכול.", do=show("e-t"),
      hold=0.5),
], stage=f'<div class="fn-stack">{EX}{EX2}</div>',
   panel=STEM + st.card("e-d", "rule", "🔑 על: לכל $c$ בטווח קיים מקור")
         + st.card("e-c1", "ex", "$5\\cdot2+3\\cdot(-3)=1$")
         + st.card("e-ok", "rule", "✓ $f$ על")
         + st.card("e-bad", "trap", "✗ $g$ לא על: ל-$1$ אין מקור")
         + st.card("e-t", "trap", "⚠️ ערך אחד בלי מקור מספיק להפריך"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: פונקציה על אם לכל ערך בטווח יש מקור.", do=show("r-1")),
    P("מוכיחים: לוקחים ערך כללי, פותרים, ובודקים שהמקור בתחום.", do=show("r-2")),
    P("מפריכים: מראים ערך אחד בלי מקור.", do=show("r-3")),
    P("ובוחרים טווח שמתאים: הטווח הוא בדיוק התמונה. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage='<div class="fn-stack"><div class="fn-big">$f(A)=B$</div></div>',
   panel=st.card("r-1", "rule", "🔑 לכל $b\\in B$ יש $a$ עם $f(a)=b$")
         + st.card("r-2", "plain", "הוכחה: מקור מפורש <b>בתחום</b>")
         + st.card("r-3", "plain", "הפרכה: ערך <b>אחד</b> בלי מקור")
         + st.card("r-4", "trap", "⚠️ הטווח משנה את התשובה"))

VIDEO = Video("F03", "functions", "פונקציה על", [title, idea, proof, trap, rng, exam, recap], bank={})
