# -*- coding: utf-8 -*-
"""R04 · יחסים חשבוניים ומחלקות — video script (build: tools/video/vid.py R04).

Source: courses/relations/C04.js (lesson + goal). Exam anchor: 23A-B-Q4a (3 | x+5y: equivalence and Z/R; we solve the
reduction, the three properties through the congruence, and the classes; its partial-order part belongs to R06's
topic and is left out). No guided quiz uses this id.
Not used on purpose: 19A-A-Q3a (2 | 7x+y: the same parity relation as the C04 quiz 2 | 3x+5y, whose [0] it would
give away), 24A-A-Q4a (4 | x+3y = C04/C05/C06 quizzes), 22A-A-Q3a (3x+5y even = C04 quiz), the C04 quiz relations
(4 | x+3y, 5 | 4x+y, 2 | 3x+5y, 6 | 2x+4y), the lesson's 7 | 2x+5y, and the boss items (26A-A-Q3a 5 | 4x+y, 23A-A-Q4a).
Worked examples (new): 7 | 3x+4y (coprime factor: 7 classes); 8 | 2x+6y (factor not coprime: 4 classes, with the
counterexample x=4, y=0 to the wrong cancellation). Every equivalence below is checked on a window of Z.
"""
import math
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_relations as w
import w_induction as wi

WIN = range(-40, 41)

# ---------------------------------------------------------------- example 1: 7 | 3x+4y (verified)
for x in WIN:
    for y in WIN:
        assert 3 * x + 4 * y == 3 * (x - y) + 7 * y
        assert ((3 * x + 4 * y) % 7 == 0) == ((x - y) % 7 == 0)
assert math.gcd(3, 7) == 1
R7 = {(x, y) for x in WIN for y in WIN if (3 * x + 4 * y) % 7 == 0}
assert w.equiv(R7, list(WIN)) and len(w.quotient(R7, list(WIN))) == 7
assert w.klass(R7, 2, list(WIN)) == {v for v in WIN if v % 7 == 2}

# ---------------------------------------------------------------- example 2: 8 | 2x+6y (verified)
for x in WIN:
    for y in WIN:
        assert 2 * x + 6 * y == 2 * (x - y) + 8 * y
        assert ((2 * x + 6 * y) % 8 == 0) == ((x - y) % 4 == 0)
assert math.gcd(2, 8) == 2
assert (2 * 4 + 6 * 0) == 8 and 8 % 8 == 0 and 4 % 8 != 0          # 4R0 although 8 does not divide 4 - 0
R8 = {(x, y) for x in WIN for y in WIN if (2 * x + 6 * y) % 8 == 0}
assert w.equiv(R8, list(WIN)) and len(w.quotient(R8, list(WIN))) == 4

# ---------------------------------------------------------------- exam 23A-B-Q4a (verified)
Q = BANK["23A-B-Q4a"]
assert r"3\mid(x+5y)" in Q["question"] and r"\{[0],[1],[2]\}" in Q["solution"] and Q.get("correctId") is None
for x in WIN:
    for y in WIN:
        assert x + 5 * y == (x - y) + 6 * y
        assert ((x + 5 * y) % 3 == 0) == ((x - y) % 3 == 0)
    assert x + 5 == (x - 1) + 6 and ((x + 5) % 3 == 0) == (x % 3 == 1)
R3 = {(x, y) for x in WIN for y in WIN if (x + 5 * y) % 3 == 0}
assert w.equiv(R3, list(WIN))
for x in WIN:                                    # the three properties through x - y
    assert (x - x) % 3 == 0
    for y in WIN:
        assert ((x - y) % 3 == 0) == ((y - x) % 3 == 0)
for x, y, z in [(1, 4, 7), (2, -1, 5), (0, 3, -6)]:
    assert (x - y) + (y - z) == x - z
