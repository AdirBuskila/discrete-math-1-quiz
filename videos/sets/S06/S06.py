# -*- coding: utf-8 -*-
"""S06 · מכפלה קרטזית וחישובי גודל — video script (build: tools/video/vid.py S06).

Source: courses/sets/C06.js (lesson + goal). Exam anchor: 19S-A-Q2b (A={2^n3^m}, B={2^n}, C={3^n} with exponents 0..9:
|(B×C)-(B∪C)| = 100, |BΔC| = 18, |P(A×B)×C| = 10·2^1000), an open question no guided quiz uses
(bank={"19S-A-Q2b": None}); the bank solution is right (asserted below on real integers).
Not used on purpose: every C06 quiz item ({1,2,3}x{x,y} both ways, 3^n5^m with 5^n7^m, A=∅ with B={1} and the equality
A×B=B×A), the lesson example (2^n3^m with 2^n5^m, exponents 0..9: 10, 190, 10000) and the boss items 22A-A-Q2b and 23A-B-Q3b.
Worked examples (new): A={x,y} times B={1,..,5} (10 pairs, 1024 against 128); A={2^n7^m}, B={3^n7^m}, exponents 0..5
(36, 36, 6, 66, 30, 1296). All sizes below are computed on the actual sets of integers.
"""
import itertools
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_sets as w

# ---------------------------------------------------------------- numbers (verified)
SA, SB = ["x", "y"], [1, 2, 3, 4, 5]
prod = list(itertools.product(SA, SB))
assert len(prod) == 10 and set(prod) != {(b, a) for a, b in prod} and len({(b, a) for a, b in prod}) == 10
assert len(w.powerset(prod)) == 2 ** 10 == 1024
assert len(w.powerset(SA)) * len(w.powerset(SB)) == 4 * 32 == 128
# prime powers
A = {2 ** n * 7 ** m for n in range(6) for m in range(6)}
B = {3 ** n * 7 ** m for n in range(6) for m in range(6)}
assert len(A) == len(B) == 36 and A & B == {7 ** m for m in range(6)} and len(A & B) == 6
assert len(A | B) == 66 and len(A - B) == 30 and len(set(itertools.product(A, B))) == 1296
# exam 19S-A-Q2b
Q = BANK["19S-A-Q2b"]
assert "|B\\Delta C|" in Q["question"] and "10\\cdot2^{1000}" in Q["solution"]
AA = {2 ** n * 3 ** m for n in range(10) for m in range(10)}
BB = {2 ** n for n in range(10)}
CC = {3 ** n for n in range(10)}
assert len(AA) == 100 and len(BB) == len(CC) == 10 and BB & CC == {1}
assert len(BB ^ CC) == 18
BC = set(itertools.product(BB, CC))
assert len(BC - (BB | CC)) == 100 and BC - (BB | CC) == BC
assert len(AA) * len(BB) == 1000                      # |A×B|, so |P(A×B)| = 2^1000 and the product with C has 10*2^1000 elements
assert 2 ** (len(AA) * len(BB)) * len(CC) == 10 * 2 ** 1000 != 2 ** 1010

# ---------------------------------------------------------------- figures
G1 = w.pairs("g", ["x", "y"], ["1", "2", "3", "4", "5"])
G2 = w.pairs("h", ["1", "2", "3", "4", "5"], ["x", "y"])
SZ = w.lines("z", [("$|A\\times B|=2\\cdot5=10$", None), ("$|P(A\\times B)|=2^{10}=1024$", None),
                   ("$|P(A)|=4,\\ |P(B)|=32$", None), ("$|P(A)\\times P(B)|=4\\cdot32=128$", None)])
LA = w.lattice("la", 6, 6, xl="n", yl="m")
LB = w.lattice("lb", 6, 6, xl="n", yl="m")
LAT = ('<div class="st-row" style="gap:50px;align-items:flex-start"><div class="st-col"><div class="st-cap2">$A=\\{2^n7^m\\}$</div>' + LA +
       '</div><div class="st-col"><div class="st-cap2">$B=\\{3^n7^m\\}$</div>' + LB + '</div></div>')
EXL = w.lines("q", [
    ("$|A|=10\\cdot10=100,\\quad |B|=|C|=10$", None),
    ("$B\\cap C=\\{1\\}$, כי $2^0=3^0=1$ ואין עוד משותף", None),
    ("$|B\\,\\Delta\\,C|=9+9=18$", None),
    ("זוגות ומספרים לא משותפים: $(B\\times C)-(B\\cup C)=B\\times C$", None),
    ("$|B\\times C|=10\\cdot10=100$", None),
    ("$|P(A\\times B)\\times C|=2^{100\\cdot10}\\cdot10$", None)], cls="small")
