# -*- coding: utf-8 -*-
"""C03 · סנדוויץ׳: קנטור-שרדר-ברנשטיין — video script (build: tools/video/vid.py C03).

Source: courses/cardinality/C03.js (lesson + goal). Exam anchor: original בסגנון מבחן (bank={}): |{x in Q : |x| < 1/2}| = |Z|.
Every bank item on this topic is a C03/C06 quiz item or a content twin of one (22A-B-Q8a = version 2 of 22A-B-Q4a, 19A-A-Q5b
= the C06 item 18A-B-Q1b(1)), so none is solved here.
Not used on purpose: Q∩(3,4) (the lesson), Q∩(5,6), Q∩[0,1], Z>100 ∪ {1/2}, Q∩[3,8), Q∩[1,2), the unions and N×N targets of
the boss items; the sets here have other endpoints and one is not an interval.
Worked examples (new): Q∩[7,9) with C={7+1/n : n>=1} (here n>=1 is allowed); {x in Q : x^2<2} with C={1/n}.
The trap of the exam set: n>=2 puts 1/2 on the boundary, which |x|<1/2 excludes.
Every membership below is asserted by exact Fractions.
"""
from fractions import Fraction as Fr
from vid import P, Scene, Video, show, hide
import stage as st
import w_cardinality as w

# ---------------------------------------------------------------- numbers (verified)
# example 1: A1 = Q ∩ [7,9), C1 = {7 + 1/n : n >= 1} sits inside (n = 1 gives 8, which is in A1)
assert all(Fr(7) <= 7 + Fr(1, n) < 9 for n in range(1, 3000))
assert len({7 + Fr(1, n) for n in range(1, 3000)}) == 2999          # n -> 7 + 1/n is injective
# example 2: A2 = {x in Q : x^2 < 2}; C2 = {1/n : n >= 1} sits inside, and every element is rational
assert all(Fr(1, n) ** 2 < 2 for n in range(1, 3000)) and Fr(1) ** 2 < 2
# exam: A = {x in Q : |x| < 1/2}; C = {1/n : n >= 3}
inA = lambda x: abs(Fr(x)) < Fr(1, 2)
assert all(inA(Fr(1, n)) for n in range(3, 3000))
assert not inA(Fr(1, 2)) and not inA(Fr(1, 1))                       # n = 2 and n = 1 fall outside
assert len({Fr(1, n + 3) for n in range(3000)}) == 3000             # n -> 1/(n+3) is injective from N
assert inA(Fr(0)) and inA(Fr(-1, 3))

# ---------------------------------------------------------------- figures
NEST = w.nest("ns", [("$\\mathbb{Q}$: בת מנייה", ""), ("$A$", ""), ("$C$", "אינסופית, בת מנייה")], w=980, h=500)
EX1 = w.numline("n1", 6, 10, [
    dict(id="ra", name="A = ℚ∩[7,9)", items=[(7, 9, True, False)], cls="key"),
    dict(id="rc", name="C", dots=[(7 + Fr(1, n), "8" if n == 1 else "") for n in range(1, 14)], cls="ok")], rowh=104)
EXM = w.numline("n2", -1, 1, [
    dict(id="ra", name="A", items=[(-Fr(1, 2), Fr(1, 2), False, False)], cls="key"),
    dict(id="rc", name="C", dots=[(Fr(1, n), "") for n in range(3, 14)], cls="ok"),
    dict(id="rb", name="n=2", dots=[(Fr(1, 2), "1/2")], cls="bad")],
    ticks=[-1, Fr(-1, 2), 0, Fr(1, 2), 1], rowh=84)

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד כלי חזק: משפט קנטור-שרדר-ברנשטיין, שבפי הסטודנטים נקרא הסנדוויץ'."),
    P("הוא יאפשר לנו להראות שקבוצה בת מנייה, בלי למצוא פונקציה מדויקת."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">C03 · עוצמות</div><h1>סנדוויץ׳: קנטור-שרדר-ברנשטיין</h1>'
         '<p>איך לוכדים עוצמה בין שני חסמים, ומקבלים שוויון.</p>', layout="title")

