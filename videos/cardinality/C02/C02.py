# -*- coding: utf-8 -*-
"""C02 · קבוצות בנות מנייה — video script (build: tools/video/vid.py C02).

Source: courses/cardinality/C02.js (lesson + goal). Exam anchor: original בסגנון מבחן (bank={}): "N×N×N is countable"
via f(a,b,c)=2^a 3^b 5^c, and "{(m,n) in N×N : m<n} is countable". Every bank item about countable sets is either a
C02/C03/C06 quiz item or a content twin of one (20A-A-Q1e = C02-Q5, 19A-A-Q5b = boss 18A-B-Q1b(1)), so none is solved.
Not used on purpose: the position of -5 in the order 0,1,-1,2,-2,... (the listing shown stops at -4 and no position
formula 2k-1 / 2k is written), the count of pairs before the diagonal m+n=4 (the lattice has no position numbers and no
formula for the size of a diagonal beyond the first three), {3,6,9,...}, Q against {x<-5}, Z×Z as an example, f=3^m 5^n
(boss) and the remark that a particular number has no preimage.
Worked examples (new): the odd numbers listed as a sequence; Z listed 0,1,-1,...; N×N by diagonals; f(m,n)=2^m 3^n with the
number 72 read back as (3,2); Q listed by |p|+q with repeated fractions skipped; the primes as an infinite subset of N.
Every number below is computed or asserted.
"""
from fractions import Fraction
from itertools import product
from sympy import factorint, primerange
from vid import P, Scene, Video, show, hide
import stage as st
import w_cardinality as w

# ---------------------------------------------------------------- numbers (verified)
ODD = [2 * k + 1 for k in range(8)]
assert ODD == [1, 3, 5, 7, 9, 11, 13, 15]

# Z: 0, 1, -1, 2, -2, ...: every integer once
def z_list(n):
    out = [0]
    k = 1
    while len(out) < n:
        out += [k, -k]
        k += 1
    return out[:n]
Z9 = z_list(9)
assert Z9 == [0, 1, -1, 2, -2, 3, -3, 4, -4]
Z201 = z_list(201)
assert len(set(Z201)) == 201 and set(Z201) == set(range(-100, 101))

# N x N by diagonals m+k = s, walked m = 0..s: all the pairs, once each
DIAG = [(m, s - m) for s in range(40) for m in range(s + 1)]
assert len(DIAG) == len(set(DIAG)) and all((m, k) in set(DIAG) for m in range(20) for k in range(20) if m + k < 40)

# f(m,n) = 2^m 3^n is injective, and 72 reads back as (3, 2)
F = {(m, n): 2 ** m * 3 ** n for m, n in product(range(30), repeat=2)}
assert len(set(F.values())) == len(F)
assert F[(2, 1)] == 12 and F[(1, 2)] == 18 and 72 == 2 ** 3 * 3 ** 2
assert factorint(72) == {2: 3, 3: 2} and F[(3, 2)] == 72

# Q listed by s = |p| + q (q >= 1), skipping a fraction that already appeared
def q_list(smax):
    seen = []
    for s in range(1, smax + 1):
        for q in range(1, s + 1):
            p = s - q
            for pp in ([p, -p] if p else [0]):
                fr = Fraction(pp, q)
                if fr not in seen:
                    seen.append(fr)
    return seen
QL = q_list(12)
assert len(QL) == len(set(QL))
assert all(Fraction(p, q) in QL for q in range(1, 12) for p in range(-(12 - q), 12 - q + 1) if abs(p) + q <= 12)
Q14 = QL[:14]
assert Q14 == [0, 1, -1, 2, -2, Fraction(1, 2), Fraction(-1, 2), 3, -3, Fraction(1, 3), Fraction(-1, 3), 4, -4,
               Fraction(3, 2)]


def tex_frac(x):
    x = Fraction(x)
    if x.denominator == 1:
        return f"${x.numerator}$"
    return f"${'-' if x < 0 else ''}\\frac{{{abs(x.numerator)}}}{{{x.denominator}}}$"


