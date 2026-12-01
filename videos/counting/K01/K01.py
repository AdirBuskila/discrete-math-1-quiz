# -*- coding: utf-8 -*-
"""K01 · עקרון הכפל, עקרון החיבור ומשלים — video script (build: tools/video/vid.py K01).

Source: courses/counting/C01.js (lesson + goal). Exam anchor: 20A-A-Q2b part (1) (sequences of 7 letters, the first 4
from A={a,b,c,d}, the rest from B={x,y,z}: 4^4·3^3 = 6912), which no guided quiz uses. Part (2) is not solved (it is
permutation material, K02). Not used on purpose: every C01 quiz item (words of length 4 over {a,b,c}, three-digit
numbers with an odd first digit, the soup/salad menu, binary words starting 11 or 00, words over {a,b,c} containing a)
and the lesson's own examples (length 3 over {a,b,c,d}). 18A-A-Q4b(1) is a boss item and is not touched.
Worked examples (new): a 4-character code (letter from {a,b,c,d,e} then 3 digits) = 5000; words of length 4 over
{a,b,c,d,e} that start with "a" or with "bb" = 125 + 25; words of length 4 over {a,b,c,d,e} with at least one e
= 625 - 256. Every count is brute-forced with itertools and asserted.
"""
from itertools import product
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_counting as w

L5 = "abcde"
DIG = "0123456789"

# ---------------------------------------------------------------- numbers (brute force)
codes = list(product(L5, DIG, DIG, DIG))
assert len(codes) == 5 * 10 * 10 * 10 == 5000

W4 = list(product(L5, repeat=4))
assert len(W4) == 5**4 == 625
start_a = [x for x in W4 if x[0] == "a"]
start_bb = [x for x in W4 if x[:2] == ("b", "b")]
assert len(start_a) == 125 == 5**3 and len(start_bb) == 25 == 5**2
assert not set(start_a) & set(start_bb)                                  # the two cases are disjoint
assert len([x for x in W4 if x[0] == "a" or x[:2] == ("b", "b")]) == 150

with_e = [x for x in W4 if "e" in x]
no_e = [x for x in W4 if "e" not in x]
assert len(no_e) == 4**4 == 256 and len(with_e) == 625 - 256 == 369
by_count = [len([x for x in W4 if x.count("e") == j]) for j in range(1, 5)]
assert by_count == [256, 96, 16, 1] and sum(by_count) == 369             # the long direct way agrees

# exam 20A-A-Q2b (1)
Q = BANK["20A-A-Q2b"]
assert "4^4\\cdot3^3=6912" in Q["solution"] and Q.get("correctId") is None
A, B = "abcd", "xyz"
seqs = [x for x in product(A + B, repeat=7) if all(c in A for c in x[:4]) and all(c in B for c in x[4:])]
assert len(seqs) == 4**4 * 3**3 == 256 * 27 == 6912
distinct = [x for x in seqs if len(set(x)) == 7]
assert len(distinct) == 144 == 24 * 6                                    # the "no repetition" reading (the trap)

# ---------------------------------------------------------------- figures
CODE = w.slots("cd", ["5", "10", "10", "10"], labels=["אות", "ספרה", "ספרה", "ספרה"],
               result="$5\\cdot10\\cdot10\\cdot10=5000$", caption="קוד: אות מ-$\\{a,b,c,d,e\\}$ ואחריה שלוש ספרות")
SUMA = w.slots("sa", ["$a$", "5", "5", "5"], fixed=(0,), result="$5^3=125$", caption="מקרה ראשון: מתחילה ב-$a$")
SUMB = w.slots("sb", ["$b$", "$b$", "5", "5"], fixed=(0, 1), result="$5^2=25$", caption="מקרה שני: מתחילה ב-$bb$")
EXSL = w.slots("es", ["4", "4", "4", "4", "3", "3", "3"], labels=["$A$", "$A$", "$A$", "$A$", "$B$", "$B$", "$B$"],
               fixed=(0, 1, 2, 3), result="$4^4\\cdot3^3=256\\cdot27=6912$")

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]} (1)</span>תהיינה $A=\\{{a,b,c,d\\}}$ ו-$B=\\{{x,y,z\\}}$. '
        'כמה סדרות שונות בנות 7 אותיות אפשר ליצור, כך שכל סדרה מתחילה ב-4 אותיות מ-$A$ ושאר האותיות מ-$B$?</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד את שלושת הכלים הראשונים של ספירה."),
    P("עקרון הכפל, עקרון החיבור, וספירה של המשלים."),
    P("ובסוף נפתור שאלה אמיתית ממבחן.", hold=0.4),
], stage='<div class="kicker">K01 · ספירה וסכומים</div><h1>עקרון הכפל, עקרון החיבור ומשלים</h1>'
         '<p>בונים את העצם הנספר צעד אחרי צעד: מכפילים בין שלבים, מחברים מקרים נפרדים, ומחסרים את מה שלא רוצים.</p>',
   layout="title")