K = {r: w.klass(R3, r, list(WIN)) for r in (0, 1, 2)}
assert K[0] == {v for v in WIN if v % 3 == 0} and K[1] == {v for v in WIN if v % 3 == 1} and K[2] == {v for v in WIN if v % 3 == 2}
assert w.quotient(R3, list(WIN)) == set(K.values())
assert all((3 * k - 5) % 3 == 1 for k in range(-10, 10))           # 3 | x+5 means x = 3k-5 = 3(k-2)+1
assert all((3 * k + 5) % 3 == 2 for k in range(-10, 10))           # the sign slip x = 3k+5 lands in [2]

# ---------------------------------------------------------------- figures
E1 = wi.lines("a", [
    ("1", "", r"3x+4y=3(x-y)+7y"),
    ("2", "", r"7\mid(3x+4y)\iff7\mid3(x-y)"),
    ("3", "", r"\gcd(3,7)=1:\quad 7\mid(x-y)\iff x\equiv y\pmod7"),
], cls="small")
E2 = wi.lines("b", [
    ("1", "", r"2x+6y=2(x-y)+8y"),
    ("2", "", r"8\mid(2x+6y)\iff8\mid2(x-y)"),
    ("3", "", r"2(x-y)=8t\iff x-y=4t"),
    ("4", "", r"\iff x\equiv y\pmod4"),
], cls="small")
EX = wi.lines("e", [
    ("1", "מפשטים", r"x+5y=(x-y)+6y"),
    ("2", "", r"xRy\iff3\mid(x-y)\iff x\equiv y\pmod3"),
    ("3", "תכונות", r"x-x=0,\quad y-x=-(x-y)"),
    ("4", "", r"x-z=(x-y)+(y-z)"),
], cls="small")
CL3 = w.classes("k3", [["…", "−3", "0", "3", "6", "…"], ["…", "−2", "1", "4", "7", "…"], ["…", "−1", "2", "5", "8", "…"]],
                names=["$[0]$", "$[1]$", "$[2]$"])

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>על $\\mathbb{{Z}}$ מוגדר '
        '<span class="nobr">$xRy\\iff 3\\mid(x+5y)$</span>. הראו ש-$R$ יחס שקילות ומצאו את $\\mathbb{Z}/R$.</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד לפשט יחס חשבוני של התחלקות, עד שמזהים בו שקילות לפי שארית."),
    P("ככה מוצאים את המחלקות, וסופרים אותן, בלי לנחש."),
    P("ובסוף נפתור שאלה אמיתית ממבחן.", hold=0.4),
], stage='<div class="kicker">R04 · יחסי שקילות וסדר</div><h1>יחסים חשבוניים ומחלקות</h1>'
         '<p>מתנאי התחלקות לשקילות מודולו $m$, ומשם למחלקות.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("ביחסים על השלמים התנאי נראה כך: מספר $n$ מחלק את $ax+by$. הצעד הראשון הוא לפשט אותו.", do=show("i-f1"),
      say="ביחסים על השלמים התנאי נראה כך: מספר אֶן מחלק את אֵיי אִקְס ועוד בִּי וַואי. הצעד הראשון הוא לפשט אותו."),
    P("הטריק: לכתוב את הביטוי ככפולה של $x-y$, ועוד כפולה של $n$.", do=show("i-f2"),
      say="הטריק: לכתוב את הביטוי ככפולה של אִקְס פחות וַואי, ועוד כפולה של אֶן."),
    P("כפולה של $n$ לא משנה אם משהו מתחלק ב-$n$. אז נשאר תנאי על $x-y$ בלבד.", do=show("i-c1"),
      say="כפולה של אֶן לא משנה אם משהו מתחלק באֶן. אז נשאר תנאי על אִקְס פחות וַואי בלבד."),
    P("ואם בסוף יוצא ש-$m$ מחלק את $x-y$, זו בדיוק שקילות מודולו $m$.", do=show("i-f3"),
      say="ואם בסוף יוצא שאֶם מחלק את אִקְס פחות וַואי, זו בדיוק שקילות מודולו אֶם."),
    P("המחלקות הן המספרים לפי השארית בחלוקה ב-$m$, ויש בדיוק $m$ מחלקות.", do=show("i-c2"),
      say="המחלקות הן המספרים לפי השארית בחלוקה באֶם, ויש בדיוק אֶם מחלקות.", hold=0.4),
], stage='<div class="rl-col" style="gap:40px">'
         '<div id="i-f1" class="rl-big h">$xRy\\iff n\\mid(ax+by)$</div>'
         '<div id="i-f2" class="rl-big h">$ax+by=c\\,(x-y)+n\\cdot(\\dots)$</div>'
         '<div id="i-f3" class="rl-big h">$m\\mid(x-y)\\iff x\\equiv y\\pmod m$</div></div>',
   panel=st.card("i-c1", "rule", "🔑 מוסיפים או מורידים כפולות של $n$: ההתחלקות ב-$n$ לא משתנה")
         + st.card("i-c2", "ex", "$\\mathbb{Z}/R=\\{[0],[1],\\dots,[m-1]\\}$: $m$ מחלקות"))

