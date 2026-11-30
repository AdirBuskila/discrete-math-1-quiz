# -*- coding: utf-8 -*-
"""R06 · שקילות מול סדר, וספירה — video script (build: tools/video/vid.py R06).

Source: courses/relations/C06.js (lesson + goal). Exam anchor: 19A-A-Q3c (n > 7, A/R = {B,C,D}, |B| = 2, |C| = 3: how many
equivalence relations R? -- counting by the shape of the partition, with the equal-sizes trap at n = 8), an open question
no guided quiz uses. The plan's 23A-B-Q1b (union of two equivalences) is not used: its counterexample on {1,2,3} is the
one the C06 quiz explanation gives for "union fails". 18A-B-Q2c (3x+y even, partial order?) is a parity relation (C04 quiz).
Not used on purpose: every C06 quiz item (4 | x+3y as an order; exactly two classes on {1,2,3,4} = 7; shape 2+3 on 5 = 10;
union / intersection with {1,2}{3} and {1}{2,3}; equivalence + order on 6 elements; shape 2+2 on 4 = 3) and the boss
items. We never show S(4,2), the count 3 for 2+2 on four elements, or "|R| = |A|" for a specific size.
Worked examples (new): equivalence on {1..6} with classes {1,2},{3},{4,5,6} (not an order) and the identity (both);
shapes 3+3 -> 10 and 3+2+1 -> 60 on six elements, checked against the 31 partitions into two blocks; S(6,5) = 15 by the
recurrence and by C(6,2); union vs intersection of the equivalences {1,2}{3,4} and {1,3}{2,4} on {1,2,3,4}.
Content doubt: the bank solution of 19A-A-Q3c already carries the n = 8 correction (280, not 560); both values, and the
n = 9 value 1260, are verified below by direct enumeration of all partitions.
"""
import itertools
from math import comb
from collections import Counter
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_relations as w
import w_induction as wi

# ---------------------------------------------------------------- order vs equivalence (verified)
A4 = [1, 2, 3, 4]
LE = {(a, b) for a in A4 for b in A4 if a <= b}
assert w.refl(LE, A4) and w.anti(LE) and w.trans(LE) and not w.sym(LE)
A6 = [1, 2, 3, 4, 5, 6]
BL6 = [[1, 2], [3], [4, 5, 6]]
E6 = w.rel_of(BL6)
assert w.equiv(E6, A6) and len(E6) == 4 + 1 + 9 and not w.anti(E6)
assert (1, 2) in E6 and (2, 1) in E6 and (4, 5) in E6 and (5, 4) in E6
ID6 = {(a, a) for a in A6}
assert w.equiv(ID6, A6) and w.anti(ID6) and w.refl(ID6, A6) and w.trans(ID6)
# an equivalence relation is an order exactly when it is the identity (all relations on 3 and on 4 elements)
for A in ([1, 2, 3], [1, 2, 3, 4]):
    ident = {(a, a) for a in A}
    for R in w.all_relations(A):
        assert (w.equiv(R, A) and w.anti(R)) == (R == ident)
        assert (w.equiv(R, A) and w.anti(R)) == (w.equiv(R, A) and w.refl(R, A) and w.anti(R) and w.trans(R) and R == ident)

# ---------------------------------------------------------------- counting by shape (verified)
A6s = list(range(1, 7))
shape6 = Counter(tuple(sorted(map(len, p), reverse=True)) for p in w.partitions(A6s))
assert shape6[(3, 3)] == 10 == comb(6, 3) // 2 and comb(6, 3) == 20
assert shape6[(3, 2, 1)] == 60 == comb(6, 3) * comb(3, 2)
assert shape6[(5, 1)] == 6 == comb(6, 1) and shape6[(4, 2)] == 15 == comb(6, 2)
assert shape6[(5, 1)] + shape6[(4, 2)] + shape6[(3, 3)] == 31 == sum(v for k, v in shape6.items() if len(k) == 2)
S = {}


def stirling(n, k):
    if (n, k) not in S:
        S[(n, k)] = 1 if k == 1 or k == n else stirling(n - 1, k - 1) + k * stirling(n - 1, k)
    return S[(n, k)]


