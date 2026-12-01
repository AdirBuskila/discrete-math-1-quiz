# -*- coding: utf-8 -*-
"""K05 · בלוקים, סמיכות וסדר יחסי — video script (build: tools/video/vid.py K05).

Source: courses/counting/C05.js (lesson + goal). Exam anchor: 19S-A-Q4f (permutations of {1,...,6} with 1,2,3
adjacent: 4!·3! = 144), which no guided quiz uses. Not used on purpose: 20A-A-Q2a (its part (2), "1 before 2" in
{1..7}, is exactly the C05-Q4 quiz item), every C05 quiz item ({1,2} adjacent in 6, {1,2,3,4} adjacent in 7, "cd" in
6 letters, 1 before 2 in 7, three couples), the lesson example ({1,2} adjacent in 5) and the boss item 18A-A-Q4b.
Worked examples (new): permutations of {1,...,6} with {1,2} adjacent and {3,4} adjacent (4!·2!·2! = 96);
permutations of {a,...,f} with a before b before c, not necessarily adjacent (6!/3! = 120). Every count is
brute-forced with itertools and asserted.
"""
import math
from itertools import permutations
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_counting as w


def adjacent(p, items):
    """the elements of items occupy consecutive positions of p (in any order)"""
    pos = sorted(p.index(x) for x in items)
    return pos[-1] - pos[0] == len(items) - 1


# ---------------------------------------------------------------- numbers (brute force)
P6 = list(permutations(range(1, 7)))
two_blocks = [p for p in P6 if adjacent(p, (1, 2)) and adjacent(p, (3, 4))]
assert len(two_blocks) == math.factorial(4) * 2 * 2 == 96
assert len([p for p in P6 if adjacent(p, (1, 2)) and adjacent(p, (3, 4)) and p.index(1) < p.index(2)]) == 48

L6 = list(permutations("abcdef"))
abc = [p for p in L6 if p.index("a") < p.index("b") < p.index("c")]
assert len(abc) == math.factorial(6) // math.factorial(3) == 120
for order in permutations("abc"):                                       # every relative order is equally common
    assert len([p for p in L6 if [x for x in p if x in "abc"] == list(order)]) == 120

# exam 19S-A-Q4f
Q = BANK["19S-A-Q4f"]
assert "144" in Q["solution"] and Q.get("correctId") is None
blk = [p for p in P6 if adjacent(p, (1, 2, 3))]
assert len(blk) == math.factorial(4) * math.factorial(3) == 144
assert len([p for p in P6 if "".join(map(str, p)).find("123") >= 0]) == 24          # the trap: no inner order

# ---------------------------------------------------------------- figures
B1 = w.blocks("b1", [["1", "2"], ["3", "4"], ["5"], ["6"]], result="$4!\\cdot2!\\cdot2!=24\\cdot2\\cdot2=96$",
              caption="ארבע יחידות")
B2 = w.blocks("b2", [["1", "2", "3"], ["4"], ["5"], ["6"]], result="$4!\\cdot3!=24\\cdot6=144$",
              caption="ארבע יחידות")
ORD = w.table("od", [["$a\\,b\\,c$", "✓"], ["$a\\,c\\,b$", ""], ["$b\\,a\\,c$", ""], ["$b\\,c\\,a$", ""],
                     ["$c\\,a\\,b$", ""], ["$c\\,b\\,a$", ""]], ["הסדר של $a,b,c$", ""])

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>תהי $A=\\{{1,2,3,4,5,6\\}}$. מהו מספר התמורות של $A$ '
        'שבהן המספרים $1,2,3$ נמצאים בסמיכות?</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נספור תמורות עם תנאים: איברים שחייבים להיות צמודים, ואיברים שחייבים להופיע בסדר מסוים."),
    P("נכיר את שיטת הבלוק, ואת טיעון הסימטריה."),
    P("ובסוף נפתור שאלה אמיתית ממבחן.", hold=0.4),
], stage='<div class="kicker">K05 · ספירה וסכומים</div><h1>בלוקים, סמיכות וסדר יחסי</h1>'
         '<p>מדביקים איברים צמודים ליחידה אחת, וסופרים סדר יחסי לפי סימטריה.</p>', layout="title")

block = Scene("block", "שיטת הבלוק", [
    P("כמה תמורות של אחת עד שש יש, שבהן אחת ושתיים צמודים, וגם שלוש וארבע צמודים?"),
    P("את אחת ושתיים מדביקים ליחידה אחת, וגם את שלוש וארבע. עכשיו יש ארבע יחידות: שני בלוקים, חמש ושש.",
      do=show("b1-g0", "b1-g1", "b1-g2", "b1-g3")),
    P("ארבע יחידות מסדרים בשורה בארבע עצרת דרכים, 24.", do=show("k-1")),
    P("אבל בתוך כל בלוק יש עוד בחירה: אחת שתיים, או שתיים אחת. וכך גם בבלוק השני.", do=show("k-2")),
    P("לכן מכפילים בסידור הפנימי של כל בלוק: 24 כפול שתיים כפול שתיים, 96 תמורות.", do=show("b1-eq", "k-c")),
    P("ואם בלוק חייב להופיע בסדר קבוע, למשל אחת ואז שתיים, אין לו סידור פנימי, והגורם שלו הוא אחת.",
      do=show("k-t"), hold=0.3),
], stage=f'<div class="kt-stack" style="gap:34px">{B1}'
         '<div id="k-1" class="kt-eq h" style="direction:rtl">סידורי היחידות: $4!=24$</div>'
         '<div id="k-2" class="kt-eq h" style="direction:rtl">פנים כל בלוק: $2!=2$</div></div>',
   panel=st.card("k-c", "rule", "🔑 <b>בלוק</b>: מדביקים, סופרים סידורים של היחידות, ומכפילים בסידורים <b>הפנימיים</b> של כל בלוק")
         + st.card("k-t", "trap", "⚠️ רצף בסדר נתון: אין סידור פנימי"))

