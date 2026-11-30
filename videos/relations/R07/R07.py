# -*- coding: utf-8 -*-
"""R07 · בוס: שאלות מבחן אמיתיות — video script (build: tools/video/vid.py R07).

Source: courses/relations/C07.js (lesson + goal; boss). Three exam walkthroughs, none of them a quiz or boss item:
  1. 18B-A-Q3c  xRy iff x^2+y even on Z: simplify to a parity congruence, prove the three properties, Z/R, partial order?
  2. 19A-B-Q4c + Q4d  Omega = {{1,2},{3},{4,5}} on {1..5}: it is a partition, find R (9 pairs), partial order?
  3. 18A-A-Q2b  prove or refute: the union of two antisymmetric relations is antisymmetric (refuted on {1,2}).
Not used on purpose: the five boss items (26A-A-Q3a, 23A-A-Q4a, 23A-A-Q2c, 25A-B-Q2c, 26A-A-Q1c), every quiz item of C01..C06,
19A-B-Q3b (its case |[a]| = 4 gives 7, the C03 quiz answer), 22A-B-Q3c (reflexive+symmetric+antisymmetric = identity: the C06
quiz reasoning), 23A-B-Q1b (union of equivalences: the C06 quiz counterexample), and the other parity items (22A-B-Q3a,
22A-A-Q7a, 22A-B-Q7a, 18A-A-Q2c), which repeat the same congruence as 18B-A-Q3c. R01 uses 18A-B-Q2b (same counterexample
shape for transitivity); this video's antisymmetry counterexample is a different statement.
The "Q1" classes are only the parity classes; the video never gives |R| for a specific size.
Every identity and verdict is asserted below.
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_relations as w
import w_induction as wi

WIN = range(-30, 31)

# ---------------------------------------------------------------- Q1: 18B-A-Q3c (verified)
Q1 = BANK["18B-A-Q3c"]
assert r"x^2+y" in Q1["question"] and Q1.get("correctId") is None and r"\{[0],[1]\}" in Q1["solution"]
assert r"(2,4)\in R$ כי $2^2+4=8$" in Q1["solution"] and r"4^2+2=18" in Q1["solution"]
RQ1 = {(x, y) for x in WIN for y in WIN if (x * x + y) % 2 == 0}
assert w.equiv(RQ1, list(WIN))
for x in WIN:
    assert x * x + x == x * (x + 1) and (x * (x + 1)) % 2 == 0                   # one of two consecutive numbers is even
    for y in WIN:
        assert x * x + y == (x * x + x) + (y - x)
        assert ((x * x + y) % 2 == 0) == ((y - x) % 2 == 0)
    assert (x - x) == 0
for x, y, z in [(1, 4, 7), (2, -1, 5), (0, 3, -6)]:
    assert (y - x) + (z - y) == z - x
K0, K1 = w.klass(RQ1, 0, list(WIN)), w.klass(RQ1, 1, list(WIN))
assert K0 == {v for v in WIN if v % 2 == 0} and K1 == {v for v in WIN if v % 2 == 1}
assert w.quotient(RQ1, list(WIN)) == {K0, K1} and K0 | K1 == set(WIN) and not (K0 & K1)
assert (2, 4) in RQ1 and (4, 2) in RQ1 and 2 * 2 + 4 == 8 and 4 * 4 + 2 == 18 and not w.anti(RQ1)
assert (1, 3) in RQ1 and 1 * 1 + 3 == 4                                         # odd and odd: the "both even" trap

# ---------------------------------------------------------------- Q2: 19A-B-Q4c, Q4d (verified)
Q2c, Q2d = BANK["19A-B-Q4c"], BANK["19A-B-Q4d"]
assert r"\Omega=\{\{1,2\},\{3\},\{4,5\}\}" in Q2c["question"] and Q2c.get("correctId") is None
assert r"(1,2),(2,1)" in Q2d["solution"] and Q2d.get("correctId") is None
C5 = [1, 2, 3, 4, 5]
OM = [[1, 2], [3], [4, 5]]
assert w.is_partition(OM, C5)
assert not w.is_partition([[1, 2], [3], [4, 5], []], C5) and not w.is_partition([[1, 2], [2, 3], [4, 5]], C5)
RQ2 = w.rel_of(OM)
assert w.equiv(RQ2, C5) and w.quotient(RQ2, C5) == {frozenset(b) for b in OM}
assert len(RQ2) == 9 == 2**2 + 1**2 + 2**2
assert RQ2 == {(1, 1), (2, 2), (3, 3), (4, 4), (5, 5), (1, 2), (2, 1), (4, 5), (5, 4)}
assert (3, 3) in RQ2 and not w.anti(RQ2) and (1, 2) in RQ2 and (2, 1) in RQ2
assert sum(1 for p in w.partitions(C5) if {frozenset(b) for b in p} == {frozenset(b) for b in OM}) == 1   # exactly one R

# ---------------------------------------------------------------- Q3: 18A-A-Q2b (verified)
Q3 = BANK["18A-A-Q2b"]
assert "אנטי-סימטרי" in Q3["question"] and Q3.get("correctId") is None
assert r"R_1=\{(1,2)\}" in Q3["solution"] and r"R_2=\{(2,1)\}" in Q3["solution"]
A2 = [1, 2]
R1, R2 = {(1, 2)}, {(2, 1)}
assert w.anti(R1) and w.anti(R2) and not w.anti(R1 | R2) and (1, 2) in R1 | R2 and (2, 1) in R1 | R2 and 1 != 2
# a union that happens to stay antisymmetric proves nothing
assert w.anti({(1, 2)} | {(1, 1)}) and w.anti({(1, 2)}) and w.anti({(1, 1)})

# ---------------------------------------------------------------- figures
L1 = wi.lines("a", [
    ("1", "מפשטים", r"x^2+y=(x^2+x)+(y-x)"),
    ("2", "זוגי", r"x^2+x=x\,(x+1)"),
    ("3", "לכן", r"xRy\iff2\mid(y-x)"),
    ("4", "תכונות", r"x-x=0,\quad x-y=-(y-x),\quad (y-x)+(z-y)=z-x"),
], cls="small")
CL1 = w.classes("k", [["…", "−4", "−2", "0", "2", "4", "…"], ["…", "−3", "−1", "1", "3", "5", "…"]],
                names=["$[0]$", "$[1]$"])
M5 = w.matrix("m5", C5, extra=RQ2, cell=68, blocks=OM)
DOTS = [[f"m5-d-{a}-{b}" for a in blk for b in blk] for blk in OM]
FAM = w.classes("fm", OM, names=["$B_1$", "$B_2$", "$B_3$"], hidden=False)
P2 = {1: (150, 120), 2: (330, 120)}
GA = w.digraph("ga", A2, on=R1, pos=P2, w=470, h=240)
GB = w.digraph("gb", A2, on=R2, pos=P2, w=470, h=240)
GU = w.digraph("gu", A2, on=R1 | R2, pos=P2, w=470, h=240)

S1 = ('<div class="qstem"><span class="qid">18B-A-Q3c</span>על $\\mathbb{Z}$ מוגדר <span class="nobr">$xRy\\iff x^2+y$ זוגי</span>. '
      'הראו ש-$R$ יחס שקילות, מצאו את $\\mathbb{Z}/R$, והאם $R$ סדר חלקי?</div>')
S2 = ('<div class="qstem"><span class="qid">19A-B-Q4c,d</span><span class="nobr">$C=\\{1,2,3,4,5\\}$</span>, '
      '<span class="nobr">$\\Omega=\\{\\{1,2\\},\\{3\\},\\{4,5\\}\\}$</span>. הראו ש-$\\Omega$ היא קבוצת המנה של יחס שקילות, '
      'מצאו את $R$, והאם הוא סדר חלקי?</div>')
S3 = ('<div class="qstem"><span class="qid">18A-A-Q2b</span>הוכיחו או הפריכו: אם $R_1,R_2\\subseteq A\\times A$ '
      'אנטי-סימטריים, אז גם <span class="nobr">$R_1\\cup R_2$</span> אנטי-סימטרי.</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נפתור שלוש שאלות אמיתיות ממבחנים בנושא יחסי שקילות."),
    P("שאלה אחת עם יחס חשבוני, אחת עם חלוקה, ואחת של הוכח או הפרך. בכל אחת נראה את המלכודת.", hold=0.4),
], stage='<div class="kicker">R07 · יחסי שקילות וסדר</div><h1>בוס: שאלות מבחן אמיתיות</h1>'
         '<p>יחס חשבוני, חלוקה, והוכחה או הפרכה.</p>', layout="title")

tools = Scene("tools", "הכלים", [
    P("ביחס חשבוני מפשטים לקונגרואנציה, מוכיחים שלוש תכונות עם איברים כלליים, ורושמים את המחלקות.", do=show("t-c1")),
    P("בחלוקה בודקים שלושה תנאים: בלוקים לא ריקים, זרים, ומכסים. ואז היחס הוא איחוד של מכפלות.", do=show("t-c2")),
    P("בהוכח או הפרך, מסתכלים על הדוגמה הקטנה ביותר. אם הטענה נכשלת, דוגמה נגדית אחת מספיקה.", do=show("t-c3")),
    P("ויחס שקילות הוא סדר חלקי רק אם הוא יחס הזהות.", do=show("t-c4"), hold=0.4),
], stage='<div class="rl-col" style="gap:34px"><div class="rl-big">$x\\equiv y\\pmod m$</div>'
         '<div class="rl-big">$|R|=\\sum|B_i|^2$</div><div class="rl-big">$\\exists$ דוגמה נגדית</div></div>',
   panel=st.card("t-c1", "rule", "🔑 יחס חשבוני: מפשטים, שלוש תכונות, מחלקות")
         + st.card("t-c2", "rule", "🔑 חלוקה: לא ריק, זרים, מכסים")
         + st.card("t-c3", "rule", "🔑 הוכח או הפרך: דוגמה קטנה, ואז מכריעים")
         + st.card("t-c4", "trap", "⚠️ שקילות וסדר חלקי: רק יחס הזהות"))

q1a = Scene("q1a", "שאלה 1: הוכחה", [
    P("שאלה ראשונה: על השלמים, $x$ קשור ל-$y$ כש-$x^2+y$ הוא מספר זוגי.",
      say="שאלה ראשונה: על השלמים, אִקְס קשור לוַואי כשאִקְס בריבוע ועוד וַואי הוא מספר זוגי."),
    P("צריך להוכיח שזה יחס שקילות, למצוא את קבוצת המנה, ולבדוק אם זה סדר חלקי."),
    P("מפשטים: $x^2+y$ שווה ל-$x^2+x$ ועוד $y-x$.", do=show("a-1"),
      say="מפשטים: אִקְס בריבוע ועוד וַואי שווה לאִקְס בריבוע ועוד אִקְס, ועוד וַואי פחות אִקְס."),
    P("$x^2+x$ הוא $x$ כפול $x+1$. אחד משני מספרים עוקבים זוגי, ולכן המכפלה תמיד זוגית.", do=show("a-2"),
      say="אִקְס בריבוע ועוד אִקְס הוא אִקְס כפול, בסוגריים, אִקְס ועוד אחת. אחד משני מספרים עוקבים זוגי, ולכן המכפלה תמיד זוגית."),
    P("לכן $x$ קשור ל-$y$ בדיוק כש-$y-x$ זוגי: שקילות מודולו 2.", do=show("a-3"),
      say="לכן אִקְס קשור לוַואי בדיוק כשוַואי פחות אִקְס זוגי: שקילות מודולו שתיים."),
    P("שלוש התכונות: $x-x$ הוא אפס. ההפרש ההפוך הוא מינוס. וסכום של שני הפרשים רצופים הוא ההפרש הישיר.", do=show("a-4", "q-c1"),
      say="שלוש התכונות: אִקְס פחות אִקְס הוא אפס. ההפרש ההפוך הוא מינוס ההפרש. וסכום של שני הפרשים רצופים הוא ההפרש הישיר.",
      hold=0.4),
], stage=f'<div class="rl-col" style="gap:26px">{L1}</div>',
   panel=S1 + st.card("q-c1", "ex", "✓ שקילות לפי זוגיות: שלוש התכונות מההפרש $y-x$"))

q1b = Scene("q1b", "שאלה 1: מחלקות וסדר", [
    P("המחלקות: $0$ קשור ל-$x$ כש-$x$ זוגי. אז המחלקה של 0 היא כל הזוגיים.", do=show("k-b-0"),
      say="המחלקות: אפס קשור לאִקְס כשאִקְס זוגי. אז המחלקה של אפס היא כל הזוגיים."),
    P("ו-$1$ קשור ל-$x$ כש-$1+x$ זוגי, כלומר כש-$x$ אי-זוגי. זו מחלקת האי-זוגיים.", do=show("k-b-1"),
      say="ואחת קשור לאִקְס כשאחת ועוד אִקְס זוגי, כלומר כשאִקְס אי-זוגי. זו מחלקת האי-זוגיים."),
    P("כל שלם נמצא באחת משתי המחלקות בדיוק, ולכן קבוצת המנה היא $[0]$ ו-$[1]$.", do=show("b-c1"),
      say="כל שלם נמצא באחת משתי המחלקות בדיוק, ולכן קבוצת המנה היא המחלקה של אפס והמחלקה של אחת."),
    P("סדר חלקי? $2R4$ כי $4+4=8$ זוגי, ו-$4R2$ כי $16+2=18$ זוגי. אבל $2\\ne4$.", do=show("b-c2"),
      say="סדר חלקי? שתיים קשור לארבע כי ארבע ועוד ארבע הוא שמונה, זוגי. וארבע קשור לשתיים כי שש עשרה ועוד שתיים הוא שמונה עשרה, זוגי. אבל שתיים שונה מארבע."),
    P("לכן אין אנטי-סימטריה, ו-$R$ אינו סדר חלקי.", do=show("b-c3")),
    P("מלכודת: לחשוב ש-$x^2+y$ זוגי רק כששניהם זוגיים. גם 1 ו-3 קשורים: $1+3=4$.", do=show("b-t"),
      say="מלכודת: לחשוב שאִקְס בריבוע ועוד וַואי זוגי רק כששניהם זוגיים. גם אחת ושלוש קשורים: אחת ועוד שלוש הוא ארבע.",
      hold=0.5),
], stage=f'<div class="rl-col" style="gap:30px">{CL1}</div>',
   panel=S1
         + st.card("b-c1", "ex", "$\\mathbb{Z}/R=\\{[0],[1]\\}$")
         + st.card("b-c2", "trap", "✗ $2R4$ ו-$4R2$ עם $2\\ne4$")
         + st.card("b-c3", "rule", "✓ יחס שקילות, אבל לא סדר חלקי")
         + st.card("b-t", "trap", "⚠️ $1R3$ אף ששניהם אי-זוגיים"))

q2 = Scene("q2", "שאלה 2: חלוקה", [
    P("שאלה שנייה: על 1 עד 5 נתונה המשפחה: אחת ושתיים, שלוש לבד, וארבע חמש.", do=show("fm"),
      say="שאלה שנייה: על אחת עד חמש נתונה המשפחה: אחת ושתיים, שלוש לבד, וארבע חמש."),
    P("ראשית בודקים שזו חלוקה: אין בלוק ריק, הבלוקים זרים, והאיחוד הוא כל הקבוצה.", do=show("p-c1")),
    P("לכן יש יחס שקילות אחד שהמחלקות שלו הן הבלוקים: שני איברים קשורים כשהם באותו בלוק.", do=show("p-c2")),
    P("הבלוק הראשון נותן ארבעה זוגות, ושלוש עם עצמו זוג אחד. והבלוק השלישי נותן עוד ארבעה.",
      do=show("m5-blk-0", "m5-blk-1", "m5-blk-2", *DOTS[0], *DOTS[1], *DOTS[2]),
      say="הבלוק הראשון נותן ארבעה זוגות, ושלוש עם עצמו זוג אחד. והבלוק השלישי נותן עוד ארבעה."),
    P("יחד, $R$ הוא תשעה זוגות: חמישה על האלכסון, ועוד אחת שתיים, שתיים אחת, ארבע חמש וחמש ארבע.", do=show("p-c3"),
      say="יחד, אָר הוא תשעה זוגות: חמישה על האלכסון, ועוד אחת שתיים, שתיים אחת, ארבע חמש וחמש ארבע."),
    P("סדר חלקי? $(1,2)$ וגם $(2,1)$ שניהם ב-$R$, ו-1 שונה מ-2. אין אנטי-סימטריה, ולכן לא.", do=show("m5-h-1-2", "m5-h-2-1", "p-c4"),
      say="סדר חלקי? אחת שתיים וגם שתיים אחת שניהם באָר, ואחת שונה משתיים. אין אנטי-סימטריה, ולכן לא."),
    P("מלכודת: לשכוח את $(3,3)$. גם בלוק בן איבר אחד נותן זוג, של האיבר עם עצמו.", do=show("m5-h-3-3", "p-t"),
      say="מלכודת: לשכוח את שלוש שלוש. גם בלוק בן איבר אחד נותן זוג, של האיבר עם עצמו.", hold=0.5),
], stage=f'<div class="rl-col" style="gap:20px"><div id="fm" class="h">{FAM}</div>{M5}</div>',
   panel=S2
         + st.card("p-c1", "rule", "✓ חלוקה: לא ריק, זרים, מכסים")
         + st.card("p-c2", "plain", "$xRy\\iff x,y$ באותו בלוק")
         + st.card("p-c3", "ex", "$|R|=2^2+1^2+2^2=9$")
         + st.card("p-c4", "trap", "✗ לא אנטי-סימטרי: לא סדר חלקי")
         + st.card("p-t", "trap", "⚠️ גם $(3,3)\\in R$"))

q3 = Scene("q3", "שאלה 3: הוכח או הפרך", [
    P("שאלה שלישית: אם $R_1$ ו-$R_2$ אנטי-סימטריים, האם גם האיחוד שלהם אנטי-סימטרי?",
      say="שאלה שלישית: אם אָר אחת ואָר שתיים אנטי-סימטריים, האם גם האיחוד שלהם אנטי-סימטרי?"),
    P("אנטי-סימטרי אומר שאין זוג הפוך בין איברים שונים. באיחוד יכול להיווצר זוג הפוך: חצי מכל יחס."),
    P("אז מחפשים דוגמה נגדית קטנה: על 1 ו-2, ביחס הראשון רק $(1,2)$, ובשני רק $(2,1)$.", do=show("q-a", "q-b"),
      say="אז מחפשים דוגמה נגדית קטנה: על אחת ושתיים, ביחס הראשון רק אחת שתיים, ובשני רק שתיים אחת."),
    P("כל אחד מהם אנטי-סימטרי: בכל יחס יש זוג אחד בלבד, אין בו זוג הפוך.", do=show("q-c1")),
    P("אבל באיחוד יש גם $(1,2)$ וגם $(2,1)$, ו-1 שונה מ-2. האיחוד אינו אנטי-סימטרי.", do=show("q-u", "gu-eh-1-2", "gu-eh-2-1"),
      say="אבל באיחוד יש גם אחת שתיים וגם שתיים אחת, ואחת שונה משתיים. האיחוד אינו אנטי-סימטרי."),
    P("לכן הטענה לא נכונה, ודוגמה נגדית אחת מספיקה.", do=show("q-c2")),
    P("מלכודת: לבדוק יחסים שהאיחוד שלהם במקרה כן אנטי-סימטרי. דוגמה כזו לא מוכיחה כלום.", do=show("q-t"), hold=0.5),
], stage=('<div class="rl-col" style="gap:14px"><div class="rl-row">'
          f'<div id="q-a" class="rl-col h" style="gap:4px"><div class="rl-cap">$R_1$</div>{GA}</div>'
          f'<div id="q-b" class="rl-col h" style="gap:4px"><div class="rl-cap">$R_2$</div>{GB}</div></div>'
          f'<div id="q-u" class="rl-col h" style="gap:4px"><div class="rl-cap">$R_1\\cup R_2$</div>{GU}</div></div>'),
   panel=S3
         + st.card("q-c1", "rule", "✓ $R_1$ ו-$R_2$ אנטי-סימטריים בנפרד")
         + st.card("q-c2", "ex", "✗ $(1,2),(2,1)\\in R_1\\cup R_2$ עם $1\\ne2$: הטענה שגויה")
         + st.card("q-t", "trap", "⚠️ דוגמה שבה זה עובד אינה הוכחה"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: ביחס חשבוני מפשטים לשקילות לפי שארית, ומוכיחים שלוש תכונות עם איברים כלליים.", do=show("r-1")),
    P("בחלוקה בודקים שלושה תנאים, ומחשבים גודל כסכום ריבועים. ויש מחלקה עם שני איברים, אז אין סדר חלקי.", do=show("r-2")),
    P("בהוכח או הפרך, דוגמה נגדית קטנה אחת מספיקה.", do=show("r-3")),
    P("זה היה השלב האחרון ביחסים. בהצלחה במבחן.", hold=0.6),
], stage='<div class="rl-col" style="gap:34px"><div class="rl-big">$x\\equiv y\\pmod m$</div>'
         '<div class="rl-big">$|R|=\\sum|B_i|^2$</div></div>',
   panel=st.card("r-1", "rule", "🔑 יחס חשבוני: מפשטים, שלוש תכונות, מחלקות")
         + st.card("r-2", "rule", "🔑 חלוקה: שלושה תנאים, וגודל היחס הוא סכום ריבועים")
         + st.card("r-3", "trap", "⚠️ הפרכה: דוגמה נגדית אחת, שבודקים בה את ההנחות"))

VIDEO = Video("R07", "relations", "בוס: שאלות מבחן אמיתיות", [title, tools, q1a, q1b, q2, q3, recap],
              bank={"18B-A-Q3c": None, "19A-B-Q4c": None, "19A-B-Q4d": None, "18A-A-Q2b": None})
