# -*- coding: utf-8 -*-
"""K06 · הכלה והדחה — video script (build: tools/video/vid.py K06).

Source: courses/counting/C06.js (lesson + goal). Exam anchor: 20A-A-Q3a (how many of 1..100 are divisible by none of
3, 5, 7: 100 - 67 + 12 - 0 = 45), which no guided quiz uses. Not used on purpose: every C06 quiz item (1..100 by 4 or
6, 1..90 by none of 2,3,5, 1..200 by 6 but not 4, words over {a,b,c} with both a and b, the |A∪B∪C| table) and the
lesson example (1..30 by 2 or 3). The plan's 1..60 by 2,3,5 is quiz-like and was replaced by 1..120 by 3,4,5.
Worked examples (new): 1..120 divisible by 6 or 9 (20 + 13 - 6 = 27; the product 54 instead of lcm 18 gives 31);
1..120 divisible by none of 3, 4, 5 (120 - (40+30+24) + (10+8+6) - 2 = 48). Every count is brute-forced and asserted.
"""
import math
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_counting as w


def cnt(N, pred):
    return sum(1 for x in range(1, N + 1) if pred(x))


# ---------------------------------------------------------------- numbers (brute force)
assert cnt(120, lambda x: x % 6 == 0) == 20 and cnt(120, lambda x: x % 9 == 0) == 13
assert cnt(120, lambda x: x % 6 == 0 and x % 9 == 0) == 6 == 120 // math.lcm(6, 9) and math.lcm(6, 9) == 18
assert cnt(120, lambda x: x % 6 == 0 or x % 9 == 0) == 27 == 20 + 13 - 6
assert 120 // 54 == 2 and 20 + 13 - 2 == 31 != 27                       # the product trap

singles = [cnt(120, lambda x, d=d: x % d == 0) for d in (3, 4, 5)]
pairs = [cnt(120, lambda x, a=a, b=b: x % a == 0 and x % b == 0) for a, b in ((3, 4), (3, 5), (4, 5))]
triple = cnt(120, lambda x: x % 60 == 0)
assert singles == [40, 30, 24] and pairs == [10, 8, 6] and triple == 2
union = cnt(120, lambda x: x % 3 == 0 or x % 4 == 0 or x % 5 == 0)
assert union == 94 - 24 + 2 == 72
assert cnt(120, lambda x: x % 3 and x % 4 and x % 5) == 120 - 72 == 48
# an element of all three sets: counted 3 times, removed 3 times, added back once
assert 3 - 3 + 1 == 1 and 2 - 1 == 1

# exam 20A-A-Q3a
Q = BANK["20A-A-Q3a"]
assert "=45" in Q["solution"] and Q.get("correctId") is None
s1 = [cnt(100, lambda x, d=d: x % d == 0) for d in (3, 5, 7)]
s2 = [cnt(100, lambda x, a=a, b=b: x % a == 0 and x % b == 0) for a, b in ((3, 5), (3, 7), (5, 7))]
s3 = cnt(100, lambda x: x % 3 == 0 and x % 5 == 0 and x % 7 == 0)
assert s1 == [33, 20, 14] and sum(s1) == 67 and s2 == [6, 4, 2] and sum(s2) == 12 and s3 == 0 and 3 * 5 * 7 == 105
assert cnt(100, lambda x: x % 3 and x % 5 and x % 7) == 100 - 67 + 12 - 0 == 45
assert 100 - 67 - 12 == 21 != 45                                        # the sign trap

# ---------------------------------------------------------------- figures
VN = w.venn3("vn", {"A": "A", "B": "B", "C": "C"}, {"a": "1", "ab": "2−1=1", "abc": "3−3+1=1"}, w=560)
EX1 = w.terms("t1", ["$|A_6|=20$", "$|A_9|=13$", "$|A_6\\cap A_9|=\\lfloor120/18\\rfloor=6$"],
              result="$|A_6\\cup A_9|=20+13-6=27$")
