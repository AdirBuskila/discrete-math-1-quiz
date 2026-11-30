# -*- coding: utf-8 -*-
"""S08 · בוס: שאלות מבחן אמיתיות — video script (build: tools/video/vid.py S08). Boss walkthrough of three exam parts.

Source: courses/sets/C08.js (boss: true; goal: sizes, counting subsets, identities, contrapositive). The six boss items
(22A-A-Q2b, 22A-A-Q4b, 22A-B-Q4b, 22A-B-Q2c, 25A-B-Q4c, 19A-B-Q2d) and every C01-C07 quiz item are never solved here.
Exam anchors: (1) 19A-A-Q2b (A={3^n5^n7^m}, B={3^n5^m7^m}, n,m in 0..99: A∩B={3^n5^n7^n}, so 100 elements and |P(A∩B)|=2^100),
an open question no guided quiz uses (bank={"19A-A-Q2b": None}); the bank solution is right (asserted on real integers);
(2) original בסגנון מבחן: subsets of {1..12} containing at least one prime (2^12 - 2^7 = 3968; the exam versions of this
topic are the boss twins 22A-A-Q8b / 22A-B-Q8b / 23A-B-Q4c); (3) original בסגנון מבחן: prove A∩(B∪C) ⊆ B∪(A∩C) by cases
and decide whether equality holds (it does not: A=C={2}, B={1}). Every size, count and inclusion is computed below.
"""
import itertools
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_sets as w

# ---------------------------------------------------------------- numbers (verified)
# part 1 (19A-A-Q2b), on real integers
Q = BANK["19A-A-Q2b"]
assert "2^{100}" in Q["solution"] and "99" in Q["question"]
R = range(100)
A1 = {3 ** n * 5 ** n * 7 ** m for n in R for m in R}
B1 = {3 ** n * 5 ** m * 7 ** m for n in R for m in R}
I1 = A1 & B1
assert len(A1) == len(B1) == 10 ** 4
assert I1 == {3 ** n * 5 ** n * 7 ** n for n in R} and len(I1) == 100
assert 2 ** len(I1) == 2 ** 100 != 100 ** 2
# part 2 (original)
primes = [p for p in range(2, 13) if all(p % d for d in range(2, p))]
assert primes == [2, 3, 5, 7, 11]
tot = sum(1 for m in range(2 ** 12) if any(m >> (p - 1) & 1 for p in primes))
assert tot == 2 ** 12 - 2 ** 7 == 3968
assert sum(1 for m in range(2 ** 12) if not any(m >> (p - 1) & 1 for p in primes)) == 128
assert 1 not in primes
# part 3 (original)
SUB = [set(c) for k in range(4) for c in itertools.combinations([1, 2, 3], k)]
for X in SUB:
    for Y in SUB:
        for Z in SUB:
            assert X & (Y | Z) <= Y | (X & Z)
Ax, Bx, Cx = {2}, {1}, {2}
assert Ax & (Bx | Cx) == {2} and Bx | (Ax & Cx) == {1, 2} and Ax & (Bx | Cx) != Bx | (Ax & Cx)
assert any(Y | (X & Z) != X & (Y | Z) for X in SUB for Y in SUB for Z in SUB)

# ---------------------------------------------------------------- figures
L1 = w.lines("a", [
    ("איבר כללי: $x=3^{\\alpha}\\cdot5^{\\beta}\\cdot7^{\\gamma}$", None),
    ("$x\\in A\\iff\\alpha=\\beta$", None),
    ("$x\\in B\\iff\\beta=\\gamma$", None),
    ("$x\\in A\\cap B\\iff\\alpha=\\beta=\\gamma$", None),
    ("$A\\cap B=\\{3^n5^n7^n\\mid n\\in\\{0,\\dots,99\\}\\}$", None),
    ("$|A\\cap B|=100,\\quad |P(A\\cap B)|=2^{100}$", None)], cls="small")
N12 = [str(i) for i in range(1, 13)]
k2 = ["forb" if i in primes else "free" for i in range(1, 13)]
T2 = w.tiles("t", N12, k2, caps=["ראשוני" if i in primes else "×2" for i in range(1, 13)])
ids = lambda kinds, which: [f"t-{c}{i}" for i, k in enumerate(kinds) if k == which for c in "kb"]
L3 = w.lines("p", [
    ("יהי $x\\in A\\cap(B\\cup C)$", None),
    ("אז $x\\in A$ וגם ($x\\in B$ או $x\\in C$)", None),
    ("מקרה א: $x\\in B$, ולכן $x\\in B\\cup(A\\cap C)$", None),
    ("מקרה ב: $x\\in C$, ועם $x\\in A$ מקבלים $x\\in A\\cap C$", None),
    ("בשני המקרים $x\\in B\\cup(A\\cap C)$ ∎", None),
    ("שוויון? $A=C=\\{2\\},\\ B=\\{1\\}$: שמאל $\\{2\\}$, ימין $\\{1,2\\}$", None)], cls="small")
