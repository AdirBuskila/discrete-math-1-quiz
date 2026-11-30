# -*- coding: utf-8 -*-
"""C06 · בוס: שאלות מבחן אמיתיות — video script (build: tools/video/vid.py C06).

Boss walkthrough of three exam-style questions, all original (bank={}): every bank item on cardinality is a quiz or a boss
item of this course, or a content twin of one, so the gate would refuse or the video would spoil a boss question.
  Q1  |(Q∩(2,3)) \\ {5/2}| = |Z|        (sandwich for countable; the point 5/2 and n=1, n=2 are the traps)
  Q2  A=(-∞,-8]∪{2,3} and B=(0,1]∪[5,6) have equal cardinality     (sandwich for the continuum, both sides)
  Q3  (a) |Z| = |P(Z)| is false (Cantor); (b) |P(Z)| = |R| is true (a bijection Z->N moves subsets across, |P(N)| = c)
Not used on purpose: every set of the boss quiz (Q-N, Q∩(0,1), Q∩(1,5] vs N×N, the union with Z∩[20.5,100.5], the
continuum set of 22A-A-Q8a, the pair (1,2] / [2,7) and the injection 3^m 5^n) and every set of the C01..C05 videos
(Q∩[7,9), x^2<2, |x|<1/2, (-7,-2]∪[0,1) with [3,∞), x^2<5, N×N vs P(N), Q×Q vs (0,1)).
Every membership is asserted on exact Fractions; the induced map P(Z)->P(N) is checked on sample subsets.
"""
from fractions import Fraction as Fr
from itertools import combinations
from vid import P, Scene, Video, show, hide
import stage as st
import w_cardinality as w

# ---------------------------------------------------------------- numbers (verified)
# Q1: S = (Q ∩ (2,3)) minus {5/2}; C = {2 + 1/n : n >= 3}
inS = lambda x: Fr(2) < Fr(x) < Fr(3) and Fr(x) != Fr(5, 2)
assert all(inS(2 + Fr(1, n)) for n in range(3, 3000))
assert not inS(2 + Fr(1, 1)) and not inS(2 + Fr(1, 2))              # n=1 gives 3 (outside), n=2 gives 5/2 (removed)
assert len({2 + Fr(1, n + 3) for n in range(3000)}) == 3000        # n -> 2 + 1/(n+3) is injective on N

# Q2: A = (-inf,-8] ∪ {2,3}, B = (0,1] ∪ [5,6)
inA = lambda x: Fr(x) <= -8 or Fr(x) in (2, 3)
inB = lambda x: Fr(0) < Fr(x) <= 1 or Fr(5) <= Fr(x) < 6
assert all(inA(Fr(-9) + Fr(k, 100)) for k in range(1, 100))         # (-9,-8) lies inside A
assert all(inB(Fr(5) + Fr(k, 100)) for k in range(1, 100))          # (5,6) lies inside B
assert not inA(Fr(-7)) and not inB(Fr(3))                          # the isolated points are not the point

# Q3: g: Z -> N, g(z) = 2z (z >= 0), -2z-1 (z < 0), a bijection; it carries subsets of Z onto subsets of N
g = lambda z: 2 * z if z >= 0 else -2 * z - 1
assert sorted(g(z) for z in range(-50, 50)) == list(range(100))
subs = [frozenset(c) for k in range(4) for c in combinations(range(-3, 4), k)]
assert len({frozenset(g(z) for z in X) for X in subs}) == len(subs)    # distinct subsets keep distinct images
assert all(2 ** n > n for n in range(0, 30))                           # |P(A)| > |A| for finite A, for what it is worth

# ---------------------------------------------------------------- figures
Q1 = w.numline("q1", 1, 4, [
    dict(id="rS", name="S", items=[(2, 3, False, False)], cls="key"),
    dict(id="rX", name="5/2", dots=[(Fr(5, 2), "5/2")], cls="bad"),
    dict(id="rC", name="C", dots=[(2 + Fr(1, n), "") for n in range(3, 16)], cls="ok")],
    ticks=[1, 2, 3, 4], rowh=88)
