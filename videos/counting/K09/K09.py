# -*- coding: utf-8 -*-
"""K09 · בוס: שאלות מבחן אמיתיות — video script (build: tools/video/vid.py K09). Boss walkthrough of three exam items.

Source: courses/counting/C09.js (boss: true; goal: the counting question as it appears in the exam). Exam anchors:
(1) 18A-B-Q4b (words over {a,...,f}: ending in "ef", 4 different letters without order, and 6 different letters with the
block "abc" and first letter a or d: 36, 15, 12); (2) 20A-A-Q4b part (1) (non-strictly increasing f:{1..6}->{1..4}:
C(9,3) = 84; part (2), onto functions, belongs to the functions course and is not solved); (3) 18B-A-Q2c (f(n) =
sum C(n,k)(2^k 3^k + 5^n) = 7^n + 10^n, and f = O(11^n)). None of them is a quiz or boss id of any course.
Not used on purpose: the six boss items 18A-A-Q4b, 18B-A-Q4c, 18B-A-Q4a, 19A-B-Q4b, 19A-B-Q3c, 23A-A-Q4c (18A-B-Q4b
is the version sibling of 18A-A-Q4b with other letters and numbers: the parts here use ending "ef", unordered choice
and the block "abc", none of which appears in the boss item), 20A-A-Q4a (a twin of the C03 and C08 quiz methods),
20A-A-Q2b (K01's anchor), 18A-A-Q4a (a twin of the C08 quiz items), every C01-C08 quiz item, and the other videos'
anchors (K01..K08, F04, F06, F08: 19A-B-Q1e, 19S-A-Q4c, 19S-A-Q1e).
Every count is brute-forced with itertools; the sums are checked for n up to 12.
"""
import math
from itertools import product, permutations
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_counting as w

A6 = "abcdef"

# ---------------------------------------------------------------- exam 18A-B-Q4b (verified)
Q1 = BANK["18A-B-Q4b"]
assert "36" in Q1["solution"] and "15" in Q1["solution"] and "12" in Q1["solution"] and Q1.get("correctId") is None
assert len([x for x in product(A6, repeat=4) if x[2] == "e" and x[3] == "f"]) == 6 * 6 == 36
assert len([x for x in product(A6, repeat=4) if "".join(x).endswith("ef")]) == 36
assert len({frozenset(s) for s in permutations(A6, 4)}) == math.comb(6, 4) == math.comb(6, 2) == 15
assert len(list(permutations(A6, 4))) == 360                        # the trap: order counted
words3 = [p for p in permutations(A6) if "abc" in "".join(p) and p[0] in "ad"]
assert len(words3) == 12 == 6 + 6
assert len([p for p in words3 if p[0] == "a"]) == 6 == math.factorial(3)
assert len([p for p in words3 if p[0] == "d"]) == 6 == math.factorial(3)
assert len([p for p in permutations(A6) if "abc" in "".join(p)]) == 24 == math.factorial(4)

# ---------------------------------------------------------------- exam 20A-A-Q4b (1) (verified)
Q2 = BANK["20A-A-Q4b"]
assert "84" in Q2["solution"] and Q2.get("correctId") is None
inc = [f for f in product(range(1, 5), repeat=6) if all(f[i] <= f[i + 1] for i in range(5))]
assert len(inc) == math.comb(9, 3) == 84
assert not [f for f in product(range(1, 5), repeat=6) if all(f[i] < f[i + 1] for i in range(5))]   # strictly: none
cnt = lambda f: tuple(f.count(j) for j in range(1, 5))
assert len({cnt(f) for f in inc}) == 84                              # f -> (x1..x4) is one-to-one
assert cnt((1, 1, 3, 3, 3, 4)) == (2, 0, 3, 1) and sum(cnt((1, 1, 3, 3, 3, 4))) == 6
assert len([x for x in product(range(7), repeat=4) if sum(x) == 6]) == 84
assert all(any(cnt(f) == x for f in inc) for x in product(range(7), repeat=4) if sum(x) == 6)
assert 4**6 == 4096                                                  # the trap: all functions