STEM = ('<div class="qstem"><span class="qid">19S-A-Q2b</span>$A=\\{2^n3^m\\}$, $B=\\{2^n\\}$, $C=\\{3^n\\}$, כשכל המעריכים '
        'מ-$0$ עד $9$. חשבו: <span class="nobr">$|(B\\times C)-(B\\cup C)|$</span>, <span class="nobr">$|B\\,\\Delta\\,C|$</span>, '
        '<span class="nobr">$|P(A\\times B)\\times C|$</span>.</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נכיר את המכפלה הקרטזית, ונלמד לחשב גדלים של מכפלות, איחודים, חיתוכים וקבוצות חזקה."),
    P("נראה גם קבוצות של חזקות של ראשוניים, ואיך מוצאים את החיתוך שלהן."),
    P("ובסוף נפתור שאלה אמיתית ממבחן.", hold=0.4),
], stage='<div class="kicker">S06 · קבוצות וקבוצת חזקה</div><h1>מכפלה קרטזית וחישובי גודל</h1>'
         '<p>זוגות סדורים, ואיך מחשבים גדלים בלי לרשום את האיברים.</p>', layout="title")

pr = Scene("prod", "המכפלה הקרטזית", [
    P("המכפלה הקרטזית היא קבוצת כל הזוגות הסדורים: הראשון מהקבוצה הראשונה, והשני מהשנייה.", do=show("p-c1"),
      say="המכפלה הקרטזית של אֵיי ובִּי היא קבוצת כל הזוגות הסדורים: הראשון מהקבוצה הראשונה, והשני מהשנייה."),
    P("ניקח $A$ עם שני איברים, אִקְס וַואי, ו-$B$ עם חמישה: המספרים מאחת עד חמש.",
      say="ניקח אֵיי עם שני איברים, אִקְס וַואי, ובִּי עם חמישה: המספרים מאחת עד חמש.", do=show("p-c2")),
    P("השורה הראשונה: אִקְס מתחבר לכל אחד מחמשת המספרים.", do=show(*[f"g-c0-{j}" for j in range(5)])),
    P("והשורה השנייה: וַואי מתחבר לכולם.", do=show(*[f"g-c1-{j}" for j in range(5)])),
    P("שתי שורות וחמש עמודות: עשרה זוגות. הגודל של המכפלה הוא מכפלת הגדלים.", do=show("p-c3")),
    P("בזוג סדור הסדר חשוב. הזוג אִקְס אחת שונה מהזוג אחת אִקְס.", do=show(*[f"h-c{i}-{j}" for i in range(5) for j in range(2)]),
      say="בזוג סדור הסדר חשוב. הזוג אִקְס אחת שונה מהזוג אחת אִקְס."),
    P("ולכן $A\\times B$ ו-$B\\times A$ הן שתי קבוצות שונות, אף שבשתיהן עשרה זוגות.", do=show("p-c4"),
      say="ולכן אֵיי כפול בִּי, ובִּי כפול אֵיי, הן שתי קבוצות שונות, אף שבשתיהן עשרה זוגות.", hold=0.4),
], stage='<div class="st-col" style="gap:14px">' + G1 + G2 + '</div>',
   panel=st.card("p-c1", "rule", "🔑 $A\\times B=\\{(a,b)\\mid a\\in A,\\ b\\in B\\}$")
         + st.card("p-c2", "plain", "$A=\\{x,y\\},\\ B=\\{1,2,3,4,5\\}$")
         + st.card("p-c3", "rule", "🔑 $|A\\times B|=|A|\\cdot|B|=10$")
         + st.card("p-c4", "trap", "⚠️ $(x,1)\\ne(1,x)$: הסדר חשוב"))