EX2 = w.terms("t2", ["$40+30+24$", "$-\\,(10+8+6)$", "$+\\,2$"], result="$|A_3\\cup A_4\\cup A_5|=72,\\quad 120-72=48$")
EXM = w.terms("tm", ["$S_1=33+20+14=67$", "$S_2=6+4+2=12$", "$S_3=\\lfloor100/105\\rfloor=0$"],
              result="$100-67+12-0=45$")

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>כמה מספרים מהקבוצה '
        '$\\Omega=\\{1,2,3,\\dots,100\\}$ אינם מתחלקים ב-3 או ב-5 או ב-7?</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נספור איחוד של קבוצות שחופפות זו לזו."),
    P("נלמד את עקרון ההכלה וההדחה, ונספור מספרים שאינם מתחלקים באף אחד מכמה מספרים."),
    P("ובסוף נפתור שאלה אמיתית ממבחן.", hold=0.4),
], stage='<div class="kicker">K06 · ספירה וסכומים</div><h1>הכלה והדחה</h1>'
         '<p>מוסיפים יחידות, מחסרים זוגות, מוסיפים שלשה.</p>', layout="title")

two = Scene("two", "שתי קבוצות", [
    P("כמה מספרים מאחת עד 120 מתחלקים בשש או בתשע?"),
    P("מתחלקים בשש: 120 חלקי שש, 20. מתחלקים בתשע: הערך השלם של 120 חלקי תשע, 13.", do=show("t1-i0", "t1-i1")),
    P("אם נחבר, נקבל 33. אבל מספר כמו 18 נספר פעמיים: הוא בשתי הקבוצות.", do=show("h-1")),
    P("לכן מחסרים את החיתוך פעם אחת. המספרים שמתחלקים גם בשש וגם בתשע הם בדיוק אלה שמתחלקים ב-18.",
      do=show("t1-i2", "h-c")),
    P("יש שישה כאלה, ולכן התשובה היא 20 ועוד 13 פחות שש, כלומר 27.", do=show("t1-eq")),
    P("המלכודת: לחלק במכפלה, 54. שש ותשע חולקים גורם שלוש, ו-54 מפספס מספרים כמו 18 ו-36.", do=show("h-t"),
      hold=0.3),
], stage=f'<div class="kt-stack" style="gap:30px">{EX1}'
         '<div id="h-1" class="kt-eq h">$18,\\ 36,\\ 54,\\ \\dots$</div></div>',
   panel=st.card("h-c", "rule", "🔑 $|A\\cup B|=|A|+|B|-|A\\cap B|$. &nbsp;מתחלק ב-$a$ וגם ב-$b$: מתחלק ב-$\\operatorname{lcm}(a,b)$")
         + st.card("h-t", "trap", "⚠️ החיתוך הוא lcm, לא מכפלה: $\\operatorname{lcm}(6,9)=18$"))

