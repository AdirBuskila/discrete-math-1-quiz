# -*- coding: utf-8 -*-
"""C04 · עוצמת הרצף: קטעים והממשיים — video script (build: tools/video/vid.py C04).

Source: courses/cardinality/C04.js (lesson + goal). Exam anchor: original בסגנון מבחן (bank={}): (a) A=(-7,-2]∪[0,1) and
B=[3,∞) have equal cardinality, (b) |{x in R : x^2<5}|. The bank items on the continuum (22A-A-Q4a, 22A-A-Q8a, 20A-A-Q6b,
25A-A-Q4c) are C04/C06 quiz items, so none is solved.
Not used on purpose: [2,2.001], (-3,5), (-5,-2]∪[-1,∞), (-∞,2)∪[3,8), (1,2] vs [2,7), (-1,7]∪(10,20) vs [0,15)∪(30,35],
the cardinality of the irrationals, Q∩(0,1) (boss), and the general formula a+(b-a)x.
Worked examples (new): (0,1) -> R by tan(pi(x-1/2)); A=(-4,-3]∪{0}∪[10,12) via the open interval (10,12); R∖Z (contains (0,1));
the trap with Q∩(2,3).
Every inclusion below is asserted on exact Fractions; the tan map is checked numerically (strictly increasing, inverse in (0,1)).
"""
import math
from fractions import Fraction as Fr
from vid import P, Scene, Video, show, hide
import stage as st
import w_cardinality as w

# ---------------------------------------------------------------- numbers (verified)
# f(x) = tan(pi (x - 1/2)) is a bijection (0,1) -> R: strictly increasing, atan(y)/pi + 1/2 lies in (0,1) and inverts it
xs = [k / 1000 for k in range(1, 1000)]
ys = [math.tan(math.pi * (x - 0.5)) for x in xs]
assert all(a < b for a, b in zip(ys, ys[1:]))
assert ys[0] < -300 and ys[-1] > 300
for y in (-1e6, -3.2, 0.0, 0.4, 7.5, 1e6):
    x = math.atan(y) / math.pi + 0.5
    assert 0 < x < 1 and abs(math.tan(math.pi * (x - 0.5)) - y) <= 1e-6 * max(1, abs(y))

# example 1: A1 = (-4,-3] ∪ {0} ∪ [10,12) contains the open interval (10,12)
inA1 = lambda x: (-4 < x <= -3) or x == 0 or (10 <= x < 12)
assert all(inA1(Fr(10) + Fr(k, 100)) for k in range(1, 200))
assert not inA1(Fr(-1)) and not inA1(Fr(5))

# example 2: R minus the integers contains (0,1), (5,6) ...
assert all(Fr(k, 1000).denominator != 1 for k in range(1, 1000))
# the trap: Q ∩ (2,3) is inside Q, which is countable, so it has no interval of reals (the irrational sqrt(5) is in (2,3))
assert 2 < math.sqrt(5) < 3 and Fr(2) < Fr(5, 2) < Fr(3)

# exam: A = (-7,-2] ∪ [0,1), B = [3, ∞)
inA = lambda x: (-7 < x <= -2) or (0 <= x < 1)
inB = lambda x: x >= 3
assert all(inA(Fr(-7) + Fr(k, 200)) for k in range(1, 1000))        # (-7,-2) is inside A (and so is (-7,-2])
assert all(inB(Fr(3) + Fr(k, 100)) for k in range(1, 1000))         # (3,4) and all of (3,∞) are inside B
assert not inA(Fr(-1)) and not inA(Fr(-1, 2)) and not inA(Fr(1))   # (-3,1) is NOT inside A: -1 and -1/2 are missing
assert inA(Fr(0)) and inA(Fr(-2)) and not inA(Fr(-7))
# (b) C = {x : x^2 < 5} contains (-1,1) (x^2 < 1 < 5) and sits inside R
assert all((Fr(k, 100)) ** 2 < 5 for k in range(-99, 100))

# ---------------------------------------------------------------- figures
TANLINE = w.numline("tn", -3, 4, [
    dict(id="r01", name="(0,1)", items=[(0, 1, False, False)], cls="key", hide=False),
    dict(id="rR", name="ℝ", items=[(None, None, False, False)], cls="ok")], ticks=[-2, -1, 0, 1, 2, 3], rowh=110)
