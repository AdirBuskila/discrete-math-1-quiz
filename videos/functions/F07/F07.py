# -*- coding: utf-8 -*-
"""F07 · קצב גדילה של פונקציות — video script (build: tools/video/vid.py F07).

Source: courses/functions/C07.js (lesson + goal). Exam anchor: original בסגנון מבחן (bank={}): order n log n, n^3, 3^n,
2^(2n), n! by growth rate and prove 2^(2n) is not O(3^n) (the quotient (4/3)^n is unbounded). The bank has no big-O item
(topic 'functions' is about maps only), so no bank id is solved here.
Not used on purpose: every C07 quiz item (n! / 100^n / n^100 / 2^n n^2, the n0 of 2^n > n^3, 4^n vs 2^n and 2^(n+3),
n^2 vs n^2/10+n, and 3n^2+100n with c = 103) and the lesson's 3n^2+100n and n^3 versus 2^n.
Worked examples (new): 4n^2+30n+7 = O(n^2) with c = 41, n0 = 1 (and that 40 fails at n = 1); n^2 versus 2^n (table, the
curves, n0 = 5, quotient -> 0 through consecutive terms); 7n^2+n versus n^2+3n (quotient -> 7, both are O of the other);
3^(n+2) = 9 * 3^n = O(3^n) but 9^n is not O(3^n).
Everything below is checked numerically with exact integers/fractions or with sympy limits.
"""
import math
from fractions import Fraction
import sympy as sp
from vid import P, Scene, Video, show, hide
import stage as st
import w_functions as w
import w_induction as wi

n = sp.symbols("n", positive=True, integer=True)

# ---------------------------------------------------------------- 4n^2 + 30n + 7 = O(n^2)
f1 = lambda k: 4 * k * k + 30 * k + 7
assert all(f1(k) <= 41 * k * k for k in range(1, 10000))
assert f1(1) == 41 and f1(1) > 40 * 1 ** 2                   # 40 fails at n = 1
assert all(Fraction(f1(k), k * k) <= 41 for k in range(1, 3000)) and max(Fraction(f1(k), k * k) for k in range(1, 3000)) == 41
assert f1(0) == 7 > 41 * 0                                    # why n >= 1 (n0 = 1) matters

# ---------------------------------------------------------------- n^2 versus 2^n
rows = [(k, k * k, 2 ** k) for k in range(1, 9)]
better = [k for k in range(1, 200) if 2 ** k > k * k]
assert better[0] == 1 and 2 not in better and 3 not in better and 4 not in better
assert all(2 ** k > k * k for k in range(5, 400)) and 2 ** 4 == 4 * 4 and 2 ** 3 < 3 * 3
# consecutive terms: n^2 / 2^n is multiplied by (1 + 1/n)^2 / 2 < 1 from n = 3 on, so the quotient shrinks to 0
assert all(Fraction((k + 1) ** 2, 2) / k ** 2 < 1 for k in range(3, 1000))
assert sp.limit(n ** 2 / 2 ** n, n, sp.oo) == 0

# ---------------------------------------------------------------- 7n^2+n versus n^2+3n: the quotient tends to 7
assert sp.limit((7 * n ** 2 + n) / (n ** 2 + 3 * n), n, sp.oo) == 7
assert all(7 * k * k + k <= 7 * (k * k + 3 * k) for k in range(1, 5000))          # f <= 7 g
assert all(k * k + 3 * k <= 4 * (7 * k * k + k) for k in range(1, 5000))          # g <= 4 f

# ---------------------------------------------------------------- constants in the exponent
assert all(3 ** (k + 2) == 9 * 3 ** k for k in range(0, 60))
assert sp.limit(9 ** n / 3 ** n, n, sp.oo) == sp.oo and all(Fraction(9 ** k, 3 ** k) == 3 ** k for k in range(1, 40))

# ---------------------------------------------------------------- exam (original): the five functions and 2^(2n) versus 3^n
fs = [("n log n", lambda k: k * math.log2(k)), ("n^3", lambda k: k ** 3), ("3^n", lambda k: 3 ** k),
      ("4^n", lambda k: 4 ** k), ("n!", lambda k: math.factorial(k))]
for (_, a), (_, b) in zip(fs, fs[1:]):
    assert all(a(k) < b(k) for k in range(60, 120))                 # strictly ordered from n = 60 on