three = Scene("three", "שלוש קבוצות", [
    P("בשלוש קבוצות: מוסיפים את שלוש הקבוצות, ומחסרים את שלושת החיתוכים של זוגות.", do=show("f-1")),
    P("איבר שנמצא רק ב-$A$ נספר פעם אחת. איבר בשתי קבוצות נספר פעמיים והוחסר פעם: נשאר פעם אחת.",
      do=show("vn-a", "vn-ab"), say="איבר שנמצא רק באֵיי נספר פעם אחת. איבר בשתי קבוצות נספר פעמיים והוחסר פעם: נשאר פעם אחת."),
    P("אבל איבר בכל השלוש נספר שלוש פעמים, והוחסר שלוש פעמים. לכן מוסיפים את החיתוך המשולש בחזרה.",
      do=show("vn-abc", "f-2")),
    P("עכשיו: כמה מספרים מאחת עד 120 לא מתחלקים בשלוש, לא בארבע ולא בחמש?"),
    P("קבוצות: 40, 30 ו-24. זוגות: 10, שמונה ושש. השלשה: מתחלקים ב-60, שניים.",
      do=show("t2-i0", "t2-i1", "t2-i2")),
    P("האיחוד הוא 72, ואלה המספרים שכן מתחלקים. לכן לא מתחלקים: 120 פחות 72, 48.", do=show("t2-eq", "f-3"),
      hold=0.3),
], stage=f'<div class="kt-stack" style="gap:16px">{VN}{EX2}</div>',
   panel=st.card("f-1", "rule", "🔑 $|A\\cup B\\cup C|=$ יחידות $-$ זוגות $+$ שלשה")
         + st.card("f-2", "ex", "שלשה: $3-3+1=1$, נספר בדיוק פעם אחת")
         + st.card("f-3", "rule", "🔑 ״לא מתחלק באף אחד״: $N$ פחות האיחוד"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: כמה מספרים מאחת עד מאה אינם מתחלקים בשלוש, או בחמש, או בשבע?"),
    P("קוראים נכון: ״אינם מתחלקים בשלוש או בחמש או בשבע״ פירושו לא מתחלקים באף אחד מהם. לכן מאה פחות האיחוד.",
      do=show("e-r")),
    P("יחידות: 33, 20 ו-14. ביחד 67.", do=show("tm-i0")),
    P("זוגות: 15, 21 ו-35 הם ה-lcm. שש, ארבע ושתיים, ביחד 12.", do=show("tm-i1"),
      say="זוגות: 15, 21 ו-35 הם הכפולות המשותפות הקטנות. שש, ארבע ושתיים, ביחד 12."),
    P("והשלשה: 105 כבר גדול ממאה, ולכן החיתוך המשולש ריק.", do=show("tm-i2")),
    P("מאה פחות 67, ועוד 12, פחות אפס: 45 מספרים.", do=show("tm-eq", "e-c")),
    P("המלכודת: סימנים. בתוך האיחוד הזוגות בסימן מינוס, ולכן כשמחסרים את האיחוד ממאה, הם נכנסים בפלוס.",
      do=show("e-t"), hold=0.4),
], stage=f'<div class="kt-stack" style="gap:30px">{EXM}</div>',
   panel=STEM
         + st.card("e-r", "rule", "🔑 $|\\Omega|-|A_3\\cup A_5\\cup A_7|$")
         + st.card("e-c", "ex", "<b>תשובה</b>: $100-67+12-0=45$")
         + st.card("e-t", "trap", "⚠️ $100-67-12$ שוכח שהזוגות נכנסים בפלוס"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: כשקבוצות חופפות, חיבור פשוט סופר את החיתוך יותר מפעם אחת.", do=show("r-1")),
    P("בשתי קבוצות מחסרים את החיתוך. בשלוש: מוסיפים יחידות, מחסרים זוגות, ומוסיפים את השלשה.", do=show("r-2")),
    P("״מתחלק בשניהם״ פירושו מתחלק ב-lcm, ולא במכפלה.", do=show("r-3"),
      say="מתחלק בשניהם, פירושו מתחלק בכפולה המשותפת הקטנה, ולא במכפלה."),
    P("ו״לא מתחלק באף אחד״ זה הכול פחות האיחוד. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage='<div class="kt-stack"><div class="kt-big">$|A\\cup B|=|A|+|B|-|A\\cap B|$</div>'
         '<div class="kt-big">$\\lfloor N/\\operatorname{lcm}\\rfloor$</div></div>',
   panel=st.card("r-1", "rule", "🔑 חפיפה: מתקנים את הספירה הכפולה")
         + st.card("r-2", "rule", "🔑 יחידות $+$, זוגות $-$, שלשה $+$")
         + st.card("r-3", "trap", "⚠️ חיתוך: lcm, לא מכפלה")
         + st.card("r-4", "rule", "🔑 אף אחד: $N$ פחות האיחוד"))

VIDEO = Video("K06", "counting", "הכלה והדחה", [title, two, three, exam, recap], bank={"20A-A-Q3a": None})
