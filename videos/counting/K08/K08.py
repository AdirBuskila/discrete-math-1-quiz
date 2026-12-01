# -*- coding: utf-8 -*-
"""K08 · סכומי בינום ו-O — video script (build: tools/video/vid.py K08).

Source: courses/counting/C08.js (lesson + goal). Exam anchor: 19S-A-Q2c (Σ C(n,k)4^k = 5^n, and 5^n is not O(4^n)),
which no guided quiz uses. Not used on purpose: every C08 quiz item (Σ C(6,k)2^k, Σ C(n,k)(2^k+3^k), even-size subsets
of {1..10}, Σ|B| over {1..8}, 5^n+3^n and O, Σ k C(9,k)), the lesson example (2^k+5^k), the boss items 18B-A-Q4a and
19A-B-Q3c with their twins 18A-B-Q4a (3^{2k}+2^{2k}) and 20A-A-Q4c (Σ|B|). The plan's "Σ k C(n,k)" worked example is
left out on purpose: its closed form n·2^(n-1) plugs straight into C08-Q4 and C08-Q6 (and 2^(n-1) into C08-Q3).
18A-A-Q4a / 18B-A-Q2c are kept for the boss video (K09 uses 18B-A-Q2c).
Worked examples (new): Σ C(n,k)3^k = 4^n (checked at n = 2: 1+6+9 = 16); Σ C(n,k)2^{3k} = 9^n; f(n) = Σ C(n,k)(8^k+3^k)
= 9^n+4^n is O(9^n) (c = 2) and not O(8^n). Every identity is checked symbolically and numerically.
"""
import math
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_counting as w

n, k, x, y = sp.symbols("n k x y", integer=True, nonnegative=True)

# ---------------------------------------------------------------- numbers (verified)
for m in range(0, 9):
    assert sp.expand((x + y)**m - sum(math.comb(m, j) * x**j * y**(m - j) for j in range(m + 1))) == 0
S = lambda m, f: sum(math.comb(m, j) * f(j) for j in range(m + 1))
assert all(S(m, lambda j: 3**j) == 4**m for m in range(60))
assert S(2, lambda j: 3**j) == 1 + 6 + 9 == 16 == 4**2
assert all(S(m, lambda j: 2**(3 * j)) == 9**m for m in range(60))
f = lambda m: S(m, lambda j: 8**j + 3**j)
assert all(f(m) == 9**m + 4**m for m in range(60))
assert all(9**m + 4**m <= 2 * 9**m for m in range(200))                 # O(9^n) with c = 2, n0 = 0
for c in (10, 1000, 10**6):                                             # not O(8^n): f/8^n >= (9/8)^n is unbounded
    assert any(f(m) > c * 8**m for m in range(400))
assert sp.limit((sp.Rational(9, 8))**n, n, sp.oo) == sp.oo

# exam 19S-A-Q2c
Q = BANK["19S-A-Q2c"]
assert "(4+1)^n=5^n" in Q["solution"] and "\\ne O(4^n)" in Q["solution"] and Q.get("correctId") is None
assert all(S(m, lambda j: 4**j) == 5**m for m in range(60))
for c in (10, 1000, 10**6):
    assert any(5**m > c * 4**m for m in range(200))
assert sp.limit((sp.Rational(5, 4))**n, n, sp.oo) == sp.oo
assert S(3, lambda j: 4**j) == 125 != 4**3                              # the trap: (a+1)^n, not a^n

# ---------------------------------------------------------------- figures
STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>חשבו את הסכום '
        '<span class="nobr">$f(n)=\\sum_{k=0}^{n}\\binom nk4^k$</span>. האם $f(n)=O(4^n)$?</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נחשב סכומים עם מקדמים בינומיים, בצורה סגורה."),
    P("ונבדוק טענות מהצורה: $f$ הוא או גדול של $g$.", say="ונבדוק טענות מהצורה: אֶף הוא או גדולה של גִ'י."),
    P("ובסוף נפתור שאלה אמיתית ממבחן.", hold=0.4),
], stage='<div class="kicker">K08 · ספירה וסכומים</div><h1>סכומי בינום ו-O</h1>'
         '<p>כמעט כל סכום עם $\\binom nk$ הוא הבינום של ניוטון בתחפושת.</p>', layout="title")

