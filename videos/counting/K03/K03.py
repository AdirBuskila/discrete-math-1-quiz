# -*- coding: utf-8 -*-
"""K03 · בחירה בלי סדר: תתי-קבוצות — video script (build: tools/video/vid.py K03).

Source: courses/counting/C03.js (lesson + goal). Exam anchor: 19S-A-Q3c (subsets B of {1,...,n}, n >= 10, with
{1,2,3,4} ∩ B = ∅ and 7 ∈ B: 2^(n-5)), which no guided quiz uses. Not used on purpose: every C03 quiz item (C(8,3),
chair + secretary out of 8, 4-subsets of {1..10} containing 1, C(n,2)=78, B∩{1,2,3}=∅ with 12∈B in {1..12},
|B∩{1..5}|=1 in {1..9}), the lesson examples ({1..9} with 5 in and 6 out; C(n,2)=21), 20A-A-Q1a (C(7,2)), and the
boss item 23A-A-Q4c. The plan's "committee with a forced member" is kept, but with numbers (11 people, size 5, one
forced in and one forced out) that are not the C03-Q3 computation (C(9,3)).
Worked examples (new): 6 students -> a committee of 3 (C(6,3) = 20) versus three roles (6·5·4 = 120 = 20·3!);
a committee of 5 out of 11 with Dana in and Yossi out (C(9,4) = 126); subsets of {1..8} with exactly two elements
from {1,2,3,4} (C(4,2)·2^4 = 96). Every count is brute-forced with itertools and asserted.
"""
import math
from itertools import combinations, permutations
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_counting as w


def subsets(xs):
    xs = list(xs)
    for r in range(len(xs) + 1):
        yield from (set(c) for c in combinations(xs, r))


# ---------------------------------------------------------------- numbers (brute force)
S6 = range(6)
com = list(combinations(S6, 3))
roles = list(permutations(S6, 3))
assert len(com) == math.comb(6, 3) == 20 and len(roles) == 6 * 5 * 4 == 120 == 20 * math.factorial(3)
assert len({frozenset(r) for r in roles}) == 20                          # every committee appears 3! times
assert all(math.comb(n, k) == math.comb(n, n - k) for n in range(12) for k in range(n + 1))
assert len(list(subsets(range(6)))) == 2**6

people = range(11)            # 0 = Dana, 1 = Yossi
c5 = [c for c in combinations(people, 5) if 0 in c and 1 not in c]
assert len(c5) == math.comb(9, 4) == 126

two = [B for B in subsets(range(1, 9)) if len(B & {1, 2, 3, 4}) == 2]
assert len(two) == math.comb(4, 2) * 2**4 == 6 * 16 == 96

# exam 19S-A-Q3c: |{B ⊆ {1..n} : {1,2,3,4} ∩ B = ∅, 7 ∈ B}| = 2^(n-5)
Q = BANK["19S-A-Q3c"]
assert "2^{n-5}" in Q["solution"] and Q.get("correctId") is None
for n in range(10, 15):
    cnt = sum(1 for B in subsets(range(1, n + 1)) if not (B & {1, 2, 3, 4}) and 7 in B)
    assert cnt == 2**(n - 5)
    assert cnt != 2**(n - 4)                                             # the trap: forgetting that 7 is fixed too

# ---------------------------------------------------------------- figures
CH = w.chips("ch", ["1", "2", "3", "4", "5", "6", "7", "8"], caption="$\\{1,\\dots,8\\}$")
EXC = w.chips("ec", ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "…", "n"], caption="$\\{1,\\dots,n\\}$")
STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>נתונים $n\\ge10$ ו-$A=\\{{1,2,\\dots,n\\}}$. כמה תתי-קבוצות '
        '$B\\subseteq A$ מקיימות $\\{1,2,3,4\\}\\cap B=\\varnothing$ וגם $7\\in B$?</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נעבור מסידור לבחירה: קבוצה, שאין בה סדר."),
    P("נכיר את המקדם הבינומי, ונספור תתי-קבוצות עם תנאים."),
    P("ובסוף נפתור שאלה אמיתית ממבחן.", hold=0.4),
], stage='<div class="kicker">K03 · ספירה וסכומים</div><h1>בחירה בלי סדר: תתי-קבוצות</h1>'
         '<p>ועדה מול תפקידים, ולכל איבר: נכנס, יוצא, או חופשי.</p>', layout="title")

