# -*- coding: utf-8 -*-
"""C01 · שוויון עוצמות: התאמה חח״ע ועל — video script (build: tools/video/vid.py C01).

Source: courses/cardinality/C01.js (lesson + goal). Exam anchor: 23A-A-Q3b (|P(A∩B)| + |P(A×B)| for A = {2^m 9^n},
B = {5^m 9^n}, m,n in 0..9), an open computation question that no guided quiz uses (the C01 quiz item 25A-B-Q2b is a
different question with the same method; its sets, 5^n·7^m and the union B∪C, are not touched here).
Not used on purpose: the quiz functions n+1, 2n+1, n²+1 (N -> N*), 5x+2 / 7x / 2x+5 (0,1)->(2,7), the sets {1,2,3}x{1,2},
the general formula a+(b-a)x (it answers C01-Q2 and C04-Q2 by plug-in: only one concrete interval is stretched), the
cardinality statements about proper infinite subsets in words of the quiz, {3,6,9,...} (C02), P(A×B) vs P(A)×P(B) (boss).
Worked examples (new): the squares {n²} against N (a proper subset of equal cardinality); f(n)=2n on N, injective but
not onto N; (0,1) -> (1,4) with f(x)=1+3x; |A|=4, |B|=3: |P(A)×B| and |P(A×B)|.
Every number below is computed or asserted.
"""
from fractions import Fraction
from itertools import product
from sympy import factorint
from vid import P, Scene, Video, show, hide
import stage as st
import w_cardinality as w

# ---------------------------------------------------------------- numbers (verified)
# squares against N: f(n)=n^2 is injective on N and its image is exactly the set of perfect squares
N = range(0, 400)
assert len({n * n for n in N}) == len(N)
assert {n * n for n in N if n * n < 400} == {k for k in range(400) if int(k ** 0.5) ** 2 == k}
SQ = [n * n for n in range(5)]
assert SQ == [0, 1, 4, 9, 16]

# f(n)=2n: injective, the odd numbers are missed (not onto N), onto the evens
assert len({2 * n for n in N}) == len(N)
assert {k for k in range(0, 9)} - {2 * n for n in N} == {1, 3, 5, 7}
assert {2 * n for n in range(0, 100)} == set(range(0, 200, 2))

# (0,1) -> (1,4), f(x)=1+3x: strictly increasing, its inverse (y-1)/3 lands in (0,1) exactly for y in (1,4)
f = lambda x: 1 + 3 * Fraction(x)
SAMP = [Fraction(1, 5), Fraction(1, 2), Fraction(4, 5)]
assert [f(x) for x in SAMP] == [Fraction(8, 5), Fraction(5, 2), Fraction(17, 5)]
assert all(1 < f(Fraction(k, 1000)) < 4 for k in range(1, 1000))
assert all(0 < (y - 1) / 3 < 1 for y in (Fraction(k, 100) for k in range(101, 400)))
assert all((f(x) - 1) / 3 == x for x in (Fraction(k, 97) for k in range(1, 97)))

# finite sizes: |A|=4, |B|=3
a_n, b_n = 4, 3
assert a_n * b_n == 12 and 2 ** a_n == 16 and 2 ** a_n * b_n == 48 and 2 ** (a_n * b_n) == 4096

# exam 23A-A-Q3b, brute force: A = {2^m 9^n}, B = {5^m 9^n}, m,n in 0..9
A = {2 ** m * 9 ** n for m, n in product(range(10), repeat=2)}
B = {5 ** m * 9 ** n for m, n in product(range(10), repeat=2)}
assert len(A) == 100 and len(B) == 100                       # distinct pairs give distinct numbers
assert A & B == {9 ** n for n in range(10)} and len(A & B) == 10
assert len(A) * len(B) == 10000
ANSWER = (2 ** 10, 10000)                                    # 2^10 + 2^10000, the answer as in the bank
assert all(factorint(2 ** m * 9 ** n) == {**({2: m} if m else {}), **({3: 2 * n} if n else {})}
           for m, n in product(range(10), repeat=2))          # unique factorization: (m, n) can be read back