EX1 = w.numline("e1", -6, 14, [
    dict(id="rA", name="A", items=[(-4, -3, False, True), (10, 12, True, False)], dots=[(0, "0")], cls="key", hide=False),
    dict(id="rIn", name="(10,12)", items=[(10, 12, False, False)], cls="ok")],
    ticks=[-4, -2, 0, 2, 4, 6, 8, 10, 12], rowh=96)
NEST = w.nest("sn", [("$\\mathbb{R}$", ""), ("$A$", ""), ("$(a,b)$", "קטע פתוח")], w=980, h=500)
EXA = w.numline("xa", -8, 8, [
    dict(id="rA", name="A", items=[(-7, -2, False, True), (0, 1, True, False)], cls="key", hide=False),
    dict(id="rB", name="B", items=[(3, None, True, False)], cls="ok", hide=False),
    dict(id="rI", name="", items=[(-7, -2, False, False), (3, None, False, False)], cls="")],
    ticks=[-6, -4, -2, 0, 2, 4, 6], rowh=86)

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נכיר עוצמה גדולה מאלף אפס: עוצמת הרצף, העוצמה של הממשיים."),
    P("נראה שכל קטע, ואפילו קטע קצר מאוד, שווה בעוצמה לכל הישר הממשי."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">C04 · עוצמות</div><h1>עוצמת הרצף: קטעים והממשיים</h1>'
         '<p>איך מראים שקבוצה גדולה כמו הישר כולו, בעזרת קטע אחד קטן.</p>', layout="title")

idea = Scene("idea", "עוצמת הרצף", [
    P("העוצמה של $\\mathbb{R}$ נקראת עוצמת הרצף, ומסמנים אותה $\\mathfrak{c}$.",
      say="העוצמה של הממשיים נקראת עוצמת הרצף, ומסמנים אותה סִי.", do=show("i-c1")),
    P("עובדה יסודית: לקטע הפתוח מאפס עד אחת יש אותה עוצמה כמו לכל הישר הממשי.", do=show("tn-r01", "tn-rR")),
    P("הנה פונקציה שמראה את זה: $f(x)=\\tan(\\pi(x-\\frac12))$.",
      say="הנה פונקציה שמראה את זה: אֶף של אִקְס שווה טנגנס, של פִּי כפול, אִקְס פחות חצי.", do=show("i-f")),
    P("כש-$x$ בין אפס לאחת, הביטוי $\\pi(x-\\frac12)$ עובר על הקטע הפתוח ממינוס חצי פאי עד חצי פאי.",
      say="כשאִקְס בין אפס לאחת, הביטוי פִּי כפול אִקְס פחות חצי, עובר על הקטע הפתוח ממינוס חצי פִּי עד חצי פִּי.",
      do=show("i-c2")),
    P("בקטע הזה הטנגנס עולה ממש, ולכן הפונקציה חח״ע. והוא מקבל כל ערך ממשי, ולכן היא על.", do=show("i-c3")),
    P("ומהשלב הקודם: כל שני קטעים פתוחים שווים בעוצמה. לכן כל קטע פתוח, גם קצר מאוד, בעוצמת הרצף.",
      do=show("i-c4")),
    P("בשלב הבא נראה ש-$\\mathbb{R}$ לא בת מנייה, כלומר $\\aleph_0<\\mathfrak{c}$.",
      say="בשלב הבא נראה שהממשיים לא בני מנייה, כלומר אָלֶף אֶפֶס קטן ממש מעוצמת הרצף.", do=show("i-c5"), hold=0.4),
], stage=f'<div class="cd-stack" style="gap:26px">{TANLINE}'
         '<div id="i-f" class="cd-big h">$f(x)=\\tan\\left(\\pi\\left(x-\\tfrac12\\right)\\right)$</div></div>',
   panel=st.card("i-c1", "rule", "🔑 $\\mathfrak{c}=|\\mathbb{R}|$")
         + st.card("i-c2", "plain", "$x\\in(0,1)$ ⟹ $\\pi(x-\\frac12)\\in(-\\frac\\pi2,\\frac\\pi2)$")
         + st.card("i-c3", "plain", "$\\tan$ עולה ממש ומקבל כל ערך")
         + st.card("i-c4", "rule", "🔑 כל קטע פתוח: $\\mathfrak{c}$")
         + st.card("i-c5", "plain", "בהמשך: $\\aleph_0<\\mathfrak{c}$"))