# the exact quotients
assert sp.limit(n * sp.log(n) / n ** 3, n, sp.oo) == 0
assert sp.limit(n ** 3 / 3 ** n, n, sp.oo) == 0
assert sp.limit(3 ** n / 4 ** n, n, sp.oo) == 0
assert sp.limit(4 ** n / sp.factorial(n), n, sp.oo) == 0
assert all(Fraction(4 ** k, 3 ** k) == Fraction(4, 3) ** k for k in range(1, 30))
assert Fraction(4, 3) ** 40 > 10 ** 4                               # (4/3)^n grows beyond any fixed c
assert all(4 ** k == 2 ** (2 * k) for k in range(0, 50))

# ---------------------------------------------------------------- figures
PROOF = wi.lines("pf", [("1", "לכל $n\\ge1$", "30n\\le30n^2\\quad,\\quad 7\\le7n^2"),
                        ("2", "לכן", "4n^2+30n+7\\le4n^2+30n^2+7n^2"),
                        ("3", "סכום", "=41n^2"),
                        ("4", "נבחר", "c=41,\\quad n_0=1")])
TAB = w.vtable("tb", ["$n$", "$n^2$", "$2^n$", ""], [(f"${k}$", f"${k * k}$", f"${2 ** k}$", ("$>$" if 2 ** k > k * k else "$\\le$"))
                                                       for k in range(1, 9)])
CUR = w.curves("cv", [("sq", lambda k: k * k, 0), ("ex", lambda k: 2 ** k, 1)], 0, 8, 70, cross=5)
LEG = ('<div class="fn-leg"><span id="cv-l-sq" class="fn-lg c0 h">$n^2$</span><span id="cv-l-ex" class="fn-lg c1 h">$2^n$</span></div>')
LAD = ('<div class="fn-ladder">'
       + '<span class="fn-lr h" id="ld-0">$\\log\\,n$</span>'
       + "".join(f'<span class="fn-ll h" id="ld-a{i}">$\\ll$</span><span class="fn-lr h" id="ld-{i}">{t}</span>'
                 for i, t in enumerate(["$\\sqrt n$", "$n$", "$n\\,\\log\\,n$", "$n^2$", "$n^3$", "$2^n$", "$3^n$", "$n!$", "$n^n$"], 1))
       + '</div>')
EX = wi.lines("ex", [("1", "$n^3$ מול $3^n$", "\\dfrac{n^3}{3^n}\\to0"), ("2", "$3^n$ מול $4^n$", "\\dfrac{3^n}{4^n}=\\left(\\dfrac34\\right)^n\\to0"),
                     ("3", "$2^{2n}$", "2^{2n}=4^n"),
                     ("4", "המנה", "\\dfrac{4^n}{3^n}=\\left(\\dfrac43\\right)^n"),
                     ("5", "לא חסומה", "\\left(\\dfrac43\\right)^n\\to\\infty")])

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד להשוות איך פונקציות גדלות."),
    P("נראה מה זה אומר ש-$f$ היא $O$ של $g$, איך מסדרים פונקציות מהאיטית למהירה, ואיך מכריעים עם מנה."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">F07 · פונקציות</div><h1>קצב גדילה של פונקציות</h1>'
         '<p>לסדר פונקציות לפי קצב הגדילה שלהן, ולהכריע אם $f(n)=O(g(n))$ בעזרת מנה או חסם.</p>', layout="title")
title.phrases[1] = P("נראה מה זה אומר ש-$f$ היא $O$ של $g$, איך מסדרים פונקציות מהאיטית למהירה, ואיך מכריעים עם מנה.",
                     say="נראה מה זה אומר שאף היא או גדול של גי, איך מסדרים פונקציות מהאיטית למהירה, ואיך מכריעים עם מנה.")