assert stirling(6, 2) == 31 and stirling(5, 4) == 10 and stirling(5, 5) == 1
assert stirling(6, 5) == stirling(5, 4) + 5 * stirling(5, 5) == 15 == comb(6, 2)
assert sum(1 for p in w.partitions(A6s) if len(p) == 5) == 15

# ---------------------------------------------------------------- operations (verified)
B4 = [1, 2, 3, 4]
R1 = w.rel_of([[1, 2], [3, 4]])
R2 = w.rel_of([[1, 3], [2, 4]])
assert w.equiv(R1, B4) and w.equiv(R2, B4)
assert w.equiv(R1 & R2, B4) and R1 & R2 == {(a, a) for a in B4}
assert not w.trans(R1 | R2) and (2, 1) in R1 and (1, 3) in R2 and (2, 3) not in R1 | R2
assert (2, 1, 3) in w.broken_chains(R1 | R2)
eqs = [w.rel_of(p) for p in w.partitions(B4)]
assert len(eqs) == 15 and all(w.equiv(a & b, B4) for a in eqs for b in eqs)
assert sum(1 for a in eqs for b in eqs if not w.equiv(a | b, B4)) > 0

# ---------------------------------------------------------------- exam 19A-A-Q3c (verified)
Q = BANK["19A-A-Q3c"]
assert "|B|=2" in Q["question"] and "|C|=3" in Q["question"] and "7<n" in Q["question"] and Q.get("correctId") is None
assert "280" in Q["solution"] and r"\binom n2\cdot\binom{n-2}{3}" in Q["solution"]


def count(n):
    """the number of equivalence relations on {1..n} with a block of size 2 and a block of size 3 and exactly 3 blocks"""
    return sum(1 for p in w.partitions(range(n)) if len(p) == 3 and 2 in map(len, p) and 3 in map(len, p))


assert count(8) == 280 == comb(8, 2) * comb(6, 3) // 2 and comb(8, 2) * comb(6, 3) == 560
assert count(9) == 1260 == comb(9, 2) * comb(7, 3) == 36 * 35
assert count(10) == 2520 == comb(10, 2) * comb(8, 3) == 45 * 56
assert 8 - 5 == 3 and 9 - 5 == 4 and 10 - 5 == 5

# ---------------------------------------------------------------- figures
MLE = w.matrix("le", A4, on=LE, cell=74)
M6 = w.matrix("m6", A6, on=E6, cell=62, blocks=BL6)
MID = w.matrix("id", [1, 2, 3, 4], on={(a, a) for a in B4}, cell=74)
PROOF = wi.lines("pf", [
    ("1", "נניח", r"xRy"),
    ("2", "סימטריה", r"\Rightarrow\ yRx"),
    ("3", "אנטי-סימטריה", r"xRy\wedge yRx\ \Rightarrow\ x=y"),
], cls="small")
CNT = wi.lines("c", [
    ("1", "3+3", r"\binom63=20\ \Rightarrow\ 20\div2=10"),
    ("2", "3+2+1", r"\binom63\cdot\binom32=20\cdot3=60"),
    ("3", "בדיקה", r"6+15+10=31\ \ (5{+}1,\ 4{+}2,\ 3{+}3)"),
], cls="small")
STIR = wi.lines("st", [
    ("1", "הנוסחה", r"S(n,k)=S(n-1,k-1)+k\,S(n-1,k)"),
    ("2", "דוגמה", r"S(6,5)=S(5,4)+5\,S(5,5)=10+5=15"),
    ("3", "ישירות", r"\binom62=15"),
], cls="small")
INTER = wi.lines("in", [
    ("1", "רפלקסיבי", r"(a,a)\in R_1,\ (a,a)\in R_2"),
    ("2", "סימטרי", r"(a,b)\in R_1\cap R_2\Rightarrow(b,a)\in R_1\cap R_2"),
    ("3", "טרנזיטיבי", r"(a,c)\ \text{is in}\ R_1\ \text{and in}\ R_2"),
], cls="small")
TRI = {1: (120, 80), 2: (120, 280), 3: (420, 180)}
GU = w.digraph("gu", [1, 2, 3], on={(2, 1), (1, 3)}, miss={(2, 3)}, pos=TRI, w=560, h=360)
EXM = wi.lines("q", [
    ("b", "בוחרים $B$", r"\binom n2"),
    ("c", "בוחרים $C$", r"\binom{n-2}{3}"),
    ("d", "$D$ נקבע", r"|D|=n-5\ \ge3"),
    ("f", "לכן", r"\binom n2\binom{n-2}3"),
    ("n", "n=9", r"36\cdot35=1260"),
], cls="small")
EXT = wi.lines("t", [
    ("1", "n=8", r"|D|=3=|C|"),
    ("2", "ספירה כפולה", r"\binom82\binom63=28\cdot20=560"),
    ("3", "כל יחס פעמיים", r"560\div2=280"),
], cls="small")