mult = Scene("mult", "עקרון הכפל", [
    P("השאלה הראשונה בכל ספירה: איך בונים את העצם שסופרים, צעד אחרי צעד?"),
    P("נבנה קוד: אות אחת מתוך חמש האותיות $a$ עד $e$, ואחריה שלוש ספרות.", do=show("cd-v0"),
      say="נבנה קוד: אות אחת מתוך חמש האותיות, אֵיי עד אִי, ואחריה שלוש ספרות."),
    P("למקום הראשון חמש אפשרויות. לכל ספרה עשר אפשרויות, מאפס עד תשע, ומותר לחזור על ספרה.",
      do=show("cd-v1", "cd-v2", "cd-v3")),
    P("לכל בחירה בשלב אחד, מספר האפשרויות בשלב הבא לא משתנה. לכן מכפילים.", do=show("cd-t0", "cd-t1", "cd-t2", "m-c1")),
    P("חמש כפול עשר כפול עשר כפול עשר: 5000 קודים.", do=show("cd-eq")),
    P("מקרה פרטי חשוב: מילה באורך $k$ מאלפבית של $n$ אותיות. בכל מקום $n$ אפשרויות, ולכן $n^k$ מילים.",
      do=show("m-c2"),
      say="מקרה פרטי חשוב: מילה באורך קֵיי מאלפבית של אֶן אותיות. בכל מקום אֶן אפשרויות, ולכן אֶן בחזקת קֵיי מילים.",
      hold=0.3),
], stage=f'<div class="kt-stack">{CODE}</div>',
   panel=st.card("m-c1", "rule", "🔑 <b>עקרון הכפל</b>: שלבים בזה אחר זה, מכפילים את מספרי האפשרויות")
         + st.card("m-c2", "rule", "🔑 מילים באורך $k$ מ-$n$ אותיות, עם חזרות: $n^k$"))

add = Scene("add", "עקרון החיבור", [
    P("עכשיו מילים באורך ארבע מהאותיות $a$ עד $e$, שמתחילות ב-$a$, או מתחילות ב-$bb$.", do=show("sa-cap", "sb-cap"),
      say="עכשיו מילים באורך ארבע מהאותיות אֵיי עד אִי, שמתחילות באֵיי, או מתחילות בבִּי בִּי."),
    P("מקרה ראשון: האות הראשונה $a$, ולשלושת המקומות האחרים חמש אפשרויות כל אחד. 125 מילים.",
      do=show("sa-v0", "sa-v1", "sa-v2", "sa-v3", "sa-t0", "sa-t1", "sa-t2", "sa-eq"),
      say="מקרה ראשון: האות הראשונה אֵיי, ולשלושת המקומות האחרים חמש אפשרויות כל אחד. 125 מילים."),
    P("מקרה שני: שתי האותיות הראשונות $bb$, ונשארו שני מקומות חופשיים. 25 מילים.",
      do=show("sb-v0", "sb-v1", "sb-v2", "sb-v3", "sb-t0", "sb-t1", "sb-t2", "sb-eq"),
      say="מקרה שני: שתי האותיות הראשונות בִּי בִּי, ונשארו שני מקומות חופשיים. 25 מילים."),
    P("אין מילה ששייכת לשני המקרים, כי האות הראשונה שלה היא $a$ או $b$, לא שתיהן.", do=show("a-c1"),
      say="אין מילה ששייכת לשני המקרים, כי האות הראשונה שלה היא אֵיי או בִּי, לא שתיהן."),
    P("מקרים נפרדים מחברים: 125 ועוד 25, כלומר 150 מילים.", do=show("a-sum")),
    P("וכשהמקרים כן יכולים לחפוף, חיבור פשוט סופר חלק מהעצמים פעמיים. לזה נגיע בהכלה והדחה.", do=show("a-t"),
      hold=0.3),
], stage=f'<div class="kt-stack" style="gap:26px">{SUMA}{SUMB}'
         '<div id="a-sum" class="kt-eq h">$125+25=150$</div></div>',
   panel=st.card("a-c1", "rule", "🔑 <b>עקרון החיבור</b>: מקרים נפרדים, שאי אפשר להיות בשניים בבת אחת, מחברים")
         + st.card("a-t", "trap", "⚠️ מקרים חופפים: חיבור פשוט סופר פעמיים"))