# ---------------------------------------------------------------- figures
MATCH_SQ = w.match("m1", [str(n) for n in range(5)] + ["⋯"], [str(s) for s in SQ] + ["⋯"],
                   [(i, i) for i in range(5)], "ℕ", "הריבועים")
MATCH_2N = w.match("m2", [str(n) for n in range(5)] + ["⋯"], [str(k) for k in range(9)] + ["⋯"],
                   [(i, 2 * i) for i in range(5)], "ℕ", "ℕ")

STRETCH = w.stretch("sx", 1, 4, SAMP)

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד מתי לשתי קבוצות יש אותה עוצמה, גם כשהן אינסופיות."),
    P("נראה שההגדרה היא פונקציה אחת, חד חד ערכית ועל, ושבעזרתה אפשר להשוות אפילו אינסופיים."),
    P("נחשב עוצמות של קבוצות סופיות מורכבות, ובסוף נפתור שאלה אמיתית ממבחן.", hold=0.4),
], stage='<div class="kicker">C01 · עוצמות</div><h1>שוויון עוצמות: התאמה חח״ע ועל</h1>'
         '<p>איך משווים בין קבוצות, גם כשאי אפשר לספור את האיברים שלהן.</p>', layout="title")

idea = Scene("idea", "ההגדרה", [
    P("בקבוצה סופית אפשר פשוט לספור. אבל איך משווים בין שתי קבוצות אינסופיות?", do=show("i-c0")),
    P("ההגדרה: לשתי קבוצות יש אותה עוצמה אם אפשר לזווג את האיברים, כל איבר עם איבר אחד, בלי שאיש יישאר לבד.",
      do=show("i-c1")),
    P("במילים מדויקות: לקבוצות $A$ ו-$B$ אותה עוצמה אם קיימת פונקציה חח״ע ועל מ-$A$ אל $B$.",
      say="במילים מדויקות: לקבוצות אֵיי ובִּי אותה עוצמה, אם קיימת פונקציה חד חד ערכית ועל, מאֵיי אל בִּי."),
    P("חח״ע אומר ששני איברים שונים לא מגיעים לאותו בן זוג.", do=show("i-c2")),
    P("ועל אומר שכל איבר של $B$ הוא בן זוג של מישהו, כלומר אין איבר שנשאר בלי מקור.", do=show("i-c3"),
      say="ועל אומר שכל איבר של בִּי הוא בן זוג של מישהו, כלומר אין איבר שנשאר בלי מקור."),
    P("נבדוק על דוגמה: הטבעיים, מול הריבועים המושלמים: אפס, אחת, ארבע, תשע, שש עשרה, וכן הלאה."),
    P("הריבועים הם רק חלק מהטבעיים. ובכל זאת נזווג כל טבעי $n$ עם הריבוע שלו.",
      say="הריבועים הם רק חלק מהטבעיים. ובכל זאת נזווג כל טבעי אֶן עם הריבוע שלו.",
      do=show("m1-a0", "m1-a1")),
    P("הפונקציה היא $f(n)=n^2$. אפס הולך לאפס, אחת לאחת, שתיים לארבע, שלוש לתשע, וארבע לשש עשרה.",
      do=show("m1-a2", "m1-a3", "m1-a4", "i-f")),
    P("היא חח״ע: אם $n_1^2=n_2^2$ אז $n_1=n_2$, כי שני המספרים אי-שליליים.",
      say="היא חד חד ערכית: אם אֶן אחת בריבוע שווה לאֶן שתיים בריבוע, אז אֶן אחת שווה לאֶן שתיים, כי שני המספרים אי-שליליים.",
      do=show("i-d1")),
    P("והיא על: כל ריבוע מושלם הוא, מההגדרה שלו, $n^2$ עבור $n$ כלשהו.",
      say="והיא על: כל ריבוע מושלם הוא, מההגדרה שלו, אֶן בריבוע עבור אֶן כלשהו.", do=show("i-d2")),
    P("מסקנה: לטבעיים ולריבועים יש אותה עוצמה, אף שהריבועים הם רק חלק מהטבעיים.", do=show("i-c4"), hold=0.4),
], stage=f'<div class="cd-stack" style="gap:30px">{MATCH_SQ}'
         '<div id="i-f" class="cd-big h">$f(n)=n^2$</div>'
         '<div class="cd-row"><div id="i-d1" class="cd-chip ok h">חח״ע ✓</div>'
         '<div id="i-d2" class="cd-chip ok h">על ✓</div></div></div>',
   panel=st.card("i-c0", "plain", "קבוצות אינסופיות: אי אפשר <b>לספור</b>")
         + st.card("i-c1", "rule", "🔑 $|A|=|B|$ אם יש $f:A\\to B$ <b>חח״ע ועל</b>")
         + st.card("i-c2", "plain", "<b>חח״ע</b>: איברים שונים, תמונות שונות")
         + st.card("i-c3", "plain", "<b>על</b>: לכל איבר של $B$ יש מקור")
         + st.card("i-c4", "ex", "$|\\mathbb{N}|=|\\{n^2\\}|$ אף שזו תת-קבוצה"))

