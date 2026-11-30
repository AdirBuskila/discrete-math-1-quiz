# -*- coding: utf-8 -*-
"""L01 · פסוקים וקשרים לוגיים — video script (build: tools/video/vid.py L01).

Source: courses/logic/C01.js (lesson + goal). Exam anchor: original בסגנון מבחן ("(p∧q)→r is false: find p, q, r, then
the value of q→¬p"), bank={}. Every exam item about propositions is taken: 19A-B-Q1a is a C01 quiz item and 19S-A-Q1a
is its content twin (define "compound proposition" + examples), so no bank id is solved here.
Not used on purpose: the C01 quiz sentences ("15 divisible by 4", "is 15 prime?", x+1=5, "compute 15 squared"), its
assignments (p=F,q=F for p→q; p=T,q=F,r=T) and the count of rows where p↔q holds (↔ is defined in words only).
Worked examples (new): which of four sentences are propositions; p:"10 divisible by 4", q:"5 is prime", r:"3>8" and
three compound values. Every truth value below is computed by brute force.
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_logic as w

imp = lambda a, b: (not a) or b

# ---------------------------------------------------------------- numbers (verified)
# the connective table (two variables, rows TT, TF, FT, FF)
NAMES = ["p", "q"]
COLS = [("\\neg p", lambda e: not e["p"]), ("p\\wedge q", lambda e: e["p"] and e["q"]),
        ("p\\vee q", lambda e: e["p"] or e["q"]), ("p\\to q", lambda e: imp(e["p"], e["q"]))]
assert w.values(NAMES, COLS[1][1]) == [True, False, False, False]
assert w.values(NAMES, COLS[2][1]) == [True, True, True, False]
assert w.values(NAMES, COLS[3][1]) == [True, False, True, True]          # false only in row TF (row 1)

# example: p = "10 is divisible by 4" (F), q = "5 is prime" (T), r = "3 > 8" (F)
p, q, r = (10 % 4 == 0), all(5 % d for d in range(2, 5)), (3 > 8)
assert (p, q, r) == (False, True, False)
assert (p or q) is True and (not r) is True and ((p or q) and not r) is True
assert (p or r) is False and imp(q, p or r) is False
assert (not p) is True and ((not p) == r) is False

# the propositions: "12 divisible by 5" is a (false) proposition; "x^2 = 9" depends on x
assert 12 % 5 != 0 and {x for x in range(-10, 11) if x * x == 9} == {-3, 3}

# exam (original): (p∧q)→r is false  =>  the only assignment is p=T, q=T, r=F; then q→¬p is false
sols = [(a, b, c) for a in (True, False) for b in (True, False) for c in (True, False) if not imp(a and b, c)]
assert sols == [(True, True, False)]
a, b, c = sols[0]
assert imp(b, not a) is False and ((a or c) == b) is True

# ---------------------------------------------------------------- figures
TT = w.tt("t", NAMES, COLS, widths=[90, 90, 140, 170, 170, 170])

SENT = [("s1", "״$12$ מתחלק ב-$5$״", "פסוק: שקר", "ok"),
        ("s2", "״כמה זה $3+4$?״", "שאלה: לא פסוק", "bad"),
        ("s3", "״$x^2=9$״", "תלוי ב-$x$: לא פסוק", "bad"),
        ("s4", "״$2$ הוא מספר זוגי״", "פסוק: אמת", "ok")]
SENTS = "".join(f'<div class="lg-row"><span id="{i}" class="lg-chip h">{s}</span>'
                f'<span id="{i}-v" class="lg-chip {k} h">{v}</span></div>' for i, s, v, k in SENT)

EXV = '<div class="lg-stack" style="gap:18px">' + "".join(
    f'<div id="{i}" class="lg-chip h" style="font-size:34px">{h}</div>' for i, h in [
        ("v-p", "$p$: ״$10$ מתחלק ב-$4$״ &nbsp;→&nbsp; <b style=\"color:var(--bad)\">F</b>"),
        ("v-q", "$q$: ״$5$ הוא ראשוני״ &nbsp;→&nbsp; <b style=\"color:var(--ok)\">T</b>"),
        ("v-r", "$r$: ״$3>8$״ &nbsp;→&nbsp; <b style=\"color:var(--bad)\">F</b>")]) + \
    '<div id="v-1" class="lg-big h">$(p\\vee q)\\wedge\\neg r\\ =\\ (F\\vee T)\\wedge T\\ =\\ T$</div>' \
    '<div id="v-2" class="lg-big h">$q\\to(p\\vee r)\\ =\\ T\\to F\\ =\\ F$</div>' \
    '<div id="v-3" class="lg-big h">$\\neg p\\leftrightarrow r\\ =\\ T\\leftrightarrow F\\ =\\ F$</div></div>'

STEM = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>הגדירו את הקשר <b>גרירה</b>. '
        'נתון שהפסוק <span class="nobr">$(p\\wedge q)\\to r$</span> שקר. מצאו את ערכי האמת של $p,q,r$, '
        'וחשבו את <span class="nobr">$q\\to\\neg p$</span>.</div>')

EXAM = ('<div class="lg-stack" style="gap:20px">'
        '<div id="e-d" class="lg-chip h" style="font-size:32px">$p\\to q$ שקר <b>רק</b> כש-$p$ אמת ו-$q$ שקר</div>'
        '<div id="e-1" class="lg-big h">$(p\\wedge q)\\to r=F$</div>'
        '<div id="e-2" class="lg-big h">$\\Downarrow\\quad p\\wedge q=T,\\quad r=F$</div>'
        '<div id="e-3" class="lg-big h">$\\Downarrow\\quad p=T,\\quad q=T,\\quad r=F$</div>'
        '<div id="e-4" class="lg-big h">$q\\to\\neg p\\ =\\ T\\to F\\ =\\ F$</div></div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נכיר את אבני הבניין של הלוגיקה: פסוקים, וקשרים לוגיים."),
    P("נראה איך מחשבים ערך אמת של פסוק מורכב, ומה המלכודת הגדולה של הגרירה."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">L01 · לוגיקה ושיטות הוכחה</div><h1>פסוקים וקשרים לוגיים</h1>'
         '<p>מהו פסוק, ממה בונים פסוק מורכב, ואיך מחשבים את ערך האמת שלו.</p>', layout="title")

idea = Scene("idea", "מהו פסוק", [
    P("**פסוק** הוא משפט שיש לו ערך אמת אחד: אמת או שקר. נבדוק ארבעה משפטים.", do=show("i-c1")),
    P("״$12$ מתחלק ב-$5$״. זה שקר, אבל יש לו ערך אמת. ולכן זה פסוק.", do=show("s1", "s1-v"),
      say="שתים עשרה מתחלק בחמש. זה שקר, אבל יש לו ערך אמת. ולכן זה פסוק."),
    P("״כמה זה $3+4$?״ היא שאלה. לשאלה אין ערך אמת, ולכן היא לא פסוק.", do=show("s2", "s2-v"),
      say="כמה זה שלוש ועוד ארבע? היא שאלה. לשאלה אין ערך אמת, ולכן היא לא פסוק."),
    P("״$x^2=9$״ נכון כש-$x$ הוא שלוש או מינוס שלוש, ושקר אחרת. כל עוד $x$ לא ידוע, זה לא פסוק.",
      do=show("s3", "s3-v"),
      say="אִקְס בריבוע שווה תשע: נכון כשאִקְס הוא שלוש או מינוס שלוש, ושקר אחרת. כל עוד אִקְס לא ידוע, זה לא פסוק."),
    P("ו״$2$ הוא מספר זוגי״ הוא פסוק שערכו אמת.", do=show("s4", "s4-v"),
      say="ושתיים הוא מספר זוגי, הוא פסוק שערכו אמת."),
    P("**פסוק אטומי** הוא פסוק בסיסי, שאי אפשר לפרק לפסוקים קטנים יותר.", do=show("i-c2")),
    P("**פסוק מורכב** בונים מפסוקים אטומיים בעזרת קשרים: לא, וגם, או, גרירה, ואם ורק אם.", do=show("i-c3")),
    P("למשל ״$6$ זוגי וגם $6$ מתחלק ב-$4$״: שני פסוקים אטומיים, שמחוברים בקשר ״וגם״.", do=show("i-c4"),
      say="למשל: שש זוגי וגם שש מתחלק בארבע. שני פסוקים אטומיים, שמחוברים בקשר וגם.", hold=0.4),
], stage=f'<div class="lg-stack" style="gap:24px">{SENTS}</div>',
   panel=st.card("i-c1", "rule", "🔑 <b>פסוק</b>: משפט שהוא אמת או שקר")
         + st.card("i-c2", "plain", "<b>אטומי</b>: בסיסי, בלי קשרים")
         + st.card("i-c3", "plain", "<b>מורכב</b>: אטומיים + קשרים $\\neg,\\ \\wedge,\\ \\vee,\\ \\to,\\ \\leftrightarrow$")
         + st.card("i-c4", "ex", "״$6$ זוגי״ $\\wedge$ ״$6$ מתחלק ב-$4$״"))

T_SHOW = lambda j: show("t-h%d" % j, *[f"t-{i}-{j}" for i in range(4)])
conn = Scene("conn", "הקשרים", [
    P("טבלת אמת מראה את ערך הקשר בכל אחת מארבע ההשמות של $p$ ו-$q$.",
      say="טבלת אמת מראה את ערך הקשר בכל אחת מארבע ההשמות של פִּי ושל קְיוּ."),
    P("שלילה הופכת את הערך: $\\neg p$ אמת בדיוק כש-$p$ שקר.", do=T_SHOW(2),
      say="שלילה הופכת את הערך: לא פִּי אמת, בדיוק כשפִּי שקר."),
    P("״וגם״: $p\\wedge q$ אמת רק כששניהם אמת. בשאר השורות הוא שקר.", do=T_SHOW(3),
      say="וגם: פִּי וגם קְיוּ אמת רק כששניהם אמת. בשאר השורות הוא שקר."),
    P("״או״: $p\\vee q$ אמת כשלפחות אחד מהם אמת, **גם** כששניהם אמת. זה ״או״ כולל.", do=T_SHOW(4),
      say="או: פִּי או קְיוּ אמת כשלפחות אחד מהם אמת, גם כששניהם אמת. זה או כולל."),
    P("ועכשיו הגרירה, ״אם $p$ אז $q$״. היא שקרית במקרה **אחד** בלבד.", do=T_SHOW(5),
      say="ועכשיו הגרירה, אם פִּי אז קְיוּ. היא שקרית במקרה אחד בלבד."),
    P("ההנחה $p$ אמת, והמסקנה $q$ שקר. זו השורה היחידה שבה הגרירה נכשלת.", do=show("t-bad1", "c-imp"),
      say="ההנחה פִּי אמת, והמסקנה קְיוּ שקר. זו השורה היחידה שבה הגרירה נכשלת."),
    P("ו״אם ורק אם״ אמת כשלשני הפסוקים יש אותו ערך: שניהם אמת, או ששניהם שקר.", do=show("c-iff"), hold=0.3),
], stage=f'<div class="lg-stack">{TT}</div>',
   panel=st.card("c-and", "plain", "$\\wedge$: שניהם אמת &nbsp; | &nbsp; $\\vee$: לפחות אחד")
         + st.card("c-imp", "rule", "🔑 $p\\to q$ שקר <b>רק</b> כש-$p$ אמת ו-$q$ שקר")
         + st.card("c-iff", "rule", "🔑 $p\\leftrightarrow q$: לשניהם אותו ערך"))
conn.panel = conn.panel.replace('id="c-and" class="card plain h"', 'id="c-and" class="card plain"')

promise = Scene("promise", "למה גרירה כזו", [
    P("למה הגרירה אמת כשההנחה שקרית? תחשבו עליה כעל הבטחה.", do=show("pr-q")),
    P("״אם תעברו את המבחן, אקנה לכם גלידה״. מתי ההבטחה הזו הופרה?"),
    P("רק אם עברתם את המבחן ולא קיבלתם גלידה. זו בדיוק השורה של אמת לשקר.", do=show("pr-bad")),
    P("ואם לא עברתם? ההבטחה לא דיברה על המקרה הזה, ולכן היא לא הופרה, קיבלתם גלידה או לא.", do=show("pr-ok")),
    P("כך גם במתמטיקה: ״אם $n$ מתחלק ב-$4$ אז $n$ זוגי״. עבור $n=6$ ההנחה שקרית, והגרירה עדיין אמת.",
      do=show("pr-m"),
      say="כך גם במתמטיקה: אם אֶן מתחלק בארבע, אז אֶן זוגי. עבור אֶן שווה שש, ההנחה שקרית, והגרירה עדיין אמת."),
    P("המלכודת: לחשוב שגרירה עם הנחה שקרית היא שקר, או שאין לה ערך. יש לה ערך, והוא אמת.", do=show("pr-t"),
      hold=0.4),
], stage='<div class="lg-stack" style="gap:26px">'
         '<div id="pr-q" class="lg-chip h" style="font-size:36px">״אם תעברו את המבחן, אקנה לכם גלידה״</div>'
         '<div id="pr-bad" class="lg-chip bad h">עברתם, ואין גלידה: ההבטחה הופרה ← <b>F</b></div>'
         '<div id="pr-ok" class="lg-chip ok h">לא עברתם: ההבטחה לא הופרה ← <b>T</b></div>'
         '<div id="pr-m" class="lg-big h">$n=6:\\quad (4\\mid6)\\to(2\\mid6)\\ =\\ F\\to T\\ =\\ T$</div></div>',
   panel=st.card("pr-t", "trap", "⚠️ הנחה שקרית: הגרירה <b>אמת</b>, לא ״אין ערך״"))

ex = Scene("ex", "דוגמה", [
    P("דוגמה. שלושה פסוקים: $p$ אומר ש-$10$ מתחלק ב-$4$. זה שקר.", do=show("v-p"),
      say="דוגמה. שלושה פסוקים: פִּי אומר שעשר מתחלק בארבע. זה שקר."),
    P("$q$ אומר ש-$5$ הוא ראשוני, וזה אמת. ו-$r$ אומר ששלוש גדול משמונה, וזה שקר.", do=show("v-q", "v-r"),
      say="קְיוּ אומר שחמש הוא ראשוני, וזה אמת. ואָר אומר ששלוש גדול משמונה, וזה שקר."),
    P("נחשב את $(p\\vee q)\\wedge\\neg r$: מבפנים החוצה. $p\\vee q$ אמת, כי $q$ אמת.", do=show("v-1"),
      say="נחשב את: פִּי או קְיוּ, בסוגריים, וגם לא אָר. מבפנים החוצה. פִּי או קְיוּ אמת, כי קְיוּ אמת."),
    P("ו-$\\neg r$ אמת, כי $r$ שקר. אמת וגם אמת: הפסוק כולו אמת.",
      say="ולא אָר אמת, כי אָר שקר. אמת וגם אמת: הפסוק כולו אמת."),
    P("עכשיו $q\\to(p\\vee r)$. ההנחה $q$ אמת, ו-$p\\vee r$ שקר, כי שניהם שקר.", do=show("v-2"),
      say="עכשיו: קְיוּ גורר, בסוגריים, פִּי או אָר. ההנחה קְיוּ אמת, ופִּי או אָר שקר, כי שניהם שקר."),
    P("מאמת לשקר: זו השורה היחידה שבה גרירה נכשלת. ולכן הפסוק שקר.", do=show("x-c1")),
    P("ואחרון: $\\neg p\\leftrightarrow r$. לא $p$ אמת, ו-$r$ שקר. ערכים שונים, ולכן שקר.", do=show("v-3"),
      say="ואחרון: לא פִּי, אם ורק אם אָר. לא פִּי אמת, ואָר שקר. ערכים שונים, ולכן שקר.", hold=0.4),
], stage=EXV,
   panel=st.card("x-c0", "rule", "🔑 מחשבים מבפנים החוצה: קודם הסוגריים והשלילות")
         + st.card("x-c1", "trap", "⚠️ $T\\to F$ הוא המקרה היחיד שבו גרירה שקר"))
ex.panel = ex.panel.replace('id="x-c0" class="card rule h"', 'id="x-c0" class="card rule"')

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: הגדירו גרירה. נתון ש-$(p\\wedge q)\\to r$ שקר. מצאו את $p$, $q$ ו-$r$.",
      say="שאלה בסגנון מבחן: הגדירו גרירה. נתון שפִּי וגם קְיוּ, גורר אָר, הוא שקר. מצאו את פִּי, קְיוּ ואָר."),
    P("קודם ההגדרה: $p\\to q$ שקר רק כשההנחה $p$ אמת, והמסקנה $q$ שקר. בכל מקרה אחר הוא אמת.", do=show("e-d"),
      say="קודם ההגדרה: פִּי גורר קְיוּ שקר רק כשההנחה פִּי אמת, והמסקנה קְיוּ שקר. בכל מקרה אחר הוא אמת."),
    P("כאן הגרירה כולה שקר. ההנחה שלה היא $p\\wedge q$, והמסקנה היא $r$.", do=show("e-1"),
      say="כאן הגרירה כולה שקר. ההנחה שלה היא פִּי וגם קְיוּ, והמסקנה היא אָר."),
    P("לכן ההנחה $p\\wedge q$ אמת, והמסקנה $r$ שקר.", do=show("e-2"),
      say="לכן ההנחה, פִּי וגם קְיוּ, אמת. והמסקנה אָר שקר."),
    P("ו״וגם״ אמת רק כששני החלקים אמת: $p$ אמת וגם $q$ אמת. זו ההשמה **היחידה**.", do=show("e-3"),
      say="והקשר וגם אמת רק כששני החלקים אמת: פִּי אמת, וגם קְיוּ אמת. זו ההשמה היחידה."),
    P("עכשיו $q\\to\\neg p$: ההנחה $q$ אמת, ו-$\\neg p$ שקר. מאמת לשקר, ולכן שקר.", do=show("e-4", "e-ok"),
      say="עכשיו קְיוּ גורר לא פִּי: ההנחה קְיוּ אמת, ולא פִּי שקר. מאמת לשקר, ולכן שקר.", hold=0.3),
    P("המלכודת: לענות ״אי אפשר לדעת״. מגרירה **שקרית** יודעים הכל: הנחה אמת ומסקנה שקר.", do=show("e-t1")),
    P("ומלכודת שנייה: מגרירה **אמיתית** אי אפשר להסיק כך. יש לה שבע השמות אפשריות, לא אחת.", do=show("e-t2"),
      hold=0.5),
], stage=EXAM,
   panel=STEM
         + st.card("e-ok", "ex", "$p=T,\\ q=T,\\ r=F$, ולכן $q\\to\\neg p=F$")
         + st.card("e-t1", "trap", "⚠️ גרירה <b>שקרית</b> קובעת הכל: $T\\to F$")
         + st.card("e-t2", "trap", "⚠️ גרירה <b>אמיתית</b> לא קובעת השמה אחת"))

# the second trap: a TRUE (p∧q)→r leaves 7 of the 8 assignments
assert sum(1 for x in (True, False) for y in (True, False) for z in (True, False) if imp(x and y, z)) == 7

recap = Scene("recap", "סיכום", [
    P("לסיכום: פסוק הוא משפט שיש לו ערך אמת. שאלה, פקודה, או משפט עם משתנה לא ידוע, אינם פסוקים.", do=show("r-1")),
    P("פסוק מורכב בונים מפסוקים אטומיים וקשרים, ומחשבים אותו מבפנים החוצה.", do=show("r-2")),
    P("״או״ הוא כולל. ו״אם ורק אם״ אמת כשלשני הצדדים אותו ערך.", do=show("r-3")),
    P("והגרירה שקרית רק מאמת לשקר. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage='<div class="lg-stack"><div class="lg-big">$p\\to q\\ =\\ F\\quad\\Longleftrightarrow\\quad p=T,\\ q=F$</div></div>',
   panel=st.card("r-1", "rule", "🔑 פסוק = אמת או שקר")
         + st.card("r-2", "rule", "🔑 מורכב: מחשבים מבפנים החוצה")
         + st.card("r-3", "plain", "$\\vee$ כולל, $\\leftrightarrow$ = אותו ערך")
         + st.card("r-4", "trap", "⚠️ גרירה שקר רק כש-$T\\to F$"))

VIDEO = Video("L01", "logic", "פסוקים וקשרים לוגיים", [title, idea, conn, promise, ex, exam, recap], bank={})