sand = Scene("sand", "סנדוויץ' לרצף", [
    P("עכשיו נראה קבוצות מורכבות יותר. גם כאן יש סנדוויץ', אבל עם קטע במקום סדרה.", do=show("s-c0")),
    P("אם $A$ מכילה קטע פתוח אחד $(a,b)$, והיא מוכלת ב-$\\mathbb{R}$, אז $A$ בעוצמת הרצף.",
      say="אם אֵיי מכילה קטע פתוח אחד, מאֵיי עד בִּי, והיא מוכלת בממשיים, אז אֵיי בעוצמת הרצף.",
      do=show("sn-r1", "sn-l1")),
    P("מבחוץ: $A\\subseteq\\mathbb{R}$, ולכן $|A|\\le\\mathfrak{c}$.",
      say="מבחוץ: אֵיי מוכלת בממשיים, ולכן עוצמת אֵיי קטנה או שווה לעוצמת הרצף.", do=show("sn-r0", "sn-l0", "s-c1")),
    P("מבפנים: $(a,b)\\subseteq A$, ולכן $\\mathfrak{c}=|(a,b)|\\le|A|$.",
      say="מבפנים: הקטע מאֵיי עד בִּי מוכל באֵיי, ולכן עוצמת הרצף, שהיא עוצמת הקטע, קטנה או שווה לעוצמת אֵיי.",
      do=show("sn-r2", "sn-l2", "sn-t2", "s-c2")),
    P("שני החסמים נפגשים, ולפי קנטור-שרדר-ברנשטיין $|A|=\\mathfrak{c}$.",
      say="שני החסמים נפגשים, ולפי קנטור שרדר ברנשטיין עוצמת אֵיי היא עוצמת הרצף.", do=show("s-c3")),
    P("שימו לב שלא צריך לדעת איך נראה כל שאר $A$. מספיק קטע פתוח אחד בתוכה.",
      say="שימו לב שלא צריך לדעת איך נראה כל שאר אֵיי. מספיק קטע פתוח אחד בתוכה.", hold=0.4),
], stage=f'<div class="cd-stack" style="gap:14px">{NEST}</div>',
   panel=st.card("s-c0", "plain", "הסנדוויץ' הקודם: <b>סדרה</b> בפנים")
         + st.card("s-c1", "plain", "בחוץ: $|A|\\le|\\mathbb{R}|=\\mathfrak{c}$")
         + st.card("s-c2", "plain", "בפנים: $\\mathfrak{c}=|(a,b)|\\le|A|$")
         + st.card("s-c3", "rule", "🔑 $(a,b)\\subseteq A\\subseteq\\mathbb{R}$ ⟹ $|A|=\\mathfrak{c}$"))

ex1 = Scene("ex1", "דוגמאות", [
    P("דוגמה. $A$ מורכבת משלושה חלקים: הקטע מינוס ארבע עד מינוס שלוש, הנקודה אפס, והקטע מעשר עד שתים עשרה.",
      say="דוגמה. אֵיי מורכבת משלושה חלקים: הקטע ממינוס ארבע עד מינוס שלוש, כולל מינוס שלוש. הנקודה אפס. והקטע מעשר עד שתים עשרה, כולל עשר ולא כולל שתים עשרה.",
      do=show("e1-rA")),
    P("אין צורך לטפל בכל החלקים. מחפשים קטע פתוח אחד שנמצא כולו בתוך $A$.",
      say="אין צורך לטפל בכל החלקים. מחפשים קטע פתוח אחד שנמצא כולו בתוך אֵיי."),
    P("הקטע הפתוח מעשר עד שתים עשרה נמצא בתוך הקטע שכולל את עשר, ולכן בתוך $A$.",
      say="הקטע הפתוח מעשר עד שתים עשרה נמצא בתוך הקטע שכולל את עשר, ולכן בתוך אֵיי.", do=show("e1-rIn", "x1-c1")),
    P("ו-$A$ מוכלת בממשיים. לכן $\\mathfrak{c}\\le|A|\\le\\mathfrak{c}$, ו-$|A|=\\mathfrak{c}$.",
      say="וְאֵיי מוכלת בממשיים. לכן עוצמת הרצף קטנה או שווה לעוצמת אֵיי, שקטנה או שווה לעוצמת הרצף. ולכן עוצמת אֵיי היא עוצמת הרצף.",
      do=show("x1-c2")),
    P("הנקודה אפס, והחלק השמאלי, לא משנים כלום. אפשר היה לבחור גם קטע פתוח אחר בתוך $A$.",
      say="הנקודה אפס, והחלק השמאלי, לא משנים כלום. אפשר היה לבחור גם קטע פתוח אחר בתוך אֵיי.", hold=0.4),
], stage=f'<div class="cd-stack" style="gap:20px">{EX1}</div>',
   panel=st.card("x1-c1", "plain", "$(10,12)\\subseteq[10,12)\\subseteq A$")
         + st.card("x1-c2", "ex", "$\\mathfrak{c}\\le|A|\\le\\mathfrak{c}$"))