# ---------------------------------------------------------------- exam 18B-A-Q2c (verified)
Q3 = BANK["18B-A-Q2c"]
assert "7^n" in Q3["solution"] and "10^n" in Q3["solution"] and Q3.get("correctId") is None
for m in range(0, 13):
    fm = sum(math.comb(m, j) * (2**j * 3**j + 5**m) for j in range(m + 1))
    assert sum(math.comb(m, j) * 6**j for j in range(m + 1)) == 7**m
    assert 5**m * sum(math.comb(m, j) for j in range(m + 1)) == 10**m
    assert fm == 7**m + 10**m
    assert fm <= 2 * 10**m <= 2 * 11**m
assert 7**3 + 10**3 == 1343 and sum(math.comb(3, j) * (6**j + 125) for j in range(4)) == 1343
assert sum(math.comb(3, j) * (6**j + 5) for j in range(4)) != 1343  # the trap: 5 instead of 5^n inside the sum

# ---------------------------------------------------------------- figures
S1 = w.slots("s1", ["6", "6", "e", "f"], labels=["אות 1", "אות 2", "אות 3", "אות 4"], fixed=(2, 3),
             result="$6\\cdot6\\cdot1\\cdot1=36$")
B1 = w.blocks("b1", [["a", "b", "c"], ["d"], ["e"], ["f"]], result="$3!=6$", caption="מתחילה ב-a")
B2 = w.blocks("b2", [["d"], ["a", "b", "c"], ["e"], ["f"]], result="$3!=6$", caption="מתחילה ב-d")
SB = w.stars("sb", [("**||***|*", "$(2,0,3,1)$"), ("|*****|*|", "$(0,5,1,0)$")])

STEM1 = ('<div class="qstem"><span class="qid">18A-B-Q4b</span>$A=\\{a,b,c,d,e,f\\}$. כמה מילים: (1) ב-4 אותיות המסתיימות '
         'ברצף $ef$; (2) ב-4 אותיות שונות, בלי חשיבות לסדר; (3) ב-6 אותיות שונות עם הרצף $abc$ והאות הראשונה $a$ או $d$?</div>')
STEM2 = ('<div class="qstem"><span class="qid">20A-A-Q4b</span>כמה פונקציות $f:\\{1,\\dots,6\\}\\to\\{1,2,3,4\\}$ '
         'הן עולות, כלומר $f(1)\\le f(2)\\le\\dots\\le f(6)$?</div>')
STEM3 = ('<div class="qstem"><span class="qid">18B-A-Q2c</span>חשבו '
         '<span class="nobr">$f(n)=\\sum_{k=0}^{n}\\binom nk\\left(2^k3^k+5^n\\right)$</span> והראו ש-$f(n)=O(11^n)$.</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נפתור שלוש שאלות אמיתיות ממבחנים, אחת אחרי השנייה."),
    P("בכל שאלה נשאל את אותן שאלות: סדר, חזרות, מקום מוגבל, משלים, ובינום."),
    P("ובכל שאלה נראה את המלכודת.", hold=0.4),
], stage='<div class="kicker">K09 · ספירה וסכומים</div><h1>בוס: שאלות מבחן אמיתיות</h1>'
         '<p>שלוש שאלות, חמש שאלות מכוונות, ומלכודת אחת בכל שאלה.</p>', layout="title")