both = Scene("both", "שני התנאים", [
    P("עכשיו פונקציה אחרת: $f(n)=2n$, מהטבעיים אל הטבעיים.",
      say="עכשיו פונקציה אחרת: אֶף של אֶן שווה שתיים אֶן, מהטבעיים אל הטבעיים.",
      do=show("m2-a0", "m2-a1", "m2-a2", "m2-a3", "m2-a4")),
    P("היא חח״ע: שני טבעיים שונים נותנים שני מספרים זוגיים שונים.", do=show("b-d1")),
    P("אבל היא לא על: לאחת, לשלוש, לחמש ולשבע אין שום מקור.", do=show("m2-nb1", "m2-nb3", "m2-nb5", "m2-nb7", "b-d2")),
    P("לכן היא לא מראה ש-$\\mathbb{N}$ שווה בעוצמה לעצמה.",
      say="לכן היא לא מראה שהטבעיים שווים בעוצמה לעצמם.", do=show("b-t1")),
    P("ואם נשנה את הטווח לזוגיים בלבד, אותה נוסחה כבר מכסה את כולם: היא על.", do=show("b-c1")),
    P("המלכודת: הנוסחה לא מספיקה. צריך לבדוק חח״ע, ועל, ביחס לקבוצה שמתאימים אליה.", do=show("b-t2")),
    P("ומה אם יש רק פונקציה חח״ע מ-$A$ ל-$B$? אז אומרים ש-$|A|\\le|B|$.",
      say="ומה אם יש רק פונקציה חד חד ערכית מאֵיי לבִּי? אז אומרים שעוצמת אֵיי קטנה או שווה לעוצמת בִּי.",
      do=show("b-c2")),
    P("למשל, אם $A$ מוכלת ב-$B$, הפונקציה $f(x)=x$ היא חח״ע, ולכן $|A|\\le|B|$.",
      say="למשל, אם אֵיי מוכלת בִּי, הפונקציה אֶף של אִקְס שווה אִקְס היא חד חד ערכית, ולכן עוצמת אֵיי קטנה או שווה לעוצמת בִּי.",
      do=show("b-c3"), hold=0.4),
], stage=f'<div class="cd-stack" style="gap:34px">{MATCH_2N}'
         '<div class="cd-row"><div id="b-d1" class="cd-chip ok h">חח״ע ✓</div>'
         '<div id="b-d2" class="cd-chip bad h">על ✗</div></div></div>',
   panel=st.card("b-t1", "trap", "⚠️ חח״ע <b>בלי</b> על: אין שוויון")
         + st.card("b-c1", "plain", "אותה נוסחה אל הזוגיים: <b>על</b>")
         + st.card("b-t2", "trap", "⚠️ שני התנאים, אל הקבוצה הנכונה")
         + st.card("b-c2", "rule", "🔑 חח״ע $A\\to B$ נותנת $|A|\\le|B|$")
         + st.card("b-c3", "plain", "$A\\subseteq B$: הזהות חח״ע"))