choose = Scene("choose", "בחירה מול סידור", [
    P("בכיתה שישה תלמידים. בוחרים שלושה מהם לתפקידים: יו״ר, סגן ומזכיר.", do=show("ch1")),
    P("התפקידים שונים, ולכן הסדר חשוב: שש כפול חמש כפול ארבע, 120 דרכים."),
    P("עכשיו בוחרים מהם ועדה של שלושה, בלי תפקידים. כאן דנה, טל ורון זו אותה ועדה, באיזה סדר שלא נבחר אותם.",
      do=show("ch2")),
    P("כל ועדה נספרה בין התפקידים שלוש עצרת פעמים, שש פעמים. לכן מחלקים: 120 חלקי שש, 20 ועדות.",
      do=show("ch3")),
    P("זה המקדם הבינומי: מספר תתי-הקבוצות בגודל $k$ של קבוצה בת $n$ איברים.", do=show("c-1"),
      say="זה המקדם הבינומי: מספר תתי הקבוצות בגודל קֵיי של קבוצה בת אֶן איברים."),
    P("בחירה של $k$ שנכנסים היא גם בחירה של $n-k$ שנשארים בחוץ. לכן יש סימטריה.", do=show("c-2"),
      say="בחירה של קֵיי שנכנסים היא גם בחירה של אֶן פחות קֵיי שנשארים בחוץ. לכן יש סימטריה."),
    P("ואם הגודל לא חשוב, לכל איבר שתי אפשרויות, בפנים או בחוץ: $2^n$ תתי-קבוצות בסך הכול.", do=show("c-3"),
      say="ואם הגודל לא חשוב, לכל איבר שתי אפשרויות, בפנים או בחוץ: שתיים בחזקת אֶן תתי קבוצות בסך הכול.",
      hold=0.3),
], stage='<div class="kt-stack" style="gap:34px">'
         '<div id="ch1" class="kt-eq h">$6\\cdot5\\cdot4=120$</div>'
         '<div id="ch2" class="kt-eq h" style="direction:rtl">{דנה, טל, רון} = {רון, דנה, טל}</div>'
         '<div id="ch3" class="kt-eq h">$\\binom63=\\frac{6\\cdot5\\cdot4}{3!}=20$</div></div>',
   panel=st.card("c-1", "rule", "🔑 $\\binom nk=\\frac{n!}{k!\\,(n-k)!}$, &nbsp;ובחירה ואז סידור: $\\binom nk\\cdot k!$")
         + st.card("c-2", "rule", "🔑 $\\binom nk=\\binom n{n-k}$")
         + st.card("c-3", "rule", "🔑 כל תתי-הקבוצות: $2^n$"))