ex1 = Scene("ex1", "דוגמה", [
    P("דוגמה: $x$ קשור ל-$y$ כש-7 מחלק את $3x+4y$.", do=show("x-stem"),
      say="דוגמה: אִקְס קשור לוַואי כששבע מחלק את שלוש אִקְס ועוד ארבע וַואי."),
    P("נכתוב את $4y$ בתור מינוס $3y$ ועוד $7y$. אז $3x+4y$ שווה ל-3 כפול $x-y$, ועוד $7y$.", do=show("a-1"),
      say="נכתוב את ארבע וַואי בתור מינוס שלוש וַואי ועוד שבע וַואי. אז שלוש אִקְס ועוד ארבע וַואי שווה לשלוש כפול, "
          "בסוגריים, אִקְס פחות וַואי, ועוד שבע וַואי."),
    P("$7y$ מתחלק ב-7. לכן התנאי שקול לכך ש-7 מחלק את 3 כפול $x-y$.", do=show("a-2"),
      say="שבע וַואי מתחלק בשבע. לכן התנאי שקול לכך ששבע מחלק את שלוש כפול, בסוגריים, אִקְס פחות וַואי."),
    P("7 ראשוני, והוא לא מחלק את 3. אז הוא מחלק את $x-y$: זו שקילות מודולו 7.", do=show("a-3"),
      say="שבע ראשוני, והוא לא מחלק את שלוש. אז הוא מחלק את אִקְס פחות וַואי: זו שקילות מודולו שבע."),
    P("יש שבע מחלקות, לפי השארית בחלוקה ב-7. למשל במחלקה של 2: 2, 9, 16, וגם מינוס 5.", do=show("x-c1"),
      say="יש שבע מחלקות, לפי השארית בחלוקה בשבע. למשל במחלקה של שתיים: שתיים, תשע, שש עשרה, וגם מינוס חמש.",
      hold=0.4),
], stage=f'<div class="rl-col" style="gap:30px"><div id="x-stem" class="rl-big h">$xRy\\iff 7\\mid(3x+4y)$</div>{E1}</div>',
   panel=st.card("x-c1", "ex", "$\\mathbb{Z}/R=\\{[0],[1],\\dots,[6]\\}$: שבע מחלקות"))