idea = Scene("idea", "הסנדוויץ'", [
    P("לפעמים קשה למצוא התאמה חח״ע ועל מפורשת. יש משפט שחוסך אותה.", do=show("i-c0")),
    P("אם $|A|\\le|B|$ וגם $|B|\\le|A|$, אז $|A|=|B|$.",
      say="אם עוצמת אֵיי קטנה או שווה לעוצמת בִּי, וגם עוצמת בִּי קטנה או שווה לעוצמת אֵיי, אז העוצמות שוות.",
      do=show("i-c1")),
    P("במילים: אם אפשר לשכן את $A$ בתוך $B$ בפונקציה חח״ע, וגם את $B$ בתוך $A$, יש ביניהן התאמה חח״ע ועל.",
      say="במילים: אם אפשר לשכן את אֵיי בתוך בִּי בפונקציה חד חד ערכית, וגם את בִּי בתוך אֵיי, אז יש ביניהן התאמה חד חד ערכית ועל."),
    P("נשתמש בזה לקבוצה $A$ שרוצים להראות שהיא בת מנייה. מניחים אותה בין שתי קבוצות מוכרות.",
      say="נשתמש בזה לקבוצה אֵיי שרוצים להראות שהיא בת מנייה. מניחים אותה בין שתי קבוצות מוכרות.",
      do=show("ns-r1", "ns-l1")),
    P("מבחוץ: $A$ מוכלת ב-$\\mathbb{Q}$, שבת מנייה. לכן $|A|\\le|\\mathbb{Q}|=\\aleph_0$.",
      say="מבחוץ: אֵיי מוכלת ברציונליים, שהם בני מנייה. לכן עוצמת אֵיי קטנה או שווה לעוצמת הרציונליים, שהיא אָלֶף אֶפֶס.",
      do=show("ns-r0", "ns-l0", "i-c2")),
    P("מבפנים: מוצאים תת-קבוצה אינסופית $C\\subseteq A$, שאפשר להראות במפורש שהיא בת מנייה.",
      say="מבפנים: מוצאים תת-קבוצה אינסופית סִי, שמוכלת באֵיי, ושאפשר להראות במפורש שהיא בת מנייה.",
      do=show("ns-r2", "ns-l2", "ns-t2")),
    P("מהכלה נובע ש-$|C|\\le|A|$, ולכן $\\aleph_0\\le|A|$.",
      say="מהכלה נובע שעוצמת סִי קטנה או שווה לעוצמת אֵיי, ולכן אָלֶף אֶפֶס קטן או שווה לעוצמת אֵיי.", do=show("i-c3")),
    P("שני החסמים נפגשים, ולפי המשפט $|A|=\\aleph_0$. זה הסנדוויץ'.",
      say="שני החסמים נפגשים, ולפי המשפט עוצמת אֵיי היא אָלֶף אֶפֶס. זה הסנדוויץ'.", do=show("i-c4"), hold=0.4),
], stage=f'<div class="cd-stack" style="gap:14px">{NEST}</div>',
   panel=st.card("i-c0", "plain", "ההתאמה המפורשת: <b>קשה</b>")
         + st.card("i-c1", "rule", "🔑 $|A|\\le|B|$ וגם $|B|\\le|A|$ ⟹ $|A|=|B|$")
         + st.card("i-c2", "plain", "בחוץ: $|A|\\le|\\mathbb{Q}|=\\aleph_0$")
         + st.card("i-c3", "plain", "בפנים: $\\aleph_0=|C|\\le|A|$")
         + st.card("i-c4", "ex", "$\\Rightarrow\\ |A|=\\aleph_0$"))