BOSS = w.lines("i", [("גדלים: $|A\\times B|,\\ |P(A)|,\\ |A\\cup B|$", None), ("ספירת תתי-קבוצות: חובה, אסור, חופשי", None),
                     ("זהויות: מרדף איברים, ושתי הכלות", None), ("קונטרה-פוזיטיב: אי-הכלה נותנת איבר", None)])
STEM1 = ('<div class="qstem"><span class="qid">19A-A-Q2b</span>$A=\\{3^n5^n7^m\\}$ ו-$B=\\{3^n5^m7^m\\}$, כש-$n,m\\in\\{0,\\dots,99\\}$. '
         'מצאו את $A\\cap B$ וחשבו את $|P(A\\cap B)|$.</div>')
STEM2 = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>כמה תתי-קבוצות של $\\{1,\\dots,12\\}$ מכילות <b>לפחות</b> '
         'מספר ראשוני אחד?</div>')
STEM3 = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>הוכיחו <span class="nobr">$A\\cap(B\\cup C)\\subseteq B\\cup(A\\cap C)$</span>. '
         'האם מתקיים שוויון?</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נעבור על שלוש שאלות מבחן שמסכמות את כל מה שלמדנו על קבוצות."),
    P("נפתור גדלים של קבוצות של חזקות ראשוניים, ספירה של תתי-קבוצות, והוכחה בדרך של איברים."),
    P("בכל שאלה נעצור על המלכודת שלה.", hold=0.4),
], stage='<div class="kicker">S08 · קבוצות וקבוצת חזקה</div><h1>בוס: שאלות מבחן אמיתיות</h1>'
         '<p>גדלים, ספירה והוכחה: שלוש שאלות, ומלכודת אחת בכל אחת.</p>', layout="title")

intro = Scene("intro", "מה בודקים", [
    P("שאלות הקבוצות במבחן שייכות בדרך כלל לארבעה סוגים.", do=show("i-0")),
    P("חישובי גודל: מכפלה, קבוצת חזקה ואיחוד, ובקבוצות של חזקות ראשוניים קודם מוצאים את החיתוך.", do=show("i-1")),
    P("ספירת תתי-קבוצות שמקיימות תנאי: כל איבר חובה, אסור או חופשי.", do=show("i-2")),
    P("זהויות והכלות, שמוכיחים באיבר כללי. ולבסוף קונטרה-פוזיטיב, שבו אי-הכלה נותנת איבר.", do=show("i-3"),
      hold=0.4),
], stage='<div class="st-col" style="width:100%">' + BOSS.replace('class="st-ln h"', 'class="st-ln h"') + '</div>',
   panel=st.card("b-c", "rule", "🔑 בכל שאלה: מה נתון, איזה כלי, ומה המלכודת"))
intro.panel = intro.panel.replace('class="card rule h"', 'class="card rule"')
# the boss list uses ids i-0..i-3 (lines widget); the intro scene shows them one by one