lines = Scene("lines", "קטעים", [
    P("עכשיו קבוצות של מספרים ממשיים: הקטע הפתוח מאפס עד אחת, והקטע הפתוח מאחת עד ארבע.", do=show("l-c1")),
    P("הקטע השני ארוך פי שלושה. ובכל זאת נראה שיש להם אותה עוצמה.", do=show("l-c2")),
    P("הפונקציה $f(x)=1+3x$ מותחת את הקטע פי שלושה, ואז מזיזה אותו ימינה, כך שהוא מתחיל באחת.",
      say="הפונקציה אֶף של אִקְס, שווה אחת ועוד שלוש אִקְס, מותחת את הקטע פי שלושה, ואז מזיזה אותו ימינה, כך שהוא מתחיל באחת.",
      do=show("sx-s0", "sx-s0a", "sx-s0b", "sx-s1", "sx-s1a", "sx-s1b", "sx-s2", "sx-s2a", "sx-s2b", "l-f")),
    P("היא חח״ע: אם $1+3x_1=1+3x_2$ אז $x_1=x_2$.",
      say="היא חד חד ערכית: אם אחת ועוד שלוש אִקְס אחת, שווה לאחת ועוד שלוש אִקְס שתיים, אז אִקְס אחת שווה לאִקְס שתיים.",
      do=show("l-d1")),
    P("והיא על: לכל $y$ בין אחת לארבע, המקור הוא $\\frac{y-1}{3}$, והוא בין אפס לאחת.",
      say="והיא על: לכל וַואי בין אחת לארבע, המקור הוא וַואי פחות אחת, חלקי שלוש. והוא בין אפס לאחת.",
      do=show("l-d2")),
    P("שימו לב שהקצוות פתוחים בשני הקטעים, ולכן שום נקודה לא נופלת מחוץ לקטע.", do=show("l-t")),
    P("כל שני קטעים פתוחים אפשר להתאים כך, ולכן לכולם אותה עוצמה.", do=show("l-c3"), hold=0.4),
], stage=f'<div class="cd-stack" style="gap:28px">{STRETCH}'
         '<div id="l-f" class="cd-big h">$f(x)=1+3x$</div>'
         '<div class="cd-row"><div id="l-d1" class="cd-chip ok h">חח״ע ✓</div>'
         '<div id="l-d2" class="cd-chip ok h">על ✓</div></div></div>',
   panel=st.card("l-c1", "plain", "$(0,1)$ ו-$(1,4)$")
         + st.card("l-c2", "plain", "אורך שונה, <b>אותה עוצמה</b>")
         + st.card("l-t", "trap", "⚠️ שני הקצוות פתוחים")
         + st.card("l-c3", "rule", "🔑 כל שני קטעים פתוחים: אותה עוצמה"))

# ---- finite sets
FIN = ('<div class="cd-stack" style="gap:24px">'
       '<div class="cd-row"><div id="f-A" class="cd-chip h">$|A|=4$</div><div id="f-B" class="cd-chip h">$|B|=3$</div></div>'
       '<div id="f-1" class="cd-big h">$|A\\times B|=4\\cdot3=12$</div>'
       '<div id="f-2" class="cd-big h">$|P(A)|=2^4=16$</div>'
       '<div id="f-3" class="cd-big h">$|P(A)\\times B|=16\\cdot3=48$</div>'
       '<div id="f-4" class="cd-big h">$|P(A\\times B)|=2^{12}=4096$</div></div>')