idea = Scene("idea", "הרעיון", [
    P("כשמשווים פונקציות, מעניין מה קורה כש-$n$ גדול. התחלה קטנה לא משנה.",
      say="כשמשווים פונקציות, מעניין מה קורה כשאֶן גדול. התחלה קטנה לא משנה.", do=show("i-c1")),
    P("אומרים ש-$f$ היא $O$ של $g$ אם קיימים קבוע $c$ ומקום התחלה $n_0$.",
      say="אומרים שאף היא או גדול של גי, אם קיימים קבוע סִי ומקום התחלה אֶן אפס.", do=show("i-c2")),
    P("כך ש-$f(n)$ קטן או שווה ל-$c$ כפול $g(n)$ לכל $n$ מ-$n_0$ והלאה.",
      say="כך שאף של אֶן קטן או שווה לסי כפול גי של אֶן, לכל אֶן מאֶן אפס והלאה."),
    P("נבדוק את $f(n)=4n^2+30n+7$. נראה שהיא $O$ של $n$ בריבוע.",
      say="נבדוק את אף של אֶן שווה ארבע אֶן בריבוע ועוד שלושים אֶן ועוד שבע. נראה שהיא או גדול של אֶן בריבוע."),
    P("מ-$n=1$ והלאה, $30n$ לא גדול מ-$30n^2$, ושבע לא גדול משבע $n$ בריבוע.", do=show("pf-1"),
      say="מאֶן שווה אחת והלאה, שלושים אֶן לא גדול משלושים אֶן בריבוע, ושבע לא גדול משבע אֶן בריבוע."),
    P("מחליפים כל איבר בגדול ממנו: ארבע ועוד שלושים ועוד שבע, כפול $n$ בריבוע.", do=show("pf-2", "pf-3"),
      say="מחליפים כל איבר בגדול ממנו, ומקבלים ארבע ועוד שלושים ועוד שבע, כפול אֶן בריבוע."),
    P("אז $c=41$ ו-$n_0=1$ עובדים. הקבוע לא חייב להיות הקטן ביותר, רק לקיים את התנאי.", do=show("pf-4", "i-c3"),
      say="אז סִי שווה ארבעים ואחת ואֶן אפס שווה אחת עובדים. הקבוע לא חייב להיות הקטן ביותר, רק לקיים את התנאי."),
    P("ומה אם $c=40$? ב-$n=1$ הפונקציה שווה ארבעים ואחת, והחסם ארבעים. נכשל.", do=show("i-c4"),
      say="ומה אם סִי שווה ארבעים? באֶן שווה אחת הפונקציה שווה ארבעים ואחת, והחסם ארבעים. נכשל.", hold=0.4),
], stage=f'<div class="fn-stack">{PROOF}</div>',
   panel=st.card("i-c1", "plain", "מעניין: מה קורה ל-$n$ גדול")
         + st.card("i-c2", "rule", "🔑 $f=O(g)$: $\\exists c,n_0$ עם $f(n)\\le c\\,g(n)$ לכל $n\\ge n_0$")
         + st.card("i-c3", "ex", "$4n^2+30n+7\\le41n^2$ לכל $n\\ge1$")
         + st.card("i-c4", "trap", "⚠️ $c$ חייב להתאים גם ל-$n_0$ עצמו"))

ladder = Scene("ladder", "סולם הגדילה", [
    P("יש סדר קבוע שכדאי להכיר. מהאיטי אל המהיר, כל אחת גדלה לאט יותר מהבאה.", do=show("ld-0")),
    P("לוגריתם, שורש, ואז $n$ עצמו.", do=show("ld-a1", "ld-1", "ld-a2", "ld-2"),
      say="לוג אֶן, שורש אֶן, ואז אֶן עצמו."),
    P("אחריו $n$ כפול לוג $n$, ואז פולינומים: $n$ בריבוע, $n$ בשלישית.", do=show("ld-a3", "ld-3", "ld-a4", "ld-4", "ld-a5", "ld-5"),
      say="אחריו אֶן כפול לוג אֶן, ואז פולינומים: אֶן בריבוע, אֶן בשלישית."),
    P("כל פולינום נעקף על ידי מעריכית: שתיים בחזקת $n$, ואחריה שלוש בחזקת $n$.", do=show("ld-a6", "ld-6", "ld-a7", "ld-7"),
      say="כל פולינום נעקף על ידי מעריכית: שתיים בחזקת אֶן, ואחריה שלוש בחזקת אֶן."),
    P("ולבסוף עצרת, ואחריה $n$ בחזקת $n$.", do=show("ld-a8", "ld-8", "ld-a9", "ld-9"),
      say="ולבסוף אֶן עצרת, ואחריה אֶן בחזקת אֶן."),
    P("הסימן קטן בהרבה אומר: המנה של השמאלית בימנית שואפת לאפס.", do=show("l-c1")),
    P("כלומר מכפלה בקבוע לא מזיזה פונקציה במדרגה. רק לעבור לעמודה אחרת בסולם משנה.", do=show("l-c2"), hold=0.4),
], stage=f'<div class="fn-stack">{LAD}</div>',
   panel=st.card("l-c1", "rule", "🔑 $f\\ll g$ אם $\\dfrac{f(n)}{g(n)}\\to0$")
         + st.card("l-c2", "plain", "מכפלה בקבוע: אותה מדרגה"))

