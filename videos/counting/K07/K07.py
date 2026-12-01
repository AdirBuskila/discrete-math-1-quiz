# -*- coding: utf-8 -*-
"""K07 · כוכבים וקווים: פתרונות של משוואה — video script (build: tools/video/vid.py K07).

Source: courses/counting/C07.js (lesson + goal). Exam anchor: 20A-A-Q5b (words of 22 letters over {a,b,c,d}, order
not mattering, a >= 3, b >= 1, c >= 4, d >= 2: C(15,3) = 455), which no guided quiz uses. Not used on purpose: every
C07 quiz item (x1+x2+x3=10, four variables >= 1 summing to 14, bounds 2,3,4 with sum 14, x1+x2+x3 <= 6, the (2,1,1)
word count, length-5 words over {a,b} without order), the lesson examples, the boss item 18B-A-Q4c, 18A-A-Q4c (its
bank solution turns on the vectors-versus-words issue; not needed here). The plan's x1+..+x4=12 with x1 >= 2 was
changed: it reduces to C(13,3), the C07-Q2 computation.
Worked examples (new): 7 identical candies to 3 children (C(9,2) = 36); x1+x2+x3+x4 = 13 with x1 >= 3, x2 >= 1
(C(12,3) = 220); words of length 4 over {a,b,c,d,e} without order (C(8,4) = 70) versus with order (5^4 = 625).
Every count is brute-forced and asserted.
"""
import math
from itertools import product
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_counting as w


def sols(r, n, lows=None):
    lows = lows or [0] * r
    return [x for x in product(range(n + 1), repeat=r) if sum(x) == n and all(a >= l for a, l in zip(x, lows))]


def pattern(x):
    return "|".join("*" * a for a in x)


# ---------------------------------------------------------------- numbers (brute force)
C3 = sols(3, 7)
assert len(C3) == math.comb(9, 2) == 36
for x in C3:                                                           # stars and bars is a bijection
    p = pattern(x)
    assert len(p) == 9 and p.count("|") == 2 and tuple(len(s) for s in p.split("|")) == x
assert pattern((2, 4, 1)) == "**|****|*" and pattern((0, 0, 7)) == "||*******"

B = sols(4, 13, [3, 1, 0, 0])
assert len(B) == len(sols(4, 9)) == math.comb(12, 3) == 220

words = list(product("abcde", repeat=4))
assert len(words) == 5**4 == 625
assert len({tuple(w.count(c) for c in "abcde") for w in words}) == math.comb(8, 4) == 70
assert ("a", "b", "b", "c") != ("b", "a", "b", "c") and sorted("abbc") == sorted("babc")

# exam 20A-A-Q5b
Q = BANK["20A-A-Q5b"]
assert "455" in Q["solution"] and Q.get("correctId") is None
E = sols(4, 22, [3, 1, 4, 2])
assert 22 - 3 - 1 - 4 - 2 == 12 and len(E) == len(sols(4, 12)) == math.comb(15, 3) == 455
assert math.comb(25, 3) != 455 and math.comb(15, 4) != 455                 # the traps: forgetting the bounds / r vs r-1

# ---------------------------------------------------------------- figures
SB = w.stars("sb", [("**|****|*", "$(2,4,1)$"), ("||*******", "$(0,0,7)$"), ("*******||", "$(7,0,0)$")])
STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>תהי $A=\\{{a,b,c,d\\}}$. כמה מילים בנות 22 אותיות, '
        '<b>בלי חשיבות לסדר</b>, ניתן ליצור מ-$A$ כך שבכל מילה: $a$ מופיעה לפחות 3 פעמים, $b$ לפחות פעם אחת, '
        '$c$ לפחות 4 פעמים, $d$ לפחות פעמיים?</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נספור פתרונות שלמים של משוואה."),
    P("נכיר את שיטת הכוכבים והקווים, נטפל בחסמים, ונבין מה זה מילה בלי חשיבות לסדר."),
    P("ובסוף נפתור שאלה אמיתית ממבחן.", hold=0.4),
], stage='<div class="kicker">K07 · ספירה וסכומים</div><h1>כוכבים וקווים: פתרונות של משוואה</h1>'
         '<p>פריטים זהים, תאים שונים: כוכבים ומחיצות.</p>', layout="title")