finite = Scene("finite", "קבוצות סופיות", [
    P("הראשון: במכפלה קרטזית לוקחים כל איבר של $A$ עם כל איבר של $B$, ולכן $|A\\times B|=|A|\\cdot|B|$.",
      say="הראשון: במכפלה קרטזית לוקחים כל איבר של אֵיי עם כל איבר של בִּי, ולכן עוצמת אֵיי כפול בִּי היא עוצמת אֵיי כפול עוצמת בִּי.",
      do=show("f-c0", "f-c1")),
    P("השני: לכל איבר יש שתי אפשרויות, להיכנס לתת-קבוצה או לא. לכן $|P(A)|=2^{|A|}$.",
      say="השני: לכל איבר יש שתי אפשרויות, להיכנס לתת-קבוצה או לא. לכן עוצמת קבוצת החזקה של אֵיי היא שתיים בחזקת עוצמת אֵיי.",
      do=show("f-c2")),
    P("נניח ש-$A$ בת ארבעה איברים ו-$B$ בת שלושה.",
      say="נניח שאֵיי בת ארבעה איברים וּבִּי בת שלושה.", do=show("f-A", "f-B")),
    P("במכפלה $A\\times B$ יש ארבע כפול שלוש, שנים עשר איברים.",
      say="במכפלה אֵיי כפול בִּי יש ארבע כפול שלוש, שנים עשר איברים.", do=show("f-1")),
    P("בקבוצת החזקה של $A$ יש שתיים בחזקת ארבע, כלומר שש עשרה תת-קבוצות.",
      say="בקבוצת החזקה של אֵיי יש שתיים בחזקת ארבע, כלומר שש עשרה תת-קבוצות.", do=show("f-2")),
    P("עכשיו נחשב $P(A)\\times B$: שש עשרה כפול שלוש, ארבעים ושמונה.",
      say="עכשיו נחשב קבוצת החזקה של אֵיי, כפול בִּי: שש עשרה כפול שלוש, ארבעים ושמונה.", do=show("f-3")),
    P("ולעומת זאת $P(A\\times B)$: קודם המכפלה, שנים עשר איברים, ואז שתיים בחזקת שנים עשר, ארבעת אלפים תשעים ושש.",
      say="ולעומת זאת קבוצת החזקה של אֵיי כפול בִּי: קודם המכפלה, שנים עשר איברים, ואז שתיים בחזקת שנים עשר, ארבעת אלפים תשעים ושש.",
      do=show("f-4", "f-t"), hold=0.4),
], stage=FIN,
   panel=st.card("f-c0", "plain", "סופית: <b>מספר האיברים</b>")
         + st.card("f-c1", "rule", "🔑 $|A\\times B|=|A|\\cdot|B|$")
         + st.card("f-c2", "rule", "🔑 $|P(A)|=2^{|A|}$")
         + st.card("f-t", "trap", "⚠️ $P(A)\\times B$ אינה $P(A\\times B)$"))

# ---- the exam question
EX = ('<div class="cd-stack" style="gap:20px">'
      '<div id="e-1" class="cd-big h" style="font-size:38px">$|A|=10\\cdot10=100,\\quad|B|=100$</div>'
      '<div id="e-2" class="cd-big h" style="font-size:38px">$|A\\times B|=100\\cdot100=10000$</div>'
      '<div id="e-3" class="cd-big h" style="font-size:38px">$2^m9^n=5^k9^l\\ \\Rightarrow\\ m=k=0,\\ n=l$</div>'
      '<div id="e-4" class="cd-big h" style="font-size:38px">$A\\cap B=\\{9^0,9^1,\\dots,9^9\\},\\ |A\\cap B|=10$</div>'
      '<div id="e-5" class="cd-big h" style="font-size:42px;color:var(--brand)">$2^{10}+2^{10000}$</div></div>')
STEM = ('<div class="qstem"><span class="qid">23A-A-Q3b</span>'
        '$A=\\{2^m9^n\\}$ ו-$B=\\{5^m9^n\\}$, כאשר $m,n\\in\\{0,\\dots,9\\}$. חשבו את '
        '<span class="nobr">$|P(A\\cap B)|+|P(A\\times B)|$</span>.</div>')
exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן. $A$ היא קבוצת המספרים מהצורה $2^m9^n$, ו-$B$ מהצורה $5^m9^n$, כש-$m$ ו-$n$ בין אפס לתשע.",
      say="שאלה ממבחן. אֵיי היא קבוצת המספרים מהצורה שתיים בחזקת אֶם, כפול תשע בחזקת אֶן. וּבִּי מהצורה חמש בחזקת אֶם, כפול תשע בחזקת אֶן. כשאֶם ואֶן בין אפס לתשע."),
    P("צריך לחשב את $|P(A\\cap B)|+|P(A\\times B)|$.",
      say="צריך לחשב את עוצמת קבוצת החזקה של החיתוך, ועוד עוצמת קבוצת החזקה של המכפלה הקרטזית."),
    P("נתחיל בגודל של $A$. כל זוג $(m,n)$ נותן מספר, וזוגות שונים נותנים מספרים שונים, לפי יחידות הפירוק לראשוניים.",
      say="נתחיל בגודל של אֵיי. כל זוג אֶם ואֶן נותן מספר, וזוגות שונים נותנים מספרים שונים, לפי יחידות הפירוק לראשוניים.",
      do=show("e-1")),
    P("לכן ב-$A$ יש עשר כפול עשר, מאה איברים. וכך גם ב-$B$.",
      say="לכן באֵיי יש עשר כפול עשר, מאה איברים. וכך גם בבִּי."),
    P("במכפלה הקרטזית יש מאה כפול מאה, עשרת אלפים זוגות.", do=show("e-2")),
    P("עכשיו החיתוך. מספר בשתי הקבוצות הוא $2^m9^n$ וגם $5^k9^l$.",
      say="עכשיו החיתוך. מספר בשתי הקבוצות הוא שתיים בחזקת אֶם כפול תשע בחזקת אֶן, וגם חמש בחזקת קֵיי כפול תשע בחזקת אֶל.",
      do=show("e-3")),
    P("הפירוקים לראשוניים זהים: בצד אחד אין שתיים, ובצד השני אין חמש. לכן $m=k=0$, ונשארות חזקות של תשע.",
      say="הפירוקים לראשוניים צריכים להיות זהים: בצד אחד אין כלל שתיים, ובצד השני אין כלל חמש. לכן אֶם וקֵיי שווים אפס, ונשארות רק חזקות של תשע."),
    P("כל חזקה $9^n$ עם $n$ בין אפס לתשע נמצאת בשתי הקבוצות. החיתוך הוא עשרה איברים.",
      say="כל חזקה של תשע, עם אֶן בין אפס לתשע, נמצאת בשתי הקבוצות. החיתוך הוא עשרה איברים.",
      do=show("e-4", "x-t1")),
    P("לכן $|P(A\\cap B)|$ הוא שתיים בחזקת עשר, ו-$|P(A\\times B)|$ הוא שתיים בחזקת עשרת אלפים.",
      say="לכן עוצמת קבוצת החזקה של החיתוך היא שתיים בחזקת עשר, ועוצמת קבוצת החזקה של המכפלה היא שתיים בחזקת עשרת אלפים.",
      do=show("e-5")),
    P("התשובה היא הסכום: שתיים בחזקת עשר, ועוד שתיים בחזקת עשרת אלפים. אין צורך לחשב אותם.", do=show("x-t2"),
      hold=0.5),
], stage=EX, panel=STEM
        + st.card("x-t1", "trap", "⚠️ החיתוך אינו $\\{1\\}$: כל $9^n$ משותף")
        + st.card("x-t2", "trap", "⚠️ סכום, לא מכפלה"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: לשתי קבוצות יש אותה עוצמה אם יש פונקציה אחת מ-$A$ ל-$B$ שהיא חח״ע וגם על.",
      say="לסיכום: לשתי קבוצות יש אותה עוצמה אם יש פונקציה אחת מאֵיי לבִּי שהיא חד חד ערכית וגם על.", do=show("r-1")),
    P("בקבוצות אינסופיות תת-קבוצה יכולה להיות שווה בעוצמתה לקבוצה כולה, כמו הריבועים בתוך הטבעיים.", do=show("r-2")),
    P("פונקציה חח״ע בלבד נותנת רק קטן או שווה. וכל שני קטעים פתוחים שווים בעוצמה.", do=show("r-3")),
    P("בקבוצות סופיות: מכפלה היא כפל, וקבוצת חזקה היא שתיים בחזקת העוצמה. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="cd-stack"><div class="cd-big">$|A|=|B|\\iff\\exists f:A\\to B$ חח״ע ועל</div></div>',
   panel=st.card("r-1", "rule", "🔑 שוויון עוצמה: חח״ע <b>וגם</b> על")
         + st.card("r-2", "plain", "תת-קבוצה אינסופית: אפשר <b>אותה עוצמה</b>")
         + st.card("r-3", "plain", "חח״ע בלבד: $\\le$. קטעים פתוחים: שווים")
         + st.card("r-4", "rule", "🔑 $|A\\times B|=|A||B|$, $|P(A)|=2^{|A|}$"))

VIDEO = Video("C01", "cardinality", "שוויון עוצמות: התאמה חח״ע ועל",
              [title, idea, both, lines, finite, exam, recap], bank={"23A-A-Q3b": None})