recipe = Scene("recipe", "שואלים לפני שמתחילים", [
    P("קודם שואלים: האם הסדר חשוב? מילים וסידורים מול בחירה.", do=show("c-1")),
    P("אחר כך: האם מותר לחזור? ואם יש מקום מוגבל, מתחילים ממנו.", do=show("c-2")),
    P("יש תנאי שקל לספור את המשלים שלו? או סכום שנראה כמו בינום?", do=show("c-3")),
    P("ורק אז בוחרים נוסחה. קודם סופרים איך בונים את העצם.", do=show("c-4"), hold=0.4),
], stage='<div class="kt-stack" style="gap:30px">'
         '<div id="c-1" class="kt-eq h" style="direction:rtl">הסדר חשוב? מילים, או בחירה</div>'
         '<div id="c-2" class="kt-eq h" style="direction:rtl">חזרות? מקום מוגבל קודם</div>'
         '<div id="c-3" class="kt-eq h" style="direction:rtl">משלים? בינום?</div></div>',
   panel=st.card("c-4", "rule", "🔑 קודם בונים את העצם, ורק אז בוחרים נוסחה"))

q1a = Scene("q1a", "שאלה 1: סעיפים (1) ו-(2)", [
    P("שאלה ראשונה: מילים מהאותיות $a$ עד $f$. סעיף אחד: ארבע אותיות, והמילה מסתיימת ב-$ef$.", do=show("s1-v2", "s1-v3"),
      say="שאלה ראשונה: מילים מהאותיות אֵיי עד אֶף. סעיף אחד: ארבע אותיות, והמילה מסתיימת באִי אֶף."),
    P("שני המקומות האחרונים קבועים. לכל אחד משני הראשונים יש שש אפשרויות.", do=show("s1-v0", "s1-v1")),
    P("עקרון הכפל: שש כפול שש, 36 מילים.", do=show("s1-t0", "s1-t1", "s1-t2", "s1-eq")),
    P("סעיף שתיים: ארבע אותיות שונות, בלי חשיבות לסדר.", do=show("p-1")),
    P("בלי סדר זו בחירה: מתוך שש אותיות בוחרים ארבע. שש מעל ארבע, שזה גם שש מעל שתיים, 15.",
      do=show("p-2", "e1-c")),
    P("המלכודת: לכתוב שש כפול חמש כפול ארבע כפול שלוש, 360. זו הנוסחה למילים עם חשיבות לסדר.",
      do=show("e1-t"), hold=0.4),
], stage=f'<div class="kt-stack" style="gap:30px">{S1}'
         '<div id="p-1" class="kt-eq h" style="direction:rtl">4 אותיות שונות, בלי סדר</div>'
         '<div id="p-2" class="kt-eq h">$\\binom64=\\binom62=15$</div></div>',
   panel=STEM1
         + st.card("e1-c", "ex", "<b>תשובות</b>: (1) 36, (2) 15")
         + st.card("e1-t", "trap", "⚠️ $6\\cdot5\\cdot4\\cdot3=360$ סופר סדר. בלי סדר: $\\binom64=15$"))