Q2 = w.numline("q2", -12, 8, [
    dict(id="rA", name="A", items=[(None, -8, False, True)], dots=[(2, "2"), (3, "3")], cls="key", hide=False),
    dict(id="rB", name="B", items=[(0, 1, False, True), (5, 6, True, False)], cls="ok", hide=False),
    dict(id="rI", name="", items=[(-9, -8, False, False), (5, 6, False, False)], cls="")],
    ticks=[-10, -8, -4, 0, 2, 4, 6], rowh=90)

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("זה הסרטון של הבוס. נפתור שלוש שאלות בסגנון מבחן, אחת מכל סוג."),
    P("שאלה על קבוצה בת מנייה, שאלה על עוצמת הרצף, ושאלת הוכח או הפרך."),
    P("בכל שאלה נחליט קודם איזה כלי מתאים, ורק אחר כך נכתוב את ההוכחה.", hold=0.4),
], stage='<div class="kicker">C06 · עוצמות</div><h1>בוס: שאלות מבחן אמיתיות</h1>'
         '<p>שלושה כלים, שלוש שאלות, ובכל אחת המלכודת שלה.</p>', layout="title")

tools = Scene("tools", "שלושת הכלים", [
    P("קודם שלושת הכלים. הראשון: סנדוויץ' לקבוצה בת מנייה.", do=show("t-1")),
    P("בפנים תת-קבוצה אינסופית מפורשת, כמו מספרים מהצורה מספר ועוד אחד חלקי אֶן. ובחוץ, ההכלה ברציונליים.",
      say="בפנים תת-קבוצה אינסופית מפורשת, כמו מספרים מהצורה מספר ועוד אחד חלקי אֶן. ובחוץ, ההכלה ברציונליים."),
    P("השני: סנדוויץ' לרצף. בפנים קטע פתוח אחד, ובחוץ הממשיים.", do=show("t-2")),
    P("והשלישי: הפרכה. אָלֶף אֶפֶס קטן מעוצמת הרצף, ולפי משפט קנטור לכל קבוצה יש עוצמה קטנה מקבוצת החזקה שלה.",
      say="והשלישי: הפרכה. אָלֶף אֶפֶס קטן מעוצמת הרצף, ולפי משפט קנטור לכל קבוצה יש עוצמה קטנה מקבוצת החזקה שלה.",
      do=show("t-3")),
    P("בכל שאלה, השלב הראשון הוא לזהות איזה כלי מתאים.", hold=0.4),
], stage='<div class="cd-stack" style="gap:26px">'
         '<div id="t-1" class="cd-chip key h" style="font-size:36px">1 · בת מנייה: $\\aleph_0=|C|\\le|A|\\le|\\mathbb{Q}|$</div>'
         '<div id="t-2" class="cd-chip key h" style="font-size:36px">2 · רצף: $\\mathfrak{c}=|(a,b)|\\le|A|\\le|\\mathbb{R}|$</div>'
         '<div id="t-3" class="cd-chip key h" style="font-size:36px">3 · הפרכה: $\\aleph_0<\\mathfrak{c}$ ו-$|A|<|P(A)|$</div></div>',
   panel='<div class="card plain">שלוש שאלות בסגנון מבחן</div>')

# ---- Q1
Q1S = ('<div class="cd-stack" style="gap:16px">' + Q1 +
       '<div id="a-1" class="cd-chip h" style="font-size:34px">$S\\subseteq\\mathbb{Q}$ ⟹ $|S|\\le\\aleph_0$</div>'
       '<div id="a-2" class="cd-chip h" style="font-size:34px">$C=\\{2+\\frac1n\\mid n\\ge3\\}\\subseteq S$</div>'
       '<div id="a-3" class="cd-big h" style="font-size:38px">$\\aleph_0\\le|S|\\le\\aleph_0$ ⟹ $|S|=|\\mathbb{Z}|$</div></div>')
Q1T = ('<div class="qstem"><span class="qid">בסגנון מבחן · 1</span>הוכיחו: '
       '$\\left|\\left(\\mathbb{Q}\\cap(2,3)\\right)\\setminus\\left\\{\\frac52\\right\\}\\right|=|\\mathbb{Z}|$.</div>')