STEM = ('<div class="qstem"><span class="qid">19A-A-Q3c</span><span class="nobr">$A=\\{1,2,\\dots,n\\}$</span>, '
        '<span class="nobr">$7<n$</span>. כמה יחסי שקילות $R$ על $A$ מקיימים '
        '<span class="nobr">$A/R=\\{B,C,D\\}$</span>, <span class="nobr">$|B|=2$</span> ו-<span class="nobr">$|C|=3$</span>?</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד מתי יחס שקילות הוא גם יחס סדר, איך סופרים יחסי שקילות לפי צורת החלוקה, ואילו פעולות שומרות על שקילות."),
    P("ובסוף נפתור שאלה אמיתית ממבחן.", hold=0.4),
], stage='<div class="kicker">R06 · יחסי שקילות וסדר</div><h1>שקילות מול סדר, וספירה</h1>'
         '<p>שקילות וסדר חלקי, ספירה לפי צורת החלוקה, ופעולות על יחסים.</p>', layout="title")

idea = Scene("idea", "שקילות או סדר", [
    P("יחס שקילות הוא רפלקסיבי, סימטרי וטרנזיטיבי. יחס סדר חלקי הוא רפלקסיבי, אנטי-סימטרי וטרנזיטיבי.", do=show("i-c1")),
    P("אנטי-סימטרי: אם $aRb$ וגם $bRa$, אז $a=b$. כלומר אסור זוג הפוך בין שני איברים שונים.", do=show("i-c2"),
      say="אנטי-סימטרי: אם אֵיי קשור לבִּי וגם בִּי קשור לאֵיי, אז אֵיי שווה לבִּי. כלומר אסור זוג הפוך בין שני איברים שונים."),
    P("למשל היחס 'קטן או שווה' על 1 עד 4. הנקודות על האלכסון ומעליו, ואין אף זוג הפוך.", do=show("le-diag"),
      say="למשל היחס קטן או שווה על אחת עד ארבע. הנקודות על האלכסון ומעליו, ואין אף זוג הפוך."),
    P("סימטרי הוא ההפך: כל זוג בא עם ההפוך שלו. ההפך לא מוביל לסתירה, אבל שני התנאים יחד חזקים מאוד.", do=show("i-c3")),
    P("לכן ביחס שקילות, מחלקה עם שני איברים שונים כבר שוברת את האנטי-סימטריה.", do=show("i-c4"), hold=0.4),
], stage=f'<div class="rl-col"><div class="rl-big">$a\\le b$</div>{MLE}</div>',
   panel=st.card("i-c1", "plain", "שקילות: רפלקסיבי, סימטרי, טרנזיטיבי.<br>סדר חלקי: רפלקסיבי, אנטי-סימטרי, טרנזיטיבי")
         + st.card("i-c2", "rule", "🔑 אנטי-סימטרי: $aRb\\wedge bRa\\Rightarrow a=b$")
         + st.card("i-c3", "plain", "סימטרי: $aRb\\Rightarrow bRa$ לכל זוג")
         + st.card("i-c4", "trap", "⚠️ מחלקה עם $a\\ne b$: $aRb$ וגם $bRa$, אין אנטי-סימטריה"))

