# -*- coding: utf-8 -*-
"""L08 · בוס: שאלות מבחן — video script (build: tools/video/vid.py L08). Boss walkthrough of three exam parts.

Source: courses/logic/C08.js (boss: true; goal: definition, truth table, equivalence, normal form, negation with
quantifiers). The six boss items (22A-A-Q1a, 24A-A-Q1a, 25A-A-Q1a, 24A-A-Q4b, 18B-A-Q1c, 19S-A-Q1g) are never solved.
Exam anchors: (1) original בסגנון מבחן — the table of S1=(p→¬q)∧(q∨r), is S1 ≡ S2=(q→¬p)∧(¬q→r), and the CNF of S1;
(2) original בסגנון מבחן — negate "∀x∈A ∃y∈B ∀z∈C: x+z<y ∨ y·z=x" (every real negation item is a quiz/boss item or a
twin: 18A-B-Q1c is L05's anchor); (3) 26A-A-Q1b (define a prime; is m=136279841 prime, given that 2^m-1 is prime?),
which no guided quiz uses. Not used: every C01-C07 quiz formula/claim; no false row of S1 is p=T,q=F,r=T (C04-Q3).
Every column, form, negation and identity below is checked by brute force or sympy.
"""
import itertools
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_logic as w
import w_number_theory as wn

imp = lambda a, b: (not a) or b
N3 = ["p", "q", "r"]
R3 = w.rows(N3)

# ---------------------------------------------------------------- part 1 (verified)
S1 = lambda e: imp(e["p"], not e["q"]) and (e["q"] or e["r"])
S2 = lambda e: imp(e["q"], not e["p"]) and imp(not e["q"], e["r"])
assert all(S1(e) == S2(e) for e in R3)
assert all(imp(e["q"], not e["p"]) == imp(e["p"], not e["q"]) for e in R3)        # contrapositive
assert all(imp(not e["q"], e["r"]) == (e["q"] or e["r"]) for e in R3)              # implication law + ¬¬q = q
FI = [i for i, e in enumerate(R3) if not S1(e)]
TI = [i for i, e in enumerate(R3) if S1(e)]
assert FI == [0, 1, 3, 7] and TI == [2, 4, 5, 6]
assert {"p": True, "q": False, "r": True} == R3[2] and 2 not in FI                  # not the C04-Q3 clause
CL = lambda e: "\\vee ".join(("\\neg " + n) if e[n] else n for n in N3)
CLAUSES = [CL(R3[i]) for i in FI]
assert CLAUSES == ["\\neg p\\vee \\neg q\\vee \\neg r", "\\neg p\\vee \\neg q\\vee r", "\\neg p\\vee q\\vee r", "p\\vee q\\vee r"]
cnf = lambda e: all(any(e[n] != R3[i][n] for n in N3) for i in FI)
assert all(cnf(e) == S1(e) for e in R3)

# ---------------------------------------------------------------- part 2 (verified)
# claim: ∀x∈A ∃y∈B ∀z∈C: (x+z<y ∨ y·z=x);  negation: ∃x∈A ∀y∈B ∃z∈C: (x+z≥y ∧ y·z≠x)
small = [set(s) for k in (1, 2) for s in itertools.combinations(range(-1, 3), k)]
for A in small:
    for B in small:
        for C in small:
            cl = all(any(all((x + z < y) or (y * z == x) for z in C) for y in B) for x in A)
            ng = any(all(any((x + z >= y) and (y * z != x) for z in C) for y in B) for x in A)
            assert cl != ng

# ---------------------------------------------------------------- part 3 (verified): 26A-A-Q1b
Q = BANK["26A-A-Q1b"]
assert "136279841" in Q["question"] and Q.get("correctId") is None
m = 136279841
assert sp.isprime(m)
X = sp.symbols("X")
for a in range(2, 9):                                    # X^a - 1 = (X-1)(X^(a-1)+…+1), with X = 2^b
    assert sp.expand((X - 1) * sum(X**j for j in range(a)) - (X**a - 1)) == 0