ex2 = Scene("ex2", "גורם לא זר", [
    P("דוגמה שנייה: 8 מחלק את $2x+6y$. באותה דרך: $2x+6y$ שווה ל-2 כפול $x-y$, ועוד $8y$.",
      do=show("y-stem", "b-1"),
      say="דוגמה שנייה: שמונה מחלק את שתיים אִקְס ועוד שש וַואי. באותה דרך: זה שווה לשתיים כפול, בסוגריים, "
          "אִקְס פחות וַואי, ועוד שמונה וַואי."),
    P("אז התנאי הוא ש-8 מחלק את 2 כפול $x-y$. ועכשיו זהירות: 2 ו-8 לא זרים.", do=show("b-2"),
      say="אז התנאי הוא ששמונה מחלק את שתיים כפול, בסוגריים, אִקְס פחות וַואי. ועכשיו זהירות: שתיים ושמונה לא זרים."),
    P("אסור למחוק את ה-2 ולהשאיר 8. נבדוק את $x=4$, $y=0$: מקבלים 8, שמתחלק ב-8. אבל 4 לא מתחלק ב-8.",
      do=show("y-t"),
      say="אסור למחוק את השתיים ולהשאיר שמונה. נבדוק את אִקְס שווה ארבע, וַואי שווה אפס: מקבלים שמונה, שמתחלק בשמונה. "
          "אבל ארבע לא מתחלק בשמונה."),
    P("הדרך הנכונה: 2 כפול $x-y$ שווה ל-8 כפול מספר שלם. מחלקים את שני הצדדים ב-2.", do=show("b-3"),
      say="הדרך הנכונה: שתיים כפול, בסוגריים, אִקְס פחות וַואי, שווה לשמונה כפול מספר שלם. מחלקים את שני הצדדים בשתיים."),
    P("ונשאר ש-4 מחלק את $x-y$. כלומר שקילות מודולו 4, וארבע מחלקות, לא שמונה.", do=show("b-4", "y-c1"),
      say="ונשאר שארבע מחלק את אִקְס פחות וַואי. כלומר שקילות מודולו ארבע, וארבע מחלקות, לא שמונה.", hold=0.4),
], stage=f'<div class="rl-col" style="gap:30px"><div id="y-stem" class="rl-big h">$xRy\\iff 8\\mid(2x+6y)$</div>{E2}</div>',
   panel=st.card("y-t", "trap", "⚠️ $x=4,\\ y=0$: $\\ 8\\mid8$ אבל $8\\nmid4$")
         + st.card("y-c1", "rule", "🔑 גורם שאינו זר למודול: מחלקים בו את שני הצדדים")
         + st.card("y-c2", "ex", "$\\mathbb{Z}/R=\\{[0],[1],[2],[3]\\}$"))