ex1 = Scene("ex1", "דוגמה: האם זה סדר", [
    P("דוגמה: יחס שקילות על 1 עד 6, עם שלוש מחלקות: אחת ושתיים, שלוש לבד, וארבע חמש שש.", do=show("m6-blk-0", "m6-blk-1", "m6-blk-2"),
      say="דוגמה: יחס שקילות על אחת עד שש, עם שלוש מחלקות: אחת ושתיים, שלוש לבד, וארבע חמש שש."),
    P("בטבלה הוא נראה כמו ריבועים על האלכסון. האם זה יחס סדר חלקי?"),
    P("לא. $1R2$ וגם $2R1$, אבל $1\\ne2$. הזוג ההפוך קיים, ולכן אין אנטי-סימטריה.", do=show("m6-h-1-2", "m6-h-2-1", "x-c1"),
      say="לא. אחת קשור לשתיים וגם שתיים קשור לאחת, אבל אחת שונה משתיים. הזוג ההפוך קיים, ולכן אין אנטי-סימטריה."),
    P("ובמחלקה של 4, 5 ו-6 זה קורה שוב: 4 ו-5 קשורים בשני הכיוונים.", do=show("m6-h-4-5", "m6-h-5-4"),
      say="ובמחלקה של ארבע, חמש ושש זה קורה שוב: ארבע וחמש קשורים בשני הכיוונים."),
    P("מחלקה אחת עם שני איברים מספיקה. זו הסיבה שכמעט אף יחס שקילות אינו סדר חלקי.", do=show("x-c2"), hold=0.4),
], stage=f'<div class="rl-col">{M6}</div>',
   panel=st.card("x-c1", "trap", "✗ $1R2$ ו-$2R1$ עם $1\\ne2$: לא אנטי-סימטרי")
         + st.card("x-c2", "rule", "🔑 מחלקה עם שני איברים שונים $\\Rightarrow$ אינו סדר חלקי"))

ident = Scene("ident", "מתי שניהם", [
    P("אז מתי יחס שקילות הוא גם סדר חלקי? כשאין אף מחלקה עם שני איברים.", do=show("id-diag")),
    P("נוכיח. נניח $xRy$. מסימטריה גם $yRx$.", do=show("pf-1", "pf-2"),
      say="נוכיח. נניח שאִקְס קשור לוַואי. מסימטריה גם וַואי קשור לאִקְס."),
    P("ועכשיו אנטי-סימטריה נותנת $x=y$. לכן הזוגות היחידים ביחס הם זוגות מהצורה $(a,a)$.", do=show("pf-3", "y-c1"),
      say="ועכשיו אנטי-סימטריה נותנת אִקְס שווה וַואי. לכן הזוגות היחידים ביחס הם זוגות מהצורה אֵיי אֵיי."),
    P("זה יחס הזהות. הוא יחס שקילות וגם יחס סדר חלקי, וזה המקרה היחיד.", do=show("y-c2"), hold=0.4),
], stage=f'<div class="rl-row" style="gap:50px">{MID}<div class="rl-col" style="gap:20px">{PROOF}</div></div>',
   panel=st.card("y-c1", "rule", "🔑 שקילות + אנטי-סימטרי $\\Rightarrow$ $xRy$ רק כש-$x=y$")
         + st.card("y-c2", "ex", "שקילות וגם סדר חלקי $\\Longleftrightarrow$ יחס הזהות"))