# the primes: an infinite subset of N (Euclid: a prime divisor of p1...pk + 1 is a new prime)
PR = list(primerange(2, 40))
assert PR[:8] == [2, 3, 5, 7, 11, 13, 17, 19]
for k in range(2, 6):
    prod = 1
    for p_ in PR[:k]:
        prod *= p_
    assert all((prod + 1) % p_ for p_ in PR[:k])             # none of the first k primes divides the product plus one

# exam: N^3 -> N*, g(a,b,c) = 2^a 3^b 5^c is injective, and its image is infinite
G = {(a, b, c): 2 ** a * 3 ** b * 5 ** c for a, b, c in product(range(12), repeat=3)}
assert len(set(G.values())) == len(G)
assert all(factorint(v) == {**({2: a} if a else {}), **({3: b} if b else {}), **({5: c} if c else {})}
           for (a, b, c), v in G.items())
assert len({G[(a, 0, 0)] for a in range(12)}) == 12          # (a,0,0) alone gives infinitely many values
# (b) {(m,n): m<n} is an infinite subset of N x N: it contains (0,n) for every n >= 1
SUB = [(m, n) for m in range(30) for n in range(30) if m < n]
assert all((0, n) in SUB for n in range(1, 30))

# ---------------------------------------------------------------- figures
ODDSEQ = w.seq("os", [f"${t}$" for t in ODD] + ["$\\cdots$"])
ZSEQ = w.seq("zs", [f"${t}$" for t in Z9] + ["$\\cdots$"])
QSEQ = w.seq("qs", [tex_frac(t) for t in Q14] + ["$\\cdots$"], maxw=1000)
PSEQ = w.seq("ps", [f"${t}$" for t in PR[:8]] + ["$\\cdots$"])
GRID, PTS = w.grid("g", 5)

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נכיר קבוצות בנות מנייה: הקבוצות האינסופיות שאפשר לסדר בסדרה."),
    P("נראה שהשלמים, הזוגות של טבעיים וגם הרציונליים בני מנייה, אף שנראה שיש בהם הרבה יותר."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">C02 · עוצמות</div><h1>קבוצות בנות מנייה</h1>'
         '<p>מה זה אומר לסדר אינסוף איברים בסדרה, ומי נכנס לקבוצה הזו.</p>', layout="title")

idea = Scene("idea", "בת מנייה", [
    P("קבוצה אינסופית היא בת מנייה אם יש לה אותה עוצמה כמו לטבעיים. את העוצמה הזו מסמנים $\\aleph_0$.",
      say="קבוצה אינסופית היא בת מנייה אם יש לה אותה עוצמה כמו לטבעיים. את העוצמה הזו מסמנים אָלֶף אֶפֶס.",
      do=show("i-c1")),
    P("בפועל זה אומר שאפשר לכתוב את האיברים בסדרה: ראשון, שני, שלישי, וכן הלאה.", do=show("os-c0", "os-c1", "os-c2")),
    P("למשל המספרים האי-זוגיים החיוביים: אחת, שלוש, חמש, שבע, ותמיד הלאה.",
      do=show("os-c3", "os-c4", "os-c5", "os-c6", "os-c7", "os-c8")),
    P("כדי שהסדרה תהיה התאמה, כל איבר של הקבוצה חייב להופיע, ושום איבר לא מופיע פעמיים.", do=show("i-c2", "i-c3")),
    P("אם איבר אחד אף פעם לא יגיע לתורו, הסידור לא טוב.", do=show("i-t"), hold=0.4),
], stage=f'<div class="cd-stack" style="gap:30px">{ODDSEQ}</div>',
   panel=st.card("i-c1", "rule", "🔑 בת מנייה: $|A|=|\\mathbb{N}|=\\aleph_0$")
         + st.card("i-c2", "plain", "מקום $0,1,2,\\dots$ ← איבר")
         + st.card("i-c3", "plain", "כל איבר <b>פעם אחת</b> בדיוק")
         + st.card("i-t", "trap", "⚠️ איבר שלא מופיע: אין התאמה"))