ex1 = Scene("ex1", "דוגמה", [
    P("דוגמה. $A$ היא הרציונליים בקטע מ-$7$, כולל, עד $9$, לא כולל.",
      say="דוגמה. אֵיי היא הרציונליים בקטע משבע, כולל, עד תשע, לא כולל.", do=show("n1-ra")),
    P("בחוץ זה קל: $A$ מוכלת ב-$\\mathbb{Q}$, ולכן היא לכל היותר בת מנייה.",
      say="בחוץ זה קל: אֵיי מוכלת ברציונליים, ולכן היא לכל היותר בת מנייה.", do=show("x1-o")),
    P("בפנים צריך קבוצה אינסופית מפורשת. ניקח את $C$: המספרים $7+\\frac1n$ עבור $n\\ge1$.",
      say="בפנים צריך קבוצה אינסופית מפורשת. ניקח את סִי: המספרים שבע ועוד אחד חלקי אֶן, עבור אֶן מאחת ומעלה.",
      do=show("n1-rc")),
    P("עבור $n=1$ מקבלים $8$, ואחר כך שבע וחצי, שבע ושליש, ויותר ויותר קרוב לשבע.",
      say="עבור אֶן שווה אחת מקבלים שמונה, ואחר כך שבע וחצי, שבע ושליש, ויותר ויותר קרוב לשבע."),
    P("כולם רציונליים, וכולם בין $7$ ל-$8$, ולכן בתוך הקטע. אז $C\\subseteq A$.",
      say="כולם רציונליים, וכולם בין שבע לשמונה, ולכן בתוך הקטע. אז סִי מוכלת באֵיי.", do=show("x1-i")),
    P("והפונקציה $n\\mapsto7+\\frac1n$ חח״ע, ולכן $C$ אינסופית ובת מנייה.",
      say="והפונקציה שמתאימה לאֶן את שבע ועוד אחד חלקי אֶן היא חד חד ערכית, ולכן סִי אינסופית ובת מנייה.",
      do=show("x1-c")),
    P("לכן אָלֶף אֶפֶס, קטן או שווה לעוצמת $A$, שקטנה או שווה לאָלֶף אֶפֶס. ולכן $|A|=\\aleph_0$.",
      say="לכן אָלֶף אֶפֶס קטן או שווה לעוצמת אֵיי, שקטנה או שווה לאָלֶף אֶפֶס. ולכן עוצמת אֵיי היא אָלֶף אֶפֶס.",
      do=show("x1-r")),
    P("שימו לב: כאן אפשר היה להתחיל מ-$n=1$, כי $8$ נמצא בקטע. תמיד בודקים את הקצוות.",
      say="שימו לב: כאן אפשר היה להתחיל מאֶן שווה אחת, כי שמונה נמצא בקטע. תמיד בודקים את הקצוות.",
      do=show("x1-t"), hold=0.4),
], stage=f'<div class="cd-stack" style="gap:20px">{EX1}</div>',
   panel=st.card("x1-o", "plain", "$A\\subseteq\\mathbb{Q}$ ⟹ $|A|\\le\\aleph_0$")
         + st.card("x1-i", "plain", "$7<7+\\frac1n\\le8<9$")
         + st.card("x1-c", "rule", "🔑 $C$ אינסופית ובת מנייה")
         + st.card("x1-r", "ex", "$\\aleph_0\\le|A|\\le\\aleph_0$")
         + st.card("x1-t", "trap", "⚠️ לבדוק כל קצה של הקטע"))
# the numline rows and the nest labels start hidden: ra/rc are rows; show helpers above hide only what is named