q1 = Scene("q1", "שאלה 1", [
    P("שאלה ראשונה. הרציונליים בין שתיים לשלוש, בלי הנקודה חמש חצאים. צריך להוכיח שהקבוצה שווה בעוצמה לשלמים.",
      say="שאלה ראשונה. הרציונליים בין שתיים לשלוש, בלי הנקודה חמש חלקי שתיים. צריך להוכיח שהקבוצה שווה בעוצמה לשלמים.",
      do=show("q1-rS", "q1-rX")),
    P("זו קבוצה של רציונליים, שצריכה להיות אינסופית, ולכן הכלי הוא הסנדוויץ' לבת מנייה.", do=show("b-c1")),
    P("בחוץ: $S$ מוכלת ב-$\\mathbb{Q}$, ולכן $|S|\\le\\aleph_0$.",
      say="בחוץ: אֶס מוכלת ברציונליים, ולכן עוצמת אֶס קטנה או שווה לאָלֶף אֶפֶס.", do=show("a-1")),
    P("בפנים: ננסה את $2+\\frac1n$. עבור $n=1$ מקבלים שלוש, שמחוץ לקטע.",
      say="בפנים: ננסה שתיים ועוד אחד חלקי אֶן. עבור אֶן שווה אחת מקבלים שלוש, שמחוץ לקטע.", do=show("b-t1")),
    P("עבור $n=2$ מקבלים שתיים וחצי, וזו בדיוק הנקודה שהוצאנו. גם אותה צריך לדלג.",
      say="עבור אֶן שווה שתיים מקבלים שתיים וחצי, וזו בדיוק הנקודה שהוצאנו. גם אותה צריך לדלג.", do=show("b-t2")),
    P("לכן מתחילים מ-$n=3$. אז $2+\\frac1n$ הוא לכל היותר שתיים ושליש, בין שתיים לחמש חצאים.",
      say="לכן מתחילים מאֶן שווה שלוש. אז שתיים ועוד אחד חלקי אֶן הוא לכל היותר שתיים ושליש, בין שתיים לשתיים וחצי.",
      do=show("q1-rC", "a-2")),
    P("הם רציונליים, בתוך הקטע, ושונים משתיים וחצי. אז $C\\subseteq S$, והפונקציה $n\\mapsto2+\\frac1{n+3}$ חח״ע.",
      say="הם רציונליים, בתוך הקטע, ושונים משתיים וחצי. אז סִי מוכלת באֶס, והפונקציה שמתאימה לאֶן את שתיים ועוד אחד חלקי אֶן ועוד שלוש היא חד חד ערכית."),
    P("לכן $\\aleph_0\\le|S|\\le\\aleph_0$, ולפי קנטור-שרדר-ברנשטיין $|S|=\\aleph_0=|\\mathbb{Z}|$.",
      say="לכן אָלֶף אֶפֶס קטן או שווה לעוצמת אֶס, שקטנה או שווה לאָלֶף אֶפֶס. ולפי קנטור שרדר ברנשטיין, עוצמת אֶס שווה לעוצמת השלמים.",
      do=show("a-3"), hold=0.5),
], stage=Q1S, panel=Q1T
        + st.card("b-c1", "rule", "🔑 פנים: $C$ אינסופית. חוץ: $\\mathbb{Q}$")
        + st.card("b-t1", "trap", "⚠️ $n=1$: האיבר $3$ מחוץ לקטע")
        + st.card("b-t2", "trap", "⚠️ $n=2$: הנקודה שהוצאו"))

# ---- Q2
Q2S = ('<div class="cd-stack" style="gap:16px">' + Q2 +
       '<div id="c-1" class="cd-chip key h" style="font-size:32px">$(-9,-8)\\subseteq A$ ו-$(5,6)\\subseteq B$</div>'
       '<div id="c-2" class="cd-big h" style="font-size:38px">$|A|=\\mathfrak{c}=|B|$</div></div>')
Q2T = ('<div class="qstem"><span class="qid">בסגנון מבחן · 2</span>הראו שהקבוצות $A=(-\\infty,-8]\\cup\\{2,3\\}$ '
       'ו-$B=(0,1]\\cup[5,6)$ שוות עוצמה.</div>')