cond = Scene("cond", "תנאים", [
    P("ועדה של חמישה מתוך 11 אנשים. דנה חייבת להיות בה, ויוסי לא.", do=show("k-1")),
    P("הגורל של דנה ושל יוסי כבר נקבע, ולכן מוציאים את שניהם מהספירה."),
    P("נשארו תשעה אנשים, ומהם בוחרים עוד ארבעה, כי דנה כבר תופסת מקום: 126 ועדות.", do=show("k-2")),
    P("ועכשיו תנאי על חלק מהקבוצה: כמה תתי-קבוצות של אחת עד שמונה מכילות **בדיוק** שניים מהמספרים אחת עד ארבע?",
      do=show("ch-cap")),
    P("מתוך אחת עד ארבע בוחרים את השניים שנכנסים: שש אפשרויות.",
      do=show("ch-in-0", "ch-in-1", "ch-out-2", "ch-out-3", "k-3")),
    P("וחמשת עד שמונה חופשיים לגמרי: לכל אחד שתי אפשרויות, כלומר שש עשרה.",
      do=show("ch-fr-4", "ch-fr-5", "ch-fr-6", "ch-fr-7", "k-4")),
    P("עקרון הכפל: שש כפול שש עשרה, 96 תתי-קבוצות.", do=show("k-5", "k-r"), hold=0.3),
], stage=f'<div class="kt-stack" style="gap:28px"><div id="k-1" class="kt-eq h" style="direction:rtl">דנה ✓ &nbsp; יוסי ✗</div>'
         '<div id="k-2" class="kt-eq h">$\\binom94=126$</div>'
         f'{CH.replace("kt-cap", "kt-cap h", 1)}'
         '<div id="k-3" class="kt-eq h">$\\binom42=6$</div>'
         '<div id="k-4" class="kt-eq h">$2^4=16$</div>'
         '<div id="k-5" class="kt-eq h">$6\\cdot16=96$</div></div>',
   panel=st.card("k-r", "rule", "🔑 לכל איבר: <b>חייב להיכנס</b>, <b>אסור</b>, או <b>חופשי</b> (פי 2). "
                 "תנאי על חלק: בוחרים אותו בנפרד ומכפילים בשאר"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: $A$ היא אחת עד $n$, ו-$n$ לפחות עשר.",
      say="שאלה ממבחן: אֵיי היא הקבוצה אחת עד אֶן, ואֶן לפחות עשר."),
    P("כמה תתי-קבוצות $B$ זרות לקבוצה אחת עד ארבע, ומכילות את שבע?", do=show("ec-cap"),
      say="כמה תתי קבוצות בִּי זרות לקבוצה אחת עד ארבע, ומכילות את שבע?"),
    P("החיתוך עם אחת עד ארבע ריק: אחת, שתיים, שלוש וארבע בחוץ.",
      do=show("ec-out-0", "ec-out-1", "ec-out-2", "ec-out-3")),
    P("ושבע חייב להיות בפנים.", do=show("ec-in-6")),
    P("חמישה איברים שהגורל שלהם נקבע. כל השאר, $n-5$ איברים, חופשיים.",
      do=show("ec-fr-4", "ec-fr-5", "ec-fr-7", "ec-fr-8", "ec-fr-9", "ec-fr-11"),
      say="חמישה איברים שהגורל שלהם נקבע. כל השאר, אֶן פחות חמש איברים, חופשיים."),
    P("לכל איבר חופשי שתי אפשרויות, ולכן התשובה היא $2^{n-5}$.", do=show("e-c"),
      say="לכל איבר חופשי שתי אפשרויות, ולכן התשובה היא שתיים בחזקת אֶן פחות חמש."),
    P("בבדיקה עבור $n=10$: יש בדיוק 32 תתי-קבוצות כאלה, שתיים בחזקת חמש.", do=show("e-chk"),
      say="בבדיקה עבור אֶן שווה עשר: יש בדיוק 32 תתי קבוצות כאלה, שתיים בחזקת חמש."),
    P("המלכודת: לשכוח שגם שבע נקבע, ולענות שתיים בחזקת $n-4$. כל איבר שחייב להיכנס יוצא מהספירה, בדיוק כמו איבר שאסור.",
      do=show("e-t"),
      say="המלכודת: לשכוח שגם שבע נקבע, ולענות שתיים בחזקת אֶן פחות ארבע. כל איבר שחייב להיכנס יוצא מהספירה, "
          "בדיוק כמו איבר שאסור.", hold=0.4),
], stage=f'<div class="kt-stack">{EXC.replace("kt-cap", "kt-cap h", 1)}'
         '<div id="e-chk" class="kt-eq h">$n=10:\\ 2^5=32$</div></div>',
   panel=STEM
         + st.card("e-c", "ex", "<b>תשובה</b>: $2^{n-5}$")
         + st.card("e-t", "trap", "⚠️ גם איבר שחייב להיכנס נקבע: לא $2^{n-4}$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: כשהסדר לא חשוב, סופרים קבוצות. $k$ מתוך $n$ זה המקדם הבינומי.", do=show("r-1"),
      say="לסיכום: כשהסדר לא חשוב, סופרים קבוצות. קֵיי מתוך אֶן זה המקדם הבינומי."),
    P("תפקידים שונים הם סידור: בוחרים, ואז מכפילים בעצרת של מספר הנבחרים.", do=show("r-2")),
    P("בתנאי על תת-קבוצה מסמנים לכל איבר: חייב, אסור או חופשי. וחופשי זה פי שתיים.", do=show("r-3")),
    P("ותנאי על כמה איברים מחלק מסוים: בוחרים אותם בנפרד, ומכפילים בשאר. נתראה ברמה הבאה.", do=show("r-4"),
      hold=0.6),
], stage='<div class="kt-stack"><div class="kt-big">$\\binom nk=\\frac{n!}{k!\\,(n-k)!}$</div>'
         '<div class="kt-big">$2^{n-j}$</div></div>',
   panel=st.card("r-1", "rule", "🔑 בחירה בלי סדר: $\\binom nk$")
         + st.card("r-2", "trap", "⚠️ תפקידים שונים: סידור, לא ועדה")
         + st.card("r-3", "rule", "🔑 חייב / אסור / חופשי (פי 2)")
         + st.card("r-4", "rule", "🔑 תנאי על חלק: בוחרים בו, כפול השאר"))

VIDEO = Video("K03", "counting", "בחירה בלי סדר: תתי-קבוצות", [title, choose, cond, exam, recap],
              bank={"19S-A-Q3c": None})