more = Scene("more", "עוד שני מקרים", [
    P("מקרה נוסף: הממשיים בלי השלמים. הקבוצה הזו מכילה את הקטע הפתוח מאפס עד אחת.",
      do=show("m-1")),
    P("כי אין מספר שלם בין אפס לאחת. לכן היא בעוצמת הרצף, ושוב מספיק קטע אחד.", do=show("m-2")),
    P("עכשיו המלכודת. הרציונליים בקטע מ-$2$ עד $3$ הם קבוצה של מספרים בין שניים לשלושה.",
      say="עכשיו המלכודת. הרציונליים בקטע משתיים עד שלוש הם קבוצה של מספרים בין שתיים לשלוש.", do=show("m-3")),
    P("אבל היא לא מכילה קטע שלם: בין כל שתי נקודות יש גם מספרים לא רציונליים, כמו שורש חמש.",
      do=show("m-4")),
    P("היא מוכלת ב-$\\mathbb{Q}$, שבת מנייה, ולכן בת מנייה. הסנדוויץ' לרצף דורש קטע שלם בפנים.",
      say="היא מוכלת ברציונליים, שהם בני מנייה, ולכן בת מנייה. הסנדוויץ' לרצף דורש קטע שלם בפנים.",
      do=show("m-t"), hold=0.4),
], stage='<div class="cd-stack" style="gap:26px">'
         '<div id="m-1" class="cd-big h" style="font-size:40px">$\\mathbb{R}\\setminus\\mathbb{Z}\\supseteq(0,1)$</div>'
         '<div id="m-2" class="cd-chip ok h">$|\\mathbb{R}\\setminus\\mathbb{Z}|=\\mathfrak{c}$ ✓</div>'
         '<div id="m-3" class="cd-big h" style="font-size:40px">$\\mathbb{Q}\\cap(2,3)$</div>'
         '<div id="m-4" class="cd-chip bad h">$\\sqrt5\\in(2,3)$ אינו רציונלי</div></div>',
   panel=st.card("m-t", "trap", "⚠️ קבוצה של רציונליים: <b>בת מנייה</b>, לא רצף"))

EXS = ('<div class="cd-stack" style="gap:14px">' + EXA +
       '<div id="e-1" class="cd-chip key h" style="font-size:32px">$(-7,-2)\\subseteq A$ ו-$(3,4)\\subseteq B$</div>'
       '<div id="e-2" class="cd-big h" style="font-size:36px">$|A|=\\mathfrak{c}=|B|$</div>'
       '<div id="e-3" class="cd-chip key h" style="font-size:32px">$(-1,1)\\subseteq C$ כי $x^2<1<5$</div>'
       '<div id="e-4" class="cd-big h" style="font-size:36px">$|C|=\\mathfrak{c}$</div></div>')
STEM = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>(א) הראו ש-$A=(-7,-2]\\cup[0,1)$ ו-$B=[3,\\infty)$ שוות עוצמה. '
        '(ב) חשבו את $|\\{x\\in\\mathbb{R}\\mid x^2<5\\}|$.</div>')
exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן. חלק א׳: להראות שהקבוצות $A$ ו-$B$ שוות עוצמה.",
      say="שאלה בסגנון מבחן. חלק אלף: להראות שהקבוצות אֵיי וּבִּי שוות עוצמה.", do=show("xa-rA", "xa-rB")),
    P("אין כאן פונקציה קלה, אבל אין צורך בה. נראה שלשתיהן עוצמת הרצף.",
      say="אין כאן פונקציה קלה, אבל אין צורך בה. נראה שלשתיהן עוצמת הרצף."),
    P("ב-$A$ יש את הקטע הפתוח מינוס שבע עד מינוס שתיים. הוא כלול בקטע שמסתיים במינוס שתיים.",
      say="באֵיי יש את הקטע הפתוח ממינוס שבע עד מינוס שתיים. הוא כלול בקטע שמסתיים במינוס שתיים.",
      do=show("xa-rI", "e-1")),
    P("מתי קטע נמצא בתוך $A$? רק אם הוא לא חוצה את הרווח שבין מינוס שתיים לאפס.",
      say="מתי קטע נמצא בתוך אֵיי? רק אם הוא לא חוצה את הרווח שבין מינוס שתיים לאפס.", do=show("x-t1")),
    P("ב-$B$ יש את הקטע הפתוח משלוש עד ארבע, ואפילו את כל הקרן.",
      say="בבִּי יש את הקטע הפתוח משלוש עד ארבע, ואפילו את כל הקרן."),
    P("שתיהן מוכלות בממשיים. לפי הסנדוויץ' $|A|=\\mathfrak{c}$ וגם $|B|=\\mathfrak{c}$.",
      say="שתיהן מוכלות בממשיים. לפי הסנדוויץ' עוצמת אֵיי היא עוצמת הרצף, וגם עוצמת בִּי.", do=show("e-2")),
    P("ולכן הן שוות זו לזו: $|A|=|B|$. חלק א׳ הושלם.",
      say="ולכן הן שוות זו לזו. חלק אלף הושלם.", do=show("x-t2")),
    P("חלק ב׳: הקבוצה $C$ של כל ה-$x$ שמקיימים $x^2<5$. כל $x$ בקטע הפתוח מינוס אחת עד אחת מקיים $x^2<1$.",
      say="חלק בית: הקבוצה סִי של כל האִקְס שמקיימים אִקְס בריבוע קטן מחמש. כל אִקְס בקטע הפתוח ממינוס אחת עד אחת מקיים אִקְס בריבוע קטן מאחת.",
      do=show("e-3")),
    P("לכן הקטע הזה בתוך $C$, ו-$C$ מוכלת ב-$\\mathbb{R}$. העוצמה היא עוצמת הרצף.",
      say="לכן הקטע הזה בתוך סִי, וסִי מוכלת בממשיים. העוצמה היא עוצמת הרצף.", do=show("e-4"), hold=0.5),
], stage=EXS, panel=STEM
        + st.card("x-t1", "trap", "⚠️ הקטע לא חוצה את הרווח בין $-2$ ל-$0$")
        + st.card("x-t2", "ex", "שוויון בלי פונקציה: שניהם $\\mathfrak{c}$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: עוצמת הרצף היא העוצמה של הממשיים, ושל כל קטע פתוח, קצר ככל שיהיה.", do=show("r-1")),
    P("כדי להראות שקבוצה בעוצמת הרצף, מוצאים קטע פתוח בתוכה, והיא מוכלת בממשיים.", do=show("r-2")),
    P("שתי קבוצות שכל אחת מהן בעוצמת הרצף שוות עוצמה, גם בלי פונקציה מפורשת.", do=show("r-3")),
    P("וקבוצה של רציונליים אינה בעוצמת הרצף. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="cd-stack"><div class="cd-big">$\\mathfrak{c}=|(a,b)|\\le|A|\\le|\\mathbb{R}|=\\mathfrak{c}$</div></div>',
   panel=st.card("r-1", "rule", "🔑 כל קטע פתוח: $\\mathfrak{c}$")
         + st.card("r-2", "plain", "פנים: קטע פתוח. חוץ: $\\mathbb{R}$")
         + st.card("r-3", "plain", "שתיהן $\\mathfrak{c}$: שוות עוצמה")
         + st.card("r-4", "trap", "⚠️ רציונליים בלבד: בת מנייה"))

VIDEO = Video("C04", "cardinality", "עוצמת הרצף: קטעים והממשיים",
              [title, idea, sand, ex1, more, exam, recap], bank={})