q2 = Scene("q2", "שאלה 2", [
    P("שאלה שנייה. שתי קבוצות שמורכבות מכמה חלקים, וצריך להראות שהן שוות עוצמה.",
      do=show("q2-rA", "q2-rB")),
    P("הקרן ב-$A$ והקטע ב-$B$ אינם דומים, ובכל זאת אין צורך בפונקציה. נראה ששתיהן בעוצמת הרצף.",
      say="הקרן באֵיי והקטע בבִּי אינם דומים, ובכל זאת אין צורך בפונקציה. נראה ששתיהן בעוצמת הרצף."),
    P("הכלי: סנדוויץ' לרצף. מחפשים קטע פתוח אחד בתוך כל קבוצה.", do=show("c-c1")),
    P("ב-$A$: הקטע הפתוח ממינוס תשע עד מינוס שמונה נמצא בתוך הקרן, ולכן בתוך $A$.",
      say="באֵיי: הקטע הפתוח ממינוס תשע עד מינוס שמונה נמצא בתוך הקרן, ולכן בתוך אֵיי.", do=show("q2-rI", "c-1")),
    P("ב-$B$: הקטע הפתוח מחמש עד שש נמצא בתוך הקטע החצי פתוח.",
      say="בבִּי: הקטע הפתוח מחמש עד שש נמצא בתוך הקטע החצי פתוח.", do=show("c-t1")),
    P("שתי הנקודות שתיים ושלוש, והקצוות של הקטעים, לא משנים כלום.", do=show("c-t2")),
    P("שתי הקבוצות מוכלות בממשיים. לפי הסנדוויץ' לרצף, העוצמה של כל אחת מהן היא עוצמת הרצף.",
      do=show("c-2")),
    P("ולכן הן שוות עוצמה. לא היינו צריכים לבנות התאמה מפורשת.", hold=0.5),
], stage=Q2S, panel=Q2T
        + st.card("c-c1", "rule", "🔑 קטע פתוח בפנים, $\\mathbb{R}$ בחוץ")
        + st.card("c-t1", "plain", "$(5,6)\\subseteq[5,6)$")
        + st.card("c-t2", "trap", "⚠️ נקודות בודדות וקצוות: לא חשובים"))

# ---- Q3
Q3S = ('<div class="cd-stack" style="gap:18px">'
       '<div id="d-1" class="cd-big h" style="font-size:38px">$|A|<|P(A)|$ לכל $A$, גם $A=\\mathbb{Z}$</div>'
       '<div id="d-2" class="cd-chip bad h" style="font-size:34px">(א) $|\\mathbb{Z}|\\ne|P(\\mathbb{Z})|$ ✗</div>'
       '<div id="d-3" class="cd-big h" style="font-size:36px">$g:\\mathbb{Z}\\to\\mathbb{N}$ הפיכה</div>'
       '<div id="d-4" class="cd-big h" style="font-size:36px">$X\\mapsto g(X)$: $P(\\mathbb{Z})\\to P(\\mathbb{N})$ הפיכה</div>'
       '<div id="d-5" class="cd-big h" style="font-size:36px">$|P(\\mathbb{Z})|=|P(\\mathbb{N})|=\\mathfrak{c}$</div>'
       '<div id="d-6" class="cd-chip ok h" style="font-size:34px">(ב) שווה ✓</div></div>')
Q3T = ('<div class="qstem"><span class="qid">בסגנון מבחן · 3</span>(א) הוכיחו או הפריכו: $|\\mathbb{Z}|=|P(\\mathbb{Z})|$. '
       '(ב) האם $|P(\\mathbb{Z})|=|\\mathbb{R}|$?</div>')