q1 = Scene("q1", "חלק א: חזקות ראשוניים", [
    P("חלק ראשון, ממבחן אמיתי. שתי קבוצות של מספרים שפירוקם לראשוניים מוגבל לשלושה ראשוניים.",
      say="חלק ראשון, ממבחן אמיתי. שתי קבוצות של מספרים שפירוקם לראשוניים הוא שלוש, חמש ושבע."),
    P("ב-$A$ המעריכים של שלוש ושל חמש שווים, והמעריך של שבע חופשי. ב-$B$ המעריכים של חמש ושל שבע שווים.",
      say="באֵיי המעריכים של שלוש ושל חמש שווים, והמעריך של שבע חופשי. בבִּי המעריכים של חמש ושל שבע שווים, והמעריך של שלוש חופשי."),
    P("צריך למצוא את החיתוך, ולחשב את גודל קבוצת החזקה שלו.", do=show("a-0")),
    P("איבר כללי נראה כך: שלוש בחזקת אלפא, כפול חמש בחזקת בטא, כפול שבע בחזקת גמא.", do=show("a-0"),
      say="איבר כללי נראה כך: שלוש בחזקת אלפא, כפול חמש בחזקת בטא, כפול שבע בחזקת גמא."),
    P("לפי יחידות הפירוק לראשוניים, שלושת המעריכים קובעים את המספר, וההפך.", do=show("a-0")),
    P("איבר שייך ל-$A$ אם ורק אם אלפא שווה לבטא.", do=show("a-1"),
      say="איבר שייך לאֵיי אם ורק אם אלפא שווה לבטא."),
    P("והוא שייך ל-$B$ אם ורק אם בטא שווה לגמא.", do=show("a-2"),
      say="והוא שייך לבִּי אם ורק אם בטא שווה לגמא."),
    P("בחיתוך שני התנאים מתקיימים יחד, ולכן שלושת המעריכים שווים.", do=show("a-3")),
    P("החיתוך הוא כל המספרים שלוש בחזקת $n$ כפול חמש בחזקת $n$ כפול שבע בחזקת $n$, כש-$n$ מאפס עד תשעים ותשע.",
      do=show("a-4"),
      say="החיתוך הוא כל המספרים שלוש בחזקת אֶן, כפול חמש בחזקת אֶן, כפול שבע בחזקת אֶן, כשאֶן מאפס עד תשעים ותשע."),
    P("מעריך חופשי אחד בלבד: מאה איברים. ולכן בקבוצת החזקה שתיים בחזקת מאה.", do=show("a-5", "a-t"),
      say="מעריך חופשי אחד בלבד: מאה איברים. ולכן בקבוצת החזקה שתיים בחזקת מאה.", hold=0.3),
    P("המלכודת: לחשוב שבחיתוך יש מאה כפול מאה איברים, כמו בכל אחת מהקבוצות. כאן המעריכים תלויים זה בזה.",
      hold=0.4),
], stage='<div class="st-col" style="width:100%">' + L1 + '</div>',
   panel=STEM1 + st.card("a-t", "trap", "⚠️ בחיתוך: $100$ איברים, לא $100^2$"))

q2 = Scene("q2", "חלק ב: ספירה עם משלים", [
    P("חלק שני, בסגנון מבחן: כמה תתי-קבוצות של אחת עד שתים עשרה מכילות לפחות ראשוני אחד?",
      say="חלק שני, בסגנון מבחן: כמה תתי-קבוצות של הקבוצה אחת עד שתים עשרה מכילות לפחות מספר ראשוני אחד?"),
    P("ספירה ישירה היא ארוכה: ראשוני אחד, שניים, שלושה, ועוד עשרות מקרים. נעדיף את המשלים.", do=show("c-c1")),
    P("את כל תתי-הקבוצות קל לספור: שתיים בחזקת שתים עשרה, ארבעת אלפים תשעים ושש.", do=show("c-c2")),
    P("ואת מי שלא מתאימה: תת-קבוצה שאין בה אף ראשוני. הראשוניים עד שתים עשרה הם שתיים, שלוש, חמש, שבע ואחת עשרה.",
      do=show(*ids(k2, "forb"))),
    P("אלה חמישה איברים אסורים. אחת אינו ראשוני, ולכן הוא חופשי יחד עם כל השאר.", do=show(*ids(k2, "free"), "c-t"),
      say="אלה חמישה איברים אסורים. המספר אחת אינו ראשוני, ולכן הוא חופשי יחד עם כל השאר."),
    P("שבעה חופשיים, ולכן שתיים בחזקת שבע: מאה עשרים ושמונה תתי-קבוצות בלי אף ראשוני.", do=show("c-c3")),
    P("והקבוצה הריקה בתוכן, כי אין בה ראשוני. היא יוצאת מהספירה, כמו שצריך.", do=show("c-c4")),
    P("בסך הכול ארבעת אלפים תשעים ושש פחות מאה עשרים ושמונה: שלושת אלפים תשע מאות שישים ושמונה.", do=show("c-c5"),
      hold=0.4),
], stage='<div class="st-col">' + T2 + '</div>',
   panel=STEM2 + st.card("c-c1", "plain", "ישירות: הרבה מקרים. עדיף <b>משלים</b>")
         + st.card("c-c2", "plain", "כולן: $2^{12}=4096$")
         + st.card("c-c3", "plain", "בלי ראשוני: $2^{7}=128$")
         + st.card("c-c4", "plain", "הקבוצה הריקה נמצאת בין אלה")
         + st.card("c-c5", "rule", "🔑 $4096-128=3968$")
         + st.card("c-t", "trap", "⚠️ $1$ אינו ראשוני"))