count = Scene("count", "ספירה לפי צורה", [
    P("מספר יחסי השקילות על קבוצה שווה למספר החלוקות שלה. סופרים חלוקות לפי הצורה: גדלי הבלוקים."),
    P("שני בלוקים בני 3 על שישה איברים. בוחרים 3 מתוך 6: 20 אפשרויות.", do=show("c-1"),
      say="שני בלוקים בני שלושה על שישה איברים. בוחרים שלושה מתוך שישה: עשרים אפשרויות."),
    P("אבל כל חלוקה נספרה פעמיים: פעם דרך הבלוק הראשון, ופעם דרך השני. לכן מחלקים ב-2, ויש 10.", do=show("c-t1"),
      say="אבל כל חלוקה נספרה פעמיים: פעם דרך הבלוק הראשון, ופעם דרך השני. לכן מחלקים בשתיים, ויש עשר."),
    P("בגדלים שונים אין כפילות. בלוקים בגדלים 3, 2 ו-1: בוחרים 3 מתוך 6, ואז 2 מתוך 3 הנותרים.", do=show("c-2"),
      say="בגדלים שונים אין כפילות. בלוקים בגדלים שלוש, שתיים ואחת: בוחרים שלושה מתוך שישה, ואז שניים מתוך שלושת הנותרים."),
    P("20 כפול 3 הם 60 חלוקות. האחרון נקבע, ולכן אין עוד בחירה.", do=show("c-c1"),
      say="עשרים כפול שלוש הם שישים חלוקות. האחרון נקבע, ולכן אין עוד בחירה."),
    P("בדיקה: כל החלוקות של 6 איברים לשני בלוקים הן 6 ועוד 15 ועוד 10, יחד 31. מונים בשלוש הצורות.", do=show("c-3"),
      say="בדיקה: כל החלוקות של שישה איברים לשני בלוקים הן שש ועוד חמש עשרה ועוד עשר, יחד שלושים ואחת. הספירה לפי צורות מתאימה לספירה הישירה.",
      hold=0.4),
], stage=f'<div class="rl-col" style="gap:30px">{CNT}</div>',
   panel=st.card("c-t1", "trap", "⚠️ בגדלים שווים כל חלוקה נספרת פעמיים: מחלקים")
         + st.card("c-c1", "rule", "🔑 בגדלים שונים: בוחרים בלוק אחרי בלוק, והאחרון נקבע"))

stir = Scene("stir", "מספרי סטירלינג", [
    P("$S(n,k)$ הוא מספר החלוקות של $n$ איברים ל-$k$ בלוקים בדיוק. יש לו נוסחת נסיגה.", do=show("st-1"),
      say="אֶס של אֶן וקֵיי הוא מספר החלוקות של אֶן איברים לקֵיי בלוקים בדיוק. יש לו נוסחת נסיגה."),
    P("הסיבה: האיבר האחרון או עומד לבד, או מצטרף לאחד הבלוקים של חלוקה של האיברים האחרים.", do=show("s-c1")),
    P("לבד: חלוקה של $n-1$ איברים ל-$k-1$ בלוקים. מצטרף: $k$ בחירות של בלוק, כפול חלוקה ל-$k$ בלוקים.", do=show("s-c2"),
      say="לבד: חלוקה של אֶן פחות אחת איברים לקֵיי פחות אחת בלוקים. מצטרף: קֵיי בחירות של בלוק, כפול חלוקה לקֵיי בלוקים."),
    P("למשל, 6 איברים ל-5 בלוקים: ל-5 איברים ב-4 בלוקים יש 10 חלוקות, ו-5 כפול 1 מהצטרפות לבלוק.", do=show("st-2"),
      say="למשל, שישה איברים לחמישה בלוקים: לחמישה איברים בארבעה בלוקים יש עשר חלוקות, וחמש כפול אחת מהצטרפות לבלוק."),
    P("ביחד 15, וזה בדיוק מספר הדרכים לבחור את הזוג היחיד שנמצא באותו בלוק.", do=show("st-3"),
      say="ביחד חמש עשרה, וזה בדיוק מספר הדרכים לבחור את הזוג היחיד שנמצא באותו בלוק.", hold=0.4),
], stage=f'<div class="rl-col" style="gap:30px">{STIR}</div>',
   panel=st.card("s-c1", "rule", "🔑 האיבר האחרון: לבד, או מצטרף לבלוק קיים")
         + st.card("s-c2", "plain", "$S(n,k)=S(n-1,k-1)+k\\,S(n-1,k)$"))

