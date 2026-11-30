# -*- coding: utf-8 -*-
"""S07 · קונטרה-פוזיטיב בטענות על קבוצות — video script (build: tools/video/vid.py S07).

Source: courses/sets/C07.js (lesson + goal). Exam anchor: original בסגנון מבחן: "A,B,C non-empty; formulate the
contrapositive of 'if A∩B ⊆ C then A-C ⊆ A-B' and prove the claim", bank={}. Every real bank item on this topic is a quiz /
boss item or its twin: 25A-A-Q4a (= 19S-A-Q3b = 26A-A-Q4a, the {a,b} in P(A∪B) item), 22A-A-Q2c / 22A-A-Q6c (= C07-Q3),
22A-B-Q2c / 22A-B-Q6c (boss), 19A-A-Q2c (quiz).
Not used on purpose: the C07 quiz items (A∩B=∅ ⇒ A⊆B^c, {1,3} against P(A)∪P(B), A-B⊆C ⇒ A-C⊆B, the negation of "A⊆B or B⊆A"),
the lesson example (A⊆B ⇒ P(A)⊆P(B)) and the {a,b} argument.
Worked examples (new): "P(A)=P(B) ⇒ A=B" (witness {x}), and "A⊆B and A⊆C ⇒ A⊆B∩C" (negating an 'and' gives an 'or').
Each claim and its contrapositive are checked on every triple of subsets of {1,2,3}.
"""
import itertools
from vid import P, Scene, Video, show, hide
import stage as st
import w_sets as w

# ---------------------------------------------------------------- numbers (verified)
SUB = [frozenset(c) for k in range(4) for c in itertools.combinations([1, 2, 3], k)]
pw = lambda S: frozenset(w.powerset(S))
imp = lambda a, b: (not a) or b
# example 1: P(A)=P(B) => A=B, with its contrapositive A!=B => P(A)!=P(B)
for A in SUB:
    for B in SUB:
        assert imp(pw(A) == pw(B), A == B) and imp(A != B, pw(A) != pw(B))
        if not A <= B:                       # the witness
            x = next(iter(A - B))
            assert frozenset({x}) in pw(A) and frozenset({x}) not in pw(B)
# example 2: (A<=B and A<=C) => A<=B∩C ; contrapositive: A not<= B∩C => (A not<= B or A not<= C)
for A in SUB:
    for B in SUB:
        for C in SUB:
            assert imp(A <= B and A <= C, A <= B & C)
            assert imp(not A <= B & C, (not A <= B) or (not A <= C))
            if not A <= B & C:
                x = next(iter(A - (B & C)))
                assert (x not in B) or (x not in C)
# exam: A∩B ⊆ C  =>  A-C ⊆ A-B   (true), and the contrapositive A-C not⊆ A-B => A∩B not⊆ C
for A in SUB:
    for B in SUB:
        for C in SUB:
            assert imp(A & B <= C, (A - C) <= (A - B))
            assert imp(not (A - C) <= (A - B), not A & B <= C)
            if not (A - C) <= (A - B):
                x = next(iter((A - C) - (A - B)))
                assert x in A and x not in C and x in B           # the chain of the proof, on the witness
# the plain converse (swap hypothesis and conclusion without negating) is NOT the contrapositive: in general it is false
assert any(imp(B <= A, A <= B) is False for A in SUB for B in SUB)

# ---------------------------------------------------------------- figures
IDEA = w.lines("i", [
    ("הטענה: אם $p$ אז $q$", None),
    ("קונטרה-פוזיטיב: אם <b>לא</b> $q$ אז <b>לא</b> $p$", None),
    ("$X\\not\\subseteq Y\\iff$ קיים $x\\in X$ כך ש-$x\\notin Y$", None),
    ("שלילת ״וגם״ = ״או״; שלילת ״או״ = ״וגם״", None)])
EX1 = w.lines("a", [
    ("הטענה: $P(A)=P(B)\\Rightarrow A=B$", None),
    ("קונטרה-פוזיטיב: $A\\ne B\\Rightarrow P(A)\\ne P(B)$", None),
    ("נניח $A\\not\\subseteq B$ (המקרה השני סימטרי)", None),
    ("קיים $x\\in A$ כך ש-$x\\notin B$", None),
    ("$\\{x\\}\\subseteq A$, ולכן $\\{x\\}\\in P(A)$", None),
    ("$\\{x\\}\\not\\subseteq B$, ולכן $\\{x\\}\\notin P(B)$", None),
    ("לכן $P(A)\\ne P(B)$", None)], cls="small")