sz = Scene("sz", "שני ביטויים דומים", [
    P("עכשיו שני ביטויים שנראים דומים, ושונים מאוד. קודם $|A\\times B|$: עשרה.",
      say="עכשיו שני ביטויים שנראים דומים, ושונים מאוד. קודם הגודל של אֵיי כפול בִּי: עשרה.", do=show("z-0")),
    P("קבוצת החזקה של המכפלה: קודם מכפלה, ואחר כך תתי-קבוצות של עשרה זוגות. שתיים בחזקת עשר, אלף עשרים וארבעה.",
      do=show("z-1"), say="קבוצת החזקה של המכפלה: קודם מכפלה, ואחר כך תתי-קבוצות של עשרה זוגות. שתיים בחזקת עשר, אלף עשרים וארבעה."),
    P("לעומת זאת קודם שתי קבוצות חזקה: בראשונה ארבעה איברים, ובשנייה שלושים ושניים.", do=show("z-2"),
      say="לעומת זאת קודם שתי קבוצות חזקה: בראשונה ארבעה איברים, ובשנייה שלושים ושניים."),
    P("והמכפלה שלהן היא ארבעה כפול שלושים ושניים: מאה עשרים ושמונה.", do=show("z-3")),
    P("שני מספרים שונים. במקרה הראשון המעריך הוא מכפלה, ובשני הוא סכום של שני מעריכים.", do=show("z-c1"),
      hold=0.4),
], stage='<div class="st-col" style="width:100%">' + SZ + '</div>',
   panel=st.card("z-c1", "trap", "⚠️ $|P(A\\times B)|=2^{|A|\\cdot|B|}$, אבל $|P(A)\\times P(B)|=2^{|A|}\\cdot2^{|B|}$"))