q3 = Scene("q3", "חלק ג: הוכחה והכלה", [
    P("חלק שלישי, בסגנון מבחן: להוכיח הכלה בין שתי קבוצות מורכבות, ולבדוק אם יש גם שוויון.", do=show("p-0")),
    P("זו הכלה, ולכן מרדף איברים בכיוון אחד. מתחילים באיבר כללי באגף שמאל.", say="זו הכלה, ולכן מרדף איברים בכיוון אחד. מתחילים באיבר כללי באגף שמאל."),
    P("הוא שייך ל-$A$, וגם לאיחוד: הוא ב-$B$ או ב-$C$.", do=show("p-1"),
      say="הוא שייך לאֵיי, וגם לאיחוד: הוא בבִּי או בסִי."),
    P("נפצל למקרים. מקרה ראשון: הוא ב-$B$. אז הוא בוודאי באיחוד שבאגף ימין.", do=show("p-2"),
      say="נפצל למקרים. מקרה ראשון: הוא בבִּי. אז הוא בוודאי באיחוד שבאגף ימין."),
    P("מקרה שני: הוא ב-$C$. ומכיוון שהוא גם ב-$A$, הוא בחיתוך $A\\cap C$.", do=show("p-3"),
      say="מקרה שני: הוא בסִי. ומכיוון שהוא גם באֵיי, הוא בחיתוך אֵיי וסִי."),
    P("גם בחיתוך הזה הוא נמצא באיחוד שבאגף ימין. בשני המקרים הוא באגף ימין, והכלה הוכחה.", do=show("p-4")),
    P("עכשיו השוויון. להפרכה מספיקה דוגמה נגדית, קטנה.", do=show("d-c1")),
    P("ניקח $A$ ו-$C$ שהן הקבוצה שבה רק שתיים, ו-$B$ הקבוצה שבה רק אחת.", do=show("p-5"),
      say="ניקח אֵיי וסִי שהן הקבוצה שבה רק שתיים, ובִּי הקבוצה שבה רק אחת."),
    P("אגף שמאל הוא רק שתיים. אגף ימין הוא אחת ושתיים. שונים, ולכן אין שוויון.", do=show("d-c2")),
    P("הסיבה: איבר של $B$ נכנס לאגף ימין בלי להיות ב-$A$, ולכן אין הכלה בכיוון ההפוך.", do=show("d-t"),
      say="הסיבה: איבר של בִּי נכנס לאגף ימין בלי להיות באֵיי, ולכן אין הכלה בכיוון ההפוך.", hold=0.4),
], stage='<div class="st-col" style="width:100%">' + L3 + '</div>',
   panel=STEM3 + st.card("d-c1", "rule", "🔑 הכלה: איבר כללי. הפרכה: דוגמה נגדית")
         + st.card("d-c2", "plain", "$\\{2\\}\\ne\\{1,2\\}$")
         + st.card("d-t", "trap", "⚠️ הוכחת הכלה אחת אינה הוכחת שוויון"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: בקבוצות של חזקות ראשוניים מוצאים קודם את החיתוך, לפי יחידות הפירוק.", do=show("r-1")),
    P("בספירת תתי-קבוצות נותנים לכל איבר תפקיד, ובתנאי כמו ״לפחות אחד״ סופרים את המשלים.", do=show("r-2")),
    P("בהוכחות לוקחים איבר כללי. להכלה מספיק כיוון אחד, ולשוויון צריך שניים.", do=show("r-3")),
    P("ובקונטרה-פוזיטיב, אי-הכלה נותנת איבר שמעיד. בהצלחה במבחן.", do=show("r-4"), hold=0.6),
], stage='<div class="st-col"><div class="st-big">$|P(A)|=2^{|A|}$</div></div>',
   panel=st.card("r-1", "rule", "🔑 חיתוך: הראשוניים המשותפים בלבד")
         + st.card("r-2", "rule", "🔑 חובה, אסור, חופשי, או משלים")
         + st.card("r-3", "rule", "🔑 איבר כללי; שוויון = שתי הכלות")
         + st.card("r-4", "plain", "אי-הכלה $\\Rightarrow$ איבר מעיד"))

VIDEO = Video("S08", "sets", "בוס: שאלות מבחן אמיתיות", [title, intro, q1, q2, q3, recap], bank={"19A-A-Q2b": None})