q1b = Scene("q1b", "שאלה 1: סעיף (3)", [
    P("סעיף שלוש: שש אותיות שונות, עם הרצף $abc$, והאות הראשונה היא $a$ או $d$.",
      say="סעיף שלוש: שש אותיות שונות, עם הרצף אֵיי בִּי סִי, והאות הראשונה היא אֵיי או דִּי."),
    P("נפצל לפי האות הראשונה. אם היא $a$, הרצף $abc$ חייב להיות בתחילת המילה.", do=show("b1-g0", "b1-g1", "b1-g2", "b1-g3"),
      say="נפצל לפי האות הראשונה. אם היא אֵיי, הרצף אֵיי בִּי סִי חייב להיות בתחילת המילה."),
    P("נשארות $d$, $e$ ו-$f$ בכל סדר: שלוש עצרת, שש מילים.", do=show("b1-eq"),
      say="נשארות דִּי, אִי ואֶף בכל סדר: שלוש עצרת, שש מילים."),
    P("אם האות הראשונה היא $d$, מדביקים את $abc$ לבלוק, ומסדרים אחריה את הבלוק, $e$ ו-$f$.",
      do=show("b2-g0", "b2-g1", "b2-g2", "b2-g3"),
      say="אם האות הראשונה היא דִּי, מדביקים את אֵיי בִּי סִי לבלוק, ומסדרים אחריה את הבלוק, אִי ואֶף."),
    P("שלוש יחידות, שלוש עצרת, שש מילים. הרצף ב-$abc$ בסדר קבוע, ולכן אין לו סידור פנימי.", do=show("b2-eq"),
      say="שלוש יחידות, שלוש עצרת, שש מילים. הרצף אֵיי בִּי סִי בסדר קבוע, ולכן אין לו סידור פנימי."),
    P("שני המקרים זרים, ולכן מחברים: שש ועוד שש, 12 מילים.", do=show("q1-sum", "e1b-c")),
    P("המלכודת: להכפיל בשלוש עצרת בגלל ״הסידור הפנימי״. הרצף $abc$ נתון, ולא מסדרים אותו.",
      do=show("e1b-t"), hold=0.4,
      say="המלכודת: להכפיל בשלוש עצרת בגלל הסידור הפנימי. הרצף אֵיי בִּי סִי נתון, ולא מסדרים אותו."),
], stage=f'<div class="kt-stack" style="gap:24px">{B1}{B2}'
         '<div id="q1-sum" class="kt-eq h">$6+6=12$</div></div>',
   panel=STEM1
         + st.card("e1b-c", "ex", "<b>תשובה</b>: (3) 12 מילים")
         + st.card("e1b-t", "trap", "⚠️ רצף בסדר נתון: אין סידור פנימי"))

q2 = Scene("q2", "שאלה 2", [
    P("שאלה שנייה: כמה פונקציות מאחת עד שש, אל אחת עד ארבע, הן עולות? כל ערך לא קטן מהקודם.",
      say="שאלה שנייה: כמה פונקציות מקבוצה של שישה איברים אל קבוצה של ארבעה הן עולות? כל ערך לא קטן מהקודם."),
    P("עולה ממש היא בלתי אפשרית: שישה ערכים שונים לא נכנסים בארבעה.", do=show("q2-1")),
    P("אבל עולה, בלי ממש, אפשרית. הפונקציה נקבעת לפי כמה פעמים מופיע כל ערך.", do=show("q2-2")),
    P("למשל, אחת פעמיים, שתיים אף פעם, שלוש שלוש פעמים, וארבע פעם אחת. אחרי שקובעים ספירות, הסדר נקבע.",
      do=show("sb-r0", "sb-k0")),
    P("לכן סופרים פתרונות של המשוואה: סכום ארבע ספירות שווה שש, בשלמים אי-שליליים.", do=show("q2-3", "sb-r1", "sb-k1")),
    P("כוכבים וקווים: שישה כוכבים ושלושה קווים. תשע עמדות, ובוחרים איפה הקווים.", do=show("q2-4")),
    P("תשע מעל שלוש, 84 פונקציות.", do=show("e2-c")),
    P("המלכודת: לענות ארבע בחזקת שש, 4096. זו כל הפונקציות, גם אלה שלא עולות.", do=show("e2-t"), hold=0.4),
], stage=f'<div class="kt-stack" style="gap:26px">{SB}'
         '<div id="q2-1" class="kt-eq h" style="direction:rtl">עולה ממש: דרושים 6 ערכים שונים, ויש רק 4</div>'
         '<div id="q2-2" class="kt-eq h">$f=1,1,3,3,3,4\\ \\longleftrightarrow\\ (2,0,3,1)$</div>'
         '<div id="q2-3" class="kt-eq h">$x_1+x_2+x_3+x_4=6$</div>'
         '<div id="q2-4" class="kt-eq h">$\\binom{6+3}{3}=\\binom93=84$</div></div>',
   panel=STEM2
         + st.card("e2-c", "ex", "<b>תשובה</b>: $\\binom93=84$")
         + st.card("e2-t", "trap", "⚠️ $4^6=4096$ סופר את כל הפונקציות"))