quot = Scene("quot", "משווים עם מנה", [
    P("איך מכריעים בין שתי פונקציות? מסתכלים על המנה שלהן כש-$n$ גדול.", do=show("q-c1"),
      say="איך מכריעים בין שתי פונקציות? מסתכלים על המנה שלהן כשאֶן גדול."),
    P("נשווה $n$ בריבוע ושתיים בחזקת $n$. בטבלה, שתיים בחזקת $n$ בהתחלה לא גדולה יותר.",
      say="נשווה אֶן בריבוע ושתיים בחזקת אֶן. בטבלה, שתיים בחזקת אֶן בהתחלה לא גדולה יותר.",
      do=show(*[f"tb-r{i}" for i in range(4)])),
    P("באחת היא עוד גדולה. בשתיים שוות, בשלוש קטנה, ובארבע שוות.",
      say="באחת היא עוד גדולה. בשתיים שוות, בשלוש קטנה, ובארבע שוות."),
    P("אבל מחמש והלאה היא תמיד גדולה יותר.", do=show(*[f"tb-r{i}" for i in range(4, 8)])),
    P("בגרף רואים את המפגש. הקו הכחול הוא $n$ בריבוע, והכתום שתיים בחזקת $n$.",
      say="בגרף רואים את המפגש. הקו הכחול הוא אֶן בריבוע, והכתום שתיים בחזקת אֶן.",
      do=hide("tw", "tb", *[f"tb-r{i}" for i in range(8)]) + show("cw", "cv-c-sq", "cv-c-ex", "cv-l-sq", "cv-l-ex")),
    P("אחרי חמש הכתום כבר לא נתפס.", do=show("cv-x")),
    P("למה זה נשאר ככה? כשעוברים מ-$n$ ל-$n+1$, שתיים בחזקת $n$ מוכפלת בשתיים.",
      say="למה זה נשאר ככה? כשעוברים מאֶן לאֶן ועוד אחת, שתיים בחזקת אֶן מוכפלת בשתיים.", do=show("q-c2")),
    P("ו-$n$ בריבוע מוכפלת רק ב-$(1+\\frac1n)^2$, שקטן מארבע ומתקרב לאחת.",
      say="ואֶן בריבוע מוכפלת רק באחת ועוד אחד חלקי אֶן, בריבוע, שקטן מארבע ומתקרב לאחת."),
    P("לכן המנה של $n^2$ ו-$2^n$ קטנה בכל צעד, והיא שואפת לאפס. אז $n^2=O(2^n)$.",
      say="לכן המנה של אֶן בריבוע ושתיים בחזקת אֶן קטנה בכל צעד, והיא שואפת לאפס. אז אֶן בריבוע הוא או גדול של שתיים בחזקת אֶן.",
      do=show("q-c3"), hold=0.4),
], stage=f'<div class="fn-stack"><div style="position:relative;width:860px;height:560px">'
         f'<div id="tw" style="position:absolute;left:50px;top:0">{TAB}</div>'
         f'<div id="cw" class="h" style="position:absolute;left:0;top:0">{CUR}<div style="margin-top:6px">{LEG}</div></div></div></div>',
   panel=st.card("q-c1", "rule", "🔑 $\\dfrac{f}{g}\\to0$: $f=O(g)$ ו-$g\\ne O(f)$")
         + st.card("q-c2", "ex", "$\\dfrac{(n+1)^2}{2^{n+1}}\\Big/\\dfrac{n^2}{2^n}=\\dfrac{(1+1/n)^2}{2}<1$")
         + st.card("q-c3", "rule", "✓ $n^2=O(2^n)$, מ-$n_0=5$"))