ops = Scene("ops", "פעולות על יחסים", [
    P("ועכשיו פעולות על יחסי שקילות. חיתוך של שני יחסי שקילות הוא תמיד יחס שקילות.", do=show("in-1"),
      say="ועכשיו פעולות על יחסי שקילות. חיתוך של שני יחסי שקילות הוא תמיד יחס שקילות."),
    P("כל זוג של איבר עם עצמו נמצא בשניהם. וזוג שבחיתוך נמצא בשני היחסים, ולכן ההפוך שלו נמצא בשניהם.", do=show("in-2"),
      say="כל זוג של איבר עם עצמו נמצא בשניהם. וזוג שבחיתוך נמצא בשני היחסים, ולכן ההפוך שלו נמצא בשניהם."),
    P("באותו אופן שרשרת בחיתוך נסגרת בכל יחס בנפרד, ולכן בחיתוך.", do=show("in-3", "o-c1"),
      say="באותו אופן שרשרת בחיתוך נסגרת בכל יחס בנפרד, ולכן בחיתוך."),
    P("איחוד לא שומר. נקח על 1 עד 4 את החלוקות אחת ושתיים, שלוש וארבע, ואחת ושלוש, שתיים וארבע.", do=show("o-stem"),
      say="איחוד לא שומר. נקח על אחת עד ארבע את החלוקות אחת ושתיים, שלוש וארבע, ואחת ושלוש, שתיים וארבע."),
    P("ביחס הראשון $2R_1 1$, ובשני $1R_2 3$. באיחוד יש שרשרת מ-2 ל-1 ול-3.", do=show("gu"),
      say="ביחס הראשון שתיים קשור לאחת, ובשני אחת קשורה לשלוש. באיחוד יש שרשרת משתיים לאחת ולשלוש."),
    P("היא דורשת את $(2,3)$, והזוג הזה לא באף אחד משני היחסים. האיחוד אינו טרנזיטיבי.", do=show("gu-m-2-3", "o-c2"),
      say="היא דורשת את הזוג שתיים שלוש, והזוג הזה לא באף אחד משני היחסים. האיחוד אינו טרנזיטיבי.", hold=0.4),
], stage=f'<div class="rl-col" style="gap:20px">{INTER}<div id="o-stem" class="rl-big h">$\\{{1,2\\}},\\{{3,4\\}}\\quad\\{{1,3\\}},\\{{2,4\\}}$</div>'
         f'<div id="gu" class="h">{GU}</div></div>',
   panel=st.card("o-c1", "ex", "✓ $R_1\\cap R_2$ הוא תמיד יחס שקילות")
         + st.card("o-c2", "trap", "✗ $R_1\\cup R_2$ אינו טרנזיטיבי: $(2,3)$ חסר"))

examA = Scene("examA", "שאלה ממבחן", [
    P("שאלה ממבחן: $A$ היא 1 עד $n$, ו-$n$ גדול מ-7. כמה יחסי שקילות על $A$ הם עם שלוש מחלקות, בגודל 2, 3 ועוד אחת?",
      say="שאלה ממבחן: אֵיי היא אחת עד אֶן, ואֶן גדול משבע. כמה יחסי שקילות על אֵיי הם עם שלוש מחלקות, בגודל שתיים, שלוש ועוד אחת?"),
    P("יחס שקילות הוא חלוקה, ולכן סופרים חלוקות. בוחרים קודם את $B$: $\\binom n2$ אפשרויות.", do=show("q-b"),
      say="יחס שקילות הוא חלוקה, ולכן סופרים חלוקות. בוחרים קודם את בִּי: אֶן בוחרים שתיים אפשרויות."),
    P("אחר כך את $C$ מתוך $n-2$ האיברים הנותרים: $\\binom{n-2}{3}$.", do=show("q-c"),
      say="אחר כך את סִי מתוך אֶן פחות שתיים האיברים הנותרים: אֶן פחות שתיים בוחרים שלוש."),
    P("$D$ נקבע: בו כל השאר, $n-5$ איברים. וכיוון ש-$n$ גדול מ-7, בו לפחות שלושה.", do=show("q-d"),
      say="דִּי נקבע: בו כל השאר, אֶן פחות חמש איברים. וכיוון שאֶן גדול משבע, בו לפחות שלושה."),
    P("לכן התוצאה היא המכפלה של שני הבחירות. למשל $n=9$: 36 כפול 35, כלומר 1260.", do=show("q-f", "q-n", "e-c1"),
      say="לכן התוצאה היא המכפלה של שתי הבחירות. למשל אֶן שווה תשע: שלושים ושש כפול שלושים וחמש, כלומר אלף מאתיים ושישים.",
      hold=0.4),
], stage=f'<div class="rl-col" style="gap:30px">{EXM}</div>',
   panel=STEM + st.card("e-c1", "ex", "$n\\ge9$: $\\binom n2\\binom{n-2}{3}$ יחסים"))