comp = Scene("comp", "משלים", [
    P("ועכשיו: כמה מילים באורך ארבע מ-$a$ עד $e$ מכילות את $e$ לפחות פעם אחת?",
      say="ועכשיו: כמה מילים באורך ארבע, מאֵיי עד אִי, מכילות את אִי לפחות פעם אחת?"),
    P("ספירה ישירה מתפצלת: פעם אחת בדיוק, פעמיים, שלוש פעמים, ארבע. ארוך, וקל לטעות.", do=show("c-dir")),
    P("קל יותר לספור את מה שלא רוצים: מילים בלי $e$ בכלל. בכל מקום ארבע אפשרויות, כלומר 256.", do=show("c-n"),
      say="קל יותר לספור את מה שלא רוצים: מילים בלי אִי בכלל. בכל מקום ארבע אפשרויות, כלומר 256."),
    P("כל המילים: חמש בחזקת ארבע, 625. מחסרים: 625 פחות 256, ונשארות 369 מילים.", do=show("c-all", "c-res")),
    P("וזה בדיוק מה שהספירה הארוכה נותנת: 256 ועוד 96 ועוד 16 ועוד אחת.", do=show("c-chk", "c-r"), hold=0.3),
], stage='<div class="kt-stack" style="gap:30px">'
         '<div id="c-dir" class="kt-eq h" style="direction:rtl">פעם אחת? פעמיים? שלוש? ארבע?</div>'
         '<div id="c-all" class="kt-eq h">הכול: $5^4=625$</div>'
         '<div id="c-n" class="kt-eq h">בלי $e$: $4^4=256$</div>'
         '<div id="c-res" class="kt-eq h">$625-256=369$</div>'
         '<div id="c-chk" class="kt-eq h" style="color:var(--muted)">$256+96+16+1=369$</div></div>',
   panel=st.card("c-r", "rule", "🔑 <b>משלים</b>: רצוי = הכול פחות לא רצוי. ״לפחות אחד״ = הכול פחות ״אף אחד״"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: $A$ היא $a,b,c,d$, ו-$B$ היא $x,y,z$.",
      say="שאלה ממבחן: בקבוצה אֵיי יש את האותיות אֵיי, בִּי, סִי, דִּי, ובקבוצה בִּי יש את האותיות אִקְס, וַואי, זֶד."),
    P("כמה סדרות בנות שבע אותיות מתחילות בארבע אותיות מ-$A$, ושאר האותיות מ-$B$?",
      say="כמה סדרות בנות שבע אותיות מתחילות בארבע אותיות מאֵיי, ושאר האותיות מבִּי?"),
    P("בונים מקום אחר מקום. בארבעת המקומות הראשונים אות מ-$A$: ארבע אפשרויות לכל אחד.",
      do=show("es-v0", "es-v1", "es-v2", "es-v3"),
      say="בונים מקום אחר מקום. בארבעת המקומות הראשונים אות מאֵיי: ארבע אפשרויות לכל אחד."),
    P("בשלושת המקומות האחרונים אות מ-$B$: שלוש אפשרויות לכל אחד.", do=show("es-v4", "es-v5", "es-v6"),
      say="בשלושת המקומות האחרונים אות מבִּי: שלוש אפשרויות לכל אחד."),
    P("עקרון הכפל: ארבע בחזקת ארבע, כפול שלוש בשלישית. 256 כפול 27, כלומר 6912 סדרות.",
      do=show(*[f"es-t{j}" for j in range(6)], "es-eq", "e-c")),
    P("המלכודת: לקרוא את השאלה כאילו כל אות מופיעה פעם אחת, ולענות ארבע עצרת כפול שלוש עצרת, 144.",
      do=show("e-t")),
    P("אבל ״סדרה״ מרשה חזרות. השאלה לא אסרה לחזור על אות, ולכן לא מחלקים את האפשרויות.",
      do=show("e-t2")),
    P("וכשהשאלה כן רוצה כל אות פעם אחת, היא אומרת את זה במפורש. זה כבר נושא הסרטון הבא.", hold=0.4),
], stage=f'<div class="kt-stack">{EXSL}</div>',
   panel=STEM
         + st.card("e-c", "ex", "<b>תשובה</b>: $4^4\\cdot3^3=6912$")
         + st.card("e-t", "trap", "⚠️ $4!\\cdot3!=144$ סופר רק סדרות בלי חזרות")
         + st.card("e-t2", "rule", "🔑 אם לא נאמר ״שונות״, מותר לחזור"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: בונים את העצם בשלבים, ומכפילים את מספר האפשרויות של כל שלב.", do=show("r-1")),
    P("מקרים נפרדים, שאי אפשר להיות בשניים בבת אחת, מחברים.", do=show("r-2")),
    P("וכשקל יותר לספור את מה שלא רוצים, סופרים אותו ומחסרים מהכול.", do=show("r-3")),
    P("ולפני הכול, קוראים טוב: מותר לחזור, או שהאיברים שונים? נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage='<div class="kt-stack"><div class="kt-big">$a\\cdot b$</div><div class="kt-big">$a+b$</div>'
         '<div class="kt-big" style="direction:rtl">הכול − לא רצוי</div></div>',
   panel=st.card("r-1", "rule", "🔑 שלבים: מכפילים")
         + st.card("r-2", "rule", "🔑 מקרים נפרדים: מחברים")
         + st.card("r-3", "rule", "🔑 ״לפחות אחד״: הכול פחות ״אף אחד״")
         + st.card("r-4", "trap", "⚠️ חזרות מותרות, אלא אם נאמר ״שונות״"))

VIDEO = Video("K01", "counting", "עקרון הכפל, עקרון החיבור ומשלים", [title, mult, add, comp, exam, recap],
              bank={"20A-A-Q2b": None})