for a in range(2, 12):
    for b in range(2, 12):
        f = 2**b - 1
        assert (2**(a * b) - 1) % f == 0 and 1 < f < 2**(a * b) - 1          # a proper factor: not prime
assert not any(sp.isprime(2**n - 1) for n in (4, 6, 8, 9, 10, 12, 14, 15))    # composite n -> composite 2^n-1
assert sp.isprime(2**11 - 1) is False and 2**11 - 1 == 23 * 89                # the converse is false (n = 11)

# ---------------------------------------------------------------- figures
NOTES = {i: f"$({CL(R3[i])})$" for i in FI}
COLS = [("p\\to\\neg q", lambda e: imp(e["p"], not e["q"])), ("q\\vee r", lambda e: e["q"] or e["r"]),
        ("S_1", S1), ("S_2", S2)]
TT = w.tt("a", N3, COLS, widths=[58, 58, 58, 128, 100, 74, 74], notes=NOTES, cls="small")
col = lambda j: show(f"a-h{j}", *[f"a-{i}-{j}" for i in range(8)])

STEM1 = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>'
         '<span class="nobr">$S_1=(p\\to\\neg q)\\wedge(q\\vee r)$</span>, '
         '<span class="nobr">$S_2=(q\\to\\neg p)\\wedge(\\neg q\\to r)$</span>. '
         'הגדירו שקילות לוגית ובדקו בטבלת אמת אם $S_1\\equiv S_2$. מצאו את צורת ה-CNF של $S_1$.</div>')

NEG = wn.lines("n", [
    ("0", "טענה", "$\\forall x\\in A\\ \\exists y\\in B\\ \\forall z\\in C:\\ \\ x+z<y\\ \\vee\\ y\\cdot z=x$"),
    ("1", "כמתים", "$\\exists x\\in A\\ \\forall y\\in B\\ \\exists z\\in C:\\ \\ \\neg(\\dots)$"),
    ("2", "שלילה", "$\\exists x\\in A\\ \\forall y\\in B\\ \\exists z\\in C:\\ \\ x+z\\ge y\\ \\wedge\\ y\\cdot z\\ne x$"),
], cls="small")
STEM2 = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>שללו את הטענה: ״לכל $x\\in A$ קיים $y\\in B$ '
         'כך שלכל $z\\in C$: <span class="nobr">$x+z<y$</span> או <span class="nobr">$y\\cdot z=x$</span>״, '
         'בלי שיופיע קשר השלילה.</div>')

PR = wn.lines("m", [
    ("1", "הגדרה", "$m\\ge2$ ראשוני: מחלקיו החיוביים רק $1$ ו-$m$"),
    ("2", "נניח", "$m=a\\cdot b,\\quad 1<b<m$"),
    ("3", "אז", "$2^m-1=(2^b)^a-1$"),
    ("4", "", "$=(2^b-1)\\big((2^b)^{a-1}+\\dots+2^b+1\\big)$"),
    ("5", "", "$1<2^b-1<2^m-1$: מחלק אמיתי"),
    ("6", "מסקנה", "$2^m-1$ פריק. סתירה, ולכן $m$ ראשוני"),
], cls="small")
STEM3 = (f'<div class="qstem"><span class="qid">{Q["id"]}</span><b>המונח:</b> מספר ראשוני. '
         '<b>שאלה:</b> המספר הראשוני הגדול ביותר שידוע להיום הוא <span class="nobr">$2^{136279841}-1$</span>. '
         'האם גם <span class="nobr">$m=136279841$</span> הוא ראשוני?</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("זה הבוס של לוגיקה ושיטות הוכחה. נפתור שלוש שאלות מבחן, מההתחלה עד הסוף."),
    P("טבלת אמת, שקילות וצורה נורמלית. שלילה של טענה עם שלושה כמתים. והוכחה עם מספר ראשוני ענק."),
    P("לפני כל פתרון, עצרו את הסרטון ונסו לבד.", hold=0.4),
], stage='<div class="kicker">L08 · לוגיקה ושיטות הוכחה</div><h1>בוס: שאלות מבחן</h1>'
         '<p>טבלה, שקילות, CNF, שלילה עם כמתים, והוכחה על ראשוניים.</p>', layout="title")