examB = Scene("examB", "המלכודת: n שווה 8", [
    P("אבל זהירות בגבול: עבור $n=8$, ב-$D$ יש בדיוק 3 איברים, כמו ב-$C$.", do=show("t-1"),
      say="אבל זהירות בגבול: עבור אֶן שווה שמונה, בדִּי יש בדיוק שלושה איברים, כמו בסִי."),
    P("אז שני הבלוקים בני 3 הם באותו תפקיד. כל יחס נספר פעמיים: פעם עם כל אחד מהם בתפקיד $C$.", do=show("t-2"),
      say="אז שני הבלוקים בני שלושה הם באותו תפקיד. כל יחס נספר פעמיים: פעם עם כל אחד מהם בתפקיד סִי."),
    P("הנוסחה נותנת 560, אבל זה כפול. מחלקים ב-2, ויש 280 יחסי שקילות.", do=show("t-3", "e-c2"),
      say="הנוסחה נותנת חמש מאות ושישים, אבל זה כפול. מחלקים בשתיים, ויש מאתיים ושמונים יחסי שקילות."),
    P("ב-$n=9$ בלוק $D$ בן 4 איברים, והגדלים 2, 3 ו-4 שונים. אז אין כפילות והנוסחה נכונה.", do=show("e-c3"),
      say="באֶן שווה תשע, בלוק דִּי בן ארבעה איברים, והגדלים שתיים, שלוש וארבע שונים. אז אין כפילות והנוסחה נכונה."),
    P("ובדקנו: ספירה ישירה של כל החלוקות נותנת 280 עבור שמונה ו-1260 עבור תשע.", do=show("e-c4"),
      say="ובדקנו: ספירה ישירה של כל החלוקות נותנת מאתיים ושמונים עבור שמונה, ואלף מאתיים ושישים עבור תשע.", hold=0.5),
], stage=f'<div class="rl-col" style="gap:30px">{EXT}</div>',
   panel=st.card("e-c2", "ex", "$n=8$: $280$ יחסים, לא $560$")
         + st.card("e-c3", "rule", "🔑 גדלים שונים: הנוסחה; שני גדלים שווים: מחלקים ב-2")
         + st.card("e-c4", "plain", "ספירה ישירה: $n=8\\to280$, $n=9\\to1260$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: יחס שקילות הוא גם סדר חלקי רק אם הוא יחס הזהות.", do=show("r-1")),
    P("סופרים יחסי שקילות לפי צורת החלוקה: בוחרים בלוק אחרי בלוק, ומחלקים כשיש גדלים שווים.", do=show("r-2")),
    P("חיתוך של יחסי שקילות הוא יחס שקילות, ואיחוד לא בהכרח.", do=show("r-3")),
    P("נתראה ברמה הבאה.", hold=0.6),
], stage=f'<div class="rl-col"><div class="rl-big">$\\binom63\\div2=10$</div><div class="rl-big">$\\binom63\\binom32=60$</div></div>',
   panel=st.card("r-1", "rule", "🔑 שקילות וגם סדר חלקי $\\Rightarrow$ יחס הזהות")
         + st.card("r-2", "rule", "🔑 צורת חלוקה: בוחרים בלוקים, ומחלקים בגדלים שווים")
         + st.card("r-3", "trap", "⚠️ חיתוך שומר על שקילות, איחוד לא"))

VIDEO = Video("R06", "relations", "שקילות מול סדר, וספירה",
              [title, idea, ex1, ident, count, stir, ops, examA, examB, recap], bank={"19A-A-Q3c": None})