binom = Scene("binom", "הבינום", [
    P("הבינום של ניוטון: פותחים את $x+y$ בחזקת $n$.", do=show("n-1"),
      say="הבינום של ניוטון: פותחים את אִקְס ועוד וַואי, בחזקת אֶן."),
    P("זו מכפלה של $n$ סוגריים. מכל סוגריים לוקחים $x$ או $y$.",
      say="זו מכפלה של אֶן סוגריים. מכל סוגריים לוקחים אִקְס או וַואי."),
    P("כדי לקבל $x^k\\,y^{n-k}$, בוחרים את $k$ הסוגריים שמהם לוקחים $x$. יש לזה $n$ מעל $k$ דרכים.",
      do=show("n-2"),
      say="כדי לקבל אִקְס בחזקת קֵיי כפול וַואי בחזקת אֶן פחות קֵיי, בוחרים את קֵיי הסוגריים שמהם לוקחים אִקְס. "
          "יש לזה אֶן מעל קֵיי דרכים."),
    P("ועכשיו הצבה: $y=1$. מקבלים שסכום של $n$ מעל $k$ כפול $a^k$ שווה ל-$a+1$, בחזקת $n$.",
      do=show("n-3", "n-c"),
      say="ועכשיו הצבה: וַואי שווה אחת. מקבלים שסכום של אֶן מעל קֵיי, כפול אֵיי בחזקת קֵיי, שווה לאֵיי ועוד אחת, בחזקת אֶן."),
    P("דוגמה: הסכום של $n$ מעל $k$ כפול $3^k$ הוא $4^n$.", do=show("n-4"),
      say="דוגמה: הסכום של אֶן מעל קֵיי, כפול שלוש בחזקת קֵיי, הוא ארבע בחזקת אֶן."),
    P("בדיקה ב-$n=2$: אחת ועוד שש ועוד תשע, 16. וזה באמת ארבע בריבוע.", do=show("n-5"),
      say="בדיקה באֶן שווה שתיים: אחת ועוד שש ועוד תשע, 16. וזה באמת ארבע בריבוע."),
    P("וכשהחזקה מחופשת, כמו $2^{3k}$, כותבים אותה כ-$8^k$. הסכום הופך לתשע בחזקת $n$.", do=show("n-6", "n-t"),
      say="וכשהחזקה מחופשת, כמו שתיים בחזקת שלוש קֵיי, כותבים אותה כשמונה בחזקת קֵיי. הסכום הופך לתשע בחזקת אֶן.",
      hold=0.3),
], stage='<div class="kt-stack" style="gap:24px">'
         '<div id="n-1" class="kt-eq h">$(x+y)^n=(x+y)(x+y)\\cdots(x+y)$</div>'
         '<div id="n-2" class="kt-eq h">$(x+y)^n=\\sum_{k=0}^{n}\\binom nk x^ky^{n-k}$</div>'
         '<div id="n-3" class="kt-eq h">$y=1:\\quad\\sum_{k=0}^{n}\\binom nk a^k=(a+1)^n$</div>'
         '<div id="n-4" class="kt-eq h">$\\sum_{k=0}^{n}\\binom nk3^k=4^n$</div>'
         '<div id="n-5" class="kt-eq h">$n=2:\\ 1+2\\cdot3+9=16=4^2$</div>'
         '<div id="n-6" class="kt-eq h">$\\sum_{k=0}^{n}\\binom nk2^{3k}=\\sum_{k=0}^{n}\\binom nk8^k=9^n$</div></div>',
   panel=st.card("n-c", "rule", "🔑 $\\sum_{k=0}^n\\binom nka^k=(a+1)^n$")
         + st.card("n-t", "trap", "⚠️ $(a+1)^n$, לא $a^n$. וחזקה כמו $2^{3k}$ כותבים כ-$8^k$"))