ex2 = Scene("ex2", "לא קטע", [
    P("עוד דוגמה, והפעם לא קטע: $A$ היא כל הרציונליים $x$ שמקיימים $x^2<2$.",
      say="עוד דוגמה, והפעם לא קטע: אֵיי היא כל הרציונליים אִקְס שמקיימים אִקְס בריבוע קטן משתיים.",
      do=show("y-1")),
    P("אין צורך להבין איך $A$ נראית. מספיק שני חסמים.",
      say="אין צורך להבין איך אֵיי נראית. מספיק שני חסמים.", do=show("y-c1")),
    P("בחוץ: $A$ מוכלת ב-$\\mathbb{Q}$, ולכן היא לכל היותר בת מנייה.",
      say="בחוץ: אֵיי מוכלת ברציונליים, ולכן היא לכל היותר בת מנייה.", do=show("y-2")),
    P("בפנים: ניקח את $C$, המספרים $\\frac1n$ עבור $n\\ge1$. כל אחד מהם רציונלי.",
      say="בפנים: ניקח את סִי, המספרים אחד חלקי אֶן, עבור אֶן מאחת ומעלה. כל אחד מהם רציונלי.", do=show("y-3")),
    P("והריבוע של $\\frac1n$ הוא לכל היותר אחת, שקטן משתיים. לכן $C\\subseteq A$.",
      say="והריבוע של אחד חלקי אֶן הוא לכל היותר אחת, שקטן משתיים. לכן סִי מוכלת באֵיי.", do=show("y-4")),
    P("כלומר $\\aleph_0\\le|A|\\le\\aleph_0$, ולכן $A$ בת מנייה.",
      say="כלומר אָלֶף אֶפֶס קטן או שווה לעוצמת אֵיי, שקטנה או שווה לאָלֶף אֶפֶס. לכן אֵיי בת מנייה.",
      do=show("y-5", "y-c2"), hold=0.4),
], stage='<div class="cd-stack" style="gap:22px">'
         '<div id="y-1" class="cd-big h" style="font-size:40px">$A=\\{x\\in\\mathbb{Q}\\mid x^2<2\\}$</div>'
         '<div id="y-2" class="cd-chip h" style="font-size:36px">$A\\subseteq\\mathbb{Q}$ ⟹ $|A|\\le\\aleph_0$</div>'
         '<div id="y-3" class="cd-big h" style="font-size:40px">$C=\\{\\frac1n\\mid n\\ge1\\}$</div>'
         '<div id="y-4" class="cd-big h" style="font-size:40px">$(\\frac1n)^2\\le1<2$ ⟹ $C\\subseteq A$</div>'
         '<div id="y-5" class="cd-big h" style="font-size:42px;color:var(--brand)">$\\aleph_0\\le|A|\\le\\aleph_0$</div></div>',
   panel=st.card("y-c1", "rule", "🔑 שני חסמים מספיקים: בפנים ובחוץ")
         + st.card("y-c2", "ex", "$A$ בת מנייה"))

# ---- exam style
EXN = ('<div class="cd-stack" style="gap:16px">' + EXM +
       '<div id="e-1" class="cd-chip h" style="font-size:34px">$C=\\{\\frac1n\\mid n\\ge3\\}$: $|\\frac1n|<\\frac12\\iff n>2$</div>'
       '<div id="e-2" class="cd-big h" style="font-size:36px">$\\aleph_0=|C|\\le|A|\\le|\\mathbb{Q}|=\\aleph_0$</div>'
       '<div id="e-3" class="cd-chip ok h" style="font-size:36px">$|A|=\\aleph_0=|\\mathbb{Z}|$ ✓</div></div>')