t1 = Scene("t1", "שאלה 1: טבלה ושקילות", [
    P("שאלה ראשונה: שני פסוקים על המסך. צריך להגדיר שקילות, לבדוק אותה בטבלה, ולמצוא CNF.",
      say="שאלה ראשונה: שני פסוקים על המסך. צריך להגדיר שקילות, לבדוק אותה בטבלה, ולמצוא סִי אֶן אֶף."),
    P("ההגדרה קודם: שני פסוקים שקולים לוגית אם בכל השמה של ערכי אמת יש להם אותו ערך.", ),
    P("עמודה לכל תת-פסוק. $p\\to\\neg q$ נכשל רק כש-$p$ אמת ו-$\\neg q$ שקר, כלומר כש-$p$ ו-$q$ שניהם אמת.",
      do=col(3), say="עמודה לכל תת פסוק. פִּי גורר לא קְיוּ נכשל רק כשפִּי אמת ולא קְיוּ שקר, כלומר כשפִּי וקְיוּ שניהם אמת."),
    P("$q\\vee r$ שקר רק כששניהם שקר. ו-$S_1$ הוא ״וגם״ של שתי העמודות.", do=col(4) + col(5),
      say="קְיוּ או אָר שקר רק כששניהם שקר. ואֶס אחת הוא וגם של שתי העמודות."),
    P("עכשיו $S_2$. בלי טבלה רואים: $q\\to\\neg p$ הוא הקונטרה-פוזיטיב של $p\\to\\neg q$.", do=show("q1-l"),
      say="עכשיו אֶס שתיים. גם בלי טבלה רואים: קְיוּ גורר לא פִּי, הוא הקונטרה פוזיטיב של פִּי גורר לא קְיוּ."),
    P("ו-$\\neg q\\to r$ שקול ל-$q\\vee r$, לפי חוק הגרירה והשלילה הכפולה.", 
      say="ולא קְיוּ גורר אָר שקול לקְיוּ או אָר, לפי חוק הגרירה והשלילה הכפולה."),
    P("אבל השאלה ביקשה טבלה. עמודת $S_2$ שווה לעמודת $S_1$ בכל שמונה השורות. ולכן הם שקולים.",
      do=col(6) + show("q1-ok"),
      say="אבל השאלה ביקשה טבלה. עמודת אֶס שתיים שווה לעמודת אֶס אחת בכל שמונה השורות. ולכן הם שקולים."),
    P("עכשיו CNF: פסוקית לכל שורת **שקר** של $S_1$. יש ארבע כאלה.",
      do=show(*[f"a-bad{i}" for i in FI]),
      say="עכשיו סִי אֶן אֶף: פסוקית לכל שורת שקר של אֶס אחת. יש ארבע כאלה."),
    P("בכל שורה הופכים את הערכים: אמת נכתב עם שלילה, שקר בלי. ומחברים את ארבע הפסוקיות ב״וגם״.",
      do=show(*[f"a-note{i}" for i in FI]),
      say="בכל שורה הופכים את הערכים: אמת נכתב עם שלילה, שקר בלי. ומחברים את ארבע הפסוקיות בוגם."),
    P("המלכודת: לכתוב ״שקולים״ אחרי כמה שורות. במבחן מראים את **כל** השורות.", do=show("q1-t"),
      hold=0.5),
], stage=f'<div class="lg-stack" style="align-items:flex-start">{TT}</div>',
   panel=STEM1
         + st.card("q1-l", "plain", "$q\\to\\neg p\\equiv p\\to\\neg q$, &nbsp; $\\neg q\\to r\\equiv q\\vee r$")
         + st.card("q1-ok", "ex", "העמודות שוות: $S_1\\equiv S_2$")
         + st.card("q1-t", "trap", "⚠️ שקילות: כל 8 השורות"))