EX2 = w.lines("b", [
    ("הטענה: $A\\subseteq B$ וגם $A\\subseteq C\\Rightarrow A\\subseteq B\\cap C$", None),
    ("קונטרה-פוזיטיב: $A\\not\\subseteq B\\cap C\\Rightarrow A\\not\\subseteq B$ <b>או</b> $A\\not\\subseteq C$", None),
    ("נניח $A\\not\\subseteq B\\cap C$: קיים $x\\in A$ עם $x\\notin B\\cap C$", None),
    ("$x\\notin B\\cap C$ פירושו $x\\notin B$ <b>או</b> $x\\notin C$", None),
    ("אם $x\\notin B$: $x$ מעיד ש-$A\\not\\subseteq B$", None),
    ("אם $x\\notin C$: $x$ מעיד ש-$A\\not\\subseteq C$", None),
    ("בשני המקרים: $A\\not\\subseteq B$ או $A\\not\\subseteq C$", None)], cls="small")
EXL = w.lines("m", [
    ("הטענה: $A\\cap B\\subseteq C\\Rightarrow A-C\\subseteq A-B$", None),
    ("קונטרה-פוזיטיב: $A-C\\not\\subseteq A-B\\Rightarrow A\\cap B\\not\\subseteq C$", None),
    ("נניח $A-C\\not\\subseteq A-B$: קיים $x\\in A-C$ עם $x\\notin A-B$", None),
    ("כלומר $x\\in A$ וגם $x\\notin C$", None),
    ("$x\\notin A-B$ פירושו $x\\notin A$ או $x\\in B$; אבל $x\\in A$, ולכן $x\\in B$", None),
    ("לכן $x\\in A\\cap B$ וגם $x\\notin C$", None),
    ("כלומר $A\\cap B\\not\\subseteq C$ ∎", None)], cls="small")
STEM = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>יהיו $A,B,C$ קבוצות לא ריקות. נסחו את הקונטרה-פוזיטיב של הטענה '
        '<span class="nobr">״אם $A\\cap B\\subseteq C$ אז $A-C\\subseteq A-B$״</span> והוכיחו את הטענה.</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד להוכיח טענות על קבוצות בדרך הקונטרה-פוזיטיב: להפוך את הטענה, ולהוכיח את ההפוכה שלה."),
    P("נראה למה אי-הכלה נותנת לנו איבר מפורש לעבוד איתו, ואיך שוללים ״וגם״ ו״או״."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">S07 · קבוצות וקבוצת חזקה</div><h1>קונטרה-פוזיטיב בטענות על קבוצות</h1>'
         '<p>להוכיח טענה דרך שלילת המסקנה, עם איבר שמעיד על אי-הכלה.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("הרבה שאלות במבחן מבקשות: נסחו את הקונטרה-פוזיטיב, והוכיחו.", do=show("i-c0")),
    P("הטענה ״אם $p$ אז $q$״ שקולה לקונטרה-פוזיטיב שלה: ״אם לא $q$ אז לא $p$״. מחליפים סדר ושוללים.",
      do=show("i-0", "i-1")),
    P("ולמה זה עוזר? כי שלילת הכלה נותנת איבר מפורש.", do=show("i-c1")),
    P("$X$ אינה מוכלת ב-$Y$ אם ורק אם יש איבר ב-$X$ שאינו ב-$Y$. ועם איבר מפורש אפשר לעבוד.", do=show("i-2"),
      say="איקס אינה מוכלת בוַואי, אם ורק אם יש איבר באיקס שאינו בוַואי. ועם איבר מפורש אפשר לעבוד."),
    P("ובניסוח צריך לדעת לשלול: שלילת ״וגם״ היא ״או״, ושלילת ״או״ היא ״וגם״.", do=show("i-3")),
    P("תנאי קבוע, כמו ״הקבוצות אינן ריקות״, נשאר כמו שהוא. לא שוללים אותו.", do=show("i-t"), hold=0.4),
], stage='<div class="st-col" style="width:100%">' + IDEA + '</div>',
   panel=st.card("i-c0", "plain", "״נסחו את הקונטרה-פוזיטיב והוכיחו״")
         + st.card("i-c1", "rule", "🔑 $X\\not\\subseteq Y$ נותן $x\\in X,\\ x\\notin Y$")
         + st.card("i-t", "trap", "⚠️ תנאים קבועים לא נשללים"))