idea = Scene("idea", "כוכבים וקווים", [
    P("מחלקים שבע סוכריות זהות לשלושה ילדים. מותר שילד לא יקבל כלום. בכמה דרכים?"),
    P("חלוקה כזו היא פתרון של $x_1+x_2+x_3=7$, במספרים שלמים לא שליליים.", do=show("i-eq"),
      say="חלוקה כזו היא פתרון של אִקְס אחת ועוד אִקְס שתיים ועוד אִקְס שלוש שווה שבע, במספרים שלמים לא שליליים."),
    P("נצייר את שבע הסוכריות ככוכבים, ונוסיף שני קווים שמפרידים בין הילדים.", do=show("sb-r0")),
    P("שניים לפני הקו הראשון, ארבעה בין הקווים, ואחד אחרי: זה הפתרון שתיים, ארבע, אחת.", do=show("sb-k0")),
    P("וקווים צמודים פירושם ילד שלא קיבל כלום.", do=show("sb-r1", "sb-k1", "sb-r2", "sb-k2")),
    P("כל שורה של שבעה כוכבים ושני קווים היא פתרון אחד, ולהפך. יש תשעה מקומות, ובוחרים שניים מהם לקווים.",
      do=show("i-c", "i-n")),
    P("תשע מעל שתיים: 36 חלוקות.", do=show("i-1"), hold=0.3),
], stage='<div class="kt-stack" style="gap:26px"><div id="i-eq" class="kt-eq h">$x_1+x_2+x_3=7$</div>'
         f'{SB}<div id="i-1" class="kt-eq h">$\\binom{{9}}{{2}}=36$</div></div>',
   panel=st.card("i-c", "rule", "🔑 פתרונות של $x_1+\\dots+x_r=n$ ב-$x_i\\ge0$: $\\binom{n+r-1}{r-1}$")
         + st.card("i-n", "plain", "$n$ כוכבים, $r-1$ קווים"))

bounds = Scene("bounds", "חסמים", [
    P("ועכשיו עם חסמים: $x_1+x_2+x_3+x_4=13$, כאשר $x_1$ לפחות שלוש, ו-$x_2$ לפחות אחת.", do=show("b-1"),
      say="ועכשיו עם חסמים: אִקְס אחת ועוד אִקְס שתיים ועוד אִקְס שלוש ועוד אִקְס ארבע שווה 13, "
          "כאשר אִקְס אחת לפחות שלוש, ואִקְס שתיים לפחות אחת."),
    P("נותנים מראש את המינימום: שלוש ל-$x_1$ ואחת ל-$x_2$. נשאר לחלק 13 פחות ארבע, כלומר תשע.", do=show("b-2"),
      say="נותנים מראש את המינימום: שלוש לאִקְס אחת, ואחת לאִקְס שתיים. נשאר לחלק 13 פחות ארבע, כלומר תשע."),
    P("פורמלית מציבים $y_1=x_1-3$ ו-$y_2=x_2-1$, ושניהם לא שליליים.", do=show("b-3"),
      say="פורמלית מציבים וַואי אחת שווה אִקְס אחת פחות שלוש, ווַואי שתיים שווה אִקְס שתיים פחות אחת, ושניהם לא שליליים."),
    P("ארבעה משתנים וסכום תשע: שתים עשרה מעל שלוש, 220 פתרונות.", do=show("b-4", "b-c")),
    P("ושימו לב לניסוח: ״יותר מארבע״ פירושו לפחות חמש.", do=show("b-t"), hold=0.3),
], stage='<div class="kt-stack" style="gap:30px">'
         '<div id="b-1" class="kt-eq h">$x_1+x_2+x_3+x_4=13,\\quad x_1\\ge3,\\ x_2\\ge1$</div>'
         '<div id="b-2" class="kt-eq h">$13-3-1=9$</div>'
         '<div id="b-3" class="kt-eq h">$y_1+y_2+x_3+x_4=9$</div>'
         '<div id="b-4" class="kt-eq h">$\\binom{9+3}{3}=\\binom{12}{3}=220$</div></div>',
   panel=st.card("b-c", "rule", "🔑 חסם תחתון $x_i\\ge l_i$: מורידים את $l_i$ מהסכום")
         + st.card("b-t", "trap", "⚠️ ״יותר מ-4״ זה $x\\ge5$, ו״פחות מ-5״ זה $x\\le4$"))