bigo = Scene("bigo", "סימון O", [
    P("עכשיו $f(n)$ שווה לסכום של $n$ מעל $k$, כפול שמונה בחזקת $k$ ועוד שלוש בחזקת $k$.", do=show("o-1"),
      say="עכשיו אֶף של אֶן שווה לסכום של אֶן מעל קֵיי, כפול, בסוגריים, שמונה בחזקת קֵיי ועוד שלוש בחזקת קֵיי."),
    P("מפצלים לשני סכומים, וכל אחד הוא בינום: $9^n+4^n$.", do=show("o-2"),
      say="מפצלים לשני סכומים, וכל אחד הוא בינום: תשע בחזקת אֶן ועוד ארבע בחזקת אֶן."),
    P("ההגדרה: $f=O(g)$ אם יש קבוע $c$ חיובי ו-$n_0$, כך ש-$f(n)\\le c\\,g(n)$ לכל $n$ מ-$n_0$ והלאה.",
      do=show("o-c"),
      say="ההגדרה: אֶף הוא או גדולה של גִ'י, אם יש קבוע סִי חיובי ואֶן אפס, כך שאֶף של אֶן קטן או שווה לסִי "
          "כפול גִ'י של אֶן, לכל אֶן מאֶן אפס והלאה."),
    P("האם $f=O(9^n)$? כן: ארבע בחזקת $n$ קטן מתשע בחזקת $n$, ולכן $f(n)$ לכל היותר פעמיים $9^n$. $c$ שווה שתיים.",
      do=show("o-3"),
      say="האם אֶף הוא או גדולה של תשע בחזקת אֶן? כן: ארבע בחזקת אֶן קטן מתשע בחזקת אֶן, ולכן אֶף של אֶן לכל "
          "היותר פעמיים תשע בחזקת אֶן. סִי שווה שתיים."),
    P("והאם $f=O(8^n)$? לא: $f(n)$ חלקי $8^n$ גדול מ-$9/8$ בחזקת $n$, וזה שואף לאינסוף.",
      do=show("o-4"),
      say="והאם אֶף הוא או גדולה של שמונה בחזקת אֶן? לא: אֶף של אֶן חלקי שמונה בחזקת אֶן, גדול מתשע חלקי שמונה "
          "בחזקת אֶן, וזה שואף לאינסוף."),
    P("אין קבוע שחוסם מנה לא חסומה. הבסיס הגדול ביותר קובע.", do=show("o-r"), hold=0.3),
], stage='<div class="kt-stack" style="gap:26px">'
         '<div id="o-1" class="kt-eq h">$f(n)=\\sum_{k=0}^{n}\\binom nk\\left(8^k+3^k\\right)$</div>'
         '<div id="o-2" class="kt-eq h">$f(n)=9^n+4^n$</div>'
         '<div id="o-3" class="kt-eq h">$9^n+4^n\\le2\\cdot9^n\\ \\Rightarrow\\ f=O(9^n)$</div>'
         '<div id="o-4" class="kt-eq h">$\\frac{f(n)}{8^n}\\ge\\left(\\frac98\\right)^n\\to\\infty$</div></div>',
   panel=st.card("o-c", "rule", "🔑 $f=O(g)$: קיימים $c>0$, $n_0$ עם $f(n)\\le c\\,g(n)$ לכל $n\\ge n_0$")
         + st.card("o-r", "rule", "🔑 סכום מעריכיים: הבסיס הגדול קובע"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: חשבו את הסכום של $n$ מעל $k$ כפול $4^k$. והאם הוא $O(4^n)$?",
      say="שאלה ממבחן: חשבו את הסכום של אֶן מעל קֵיי, כפול ארבע בחזקת קֵיי. והאם הוא או גדולה של ארבע בחזקת אֶן?"),
    P("לפי הבינום עם $a=4$: הסכום הוא $(4+1)^n$, כלומר $5^n$.", do=show("q-1"),
      say="לפי הבינום עם אֵיי שווה ארבע: הסכום הוא ארבע ועוד אחת, בחזקת אֶן, כלומר חמש בחזקת אֶן."),
    P("עכשיו נניח בשלילה ש-$5^n=O(4^n)$. אז יש $c$, כך ש-$5^n\\le c\\cdot4^n$ מ-$n_0$ והלאה.", do=show("q-2"),
      say="עכשיו נניח בשלילה שחמש בחזקת אֶן הוא או גדולה של ארבע בחזקת אֶן. אז יש סִי, כך שחמש בחזקת אֶן קטן או "
          "שווה לסִי כפול ארבע בחזקת אֶן, מאֶן אפס והלאה."),
    P("מחלקים: חמש רבעים בחזקת $n$ קטן או שווה ל-$c$. אבל חמש רבעים בחזקת $n$ שואף לאינסוף. סתירה.",
      do=show("q-3"),
      say="מחלקים: חמש חלקי ארבע, בחזקת אֶן, קטן או שווה לסִי. אבל חמש חלקי ארבע בחזקת אֶן שואף לאינסוף. סתירה."),
    P("לכן התשובה: $f(n)=5^n$, והוא **לא** $O(4^n)$.", do=show("e-c"),
      say="לכן התשובה: אֶף של אֶן שווה חמש בחזקת אֶן, והוא לא או גדולה של ארבע בחזקת אֶן."),
    P("המלכודת: לשכוח את האחת ולכתוב שהסכום הוא $4^n$. ואז גם עונים ״כן״, וטועים פעמיים.", do=show("e-t"),
      say="המלכודת: לשכוח את האחת ולכתוב שהסכום הוא ארבע בחזקת אֶן. ואז גם עונים כן, וטועים פעמיים.", hold=0.4),
], stage='<div class="kt-stack" style="gap:30px">'
         '<div id="q-1" class="kt-eq h">$\\sum_{k=0}^{n}\\binom nk4^k1^{n-k}=(4+1)^n=5^n$</div>'
         '<div id="q-2" class="kt-eq h">$5^n\\le c\\cdot4^n\\quad(n\\ge n_0)$</div>'
         '<div id="q-3" class="kt-eq h">$\\left(\\frac54\\right)^n\\le c\\ ,\\quad\\left(\\frac54\\right)^n\\to\\infty$</div></div>',
   panel=STEM
         + st.card("e-c", "ex", "<b>תשובה</b>: $f(n)=5^n\\ne O(4^n)$")
         + st.card("e-t", "trap", "⚠️ $\\sum\\binom nk4^k=5^n$, לא $4^n$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: סכום של $n$ מעל $k$ כפול $a^k$ הוא $a+1$, בחזקת $n$.", do=show("r-1"),
      say="לסיכום: סכום של אֶן מעל קֵיי, כפול אֵיי בחזקת קֵיי, הוא אֵיי ועוד אחת, בחזקת אֶן."),
    P("סכום של שני מעריכיים מפצלים לשני בינומים, וחזקות מחופשות כותבים מחדש.", do=show("r-2")),
    P("כדי להראות $O$ מוצאים קבוע. כדי להפריך, מראים שהמנה לא חסומה.", do=show("r-3"),
      say="כדי להראות או גדולה, מוצאים קבוע. כדי להפריך, מראים שהמנה לא חסומה."),
    P("והבסיס הגדול ביותר הוא שקובע. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage='<div class="kt-stack"><div class="kt-big">$\\sum_{k=0}^n\\binom nka^k=(a+1)^n$</div></div>',
   panel=st.card("r-1", "rule", "🔑 $(a+1)^n$")
         + st.card("r-2", "rule", "🔑 מפצלים, ו-$2^{3k}=8^k$")
         + st.card("r-3", "rule", "🔑 $O$: קבוע $c$. הפרכה: מנה לא חסומה")
         + st.card("r-4", "trap", "⚠️ לא לשכוח את ה-$+1$"))

VIDEO = Video("K08", "counting", "סכומי בינום ו-O", [title, binom, bigo, exam, recap], bank={"19S-A-Q2c": None})