const = Scene("const", "מנה שואפת לקבוע", [
    P("ומה כשהמנה לא שואפת לאפס? ניקח $7n^2+n$ מול $n^2+3n$.",
      say="ומה כשהמנה לא שואפת לאפס? ניקח שבע אֶן בריבוע ועוד אֶן, מול אֶן בריבוע ועוד שלוש אֶן.", do=show("c-1")),
    P("מחלקים בחזקה הגבוהה: שבע ועוד אחד חלקי $n$, חלקי אחת ועוד שלוש חלקי $n$.",
      say="מחלקים בחזקה הגבוהה: שבע ועוד אחד חלקי אֶן, חלקי אחת ועוד שלוש חלקי אֶן.", do=show("c-2")),
    P("כש-$n$ גדול, המנה מתקרבת לשבע. קבוע חיובי.", do=show("c-3"),
      say="כשאֶן גדול, המנה מתקרבת לשבע. קבוע חיובי."),
    P("אז כל אחת $O$ של השנייה: למשל $f\\le7g$ וגם $g\\le4f$ לכל $n$ מאחת.",
      say="אז כל אחת או גדול של השנייה: למשל אף קטן או שווה לשבע גי, וגם גי קטן או שווה לארבע אף, לכל אֶן מאחת.",
      do=show("c-c1"), hold=0.4),
], stage='<div class="fn-stack">'
         '<div id="c-1" class="fn-big h">$\\dfrac{7n^2+n}{n^2+3n}$</div>'
         '<div id="c-2" class="fn-big h">$=\\dfrac{7+\\frac1n}{1+\\frac3n}$</div>'
         '<div id="c-3" class="fn-big h">$\\longrightarrow\\ 7$</div></div>',
   panel=st.card("c-c1", "rule", "🔑 מנה שואפת לקבוע חיובי: כל אחת $O$ של השנייה"))

trap = Scene("trap", "המלכודת", [
    P("מלכודת נפוצה: קבוע במעריך שונה מקבוע מחוץ למעריך.", do=show("t-c1")),
    P("שלוש בחזקת $n$ ועוד שתיים הוא תשע כפול שלוש בחזקת $n$. קבוע מחוץ למעריך.",
      say="שלוש בחזקת אֶן ועוד שתיים, הוא תשע כפול שלוש בחזקת אֶן. קבוע מחוץ למעריך.", do=show("t-1")),
    P("לכן הוא $O$ של שלוש בחזקת $n$, עם $c=9$.", do=show("t-2"),
      say="לכן הוא או גדול של שלוש בחזקת אֶן, עם סִי שווה תשע."),
    P("אבל תשע בחזקת $n$ הוא שלוש בחזקת $n$, כפול עצמו $n$ פעמים. המנה היא שלוש בחזקת $n$.",
      say="אבל תשע בחזקת אֶן, חלקי שלוש בחזקת אֶן, שווה שלוש בחזקת אֶן. המנה לא חסומה.", do=show("t-3")),
    P("שלוש בחזקת $n$ גדלה בלי גבול, ולכן אף קבוע $c$ לא יספיק.", do=show("t-4"),
      say="שלוש בחזקת אֶן גדלה בלי גבול, ולכן אף קבוע סִי לא יספיק."),
    P("שינוי של הבסיס משנה את המדרגה. שינוי של הקבוע שמכפיל, לא.", do=show("t-c2"), hold=0.4),
], stage='<div class="fn-stack">'
         '<div id="t-1" class="fn-big h">$3^{n+2}=9\\cdot3^n$</div>'
         '<div id="t-2" class="fn-chip ok h">$3^{n+2}=O(3^n)$, $c=9$</div>'
         '<div id="t-3" class="fn-big h">$\\dfrac{9^n}{3^n}=3^n$</div>'
         '<div id="t-4" class="fn-chip bad h">$9^n\\ne O(3^n)$: המנה לא חסומה</div></div>',
   panel=st.card("t-c1", "trap", "⚠️ מעריך מול מכפיל")
         + st.card("t-c2", "rule", "🔑 מכפיל קבוע: אותה מדרגה. בסיס אחר: מדרגה אחרת"))

STEM = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>סדרו מהאיטית לגדולה: $n\\,\\log\\,n$, $n^3$, $3^n$, $2^{2n}$, $n!$. '
        'והוכיחו ש-$2^{2n}\\ne O(3^n)$.</div>')
exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: לסדר חמש פונקציות לפי קצב גדילה. ולהוכיח שאחת מהן לא $O$ של אחרת.",
      say="שאלה בסגנון מבחן: לסדר חמש פונקציות לפי קצב גדילה. ולהוכיח שאחת מהן לא או גדול של אחרת."),
    P("אֶן לוג אֶן הוא הכי איטי: הוא קטן אפילו מ-$n$ בשלישית.", do=show("o-1"),
      say="אֶן כפול לוג אֶן הוא הכי איטי: הוא קטן אפילו מאֶן בשלישית."),
    P("$n$ בשלישית הוא פולינום, ולכן $n^3$ חלקי $3^n$ שואף לאפס.", do=show("ex-1"),
      say="אֶן בשלישית הוא פולינום, ולכן אֶן בשלישית חלקי שלוש בחזקת אֶן שואף לאפס."),
    P("שלוש בחזקת $n$ ושתיים בחזקת $2n$. כאן הבסיס הוא מה שקובע.", do=show("ex-3"),
      say="שלוש בחזקת אֶן, ושתיים בחזקת שתיים אֶן. כאן הבסיס הוא מה שקובע."),
    P("שתיים בחזקת שתיים $n$ הוא ארבע בחזקת $n$. ארבע גדול משלוש.",
      say="שתיים בחזקת שתיים אֶן הוא ארבע בחזקת אֶן. ארבע גדול משלוש.", do=show("ex-2")),
    P("עצרת גדולה מכולן, כי היא מוכפלת בכל פעם במספר שגדל.", do=show("o-4")),
    P("לכן הסדר: אֶן לוג אֶן, אֶן בשלישית, שלוש בחזקת אֶן, ארבע בחזקת אֶן, אֶן עצרת.",
      do=show("o-5"), hold=0.3),
    P("עכשיו ההוכחה: המנה של $2^{2n}$ ב-$3^n$ היא ארבע שלישים בחזקת $n$.", do=show("ex-4"),
      say="עכשיו ההוכחה: המנה של שתיים בחזקת שתיים אֶן בשלוש בחזקת אֶן היא ארבעה שלישים בחזקת אֶן."),
    P("היא גדלה בלי גבול, כי מספר שגדול מאחת בחזקת $n$ חורג מכל קבוע.", do=show("ex-5"),
      say="היא גדלה בלי גבול, כי מספר שגדול מאחת, בחזקת אֶן, חורג מכל קבוע."),
    P("המלכודת: לחשוב ששתיים בחזקת שתיים $n$ זהה בסדר גודל לשתיים בחזקת $n$. הוא ריבוע שלה.",
      say="המלכודת: לחשוב ששתיים בחזקת שתיים אֶן זהה בסדר גודל לשתיים בחזקת אֶן. הוא הריבוע שלה.",
      do=show("o-t"), hold=0.5),
], stage=f'<div class="fn-stack">{EX}</div>',
   panel=STEM + st.card("o-1", "plain", "$n\\,\\log\\,n\\ll n^3$")
         + st.card("o-4", "plain", "$3^n\\ll4^n\\ll n!$")
         + st.card("o-5", "rule", "🔑 $n\\,\\log\\,n\\ll n^3\\ll3^n\\ll2^{2n}\\ll n!$")
         + st.card("o-t", "trap", "⚠️ $2^{2n}=(2^n)^2$: לא אותה מדרגה כמו $2^n$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: $f$ היא $O$ של $g$ כשיש $c$ ו-$n_0$ עם $f\\le c\\,g$ מ-$n_0$ והלאה.",
      say="לסיכום: אף היא או גדול של גי כשיש סִי ואֶן אפס עם אף קטן או שווה לסי גי, מאֶן אפס והלאה.", do=show("r-1")),
    P("הסולם: לוגריתם, פולינומים, מעריכיות, עצרת.", do=show("r-2")),
    P("מנה שואפת לאפס, או לקבוע: זה מכריע. ובמעריך, שינוי בסיס משנה מדרגה.", do=show("r-3")),
    P("וקבוע מחוץ למעריך אף פעם לא משנה. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage='<div class="fn-stack"><div class="fn-big">$\\log\\,n\\ll n\\ll n^2\\ll2^n\\ll n!$</div></div>',
   panel=st.card("r-1", "rule", "🔑 $\\exists c,n_0:\\ f(n)\\le c\\,g(n)$")
         + st.card("r-2", "plain", "פולינום $\\ll$ מעריכית $\\ll$ עצרת")
         + st.card("r-3", "plain", "מנה $\\to0$ או קבוע: מכריעים")
         + st.card("r-4", "trap", "⚠️ $3^{n+2}=O(3^n)$ אבל $9^n\\ne O(3^n)$"))

VIDEO = Video("F07", "functions", "קצב גדילה של פונקציות", [title, idea, ladder, quot, const, trap, exam, recap], bank={})