q3a = Scene("q3a", "שאלה 3: חישוב הסכום", [
    P("שאלה שלישית: חשבו את הסכום של $n$ מעל $k$, כפול, בסוגריים, שתיים בחזקת $k$ כפול שלוש בחזקת $k$ ועוד חמש בחזקת $n$.",
      say="שאלה שלישית: חשבו את הסכום של אֶן מעל קֵיי, כפול, בסוגריים, שתיים בחזקת קֵיי כפול שלוש בחזקת קֵיי, "
          "ועוד חמש בחזקת אֶן."),
    P("מפצלים לשני סכומים. בראשון, שתיים בחזקת $k$ כפול שלוש בחזקת $k$ הם שש בחזקת $k$.", do=show("q3-1"),
      say="מפצלים לשני סכומים. בראשון, שתיים בחזקת קֵיי כפול שלוש בחזקת קֵיי הם שש בחזקת קֵיי."),
    P("לפי הבינום עם $a=6$: שש ועוד אחת, בחזקת $n$, כלומר שבע בחזקת $n$.", do=show("q3-2"),
      say="לפי הבינום עם אֵיי שווה שש: שש ועוד אחת, בחזקת אֶן, כלומר שבע בחזקת אֶן."),
    P("בשני, חמש בחזקת $n$ לא תלוי ב-$k$, ולכן מוציאים אותו החוצה.", do=show("q3-3"),
      say="בשני, חמש בחזקת אֶן לא תלוי בקֵיי, ולכן מוציאים אותו החוצה."),
    P("נשאר הסכום של $n$ מעל $k$, וזה $2^n$, כל תתי-הקבוצות. חמש בחזקת $n$ כפול שתיים בחזקת $n$, זה עשר בחזקת $n$.",
      do=show("q3-4", "e3a-c"),
      say="נשאר הסכום של אֶן מעל קֵיי, וזה שתיים בחזקת אֶן, כל תתי-הקבוצות. חמש בחזקת אֶן כפול שתיים בחזקת אֶן, "
          "זה עשר בחזקת אֶן."),
    P("המלכודת: לחשוב ש-$5^n$ הוא חמש בחזקת $k$, ולהפעיל עליו את הבינום. הוא קבוע ביחס ל-$k$.",
      do=show("e3a-t"), hold=0.4,
      say="המלכודת: לחשוב שחמש בחזקת אֶן הוא חמש בחזקת קֵיי, ולהפעיל עליו את הבינום. הוא קבוע ביחס לקֵיי."),
], stage='<div class="kt-stack" style="gap:26px">'
         '<div id="q3-1" class="kt-eq h">$\\sum\\binom nk6^k+5^n\\sum\\binom nk$</div>'
         '<div id="q3-2" class="kt-eq h">$\\sum_{k=0}^{n}\\binom nk6^k=(6+1)^n=7^n$</div>'
         '<div id="q3-3" class="kt-eq h">$\\sum_{k=0}^{n}\\binom nk5^n=5^n\\sum_{k=0}^{n}\\binom nk$</div>'
         '<div id="q3-4" class="kt-eq h">$5^n\\cdot2^n=10^n$</div></div>',
   panel=STEM3
         + st.card("e3a-c", "ex", "<b>תוצאה</b>: $f(n)=7^n+10^n$")
         + st.card("e3a-t", "trap", "⚠️ $5^n$ לא תלוי ב-$k$: מוציאים אותו מהסכום"))