q2 = Scene("q2", "שאלה 2: שלילה", [
    P("שאלה שנייה: לשלול טענה עם שלושה כמתים ו״או״ בתנאי, בלי קשר השלילה.", do=show("n-0")),
    P("השלילה עוברת דרך כל הכמתים, וכל אחד מתחלף. לכל $x$ הופך לקיים $x$, קיים $y$ הופך ללכל $y$.",
      do=show("n-1"),
      say="השלילה עוברת דרך כל הכמתים, וכל אחד מתחלף. לכל אִקְס הופך לקיים אִקְס, קיים וַואי הופך ללכל וַואי."),
    P("ולכל $z$ הופך לקיים $z$. והתחומים, $A$, $B$ ו-$C$, נשארים כמו שהם.",
      say="ולכל זֶד הופך לקיים זֶד. והתחומים, אֵיי, בִּי וסִי, נשארים כמו שהם."),
    P("בתנאי יש ״או״, ולפי דה-מורגן הוא הופך ל״וגם״ של השלילות.", do=show("q2-r")),
    P("$x+z<y$ הופך ל-$x+z\\ge y$, ו-$y\\cdot z=x$ הופך ל-$y\\cdot z\\ne x$.", do=show("n-2", "q2-ok"),
      say="אִקְס ועוד זֶד קטן מוַואי, הופך לאִקְס ועוד זֶד גדול או שווה לוַואי. ווַואי כפול זֶד שווה אִקְס, הופך לוַואי כפול זֶד שונה מאִקְס."),
    P("המלכודת: להשאיר ״או״ בתנאי, או לשכוח להחליף את הכמת האמצעי.", do=show("q2-t"), hold=0.5),
], stage=f'<div class="lg-stack">{NEG}</div>',
   panel=STEM2
         + st.card("q2-r", "rule", "🔑 $\\neg(a\\vee b)\\equiv\\neg a\\wedge\\neg b$")
         + st.card("q2-ok", "ex", "קיים $x$, לכל $y$, קיים $z$: $\\ x+z\\ge y\\ \\wedge\\ y\\cdot z\\ne x$")
         + st.card("q2-t", "trap", "⚠️ $\\vee$ הופך ל-$\\wedge$, ו-$<$ ל-$\\ge$"))

