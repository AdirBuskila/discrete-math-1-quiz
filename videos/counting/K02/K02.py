# -*- coding: utf-8 -*-
"""K02 · סדר בלי חזרות: תמורות — video script (build: tools/video/vid.py K02).

Source: courses/counting/C02.js (lesson + goal). Exam anchor: 19S-A-Q4e (even numbers of 4 distinct digits from
{1,...,6}: 3·5·4·3 = 180), which no guided quiz uses. Not used on purpose: every C02 quiz item (5!, 3 distinct letters
out of 7, odd 3-digit numbers from {1..7}, three-digit numbers with distinct digits (9·9·8), 4 distinct letters from
{a..f} ending in e or f) and the lesson example (even 3-digit numbers from {1..5}). The plan's "4-digit codes, first
digit not 0, digits 0-9" was dropped: its first three slots are exactly the C02-Q4 answer; the example below uses the
digits {0,...,5} instead.
Worked examples (new): 6 people in a row (6! = 720); a podium of 3 out of 8 runners (P(8,3) = 336); 4-digit numbers
with distinct digits from {0,...,5} (5·5·4·3 = 300, and the trap 6·5·4·3 = 360 that counts a leading 0). Every count
is brute-forced with itertools and asserted.
"""
import math
from itertools import permutations
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_counting as w

# ---------------------------------------------------------------- numbers (brute force)
assert len(list(permutations(range(6)))) == math.factorial(6) == 6 * 5 * 4 * 3 * 2 * 1 == 720
assert math.factorial(0) == 1
pod = list(permutations(range(8), 3))
assert len(pod) == 8 * 7 * 6 == 336 == math.factorial(8) // math.factorial(5) == math.perm(8, 3)

D6 = "012345"
num4 = [p for p in permutations(D6, 4) if p[0] != "0"]
assert len(num4) == 5 * 5 * 4 * 3 == 300
allp = list(permutations(D6, 4))
assert len(allp) == 6 * 5 * 4 * 3 == 360
assert len([p for p in allp if p[0] == "0"]) == 1 * 5 * 4 * 3 == 60 and 360 - 60 == 300

# exam 19S-A-Q4e: even numbers with 4 distinct digits from {1,...,6}
Q = BANK["19S-A-Q4e"]
assert "180" in Q["solution"] and Q.get("correctId") is None
ev = [p for p in permutations("123456", 4) if int(p[-1]) % 2 == 0]
assert len(ev) == 3 * 5 * 4 * 3 == 180
# the trap: filling the first digit first, the count for the last digit depends on it
first_even = [p for p in ev if int(p[0]) % 2 == 0]
first_odd = [p for p in ev if int(p[0]) % 2 == 1]
assert len(first_even) == 3 * 4 * 3 * 2 == 72 and len(first_odd) == 3 * 4 * 3 * 3 == 108 and 72 + 108 == 180
assert 6 * 5 * 4 * 3 != 180 and 6 * 5 * 4 * 3 // 2 == 180     # "half are even" also happens to work here (3 of 6)

# ---------------------------------------------------------------- figures
ROW = w.slots("rw", ["6", "5", "4", "3", "2", "1"], labels=["1", "2", "3", "4", "5", "6"],
              result="$6\\cdot5\\cdot4\\cdot3\\cdot2\\cdot1=6!=720$", caption="שישה אנשים, שישה כיסאות")
POD = w.slots("pd", ["8", "7", "6"], labels=["זהב", "כסף", "ארד"],
              result="$8\\cdot7\\cdot6=\\frac{8!}{5!}=336$", caption="פודיום: 3 מתוך 8 רצים")
N4 = w.slots("nf", ["5", "5", "4", "3"], labels=["אלפים", "מאות", "עשרות", "אחדות"], fixed=(0,),
             result="$5\\cdot5\\cdot4\\cdot3=300$", caption="ספרות שונות מתוך $\\{0,1,2,3,4,5\\}$")