e1 = Scene("e1", "דוגמה: קבוצות חזקה", [
    P("דוגמה ראשונה: אם קבוצות החזקה של $A$ ושל $B$ שוות, אז $A$ ו-$B$ שוות.",
      say="דוגמה ראשונה: אם קבוצות החזקה של אֵיי ושל בִּי שוות, אז אֵיי ובִּי שוות.", do=show("a-0")),
    P("נשלול את המסקנה ונעביר אותה להנחה: אם $A$ שונה מ-$B$, אז קבוצות החזקה שונות.",
      say="נשלול את המסקנה ונעביר אותה להנחה: אם אֵיי שונה מבִּי, אז קבוצות החזקה שונות.", do=show("a-1")),
    P("אם הקבוצות שונות, אחת מהן אינה מוכלת בשנייה. נניח ש-$A$ לא מוכלת ב-$B$. המקרה השני סימטרי.",
      say="אם הקבוצות שונות, אחת מהן אינה מוכלת בשנייה. נניח שאֵיי לא מוכלת בבִּי. המקרה השני סימטרי.", do=show("a-2")),
    P("אז יש איבר $x$ ב-$A$ שאינו ב-$B$.", do=show("a-3"),
      say="אז יש איבר איקס באֵיי שאינו בבִּי."),
    P("הקבוצה שאיברה היחיד הוא $x$ מוכלת ב-$A$, ולכן היא איבר של קבוצת החזקה של $A$.", do=show("a-4"),
      say="הקבוצה שאיברה היחיד הוא איקס מוכלת באֵיי, ולכן היא איבר של קבוצת החזקה של אֵיי."),
    P("אבל היא לא מוכלת ב-$B$, כי $x$ לא ב-$B$. לכן היא לא איבר של קבוצת החזקה של $B$.", do=show("a-5"),
      say="אבל היא לא מוכלת בבִּי, כי איקס לא בבִּי. לכן היא לא איבר של קבוצת החזקה של בִּי."),
    P("יש איבר אחד שמבדיל בין קבוצות החזקה, ולכן הן שונות. הקונטרה-פוזיטיב הוכח, ואיתו הטענה.", do=show("a-6"),
      hold=0.4),
], stage='<div class="st-col" style="width:100%">' + EX1 + '</div>',
   panel=st.card("e-c1", "rule", "🔑 איבר שמעיד: $\\{x\\}$ עם $x\\in A-B$")
         + st.card("e-c2", "plain", "אי-הכלה נותנת איבר, והאיבר שובר את ההכלה האחרת"))
e1.panel = e1.panel.replace('class="card rule h"', 'class="card rule"').replace('class="card plain h"', 'class="card plain"')

e2 = Scene("e2", "דוגמה: שלילת ״וגם״", [
    P("דוגמה שנייה: אם $A$ מוכלת ב-$B$ וגם ב-$C$, אז $A$ מוכלת בחיתוך שלהן.",
      say="דוגמה שנייה: אם אֵיי מוכלת בבִּי וגם בסִי, אז אֵיי מוכלת בחיתוך שלהן.", do=show("b-0")),
    P("בקונטרה-פוזיטיב שוללים את המסקנה. אבל ההנחה הייתה ״וגם״, ולכן שלילתה היא ״או״.",
      do=show("b-1")),
    P("נניח ש-$A$ לא מוכלת בחיתוך. אז יש איבר $x$ ב-$A$ שאינו בחיתוך.", do=show("b-2"),
      say="נניח שאֵיי לא מוכלת בחיתוך. אז יש איבר איקס באֵיי שאינו בחיתוך."),
    P("ואיבר שאינו בחיתוך אינו באחת הקבוצות, או אינו בשנייה.", do=show("b-3")),
    P("אם הוא לא ב-$B$, הוא מעיד ש-$A$ לא מוכלת ב-$B$.", do=show("b-4"),
      say="אם הוא לא בבִּי, הוא מעיד שאֵיי לא מוכלת בבִּי."),
    P("ואם הוא לא ב-$C$, הוא מעיד ש-$A$ לא מוכלת ב-$C$.", do=show("b-5"),
      say="ואם הוא לא בסִי, הוא מעיד שאֵיי לא מוכלת בסִי."),
    P("בשני המקרים מתקיים אחד משני התנאים, וזה בדיוק ״או״.", do=show("b-6"), hold=0.4),
], stage='<div class="st-col" style="width:100%">' + EX2 + '</div>',
   panel=st.card("e2-c1", "rule", "🔑 שלילת ״וגם״ = ״או״")
         + st.card("e2-c2", "plain", "מקרים: הוכחה בשני מקרים"))