zed = Scene("zed", "השלמים", [
    P("נסדר את כל המספרים השלמים. אי אפשר להתחיל מהקטן ביותר, כי אין כזה.", do=show("z-c0")),
    P("לכן מתחילים מאפס, ואז הולכים לסירוגין: חיובי, שלילי, חיובי, שלילי.", do=show("zs-c0", "zs-c1", "zs-c2")),
    P("אפס, אחת, מינוס אחת, שתיים, מינוס שתיים, שלוש, מינוס שלוש, וכן הלאה.",
      do=show("zs-c3", "zs-c4", "zs-c5", "zs-c6", "zs-c7", "zs-c8", "zs-c9")),
    P("כל שלם חיובי מופיע, וכל שלם שלילי מופיע, ואפס מופיע, וכל אחד מהם פעם אחת בדיוק.", do=show("z-c1")),
    P("לכן הסדרה היא התאמה בין הטבעיים לשלמים, והשלמים בני מנייה.", do=show("z-c2")),
    P("שימו לב: הטבעיים הם רק חלק מהשלמים, ובכל זאת לשתי הקבוצות אותה עוצמה.", hold=0.4),
], stage=f'<div class="cd-stack" style="gap:30px">{ZSEQ}</div>',
   panel=st.card("z-c0", "plain", "אין שלם <b>קטן ביותר</b>: לא מתחילים משם")
         + st.card("z-c1", "plain", "סירוגין: חיובי, שלילי")
         + st.card("z-c2", "rule", "🔑 $\\mathbb{Z}$ בת מנייה"))

pairs = Scene("pairs", "זוגות של טבעיים", [
    P("עכשיו הזוגות $(m,n)$ של מספרים טבעיים. איך מסדרים אותם בסדרה אחת?",
      say="עכשיו הזוגות אֶם ואֶן של מספרים טבעיים. איך מסדרים אותם בסדרה אחת?"),
    P("לא אפשר לעבור קודם על כל השורה הראשונה: היא אינסופית, ושום זוג אחר לא היה מגיע לתורו.", do=show("p-t")),
    P("הפתרון: עוברים אלכסון אחרי אלכסון. באלכסון הראשון יש זוג אחד: אפס, אפס.",
      do=show("g-d0", "g-hp0-0", "g-w0")),
    P("באלכסון השני שני זוגות: מתחילים באפס, אחת, ואז אחת, אפס.", do=show("g-d1", "g-hp0-1", "g-hp1-0", "g-w1")),
    P("באלכסון השלישי שלושה זוגות, ואחריו הרביעי, וכן הלאה.",
      do=show("g-d2", "g-hp0-2", "g-hp1-1", "g-hp2-0", "g-w2")),
    P("כל אלכסון הוא קבוצה סופית, ולכן כל זוג מגיע לתורו אחרי מספר סופי של צעדים.", do=show("p-c1")),
    P("כך כל זוג מופיע בסדרה פעם אחת בדיוק. לכן $\\mathbb{N}\\times\\mathbb{N}$ בת מנייה.",
      say="כך כל זוג מופיע בסדרה פעם אחת בדיוק. לכן מכפלת הטבעיים בטבעיים בת מנייה.", do=show("p-c2"), hold=0.4),
], stage=f'<div class="cd-stack">{GRID}</div>',
   panel=st.card("p-t", "trap", "⚠️ שורה אחר שורה: זוגות לא יגיעו לתור")
         + st.card("p-c1", "plain", "כל אלכסון <b>סופי</b>")
         + st.card("p-c2", "rule", "🔑 $\\mathbb{N}\\times\\mathbb{N}$ בת מנייה"))