EX = w.slots("ex", ["5", "4", "3", "3"], labels=["אלפים", "מאות", "עשרות", "אחדות"], fixed=(3,),
             result="$5\\cdot4\\cdot3\\cdot3=180$", caption="ספרות שונות מתוך $\\{1,2,3,4,5,6\\}$, זוגי")

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>תהי $A=\\{{1,2,3,4,5,6\\}}$. '
        'כמה מספרים זוגיים בעלי 4 ספרות שונות ניתן ליצור מ-$A$?</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נספור סידורים שאין בהם חזרות."),
    P("נראה מהי תמורה, ומה עושים כשעל מקום מסוים יש הגבלה."),
    P("ובסוף נפתור שאלה אמיתית ממבחן.", hold=0.4),
], stage='<div class="kicker">K02 · ספירה וסכומים</div><h1>סדר בלי חזרות: תמורות</h1>'
         '<p>בכל צעד יש אפשרות אחת פחות, ומקום מוגבל ממלאים ראשון.</p>', layout="title")

perm = Scene("perm", "תמורות", [
    P("שישה אנשים מתיישבים בשורה של שישה כיסאות. בכמה דרכים?"),
    P("לכיסא הראשון שש אפשרויות. לשני רק חמש, כי מי שכבר ישב לא יושב שוב.", do=show("rw-v0", "rw-v1", "rw-t0")),
    P("וכך הלאה, אפשרות אחת פחות בכל כיסא, עד הכיסא האחרון, שנשאר לו אדם אחד.",
      do=show("rw-v2", "rw-v3", "rw-v4", "rw-v5", "rw-t1", "rw-t2", "rw-t3", "rw-t4")),
    P("המכפלה הזו נקראת שש עצרת, ושווה ל-720. זה מספר התמורות של שישה איברים.", do=show("rw-eq", "p-c1")),
    P("ומוסכם ש-$0!=1$: יש דרך אחת לסדר אוסף ריק.", do=show("p-c0"),
      say="ומוסכם שאפס עצרת שווה לאחת: יש דרך אחת לסדר אוסף ריק."),
    P("ואם מסדרים רק חלק? שלושה מתוך שמונה רצים עולים לפודיום: זהב, כסף וארד.", do=show("pd-cap")),
    P("שמונה אפשרויות לזהב, שבע לכסף, שש לארד: 336.", do=show("pd-v0", "pd-v1", "pd-v2", "pd-t0", "pd-t1")),
    P("זו מכפלה של שלושה גורמים יורדים, וזה גם שמונה עצרת חלקי חמש עצרת.", do=show("pd-eq", "p-c2"), hold=0.3),
], stage=f'<div class="kt-stack" style="gap:44px">{ROW}{POD.replace("kt-cap", "kt-cap h", 1)}</div>',
   panel=st.card("p-c1", "rule", "🔑 תמורות של $n$ איברים: $n!=n(n-1)\\cdots2\\cdot1$")
         + st.card("p-c0", "plain", "$0!=1$")
         + st.card("p-c2", "rule", "🔑 $k$ מקומות, איברים שונים מתוך $n$: $\\ n(n-1)\\cdots(n-k+1)=\\frac{n!}{(n-k)!}$"))