ex2.phrases[-1].do += show("y-c2")

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: על השלמים, $x$ קשור ל-$y$ כש-3 מחלק את $x+5y$. צריך להראות שזה יחס שקילות, ולמצוא את קבוצת המנה.",
      say="שאלה ממבחן: על השלמים, אִקְס קשור לוַואי כששלוש מחלק את אִקְס ועוד חמש וַואי. צריך להראות שזה יחס שקילות, "
          "ולמצוא את קבוצת המנה."),
    P("מפשטים: $x+5y$ שווה ל-$x-y$ ועוד $6y$, ו-$6y$ מתחלק ב-3.", do=show("e-1"),
      say="מפשטים: אִקְס ועוד חמש וַואי שווה לאִקְס פחות וַואי, ועוד שש וַואי. ושש וַואי מתחלק בשלוש."),
    P("לכן $x$ קשור ל-$y$ בדיוק כש-3 מחלק את $x-y$: שקילות מודולו 3.", do=show("e-2"),
      say="לכן אִקְס קשור לוַואי בדיוק כששלוש מחלק את אִקְס פחות וַואי: שקילות מודולו שלוש."),
    P("ומכאן שלוש התכונות: $x-x$ הוא אפס, שמתחלק ב-3. ו-$y-x$ הוא מינוס $x-y$, אז גם הוא מתחלק.", do=show("e-3"),
      say="ומכאן שלוש התכונות: אִקְס פחות אִקְס הוא אפס, שמתחלק בשלוש. ווַואי פחות אִקְס הוא מינוס, בסוגריים, "
          "אִקְס פחות וַואי, אז גם הוא מתחלק."),
    P("ואם 3 מחלק את $x-y$ ואת $y-z$, הוא מחלק גם את הסכום שלהם, $x-z$. אז $R$ יחס שקילות.", do=show("e-4", "e-c1"),
      say="ואם שלוש מחלק את אִקְס פחות וַואי ואת וַואי פחות זֶד, הוא מחלק גם את הסכום שלהם, אִקְס פחות זֶד. אז אָר יחס שקילות."),
    P("המחלקות: במחלקה של 0 נמצאות הכפולות של 3. במחלקה של 1, כל $x$ ש-3 מחלק את $x+5$.", do=show("k3-b-0"),
      say="המחלקות: במחלקה של אפס נמצאות הכפולות של שלוש. במחלקה של אחת, כל אִקְס ששלוש מחלק את אִקְס ועוד חמש."),
    P("ו-$x+5$ שווה ל-$x-1$ ועוד 6. אז אלה המספרים מהצורה $3k+1$. ובמחלקה של 2, המספרים מהצורה $3k+2$.",
      do=show("k3-b-1", "k3-b-2"),
      say="ואִקְס ועוד חמש שווה לאִקְס פחות אחת, ועוד שש. אז אלה המספרים מהצורה שלוש קֵיי ועוד אחת. ובמחלקה של שתיים, "
          "המספרים מהצורה שלוש קֵיי ועוד שתיים."),
    P("לכן בקבוצת המנה יש שלוש מחלקות: של 0, של 1 ושל 2.", do=show("e-c2"),
      say="לכן בקבוצת המנה יש שלוש מחלקות: של אפס, של אחת ושל שתיים."),
    P("מלכודת: מ-3 מחלק את $x+5$ לכתוב $x=3k+5$. הסימן הפוך: $x=3k-5$, וזה המחלקה של 1, לא של 2.", do=show("e-t"),
      say="מלכודת: מזה ששלוש מחלק את אִקְס ועוד חמש, לכתוב שאִקְס שווה שלוש קֵיי ועוד חמש. הסימן הפוך: אִקְס שווה "
          "שלוש קֵיי פחות חמש, וזו המחלקה של אחת, לא של שתיים.", hold=0.5),
], stage=f'<div class="rl-col" style="gap:34px">{EX}{CL3}</div>',
   panel=STEM
         + st.card("e-c1", "rule", "✓ שקילות מודולו 3: רפלקסיבי, סימטרי, טרנזיטיבי")
         + st.card("e-c2", "ex", "$\\mathbb{Z}/R=\\{[0],[1],[2]\\}$")
         + st.card("e-t", "trap", "⚠️ $3\\mid(x+5)\\Rightarrow x=3k-5=3(k-2)+1$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: כותבים את הביטוי ככפולה של $x-y$ ועוד כפולה של המודול, ומוחקים את הכפולה.", do=show("r-1"),
      say="לסיכום: כותבים את הביטוי ככפולה של אִקְס פחות וַואי, ועוד כפולה של המודול, ומוחקים את הכפולה."),
    P("גורם שזר למודול מותר לצמצם. גורם שאינו זר, מחלקים בו גם את המודול.", do=show("r-2")),
    P("וכשמגיעים לשקילות מודולו $m$, יש $m$ מחלקות, לפי השארית.", do=show("r-3"),
      say="וכשמגיעים לשקילות מודולו אֶם, יש אֶם מחלקות, לפי השארית."),
    P("נתראה ברמה הבאה.", hold=0.6),
], stage='<div class="rl-col" style="gap:34px"><div class="rl-big">$ax+by=c\\,(x-y)+n\\cdot(\\dots)$</div>'
         '<div class="rl-big">$\\Downarrow$</div><div class="rl-big">$x\\equiv y\\pmod m$</div></div>',
   panel=st.card("r-1", "rule", "🔑 $ax+by=c(x-y)+$ כפולה של $n$")
         + st.card("r-2", "trap", "⚠️ $\\gcd(c,n)=d>1$: מחלקים את שני הצדדים ב-$d$")
         + st.card("r-3", "ex", "$x\\equiv y\\pmod m$: $m$ מחלקות"))

VIDEO = Video("R04", "relations", "יחסים חשבוניים ומחלקות", [title, idea, ex1, ex2, exam, recap],
              bank={"23A-B-Q4a": None})