q3 = Scene("q3", "שאלה 3", [
    P("שאלה שלישית, בשני חלקים. חלק א׳: האם לשלמים ולקבוצת החזקה שלהם יש אותה עוצמה?",
      say="שאלה שלישית, בשני חלקים. חלק אלף: האם לשלמים ולקבוצת החזקה שלהם יש אותה עוצמה?"),
    P("כאן הכלי הוא משפט קנטור: לכל קבוצה $A$ מתקיים $|A|<|P(A)|$.",
      say="כאן הכלי הוא משפט קנטור: לכל קבוצה אֵיי, עוצמת אֵיי קטנה ממש מעוצמת קבוצת החזקה שלה.", do=show("d-1")),
    P("המשפט נכון לכל קבוצה, לא רק לטבעיים. אפשר לקחת בדיוק את $\\mathbb{Z}$.",
      say="המשפט נכון לכל קבוצה, לא רק לטבעיים. אפשר לקחת בדיוק את השלמים.", do=show("d-t1")),
    P("הרעיון: לכל פונקציה מהשלמים אל קבוצת החזקה, הקבוצה של השלמים שאינם שייכים לתמונה שלהם חסרה בתמונה.",
      say="הרעיון: לכל פונקציה מהשלמים אל קבוצת החזקה, הקבוצה של השלמים שאינם שייכים לתמונה שלהם, חסרה בתמונה."),
    P("לכן אין פונקציה על, ואין שוויון. הטענה שקרית.", do=show("d-2")),
    P("חלק ב׳. נבנה פונקציה הפיכה $g$ מהשלמים אל הטבעיים: שלם לא שלילי הולך לפעמיים עצמו, ושלם שלילי הולך למספר אי-זוגי.",
      say="חלק בית. נבנה פונקציה הפיכה גִ'י מהשלמים אל הטבעיים: שלם לא שלילי הולך לפי שניים שלו, ושלם שלילי הולך למספר אי זוגי.",
      do=show("d-3")),
    P("היא מתאימה לכל תת-קבוצה $X$ של השלמים את הקבוצה $g(X)$ של הטבעיים. וההתאמה הזו הפיכה, כי $g$ הפיכה.",
      say="היא מתאימה לכל תת-קבוצה אִקְס של השלמים את הקבוצה גִ'י של אִקְס, של הטבעיים. וההתאמה הזו הפיכה, כי גִ'י הפיכה.",
      do=show("d-4")),
    P("לכן יש התאמה בין $P(\\mathbb{Z})$ ל-$P(\\mathbb{N})$, ועוצמת $P(\\mathbb{N})$ היא עוצמת הרצף.",
      say="לכן יש התאמה בין קבוצת החזקה של השלמים לקבוצת החזקה של הטבעיים, ועוצמת קבוצת החזקה של הטבעיים היא עוצמת הרצף.",
      do=show("d-5")),
    P("כלומר התשובה ל-ב׳ היא כן: שוות.",
      say="כלומר התשובה לבית היא כן: שוות.", do=show("d-6", "d-t2"), hold=0.5),
], stage=Q3S, panel=Q3T
        + st.card("d-t1", "trap", "⚠️ קנטור לכל קבוצה, לא רק ל-$\\mathbb{N}$")
        + st.card("d-t2", "plain", "אינסוף אחד ≠ כל האינסופים"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: בת מנייה, קטע או סדרה בפנים והכלה ברציונליים. רצף, קטע פתוח בפנים והממשיים בחוץ.", do=show("r-1")),
    P("והפרכה: בת מנייה מול רצף, ומשפט קנטור לכל קבוצה.", do=show("r-2")),
    P("בכל קבוצה בודקים את הקצוות ואת הנקודות שהוצאו. כל הכבוד על השלב הזה.", do=show("r-3"), hold=0.6),
], stage='<div class="cd-stack" style="gap:24px">'
         '<div class="cd-chip key" style="font-size:34px">$\\aleph_0$: $C\\subseteq A\\subseteq\\mathbb{Q}$</div>'
         '<div class="cd-chip key" style="font-size:34px">$\\mathfrak{c}$: $(a,b)\\subseteq A\\subseteq\\mathbb{R}$</div>'
         '<div class="cd-chip key" style="font-size:34px">$\\aleph_0<\\mathfrak{c}$, $|A|<|P(A)|$</div></div>',
   panel=st.card("r-1", "rule", "🔑 שני סנדוויצ'ים: $\\aleph_0$ ו-$\\mathfrak{c}$")
         + st.card("r-2", "rule", "🔑 הפרכה: קנטור")
         + st.card("r-3", "trap", "⚠️ קצוות ונקודות שהוצאו"))

VIDEO = Video("C06", "cardinality", "בוס: שאלות מבחן אמיתיות",
              [title, tools, q1, q2, q3, recap], bank={})