words = Scene("words", "בלי חשיבות לסדר", [
    P("מילים באורך ארבע מהאותיות $a$ עד $e$, **בלי חשיבות לסדר**: כמה יש?",
      say="מילים באורך ארבע מהאותיות אֵיי עד אִי, בלי חשיבות לסדר: כמה יש?"),
    P("בלי חשיבות לסדר, המילה נקבעת רק לפי כמה פעמים מופיעה כל אות.", do=show("w-1")),
    P("כלומר פתרון של משוואה עם חמישה משתנים, אחד לכל אות, שסכומם ארבע: שמונה מעל ארבע, 70.", do=show("w-2")),
    P("ואם הסדר כן חשוב, אלה מילים רגילות: חמש בחזקת ארבע, 625.", do=show("w-3")),
    P("כוכבים וקווים סופר רק את וקטורי המונים. מילים רגילות סופרים בעקרון הכפל.", do=show("w-t"), hold=0.3),
], stage='<div class="kt-stack" style="gap:30px">'
         '<div id="w-1" class="kt-eq h">$abbc\\ \\sim\\ babc\\ \\sim\\ cbba$</div>'
         '<div id="w-2" class="kt-eq h">$x_a+x_b+x_c+x_d+x_e=4:\\quad\\binom84=70$</div>'
         '<div id="w-3" class="kt-eq h">$5^4=625$</div></div>',
   panel=st.card("w-t", "trap", "⚠️ ״בלי חשיבות לסדר״ = וקטורי מונים = כוכבים וקווים. ״מילים״ רגילות: הסדר חשוב"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: מילים בנות 22 אותיות מ-$a,b,c,d$, בלי חשיבות לסדר.",
      say="שאלה ממבחן: מילים בנות 22 אותיות מאֵיי, בִּי, סִי, דִּי, בלי חשיבות לסדר."),
    P("$a$ לפחות שלוש פעמים, $b$ לפחות פעם, $c$ לפחות ארבע, ו-$d$ לפחות פעמיים.",
      say="אֵיי לפחות שלוש פעמים, בִּי לפחות פעם, סִי לפחות ארבע, ודִּי לפחות פעמיים."),
    P("״בלי חשיבות לסדר״: סופרים וקטורי מונים, פתרונות של $x_1$ ועד $x_4$ שסכומם 22.", do=show("x-1"),
      say="בלי חשיבות לסדר: סופרים וקטורי מונים, פתרונות של אִקְס אחת ועד אִקְס ארבע שסכומם 22."),
    P("מורידים את החסמים: 22 פחות שלוש, פחות אחת, פחות ארבע, פחות שתיים. נשארות 12.", do=show("x-2")),
    P("ארבעה משתנים לא שליליים וסכום 12: 15 מעל שלוש, כלומר 455.", do=show("x-3", "e-c")),
    P("מלכודת ראשונה: לשכוח להוריד את החסמים, ולחשב עם 22.", do=show("e-t1")),
    P("ושנייה: לבלבל בין מספר המשתנים למספר הקווים. ארבעה משתנים, שלושה קווים: לכן מעל שלוש.", do=show("e-t2"),
      hold=0.4),
], stage='<div class="kt-stack" style="gap:30px">'
         '<div id="x-1" class="kt-eq h">$x_1+x_2+x_3+x_4=22$</div>'
         '<div id="x-2" class="kt-eq h">$22-3-1-4-2=12$</div>'
         '<div id="x-3" class="kt-eq h">$\\binom{12+3}{3}=\\binom{15}{3}=455$</div></div>',
   panel=STEM
         + st.card("e-c", "ex", "<b>תשובה</b>: $\\binom{15}{3}=455$")
         + st.card("e-t1", "trap", "⚠️ קודם מורידים את החסמים מהסכום")
         + st.card("e-t2", "trap", "⚠️ $r$ משתנים: $r-1$ קווים"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: לחלק $n$ פריטים זהים ל-$r$ תאים זה לסדר $n$ כוכבים ו-$r-1$ קווים.", do=show("r-1"),
      say="לסיכום: לחלק אֶן פריטים זהים לאָר תאים, זה לסדר אֶן כוכבים, ואָר פחות אחת קווים."),
    P("חסמים תחתונים מורידים מהסכום, ו״יותר מ״ מוסיף אחת לחסם.", do=show("r-2")),
    P("״בלי חשיבות לסדר״ סופרים בכוכבים וקווים. מילים רגילות, עם סדר, לא.", do=show("r-3")),
    P("והכי חשוב: לקרוא את הניסוח עד הסוף. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage='<div class="kt-stack"><div class="kt-big">$\\binom{n+r-1}{r-1}$</div></div>',
   panel=st.card("r-1", "rule", "🔑 $\\binom{n+r-1}{r-1}$")
         + st.card("r-2", "rule", "🔑 חסמים: מורידים מ-$n$")
         + st.card("r-3", "trap", "⚠️ בלי סדר: וקטורים. עם סדר: מילים")
         + st.card("r-4", "trap", "⚠️ ״יותר מ״ / ״לפחות״ / ״לכל היותר״"))

VIDEO = Video("K07", "counting", "כוכבים וקווים: פתרונות של משוואה", [title, idea, bounds, words, exam, recap],
              bank={"20A-A-Q5b": None})