order = Scene("order", "סדר יחסי", [
    P("עכשיו תמורות של שש האותיות $a$ עד $f$, שבהן $a$ לפני $b$, ו-$b$ לפני $c$. לאו דווקא צמודים.",
      say="עכשיו תמורות של שש האותיות, אֵיי עד אֶף, שבהן אֵיי לפני בִּי, ובִּי לפני סִי. לאו דווקא צמודים."),
    P("נסתכל רק על הסדר שבו שלוש האותיות האלה מופיעות. יש שישה סדרים אפשריים.",
      do=show(*[f"od-r{j}" for j in range(6)])),
    P("אם מחליפים בין האותיות בכל התמורות, כל סדר הופך לסדר אחר. לכן כל ששת הסדרים מופיעים באותה כמות של תמורות.",
      do=show("o-c")),
    P("והסדר שאנחנו רוצים הוא אחד מתוך שישה: שש עצרת חלקי שלוש עצרת, 120 תמורות.", do=show("o-1")),
    P("באותו אופן, ״אחד לפני שני״ מתקיים בדיוק בחצי מהתמורות.", do=show("o-2"), hold=0.3),
], stage=f'<div class="kt-stack" style="gap:26px">{ORD}'
         '<div id="o-1" class="kt-eq h">$\\frac{6!}{3!}=\\frac{720}{6}=120$</div></div>',
   panel=st.card("o-c", "rule", "🔑 <b>סימטריה</b>: כל הסדרים היחסיים של $m$ איברים מופיעים באותה כמות של תמורות")
         + st.card("o-2", "rule", "🔑 סדר יחסי קבוע של $m$ איברים: $\\frac{n!}{m!}$"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: כמה תמורות של אחת עד שש יש, שבהן המספרים אחת, שתיים ושלוש נמצאים בסמיכות?"),
    P("״בסמיכות״ פירושו שהשלושה צמודים, באיזה סדר שהוא. מדביקים אותם לבלוק אחד.", do=show("b2-g0")),
    P("ועוד שלושה מספרים בודדים: ארבע, חמש ושש. ביחד ארבע יחידות, וארבע עצרת סידורים.",
      do=show("b2-g1", "b2-g2", "b2-g3", "x-1")),
    P("בתוך הבלוק אחת, שתיים ושלוש מסודרים בשלוש עצרת דרכים, שש.", do=show("x-2")),
    P("עקרון הכפל: 24 כפול שש, 144 תמורות.", do=show("b2-eq", "e-c")),
    P("המלכודת: לשכוח את הסידור הפנימי, ולענות 24. זו התשובה רק אם השלושה חייבים להופיע בסדר אחת, שתיים, שלוש.",
      do=show("e-t")),
    P("השאלה לא קבעה סדר, ולכן הסידור הפנימי נספר.", hold=0.4),
], stage=f'<div class="kt-stack" style="gap:34px">{B2}'
         '<div id="x-1" class="kt-eq h" style="direction:rtl">סידורי היחידות: $4!=24$</div>'
         '<div id="x-2" class="kt-eq h" style="direction:rtl">פנים הבלוק: $3!=6$</div></div>',
   panel=STEM
         + st.card("e-c", "ex", "<b>תשובה</b>: $4!\\cdot3!=144$")
         + st.card("e-t", "trap", "⚠️ $4!=24$ שוכח את הסידור הפנימי"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: איברים צמודים מדביקים לבלוק, וסופרים את סידורי היחידות.", do=show("r-1")),
    P("ואז מכפילים בסידורים הפנימיים של כל בלוק, אלא אם הסדר בתוכו נתון.", do=show("r-2")),
    P("וסדר יחסי, לאו דווקא צמוד, סופרים בסימטריה: מחלקים במספר הסדרים האפשריים.", do=show("r-3")),
    P("קראו טוב: ״בסמיכות״, ״רצף״, או ״לפני״? נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage='<div class="kt-stack"><div class="kt-big" style="direction:rtl">(מספר היחידות)! × הסידורים הפנימיים</div>'
         '<div class="kt-big">$\\frac{n!}{m!}$</div></div>',
   panel=st.card("r-1", "rule", "🔑 צמודים: בלוק, ואז סידורי היחידות")
         + st.card("r-2", "rule", "🔑 כפול הסידורים הפנימיים")
         + st.card("r-3", "rule", "🔑 סדר יחסי של $m$: $\\frac{n!}{m!}$")
         + st.card("r-4", "trap", "⚠️ רצף בסדר נתון: אין סידור פנימי"))

VIDEO = Video("K05", "counting", "בלוקים, סמיכות וסדר יחסי", [title, block, order, exam, recap],
              bank={"19S-A-Q4f": None})