q3 = Scene("q3", "שאלה 3: ראשוני", [
    P("שאלה שלישית, ממבחן אמיתי: הגדירו מספר ראשוני. ואם שתיים בחזקת $m$ פחות אחת ראשוני, האם $m$ ראשוני?",
      say="שאלה שלישית, ממבחן אמיתי: הגדירו מספר ראשוני. ואם שתיים בחזקת אֶם, פחות אחת, הוא ראשוני, האם אֶם ראשוני?"),
    P("ההגדרה: טבעי, גדול או שווה לשתיים, שהמחלקים החיוביים היחידים שלו הם אחת והוא עצמו.", do=show("m-1")),
    P("לבדוק מספר בן תשע ספרות ביד? לא צריך. נוכיח: אם $m$ פריק, אז גם $2^m-1$ פריק. זה קונטרה-פוזיטיב.",
      do=show("q3-r"),
      say="לבדוק מספר בן תשע ספרות ביד? לא צריך. נוכיח: אם אֶם פריק, אז גם שתיים בחזקת אֶם, פחות אחת, פריק. זה קונטרה פוזיטיב."),
    P("נניח ש-$m$ פריק: $m=a\\cdot b$, ו-$b$ גדול מאחת וקטן מ-$m$.", do=show("m-2"),
      say="נניח שאֶם פריק: אֶם שווה אֵיי כפול בִּי, ובִּי גדול מאחת וקטן מאֶם."),
    P("אז $2^m$ הוא $2^b$, בחזקת $a$.", do=show("m-3"),
      say="אז שתיים בחזקת אֶם, הוא שתיים בחזקת בִּי, בחזקת אֵיי."),
    P("ומספר בחזקת $a$, פחות אחת, מתחלק תמיד במספר עצמו פחות אחת. כאן: $2^b-1$ מחלק את $2^m-1$.", do=show("m-4"),
      say="ומספר בחזקת אֵיי, פחות אחת, מתחלק תמיד במספר עצמו פחות אחת. כאן: שתיים בחזקת בִּי, פחות אחת, מחלק את שתיים בחזקת אֶם, פחות אחת."),
    P("והמחלק הזה אמיתי: כי $b>1$ הוא גדול מאחת, וכי $b<m$ הוא קטן מהמספר עצמו.", do=show("m-5"),
      say="והמחלק הזה אמיתי: כי בִּי גדול מאחת, הוא גדול מאחת. וכי בִּי קטן מאֶם, הוא קטן מהמספר עצמו."),
    P("אז $2^m-1$ פריק, בסתירה לנתון שהוא ראשוני. ולכן $m$ ראשוני.", do=show("m-6", "q3-ok"),
      say="אז שתיים בחזקת אֶם, פחות אחת, פריק, בסתירה לנתון שהוא ראשוני. ולכן אֶם ראשוני."),
    P("המלכודת: להפוך את הכיוון. $m$ ראשוני **לא** מבטיח ש-$2^m-1$ ראשוני: עבור אחת עשרה מקבלים 2047, שהוא 23 כפול 89.",
      do=show("q3-t"),
      say="המלכודת: להפוך את הכיוון. אֶם ראשוני לא מבטיח ששתיים בחזקת אֶם, פחות אחת, ראשוני: עבור אחת עשרה מקבלים 2047, שהוא 23 כפול 89.",
      hold=0.5),
], stage=f'<div class="lg-stack">{PR}</div>',
   panel=STEM3
         + st.card("q3-r", "rule", "🔑 $m$ פריק $\\Rightarrow$ $2^m-1$ פריק (קונטרה-פוזיטיב)")
         + st.card("q3-ok", "ex", "$m=136279841$ ראשוני")
         + st.card("q3-t", "trap", "⚠️ ההיפוך שקר: $2^{11}-1=23\\cdot89$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום הבוס: בשאלת טבלה, כותבים הגדרה, בונים עמודה לכל תת-פסוק, ומשווים את כל השורות."),
    P("CNF: פסוקית לכל שורת שקר, עם הערכים הפוכים. ובשלילה: מחליפים כל כמת, ו״או״ הופך ל״וגם״.",
      say="סִי אֶן אֶף: פסוקית לכל שורת שקר, עם הערכים הפוכים. ובשלילה: מחליפים כל כמת, ואו הופך לוגם."),
    P("וכשטענה קשה להוכחה ישירה, מנסים קונטרה-פוזיטיב. בהצלחה במבחן!", hold=0.6),
], stage='<div class="lg-stack"><div class="lg-big">$P\\to Q\\ \\equiv\\ \\neg Q\\to\\neg P$</div></div>',
   panel=st.card("r-1", "rule", "🔑 הגדרה, טבלה מלאה, מסקנה")
         + st.card("r-2", "rule", "🔑 CNF משורות השקר, ערכים הפוכים")
         + st.card("r-3", "rule", "🔑 שלילה: כל כמת מתחלף, $\\vee\\leftrightarrow\\wedge$"))
recap.phrases[0].do = show("r-1")
recap.phrases[1].do = show("r-2")
recap.phrases[2].do = show("r-3")

VIDEO = Video("L08", "logic", "בוס: שאלות מבחן", [title, t1, q2, q3, recap], bank={"26A-A-Q1b": None})