pp = Scene("pp", "חזקות של ראשוניים", [
    P("עכשיו קבוצות של חזקות של ראשוניים. $A$ היא כל המספרים שתיים בחזקת $n$ כפול שבע בחזקת $m$, כש-$n$ ו-$m$ מאפס עד חמש.",
      say="עכשיו קבוצות של חזקות של ראשוניים. אֵיי היא כל המספרים שתיים בחזקת אֶן כפול שבע בחזקת אֶם, כשאֶן ואֶם מאפס עד חמש.",
      do=show("pp-c1")),
    P("לפי יחידות הפירוק לראשוניים, כל זוג מעריכים נותן מספר אחר. כל נקודה כאן היא מספר שונה.",
      do=show("pp-c2")),
    P("שישה ערכים לכל מעריך, ולכן שישה כפול שישה: שלושים ושישה איברים.", do=show("pp-c3")),
    P("ב-$B$ אותו דבר, עם שלוש במקום שתיים: גם שם שלושים ושישה.",
      say="בבִּי אותו דבר, עם שלוש במקום שתיים: גם שם שלושים ושישה."),
    P("מה משותף לשתי הקבוצות? מספר שאין בו הגורם שתיים, ואין בו הגורם שלוש. נשארות רק חזקות של שבע.",
      do=show("la-col0", "lb-col0", "pp-c4")),
    P("אלה שישה מספרים, ולכן החיתוך הוא שישה. האיחוד הוא שלושים ושישה ועוד שלושים ושישה פחות שישה.",
      do=show("pp-c5"), say="אלה שישה מספרים, ולכן החיתוך הוא שישה. האיחוד הוא שלושים ושישה ועוד שלושים ושישה, פחות שישה."),
    P("כלומר שישים ושישה. וההפרש הוא שלושים ושישה פחות שישה: שלושים.", do=show("pp-c6"), hold=0.4),
], stage='<div class="st-col">' + LAT + '</div>',
   panel=st.card("pp-c1", "plain", "$A=\\{2^n7^m\\},\\ B=\\{3^n7^m\\}$<br>$n,m\\in\\{0,\\dots,5\\}$")
         + st.card("pp-c2", "rule", "🔑 פירוק יחיד: כל זוג מעריכים = מספר אחר")
         + st.card("pp-c3", "plain", "$|A|=|B|=6\\cdot6=36$")
         + st.card("pp-c4", "rule", "🔑 חיתוך: חזקות של $7$ בלבד")
         + st.card("pp-c5", "plain", "$|A\\cap B|=6,\\ |A\\cup B|=66$")
         + st.card("pp-c6", "plain", "$|A-B|=30$"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן, שלושה חישובים. הקבוצות $A$, $B$ ו-$C$ בנויות מחזקות של שתיים ושל שלוש.",
      say="שאלה ממבחן, שלושה חישובים. הקבוצות אֵיי, בִּי וסִי בנויות מחזקות של שתיים ושל שלוש."),
    P("קודם הגדלים: ב-$A$ עשרה כפול עשרה, מאה. וב-$B$ וב-$C$ עשרה כל אחת.", do=show("q-0"),
      say="קודם הגדלים: באֵיי עשרה כפול עשרה, מאה. ובבִּי ובסִי עשרה כל אחת."),
    P("בהפרש הסימטרי צריך את החיתוך. מספר שהוא גם חזקה של שתיים וגם חזקה של שלוש הוא רק אחת.", do=show("q-1"),
      say="בהפרש הסימטרי צריך את החיתוך של בִּי וסִי. מספר שהוא גם חזקה של שתיים וגם חזקה של שלוש הוא רק אחת."),
    P("לכן בכל קבוצה תשעה איברים שלא בשנייה, ובסך הכול שמונה עשר.", do=show("q-2", "x-t1"),
      say="לכן בכל קבוצה תשעה איברים שלא בשנייה, ובסך הכול שמונה עשר, ולא עשרים."),
    P("עכשיו ההפרש. איברי $B\\times C$ הם זוגות, ואיברי $B\\cup C$ הם מספרים. אין איבר משותף.", do=show("q-3", "x-t2"),
      say="עכשיו ההפרש. איברי בִּי כפול סִי הם זוגות, ואיברי בִּי איחוד סִי הם מספרים. אין איבר משותף."),
    P("לכן ההפרש הוא כל המכפלה, ויש בה עשרה כפול עשרה: מאה.", do=show("q-4")),
    P("החישוב האחרון: קבוצת החזקה של $A\\times B$ מוכפלת ב-$C$.", do=show("q-5"),
      say="החישוב האחרון: קבוצת החזקה של אֵיי כפול בִּי, מוכפלת בסִי."),
    P("במכפלה $A\\times B$ יש מאה כפול עשרה, אלף איברים. לכן בקבוצת החזקה שתיים בחזקת אלף.", do=show("x-c1"),
      say="במכפלה אֵיי כפול בִּי יש מאה כפול עשרה, אלף איברים. לכן בקבוצת החזקה שתיים בחזקת אלף."),
    P("ואז מכפילים בגודל של $C$, שהוא עשרה: עשר כפול שתיים בחזקת אלף.", do=show("x-c2"),
      say="ואז מכפילים בגודל של סִי, שהוא עשרה: עשר כפול שתיים בחזקת אלף."),
    P("המלכודת: לחבר את המעריכים. מכפלה של קבוצות מכפילה גדלים, ולא מוסיפה למעריך.", do=show("x-t3"), hold=0.4),
], stage='<div class="st-col" style="width:100%">' + EXL + '</div>',
   panel=STEM + st.card("x-t1", "trap", "⚠️ אחת משותף: $18$, לא $20$")
         + st.card("x-t2", "trap", "⚠️ זוגות $\\ne$ מספרים")
         + st.card("x-c1", "plain", "$|A\\times B|=1000$")
         + st.card("x-c2", "rule", "🔑 $10\\cdot2^{1000}$, לא $2^{1010}$")
         + st.card("x-t3", "trap", "⚠️ $|P(X)\\times C|=|P(X)|\\cdot|C|$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: המכפלה הקרטזית היא זוגות סדורים, וגודלה הוא מכפלת הגדלים.", do=show("r-1")),
    P("קבוצת החזקה של קבוצה עם $n$ איברים היא שתיים בחזקת $n$, גם כשהאיברים הם זוגות.",
      say="קבוצת החזקה של קבוצה עם אֶן איברים היא שתיים בחזקת אֶן, גם כשהאיברים הם זוגות.", do=show("r-2")),
    P("באיחוד מחסרים את החיתוך, ובקבוצות של חזקות ראשוניים החיתוך הוא רק הראשוני המשותף.", do=show("r-3")),
    P("ושימו לב להבדל בין חזקה של מכפלה לבין מכפלה של חזקות. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage='<div class="st-col"><div class="st-big">$|A\\times B|=|A|\\cdot|B|$</div></div>',
   panel=st.card("r-1", "rule", "🔑 $|A\\times B|=|A|\\cdot|B|$")
         + st.card("r-2", "rule", "🔑 $|P(A)|=2^{|A|}$")
         + st.card("r-3", "plain", "$|A\\cup B|=|A|+|B|-|A\\cap B|$")
         + st.card("r-4", "trap", "⚠️ $2^{|A||B|}\\ne2^{|A|}\\cdot2^{|B|}$"))

VIDEO = Video("S06", "sets", "מכפלה קרטזית וחישובי גודל", [title, pr, sz, pp, exam, recap], bank={"19S-A-Q2b": None})