inj = Scene("inj", "דרך נוספת", [
    P("יש דרך נוספת, בלי לסדר כלום: פונקציה חח״ע מהזוגות אל הטבעיים.", do=show("j-f")),
    P("נגדיר $f(m,n)=2^m\\cdot3^n$. למשל הזוג שתיים, אחת נותן ארבע כפול שלוש, שנים עשר.",
      say="נגדיר אֶף של אֶם ואֶן, שווה שתיים בחזקת אֶם, כפול שלוש בחזקת אֶן. למשל הזוג שתיים, אחת, נותן ארבע כפול שלוש, שנים עשר.",
      do=show("j-1")),
    P("למה זה חח״ע? מהמספר אפשר לשחזר את הזוג. שבעים ושניים הוא שתיים בשלישית כפול שלוש בריבוע.",
      say="למה זה חד חד ערכית? מהמספר אפשר לשחזר את הזוג. שבעים ושניים הוא שתיים בחזקת שלוש, כפול שלוש בחזקת שתיים.",
      do=show("j-2", "j-3", "j-4")),
    P("לפי יחידות הפירוק לראשוניים אין פירוק אחר, ולכן הזוג היחיד הוא שלוש, שתיים.", do=show("j-5")),
    P("אז זוגות שונים נותנים מספרים שונים, והזוגות מתאימים בדיוק לתת-קבוצה של הטבעיים.", do=show("j-c1")),
    P("והיא אינסופית. וכל תת-קבוצה אינסופית של קבוצה בת מנייה היא בת מנייה.", do=show("j-c2"), hold=0.4),
], stage='<div class="cd-stack" style="gap:20px">'
         '<div id="j-f" class="cd-big h">$f(m,n)=2^m\\cdot3^n$</div>'
         '<div id="j-1" class="cd-big h" style="font-size:38px">$f(2,1)=4\\cdot3=12$</div>'
         '<div id="j-2" class="cd-big h" style="font-size:38px">$f(1,2)=2\\cdot9=18$</div>'
         '<div id="j-3" class="cd-big h" style="font-size:38px">$72=?$</div>'
         '<div id="j-4" class="cd-big h" style="font-size:38px">$72=8\\cdot9=2^3\\cdot3^2$</div>'
         '<div id="j-5" class="cd-big h" style="font-size:38px;color:var(--brand)">$72=f(3,2)$, ורק הוא</div></div>',
   panel=st.card("j-c1", "plain", "חח״ע: זוג ← מספר אחר")
         + st.card("j-c2", "rule", "🔑 תת-קבוצה אינסופית של בת מנייה: <b>בת מנייה</b>"))

rat = Scene("rat", "הרציונליים", [
    P("הרציונליים. כל רציונלי הוא שבר, וכל שבר הוא זוג של שלמים: מונה ומכנה.", do=show("q-c1")),
    P("אפשר לכתוב גם רשימה מפורשת. מסדרים לפי הסכום של הערך המוחלט של המונה ועוד המכנה.",
      do=show("q-c3", "qs-c0")),
    P("קודם אפס. אחר כך הסכום שתיים: אחת ומינוס אחת. אחר כך הסכום שלוש: שתיים, מינוס שתיים, חצי ומינוס חצי.",
      do=show("qs-c1", "qs-c2", "qs-c3", "qs-c4", "qs-c5", "qs-c6")),
    P("בסכום ארבע בא שלוש, שליש, ומינוס שלוש ומינוס שליש. את שני חלקי שתיים דילגנו, כי אחת כבר הופיע.",
      say="בסכום ארבע באים שלוש, ומינוס שלוש, שליש, ומינוס שליש. את שתיים חלקי שתיים דילגנו, כי אחת כבר הופיע.",
      do=show("qs-c7", "qs-c8", "qs-c9", "qs-c10", "q-t1")),
    P("כל רציונלי בסוף מגיע לתורו, כי לכל סכום יש רק מספר סופי של שברים.",
      do=show("qs-c11", "qs-c12", "qs-c13", "qs-c14", "q-c2")),
    P("המלכודת: אי אפשר לסדר את הרציונליים לפי הגודל, כי אין רציונלי שבא אחרי אפס.", do=show("q-t2"), hold=0.4),
], stage=f'<div class="cd-stack" style="gap:24px">{QSEQ}</div>',
   panel=st.card("q-c1", "plain", "$\\frac pq$: זוג של שלמים")
         + st.card("q-c2", "rule", "🔑 $\\mathbb{Q}$ בת מנייה")
         + st.card("q-c3", "plain", "לפי $|p|+q$, בלי חזרות")
         + st.card("q-t1", "plain", "מדלגים על שבר שכבר הופיע")
         + st.card("q-t2", "trap", "⚠️ לא לפי הגודל: אין שבר ״הבא״"))