e2.panel = e2.panel.replace('class="card rule h"', 'class="card rule"').replace('class="card plain h"', 'class="card plain"')

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: לנסח קונטרה-פוזיטיב ולהוכיח. הטענה: אם החיתוך של $A$ ו-$B$ מוכל ב-$C$, אז $A-C$ מוכל ב-$A-B$.",
      say="שאלה בסגנון מבחן: לנסח קונטרה-פוזיטיב ולהוכיח. הטענה: אם החיתוך של אֵיי ובִּי מוכל בסִי, אז אֵיי פחות סִי מוכל באֵיי פחות בִּי."),
    P("ההנחה היא ״חיתוך מוכל ב-$C$״, והמסקנה ״$A-C$ מוכל ב-$A-B$״. שוללים את המסקנה, והיא הופכת להנחה.", do=show("m-0")),
    P("הקונטרה-פוזיטיב: אם $A-C$ לא מוכל ב-$A-B$, אז החיתוך לא מוכל ב-$C$. התנאי ״לא ריקות״ נשאר כמו שהוא.",
      do=show("m-1", "x-t1"),
      say="הקונטרה-פוזיטיב: אם אֵיי פחות סִי לא מוכל באֵיי פחות בִּי, אז החיתוך של אֵיי ובִּי לא מוכל בסִי. התנאי לא ריקות נשאר כמו שהוא."),
    P("עכשיו מוכיחים אותו. אי-הכלה נותנת איבר: $x$ ב-$A-C$ שאינו ב-$A-B$.", do=show("m-2"),
      say="עכשיו מוכיחים אותו. אי-הכלה נותנת איבר: איקס באֵיי פחות סִי, שאינו באֵיי פחות בִּי."),
    P("מההשתייכות ל-$A-C$: $x$ ב-$A$ ולא ב-$C$.", do=show("m-3"),
      say="מההשתייכות לאֵיי פחות סִי: איקס באֵיי ולא בסִי."),
    P("ו-$x$ אינו ב-$A-B$: או שהוא לא ב-$A$, או שהוא ב-$B$. אבל הוא ב-$A$, ולכן הוא ב-$B$.", do=show("m-4"),
      say="ואיקס אינו באֵיי פחות בִּי: או שהוא לא באֵיי, או שהוא בבִּי. אבל הוא באֵיי, ולכן הוא בבִּי."),
    P("אז $x$ בחיתוך, ולא ב-$C$. זה בדיוק ההוכחה שהחיתוך לא מוכל ב-$C$.", do=show("m-5", "m-6"),
      say="אז איקס בחיתוך של אֵיי ובִּי, ולא בסִי. זה בדיוק ההוכחה שהחיתוך לא מוכל בסִי."),
    P("המלכודת: לכתוב את הקונטרה-פוזיטיב ולעצור. צריך גם להוכיח אותו.", do=show("x-t2"), hold=0.3),
    P("ומלכודת שנייה: להחליף בין ההנחה למסקנה בלי לשלול. זה ״ההפוך״, ולא קונטרה-פוזיטיב, ובדרך כלל הוא אפילו לא נכון.",
      say="ומלכודת שנייה: להחליף בין ההנחה למסקנה בלי לשלול. זה ההפוך, ולא קונטרה-פוזיטיב, ובדרך כלל הוא אפילו לא נכון.",
      do=show("x-t3"), hold=0.4),
], stage='<div class="st-col" style="width:100%">' + EXL + '</div>',
   panel=STEM + st.card("x-t1", "trap", "⚠️ ״לא ריקות״ נשאר")
         + st.card("x-t2", "trap", "⚠️ לנסח <b>וגם</b> להוכיח")
         + st.card("x-t3", "trap", "⚠️ החלפה בלי שלילה: לא קונטרה-פוזיטיב"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: הקונטרה-פוזיטיב של ״אם $p$ אז $q$״ הוא ״אם לא $q$ אז לא $p$״.", do=show("r-1")),
    P("אי-הכלה נותנת איבר מפורש, ובעזרתו מראים שההכלה האחרת נשברת.", do=show("r-2")),
    P("שלילת ״וגם״ היא ״או״ ושלילת ״או״ היא ״וגם״, ותנאים קבועים לא נשללים.", do=show("r-3")),
    P("ולא מספיק לנסח: צריך גם להוכיח. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage='<div class="st-col"><div class="st-big">$\\neg q\\Rightarrow\\neg p$</div></div>',
   panel=st.card("r-1", "rule", "🔑 $p\\Rightarrow q\\ \\equiv\\ \\neg q\\Rightarrow\\neg p$")
         + st.card("r-2", "rule", "🔑 $X\\not\\subseteq Y$ = איבר מפורש")
         + st.card("r-3", "plain", "שלילה: ״וגם״ $\\leftrightarrow$ ״או״")
         + st.card("r-4", "trap", "⚠️ מנסחים <b>ומוכיחים</b>"))

VIDEO = Video("S07", "sets", "קונטרה-פוזיטיב בטענות על קבוצות", [title, idea, e1, e2, exam, recap], bank={})