restr = Scene("restr", "מקום מוגבל", [
    P("כמה מספרים בני ארבע ספרות שונות אפשר ליצור מהספרות אפס עד חמש?", do=show("nf-cap")),
    P("אם נכפיל שש כפול חמש כפול ארבע כפול שלוש, נקבל 360. אבל כאן נספרו גם ״מספרים״ שמתחילים באפס.",
      do=show("r-bad")),
    P("לספרת האלפים יש הגבלה: היא לא אפס. לכן ממלאים אותה **ראשונה**: חמש אפשרויות.", do=show("nf-v0", "r-c1")),
    P("ספרת המאות: אפס כבר מותר, אבל לא הספרה שבחרנו. שוב חמש אפשרויות.", do=show("nf-v1", "nf-t0")),
    P("ואחריה ארבע, ושלוש. סך הכול 300 מספרים.", do=show("nf-v2", "nf-v3", "nf-t1", "nf-t2", "nf-eq")),
    P("בדיקה: מתוך 360 הסידורים, 60 מתחילים באפס. ו-360 פחות 60 זה בדיוק 300.", do=show("r-chk"), hold=0.3),
], stage=f'<div class="kt-stack" style="gap:34px">{N4.replace("kt-cap", "kt-cap h", 1)}'
         '<div id="r-bad" class="kt-eq h" style="color:var(--muted)">$6\\cdot5\\cdot4\\cdot3=360$ ?</div>'
         '<div id="r-chk" class="kt-eq h">$360-60=300$ ✓</div></div>',
   panel=st.card("r-c1", "rule", "🔑 <b>מקום מוגבל קודם</b>: ממלאים קודם את המקום שיש עליו תנאי, ורק אחר כך את השאר"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: כמה מספרים **זוגיים** בעלי ארבע ספרות שונות אפשר ליצור מהספרות אחת עד שש?", do=show("ex-cap")),
    P("כאן ההגבלה היא על ספרת האחדות: היא זוגית, שתיים, ארבע או שש. לכן מתחילים בה: שלוש אפשרויות.",
      do=show("ex-v3")),
    P("לספרת האלפים נשארו חמש ספרות. אחריה ארבע, ואחריה שלוש.", do=show("ex-v0", "ex-v1", "ex-v2")),
    P("שלוש כפול חמש כפול ארבע כפול שלוש: 180 מספרים.", do=show("ex-t0", "ex-t1", "ex-t2", "ex-eq", "e-c")),
    P("המלכודת: להתחיל משמאל. לספרת האלפים שש אפשרויות, ואז לאחדות... תלוי! האם כבר השתמשנו בספרה זוגית?",
      do=show("e-t")),
    P("אם הראשונה זוגית, לאחדות נשארו שתיים. אם היא אי-זוגית, שלוש. אין מספר אחד שאפשר להכפיל בו.",
      do=show("e-split")),
    P("מי שמתעקש לפצל למקרים מקבל 72 ועוד 108, ושוב 180. אבל מקום מוגבל קודם חוסך את כל זה.",
      do=show("e-sum"), hold=0.4),
], stage=f'<div class="kt-stack" style="gap:30px">{EX.replace("kt-cap", "kt-cap h", 1)}'
         '<div id="e-split" class="h" style="font-size:32px;direction:rtl">ראשונה זוגית: $3\\cdot4\\cdot3\\cdot2=72$'
         '&nbsp;&nbsp;|&nbsp;&nbsp;ראשונה אי-זוגית: $3\\cdot4\\cdot3\\cdot3=108$</div>'
         '<div id="e-sum" class="kt-eq h">$72+108=180$</div></div>',
   panel=STEM
         + st.card("e-c", "ex", "<b>תשובה</b>: $3\\cdot5\\cdot4\\cdot3=180$")
         + st.card("e-t", "trap", "⚠️ ממלאים משמאל לימין: מספר האפשרויות לאחדות תלוי בבחירות הקודמות"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: בלי חזרות, בכל מקום יש אפשרות אחת פחות.", do=show("r-1")),
    P("סידור של כל $n$ האיברים הוא $n!$. וסידור של $k$ מתוכם הוא מכפלה של $k$ גורמים יורדים.", do=show("r-2"),
      say="סידור של כל אֶן האיברים הוא אֶן עצרת. וסידור של קֵיי מתוכם הוא מכפלה של קֵיי גורמים יורדים."),
    P("ומקום שיש עליו הגבלה, כמו ספרה ראשונה שאינה אפס או ספרה אחרונה זוגית, ממלאים ראשון.", do=show("r-3")),
    P("ובודקים: האם מספר האפשרויות בכל מקום באמת לא תלוי בבחירות הקודמות? נתראה ברמה הבאה.", do=show("r-4"),
      hold=0.6),
], stage='<div class="kt-stack"><div class="kt-big">$n!$</div><div class="kt-big">$\\frac{n!}{(n-k)!}$</div></div>',
   panel=st.card("r-1", "rule", "🔑 בלי חזרות: אפשרות אחת פחות בכל צעד")
         + st.card("r-2", "rule", "🔑 $n!$ תמורות, $\\frac{n!}{(n-k)!}$ סידורים של $k$")
         + st.card("r-3", "rule", "🔑 מקום מוגבל קודם")
         + st.card("r-4", "trap", "⚠️ מספר האפשרויות בכל שלב חייב להיות קבוע"))

VIDEO = Video("K02", "counting", "סדר בלי חזרות: תמורות", [title, perm, restr, exam, recap],
              bank={"19S-A-Q4e": None})