sub = Scene("sub", "תת-קבוצות", [
    P("עוד כלל שימושי: תת-קבוצה אינסופית של קבוצה בת מנייה היא בת מנייה.", do=show("s-c1")),
    P("למשל הראשוניים. הם תת-קבוצה של הטבעיים: שתיים, שלוש, חמש, שבע, אחד עשר.",
      do=show("ps-c0", "ps-c1", "ps-c2", "ps-c3", "ps-c4", "ps-c5", "ps-c6", "ps-c7", "ps-c8")),
    P("והם אינסופיים. אם הראשוניים הראשונים הם רשימה סופית, מכפלתם ועוד אחת לא מתחלקת באף אחד מהם.",
      do=show("s-c3")),
    P("לכן יש גורם ראשוני חדש. כלומר הראשוניים אינסופיים, ולכן הם בני מנייה.", do=show("s-c4"), hold=0.4),
], stage=f'<div class="cd-stack" style="gap:30px">{PSEQ}</div>',
   panel=st.card("s-c1", "rule", "🔑 אינסופית $\\subseteq$ בת מנייה: <b>בת מנייה</b>")
         + st.card("s-c3", "plain", "$p_1p_2\\cdots p_k+1$: אף $p_i$ לא מחלק אותו")
         + st.card("s-c4", "ex", "הראשוניים: אינסוף, בני מנייה"))

# ---- exam style
EX = ('<div class="cd-stack" style="gap:22px">'
      '<div id="e-1" class="cd-big h" style="font-size:38px">$g(a,b,c)=2^a\\cdot3^b\\cdot5^c$</div>'
      '<div id="e-2" class="cd-chip key h">יחידות הפירוק: מהמספר קוראים $(a,b,c)$</div>'
      '<div id="e-3" class="cd-big h" style="font-size:38px">$g$ חח״ע, ולכן $\\mathbb{N}^3\\sim g(\\mathbb{N}^3)\\subseteq\\mathbb{N}$</div>'
      '<div id="e-4" class="cd-big h" style="font-size:38px">$g(a,0,0)=2^a$: אינסוף ערכים</div>'
      '<div id="e-5" class="cd-chip ok h">(א) $\\mathbb{N}^3$ בת מנייה ✓</div>'
      '<div id="e-6" class="cd-big h" style="font-size:38px">$(0,n)\\in A$ לכל $n\\geq1$</div>'
      '<div id="e-7" class="cd-chip ok h">(ב) $A$ בת מנייה ✓</div></div>')
STEM = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>(א) הראו ש-$\\mathbb{N}\\times\\mathbb{N}\\times\\mathbb{N}$ בת מנייה. '
        '(ב) הראו ש-$A=\\{(m,n)\\in\\mathbb{N}\\times\\mathbb{N}\\mid m<n\\}$ בת מנייה.</div>')
exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן, בשני חלקים. בחלק א׳ צריך להראות שהשלשות של טבעיים הן בנות מנייה.",
      say="שאלה בסגנון מבחן, בשני חלקים. בחלק אלף צריך להראות שהשלשות של טבעיים הן בנות מנייה."),
    P("נגדיר פונקציה מהשלשות אל הטבעיים: $g(a,b,c)=2^a3^b5^c$.",
      say="נגדיר פונקציה מהשלשות אל הטבעיים: ג'י של אֵיי בִּי סִי, שווה שתיים בחזקת אֵיי, כפול שלוש בחזקת בִּי, כפול חמש בחזקת סִי.",
      do=show("e-1")),
    P("היא חח״ע: מהמספר אפשר לקרוא את שלוש החזקות, לפי יחידות הפירוק לראשוניים.", do=show("e-2")),
    P("לכן $\\mathbb{N}^3$ מתאימה לתת-קבוצה של הטבעיים, התמונה של $g$.",
      say="לכן קבוצת השלשות מתאימה לתת-קבוצה של הטבעיים, התמונה של ג'י.", do=show("e-3")),
    P("נשאר להראות שהתמונה אינסופית. כבר השלשות $(a,0,0)$ נותנות את כל החזקות של שתיים.",
      say="נשאר להראות שהתמונה אינסופית. כבר השלשות אֵיי, אפס, אפס, נותנות את כל החזקות של שתיים.", do=show("e-4")),
    P("תת-קבוצה אינסופית של הטבעיים היא בת מנייה, ולכן גם השלשות. חלק א׳ הושלם.",
      say="תת-קבוצה אינסופית של הטבעיים היא בת מנייה, ולכן גם השלשות. חלק אלף הושלם.", do=show("e-5", "x-t1")),
    P("בחלק ב׳, $A$ היא תת-קבוצה של $\\mathbb{N}\\times\\mathbb{N}$, שהיא בת מנייה.",
      say="בחלק בית, אֵיי היא תת-קבוצה של מכפלת הטבעיים בטבעיים, שהיא בת מנייה."),
    P("וגם $A$ אינסופית: הזוג אפס, $n$ שייך אליה לכל $n$ מאחת ומעלה.",
      say="וגם אֵיי אינסופית: הזוג אפס, אֶן, שייך אליה לכל אֶן מאחת ומעלה.", do=show("e-6")),
    P("תת-קבוצה אינסופית של בת מנייה, ולכן $A$ בת מנייה.",
      say="תת-קבוצה אינסופית של קבוצה בת מנייה, ולכן אֵיי בת מנייה.", do=show("e-7", "x-t2"), hold=0.5),
], stage=EX, panel=STEM
        + st.card("x-t1", "trap", "⚠️ $g$ לא חייבת להיות על $\\mathbb{N}$")
        + st.card("x-t2", "trap", "⚠️ לבדוק שהתת-קבוצה <b>אינסופית</b>"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: קבוצה בת מנייה אפשר לסדר בסדרה, וכל איבר מופיע בה בדיוק פעם אחת.", do=show("r-1")),
    P("הטבעיים, השלמים, הזוגות של טבעיים והרציונליים, כולם בעוצמה אָלֶף אֶפֶס.", do=show("r-2")),
    P("כדי להראות את זה אפשר לסדר בסדרה, או למצוא פונקציה חח״ע אל הטבעיים.", do=show("r-3")),
    P("ותת-קבוצה אינסופית של בת מנייה היא בת מנייה. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="cd-stack"><div class="cd-big">$\\mathbb{N},\\ \\mathbb{Z},\\ \\mathbb{N}\\times\\mathbb{N},\\ \\mathbb{Q}$: $\\aleph_0$</div></div>',
   panel=st.card("r-1", "rule", "🔑 בת מנייה: סדרה, כל איבר פעם אחת")
         + st.card("r-2", "plain", "$\\mathbb{N},\\mathbb{Z},\\mathbb{N}^2,\\mathbb{Q}$ כולן $\\aleph_0$")
         + st.card("r-3", "plain", "או: חח״ע אל $\\mathbb{N}$")
         + st.card("r-4", "rule", "🔑 אינסופית בתוך בת מנייה: בת מנייה"))

VIDEO = Video("C02", "cardinality", "קבוצות בנות מנייה",
              [title, idea, zed, pairs, inj, rat, sub, exam, recap], bank={})