q3b = Scene("q3b", "שאלה 3: סימון O", [
    P("עכשיו צריך להראות ש-$f(n)$ הוא $O(11^n)$. כלומר קבוע $c$ ו-$n_0$ שעובדים.",
      say="עכשיו צריך להראות שאֶף של אֶן הוא או גדולה של אחת עשרה בחזקת אֶן. כלומר קבוע סִי ואֶן אפס שעובדים."),
    P("שבע בחזקת $n$ קטן או שווה לעשר בחזקת $n$, ולכן $f(n)$ לכל היותר פעמיים עשר בחזקת $n$.", do=show("q4-1"),
      say="שבע בחזקת אֶן קטן או שווה לעשר בחזקת אֶן, ולכן אֶף של אֶן לכל היותר פעמיים עשר בחזקת אֶן."),
    P("ועשר בחזקת $n$ קטן או שווה לאחת עשרה בחזקת $n$.", do=show("q4-2"),
      say="ועשר בחזקת אֶן קטן או שווה לאחת עשרה בחזקת אֶן."),
    P("לכן הקבוע הוא שתיים, ו-$n_0$ הוא אפס. אי השוויון נכון לכל $n$.", do=show("e3b-c"),
      say="לכן הקבוע הוא שתיים, ואֶן אפס הוא אפס. אי השוויון נכון לכל אֶן."),
    P("מסקנה: $f(n)$ הוא $O(11^n)$. כותבים את הקבוע ואת $n_0$ במפורש, כי זה מה שמבקשת ההגדרה.", do=show("q4-3"),
      say="מסקנה: אֶף של אֶן הוא או גדולה של אחת עשרה בחזקת אֶן. כותבים את הקבוע ואת אֶן אפס במפורש, כי זה מה שמבקשת ההגדרה.",
      hold=0.4),
], stage='<div class="kt-stack" style="gap:30px">'
         '<div id="q4-1" class="kt-eq h">$f(n)=7^n+10^n\\le2\\cdot10^n$</div>'
         '<div id="q4-2" class="kt-eq h">$2\\cdot10^n\\le2\\cdot11^n$</div>'
         '<div id="q4-3" class="kt-eq h">$c=2,\\ n_0=0\\ \\Rightarrow\\ f(n)=O(11^n)$</div></div>',
   panel=STEM3
         + st.card("e3b-c", "rule", "🔑 $f(n)\\le c\\,g(n)$ לכל $n\\ge n_0$, עם $c=2$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: בשאלת מילים קוראים מה קבוע, מה חופשי, והאם הסדר נספר.", do=show("r-1")),
    P("רצף מדביקים לבלוק, ובחירה בלי סדר היא ״מעל״. פונקציה עולה נקבעת לפי ספירות, וזה כוכבים וקווים.", do=show("r-2")),
    P("וסכום עם $\\binom nk$ הוא בינום: מפצלים, מוציאים קבועים, ואז מראים $O$ עם קבוע.", do=show("r-3"),
      say="וסכום עם אֶן מעל קֵיי הוא בינום: מפצלים, מוציאים קבועים, ואז מראים או גדולה עם קבוע."),
    P("קראו טוב, ספרו את העצם, ובדקו את המלכודת. בהצלחה במבחן.", do=show("r-4"), hold=0.6),
], stage='<div class="kt-stack"><div class="kt-big" style="direction:rtl">קודם סופרים את העצם, ואז בוחרים נוסחה</div></div>',
   panel=st.card("r-1", "rule", "🔑 מה קבוע? מה חופשי? האם הסדר נספר?")
         + st.card("r-2", "rule", "🔑 בלוק, $\\binom nk$, כוכבים וקווים")
         + st.card("r-3", "rule", "🔑 $\\sum\\binom nka^k=(a+1)^n$, ו-$O$ עם קבוע")
         + st.card("r-4", "trap", "⚠️ בכל שאלה: בדקו את המלכודת"))

VIDEO = Video("K09", "counting", "בוס: שאלות מבחן אמיתיות", [title, recipe, q1a, q1b, q2, q3a, q3b, recap],
              bank={"18A-B-Q4b": None, "20A-A-Q4b": None, "18B-A-Q2c": None})
