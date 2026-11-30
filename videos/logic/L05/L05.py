# -*- coding: utf-8 -*-
"""L05 · כמתים ושלילת טענות — video script (build: tools/video/vid.py L05).

Source: courses/logic/C05.js (lesson + goal). Exam anchor: 18A-B-Q1c (negate "for every (x,y)∈A×B there is z∈C with
z ≤ x+y" without the negation sign), which no guided quiz uses and which no quiz item twins.
Not used on purpose: 18A-A-Q1c and 19A-B-Q1g (C05 quiz items), 18B-A-Q1c and 19S-A-Q1g (boss items), 19A-A-Q1g (its
answer is word for word the answer of 18A-A-Q1c), the C05 quiz claims (x²≥x on ℤ, x+y=5, "∃x or ∃y with x>y",
x+y=0 on ℤ/ℕ, "∃x ∀y x<y") and the lesson's x<y on A, B.
Worked examples (new): on A={1,2,3}, "∀x∃y x+y=4" (true) against "∃y∀x x+y=4" (false); the negation of
"for every x∈ℕ there is y∈ℕ with x<y and y<2x", and its witness x=1. Every truth value is computed below.
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_logic as w
import w_number_theory as wn

# ---------------------------------------------------------------- numbers (verified)
A = {1, 2, 3}
assert all(any(x + y == 4 for y in A) for x in A)                 # ∀x ∃y: true (y = 4 - x)
assert not any(all(x + y == 4 for x in A) for y in A)             # ∃y ∀x: false
assert {x: 4 - x for x in A} == {1: 3, 2: 2, 3: 1}

# ∀x∈ℕ ∃y∈ℕ: x<y ∧ y<2x — false; its negation ∃x ∀y: y≤x ∨ y≥2x is true, witness x = 1 (also x = 0)
claim = lambda x: any(x < y < 2 * x for y in range(0, 2 * x + 1))
neg = lambda x: all(y <= x or y >= 2 * x for y in range(0, 2 * x + 5))
assert all(claim(x) != neg(x) for x in range(0, 200))            # the negation is exactly ¬claim, x by x
assert not claim(1) and neg(1) and [x for x in range(200) if not claim(x)] == [0, 1]
assert claim(3) and 3 < 4 < 6

# the conditions: ¬(a<b) ⇔ a≥b, ¬(a≤b) ⇔ a>b, ¬(a=b) ⇔ a≠b (checked on a grid)
for a in range(-5, 6):
    for b in range(-5, 6):
        assert (not a < b) == (a >= b) and (not a <= b) == (a > b) and (not a == b) == (a != b)

# exam 18A-B-Q1c
Q = BANK["18A-B-Q1c"]
assert "z\\le x+y" in Q["question"] and "z>x+y" in Q["solution"] and Q.get("correctId") is None
# check the answer on small finite sets: the negation is true exactly when the claim is false
import itertools
sets = [set(s) for k in range(0, 3) for s in itertools.combinations(range(-2, 3), k)]
for Aa in sets[:12]:
    for Bb in sets[:12]:
        for Cc in sets[:12]:
            cl = all(any(z <= x + y for z in Cc) for x in Aa for y in Bb)
            ng = any(all(z > x + y for z in Cc) for x in Aa for y in Bb)
            assert cl != ng

# ---------------------------------------------------------------- figures
ORD = wn.lines("o", [
    ("1", "", "$\\forall x\\in A\\ \\exists y\\in A:\\ x+y=4$"),
    ("2", "", "$\\exists y\\in A\\ \\forall x\\in A:\\ x+y=4$"),
], cls="small")

NEG = wn.lines("n", [
    ("0", "טענה", "$\\forall x\\in\\mathbb{N}\\ \\exists y\\in\\mathbb{N}:\\ x<y\\ \\wedge\\ y<2x$"),
    ("1", "שלילה", "$\\neg\\forall x\\in\\mathbb{N}\\ \\exists y\\in\\mathbb{N}:\\ \\dots$"),
    ("2", "", "$\\exists x\\in\\mathbb{N}\\ \\neg\\exists y\\in\\mathbb{N}:\\ \\dots$"),
    ("3", "", "$\\exists x\\in\\mathbb{N}\\ \\forall y\\in\\mathbb{N}:\\ \\neg(x<y\\ \\wedge\\ y<2x)$"),
    ("4", "", "$\\exists x\\in\\mathbb{N}\\ \\forall y\\in\\mathbb{N}:\\ y\\le x\\ \\vee\\ y\\ge2x$"),
], cls="small")

EXAM = wn.lines("e", [
    ("0", "טענה", "$\\forall (x,y)\\in A\\times B\\ \\ \\exists z\\in C:\\ \\ z\\le x+y$"),
    ("1", "", "$\\exists (x,y)\\in A\\times B\\ \\ \\neg\\exists z\\in C:\\ \\ z\\le x+y$"),
    ("2", "", "$\\exists (x,y)\\in A\\times B\\ \\ \\forall z\\in C:\\ \\ \\neg(z\\le x+y)$"),
    ("3", "שלילה", "$\\exists (x,y)\\in A\\times B\\ \\ \\forall z\\in C:\\ \\ z>x+y$"),
], cls="small")

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>שללו את הטענה: ״לכל '
        '<span class="nobr">$(x,y)\\in A\\times B$</span> קיים <span class="nobr">$z\\in C$</span>, כך ש: '
        '<span class="nobr">$z\\le x+y$</span>״ כך שבתשובתכם לא יופיע קשר השלילה.</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נעבוד עם הכמתים ״לכל״ ו״קיים״."),
    P("נראה למה הסדר שלהם חשוב, ואיך שוללים טענה עם כמה כמתים, בלי להשתמש בקשר השלילה."),
    P("ובסוף נפתור שאלה אמיתית ממבחן.", hold=0.4),
], stage='<div class="kicker">L05 · לוגיקה ושיטות הוכחה</div><h1>כמתים ושלילת טענות</h1>'
         '<p>לכל, קיים, הסדר ביניהם, ושלילה שעוברת פנימה עד התנאי.</p>', layout="title")

idea = Scene("idea", "לכל וקיים", [
    P("״$x+y=4$״ הוא לא פסוק, כי לא ידוע מה $x$ ומה $y$. כמתים הופכים אותו לפסוק.",
      say="אִקְס ועוד וַואי שווה ארבע, הוא לא פסוק, כי לא ידוע מה אִקְס ומה וַואי. כמתים הופכים אותו לפסוק."),
    P("״לכל״ טוען שהתנאי נכון לכל איבר בתחום. ״קיים״ טוען שיש לפחות איבר אחד כזה.", do=show("q-1")),
    P("ניקח $A=\\{1,2,3\\}$. הטענה הראשונה: לכל $x$ ב-$A$ קיים $y$ ב-$A$ כך ש-$x+y=4$.", do=show("o-1"),
      say="ניקח את הקבוצה אֵיי, של אחת, שתיים ושלוש. הטענה הראשונה: לכל אִקְס באֵיי, קיים וַואי באֵיי, כך שאִקְס ועוד וַואי שווה ארבע."),
    P("היא נכונה: לאחת מתאים שלוש, לשתיים מתאים שתיים, ולשלוש מתאים אחת. ה-$y$ תלוי ב-$x$.", do=show("q-2"),
      say="היא נכונה: לאחת מתאים שלוש, לשתיים מתאים שתיים, ולשלוש מתאים אחת. הוַואי תלוי באִקְס."),
    P("עכשיו נחליף את הסדר: קיים $y$ אחד, כך שלכל $x$ מתקיים $x+y=4$.", do=show("o-2"),
      say="עכשיו נחליף את הסדר: קיים וַואי אחד, כך שלכל אִקְס, אִקְס ועוד וַואי שווה ארבע."),
    P("כאן $y$ נבחר **לפני** $x$, והוא צריך להתאים לכולם. אבל אחת צריך שלוש, ושתיים צריך שתיים. הטענה שקרית.",
      do=show("q-3"),
      say="כאן וַואי נבחר לפני אִקְס, והוא צריך להתאים לכולם. אבל אחת צריך שלוש, ושתיים צריך שתיים. הטענה שקרית."),
    P("המסקנה: אסור להחליף סדר בין ״לכל״ ל״קיים״. זה משנה את הטענה.", do=show("q-t"), hold=0.4),
], stage=f'<div class="lg-stack" style="gap:30px">{ORD}'
         '<div class="lg-row"><span id="q-2" class="lg-chip ok h">$1\\mapsto3,\\ \\ 2\\mapsto2,\\ \\ 3\\mapsto1$: אמת</span>'
         '<span id="q-3" class="lg-chip bad h">אין $y$ אחד לכולם: שקר</span></div></div>',
   panel=st.card("q-1", "rule", "🔑 $\\forall$: לכל איבר. &nbsp;$\\exists$: לפחות איבר אחד")
         + st.card("q-t", "trap", "⚠️ $\\forall x\\,\\exists y$ שונה מ-$\\exists y\\,\\forall x$"))

rules = Scene("rules", "כללי השלילה", [
    P("איך שוללים? ״לא נכון שלכל $x$...״ פירושו שקיים $x$ שעבורו התנאי לא מתקיים.", do=show("u-1"),
      say="איך שוללים? לא נכון שלכל אִקְס, פירושו שקיים אִקְס שעבורו התנאי לא מתקיים."),
    P("ו״לא נכון שקיים $x$...״ פירושו שלכל $x$ התנאי לא מתקיים.", do=show("u-2"),
      say="ולא נכון שקיים אִקְס, פירושו שלכל אִקְס התנאי לא מתקיים."),
    P("השלילה עוברת פנימה, וכל כמת שהיא עוברת דרכו מתחלף. התחומים נשארים כמו שהם.", do=show("u-r")),
    P("ובסוף שוללים את התנאי עצמו: שווה הופך לשונה, וגם ״או״ הופך ל״וגם״, לפי דה-מורגן.", do=show("u-3")),
    P("ושימו לב: השלילה של ״קטן מ״ היא ״גדול **או שווה**״, לא ״גדול מ״.", do=show("u-t"), hold=0.4),
], stage='<div class="lg-stack" style="gap:30px">'
         '<div id="u-1" class="lg-big h">$\\neg\\forall x\\,P(x)\\ \\equiv\\ \\exists x\\,\\neg P(x)$</div>'
         '<div id="u-2" class="lg-big h">$\\neg\\exists x\\,P(x)\\ \\equiv\\ \\forall x\\,\\neg P(x)$</div>'
         '<div id="u-3" class="lg-big h">$=\\ \\mapsto\\ \\ne\\qquad <\\ \\mapsto\\ \\ge\\qquad \\le\\ \\mapsto\\ >\\qquad \\wedge\\ \\mapsto\\ \\vee$</div></div>',
   panel=st.card("u-r", "rule", "🔑 מחליפים <b>כל</b> כמת, התחומים נשארים")
         + st.card("u-t", "trap", "⚠️ $\\neg(a<b)$ הוא $a\\ge b$, לא $a>b$"))

ex = Scene("ex", "דוגמה", [
    P("דוגמה: לכל $x$ טבעי קיים $y$ טבעי, כך ש-$x<y$ וגם $y<2x$. כלומר $y$ בין $x$ ל-$2x$.", do=show("n-0"),
      say="דוגמה: לכל אִקְס טבעי קיים וַואי טבעי, כך שאִקְס קטן מוַואי, וגם וַואי קטן משתיים אִקְס. כלומר וַואי בין אִקְס לשתיים אִקְס."),
    P("שמים שלילה לפני הכל, ומכניסים אותה פנימה. היא עוברת דרך ה״לכל״, והוא הופך ל״קיים״.", do=show("n-1", "n-2")),
    P("עכשיו היא עוברת דרך ה״קיים״, והוא הופך ל״לכל״. התחומים, הטבעיים, נשארו.", do=show("n-3")),
    P("ונשאר לשלול ״וגם״: לפי דה-מורגן זה ״או״ של השלילות. $x<y$ הופך ל-$y\\le x$, ו-$y<2x$ הופך ל-$y\\ge2x$.",
      do=show("n-4"),
      say="ונשאר לשלול וגם: לפי דה מורגן זה או של השלילות. אִקְס קטן מוַואי הופך לוַואי קטן או שווה לאִקְס, "
          "ווַואי קטן משתיים אִקְס הופך לוַואי גדול או שווה לשתיים אִקְס."),
    P("ומי צודק? עבור $x=1$ אין שום טבעי בין אחת לשתיים. כל $y$ קטן או שווה לאחת, או גדול או שווה לשתיים.",
      do=show("x-w"),
      say="ומי צודק? עבור אִקְס שווה אחת, אין שום מספר טבעי בין אחת לשתיים. כל וַואי קטן או שווה לאחת, או גדול או שווה לשתיים."),
    P("אז השלילה נכונה, והטענה המקורית שקרית. דוגמה אחת מספיקה כדי להפריך ״לכל״.", do=show("x-c"), hold=0.4),
], stage=f'<div class="lg-stack">{NEG}</div>',
   panel=st.card("x-w", "ex", "$x=1$: אין $y$ טבעי עם $1<y<2$")
         + st.card("x-c", "rule", "🔑 השלילה נכונה, והטענה שקרית"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: שללו את הטענה שעל המסך, בלי שיופיע קשר השלילה.", do=show("e-0")),
    P("כאן הכמת הראשון רץ על **זוגות**: לכל זוג $(x,y)$ מתוך $A\\times B$. זה כמת אחד, על הזוג כולו.",
      say="כאן הכמת הראשון רץ על זוגות: לכל זוג אִקְס וַואי, מתוך אֵיי כפול בִּי. זה כמת אחד, על הזוג כולו."),
    P("השלילה עוברת דרכו, והוא הופך ל״קיים זוג״. התחום $A\\times B$ נשאר.", do=show("e-1"),
      say="השלילה עוברת דרכו, והוא הופך לקיים זוג. התחום, אֵיי כפול בִּי, נשאר."),
    P("עכשיו היא עוברת דרך ״קיים $z$״, והוא הופך ל״לכל $z$ ב-$C$״.", do=show("e-2"),
      say="עכשיו היא עוברת דרך קיים זֶד, והוא הופך ללכל זֶד בסִי."),
    P("ובסוף התנאי: השלילה של $z\\le x+y$ היא $z>x+y$.", do=show("e-3", "e-ok"),
      say="ובסוף התנאי: השלילה של זֶד קטן או שווה לאִקְס ועוד וַואי, היא זֶד גדול מאִקְס ועוד וַואי."),
    P("התשובה: קיים זוג $(x,y)$ ב-$A\\times B$, כך שלכל $z$ ב-$C$ מתקיים $z>x+y$.",
      say="התשובה: קיים זוג אִקְס וַואי באֵיי כפול בִּי, כך שלכל זֶד בסִי, זֶד גדול מאִקְס ועוד וַואי.", hold=0.3),
    P("המלכודת: לפרק את הזוג לשני כמתים שונים, או לכתוב $z\\ge x+y$. שוויון לא שייך לשלילה.", do=show("e-t1"),
      say="המלכודת: לפרק את הזוג לשני כמתים שונים, או לכתוב זֶד גדול או שווה. השוויון לא שייך לשלילה."),
    P("ועוד מלכודת: לשלול את התחום, ולכתוב ״$z$ לא שייך ל-$C$״. את התחומים לא נוגעים.", do=show("e-t2"),
      say="ועוד מלכודת: לשלול את התחום, ולכתוב שזֶד לא שייך לסִי. בתחומים לא נוגעים.", hold=0.5),
], stage=f'<div class="lg-stack">{EXAM}</div>',
   panel=STEM
         + st.card("e-ok", "ex", "$\\exists(x,y)\\in A\\times B\\ \\forall z\\in C:\\ z>x+y$")
         + st.card("e-t1", "trap", "⚠️ $\\neg(z\\le x+y)$ הוא $z>x+y$, בלי שוויון")
         + st.card("e-t2", "trap", "⚠️ את התחומים $A\\times B$ ו-$C$ לא שוללים"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: הסדר בין ״לכל״ ל״קיים״ חשוב. מה שנבחר אחר כך יכול להיות תלוי במה שנבחר קודם.", do=show("r-1")),
    P("בשלילה מחליפים כל כמת, משאירים את התחומים, ושוללים את התנאי בסוף.", do=show("r-2")),
    P("״וגם״ הופך ל״או״, ו״קטן מ״ הופך ל״גדול או שווה״. נתראה ברמה הבאה.", do=show("r-3"), hold=0.6),
], stage='<div class="lg-stack"><div class="lg-big">$\\neg\\,\\forall x\\,\\exists y\\,P(x,y)\\ \\equiv\\ \\exists x\\,\\forall y\\,\\neg P(x,y)$</div></div>',
   panel=st.card("r-1", "rule", "🔑 סדר הכמתים משנה")
         + st.card("r-2", "rule", "🔑 מחליפים כמתים, התחומים נשארים")
         + st.card("r-3", "trap", "⚠️ $<$ הופך ל-$\\ge$, ו-$\\wedge$ ל-$\\vee$"))

VIDEO = Video("L05", "logic", "כמתים ושלילת טענות", [title, idea, rules, ex, exam, recap], bank={"18A-B-Q1c": None})