STEM = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>הוכיחו ש-$\\left|\\left\\{x\\in\\mathbb{Q}\\mid |x|<\\frac12\\right\\}\\right|=|\\mathbb{Z}|$.</div>')
exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן. צריך להוכיח שלרציונליים שהערך המוחלט שלהם קטן מחצי יש אותה עוצמה כמו לשלמים.",
      say="שאלה בסגנון מבחן. צריך להוכיח שלרציונליים שהערך המוחלט שלהם קטן מחצי, יש אותה עוצמה כמו לשלמים."),
    P("נסמן את הקבוצה ב-$A$. זה הקטע הפתוח ממינוס חצי עד חצי, ובו רק הרציונליים.",
      say="נסמן את הקבוצה באֵיי. זה הקטע הפתוח ממינוס חצי עד חצי, ובו רק הרציונליים.", do=show("n2-ra")),
    P("מבחוץ: $A\\subseteq\\mathbb{Q}$, ולכן $|A|\\le|\\mathbb{Q}|=\\aleph_0$.",
      say="מבחוץ: אֵיי מוכלת ברציונליים, ולכן עוצמת אֵיי קטנה או שווה לעוצמת הרציונליים, שהיא אָלֶף אֶפֶס."),
    P("מבפנים: ננסה את $\\frac1n$. הקבוצה $\\{\\frac1n\\mid n\\ge1\\}$ לא מתאימה: כבר $n=1$ נותן אחת, מחוץ לקטע.",
      say="מבפנים: ננסה אחד חלקי אֶן. הקבוצה של כל אחד חלקי אֶן, מאחת ומעלה, לא מתאימה: כבר אֶן שווה אחת נותן אחת, מחוץ לקטע.",
      do=show("n2-rc", "x-t1")),
    P("וגם $n=2$ נותן חצי, שנמצא בדיוק בקצה. הקטע פתוח, ולכן חצי לא שייך.",
      say="וגם אֶן שווה שתיים נותן חצי, שנמצא בדיוק בקצה. הקטע פתוח, ולכן חצי לא שייך.", do=show("n2-rb", "x-t2")),
    P("לכן מתחילים מ-$n=3$: $\\frac1n<\\frac12$ בדיוק כש-$n$ גדול משתיים.",
      say="לכן מתחילים מאֶן שווה שלוש: אחד חלקי אֶן קטן מחצי בדיוק כשאֶן גדול משתיים.", do=show("e-1")),
    P("הפונקציה $n\\mapsto\\frac1{n+3}$ חח״ע מהטבעיים אל $A$, ולכן $\\aleph_0\\le|A|$.",
      say="הפונקציה שמתאימה לאֶן את אחד חלקי אֶן ועוד שלוש, היא חד חד ערכית מהטבעיים אל אֵיי, ולכן אָלֶף אֶפֶס קטן או שווה לעוצמת אֵיי."),
    P("שני החסמים נפגשים, ולפי קנטור-שרדר-ברנשטיין $|A|=\\aleph_0$.",
      say="שני החסמים נפגשים, ולפי קנטור שרדר ברנשטיין עוצמת אֵיי היא אָלֶף אֶפֶס.", do=show("e-2")),
    P("והשלמים בני מנייה, ולכן $|A|=|\\mathbb{Z}|$.",
      say="והשלמים בני מנייה, ולכן עוצמת אֵיי שווה לעוצמת השלמים.", do=show("e-3"), hold=0.5),
], stage=EXN, panel=STEM
        + st.card("x-t1", "trap", "⚠️ $n\\ge1$: האיבר $1$ מחוץ לקטע")
        + st.card("x-t2", "trap", "⚠️ $n=2$: $\\frac12$ בקצה, והקטע פתוח"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: קנטור-שרדר-ברנשטיין אומר שמשתי אי-שוויונות בעוצמה אפשר להסיק שוויון.", do=show("r-1")),
    P("בקבוצה שרוצים להראות שהיא בת מנייה: מבחוץ היא מוכלת ברציונליים, ומבפנים יש לה תת-קבוצה אינסופית מפורשת.",
      do=show("r-2")),
    P("התת-קבוצה חייבת להיות בתוך הקבוצה, ולכן בודקים את הקצוות, בעיקר בקטע פתוח.", do=show("r-3")),
    P("ומקבלים אָלֶף אֶפֶס. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="cd-stack"><div class="cd-big">$\\aleph_0=|C|\\le|A|\\le|\\mathbb{Q}|=\\aleph_0$</div></div>',
   panel=st.card("r-1", "rule", "🔑 $\\le$ בשני כיוונים ⟹ $=$")
         + st.card("r-2", "plain", "פנים: $C\\subseteq A$ אינסופית. חוץ: $A\\subseteq\\mathbb{Q}$")
         + st.card("r-3", "trap", "⚠️ $C$ חייבת להיות <b>בתוך</b> $A$")
         + st.card("r-4", "ex", "$|A|=\\aleph_0$"))

VIDEO = Video("C03", "cardinality", "סנדוויץ׳: קנטור-שרדר-ברנשטיין",
              [title, idea, ex1, ex2, exam, recap], bank={})
